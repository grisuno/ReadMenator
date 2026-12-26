"""Command line entry point: argument parsing and subcommand dispatch."""

from __future__ import annotations

import argparse
import logging
import sys
import unittest
from pathlib import Path

from readmenator._app import readmenatorApplication
from readmenator._config import Config
from readmenator._mcp_server import main as mcp_main

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="ReadMenator: Zero-token polyglot codebase knowledge graph generator.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Subcommands:\n"
            "  query \"<question>\"      Answer a question using the knowledge base\n"
            "  explain \"<symbol>\"      Explain a symbol with relationships\n"
            "  path \"<A>\" \"<B>\"        Trace dependency chain between two symbols\n"
            "  summary | sum | info    Print a concise codebase overview\n"
            "  analyze                 Run community detection and analysis\n"
            "  update                  Incremental rebuild (cache-based)\n"
            "  export                  Export graph (JSON + HTML + SVG)\n"
            "  audit                   Run static security analysis\n"
            "  audit-deep              Run deep analysis (taint, hotspots, cycles)\n"
            "  export-sarif            Export security findings as SARIF\n"
            "  export-rules            Export suggested linting rules as Semgrep YAML\n"
            "  graphml                 Export graph as GraphML (Gephi/yEd)\n"
            "  cypher                  Export graph as Cypher (Neo4j/Memgraph)\n"
            "  uml                     Generate UML class diagram and print\n"
            "  serve [path]            Start MCP stdio server for AI agent queries\n"
            "  lint                    Run architecture linter and report violations\n"
            "  strip-dead-code         Identify orphaned symbols (dead code)\n"
            "  generate-rules          Generate .cursorrules for AI assistants\n"
            "  refactor-monolith       Generate refactoring plans for large files\n"
            "  diagrams                Export 5 vis.js maps + gallery index (needs network)\n"
            "  diagrams --full         Export 5 full maps with every file, no truncation\n"
            "  diagram <kind>          Export one vis.js map (needs network)\n"
            "  diagram <kind> --full   Export one full map with every file\n"
            "  pages                   Publish maps plus gallery index into docs/ (static site)\n"
            "  pages --full            Publish full maps with every file\n"
            "  wiki                    Generate navigable agent wiki (index + community pages)\n"
            "  lint-wiki               Health-check the agent wiki\n"
            "  video                   Render cinematic overview video (synthwave mp4)\n"
            "  fresh                   Exit 0 if generated docs match current sources, else 1\n"
            "  gh-wiki                 Publish the GitHub wiki now (--rebuild already does this)\n"
            "  gh-wiki --dry-run       Render GitHub wiki pages locally, no git calls\n"
            "  explorer                Serve force-graph explorer locally\n"
            "  forcegraph              Export force-graph explorer HTML (readmenator-maps/graph-force.html)\n"
            "  bundles                 Export edge bundle explorer HTML, circle + sphere (readmenator-maps/graph-bundle.html)\n"
            "  components              Export component diagrams (analysis.json + graph LR markdown + index.html)\n"
            "  flows                   Export interactive architecture + execution-flow diagrams (readmenator-maps/flows.html)\n"
            "  apidocs                 Generate the API reference (Sphinx/Doxygen style: readmenator-apidocs/)\n"
            "  doc-coverage [--fail-under N]  Print documentation coverage and warnings (exit 1 below N%)\n"
            "  config                  Ensure readmenator.toml exists and print viewer config\n"
            "  analytics               Print corpus analytics JSON (funnel, layers, hotspots)\n"
            "  near <file|text>        Nearest files by scan-text similarity (offline Jaccard)\n"
            "  scan-text               Print synthesized scan-text blobs per file\n"
            "  validate-rules          Validate readmenator-rules/yara_rules.yar (T1/T2/T3)\n"
            "  provenance              Audit security findings by static vs inferred evidence\n"
            "  receipts [dir]          Ingest deploynator release receipts (release layer)\n"
            "  graphrag                Build the zero-token GraphRAG index (readmenator-graphrag/)\n"
            "  memory                  Print readmenator-agent/MEMORY.md (rules, workflow, session log)\n"
            "  remember \"<note>\"       Append to the MEMORY.md session log (--kind decision|business|... --sem \"syn1, syn2\")\n"
            "  recall \"<query>\"        Zero-inference recall over MEMORY.md notes (sem seeds + Hebbian co-activation)\n"
            "  doc-branch              Publish the generated docs in their own git branch (--enable-pages, --dry-run, --no-push)\n"
            "  pages-gh                Deploy docs/ to GitHub Pages with gh (--enable, --watch, --domain D, --dry-run)\n"
            "  docs-check              Lint documentation links, anchors, staleness, placeholders (--authored, --site, --manifest, --strict)\n"
            "  skills [--target DIR]   Install agent skills (default .claude/skills)\n"
            "  ask \"<question>\"        GraphRAG context for agents (--local, --global, --budget N)\n"
            "\n"
            "Flags:\n"
            "  --rebuild               Force full regeneration\n"
            "  --audit                 Include security audit in output\n"
            "  --json                  Export graph.json\n"
            "  --html                  Export graph.html (interactive)\n"
            "  --svg                   Export graph.svg (static)\n"
            "  --export-all            Export all formats (JSON + HTML + SVG)\n"
            "  --graphml               Export graph.graphml\n"
            "  --cypher                Export graph.cypher (Neo4j/Memgraph)\n"
            "  --test                  Run the test suite\n"
            "  --privacy               Privacy mode (strip snippets and docstrings)\n"
            "  --video / --no-video    Force enable/disable overview video render\n"
            "  --no-agent-injection    Skip injecting KB reference into AI agent files\n"
            "  --no-agent-output       Skip generating agent-friendly output directory\n"
            "  --sarif                 Generate SARIF audit file\n"
            "  --context-budget N      Target token budget for KB (0 = full output)\n"
            "  --c++                   Generate C++ class declarations from UML\n"
            "  --java                  Generate Java class declarations from UML\n"
            "  --csharp                Generate C# class declarations from UML\n"
            "  --python-classes        Generate Python class declarations from UML\n"
            "  --go-classes            Generate Go type declarations from UML\n"
            "  --rust-classes          Generate Rust type declarations from UML\n"
            "  --php-classes           Generate PHP class declarations from UML\n"
            "  --kotlin                Generate Kotlin class declarations from UML\n"
            "  --scala                 Generate Scala class declarations from UML\n"
            "  --swift-classes         Generate Swift type declarations from UML\n"
            "  --dart-classes          Generate Dart class declarations from UML\n"
            "  --ruby-classes          Generate Ruby class declarations from UML\n"
        ),
    )
    parser.add_argument("target", nargs="?", default=".", help="Target directory to analyze (default: current directory)")
    parser.add_argument("--rebuild", action="store_true", help="Force regeneration of KNOWLEDGE_BASE.md")
    parser.add_argument("--test", action="store_true", help="Run the built-in test suite")
    parser.add_argument("--json", action="store_true", help="Export graph.json")
    parser.add_argument("--html", action="store_true", help="Export graph.html (interactive visualization)")
    parser.add_argument("--svg", action="store_true", help="Export graph.svg (static visualization)")
    parser.add_argument("--export-all", action="store_true", help="Export all formats (JSON + HTML + SVG)")
    parser.add_argument("--graphml", action="store_true", help="Export graph.graphml (Gephi/yEd)")
    parser.add_argument("--cypher", action="store_true", help="Export graph.cypher (Neo4j/Memgraph)")
    parser.add_argument("--no-analysis", action="store_true", help="Skip community detection and graph analysis")
    parser.add_argument("--audit", action="store_true", help="Run static security analysis and include findings in output")
    parser.add_argument("--privacy", action="store_true", help="Privacy mode: strip source snippets and docstrings from output")
    parser.add_argument("--video", dest="video", action="store_true", default=None, help="Force enable overview video render")
    parser.add_argument("--no-video", dest="video", action="store_false", help="Skip overview video render")
    parser.add_argument("--no-agent-injection", dest="no_agent_injection", action="store_true", help="Skip injecting KB reference into AI agent files")
    parser.add_argument("--no-agent-output", dest="no_agent_output", action="store_true", help="Skip generating agent-friendly output directory")
    parser.add_argument("--sarif", action="store_true", help="Generate SARIF audit file alongside KNOWLEDGE_BASE.md")
    parser.add_argument("--context-budget", type=int, default=0, help="Target token budget for KNOWLEDGE_BASE.md summary (0 = full output)")
    parser.add_argument("--c++", dest="cpp", action="store_true", help="Generate C++ class declarations from UML")
    parser.add_argument("--java", action="store_true", help="Generate Java class declarations from UML")
    parser.add_argument("--csharp", action="store_true", help="Generate C# class declarations from UML")
    parser.add_argument("--python-classes", dest="python_classes", action="store_true", help="Generate Python class declarations from UML")
    parser.add_argument("--go-classes", dest="go_classes", action="store_true", help="Generate Go type declarations from UML")
    parser.add_argument("--rust-classes", dest="rust_classes", action="store_true", help="Generate Rust type declarations from UML")
    parser.add_argument("--php-classes", dest="php_classes", action="store_true", help="Generate PHP class declarations from UML")
    parser.add_argument("--kotlin", action="store_true", help="Generate Kotlin class declarations from UML")
    parser.add_argument("--scala", action="store_true", help="Generate Scala class declarations from UML")
    parser.add_argument("--swift-classes", dest="swift_classes", action="store_true", help="Generate Swift type declarations from UML")
    parser.add_argument("--dart-classes", dest="dart_classes", action="store_true", help="Generate Dart class declarations from UML")
    parser.add_argument("--ruby-classes", dest="ruby_classes", action="store_true", help="Generate Ruby class declarations from UML")
    return parser


