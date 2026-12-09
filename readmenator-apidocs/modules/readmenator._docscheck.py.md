# `readmenator._docscheck`

> Source: [readmenator/_docscheck.py:1](../../readmenator/_docscheck.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Documentation quality checks for humans and agents.

The project ships a large, generated documentation surface (agent docs,
wiki, GraphRAG reports, API reference, static site) plus hand-written
handbook pages. This module keeps that surface honest with deterministic,
offline checks:

- relative markdown links resolve;
- ``#anchor`` targets exist in the destination document;
- generated docs are not stale against the recorded git commit;
- placeholder leftovers never reach published markdown;
- oversized documents are reported;
- ``llms.txt`` links point at real files and every published doc is listed;
- a machine-readable ``DOCS.json`` manifest describes the corpus.

Every finding carries a stable code (DOCX00x), severity, path, and line so
CI and agents can gate on it.

## Contents

- **Classes:** [`DocsIssue`](#docsissue), [`DocsManifest`](#docsmanifest), [`DocsQualityChecker`](#docsqualitychecker)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class DocsIssue
    DocsIssue : str code
    DocsIssue : str severity
    DocsIssue : str path
    DocsIssue : int line
    DocsIssue : str message
    DocsIssue : line_text()
    class DocsManifest
    DocsManifest : List[Dict[str, object]] files
    DocsManifest : str generated_by
    DocsManifest : str git_commit
    DocsManifest : to_dict()
    class DocsQualityChecker
    DocsQualityChecker : __init__()
    DocsQualityChecker : roots()
    DocsQualityChecker : check()
    DocsQualityChecker : build_manifest()
    DocsQualityChecker : write_manifest()
    DocsQualityChecker : search()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__docscheck_py__DocsQualityChecker_check(["DocsQualityChecker.check"])
    n_readmenator__docscheck_py__DocsQualityChecker_roots(["DocsQualityChecker.roots"])
    n_readmenator__docscheck_py__DocsQualityChecker_build_manifest(["DocsQualityChecker.build_manifest"])
    n_readmenator__docscheck_py__DocsManifest(["DocsManifest"])
    n_readmenator__docscheck_py__DocsQualityChecker_write_manifest(["DocsQualityChecker.write_manifest"])
    n_readmenator__docscheck_py__DocsQualityChecker_search(["DocsQualityChecker.search"])
    n_readmenator__folder_readme_py__is_generated_folder_readme["_folder_readme.is_generated_folder_readme"]
    n_readmenator__gitmeta_py__read_git_head["_gitmeta.read_git_head"]
    n_readmenator__docscheck_py__DocsQualityChecker_check --> n_readmenator__docscheck_py__DocsQualityChecker_roots
    n_readmenator__docscheck_py__DocsQualityChecker_build_manifest --> n_readmenator__docscheck_py__DocsManifest
    n_readmenator__docscheck_py__DocsQualityChecker_build_manifest --> n_readmenator__docscheck_py__DocsQualityChecker_roots
    n_readmenator__docscheck_py__DocsQualityChecker_write_manifest --> n_readmenator__docscheck_py__DocsQualityChecker_build_manifest
    n_readmenator__docscheck_py__DocsQualityChecker_search --> n_readmenator__docscheck_py__DocsQualityChecker_roots
    n_readmenator__docscheck_py__DocsQualityChecker_roots -.-> n_readmenator__folder_readme_py__is_generated_folder_readme
    n_readmenator__docscheck_py__DocsQualityChecker_build_manifest -.-> n_readmenator__gitmeta_py__read_git_head
```

## Classes

<a id="docsissue"></a>

### `DocsIssue`

`class` `dataclass` | [readmenator/_docscheck.py:44](../../readmenator/_docscheck.py#L44)

Decorators: `@dataclass`

```python
class DocsIssue
```

One documentation finding.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`code`](#docsissue-code) | `str` |  | Stable rule code (DOCX001...). |
| [`severity`](#docsissue-severity) | `str` |  | error, warning, or info. |
| [`path`](#docsissue-path) | `str` |  | Project-relative file path ("" for corpus-level findings). |
| [`line`](#docsissue-line) | `int` |  | 1-based line number (0 when not tied to a line). |
| [`message`](#docsissue-message) | `str` |  | Human-readable explanation. |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`line_text`](#docsissue-line_text) | method | Render one grep-friendly line. |

<a id="docsissue-line_text"></a>

#### `DocsIssue.line_text`

`method` | [readmenator/_docscheck.py:61](../../readmenator/_docscheck.py#L61)

```python
def line_text(self) -> str
```

Render one grep-friendly line.

**Returns:** `str` - ``SEVERITY CODE path:line message`` with empty fields omitted.

---

<a id="docsmanifest"></a>

### `DocsManifest`

`class` `dataclass` | [readmenator/_docscheck.py:72](../../readmenator/_docscheck.py#L72)

Decorators: `@dataclass`

```python
class DocsManifest
```

Machine-readable documentation inventory.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`files`](#docsmanifest-files) | `List[Dict[str, object]]` | `field(default_factory=list)` | Per-file records (path, title, lines, chars, approx_tokens, sha256). |
| [`generated_by`](#docsmanifest-generated_by) | `str` | `'readmenator docs-check'` | Producer name and version marker. |
| [`git_commit`](#docsmanifest-git_commit) | `str` | `''` | Commit the corpus was checked at ("" when unknown). |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_dict`](#docsmanifest-to_dict) | method | Serialize deterministically (sorted keys, no timestamps). |

<a id="docsmanifest-to_dict"></a>

#### `DocsManifest.to_dict`

`method` | [readmenator/_docscheck.py:85](../../readmenator/_docscheck.py#L85)

```python
def to_dict(self) -> Dict[str, object]
```

Serialize deterministically (sorted keys, no timestamps).

**Returns:** `Dict[str, object]` - JSON-ready mapping.

---

<a id="docsqualitychecker"></a>

### `DocsQualityChecker`

`class` | [readmenator/_docscheck.py:99](../../readmenator/_docscheck.py#L99)

```python
class DocsQualityChecker
```

Offline documentation linter and manifest writer.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#docsqualitychecker-__init__) | constructor | Store configuration. |
| [`roots`](#docsqualitychecker-roots) | method | Collect markdown documents to check. |
| [`check`](#docsqualitychecker-check) | method | Run every documentation check. |
| [`build_manifest`](#docsqualitychecker-build_manifest) | method | Build the machine-readable corpus manifest. |
| [`write_manifest`](#docsqualitychecker-write_manifest) | method | Write ``DOCS.json`` into the agent output directory. |
| [`search`](#docsqualitychecker-search) | method | Grep-like search across the documentation corpus. |

<a id="docsqualitychecker-__init__"></a>

#### `DocsQualityChecker.__init__`

`constructor` | [readmenator/_docscheck.py:102](../../readmenator/_docscheck.py#L102)

```python
def __init__(self, config: Config) -> None
```

Store configuration.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `Config` |  | DOCS_CHECK_* settings and output directories. |

*Called by:* [`AnalyzerFactory.docscheck`](readmenator._pipeline.py.md#analyzerfactory-docscheck)

<a id="docsqualitychecker-roots"></a>

#### `DocsQualityChecker.roots`

`method` | [readmenator/_docscheck.py:110](../../readmenator/_docscheck.py#L110)

```python
def roots(self, project_root: str, include_generated: bool = True, include_site: bool = False) -> List[Path]
```

Collect markdown documents to check.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |
| `include_generated` | `bool` | `True` | Include the generated output directories. |
| `include_site` | `bool` | `False` | Also lint the static site's markdown mirror, which duplicates sources and rewrites their relative links. |

**Returns:** `List[Path]` - Sorted, de-duplicated list of regular markdown files.

*Calls:* [`is_generated_folder_readme`](readmenator._folder_readme.py.md#is_generated_folder_readme)

*Called by:* [`DocsQualityChecker.build_manifest`](#docsqualitychecker-build_manifest), [`DocsQualityChecker.check`](#docsqualitychecker-check), [`DocsQualityChecker.search`](#docsqualitychecker-search)

<a id="docsqualitychecker-check"></a>

#### `DocsQualityChecker.check`

`method` | [readmenator/_docscheck.py:159](../../readmenator/_docscheck.py#L159)

```python
def check(self, project_root: str, include_generated: bool = True, include_site: bool = False) -> List[DocsIssue]
```

Run every documentation check.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |
| `include_generated` | `bool` | `True` | Include generated output directories. |
| `include_site` | `bool` | `False` | Also lint the static site's markdown mirror. |

**Returns:** `List[DocsIssue]` - Findings sorted by severity, path, line, and code.

*Calls:* [`DocsQualityChecker.roots`](#docsqualitychecker-roots)

<a id="docsqualitychecker-build_manifest"></a>

#### `DocsQualityChecker.build_manifest`

`method` | [readmenator/_docscheck.py:317](../../readmenator/_docscheck.py#L317)

```python
def build_manifest(self, project_root: str) -> DocsManifest
```

Build the machine-readable corpus manifest.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `DocsManifest` - DocsManifest with deterministic per-file records.

*Calls:* [`DocsManifest`](#docsmanifest), [`DocsQualityChecker.roots`](#docsqualitychecker-roots), [`read_git_head`](readmenator._gitmeta.py.md#read_git_head)

*Called by:* [`DocsQualityChecker.write_manifest`](#docsqualitychecker-write_manifest)

<a id="docsqualitychecker-write_manifest"></a>

#### `DocsQualityChecker.write_manifest`

`method` | [readmenator/_docscheck.py:351](../../readmenator/_docscheck.py#L351)

```python
def write_manifest(self, project_root: str) -> Path
```

Write ``DOCS.json`` into the agent output directory.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `Path` - Path of the written manifest.

*Calls:* [`DocsQualityChecker.build_manifest`](#docsqualitychecker-build_manifest)

<a id="docsqualitychecker-search"></a>

#### `DocsQualityChecker.search`

`method` | [readmenator/_docscheck.py:376](../../readmenator/_docscheck.py#L376)

```python
def search(self, project_root: str, query: str, limit: int = 20) -> List[Tuple[str, int, str]]
```

Grep-like search across the documentation corpus.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |
| `query` | `str` |  | Case-insensitive substring. |
| `limit` | `int` | `20` | Maximum matching lines returned. |

**Returns:** `List[Tuple[str, int, str]]` - ``(path, line, text)`` tuples sorted by path then line.

*Calls:* [`DocsQualityChecker.roots`](#docsqualitychecker-roots)

---
