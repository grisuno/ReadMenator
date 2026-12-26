"""Application orchestrator: scan, resolve, analyze, and write every output.

Thin facade over AnalyzerFactory that wires the scanner, analyzers, and
generators into the run, rebuild, update, query, and export commands.
"""

from __future__ import annotations

import json
import logging
import os
from dataclasses import replace
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from readmenator._apidocs import ApiReference
from readmenator._bundlegraph import UNASSIGNED_KEY
from readmenator._cache import FileCache, source_fingerprint
from readmenator._config import Config
from readmenator._cursorrules_generator import CursorRulesGenerator
from readmenator._dead_code import DeadCodeStripper
from readmenator._diagrams import DocsSitePublisher
from readmenator._docbranch import DocsBranchResult
from readmenator._docscheck import DocsIssue
from readmenator._pages import PagesResult
from readmenator._explorer import build_state
from readmenator._flowcharts import build_flow_graphs, render_architecture_section, render_flows_section
from readmenator._flowlayout import FlowGraph
from readmenator._flowpage import flow_thumbnail_svg, render_flows_page
from readmenator._explorer import serve as _serve_explorer
from readmenator._gh_wiki import WikiPublishResult
from readmenator._gitmeta import read_git_head
from readmenator._graphrag import GraphRagIndex, GraphRagSearcher, RagContext
from readmenator._hebbian import RecallHit
from readmenator._layers import LayerDetector
from readmenator._linter import ArchitectureLinter
from readmenator._models import (
    AnalysisResult,
    AnalysisResultV2,
    CommunityResult,
    DeadCodeReport,
    Edge,
    LinterViolation,
    Node,
    RefactoringPlan,
    SecurityFinding,
)
from readmenator._pipeline import AnalyzerFactory, DeepAnalysisRunner
from readmenator._progress import ProgressReporter
from readmenator._query import QueryEngine
from readmenator._rank import RankedResult
from readmenator._refactorizer import MonolithRefactorizer
from readmenator._session import build_session, current_session, shared
from readmenator._resolver import ImportResolver
from readmenator._yaralite import validate_yaralite_rules

logger = logging.getLogger(__name__)


