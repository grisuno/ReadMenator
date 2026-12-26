import io
import tempfile
import time
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from readmenator._app import readmenatorApplication
from readmenator._config import Config
from readmenator._pipeline import AnalyzerFactory, DeepAnalysisRunner
from readmenator._progress import ProgressReporter, format_duration
from readmenator._scanner import PolyglotScanner


class _TtyStream(io.StringIO):
    def isatty(self) -> bool:
        return True


class TestProgressReporterContract(unittest.TestCase):
    def setUp(self) -> None:
        self.config = replace(
            Config(),
            PROGRESS_MIN_INTERVAL=0.0,
            PROGRESS_LINE_WIDTH=100,
            PROGRESS_HEARTBEAT_INTERVAL=0.0,
        )
        self.stream = io.StringIO()

    def test_format_duration_formats_minutes_and_hours(self) -> None:
        self.assertEqual(format_duration(0), "00:00")
        self.assertEqual(format_duration(65), "01:05")
        self.assertEqual(format_duration(3661), "1:01:01")

    def test_progress_reporter_starts_at_zero(self) -> None:
        with ProgressReporter(self.config, self.stream) as reporter:
            reporter.scan_total(100)
        output = self.stream.getvalue()
        self.assertIn("[----------------------------]   0% | Starting", output)
        self.assertIn("[----------------------------]   0% | Scan 0/100", output)
        self.assertIn("100% | Done", output.strip().splitlines()[-1])

    def test_progress_reporter_scan_progress_advances_by_processed_files(self) -> None:
        reporter = ProgressReporter(self.config, self.stream)
        reporter.start()
        reporter.scan_total(200)
        reporter.scan_progress(100, 10, 200)
        reporter.scan_progress(200, 20, 200)
        lines = self.stream.getvalue().strip().splitlines()
        self.assertIn("15% | Scan 100/200 (10 parsed)", lines[-2])
        self.assertIn("30% | Scan 200/200 (20 parsed)", lines[-1])

    def test_progress_reporter_set_stage_uses_weighted_stages(self) -> None:
        reporter = ProgressReporter(self.config, self.stream)
        reporter.start()
        reporter.set_stage("Resolve")
        reporter.set_stage("Analyze")
        reporter.set_stage("Deep analysis")
        reporter.set_stage("Outputs")
        reporter.advance("Outputs", 0.5, "Outputs: GraphRAG")
        lines = self.stream.getvalue().strip().splitlines()
        self.assertIn("30% | Resolve", lines[-5])
        self.assertIn("33% | Analyze", lines[-4])
        self.assertIn("38% | Deep analysis", lines[-3])
        self.assertIn("60% | Outputs", lines[-2])
        self.assertIn("80% | Outputs: GraphRAG", lines[-1])

    def test_progress_reporter_finish_renders_100_percent_without_eta(self) -> None:
        reporter = ProgressReporter(self.config, self.stream)
        reporter.start()
        reporter.scan_total(10)
        reporter.finish()
        last_line = self.stream.getvalue().strip().splitlines()[-1]
        self.assertIn("[############################] 100% | Done", last_line)
        self.assertNotIn("ETA", last_line)

    def test_progress_reporter_eta_projects_and_decreases(self) -> None:
        reporter = ProgressReporter(self.config, self.stream)
        reporter.start()
        reporter._start = time.monotonic() - 10.0
        reporter.set_stage("Analyze")
        first = reporter._eta
        reporter.set_stage("Outputs", 0.5)
        second = reporter._eta
        self.assertIsNotNone(first)
        self.assertIsNotNone(second)
        self.assertGreater(first, second)
        self.assertIn("ETA ~", self.stream.getvalue())

    def test_progress_reporter_close_ends_line_without_claiming_done(self) -> None:
        tty_stream = _TtyStream()
        reporter = ProgressReporter(self.config, tty_stream)
        reporter.start()
        reporter.scan_total(10)
        with self.assertRaises(RuntimeError):
            with reporter:
                raise RuntimeError("boom")
        output = tty_stream.getvalue()
        self.assertIn("\r", output)
        self.assertTrue(output.endswith("\n"))
        self.assertNotIn("100%", output)

    def test_progress_reporter_non_tty_omits_carriage_return(self) -> None:
        reporter = ProgressReporter(self.config, self.stream)
        reporter.start()
        reporter.finish()
        self.assertNotIn("\r", self.stream.getvalue())

    def test_progress_reporter_disabled_emits_nothing(self) -> None:
        config = replace(self.config, PROGRESS_ENABLED=False)
        with ProgressReporter(config, self.stream) as reporter:
            reporter.scan_total(10)
            reporter.scan_progress(10, 10, 10)
        self.assertEqual(self.stream.getvalue(), "")

    def test_progress_reporter_heartbeat_renders_live_activity(self) -> None:
        config = replace(
            self.config,
            PROGRESS_MIN_INTERVAL=1.0,
            PROGRESS_HEARTBEAT_INTERVAL=0.02,
        )
        reporter = ProgressReporter(config, self.stream)
        reporter.start()
        reporter.set_stage("Outputs", detail="Outputs: knowledge base")
        time.sleep(0.11)
        reporter.finish()
        lines = [line.strip() for line in self.stream.getvalue().splitlines() if "Outputs: knowledge base" in line]
        spinners = {line[0] for line in lines}
        self.assertGreaterEqual(len(lines), 3)
        self.assertGreaterEqual(len(spinners), 2)
        self.assertIsNone(reporter._thread)

    def test_progress_reporter_heartbeat_stops_on_error(self) -> None:
        config = replace(self.config, PROGRESS_HEARTBEAT_INTERVAL=0.02)
        reporter = ProgressReporter(config, self.stream)
        with self.assertRaises(ValueError):
            with reporter:
                raise ValueError("interrupted")
        self.assertIsNone(reporter._thread)
        self.assertFalse(reporter._active)


