# readmenator: _pipeline

*Community 0 | 51 files | cohesion 0.42*

## Definition

This community groups 51 file(s) rooted at `readmenator` with dominant language py (cohesion 0.42). Central symbols: `AnalyticsBuilder`, `AnalyzerFactory`, `ConceptExtractor`, `Config`, `DataflowAnalyzer`, `DeclaredRule`, `DeepAnalysisRunner`, `DocsBranchPublisher`. Core file: `tests/test_parsers.py` (87 symbols). Documented purpose: Corpus analytics aggregations for the readmenator knowledge graph.  Computes the explorer dashboard payloads (attribution funnel, distributions, scatter, rule y.

## Files

### `readmenator` (29 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/_analytics.py` | py | utility | 9 | yes |
| `readmenator/_analyzer.py` | py | utility | 23 | yes |
| `readmenator/_concepts.py` | py | utility | 8 | yes |
| `readmenator/_config.py` | py | infrastructure | 1 | yes |
| `readmenator/_dataflow.py` | py | data_access | 21 | yes |
| `readmenator/_docbranch.py` | py | utility | 28 | yes |
| `readmenator/_docmigrate.py` | py | utility | 9 | yes |
| `readmenator/_embed.py` | py | utility | 11 | yes |
| `readmenator/_exclusions.py` | py | utility | 11 | yes |
| `readmenator/_explorer.py` | py | utility | 14 | yes |

### `tests` (22 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_analyzer.py` | py | testing | 14 | yes |
| `tests/test_concepts.py` | py | testing | 8 | no |
| `tests/test_config.py` | py | testing | 6 | no |
| `tests/test_dataflow.py` | py | testing | 47 | no |
| `tests/test_docbranch.py` | py | testing | 57 | yes |
| `tests/test_exporter.py` | py | testing | 15 | yes |
| `tests/test_hebbian.py` | py | testing | 20 | yes |
| `tests/test_hotspots.py` | py | testing | 11 | no |
| `tests/test_interactive_graph.py` | py | testing | 73 | yes |
| `tests/test_layer_rules.py` | py | testing | 13 | no |

*... and 31 more files in this community.*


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
- `_label_communities` (method, `readmenator/_analyzer.py:398`) `def _label_communities(self, nodes, communities)` - Generate human-readable labels for communities.
- `_core_file` (method, `readmenator/_analyzer.py:426`) `def _core_file(members, node_map)` - Return the stem of a community's most symbol-rich non-test file.
- `_build_community_map` (method, `readmenator/_analyzer.py:441`) `def _build_community_map(self, communities)` - Build a reverse map from file ID to community ID.
- `_compute_cohesion` (method, `readmenator/_analyzer.py:451`) `def _compute_cohesion(self, communities, adjacency)` - Compute cohesion score for each community.
- `_find_surprising_connections` (method, `readmenator/_analyzer.py:476`) `def _find_surprising_connections(self, nodes, adjacency, community_map)` - Find non-obvious cross-community bridges.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 118
- Cross-boundary resolved imports (EXTRACTED): 178

## Connections

- [EXTRACTED] depends_on community 4 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 1 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/_agent_output.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: readmenator/_analytics.py imports readmenator/_models.py.
- [EXTRACTED] depends_on community 5 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/_apidocs.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 3 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/_bundlegraph.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 0 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_pipeline.py imports readmenator/_video.py.

## Risks

- [taint high] `readmenator/_diagrams.py` -> `readmenator/_config.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docbranch.py` -> `readmenator/_docbranch.py` via `subprocess` (0 hops)
- [taint high] `readmenator/_docbranch.py` -> `readmenator/_config.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docbranch.py` -> `readmenator/_gitmeta.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docbranch.py` -> `readmenator/_markedblock.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docmigrate.py` -> `readmenator/_docmigrate.py` via `subprocess` (0 hops)
- [taint high] `readmenator/_docmigrate.py` -> `readmenator/_config.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docmigrate.py` -> `readmenator/_folder_readme.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docmigrate.py` -> `readmenator/_gitmeta.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docmigrate.py` -> `readmenator/_markedblock.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docmigrate.py` -> `readmenator/_pages.py` via `subprocess` (1 hops)
- [layer strict] `tests/test_docbranch.py` (testing) -> `readmenator/_pages.py` (presentation)
- [layer strict] `tests/test_pages.py` (testing) -> `readmenator/_pages.py` (presentation)

## Open Questions

- Why do 11 file(s) lack file-level docs (e.g. `tests/test_concepts.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `readmenator/_docbranch.py` still required, or can it be isolated?
- What would break if the most connected file in readmenator: _pipeline changed?
- Should readmenator: _pipeline be split, given cohesion 0.42?

## Sources

- `readmenator/_analytics.py`
- `readmenator/_analyzer.py`
- `readmenator/_concepts.py`
- `readmenator/_config.py`
- `readmenator/_dataflow.py`
- `readmenator/_docbranch.py`
- `readmenator/_docmigrate.py`
- `readmenator/_embed.py`
- `readmenator/_exclusions.py`
- `readmenator/_explorer.py`
- `readmenator/_exporter.py`
- `readmenator/_hebbian.py`
- `readmenator/_hotspots.py`
- `readmenator/_layer_rules.py`
- `readmenator/_markedblock.py`
- `readmenator/_memory.py`
- `readmenator/_pages.py`
- `readmenator/_pipeline.py`
- `readmenator/_progress.py`
- `readmenator/_provenance.py`
- *... and 31 more*
