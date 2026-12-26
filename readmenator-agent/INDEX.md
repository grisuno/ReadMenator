# Index

| File | Purpose | Subsystem | Symbols | Used by |
|------|---------|-----------|---------|---------|
| `deploy.sh` | one-liner deploy via deploynator (generic per-repo script). | root | 1 | 0 |
| `readmenator.py` | Launcher shim that runs the readmenator CLI from a source checkout. | root | 0 | 0 |
| `readmenator/__init__.py` | ReadMenator -- Zero-token polyglot codebase knowledge graph generator. | readmenator | 0 | 1 |
| `readmenator/__main__.py` | Command line entry point: argument parsing and subcommand dispatch. | readmenator | 3 | 1 |
| `readmenator/_agent_injector.py` | Injects KNOWLEDGE_BASE.md references into AI agent instruction files. | readmenator | 14 | 4 |
| `readmenator/_agent_output.py` | Agent-friendly output generator for ReadMenator. | readmenator | 33 | 4 |
| `readmenator/_analytics.py` | Corpus analytics aggregations for the readmenator knowledge graph. | readmenator | 9 | 5 |
| `readmenator/_analyzer.py` | Graph analysis engine for the readmenator knowledge graph. | readmenator | 23 | 5 |
| `readmenator/_apidocs.py` | Deterministic API reference model: extraction, cross-references, coverage. | readmenator | 52 | 7 |
| `readmenator/_apidocs_page.py` | Self-contained HTML browser for the deterministic API reference. | readmenator | 2 | 3 |
| `readmenator/_apidocs_render.py` | Markdown, JSON, and writer layer for the deterministic API reference. | readmenator | 45 | 2 |
| `readmenator/_app.py` | Application orchestrator: scan, resolve, analyze, and write every output. | readmenator | 104 | 18 |
| `readmenator/_bundlegraph.py` | Edge bundle explorer: circle and sphere hierarchical edge bundling pages. | readmenator | 8 | 6 |
| `readmenator/_bundlegraph_page.py` | HTML page template for the edge bundle explorer. | readmenator | 0 | 2 |
| `readmenator/_cache.py` | File-content hash cache for incremental scanning and analysis caching. | readmenator | 14 | 5 |
| `readmenator/_category.py` | Category theory model for the readmenator code graph. | readmenator | 26 | 9 |
| `readmenator/_components.py` | Component architecture diagrams, token-free by default. | readmenator | 25 | 4 |
| `readmenator/_concepts.py` | Deterministic semantic concept graph over the structural knowledge graph. | readmenator | 8 | 3 |
| `readmenator/_config.py` | Immutable configuration dataclass for readmenator. | readmenator | 1 | 118 |
| `readmenator/_cpg.py` | Code Property Graph (CPG) generator emitting JSON-LD for AI agents. | readmenator | 6 | 3 |
| `readmenator/_cursorrules_generator.py` | Dynamic .cursorrules generator for the readmenator knowledge graph. | readmenator | 8 | 2 |
| `readmenator/_dataflow.py` | Procedural intra-function dataflow analysis for readmenator. | readmenator | 21 | 2 |
| `readmenator/_dead_code.py` | Dead code detection for the readmenator knowledge graph. | readmenator | 5 | 2 |
| `readmenator/_diagrams.py` | Self-contained interactive system maps for the knowledge graph. | readmenator | 98 | 9 |
| `readmenator/_docbranch.py` | Documentation branch publisher: generated docs live in their own git branch. | readmenator | 28 | 3 |
| `readmenator/_docmigrate.py` | Moves tracked generated documentation out of the code branch. | readmenator | 9 | 2 |
| `readmenator/_docscheck.py` | Documentation quality checks for humans and agents. | readmenator | 17 | 3 |
| `readmenator/_docstrings.py` | Multi-style docstring parser for the deterministic API reference. | readmenator | 30 | 3 |
| `readmenator/_documentation.py` | KNOWLEDGE_BASE.md generator: the human-facing architecture reference. | readmenator | 31 | 3 |
| `readmenator/_embed.py` | Optional semantic embeddings for the readmenator knowledge graph. | readmenator | 11 | 2 |
| `readmenator/_exclusions.py` | False-positive exclusion list for readmenator findings. | readmenator | 11 | 2 |
| `readmenator/_explain.py` | Score explanation and path decomposition for the ranking system. | readmenator | 3 | 1 |
| `readmenator/_explorer.py` | Stdlib explorer HTTP server for the readmenator knowledge graph. | readmenator | 14 | 2 |
| `readmenator/_exporter.py` | Multi-format exporter for the readmenator knowledge graph. | readmenator | 16 | 3 |
| `readmenator/_flowcharts.py` | Architecture and execution-flow Mermaid diagrams from static structure. | readmenator | 55 | 4 |
| `readmenator/_flowlayout.py` | Flow graph model and deterministic layered layout (Sugiyama style). | readmenator | 11 | 6 |
| `readmenator/_flowpage.py` | Interactive SVG viewer for laid-out architecture and execution-flow diagrams. | readmenator | 3 | 5 |
| `readmenator/_folder_readme.py` | Per-folder README.md files for every generated readmenator-* directory. | readmenator | 7 | 8 |
| `readmenator/_forcegraph.py` | Force-graph explorer for the readmenator knowledge graph. | readmenator | 23 | 10 |
| `readmenator/_forcegraph_page.py` | HTML page template for the force-graph explorer. | readmenator | 0 | 3 |
| `readmenator/_gh_wiki.py` | GitHub wiki publisher: mirrors generated knowledge into the repository wiki. | readmenator | 18 | 4 |
| `readmenator/_githistory.py` | Git history replay: read release snapshots from a repository. | readmenator | 28 | 2 |
| `readmenator/_gitmeta.py` | Read-only git metadata for freshness stamps on generated documents. | readmenator | 5 | 10 |
| `readmenator/_gpu.py` | Optional GPU detection for layout, embeddings and video encoding. | readmenator | 7 | 3 |
| `readmenator/_graphlayout.py` | Deterministic graph layout algorithms for animated renders. | readmenator | 42 | 6 |
| `readmenator/_graphrag.py` | Zero-token GraphRAG index and retrieval for AI agents. | readmenator | 53 | 5 |
| `readmenator/_hebbian.py` | Zero-inference recall over the preserved session log, hebbmesh style. | readmenator | 12 | 3 |
| `readmenator/_hotspots.py` | Hotspot, dependency cycle, and change impact analysis. | readmenator | 7 | 2 |
| `readmenator/_htmlpack.py` | Compact JSON payload embedding for self-contained HTML pages. | readmenator | 5 | 8 |
| `readmenator/_hypotheses.py` | Hypothesis validator: LLM/agent proposals are never facts. | readmenator | 10 | 1 |
| `readmenator/_layer_rules.py` | Architecture layer rule engine: forbidden and warning edges between layers. | readmenator | 4 | 2 |
| `readmenator/_layers.py` | Architectural layer detection for the readmenator knowledge graph. | readmenator | 7 | 7 |
| `readmenator/_linter.py` | Architecture linter for the readmenator knowledge graph. | readmenator | 8 | 2 |
| `readmenator/_markedblock.py` | Marked blocks inside user-owned text files (.gitignore, .gitattributes). | readmenator | 1 | 2 |
| `readmenator/_mcp_server.py` | MCP (Model Context Protocol) stdio server for ReadMenator. | readmenator | 78 | 3 |
| `readmenator/_memory.py` | Persistent project memory for agents, generated with zero tokens. | readmenator | 31 | 4 |
| `readmenator/_mermaid.py` | Mermaid graph renderer with intelligent pruning. | readmenator | 4 | 2 |
| `readmenator/_models.py` | Data model types for the readmenator knowledge graph. | readmenator | 23 | 102 |
| `readmenator/_ollama.py` | Local Ollama client for optional LLM enrichment. | readmenator | 7 | 4 |
| `readmenator/_pages.py` | GitHub Pages publisher driven by the ``gh`` CLI. | readmenator | 19 | 5 |
| `readmenator/_pipeline.py` | AnalyzerFactory (lazy component construction) and DeepAnalysisRunner. | readmenator | 59 | 2 |
| `readmenator/_progress.py` | Single-line progress bar with percentage, elapsed time, and projected ETA. | readmenator | 22 | 4 |
| `readmenator/_project_config.py` | Per-project persistent configuration (readmenator.toml). | readmenator | 18 | 9 |
| `readmenator/_projections.py` | Functors and projections for the readmenator code category. | readmenator | 15 | 1 |
| `readmenator/_provenance.py` | Evidence-provenance audit for readmenator security findings. | readmenator | 10 | 2 |
| `readmenator/_purpose.py` | Purpose extraction shared by every agent-facing document generator. | readmenator | 7 | 7 |
| `readmenator/_pytypes.py` | Lightweight, deterministic receiver typing for Python attribute calls. | readmenator | 16 | 3 |
| `readmenator/_query.py` | Query engine for the readmenator knowledge base. | readmenator | 17 | 3 |
| `readmenator/_rank.py` | PageRank, Personalized PageRank, HITS, and composite scoring. | readmenator | 18 | 11 |
| `readmenator/_readme_injector.py` | Injects a knowledge base section into the project README (Markdown or RST). | readmenator | 11 | 5 |
| `readmenator/_receipts.py` | Release receipts ingest contract: deploys as first-class evidence.  deploynator writes... | readmenator | 24 | 4 |
| `readmenator/_refactorizer.py` | Monolithic file refactoring planner for the readmenator knowledge graph. | readmenator | 9 | 2 |
| `readmenator/_resolver.py` | Import path resolver for the readmenator knowledge graph. | readmenator | 18 | 8 |
| `readmenator/_rule_gen.py` | Suggested linting rule generator producing Semgrep YAML from detected antipatterns. | readmenator | 9 | 2 |
| `readmenator/_sarif.py` | SARIF v2.1.0 exporter for security findings (GitHub Code Scanning compatible). | readmenator | 5 | 2 |
| `readmenator/_scanner.py` | Secure polyglot directory traversal and file analysis. | readmenator | 17 | 6 |
| `readmenator/_scantext.py` | Synthesized scan-text builder for the readmenator knowledge graph. | readmenator | 4 | 2 |
| `readmenator/_schemas/__init__.py` | Packaged JSON Schemas for readmenator machine-readable outputs. | misc | 3 | 2 |
| `readmenator/_security.py` | Pattern-based static security analysis for the readmenator knowledge graph. | readmenator | 32 | 4 |
| `readmenator/_session.py` | Build session: compute every shared intermediate result once per run. | readmenator | 9 | 3 |
| `readmenator/_skill_installer.py` | Installs the packaged ReadMenator agent skills into a project. | readmenator | 7 | 2 |
| `readmenator/_soundtrack.py` | Procedural synthwave soundtrack for the overview video. | readmenator | 27 | 2 |
| `readmenator/_sourceview.py` | Source viewer payload builder for the graph explorers. | readmenator | 8 | 4 |
| `readmenator/_symindex.py` | Deterministic symbol index with call-site resolution. | readmenator | 22 | 7 |
| `readmenator/_taint.py` | Taint propagation analysis of dangerous imports through the resolved import graph. | readmenator | 6 | 3 |
| `readmenator/_uml.py` | UML class diagram renderer (Mermaid classDiagram) and 12-language stub generator. | readmenator | 25 | 4 |
| `readmenator/_uncertainty.py` | Uncertainty engine: classify candidate edges, never invent facts. | readmenator | 14 | 2 |
| `readmenator/_vendor/force-graph.min.js` | Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph | misc | 35 | 0 |
| `readmenator/_video.py` | Cinematic codebase overview video, general purpose. | readmenator | 119 | 5 |
| `readmenator/_viewer_ui.py` | Shared Config button + modal for maps/explorer pages. | readmenator | 7 | 5 |
| `readmenator/_walk.py` | Pruned project traversal shared by the scanners. | readmenator | 1 | 2 |
| `readmenator/_watcher.py` | Filesystem watcher for auto-rebuilding the knowledge base. | readmenator | 5 | 1 |
| `readmenator/_wiki.py` | Deterministic agent wiki generator for readmenator. | readmenator | 32 | 2 |
| `readmenator/_yaralite.py` | Zero-dependency YARA-lite rule parser and runner. | readmenator | 20 | 2 |
| `readmenator/parsers/__init__.py` | Parser factory: maps file extensions to per-language LanguageParser classes. | parsers | 2 | 3 |
| `readmenator/parsers/_assembly.py` | Assembly parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 1 |
| `readmenator/parsers/_base.py` | LanguageParser base class with shared docstring and signature extraction. | parsers | 6 | 20 |
| `readmenator/parsers/_c.py` | C and C++ parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 3 | 2 |
| `readmenator/parsers/_csharp.py` | C# parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_dart.py` | Dart parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_elixir.py` | Elixir parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_gdscript.py` | GDScript parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_go.py` | Go parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_java.py` | Java parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_javascript.py` | JavaScript and TypeScript parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_kotlin.py` | Kotlin parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_lua.py` | Lua parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_nim.py` | Nim parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_php.py` | PHP parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_python.py` | Python parser: native ast extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_ruby.py` | Ruby parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_rust.py` | Rust parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_scala.py` | Scala parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_shell.py` | Shell parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator/parsers/_swift.py` | Swift parser: regex extraction of symbols, signatures, docstrings, and imports. | parsers | 2 | 2 |
| `readmenator_orchestrator.py` | test_rebuild_command_includes_full_concept_layer: The orchestrator must force a full rebuild... | root | 37 | 0 |
| `tests/__init__.py` | - | tests | 0 | 0 |
| `tests/test_agent_friendliness.py` | Contract tests for agent-facing output quality: budgets, purposes, freshness, noise. | tests | 59 | 0 |
| `tests/test_agent_injector.py` | Contract tests for AI agent file injection. | tests | 38 | 0 |
| `tests/test_agent_output.py` | - | tests | 45 | 0 |
| `tests/test_analyzer.py` | Contract tests for the GraphAnalyzer. | tests | 14 | 0 |
| `tests/test_apidocs.py` | Contract tests for the docstring parser and the deterministic API reference. | tests | 48 | 0 |
| `tests/test_bundlegraph.py` | Contract tests for the edge bundle explorer (circle and sphere views). | tests | 31 | 0 |
| `tests/test_cache.py` | Contract tests for the FileCache. | tests | 22 | 0 |
| `tests/test_components.py` | Contract tests for the component diagram exporter. | tests | 37 | 0 |
| `tests/test_concepts.py` | test_concept_nouns_map_to_file_sets: Noun tokens become concepts mapping to file sets. | tests | 8 | 0 |
| `tests/test_config.py` | - | tests | 6 | 0 |
| `tests/test_cpg.py` | TestCodePropertyGraphContract: Contract: CodePropertyGraph generates valid JSON-LD CPG output. | tests | 11 | 0 |
| `tests/test_cursorrules.py` | Contract tests for the CursorRulesGenerator. | tests | 12 | 0 |
| `tests/test_dataflow.py` | - | tests | 47 | 0 |
| `tests/test_dead_code.py` | Contract tests for the DeadCodeStripper. | tests | 15 | 0 |
| `tests/test_diagrams.py` | Contract tests for interactive system maps. | tests | 76 | 0 |
| `tests/test_docbranch.py` | Contract tests for the docs branch publisher and linguist gitattributes. | tests | 57 | 0 |
| `tests/test_docscheck.py` | Contract tests for the documentation quality checker and DOCS.json manifest. | tests | 24 | 0 |
| `tests/test_documentation.py` | - | tests | 29 | 0 |
| `tests/test_exporter.py` | Contract tests for the GraphExporter. | tests | 15 | 0 |
| `tests/test_flowcharts.py` | Contract tests for architecture tiers, execution flows, and receiver typing. | tests | 36 | 0 |
| `tests/test_folder_readme.py` | Contract tests for per-folder README.md files (readmenator/_folder_readme.py). | tests | 20 | 0 |
| `tests/test_gh_wiki.py` | Contract tests for the GitHub wiki publisher (no network: git/gh calls are faked). | tests | 17 | 0 |
| `tests/test_githistory.py` | Contract tests for the git history reader used by the growth video act. | tests | 22 | 0 |
| `tests/test_gpu.py` | Contract tests for optional GPU detection, layout and video encoder selection. | tests | 9 | 0 |
| `tests/test_graphlayout.py` | Contract tests for ForceAtlas2 and hierarchical edge bundling layouts. | tests | 33 | 0 |
| `tests/test_graphrag.py` | Contract tests for the zero-token GraphRAG index and retrieval. | tests | 28 | 0 |
| `tests/test_hebbian.py` | Contract tests for zero-inference Hebbian recall over the session log. | tests | 20 | 0 |
| `tests/test_hotspots.py` | TestHotspotAnalyzerContract: Contract: HotspotAnalyzer detects hotspots, cycles, and change impact. | tests | 11 | 0 |
| `tests/test_htmlpack.py` | Contract tests for embedded page payload compression (readmenator/_htmlpack.py). | tests | 18 | 0 |
| `tests/test_integration.py` | - | tests | 16 | 0 |
| `tests/test_interactive_graph.py` | Contract tests for the interactive explorer modules. | tests | 73 | 0 |
| `tests/test_layer_rules.py` | TestLayerRuleEngineContract: Contract: LayerRuleEngine detects architectural layer violations. | tests | 13 | 0 |
| `tests/test_layout_quality.py` | Contract tests for bundle crossing reduction and seeded explorer layouts. | tests | 16 | 0 |
| `tests/test_linter.py` | Contract tests for the ArchitectureLinter. | tests | 14 | 0 |
| `tests/test_mcp_server.py` | Contract tests for the MCP server protocol and tool dispatch. | tests | 30 | 0 |
| `tests/test_memory.py` | Contract tests for project memory, the session log, and agent skills. | tests | 17 | 0 |
| `tests/test_mermaid.py` | TestMermaidEdgeBudget: Contract: the structural map never exceeds Mermaid's 500-edge render limit. | tests | 13 | 0 |
| `tests/test_models.py` | - | tests | 11 | 0 |
| `tests/test_ollama.py` | Contract tests for the local Ollama client. | tests | 4 | 0 |
| `tests/test_pages.py` | Contract tests for the gh-driven GitHub Pages publisher. | tests | 28 | 0 |
| `tests/test_parsers.py` | - | tests | 87 | 0 |
| `tests/test_parsers_new.py` | Contract tests for the 6 new language parsers. | tests | 36 | 0 |
| `tests/test_parsers_property.py` | Property-based contract tests for all 19 language parsers. | tests | 27 | 0 |
| `tests/test_progress.py` | - | tests | 25 | 0 |
| `tests/test_project_config.py` | Contract tests for per-project readmenator.toml configuration. | tests | 33 | 0 |
| `tests/test_query.py` | - | tests | 18 | 0 |
| `tests/test_ranking.py` | Contract tests for the category theory and ranking system. | tests | 72 | 0 |
| `tests/test_readme_injector.py` | Contract tests for README injection into documented projects. | tests | 29 | 0 |
| `tests/test_receipts.py` | - | tests | 32 | 0 |
| `tests/test_refactorizer.py` | Contract tests for the MonolithRefactorizer. | tests | 17 | 0 |
| `tests/test_resolver.py` | Contract tests for the ImportResolver. | tests | 22 | 0 |
| `tests/test_rule_gen.py` | TestRuleGeneratorContract: Contract: RuleGenerator detects patterns and suggests rules. | tests | 10 | 0 |
| `tests/test_sarif.py` | TestSarifExporterContract: Contract: SarifExporter produces valid SARIF v2.1.0 JSON. | tests | 10 | 0 |
| `tests/test_scanner.py` | - | tests | 21 | 0 |
| `tests/test_schemas.py` | Contract tests for the packaged JSON Schemas of machine-readable outputs. | tests | 7 | 0 |
| `tests/test_security.py` | Contract tests for the static security analysis module. | tests | 68 | 0 |
| `tests/test_soundtrack.py` | Contract tests for the procedural video soundtrack and chapter marks. | tests | 51 | 0 |
| `tests/test_sourceview.py` | Contract tests for the source viewer (View drawer in explorers). | tests | 23 | 0 |
| `tests/test_symindex.py` | Contract tests for the deterministic symbol index. | tests | 10 | 0 |
| `tests/test_taint.py` | TestTaintAnalyzerContract: Contract: TaintAnalyzer discovers taint propagation paths. | tests | 10 | 0 |
| `tests/test_taint_bdd.py` | BDD-style contract tests for taint propagation analysis. | tests | 26 | 0 |
| `tests/test_uml.py` | Contract tests for UML class diagram generation and language code generation. | tests | 49 | 0 |
| `tests/test_video.py` | Contract tests for the cinematic overview video renderer. | tests | 31 | 0 |
| `tests/test_wiki.py` | - | tests | 30 | 0 |
