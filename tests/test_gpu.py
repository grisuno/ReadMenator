"""Contract tests for optional GPU detection, layout and video encoder selection."""

from __future__ import annotations

import math
import tempfile
import unittest

from readmenator._config import Config
from readmenator._gpu import (
    cuda_index,
    cupy_index,
    encode_args,
    has_cuda_driver,
    nvenc_available,
    torch_device,
    video_encoder,
)
from readmenator._graphlayout import ForceAtlas2Settings, forceatlas2_frames
from readmenator._video import CinematicVideoRenderer


class TestGpuContract(unittest.TestCase):
    """Contract: GPU probes stay optional and every path falls back to CPU."""

    def test_gpu_device_parsing(self) -> None:
        """Device indices parse from auto, cuda and cuda:N selectors."""
        self.assertEqual(cuda_index("auto"), 0)
        self.assertEqual(cuda_index("cuda"), 0)
        self.assertEqual(cuda_index("cuda:1"), 1)
        self.assertEqual(cuda_index("cuda:nope"), 0)

    def test_gpu_disabled_never_selects_device(self) -> None:
        """A disabled GPU switch returns no torch or CuPy device."""
        self.assertIsNone(torch_device(False, "auto"))
        self.assertIsNone(torch_device(True, "cpu"))
        self.assertIsNone(cupy_index(False, "auto"))
        self.assertIsNone(cupy_index(True, "cpu"))

    def test_nvenc_probe_returns_boolean(self) -> None:
        """Driver and NVENC probes never raise and return booleans."""
        self.assertIsInstance(has_cuda_driver(2), bool)
        self.assertIsInstance(nvenc_available(2), bool)

    def test_video_encoder_resolution(self) -> None:
        """libx264 and disabled GPU always resolve to the CPU encoder."""
        self.assertEqual(video_encoder("libx264", True, 2), "libx264")
        self.assertEqual(video_encoder("cpu", True, 2), "libx264")
        self.assertEqual(video_encoder("auto", False, 2), "libx264")
        self.assertIn(video_encoder("auto", True, 2), ("libx264", "h264_nvenc"))

    def test_encode_args_per_encoder(self) -> None:
        """libx264 uses -crf and NVENC uses -cq with its preset."""
        cpu = encode_args("libx264", "20", "p4")
        gpu = encode_args("h264_nvenc", "20", "p4")
        self.assertIn("-crf", cpu)
        self.assertNotIn("-cq", cpu)
        self.assertIn("-cq", gpu)
        self.assertIn("h264_nvenc", gpu)
        self.assertIn("p4", gpu)
        self.assertIn("yuv420p", cpu)
        self.assertIn("yuv420p", gpu)

    def test_gpu_config_defaults(self) -> None:
        """New GPU and encoder tuneables live in Config."""
        config = Config()
        self.assertTrue(config.GPU_ENABLED)
        self.assertEqual(config.GPU_DEVICE, "auto")
        self.assertEqual(config.GPU_PROBE_TIMEOUT_S, 10)
        self.assertEqual(config.GPU_LAYOUT_MIN_NODES, 200)
        self.assertEqual(config.EMBED_BATCH_SIZE, 32)
        self.assertEqual(config.VIDEO_ENCODER, "auto")
        self.assertEqual(config.VIDEO_NVENC_PRESET, "p4")

    def test_layout_gpu_request_falls_back(self) -> None:
        """A GPU-enabled layout still yields finite coordinates without GPUs."""
        ids = [f"n{i}" for i in range(6)]
        edges = [(f"n{i}", f"n{i + 1}") for i in range(5)]
        settings = ForceAtlas2Settings(
            iterations=20, snapshots=3, use_gpu=True, device="auto", gpu_min_nodes=1,
        )
        frames = forceatlas2_frames(ids, edges, settings)
        self.assertEqual(len(frames), 3)
        self.assertEqual(set(frames[-1]), set(ids))
        for x, y in frames[-1].values():
            self.assertTrue(math.isfinite(x) and math.isfinite(y))

    def test_command_selects_requested_encoder(self) -> None:
        """_encode_command emits NVENC flags when that encoder is passed."""
        config = Config(VIDEO_AUDIO_ENABLED=False, VIDEO_CHAPTERS_ENABLED=False)
        renderer = CinematicVideoRenderer(config)
        with tempfile.TemporaryDirectory() as workdir:
            cpu = renderer._encode_command({}, [], 1.0, "out.mp4", workdir, "libx264")
            gpu = renderer._encode_command({}, [], 1.0, "out.mp4", workdir, "h264_nvenc")
        self.assertIn("libx264", cpu)
        self.assertIn("-crf", cpu)
        self.assertIn("h264_nvenc", gpu)
        self.assertIn("-cq", gpu)
        self.assertIn("p4", gpu)
        self.assertEqual(cpu[0], "ffmpeg")
        self.assertEqual(gpu[-1], "out.mp4")


if __name__ == "__main__":
    unittest.main()
