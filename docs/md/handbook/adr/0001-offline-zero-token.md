# ADR 0001: Offline analysis with zero LLM tokens

## Status
Accepted.

## Context
Codebase understanding is often delegated to LLMs, which sends source code
to a provider, costs tokens per run, and varies between runs.

## Decision
Extract structure with AST + regex and derive every insight with graph
algorithms. The core never calls the network. A local Ollama client exists for
optional prose and is disabled by default.

## Consequences
- Reproducible, private, and free to run.
- No semantic understanding of arbitrary prose; structure and names carry the
  analysis.
- Determinism makes diffs and `fresh` checks meaningful.
