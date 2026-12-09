## What

<!-- One paragraph: the contract that changed and why. -->

## Why

<!-- The problem, the user, the evidence. Link the issue. -->

## Checklist

- [ ] Tests: `python -m pytest tests/ -q` (Python 3.10-3.12)
- [ ] New contract has a `tests/test_<contract>.py` and a mutation check
- [ ] Docs: `python -m readmenator . docs-check --authored`
- [ ] `CLAUDE.md` updated for contract changes
- [ ] `CHANGELOG.md` updated
- [ ] No new runtime dependency, no network call in analysis/export, no hardcoded path
- [ ] No secrets, no generated artifacts committed unless intended

## Evidence

<!-- Test output, before/after, screenshots of the affected map. -->
