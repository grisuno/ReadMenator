# API (page 2 of 3)
Previous: [API.md](API.md)

## readmenator/_gpu.py
Imported by: `readmenator/_embed.py`, `readmenator/_video.py`, `tests/test_gpu.py`
- `cuda_index` (function) `readmenator/_gpu.py:16` `def cuda_index(device)` -- Return the CUDA device index encoded in *device*.
- `torch_device` (function) `readmenator/_gpu.py:33` `def torch_device(enabled, device)` -- Return a torch CUDA device string when enabled and available.
- `cupy_index` (function) `readmenator/_gpu.py:60` `def cupy_index(enabled, device)` -- Return a usable CuPy device index when enabled and available.
- `has_cuda_driver` (function) `readmenator/_gpu.py:84` `def has_cuda_driver(timeout_s)` -- Return True when an NVIDIA driver exposes at least one GPU.
- `nvenc_available` (function) `readmenator/_gpu.py:111` `def nvenc_available(timeout_s)` -- Return True when ffmpeg exposes h264_nvenc and a CUDA GPU exists.
- `video_encoder` (function) `readmenator/_gpu.py:136` `def video_encoder(choice, gpu_enabled, timeout_s)` -- Resolve the mp4 video encoder from Config.
- `encode_args` (function) `readmenator/_gpu.py:156` `def encode_args(encoder, crf, preset)` -- Return the ffmpeg video codec arguments for *encoder*.

## readmenator/_graphlayout.py
Depends on: `readmenator/__init__.py`
Imported by: `readmenator/_bundlegraph.py`, `readmenator/_forcegraph.py`, `readmenator/_video.py`, `tests/test_gpu.py`, `tests/test_graphlayout.py`, `tests/test_layout_quality.py`
- `forceatlas2_frames` (function) `readmenator/_graphlayout.py:84` `def forceatlas2_frames(ids, edges, settings)` -- Run ForceAtlas2 and return evenly spaced layout snapshots.
- `_ArrayOps.__init__` (method) `readmenator/_graphlayout.py:135` `def __init__(self, module, kind, device)` -- Store the backend module, its kind, and optional torch device.
- `_ArrayOps.array` (method) `readmenator/_graphlayout.py:147` `def array(self, values)` -- Create a float64 matrix from nested Python sequences.
- `_ArrayOps.ints` (method) `readmenator/_graphlayout.py:153` `def ints(self, values)` -- Create an integer index vector from a Python sequence.
- `_ArrayOps.empty_ints` (method) `readmenator/_graphlayout.py:159` `def empty_ints(self)` -- Create an empty integer index vector on the backend device.
- `_ArrayOps.ones` (method) `readmenator/_graphlayout.py:163` `def ones(self, n)` -- Create a float64 vector of *n* ones.
- `_ArrayOps.zeros_like` (method) `readmenator/_graphlayout.py:169` `def zeros_like(self, value)` -- Return a zero matrix shaped like *value*.
- `_ArrayOps.ones_like` (method) `readmenator/_graphlayout.py:173` `def ones_like(self, value)` -- Return a ones matrix shaped like *value*.
- `_ArrayOps.add_at` (method) `readmenator/_graphlayout.py:177` `def add_at(self, target, index, value)` -- Accumulate *value* into *target* rows selected by *index*.
- `_ArrayOps.fill_diagonal` (method) `readmenator/_graphlayout.py:191` `def fill_diagonal(self, target)` -- Zero the diagonal of the square matrix *target* in place.
- `_ArrayOps.sqrt` (method) `readmenator/_graphlayout.py:198` `def sqrt(self, value)` -- Element-wise square root.
- `_ArrayOps.log1p` (method) `readmenator/_graphlayout.py:202` `def log1p(self, value)` -- Element-wise log(1 + x).
- `_ArrayOps.scalar` (method) `readmenator/_graphlayout.py:206` `def scalar(self, value)` -- Reduce a scalar array or tensor to a Python float.
- `_ArrayOps.to_list` (method) `readmenator/_graphlayout.py:212` `def to_list(self, value)` -- Copy a matrix back to nested Python lists.
- `fit_frames` (function) `readmenator/_graphlayout.py:359` `def fit_frames(frames, box, margin, trim)` -- Map raw snapshots into a pixel box using the final layout's bounds.
- `interpolate_frames` (function) `readmenator/_graphlayout.py:404` `def interpolate_frames(frames, t)` -- Linear interpolation between snapshots for a progress t in [0, 1].
- `hierarchical_edge_bundling` (function) `readmenator/_graphlayout.py:512` `def hierarchical_edge_bundling(groups, edges, center, radius, beta, samples, group_gap, inner_ratio)` -- Lay leaves on a circle by group and bundle edges through the hierarchy.
- `fibonacci_sphere` (function) `readmenator/_graphlayout.py:567` `def fibonacci_sphere(count)` -- Return count nearly uniform unit vectors on a golden-angle spiral.
- `spherical_edge_bundling` (function) `readmenator/_graphlayout.py:654` `def spherical_edge_bundling(groups, edges, radius, beta, samples, inner_ratio, refine_sweeps, affinity_edges)` -- Lay leaves on a sphere in community caps and bundle edges through the hierarchy.
- `normalize_cloud` (function) `readmenator/_graphlayout.py:724` `def normalize_cloud(points, quantile, max_radius)` -- Center a 3D point cloud, scale a radius quantile to 1, and pull outliers in.
- `bundle_angular_cost` (function) `readmenator/_graphlayout.py:792` `def bundle_angular_cost(groups, edges, group_gap)` -- Total angular length of all edges for a circular group layout.
- `optimize_bundle_order` (function) `readmenator/_graphlayout.py:840` `def optimize_bundle_order(groups, edges, sweeps, passes, group_gap)` -- Reorder groups and members to shorten bundled edges (fewer crossings).
- `refine_sphere_leaves` (function) `readmenator/_graphlayout.py:942` `def refine_sphere_leaves(layout, groups, edges, sweeps)` -- Reassign leaves inside each cap so members face their neighbours.
- `chord_total` (function) `readmenator/_graphlayout.py:967` `def chord_total(leaves)` -- Sum of straight-line edge lengths.

## readmenator/_graphrag.py
Depends on: `readmenator/_analyzer.py`, `readmenator/_category.py`, `readmenator/_config.py`, `readmenator/_models.py`, `readmenator/_purpose.py`, `readmenator/_rank.py`, `readmenator/_resolver.py`
Imported by: `readmenator/_app.py`, `readmenator/_pipeline.py`, `tests/test_graphrag.py`, `tests/test_hebbian.py`, `tests/test_memory.py`
- `GraphRagIndex.to_dict` (method) `readmenator/_graphrag.py:186` `def to_dict(self)` -- Serialise the index into JSON-compatible primitives.
- `GraphRagIndex.from_dict` (method) `readmenator/_graphrag.py:197` `def from_dict(cls, data)` -- Rebuild an index from :meth:`to_dict` output.
- `tokenize` (function) `readmenator/_graphrag.py:240` `def tokenize(text, min_len, stopwords)` -- Split text into lowercase retrieval tokens.
- `Bm25Index.__init__` (method) `readmenator/_graphrag.py:270` `def __init__(self, documents, k1, b)` -- Index token documents.
- `Bm25Index.scores` (method) `readmenator/_graphrag.py:298` `def scores(self, query)` -- Return the BM25 score of every document for the query tokens.
- `GraphRagBuilder.__init__` (method) `readmenator/_graphrag.py:348` `def __init__(self, config)` -- Initialise with application configuration.
- `GraphRagBuilder.build` (method) `readmenator/_graphrag.py:358` `def build(self, nodes, edges, resolved_edges, analysis, layers, findings, analysis_v2, concept_graph, content_map...` -- Build entities, relationships, text units, and community reports.
- `add_relation` (function) `readmenator/_graphrag.py:406` `def add_relation(source, target, relation, description, confidence)` -- Insert a relationship once, keyed by endpoints and relation.
- `resolve_symbol` (function) `readmenator/_graphrag.py:452` `def resolve_symbol(file_id, name)` -- Resolve a symbol name inside a file, else a globally unique name.
- `GraphRagSearcher.__init__` (method) `readmenator/_graphrag.py:945` `def __init__(self, config, index)` -- Prepare lexical indexes and the entity random-walk graph.
- `GraphRagSearcher.choose_mode` (method) `readmenator/_graphrag.py:987` `def choose_mode(self, query)` -- Pick local or global retrieval for a query.
- `GraphRagSearcher.search` (method) `readmenator/_graphrag.py:1004` `def search(self, query, mode, budget_tokens)` -- Run local, global, or automatically chosen retrieval.
- `GraphRagSearcher.local_search` (method) `readmenator/_graphrag.py:1025` `def local_search(self, query, budget_tokens)` -- Entity-centric retrieval: BM25 seeds expanded by Personalized PageRank.
- `GraphRagSearcher.global_search` (method) `readmenator/_graphrag.py:1106` `def global_search(self, query, budget_tokens)` -- Map-reduce over community reports for broad, corpus-level questions.
- `GraphRagStore.__init__` (method) `readmenator/_graphrag.py:1215` `def __init__(self, config)` -- Initialise with application configuration.
- `GraphRagStore.directory` (method) `readmenator/_graphrag.py:1223` `def directory(self, project_root)` -- Return the output directory for a project root.
- `GraphRagStore.write` (method) `readmenator/_graphrag.py:1227` `def write(self, index, project_root)` -- Write index.json, JSONL tables, and REPORTS.md.
- `GraphRagStore.load` (method) `readmenator/_graphrag.py:1257` `def load(self, project_root)` -- Load a previously written index, or None when missing or invalid.
- `GraphRagStore.render_reports` (method) `readmenator/_graphrag.py:1279` `def render_reports(index)` -- Render the community report hierarchy as greppable Markdown.

