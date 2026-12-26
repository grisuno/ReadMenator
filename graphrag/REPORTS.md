# GraphRAG Community Reports

Entities: 3951 | Relationships: 13652 | Communities: 8 | Themes: 2 | Text units: 3829

Query with `readmenator . ask "<question>"` (local: BM25 + Personalized PageRank; global: map-reduce over these reports) or the MCP tool `readmenator.graphrag`.

## Project overview (`root`, root, rating 7.0)

181 files in 8 communities and 2 themes. Highest-impact communities: readmenator: _app (7.0), readmenator/parsers (5.2), readmenator: _graphrag (3.8). God nodes: readmenator/_config.py, readmenator/_models.py, readmenator/_app.py, readmenator/_pipeline.py, readmenator/parsers/__init__.py.

- [readmenator: _app] rating 7.0: `readmenator/_config.py` ranks 1 by PageRank, 120 importers, 1 symbols: Immutable configuration dataclass for readmenator.
- [readmenator/parsers] rating 5.2: `readmenator/_models.py` ranks 1 by PageRank, 115 importers, 23 symbols: Data model types for the readmenator knowledge graph.
- [readmenator: _graphrag] rating 3.8: `readmenator/_category.py` ranks 1 by PageRank, 9 importers, 26 symbols: Category theory model for the readmenator code graph.
- [readmenator: _diagrams] rating 2.0: `readmenator/_project_config.py` ranks 1 by PageRank, 18 importers, 18 symbols: Per-project persistent configuration (readmenator.toml).
- [readmenator: _pipeline] rating 1.8: `readmenator/_readme_injector.py` ranks 1 by PageRank, 7 importers, 11 symbols: Injects a knowledge base section into the project README (Markdown or RST).
- [readmenator: _flowcharts] rating 1.3: `readmenator/_symindex.py` ranks 1 by PageRank, 7 importers, 22 symbols: Deterministic symbol index with call-site resolution.
- [readmenator: _video] rating 0.5: `readmenator/_video.py` ranks 1 by PageRank, 8 importers, 119 symbols: Cinematic codebase overview video, general purpose.
- [unassigned files] rating 0.2: `deploy.sh` ranks 1 by PageRank, 0 importers, 1 symbols: one-liner deploy via deploynator (generic per-repo script).
- Key entities: file:readmenator/_app.py, file:tests/test_parsers.py, file:readmenator/_models.py, sym:readmenator/_models.py::Symbol@18, file:tests/test_ranking.py, file:readmenator/_graphrag.py
- Children: t0, t1
- Root rating = highest community rating.

## readmenator: _app + readmenator/parsers +5 (`t0`, theme, rating 7.0)

Theme of 7 communities and 177 files: readmenator: _app (49 files, rating 7.0); readmenator/parsers (38 files, rating 5.2); readmenator: _graphrag (17 files, rating 3.8); readmenator: _diagrams (24 files, rating 2.0); readmenator: _pipeline (25 files, rating 1.8); readmenator: _flowcharts (17 files, rating 1.3); readmenator: _video (7 files, rating 0.5).

- [readmenator: _app] `readmenator/_config.py` ranks 1 by PageRank, 120 importers, 1 symbols: Immutable configuration dataclass for readmenator.
- [readmenator: _app] `readmenator/_app.py` ranks 2 by PageRank, 28 importers, 104 symbols: Application orchestrator: scan, resolve, analyze, and write every output.
- [readmenator/parsers] `readmenator/_models.py` ranks 1 by PageRank, 115 importers, 23 symbols: Data model types for the readmenator knowledge graph.
- [readmenator/parsers] `readmenator/parsers/_base.py` ranks 2 by PageRank, 20 importers, 6 symbols: LanguageParser base class with shared docstring and signature extraction.
- [readmenator: _graphrag] `readmenator/_category.py` ranks 1 by PageRank, 9 importers, 26 symbols: Category theory model for the readmenator code graph.
- [readmenator: _graphrag] `readmenator/_rank.py` ranks 2 by PageRank, 11 importers, 18 symbols: PageRank, Personalized PageRank, HITS, and composite scoring.
- [readmenator: _diagrams] `readmenator/_project_config.py` ranks 1 by PageRank, 18 importers, 18 symbols: Per-project persistent configuration (readmenator.toml).
- [readmenator: _diagrams] `readmenator/_graphlayout.py` ranks 2 by PageRank, 6 importers, 42 symbols: Deterministic graph layout algorithms for animated renders.
- Key entities: file:readmenator/_app.py, file:tests/test_parsers.py, file:readmenator/_models.py, sym:readmenator/_models.py::Symbol@18, file:tests/test_ranking.py, file:readmenator/_graphrag.py, file:readmenator/_diagrams.py, file:tests/test_interactive_graph.py
- Children: c0, c1, c4, c3, c2, c5, c6
- Theme rating = highest child community rating.

