"""Contract tests for the interactive explorer modules.

Validates force-graph payloads and rendering, scan-text synthesis,
YARA-lite parsing and matching, provenance auditing, exclusion
filtering, analytics aggregation, explorer state, offline embedding
similarity, and the rebuild wiring into the maps directory.
"""

from __future__ import annotations

import dataclasses
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from readmenator._analytics import AnalyticsBuilder
from readmenator._config import Config
from readmenator._htmlpack import read_payload_script
from readmenator._embed import Embedder
from readmenator._exclusions import ExclusionList, parse_exclusions
from readmenator._explorer import build_state
from readmenator._exporter import GraphExporter
from readmenator._forcegraph import ForceGraphRenderer, family_color_from_name, node_value
from readmenator._models import (
    AnalysisResult,
    CommunityResult,
    Edge,
    Node,
    SecurityFinding,
    Symbol,
)
from readmenator._provenance import ProvenanceAuditor
from readmenator._scantext import ScanTextBuilder
from readmenator._yaralite import parse_yaralite_rules, run_yaralite_rules, validate_yaralite_rules


def _node(nid: str, symbols: int = 3) -> Node:
    """Build a file node with a fixed symbol count."""
    return Node(
        node_id=nid,
        label=nid.split("/")[-1],
        kind="module",
        language="py",
        doc="Purpose sentence.",
        symbols=[Symbol(name=f"sym{i}", kind="function", line=i + 1) for i in range(symbols)],
    )


class TestForceGraphContract(unittest.TestCase):
    """Contract: heterogeneous payload with stable colors and log2 sizing."""

    def setUp(self) -> None:
        """Initialise renderer and sample topology."""
        self.renderer = ForceGraphRenderer(Config())
        self.nodes = [_node("a.py", 4), _node("b.py", 1)]
        self.edges = [Edge(source="a.py", target="b.py", relation="imports", confidence="EXTRACTED")]

    def test_family_color_is_deterministic(self) -> None:
        """Identical labels hash to identical colors."""
        self.assertEqual(family_color_from_name("core"), family_color_from_name("core"))
        self.assertNotEqual(family_color_from_name("core"), family_color_from_name("zzz-other"))

    def test_node_value_dampens_large_files(self) -> None:
        """Log2 sizing keeps large files from dominating."""
        small = node_value(1, 1)
        large = node_value(500, 200)
        self.assertGreaterEqual(small, 1.0)
        self.assertLess(large, 12.0)
        self.assertGreater(large, small)

    def test_build_payload_has_heterogeneous_nodes(self) -> None:
        """Payload contains file, layer, and edge entries."""
        payload = self.renderer.build_payload(self.nodes, self.edges)
        types = {node["type"] for node in payload["nodes"]}
        self.assertIn("file", types)
        self.assertIn("layer", types)
        self.assertTrue(payload["edges"])

    def test_build_payload_maps_communities(self) -> None:
        """Community membership stamps family and member edges."""
        analysis = AnalysisResult(
            god_nodes=[], communities=[CommunityResult(0, "core", ["a.py"], 1.0, 1)],
            surprising_connections=[], suggested_questions=[],
            node_count=2, edge_count=1,
        )
        payload = self.renderer.build_payload(self.nodes, self.edges, analysis=analysis)
        families = [node.get("family") for node in payload["nodes"] if node["type"] == "file"]
        self.assertIn("core", families)
        self.assertTrue(any(edge["type"] == "member_of" for edge in payload["edges"]))

    def test_render_produces_standalone_html(self) -> None:
        """Rendered HTML embeds local vendor ref, data, and hull code."""
        payload = self.renderer.build_payload(self.nodes, self.edges)
        html = self.renderer.render(payload, {"attribution_funnel": {}})
        self.assertIn("vendor/force-graph.min.js", html)
        self.assertIn("convexHull", html)
        self.assertIn("linkDirectionalParticles", html)
        self.assertIn("Maps gallery", html)
        self.assertIn("engine-error", html)
        self.assertNotIn("__TITLE__", html)
        self.assertNotIn("__DATA__", html)

    def test_render_uses_supported_cdn_fallback(self) -> None:
        """The 2D fallback URL points at an existing package release."""
        html = self.renderer.render({"nodes": [], "edges": []})
        self.assertIn("cdn.jsdelivr.net/npm/force-graph@1/", html)
        self.assertNotIn("force-graph@1.73.4", html)

    def test_write_copies_vendor_engine(self) -> None:
        """write() emits HTML plus the vendored engine beside it."""
        import tempfile
        from pathlib import Path

        payload = self.renderer.build_payload(self.nodes, self.edges)
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "maps" / "graph-force.html"
            content = self.renderer.write(str(target), payload)
            self.assertTrue(target.is_file())
            vendor = Path(tmp) / "maps" / "vendor" / "force-graph.min.js"
            self.assertTrue(vendor.is_file())
            self.assertIn("ForceGraph", vendor.read_text(encoding="utf-8")[:500])
            self.assertIn("force-graph", content)

    def test_exporter_delegates_to_forcegraph(self) -> None:
        """GraphExporter.to_forcegraph returns the explorer document."""
        html = GraphExporter(Config()).to_forcegraph(self.nodes, self.edges)
        self.assertIn("force-graph", html)