## readmenator/_hebbian.py
Depends on: `readmenator/_config.py`, `readmenator/_memory.py`
Imported by: `readmenator/_app.py`, `readmenator/_pipeline.py`, `tests/test_hebbian.py`
- `RecallHit.line` (method) `readmenator/_hebbian.py:65` `def line(self)` -- Render the hit as one greppable line.
- `HebbianMemory.__init__` (method) `readmenator/_hebbian.py:77` `def __init__(self, config, memory)` -- Store configuration and the memory reader.
- `HebbianMemory.state_path` (method) `readmenator/_hebbian.py:87` `def state_path(self, project_root)` -- Return the co-activation state file location.
- `HebbianMemory.reinforce` (method) `readmenator/_hebbian.py:129` `def reinforce(self, project_root, winners)` -- Strengthen co-activation between the notes that fired together.
- `HebbianMemory.recall` (method) `readmenator/_hebbian.py:148` `def recall(self, project_root, query, top_k, reinforce_winners)` -- Score notes against the query and reinforce the winners.

## readmenator/_hotspots.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_hotspots.py`
- `HotspotAnalyzer.__init__` (method) `readmenator/_hotspots.py:31` `def __init__(self, config)`
- `HotspotAnalyzer.analyze_hotspots` (method) `readmenator/_hotspots.py:34` `def analyze_hotspots(self, nodes, edges, resolved_edges)` -- Rank files by combined complexity and centrality scores.
- `HotspotAnalyzer.detect_cycles` (method) `readmenator/_hotspots.py:90` `def detect_cycles(self, nodes, resolved_edges)` -- Detect cycles in the resolved import graph using DFS.
- `HotspotAnalyzer.analyze_change_impact` (method) `readmenator/_hotspots.py:155` `def analyze_change_impact(self, nodes, resolved_edges)` -- Compute change impact for every file in the project.

## readmenator/_htmlpack.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/_apidocs_page.py`, `readmenator/_bundlegraph.py`, `readmenator/_diagrams.py`, `readmenator/_flowpage.py`, `readmenator/_forcegraph.py`, `tests/test_bundlegraph.py`, `tests/test_htmlpack.py`, `tests/test_interactive_graph.py`
- `escape_json_for_script` (function) `readmenator/_htmlpack.py:49` `def escape_json_for_script(text, chars)` -- Escape JSON text so it can never close or confuse a script element.
- `should_compress` (function) `readmenator/_htmlpack.py:64` `def should_compress(raw_size, config)` -- Decide whether a payload of raw_size bytes gets compressed.
- `compress_text` (function) `readmenator/_htmlpack.py:77` `def compress_text(text, config)` -- Gzip and base64-encode text deterministically (mtime fixed at zero).
- `payload_script` (function) `readmenator/_htmlpack.py:92` `def payload_script(element_id, payload, config, compact, escape)` -- Render the script element carrying a page payload.
- `read_payload_script` (function) `readmenator/_htmlpack.py:119` `def read_payload_script(document, element_id)` -- Decode a payload script element from a rendered page (plain or gzip+base64).

## readmenator/_hypotheses.py
Depends on: `readmenator/_receipts.py`
Imported by: `tests/test_receipts.py`
- `Hypothesis.from_dict` (method) `readmenator/_hypotheses.py:33` `def from_dict(cls, data)`
- `Hypothesis.to_dict` (method) `readmenator/_hypotheses.py:49` `def to_dict(self)`
- `HypothesisVerdict.to_dict` (method) `readmenator/_hypotheses.py:64` `def to_dict(self)`
- `HypothesisValidator.__init__` (method) `readmenator/_hypotheses.py:84` `def __init__(self, known_edges, known_symbols)`
- `HypothesisValidator.validate` (method) `readmenator/_hypotheses.py:92` `def validate(self, hypothesis, allow_assumed)`
- `HypothesisValidator.validate_json` (method) `readmenator/_hypotheses.py:126` `def validate_json(self, raw_json, allow_assumed)` -- Validate a JSON list (or single object) of LLM proposals.

## readmenator/_layer_rules.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_layer_rules.py`
- `LayerRuleEngine.__init__` (method) `readmenator/_layer_rules.py:36` `def __init__(self, config)`
- `LayerRuleEngine.detect_violations` (method) `readmenator/_layer_rules.py:39` `def detect_violations(self, nodes, edges, resolved_edges, layers)` -- Detect architectural layer violations.
- `LayerRuleEngine.violation_summary` (method) `readmenator/_layer_rules.py:111` `def violation_summary(violations)` -- Summarise violations by severity.

## readmenator/_layers.py
Depends on: `readmenator/_models.py`
Imported by: `readmenator/_app.py`, `readmenator/_components.py`, `readmenator/_cursorrules_generator.py`, `readmenator/_linter.py`, `readmenator/_mcp_server.py`, `readmenator/_pipeline.py`, `tests/test_agent_friendliness.py`
- `LayerDetector.detect` (method) `readmenator/_layers.py:83` `def detect(self, nodes, edges)` -- Assign each file node to an architectural layer.
- `LayerDetector.layer_summary` (method) `readmenator/_layers.py:189` `def layer_summary(layers)` -- Count files per layer.

## readmenator/_linter.py
Depends on: `readmenator/_config.py`, `readmenator/_layers.py`, `readmenator/_models.py`, `readmenator/_symindex.py`
Imported by: `readmenator/_app.py`, `tests/test_linter.py`
- `ArchitectureLinter.__init__` (method) `readmenator/_linter.py:34` `def __init__(self, config)`
- `ArchitectureLinter.lint` (method) `readmenator/_linter.py:37` `def lint(self, nodes, edges, resolved_edges, layers, content_map)` -- Run all linter rules and return violations.

## readmenator/_markedblock.py
Imported by: `readmenator/_docbranch.py`, `readmenator/_docmigrate.py`
- `ensure_marked_block` (function) `readmenator/_markedblock.py:16` `def ensure_marked_block(target, begin, end, lines)` -- Create or refresh the block between two marker lines.

