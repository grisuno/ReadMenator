# GraphRAG

GraphRAG turns the analysis graph into a retrieval index without spending a
single LLM token.

```bash
readmenator . graphrag
readmenator . ask "how are payloads compressed?"
readmenator . ask "what are the main subsystems?" --global
readmenator . ask "where is the cache stored?" --local --budget 4000
```

## What is indexed

- **Entities**: files, symbols (`file::name@line`), concepts, external
  imports, and memory log notes.
- **Relationships**: defines, resolved imports, calls, inherits, documents,
  imports, and concept `depends_on`.
- **Text units**: one per symbol span (capped), file docs, and memory notes.
  Privacy mode drops source text and docs.
- **Reports**: level 0 is the analyzer communities, level 1 the themes over
  the community graph, level 2 the root overview.

## How retrieval works

Local search runs BM25 over entities and text units, uses the hits as seeds
for a Personalized PageRank walk, and then packs the top entities,
relationships, reports, and source units into a context budget. Global
search map-reduces the community reports instead. `auto` picks based on the
question and the entity hit count.

## Files

`readmenator-graphrag/` holds `index.json` (with `schema_version`),
`entities.jsonl`, `relationships.jsonl`, `communities.jsonl`,
`text_units.jsonl`, and `REPORTS.md`.

## Honest limits

Communities and ratings are INFERRED. Extractive report text quotes the
corpus; it does not invent prose. Ambiguous call edges remain ambiguous.