def _run_tests() -> None:
    package_dir = Path(__file__).resolve().parent.parent
    tests_dir = package_dir / "tests"
    if tests_dir.is_dir():
        sys.path.insert(0, str(package_dir))
        loader = unittest.TestLoader()
        suite = loader.discover(str(tests_dir), pattern="test_*.py")
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        sys.exit(0 if result.wasSuccessful() else 1)
    else:
        logger.error("No tests directory found.")
        sys.exit(1)


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(message)s",
        stream=sys.stdout,
    )

    if "--test" in sys.argv:
        _run_tests()
        return

    has_export_flags = any(
        f in sys.argv for f in {"--json", "--html", "--svg", "--export-all", "--graphml", "--cypher"}
    )

    uml_lang_flags = {
        "--c++": "cpp", "--java": "java", "--csharp": "csharp",
        "--python-classes": "python", "--go-classes": "go",
        "--rust-classes": "rust", "--php-classes": "php",
        "--kotlin": "kotlin", "--scala": "scala",
        "--swift-classes": "swift", "--dart-classes": "dart",
        "--ruby-classes": "ruby",
    }
    uml_codegen_flag: Optional[str] = None
    for flag, lang in uml_lang_flags.items():
        if flag in sys.argv:
            uml_codegen_flag = lang
            break

    if uml_codegen_flag:
        parser = build_parser()
        args = parser.parse_args()
        target = args.target
        app = readmenatorApplication()
        code = app.generate_uml_code(target, uml_codegen_flag)
        print(code)
        return

    if len(sys.argv) > 2 and sys.argv[1] != "--rebuild" and not sys.argv[1].startswith("-"):
        target = sys.argv[1]
        command = sys.argv[2] if len(sys.argv) > 2 else ""
        app = readmenatorApplication()

        if command == "query" and len(sys.argv) >= 4:
            result = app.query(target, sys.argv[3])
            print(result)
            return
        elif command == "explain" and len(sys.argv) >= 4:
            result = app.explain(target, sys.argv[3])
            print(result)
            return
        elif command == "path" and len(sys.argv) >= 5:
            result = app.find_path(target, sys.argv[3], sys.argv[4])
            print(result)
            return
        elif command in ("summary", "sum", "info"):
            result = app.summary(target)
            print(result)
            return
        elif command == "update":
            app.update(target)
            return
        elif command == "export":
            app.export(target)
            return
        elif command == "graphml":
            app.export_graphml(target)
            return
        elif command == "cypher":
            app.export_cypher(target)
            return
        elif command == "obsidian":
            app.export_obsidian(target)
            return
        elif command == "wiki":
            out = app.export_wiki(target)
            logger.info("Agent wiki: %s", out)
            return
        elif command == "lint-wiki":
            issues = app.lint_wiki(target)
            sys.exit(1 if issues else 0)
            return
        elif command == "watch":
            app.watch(target)
            return
        elif command == "layers":
            app.detect_layers(target)
            return
        elif command == "analyze":
            result = app.analyze(target)
            logger.info("Communities: %d", len(result.communities))
            logger.info("God nodes: %d", len(result.god_nodes))
            logger.info("Surprising connections: %d", len(result.surprising_connections))
            for q in result.suggested_questions:
                logger.info("  - %s", q)
            return
        elif command == "audit":
            app.audit(target)
            return
        elif command == "audit-deep":
            result = app.audit_deep(target)
            logger.info("Taint paths: %d", len(result.taint.paths) if result.taint else 0)
            logger.info("Hotspots: %d", len(result.hotspots))
            logger.info("Cycles: %d", len(result.cycles))
            logger.info("Layer violations: %d", len(result.layer_violations))
            logger.info("Suggested rules: %d", len(result.suggested_rules))
            return
        elif command == "export-sarif":
            app.export_sarif(target)
            return
        elif command == "export-rules":
            app.export_rules(target)
            return
        elif command == "uml":
            nodes, edges = app._scan(target)
            uml_diagram = app._factory.uml.render_mermaid_class_diagram(nodes, edges)
            if uml_diagram:
                print(uml_diagram)
            else:
                logger.info("No class-level symbols found for UML diagram.")
            return
        elif command == "serve":
            mcp_main()
            return
        elif command == "lint":
            violations = app.lint(target)
            sys.exit(1 if any(v.severity == "error" for v in violations) else 0)
            return
        elif command == "strip-dead-code":
            reports = app.strip_dead_code(target)
            for r in reports:
                print(f"{r.file_path}:{r.symbol_name} ({r.symbol_type}) -> {r.recommendation}")
            return
        elif command == "generate-rules":
            content = app.generate_cursorrules(target)
            print(content)
            return
        elif command == "refactor-monolith":
            plans = app.refactor_monolith(target)
            for plan in plans:
                print(f"\n{plan.file_path} ({plan.current_lines} lines, {plan.estimated_impact} dependents):")
                for action in plan.actions:
                    print(f"  [{action.action_type}] {action.description}")
            return
        elif command == "diagrams":
            use_full = "--full" in sys.argv
            written = app.export_diagrams(target, full=use_full)
            for kind, path in sorted(written.items()):
                print(f"{kind}: {path}")
            return
        elif command == "diagram" and len(sys.argv) >= 4:
            use_full = "--full" in sys.argv
            app.export_diagram(target, sys.argv[3], full=use_full)
            return
        elif command == "pages":
            use_full = "--full" in sys.argv
            written = app.export_pages(target, full=use_full)
            for kind, path in sorted(written.items()):
                print(f"{kind}: {path}")
            return
        elif command == "video":
            out = app.export_video(target)
            if out:
                print(out)
            else:
                logger.info("Video skipped (disabled or missing PIL/ffmpeg)")
            return
        elif command == "fresh":
            fresh, reason = app.check_freshness(target)
            print(reason)
            sys.exit(0 if fresh else 1)
        elif command == "gh-wiki":
            result = app.publish_github_wiki(target, dry_run="--dry-run" in sys.argv)
            if not result.pushed and not result.output_dir:
                sys.exit(1)
            return
        elif command == "explorer":
            url = app.serve_explorer(target, open_browser="--no-browser" not in sys.argv)
            logger.info("Explorer: %s", url)
            return
        elif command == "forcegraph":
            out = app.export_forcegraph(target)
            print(out)
            return
        elif command == "bundles":
            out = app.export_bundlegraph(target)
            print(out)
            return
        elif command == "flows":
            print(app.export_flows(target))
            return
        elif command == "config":
            from readmenator._project_config import (
                ensure_project_config,
                load_project_config,
                viewer_config_dict,
            )

            import json as _json

            path = ensure_project_config(target, app._config)
            effective = load_project_config(target, app._config)
            print(str(path))
            print(_json.dumps(viewer_config_dict(effective, target), indent=1))
            return
        elif command == "apidocs":
            written = app.export_apidocs(target)
            for rel in sorted(written):
                print(f"{rel}: {written[rel]}")
            return
        elif command == "doc-coverage":
            reference = app.build_api_reference(target)
            overall = reference.coverage.get("overall", {})
            threshold = app._config.APIDOCS_COVERAGE_FAIL_UNDER
            if "--fail-under" in sys.argv:
                pos = sys.argv.index("--fail-under")
                try:
                    threshold = float(sys.argv[pos + 1])
                except (IndexError, ValueError):
                    print("--fail-under needs a number", file=sys.stderr)
                    sys.exit(2)
            for warning in reference.warnings:
                print(f"{warning.file}:{warning.line}: {warning.code} {warning.message}")
            print(
                f"Documentation coverage: {overall.get('percent', 100.0)}% "
                f"({overall.get('documented', 0)}/{overall.get('total', 0)}), "
                f"{len(reference.warnings)} warnings"
            )
            sys.exit(1 if float(overall.get("percent", 100.0)) < threshold else 0)
        elif command == "components":
            written = app.export_components(target)
            for kind, path in sorted(written.items()):
                print(f"{kind}: {path}")
            return
        elif command == "analytics":
            import json as _json

            print(_json.dumps(app.analytics(target), indent=1))
            return
        elif command == "near" and len(sys.argv) >= 4:
            import json as _json

            print(_json.dumps(app.near(target, sys.argv[3]), indent=1))
            return
        elif command == "scan-text":
            texts = app.scan_texts(target)
            for file_id in sorted(texts):
                print(f"===== {file_id} =====")
                print(texts[file_id])
            return
        elif command == "validate-rules":
            import json as _json

            print(_json.dumps(app.validate_yaralite(target), indent=1))
            return
        elif command == "graphrag":
            index = app.build_graphrag(target)
            print(f"GraphRAG index: {index.meta.get('entities')} entities, "
                  f"{index.meta.get('relationships')} relationships, "
                  f"{len(index.communities)} reports, {index.meta.get('text_units')} text units")
            return
        elif command == "ask" and len(sys.argv) >= 4:
            mode = "local" if "--local" in sys.argv else ("global" if "--global" in sys.argv else "auto")
            budget = 0
            if "--budget" in sys.argv:
                position = sys.argv.index("--budget")
                if position + 1 < len(sys.argv) and sys.argv[position + 1].isdigit():
                    budget = int(sys.argv[position + 1])
            print(app.graphrag_search(target, sys.argv[3], mode, budget).markdown)
            return
        elif command == "memory":
            print(app.memory(target))
            return
        elif command == "remember" and len(sys.argv) >= 4:
            kind = "note"
            if "--kind" in sys.argv:
                position = sys.argv.index("--kind")
                if position + 1 < len(sys.argv):
                    kind = sys.argv[position + 1]
            sem = ""
            if "--sem" in sys.argv:
                position = sys.argv.index("--sem")
                if position + 1 < len(sys.argv):
                    sem = sys.argv[position + 1]
            try:
                print(app.remember(target, sys.argv[3], kind, sem=sem))
            except ValueError as exc:
                print(f"remember failed: {exc}", file=sys.stderr)
                sys.exit(2)
            return
        elif command == "recall" and len(sys.argv) >= 4:
            top_k = 0
            if "--k" in sys.argv:
                position = sys.argv.index("--k")
                if position + 1 < len(sys.argv) and sys.argv[position + 1].isdigit():
                    top_k = int(sys.argv[position + 1])
            hits = app.recall(target, sys.argv[3], top_k=top_k)
            if not hits:
                print("No notes matched. Record context with: readmenator . remember \"<note>\" --sem \"seeds\"")
                return
            for hit in hits:
                print(hit.line())
            return
        elif command == "doc-branch":
            dry_run = "--dry-run" in sys.argv
            push = "--no-push" not in sys.argv
            result = app.publish_doc_branch(
                target, push=push, dry_run=dry_run, enable_pages="--enable-pages" in sys.argv,
            )
            print(result.message)
            return
        elif command == "pages-gh":
            domain = ""
            if "--domain" in sys.argv:
                position = sys.argv.index("--domain")
                if position + 1 < len(sys.argv):
                    domain = sys.argv[position + 1]
            result = app.publish_pages(
                target,
                enable="--enable" in sys.argv,
                watch="--watch" in sys.argv,
                domain=domain,
                dry_run="--dry-run" in sys.argv,
            )
            for command_line in result.commands:
                print(f"$ {command_line}")
            print(result.message)
            return
        elif command == "docs-check":
            issues = app.check_docs(
                target,
                include_generated="--authored" not in sys.argv,
                write_manifest="--manifest" in sys.argv,
                include_site="--site" in sys.argv,
            )
            for issue in issues:
                print(issue.line_text())
            errors = sum(1 for issue in issues if issue.severity == "error")
            print(f"{len(issues)} findings ({errors} errors)")
            if errors or ("--strict" in sys.argv and issues):
                sys.exit(1)
            return
        elif command == "skills":
            dest = None
            if "--target" in sys.argv:
                position = sys.argv.index("--target")
                if position + 1 < len(sys.argv):
                    dest = sys.argv[position + 1]
            written = app.install_skills(target, dest)
            for path in written:
                print(path)
            print(f"{len(written)} skill files written ({len(app._factory.skills.available())} available)")
            return
        elif command == "provenance":
            for item in app.audit_provenance(target):
                print(f"{item.severity}:{item.rule} {item.file_path} [{item.provenance}]")
            return
        elif command == "receipts":
            receipts_dir = sys.argv[3] if len(sys.argv) > 3 else ""
            out_dir = app.ingest_receipts(target, receipts_dir)
            print(f"Release receipts ingested: {out_dir}")
            return
        elif command == "--rebuild":
            argset = set(sys.argv[3:])
            run_security = True if "--audit" in argset else None
            if "--no-video" in argset:
                app = readmenatorApplication(Config(VIDEO_ENABLED=False))
            app.rebuild(target, run_security=run_security)
            return
        elif command.startswith("--"):
            pass
        else:
            logger.error("Unknown command: %s", command)
            sys.exit(1)

    if has_export_flags:
        parser = build_parser()
        args = parser.parse_args()
        target = args.target
        app = readmenatorApplication()

        if args.export_all or (args.json and args.html and args.svg):
            app.export(target)
        else:
            if args.json:
                app.export_json(target)
            if args.html:
                app.export_html(target)
            if args.svg:
                app.export_svg(target)
            if args.graphml:
                app.export_graphml(target)
            if args.cypher:
                app.export_cypher(target)
        return

    parser = build_parser()
    args = parser.parse_args()
    target = args.target

    app = readmenatorApplication()
    video_override = args.video
    if args.privacy:
        app = readmenatorApplication(Config(
            PRIVACY_MODE=True, SARIF_ENABLED=args.sarif,
            SECURITY_ENABLED=args.audit,
            AGENT_INJECTION_ENABLED=not args.no_agent_injection,
            AGENT_OUTPUT_ENABLED=not args.no_agent_output,
            VIDEO_ENABLED=video_override if video_override is not None else True,
        ))
    elif args.sarif:
        app = readmenatorApplication(Config(
            SARIF_ENABLED=True, SECURITY_ENABLED=args.audit,
            AGENT_INJECTION_ENABLED=not args.no_agent_injection,
            AGENT_OUTPUT_ENABLED=not args.no_agent_output,
            VIDEO_ENABLED=video_override if video_override is not None else True,
        ))
    elif args.no_agent_injection or args.no_agent_output or video_override is not None:
        app = readmenatorApplication(Config(
            AGENT_INJECTION_ENABLED=not args.no_agent_injection,
            AGENT_OUTPUT_ENABLED=not args.no_agent_output,
            VIDEO_ENABLED=video_override if video_override is not None else True,
        ))

    output_path = Path(target) / "KNOWLEDGE_BASE.md"

    if args.rebuild or not output_path.exists():
        app.run(target, run_analysis=not args.no_analysis, run_security=args.audit)
    else:
        if args.context_budget > 0:
            app = readmenatorApplication(Config(
                CONTEXT_BUDGET=args.context_budget,
                VIDEO_ENABLED=video_override if video_override is not None else True,
            ))
            app.run(target, run_analysis=not args.no_analysis, run_security=args.audit)
        else:
            result = app.summary(target)
            print(result)


if __name__ == "__main__":
    main()
