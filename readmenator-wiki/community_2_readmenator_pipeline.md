# readmenator: _pipeline

*Community 2 | 25 files | cohesion 0.28*

## Definition

This community groups 25 file(s) rooted at `readmenator` with dominant language py (cohesion 0.28). Central symbols: `AgentInjector`, `AnalyzerFactory`, `DeclaredRule`, `DeepAnalysisRunner`, `GraphAnalyzer`, `HebbianMemory`, `MemoryNote`, `PolyglotScanner`. Core file: `tests/test_security.py` (68 symbols). Documented purpose: Injects KNOWLEDGE_BASE.md references into AI agent instruction files.  Detects common AI agent configuration files (AGENTS.md, CLAUDE.md, .cursorrules, etc.) an.

## Files

### `readmenator` (13 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/_agent_injector.py` | py | infrastructure | 14 | yes |
| `readmenator/_analyzer.py` | py | utility | 23 | yes |
| `readmenator/_hebbian.py` | py | utility | 12 | yes |
| `readmenator/_memory.py` | py | utility | 31 | yes |
| `readmenator/_pipeline.py` | py | utility | 59 | yes |
| `readmenator/_progress.py` | py | utility | 22 | yes |
| `readmenator/_readme_injector.py` | py | infrastructure | 11 | yes |
| `readmenator/_scanner.py` | py | utility | 17 | yes |
| `readmenator/_security.py` | py | utility | 32 | yes |
| `readmenator/_skill_installer.py` | py | utility | 7 | yes |

### `tests` (12 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_agent_injector.py` | py | testing | 38 | yes |
| `tests/test_agent_output.py` | py | testing | 45 | no |
| `tests/test_analyzer.py` | py | testing | 14 | yes |
| `tests/test_hebbian.py` | py | testing | 20 | yes |
| `tests/test_memory.py` | py | testing | 17 | yes |
| `tests/test_progress.py` | py | testing | 25 | no |
| `tests/test_readme_injector.py` | py | testing | 29 | yes |
| `tests/test_scanner.py` | py | testing | 21 | no |
| `tests/test_security.py` | py | testing | 68 | yes |
| `tests/test_taint.py` | py | testing | 10 | no |

*... and 5 more files in this community.*


## Key Symbols