class TestScanTextContract(unittest.TestCase):
    """Contract: scan-text blob carries names, symbols, and imports."""

    def test_build_for_node_includes_sections(self) -> None:
        """Blob contains file, symbol, import, and content sections."""
        builder = ScanTextBuilder(Config())
        node = _node("pkg/mod.py", 2)
        text = builder.build_for_node(node, content="import os\neval(x)", imports=["os"])
        self.assertIn("pkg/mod.py", text)
        self.assertIn("sym0", text)
        self.assertIn("imports:", text)
        self.assertIn("eval(x)", text)

    def test_build_corpus_maps_every_node(self) -> None:
        """Corpus build returns one blob per node."""
        builder = ScanTextBuilder(Config())
        result = builder.build_corpus(self_nodes(), {"a.py": "x = 1"}, [])
        self.assertEqual(set(result), {"a.py", "b.py"})


def self_nodes() -> list:
    """Return two sample nodes for scan-text tests."""
    return [_node("a.py", 1), _node("b.py", 1)]


class TestYaraLiteContract(unittest.TestCase):
    """Contract: zero-dep YARA-lite parses tiers and matches text."""

    RULES = """rule T1-Test-Rule {
  meta:
    description = "test rule"
    tier = "T1"
    confidence = "high"
  strings:
    $a = "eval(" nocase
    $b = "exec(" nocase
  condition:
    any of them
}
rule T2-Cooccur {
  meta:
    description = "cooccur"
    tier = "T2"
  strings:
    $a = "subprocess" nocase
    $b = "socket" nocase
  condition:
    2 of ($a, $b)
}
"""

    def test_parse_reports_tiers(self) -> None:
        """Parser extracts both rules with correct tiers."""
        rules, errors = parse_yaralite_rules(self.RULES)
        self.assertEqual(errors, [])
        self.assertEqual([rule.tier for rule in rules], ["T1", "T2"])

    def test_run_matches_any_of_them(self) -> None:
        """Any-of condition fires on a single primitive."""
        rules, _ = parse_yaralite_rules(self.RULES)
        matches = run_yaralite_rules("x = eval(y)", rules)
        self.assertEqual([match.rule for match in matches], ["T1-Test-Rule"])

    def test_run_requires_cooccurrence(self) -> None:
        """Two-of condition needs both signals."""
        rules, _ = parse_yaralite_rules(self.RULES)
        self.assertEqual(run_yaralite_rules("import subprocess", rules), [])
        matches = run_yaralite_rules("import subprocess\nimport socket", rules)
        self.assertEqual(len(matches), 1)

    def test_validate_counts_rules(self) -> None:
        """Validation reports counts and tier breakdown."""
        report = validate_yaralite_rules(self.RULES)
        self.assertTrue(report["valid"])
        self.assertEqual(report["rule_count"], 2)
        self.assertEqual(report["tiers"]["T1"], 1)


class TestProvenanceContract(unittest.TestCase):
    """Contract: findings split into static versus inferred-only."""

    def test_audit_flags_snippetless_findings(self) -> None:
        """Findings without snippets are inferred-only."""
        auditor = ProvenanceAuditor(Config())
        findings = [
            SecurityFinding("a.py", 1, "high", "R1", "desc", "eval(x)", "CWE-95"),
            SecurityFinding("b.py", 2, "low", "R2", "desc", "", "CWE-1"),
        ]
        result = auditor.audit(findings)
        by_file = {item.file_path: item for item in result}
        self.assertEqual(by_file["a.py"].provenance, "static")
        self.assertTrue(by_file["b.py"].is_inferred_only)

    def test_summary_counts_classes(self) -> None:
        """Summary reports static and inferred-only counts."""
        auditor = ProvenanceAuditor(Config())
        findings = [SecurityFinding("b.py", 2, "low", "R2", "desc", "", "CWE-1")]
        summary = auditor.summary(auditor.audit(findings))
        self.assertEqual(summary["inferred_only"], 1)