## readmenator/_mcp_server.py
Depends on: `readmenator/_app.py`, `readmenator/_config.py`, `readmenator/_layers.py`, `readmenator/_query.py`, `readmenator/_schemas/__init__.py`
Imported by: `readmenator/__init__.py`, `readmenator/__main__.py`, `tests/test_mcp_server.py`
- `MCPError.__init__` (method) `readmenator/_mcp_server.py:68` `def __init__(self, code, message, data)`
- `MCPRequest.__init__` (method) `readmenator/_mcp_server.py:81` `def __init__(self, msg)`
- `MCPRequest.is_notification` (method) `readmenator/_mcp_server.py:88` `def is_notification(self)`
- `MCPRequest.response` (method) `readmenator/_mcp_server.py:91` `def response(self, result)`
- `MCPRequest.error` (method) `readmenator/_mcp_server.py:94` `def error(self, code, message, data)`
- `MCPTool.__init__` (method) `readmenator/_mcp_server.py:102` `def __init__(self, name, description, handler, input_schema)`
- `MCPTool.definition` (method) `readmenator/_mcp_server.py:117` `def definition(self)`
- `MCPTool.call` (method) `readmenator/_mcp_server.py:124` `def call(self, arguments)`
- `MCPPrompt.__init__` (method) `readmenator/_mcp_server.py:129` `def __init__(self, name, description, arguments, handler)`
- `MCPPrompt.definition` (method) `readmenator/_mcp_server.py:135` `def definition(self)`
- `MCPPrompt.render` (method) `readmenator/_mcp_server.py:142` `def render(self, arguments)`
- `MCPResource.__init__` (method) `readmenator/_mcp_server.py:153` `def __init__(self, uri, name, description, mime_type, handler)`
- `MCPResource.definition` (method) `readmenator/_mcp_server.py:167` `def definition(self)`
- `MCPResource.read` (method) `readmenator/_mcp_server.py:175` `def read(self)`
- `MCPServer.__init__` (method) `readmenator/_mcp_server.py:180` `def __init__(self, app, target_dir)`
- `MCPServer.register_tool` (method) `readmenator/_mcp_server.py:189` `def register_tool(self, tool)`
- `MCPServer.register_resource` (method) `readmenator/_mcp_server.py:192` `def register_resource(self, resource)`
- `MCPServer.register_prompt` (method) `readmenator/_mcp_server.py:195` `def register_prompt(self, prompt)`
- `MCPServer.dispatch` (method) `readmenator/_mcp_server.py:292` `def dispatch(self, req)`
- `MCPServer.run` (method) `readmenator/_mcp_server.py:314` `def run(self)`
- `main` (function) `readmenator/_mcp_server.py:1264` `def main()` -- CLI entry point for `readmenator serve <path>`.

## readmenator/_memory.py
Depends on: `readmenator/_config.py`, `readmenator/_gitmeta.py`, `readmenator/_models.py`, `readmenator/_purpose.py`
Imported by: `readmenator/_hebbian.py`, `readmenator/_pipeline.py`, `tests/test_hebbian.py`, `tests/test_memory.py`
- `split_sem` (function) `readmenator/_memory.py:87` `def split_sem(text)` -- Split a note into its body and the ``| sem:`` suffix.
- `sanitize_note` (function) `readmenator/_memory.py:102` `def sanitize_note(text, max_chars)` -- Collapse a note to one safe line that cannot break the preserved block.
- `ProjectMemory.__init__` (method) `readmenator/_memory.py:123` `def __init__(self, config)` -- Initialise with application configuration.
- `ProjectMemory.path` (method) `readmenator/_memory.py:131` `def path(self, project_root)` -- Return the MEMORY.md location for a project root.
- `ProjectMemory.read` (method) `readmenator/_memory.py:135` `def read(self, project_root)` -- Return the current memory file text ("" when missing).
- `ProjectMemory.notes` (method) `readmenator/_memory.py:142` `def notes(self, project_root)` -- Parse the preserved session log into notes.
- `ProjectMemory.remember` (method) `readmenator/_memory.py:168` `def remember(self, project_root, note, kind, today, sem)` -- Append one note to the preserved session log.
- `ProjectMemory.write` (method) `readmenator/_memory.py:252` `def write(self, project_root, generated)` -- Write generated sections while preserving the existing session log.
- `ProjectMemory.build` (method) `readmenator/_memory.py:265` `def build(self, project_root, nodes, analysis, analysis_v2, findings, concept_graph, content_map)` -- Render the generated memory document (with an empty notes block).
- `ProjectMemory.extract_rules` (method) `readmenator/_memory.py:325` `def extract_rules(self, project_root)` -- Extract categorised rule lines from the project's instruction files.
- `ProjectMemory.detect_commands` (method) `readmenator/_memory.py:453` `def detect_commands(self, root, nodes)` -- Detect workflow commands from project manifests.

## readmenator/_mermaid.py
Depends on: `readmenator/_models.py`
Imported by: `readmenator/_documentation.py`, `tests/test_mermaid.py`
- `MermaidRenderer.__init__` (method) `readmenator/_mermaid.py:26` `def __init__(self, max_nodes, max_symbols_per_file, module_style, class_style, function_style, external_style...` -- Initialise rendering budgets and styles.
- `MermaidRenderer.render` (method) `readmenator/_mermaid.py:86` `def render(self, nodes, edges, resolved_edges, analysis)` -- Produce a Mermaid flowchart string and a truncation flag.

## readmenator/_models.py
Depends on: `readmenator/_category.py`
Imported by: `readmenator/__init__.py`, `readmenator/_agent_output.py`, `readmenator/_analytics.py`, `readmenator/_analyzer.py`, `readmenator/_apidocs.py`, `readmenator/_app.py`, `readmenator/_components.py`, `readmenator/_concepts.py`, `readmenator/_cpg.py`, `readmenator/_cursorrules_generator.py`, `readmenator/_dataflow.py`, `readmenator/_dead_code.py`, `readmenator/_diagrams.py`, `readmenator/_documentation.py`, `readmenator/_explorer.py`, `readmenator/_exporter.py`, `readmenator/_flowcharts.py`, `readmenator/_forcegraph.py`, `readmenator/_githistory.py`, `readmenator/_graphrag.py`, `readmenator/_hotspots.py`, `readmenator/_layer_rules.py`, `readmenator/_layers.py`, `readmenator/_linter.py`, `readmenator/_memory.py`, `readmenator/_mermaid.py`, `readmenator/_pipeline.py`, `readmenator/_projections.py`, `readmenator/_provenance.py`, `readmenator/_purpose.py`, `readmenator/_query.py`, `readmenator/_refactorizer.py`, `readmenator/_rule_gen.py`, `readmenator/_sarif.py`, `readmenator/_scanner.py`, `readmenator/_scantext.py`, `readmenator/_security.py`, `readmenator/_sourceview.py`, `readmenator/_symindex.py`, `readmenator/_taint.py`, `readmenator/_uml.py`, `readmenator/_video.py`, `readmenator/_wiki.py`, `readmenator/parsers/_assembly.py`, `readmenator/parsers/_base.py`, `readmenator/parsers/_c.py`, `readmenator/parsers/_csharp.py`, `readmenator/parsers/_dart.py`, `readmenator/parsers/_elixir.py`, `readmenator/parsers/_gdscript.py`, `readmenator/parsers/_go.py`, `readmenator/parsers/_java.py`, `readmenator/parsers/_javascript.py`, `readmenator/parsers/_kotlin.py`, `readmenator/parsers/_lua.py`, `readmenator/parsers/_nim.py`, `readmenator/parsers/_php.py`, `readmenator/parsers/_python.py`, `readmenator/parsers/_ruby.py`, `readmenator/parsers/_rust.py`, `readmenator/parsers/_scala.py`, `readmenator/parsers/_shell.py`, `readmenator/parsers/_swift.py`, `tests/test_agent_friendliness.py`, `tests/test_agent_output.py`, `tests/test_analyzer.py`, `tests/test_apidocs.py`, `tests/test_bundlegraph.py`, `tests/test_components.py`, `tests/test_concepts.py`, `tests/test_cpg.py`, `tests/test_cursorrules.py`, `tests/test_dataflow.py`, `tests/test_dead_code.py`, `tests/test_diagrams.py`, `tests/test_documentation.py`, `tests/test_exporter.py`, `tests/test_flowcharts.py`, `tests/test_graphrag.py`, `tests/test_hotspots.py`, `tests/test_interactive_graph.py`, `tests/test_layer_rules.py`, `tests/test_layout_quality.py`, `tests/test_linter.py`, `tests/test_memory.py`, `tests/test_mermaid.py`, `tests/test_models.py`, `tests/test_parsers_property.py`, `tests/test_query.py`, `tests/test_ranking.py`, `tests/test_refactorizer.py`, `tests/test_rule_gen.py`, `tests/test_sarif.py`, `tests/test_scanner.py`, `tests/test_security.py`, `tests/test_sourceview.py`, `tests/test_symindex.py`, `tests/test_taint.py`, `tests/test_taint_bdd.py`, `tests/test_uml.py`, `tests/test_video.py`, `tests/test_wiki.py`
- `pluralize_symbol_kind` (function) `readmenator/_models.py:101` `def pluralize_symbol_kind(kind, plural_map)` -- Return the plural form of *kind* according to *plural_map*.

