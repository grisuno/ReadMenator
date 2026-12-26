# `readmenator._markedblock`

> Source: [readmenator/_markedblock.py:1](../../readmenator/_markedblock.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Marked blocks inside user-owned text files (.gitignore, .gitattributes).

ReadMenator owns only the lines between its two markers; everything else
in the file belongs to the user and survives every refresh.

## Contents

- **Functions:** [`ensure_marked_block`](#ensure_marked_block)

## Functions

<a id="ensure_marked_block"></a>

### `ensure_marked_block`

`function` | [readmenator/_markedblock.py:16](../../readmenator/_markedblock.py#L16)

```python
def ensure_marked_block(target: Path, begin: str, end: str, lines: Sequence[str]) -> bool
```

Create or refresh the block between two marker lines.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `target` | `Path` |  | Text file to update; created when missing. |
| `begin` | `str` |  | Opening marker line. |
| `end` | `str` |  | Closing marker line. |
| `lines` | `Sequence[str]` |  | Block content without the markers. |

**Returns:** `bool` - True when the file was created or changed; False when it was already
current, is a symlink, or could not be read or written.

*Called by:* [`DocsBranchPublisher.ensure_gitattributes`](readmenator._docbranch.py.md#docsbranchpublisher-ensure_gitattributes), [`DocsMigrator.migrate`](readmenator._docmigrate.py.md#docsmigrator-migrate)

---
