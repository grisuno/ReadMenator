# Contributing

Read `CONTRIBUTING.md` at the repository root for the short version. This
page is the working detail.

## Setup

```bash
git clone https://github.com/grisuno/ReadMenator
cd ReadMenator
pip install -e .
python -m pytest tests/ -q
```

## Contract-first workflow

The project follows SDD + TDD + BDD:

1. Describe the contract (inputs, outputs, failure modes, security).
2. Write the failing test as `test_<contract>_<behavior>`.
3. Implement the smallest correct module.
4. Add a mutation check: break validation, escaping, or ordering; a surviving
   mutant means the test is too weak.
5. Run the suite and the documentation checks:

```bash
python -m pytest tests/ -q
python -m readmenator . docs-check --authored
```

## Rules

- English only in code, docstrings, comments, and output. No emojis.
- Every public and private function has a docstring.
- No comments in code; explain intent in docstrings instead.
- No new runtime dependencies. Standard library only.
- No hardcoded tuneables: add a field to `Config`.
- No absolute paths; no network calls from analysis or export modules.
- New module means new contract test file.
- Boy scout: fix security debt you touch.

## Definition of done

Tests pass on Python 3.10, 3.11, and 3.12; docs regenerated; `CLAUDE.md` and
`CHANGELOG.md` updated for contract changes; no placeholders or TODO stubs.