## readmenator/_ollama.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/__init__.py`, `readmenator/_components.py`, `readmenator/_pipeline.py`, `tests/test_ollama.py`
- `strip_thinking` (function) `readmenator/_ollama.py:21` `def strip_thinking(text)` -- Remove reasoning-model thinking blocks from a completion.
- `OllamaClient.__init__` (method) `readmenator/_ollama.py:36` `def __init__(self, config)` -- Initialise with application configuration.
- `OllamaClient.enabled` (method) `readmenator/_ollama.py:44` `def enabled(self)` -- Return True when Ollama enrichment is switched on.
- `OllamaClient.available` (method) `readmenator/_ollama.py:48` `def available(self, timeout)` -- Probe the daemon without generating text.
- `OllamaClient.generate` (method) `readmenator/_ollama.py:69` `def generate(self, prompt, system)` -- Generate one completion, bounded and infallible.
- `OllamaClient.describe_component` (method) `readmenator/_ollama.py:104` `def describe_component(self, name, files, symbols, imports)` -- Draft a one-paragraph component description via Ollama.

## readmenator/_pages.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/_app.py`, `readmenator/_docmigrate.py`, `readmenator/_pipeline.py`, `tests/test_docbranch.py`, `tests/test_pages.py`
- `PagesPublisher.__init__` (method) `readmenator/_pages.py:60` `def __init__(self, config, runner)` -- Store configuration and the subprocess runner.
- `PagesPublisher.workflow_path` (method) `readmenator/_pages.py:70` `def workflow_path(self, project_root)` -- Return the workflow file path for a project.
- `PagesPublisher.render_workflow` (method) `readmenator/_pages.py:81` `def render_workflow(self)` -- Render the GitHub Actions Pages workflow.
- `PagesPublisher.ensure_workflow` (method) `readmenator/_pages.py:123` `def ensure_workflow(self, project_root)` -- Write or refresh the marked Pages workflow.
- `PagesPublisher.site_files` (method) `readmenator/_pages.py:159` `def site_files(self, site_dir, base_url, domain)` -- Render the supporting static-site files.
- `PagesPublisher.write_site_files` (method) `readmenator/_pages.py:237` `def write_site_files(self, site_dir, base_url, domain)` -- Write the supporting files, refusing symlinked targets.
- `PagesPublisher.repo_slug` (method) `readmenator/_pages.py:289` `def repo_slug(self, project_root)` -- Resolve ``owner/repo`` through gh, falling back to the origin remote.
- `PagesPublisher.status` (method) `readmenator/_pages.py:307` `def status(self, project_root)` -- Read the current Pages configuration from the GitHub API.
- `PagesPublisher.enable` (method) `readmenator/_pages.py:335` `def enable(self, project_root, domain)` -- Enable or update Pages with GitHub Actions as the build source.
- `PagesPublisher.url` (method) `readmenator/_pages.py:365` `def url(self, project_root)` -- Read the published Pages URL.
- `PagesPublisher.deploy` (method) `readmenator/_pages.py:380` `def deploy(self, project_root, watch)` -- Trigger the Pages workflow and optionally watch the run.
- `PagesPublisher.publish` (method) `readmenator/_pages.py:414` `def publish(self, project_root, enable, watch, domain, dry_run)` -- Prepare the workflow/site files and deploy through gh.