## unassigned files (`t1`, theme, rating 0.2)

Theme of 1 communities and 4 files: unassigned files (4 files, rating 0.2).

- [unassigned files] `deploy.sh` ranks 1 by PageRank, 0 importers, 1 symbols: one-liner deploy via deploynator (generic per-repo script).
- [unassigned files] `readmenator/_vendor/force-graph.min.js` ranks 2 by PageRank, 0 importers, 35 symbols: Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph
- Key entities: file:readmenator/_vendor/force-graph.min.js, file:readmenator_orchestrator.py
- Children: c7
- Theme rating = highest child community rating.

## readmenator: _app (`c0`, community, rating 7.0)

49 files under readmenator (py 49), mostly utility. Core file readmenator/_config.py (PageRank 0.1469, imported by 120 files): Immutable configuration dataclass for readmenator. Key abstractions: Config, readmenatorApplication, ingest_receipts, run, check_freshness, publish_github_wiki. Depends on readmenator/parsers (19), readmenator: _diagrams (17), readmenator: _pipeline (13). Used by readmenator: _pipeline (32), readmenator: _diagrams (29), readmenator: _graphrag (18).

- `readmenator/_config.py` ranks 1 by PageRank, 120 importers, 1 symbols: Immutable configuration dataclass for readmenator.
- `readmenator/_app.py` ranks 2 by PageRank, 28 importers, 104 symbols: Application orchestrator: scan, resolve, analyze, and write every output.
- `readmenator/_gitmeta.py` ranks 3 by PageRank, 10 importers, 5 symbols: Read-only git metadata for freshness stamps on generated documents.
- Hotspot `readmenator/_app.py`: 104 symbols, 112 connections (score 0.39).
- Hotspot `tests/test_parsers.py`: 87 symbols, 6 connections (score 0.29).
- Dependency cycle: __init__.py -> _app.py -> _bundlegraph.py -> _forcegraph.py -> _graphlayout.py -> __init__.py.
- 3 layer violations, e.g. test_docbranch.py (testing) -> _pages.py (presentation).
- Taint: 12 paths reach this group via subprocess.
- Key entities: file:readmenator/_app.py, file:tests/test_parsers.py, file:readmenator/_config.py, file:tests/test_diagrams.py, file:readmenator/_mcp_server.py, file:tests/test_agent_friendliness.py, file:tests/test_docbranch.py, file:tests/test_parsers_new.py
- Rating 7.0/10 = 7 x PageRank share 1.00 + 3 x risk 0.00. Internal imports: 120.

## readmenator/parsers (`c1`, community, rating 5.2)

38 files under readmenator/parsers (py 38), mostly utility. Core file readmenator/_models.py (PageRank 0.1142, imported by 115 files): Data model types for the readmenator knowledge graph. Key abstractions: Symbol, Node, Edge, SecurityFinding, CommunityResult, AnalysisResult. Depends on readmenator: _app (13), readmenator: _graphrag (1). Used by readmenator: _pipeline (26), readmenator: _app (19), readmenator: _flowcharts (16).

