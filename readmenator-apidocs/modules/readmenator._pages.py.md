# `readmenator._pages`

> Source: [readmenator/_pages.py:1](../../readmenator/_pages.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

GitHub Pages publisher driven by the ``gh`` CLI.

The static site is already deployable: ``readmenator . pages`` writes the
gallery into ``docs/`` and ``readmenator . doc-branch`` can push it to an
orphan branch. This module closes the last gap -- turning Pages on,
generating the workflow, and watching the deployment -- using ``gh`` as a
convenience layer.

``gh`` is never required: every operation degrades to printed git/UI
instructions, the core analysis stays offline, and the CLI is driven with
argument lists only (never a shell), bounded by a timeout and an
injectable runner for tests.

## Contents

- **Classes:** [`PagesResult`](#pagesresult), [`PagesPublisher`](#pagespublisher)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class PagesResult
    PagesResult : bool enabled
    PagesResult : str url
    PagesResult : str workflow
    PagesResult : List[str] commands
    PagesResult : str message
    class PagesPublisher
    PagesPublisher : __init__()
    PagesPublisher : workflow_path()
    PagesPublisher : render_workflow()
    PagesPublisher : ensure_workflow()
    PagesPublisher : site_files()
    PagesPublisher : write_site_files()
    PagesPublisher : repo_slug()
    PagesPublisher : status()
    PagesPublisher : enable()
    PagesPublisher : url()
    PagesPublisher : deploy()
    PagesPublisher : publish()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__pages_py__PagesPublisher_ensure_workflow(["PagesPublisher.ensure_workflow"])
    n_readmenator__pages_py__PagesPublisher_render_workflow(["PagesPublisher.render_workflow"])
    n_readmenator__pages_py__PagesPublisher_workflow_path(["PagesPublisher.workflow_path"])
    n_readmenator__pages_py__PagesPublisher_write_site_files(["PagesPublisher.write_site_files"])
    n_readmenator__pages_py__PagesPublisher_site_files(["PagesPublisher.site_files"])
    n_readmenator__pages_py__PagesPublisher_status(["PagesPublisher.status"])
    n_readmenator__pages_py__PagesPublisher_repo_slug(["PagesPublisher.repo_slug"])
    n_readmenator__pages_py__PagesResult(["PagesResult"])
    n_readmenator__pages_py__PagesPublisher_enable(["PagesPublisher.enable"])
    n_readmenator__pages_py__PagesPublisher_url(["PagesPublisher.url"])
    n_readmenator__pages_py__PagesPublisher_deploy(["PagesPublisher.deploy"])
    n_readmenator__pages_py__PagesPublisher_publish(["PagesPublisher.publish"])
    n_readmenator__pages_py__PagesPublisher_ensure_workflow --> n_readmenator__pages_py__PagesPublisher_render_workflow
    n_readmenator__pages_py__PagesPublisher_ensure_workflow --> n_readmenator__pages_py__PagesPublisher_workflow_path
    n_readmenator__pages_py__PagesPublisher_write_site_files --> n_readmenator__pages_py__PagesPublisher_site_files
    n_readmenator__pages_py__PagesPublisher_status --> n_readmenator__pages_py__PagesPublisher_repo_slug
    n_readmenator__pages_py__PagesPublisher_status --> n_readmenator__pages_py__PagesResult
    n_readmenator__pages_py__PagesPublisher_enable --> n_readmenator__pages_py__PagesPublisher_repo_slug
    n_readmenator__pages_py__PagesPublisher_enable --> n_readmenator__pages_py__PagesPublisher_status
    n_readmenator__pages_py__PagesPublisher_enable --> n_readmenator__pages_py__PagesPublisher_url
    n_readmenator__pages_py__PagesPublisher_url --> n_readmenator__pages_py__PagesPublisher_repo_slug
    n_readmenator__pages_py__PagesPublisher_deploy --> n_readmenator__pages_py__PagesPublisher_url
    n_readmenator__pages_py__PagesPublisher_deploy --> n_readmenator__pages_py__PagesResult
    n_readmenator__pages_py__PagesPublisher_publish --> n_readmenator__pages_py__PagesPublisher_deploy
    n_readmenator__pages_py__PagesPublisher_publish --> n_readmenator__pages_py__PagesPublisher_enable
    n_readmenator__pages_py__PagesPublisher_publish --> n_readmenator__pages_py__PagesPublisher_ensure_workflow
    n_readmenator__pages_py__PagesPublisher_publish --> n_readmenator__pages_py__PagesPublisher_url
    n_readmenator__pages_py__PagesPublisher_publish --> n_readmenator__pages_py__PagesPublisher_workflow_path
    n_readmenator__pages_py__PagesPublisher_publish --> n_readmenator__pages_py__PagesPublisher_write_site_files
    n_readmenator__pages_py__PagesPublisher_publish --> n_readmenator__pages_py__PagesResult
```

## Classes

<a id="pagesresult"></a>

### `PagesResult`

`class` `dataclass` | [readmenator/_pages.py:39](../../readmenator/_pages.py#L39)

Decorators: `@dataclass`

```python
class PagesResult
```

Outcome of a GitHub Pages operation.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`enabled`](#pagesresult-enabled) | `bool` | `False` | Whether Pages is configured for the repository. |
| [`url`](#pagesresult-url) | `str` | `''` | Published Pages URL ("" when unknown). |
| [`workflow`](#pagesresult-workflow) | `str` | `''` | Workflow file path written or inspected ("" when none). |
| [`commands`](#pagesresult-commands) | `List[str]` | `field(default_factory=list)` | Commands that were run or would run in a dry run. |
| [`message`](#pagesresult-message) | `str` | `''` | Human-readable status line. |

---

<a id="pagespublisher"></a>

### `PagesPublisher`

`class` | [readmenator/_pages.py:57](../../readmenator/_pages.py#L57)

```python
class PagesPublisher
```

Configures and deploys the static gallery through GitHub Pages.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#pagespublisher-__init__) | constructor | Store configuration and the subprocess runner. |
| [`workflow_path`](#pagespublisher-workflow_path) | method | Return the workflow file path for a project. |
| [`render_workflow`](#pagespublisher-render_workflow) | method | Render the GitHub Actions Pages workflow. |
| [`ensure_workflow`](#pagespublisher-ensure_workflow) | method | Write or refresh the marked Pages workflow. |
| [`site_files`](#pagespublisher-site_files) | method | Render the supporting static-site files. |
| [`write_site_files`](#pagespublisher-write_site_files) | method | Write the supporting files, refusing symlinked targets. |
| [`repo_slug`](#pagespublisher-repo_slug) | method | Resolve ``owner/repo`` through gh, falling back to the origin remote. |
| [`status`](#pagespublisher-status) | method | Read the current Pages configuration from the GitHub API. |
| [`enable`](#pagespublisher-enable) | method | Enable or update Pages with GitHub Actions as the build source. |
| [`url`](#pagespublisher-url) | method | Read the published Pages URL. |
| [`deploy`](#pagespublisher-deploy) | method | Trigger the Pages workflow and optionally watch the run. |
| [`publish`](#pagespublisher-publish) | method | Prepare the workflow/site files and deploy through gh. |

<a id="pagespublisher-__init__"></a>

#### `PagesPublisher.__init__`

`constructor` | [readmenator/_pages.py:60](../../readmenator/_pages.py#L60)

```python
def __init__(self, config: Config, runner: Optional[Runner] = None) -> None
```

Store configuration and the subprocess runner.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `Config` |  | PAGES_* settings plus project branding. |
| `runner` | `Optional[Runner]` | `None` | Callable compatible with ``subprocess.run`` (tests). |

*Called by:* [`AnalyzerFactory.pages`](readmenator._pipeline.py.md#analyzerfactory-pages)

<a id="pagespublisher-workflow_path"></a>

#### `PagesPublisher.workflow_path`

`method` | [readmenator/_pages.py:70](../../readmenator/_pages.py#L70)

```python
def workflow_path(self, project_root: str) -> Path
```

Return the workflow file path for a project.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `Path` - Path to ``.github/workflows/<PAGES_WORKFLOW_FILENAME>``.

*Called by:* [`PagesPublisher.ensure_workflow`](#pagespublisher-ensure_workflow), [`PagesPublisher.publish`](#pagespublisher-publish)

<a id="pagespublisher-render_workflow"></a>

#### `PagesPublisher.render_workflow`

`method` | [readmenator/_pages.py:81](../../readmenator/_pages.py#L81)

```python
def render_workflow(self) -> str
```

Render the GitHub Actions Pages workflow.

**Returns:** `str` - Workflow YAML guarded by readmenator markers.

*Called by:* [`PagesPublisher.ensure_workflow`](#pagespublisher-ensure_workflow)

<a id="pagespublisher-ensure_workflow"></a>

#### `PagesPublisher.ensure_workflow`

`method` | [readmenator/_pages.py:123](../../readmenator/_pages.py#L123)

```python
def ensure_workflow(self, project_root: str) -> bool
```

Write or refresh the marked Pages workflow.

An existing workflow without the marker is user-owned and is never
overwritten. Symlinked targets are refused.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `bool` - True when the workflow was created or changed.

*Calls:* [`PagesPublisher.render_workflow`](#pagespublisher-render_workflow), [`PagesPublisher.workflow_path`](#pagespublisher-workflow_path)

*Called by:* [`PagesPublisher.publish`](#pagespublisher-publish)

<a id="pagespublisher-site_files"></a>

#### `PagesPublisher.site_files`

`method` | [readmenator/_pages.py:159](../../readmenator/_pages.py#L159)

```python
def site_files(self, site_dir: str, base_url: str = '', domain: str = '') -> Dict[str, str]
```

Render the supporting static-site files.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `site_dir` | `str` |  | Published site directory. |
| `base_url` | `str` | `''` | Absolute site URL used by the sitemap ("" skips it). |
| `domain` | `str` | `''` | Custom domain written to CNAME ("" skips it). |

**Returns:** `Dict[str, str]` - Mapping of filename to content.

*Called by:* [`PagesPublisher.write_site_files`](#pagespublisher-write_site_files)

<a id="pagespublisher-write_site_files"></a>

#### `PagesPublisher.write_site_files`

`method` | [readmenator/_pages.py:237](../../readmenator/_pages.py#L237)

```python
def write_site_files(self, site_dir: str, base_url: str = '', domain: str = '') -> List[str]
```

Write the supporting files, refusing symlinked targets.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `site_dir` | `str` |  | Published site directory. |
| `base_url` | `str` | `''` | Absolute site URL for the sitemap. |
| `domain` | `str` | `''` | Custom domain for CNAME. |

**Returns:** `List[str]` - Filenames written.

*Calls:* [`PagesPublisher.site_files`](#pagespublisher-site_files)

*Called by:* [`PagesPublisher.publish`](#pagespublisher-publish)

<a id="pagespublisher-repo_slug"></a>

#### `PagesPublisher.repo_slug`

`method` | [readmenator/_pages.py:289](../../readmenator/_pages.py#L289)

```python
def repo_slug(self, project_root: str) -> str
```

Resolve ``owner/repo`` through gh, falling back to the origin remote.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `str` - Repository slug ("" when unknown).

*Called by:* [`PagesPublisher.enable`](#pagespublisher-enable), [`PagesPublisher.status`](#pagespublisher-status), [`PagesPublisher.url`](#pagespublisher-url)

<a id="pagespublisher-status"></a>

#### `PagesPublisher.status`

`method` | [readmenator/_pages.py:307](../../readmenator/_pages.py#L307)

```python
def status(self, project_root: str) -> PagesResult
```

Read the current Pages configuration from the GitHub API.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `PagesResult` - PagesResult with enabled/url/message filled.

*Calls:* [`PagesPublisher.repo_slug`](#pagespublisher-repo_slug), [`PagesResult`](#pagesresult)

*Called by:* [`PagesPublisher.enable`](#pagespublisher-enable)

<a id="pagespublisher-enable"></a>

#### `PagesPublisher.enable`

`method` | [readmenator/_pages.py:335](../../readmenator/_pages.py#L335)

```python
def enable(self, project_root: str, domain: str = '') -> PagesResult
```

Enable or update Pages with GitHub Actions as the build source.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |
| `domain` | `str` | `''` | Optional custom domain. |

**Returns:** `PagesResult` - PagesResult describing the API outcome.

*Calls:* [`PagesPublisher.repo_slug`](#pagespublisher-repo_slug), [`PagesPublisher.status`](#pagespublisher-status), [`PagesPublisher.url`](#pagespublisher-url)

*Called by:* [`PagesPublisher.publish`](#pagespublisher-publish)

<a id="pagespublisher-url"></a>

#### `PagesPublisher.url`

`method` | [readmenator/_pages.py:365](../../readmenator/_pages.py#L365)

```python
def url(self, project_root: str) -> str
```

Read the published Pages URL.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |

**Returns:** `str` - Pages URL ("" when unknown).

*Calls:* [`PagesPublisher.repo_slug`](#pagespublisher-repo_slug)

*Called by:* [`PagesPublisher.deploy`](#pagespublisher-deploy), [`PagesPublisher.enable`](#pagespublisher-enable), [`PagesPublisher.publish`](#pagespublisher-publish)

<a id="pagespublisher-deploy"></a>

#### `PagesPublisher.deploy`

`method` | [readmenator/_pages.py:380](../../readmenator/_pages.py#L380)

```python
def deploy(self, project_root: str, watch: bool = False) -> PagesResult
```

Trigger the Pages workflow and optionally watch the run.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |
| `watch` | `bool` | `False` | Wait for the latest run when gh can resolve it. |

**Returns:** `PagesResult` - PagesResult with the commands issued.

*Calls:* [`PagesPublisher.url`](#pagespublisher-url), [`PagesResult`](#pagesresult)

*Called by:* [`PagesPublisher.publish`](#pagespublisher-publish)

<a id="pagespublisher-publish"></a>

#### `PagesPublisher.publish`

`method` | [readmenator/_pages.py:414](../../readmenator/_pages.py#L414)

```python
def publish(self, project_root: str, enable: bool = False, watch: bool = False, domain: str = '', dry_run: bool = False) -> PagesResult
```

Prepare the workflow/site files and deploy through gh.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root directory. |
| `enable` | `bool` | `False` | Turn Pages on (or update it) through the API first. |
| `watch` | `bool` | `False` | Wait for the deployment run. |
| `domain` | `str` | `''` | Optional custom domain. |
| `dry_run` | `bool` | `False` | Only report the commands; no writes and no gh calls. |

**Returns:** `PagesResult` - PagesResult describing every step.

*Calls:* [`PagesPublisher.deploy`](#pagespublisher-deploy), [`PagesPublisher.enable`](#pagespublisher-enable), [`PagesPublisher.ensure_workflow`](#pagespublisher-ensure_workflow), [`PagesPublisher.url`](#pagespublisher-url), [`PagesPublisher.workflow_path`](#pagespublisher-workflow_path), [`PagesPublisher.write_site_files`](#pagespublisher-write_site_files), [`PagesResult`](#pagesresult)

---