## readmenator/_pipeline.py
Depends on: `readmenator/_agent_injector.py`, `readmenator/_agent_output.py`, `readmenator/_analytics.py`, `readmenator/_analyzer.py`, `readmenator/_apidocs.py`, `readmenator/_apidocs_render.py`, `readmenator/_bundlegraph.py`, `readmenator/_category.py`, `readmenator/_components.py`, `readmenator/_concepts.py`, `readmenator/_config.py`, `readmenator/_cpg.py`, `readmenator/_dataflow.py`, `readmenator/_diagrams.py`, `readmenator/_docbranch.py`, `readmenator/_docmigrate.py`, `readmenator/_docscheck.py`, `readmenator/_documentation.py`, `readmenator/_embed.py`, `readmenator/_exclusions.py`, `readmenator/_exporter.py`, `readmenator/_folder_readme.py`, `readmenator/_forcegraph.py`, `readmenator/_gh_wiki.py`, `readmenator/_graphrag.py`, `readmenator/_hebbian.py`, `readmenator/_hotspots.py`, `readmenator/_layer_rules.py`, `readmenator/_layers.py`, `readmenator/_memory.py`, `readmenator/_models.py`, `readmenator/_ollama.py`, `readmenator/_pages.py`, `readmenator/_progress.py`, `readmenator/_provenance.py`, `readmenator/_rank.py`, `readmenator/_readme_injector.py`, `readmenator/_rule_gen.py`, `readmenator/_sarif.py`, `readmenator/_scanner.py`, `readmenator/_scantext.py`, `readmenator/_security.py`, `readmenator/_skill_installer.py`, `readmenator/_sourceview.py`, `readmenator/_symindex.py`, `readmenator/_taint.py`, `readmenator/_uml.py`, `readmenator/_video.py`, `readmenator/_wiki.py`
Imported by: `readmenator/_app.py`, `tests/test_progress.py`
- `AnalyzerFactory.__init__` (method) `readmenator/_pipeline.py:81` `def __init__(self, config)`
- `AnalyzerFactory.scanner` (method) `readmenator/_pipeline.py:136` `def scanner(self)`
- `AnalyzerFactory.generator` (method) `readmenator/_pipeline.py:142` `def generator(self)`
- `AnalyzerFactory.analyzer` (method) `readmenator/_pipeline.py:148` `def analyzer(self)`
- `AnalyzerFactory.security` (method) `readmenator/_pipeline.py:154` `def security(self)`
- `AnalyzerFactory.exporter` (method) `readmenator/_pipeline.py:160` `def exporter(self)`
- `AnalyzerFactory.taint` (method) `readmenator/_pipeline.py:166` `def taint(self)`
- `AnalyzerFactory.dataflow` (method) `readmenator/_pipeline.py:172` `def dataflow(self)` -- Return the lazily initialised dataflow analyzer.
- `AnalyzerFactory.hotspots` (method) `readmenator/_pipeline.py:179` `def hotspots(self)`
- `AnalyzerFactory.layer_rules` (method) `readmenator/_pipeline.py:185` `def layer_rules(self)`
- `AnalyzerFactory.rule_gen` (method) `readmenator/_pipeline.py:191` `def rule_gen(self)`
- `AnalyzerFactory.sarif` (method) `readmenator/_pipeline.py:197` `def sarif(self)`
- `AnalyzerFactory.cpg` (method) `readmenator/_pipeline.py:203` `def cpg(self)`
- `AnalyzerFactory.layer_detector` (method) `readmenator/_pipeline.py:212` `def layer_detector(self)`
- `AnalyzerFactory.uml` (method) `readmenator/_pipeline.py:218` `def uml(self)`
- `AnalyzerFactory.wiki` (method) `readmenator/_pipeline.py:224` `def wiki(self)` -- Return the lazily initialised agent wiki generator.
- `AnalyzerFactory.readme_injector` (method) `readmenator/_pipeline.py:231` `def readme_injector(self)`
- `AnalyzerFactory.agent_injector` (method) `readmenator/_pipeline.py:264` `def agent_injector(self)`
- `AnalyzerFactory.gh_wiki` (method) `readmenator/_pipeline.py:277` `def gh_wiki(self)` -- Return the lazily initialised GitHub wiki publisher.
- `AnalyzerFactory.agent_output` (method) `readmenator/_pipeline.py:284` `def agent_output(self)`
- `AnalyzerFactory.diagram_builder` (method) `readmenator/_pipeline.py:290` `def diagram_builder(self)` -- Return the lazily initialised system map builder.
- `AnalyzerFactory.diagram_renderer` (method) `readmenator/_pipeline.py:297` `def diagram_renderer(self)` -- Return the lazily initialised interactive map renderer.
- `AnalyzerFactory.diagram_validator` (method) `readmenator/_pipeline.py:304` `def diagram_validator(self)` -- Return the lazily initialised system map validator.
- `AnalyzerFactory.diagram_publisher` (method) `readmenator/_pipeline.py:311` `def diagram_publisher(self)` -- Return the lazily initialised documentation site publisher.
- `AnalyzerFactory.vis_renderer` (method) `readmenator/_pipeline.py:318` `def vis_renderer(self)` -- Return the lazily initialised vis.js network renderer.
- `AnalyzerFactory.video` (method) `readmenator/_pipeline.py:325` `def video(self)` -- Return the lazily initialised cinematic video renderer.
- `AnalyzerFactory.concepts` (method) `readmenator/_pipeline.py:332` `def concepts(self)` -- Return the lazily initialised semantic concept extractor.
- `AnalyzerFactory.forcegraph` (method) `readmenator/_pipeline.py:339` `def forcegraph(self)` -- Return the lazily initialised force-graph renderer.
- `AnalyzerFactory.bundlegraph` (method) `readmenator/_pipeline.py:346` `def bundlegraph(self)` -- Return the lazily initialised edge bundle explorer renderer.
- `AnalyzerFactory.analytics` (method) `readmenator/_pipeline.py:353` `def analytics(self)` -- Return the lazily initialised corpus analytics builder.
- `AnalyzerFactory.scantext` (method) `readmenator/_pipeline.py:360` `def scantext(self)` -- Return the lazily initialised scan-text builder.
- `AnalyzerFactory.provenance` (method) `readmenator/_pipeline.py:367` `def provenance(self)` -- Return the lazily initialised provenance auditor.
- `AnalyzerFactory.exclusions` (method) `readmenator/_pipeline.py:374` `def exclusions(self)` -- Return the lazily initialised FP exclusion list.
- `AnalyzerFactory.embedder` (method) `readmenator/_pipeline.py:381` `def embedder(self)` -- Return the lazily initialised semantic embedder.
- `AnalyzerFactory.graphrag` (method) `readmenator/_pipeline.py:388` `def graphrag(self)` -- Return the lazily initialised GraphRAG index builder.
- `AnalyzerFactory.graphrag_store` (method) `readmenator/_pipeline.py:395` `def graphrag_store(self)` -- Return the lazily initialised GraphRAG index store.
- `AnalyzerFactory.memory` (method) `readmenator/_pipeline.py:402` `def memory(self)` -- Return the lazily initialised project memory.
- `AnalyzerFactory.hebbian` (method) `readmenator/_pipeline.py:409` `def hebbian(self)` -- Return the lazily initialised zero-inference recall engine.
- `AnalyzerFactory.docbranch` (method) `readmenator/_pipeline.py:416` `def docbranch(self)` -- Return the lazily initialised documentation branch publisher.
- `AnalyzerFactory.docmigrate` (method) `readmenator/_pipeline.py:423` `def docmigrate(self)` -- Return the lazily initialised docs migration helper.
- `AnalyzerFactory.pages` (method) `readmenator/_pipeline.py:430` `def pages(self)` -- Return the lazily initialised GitHub Pages publisher.
- `AnalyzerFactory.docscheck` (method) `readmenator/_pipeline.py:437` `def docscheck(self)` -- Return the lazily initialised documentation quality checker.
- `AnalyzerFactory.skills` (method) `readmenator/_pipeline.py:444` `def skills(self)` -- Return the lazily initialised agent skill installer.
- `AnalyzerFactory.sourceview` (method) `readmenator/_pipeline.py:451` `def sourceview(self)` -- Return the lazily initialised source viewer builder.
- `AnalyzerFactory.symindex` (method) `readmenator/_pipeline.py:458` `def symindex(self)` -- Return the lazily initialised symbol index.
- `AnalyzerFactory.components` (method) `readmenator/_pipeline.py:465` `def components(self)` -- Return the lazily initialised component diagram builder.
- `AnalyzerFactory.folder_readme` (method) `readmenator/_pipeline.py:472` `def folder_readme(self)` -- Return the lazily initialised per-folder README writer.
- `AnalyzerFactory.apidocs` (method) `readmenator/_pipeline.py:479` `def apidocs(self)` -- Return the lazily initialised API reference builder.
- `AnalyzerFactory.apidocs_writer` (method) `readmenator/_pipeline.py:486` `def apidocs_writer(self)` -- Return the lazily initialised API reference writer.
- `AnalyzerFactory.ollama` (method) `readmenator/_pipeline.py:493` `def ollama(self)` -- Return the lazily initialised local Ollama client.
- `AnalyzerFactory.build_typed_graph` (method) `readmenator/_pipeline.py:499` `def build_typed_graph(self, nodes, edges, resolved_edges)`
- `AnalyzerFactory.make_ranker` (method) `readmenator/_pipeline.py:509` `def make_ranker(self, typed_graph)` -- Create a CompositeRanker for the given typed graph.
- `AnalyzerFactory.last_category` (method) `readmenator/_pipeline.py:526` `def last_category(self)`
- `AnalyzerFactory.last_typed_graph` (method) `readmenator/_pipeline.py:530` `def last_typed_graph(self)`
- `DeepAnalysisRunner.__init__` (method) `readmenator/_pipeline.py:543` `def __init__(self, factory)`
- `DeepAnalysisRunner.run` (method) `readmenator/_pipeline.py:546` `def run(self, nodes, edges, resolved_edges, layers, content_map, progress)` -- Run every deep analyzer, reporting sub-steps when progress is active.

## readmenator/_progress.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/_app.py`, `readmenator/_pipeline.py`, `readmenator/_scanner.py`, `tests/test_progress.py`
- `format_duration` (function) `readmenator/_progress.py:16` `def format_duration(seconds)` -- Format a duration in seconds as ``MM:SS`` or ``H:MM:SS``.
- `ProgressHandler.emit` (method) `readmenator/_progress.py:36` `def emit(self, record)` -- Write a progress record, preserving normal logging for other records.
- `ProgressReporter.__init__` (method) `readmenator/_progress.py:62` `def __init__(self, config, stream)` -- Initialise the reporter from configuration.
- `ProgressReporter.start` (method) `readmenator/_progress.py:122` `def start(self)` -- Begin the run and render the initial 0% bar.
- `ProgressReporter.scan_total` (method) `readmenator/_progress.py:209` `def scan_total(self, total)` -- Record the number of candidate files before the scan loop.
- `ProgressReporter.scan_progress` (method) `readmenator/_progress.py:214` `def scan_progress(self, processed, scanned, total)` -- Advance the scan stage with the number of processed files.
- `ProgressReporter.set_stage` (method) `readmenator/_progress.py:229` `def set_stage(self, name, fraction, detail)` -- Mark all earlier stages complete and activate *name*.
- `ProgressReporter.advance` (method) `readmenator/_progress.py:251` `def advance(self, name, fraction, detail)` -- Advance the completion of *name* without changing the active stage.
- `ProgressReporter.finish` (method) `readmenator/_progress.py:273` `def finish(self)` -- Render the final 100% bar and detach the handler.
- `ProgressReporter.close` (method) `readmenator/_progress.py:286` `def close(self)` -- Terminate the in-place line on an interrupted run.

