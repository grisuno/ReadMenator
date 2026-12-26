# AGENTS.md

Guidance for AI agents working in this repository. Read this before editing.

## Read order

1. `readmenator-agent/MEMORY.md` -- rules, workflow, done criteria, session log.
2. `readmenator-wiki/index.md` -- the big picture: communities, god nodes.
3. `handbook/README.md` -- authored docs for humans and agents.
4. `readmenator-agent/INDEX.md` -- file to purpose to used-by count.
5. `readmenator-agent/GOTCHAS.md` -- blast radius before touching a hub.
6. `readmenator-agent/KB_<subsystem>.md` -- only the subsystem you touch.

Freshness: `readmenator . fresh` (exit 1 means stale: `readmenator . --rebuild`).
Without the CLI, compare `git_commit` in `readmenator-agent/MANIFEST.json` with
`git log -1`.

## Locate before you search

```bash
grep -n '<keyword>' readmenator-agent/INDEX*.md readmenator-agent/SYMBOLS*.md
readmenator . ask "<question>"
readmenator . docs-check --authored        # lint documentation links
```

Large agent docs are paged as `NAME_p2.md`; always grep with `NAME*.md`.

## Commands

```bash
python -m pytest tests/ -q
python -m readmenator . --rebuild
python -m readmenator . docs-check --manifest
python -m readmenator . pages-gh --dry-run
```

## Conventions

- English only, no emojis, docstrings on every function, no code comments.
- Standard library only; no new runtime dependencies.
- Every tuneable goes in `Config`; every output path comes from Config.
- One module per contract and one `tests/test_<contract>.py` per module.
- Escape untrusted text at the boundary; refuse symlinks; bound every loop.
- Never commit generated artifacts unless the task explicitly asks.
- Update `CLAUDE.md` and `CHANGELOG.md` when a contract changes.

## Where things live

| Need | File |
|---|---|
| All settings | `readmenator/_config.py` |
| Orchestrator | `readmenator/_app.py` |
| Lazy components | `readmenator/_pipeline.py` |
| CLI dispatch | `readmenator/__main__.py` |
| MCP server | `readmenator/_mcp_server.py` |
| Pages deployment | `readmenator/_pages.py` |
| Docs quality | `readmenator/_docscheck.py` |
| Authored docs | `handbook/` |

## Done means

Tests pass on 3.10-3.12, docs regenerated, no placeholders, no hardcoded
paths, and the mutation check kills a deliberately broken validator, escaper,
or ordering.

<!-- readmenator-agent-kb-link -->
## Project Knowledge Base (MUST read before coding)

Generated offline by [ReadMenator](https://github.com/grisuno/ReadMenator) (zero-token static analysis). Humans: `KNOWLEDGE_BASE.md`.

0. Memory: `cat readmenator-agent/MEMORY.md` (business rules, workflow, constraints, style, done criteria, session log). Record new decisions with `readmenator . remember "<note>" --kind decision`.
1. Freshness: `readmenator . fresh` (exit 1 means stale: run `readmenator . --rebuild`). Without the CLI, compare `git_commit` in `readmenator-agent/MANIFEST.json` with `git log -1`.
2. Orient: `ls *.md readmenator-agent/ readmenator-wiki/`, then read `readmenator-wiki/index.md` (big picture, communities, god nodes).
3. Locate: `grep -n '<keyword>' readmenator-agent/INDEX*.md readmenator-agent/SYMBOLS*.md` before any `glob` over sources; for questions use `readmenator . ask "<question>"` (GraphRAG, `--global` for overviews).
4. Context: `cat readmenator-agent/KB_<subsystem>.md` for the subsystem you touch.
5. Before editing: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md` (blast radius, cycles, findings).

Also: `API*.md` (public functions, one line each), `ARCHITECTURE*.md` (dependency pairs), `recipes/*.md` (grounded task steps). Large docs are paged as `NAME_p2.md`, so always grep with `NAME*.md`.

    pip install readmenator && readmenator . --rebuild
<!-- /readmenator-agent-kb-link -->