class TestExclusionsContract(unittest.TestCase):
    """Contract: blocklist suppresses known-clean findings."""

    def test_parse_and_match_glob(self) -> None:
        """Glob patterns match paths with rule scoping."""
        entries = parse_exclusions("exclusions:\n  - pattern: \"tests/*\"\n    rule_id: \"*\"\n")
        self.assertTrue(entries[0].matches("tests/a.py", "R1"))
        self.assertFalse(entries[0].matches("src/a.py", "R1"))

    def test_filter_findings_removes_excluded(self) -> None:
        """Excluded findings are removed from the list."""
        exclusions = ExclusionList(Config())
        exclusions._entries = parse_exclusions("exclusions:\n  - pattern: \"tests/*\"\n    rule_id: \"*\"\n")
        findings = [
            SecurityFinding("tests/a.py", 1, "high", "R1", "d", "s", "CWE-1"),
            SecurityFinding("src/a.py", 1, "high", "R1", "d", "s", "CWE-1"),
        ]
        self.assertEqual(len(exclusions.filter_findings(findings)), 1)


class TestAnalyticsContract(unittest.TestCase):
    """Contract: analytics payload carries funnel and distributions."""

    def test_build_has_all_sections(self) -> None:
        """Payload includes funnel, layers, languages, and scatter."""
        builder = AnalyticsBuilder(Config())
        payload = builder.build(
            [_node("a.py", 5), _node("b.py", 0)],
            [Edge(source="a.py", target="b.py", relation="imports", confidence="EXTRACTED")],
            [],
            None,
            [SecurityFinding("a.py", 1, "high", "R1", "d", "s", "CWE-1")],
            {"a.py": "core", "b.py": "core"},
        )
        self.assertEqual(payload["attribution_funnel"]["total"], 2)
        self.assertTrue(payload["layer_distribution"])
        self.assertTrue(payload["language_distribution"])
        self.assertTrue(payload["sample_scatter"])
        self.assertTrue(payload["rule_yield"])


class TestExplorerContract(unittest.TestCase):
    """Contract: explorer state precomputes graph and analytics."""

    def test_build_state_serves_apis(self) -> None:
        """State exposes graph, analytics, samples, and HTML."""
        state = build_state(
            Config(), [_node("a.py", 2)],
            [Edge(source="a.py", target="os", relation="imports", confidence="EXTRACTED")],
        )
        self.assertTrue(state.graph["nodes"])
        self.assertIn("attribution_funnel", state.analytics)
        self.assertTrue(state.samples())
        self.assertIn("force-graph", state.html)


class TestEmbedContract(unittest.TestCase):
    """Contract: offline similarity ranks related files first."""

    def test_near_jaccard_prefers_shared_terms(self) -> None:
        """Files sharing tokens rank above unrelated files."""
        embedder = Embedder(Config())
        corpus = {
            "a.py": "import subprocess socket eval shell",
            "b.py": "import subprocess socket shell exec",
            "c.py": "def render_template html css layout",
        }
        neighbors = embedder.near_jaccard("a.py", corpus, top_k=2)
        self.assertEqual(neighbors[0]["file"], "b.py")

    def test_cluster_groups_similar_files(self) -> None:
        """Near-duplicate files land in one cluster."""
        embedder = Embedder(Config())
        corpus = {
            "a.py": "import subprocess socket shell eval exec alpha",
            "b.py": "import subprocess socket shell eval exec extra",
            "b2.py": "import subprocess socket shell eval exec gamma",
            "c.py": "def render_template html css layout margin",
        }
        clusters = embedder.cluster_jaccard(corpus, threshold=0.05)
        self.assertTrue(any(set(cluster) >= {"a.py", "b.py"} for cluster in clusters))