## readmenator/_project_config.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/__init__.py`, `readmenator/__main__.py`, `readmenator/_app.py`, `readmenator/_bundlegraph.py`, `readmenator/_diagrams.py`, `readmenator/_flowpage.py`, `readmenator/_forcegraph.py`, `readmenator/_viewer_ui.py`, `tests/test_project_config.py`
- `template_text` (function) `readmenator/_project_config.py:168` `def template_text(config)` -- Render the example ``readmenator.toml`` content from Config defaults.
- `config_path` (function) `readmenator/_project_config.py:309` `def config_path(project_root, config)` -- Return the readmenator.toml path for a project root.
- `ensure_project_config` (function) `readmenator/_project_config.py:323` `def ensure_project_config(project_root, config)` -- Create ``readmenator.toml`` from the template when missing.
- `parse_toml` (function) `readmenator/_project_config.py:473` `def parse_toml(text)` -- Parse TOML text with the stdlib when available, else the mini parser.
- `load_project_config` (function) `readmenator/_project_config.py:567` `def load_project_config(project_root, base)` -- Load ``readmenator.toml`` over a base Config (CLI flags win).
- `display_name` (function) `readmenator/_project_config.py:618` `def display_name(config, fallback)` -- Return the configured project name, falling back to a default.
- `safe_url` (function) `readmenator/_project_config.py:632` `def safe_url(url)` -- Return a URL only when it is an absolute http(s) link.
- `safe_color` (function) `readmenator/_project_config.py:647` `def safe_color(value, fallback)` -- Return a hex color only when it matches #rgb/#rrggbb/#rrggbbaa.
- `branding_css` (function) `readmenator/_project_config.py:665` `def branding_css(config)` -- Return a CSS override block with the configured accent colors.
- `viewer_config_dict` (function) `readmenator/_project_config.py:686` `def viewer_config_dict(config, project_root)` -- Return the viewer-facing subset of Config for maps pages + config.json.
- `write_viewer_config` (function) `readmenator/_project_config.py:740` `def write_viewer_config(maps_dir, config, project_root)` -- Write ``config.json`` beside the maps gallery (never fatal).

## readmenator/_projections.py
Depends on: `readmenator/_category.py`, `readmenator/_models.py`
Imported by: `tests/test_ranking.py`
- `Projection.map_node` (method) `readmenator/_projections.py:23` `def map_node(self, node)` -- Map a code node.
- `Projection.map_morphism` (method) `readmenator/_projections.py:27` `def map_morphism(self, m)` -- Map a morphism.
- `IdentityProjection.map_node` (method) `readmenator/_projections.py:35` `def map_node(self, node)`
- `IdentityProjection.map_morphism` (method) `readmenator/_projections.py:38` `def map_morphism(self, m)`
- `DocProjection.__init__` (method) `readmenator/_projections.py:49` `def __init__(self, documented_ids)`
- `DocProjection.map_node` (method) `readmenator/_projections.py:52` `def map_node(self, node)`
- `DocProjection.map_morphism` (method) `readmenator/_projections.py:57` `def map_morphism(self, m)`
- `RiskProjection.__init__` (method) `readmenator/_projections.py:70` `def __init__(self, fan_in, fan_out, test_files)`
- `RiskProjection.map_node` (method) `readmenator/_projections.py:80` `def map_node(self, node)`
- `RiskProjection.map_morphism` (method) `readmenator/_projections.py:91` `def map_morphism(self, m)`
- `apply_view` (function) `readmenator/_projections.py:95` `def apply_view(category, view_config)` -- Apply a named view to produce a projected category.

## readmenator/_provenance.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_interactive_graph.py`
- `ProvenanceFinding.is_inferred_only` (method) `readmenator/_provenance.py:32` `def is_inferred_only(self)` -- Return True when no static evidence supports the finding.
- `ProvenanceFinding.reading` (method) `readmenator/_provenance.py:37` `def reading(self)` -- Explain which way an inferred-only hit points.
- `ProvenanceAuditor.__init__` (method) `readmenator/_provenance.py:49` `def __init__(self, config)` -- Initialise with application configuration.
- `ProvenanceAuditor.audit` (method) `readmenator/_provenance.py:57` `def audit(self, findings, content_map)` -- Audit findings for evidence provenance.
- `ProvenanceAuditor.summary` (method) `readmenator/_provenance.py:98` `def summary(self, findings)` -- Summarize provenance findings by provenance class.

## readmenator/_purpose.py
Depends on: `readmenator/_models.py`
Imported by: `readmenator/_agent_output.py`, `readmenator/_components.py`, `readmenator/_forcegraph.py`, `readmenator/_graphrag.py`, `readmenator/_memory.py`, `readmenator/_wiki.py`, `tests/test_agent_friendliness.py`
- `is_garbage_doc` (function) `readmenator/_purpose.py:26` `def is_garbage_doc(text)` -- Return True for doc lines that carry no purpose signal.
- `clean_purpose` (function) `readmenator/_purpose.py:43` `def clean_purpose(text)` -- Return the purpose signal of a doc first line, or an empty string.
- `escape_cell` (function) `readmenator/_purpose.py:66` `def escape_cell(text)` -- Escape markdown table breaking characters in one line of text.
- `truncate_words` (function) `readmenator/_purpose.py:78` `def truncate_words(text, max_chars)` -- Truncate text at a word boundary and mark the cut with an ellipsis.
- `first_sentence` (function) `readmenator/_purpose.py:98` `def first_sentence(doc)` -- Return the first clean sentence of the first meaningful paragraph.
- `file_purpose` (function) `readmenator/_purpose.py:140` `def file_purpose(node, max_chars)` -- Return a bounded one-sentence purpose for a file node.

## readmenator/_pytypes.py
Imported by: `readmenator/_apidocs.py`, `readmenator/_flowcharts.py`, `tests/test_flowcharts.py`
- `PythonReceiverTypes.__init__` (method) `readmenator/_pytypes.py:81` `def __init__(self, contents, language)` -- Index every Python file in *contents*.
- `PythonReceiverTypes.classes` (method) `readmenator/_pytypes.py:118` `def classes(self)` -- Return every project class name seen.
- `visit` (function) `readmenator/_pytypes.py:126` `def visit(body, owner)` -- Walk class and function bodies recording scopes.
- `PythonReceiverTypes.scope_at` (method) `readmenator/_pytypes.py:179` `def scope_at(self, file_id, line)` -- Return the innermost function scope spanning *line*.
- `PythonReceiverTypes.owner_of` (method) `readmenator/_pytypes.py:187` `def owner_of(self, file_id, line)` -- Return the class that defines the function starting at *line* ("" if none).
- `PythonReceiverTypes.receiver_class` (method) `readmenator/_pytypes.py:191` `def receiver_class(self, file_id, line, receiver)` -- Return the project class a receiver expression holds at a call site.
- `PythonReceiverTypes.lineage` (method) `readmenator/_pytypes.py:233` `def lineage(self, class_name)` -- Return *class_name* plus every project base class it derives from.
- `PythonReceiverTypes.resolve_method` (method) `readmenator/_pytypes.py:245` `def resolve_method(self, file_id, line, receiver, name)` -- Return the (file, line) of the method a typed receiver dispatches to.
- `PythonReceiverTypes.accepts` (method) `readmenator/_pytypes.py:269` `def accepts(self, file_id, line, receiver, target_file, target_line, target_name)` -- Decide whether a Python attribute call can target a definition.
- `PythonReceiverTypes.is_self_receiver` (method) `readmenator/_pytypes.py:304` `def is_self_receiver(self, receiver)` -- Return True for ``self``, ``cls``, and ``super()`` receivers.

## readmenator/_query.py
Depends on: `readmenator/_category.py`, `readmenator/_models.py`, `readmenator/_rank.py`
Imported by: `readmenator/_app.py`, `readmenator/_mcp_server.py`, `tests/test_query.py`
- `QueryEngine.__init__` (method) `readmenator/_query.py:34` `def __init__(self, nodes, edges, resolved_edges, ranker, config)` -- Initialise internal indexes from scanned data.
- `QueryEngine.ranked_query` (method) `readmenator/_query.py:73` `def ranked_query(self, query, top_n)` -- Answer *query* with a ranked list of relevant nodes.
- `QueryEngine.find_symbol` (method) `readmenator/_query.py:220` `def find_symbol(self, name)` -- Look up *name* by exact match, then by substring fuzzy match.
- `QueryEngine.explain` (method) `readmenator/_query.py:238` `def explain(self, name)` -- Return a detailed multi-line explanation of *name*.
- `QueryEngine.find_path` (method) `readmenator/_query.py:285` `def find_path(self, symbol_a, symbol_b)` -- Find the shortest import path from *symbol_a* to *symbol_b*.
- `QueryEngine.query` (method) `readmenator/_query.py:355` `def query(self, question)` -- Free-text search over symbols and file paths.
- `QueryEngine.summary` (method) `readmenator/_query.py:411` `def summary(self)` -- Return a concise overview of the loaded knowledge base.

