# readmenator: _video

*Community 6 | 7 files | cohesion 0.31*

## Definition

This community groups 7 file(s) rooted at `readmenator` with dominant language py (cohesion 0.31). Central symbols: `AudioCue`, `Backdrop`, `CinematicVideoRenderer`, `Embedder`, `SoundtrackComposer`, `TestGpuContract`, `TestSoundtrackContract`, `TestVideoAudioWiringContract`. Core file: `readmenator/_video.py` (119 symbols). Documented purpose: Optional semantic embeddings for the readmenator knowledge graph.  Provides sentence-transformer encoding with HDBSCAN clustering and UMAP/t-SNE projection when.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/_embed.py` | py | utility | 11 | yes |
| `readmenator/_gpu.py` | py | utility | 7 | yes |
| `readmenator/_soundtrack.py` | py | utility | 27 | yes |
| `readmenator/_video.py` | py | utility | 119 | yes |
| `tests/test_gpu.py` | py | testing | 9 | yes |
| `tests/test_soundtrack.py` | py | testing | 51 | yes |
| `tests/test_video.py` | py | testing | 31 | yes |

## Key Symbols

- `_tokens` (function, `readmenator/_embed.py:23`) `def _tokens(text)` - Tokenize scan text into a lowercase term counter.
- `_jaccard` (function, `readmenator/_embed.py:28`) `def _jaccard(left, right)` - Compute Jaccard similarity between two token counters.
- `Embedder` (class, `readmenator/_embed.py:40`) `class Embedder` - Encodes scan-text blobs and answers similarity queries.
- `__init__` (method, `readmenator/_embed.py:43`) `def __init__(self, config)` - Initialise with application configuration.
- `dependencies_available` (method, `readmenator/_embed.py:51`) `def dependencies_available(self)` - Return True when sentence-transformers is importable.
- `encode` (method, `readmenator/_embed.py:59`) `def encode(self, texts)` - Encode texts into L2-normalized vectors when available.
- `near_jaccard` (method, `readmenator/_embed.py:85`) `def near_jaccard(self, query, corpus, top_k)` - Find nearest neighbors with offline Jaccard similarity.
- `cluster_jaccard` (method, `readmenator/_embed.py:109`) `def cluster_jaccard(self, corpus, threshold)` - Group files into similarity clusters with union-find.
- `find` (function, `readmenator/_embed.py:125`) `def find(item)` - Find the union-find root for an item.
- `union` (function, `readmenator/_embed.py:132`) `def union(left, right)` - Merge two union-find sets.
- `project_jaccard` (method, `readmenator/_embed.py:148`) `def project_jaccard(self, corpus)` - Project files to 2D with a deterministic radial layout.
- `cuda_index` (function, `readmenator/_gpu.py:16`) `def cuda_index(device)` - Return the CUDA device index encoded in *device*.
- `torch_device` (function, `readmenator/_gpu.py:33`) `def torch_device(enabled, device)` - Return a torch CUDA device string when enabled and available.
- `cupy_index` (function, `readmenator/_gpu.py:60`) `def cupy_index(enabled, device)` - Return a usable CuPy device index when enabled and available.
- `has_cuda_driver` (function, `readmenator/_gpu.py:84`) `def has_cuda_driver(timeout_s)` - Return True when an NVIDIA driver exposes at least one GPU.
- `nvenc_available` (function, `readmenator/_gpu.py:111`) `def nvenc_available(timeout_s)` - Return True when ffmpeg exposes h264_nvenc and a CUDA GPU exists.
- `video_encoder` (function, `readmenator/_gpu.py:136`) `def video_encoder(choice, gpu_enabled, timeout_s)` - Resolve the mp4 video encoder from Config.
- `encode_args` (function, `readmenator/_gpu.py:156`) `def encode_args(encoder, crf, preset)` - Return the ffmpeg video codec arguments for *encoder*.
- `AudioCue` (class, `readmenator/_soundtrack.py:39`) `class AudioCue` - One timed sound event laid over the music bed.
- `_semitone` (function, `readmenator/_soundtrack.py:53`) `def _semitone(base, offset)` - Return *base* shifted by *offset* equal-tempered semitones.
- `_clamp_pcm` (function, `readmenator/_soundtrack.py:58`) `def _clamp_pcm(value)` - Clamp a sample to the signed 16-bit range.
- `_normalized` (function, `readmenator/_soundtrack.py:63`) `def _normalized(samples)` - Scale samples so the absolute peak is 1.0 (silence stays silent).
- `SoundtrackComposer` (class, `readmenator/_soundtrack.py:71`) `class SoundtrackComposer` - Compose the video score from the scene timeline.
- `__init__` (method, `readmenator/_soundtrack.py:78`) `def __init__(self, config)`
- `beat_seconds` (method, `readmenator/_soundtrack.py:89`) `def beat_seconds(self)` - Exact duration of one beat of the rendered loop, in seconds.
- `stem_weight` (method, `readmenator/_soundtrack.py:93`) `def stem_weight(self, name, level)` - Return how present a stem is (0..1) at one energy level.
- `level` (method, `readmenator/_soundtrack.py:99`) `def level(self, kind)` - Return the music energy (0..1) of a scene kind.
- `cues` (method, `readmenator/_soundtrack.py:105`) `def cues(self, scenes, release_times)` - Derive the timed events from the scene timeline.
- `compose` (method, `readmenator/_soundtrack.py:139`) `def compose(self, scenes, total, release_times)` - Compose the full score and return it as WAV bytes.
- `write` (method, `readmenator/_soundtrack.py:168`) `def write(self, path, scenes, total, release_times)` - Compose the score and write it to *path*.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 11
- Cross-boundary resolved imports (EXTRACTED): 18

## Connections

- [EXTRACTED] depends_on community 0 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_app.py imports readmenator/_video.py.
- [EXTRACTED] depends_on community 2 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_pipeline.py imports readmenator/_embed.py.
- [EXTRACTED] depends_on community 6 <-> 5 (strength 0.9): Extracted import edge crosses communities: readmenator/_video.py imports readmenator/_flowcharts.py.
- [EXTRACTED] depends_on community 6 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/_video.py imports readmenator/_graphlayout.py.
- [EXTRACTED] depends_on community 6 <-> 1 (strength 0.9): Extracted import edge crosses communities: readmenator/_video.py imports readmenator/_models.py.

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- What would break if the most connected file in readmenator: _video changed?
- Should readmenator: _video be split, given cohesion 0.31?

## Sources

- `readmenator/_embed.py`
- `readmenator/_gpu.py`
- `readmenator/_soundtrack.py`
- `readmenator/_video.py`
- `tests/test_gpu.py`
- `tests/test_soundtrack.py`
- `tests/test_video.py`