class readmenatorApplication:
    def __init__(self, config: Optional[Config] = None):
        self._config = config or Config()
        self._factory = AnalyzerFactory(self._config)
        self._deep_runner = DeepAnalysisRunner(self._factory)
        self._last_nodes: List[Node] = []
        self._last_edges: List[Edge] = []
        self._last_resolved_edges: List[Edge] = []
        self._last_findings: List[SecurityFinding] = []

    def ingest_receipts(self, target_dir: str, receipts_dir: str = "") -> str:
        """Ingest deploynator release receipts into the release layer.

        Loads receipts (observed steps, commands, edges), reconciles
        candidate vs observed evidence, predicts uncertainty for
        candidate edges, and writes
        ``<target>/<RELEASES_DIR>/RELEASES.md`` plus the
        ``release-edges.json`` reconciliation artifact. Returns the
        output directory.
        """
        import os

        from readmenator._receipts import ReceiptsReconciler
        from readmenator._uncertainty import prediction_edges, predict_uncertain_edges

        reconciler = ReceiptsReconciler(self._config)
        base = receipts_dir or os.path.join(target_dir,
                                            self._config.RECEIPTS_SCAN_DIR)
        records = reconciler._ingestor.load_dir(base)
        observed = reconciler._ingestor.observed_edges(records)
        known_observed = {(e.caller, e.callee) for e in observed}
        candidates = reconciler._ingestor.candidate_edges(records)
        predictions = predict_uncertain_edges(candidates, known_observed,
                                              config=self._config)
        predicted = prediction_edges(predictions)
        report = reconciler.reconcile(records, candidates, predicted)
        return reconciler.write_pages(report, target_dir)


    def _scan(self, target_dir: str) -> Tuple[List[Node], List[Edge]]:
        root = Path(target_dir).resolve()
        nodes, edges = self._factory.scanner.scan(root)
        self._last_nodes = nodes
        self._last_edges = edges
        self._last_resolved_edges = self._resolve_imports(nodes, edges, target_dir)
        return nodes, edges

    def _scan_with_content(
        self, target_dir: str, progress: Optional[ProgressReporter] = None
    ) -> Tuple[List[Node], List[Edge], Dict[str, str]]:
        """Scan the project with contents and resolve its imports.

        Inside a build session the scan happens once and every generator
        receives the same objects.

        Args:
            target_dir: Project root directory.

        Returns:
            Tuple of (nodes, edges, content map).
        """
        root = Path(target_dir).resolve()
        nodes, edges, content_map = shared(
            "scan", (self._config, str(root)),
            lambda: self._factory.scanner.scan_with_content(root, progress),
        )
        self._last_nodes = nodes
        self._last_edges = edges
        self._last_resolved_edges = self._resolve_imports(nodes, edges, target_dir)
        return nodes, edges, content_map

    def _analyze_graph(
        self, nodes: List[Node], edges: List[Edge], resolved_edges: Optional[List[Edge]],
    ) -> AnalysisResult:
        """Run the graph analysis, shared by every consumer of one build session.

        Args:
            nodes: Scanned file nodes.
            edges: Import edges.
            resolved_edges: Resolved-import edges.

        Returns:
            Communities, god nodes, and surprising connections.
        """
        return shared(
            "analysis", (self._config, nodes, edges, resolved_edges),
            lambda: self._factory.analyzer.analyze(nodes, edges, resolved_edges),
        )

    @staticmethod
    def _detect_layers(nodes: List[Node], edges: List[Edge]) -> Dict[str, str]:
        """Map files to layers, shared by every consumer of one build session.

        Args:
            nodes: Scanned file nodes.
            edges: Import edges.

        Returns:
            File id to layer name.
        """
        return shared("layers", (nodes, edges), lambda: LayerDetector().detect(nodes, edges))

    def _resolve_imports(
        self, nodes: List[Node], edges: List[Edge], target_dir: str
    ) -> List[Edge]:
        """Link raw import strings to project files.

        Args:
            nodes: Scanned file nodes.
            edges: Raw edges.
            target_dir: Project root directory.

        Returns:
            One EXTRACTED ``resolved_imports`` edge per resolvable edge.
        """
        return shared("resolved", (nodes, edges), lambda: self._link_imports(nodes, edges, target_dir))

    @staticmethod
    def _link_imports(nodes: List[Node], edges: List[Edge], target_dir: str) -> List[Edge]:
        """Compute the edges returned by _resolve_imports()."""
        file_ids = [n.node_id for n in nodes]
        resolver = ImportResolver(file_ids, target_dir)
        resolved: List[Edge] = []
        for edge in edges:
            target = resolver.resolve(edge.target, edge.source)
            if target is not None and target != edge.source:
                resolved.append(
                    Edge(
                        source=edge.source,
                        target=target,
                        relation="resolved_imports",
                        confidence="EXTRACTED",
                    )
                )
        return resolved

    def _apply_project_config(self, target_dir: str) -> None:
        """Ensure readmenator.toml exists and adopt it as project truth.

        Creates the file from the embedded template when missing (never
        overwriting), then reloads allow-listed keys over the current
        config. Explicit non-default values (CLI flags) are preserved.

        Args:
            target_dir: Project root directory.
        """
        if not self._config.PROJECT_CONFIG_ENABLED:
            return
        try:
            from readmenator._project_config import (
                ensure_project_config,
                load_project_config,
            )
        except ImportError:
            return
        root = Path(target_dir).resolve()
        try:
            ensure_project_config(root, self._config)
            effective = load_project_config(root, self._config)
        except OSError:
            logger.debug("Project config skipped", exc_info=True)
            return
        if effective != self._config:
            self._config = effective
            self._factory = AnalyzerFactory(self._config)
            self._deep_runner = DeepAnalysisRunner(self._factory)

    def _write_viewer_config(self, root: Path) -> None:
        """Write maps config.json from the effective config (never fatal).

        Args:
            root: Project root directory.
        """
        try:
            from readmenator._project_config import write_viewer_config
        except ImportError:
            return
        try:
            maps_dir = root / self._config.DIAGRAM_OUTPUT_DIR
            written = write_viewer_config(maps_dir, self._config, root)
            if written is not None:
                logger.debug("Viewer config: %s", written)
        except OSError:
            logger.debug("Viewer config skipped", exc_info=True)

    def run(
        self,
        target_dir: str,
        resolve_imports: bool = True,
        run_analysis: bool = True,
        run_security: Optional[bool] = None,
        run_v2_analysis: Optional[bool] = None,
        progress: Optional[ProgressReporter] = None,
    ) -> None:
        """Rebuild every output from a single scan of the project.

        Args:
            target_dir: Project root directory.
            resolve_imports: Link imports to project files.
            run_analysis: Run community and centrality analysis.
            run_security: Run the pattern scan (None = SECURITY_ENABLED).
            run_v2_analysis: Run taint, hotspots, cycles and rules (None = yes).
            progress: Optional progress reporter for the active rebuild.
        """
        self._apply_project_config(target_dir)
        with build_session(Path(target_dir)):
            self._run_outputs(
                target_dir, resolve_imports, run_analysis, run_security,
                run_v2_analysis, progress,
            )

    def _run_outputs(
        self,
        target_dir: str,
        resolve_imports: bool,
        run_analysis: bool,
        run_security: Optional[bool],
        run_v2_analysis: Optional[bool],
        progress: Optional[ProgressReporter] = None,
    ) -> None:
        """Write every output of run() inside the open build session."""
        root = Path(target_dir).resolve()
        nodes, edges, content_map = self._scan_with_content(target_dir, progress)
        if progress is not None:
            progress.set_stage("Resolve")

        resolved_edges: Optional[List[Edge]] = None
        if resolve_imports:
            resolved_edges = self._resolve_imports(nodes, edges, target_dir)
            self._last_resolved_edges = resolved_edges

        if progress is not None:
            progress.set_stage("Analyze")

        analysis: Optional[AnalysisResult] = None
        if run_analysis:
            analysis = self._analyze_graph(nodes, edges, resolved_edges)

        def _tick(fraction: float, label: str) -> None:
            """Advance the outputs stage with an activity label."""
            if progress is not None:
                progress.advance("Outputs", fraction, label)

        if progress is not None:
            progress.set_stage("Deep analysis")

        if run_security is None:
            run_security = self._config.SECURITY_ENABLED
        findings: List[SecurityFinding] = []
        if run_security:
            findings = self._factory.security.scan(root)
        self._last_findings = findings

        layers = self._detect_layers(nodes, edges)
        layer_summary = LayerDetector.layer_summary(layers)

        if run_v2_analysis is None:
            run_v2_analysis = True
        analysis_v2: Optional[AnalysisResultV2] = None
        if run_v2_analysis:
            analysis_v2 = self._deep_runner.run(
                nodes, edges, resolved_edges, layers, content_map, progress
            )
        if progress is not None:
            progress.set_stage("Outputs", detail="Outputs: knowledge base")

        ranked: Optional[RankedResult] = None
        if self._config.RANKING_ENABLED:
            try:
                self._factory.build_typed_graph(nodes, edges, resolved_edges)
                tg = self._factory.last_typed_graph
                if tg is not None:
                    ranker = self._factory.make_ranker(tg)
                    engine = QueryEngine(
                        nodes, edges, resolved_edges, ranker=ranker,
                    )
                    ranked = engine.ranked_query(
                        "architecture patterns design implementation",
                        top_n=self._config.RANKING_TOP_N,
                    )
            except Exception:
                logger.exception("Ranking failed, continuing without it")

        content = self._factory.generator.generate(
            nodes, edges, resolved_edges, analysis, layers, findings, analysis_v2, ranked,
            content_map=content_map,
        )
        output_path = root / self._config.OUTPUT_FILENAME
        output_path.write_text(content, encoding="utf-8")

        cache = FileCache(self._config, str(root))
        file_paths: Dict[str, Path] = {n.node_id: root / n.node_id for n in nodes}
        hashes = cache.compute_hashes(file_paths)
        if hashes:
            cache.save(hashes)
        cache.save_analysis("analysis_v2", {
            "god_nodes": [(nid, s) for nid, s in (analysis.god_nodes or [])],
            "communities": [
                {"id": c.community_id, "label": c.label,
                 "file_ids": list(c.file_ids), "cohesion": c.cohesion, "size": c.size}
                for c in (analysis.communities or [])
            ],
            "surprising_connections": list(analysis.surprising_connections or []),
            "suggested_questions": list(analysis.suggested_questions or []),
        })
        cache.save_analysis("layers", dict(layers))
        cache.save_analysis("security", {
            "findings": [
                {"file_path": f.file_path, "line": f.line,
                 "severity": f.severity, "rule_id": f.rule_id,
                 "description": f.description, "snippet": f.snippet, "cwe": f.cwe}
                for f in findings
            ]
        })

        self._write_sidecar_outputs(root, findings, analysis_v2)
        _tick(0.20, "Outputs: agent docs")

        if self._config.AGENT_OUTPUT_ENABLED:
            self._factory.agent_output.generate(
                nodes, edges, resolved_edges, analysis,
                analysis_v2, findings, layers, str(root),
            )

        if self._config.WIKI_ENABLED:
            try:
                self._factory.wiki.generate(
                    nodes, edges, resolved_edges, analysis,
                    layers, findings, analysis_v2, str(root),
                )
            except Exception:
                logger.debug("Agent wiki skipped", exc_info=True)

        self._maybe_write_memory(root, nodes, analysis, analysis_v2, findings, content_map)
        _tick(0.30, "Outputs: GraphRAG")

        self._maybe_write_graphrag(
            root, nodes, edges, resolved_edges, analysis,
            layers, findings, analysis_v2, content_map,
        )
        _tick(0.40, "Outputs: API reference")

        self._maybe_write_apidocs(root, nodes, edges, resolved_edges, content_map, analysis, layers)
        _tick(0.55, "Outputs: video")

        try:
            installed = self._factory.skills.maybe_install_on_run(str(root))
            if installed:
                logger.info("Agent skills installed: %d", len(installed))
        except OSError:
            logger.warning("Agent skill install skipped", exc_info=True)

        self._maybe_export_video(
            root, nodes, edges, resolved_edges, analysis,
            layers, findings, analysis_v2, content_map,
        )
        _tick(0.60, "Outputs: diagrams")

        if self._config.DIAGRAM_ENABLED:
            try:
                self.export_diagrams(str(root), full=True)
            except Exception:
                logger.debug("Interactive maps skipped", exc_info=True)
        _tick(0.70, "Outputs: force graph")

        self._maybe_export_forcegraph(
            root, nodes, edges, resolved_edges, analysis, layers, findings, content_map
        )

        if self._config.COMPONENTS_ENABLED:
            try:
                self._write_components(
                    root / self._config.COMPONENTS_OUTPUT_DIR, root, nodes, edges,
                    resolved_edges, analysis, content_map,
                )
            except Exception:
                logger.debug("Component diagrams skipped", exc_info=True)

        self._write_viewer_config(root)
        self._write_folder_readmes(root)
        self._inject_readme_link(root)
        self._inject_agent_files(root)
        _tick(0.80, "Outputs: pages")
        self._maybe_refresh_pages(root)
        _tick(0.85, "Outputs: docs branch")
        self._maybe_update_docs_branch(root)
        _tick(0.92, "Outputs: GitHub wiki")
        self._maybe_publish_github_wiki(root)
        _tick(0.98, "Outputs: summary")
        self._log_summary(
            nodes, edges, root, resolved_edges, analysis, layer_summary, analysis_v2, findings,
        )

    def check_freshness(self, target_dir: str) -> Tuple[bool, str]:
        """Compare the MANIFEST source fingerprint against the current sources.

        Args:
            target_dir: Project root directory.

        Returns:
            Tuple of (fresh, human-readable reason).
        """
        root = Path(target_dir).resolve()
        manifest_path = root / self._config.AGENT_OUTPUT_DIR / "MANIFEST.json"
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return False, f"stale: {manifest_path.name} missing or unreadable"
        recorded = str(manifest.get("source_fingerprint", ""))
        if not recorded:
            return False, "stale: MANIFEST predates source fingerprints"
        nodes, _ = self._scan(target_dir)
        current = source_fingerprint(str(root), (n.node_id for n in nodes))
        if current != recorded:
            return False, (
                f"stale: sources changed since {manifest.get('generated_at', 'last run')} "
                f"({len(nodes)} files now, {manifest.get('files', '?')} documented)"
            )
        return True, f"fresh: docs match {len(nodes)} source files"

    def _maybe_refresh_pages(self, root: Path) -> None:
        """Refresh the static docs site that Pages and the docs branch publish.

        ``DIAGRAM_PAGES_DIR`` is only rewritten when it already holds a
        readmenator gallery, so a user's own docs folder is never taken over.
        Otherwise a git checkout with an active docs branch gets its site
        built in ``SITE_DIR``.
        """
        site = self._factory.docbranch.site_dir(str(root))
        existing = site == root / self._config.DIAGRAM_PAGES_DIR
        wanted = self._config.SITE_REFRESH_ON_REBUILD if existing else self._factory.docbranch.active(str(root))
        if not wanted:
            return
        try:
            self.export_pages(str(root), output_dir=str(site), full=True)
        except Exception:
            logger.warning("Documentation site refresh failed", exc_info=True)

    def _maybe_update_docs_branch(self, root: Path) -> None:
        """Commit the documentation to its branch and untrack it here (never fatal).

        Runs only in git checkouts. The migration needs a successful commit
        first, so a failure can never leave the documentation without a home.

        Args:
            root: Project root directory.
        """
        if not self._factory.docbranch.active(str(root)):
            return
        try:
            result = self._factory.docbranch.refresh(str(root))
            logger.info("%s", result.message)
            if not result.committed:
                return
            self._migrate_docs(root)
            if not self._factory.docbranch.published_url(str(root)):
                logger.info("Publish it on GitHub Pages with `readmenator . doc-branch --enable-pages`")
        except Exception:
            logger.warning("Docs branch update failed", exc_info=True)

    def _migrate_docs(self, root: Path) -> None:
        """Stop tracking generated documentation the docs branch already holds.

        Args:
            root: Project root directory.
        """
        if not self._config.DOC_BRANCH_MIGRATE:
            return
        moved = self._factory.docmigrate.migrate(str(root))
        if moved.message:
            logger.info("%s", moved.message)
        if moved.workflow_retired:
            logger.info("Removed the generated Pages workflow: Pages can serve the docs branch directly")

    def _maybe_publish_github_wiki(self, root: Path) -> None:
        """Publish generated docs to the GitHub wiki on every run of a git checkout.

        Skipped when GH_WIKI_ENABLED is off or the root is not a git
        repository; publish failures are logged and never fail the run.
        """
        if not self._config.GH_WIKI_ENABLED:
            return
        if not read_git_head(str(root))["commit"]:
            return
        try:
            result = self.publish_github_wiki(str(root))
        except Exception:
            logger.warning("GitHub wiki publish failed", exc_info=True)
            return
        if not result.pushed and "up to date" not in result.message:
            logger.warning("%s", result.message)

    def publish_github_wiki(self, target_dir: str, dry_run: bool = False) -> WikiPublishResult:
        """Mirror the generated wiki, agent docs, and knowledge base to the GitHub wiki.

        Args:
            target_dir: Project root directory with generated outputs.
            dry_run: Render pages into GH_WIKI_DRY_RUN_DIR without git calls.

        Returns:
            WikiPublishResult with pages written and push status.
        """
        result = self._factory.gh_wiki.publish(target_dir, dry_run=dry_run)
        logger.info(result.message)
        if dry_run:
            self._write_folder_readmes(Path(target_dir).resolve())
        return result

    def _write_sidecar_outputs(
        self,
        root: Path,
        findings: List[SecurityFinding],
        analysis_v2: Optional[AnalysisResultV2] = None,
    ) -> None:
        if self._config.SARIF_ENABLED and findings:
            sarif_path = root / self._config.SARIF_OUTPUT
            sarif_content = self._factory.sarif.export(findings, root.name)
            sarif_path.write_text(sarif_content, encoding="utf-8")
            logger.info("SARIF audit written: %s", sarif_path)

        if (
            self._config.RULE_GEN_ENABLED
            and analysis_v2
            and analysis_v2.suggested_rules
        ):
            rules_dir = str(root / self._config.RULE_GEN_OUTPUT_DIR)
            written = self._factory.rule_gen.write_rules(
                analysis_v2.suggested_rules, rules_dir
            )
            if written:
                logger.info(
                    "Suggested rules: %d files in %s", written, rules_dir
                )

    def _write_folder_readmes(self, root: Path) -> None:
        """Write README.md into every generated readmenator-* folder (never fatal).

        Args:
            root: Project root directory.
        """
        if not self._config.FOLDER_README_ENABLED:
            return
        try:
            written = self._factory.folder_readme.write_all(str(root))
            if written:
                logger.debug("Folder READMEs current: %d", len(written))
        except OSError:
            logger.warning("Folder README writing skipped", exc_info=True)

    def _inject_readme_link(self, root: Path) -> None:
        if not self._config.README_INJECTION_ENABLED:
            return
        try:
            self._factory.readme_injector.inject(
                str(root), self._factory.docbranch.published_url(str(root)),
            )
        except Exception:
            logger.debug("README injection skipped", exc_info=True)

    def _inject_agent_files(self, root: Path) -> None:
        if not self._config.AGENT_INJECTION_ENABLED:
            return
        try:
            self._factory.agent_injector.inject(str(root))
        except Exception:
            logger.debug("Agent file injection skipped", exc_info=True)

    def generate_uml_code(
        self, target_dir: str, language: str, output_path: Optional[str] = None,
    ) -> str:
        nodes, edges = self._scan(target_dir)
        code = self._factory.uml.generate_code(
            nodes, self._last_edges, language,
        )
        if output_path:
            Path(output_path).write_text(code, encoding="utf-8")
            logger.info("UML code generated: %s", output_path)
        return code

    def _log_summary(
        self,
        nodes: List[Node],
        edges: List[Edge],
        root: Path,
        resolved_edges: Optional[List[Edge]] = None,
        analysis: Optional[AnalysisResult] = None,
        layer_summary: Optional[Dict[str, int]] = None,
        analysis_v2: Optional[AnalysisResultV2] = None,
        findings: Optional[List[SecurityFinding]] = None,
    ) -> None:
        total_symbols = sum(len(n.symbols) for n in nodes)
        import_edges = [e for e in edges if e.relation == "imports"]
        call_edges = [e for e in edges if e.relation == "calls"]
        inherit_edges = [e for e in edges if e.relation == "inherits"]
        logger.info(
            "Files: %d | Symbols: %d | Imports: %d",
            len(nodes), total_symbols, len(import_edges),
        )
        if call_edges:
            logger.info("Call edges: %d", len(call_edges))
        if inherit_edges:
            logger.info("Inheritance edges: %d", len(inherit_edges))
        if resolved_edges:
            logger.info("Resolved imports: %d", len(resolved_edges))
        if analysis and analysis.communities:
            logger.info("Communities detected: %d", len(analysis.communities))
        if layer_summary:
            top_layer = max(layer_summary, key=layer_summary.get)
            logger.info(
                "Layers detected: %d (dominant: %s)",
                len(layer_summary), top_layer,
            )
        if analysis_v2:
            if analysis_v2.taint and analysis_v2.taint.paths:
                logger.info("Taint paths: %d", len(analysis_v2.taint.paths))
            if analysis_v2.hotspots:
                logger.info("Hotspot files: %d", len(analysis_v2.hotspots))
            if analysis_v2.cycles:
                logger.info("Dependency cycles: %d", len(analysis_v2.cycles))
            if analysis_v2.layer_violations:
                logger.info(
                    "Layer violations: %d", len(analysis_v2.layer_violations)
                )
            if analysis_v2.suggested_rules:
                logger.info(
                    "Suggested rules: %d", len(analysis_v2.suggested_rules)
                )
        if findings:
            logger.info(self._factory.security.summary(findings))
        logger.info(
            "Knowledge base generated: %s",
            root / self._config.OUTPUT_FILENAME,
        )

    def update(self, target_dir: str, run_security: Optional[bool] = None) -> None:
        self._apply_project_config(target_dir)
        root = Path(target_dir).resolve()
        cache = FileCache(self._config, str(root))
        nodes, edges = self._scan_for_cache(root, cache)
        self._last_nodes = nodes
        self._last_edges = edges
        resolved_edges = self._resolve_imports(nodes, edges, target_dir)
        self._last_resolved_edges = resolved_edges

        cached_analysis = cache.load_analysis("analysis_v2")
        cached_findings = cache.load_analysis("security")

        file_paths: Dict[str, Path] = {n.node_id: root / n.node_id for n in nodes}
        needs_reanalysis = cache.has_changed_since_last_analysis(file_paths)

        if needs_reanalysis or cached_analysis is None:
            analysis = self._analyze_graph(nodes, edges, resolved_edges)
            analysis_v2 = self._deep_runner.run(
                nodes, edges, resolved_edges,
                self._detect_layers(nodes, edges),
                {n.node_id: "" for n in nodes},
            )
            layers = self._detect_layers(nodes, edges)
            cache.save_analysis("analysis_v2", {
                "god_nodes": [(nid, s) for nid, s in (analysis.god_nodes or [])],
                "communities": [
                    {"id": c.community_id, "label": c.label,
                     "file_ids": list(c.file_ids), "cohesion": c.cohesion, "size": c.size}
                    for c in (analysis.communities or [])
                ],
                "surprising_connections": list(analysis.surprising_connections or []),
                "suggested_questions": list(analysis.suggested_questions or []),
            })
            cache.save_analysis("layers", dict(layers))
        else:
            analysis_data = cached_analysis
            communities = [
                CommunityResult(c["id"], c["label"], set(c["file_ids"]), c["cohesion"], c["size"])
                for c in analysis_data.get("communities", [])
            ] if analysis_data.get("communities") else []
            analysis = AnalysisResult(
                god_nodes=[tuple(g) for g in analysis_data.get("god_nodes", [])],
                communities=communities,
                surprising_connections=[tuple(s) for s in analysis_data.get("surprising_connections", [])],
                suggested_questions=list(analysis_data.get("suggested_questions", [])),
                node_count=len(nodes),
                edge_count=len(edges),
            )
            analysis_v2 = None
            layers = cache.load_analysis("layers") or {}

        if run_security is None:
            run_security = self._config.SECURITY_ENABLED
        findings: List[SecurityFinding] = []
        if run_security:
            if cached_findings and not needs_reanalysis:
                findings = [
                    SecurityFinding(**f) for f in cached_findings.get("findings", [])
                ]
            else:
                findings = self._factory.security.scan(root)
                cache.save_analysis("security", {
                    "findings": [
                        {"file_path": f.file_path, "line": f.line,
                         "severity": f.severity, "rule_id": f.rule_id,
                         "description": f.description, "snippet": f.snippet,
                         "cwe": f.cwe}
                        for f in findings
                    ]
                })
            self._last_findings = findings

        update_contents = self._read_contents(root, nodes)
        content = self._factory.generator.generate(
            nodes, edges, resolved_edges, analysis,
            layers=layers, findings=findings, analysis_v2=analysis_v2,
            content_map=update_contents,
        )
        output_path = root / self._config.OUTPUT_FILENAME
        output_path.write_text(content, encoding="utf-8")
        self._maybe_write_apidocs(root, nodes, edges, resolved_edges, update_contents, analysis, layers)

        if self._config.AGENT_OUTPUT_ENABLED:
            self._factory.agent_output.generate(
                nodes, edges, resolved_edges, analysis,
                analysis_v2, findings, layers, str(root),
            )

        if self._config.WIKI_ENABLED:
            try:
                self._factory.wiki.generate(
                    nodes, edges, resolved_edges, analysis,
                    layers, findings, analysis_v2, str(root),
                )
            except Exception:
                logger.debug("Agent wiki skipped", exc_info=True)

        try:
            self._refresh_explorers(root, nodes, edges, resolved_edges, analysis, layers, findings)
        except Exception:
            logger.debug("Explorer refresh skipped", exc_info=True)

        self._write_viewer_config(root)
        self._write_folder_readmes(root)
        self._inject_readme_link(root)
        self._inject_agent_files(root)
        total_symbols = sum(len(n.symbols) for n in nodes)
        logger.info(
            "Knowledge base updated: %s", output_path,
        )
        logger.info(
            "Files: %d | Symbols: %d | Imports: %d",
            len(nodes), total_symbols, len(edges),
        )

    def _scan_for_cache(
        self, root: Path, cache: FileCache
    ) -> Tuple[List[Node], List[Edge]]:
        cached_hashes = cache.load()
        if not cached_hashes:
            return self._factory.scanner.scan(root)

        nodes, edges = self._factory.scanner.scan(root)
        current_ids = {n.node_id for n in nodes}
        cache.prune_deleted(current_ids)

        file_paths: Dict[str, Path] = {n.node_id: root / n.node_id for n in nodes}
        new_hashes = cache.compute_hashes(file_paths)
        if new_hashes:
            cache.save(new_hashes)

        return nodes, edges

    def query(self, target_dir: str, question: str) -> str:
        nodes, edges = self._scan(target_dir)
        engine = QueryEngine(nodes, edges, self._last_resolved_edges)
        return engine.query(question)

    def explain(self, target_dir: str, symbol_name: str) -> str:
        nodes, edges = self._scan(target_dir)
        engine = QueryEngine(nodes, edges, self._last_resolved_edges)
        result = engine.explain(symbol_name)
        if result is None:
            return (
                f"Symbol '{symbol_name}' not found in the knowledge base. "
                f"Scanned {len(nodes)} files with "
                f"{sum(len(n.symbols) for n in nodes)} total symbols."
            )
        return result

    def find_path(self, target_dir: str, symbol_a: str, symbol_b: str) -> str:
        nodes, edges = self._scan(target_dir)
        engine = QueryEngine(nodes, edges, self._last_resolved_edges)
        result = engine.find_path(symbol_a, symbol_b)
        if result is None:
            return (
                f"Could not find a dependency path between '{symbol_a}' "
                f"and '{symbol_b}'. They may be in disconnected components "
                f"or one of the symbols does not exist."
            )
        path_str = " --imports--> ".join(result)
        return f"Dependency path: {path_str}"

    def summary(self, target_dir: str) -> str:
        nodes, edges = self._scan(target_dir)
        engine = QueryEngine(nodes, edges, self._last_resolved_edges)
        return engine.summary()

    def rank_query(
        self, target_dir: str, query: str, top_n: Optional[int] = None
    ) -> RankedResult:
        """Run a ranked query against the knowledge graph.

        Uses Personalized PageRank seeded from query terms to produce
        a relevance-ranked list of files with score decomposition.

        Args:
            target_dir: Project root directory.
            query: Free-text query.
            top_n: Number of results.

        Returns:
            A RankedResult with scored items.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved_edges = self._last_resolved_edges

        self._factory.build_typed_graph(nodes, edges, resolved_edges)
        typed_graph = self._factory.last_typed_graph
        if typed_graph is None:
            typed_graph = self._factory.build_typed_graph(nodes, edges, resolved_edges)

        ranker = self._factory.make_ranker(typed_graph)
        engine = QueryEngine(
            nodes, edges, resolved_edges, ranker=ranker,
        )
        return engine.ranked_query(query, top_n=top_n)

    def rebuild(self, target_dir: str, run_security: Optional[bool] = None) -> None:
        """Rebuild every output while reporting overall progress from 0 to 100%.

        Args:
            target_dir: Project root directory.
            run_security: Force security scan on or off (None = Config default).
        """
        with ProgressReporter(self._config) as progress:
            self.run(target_dir, run_security=run_security, progress=progress)

    def analyze(self, target_dir: str) -> AnalysisResult:
        nodes, edges = self._scan(target_dir)
        return self._analyze_graph(nodes, edges, self._last_resolved_edges)

    def export_json(self, target_dir: str, output_path: Optional[str] = None) -> str:
        nodes, edges = self._scan(target_dir)
        analysis = self._analyze_graph(nodes, edges, self._last_resolved_edges)
        concepts = self._factory.concepts.extract(
            nodes, edges, self._last_resolved_edges
        )
        data = self._factory.exporter.to_json(
            nodes, edges, self._last_resolved_edges, analysis,
            None, concepts,
        )
        if output_path is None:
            root = Path(target_dir).resolve()
            output_path = str(root / "graph.json")
        Path(output_path).write_text(data, encoding="utf-8")
        logger.info("Graph JSON exported: %s", output_path)
        return data

    def export_html(self, target_dir: str, output_path: Optional[str] = None) -> str:
        nodes, edges = self._scan(target_dir)
        analysis = self._analyze_graph(nodes, edges, self._last_resolved_edges)
        data = self._factory.exporter.to_html(nodes, edges, self._last_resolved_edges, analysis)
        if output_path is None:
            root = Path(target_dir).resolve()
            output_path = str(root / "graph.html")
        Path(output_path).write_text(data, encoding="utf-8")
        logger.info("Graph HTML exported: %s", output_path)
        return data

    def export_svg(self, target_dir: str, output_path: Optional[str] = None) -> str:
        nodes, edges = self._scan(target_dir)
        analysis = self._analyze_graph(nodes, edges, self._last_resolved_edges)
        data = self._factory.exporter.to_svg(nodes, edges, self._last_resolved_edges, analysis)
        if output_path is None:
            root = Path(target_dir).resolve()
            output_path = str(root / "graph.svg")
        Path(output_path).write_text(data, encoding="utf-8")
        logger.info("Graph SVG exported: %s", output_path)
        return data

    def export(self, target_dir: str) -> None:
        self.export_json(target_dir)
        self.export_html(target_dir)
        self.export_svg(target_dir)
        if self._config.FORCEGRAPH_ENABLED:
            self.export_forcegraph(target_dir)

    def _forcegraph_dest(self, target_dir: str, output_path: Optional[str] = None) -> Path:
        """Resolve the force-graph HTML destination inside the maps directory.

        Args:
            target_dir: Project root directory.
            output_path: Optional explicit output file path override.

        Returns:
            Destination path for the explorer HTML file.
        """
        if output_path is not None:
            out = Path(output_path)
            return out if out.is_absolute() else Path(target_dir).resolve() / out
        return Path(target_dir).resolve() / self._config.DIAGRAM_OUTPUT_DIR / self._config.FORCEGRAPH_OUTPUT

    def _write_forcegraph(
        self,
        dest: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        layers: Dict[str, str],
        findings: List[SecurityFinding],
        home_href: Optional[str] = "index.html",
        content_map: Optional[Dict[str, str]] = None,
    ) -> Optional[Dict[str, object]]:
        """Render the explorer payload and write HTML plus vendor engine.

        The edge bundle explorer (BUNDLEGRAPH_OUTPUT) is written beside it
        from the same payload when BUNDLEGRAPH_ENABLED is set.

        Args:
            dest: Destination HTML file path.
            nodes: Scanned file nodes.
            edges: Import edges.
            resolved: Optional resolved-import edges.
            analysis: Optional community analysis.
            layers: File-to-layer mapping.
            findings: Security findings.
            home_href: Gallery link relative to the page.
            content_map: Optional file contents for the source viewer.

        Returns:
            Node and edge counts plus thumbnails (and a "bundle" entry when
            the bundle page was written), or None when the write fails.
        """
        try:
            from readmenator._project_config import display_name

            renderer = self._factory.forcegraph
            inputs = (self._config, nodes, edges, resolved, analysis, layers, findings, content_map)
            payload = shared(
                "force_payload", inputs,
                lambda: renderer.build_payload(nodes, edges, resolved, analysis, layers, findings, content_map),
            )
            analytics = shared(
                "analytics", inputs,
                lambda: self._factory.analytics.build(nodes, edges, resolved, analysis, findings, layers),
            )
            brand = display_name(self._config, "")
            renderer.write(
                str(dest), payload, analytics, home_href=home_href,
                title=f"{brand} Force Graph" if brand else "Force Graph",
            )
            logger.info("Force-graph explorer: %s", dest)
            counts: Dict[str, object] = {"nodes": len(payload["nodes"]), "edges": len(payload["edges"]),
                                         "thumb": shared("force_thumb", (self._config, payload),
                                                         lambda: renderer.thumbnail_svg(payload))}
            session = current_session()
            if session is not None:
                session.mark(f"forcegraph:{dest}")
        except Exception:
            logger.debug("Force-graph explorer skipped", exc_info=True)
            return None
        bundle = self._write_bundlegraph(dest.parent / self._config.BUNDLEGRAPH_OUTPUT, payload,
                                         home_href, dest.name)
        if bundle:
            counts["bundle"] = bundle
        return counts

    def _write_bundlegraph(
        self,
        dest: Path,
        force_payload: Dict[str, list],
        home_href: Optional[str],
        explorer_href: Optional[str],
    ) -> Optional[Dict[str, object]]:
        """Write the edge bundle explorer page from a force-graph payload.

        Args:
            dest: Destination HTML file path.
            force_payload: Payload from ForceGraphRenderer.build_payload.
            home_href: Gallery link relative to the page.
            explorer_href: Force-graph explorer link relative to the page.

        Returns:
            File, edge and community counts plus a thumbnail, or None when
            disabled or the write fails.
        """
        if not self._config.BUNDLEGRAPH_ENABLED:
            return None
        try:
            from readmenator._project_config import display_name

            renderer = self._factory.bundlegraph
            brand = display_name(self._config, "")
            renderer.write(
                str(dest), force_payload, home_href=home_href, explorer_href=explorer_href,
                title=f"{brand} Edge Bundles" if brand else "Edge Bundles",
            )
            bundle = shared("bundle_payload", (self._config, force_payload),
                            lambda: renderer.build_payload(force_payload))
            logger.info("Edge bundle explorer: %s", dest)
            communities = sum(1 for group in bundle["groups"] if group["k"] != UNASSIGNED_KEY)
            return {"files": len(bundle["nodes"]), "edges": len(bundle["edges"]),
                    "groups": communities, "thumb": shared("bundle_thumb", (self._config, force_payload),
                                    lambda: renderer.thumbnail_svg(force_payload))}
        except Exception:
            logger.debug("Edge bundle explorer skipped", exc_info=True)
            return None

    def _explorer_cards(
        self,
        dest: Path,
        href: str,
        home_href: str,
        nodes: List[Node],
        edges: List[Edge],
        resolved: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        layers: Dict[str, str],
        findings: List[SecurityFinding],
        content_map: Optional[Dict[str, str]] = None,
        project_root: Optional[str] = None,
        gallery_dir: Optional[Path] = None,
    ) -> List[Dict[str, str]]:
        """Write the explorer pages and return their gallery cards.

        Args:
            dest: Destination HTML path of the force-graph explorer.
            href: Force-graph card link relative to the gallery index.
            home_href: Gallery link relative to the explorer pages.
            nodes: Scanned file nodes.
            edges: Import edges.
            resolved: Resolved-import edges.
            analysis: Community analysis.
            layers: File-to-layer mapping.
            findings: Security findings.
            content_map: Optional file contents for the source viewer.
            project_root: Optional project root for the Component output.
            gallery_dir: Directory holding the gallery index.

        Returns:
            Force-graph card plus the edge bundle and Component cards
            when written; empty when the explorer write fails.
        """
        counts = self._write_forcegraph(dest, nodes, edges, resolved, analysis, layers, findings, home_href, content_map)
        if not counts:
            return []
        cards = [{
            "kind": "forcegraph",
            "title": "Force Graph Explorer",
            "href": href,
            "description": "Every file, community, layer and external in 2D or 3D: clickable nodes and edges, "
                           "upstream and downstream reach, path finder, color by community, layer or language, "
                           "and lenses for import cycles, files nothing imports, and hubs.",
            "meta": f"{counts['nodes']} nodes | {counts['edges']} edges",
            "thumb": str(counts.get("thumb", "")),
        }]
        bundle = counts.get("bundle")
        if isinstance(bundle, dict):
            prefix = href.rpartition("/")[0]
            cards.append({
                "kind": "bundle",
                "title": "Edge Bundle Explorer",
                "href": (prefix + "/" if prefix else "") + self._config.BUNDLEGRAPH_OUTPUT,
                "description": "Hierarchical edge bundling on a circle or a 3D sphere of community caps: "
                               "every import routed through its community, thick bundles mark the seams "
                               "between subsystems, live bundling strength, crossing-only filter.",
                "meta": f"{bundle['files']} files | {bundle['edges']} wires | {bundle['groups']} communities",
                "thumb": str(bundle.get("thumb", "")),
            })
        boarding = self._write_components_card(
            dest.parent, nodes, edges, resolved, analysis, content_map, project_root,
            gallery_dir,
        )
        if boarding is not None:
            cards.append(boarding)
        flows = self._write_flows_card(dest.parent, nodes, edges, resolved, analysis, layers, content_map)
        if flows is not None:
            cards.insert(0, flows)
        return cards

    def _write_components_card(
        self,
        maps_dir: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        content_map: Optional[Dict[str, str]],
        project_root: Optional[str],
        gallery_dir: Optional[Path] = None,
    ) -> Optional[Dict[str, str]]:
        """Write the Component diagram page and return its gallery card.

        Args:
            maps_dir: Directory receiving the site-local page copy.
            nodes: Scanned file nodes.
            edges: Import edges.
            resolved: Resolved-import edges.
            analysis: Community analysis.
            content_map: Optional file contents for call-site lines.
            project_root: Optional project root for the Component output.
            gallery_dir: Directory holding the gallery index (card hrefs
                are relative to it); defaults to maps_dir.

        Returns:
            Gallery card fields, or None when disabled or the write fails.
        """
        if not self._config.COMPONENTS_ENABLED:
            try:
                stale = maps_dir / "components.html"
                if stale.is_file():
                    stale.unlink()
            except OSError:
                pass
            return None
        try:
            root = Path(project_root) if project_root else maps_dir.parent
            out_dir = root / self._config.COMPONENTS_OUTPUT_DIR
            builder = self._factory.components
            document = self._write_components(out_dir, root, nodes, edges, resolved, analysis, content_map)
            # Site-local copy beside the gallery maps: the canonical page
            # lives outside the site, and a ../.. href would escape a
            # subpath deployment (GitHub project Pages), so the gallery
            # links to this copy instead. Fully self-contained.
            site_page = maps_dir / "components.html"
            site_page.write_text(
                builder.render_page(
                    document, home_href="index.html", link_files=False
                ),
                encoding="utf-8",
            )
            gallery = Path(gallery_dir) if gallery_dir else maps_dir
            try:
                href = os.path.relpath(site_page, gallery).replace(os.sep, "/")
            except (OSError, ValueError):
                href = site_page.name
            return {
                "kind": "components",
                "title": "Component Diagrams",
                "href": href,
                "description": "Component architecture map: layered "
                               "left-to-right diagram with labeled relations, hover descriptions, "
                               "click-to-component, sub-component expansion, and the analysis.json "
                               "with method-level call evidence. No LLM needed.",
                "meta": f"{len(document['components'])} components | "
                        f"{len(document['components_relations'])} relations",
                "thumb": builder.thumbnail_svg(
                    document["components"], document["components_relations"]
                ),
            }
        except Exception:
            logger.debug("Component card skipped", exc_info=True)
            return None

    def _component_document(
        self,
        root: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        content_map: Optional[Dict[str, str]],
    ) -> Dict[str, object]:
        """Build the component analysis document, shared within a build session."""
        return shared(
            "components", (self._config, str(root), nodes, edges, resolved, analysis, content_map),
            lambda: self._factory.components.build(nodes, edges, resolved, analysis, str(root), content_map),
        )

    def _write_components(
        self,
        out_dir: Path,
        root: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        content_map: Optional[Dict[str, str]],
    ) -> Dict[str, object]:
        """Write the component tree unless this build session already did.

        Args:
            out_dir: Component output directory.
            root: Project root directory.
            nodes: Scanned file nodes.
            edges: Import edges.
            resolved: Resolved-import edges.
            analysis: Community analysis.
            content_map: File contents for call-site lines.

        Returns:
            The component analysis document.
        """
        document = self._component_document(root, nodes, edges, resolved, analysis, content_map)
        session = current_session()
        step = f"components:{out_dir}"
        if session is None or not session.is_done(step):
            self._factory.components.write(document, out_dir, str(root))
            if session is not None:
                session.mark(step)
        return document

    def export_forcegraph(self, target_dir: str, output_path: Optional[str] = None) -> str:
        """Export the force-graph explorer HTML document.

        Args:
            target_dir: Project root directory.
            output_path: Optional explicit output file path.

        Returns:
            Output path of the written HTML file.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._factory.security.scan(Path(target_dir).resolve()) if self._config.SECURITY_ENABLED else []
        dest = self._forcegraph_dest(target_dir, output_path)
        self._write_forcegraph(dest, nodes, edges, resolved, analysis, layers, findings, "index.html", content_map)
        return str(dest)

    def export_bundlegraph(self, target_dir: str, output_path: Optional[str] = None) -> str:
        """Export the edge bundle explorer HTML document (circle and sphere views).

        Args:
            target_dir: Project root directory.
            output_path: Optional explicit output file path.

        Returns:
            Output path of the written HTML file.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._factory.security.scan(Path(target_dir).resolve()) if self._config.SECURITY_ENABLED else []
        root = Path(target_dir).resolve()
        if output_path is None:
            dest = root / self._config.DIAGRAM_OUTPUT_DIR / self._config.BUNDLEGRAPH_OUTPUT
        else:
            dest = Path(output_path) if Path(output_path).is_absolute() else root / output_path
        payload = self._factory.forcegraph.build_payload(nodes, edges, resolved, analysis, layers, findings, content_map)
        explorer = self._config.FORCEGRAPH_OUTPUT if self._config.FORCEGRAPH_ENABLED else None
        self._factory.bundlegraph.write(str(dest), payload, home_href="index.html", explorer_href=explorer)
        logger.info("Edge bundle explorer: %s", dest)
        return str(dest)

    def export_components(self, target_dir: str, output_dir: Optional[str] = None) -> Dict[str, str]:
        """Export component diagrams (analysis.json + graph LR markdown + index.html).

        Args:
            target_dir: Project root directory.
            output_dir: Destination directory override.

        Returns:
            Mapping of page identifier to written file path.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        root = Path(target_dir).resolve()
        dest = Path(output_dir) if output_dir else root / self._config.COMPONENTS_OUTPUT_DIR
        if not dest.is_absolute():
            dest = root / dest
        document = self._component_document(root, nodes, edges, resolved, analysis, content_map)
        written = self._factory.components.write(document, dest, str(root))
        logger.info(
            "Component diagrams: %d components, %d relations in %s",
            len(document["components"]), len(document["components_relations"]), dest,
        )
        self._write_folder_readmes(root)
        return written

    def _maybe_write_apidocs(
        self,
        root: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved_edges: Optional[List[Edge]],
        content_map: Optional[Dict[str, str]],
        analysis: Optional[AnalysisResult] = None,
        layers: Optional[Dict[str, str]] = None,
    ) -> Optional[ApiReference]:
        """Build and write the API reference when APIDOCS_ENABLED is set.

        Failures are logged and never fail the knowledge base run.

        Returns:
            The written reference, or None when disabled or skipped.
        """
        if not self._config.APIDOCS_ENABLED:
            return None
        try:
            reference = self._factory.apidocs.build(nodes, edges, resolved_edges, content_map)
            architecture = self._architecture_markdown(nodes, edges, resolved_edges, content_map, analysis, layers)
            graphs = self._flow_graphs(nodes, edges, resolved_edges, content_map, analysis, layers)
            self._factory.apidocs_writer.write(
                reference, str(root), architecture_markdown=architecture, flow_graphs=graphs,
            )
        except Exception:
            logger.warning("API reference skipped", exc_info=True)
            return None
        return reference

    def _architecture_markdown(
        self,
        nodes: List[Node],
        edges: List[Edge],
        resolved_edges: Optional[List[Edge]],
        content_map: Optional[Dict[str, str]],
        analysis: Optional[AnalysisResult],
        layers: Optional[Dict[str, str]],
    ) -> str:
        """Render the architecture overview and execution flows as Markdown."""
        lines: List[str] = []
        if self._config.ARCH_DIAGRAM_ENABLED:
            lines.extend(render_architecture_section(
                self._config, nodes, resolved_edges, analysis, layers if layers is not None else self._detect_layers(nodes, edges),
            ))
        if self._config.FLOW_ENABLED:
            lines.extend(render_flows_section(self._config, nodes, edges, resolved_edges, content_map))
        return "\n".join(lines)

    def _flow_graphs(
        self,
        nodes: List[Node],
        edges: List[Edge],
        resolved_edges: Optional[List[Edge]],
        content_map: Optional[Dict[str, str]],
        analysis: Optional[AnalysisResult],
        layers: Optional[Dict[str, str]],
    ) -> List[FlowGraph]:
        """Build and lay out the architecture and execution-flow diagrams."""
        found = layers if layers is not None else self._detect_layers(nodes, edges)
        return shared(
            "flow_graphs", (self._config, nodes, edges, resolved_edges, content_map, analysis, found),
            lambda: build_flow_graphs(self._config, nodes, edges, resolved_edges, content_map, analysis, found),
        )

    def _write_flows_card(
        self,
        maps_dir: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        layers: Optional[Dict[str, str]],
        content_map: Optional[Dict[str, str]],
    ) -> Optional[Dict[str, str]]:
        """Write FLOWS_OUTPUT beside the gallery and return its featured card.

        Returns:
            Gallery card, or None when disabled, empty, or the write fails.
        """
        if not (self._config.ARCH_DIAGRAM_ENABLED or self._config.FLOW_ENABLED):
            return None
        try:
            graphs = self._flow_graphs(nodes, edges, resolved, content_map, analysis, layers)
            if not graphs:
                return None
            maps_dir.mkdir(parents=True, exist_ok=True)
            target = maps_dir / self._config.FLOWS_OUTPUT
            if target.is_symlink():
                return None
            target.write_text(render_flows_page(graphs, Path(maps_dir).resolve().parent.name, config=self._config), encoding="utf-8")
        except Exception:
            logger.warning("Architecture and flow page skipped", exc_info=True)
            return None
        arch = next((g for g in graphs if g.kind == "architecture"), graphs[0])
        flows = [g for g in graphs if g.kind != "architecture"]
        logger.info("Architecture and flow diagrams: %s", target)
        return {
            "kind": "flows",
            "title": "Architecture and Execution Flows",
            "href": self._config.FLOWS_OUTPUT,
            "description": "Tiered architecture (upward dependencies that break the layering in red) plus, "
                           "for every entry point, a control-flow chart, the call tree in real call order and "
                           "the cross-file sequence. Zoomable, every box opens its signature and docs.",
            "meta": f"{len(arch.nodes)} components | {len(flows)} flow diagrams",
            "thumb": flow_thumbnail_svg(arch, self._config.FORCEGRAPH_THUMB_WIDTH, self._config.FORCEGRAPH_THUMB_HEIGHT),
        }

    def build_api_reference(self, target_dir: str) -> ApiReference:
        """Scan *target_dir* and build its API reference without writing it.

        Args:
            target_dir: Project root directory.

        Returns:
            The deterministic API reference.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        return self._factory.apidocs.build(nodes, edges, self._last_resolved_edges, content_map)

    def export_apidocs(self, target_dir: str) -> Dict[str, str]:
        """Generate the API reference tree (Markdown, api.json, index.html).

        Args:
            target_dir: Project root directory.

        Returns:
            Mapping of relative output path to written file path.
        """
        root = Path(target_dir).resolve()
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        reference = self._factory.apidocs.build(nodes, edges, resolved, content_map)
        analysis = self._analyze_graph(nodes, edges, resolved)
        architecture = self._architecture_markdown(nodes, edges, resolved, content_map, analysis, None)
        graphs = self._flow_graphs(nodes, edges, resolved, content_map, analysis, None)
        written = self._factory.apidocs_writer.write(
            reference, str(root), architecture_markdown=architecture, flow_graphs=graphs,
        )
        self._write_folder_readmes(root)
        return written

    def export_flows(self, target_dir: str) -> str:
        """Write the standalone interactive architecture and flow page into the maps directory.

        Args:
            target_dir: Project root directory.

        Returns:
            Written file path.
        """
        root = Path(target_dir).resolve()
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        dest = root / self._config.DIAGRAM_OUTPUT_DIR
        card = self._write_flows_card(dest, nodes, edges, resolved, analysis, None, content_map)
        return str(dest / self._config.FLOWS_OUTPUT) if card else ""

    def explorer_state(self, target_dir: str):
        """Build explorer state for the local HTTP server.

        Args:
            target_dir: Project root directory.

        Returns:
            Precomputed explorer state with graph and analytics.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._factory.security.scan(Path(target_dir).resolve()) if self._config.SECURITY_ENABLED else []
        return build_state(self._config, nodes, edges, resolved, analysis, findings, layers, content_map)

    def serve_explorer(self, target_dir: str, open_browser: bool = False) -> str:
        """Serve the local explorer UI until interrupted.

        Args:
            target_dir: Project root directory.
            open_browser: Open the URL in a browser when True.

        Returns:
            Base URL of the running server.
        """
        state = self.explorer_state(target_dir)
        return _serve_explorer(state, host=self._config.EXPLORER_HOST, port=self._config.EXPLORER_PORT, open_browser=open_browser)

    def analytics(self, target_dir: str) -> dict:
        """Compute the corpus analytics payload.

        Args:
            target_dir: Project root directory.

        Returns:
            Analytics dictionary with funnel and distributions.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._factory.security.scan(Path(target_dir).resolve()) if self._config.SECURITY_ENABLED else []
        hotspots = self._factory.hotspots.analyze_hotspots(nodes, edges, resolved)
        return self._factory.analytics.build(nodes, edges, resolved, analysis, findings, layers, None, hotspots)

    def scan_texts(self, target_dir: str) -> dict:
        """Build scan-text blobs for every file in the project.

        Args:
            target_dir: Project root directory.

        Returns:
            Mapping of file identifier to scan-text blob.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        return self._factory.scantext.build_corpus(nodes, content_map, edges)

    def near(self, target_dir: str, query: str, top_k: int = 0) -> list:
        """Find semantically similar files for a query file or text.

        Args:
            target_dir: Project root directory.
            query: File identifier or free text to compare.
            top_k: Maximum neighbors to return.

        Returns:
            Neighbor list sorted by descending similarity.
        """
        corpus = self.scan_texts(target_dir)
        return self._factory.embedder.near_jaccard(query, corpus, top_k=top_k)

    def audit_provenance(self, target_dir: str) -> list:
        """Audit security findings by evidence provenance.

        Args:
            target_dir: Project root directory.

        Returns:
            Provenance findings sorted by severity.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        findings = self._factory.security.scan(Path(target_dir).resolve())
        exclusions = self._factory.exclusions
        exclusions.load(Path(target_dir).resolve())
        findings = exclusions.filter_findings(findings)
        content_by_path = {node.node_id: content_map.get(node.node_id, "") for node in nodes}
        void = {node.label: content_map.get(node.node_id, "") for node in nodes}
        merged = dict(content_map)
        merged.update(content_by_path)
        merged.update(void)
        for finding in findings:
            merged.setdefault(finding.file_path, "")
        return self._factory.provenance.audit(findings, merged)

    def validate_yaralite(self, target_dir: str) -> dict:
        """Validate the project YARA-lite rules file.

        Args:
            target_dir: Project root directory.

        Returns:
            Validation payload with rule counts and errors.
        """
        candidate = Path(target_dir).resolve() / self._config.YARALITE_RULES_FILE
        if not candidate.is_file():
            return {"valid": False, "rule_count": 0, "rules": [], "tiers": {}, "errors": ["no rules file"]}
        return validate_yaralite_rules(candidate.read_text(encoding="utf-8"))

    def export_graphml(self, target_dir: str, output_path: Optional[str] = None) -> str:
        nodes, edges = self._scan(target_dir)
        analysis = self._analyze_graph(nodes, edges, self._last_resolved_edges)
        data = self._factory.exporter.to_graphml(nodes, edges, self._last_resolved_edges, analysis)
        if output_path is None:
            root = Path(target_dir).resolve()
            output_path = str(root / "graph.graphml")
        Path(output_path).write_text(data, encoding="utf-8")
        logger.info("GraphML exported: %s", output_path)
        return data

    def export_cypher(self, target_dir: str, output_path: Optional[str] = None) -> str:
        nodes, edges = self._scan(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        findings = self._last_findings or []
        concepts = self._factory.concepts.extract(nodes, edges, resolved)
        data = self._factory.exporter.to_cypher(
            nodes, edges, resolved, analysis, findings, concepts
        )
        if output_path is None:
            root = Path(target_dir).resolve()
            output_path = str(root / "graph.cypher")
        Path(output_path).write_text(data, encoding="utf-8")
        logger.info("Cypher exported: %s", output_path)
        return data

    def export_obsidian(self, target_dir: str, output_dir: Optional[str] = None) -> int:
        nodes, edges = self._scan(target_dir)
        analysis = self._analyze_graph(nodes, edges, self._last_resolved_edges)
        concepts = self._factory.concepts.extract(
            nodes, edges, self._last_resolved_edges
        )
        if output_dir is None:
            root = Path(target_dir).resolve()
            output_dir = str(root / "obsidian")
        written = self._factory.exporter.to_obsidian(
            nodes, edges, output_dir, analysis, concepts
        )
        logger.info("Obsidian vault: %d notes in %s", written, output_dir)
        return written

    def export_wiki(self, target_dir: str, output_dir: Optional[str] = None) -> str:
        """Generate the navigable agent wiki for the target project.

        Args:
            target_dir: Project root directory.
            output_dir: Optional override for the wiki output directory.

        Returns:
            Path of the wiki directory that was written.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._factory.security.scan(Path(target_dir).resolve())
        analysis_v2 = self._deep_runner.run(nodes, edges, resolved, layers, content_map)
        out = self._factory.wiki.generate(
            nodes, edges, resolved, analysis, layers, findings, analysis_v2, target_dir,
        )
        if output_dir is not None:
            logger.info("Agent wiki exported: %s", out)
        self._write_folder_readmes(Path(target_dir).resolve())
        return out

    def lint_wiki(self, target_dir: str) -> List[str]:
        """Check wiki health and log reported issues.

        Args:
            target_dir: Project root directory.

        Returns:
            List of issue descriptions, empty when healthy.
        """
        issues = self._factory.wiki.lint(target_dir)
        if issues:
            logger.info("Wiki lint: %d issues", len(issues))
            for issue in issues:
                logger.info("  - %s", issue)
        else:
            logger.info("Wiki lint: healthy")
        return issues

    def export_diagrams(
        self, target_dir: str, output_dir: Optional[str] = None, full: bool = False
    ) -> Dict[str, str]:
        """Export all five interactive system maps plus a gallery index.

        Args:
            target_dir: Project root directory.
            output_dir: Destination directory for map files.
            full: True includes every file with a grown canvas, False truncates.

        Returns:
            Mapping of diagram kind to written file path.
        """
        use_full = bool(full or self._config.DIAGRAM_FULL_MODE)
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._last_findings or []
        maps = shared(
            "system_maps", (self._config, nodes, edges, resolved, layers, findings, analysis, use_full),
            lambda: self._factory.diagram_builder.build_all(
                nodes, edges, resolved, layers, findings, analysis, use_full,
            ),
        )
        root = Path(target_dir).resolve()
        dest = Path(output_dir) if output_dir else root / self._config.DIAGRAM_OUTPUT_DIR
        if not dest.is_absolute():
            dest = root / dest
        stats = self._site_stats(nodes, edges, analysis)
        flat_publisher = DocsSitePublisher(replace(self._config, DIAGRAM_MAPS_SUBDIR="."))
        extra_cards: List[Dict[str, str]] = []
        if self._config.FORCEGRAPH_ENABLED:
            force_dest = dest / self._config.FORCEGRAPH_OUTPUT
            extra_cards.extend(self._explorer_cards(force_dest, self._config.FORCEGRAPH_OUTPUT, "index.html",
                                                    nodes, edges, resolved, analysis, layers, findings, content_map,
                                                    str(root), dest))
        written = flat_publisher.publish(
            maps, root.name, str(dest), stats, self._live_renderer(),
            project_root=str(root), extra_cards=extra_cards,
        )
        for kind in sorted(maps):
            if kind not in written:
                logger.warning("Diagram %s failed validation and was skipped", kind)
        logger.info("Interactive system maps: %d files in %s", len(written), dest)
        self._write_viewer_config(Path(target_dir).resolve())
        self._write_folder_readmes(Path(target_dir).resolve())
        return written

    @staticmethod
    def _site_stats(
        nodes: List[Node], edges: List[Edge], analysis: Optional[AnalysisResult],
    ) -> Dict[str, int]:
        """Return headline counters for the gallery (imports exclude call edges)."""
        return {
            "files": len(nodes),
            "symbols": sum(len(n.symbols) for n in nodes),
            "imports": sum(1 for e in edges if e.relation == "imports"),
            "languages": len({n.language for n in nodes}),
            "communities": len(analysis.communities) if analysis else 0,
        }

    def _live_renderer(self):
        """Return the configured map renderer for published output.

        Returns:
            The vis.js renderer when enabled, else the offline renderer.
        """
        if self._config.DIAGRAM_VIS_ENABLED:
            return self._factory.vis_renderer
        return self._factory.diagram_renderer

    def export_diagram(
        self, target_dir: str, kind: str, output_path: Optional[str] = None, full: bool = False
    ) -> str:
        """Export a single interactive system map as standalone HTML.

        Args:
            target_dir: Project root directory.
            kind: Diagram kind identifier.
            output_path: Destination file path.
            full: True includes every file with a grown canvas, False truncates.

        Returns:
            Rendered HTML document that was written.
        """
        use_full = bool(full or self._config.DIAGRAM_FULL_MODE)
        nodes, edges = self._scan(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._last_findings or []
        normalized = kind if kind in self._factory.diagram_builder.supported_kinds() else "architecture"
        system_map = self._factory.diagram_builder.build(
            nodes, edges, resolved, layers, findings, analysis, normalized, use_full
        )
        receipt = self._factory.diagram_validator.validate(system_map)
        if not receipt.passed:
            logger.warning(
                "Diagram %s has %d validation errors", normalized, len(receipt.errors)
            )
        root = Path(target_dir).resolve()
        if output_path is None:
            output_path = str(root / self._config.DIAGRAM_OUTPUT_DIR / (normalized + ".html"))
        out = Path(output_path)
        if not out.is_absolute():
            out = root / out
        content = self._live_renderer().write(system_map, str(out))
        logger.info("Interactive system map exported: %s", out)
        return content

    def export_pages(
        self, target_dir: str, output_dir: Optional[str] = None, full: bool = False
    ) -> Dict[str, str]:
        """Publish all system maps plus a gallery index as a static site.

        Args:
            target_dir: Project root directory.
            output_dir: Destination directory for the static site.
            full: True includes every file with a grown canvas, False truncates.

        Returns:
            Mapping of published page identifier to written file path.
        """
        use_full = bool(full or self._config.DIAGRAM_FULL_MODE)
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._last_findings or []
        maps = shared(
            "system_maps", (self._config, nodes, edges, resolved, layers, findings, analysis, use_full),
            lambda: self._factory.diagram_builder.build_all(
                nodes, edges, resolved, layers, findings, analysis, use_full,
            ),
        )
        root = Path(target_dir).resolve()
        dest = Path(output_dir) if output_dir else root / self._config.DIAGRAM_PAGES_DIR
        if not dest.is_absolute():
            dest = root / dest
        stats = self._site_stats(nodes, edges, analysis)
        extra_cards: List[Dict[str, str]] = []
        if self._config.FORCEGRAPH_ENABLED:
            subdir = self._config.DIAGRAM_MAPS_SUBDIR.strip().strip("/") or "."
            extra_cards.extend(self._explorer_cards(
                dest / subdir / self._config.FORCEGRAPH_OUTPUT,
                f"{subdir}/{self._config.FORCEGRAPH_OUTPUT}" if subdir != "." else self._config.FORCEGRAPH_OUTPUT,
                "../index.html" if subdir != "." else "index.html",
                nodes, edges, resolved, analysis, layers, findings, content_map,
                str(root), dest,
            ))
        written = self._factory.diagram_publisher.publish(
            maps, root.name, str(dest), stats, self._live_renderer(),
            project_root=str(root), extra_cards=extra_cards,
        )
        docbranch = self._factory.docbranch
        base_url = (
            docbranch.pages_url(str(root)) if docbranch.active(str(root))
            else self._config.PROJECT_PAGES_URL.strip() or self._config.DOC_PAGES_URL.strip()
        )
        for name in self._factory.pages.write_site_files(
            str(dest), base_url, self._config.PAGES_CUSTOM_DOMAIN,
        ):
            written["pages:" + name] = str(dest / name)
        logger.info("Documentation site published: %d pages in %s", len(written), dest)
        return written


    def export_video(
        self, target_dir: str, output_path: Optional[str] = None,
    ) -> Optional[str]:
        """Render the cinematic overview video for the target project.

        Args:
            target_dir: Project root directory.
            output_path: Destination mp4 path.

        Returns:
            Written file path, or None when video is disabled or skipped.
        """
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._factory.security.scan(Path(target_dir).resolve())
        analysis_v2 = self._deep_runner.run(nodes, edges, resolved, layers, content_map)
        root = Path(target_dir).resolve()
        return self._maybe_export_video(
            root, nodes, edges, resolved, analysis,
            layers, findings, analysis_v2, content_map, output_path, reuse=False,
        )

    @staticmethod
    def _video_is_current(video: Path, state: Path, fingerprint: str) -> bool:
        """Return whether *video* is the untouched render of *fingerprint*.

        Args:
            video: Existing video path.
            state: Cache record written after the last render.
            fingerprint: Fingerprint of the current scene payload.

        Returns:
            True when both the payload and the file on disk still match.
        """
        try:
            record = json.loads(state.read_text(encoding="utf-8"))
            return (record.get("fingerprint") == fingerprint
                    and video.is_file() and record.get("size") == video.stat().st_size)
        except (OSError, ValueError, AttributeError):
            return False

    @staticmethod
    def _record_video(video: Path, state: Path, fingerprint: str) -> None:
        """Remember which payload *video* was rendered from (never fatal).

        Args:
            video: Rendered video path.
            state: Cache record to write.
            fingerprint: Fingerprint of the rendered payload.
        """
        if state.is_symlink():
            return
        try:
            state.parent.mkdir(parents=True, exist_ok=True)
            record = {"fingerprint": fingerprint, "size": video.stat().st_size}
            state.write_text(json.dumps(record, sort_keys=True) + "\n", encoding="utf-8")
        except OSError:
            logger.debug("Video state not recorded", exc_info=True)

    def _maybe_export_video(
        self,
        root: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved_edges: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        layers: Optional[Dict[str, str]],
        findings: Optional[List[SecurityFinding]],
        analysis_v2: Optional[AnalysisResultV2],
        content_map: Optional[Dict[str, str]] = None,
        output_path: Optional[str] = None,
        reuse: bool = True,
    ) -> Optional[str]:
        """Render video when enabled, skipping gracefully without deps.

        With *reuse* an existing video whose fingerprint still matches the
        project is kept instead of rendering the same frames again.
        """
        if not self._config.VIDEO_ENABLED:
            return None
        try:
            from readmenator._video import dependencies_available
        except ImportError:
            logger.debug("Video skipped: _video module unavailable")
            return None
        if not dependencies_available():
            logger.info("Video skipped: PIL or ffmpeg not available")
            return None
        try:
            out = Path(output_path) if output_path else root / self._config.VIDEO_OUTPUT
            if not out.is_absolute():
                out = root / out
            data = self._factory.video.collect(
                nodes, edges, resolved_edges, analysis, layers,
                findings or [], analysis_v2, root.name, content_map or {},
                project_root=str(root),
            )
            state = root / self._config.CACHE_DIR / self._config.VIDEO_STATE_FILENAME
            fingerprint = self._factory.video.fingerprint(data)
            if reuse and self._config.VIDEO_REUSE_UNCHANGED and self._video_is_current(out, state, fingerprint):
                logger.info("Overview video unchanged, reusing %s", out)
                return str(out)
            written = self._factory.video.render(data, str(out))
            self._record_video(out, state, fingerprint)
            logger.info("Overview video: %s", written)
            return written
        except Exception:
            logger.debug("Overview video skipped", exc_info=True)
            return None

    def _read_contents(self, root: Path, nodes: List[Node]) -> Dict[str, str]:
        """Re-read scanned file contents, skipping symlinks and oversized files.

        Args:
            root: Project root directory.
            nodes: Scanned file nodes.

        Returns:
            Mapping of file id to text content.
        """
        content_map: Dict[str, str] = {}
        max_bytes = int(self._config.MAX_FILE_SIZE_MB * 1024 * 1024)
        for node in nodes:
            path = root / node.node_id
            try:
                if not path.is_file() or path.is_symlink():
                    continue
                if max_bytes and path.stat().st_size > max_bytes:
                    continue
                content_map[node.node_id] = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
        return content_map

    def _refresh_explorers(
        self,
        root: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved_edges: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        layers: Dict[str, str],
        findings: List[SecurityFinding],
    ) -> Optional[str]:
        """Refresh the force-graph and bundle explorers after an update.

        The incremental update path previously left the explorer pages
        stale, so files added after the last full run had no embedded
        source. Contents are re-read here (skipping symlinks and files
        over MAX_FILE_SIZE_MB) so the View drawer works after update.

        Args:
            root: Project root directory (HTML lands in the maps directory).
            nodes: Scanned file nodes.
            edges: Import edges.
            resolved_edges: Optional resolved-import edges.
            analysis: Optional community analysis.
            layers: File-to-layer mapping.
            findings: Security findings.

        Returns:
            Output path string, or None when disabled or skipped.
        """
        if not self._config.FORCEGRAPH_ENABLED:
            return None
        if self._config.PRIVACY_MODE or not self._config.SOURCEVIEW_ENABLED:
            content_map: Optional[Dict[str, str]] = None
        else:
            content_map = self._read_contents(root, nodes)
        dest = self._forcegraph_dest(str(root))
        counts = self._write_forcegraph(dest, nodes, edges, resolved_edges, analysis, layers or {}, findings or [], "index.html", content_map)
        return str(dest) if counts else None

    def _maybe_export_forcegraph(
        self,
        root: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved_edges: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        layers: Optional[Dict[str, str]],
        findings: Optional[List[SecurityFinding]],
        content_map: Optional[Dict[str, str]] = None,
    ) -> Optional[str]:
        """Write the force-graph explorer HTML when enabled.

        Args:
            root: Project root directory (HTML lands in the maps directory).
            nodes: Scanned file nodes.
            edges: Import edges.
            resolved_edges: Optional resolved-import edges.
            analysis: Optional community analysis.
            layers: Optional file-to-layer mapping.
            findings: Optional security findings.
            content_map: Optional file contents for the source viewer.

        Returns:
            Output path string, or None when disabled or skipped.
        """
        if not self._config.FORCEGRAPH_ENABLED:
            return None
        dest = self._forcegraph_dest(str(root))
        session = current_session()
        if session is not None and session.is_done(f"forcegraph:{dest}"):
            return str(dest)
        counts = self._write_forcegraph(dest, nodes, edges, resolved_edges, analysis, layers or {}, findings or [], "index.html", content_map)
        return str(dest) if counts else None

    def _maybe_write_graphrag(
        self,
        root: Path,
        nodes: List[Node],
        edges: List[Edge],
        resolved_edges: Optional[List[Edge]],
        analysis: Optional[AnalysisResult],
        layers: Optional[Dict[str, str]],
        findings: Optional[List[SecurityFinding]],
        analysis_v2: Optional[AnalysisResultV2],
        content_map: Optional[Dict[str, str]],
    ) -> Optional[GraphRagIndex]:
        """Build and persist the GraphRAG index when GRAPHRAG_ENABLED is set.

        Failures are logged and never fail the knowledge base run.

        Returns:
            The written index, or None when disabled or skipped.
        """
        if not self._config.GRAPHRAG_ENABLED:
            return None
        try:
            index = self._factory.graphrag.build(
                nodes, edges, resolved_edges, analysis, layers, findings,
                analysis_v2, None, content_map, self._memory_notes(root),
            )
            self._factory.graphrag_store.write(index, str(root))
        except Exception:
            logger.warning("GraphRAG index skipped", exc_info=True)
            return None
        logger.info(
            "GraphRAG index: %s entities, %s relationships, %s reports",
            index.meta.get("entities"), index.meta.get("relationships"), len(index.communities),
        )
        return index

    def _memory_notes(self, root: Path) -> List[Tuple[str, str, str]]:
        """Session-log notes from MEMORY.md as (date, kind, text) triples.

        Write-time semantic seeds (``| sem:``) are appended to the text so
        the GraphRAG index matches notes by synonym without embeddings.
        """
        if not self._config.MEMORY_ENABLED:
            return []
        return [
            (n.date, n.kind, n.text + (f" | sem: {n.sem}" if n.sem else ""))
            for n in self._factory.memory.notes(str(root))
        ]

    def _maybe_write_memory(
        self,
        root: Path,
        nodes: List[Node],
        analysis: Optional[AnalysisResult],
        analysis_v2: Optional[AnalysisResultV2],
        findings: Optional[List[SecurityFinding]],
        content_map: Optional[Dict[str, str]],
    ) -> Optional[Path]:
        """Regenerate MEMORY.md (preserving the session log) when MEMORY_ENABLED.

        Returns:
            Written path, or None when disabled or failed.
        """
        if not self._config.MEMORY_ENABLED:
            return None
        try:
            memory = self._factory.memory
            text = memory.build(str(root), nodes, analysis, analysis_v2, findings, None, content_map)
            path = memory.write(str(root), text)
        except OSError:
            logger.warning("Project memory skipped", exc_info=True)
            return None
        logger.info("Project memory: %s", path)
        return path

    def memory(self, target_dir: str) -> str:
        """Return MEMORY.md, generating it first when missing.

        Args:
            target_dir: Project root directory.

        Returns:
            Memory document text.
        """
        root = Path(target_dir).resolve()
        memory = self._factory.memory
        text = memory.read(str(root))
        if "## 1." not in text:
            nodes, edges, content_map = self._scan_with_content(target_dir)
            resolved = self._last_resolved_edges
            analysis = self._analyze_graph(nodes, edges, resolved)
            layers = self._detect_layers(nodes, edges)
            analysis_v2 = self._deep_runner.run(nodes, edges, resolved, layers, content_map)
            findings = self._factory.security.scan(root) if self._config.SECURITY_ENABLED else []
            self._maybe_write_memory(root, nodes, analysis, analysis_v2, findings, content_map)
            text = memory.read(str(root))
        return text

    def remember(self, target_dir: str, note: str, kind: str = "note", sem: str = "") -> str:
        """Append a note to the preserved MEMORY.md session log.

        Args:
            target_dir: Project root directory.
            note: Single-line note.
            kind: One of MEMORY_NOTE_KINDS.
            sem: Optional write-time semantic seeds ("a, b, c").

        Returns:
            The stored log line.
        """
        stored = self._factory.memory.remember(str(Path(target_dir).resolve()), note, kind, sem=sem)
        rendered = f"- {stored.date} [{stored.kind}] {stored.text}"
        if stored.sem:
            rendered += f" | sem: {stored.sem}"
        return rendered

    def recall(self, target_dir: str, query: str, top_k: int = 0, reinforce_winners: bool = True) -> List[RecallHit]:
        """Zero-inference recall over the preserved session log.

        Scores MEMORY.md notes lexically (body + ``| sem:`` seeds) and
        boosts them with Hebbian co-activation from past recalls; the
        winners strengthen the co-activation graph for next time.

        Args:
            target_dir: Project root directory.
            query: Free-text query.
            top_k: Winners kept (0 = MEMORY_RECALL_TOP_K).
            reinforce_winners: Persist the co-activation of the winners.

        Returns:
            Scored hits, best first.
        """
        root = Path(target_dir).resolve()
        if "## 1." not in self._factory.memory.read(str(root)):
            self.memory(str(root))
        return self._factory.hebbian.recall(str(root), query, top_k, reinforce_winners)

    def publish_doc_branch(
        self, target_dir: str, push: bool = True, dry_run: bool = False, enable_pages: bool = False,
    ) -> DocsBranchResult:
        """Stage the static site into the dedicated docs branch.

        After a successful run with a known Pages URL the README injection
        is refreshed so the docs-site link points at the deployed site
        (config override ``DOC_PAGES_URL`` wins; otherwise the URL is
        inferred from the origin remote for this call only).

        Args:
            target_dir: Project root directory.
            push: Push the branch to the origin remote (ignored in dry runs).
            dry_run: Stage into DOC_DRY_RUN_DIR without git calls.
            enable_pages: After a push, make GitHub Pages serve the branch.

        Returns:
            DocsBranchResult describing the outcome.
        """
        root = Path(target_dir).resolve()
        if not dry_run:
            self._factory.docbranch.ensure_gitattributes(str(root))
        result = self._factory.docbranch.publish(str(root), push=push, dry_run=dry_run)
        if result.committed:
            self._migrate_docs(root)
        if result.pushed and enable_pages:
            _enabled, detail = self._factory.docbranch.enable_pages(str(root))
            result.message += f"\n{detail}"
        url = self._factory.docbranch.published_url(str(root)) if result.committed else ""
        if url:
            try:
                self._factory.readme_injector.inject(str(root), url)
            except Exception:
                logger.debug("README docs-site link refresh skipped", exc_info=True)
        return result

    def publish_pages(
        self,
        target_dir: str,
        enable: bool = False,
        watch: bool = False,
        domain: str = "",
        dry_run: bool = False,
    ) -> PagesResult:
        """Prepare and deploy the documentation site on GitHub Pages via gh.

        Args:
            target_dir: Project root directory.
            enable: Turn Pages on (or update it) through the API first.
            watch: Wait for the deployment run.
            domain: Optional custom domain.
            dry_run: Only report the commands; no writes and no gh calls.

        Returns:
            PagesResult describing every step.
        """
        return self._factory.pages.publish(
            str(Path(target_dir).resolve()), enable=enable, watch=watch,
            domain=domain, dry_run=dry_run,
        )

    def check_docs(
        self,
        target_dir: str,
        include_generated: bool = True,
        write_manifest: bool = False,
        include_site: bool = False,
    ) -> List[DocsIssue]:
        """Lint the documentation corpus and optionally refresh DOCS.json.

        Args:
            target_dir: Project root directory.
            include_generated: Include generated output directories.
            write_manifest: Write the machine-readable corpus manifest.
            include_site: Also lint the static site's markdown mirror.

        Returns:
            Findings sorted by severity, path, line, and code.
        """
        root = str(Path(target_dir).resolve())
        issues = self._factory.docscheck.check(
            root, include_generated=include_generated, include_site=include_site,
        )
        if write_manifest:
            self._factory.docscheck.write_manifest(root)
        return issues

    def search_docs(self, target_dir: str, query: str, limit: int = 20) -> List[Tuple[str, int, str]]:
        """Search the documentation corpus by substring.

        Args:
            target_dir: Project root directory.
            query: Case-insensitive substring.
            limit: Maximum matching lines.

        Returns:
            ``(path, line, text)`` matches.
        """
        return self._factory.docscheck.search(str(Path(target_dir).resolve()), query, limit)

    def install_skills(self, target_dir: str, target: Optional[str] = None) -> List[Path]:
        """Install the packaged agent skills into the project.

        Args:
            target_dir: Project root directory.
            target: Optional destination directory (default SKILLS_TARGET_DIR).

        Returns:
            SKILL.md paths written.
        """
        return self._factory.skills.install(str(Path(target_dir).resolve()), target)

    def build_graphrag(self, target_dir: str) -> GraphRagIndex:
        """Scan, analyse, and write the GraphRAG index for a project.

        Args:
            target_dir: Project root directory.

        Returns:
            The freshly built GraphRagIndex (also written to GRAPHRAG_OUTPUT_DIR).
        """
        root = Path(target_dir).resolve()
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved)
        layers = self._detect_layers(nodes, edges)
        findings = self._factory.security.scan(root) if self._config.SECURITY_ENABLED else []
        analysis_v2 = self._deep_runner.run(nodes, edges, resolved, layers, content_map)
        index = self._factory.graphrag.build(
            nodes, edges, resolved, analysis, layers, findings, analysis_v2, None, content_map,
            self._memory_notes(root),
        )
        self._factory.graphrag_store.write(index, str(root))
        self._write_folder_readmes(root)
        return index

    def graphrag_search(
        self, target_dir: str, query: str, mode: str = "auto", budget_tokens: int = 0,
    ) -> RagContext:
        """Answer a question with GraphRAG retrieval over the persisted index.

        Loads GRAPHRAG_OUTPUT_DIR/index.json and builds it first when missing.

        Args:
            target_dir: Project root directory.
            query: Natural-language question.
            mode: ``auto``, ``local``, or ``global``.
            budget_tokens: Context budget (0 = GRAPHRAG_CONTEXT_BUDGET_TOKENS).

        Returns:
            RagContext whose markdown is ready to paste into an agent prompt.
        """
        index = self._factory.graphrag_store.load(str(Path(target_dir).resolve()))
        if index is None:
            index = self.build_graphrag(target_dir)
        return GraphRagSearcher(self._config, index).search(query, mode, budget_tokens)

    def watch(self, target_dir: str) -> None:
        from readmenator._watcher import DirectoryWatcher
        root = str(Path(target_dir).resolve())

        def on_change() -> None:
            self.run(target_dir, resolve_imports=True, run_analysis=True)

        watcher = DirectoryWatcher(root, self._config, on_change)
        watcher.start()

    def audit(self, target_dir: str) -> List[SecurityFinding]:
        root = Path(target_dir).resolve()
        findings = self._factory.security.scan(root)
        self._last_findings = findings
        logger.info(self._factory.security.summary(findings))
        return findings

    def audit_deep(self, target_dir: str) -> AnalysisResultV2:
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved_edges = self._last_resolved_edges
        layers = self._detect_layers(nodes, edges)
        result = self._deep_runner.run(nodes, edges, resolved_edges, layers, content_map)
        if result.taint:
            logger.info("Taint paths: %d", len(result.taint.paths))
        if result.cycles:
            logger.info("Dependency cycles: %d", len(result.cycles))
        if result.hotspots:
            logger.info(
                "Top hotspot: %s",
                result.hotspots[0].file_id if result.hotspots else "none",
            )
        if result.layer_violations:
            logger.info("Layer violations: %d", len(result.layer_violations))
        if result.suggested_rules:
            logger.info("Suggested rules: %d", len(result.suggested_rules))
        return result

    def export_sarif(self, target_dir: str, output_path: Optional[str] = None) -> str:
        root = Path(target_dir).resolve()
        findings = self._factory.security.scan(root)
        if output_path is None:
            output_path = str(root / self._config.SARIF_OUTPUT)
        data = self._factory.sarif.export(findings, root.name)
        Path(output_path).write_text(data, encoding="utf-8")
        logger.info("SARIF exported: %s", output_path)
        return data

    def export_rules(self, target_dir: str, output_dir: Optional[str] = None) -> int:
        root = Path(target_dir).resolve()
        nodes, edges, content_map = self._scan_with_content(target_dir)
        if output_dir is None:
            output_dir = str(root / self._config.RULE_GEN_OUTPUT_DIR)
        rules = self._factory.rule_gen.generate(nodes, content_map)
        written = self._factory.rule_gen.write_rules(rules, output_dir)
        logger.info("Rules exported: %d files to %s", written, output_dir)
        self._write_folder_readmes(root)
        return written

    def detect_layers(self, target_dir: str) -> dict:
        nodes, edges = self._scan(target_dir)
        detector = LayerDetector()
        layers = detector.detect(nodes, edges)
        summary = detector.layer_summary(layers)
        logger.info("Layer detection complete:")
        for layer, count in sorted(summary.items(), key=lambda x: x[1], reverse=True):
            logger.info("  %s: %d files", layer, count)
        return layers

    def lint(self, target_dir: str) -> List[LinterViolation]:
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved_edges = self._last_resolved_edges
        layers = self._detect_layers(nodes, edges)
        linter = ArchitectureLinter(self._config)
        violations = linter.lint(nodes, edges, resolved_edges, layers, content_map)
        error_count = sum(1 for v in violations if v.severity == "error")
        warn_count = sum(1 for v in violations if v.severity == "warning")
        logger.info("Linter: %d errors, %d warnings", error_count, warn_count)
        for v in violations:
            logger.info("  [%s] %s: %s", v.severity.upper(), v.rule_id, v.message)
        return violations

    def strip_dead_code(self, target_dir: str) -> List[DeadCodeReport]:
        nodes, edges = self._scan(target_dir)
        resolved_edges = self._last_resolved_edges
        stripper = DeadCodeStripper(self._config)
        reports = stripper.identify(nodes, edges, resolved_edges)
        logger.info("Dead code: %d orphaned symbols found", len(reports))
        for r in reports:
            logger.info("  %s:%s (%s) -> %s", r.file_path, r.symbol_name, r.symbol_type, r.recommendation)
        return reports

    def generate_cursorrules(self, target_dir: str) -> str:
        nodes, edges = self._scan(target_dir)
        resolved_edges = self._last_resolved_edges
        analysis = self._analyze_graph(nodes, edges, resolved_edges)
        layers = self._detect_layers(nodes, edges)
        linter = ArchitectureLinter(self._config)
        violations = linter.lint(nodes, edges, resolved_edges, layers)
        generator = CursorRulesGenerator(self._config)
        content = generator.generate(
            nodes, edges, analysis=analysis, layers=layers,
            violations=violations, project_root=target_dir,
        )
        logger.info("Cursor rules generated: %s/%s", target_dir, self._config.CURSORRULES_OUTPUT)
        return content

    def refactor_monolith(self, target_dir: str) -> List[RefactoringPlan]:
        nodes, edges, content_map = self._scan_with_content(target_dir)
        resolved_edges = self._last_resolved_edges
        refactorizer = MonolithRefactorizer(self._config)
        plans = refactorizer.analyze(nodes, edges, resolved_edges, content_map)
        logger.info("Refactorizer: %d monolithic files detected", len(plans))
        for plan in plans:
            logger.info("  %s (%d lines, %d actions)", plan.file_path, plan.current_lines, len(plan.actions))
            root = Path(target_dir).resolve()
            script_path = root / f"{self._config.REFACTORIZER_SCRIPT_PREFIX}{Path(plan.file_path).stem}.sh"
            script_content = refactorizer.generate_script(plan, str(root))
            script_path.write_text(script_content, encoding="utf-8")
            script_path.chmod(0o755)
            logger.info("    Script: %s", script_path.name)
        return plans
