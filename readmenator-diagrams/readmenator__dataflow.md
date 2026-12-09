# readmenator: _dataflow

readmenator: _dataflow groups 35 files (py) around Config, AnalyticsBuilder, __init__, build, _layer_distribution. Corpus analytics aggregations for the readmenator knowledge graph.

```mermaid
graph LR
    readmenator["readmenator"]
    tests["tests"]
    tests -- "calls into" --> readmenator
```

## readmenator (1.1)

readmenator groups 18 files (py) around Config, AnalyticsBuilder, __init__, build, _layer_distribution. Corpus analytics aggregations for the readmenator knowledge graph.

## tests (1.2)

tests groups 17 files (py) around TestFileCacheContract, setUp, tearDown, _write, test_compute_hash_returns_hex_string. Contract tests for the FileCache.

**Files**:

- readmenator/_analytics.py
- readmenator/_concepts.py
- readmenator/_config.py
- readmenator/_cursorrules_generator.py
- readmenator/_dataflow.py
- readmenator/_dead_code.py
- readmenator/_embed.py
- readmenator/_exclusions.py
- readmenator/_explorer.py
- readmenator/_exporter.py
- readmenator/_hotspots.py
- readmenator/_layer_rules.py
- readmenator/_linter.py
- readmenator/_pages.py
- readmenator/_provenance.py
- readmenator/_refactorizer.py
- readmenator/_rule_gen.py
- readmenator/_scantext.py
- tests/test_cache.py
- tests/test_concepts.py
- tests/test_config.py
- tests/test_cursorrules.py
- tests/test_dataflow.py
- tests/test_dead_code.py
- tests/test_docscheck.py
- tests/test_exporter.py
- tests/test_hotspots.py
- tests/test_interactive_graph.py
- tests/test_layer_rules.py
- tests/test_linter.py
- tests/test_pages.py
- tests/test_parsers.py
- tests/test_parsers_new.py
- tests/test_refactorizer.py
- tests/test_rule_gen.py
