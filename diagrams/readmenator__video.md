# readmenator: _video

readmenator: _video groups 7 files (py) around ease, fmt_int, mix, alpha, hash_color. Optional semantic embeddings for the readmenator knowledge graph.

```mermaid
graph LR
    readmenator["readmenator"]
    tests["tests"]
    tests -- "calls into" --> readmenator
```

## readmenator (7.1)

readmenator groups 4 files (py) around ease, fmt_int, mix, alpha, hash_color. Optional semantic embeddings for the readmenator knowledge graph.

## tests (7.2)

tests groups 3 files (py) around TestGpuContract, test_gpu_device_parsing, test_gpu_disabled_never_selects_device, test_nvenc_probe_returns_boolean, test_video_encoder_resolution. Contract tests for optional GPU detection, layout and video encoder selection.

**Files**:

- readmenator/_embed.py
- readmenator/_gpu.py
- readmenator/_soundtrack.py
- readmenator/_video.py
- tests/test_gpu.py
- tests/test_soundtrack.py
- tests/test_video.py