## readmenator/_rank.py
Depends on: `readmenator/_category.py`
Imported by: `readmenator/__init__.py`, `readmenator/_app.py`, `readmenator/_components.py`, `readmenator/_documentation.py`, `readmenator/_explain.py`, `readmenator/_forcegraph.py`, `readmenator/_graphrag.py`, `readmenator/_pipeline.py`, `readmenator/_query.py`, `readmenator/_video.py`, `tests/test_ranking.py`
- `global_pagerank` (function) `readmenator/_rank.py:61` `def global_pagerank(graph, alpha, max_iter, tolerance)` -- Compute global PageRank on the typed weighted graph.
- `file_pagerank` (function) `readmenator/_rank.py:119` `def file_pagerank(file_ids, edges, alpha, max_iter, tolerance)` -- Directed PageRank over file-to-file dependency pairs.
- `personalized_pagerank` (function) `readmenator/_rank.py:153` `def personalized_pagerank(graph, seeds, alpha, max_iter, tolerance)` -- Compute Personalized PageRank with a seed-node preference vector.
- `hits` (function) `readmenator/_rank.py:223` `def hits(graph, max_iter, tolerance)` -- Compute HITS (Hyperlink-Induced Topic Search) authorities and hubs.
- `build_seeds_from_query` (function) `readmenator/_rank.py:274` `def build_seeds_from_query(query, node_ids, node_labels, symbols)` -- Build a PPR seed vector from a natural-language query string.
- `build_seeds_for_context` (function) `readmenator/_rank.py:320` `def build_seeds_for_context(node_ids, anchor_patterns)` -- Build a PPR seed vector from anchor pattern strings.
- `RankedItem.label` (method) `readmenator/_rank.py:378` `def label(self)`
- `RankedResult.top` (method) `readmenator/_rank.py:400` `def top(self, n)`
- `RankedResult.explain` (method) `readmenator/_rank.py:403` `def explain(self, node_id)` -- Return a human-readable explanation of why *node_id* ranks as it does.
- `CompositeRanker.__init__` (method) `readmenator/_rank.py:419` `def __init__(self, graph, config)`
- `CompositeRanker.rank` (method) `readmenator/_rank.py:438` `def rank(self, query, seeds, category, node_ids, test_coverage, doc_coverage, freshness)` -- Compute composite ranking for a query.

## readmenator/_readme_injector.py
Imported by: `readmenator/__init__.py`, `readmenator/_pipeline.py`, `tests/test_agent_output.py`, `tests/test_project_config.py`, `tests/test_readme_injector.py`
- `ReadmeInjector.__init__` (method) `readmenator/_readme_injector.py:145` `def __init__(self, kb_filename, agent_output_dir, wiki_output_dir, graphrag_output_dir, maps_output_dir, pages_dir...` -- Initialise the injector with output locations.
- `ReadmeInjector.inject` (method) `readmenator/_readme_injector.py:231` `def inject(self, project_root, docs_site_url)` -- Inject or refresh the knowledge base section in the README.
- `ReadmeInjector.remove` (method) `readmenator/_readme_injector.py:327` `def remove(self, project_root)` -- Remove the injected section from the README.

## readmenator/_receipts.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/_app.py`, `readmenator/_hypotheses.py`, `readmenator/_uncertainty.py`, `tests/test_receipts.py`
- `ReleaseReceiptRecord.from_dict` (method) `readmenator/_receipts.py:64` `def from_dict(cls, data, source_path)`
- `EdgeInfo.to_dict` (method) `readmenator/_receipts.py:101` `def to_dict(self)`
- `ReceiptIngestor.__init__` (method) `readmenator/_receipts.py:116` `def __init__(self, config)`
- `ReceiptIngestor.load_file` (method) `readmenator/_receipts.py:121` `def load_file(self, path)`
- `ReceiptIngestor.load_dir` (method) `readmenator/_receipts.py:134` `def load_dir(self, receipts_dir)`
- `ReceiptIngestor.observed_edges` (method) `readmenator/_receipts.py:156` `def observed_edges(self, records)` -- Observed facts: explicit receipt edges plus command-derived ones.
- `ReceiptIngestor.candidate_edges` (method) `readmenator/_receipts.py:169` `def candidate_edges(self, records)` -- Feasible-set edges (kind=candidate) declared by receipts.
- `ReceiptsReconciler.__init__` (method) `readmenator/_receipts.py:272` `def __init__(self, config)`
- `ReceiptsReconciler.reconcile` (method) `readmenator/_receipts.py:276` `def reconcile(self, records, candidate_edges, predicted_edges)`
- `ReceiptsReconciler.releases_markdown` (method) `readmenator/_receipts.py:307` `def releases_markdown(self, report)`
- `ReceiptsReconciler.write_pages` (method) `readmenator/_receipts.py:330` `def write_pages(self, report, target_dir, out_dirname)`

## readmenator/_refactorizer.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/_app.py`, `tests/test_refactorizer.py`
- `MonolithRefactorizer.__init__` (method) `readmenator/_refactorizer.py:32` `def __init__(self, config)`
- `MonolithRefactorizer.analyze` (method) `readmenator/_refactorizer.py:35` `def analyze(self, nodes, edges, resolved_edges, content_map)` -- Identify monolithic files and generate refactoring plans.
- `MonolithRefactorizer.generate_script` (method) `readmenator/_refactorizer.py:156` `def generate_script(self, plan, project_root)`

## readmenator/_resolver.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/_agent_output.py`, `readmenator/_app.py`, `readmenator/_forcegraph.py`, `readmenator/_githistory.py`, `readmenator/_graphrag.py`, `tests/test_agent_friendliness.py`, `tests/test_resolver.py`, `tests/test_taint_bdd.py`
- `ImportResolver.__init__` (method) `readmenator/_resolver.py:61` `def __init__(self, file_ids, root, extensions, include_dirs)` -- Initialise the resolver with all known file paths.
- `ImportResolver.resolve` (method) `readmenator/_resolver.py:114` `def resolve(self, import_str, source_file)` -- Resolve an import string to a concrete project file path.
- `ImportResolver.resolve_all` (method) `readmenator/_resolver.py:184` `def resolve_all(self, import_str, source_file)` -- Resolve *import_str* to all possible matching project file paths.

## readmenator/_rule_gen.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_rule_gen.py`
- `RuleGenerator.__init__` (method) `readmenator/_rule_gen.py:90` `def __init__(self, config)`
- `RuleGenerator.generate` (method) `readmenator/_rule_gen.py:94` `def generate(self, nodes, content_map)` -- Generate suggested rules by scanning code patterns.
- `RuleGenerator.write_rules` (method) `readmenator/_rule_gen.py:122` `def write_rules(self, rules, output_dir)` -- Write suggested rules to Semgrep YAML files in output_dir.

## readmenator/_sarif.py
Depends on: `readmenator/_models.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_sarif.py`
- `SarifExporter.__init__` (method) `readmenator/_sarif.py:30` `def __init__(self, privacy_mode)`
- `SarifExporter.export` (method) `readmenator/_sarif.py:33` `def export(self, findings, project_name)` -- Generate a SARIF v2.1.0 JSON string from security findings.

## readmenator/_scanner.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`, `readmenator/_progress.py`, `readmenator/_walk.py`, `readmenator/parsers/__init__.py`
Imported by: `readmenator/_githistory.py`, `readmenator/_pipeline.py`, `tests/test_agent_friendliness.py`, `tests/test_progress.py`, `tests/test_scanner.py`, `tests/test_taint_bdd.py`
- `PolyglotScanner.__init__` (method) `readmenator/_scanner.py:43` `def __init__(self, config)` -- Initialise the scanner with application configuration.
- `PolyglotScanner.is_generated` (method) `readmenator/_scanner.py:65` `def is_generated(self, rel_path)` -- Return ``True`` for artifacts readmenator itself wrote into the project.
- `PolyglotScanner.scan` (method) `readmenator/_scanner.py:280` `def scan(self, root)` -- Walk *root* recursively and produce (nodes, edges) for the graph.
- `PolyglotScanner.scan_with_content` (method) `readmenator/_scanner.py:294` `def scan_with_content(self, root, progress)` -- Scan and also return raw file contents for deeper analysis.
- `PolyglotScanner.scan_contents` (method) `readmenator/_scanner.py:382` `def scan_contents(self, contents)` -- Scan an in-memory file map instead of the filesystem.