- `ensure_readmenator_installed` (function, `readmenator/_agent_injector.py:120`) `def ensure_readmenator_installed()` - Check if readmenator is installed via pip; install it if missing.
- `AgentInjector` (class, `readmenator/_agent_injector.py:142`) `class AgentInjector` - Injects a link to KNOWLEDGE_BASE.md into AI agent instruction files.
- `__init__` (method, `readmenator/_agent_injector.py:153`) `def __init__(self, kb_filename, agent_output_dir, agent_files, agent_globs, wiki`
- `inject` (method, `readmenator/_agent_injector.py:173`) `def inject(self, project_root)` - Inject KB reference into all discovered agent files.
- `remove` (method, `readmenator/_agent_injector.py:191`) `def remove(self, project_root)` - Remove KB injection from all discovered agent files.
- `find_agent_files` (method, `readmenator/_agent_injector.py:204`) `def find_agent_files(self, project_root)` - Public accessor: return all detected agent files.
- `_find_agent_files` (method, `readmenator/_agent_injector.py:208`) `def _find_agent_files(self, root)`
- `_inject_single` (method, `readmenator/_agent_injector.py:222`) `def _inject_single(self, path)`
- `_extract_current_injection` (method, `readmenator/_agent_injector.py:260`) `def _extract_current_injection(content)`
- `_remove_old_injection` (method, `readmenator/_agent_injector.py:269`) `def _remove_old_injection(content)`
- `_remove_single` (method, `readmenator/_agent_injector.py:279`) `def _remove_single(self, path)`
- `_build_injection` (method, `readmenator/_agent_injector.py:295`) `def _build_injection(self, fmt)`
- `_build_mdc_injection` (method, `readmenator/_agent_injector.py:318`) `def _build_mdc_injection(self)` - Build Cursor .mdc injection body (frontmatter added separately).
- `_prepend_mdc_frontmatter` (method, `readmenator/_agent_injector.py:323`) `def _prepend_mdc_frontmatter(content, injection)` - Prepend Cursor frontmatter so the rule is auto-attached.
- `dominant_directory` (function, `readmenator/_analyzer.py:22`) `def dominant_directory(file_ids)` - Return the most informative directory label for a set of files.
- `_is_test_path` (function, `readmenator/_analyzer.py:40`) `def _is_test_path(file_id)` - Return whether a project path looks like a test file or lives under tests/.
- `GraphAnalyzer` (class, `readmenator/_analyzer.py:46`) `class GraphAnalyzer` - Deterministic graph analysis over scanned nodes and edges.
- `__init__` (method, `readmenator/_analyzer.py:54`) `def __init__(self, config)` - Initialise with application configuration.
- `analyze` (method, `readmenator/_analyzer.py:62`) `def analyze(self, nodes, edges, resolved_edges)` - Run the full analysis pipeline and return structured results.
- `_build_adjacency` (method, `readmenator/_analyzer.py:115`) `def _build_adjacency(self, nodes, edges)` - Build an undirected adjacency map from import edges.
- `_build_reverse_adjacency` (method, `readmenator/_analyzer.py:129`) `def _build_reverse_adjacency(self, adjacency)` - Build a directed reverse adjacency (incoming edges) map.
- `_compute_god_nodes` (method, `readmenator/_analyzer.py:139`) `def _compute_god_nodes(self, nodes, adjacency, reverse_adjacency)` - Compute the most central nodes using combined degree centrality.
- `_detect_communities` (method, `readmenator/_analyzer.py:161`) `def _detect_communities(self, nodes, adjacency)` - Detect communities using label propagation.
- `_finalize_communities` (method, `readmenator/_analyzer.py:213`) `def _finalize_communities(self, labels, adjacency)` - Group labels, fold tiny groups, drop undersized ones, renumber by size.
- `_louvain` (method, `readmenator/_analyzer.py:233`) `def _louvain(self, file_ids, adjacency)` - Partition files by greedy modularity optimisation (Louvain method).
- `partition` (method, `readmenator/_analyzer.py:268`) `def partition(self, ids, adjacency)` - Partition an arbitrary undirected id graph with deterministic Louvain.
- `_louvain_pass` (method, `readmenator/_analyzer.py:282`) `def _louvain_pass(self, graph, resolution, epsilon)` - Run Louvain local moves on one level and return a compact partition.
- `_aggregate` (method, `readmenator/_analyzer.py:322`) `def _aggregate(graph, partition)` - Collapse each community into one weighted super node.
- `_merge_small_communities` (method, `readmenator/_analyzer.py:334`) `def _merge_small_communities(self, groups, adjacency, weights)` - Fold communities smaller than COMMUNITY_MERGE_BELOW into their best neighbor.
- `_vote_weights` (method, `readmenator/_analyzer.py:381`) `def _vote_weights(self, file_ids, adjacency)` - Return each node's label-propagation vote weight.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 40
- Cross-boundary resolved imports (EXTRACTED): 104

## Connections

- [EXTRACTED] depends_on community 4 <-> 2 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_readme_injector.py.
- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: readmenator/_agent_output.py imports readmenator/_security.py.
- [EXTRACTED] depends_on community 2 <-> 1 (strength 0.9): Extracted import edge crosses communities: readmenator/_analyzer.py imports readmenator/_models.py.
- [EXTRACTED] depends_on community 2 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/_pipeline.py imports readmenator/_analytics.py.
- [EXTRACTED] depends_on community 2 <-> 5 (strength 0.9): Extracted import edge crosses communities: readmenator/_pipeline.py imports readmenator/_apidocs.py.
- [EXTRACTED] depends_on community 2 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_pipeline.py imports readmenator/_embed.py.

## Risks

- [taint high] `readmenator/_agent_injector.py` -> `readmenator/_agent_injector.py` via `subprocess` (0 hops)

## Open Questions

- Why do 5 file(s) lack file-level docs (e.g. `tests/test_agent_output.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `readmenator/_agent_injector.py` still required, or can it be isolated?
- What would break if the most connected file in readmenator: _pipeline changed?
- Should readmenator: _pipeline be split, given cohesion 0.28?

## Sources

- `readmenator/_agent_injector.py`
- `readmenator/_analyzer.py`
- `readmenator/_hebbian.py`
- `readmenator/_memory.py`
- `readmenator/_pipeline.py`
- `readmenator/_progress.py`
- `readmenator/_readme_injector.py`
- `readmenator/_scanner.py`
- `readmenator/_security.py`
- `readmenator/_skill_installer.py`
- `readmenator/_taint.py`
- `readmenator/_walk.py`
- `readmenator/_wiki.py`
- `tests/test_agent_injector.py`
- `tests/test_agent_output.py`
- `tests/test_analyzer.py`
- `tests/test_hebbian.py`
- `tests/test_memory.py`
- `tests/test_progress.py`
- `tests/test_readme_injector.py`
- *... and 5 more*
