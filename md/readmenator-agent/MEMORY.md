# Project Memory

> Cross-session context for agents. Sections 1-6 are regenerated from the source tree with zero LLM tokens: declared rules are quoted verbatim with `file:line`, measured baselines come from the scan. Section 7 is written by agents and humans and is preserved across rebuilds.

Generated from 181 files at commit `501ddf59e7d6`. Read this first, then `readmenator-wiki/index.md`, then `readmenator . ask "<question>"` for anything specific.

## 1. Purpose and domain

- What it is: A token-free, offline, production-grade polyglot codebase knowledge graph & architectural analyzer. (`README.md:7`)
- Domain vocabulary (term, files): `readmenator` (124), `file` (108), `graph` (80), `files` (80), `project` (73), `config` (69), `node` (68), `one` (67), `without` (66), `set` (65), `path` (64), `edges` (63), `symbols` (62), `build` (60), `text` (59)
- Subsystem `readmenator: _app`: 49 files, core `readmenator/_app.py`: Application orchestrator: scan, resolve, analyze, and write every output.
- Subsystem `readmenator/parsers`: 38 files, core `readmenator/_models.py`: Data model types for the readmenator knowledge graph.
- Subsystem `readmenator: _pipeline`: 25 files, core `readmenator/_pipeline.py`: AnalyzerFactory (lazy component construction) and DeepAnalysisRunner.
- Subsystem `readmenator: _diagrams`: 24 files, core `readmenator/_diagrams.py`: Self-contained interactive system maps for the knowledge graph.
- Subsystem `readmenator: _graphrag`: 17 files, core `readmenator/_graphrag.py`: Zero-token GraphRAG index and retrieval for AI agents.
- Subsystem `readmenator: _flowcharts`: 17 files, core `readmenator/_flowcharts.py`: Architecture and execution-flow Mermaid diagrams from static structure.
- Subsystem `readmenator: _video`: 7 files, core `readmenator/_video.py`: Cinematic codebase overview video, general purpose.
- Business rules that the code cannot show live in section 7: record them there.

## 2. Workflow

Detected commands:
- `python -m pytest -q` (pyproject.toml)
- `readmenator --help` (pyproject.toml [project.scripts])
- `readmenator-mcp --help` (pyproject.toml [project.scripts])
- `CI workflow main.yml` (.github/workflows/main.yml)
- `CI workflow publish.yml` (.github/workflows/publish.yml)
- `CI workflow validate-rules.yml` (.github/workflows/validate-rules.yml)