## readmenator/_scantext.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_interactive_graph.py`
- `ScanTextBuilder.__init__` (method) `readmenator/_scantext.py:19` `def __init__(self, config)` -- Initialise with application configuration.
- `ScanTextBuilder.build_for_node` (method) `readmenator/_scantext.py:27` `def build_for_node(self, node, content, imports)` -- Build the scan-text blob for a single file node.
- `ScanTextBuilder.build_corpus` (method) `readmenator/_scantext.py:67` `def build_corpus(self, nodes, content_map, edges)` -- Build scan-text blobs for every node in the corpus.

## readmenator/_schemas/__init__.py
Imported by: `readmenator/_mcp_server.py`, `tests/test_schemas.py`
- `list_schemas` (function) `readmenator/_schemas/__init__.py:18` `def list_schemas()` -- Return the packaged schema filenames, sorted.
- `load_schema` (function) `readmenator/_schemas/__init__.py:27` `def load_schema(name)` -- Load one packaged schema by filename or stem.
- `schema_index` (function) `readmenator/_schemas/__init__.py:46` `def schema_index()` -- Return a stable name-to-filename index of the packaged schemas.

## readmenator/_security.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`, `readmenator/_walk.py`
Imported by: `readmenator/_agent_output.py`, `readmenator/_pipeline.py`, `readmenator/_wiki.py`, `tests/test_security.py`
- `SecurityAnalyzer.__init__` (method) `readmenator/_security.py:497` `def __init__(self, config)`
- `SecurityAnalyzer.scan` (method) `readmenator/_security.py:514` `def scan(self, root)`
- `SecurityAnalyzer.summary` (method) `readmenator/_security.py:574` `def summary(self, findings)`
- `fix_hint_for` (function) `readmenator/_security.py:622` `def fix_hint_for(finding)` -- Return a one-line remediation hint for a security finding.

## readmenator/_session.py
Imported by: `readmenator/_app.py`, `readmenator/_flowcharts.py`, `readmenator/_symindex.py`
- `BuildSession.__init__` (method) `readmenator/_session.py:49` `def __init__(self, root)` -- Open an empty session.
- `BuildSession.recall` (method) `readmenator/_session.py:60` `def recall(self, name, inputs, build)` -- Return the result for *name* and *inputs*, building it on first use.
- `BuildSession.mark` (method) `readmenator/_session.py:77` `def mark(self, step)` -- Record that an output step finished in this session.
- `BuildSession.is_done` (method) `readmenator/_session.py:85` `def is_done(self, step)` -- Return whether *step* already finished in this session.
- `current_session` (function) `readmenator/_session.py:100` `def current_session()` -- Return the open build session, or None outside a run.
- `build_session` (function) `readmenator/_session.py:106` `def build_session(root)` -- Open a session for *root*, or join the one already open for it.
- `shared` (function) `readmenator/_session.py:130` `def shared(name, inputs, build)` -- Compute a result once per open session, or directly without one.

## readmenator/_skill_installer.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/_pipeline.py`, `tests/test_memory.py`
- `SkillInstaller.__init__` (method) `readmenator/_skill_installer.py:25` `def __init__(self, config)` -- Initialise with application configuration.
- `SkillInstaller.source_dir` (method) `readmenator/_skill_installer.py:34` `def source_dir()` -- Return the packaged skills directory.
- `SkillInstaller.available` (method) `readmenator/_skill_installer.py:38` `def available(self)` -- Return the names of the packaged skills, sorted.
- `SkillInstaller.target_dir` (method) `readmenator/_skill_installer.py:48` `def target_dir(self, project_root, target)` -- Resolve the destination skills directory.
- `SkillInstaller.install` (method) `readmenator/_skill_installer.py:61` `def install(self, project_root, target)` -- Write every packaged skill whose content changed.
- `SkillInstaller.maybe_install_on_run` (method) `readmenator/_skill_installer.py:87` `def maybe_install_on_run(self, project_root)` -- Install during run() only when the project already uses agent skills.

## readmenator/_soundtrack.py
Depends on: `readmenator/_config.py`
Imported by: `readmenator/_video.py`, `tests/test_soundtrack.py`
- `SoundtrackComposer.__init__` (method) `readmenator/_soundtrack.py:78` `def __init__(self, config)`
- `SoundtrackComposer.beat_seconds` (method) `readmenator/_soundtrack.py:89` `def beat_seconds(self)` -- Exact duration of one beat of the rendered loop, in seconds.
- `SoundtrackComposer.stem_weight` (method) `readmenator/_soundtrack.py:93` `def stem_weight(self, name, level)` -- Return how present a stem is (0..1) at one energy level.
- `SoundtrackComposer.level` (method) `readmenator/_soundtrack.py:99` `def level(self, kind)` -- Return the music energy (0..1) of a scene kind.
- `SoundtrackComposer.cues` (method) `readmenator/_soundtrack.py:105` `def cues(self, scenes, release_times)` -- Derive the timed events from the scene timeline.
- `SoundtrackComposer.compose` (method) `readmenator/_soundtrack.py:139` `def compose(self, scenes, total, release_times)` -- Compose the full score and return it as WAV bytes.
- `SoundtrackComposer.write` (method) `readmenator/_soundtrack.py:168` `def write(self, path, scenes, total, release_times)` -- Compose the score and write it to *path*.

## readmenator/_sourceview.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`
Imported by: `readmenator/_explorer.py`, `readmenator/_forcegraph.py`, `readmenator/_pipeline.py`, `tests/test_sourceview.py`
- `SourceViewBuilder.__init__` (method) `readmenator/_sourceview.py:39` `def __init__(self, config)` -- Initialise with application configuration.
- `SourceViewBuilder.enabled` (method) `readmenator/_sourceview.py:47` `def enabled(self)` -- Return True when sources may be embedded in the payload.
- `SourceViewBuilder.build_sources` (method) `readmenator/_sourceview.py:55` `def build_sources(self, nodes, content_map)` -- Build bounded source entries for every node in sorted order.
- `SourceViewBuilder.build_reasons` (method) `readmenator/_sourceview.py:70` `def build_reasons(self, nodes, content_map)` -- Explain every file left without embedded source.
- `SourceViewBuilder.to_payload` (method) `readmenator/_sourceview.py:149` `def to_payload(self, sources)` -- Serialise source entries to JSON-safe payload records.

## readmenator/_symindex.py
Depends on: `readmenator/_config.py`, `readmenator/_models.py`, `readmenator/_session.py`
Imported by: `readmenator/__init__.py`, `readmenator/_apidocs.py`, `readmenator/_components.py`, `readmenator/_flowcharts.py`, `readmenator/_linter.py`, `readmenator/_pipeline.py`, `tests/test_symindex.py`
- `SymbolIndex.__init__` (method) `readmenator/_symindex.py:136` `def __init__(self, config)` -- Initialise with application configuration.
- `SymbolIndex.build` (method) `readmenator/_symindex.py:145` `def build(self, nodes, content_map)` -- Index every symbol with its file span.
- `SymbolIndex.methods_index` (method) `readmenator/_symindex.py:185` `def methods_index(self, index)` -- Serialise definitions to component-diagram methods_index entries.
- `SymbolIndex.extract_call_sites` (method) `readmenator/_symindex.py:213` `def extract_call_sites(self, file_id, content, language, symbols)` -- Find call sites with line numbers in one file.
- `SymbolIndex.resolve` (method) `readmenator/_symindex.py:238` `def resolve(self, nodes, edges, resolved_edges, content_map)` -- Resolve every call to its best definition candidate.
- `_Visitor.visit_ClassDef` (method) `readmenator/_symindex.py:380` `def visit_ClassDef(self, node)` -- Visit a class body within its scope.
- `_Visitor.visit_FunctionDef` (method) `readmenator/_symindex.py:386` `def visit_FunctionDef(self, node)` -- Visit a function body within its scope.
- `_Visitor.visit_AsyncFunctionDef` (method) `readmenator/_symindex.py:392` `def visit_AsyncFunctionDef(self, node)` -- Visit an async function body within its scope.
- `_Visitor.visit_Call` (method) `readmenator/_symindex.py:398` `def visit_Call(self, node)` -- Record a call with its source location.


Next: [API_p3.md](API_p3.md)