- `readmenator/_models.py` ranks 1 by PageRank, 115 importers, 23 symbols: Data model types for the readmenator knowledge graph.
- `readmenator/parsers/_base.py` ranks 2 by PageRank, 20 importers, 6 symbols: LanguageParser base class with shared docstring and signature extraction.
- `readmenator/parsers/__init__.py` ranks 3 by PageRank, 3 importers, 2 symbols: Parser factory: maps file extensions to per-language LanguageParser classes.
- Hotspot `tests/test_dataflow.py`: 47 symbols, 12 connections (score 0.16).
- Hotspot `readmenator/_models.py`: 23 symbols, 120 connections (score 0.12).
- Taint: 1 paths reach this group via subprocess.
- Surprising bridge: _cpg.py <-> test_schemas.py (5 hops across communities).
- Key entities: file:readmenator/_models.py, sym:readmenator/_models.py::Symbol@18, sym:readmenator/_models.py::Node@37, sym:readmenator/parsers/_base.py::parse@36, sym:readmenator/_models.py::Edge@58, file:tests/test_dataflow.py, file:tests/test_parsers_property.py, sym:tests/test_dataflow.py::_analyze@17
- Rating 5.2/10 = 7 x PageRank share 0.75 + 3 x risk 0.00. Internal imports: 102.

## readmenator: _graphrag (`c4`, community, rating 3.8)

17 files under readmenator (py 17), mostly utility. Core file readmenator/_category.py (PageRank 0.1115, imported by 9 files): Category theory model for the readmenator code graph. Key abstractions: EdgeKind, Morphism, Category, TypedGraph, weight, add_object. Depends on readmenator: _app (18), readmenator/parsers (12), readmenator: _diagrams (3). Used by readmenator: _pipeline (12), readmenator: _app (7), readmenator: _diagrams (3).

- `readmenator/_category.py` ranks 1 by PageRank, 9 importers, 26 symbols: Category theory model for the readmenator code graph.
- `readmenator/_rank.py` ranks 2 by PageRank, 11 importers, 18 symbols: PageRank, Personalized PageRank, HITS, and composite scoring.
- `readmenator/__init__.py` ranks 3 by PageRank, 1 importers, 0 symbols: ReadMenator -- Zero-token polyglot codebase knowledge graph generator.
- Hotspot `tests/test_ranking.py`: 72 symbols, 13 connections (score 0.25).
- Hotspot `readmenator/_graphrag.py`: 53 symbols, 27 connections (score 0.19).
- Dependency cycle: __init__.py -> _app.py -> _bundlegraph.py -> _forcegraph.py -> _graphlayout.py -> __init__.py.
- 1 layer violations, e.g. test_components.py (testing) -> _components.py (presentation).
- Taint: 1 paths reach this group via subprocess.
- Key entities: file:tests/test_ranking.py, file:readmenator/_graphrag.py, file:tests/test_components.py, file:readmenator/_components.py, file:tests/test_graphrag.py, file:readmenator/_category.py, file:readmenator/_rank.py, file:readmenator/_query.py
- Rating 3.8/10 = 7 x PageRank share 0.55 + 3 x risk 0.00. Internal imports: 26.

## readmenator: _diagrams (`c3`, community, rating 2.0)

24 files under readmenator (py 24), mostly utility. Core file readmenator/_project_config.py (PageRank 0.0128, imported by 18 files): Per-project persistent configuration (readmenator.toml). Key abstractions: template_text, config_path, ensure_project_config, parse_toml, load_project_config, display_name. Depends on readmenator: _app (29), readmenator/parsers (13), readmenator: _pipeline (3). Used by readmenator: _app (17), readmenator: _pipeline (9), readmenator: _flowcharts (6).

