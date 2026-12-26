# Roadmap

Ordered by intent, not by promise. Items move when tests and docs move with
them. The engineering principles are fixed: offline core, zero LLM tokens,
standard library only, deterministic output.

## Now

- [x] Force-graph explorer: layouts, lenses, path finder, tour, cinema, minimap.
- [x] Edge bundle explorer: circle and sphere, focus pulse, weighted flow.
- [x] Flows viewer: draw-on edges, travelling packets, keyboard access.
- [x] Gallery: reveal, view transitions, print styles, social meta.
- [x] Pages deployment with `gh`: generated workflow, site files, run watch.
- [x] Documentation quality: `docs-check`, `DOCS.json`, packaged schemas.
- [x] Agent entry points: `AGENTS.md`, `llms.txt`, `llms-full.txt`, MCP docs tool.

## Next

- [ ] Visual regression snapshots for the five map kinds.
- [ ] Benchmark report generated per release (scan time, payload bytes, suite time).
- [ ] More language parsers behind the existing `LanguageParser` contract.
- [ ] Signed release artifacts and reproducible-build notes.
- [ ] Translations of the handbook (English remains canonical).

## Never

- Telemetry, analytics, or a required cloud service.
- An LLM in the extraction path.
- Generated artifacts silently overwriting hand-written ones.
