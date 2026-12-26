# `readmenator._walk`

> Source: [readmenator/_walk.py:1](../../readmenator/_walk.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Pruned project traversal shared by the scanners.

``Path.rglob`` visits every file below ``.git``, ``node_modules``, or a
virtual environment only to discard it afterwards. This walker never
descends into an ignored directory, which dominates the cost of a scan on
projects with large dependency trees.

## Contents

- **Functions:** [`walk_files`](#walk_files)

## Functions

<a id="walk_files"></a>

### `walk_files`

`function` | [readmenator/_walk.py:16](../../readmenator/_walk.py#L16)

```python
def walk_files(root: Path, ignored_names: Iterable[str], skip_directory: Callable[[Path], bool] = lambda _rel: False) -> Tuple[List[Path], int]
```

List the files under *root* without entering ignored directories.

Symlinked directories are never followed; symlinked files are listed
so callers can count and reject them.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `root` | `Path` |  | Resolved directory to walk. |
| `ignored_names` | `Iterable[str]` |  | Directory names never entered. |
| `skip_directory` | `Callable[[Path], bool]` | `lambda _rel: False` | Extra predicate over the root-relative directory. |

**Returns:** `Tuple[List[Path], int]` - Tuple of (files sorted by path, number of pruned directories).

*Called by:* [`SecurityAnalyzer.scan`](readmenator._security.py.md#securityanalyzer-scan)

---
