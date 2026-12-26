# readmenator: _diagrams

*Community 3 | 24 files | cohesion 0.40*

## Definition

This community groups 24 file(s) rooted at `readmenator` with dominant language py (cohesion 0.40). Central symbols: `AnalyticsBuilder`, `BundleGraphRenderer`, `BundleLayout`, `DocsSitePublisher`, `ExclusionEntry`, `ExclusionList`, `ExplorerState`, `ForceAtlas2Settings`. Core file: `readmenator/_diagrams.py` (98 symbols). Documented purpose: Corpus analytics aggregations for the readmenator knowledge graph.  Computes the explorer dashboard payloads (attribution funnel, distributions, scatter, rule y.

## Files

### `readmenator` (17 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/_analytics.py` | py | utility | 9 | yes |
| `readmenator/_bundlegraph.py` | py | utility | 8 | yes |
| `readmenator/_bundlegraph_page.py` | py | presentation | 0 | yes |
| `readmenator/_diagrams.py` | py | utility | 98 | yes |
| `readmenator/_exclusions.py` | py | utility | 11 | yes |
| `readmenator/_explorer.py` | py | utility | 14 | yes |
| `readmenator/_exporter.py` | py | utility | 16 | yes |
| `readmenator/_forcegraph.py` | py | utility | 23 | yes |
| `readmenator/_forcegraph_page.py` | py | presentation | 0 | yes |
| `readmenator/_graphlayout.py` | py | utility | 42 | yes |
| `readmenator/_htmlpack.py` | py | utility | 5 | yes |
| `readmenator/_project_config.py` | py | infrastructure | 18 | yes |
| `readmenator/_provenance.py` | py | utility | 10 | yes |

### `tests` (7 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_bundlegraph.py` | py | testing | 31 | yes |
| `tests/test_exporter.py` | py | testing | 15 | yes |
| `tests/test_graphlayout.py` | py | testing | 33 | yes |
| `tests/test_interactive_graph.py` | py | testing | 73 | yes |
| `tests/test_layout_quality.py` | py | testing | 16 | yes |
| `tests/test_project_config.py` | py | testing | 33 | yes |
| `tests/test_sourceview.py` | py | testing | 23 | yes |

*... and 4 more files in this community.*


## Key Symbols

- `AnalyticsBuilder` (class, `readmenator/_analytics.py:25`) `class AnalyticsBuilder` - Builds analytics payloads from scanned topology and findings.
- `__init__` (method, `readmenator/_analytics.py:28`) `def __init__(self, config)` - Initialise with application configuration.
- `build` (method, `readmenator/_analytics.py:36`) `def build(self, nodes, edges, resolved_edges, analysis, findings, layers, v2, ho` - Build the full analytics payload.
- `_layer_distribution` (method, `readmenator/_analytics.py:100`) `def _layer_distribution(self, nodes, layers)` - Count files per architectural layer.
- `_language_distribution` (method, `readmenator/_analytics.py:112`) `def _language_distribution(self, nodes)` - Count files per programming language.
- `_hotspot_ranking` (method, `readmenator/_analytics.py:120`) `def _hotspot_ranking(self, nodes, fan_in, fan_out, hotspots)` - Rank files by combined symbol and connectivity weight.
- `_rule_yield` (method, `readmenator/_analytics.py:152`) `def _rule_yield(self, findings)` - Count security findings per rule with severity breakdown.
- `_size_bands` (method, `readmenator/_analytics.py:164`) `def _size_bands(self, nodes)` - Bucket files by symbol-count bands.
- `_scatter` (method, `readmenator/_analytics.py:181`) `def _scatter(self, nodes, fan_in, fan_out, layers)` - Build a file scatter of symbols versus connectivity.
- `_json_script` (function, `readmenator/_bundlegraph.py:39`) `def _json_script(value)` - Serialize a value for an inline script, escaping angle brackets.
- `BundleGraphRenderer` (class, `readmenator/_bundlegraph.py:51`) `class BundleGraphRenderer` - Builds the bundle payload and renders the edge bundle explorer page.
- `__init__` (method, `readmenator/_bundlegraph.py:54`) `def __init__(self, config)` - Initialise with application configuration.
- `build_payload` (method, `readmenator/_bundlegraph.py:63`) `def build_payload(self, force_payload)` - Derive the bundle payload from a force-graph payload.
- `page_settings` (method, `readmenator/_bundlegraph.py:184`) `def page_settings(self, force_payload, explorer_href, live_api)` - Collect the page settings serialized into the HTML.
- `render` (method, `readmenator/_bundlegraph.py:239`) `def render(self, force_payload, title, home_href, explorer_href, live_api)` - Render the standalone edge bundle explorer HTML document.
- `write` (method, `readmenator/_bundlegraph.py:284`) `def write(self, output_path, force_payload, title, home_href, explorer_href)` - Write the edge bundle explorer HTML document.
- `thumbnail_svg` (method, `readmenator/_bundlegraph.py:310`) `def thumbnail_svg(self, force_payload)` - Render a small circular bundle preview as inline SVG.
- `_escape_markup` (function, `readmenator/_diagrams.py:33`) `def _escape_markup(value)` - Escape text for HTML and tooltip embedding.
- `_json_payload` (function, `readmenator/_diagrams.py:45`) `def _json_payload(payload)` - Serialize a payload for safe inline script embedding.
- `_fill_template` (function, `readmenator/_diagrams.py:57`) `def _fill_template(template, values)` - Substitute __KEY__ placeholders in a single pass.
- `_role_color` (function, `readmenator/_diagrams.py:76`) `def _role_color(role, config)` - Return the stroke color for a semantic role.
- `MapNode` (class, `readmenator/_diagrams.py:90`) `class MapNode` - Single authored node in a system map.
- `MapEdge` (class, `readmenator/_diagrams.py:123`) `class MapEdge` - Single authored directed relationship in a system map.
- `MapView` (class, `readmenator/_diagrams.py:140`) `class MapView` - Single guided chapter over authored topology.
- `SystemMap` (class, `readmenator/_diagrams.py:157`) `class SystemMap` - Typed intermediate representation of one diagram.
- `MapDiagnostic` (class, `readmenator/_diagrams.py:178`) `class MapDiagnostic` - Single machine-readable validation diagnostic.
- `MapReceipt` (class, `readmenator/_diagrams.py:195`) `class MapReceipt` - Deterministic validation receipt for a system map.
- `MapDelta` (class, `readmenator/_diagrams.py:212`) `class MapDelta` - Before and after comparison between two maps of the same kind.
- `SystemMapValidator` (class, `readmenator/_diagrams.py:232`) `class SystemMapValidator` - Deterministic validator for system map intermediate representations.
- `__init__` (method, `readmenator/_diagrams.py:235`) `def __init__(self, config)` - Initialise the validator with application configuration.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 61
- Cross-boundary resolved imports (EXTRACTED): 88

## Connections

- [EXTRACTED] depends_on community 4 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_project_config.py.
- [EXTRACTED] depends_on community 0 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/__main__.py imports readmenator/_project_config.py.
- [EXTRACTED] depends_on community 3 <-> 1 (strength 0.9): Extracted import edge crosses communities: readmenator/_analytics.py imports readmenator/_models.py.
- [EXTRACTED] depends_on community 5 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/_apidocs_page.py imports readmenator/_htmlpack.py.
- [EXTRACTED] depends_on community 2 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/_pipeline.py imports readmenator/_analytics.py.
- [EXTRACTED] depends_on community 6 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/_video.py imports readmenator/_graphlayout.py.

## Risks

- [taint high] `readmenator/_diagrams.py` -> `readmenator/_diagrams.py` via `subprocess` (0 hops)
- [taint high] `readmenator/_diagrams.py` -> `readmenator/_config.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_diagrams.py` -> `readmenator/_folder_readme.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_diagrams.py` -> `readmenator/_htmlpack.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_diagrams.py` -> `readmenator/_models.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_diagrams.py` -> `readmenator/_project_config.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_diagrams.py` -> `readmenator/_viewer_ui.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_diagrams.py` -> `readmenator/_category.py` via `subprocess` (2 hops)
- [cycle] `readmenator/__init__.py` -> `readmenator/_app.py` -> `readmenator/_bundlegraph.py` -> `readmenator/_forcegraph.py` -> `readmenator/_graphlayout.py` -> `readmenator/__init__.py`
- [layer strict] `tests/test_layout_quality.py` (testing) -> `readmenator/_forcegraph_page.py` (presentation)
- [layer strict] `tests/test_project_config.py` (testing) -> `readmenator/_viewer_ui.py` (presentation)
- [layer strict] `tests/test_project_config.py` (testing) -> `readmenator/_viewer_ui.py` (presentation)
- [layer strict] `tests/test_project_config.py` (testing) -> `readmenator/_viewer_ui.py` (presentation)
- [layer strict] `tests/test_project_config.py` (testing) -> `readmenator/_forcegraph_page.py` (presentation)
- [layer strict] `tests/test_project_config.py` (testing) -> `readmenator/_bundlegraph_page.py` (presentation)

## Open Questions

- Can the cycle `readmenator/__init__.py` -> `readmenator/_app.py` -> `readmenator/_bundlegraph.py` -> `readmenator/_forcegraph.py` -> `readmenator/_graphlayout.py` be broken with an interface?
- Is the dangerous import `subprocess` in `readmenator/_diagrams.py` still required, or can it be isolated?
- What would break if the most connected file in readmenator: _diagrams changed?
- Should readmenator: _diagrams be split, given cohesion 0.40?

## Sources

- `readmenator/_analytics.py`
- `readmenator/_bundlegraph.py`
- `readmenator/_bundlegraph_page.py`
- `readmenator/_diagrams.py`
- `readmenator/_exclusions.py`
- `readmenator/_explorer.py`
- `readmenator/_exporter.py`
- `readmenator/_forcegraph.py`
- `readmenator/_forcegraph_page.py`
- `readmenator/_graphlayout.py`
- `readmenator/_htmlpack.py`
- `readmenator/_project_config.py`
- `readmenator/_provenance.py`
- `readmenator/_scantext.py`
- `readmenator/_sourceview.py`
- `readmenator/_viewer_ui.py`
- `readmenator/_yaralite.py`
- `tests/test_bundlegraph.py`
- `tests/test_exporter.py`
- `tests/test_graphlayout.py`
- *... and 4 more*
