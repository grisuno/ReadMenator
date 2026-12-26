# ADR 0006: Separate generated and authored documentation

## Status
Accepted.

## Context
Most documentation is regenerated from the graph and must never be edited by
hand. Some explanations (why decisions were made, how to contribute) cannot be
extracted from code.

## Decision
Generated docs live in the configured output directories and are regenerated
wholesale. Authored docs live in `handbook/` and at the repository root. The
static site publishes both: generated markdown from the outputs, authored pages
through the docs collector. `docs-check` lints links and anchors across both
and writes `DOCS.json` describing the corpus.

## Consequences
- Regeneration never destroys human writing.
- Agents get one manifest covering both sources.
- Stale generated docs are detected against the recorded git commit.
