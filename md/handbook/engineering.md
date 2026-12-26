# Engineering showcase

ReadMenator is built to be inspected. This page lists what the engineering
claims and the exact commands that verify each one. No number is copied
here: run the command and read the result.

## Verify it yourself

```bash
python -m pytest tests/ -q                 # full contract suite
python -m pytest --collect-only -q | tail -1 # how many tests exist
python -m readmenator . docs-check --manifest   # doc corpus + DOCS.json
python -m readmenator . summary            # files, symbols, imports
du -sh docs readmenator-maps              # published payload sizes
```

Determinism check: rebuild twice into a clean checkout and compare.

```bash
python -m readmenator . --rebuild --no-video
git diff --stat
```

The second run should produce no diff in generated documents (the video and
its poster are skipped on purpose).

## What is engineered

- **Parsers behind one contract.** Twenty-one languages share a
  `LanguageParser` base class; adding a language does not touch the scanner.
- **Graph-first analysis.** Communities, layers, taint, hotspots, cycles,
  change impact, concepts, and GraphRAG all read the same typed graph.
- **Deterministic rendering.** Sorted traversal, seeded layouts, content
  hashes, and no wall-clock timestamps in machine manifests.
- **Bounded payloads.** Embedded JSON is compressed above a threshold and
  decoded with the browser's native streams; every loop has a cap.
- **Self-contained pages.** The explorers, flows, and API browser make zero
  external requests; only the live vis.js maps and the 3D engine load a
  pinned CDN bundle.
- **Safety at the boundary.** Symlinks refused, untrusted text escaped,
  subprocesses as argument lists with timeouts.
- **Documentation as a product.** Authored handbook, generated agent docs,
  `llms.txt`, `llms-full.txt`, `DOCS.json`, packaged schemas, and an offline
  linter that keeps links honest.

## Where to look

| Question | Answer |
|---|---|
| Why no LLM? | [ADR 0001](adr/0001-offline-zero-token.md) |
| Why deterministic? | [ADR 0002](adr/0002-deterministic-output.md) |
| Why is gh optional? | [ADR 0003](adr/0003-gh-optional.md) |
| How are payloads compressed? | [ADR 0004](adr/0004-payload-compression.md) |
| Why hit-test in the page? | [ADR 0005](adr/0005-in-page-hit-testing.md) |
| Generated vs authored docs? | [ADR 0006](adr/0006-generated-vs-authored-docs.md) |

The generated knowledge base (`KNOWLEDGE_BASE.md`), the agent index, and the
wiki are rebuilt from this same source tree, so the documentation cannot
drift from the code without `readmenator . fresh` noticing.
