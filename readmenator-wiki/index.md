# Second Brain

*Last synthesized: 2026-12-26 | 181 files | 8 concept pages | offline, zero tokens*

> Raw sources -> readmenator wiki -> links (Karpathy LLM Wiki Pattern, deterministic).
> Start here, then open one community page. Prefer grep over full reads.

## Vault Overview

The codebase centres on `_config.py`, `_models.py`, `_app.py`. Architecturally it is 6 layers, dominant utility (99 files) across 8 import-based communities. Recorded risk surface: 0 security findings and 1 dependency cycles.

Surprising tissue lives between readmenator: _app, readmenator/parsers, readmenator: _pipeline: 20 extracted cross-community imports and 0 inferred bridges. Follow `connections.json` sorted by strength before refactoring.

Open work clusters around documentation (88% file coverage), 0 security findings, 20 taint paths, and 5 suggested exploration questions in `queries.md`.

## Stats

| Metric | Value |
|--------|-------|
| Files | 181 |
| Symbols | 3666 |
| Resolved imports | 697 |
| Languages | js, py, sh |
| Communities | 8 |
| Doc coverage | 88% (159/181 files) |
| Security findings | 0 |
| Estimated read cost | ~104663 tokens (chars/4, offline so $0) |

## Reading Order

1. Skim Stats and God Nodes below for blast radius.
2. Open the largest community page first, then follow Connections.
3. Use `queries.md` for the next question; log the answer there.

```
grep -rn '<keyword>' index.md community_*.md
readmenator query "<question>" --target ReadMenator
```

## Concept Wiki

- [readmenator: _app (49 files, cohesion 0.43)](./community_0_readmenator_app.md)
- [readmenator/parsers (38 files, cohesion 0.52)](./community_1_readmenator_parsers.md)
- [readmenator: _pipeline (25 files, cohesion 0.28)](./community_2_readmenator_pipeline.md)
- [readmenator: _diagrams (24 files, cohesion 0.40)](./community_3_readmenator_diagrams.md)
- [readmenator: _graphrag (17 files, cohesion 0.31)](./community_4_readmenator_graphrag.md)
- [readmenator: _flowcharts (17 files, cohesion 0.41)](./community_5_readmenator_flowcharts.md)
- [readmenator: _video (7 files, cohesion 0.31)](./community_6_readmenator_video.md)
- [orphans (4 files, cohesion 0.00)](./community_7_orphans.md)

## God Nodes

| File | Score |
|------|-------|
| `readmenator/_config.py` | 236.1 |
| `readmenator/_models.py` | 208.3 |
| `readmenator/_app.py` | 114.4 |
| `readmenator/_pipeline.py` | 107.9 |
| `readmenator/parsers/__init__.py` | 48.2 |

## Strongest Connections

- 4 -> 0: depends_on (strength 0.9, EXTRACTED)
- 4 -> 3: depends_on (strength 0.9, EXTRACTED)
- 4 -> 5: depends_on (strength 0.9, EXTRACTED)
- 4 -> 1: depends_on (strength 0.9, EXTRACTED)
- 4 -> 2: depends_on (strength 0.9, EXTRACTED)
- 0 -> 3: depends_on (strength 0.9, EXTRACTED)
- 0 -> 1: depends_on (strength 0.9, EXTRACTED)
- 0 -> 2: depends_on (strength 0.9, EXTRACTED)
- 3 -> 1: depends_on (strength 0.9, EXTRACTED)
- 2 -> 1: depends_on (strength 0.9, EXTRACTED)

## Navigation Tips

- Obsidian Graph View works: every community page links back here.
- `connections.json` is machine-readable for GraphRAG pipelines.
- `REPORT.md` states what was extracted vs inferred and current limits.
- Regenerate offline: `readmenator . --rebuild` (no network, no tokens).