class TestDeepAnalysisProgressContract(unittest.TestCase):
    def test_deep_analysis_runner_reports_named_substeps(self) -> None:
        config = replace(Config(), PROGRESS_MIN_INTERVAL=0.0, PROGRESS_HEARTBEAT_INTERVAL=0.0)
        stream = io.StringIO()
        reporter = ProgressReporter(config, stream)
        reporter.start()
        reporter.set_stage("Deep analysis")
        DeepAnalysisRunner(AnalyzerFactory(config)).run([], [], None, {}, {}, reporter)
        reporter.finish()
        output = stream.getvalue()
        self.assertIn("Deep analysis: taint", output)
        self.assertIn("Deep analysis: concepts", output)


class TestScannerProgressContract(unittest.TestCase):
    def setUp(self) -> None:
        self.config = replace(Config(), PROGRESS_MIN_INTERVAL=0.0, PROGRESS_HEARTBEAT_INTERVAL=0.0)
        self.stream = io.StringIO()
        self.temp_dir = Path(tempfile.mkdtemp())

    def tearDown(self) -> None:
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_scanner_reports_progress_over_scanned_and_skipped_files(self) -> None:
        (self.temp_dir / "a.py").write_text("def a(): pass\n", encoding="utf-8")
        (self.temp_dir / "b.txt").write_text("plain text\n", encoding="utf-8")
        reporter = ProgressReporter(self.config, self.stream)
        reporter.start()
        nodes, _, _ = PolyglotScanner(self.config).scan_with_content(self.temp_dir, reporter)
        reporter.finish()
        self.assertEqual(len(nodes), 1)
        output = self.stream.getvalue()
        self.assertIn("Scan 2/2 (1 parsed)", output)
        self.assertIn("100% | Done", output.strip().splitlines()[-1])

    def test_scanner_keeps_batch_logging_without_reporter(self) -> None:
        for index in range(self.config.PROGRESS_REPORT_BATCH):
            (self.temp_dir / f"f{index}.py").write_text("x = 1\n", encoding="utf-8")
        with patch("readmenator._scanner.logger") as mock_logger:
            PolyglotScanner(self.config).scan(self.temp_dir)
        mock_logger.info.assert_any_call("Scanned %d files...", self.config.PROGRESS_REPORT_BATCH)


class TestRebuildProgressContract(unittest.TestCase):
    def setUp(self) -> None:
        self.config = replace(Config(), PROGRESS_MIN_INTERVAL=0.0)
        self.stream = io.StringIO()
        self.reporter = ProgressReporter(self.config, self.stream)

    def test_rebuild_passes_reporter_and_finishes_at_100_percent(self) -> None:
        with patch("readmenator._app.ProgressReporter", return_value=self.reporter):
            with patch.object(readmenatorApplication, "run") as mock_run:
                readmenatorApplication(self.config).rebuild(".")
        mock_run.assert_called_once()
        self.assertIs(mock_run.call_args.kwargs["progress"], self.reporter)
        self.assertIn("100% | Done", self.stream.getvalue().strip().splitlines()[-1])
