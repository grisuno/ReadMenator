# Getting started

## Install

```bash
pip install readmenator
```

Or from a checkout:

```bash
pip install .
```

Python 3.10 or newer. No runtime dependencies.

## Analyze a project

```bash
readmenator /path/to/project --rebuild
```

The first run:

1. scans the tree (symlinks refused, size and depth limits enforced);
2. parses 19 languages into symbols, imports, calls, and inheritance;
3. resolves imports to project files;
4. writes `KNOWLEDGE_BASE.md`, the agent docs, the wiki, the API reference,
   GraphRAG index, maps, and (when PIL and ffmpeg exist) the overview video;
5. injects a short reference into the project README and AI agent files;
6. creates `readmenator.toml` for per-project settings.

## Incremental updates

```bash
readmenator . update
readmenator . fresh   # exit 0 = generated docs match the sources
```

`update` re-scans changed files through a SHA256 content cache. `fresh`
compares the source fingerprint recorded in `readmenator-agent/MANIFEST.json`
with the current tree, so docs generated before a commit stay fresh after it.

## Look at the output

- `KNOWLEDGE_BASE.md` -- the human dashboard and graph.
- `readmenator-agent/` -- grep-friendly files for agents.
- `readmenator-wiki/` -- progressive-disclosure wiki.
- `readmenator-maps/` -- interactive explorers and system maps.
- `docs/` -- the complete static site after `readmenator . pages`.
- `readmenator-apidocs/` -- Sphinx/Doxygen-style API reference.

## Query instead of reading

```bash
readmenator . summary
readmenator . explain SymbolName
readmenator . path A B
readmenator . ask "how does caching work?"
```

## Serve to an agent

```bash
readmenator . serve          # MCP over stdio
readmenator . explorer       # local force-graph explorer
```
