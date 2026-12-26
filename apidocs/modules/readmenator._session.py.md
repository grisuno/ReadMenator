# `readmenator._session`

> Source: [readmenator/_session.py:1](../../readmenator/_session.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Build session: compute every shared intermediate result once per run.

A rebuild feeds the same scan to a dozen generators. Before this module
each generator that could also run standalone rescanned, re-resolved, and
re-analysed the project. A session keeps those results alive for exactly
one run: code asks for a result by name and by the objects it was derived
from, and the first caller pays for it.

Results are keyed by the identity of their inputs and the session holds a
strong reference to every input, so a key can never be reused by another
object while the session is open. Outside a session nothing is cached.

## Contents

- **Classes:** [`BuildSession`](#buildsession)
- **Functions:** [`current_session`](#current_session), [`build_session`](#build_session), [`shared`](#shared)
- **Constants:** [`T`](#t)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__session_py__build_session(["build_session"])
    n_readmenator__session_py__BuildSession___init__(["BuildSession.__init__"])
    n_readmenator__session_py__build_session --> n_readmenator__session_py__BuildSession___init__
```

## Classes

<a id="buildsession"></a>

### `BuildSession`

`class` | [readmenator/_session.py:46](../../readmenator/_session.py#L46)

```python
class BuildSession
```

Results shared by the generators of one run over one project root.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#buildsession-__init__) | constructor | Open an empty session. |
| [`recall`](#buildsession-recall) | method | Return the result for *name* and *inputs*, building it on first use. |
| [`mark`](#buildsession-mark) | method | Record that an output step finished in this session. |
| [`is_done`](#buildsession-is_done) | method | Return whether *step* already finished in this session. |

<a id="buildsession-__init__"></a>

#### `BuildSession.__init__`

`constructor` | [readmenator/_session.py:49](../../readmenator/_session.py#L49)

```python
def __init__(self, root: Path) -> None
```

Open an empty session.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `root` | `Path` |  | Resolved project root the session belongs to. |

*Called by:* [`build_session`](#build_session)

<a id="buildsession-recall"></a>

#### `BuildSession.recall`

`method` | [readmenator/_session.py:60](../../readmenator/_session.py#L60)

```python
def recall(self, name: str, inputs: Tuple[object, ...], build: Callable[[], T]) -> T
```

Return the result for *name* and *inputs*, building it on first use.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  | Result name. |
| `inputs` | `Tuple[object, ...]` |  | Every object the result depends on. |
| `build` | `Callable[[], T]` |  | Computes the result; an exception is not cached. |

**Returns:** `T` - The shared result. Callers must treat it as read-only.

<a id="buildsession-mark"></a>

#### `BuildSession.mark`

`method` | [readmenator/_session.py:77](../../readmenator/_session.py#L77)

```python
def mark(self, step: str) -> None
```

Record that an output step finished in this session.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `step` | `str` |  | Step identifier, usually an output path. |

<a id="buildsession-is_done"></a>

#### `BuildSession.is_done`

`method` | [readmenator/_session.py:85](../../readmenator/_session.py#L85)

```python
def is_done(self, step: str) -> bool
```

Return whether *step* already finished in this session.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `step` | `str` |  | Step identifier used with mark(). |

**Returns:** `bool` - True when the step's output is already current.

---

## Functions

<a id="current_session"></a>

### `current_session`

`function` | [readmenator/_session.py:100](../../readmenator/_session.py#L100)

```python
def current_session() -> Optional[BuildSession]
```

Return the open build session, or None outside a run.

**Returns:** `Optional[BuildSession]`

---

<a id="build_session"></a>

### `build_session`

`function` `generator` | [readmenator/_session.py:106](../../readmenator/_session.py#L106)

Decorators: `@contextmanager`

```python
def build_session(root: Path) -> Iterator[BuildSession]
```

Open a session for *root*, or join the one already open for it.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `root` | `Path` |  | Project root directory. |

**Returns:** `Iterator[BuildSession]`

**Yields:** The active session; its results are dropped when the outermost
context for the root closes.

*Calls:* [`BuildSession.__init__`](#buildsession-__init__)

*Called by:* [`readmenatorApplication.run`](readmenator._app.py.md#readmenatorapplication-run)

---

<a id="shared"></a>

### `shared`

`function` | [readmenator/_session.py:130](../../readmenator/_session.py#L130)

```python
def shared(name: str, inputs: Tuple[object, ...], build: Callable[[], T]) -> T
```

Compute a result once per open session, or directly without one.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  | Result name. |
| `inputs` | `Tuple[object, ...]` |  | Every object the result depends on. |
| `build` | `Callable[[], T]` |  | Computes the result. |

**Returns:** `T` - The (possibly shared) result; treat it as read-only.

*Called by:* [`readmenatorApplication.export_diagrams`](readmenator._app.py.md#readmenatorapplication-export_diagrams), [`readmenatorApplication.export_pages`](readmenator._app.py.md#readmenatorapplication-export_pages), [`ExecutionFlowBuilder.call_graph`](readmenator._flowcharts.py.md#executionflowbuilder-call_graph), [`SymbolIndex.extract_call_sites`](readmenator._symindex.py.md#symbolindex-extract_call_sites)

---

## Constants

<a id="t"></a>

### `T`

`constant` | [readmenator/_session.py:21](../../readmenator/_session.py#L21)

```python
T = TypeVar('T')
```

---
