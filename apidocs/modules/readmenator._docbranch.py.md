# `readmenator._docbranch`

> Source: [readmenator/_docbranch.py:1](../../readmenator/_docbranch.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Documentation branch publisher: generated docs live in their own git branch.

Committed HTML, JSON, and video bloat a repository and change the language
GitHub reports for it. This module keeps the code branches free of them:

1. `[`commit`](#docsbranchresult-commit)` writes the static site plus the API reference, component, and
   GraphRAG folders to `[`DOC_BRANCH_NAME`](readmenator._config.py.md#config-doc_branch_name)` through git plumbing: a private
   index, no checkout, no change to the work tree or to the user's index.
   Every snapshot is a parentless commit, so old renders are garbage
   collected instead of piling up in the history.
2. `[`push`](#docsbranchpublisher-push)` sends that branch to origin with a lease, never overwriting a
   branch ReadMenator did not create.
3. `[`enable_pages`](#docsbranchpublisher-enable_pages)` makes GitHub Pages serve the branch directly.
4. `[`ensure_gitattributes`](#docsbranchpublisher-ensure_gitattributes)` marks whatever generated output stays in the
   code branch as ``linguist-generated``.

Git runs with argument lists only (no shell), bounded timeouts, and an
injectable runner for tests. Moving already tracked outputs out of the code
branch is the job of ``_docmigrate``.

## Contents

- **Classes:** [`DocsBranchResult`](#docsbranchresult), [`DocsBranchPublisher`](#docsbranchpublisher)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class DocsBranchResult
    DocsBranchResult : str branch
    DocsBranchResult : List[str] files
    DocsBranchResult : bool committed
    DocsBranchResult : bool pushed
    DocsBranchResult : str remote
    DocsBranchResult : str pages_url
    DocsBranchResult : str output_dir
    DocsBranchResult : str commit
    DocsBranchResult : str message
    class DocsBranchPublisher
    DocsBranchPublisher : __init__()
    DocsBranchPublisher : generated_paths()
    DocsBranchPublisher : ensure_gitattributes()
    DocsBranchPublisher : origin()
    DocsBranchPublisher : pages_url()
    DocsBranchPublisher : published_url()
    DocsBranchPublisher : active()
    DocsBranchPublisher : infer_pages_url()
    DocsBranchPublisher : site_dir()
    DocsBranchPublisher : commit()
    DocsBranchPublisher : push()
    DocsBranchPublisher : publish()
    DocsBranchPublisher : refresh()
    DocsBranchPublisher : enable_pages()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__docbranch_py__DocsBranchPublisher_pages_url(["DocsBranchPublisher.pages_url"])
    n_readmenator__docbranch_py__DocsBranchPublisher_infer_pages_url(["DocsBranchPublisher.infer_pages_url"])
    n_readmenator__docbranch_py__DocsBranchPublisher_origin(["DocsBranchPublisher.origin"])
    n_readmenator__docbranch_py__DocsBranchPublisher_published_url(["DocsBranchPublisher.published_url"])
    n_readmenator__docbranch_py__DocsBranchPublisher_active(["DocsBranchPublisher.active"])
    n_readmenator__docbranch_py__DocsBranchPublisher_commit(["DocsBranchPublisher.commit"])
    n_readmenator__docbranch_py__DocsBranchPublisher_site_dir(["DocsBranchPublisher.site_dir"])
    n_readmenator__docbranch_py__DocsBranchResult(["DocsBranchResult"])
    n_readmenator__docbranch_py__DocsBranchPublisher_publish(["DocsBranchPublisher.publish"])
    n_readmenator__docbranch_py__DocsBranchPublisher_push(["DocsBranchPublisher.push"])
    n_readmenator__docbranch_py__DocsBranchPublisher_refresh(["DocsBranchPublisher.refresh"])
    n_readmenator__docbranch_py__DocsBranchPublisher_enable_pages(["DocsBranchPublisher.enable_pages"])
    n_readmenator__docbranch_py__DocsBranchPublisher_ensure_gitattributes(["DocsBranchPublisher.ensure_gitattributes"])
    n_readmenator__markedblock_py__ensure_marked_block["_markedblock.ensure_marked_block"]
    n_readmenator__gitmeta_py__read_git_head["_gitmeta.read_git_head"]
    n_readmenator__docbranch_py__DocsBranchPublisher_pages_url --> n_readmenator__docbranch_py__DocsBranchPublisher_infer_pages_url
    n_readmenator__docbranch_py__DocsBranchPublisher_pages_url --> n_readmenator__docbranch_py__DocsBranchPublisher_origin
    n_readmenator__docbranch_py__DocsBranchPublisher_published_url --> n_readmenator__docbranch_py__DocsBranchPublisher_active
    n_readmenator__docbranch_py__DocsBranchPublisher_published_url --> n_readmenator__docbranch_py__DocsBranchPublisher_pages_url
    n_readmenator__docbranch_py__DocsBranchPublisher_commit --> n_readmenator__docbranch_py__DocsBranchPublisher_pages_url
    n_readmenator__docbranch_py__DocsBranchPublisher_commit --> n_readmenator__docbranch_py__DocsBranchPublisher_site_dir
    n_readmenator__docbranch_py__DocsBranchPublisher_commit --> n_readmenator__docbranch_py__DocsBranchResult
    n_readmenator__docbranch_py__DocsBranchPublisher_publish --> n_readmenator__docbranch_py__DocsBranchPublisher_commit
    n_readmenator__docbranch_py__DocsBranchPublisher_publish --> n_readmenator__docbranch_py__DocsBranchPublisher_push
    n_readmenator__docbranch_py__DocsBranchPublisher_refresh --> n_readmenator__docbranch_py__DocsBranchPublisher_publish
    n_readmenator__docbranch_py__DocsBranchPublisher_enable_pages --> n_readmenator__docbranch_py__DocsBranchPublisher_origin
    n_readmenator__docbranch_py__DocsBranchPublisher_enable_pages --> n_readmenator__docbranch_py__DocsBranchPublisher_pages_url
    n_readmenator__docbranch_py__DocsBranchPublisher_ensure_gitattributes -.-> n_readmenator__markedblock_py__ensure_marked_block
    n_readmenator__docbranch_py__DocsBranchPublisher_active -.-> n_readmenator__gitmeta_py__read_git_head
    n_readmenator__docbranch_py__DocsBranchPublisher_commit -.-> n_readmenator__gitmeta_py__read_git_head
```

## Classes

<a id="docsbranchresult"></a>

### `DocsBranchResult`

`class` `dataclass` | [readmenator/_docbranch.py:55](../../readmenator/_docbranch.py#L55)

Decorators: `@dataclass`

```python
class DocsBranchResult
```

Outcome of a documentation branch operation.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`branch`](#docsbranchresult-branch) | `str` | `''` | Branch name the site was committed to. |
| [`files`](#docsbranchresult-files) | `List[str]` | `field(default_factory=list)` | Files in the snapshot (relative to the branch root). |
| [`committed`](#docsbranchresult-committed) | `bool` | `False` | Whether the local branch holds the current snapshot. |
| [`pushed`](#docsbranchresult-pushed) | `bool` | `False` | Whether the branch was pushed to the remote. |
| [`remote`](#docsbranchresult-remote) | `str` | `''` | Remote name used ("" when nothing was pushed). |
| [`pages_url`](#docsbranchresult-pages_url) | `str` | `''` | Inferred or configured Pages URL ("" when unknown). |
| [`output_dir`](#docsbranchresult-output_dir) | `str` | `''` | Directory holding the staged site (dry runs only). |
| [`commit`](#docsbranchresult-commit) | `str` | `''` | Source commit the snapshot was generated from. |
| [`message`](#docsbranchresult-message) | `str` | `''` | Human-readable status line. |

---

<a id="docsbranchpublisher"></a>

### `DocsBranchPublisher`

`class` | [readmenator/_docbranch.py:81](../../readmenator/_docbranch.py#L81)

```python
class DocsBranchPublisher
```

Writes the generated documentation to a dedicated git branch.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#docsbranchpublisher-__init__) | constructor | Store configuration and the subprocess runner (injectable for tests). |
| [`generated_paths`](#docsbranchpublisher-generated_paths) | method | Return project-relative output paths that count as generated. |
| [`ensure_gitattributes`](#docsbranchpublisher-ensure_gitattributes) | method | Add or refresh the linguist-generated block in .gitattributes. |
| [`origin`](#docsbranchpublisher-origin) | method | Return the origin URL when it has a recognised hosted form, else "". |
| [`pages_url`](#docsbranchpublisher-pages_url) | method | Configured Pages URL, else the one inferred from the origin remote. |
| [`published_url`](#docsbranchpublisher-published_url) | method | Return the Pages URL once the docs branch is known to be on the remote. |
| [`active`](#docsbranchpublisher-active) | method | Return whether rebuilds of this project feed the docs branch. |
| [`infer_pages_url`](#docsbranchpublisher-infer_pages_url) | staticmethod | Infer a GitHub/GitLab Pages URL from a remote URL. |
| [`site_dir`](#docsbranchpublisher-site_dir) | method | Return where the static site is built for this project. |
| [`commit`](#docsbranchpublisher-commit) | method | Snapshot the generated documentation into the local docs branch. |
| [`push`](#docsbranchpublisher-push) | method | Push the docs branch to origin with a lease. |
| [`publish`](#docsbranchpublisher-publish) | method | Commit the documentation to the docs branch and optionally push it. |
| [`refresh`](#docsbranchpublisher-refresh) | method | Update the branch during a rebuild, pushing only a known remote branch. |
| [`enable_pages`](#docsbranchpublisher-enable_pages) | method | Make GitHub Pages serve the docs branch directly, through ``gh``. |

<a id="docsbranchpublisher-__init__"></a>

#### `DocsBranchPublisher.__init__`

`constructor` | [readmenator/_docbranch.py:84](../../readmenator/_docbranch.py#L84)

```python
def __init__(self, config: Config, runner: Optional[Runner] = None) -> None
```

Store configuration and the subprocess runner (injectable for tests).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `Config` |  | DOC_*/GITATTRIBUTES_* settings and output directories. |
| `runner` | `Optional[Runner]` | `None` | Callable compatible with ``subprocess.run``. |

*Called by:* [`AnalyzerFactory.docbranch`](readmenator._pipeline.py.md#analyzerfactory-docbranch)

<a id="docsbranchpublisher-generated_paths"></a>

#### `DocsBranchPublisher.generated_paths`

`method` | [readmenator/_docbranch.py:110](../../readmenator/_docbranch.py#L110)

```python
def generated_paths(self) -> List[str]
```

Return project-relative output paths that count as generated.

**Returns:** `List[str]`

<a id="docsbranchpublisher-ensure_gitattributes"></a>

#### `DocsBranchPublisher.ensure_gitattributes`

`method` | [readmenator/_docbranch.py:114](../../readmenator/_docbranch.py#L114)

```python
def ensure_gitattributes(self, project_root: str) -> bool
```

Add or refresh the linguist-generated block in .gitattributes.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `bool` - True when the file was created or changed, False when intact.

*Calls:* [`ensure_marked_block`](readmenator._markedblock.py.md#ensure_marked_block)

<a id="docsbranchpublisher-origin"></a>

#### `DocsBranchPublisher.origin`

`method` | [readmenator/_docbranch.py:131](../../readmenator/_docbranch.py#L131)

```python
def origin(self, project_root: str) -> str
```

Return the origin URL when it has a recognised hosted form, else "".

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  |  |

**Returns:** `str`

*Called by:* [`DocsBranchPublisher.enable_pages`](#docsbranchpublisher-enable_pages), [`DocsBranchPublisher.pages_url`](#docsbranchpublisher-pages_url)

<a id="docsbranchpublisher-pages_url"></a>

#### `DocsBranchPublisher.pages_url`

`method` | [readmenator/_docbranch.py:140](../../readmenator/_docbranch.py#L140)

```python
def pages_url(self, project_root: str) -> str
```

Configured Pages URL, else the one inferred from the origin remote.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  |  |

**Returns:** `str`

*Calls:* [`DocsBranchPublisher.infer_pages_url`](#docsbranchpublisher-infer_pages_url), [`DocsBranchPublisher.origin`](#docsbranchpublisher-origin)

*Called by:* [`DocsBranchPublisher.commit`](#docsbranchpublisher-commit), [`DocsBranchPublisher.enable_pages`](#docsbranchpublisher-enable_pages), [`DocsBranchPublisher.published_url`](#docsbranchpublisher-published_url)

<a id="docsbranchpublisher-published_url"></a>

#### `DocsBranchPublisher.published_url`

`method` | [readmenator/_docbranch.py:148](../../readmenator/_docbranch.py#L148)

```python
def published_url(self, project_root: str) -> str
```

Return the Pages URL once the docs branch is known to be on the remote.

Until the first push, links to the deployed site would be dead, so
callers keep repository paths instead. An explicit DOC_PAGES_URL is
always trusted.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `str` - Deployed site URL with a trailing slash, or "".

*Calls:* [`DocsBranchPublisher.active`](#docsbranchpublisher-active), [`DocsBranchPublisher.pages_url`](#docsbranchpublisher-pages_url)

<a id="docsbranchpublisher-active"></a>

#### `DocsBranchPublisher.active`

`method` | [readmenator/_docbranch.py:168](../../readmenator/_docbranch.py#L168)

```python
def active(self, project_root: str) -> bool
```

Return whether rebuilds of this project feed the docs branch.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  |  |

**Returns:** `bool`

*Calls:* [`read_git_head`](readmenator._gitmeta.py.md#read_git_head)

*Called by:* [`DocsBranchPublisher.published_url`](#docsbranchpublisher-published_url)

<a id="docsbranchpublisher-infer_pages_url"></a>

#### `DocsBranchPublisher.infer_pages_url`

`staticmethod` | [readmenator/_docbranch.py:177](../../readmenator/_docbranch.py#L177)

Decorators: `@staticmethod`

```python
def infer_pages_url(remote: str) -> str
```

Infer a GitHub/GitLab Pages URL from a remote URL.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `remote` | `str` |  | Remote URL (https, ssh, or git@ forms). |

**Returns:** `str` - Pages URL with a trailing slash, or "" when not inferable.

*Called by:* [`DocsBranchPublisher.pages_url`](#docsbranchpublisher-pages_url)

<a id="docsbranchpublisher-site_dir"></a>

#### `DocsBranchPublisher.site_dir`

`method` | [readmenator/_docbranch.py:197](../../readmenator/_docbranch.py#L197)

```python
def site_dir(self, project_root: str) -> Path
```

Return where the static site is built for this project.

`[`DIAGRAM_PAGES_DIR`](readmenator._config.py.md#config-diagram_pages_dir)` when it already holds a readmenator gallery;
otherwise `[`SITE_DIR`](readmenator._config.py.md#config-site_dir)`, so a hand-written docs folder is never taken over.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `Path` - Absolute site directory (it may not exist yet).

*Called by:* [`DocsBranchPublisher.commit`](#docsbranchpublisher-commit)

<a id="docsbranchpublisher-commit"></a>

#### `DocsBranchPublisher.commit`

`method` | [readmenator/_docbranch.py:298](../../readmenator/_docbranch.py#L298)

```python
def commit(self, project_root: str) -> DocsBranchResult
```

Snapshot the generated documentation into the local docs branch.

The work tree and the user's index are never touched. An unchanged
tree keeps the existing commit.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root of a git checkout. |

**Returns:** `DocsBranchResult` - DocsBranchResult with `[`committed`](#docsbranchresult-committed)` set on success.

*Calls:* [`DocsBranchPublisher.pages_url`](#docsbranchpublisher-pages_url), [`DocsBranchPublisher.site_dir`](#docsbranchpublisher-site_dir), [`DocsBranchResult`](#docsbranchresult), [`read_git_head`](readmenator._gitmeta.py.md#read_git_head)

*Called by:* [`DocsBranchPublisher.publish`](#docsbranchpublisher-publish)

<a id="docsbranchpublisher-push"></a>

#### `DocsBranchPublisher.push`

`method` | [readmenator/_docbranch.py:376](../../readmenator/_docbranch.py#L376)

```python
def push(self, project_root: str) -> Tuple[bool, str]
```

Push the docs branch to origin with a lease.

The remote branch is looked up first: one that ReadMenator did not
create is fetched, recognised, and left alone.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `Tuple[bool, str]` - Tuple of (pushed, status message).

*Called by:* [`DocsBranchPublisher.publish`](#docsbranchpublisher-publish)

<a id="docsbranchpublisher-publish"></a>

#### `DocsBranchPublisher.publish`

`method` | [readmenator/_docbranch.py:409](../../readmenator/_docbranch.py#L409)

```python
def publish(self, project_root: str, push: bool = True, dry_run: bool = False) -> DocsBranchResult
```

Commit the documentation to the docs branch and optionally push it.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |
| `push` | `bool` | `True` | Push the branch to origin (ignored in dry runs). |
| `dry_run` | `bool` | `False` | Stage into DOC_DRY_RUN_DIR without any git calls. |

**Returns:** `DocsBranchResult` - DocsBranchResult describing what was committed and pushed.

*Calls:* [`DocsBranchPublisher.commit`](#docsbranchpublisher-commit), [`DocsBranchPublisher.push`](#docsbranchpublisher-push)

*Called by:* [`DocsBranchPublisher.refresh`](#docsbranchpublisher-refresh)

<a id="docsbranchpublisher-refresh"></a>

#### `DocsBranchPublisher.refresh`

`method` | [readmenator/_docbranch.py:436](../../readmenator/_docbranch.py#L436)

```python
def refresh(self, project_root: str) -> DocsBranchResult
```

Update the branch during a rebuild, pushing only a known remote branch.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `DocsBranchResult` - DocsBranchResult of the commit and, when allowed, the push.

*Calls:* [`DocsBranchPublisher.publish`](#docsbranchpublisher-publish)

<a id="docsbranchpublisher-enable_pages"></a>

#### `DocsBranchPublisher.enable_pages`

`method` | [readmenator/_docbranch.py:480](../../readmenator/_docbranch.py#L480)

```python
def enable_pages(self, project_root: str) -> Tuple[bool, str]
```

Make GitHub Pages serve the docs branch directly, through ``gh``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `Tuple[bool, str]` - Tuple of (enabled, status message).

*Calls:* [`DocsBranchPublisher.origin`](#docsbranchpublisher-origin), [`DocsBranchPublisher.pages_url`](#docsbranchpublisher-pages_url)

---