- `readmenator/_project_config.py` ranks 1 by PageRank, 18 importers, 18 symbols: Per-project persistent configuration (readmenator.toml).
- `readmenator/_graphlayout.py` ranks 2 by PageRank, 6 importers, 42 symbols: Deterministic graph layout algorithms for animated renders.
- `readmenator/_htmlpack.py` ranks 3 by PageRank, 8 importers, 5 symbols: Compact JSON payload embedding for self-contained HTML pages.
- Hotspot `readmenator/_diagrams.py`: 98 symbols, 43 connections (score 0.34).
- Hotspot `tests/test_interactive_graph.py`: 73 symbols, 43 connections (score 0.26).
- Dependency cycle: __init__.py -> _app.py -> _bundlegraph.py -> _forcegraph.py -> _graphlayout.py -> __init__.py.
- 6 layer violations, e.g. test_layout_quality.py (testing) -> _forcegraph_page.py (presentation).
- Taint: 4 paths reach this group via subprocess.
- Key entities: file:readmenator/_diagrams.py, file:tests/test_interactive_graph.py, file:readmenator/_graphlayout.py, file:readmenator/_forcegraph.py, file:tests/test_project_config.py, file:tests/test_bundlegraph.py, file:tests/test_graphlayout.py, file:readmenator/_project_config.py
- Rating 2.0/10 = 7 x PageRank share 0.29 + 3 x risk 0.00. Internal imports: 61.

## readmenator: _pipeline (`c2`, community, rating 1.8)

25 files under readmenator (py 25), mostly testing. Core file readmenator/_readme_injector.py (PageRank 0.0056, imported by 7 files): Injects a knowledge base section into the project README (Markdown or RST). Key abstractions: ReadmeInjector, inject, remove, GraphAnalyzer, dominant_directory, analyze. Depends on readmenator: _app (32), readmenator/parsers (26), readmenator: _graphrag (12). Used by readmenator: _app (13), readmenator: _diagrams (3), readmenator: _graphrag (2).

- `readmenator/_readme_injector.py` ranks 1 by PageRank, 7 importers, 11 symbols: Injects a knowledge base section into the project README (Markdown or RST).
- `readmenator/_analyzer.py` ranks 2 by PageRank, 12 importers, 23 symbols: Graph analysis engine for the readmenator knowledge graph.
- `readmenator/_agent_injector.py` ranks 3 by PageRank, 5 importers, 14 symbols: Injects KNOWLEDGE_BASE.md references into AI agent instruction files.
- Hotspot `readmenator/_pipeline.py`: 59 symbols, 102 connections (score 0.23).
- Hotspot `tests/test_security.py`: 68 symbols, 11 connections (score 0.23).
- Taint: 1 paths reach this group via subprocess.
- Surprising bridge: test_agent_injector.py <-> test_schemas.py (6 hops across communities).
- Key entities: file:readmenator/_pipeline.py, file:tests/test_security.py, file:tests/test_agent_injector.py, sym:tests/test_security.py::_scan_content@71, file:tests/test_agent_output.py, file:tests/test_readme_injector.py, file:readmenator/_wiki.py, file:readmenator/_memory.py
- Rating 1.8/10 = 7 x PageRank share 0.26 + 3 x risk 0.00. Internal imports: 40.

## readmenator: _flowcharts (`c5`, community, rating 1.3)

17 files under readmenator (py 17), mostly utility. Core file readmenator/_symindex.py (PageRank 0.0059, imported by 7 files): Deterministic symbol index with call-site resolution. Key abstractions: SymbolDef, CallSite, ResolvedCall, SymbolIndex, build, methods_index. Depends on readmenator/parsers (16), readmenator: _app (14), readmenator: _diagrams (6). Used by readmenator: _app (6), readmenator: _pipeline (5), readmenator: _graphrag (3).

