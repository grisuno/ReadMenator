# ADR 0003: `gh` is an optional deployment convenience

## Status
Accepted.

## Context
Publishing to GitHub Pages can be done with git alone, but enabling Pages and
watching runs is easier with the GitHub CLI.

## Decision
`pages-gh` uses `gh` when available, always prints the equivalent commands,
and falls back to git/UI instructions. The analysis pipeline never depends on
`gh`, and every command runs as an argument list with a timeout and an
injectable runner for tests.

## Consequences
- Users without `gh` or network access lose nothing in the core.
- CI can test the exact commands without touching GitHub.
- Two deployment paths (branch and Actions) stay documented and supported.