Session protocol:
1. Start: read this file, then `readmenator . fresh` (exit 1 means run `readmenator . --rebuild`).
2. Orient: `readmenator-wiki/index.md`; for a question use `readmenator . ask "<question>"` (local = entities + sources, `--global` = community reports).
3. Before editing a file: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md`.
4. After the change: run the tests above, then `readmenator . --rebuild` so the maps, wiki, and this file stay true.
5. End: record decisions, business rules, and gotchas with `readmenator . remember "<note>" --kind decision`.

## 3. Rules and constraints

Declared:
- Config is the single source of truth for all constants (`CLAUDE.md:938`)
- Symbol creation logic is not duplicated across parsers (`CLAUDE.md:939`)
- Docstring extraction lives once in LanguageParser base class (`CLAUDE.md:940`)
- File-level doc extraction lives once in PolyglotScanner (`CLAUDE.md:941`)
- All analysis thresholds in Config, never hardcoded (`CLAUDE.md:942`)
- Single Responsibility: each module has one job (`CLAUDE.md:945`)
- Open/Closed: add parsers/analyzers without modifying existing code (`CLAUDE.md:946`)
- Liskov Substitution: all parsers inherit from LanguageParser (`CLAUDE.md:947`)
- Interface Segregation: each contract exposes minimal surface (`CLAUDE.md:948`)
- Dependency Inversion: app depends on abstractions (Config, Scanner) (`CLAUDE.md:949`)
- No absolute paths in source code (`CLAUDE.md:952`)
- No network calls from the core scanner (`CLAUDE.md:953`)
- Symlinks rejected (`CLAUDE.md:954`)
- File size limits enforced (`CLAUDE.md:955`)
- Directory depth limits enforced (`CLAUDE.md:956`)
- All parsing exceptions caught (`CLAUDE.md:957`)
- No external API calls in any analysis or export module (`CLAUDE.md:958`)
- Pattern-based security analyzer with 18 language rule sets (`CLAUDE.md:959`)
- Privacy mode strips source snippets from output (`CLAUDE.md:960`)
- Fix any security issues found (symlinks, path traversal, size limits) (`CLAUDE.md:989`)
- Remove hardcoded values and move to Config if they are tuneable (`CLAUDE.md:990`)
- Update tests to cover new behaviors (`CLAUDE.md:991`)
- Keep the "Classs" pluralization fix intact (`CLAUDE.md:992`)
- Do not add absolute paths (`CLAUDE.md:993`)
- Do not add external dependencies to the core scanner (`CLAUDE.md:994`)
- Maintain backward compatibility of the CLI interface (`CLAUDE.md:995`)
- Update this CLAUDE.md and README.md for any contract changes (`CLAUDE.md:996`)
- Fix inline imports (move to top of file) (`CLAUDE.md:997`)
- Add type annotations to all function signatures (`CLAUDE.md:998`)
- Maintain strict separation of concerns. (`.cursorrules:5`)
- UI/presentation components must not contain business logic or database queries. (`.cursorrules:6`)
- Business logic must not depend on presentation or infrastructure details. (`.cursorrules:7`)
- Data access must be isolated behind repository interfaces. (`.cursorrules:8`)
- Keep files under 300 lines. Split larger files into cohesive modules. (`.cursorrules:9`)
- Never add absolute paths to source code. (`.cursorrules:10`)
- Never hardcode configuration values. Use the Config class. (`.cursorrules:11`)
- All new modules must have corresponding test files. (`.cursorrules:12`)
- Use type annotations on all function signatures. (`.cursorrules:13`)
- Follow the existing code style and naming conventions. (`.cursorrules:14`)

Measured baseline:
- Security findings at medium or above: 0 (see `readmenator-agent/SECURITY.md`); do not add new ones.
- Dependency cycles: 1; layer violations: 13 (see `readmenator-agent/GOTCHAS.md`).

## 4. Style norms

Declared:
- English only, no emojis, docstrings on every function, no code comments. (`AGENTS.md:39`)
- Standard library only; no new runtime dependencies. (`AGENTS.md:40`)
- Every tuneable goes in `Config`; every output path comes from Config. (`AGENTS.md:41`)
- One module per contract and one `tests/test_<contract>.py` per module. (`AGENTS.md:42`)
- Escape untrusted text at the boundary; refuse symlinks; bound every loop. (`AGENTS.md:43`)
- Never commit generated artifacts unless the task explicitly asks. (`AGENTS.md:44`)
- Update `CLAUDE.md` and `CHANGELOG.md` when a contract changes. (`AGENTS.md:45`)
- All progress/report messages use `logging.getLogger(__name__)` (never `print()`) (`CLAUDE.md:963`)
- User-facing output (query results, summaries) uses `print()` to stdout (`CLAUDE.md:964`)
- Logging format configured in `__main__.py` via `logging.basicConfig` (`CLAUDE.md:965`)
- Each module gets its own logger via `logger = logging.getLogger(__name__)` (`CLAUDE.md:966`)

Measured baseline:
- py: 179 files, 3630 symbols; docstrings on 59% of symbols; functions snake_case (96%); types PascalCase (100%); median file 205 lines, max 4258.
- js: 1 files, 35 symbols; docstrings on 100% of symbols; functions snake_case (80%); types PascalCase (40%); median file 5 lines, max 5.
- sh: 1 files, 1 symbols; docstrings on 100% of symbols; functions snake_case (100%); median file 42 lines, max 42.
- Tests: 65 files under tests; follow the existing naming (e.g. `test_agent_friendliness.py`).

## 5. Minimum deliverables

Declared:
- Tests named as `test_<contract>_<behavior>` (BDD style) (`CLAUDE.md:969`)
- Each module has its own test class (`CLAUDE.md:970`)
- Security behaviors tested explicitly (`CLAUDE.md:971`)
- Edge cases tested (empty files, syntax errors, symlinks) (`CLAUDE.md:972`)
- Integration tests validate end-to-end pipeline (`CLAUDE.md:973`)
- "Classs" regression test prevents re-introduction (`CLAUDE.md:974`)
- All new modules have complete contract test suites (`CLAUDE.md:975`)
- Mutation check after SDD+TDD+BDD: introduce one-line mutants (validation bypass, escaping bypass, ordering change); a killed mutant fails at least one test, a surviving mutant requires a stronger test before refactor (`CLAUDE.md:976`)
- Property-based parser tests skip cleanly when hypothesis is not installed (inert strategy placeholders, identity decorators) (`CLAUDE.md:977`)
- English only, no emojis, no prose comments, docstrings on every public and private function (`CLAUDE.md:980`)
- DRY and SOLID, one self-contained file per contract, production code with no placeholders or simplifications (`CLAUDE.md:981`)
- No hardcoded tuneables or magic numbers: every setting lives in Config (`CLAUDE.md:982`)
- No absolute paths, no network calls from analysis or export modules, all untrusted text escaped at the boundary (`CLAUDE.md:983`)
- Boy scout: any technical debt or security flaw found during the change is fixed without losing functionality (`CLAUDE.md:984`)

Measured baseline:
- Tests pass: `python -m pytest -q`.
- Docstring coverage stays at or above 59%.
- No new security findings at medium or above (current: 0).
- No new dependency cycles (current: 1).
- Files stay under 300 lines where possible (`readmenator . lint`).
- Docs refreshed: `readmenator . --rebuild`, and decisions recorded in section 7.

## 6. Risks to respect

- God nodes (changes ripple widely): `readmenator/_config.py`, `readmenator/_models.py`, `readmenator/_app.py`, `readmenator/_pipeline.py`, `readmenator/parsers/__init__.py`
- Hotspots (complex and central): `readmenator/_vendor/force-graph.min.js`, `readmenator/_video.py`, `readmenator/_app.py`, `readmenator/_diagrams.py`, `tests/test_parsers.py`
- Cycle: `readmenator/__init__.py` -> `readmenator/_app.py` -> `readmenator/_bundlegraph.py` -> `readmenator/_forcegraph.py` -> `readmenator/_graphlayout.py` -> `readmenator/__init__.py`
- Full blast radius: `readmenator-agent/GOTCHAS.md`; findings: `readmenator-agent/SECURITY.md`.

## 7. Session log (preserved across rebuilds)

Append with `readmenator . remember "<note>" --kind <kind> --sem "synonym, synonym"` (kinds: business, decision, rule, workflow, style, deliverable, gotcha, todo, note) or the MCP tool `readmenator.remember`. Record business rules, decisions and their reasons, workflow changes, and anything the next session must not rediscover. `--sem` seeds 3-5 synonyms at write time so `readmenator . recall` finds the note without embeddings.

<!-- readmenator:memory:notes:begin -->
- 2026-10-21 [decision] Added _receipts/_uncertainty/_hypotheses contracts: deploynator release receipts ingest (observed/candidate/predicted evidence hierarchy), uncertainty scorer (heuristic + optional sklearn RF, predictions carry model version and provenance), hypothesis validator (LLM proposals never enter graph unverified). CLI: readmenator . receipts [dir].
- 2026-10-21 [workflow] Deployment flow: deploynator release --receipt (or --trace with dry-run) writes receipt JSON at release-receipts/; readmenator . receipts consumes them writing RELEASES.md + release-edges.json (confirmed/unobserved/predicted edges). _receipts.py maps receipt commands to callership via stage labels (release:<platform> -> Platform.create_release).
- 2026-10-21 [decision] Packaged skills updated: new readmenator-receipts skill (receipt ingest + evidence reconciliation workflow); orient cheat sheet links release evidence layer; deploynator SKILL.md now documents --receipt/--trace and the receipt consumption chain.
- 2026-10-28 [decision] Video act XII (The Organism) tells the git history: readmenator/_githistory.py reads every release tag (plus first commit and HEAD) with read-only git plumbing, materialises each tracked tree with the same scanner, and the union graph grows release by release (ghosts for unborn files, heartbeat pulse per landing release, final fold onto the community globe).
<!-- readmenator:memory:notes:end -->
