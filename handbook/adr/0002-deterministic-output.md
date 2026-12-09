# ADR 0002: Deterministic output

## Status
Accepted.

## Context
Generated docs are committed and diffed. Unstable ordering or timestamps
create noise and make it impossible to tell a real change from a rerun.

## Decision
Sort every traversal, seed every layout, break ties by the smallest stable key,
and keep wall-clock timestamps out of machine manifests. Content hashes, not
mtimes, key the cache.

## Consequences
- Same input, same bytes; mutation tests can assert exact output.
- `source_fingerprint` lets docs generated before a commit stay fresh after it.
- Any new renderer must justify and test its ordering.
