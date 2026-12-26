# Privacy and security model

## What leaves the machine

Nothing during analysis or export. No telemetry, no analytics, no cloud API.
The optional local Ollama client talks to `localhost` only, and only when
explicitly enabled.

Network access appears only when you ask for it:

- `diagrams` / `pages` live maps load the pinned vis.js bundle from a CDN;
- the explorer's 3D and cinema modes load pinned three.js bundles;
- `pages-gh`, `doc-branch`, and `gh-wiki` talk to the remote you configured.

Static pages (force graph, edge bundles, flows, API browser) are
self-contained and make zero requests.

## Hardening

- Symlinks are refused everywhere files are read or written.
- File size and directory depth limits are enforced.
- Generated output directories are skipped when scanning.
- HTML, XML, JSON, and script payloads are escaped at the boundary.
- `gh`/`git` run as argument lists, never through a shell, with timeouts.
- Workflows and site files are only written when marked as generated; a file
  you own is never overwritten.

## Privacy mode

```bash
readmenator . --rebuild --privacy
```

Strips source snippets and docstrings from the knowledge base, CPG, SARIF,
GraphRAG text units, source viewer, and agent outputs. Structure, paths, and
counts remain.

## Reporting a vulnerability

See `SECURITY.md` at the repository root for the responsible disclosure
process.
