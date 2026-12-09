# readmenator: _app

readmenator: _app groups 30 files (py) around EdgeKind, __str__, Morphism, weight, Category. Launcher shim that runs the readmenator CLI from a source checkout.

```mermaid
graph LR
    readmenator["readmenator"]
    root["root"]
    tests["tests"]
    root -- "calls into" --> readmenator
    tests -- "calls into" --> readmenator
```

## readmenator (2.1)

readmenator groups 17 files (py) around EdgeKind, __str__, Morphism, weight, Category. ReadMenator -- Zero-token polyglot codebase knowledge graph generator.

## root (2.2)

root groups 1 files (py). Launcher shim that runs the readmenator CLI from a source checkout.

## tests (2.3)

tests groups 12 files (py) around _node, _fixture, TestComponentSchemaContract, setUp, test_top_level_keys_match_schema. Contract tests for the component diagram exporter.

**Files**:

- readmenator.py
- readmenator/__init__.py
- readmenator/__main__.py
- readmenator/_app.py
- readmenator/_category.py
- readmenator/_docbranch.py
- readmenator/_explain.py
- readmenator/_graphrag.py
- readmenator/_hypotheses.py
- readmenator/_mcp_server.py
- readmenator/_projections.py
- readmenator/_query.py
- readmenator/_rank.py
- readmenator/_receipts.py
- readmenator/_schemas/__init__.py
- readmenator/_uncertainty.py
- readmenator/_watcher.py
- readmenator/_yaralite.py
- tests/test_components.py
- tests/test_diagrams.py
- tests/test_docbranch.py
- tests/test_gh_wiki.py
- tests/test_graphrag.py
- tests/test_htmlpack.py
- tests/test_integration.py
- tests/test_mcp_server.py
- tests/test_query.py
- tests/test_ranking.py
- tests/test_receipts.py
- tests/test_schemas.py
