"""Optional GPU detection for layout, embeddings and video encoding.

The core stays dependency-free: every probe imports CuPy, torch or invokes
ffmpeg lazily and returns a CPU fallback whenever a GPU backend is absent
or disabled in Config.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from typing import List, Optional


def cuda_index(device: str) -> int:
    """Return the CUDA device index encoded in *device*.

    Args:
        device: Device selector such as ``auto``, ``cuda`` or ``cuda:1``.

    Returns:
        Non-negative device index; 0 when none is encoded.
    """
    if ":" not in device:
        return 0
    try:
        return max(0, int(device.rsplit(":", 1)[1]))
    except ValueError:
        return 0


def torch_device(enabled: bool, device: str) -> Optional[str]:
    """Return a torch CUDA device string when enabled and available.

    Args:
        enabled: Master GPU switch from Config.
        device: Device selector from Config.

    Returns:
        ``cuda:N`` when torch sees at least one GPU, otherwise None.
    """
    if not enabled or device.strip().lower() == "cpu":
        return None
    try:
        import torch
    except Exception:
        return None
    try:
        if not torch.cuda.is_available():
            return None
        index = cuda_index(device)
        if index >= torch.cuda.device_count():
            index = 0
        return f"cuda:{index}"
    except Exception:
        return None


def cupy_index(enabled: bool, device: str) -> Optional[int]:
    """Return a usable CuPy device index when enabled and available.

    Args:
        enabled: Master GPU switch from Config.
        device: Device selector from Config.

    Returns:
        CUDA device index when CuPy reports a GPU, otherwise None.
    """
    if not enabled or device.strip().lower() == "cpu":
        return None
    try:
        import cupy as cp

        count = int(cp.cuda.runtime.getDeviceCount())
    except Exception:
        return None
    if count <= 0:
        return None
    index = cuda_index(device)
    return index if index < count else 0


def has_cuda_driver(timeout_s: int) -> bool:
    """Return True when an NVIDIA driver exposes at least one GPU.

    Args:
        timeout_s: Upper bound for the nvidia-smi probe.

    Returns:
        True when the driver reports a GPU or its device nodes exist.
    """
    smi = shutil.which("nvidia-smi")
    if smi is not None:
        try:
            done = subprocess.run(
                [smi, "-L"],
                capture_output=True,
                timeout=max(1, timeout_s),
            )
            if done.returncode == 0 and b"GPU" in done.stdout:
                return True
        except (OSError, subprocess.SubprocessError):
            pass
    return any(
        os.path.exists(path)
        for path in ("/dev/nvidia0", "/proc/driver/nvidia/version")
    )


def nvenc_available(timeout_s: int) -> bool:
    """Return True when ffmpeg exposes h264_nvenc and a CUDA GPU exists.

    Args:
        timeout_s: Upper bound for the driver and encoder probes.

    Returns:
        True when NVENC H.264 encoding can be attempted.
    """
    if shutil.which("ffmpeg") is None:
        return False
    if not has_cuda_driver(timeout_s):
        return False
    try:
        done = subprocess.run(
            ["ffmpeg", "-hide_banner", "-encoders"],
            capture_output=True,
            timeout=max(1, timeout_s),
        )
    except (OSError, subprocess.SubprocessError):
        return False
    output = done.stdout + done.stderr
    return done.returncode == 0 and b"h264_nvenc" in output


def video_encoder(choice: str, gpu_enabled: bool, timeout_s: int) -> str:
    """Resolve the mp4 video encoder from Config.

    Args:
        choice: Requested encoder: ``auto``, ``nvenc`` or ``libx264``.
        gpu_enabled: Master GPU switch from Config.
        timeout_s: Upper bound for the NVENC probe.

    Returns:
        ``h264_nvenc`` when available and allowed, otherwise ``libx264``.
    """
    normalized = (choice or "auto").strip().lower()
    if normalized in ("libx264", "cpu", "none", "off"):
        return "libx264"
    if normalized in ("auto", "nvenc", "h264_nvenc"):
        if gpu_enabled and nvenc_available(timeout_s):
            return "h264_nvenc"
    return "libx264"


def encode_args(encoder: str, crf: str, preset: str) -> List[str]:
    """Return the ffmpeg video codec arguments for *encoder*.

    Args:
        encoder: Resolved encoder name.
        crf: Quality value for libx264 (``-crf``) or NVENC (``-cq``).
        preset: NVENC preset name; ignored by libx264.

    Returns:
        Codec argument list without the output path.
    """
    if encoder == "h264_nvenc":
        return [
            "-c:v", "h264_nvenc", "-preset", preset, "-tune", "hq",
            "-rc", "vbr", "-cq", str(crf), "-b:v", "0", "-pix_fmt", "yuv420p",
        ]
    return ["-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p"]
