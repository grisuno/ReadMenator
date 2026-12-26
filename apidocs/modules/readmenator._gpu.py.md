# `readmenator._gpu`

> Source: [readmenator/_gpu.py:1](../../readmenator/_gpu.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Optional GPU detection for layout, embeddings and video encoding.

The core stays dependency-free: every probe imports CuPy, torch or invokes
ffmpeg lazily and returns a CPU fallback whenever a GPU backend is absent
or disabled in Config.

## Contents

- **Functions:** [`cuda_index`](#cuda_index), [`torch_device`](#torch_device), [`cupy_index`](#cupy_index), [`has_cuda_driver`](#has_cuda_driver), [`nvenc_available`](#nvenc_available), [`video_encoder`](#video_encoder), [`encode_args`](#encode_args)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_readmenator__gpu_py__torch_device(["torch_device"])
    n_readmenator__gpu_py__cuda_index(["cuda_index"])
    n_readmenator__gpu_py__cupy_index(["cupy_index"])
    n_readmenator__gpu_py__nvenc_available(["nvenc_available"])
    n_readmenator__gpu_py__has_cuda_driver(["has_cuda_driver"])
    n_readmenator__gpu_py__video_encoder(["video_encoder"])
    n_readmenator__gpu_py__torch_device --> n_readmenator__gpu_py__cuda_index
    n_readmenator__gpu_py__cupy_index --> n_readmenator__gpu_py__cuda_index
    n_readmenator__gpu_py__nvenc_available --> n_readmenator__gpu_py__has_cuda_driver
    n_readmenator__gpu_py__video_encoder --> n_readmenator__gpu_py__nvenc_available
```

## Functions

<a id="cuda_index"></a>

### `cuda_index`

`function` | [readmenator/_gpu.py:16](../../readmenator/_gpu.py#L16)

```python
def cuda_index(device: str) -> int
```

Return the CUDA device index encoded in *device*.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `device` | `str` |  | Device selector such as ``auto``, ``cuda`` or ``cuda:1``. |

**Returns:** `int` - Non-negative device index; 0 when none is encoded.

*Called by:* [`cupy_index`](#cupy_index), [`torch_device`](#torch_device)

---

<a id="torch_device"></a>

### `torch_device`

`function` | [readmenator/_gpu.py:33](../../readmenator/_gpu.py#L33)

```python
def torch_device(enabled: bool, device: str) -> Optional[str]
```

Return a torch CUDA device string when enabled and available.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `enabled` | `bool` |  | Master GPU switch from Config. |
| `device` | `str` |  | Device selector from Config. |

**Returns:** `Optional[str]` - ``cuda:N`` when torch sees at least one GPU, otherwise None.

*Calls:* [`cuda_index`](#cuda_index)

*Called by:* [`Embedder.encode`](readmenator._embed.py.md#embedder-encode)

---

<a id="cupy_index"></a>

### `cupy_index`

`function` | [readmenator/_gpu.py:60](../../readmenator/_gpu.py#L60)

```python
def cupy_index(enabled: bool, device: str) -> Optional[int]
```

Return a usable CuPy device index when enabled and available.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `enabled` | `bool` |  | Master GPU switch from Config. |
| `device` | `str` |  | Device selector from Config. |

**Returns:** `Optional[int]` - CUDA device index when CuPy reports a GPU, otherwise None.

*Calls:* [`cuda_index`](#cuda_index)

---

<a id="has_cuda_driver"></a>

### `has_cuda_driver`

`function` | [readmenator/_gpu.py:84](../../readmenator/_gpu.py#L84)

```python
def has_cuda_driver(timeout_s: int) -> bool
```

Return True when an NVIDIA driver exposes at least one GPU.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `timeout_s` | `int` |  | Upper bound for the nvidia-smi probe. |

**Returns:** `bool` - True when the driver reports a GPU or its device nodes exist.

*Called by:* [`nvenc_available`](#nvenc_available)

---

<a id="nvenc_available"></a>

### `nvenc_available`

`function` | [readmenator/_gpu.py:111](../../readmenator/_gpu.py#L111)

```python
def nvenc_available(timeout_s: int) -> bool
```

Return True when ffmpeg exposes h264_nvenc and a CUDA GPU exists.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `timeout_s` | `int` |  | Upper bound for the driver and encoder probes. |

**Returns:** `bool` - True when NVENC H.264 encoding can be attempted.

*Calls:* [`has_cuda_driver`](#has_cuda_driver)

*Called by:* [`video_encoder`](#video_encoder)

---

<a id="video_encoder"></a>

### `video_encoder`

`function` | [readmenator/_gpu.py:136](../../readmenator/_gpu.py#L136)

```python
def video_encoder(choice: str, gpu_enabled: bool, timeout_s: int) -> str
```

Resolve the mp4 video encoder from Config.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `choice` | `str` |  | Requested encoder: ``auto``, ``nvenc`` or ``libx264``. |
| `gpu_enabled` | `bool` |  | Master GPU switch from Config. |
| `timeout_s` | `int` |  | Upper bound for the NVENC probe. |

**Returns:** `str` - ``h264_nvenc`` when available and allowed, otherwise ``libx264``.

*Calls:* [`nvenc_available`](#nvenc_available)

---

<a id="encode_args"></a>

### `encode_args`

`function` | [readmenator/_gpu.py:156](../../readmenator/_gpu.py#L156)

```python
def encode_args(encoder: str, crf: str, preset: str) -> List[str]
```

Return the ffmpeg video codec arguments for *encoder*.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `encoder` | `str` |  | Resolved encoder name. |
| `crf` | `str` |  | Quality value for libx264 (``-crf``) or NVENC (``-cq``). |
| `preset` | `str` |  | NVENC preset name; ignored by libx264. |

**Returns:** `List[str]` - Codec argument list without the output path.

---
