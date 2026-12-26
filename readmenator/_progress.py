"""Single-line progress bar with percentage, elapsed time, and projected ETA."""

from __future__ import annotations

import logging
import sys
import threading
import time
from typing import List, Optional, TextIO, Tuple

from readmenator._config import Config

logger = logging.getLogger(__name__)


def format_duration(seconds: float) -> str:
    """Format a duration in seconds as ``MM:SS`` or ``H:MM:SS``.

    Args:
        seconds: Non-negative duration in seconds.

    Returns:
        Human-readable duration string.
    """
    total = max(0, int(seconds))
    hours, remainder = divmod(total, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


class ProgressHandler(logging.StreamHandler):
    """Render progress records in place on a TTY and as plain lines otherwise."""

    def emit(self, record: logging.LogRecord) -> None:
        """Write a progress record, preserving normal logging for other records."""
        if not getattr(record, "progress_line", False):
            super().emit(record)
            return
        message = self.format(record)
        width = getattr(record, "progress_width", 0)
        line = message.ljust(width) if width else message
        in_place = bool(getattr(self.stream, "isatty", lambda: False)())
        final = getattr(record, "progress_final", False)
        if in_place:
            self.stream.write("\r" + line + ("\n" if final else ""))
        else:
            self.stream.write(line + "\n")
        self.flush()


class ProgressReporter:
    """Track weighted build stages and emit a 0-100% progress bar via logging.

    Each stage owns a share of the total bar; the scan stage additionally
    tracks processed files so the bar advances smoothly over large trees.
    The remaining time is projected from the overall progress rate and
    smoothed with an exponential moving average.
    """

    def __init__(self, config: Config, stream: Optional[TextIO] = None) -> None:
        """Initialise the reporter from configuration.

        Args:
            config: Settings carrying stage weights and bar options.
            stream: Optional output stream (defaults to stdout).
        """
        self._config = config
        self._stream = stream or sys.stdout
        self._stages: List[Tuple[str, float]] = list(config.PROGRESS_STAGES)
        self._fractions: List[float] = [0.0 for _ in self._stages]
        self._stage_index = 0
        self._start = 0.0
        self._last_emit = 0.0
        self._eta: Optional[float] = None
        self._detail = "Starting"
        self._handler: Optional[ProgressHandler] = None
        self._previous_propagate = True
        self._previous_level = logging.NOTSET
        self._active = False
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._frame = 0

    def __enter__(self) -> ProgressReporter:
        """Start reporting and return this reporter."""
        self.start()
        return self

    def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
        """Finish on success or terminate the current line on failure."""
        if exc_type is None:
            self.finish()
        else:
            self.close()

    def _attach(self) -> None:
        """Install the in-place logging handler on this module's logger."""
        if self._active:
            return
        self._handler = ProgressHandler(self._stream)
        self._handler.setFormatter(logging.Formatter("%(message)s"))
        self._previous_propagate = logger.propagate
        self._previous_level = logger.level
        logger.addHandler(self._handler)
        logger.propagate = False
        logger.setLevel(logging.INFO)
        self._active = True

    def _detach(self) -> None:
        """Remove the progress handler and restore logger propagation."""
        if not self._active:
            return
        if self._handler is not None:
            logger.removeHandler(self._handler)
            self._handler = None
        logger.propagate = self._previous_propagate
        logger.setLevel(self._previous_level)
        self._active = False

    def start(self) -> None:
        """Begin the run and render the initial 0% bar."""
        if self._active:
            return
        if not self._config.PROGRESS_ENABLED:
            self._active = True
            return
        self._attach()
        self._start = time.monotonic()
        self._last_emit = self._start
        self._emit(final=False, force=True)
        interval = self._config.PROGRESS_HEARTBEAT_INTERVAL
        if interval > 0:
            self._stop.clear()
            self._thread = threading.Thread(
                target=self._heartbeat, daemon=True, name="readmenator-progress"
            )
            self._thread.start()

    def _heartbeat(self) -> None:
        """Re-render the bar periodically so long steps show live activity."""
        interval = self._config.PROGRESS_HEARTBEAT_INTERVAL
        while not self._stop.wait(interval):
            self._frame += 1
            self._emit(force=True)

    def _stop_heartbeat(self) -> None:
        """Stop the heartbeat thread with a bounded join."""
        self._stop.set()
        thread = self._thread
        if thread is not None and thread.is_alive():
            thread.join(timeout=min(2.0, self._config.PROGRESS_HEARTBEAT_INTERVAL + 0.5))
        self._thread = None

    def _overall_fraction(self) -> float:
        """Return the weighted completion ratio across all stages."""
        total_weight = sum(weight for _, weight in self._stages) or 1.0
        return sum(
            fraction * weight
            for fraction, (_, weight) in zip(self._fractions, self._stages)
        ) / total_weight

    def _eta_seconds(self, elapsed: float, fraction: float) -> Optional[float]:
        """Project remaining seconds from the current overall rate."""
        if fraction < self._config.PROGRESS_ETA_MIN_FRACTION or elapsed <= 0:
            return None
        raw = (1.0 - fraction) * elapsed / fraction
        alpha = self._config.PROGRESS_ETA_SMOOTHING
        self._eta = raw if self._eta is None else alpha * raw + (1.0 - alpha) * self._eta
        return self._eta

    def _render(self, final: bool = False) -> str:
        """Build the single-line bar with percent, stage, elapsed, and ETA."""
        fraction = 1.0 if final else self._overall_fraction()
        percent = max(0, min(100, int(fraction * 100 + 1e-9)))
        width = self._config.PROGRESS_BAR_WIDTH
        filled = int(width * fraction)
        bar = "#" * filled + "-" * (width - filled)
        elapsed = time.monotonic() - self._start if self._start else 0.0
        frames = self._config.PROGRESS_SPINNER_FRAMES
        spinner = frames[self._frame % len(frames)] if (frames and not final) else ""
        prefix = f"{spinner} " if spinner else ""
        parts = [f"{prefix}[{bar}] {percent:3d}%", self._detail, f"elapsed {format_duration(elapsed)}"]
        if not final and self._start:
            eta = self._eta_seconds(elapsed, fraction)
            if eta is not None:
                parts.append(f"ETA ~{format_duration(eta)}" if eta >= 1 else "ETA <1s")
        return " | ".join(parts)

    def _emit(self, final: bool = False, force: bool = False) -> None:
        """Log the current bar, throttled unless forced or on a stage change."""
        if not self._config.PROGRESS_ENABLED or not self._active:
            return
        now = time.monotonic()
        if not force and now - self._last_emit < self._config.PROGRESS_MIN_INTERVAL:
            return
        self._last_emit = now
        logger.info(
            "%s",
            self._render(final=final),
            extra={
                "progress_line": True,
                "progress_final": final,
                "progress_width": self._config.PROGRESS_LINE_WIDTH,
            },
        )

    def scan_total(self, total: int) -> None:
        """Record the number of candidate files before the scan loop."""
        self._detail = f"Scan 0/{total}"
        self._emit(force=True)

    def scan_progress(self, processed: int, scanned: int, total: int) -> None:
        """Advance the scan stage with the number of processed files.

        Args:
            processed: Files visited so far (scanned and skipped).
            scanned: Files successfully parsed so far.
            total: Total candidate files to visit.
        """
        if total <= 0:
            return
        fraction = min(1.0, processed / total)
        self._fractions[0] = fraction
        self._detail = f"Scan {processed}/{total} ({scanned} parsed)"
        self._emit()

    def set_stage(
        self, name: str, fraction: float = 0.0, detail: Optional[str] = None
    ) -> None:
        """Mark all earlier stages complete and activate *name*.

        Args:
            name: Label of the stage to activate.
            fraction: Initial completion of the activated stage.
            detail: Optional activity label shown on the bar.
        """
        names = [stage_name for stage_name, _ in self._stages]
        if name not in names:
            return
        index = names.index(name)
        if index > self._stage_index:
            for previous in range(self._stage_index, index):
                self._fractions[previous] = 1.0
            self._stage_index = index
        self._fractions[index] = max(self._fractions[index], min(1.0, max(0.0, fraction)))
        self._detail = detail or name
        self._emit(force=True)

    def advance(
        self, name: str, fraction: float, detail: Optional[str] = None
    ) -> None:
        """Advance the completion of *name* without changing the active stage.

        Args:
            name: Label of a stage.
            fraction: Completion ratio within that stage (0.0 to 1.0).
            detail: Optional activity label shown on the bar.
        """
        names = [stage_name for stage_name, _ in self._stages]
        if name not in names:
            return
        index = names.index(name)
        previous = self._fractions[index]
        self._fractions[index] = max(previous, min(1.0, max(0.0, fraction)))
        if detail is not None:
            self._detail = detail
            self._emit(force=True)
        elif self._fractions[index] > previous:
            self._emit()

    def finish(self) -> None:
        """Render the final 100% bar and detach the handler."""
        if not self._config.PROGRESS_ENABLED:
            self._detach()
            return
        if not self._active:
            self.start()
        self._stop_heartbeat()
        self._fractions = [1.0 for _ in self._stages]
        self._detail = "Done"
        self._emit(final=True, force=True)
        self._detach()

    def close(self) -> None:
        """Terminate the in-place line on an interrupted run."""
        self._stop_heartbeat()
        if self._active and self._config.PROGRESS_ENABLED:
            if bool(getattr(self._stream, "isatty", lambda: False)()):
                self._stream.write("\n")
                self._stream.flush()
        self._detach()
