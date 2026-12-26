# `readmenator._schemas`

> Source: [readmenator/_schemas/__init__.py:1](../../readmenator/_schemas/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Packaged JSON Schemas for readmenator machine-readable outputs.

Agents consume MANIFEST.json, analysis.json, the GraphRAG index, the viewer
configuration, and the MCP tool catalogue. Shipping their schemas inside
the package means an agent can validate what it reads without network
access and without guessing field names.

## Contents

- **Functions:** [`list_schemas`](#list_schemas), [`load_schema`](#load_schema), [`schema_index`](#schema_index)
- **Constants:** [`SCHEMA_DIR`](#schema_dir)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__schemas___init___py__schema_index(["schema_index"])
    n_readmenator__schemas___init___py__list_schemas(["list_schemas"])
    n_readmenator__schemas___init___py__schema_index --> n_readmenator__schemas___init___py__list_schemas
```

## Functions

<a id="list_schemas"></a>

### `list_schemas`

`function` | [readmenator/_schemas/__init__.py:18](../../readmenator/_schemas/__init__.py#L18)

```python
def list_schemas() -> List[str]
```

Return the packaged schema filenames, sorted.

**Returns:** `List[str]` - Names such as ``manifest.schema.json``.

*Called by:* [`schema_index`](#schema_index)

---

<a id="load_schema"></a>

### `load_schema`

`function` | [readmenator/_schemas/__init__.py:27](../../readmenator/_schemas/__init__.py#L27)

```python
def load_schema(name: str) -> Dict[str, object]
```

Load one packaged schema by filename or stem.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  | ``manifest``, ``manifest.schema.json``, or any packaged name. |

**Returns:** `Dict[str, object]` - Parsed JSON schema.

**Raises**

- `FileNotFoundError`: When no packaged schema matches.

---

<a id="schema_index"></a>

### `schema_index`

`function` | [readmenator/_schemas/__init__.py:46](../../readmenator/_schemas/__init__.py#L46)

```python
def schema_index() -> Dict[str, str]
```

Return a stable name-to-filename index of the packaged schemas.

**Returns:** `Dict[str, str]` - Mapping of schema stem to filename.

*Calls:* [`list_schemas`](#list_schemas)

---

## Constants

<a id="schema_dir"></a>

### `SCHEMA_DIR`

`constant` | [readmenator/_schemas/__init__.py:15](../../readmenator/_schemas/__init__.py#L15)

```python
SCHEMA_DIR = Path(__file__).resolve().parent
```

---
