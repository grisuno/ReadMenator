# `readmenator._docmigrate`

> Source: [readmenator/_docmigrate.py:1](../../readmenator/_docmigrate.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Moves tracked generated documentation out of the code branch.

Runs only after the docs branch holds a current snapshot. Nothing is
deleted from disk: the outputs leave the git index (a staged change the
user reviews and commits) and a marked ``.gitignore`` block keeps them out.
Hand-written files that share a folder with generated ones stay tracked.

## Contents

- **Classes:** [`MigrationResult`](#migrationresult), [`DocsMigrator`](#docsmigrator)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MigrationResult
    MigrationResult : List[str] untracked
    MigrationResult : bool ignore_changed
    MigrationResult : bool workflow_retired
    MigrationResult : str message
    class DocsMigrator
    DocsMigrator : __init__()
    DocsMigrator : moved_paths()
    DocsMigrator : migrate()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__docmigrate_py__DocsMigrator_migrate(["DocsMigrator.migrate"])
    n_readmenator__docmigrate_py__MigrationResult(["MigrationResult"])
    n_readmenator__markedblock_py__ensure_marked_block["_markedblock.ensure_marked_block"]
    n_readmenator__docmigrate_py__DocsMigrator_migrate --> n_readmenator__docmigrate_py__MigrationResult
    n_readmenator__docmigrate_py__DocsMigrator_migrate -.-> n_readmenator__markedblock_py__ensure_marked_block
```

## Classes

<a id="migrationresult"></a>

### `MigrationResult`

`class` `dataclass` | [readmenator/_docmigrate.py:32](../../readmenator/_docmigrate.py#L32)

Decorators: `@dataclass`

```python
class MigrationResult
```

Outcome of moving outputs out of the code branch.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`untracked`](#migrationresult-untracked) | `List[str]` | `field(default_factory=list)` | Paths removed from the git index (still on disk). |
| [`ignore_changed`](#migrationresult-ignore_changed) | `bool` | `False` | Whether the .gitignore block changed. |
| [`workflow_retired`](#migrationresult-workflow_retired) | `bool` | `False` | Whether the obsolete Pages workflow was removed. |
| [`message`](#migrationresult-message) | `str` | `''` | Human-readable status line ("" when nothing changed). |

---

<a id="docsmigrator"></a>

### `DocsMigrator`

`class` | [readmenator/_docmigrate.py:48](../../readmenator/_docmigrate.py#L48)

```python
class DocsMigrator
```

Untracks generated outputs once the docs branch carries them.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#docsmigrator-__init__) | constructor | Store configuration and the subprocess runner (injectable for tests). |
| [`moved_paths`](#docsmigrator-moved_paths) | method | Return the outputs that leave the code branch, relative to the root. |
| [`migrate`](#docsmigrator-migrate) | method | Untrack moved outputs, ignore them, and retire the old workflow. |

<a id="docsmigrator-__init__"></a>

#### `DocsMigrator.__init__`

`constructor` | [readmenator/_docmigrate.py:51](../../readmenator/_docmigrate.py#L51)

```python
def __init__(self, config: Config, runner: Optional[Runner] = None) -> None
```

Store configuration and the subprocess runner (injectable for tests).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `Config` |  | DOC_BRANCH_* settings and output names. |
| `runner` | `Optional[Runner]` | `None` | Callable compatible with ``subprocess.run``. |

*Called by:* [`AnalyzerFactory.docmigrate`](readmenator._pipeline.py.md#analyzerfactory-docmigrate)

<a id="docsmigrator-moved_paths"></a>

#### `DocsMigrator.moved_paths`

`method` | [readmenator/_docmigrate.py:61](../../readmenator/_docmigrate.py#L61)

```python
def moved_paths(self) -> List[str]
```

Return the outputs that leave the code branch, relative to the root.

Inside `[`DIAGRAM_PAGES_DIR`](readmenator._config.py.md#config-diagram_pages_dir)` only the names the site generator writes
are listed, so hand-written pages beside them remain in the branch.

**Returns:** `List[str]` - Sorted paths; directories end with a slash.

<a id="docsmigrator-migrate"></a>

#### `DocsMigrator.migrate`

`method` | [readmenator/_docmigrate.py:88](../../readmenator/_docmigrate.py#L88)

```python
def migrate(self, project_root: str) -> MigrationResult
```

Untrack moved outputs, ignore them, and retire the old workflow.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_root` | `str` |  | Project root of a git checkout. |

**Returns:** `MigrationResult` - MigrationResult; empty when the project is already migrated.

*Calls:* [`MigrationResult`](#migrationresult), [`ensure_marked_block`](readmenator._markedblock.py.md#ensure_marked_block)

---
