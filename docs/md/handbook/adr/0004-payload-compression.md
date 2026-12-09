# ADR 0004: Compress embedded page payloads

## Status
Accepted.

## Context
Self-contained explorer pages embed large JSON payloads. Plain JSON is
grep-friendly but makes multi-megabyte HTML files that are slow to parse.

## Decision
Keep plain JSON below a threshold; above it, embed deterministic gzip+base64
and decode in the browser with the native `DecompressionStream`. The loader
resolves either encoding, so the page logic is unchanged. Payloads are written
with mtime 0 so bytes stay reproducible.

## Consequences
- Much smaller pages with zero external requests and no dependencies.
- Small payloads remain readable in the HTML.
- Tests decode both encodings and compare the resulting DOM payloads.
