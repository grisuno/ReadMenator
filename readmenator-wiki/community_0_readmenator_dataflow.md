# readmenator: _dataflow

*Community 0 | 35 files | cohesion 0.28*

## Definition

This community groups 35 file(s) rooted at `readmenator` with dominant language py (cohesion 0.28). Central symbols: `AnalyticsBuilder`, `ArchitectureLinter`, `ConceptExtractor`, `Config`, `CursorRulesGenerator`, `DataflowAnalyzer`, `DeadCodeStripper`, `Embedder`. Core file: `tests/test_parsers.py` (87 symbols). Documented purpose: Corpus analytics aggregations for the readmenator knowledge graph.  Computes the explorer dashboard payloads (attribution funnel, distributions, scatter, rule y.

## Files

### `readmenator` (18 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/_analytics.py` | py | utility | 9 | yes |
| `readmenator/_concepts.py` | py | utility | 8 | yes |
| `readmenator/_config.py` | py | infrastructure | 1 | yes |
| `readmenator/_cursorrules_generator.py` | py | utility | 8 | yes |
| `readmenator/_dataflow.py` | py | data_access | 21 | yes |
| `readmenator/_dead_code.py` | py | utility | 5 | yes |
| `readmenator/_embed.py` | py | utility | 11 | yes |
| `readmenator/_exclusions.py` | py | utility | 11 | yes |
| `readmenator/_explorer.py` | py | utility | 14 | yes |
| `readmenator/_exporter.py` | py | utility | 16 | yes |

### `tests` (17 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_cache.py` | py | testing | 22 | yes |
| `tests/test_concepts.py` | py | testing | 8 | no |
| `tests/test_config.py` | py | testing | 6 | no |
| `tests/test_cursorrules.py` | py | testing | 12 | yes |
| `tests/test_dataflow.py` | py | testing | 47 | no |
| `tests/test_dead_code.py` | py | testing | 15 | yes |
| `tests/test_docscheck.py` | py | testing | 24 | yes |
| `tests/test_exporter.py` | py | testing | 15 | yes |
| `tests/test_hotspots.py` | py | testing | 11 | no |
| `tests/test_interactive_graph.py` | py | testing | 73 | yes |

*... and 15 more files in this community.*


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
- `verb_for_relation` (function, `readmenator/_concepts.py:33`) `def verb_for_relation(relation)` - Return the verb label for a structural edge relation.
- `ConceptExtractor` (class, `readmenator/_concepts.py:38`) `class ConceptExtractor` - Builds a ConceptGraph from scanned nodes and structural edges.
- `__init__` (method, `readmenator/_concepts.py:41`) `def __init__(self, config)` - Store configuration for concept extraction budgets.
- `extract` (method, `readmenator/_concepts.py:47`) `def extract(self, nodes, edges, resolved_edges)` - Build concepts and verb relations from structural topology.
- `_tokens_for_node` (method, `readmenator/_concepts.py:101`) `def _tokens_for_node(self, node)` - Return atomic noun tokens extracted from one file node.
- `_tokenize` (method, `readmenator/_concepts.py:115`) `def _tokenize(self, text)` - Split text atomically into normalised noun tokens.
- `_build_relations` (method, `readmenator/_concepts.py:130`) `def _build_relations(self, edges, file_to_concepts)` - Aggregate structural edges into concept verb relations.
- `_build_dialectic` (method, `readmenator/_concepts.py:169`) `def _build_dialectic(self, concepts, relations)` - Generate deterministic thesis/antithesis/synthesis prompts.
- `Config` (class, `readmenator/_config.py:15`) `class Config` - Single source of truth for all readmenator settings.
- `CursorRulesGenerator` (class, `readmenator/_cursorrules_generator.py:18`) `class CursorRulesGenerator` - Generates a .cursorrules file from architectural analysis.
- `__init__` (method, `readmenator/_cursorrules_generator.py:25`) `def __init__(self, config)`
- `generate` (method, `readmenator/_cursorrules_generator.py:28`) `def generate(self, nodes, edges, analysis, layers, violations, project_root)` - Generate the .cursorrules content string.
- `_build_base_rules` (method, `readmenator/_cursorrules_generator.py:63`) `def _build_base_rules(self)`
- `_extract_layer_constraints` (method, `readmenator/_cursorrules_generator.py:81`) `def _extract_layer_constraints(self, layers)`
- `_extract_analysis_constraints` (method, `readmenator/_cursorrules_generator.py:92`) `def _extract_analysis_constraints(self, analysis)`
- `_extract_violation_rules` (method, `readmenator/_cursorrules_generator.py:107`) `def _extract_violation_rules(self, violations)`
- `_write_file` (method, `readmenator/_cursorrules_generator.py:115`) `def _write_file(self, project_root, content)`
- `_strip_noise` (function, `readmenator/_dataflow.py:96`) `def _strip_noise(line)` - Remove comments and string contents that confuse identifier scans.
- `_strip_block_comments` (function, `readmenator/_dataflow.py:107`) `def _strip_block_comments(content)` - Blank block comments while preserving newlines and line numbers.
- `_blank` (function, `readmenator/_dataflow.py:110`) `def _blank(match)`
- `_strip_sizeof` (function, `readmenator/_dataflow.py:116`) `def _strip_sizeof(line)` - Blank sizeof operands, which never evaluate their argument at runtime.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 54
- Cross-boundary resolved imports (EXTRACTED): 150

## Connections

- [EXTRACTED] depends_on community 1 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/__init__.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 3 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/_agent_output.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: readmenator/_analytics.py imports readmenator/_models.py.
- [EXTRACTED] depends_on community 5 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/_apidocs.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 4 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/_bundlegraph.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 6 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/_githistory.py imports readmenator/_config.py.

## Risks

- [taint high] `readmenator/_diagrams.py` -> `readmenator/_config.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_docbranch.py` -> `readmenator/_config.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_documentation.py` -> `readmenator/_config.py` via `subprocess` (1 hops)
- [taint high] `readmenator/_documentation.py` -> `readmenator/_analytics.py` via `subprocess` (1 hops)
- [layer strict] `tests/test_pages.py` (testing) -> `readmenator/_pages.py` (presentation)

## Open Questions

- Why do 7 file(s) lack file-level docs (e.g. `tests/test_concepts.py`)? What purpose do they serve?
- What would break if the most connected file in readmenator: _dataflow changed?
- Should readmenator: _dataflow be split, given cohesion 0.28?

## Sources

- `readmenator/_analytics.py`
- `readmenator/_concepts.py`
- `readmenator/_config.py`
- `readmenator/_cursorrules_generator.py`
- `readmenator/_dataflow.py`
- `readmenator/_dead_code.py`
- `readmenator/_embed.py`
- `readmenator/_exclusions.py`
- `readmenator/_explorer.py`
- `readmenator/_exporter.py`
- `readmenator/_hotspots.py`
- `readmenator/_layer_rules.py`
- `readmenator/_linter.py`
- `readmenator/_pages.py`
- `readmenator/_provenance.py`
- `readmenator/_refactorizer.py`
- `readmenator/_rule_gen.py`
- `readmenator/_scantext.py`
- `tests/test_cache.py`
- `tests/test_concepts.py`
- *... and 15 more*