class TestRebuildContract(unittest.TestCase):
    """Contract: run()/rebuild() writes the explorer into the maps directory."""

    def _run_app(self, tmp: str) -> None:
        """Run the application with heavy sidecars disabled."""
        from readmenator._app import readmenatorApplication

        app = readmenatorApplication(
            Config(
                DIAGRAM_ENABLED=False,
                WIKI_ENABLED=False,
                AGENT_OUTPUT_ENABLED=False,
                VIDEO_ENABLED=False,
                GH_WIKI_ENABLED=False,
            )
        )
        app.run(tmp)

    def test_run_writes_forcegraph_html(self) -> None:
        """The --rebuild path emits maps/graph-force.html plus vendor."""
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "a.py").write_text("import os\n", encoding="utf-8")
            Path(tmp, "b.py").write_text("import a\n", encoding="utf-8")
            self._run_app(tmp)
            output = Path(tmp) / "readmenator-maps" / Config.FORCEGRAPH_OUTPUT
            self.assertTrue(output.is_file())
            self.assertIn("vendor/force-graph.min.js", output.read_text(encoding="utf-8"))
            vendor = Path(tmp) / "readmenator-maps" / "vendor" / "force-graph.min.js"
            self.assertTrue(vendor.is_file())

    def test_run_skips_forcegraph_when_disabled(self) -> None:
        """FORCEGRAPH_ENABLED=False leaves no explorer HTML behind."""
        from readmenator._app import readmenatorApplication

        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "a.py").write_text("import os\n", encoding="utf-8")
            app = readmenatorApplication(
                Config(
                    FORCEGRAPH_ENABLED=False,
                    DIAGRAM_ENABLED=False,
                    WIKI_ENABLED=False,
                    AGENT_OUTPUT_ENABLED=False,
                    VIDEO_ENABLED=False,
                    GH_WIKI_ENABLED=False,
                )
            )
            app.run(tmp)
            self.assertFalse(
                (Path(tmp) / "readmenator-maps" / Config.FORCEGRAPH_OUTPUT).exists()
            )


class TestGalleryCardContract(unittest.TestCase):
    """Contract: the maps gallery index links the force-graph page."""

    def test_publish_appends_extra_card(self) -> None:
        """Extra cards render with gallery styling and relative links."""
        from readmenator._diagrams import DocsSitePublisher

        publisher = DocsSitePublisher(Config())
        html = publisher.render_index(
            "demo",
            {},
            {"files": 2},
            None,
            None,
            [],
            None,
            extra_cards=[
                {
                    "kind": "forcegraph",
                    "title": "Force Graph",
                    "href": "graph-force.html",
                    "description": "Physics-driven explorer.",
                    "meta": "9 nodes | 10 edges",
                }
            ],
        )
        self.assertIn('href="graph-force.html"', html)
        self.assertIn("Force Graph", html)
        self.assertIn("9 nodes | 10 edges", html)

    def test_export_diagrams_writes_forcegraph_and_card(self) -> None:
        """export_diagrams emits the page, vendor lib, and gallery card."""
        from readmenator._app import readmenatorApplication

        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "a.py").write_text("import os\n", encoding="utf-8")
            Path(tmp, "b.py").write_text("import a\n", encoding="utf-8")
            app = readmenatorApplication(
                Config(
                    WIKI_ENABLED=False,
                    AGENT_OUTPUT_ENABLED=False,
                    VIDEO_ENABLED=False,
                    GH_WIKI_ENABLED=False,
                )
            )
            app.export_diagrams(tmp)
            maps_dir = Path(tmp) / "readmenator-maps"
            self.assertTrue((maps_dir / "graph-force.html").is_file())
            self.assertTrue((maps_dir / "vendor" / "force-graph.min.js").is_file())
            index = (maps_dir / "index.html").read_text(encoding="utf-8")
            self.assertIn("graph-force.html", index)


if __name__ == "__main__":
    unittest.main()


