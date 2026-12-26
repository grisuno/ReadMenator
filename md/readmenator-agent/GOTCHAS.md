# Gotchas

## God Nodes (high connectivity)

These files have the most connections. Changes here have high blast radius.

- `readmenator/_config.py` (score: 236.10, imported by 118 files)
- `readmenator/_models.py` (score: 208.30, imported by 102 files)
- `readmenator/_app.py` (score: 114.40, imported by 18 files)
- `readmenator/_pipeline.py` (score: 107.90, imported by 2 files)
- `readmenator/parsers/__init__.py` (score: 48.20, imported by 3 files)
- `readmenator/parsers/_base.py` (score: 44.60, imported by 20 files)
- `readmenator/_forcegraph.py` (score: 44.30, imported by 10 files)
- `readmenator/_diagrams.py` (score: 39.80, imported by 9 files)
- `readmenator/_video.py` (score: 37.90, imported by 5 files)

## Blast Radius (change impact)

Editing these files can break the listed number of dependents. Run their tests after any change.

- `readmenator/_config.py` -- 50 direct, 118 total dependents
- `readmenator/_category.py` -- 9 direct, 107 total dependents
- `readmenator/_models.py` -- 50 direct, 102 total dependents
- `readmenator/parsers/_base.py` -- 20 direct, 51 total dependents
- `readmenator/_gitmeta.py` -- 10 direct, 49 total dependents
- `readmenator/_purpose.py` -- 7 direct, 47 total dependents
- `readmenator/_walk.py` -- 2 direct, 47 total dependents
- `readmenator/_resolver.py` -- 8 direct, 46 total dependents
- `readmenator/_rank.py` -- 11 direct, 45 total dependents
- `readmenator/_session.py` -- 3 direct, 45 total dependents

## Hotspots (complexity + centrality)

- `readmenator/_vendor/force-graph.min.js` -- complexity: 0.3, centrality: 1.0, combined: 0.7
- `readmenator/_video.py` -- complexity: 1.0, centrality: 0.0, combined: 0.4
- `readmenator/_app.py` -- complexity: 0.9, centrality: 0.1, combined: 0.4
- `readmenator/_diagrams.py` -- complexity: 0.8, centrality: 0.0, combined: 0.3
- `readmenator/_mcp_server.py` -- complexity: 0.7, centrality: 0.0, combined: 0.3
- `readmenator/_pipeline.py` -- complexity: 0.5, centrality: 0.1, combined: 0.2
- `readmenator/_flowcharts.py` -- complexity: 0.5, centrality: 0.0, combined: 0.2
- `readmenator/_graphrag.py` -- complexity: 0.4, centrality: 0.0, combined: 0.2
- `readmenator/_apidocs.py` -- complexity: 0.4, centrality: 0.0, combined: 0.2
- `readmenator/_apidocs_render.py` -- complexity: 0.4, centrality: 0.0, combined: 0.2

## Dependency Cycles

Circular dependencies. Refactor to break the cycle.

- `readmenator/__init__.py` -> `readmenator/_app.py` -> `readmenator/_bundlegraph.py` -> `readmenator/_forcegraph.py` -> `readmenator/_graphlayout.py` -> `readmenator/__init__.py`

## Layer Violations

- `tests/test_apidocs.py` (testing) -> `readmenator/_apidocs_page.py` (presentation): testing must not import presentation
- `tests/test_apidocs.py` (testing) -> `readmenator/_apidocs_render.py` (presentation): testing must not import presentation
- `tests/test_components.py` (testing) -> `readmenator/_components.py` (presentation): testing must not import presentation
- `tests/test_docbranch.py` (testing) -> `readmenator/_pages.py` (presentation): testing must not import presentation
- `tests/test_flowcharts.py` (testing) -> `readmenator/_apidocs_page.py` (presentation): testing must not import presentation
- `tests/test_folder_readme.py` (testing) -> `readmenator/_components.py` (presentation): testing must not import presentation
- `tests/test_layout_quality.py` (testing) -> `readmenator/_forcegraph_page.py` (presentation): testing must not import presentation
- `tests/test_pages.py` (testing) -> `readmenator/_pages.py` (presentation): testing must not import presentation
- `tests/test_project_config.py` (testing) -> `readmenator/_viewer_ui.py` (presentation): testing must not import presentation
- `tests/test_project_config.py` (testing) -> `readmenator/_viewer_ui.py` (presentation): testing must not import presentation
