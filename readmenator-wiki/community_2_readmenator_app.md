# readmenator: _app

*Community 2 | 28 files | cohesion 0.33*

## Definition

This community groups 28 file(s) rooted at `readmenator` with dominant language py (cohesion 0.33). Central symbols: `Bm25Index`, `Category`, `CompositeRanker`, `DirectoryWatcher`, `DocProjection`, `EdgeInfo`, `EdgeKind`, `GraphRagBuilder`. Core file: `readmenator/_app.py` (104 symbols). Documented purpose: Launcher shim that runs the readmenator CLI from a source checkout..

## Files

### `readmenator` (15 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/__init__.py` | py | utility | 0 | yes |
| `readmenator/__main__.py` | py | utility | 3 | yes |
| `readmenator/_app.py` | py | utility | 104 | yes |
| `readmenator/_category.py` | py | utility | 26 | yes |
| `readmenator/_explain.py` | py | utility | 3 | yes |
| `readmenator/_graphrag.py` | py | utility | 53 | yes |
| `readmenator/_hypotheses.py` | py | utility | 10 | yes |
| `readmenator/_mcp_server.py` | py | utility | 78 | yes |
| `readmenator/_projections.py` | py | utility | 15 | yes |

### `tests` (11 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_components.py` | py | testing | 37 | yes |
| `tests/test_diagrams.py` | py | testing | 76 | yes |
| `tests/test_gh_wiki.py` | py | testing | 17 | yes |
| `tests/test_graphrag.py` | py | testing | 28 | yes |
| `tests/test_htmlpack.py` | py | testing | 18 | yes |
| `tests/test_integration.py` | py | testing | 16 | no |
| `tests/test_mcp_server.py` | py | testing | 30 | yes |
| `tests/test_query.py` | py | testing | 18 | no |
| `tests/test_ranking.py` | py | testing | 72 | yes |

### `.` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator.py` | py | utility | 0 | yes |

### `readmenator/_schemas` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/_schemas/__init__.py` | py | utility | 3 | yes |

*... and 8 more files in this community.*


## Key Symbols

