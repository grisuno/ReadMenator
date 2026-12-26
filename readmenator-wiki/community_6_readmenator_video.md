# readmenator: _video

*Community 6 | 15 files | cohesion 0.29*

## Definition

This community groups 15 file(s) rooted at `tests` with dominant language py (cohesion 0.29). Central symbols: `AudioCue`, `Backdrop`, `CinematicVideoRenderer`, `GitHistoryReader`, `HistoryRelease`, `ImportResolver`, `ParsedBlob`, `PolyglotScanner`. Core file: `readmenator/_video.py` (117 symbols). Documented purpose: Git history replay: read release snapshots from a repository.  The video needs the growth story of a project, not only its final shape. This module walks the gi.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/_githistory.py` | py | utility | 28 | yes |
| `readmenator/_progress.py` | py | utility | 20 | yes |
| `readmenator/_resolver.py` | py | utility | 18 | yes |
| `readmenator/_scanner.py` | py | utility | 17 | yes |
| `readmenator/_soundtrack.py` | py | utility | 27 | yes |
| `readmenator/_taint.py` | py | utility | 6 | yes |
| `readmenator/_video.py` | py | utility | 117 | yes |
| `tests/test_githistory.py` | py | testing | 22 | yes |
| `tests/test_progress.py` | py | testing | 21 | no |
| `tests/test_resolver.py` | py | testing | 22 | yes |
| `tests/test_scanner.py` | py | testing | 21 | no |
| `tests/test_soundtrack.py` | py | testing | 51 | yes |
| `tests/test_taint.py` | py | testing | 10 | no |
| `tests/test_taint_bdd.py` | py | testing | 26 | yes |
| `tests/test_video.py` | py | testing | 31 | yes |

## Key Symbols

- `HistoryRelease` (class, `readmenator/_githistory.py:41`) `class HistoryRelease` - One point of the repository timeline.
- `ParsedBlob` (class, `readmenator/_githistory.py:65`) `class ParsedBlob(NamedTuple)` - What the timeline needs from one parsed file version.
- `GitHistoryReader` (class, `readmenator/_githistory.py:77`) `class GitHistoryReader` - Read release snapshots from a git repository (read-only).
- `__init__` (method, `readmenator/_githistory.py:86`) `def __init__(self, config, runner)` - Initialise the reader with configuration and optional runner.
- `available` (method, `readmenator/_githistory.py:93`) `def available(self, project_root)` - Return ``True`` when the target looks like a readable git checkout.
- `timeline` (method, `readmenator/_githistory.py:112`) `def timeline(self, project_root)` - Build the ordered release timeline of a repository.
- `_cache_path` (method, `readmenator/_githistory.py:154`) `def _cache_path(self, root)` - Return the parsed-version cache file, or None when disabled or unsafe.
- `_cache_key` (method, `readmenator/_githistory.py:162`) `def _cache_key(self)` - Digest the settings and parser sources that shape a parsed version.
- `_load_parsed` (method, `readmenator/_githistory.py:173`) `def _load_parsed(self, root)` - Load file versions parsed by earlier runs.
- `_save_parsed` (method, `readmenator/_githistory.py:203`) `def _save_parsed(self, root)` - Persist the file versions this timeline used (never fatal).
- `_entries` (method, `readmenator/_githistory.py:224`) `def _entries(self, root)` - Collect ``(label, ref, commit, date)`` points of the timeline.
- `_genesis` (method, `readmenator/_githistory.py:247`) `def _genesis(self, root)` - Return the root commits of the current history with their dates.
- `_tags` (method, `readmenator/_githistory.py:256`) `def _tags(self, root)` - Return ``(ref, commit, date)`` for every tag, oldest first.
- `_head` (method, `readmenator/_githistory.py:276`) `def _head(self, root)` - Return the HEAD commit sha and its date.
- `_commit_date` (method, `readmenator/_githistory.py:283`) `def _commit_date(self, root, commit)` - Return the ISO date of a commit.
- `_snapshot` (method, `readmenator/_githistory.py:287`) `def _snapshot(self, root, label, ref, commit, date)` - Materialise and parse the source tree of one commit.
- `_parse_new` (method, `readmenator/_githistory.py:312`) `def _parse_new(self, root, sources)` - Read and parse the file versions no earlier release contained.
- `_resolve_links` (method, `readmenator/_githistory.py:337`) `def _resolve_links(self, file_ids, edges, root)` - Resolve raw import strings into project-internal file pairs.
- `_source_files` (method, `readmenator/_githistory.py:351`) `def _source_files(self, tree)` - Filter a tree listing down to parseable, non-generated sources.
- `_is_source` (method, `readmenator/_githistory.py:365`) `def _is_source(self, path, scanner)` - Return ``True`` when a tracked path is a source file worth parsing.
- `_tree` (method, `readmenator/_githistory.py:378`) `def _tree(self, root, commit)` - Return ``(blob_sha, path)`` for every file tracked at a commit.
- `_blobs` (method, `readmenator/_githistory.py:383`) `def _blobs(self, root, shas)` - Read blob contents for the given object ids.
- `_git` (method, `readmenator/_githistory.py:400`) `def _git(self, root, args)` - Run a git command and return its stdout as text.
- `_git_bytes` (method, `readmenator/_githistory.py:405`) `def _git_bytes(self, root, args)` - Run a git command and return its raw stdout.
- `_run` (method, `readmenator/_githistory.py:412`) `def _run(self, root, args, stdin_file, stdout_file)` - Run a git command with a timeout, returning ``None`` on failure.
- `_version_label` (method, `readmenator/_githistory.py:437`) `def _version_label(ref)` - Normalise a tag name into a version label.
- `_parse_tree` (method, `readmenator/_githistory.py:449`) `def _parse_tree(raw)` - Parse ``git ls-tree -r -z`` output into ``(sha, path)`` pairs.
- `_parse_blobs` (method, `readmenator/_githistory.py:463`) `def _parse_blobs(payload)` - Parse ``git cat-file --batch`` output into ``{sha: content}``.
- `format_duration` (function, `readmenator/_progress.py:15`) `def format_duration(seconds)` - Format a duration in seconds as ``MM:SS`` or ``H:MM:SS``.
- `ProgressHandler` (class, `readmenator/_progress.py:32`) `class ProgressHandler(StreamHandler)` - Render progress records in place on a TTY and as plain lines otherwise.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 20
- Cross-boundary resolved imports (EXTRACTED): 42

## Connections

- [EXTRACTED] depends_on community 3 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_agent_output.py imports readmenator/_resolver.py.
- [EXTRACTED] depends_on community 2 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_app.py imports readmenator/_progress.py.
- [EXTRACTED] depends_on community 4 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_forcegraph.py imports readmenator/_resolver.py.
- [EXTRACTED] depends_on community 6 <-> 0 (strength 0.9): Extracted import edge crosses communities: readmenator/_githistory.py imports readmenator/_config.py.
- [EXTRACTED] depends_on community 6 <-> 1 (strength 0.9): Extracted import edge crosses communities: readmenator/_githistory.py imports readmenator/_models.py.

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 3 file(s) lack file-level docs (e.g. `tests/test_progress.py`)? What purpose do they serve?
- What would break if the most connected file in readmenator: _video changed?
- Should readmenator: _video be split, given cohesion 0.29?

## Sources

- `readmenator/_githistory.py`
- `readmenator/_progress.py`
- `readmenator/_resolver.py`
- `readmenator/_scanner.py`
- `readmenator/_soundtrack.py`
- `readmenator/_taint.py`
- `readmenator/_video.py`
- `tests/test_githistory.py`
- `tests/test_progress.py`
- `tests/test_resolver.py`
- `tests/test_scanner.py`
- `tests/test_soundtrack.py`
- `tests/test_taint.py`
- `tests/test_taint_bdd.py`
- `tests/test_video.py`
