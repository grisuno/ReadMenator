# `readmenator._progress`

> Source: [readmenator/_progress.py:1](../../readmenator/_progress.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Single-line progress bar with percentage, elapsed time, and projected ETA.

## Contents

- **Classes:** [`ProgressHandler`](#progresshandler), [`ProgressReporter`](#progressreporter)
- **Functions:** [`format_duration`](#format_duration)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class ProgressHandler
    ProgressHandler : emit()
    class ProgressReporter
    ProgressReporter : __init__()
    ProgressReporter : __enter__()
    ProgressReporter : __exit__()
    ProgressReporter : start()
    ProgressReporter : scan_total()
    ProgressReporter : scan_progress()
    ProgressReporter : set_stage()
    ProgressReporter : advance()
    ProgressReporter : finish()
    ProgressReporter : close()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__progress_py__ProgressReporter___enter__(["ProgressReporter.__enter__"])
    n_readmenator__progress_py__ProgressReporter_start(["ProgressReporter.start"])
    n_readmenator__progress_py__ProgressReporter___exit__(["ProgressReporter.__exit__"])
    n_readmenator__progress_py__ProgressReporter_close(["ProgressReporter.close"])
    n_readmenator__progress_py__ProgressReporter_finish(["ProgressReporter.finish"])
    n_readmenator__progress_py__ProgressReporter___enter__ --> n_readmenator__progress_py__ProgressReporter_start
    n_readmenator__progress_py__ProgressReporter___exit__ --> n_readmenator__progress_py__ProgressReporter_close
    n_readmenator__progress_py__ProgressReporter___exit__ --> n_readmenator__progress_py__ProgressReporter_finish
    n_readmenator__progress_py__ProgressReporter_finish --> n_readmenator__progress_py__ProgressReporter_start
```

## Classes

<a id="progresshandler"></a>

### `ProgressHandler`

`class` | [readmenator/_progress.py:33](../../readmenator/_progress.py#L33)

```python
class ProgressHandler(logging.StreamHandler)
```

Bases: `logging.StreamHandler`

Render progress records in place on a TTY and as plain lines otherwise.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`emit`](#progresshandler-emit) | method | Write a progress record, preserving normal logging for other records. |

<a id="progresshandler-emit"></a>

#### `ProgressHandler.emit`

`method` | [readmenator/_progress.py:36](../../readmenator/_progress.py#L36)

```python
def emit(self, record: logging.LogRecord) -> None
```

Write a progress record, preserving normal logging for other records.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `record` | `logging.LogRecord` |  |  |

---

<a id="progressreporter"></a>

### `ProgressReporter`

`class` | [readmenator/_progress.py:53](../../readmenator/_progress.py#L53)

```python
class ProgressReporter
```

Track weighted build stages and emit a 0-100% progress bar via logging.

Each stage owns a share of the total bar; the scan stage additionally
tracks processed files so the bar advances smoothly over large trees.
The remaining time is projected from the overall progress rate and
smoothed with an exponential moving average.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#progressreporter-__init__) | constructor | Initialise the reporter from configuration. |
| [`__enter__`](#progressreporter-__enter__) | method | Start reporting and return this reporter. |
| [`__exit__`](#progressreporter-__exit__) | method | Finish on success or terminate the current line on failure. |
| [`start`](#progressreporter-start) | method | Begin the run and render the initial 0% bar. |
| [`scan_total`](#progressreporter-scan_total) | method | Record the number of candidate files before the scan loop. |
| [`scan_progress`](#progressreporter-scan_progress) | method | Advance the scan stage with the number of processed files. |
| [`set_stage`](#progressreporter-set_stage) | method | Mark all earlier stages complete and activate *name*. |
| [`advance`](#progressreporter-advance) | method | Advance the completion of *name* without changing the active stage. |
| [`finish`](#progressreporter-finish) | method | Render the final 100% bar and detach the handler. |
| [`close`](#progressreporter-close) | method | Terminate the in-place line on an interrupted run. |

<a id="progressreporter-__init__"></a>

#### `ProgressReporter.__init__`

`constructor` | [readmenator/_progress.py:62](../../readmenator/_progress.py#L62)

```python
def __init__(self, config: Config, stream: Optional[TextIO] = None) -> None
```

Initialise the reporter from configuration.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `Config` |  | Settings carrying stage weights and bar options. |
| `stream` | `Optional[TextIO]` | `None` | Optional output stream (defaults to stdout). |

*Called by:* [`readmenatorApplication.rebuild`](readmenator._app.py.md#readmenatorapplication-rebuild)

<a id="progressreporter-__enter__"></a>

#### `ProgressReporter.__enter__`

`method` | [readmenator/_progress.py:86](../../readmenator/_progress.py#L86)

```python
def __enter__(self) -> ProgressReporter
```

Start reporting and return this reporter.

**Returns:** `ProgressReporter`

*Calls:* [`ProgressReporter.start`](#progressreporter-start)

<a id="progressreporter-__exit__"></a>

#### `ProgressReporter.__exit__`

`method` | [readmenator/_progress.py:91](../../readmenator/_progress.py#L91)

```python
def __exit__(self, exc_type: object, exc: object, tb: object) -> None
```

Finish on success or terminate the current line on failure.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `exc_type` | `object` |  |  |
| `exc` | `object` |  |  |
| `tb` | `object` |  |  |

*Calls:* [`ProgressReporter.close`](#progressreporter-close), [`ProgressReporter.finish`](#progressreporter-finish)

<a id="progressreporter-start"></a>

#### `ProgressReporter.start`

`method` | [readmenator/_progress.py:122](../../readmenator/_progress.py#L122)

```python
def start(self) -> None
```

Begin the run and render the initial 0% bar.

*Called by:* [`ProgressReporter.__enter__`](#progressreporter-__enter__), [`ProgressReporter.finish`](#progressreporter-finish)

<a id="progressreporter-scan_total"></a>

#### `ProgressReporter.scan_total`

`method` | [readmenator/_progress.py:209](../../readmenator/_progress.py#L209)

```python
def scan_total(self, total: int) -> None
```

Record the number of candidate files before the scan loop.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `total` | `int` |  |  |

<a id="progressreporter-scan_progress"></a>

#### `ProgressReporter.scan_progress`

`method` | [readmenator/_progress.py:214](../../readmenator/_progress.py#L214)

```python
def scan_progress(self, processed: int, scanned: int, total: int) -> None
```

Advance the scan stage with the number of processed files.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `processed` | `int` |  | Files visited so far (scanned and skipped). |
| `scanned` | `int` |  | Files successfully parsed so far. |
| `total` | `int` |  | Total candidate files to visit. |

<a id="progressreporter-set_stage"></a>

#### `ProgressReporter.set_stage`

`method` | [readmenator/_progress.py:229](../../readmenator/_progress.py#L229)

```python
def set_stage(self, name: str, fraction: float = 0.0, detail: Optional[str] = None) -> None
```

Mark all earlier stages complete and activate *name*.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  | Label of the stage to activate. |
| `fraction` | `float` | `0.0` | Initial completion of the activated stage. |
| `detail` | `Optional[str]` | `None` | Optional activity label shown on the bar. |

<a id="progressreporter-advance"></a>

#### `ProgressReporter.advance`

`method` | [readmenator/_progress.py:251](../../readmenator/_progress.py#L251)

```python
def advance(self, name: str, fraction: float, detail: Optional[str] = None) -> None
```

Advance the completion of *name* without changing the active stage.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  | Label of a stage. |
| `fraction` | `float` |  | Completion ratio within that stage (0.0 to 1.0). |
| `detail` | `Optional[str]` | `None` | Optional activity label shown on the bar. |

<a id="progressreporter-finish"></a>

#### `ProgressReporter.finish`

`method` | [readmenator/_progress.py:273](../../readmenator/_progress.py#L273)

```python
def finish(self) -> None
```

Render the final 100% bar and detach the handler.

*Calls:* [`ProgressReporter.start`](#progressreporter-start)

*Called by:* [`ProgressReporter.__exit__`](#progressreporter-__exit__)

<a id="progressreporter-close"></a>

#### `ProgressReporter.close`

`method` | [readmenator/_progress.py:286](../../readmenator/_progress.py#L286)

```python
def close(self) -> None
```

Terminate the in-place line on an interrupted run.

*Called by:* [`ProgressReporter.__exit__`](#progressreporter-__exit__)

---

## Functions

<a id="format_duration"></a>

### `format_duration`

`function` | [readmenator/_progress.py:16](../../readmenator/_progress.py#L16)

```python
def format_duration(seconds: float) -> str
```

Format a duration in seconds as ``MM:SS`` or ``H:MM:SS``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `seconds` | `float` |  | Non-negative duration in seconds. |

**Returns:** `str` - Human-readable duration string.

---