- `build_parser` (function, `readmenator/__main__.py:18`) `def build_parser()`
- `_run_tests` (function, `readmenator/__main__.py:142`) `def _run_tests()`
- `main` (function, `readmenator/__main__.py:157`) `def main()`
- `readmenatorApplication` (class, `readmenator/_app.py:60`) `class readmenatorApplication`
- `__init__` (method, `readmenator/_app.py:61`) `def __init__(self, config)`
- `ingest_receipts` (method, `readmenator/_app.py:70`) `def ingest_receipts(self, target_dir, receipts_dir)` - Ingest deploynator release receipts into the release layer.
- `_scan` (method, `readmenator/_app.py:99`) `def _scan(self, target_dir)`
- `_scan_with_content` (method, `readmenator/_app.py:107`) `def _scan_with_content(self, target_dir, progress)` - Scan the project with contents and resolve its imports.
- `_analyze_graph` (method, `readmenator/_app.py:131`) `def _analyze_graph(self, nodes, edges, resolved_edges)` - Run the graph analysis, shared by every consumer of one build session.
- `_detect_layers` (method, `readmenator/_app.py:150`) `def _detect_layers(nodes, edges)` - Map files to layers, shared by every consumer of one build session.
- `_resolve_imports` (method, `readmenator/_app.py:162`) `def _resolve_imports(self, nodes, edges, target_dir)` - Link raw import strings to project files.
- `_link_imports` (method, `readmenator/_app.py:178`) `def _link_imports(nodes, edges, target_dir)` - Compute the edges returned by _resolve_imports().
- `_apply_project_config` (method, `readmenator/_app.py:196`) `def _apply_project_config(self, target_dir)` - Ensure readmenator.toml exists and adopt it as project truth.
- `_write_viewer_config` (method, `readmenator/_app.py:227`) `def _write_viewer_config(self, root)` - Write maps config.json from the effective config (never fatal).
- `run` (method, `readmenator/_app.py:245`) `def run(self, target_dir, resolve_imports, run_analysis, run_security, run_v2_an` - Rebuild every output from a single scan of the project.
- `_run_outputs` (method, `readmenator/_app.py:271`) `def _run_outputs(self, target_dir, resolve_imports, run_analysis, run_security,` - Write every output of run() inside the open build session.
- `_tick` (function, `readmenator/_app.py:298`) `def _tick(fraction)` - Advance the outputs stage when a progress reporter is active.
- `check_freshness` (method, `readmenator/_app.py:449`) `def check_freshness(self, target_dir)` - Compare the MANIFEST source fingerprint against the current sources.
- `_maybe_refresh_pages` (method, `readmenator/_app.py:476`) `def _maybe_refresh_pages(self, root)` - Refresh the static docs site that Pages and the docs branch publish.
- `_maybe_update_docs_branch` (method, `readmenator/_app.py:494`) `def _maybe_update_docs_branch(self, root)` - Commit the documentation to its branch and untrack it here (never fatal).
- `_migrate_docs` (method, `readmenator/_app.py:516`) `def _migrate_docs(self, root)` - Stop tracking generated documentation the docs branch already holds.
- `_maybe_publish_github_wiki` (method, `readmenator/_app.py:530`) `def _maybe_publish_github_wiki(self, root)` - Publish generated docs to the GitHub wiki on every run of a git checkout.
- `publish_github_wiki` (method, `readmenator/_app.py:548`) `def publish_github_wiki(self, target_dir, dry_run)` - Mirror the generated wiki, agent docs, and knowledge base to the GitHub wiki.
- `_write_sidecar_outputs` (method, `readmenator/_app.py:564`) `def _write_sidecar_outputs(self, root, findings, analysis_v2)`
- `_write_folder_readmes` (method, `readmenator/_app.py:590`) `def _write_folder_readmes(self, root)` - Write README.md into every generated readmenator-* folder (never fatal).
- `_inject_readme_link` (method, `readmenator/_app.py:605`) `def _inject_readme_link(self, root)`
- `_inject_agent_files` (method, `readmenator/_app.py:615`) `def _inject_agent_files(self, root)`
- `generate_uml_code` (method, `readmenator/_app.py:623`) `def generate_uml_code(self, target_dir, language, output_path)`
- `_log_summary` (method, `readmenator/_app.py:635`) `def _log_summary(self, nodes, edges, root, resolved_edges, analysis, layer_summa`
- `update` (method, `readmenator/_app.py:690`) `def update(self, target_dir, run_security)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 50
- Cross-boundary resolved imports (EXTRACTED): 100

## Connections

- [EXTRACTED] depends_on community 2 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 2 <-> 4 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_project_config.py.
- [EXTRACTED] depends_on community 2 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_components.py.
- [EXTRACTED] depends_on community 2 <-> 5 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_symindex.py.
- [EXTRACTED] depends_on community 2 <-> 1 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_models.py.
- [EXTRACTED] depends_on community 2 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_app.py imports readmenator/_progress.py.

## Risks

- [taint high] `readmenator/_diagrams.py` -> `readmenator/_category.py` via `subprocess` (2 hops)
- [layer strict] `tests/test_components.py` (testing) -> `readmenator/_components.py` (presentation)

## Open Questions

- Why do 3 file(s) lack file-level docs (e.g. `tests/test_integration.py`)? What purpose do they serve?
- What would break if the most connected file in readmenator: _app changed?
- Should readmenator: _app be split, given cohesion 0.33?

## Sources

- `readmenator.py`
- `readmenator/__init__.py`
- `readmenator/__main__.py`
- `readmenator/_app.py`
- `readmenator/_category.py`
- `readmenator/_explain.py`
- `readmenator/_graphrag.py`
- `readmenator/_hypotheses.py`
- `readmenator/_mcp_server.py`
- `readmenator/_projections.py`
- `readmenator/_query.py`
- `readmenator/_rank.py`
- `readmenator/_receipts.py`
- `readmenator/_schemas/__init__.py`
- `readmenator/_uncertainty.py`
- `readmenator/_watcher.py`
- `readmenator/_yaralite.py`
- `tests/test_components.py`
- `tests/test_diagrams.py`
- `tests/test_gh_wiki.py`
- *... and 8 more*