class TestForceGraphInspectorPayload(unittest.TestCase):
    """Contract: inspector fields, PageRank, no fake externals, safe thumbnail."""

    def setUp(self) -> None:
        """Build a payload with an unresolved call and an internal dotted import."""
        self.renderer = ForceGraphRenderer(Config())
        self.nodes = [_node("pkg/a.py", 3), _node("pkg/b.py", 1)]
        self.edges = [
            Edge(source="pkg/a.py", target="pkg/b.py", relation="resolved_imports", confidence="EXTRACTED"),
            Edge(source="pkg/a.py", target="pkg.b", relation="imports", confidence="EXTRACTED"),
            Edge(source="pkg/a.py", target="os", relation="imports", confidence="EXTRACTED"),
            Edge(source="pkg/a.py", target="print", relation="calls", confidence="EXTRACTED"),
        ]
        self.payload = self.renderer.build_payload(self.nodes, self.edges)

    def test_forcegraph_file_nodes_carry_inspector_fields(self) -> None:
        """File nodes expose symbols, purpose, and PageRank position."""
        node = [n for n in self.payload["nodes"] if n["id"] == "file:pkg/b.py"][0]
        self.assertEqual(len(node["symbol_list"]), 1)
        self.assertEqual(node["symbol_list"][0]["n"], "sym0")
        self.assertEqual(node["rank_pos"], 1)
        self.assertIn("doc", node)

    def test_forcegraph_externals_exclude_calls_and_internal_imports(self) -> None:
        """Unresolved calls and imports that resolve to project files are not externals."""
        externals = {n["label"] for n in self.payload["nodes"] if n["type"] == "external"}
        self.assertEqual(externals, {"os"})

    def test_forcegraph_privacy_mode_strips_docs(self) -> None:
        """Privacy mode empties file purposes and symbol docs."""
        private = ForceGraphRenderer(Config(PRIVACY_MODE=True)).build_payload(self.nodes, self.edges)
        for node in private["nodes"]:
            if node["type"] == "file":
                self.assertEqual(node["doc"], "")
                self.assertTrue(all("d" not in s for s in node["symbol_list"]))

    def test_forcegraph_thumbnail_escapes_colors(self) -> None:
        """Thumbnail SVG never emits raw markup from node colors."""
        for node in self.payload["nodes"]:
            node["color"] = '"><script>x</script>'
        svg = self.renderer.thumbnail_svg(self.payload)
        self.assertTrue(svg.startswith('<svg class="thumb"'))
        self.assertNotIn("<script>", svg)

    def test_forcegraph_thumbnail_respects_budget(self) -> None:
        """Node and edge caps keep the gallery index small on big projects."""
        capped = ForceGraphRenderer(dataclasses.replace(
            Config(), FORCEGRAPH_THUMB_MAX_NODES=2, FORCEGRAPH_THUMB_MAX_EDGES=1,
        )).thumbnail_svg(self.payload)
        self.assertEqual(capped.count("<circle"), 2)
        self.assertEqual(capped.count("<line"), 1)
        single = ForceGraphRenderer(dataclasses.replace(
            Config(), FORCEGRAPH_THUMB_MAX_NODES=1,
        )).thumbnail_svg(self.payload)
        self.assertEqual(single.count("<circle"), 1)
        self.assertEqual(single.count("<line"), 0)

    def test_forcegraph_render_has_inspector_and_layouts(self) -> None:
        """The explorer ships names, inspector, and the four layouts."""
        html = self.renderer.render(self.payload)
        for token in ("nodeCanvasObject", 'id="inspector"', 'data-layout="cluster"', 'data-layout="radial"', 'data-layout="dag"', "renderInspector"):
            self.assertIn(token, html)


def _inline_script(html: str) -> str:
    """Return the main explorer inline script block (not the viewer modal)."""
    blocks = re.findall(r"<script>(.*?)</script>", html, re.DOTALL)
    for block in blocks:
        if re.search(r"^const SETTINGS=", block, re.MULTILINE):
            return block
    return blocks[-1] if blocks else ""


def _const_json(html: str, name: str) -> object:
    """Parse a payload script element (RAW, ANALYTICS) or an inline const literal of the explorer."""
    element = {"RAW": "fg-data", "ANALYTICS": "fg-analytics"}.get(name)
    if element is not None:
        return read_payload_script(html, element)
    match = re.search(r"^const " + name + r"=(.*);$", _inline_script(html), re.MULTILINE)
    if match is None:
        raise AssertionError(f"const {name} not found")
    return json.loads(match.group(1))


