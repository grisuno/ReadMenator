# `readmenator._mcp_server`

> Source: [readmenator/_mcp_server.py:1](../../readmenator/_mcp_server.py#L1) | language `py` | coverage 7.1% | [API index](../index.md)

MCP (Model Context Protocol) stdio server for ReadMenator.

Exposes the full codebase knowledge graph as MCP tools and resources,
allowing AI agents to query structural information without parsing
KNOWLEDGE_BASE.md as text. Each query costs ~50-200 tokens vs
2000-8000+ tokens of reading the full KB file.

Tools:
  readmenator.summary       — codebase overview (files, symbols, langs)
  readmenator.query         — free-text symbol/file search
  readmenator.explain       — detailed symbol explanation
  readmenator.path          — dependency chain between two symbols
  readmenator.findings      — security findings
  readmenator.taint         — taint propagation analysis
  readmenator.hotspots      — hotspot analysis
  readmenator.cycles        — dependency cycles
  readmenator.communities   — community detection
  readmenator.layers        — architectural layers
  readmenator.layer_violations — layer rule violations
  readmenator.rebuild       — regenerate KNOWLEDGE_BASE.md
  readmenator.update        — incremental update (SHA256 cache)
  readmenator.export_json   — export graph.json
  readmenator.security_summary — security audit summary
  readmenator.graphrag      — GraphRAG local/global context retrieval
  readmenator.memory        — project memory (rules, workflow, session log)
  readmenator.remember      — append to the preserved session log
  readmenator.recall        — zero-inference recall over memory notes
  readmenator.docs          — search the documentation corpus

Prompts:
  orient       — start a session: read order and next steps
  safe-change  — plan a change with blast radius, tests, and docs
  deploy-pages — publish the site to GitHub Pages
  ask          — answer a question with GraphRAG context first

Resources:
  readmenator://summary     — structured JSON summary
  readmenator://graph       — graph data (nodes + edges)
  readmenator://file/{path} — file details
  readmenator://symbol/{name} — symbol details
  readmenator://findings    — security findings
  readmenator://analysis    — full analysis result
  readmenator://kb          — full KNOWLEDGE_BASE.md text
  readmenator://graphrag    — GraphRAG community reports
  readmenator://schemas     — packaged JSON Schemas for machine-readable outputs

## Contents

- **Classes:** [`MCPRequest`](#mcprequest), [`MCPTool`](#mcptool), [`MCPPrompt`](#mcpprompt), [`MCPResource`](#mcpresource), [`MCPServer`](#mcpserver)
- **Exceptions:** [`MCPError`](#mcperror)
- **Functions:** [`main`](#main)
- **Constants:** [`TOOL_CALL_ERROR`](#tool_call_error), [`INVALID_PARAMS`](#invalid_params), [`METHOD_NOT_FOUND`](#method_not_found), [`INTERNAL_ERROR`](#internal_error)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MCPError
    <<exception>> MCPError
    MCPError : __init__()
    class MCPRequest
    MCPRequest : __init__()
    MCPRequest : is_notification()
    MCPRequest : response()
    MCPRequest : error()
    class MCPTool
    MCPTool : __init__()
    MCPTool : definition()
    MCPTool : call()
    class MCPPrompt
    MCPPrompt : __init__()
    MCPPrompt : definition()
    MCPPrompt : render()
    class MCPResource
    MCPResource : __init__()
    MCPResource : definition()
    MCPResource : read()
    class MCPServer
    MCPServer : __init__()
    MCPServer : register_tool()
    MCPServer : register_resource()
    MCPServer : register_prompt()
    MCPServer : dispatch()
    MCPServer : run()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__mcp_server_py__MCPServer_dispatch(["MCPServer.dispatch"])
    n_readmenator__mcp_server_py__MCPRequest_error(["MCPRequest.error"])
    n_readmenator__mcp_server_py__MCPServer_run(["MCPServer.run"])
    n_readmenator__mcp_server_py__MCPRequest___init__(["MCPRequest.__init__"])
    n_readmenator__mcp_server_py__main(["main"])
    n_readmenator__mcp_server_py__MCPServer___init__(["MCPServer.__init__"])
    n_readmenator__app_py__readmenatorApplication___init__["_app.readmenatorApplication.__init__"]
    n_readmenator__app_py__readmenatorApplication_run["_app.readmenatorApplication.run"]
    n_readmenator__config_py__Config["_config.Config"]
    n_readmenator__mcp_server_py__MCPServer_dispatch --> n_readmenator__mcp_server_py__MCPRequest_error
    n_readmenator__mcp_server_py__MCPServer_run --> n_readmenator__mcp_server_py__MCPRequest___init__
    n_readmenator__mcp_server_py__MCPServer_run --> n_readmenator__mcp_server_py__MCPServer_dispatch
    n_readmenator__mcp_server_py__main --> n_readmenator__mcp_server_py__MCPServer___init__
    n_readmenator__mcp_server_py__main --> n_readmenator__mcp_server_py__MCPServer_run
    n_readmenator__mcp_server_py__main -.-> n_readmenator__app_py__readmenatorApplication___init__
    n_readmenator__mcp_server_py__main -.-> n_readmenator__app_py__readmenatorApplication_run
    n_readmenator__mcp_server_py__main -.-> n_readmenator__config_py__Config
```

## Classes

<a id="mcprequest"></a>

### `MCPRequest`

`class` | [readmenator/_mcp_server.py:80](../../readmenator/_mcp_server.py#L80)

```python
class MCPRequest
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mcprequest-__init__) | constructor |  |
| [`is_notification`](#mcprequest-is_notification) | property |  |
| [`response`](#mcprequest-response) | method |  |
| [`error`](#mcprequest-error) | method |  |

<a id="mcprequest-__init__"></a>

#### `MCPRequest.__init__`

`constructor` | [readmenator/_mcp_server.py:81](../../readmenator/_mcp_server.py#L81)

```python
def __init__(self, msg: Dict[str, Any])
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `msg` | `Dict[str, Any]` |  |  |

*Called by:* [`MCPServer.run`](#mcpserver-run)

<a id="mcprequest-is_notification"></a>

#### `MCPRequest.is_notification`

`property` | [readmenator/_mcp_server.py:88](../../readmenator/_mcp_server.py#L88)

Decorators: `@property`

```python
def is_notification(self) -> bool
```

**Returns:** `bool`

<a id="mcprequest-response"></a>

#### `MCPRequest.response`

`method` | [readmenator/_mcp_server.py:91](../../readmenator/_mcp_server.py#L91)

```python
def response(self, result: Any = None) -> Dict[str, Any]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `result` | `Any` | `None` |  |

**Returns:** `Dict[str, Any]`

<a id="mcprequest-error"></a>

#### `MCPRequest.error`

`method` | [readmenator/_mcp_server.py:94](../../readmenator/_mcp_server.py#L94)

```python
def error(self, code: int, message: str, data: Any = None) -> Dict[str, Any]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `code` | `int` |  |  |
| `message` | `str` |  |  |
| `data` | `Any` | `None` |  |

**Returns:** `Dict[str, Any]`

*Called by:* [`MCPServer.dispatch`](#mcpserver-dispatch)

---

<a id="mcptool"></a>

### `MCPTool`

`class` | [readmenator/_mcp_server.py:101](../../readmenator/_mcp_server.py#L101)

```python
class MCPTool
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mcptool-__init__) | constructor |  |
| [`definition`](#mcptool-definition) | method |  |
| [`call`](#mcptool-call) | method |  |

<a id="mcptool-__init__"></a>

#### `MCPTool.__init__`

`constructor` | [readmenator/_mcp_server.py:102](../../readmenator/_mcp_server.py#L102)

```python
def __init__(self, name: str, description: str, handler: Callable, input_schema: Optional[Dict[str, Any]] = None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `description` | `str` |  |  |
| `handler` | `Callable` |  |  |
| `input_schema` | `Optional[Dict[str, Any]]` | `None` |  |

<a id="mcptool-definition"></a>

#### `MCPTool.definition`

`method` | [readmenator/_mcp_server.py:117](../../readmenator/_mcp_server.py#L117)

```python
def definition(self) -> Dict[str, Any]
```

**Returns:** `Dict[str, Any]`

<a id="mcptool-call"></a>

#### `MCPTool.call`

`method` | [readmenator/_mcp_server.py:124](../../readmenator/_mcp_server.py#L124)

```python
def call(self, arguments: Dict[str, Any]) -> Any
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `arguments` | `Dict[str, Any]` |  |  |

**Returns:** `Any`

---

<a id="mcpprompt"></a>

### `MCPPrompt`

`class` | [readmenator/_mcp_server.py:128](../../readmenator/_mcp_server.py#L128)

```python
class MCPPrompt
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mcpprompt-__init__) | constructor |  |
| [`definition`](#mcpprompt-definition) | method |  |
| [`render`](#mcpprompt-render) | method |  |

<a id="mcpprompt-__init__"></a>

#### `MCPPrompt.__init__`

`constructor` | [readmenator/_mcp_server.py:129](../../readmenator/_mcp_server.py#L129)

```python
def __init__(self, name: str, description: str, arguments: list, handler: Callable)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `description` | `str` |  |  |
| `arguments` | `list` |  |  |
| `handler` | `Callable` |  |  |

<a id="mcpprompt-definition"></a>

#### `MCPPrompt.definition`

`method` | [readmenator/_mcp_server.py:135](../../readmenator/_mcp_server.py#L135)

```python
def definition(self) -> Dict[str, Any]
```

**Returns:** `Dict[str, Any]`

<a id="mcpprompt-render"></a>

#### `MCPPrompt.render`

`method` | [readmenator/_mcp_server.py:142](../../readmenator/_mcp_server.py#L142)

```python
def render(self, arguments: Dict[str, Any]) -> Dict[str, Any]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `arguments` | `Dict[str, Any]` |  |  |

**Returns:** `Dict[str, Any]`

---

<a id="mcpresource"></a>

### `MCPResource`

`class` | [readmenator/_mcp_server.py:152](../../readmenator/_mcp_server.py#L152)

```python
class MCPResource
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mcpresource-__init__) | constructor |  |
| [`definition`](#mcpresource-definition) | method |  |
| [`read`](#mcpresource-read) | method |  |

<a id="mcpresource-__init__"></a>

#### `MCPResource.__init__`

`constructor` | [readmenator/_mcp_server.py:153](../../readmenator/_mcp_server.py#L153)

```python
def __init__(self, uri: str, name: str, description: str, mime_type: str, handler: Callable)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `uri` | `str` |  |  |
| `name` | `str` |  |  |
| `description` | `str` |  |  |
| `mime_type` | `str` |  |  |
| `handler` | `Callable` |  |  |

<a id="mcpresource-definition"></a>

#### `MCPResource.definition`

`method` | [readmenator/_mcp_server.py:167](../../readmenator/_mcp_server.py#L167)

```python
def definition(self) -> Dict[str, Any]
```

**Returns:** `Dict[str, Any]`

<a id="mcpresource-read"></a>

#### `MCPResource.read`

`method` | [readmenator/_mcp_server.py:175](../../readmenator/_mcp_server.py#L175)

```python
def read(self) -> Any
```

**Returns:** `Any`

---

<a id="mcpserver"></a>

### `MCPServer`

`class` | [readmenator/_mcp_server.py:179](../../readmenator/_mcp_server.py#L179)

```python
class MCPServer
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mcpserver-__init__) | constructor |  |
| [`register_tool`](#mcpserver-register_tool) | method |  |
| [`register_resource`](#mcpserver-register_resource) | method |  |
| [`register_prompt`](#mcpserver-register_prompt) | method |  |
| [`dispatch`](#mcpserver-dispatch) | method |  |
| [`run`](#mcpserver-run) | method |  |

<a id="mcpserver-__init__"></a>

#### `MCPServer.__init__`

`constructor` | [readmenator/_mcp_server.py:180](../../readmenator/_mcp_server.py#L180)

```python
def __init__(self, app: readmenatorApplication, target_dir: str)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` | `readmenatorApplication` |  |  |
| `target_dir` | `str` |  |  |

*Called by:* [`main`](#main)

<a id="mcpserver-register_tool"></a>

#### `MCPServer.register_tool`

`method` | [readmenator/_mcp_server.py:189](../../readmenator/_mcp_server.py#L189)

```python
def register_tool(self, tool: MCPTool) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `tool` | `MCPTool` |  |  |

<a id="mcpserver-register_resource"></a>

#### `MCPServer.register_resource`

`method` | [readmenator/_mcp_server.py:192](../../readmenator/_mcp_server.py#L192)

```python
def register_resource(self, resource: MCPResource) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `resource` | `MCPResource` |  |  |

<a id="mcpserver-register_prompt"></a>

#### `MCPServer.register_prompt`

`method` | [readmenator/_mcp_server.py:195](../../readmenator/_mcp_server.py#L195)

```python
def register_prompt(self, prompt: MCPPrompt) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `prompt` | `MCPPrompt` |  |  |

<a id="mcpserver-dispatch"></a>

#### `MCPServer.dispatch`

`method` | [readmenator/_mcp_server.py:292](../../readmenator/_mcp_server.py#L292)

```python
def dispatch(self, req: MCPRequest) -> Optional[Dict[str, Any]]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `req` | `MCPRequest` |  |  |

**Returns:** `Optional[Dict[str, Any]]`

*Calls:* [`MCPRequest.error`](#mcprequest-error)

*Called by:* [`MCPServer.run`](#mcpserver-run)

<a id="mcpserver-run"></a>

#### `MCPServer.run`

`method` | [readmenator/_mcp_server.py:314](../../readmenator/_mcp_server.py#L314)

```python
def run(self) -> None
```

*Calls:* [`MCPRequest.__init__`](#mcprequest-__init__), [`MCPServer.dispatch`](#mcpserver-dispatch)

*Called by:* [`main`](#main)

---

## Exceptions

<a id="mcperror"></a>

### `MCPError`

`exception` | [readmenator/_mcp_server.py:67](../../readmenator/_mcp_server.py#L67)

```python
class MCPError(Exception)
```

Bases: `Exception`

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mcperror-__init__) | constructor |  |

<a id="mcperror-__init__"></a>

#### `MCPError.__init__`

`constructor` | [readmenator/_mcp_server.py:68](../../readmenator/_mcp_server.py#L68)

```python
def __init__(self, code: int, message: str, data: Any = None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `code` | `int` |  |  |
| `message` | `str` |  |  |
| `data` | `Any` | `None` |  |

---

## Functions

<a id="main"></a>

### `main`

`function` | [readmenator/_mcp_server.py:1264](../../readmenator/_mcp_server.py#L1264)

```python
def main() -> None
```

CLI entry point for `readmenator serve <path>`.

*Calls:* [`readmenatorApplication.__init__`](readmenator._app.py.md#readmenatorapplication-__init__), [`readmenatorApplication.run`](readmenator._app.py.md#readmenatorapplication-run), [`Config`](readmenator._config.py.md#config), [`MCPServer.__init__`](#mcpserver-__init__), [`MCPServer.run`](#mcpserver-run)

---

## Constants

<a id="tool_call_error"></a>

### `TOOL_CALL_ERROR`

`constant` | [readmenator/_mcp_server.py:74](../../readmenator/_mcp_server.py#L74)

```python
TOOL_CALL_ERROR = -32000
```

---

<a id="invalid_params"></a>

### `INVALID_PARAMS`

`constant` | [readmenator/_mcp_server.py:75](../../readmenator/_mcp_server.py#L75)

```python
INVALID_PARAMS = -32602
```

---

<a id="method_not_found"></a>

### `METHOD_NOT_FOUND`

`constant` | [readmenator/_mcp_server.py:76](../../readmenator/_mcp_server.py#L76)

```python
METHOD_NOT_FOUND = -32601
```

---

<a id="internal_error"></a>

### `INTERNAL_ERROR`

`constant` | [readmenator/_mcp_server.py:77](../../readmenator/_mcp_server.py#L77)

```python
INTERNAL_ERROR = -32603
```

---
