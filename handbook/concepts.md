# Concepts

ReadMenator models a codebase as a typed graph, then derives documents from
that graph. Understanding five objects is enough to read every output.

## The graph

| Object | Fields | Meaning |
|---|---|---|
| `Symbol` | name, kind, line, doc, signature | A declaration inside a file |
| `Node` | node_id, label, kind, language, doc, symbols | A scanned file |
| `Edge` | source, target, relation, confidence | A typed relationship |

Relations are `imports`, `resolved_imports`, `calls`, and `inherits`.
`resolved_imports` only connects files inside the project; unresolved imports
stay as external names and are never invented as phantom files.

## Layers

Five architectural layers are detected from paths, naming, and imported
frameworks: presentation, business logic, data access, infrastructure, and
testing. A utility layer is inferred when nothing else fits. Layer violations
are reported, not hidden.

## Communities

Files are grouped by import structure with deterministic Louvain modularity
optimisation. Communities are numbered largest first and labelled from
production (non-test) files. Labels shared by several communities get a
directory prefix to stay unambiguous.

## Confidence

Every derived statement is tagged:

- **EXTRACTED** -- parsed directly (an import, a symbol, a line).
- **INFERRED** -- derived by a model (a community, a call resolution).
- **AMBIGUOUS** -- plausible but unresolved; reported, never silently dropped.

## Zero-token

Structure comes from AST + regex. No LLM is called, no tokens are spent, and
nothing leaves the machine. Optional local prose (Ollama) is off by default.

## Determinism

Traversal is sorted, layout is seeded, and machine manifests avoid wall-clock
timestamps. Running twice on the same tree produces the same bytes, which is
what makes diffs and `fresh` checks meaningful.