class TestForceGraphExplorerInteraction(unittest.TestCase):
    """Contract: page-side hit-testing, 3D overlay glyphs, edge and path actions."""

    def setUp(self) -> None:
        """Build a payload with a mutual dependency and a layer crossing."""
        self.config = Config()
        self.renderer = ForceGraphRenderer(self.config)
        self.nodes = [_node("pkg/a.py", 3), _node("pkg/b.py", 2), _node("pkg/c.py", 1)]
        self.edges = [
            Edge(source="pkg/a.py", target="pkg/b.py", relation="resolved_imports", confidence="EXTRACTED"),
            Edge(source="pkg/b.py", target="pkg/a.py", relation="resolved_imports", confidence="EXTRACTED"),
            Edge(source="pkg/c.py", target="pkg/a.py", relation="resolved_imports", confidence="EXTRACTED"),
        ]
        self.layers = {"pkg/a.py": "presentation", "pkg/b.py": "data_access", "pkg/c.py": "utility"}
        self.payload = self.renderer.build_payload(self.nodes, self.edges, self.edges, layers=self.layers)
        self.html = self.renderer.render(self.payload)

    def test_explorer_hit_tests_against_live_positions(self) -> None:
        """The engine's throttled shadow-canvas picking is off; the page hit-tests itself."""
        for token in ("enablePointerInteraction(false)", "function hit2D", "function hit3D", "screen2GraphCoords", "__controlPoints"):
            self.assertIn(token, self.html)

    def test_explorer_3d_draws_flat_glyphs_on_overlay(self) -> None:
        """3D hides engine spheres and paints glyphs on a synced overlay canvas."""
        for token in ("nodeVisibility(false)", 'id="overlay"', "function paint3D", "r.render=function", 'controlType:"orbit"'):
            self.assertIn(token, self.html)

    def test_explorer_3d_engine_is_pinned(self) -> None:
        """The 3D CDN URL names an exact release, never a floating major."""
        pinned = re.compile(r"3d-force-graph@\d+\.\d+\.\d+/")
        self.assertRegex(self.config.FORCEGRAPH_CDN_JS_3D, pinned)
        self.assertRegex(self.html, pinned)

    def test_explorer_ships_edge_path_and_lens_actions(self) -> None:
        """Edges, routes, lenses, reach direction, and color modes are wired in."""
        for token in ("function renderEdge", "function renderPath", "function runPath", "stronglyConnected", "LENSES", 'data-color="layer"', 'data-color="language"', 'data-view="3d"', 'id="ctx"', "function setDir", "Path to..."):
            self.assertIn(token, self.html)

    def test_explorer_ships_guided_tour(self) -> None:
        """The tour button, bar, stops builder, keys, deep link and API are wired in."""
        for token in ('id="btn-tour"', 'id="tourbar"', 'id="tour-progress"', "function tourStops", "function tourStart", "function tourStop", 'k==="g"', 'p.get("tour")==="1"', 'p.set("tour","1")', "tour:Object.freeze(", "gEl.addEventListener(\"pointerdown\",tourPause)"):
            self.assertIn(token, self.html)

    def test_explorer_tour_settings_come_from_config(self) -> None:
        """Tour pacing and scope are serialized from Config and can be disabled."""
        settings = _const_json(self.html, "SETTINGS")
        self.assertTrue(settings["tourEnabled"])
        self.assertEqual(settings["tourStepMs"], self.config.FORCEGRAPH_TOUR_STEP_MS)
        self.assertEqual(settings["tourFlyMs"], self.config.FORCEGRAPH_TOUR_FLY_MS)
        self.assertEqual(settings["tourCommunities"], self.config.FORCEGRAPH_TOUR_COMMUNITIES)
        self.assertEqual(settings["tourPathCandidates"], self.config.FORCEGRAPH_TOUR_PATH_CANDIDATES)
        self.assertEqual(settings["tourOrbitSpeed"], self.config.FORCEGRAPH_TOUR_ORBIT_SPEED)
        off = ForceGraphRenderer(dataclasses.replace(self.config, FORCEGRAPH_TOUR_ENABLED=False))
        self.assertFalse(off.page_settings(self.payload)["tourEnabled"])

    def test_explorer_tour_honors_reduced_motion(self) -> None:
        """Reduced motion never autoplays the tour or animates the camera."""
        self.assertIn("TOUR.playing=!reduced", self.html)
        self.assertIn("fly=reduced?0:SETTINGS.tourFlyMs", self.html)
        self.assertIn("c.autoRotate=on?!reduced:S.orbit", self.html)

    def test_explorer_ships_minimap_layout_morph_and_tour_chips(self) -> None:
        """The minimap, force morph, weighted particle speed and stop chips are config driven."""
        for token in (
            'id="minimap"', "function drawMinimap", "screen2GraphCoords", "g2.centerAt",
            "let layoutCharge=SETTINGS.charge", "layoutRaf=requestAnimationFrame(step)",
            "function particleSpeed", "linkDirectionalParticleSpeed(particleSpeed)",
            "function tourChips", 'id="tour-chips"', 'id="btn-share"',
        ):
            self.assertIn(token, self.html)
        settings = _const_json(self.html, "SETTINGS")
        self.assertTrue(settings["minimap"])
        self.assertEqual(settings["minimapW"], self.config.FORCEGRAPH_MINIMAP_WIDTH)
        self.assertEqual(settings["minimapMaxNodes"], self.config.FORCEGRAPH_MINIMAP_MAX_NODES)
        self.assertEqual(settings["layoutMorphMs"], self.config.FORCEGRAPH_LAYOUT_MORPH_MS)
        self.assertEqual(settings["particleSpeed"], self.config.FORCEGRAPH_PARTICLE_SPEED)
        self.assertTrue(settings["tourChips"])
        off = ForceGraphRenderer(dataclasses.replace(
            self.config, FORCEGRAPH_MINIMAP_ENABLED=False, FORCEGRAPH_TOUR_CHIPS=False,
        )).page_settings(self.payload)
        self.assertFalse(off["minimap"])
        self.assertFalse(off["tourChips"])

    def test_explorer_motion_preference_is_live_and_persisted(self) -> None:
        """The viewer Config can turn motion off at runtime without a reload."""
        self.assertIn("let reduced=mediaReduced||SETTINGS.motionEnabled===false", self.html)
        self.assertIn('motion_enabled:"motionEnabled"', self.html)
        self.assertIn('"motionEnabled"]', self.html)
        self.assertIn("reduced=mediaReduced||SETTINGS.motionEnabled===false;fly=reduced?0:SETTINGS.flyMs", self.html)

    def test_explorer_ships_cinema_mode(self) -> None:
        """Cinema mode wires glowing nodes, the CDN bloom pass, stars, key, deep link and API."""
        for token in ('id="btn-cinema"', "function setCinema", "function applyCinema", "function paintStars", "import(SETTINGS.cinemaBloomCdn)", "postProcessingComposer().addPass(pass)", "removePass(CIN.pass)", 'k==="k"', 'p.set("cinema","1")', 'p.get("cinema")==="1"', "cinema:setCinema", "#stage.cinema::after"):
            self.assertIn(token, self.html)

    def test_explorer_cinema_settings_come_from_config(self) -> None:
        """Bloom, star and sphere tuneables are serialized from Config; the CDN is pinned."""
        settings = _const_json(self.html, "SETTINGS")
        self.assertTrue(settings["cinemaEnabled"])
        self.assertEqual(settings["cinemaBloomCdn"], self.config.FORCEGRAPH_CINEMA_BLOOM_CDN_JS)
        self.assertRegex(settings["cinemaBloomCdn"], r"^https://cdn\.jsdelivr\.net/npm/three@\d+\.\d+\.\d+/")
        self.assertEqual(settings["cinemaBloomStrength"], self.config.FORCEGRAPH_CINEMA_BLOOM_STRENGTH)
        self.assertEqual(settings["cinemaStars"], self.config.FORCEGRAPH_CINEMA_STARS)
        self.assertEqual(settings["cinemaLinkOpacity"], self.config.FORCEGRAPH_CINEMA_LINK_OPACITY)
        off = ForceGraphRenderer(dataclasses.replace(self.config, FORCEGRAPH_CINEMA_ENABLED=False))
        self.assertFalse(off.page_settings(self.payload)["cinemaEnabled"])

    def test_explorer_overlay_paints_once_per_scene_render(self) -> None:
        """Post-processing passes re-enter renderer.render; only the graph scene repaints the overlay."""
        self.assertIn("if(!g3||s===g3.scene())paint3D();", self.html)

    def test_explorer_ships_motion_effects(self) -> None:
        """Intro materialisation, selection pulse and hop wave are wired and config driven."""
        for token in ("function startIntro", "function introAlpha", "function linkBorn", "function drawPulse", "function waveScale", "FX.hop[other]=d+1", "FX.pulse=reduced?null:"):
            self.assertIn(token, self.html)
        settings = _const_json(self.html, "SETTINGS")
        self.assertEqual(settings["introMs"], self.config.FORCEGRAPH_INTRO_MS)
        self.assertEqual(settings["pulseMs"], self.config.FORCEGRAPH_PULSE_MS)
        self.assertEqual(settings["waveHopMs"], self.config.FORCEGRAPH_WAVE_HOP_MS)
        self.assertEqual(settings["waveGain"], self.config.FORCEGRAPH_WAVE_GAIN)

    def test_explorer_motion_effects_honor_reduced_motion(self) -> None:
        """Reduced motion skips the intro, the pulse, the wave and the cinema auto-orbit."""
        self.assertIn("FX.intro=fxNow();if(reduced||SETTINGS.introMs<=0)return;", self.html)
        self.assertIn("FX.wave=reduced?0:fxNow()", self.html)
        self.assertIn("if(c&&CIN.on&&!reduced&&!TOUR.on)", self.html)

    def test_explorer_glows_and_flows_by_default(self) -> None:
        """Node halos, ambient flow, the nebula backdrop and default 3D cinema ship enabled."""
        for token in ("function glowSprite", 'ctx.globalCompositeOperation="lighter"', "const AMBIENT=new Set(", "AMBIENT.has(l.key)", "#stage::before{", "@keyframes rm-drift", "SETTINGS.cinemaDefault&&!CIN.off", '.topbar::after{'):
            self.assertIn(token, self.html)
        settings = _const_json(self.html, "SETTINGS")
        self.assertTrue(settings["glow"])
        self.assertTrue(settings["cinemaDefault"])
        self.assertEqual(settings["glowSpread"], self.config.FORCEGRAPH_GLOW_SPREAD)
        self.assertEqual(settings["glowMaxNodes"], self.config.FORCEGRAPH_GLOW_MAX_NODES)
        self.assertEqual(settings["ambientEdges"], self.config.FORCEGRAPH_AMBIENT_EDGES)
        off = ForceGraphRenderer(dataclasses.replace(self.config, FORCEGRAPH_GLOW_ENABLED=False, FORCEGRAPH_CINEMA_DEFAULT=False))
        plain = off.page_settings(self.payload)
        self.assertFalse(plain["glow"])
        self.assertFalse(plain["cinemaDefault"])

    def test_explorer_ambient_motion_honors_reduced_motion(self) -> None:
        """Ambient particles and the drifting backdrop stop under reduced motion."""
        self.assertIn("return !reduced&&!S.hl.size&&!S.selEdge&&!FX.introOn&&AMBIENT.has(l.key)?1:0;", self.html)
        self.assertIn("#stage::before{animation:none}", self.html)

    def test_explorer_settings_come_from_config(self) -> None:
        """Every hit-testing and 3D tuneable is serialized from Config."""
        settings = _const_json(self.html, "SETTINGS")
        self.assertEqual(settings["hitPad"], self.config.FORCEGRAPH_HIT_PADDING_PX)
        self.assertEqual(settings["edgeHitPx"], self.config.FORCEGRAPH_EDGE_HIT_PX)
        self.assertEqual(settings["depthFade"], self.config.FORCEGRAPH_3D_DEPTH_FADE)
        self.assertEqual(settings["flyDistance3d"], self.config.FORCEGRAPH_3D_FLY_DISTANCE)
        self.assertEqual(settings["fitMaxZoom"], self.config.FORCEGRAPH_FIT_MAX_ZOOM)
        self.assertEqual(settings["groupColors"]["layer"]["presentation"], dict(self.config.FORCEGRAPH_LAYER_COLORS)["presentation"])
        self.assertEqual(set(settings["groupColors"]["language"]), {"py"})

    def test_explorer_structural_edges_use_their_own_colors(self) -> None:
        """Membership edges no longer borrow the resolved-import color."""
        palette = dict(self.config.FORCEGRAPH_EDGE_COLORS)
        colors = {e["type"]: e["color"] for e in self.payload["edges"]}
        self.assertEqual(colors["layered_as"], palette["layered_as"])
        self.assertNotEqual(colors["layered_as"], palette["resolved_imports"])

    def test_explorer_placeholders_inside_data_are_left_alone(self) -> None:
        """A doc that mentions template tokens cannot inject JSON into the page."""
        node = [n for n in self.payload["nodes"] if n["type"] == "file"][0]
        node["doc"] = "Fills __SETTINGS__, __DATA__ and __TITLE__ placeholders."
        html = self.renderer.render(self.payload, title="T")
        raw = _const_json(html, "RAW")
        docs = [n.get("doc") for n in raw["nodes"]]
        self.assertIn("Fills __SETTINGS__, __DATA__ and __TITLE__ placeholders.", docs)
        self.assertIsInstance(_const_json(html, "SETTINGS"), dict)

    def test_explorer_data_cannot_close_the_script(self) -> None:
        """Angle brackets in payload text are unicode-escaped in the inline script."""
        node = [n for n in self.payload["nodes"] if n["type"] == "file"][0]
        node["doc"] = "</script><script>alert(1)</script>"
        html = self.renderer.render(self.payload)
        self.assertNotIn("</script><script>alert(1)", html)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_explorer_script_is_valid_javascript(self) -> None:
        """The inline explorer script parses cleanly with node --check."""
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "explorer.js"
            script.write_text(_inline_script(self.html), encoding="utf-8")
            result = subprocess.run(["node", "--check", str(script)], capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr)
