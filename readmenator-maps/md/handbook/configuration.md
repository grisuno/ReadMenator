# Configuration

Two layers, one rule: generic defaults live in `readmenator/_config.py`
(the frozen `Config` dataclass); per-project choices live in
`readmenator.toml`. CLI flags always win.

## readmenator.toml

Created on the first `--rebuild` and never overwritten afterwards. Sections:

| Section | Controls |
|---|---|
| `[project]` | Display name |
| `[branding]` | Author, description, URLs, logo, accent colours |
| `[outputs]` | Deliverable directories and file names, enabled flags |
| `[features]` | Analysis features, privacy, gitignore, wiki, memory, skills |
| `[viewer]` | Explorer defaults persisted as `config.json` in the maps |
| `[scan]` | Include/exclude patterns |
| `[maps]` | Source-viewer budgets |
| `[messages]` | Overrides for injected README/agent/folder texts |

```bash
readmenator . config          # ensure the file, print the effective viewer JSON
```

Values are allow-listed: unknown keys are ignored, symlinked files are
refused, and a malformed TOML falls back to defaults with a warning.

## Common flags

| Flag | Effect |
|---|---|
| `--privacy` | Strip snippets and docstrings from every output |
| `--context-budget N` | Compact knowledge base for a token budget |
| `--no-video` | Skip the overview video |
| `--no-agent-injection` | Do not touch AI agent config files |
| `--no-agent-output` | Skip the agent docs directory |
| `--audit` | Include the security audit |

## Pages settings

`PAGES_*` fields describe the GitHub Pages deployment: workflow directory and
filename, branch, published path, timeout, custom domain, and artifact
retention. `DOCS_CHECK_*` fields describe the documentation linter and the
machine manifest. Nothing is hardcoded in the publisher.