- `readmenator/_symindex.py` ranks 1 by PageRank, 7 importers, 22 symbols: Deterministic symbol index with call-site resolution.
- `readmenator/_flowlayout.py` ranks 2 by PageRank, 6 importers, 11 symbols: Flow graph model and deterministic layered layout (Sugiyama style).
- `readmenator/_session.py` ranks 3 by PageRank, 3 importers, 9 symbols: Build session: compute every shared intermediate result once per run.
- Hotspot `readmenator/_flowcharts.py`: 55 symbols, 25 connections (score 0.19).
- Hotspot `readmenator/_apidocs.py`: 52 symbols, 24 connections (score 0.18).
- 3 layer violations, e.g. test_apidocs.py (testing) -> _apidocs_page.py (presentation).
- Taint: 1 paths reach this group via subprocess.
- Surprising bridge: _docstrings.py <-> test_graphlayout.py (5 hops across communities).
- Key entities: sym:readmenator/_flowcharts.py::add@819, file:tests/test_apidocs.py, file:readmenator/_apidocs.py, file:readmenator/_flowcharts.py, file:tests/test_uml.py, file:readmenator/_apidocs_render.py, file:tests/test_flowcharts.py, file:readmenator/_documentation.py
- Rating 1.3/10 = 7 x PageRank share 0.19 + 3 x risk 0.00. Internal imports: 34.

## readmenator: _video (`c6`, community, rating 0.5)

7 files under readmenator (py 7), mostly utility. Core file readmenator/_video.py (PageRank 0.0053, imported by 8 files): Cinematic codebase overview video, general purpose. Key abstractions: Backdrop, CinematicVideoRenderer, ease, fmt_int, mix, alpha. Depends on readmenator: _app (8), readmenator/parsers (2), readmenator: _diagrams (2). Used by readmenator: _pipeline (2), readmenator: _app (1), readmenator: _diagrams (1).

- `readmenator/_video.py` ranks 1 by PageRank, 8 importers, 119 symbols: Cinematic codebase overview video, general purpose.
- `readmenator/_gpu.py` ranks 2 by PageRank, 3 importers, 7 symbols: Optional GPU detection for layout, embeddings and video encoding.
- `readmenator/_soundtrack.py` ranks 3 by PageRank, 2 importers, 27 symbols: Procedural synthwave soundtrack for the overview video.
- Hotspot `readmenator/_video.py`: 119 symbols, 55 connections (score 0.42).
- Hotspot `tests/test_soundtrack.py`: 51 symbols, 24 connections (score 0.18).
- Key entities: file:readmenator/_video.py, file:tests/test_soundtrack.py, file:readmenator/_soundtrack.py, file:tests/test_video.py, sym:readmenator/_embed.py::find@125, file:readmenator/_embed.py, sym:readmenator/_video.py::alpha@133, sym:readmenator/_video.py::CinematicVideoRenderer@1070
- Rating 0.5/10 = 7 x PageRank share 0.07 + 3 x risk 0.00. Internal imports: 11.

## unassigned files (`c7`, community, rating 0.2)

4 files under root (py 2, js 1, sh 1), mostly utility. Core file deploy.sh (PageRank 0.0024, imported by 0 files): one-liner deploy via deploynator (generic per-repo script). Key abstractions: ensure_pkg, Fe, as, as, wa, Na.

- `deploy.sh` ranks 1 by PageRank, 0 importers, 1 symbols: one-liner deploy via deploynator (generic per-repo script).
- `readmenator/_vendor/force-graph.min.js` ranks 2 by PageRank, 0 importers, 35 symbols: Version 1.52.0 force-graph - https://github.com/vasturiano/force-graph
- `readmenator_orchestrator.py` ranks 3 by PageRank, 0 importers, 37 symbols: test_rebuild_command_includes_full_concept_layer: The orchestrator must force a full rebuild with all improvements.
- Hotspot `readmenator/_vendor/force-graph.min.js`: 35 symbols, 1732 connections (score 0.72).
- Hotspot `readmenator_orchestrator.py`: 37 symbols, 15 connections (score 0.13).
- Key entities: file:readmenator/_vendor/force-graph.min.js, file:readmenator_orchestrator.py, sym:readmenator_orchestrator.py::run@372, sym:readmenator_orchestrator.py::_safe_env@68, sym:readmenator_orchestrator.py::process@202, sym:readmenator_orchestrator.py::_validate_repo_name@56, sym:readmenator_orchestrator.py::Config@21, sym:readmenator_orchestrator.py::__init__@84
- Rating 0.2/10 = 7 x PageRank share 0.03 + 3 x risk 0.00. Internal imports: 0.
