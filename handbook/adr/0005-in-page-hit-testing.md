# ADR 0005: Hit-test in the page, not in the engine

## Status
Accepted.

## Context
The force-graph engine repaints its shadow canvas at a low rate, so pointer
picking against it drifts while nodes move.

## Decision
Disable engine pointer picking. The page hit-tests pointer events against the
positions it drew in the same frame, in priority order: node glyph, label,
enlarged grab area, then dependency edges. While a focus is active only
highlighted edges are pickable.

## Consequences
- Selection matches what the user sees, even mid-layout.
- The page owns interaction logic, which keeps it testable without the engine.
- More code in the template, paid for by predictable behaviour.
