# MCP for agents

ReadMenator speaks the Model Context Protocol over stdio, with no external
dependencies:

```bash
readmenator . serve
readmenator-mcp /path/to/project
```

## Tools

| Tool | Returns |
|---|---|
| `readmenator.summary` | Files, symbols, languages |
| `readmenator.query` | Symbol and file search |
| `readmenator.explain` | Symbol detail with relationships |
| `readmenator.path` | Dependency chain between two symbols |
| `readmenator.findings` | Security findings |
| `readmenator.taint` | Taint propagation |
| `readmenator.hotspots` | Complexity plus centrality ranking |
| `readmenator.cycles` | Dependency cycles |
| `readmenator.communities` | Import-based groups |
| `readmenator.layers` | Architectural layers |
| `readmenator.layer_violations` | Forbidden layer edges |
| `readmenator.graphrag` | Budgeted retrieval context |
| `readmenator.memory` | Project memory |
| `readmenator.remember` | Append a memory note |
| `readmenator.recall` | Zero-inference recall |
| `readmenator.docs` | Search the documentation corpus |
| `readmenator.rebuild` / `update` | Regenerate |
| `readmenator.export_json` | Graph export |

## Resources

`readmenator://summary`, `//graph`, `//findings`, `//analysis`, `//kb`,
`//concepts`, `//forcegraph`, `//analytics`, `//graphrag`, `//memory`, and
`//schemas` (the packaged JSON Schemas for machine-readable outputs).

## Recommended agent loop

1. Read `readmenator-agent/MEMORY.md`.
2. Read `readmenator-wiki/index.md` for the big picture.
3. Use `readmenator.docs` or `readmenator.query` to locate a file.
4. Use `readmenator.graphrag` for a question that spans files.
5. Before editing, read `GOTCHAS.md` and `SECURITY.md`.
6. Record a decision with `readmenator.remember`.
