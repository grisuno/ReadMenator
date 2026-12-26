# Project memory

`readmenator-agent/MEMORY.md` carries what the code cannot show: rules,
decisions with reasons, workflow, style, minimum deliverables, risks, and a
session log that survives regeneration.

```bash
readmenator . memory
readmenator . remember "Cache keys are content hashes, never mtimes" --kind decision --sem "cache, sha256"
readmenator . recall "why content hashes"
```

## Layout

1. Purpose and domain vocabulary (with citations)
2. Workflow commands
3. Rules and constraints (declared ones quoted with `file:line`)
4. Style norms
5. Minimum deliverables (declared plus measured baseline)
6. Risks
7. Session log (preserved byte for byte)

## Recall

Recall is zero-inference: query tokens match the note body (weight 1.0) or
the `| sem:` seeds (0.8), and Hebbian co-activation boosts notes that fired
together before. Winners reinforce the graph, stored in
`MEMORY_STATE.json`; corrupt state degrades to lexical scoring.

No embeddings, no model calls, no network. Notes are one sanitized line;
kind must be one of the configured kinds.
