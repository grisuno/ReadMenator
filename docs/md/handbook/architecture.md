# Architecture

ReadMenator is a pipeline of single-responsibility modules behind one
orchestrator. Each box below is a real module group; the generated
`readmenator-maps/flows.html` draws the same structure from the code.

```
scan -> parse -> resolve -> analyze -> render/export -> inject
```

## Stages

1. **Scan** (`_scanner.py`): secure traversal, gitignore awareness, privacy
   mode, file-level docs, content map for downstream analyses.
2. **Parse** (`parsers/`): one `LanguageParser` subclass per language behind
   a `ParserFactory`. Python uses `ast`; everything else uses regex with
   shared docstring and signature extraction in the base class.
3. **Resolve** (`_resolver.py`): raw import strings to project paths,
   including relative imports, dotted modules, C include directories, and
   extensionless includes.
4. **Analyze** (`_analyzer.py`, `_pipeline.py`): communities, god nodes,
   layers, taint, hotspots, cycles, change impact, rule suggestions, dataflow,
   concepts, GraphRAG.
5. **Render** (`_documentation.py`, `_wiki.py`, `_agent_output.py`,
   `_apidocs*`, `_forcegraph*`, `_bundlegraph*`, `_flow*`, `_diagrams.py`,
   `_video.py`): every artifact is a pure function of the graph plus Config.
6. **Inject** (`_readme_injector.py`, `_agent_injector.py`): idempotent,
   marker-delimited sections that reference the generated knowledge base.

## Design rules

- **One file per contract.** New behaviour gets its own module and test file.
- **Config is the only constants file.** Tuneables live in `_config.py`.
- **Factory + orchestrator.** `_pipeline.py` lazily constructs components;
  `_app.py` is a thin facade so the CLI and MCP server share one path.
- **No network in analysis or export.** `gh` and CDN URLs appear only where
  the user explicitly deploys or opens a live map.
- **Escape at the boundary.** HTML/XML/JSON payloads are escaped where they
  are embedded, and payloads that name a template token are never rescanned.

## Reading the generated docs

`readmenator-agent/ARCHITECTURE.md` lists internal dependency pairs.
`readmenator-wiki/index.md` explains the communities. `readmenator-apidocs/`
documents every public entity with signatures and coverage.
