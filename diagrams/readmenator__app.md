# readmenator: _app

readmenator: _app groups 49 files (py) around Config, readmenatorApplication, __init__, ingest_receipts, _scan. Launcher shim that runs the readmenator CLI from a source checkout.

```mermaid
graph LR
    readmenator["readmenator"]
    root["root"]
    tests["tests"]
    root -- "calls into" --> readmenator
    tests -- "calls into" --> readmenator
```

## readmenator (1.1)

readmenator groups 26 files (py) around Config, readmenatorApplication, __init__, ingest_receipts, _scan. Command line entry point: argument parsing and subcommand dispatch.

## root (1.2)

root groups 1 files (py). Launcher shim that runs the readmenator CLI from a source checkout.

## tests (1.3)

tests groups 22 files (py) around _node, _edge, _big_project, TestAgentOutputBudget, test_agent_output_pages_respect_line_cap_on_large_projects. Contract tests for agent-facing output quality: budgets, purposes, freshness, noise.

**Files**:

- readmenator.py
- readmenator/__main__.py
- readmenator/_agent_output.py
- readmenator/_app.py
- readmenator/_cache.py
- readmenator/_config.py
- readmenator/_cursorrules_generator.py
- readmenator/_dead_code.py
- readmenator/_docbranch.py
- readmenator/_docmigrate.py
- readmenator/_docscheck.py
- readmenator/_folder_readme.py
- readmenator/_gh_wiki.py
- readmenator/_githistory.py
- readmenator/_gitmeta.py
- readmenator/_hypotheses.py
- readmenator/_layers.py
- readmenator/_linter.py
- readmenator/_markedblock.py
- readmenator/_mcp_server.py
- readmenator/_pages.py
- readmenator/_receipts.py
- readmenator/_refactorizer.py
- readmenator/_resolver.py
- readmenator/_schemas/__init__.py
- readmenator/_uncertainty.py
- readmenator/_watcher.py
- tests/test_agent_friendliness.py
- tests/test_cache.py
- tests/test_config.py
- tests/test_cursorrules.py
- tests/test_dead_code.py
- tests/test_diagrams.py
- tests/test_docbranch.py
- tests/test_docscheck.py
- tests/test_folder_readme.py
- tests/test_gh_wiki.py
- tests/test_githistory.py
- tests/test_htmlpack.py
- tests/test_integration.py
- tests/test_linter.py
- tests/test_mcp_server.py
- tests/test_pages.py
- tests/test_parsers.py
- tests/test_parsers_new.py
- tests/test_receipts.py
- tests/test_refactorizer.py
- tests/test_resolver.py
- tests/test_schemas.py
