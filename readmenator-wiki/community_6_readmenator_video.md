# readmenator: _video

*Community 6 | 4 files | cohesion 0.24*

## Definition

This community groups 4 file(s) rooted at `readmenator` with dominant language py (cohesion 0.24). Central symbols: `AudioCue`, `Backdrop`, `CinematicVideoRenderer`, `SoundtrackComposer`, `TestSoundtrackContract`, `TestVideoAudioWiringContract`, `TestVideoColdOpenContract`, `TestVideoContract`. Core file: `readmenator/_video.py` (117 symbols). Documented purpose: Procedural synthwave soundtrack for the overview video.  Composes a deterministic stereo score from the scene timeline with the standard library only: a four-st.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `readmenator/_soundtrack.py` | py | utility | 27 | yes |
| `readmenator/_video.py` | py | utility | 117 | yes |
| `tests/test_soundtrack.py` | py | testing | 51 | yes |
| `tests/test_video.py` | py | testing | 31 | yes |

## Key Symbols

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
- `_bed` (method, `readmenator/_soundtrack.py:186`) `def _bed(self, scenes, frames)` - Lay the looped music bed under every scene.
- `_tile` (method, `readmenator/_soundtrack.py:224`) `def _tile(loop, phase, frames)` - Return *frames* stereo frames of *loop* starting at *phase*.
- `_loop` (method, `readmenator/_soundtrack.py:238`) `def _loop(self, level)` - Return the interleaved stereo loop mixed for one energy level.
- `_all_stems` (method, `readmenator/_soundtrack.py:260`) `def _all_stems(self)` - Synthesize every stem once (peak-normalised mono loops).
- `_chords` (method, `readmenator/_soundtrack.py:272`) `def _chords(self)` - Return (root offset, third interval) for every bar of the loop.
- `_pad` (method, `readmenator/_soundtrack.py:277`) `def _pad(self)` - Slow detuned triad per bar with a raised-sine swell.
- `_bass` (method, `readmenator/_soundtrack.py:292`) `def _bass(self)` - Pulsing eighth-note bass on the chord root.
- `_drums` (method, `readmenator/_soundtrack.py:310`) `def _drums(self, noise)` - Four-on-the-floor kick, backbeat snare and offbeat hats for one bar, tiled.
- `_arp` (method, `readmenator/_soundtrack.py:331`) `def _arp(self)` - Sixteenth-note arpeggio over the chord tones with a dotted echo.
- `_event` (method, `readmenator/_soundtrack.py:345`) `def _event(self, cue)` - Synthesize the mono samples of one cue, already gain-scaled.
- `_impact` (method, `readmenator/_soundtrack.py:353`) `def _impact(self, cue)` - Sub drop with a filtered noise burst.
- `_riser` (method, `readmenator/_soundtrack.py:369`) `def _riser(self, cue)` - Rising sweep with swelling noise that ends on the cut.
- `_ping` (method, `readmenator/_soundtrack.py:387`) `def _ping(self, cue)` - Short bell at the cue pitch.
- `_overlay` (method, `readmenator/_soundtrack.py:402`) `def _overlay(self, track, start, samples)` - Add mono *samples* to both channels of *track* from frame *start*.
- `_fade` (method, `readmenator/_soundtrack.py:416`) `def _fade(self, track, frames)` - Apply the master fade in and fade out in place.
- `ease` (function, `readmenator/_video.py:111`) `def ease(x)` - Quintic smootherstep clamped to [0, 1].
- `fmt_int` (function, `readmenator/_video.py:122`) `def fmt_int(n)` - Group thousands with commas.
- `mix` (function, `readmenator/_video.py:127`) `def mix(a, b, t)` - Linear blend of two RGB colors.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 7
- Cross-boundary resolved imports (EXTRACTED): 13

## Connections

- [EXTRACTED] depends_on community 1 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_app.py imports readmenator/_video.py.
- [EXTRACTED] depends_on community 0 <-> 6 (strength 0.9): Extracted import edge crosses communities: readmenator/_pipeline.py imports readmenator/_video.py.
- [EXTRACTED] depends_on community 6 <-> 5 (strength 0.9): Extracted import edge crosses communities: readmenator/_video.py imports readmenator/_flowcharts.py.
- [EXTRACTED] depends_on community 6 <-> 3 (strength 0.9): Extracted import edge crosses communities: readmenator/_video.py imports readmenator/_graphlayout.py.
- [EXTRACTED] depends_on community 6 <-> 2 (strength 0.9): Extracted import edge crosses communities: readmenator/_video.py imports readmenator/_models.py.

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- What would break if the most connected file in readmenator: _video changed?
- Should readmenator: _video be split, given cohesion 0.24?

## Sources

- `readmenator/_soundtrack.py`
- `readmenator/_video.py`
- `tests/test_soundtrack.py`
- `tests/test_video.py`
