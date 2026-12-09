"""Contract tests for the documentation quality checker and DOCS.json manifest."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from readmenator._config import Config
from readmenator._docscheck import DocsQualityChecker


class TestDocsCheckLinks(unittest.TestCase):
    """Contract: relative links and anchors are validated, code fences ignored."""

    def setUp(self) -> None:
        """Create a temporary project with one handbook page."""
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "handbook").mkdir()
        self.checker = DocsQualityChecker(Config())

    def tearDown(self) -> None:
        """Remove the temporary project."""
        self.tmp.cleanup()

    def _codes(self, text: str) -> list:
        """Write one handbook page and return the finding codes."""
        (self.root / "handbook" / "guide.md").write_text(text, encoding="utf-8")
        return [issue.code for issue in self.checker.check(str(self.root), include_generated=False)]

    def test_existing_relative_link_passes(self) -> None:
        """A link to an existing sibling document is clean."""
        (self.root / "handbook" / "other.md").write_text("# Other\n", encoding="utf-8")
        self.assertEqual([], self._codes("[other](other.md)\n"))

    def test_broken_relative_link_is_error(self) -> None:
        """A missing target reports DOCX001."""
        self.assertIn("DOCX001", self._codes("[gone](missing.md)\n"))

    def test_external_and_anchor_only_links_ignored(self) -> None:
        """http(s), mailto, and #anchor-only links are not file checks."""
        self.assertEqual([], self._codes(
            "[a](https://example.com/x) [b](mailto:x@y.z) [c](#local)\n\n## Local\n"
        ))

    def test_missing_anchor_warns(self) -> None:
        """An existing file with an unknown anchor reports DOCX002."""
        (self.root / "handbook" / "other.md").write_text("## Real Heading\n", encoding="utf-8")
        codes = self._codes("[ok](other.md#real-heading) [bad](other.md#nope)\n")
        self.assertIn("DOCX002", codes)

    def test_links_inside_code_fences_ignored(self) -> None:
        """Fenced examples never produce link findings."""
        self.assertEqual([], self._codes("```\n[gone](missing.md)\n```\n"))

    def test_placeholder_leftover_is_error(self) -> None:
        """Unrendered template tokens report DOCX006."""
        self.assertIn("DOCX006", self._codes("value: {{ title }}\n"))

    def test_oversized_document_warns(self) -> None:
        """More lines than the budget reports DOCX005."""
        checker = DocsQualityChecker(Config(DOCS_CHECK_MAX_LINES=3))
        (self.root / "handbook" / "guide.md").write_text("a\nb\nc\nd\n", encoding="utf-8")
        codes = [issue.code for issue in checker.check(str(self.root), include_generated=False)]
        self.assertIn("DOCX005", codes)

    def test_site_mirror_is_opt_in(self) -> None:
        """The derived site mirror is skipped unless include_site is requested."""
        mirror = self.root / Config().DIAGRAM_PAGES_DIR / Config().SITE_DOCS_SUBDIR
        mirror.mkdir(parents=True)
        (mirror / "copy.md").write_text("[gone](missing.md)\n", encoding="utf-8")
        default_codes = [i.code for i in self.checker.check(str(self.root), include_generated=False)]
        self.assertNotIn("DOCX001", default_codes)
        site_codes = [i.code for i in self.checker.check(
            str(self.root), include_generated=False, include_site=True)]
        self.assertIn("DOCX001", site_codes)

    def test_generated_folder_readme_is_skipped(self) -> None:
        """Generated folder READMEs are owned boilerplate, not checked."""
        target = self.root / "handbook" / "README.md"
        target.write_text(Config().FOLDER_README_MARKER + "\n[gone](missing.md)\n", encoding="utf-8")
        codes = [issue.code for issue in self.checker.check(str(self.root), include_generated=False)]
        self.assertEqual([], codes)


class TestDocsManifest(unittest.TestCase):
    """Contract: DOCS.json is deterministic and describes the corpus."""

    def setUp(self) -> None:
        """Create a temporary project."""
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "handbook").mkdir()
        (self.root / "handbook" / "a.md").write_text("# Alpha\n\ntext\n", encoding="utf-8")
        self.checker = DocsQualityChecker(Config())

    def tearDown(self) -> None:
        """Remove the temporary project."""
        self.tmp.cleanup()

    def test_manifest_records_hash_lines_and_tokens(self) -> None:
        """Each record carries a stable sha256 and approximate token count."""
        manifest = self.checker.build_manifest(str(self.root))
        record = next(f for f in manifest.files if f["path"] == "handbook/a.md")
        self.assertEqual("Alpha", record["title"])
        self.assertEqual(3, record["lines"])
        self.assertEqual(64, len(str(record["sha256"])))
        self.assertGreater(int(record["approx_tokens"]), 0)

    def test_manifest_is_deterministic_and_written(self) -> None:
        """Two runs produce byte-identical JSON in the agent directory."""
        first = self.checker.build_manifest(str(self.root)).to_dict()
        second = self.checker.build_manifest(str(self.root)).to_dict()
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))
        target = self.checker.write_manifest(str(self.root))
        self.assertEqual(
            json.dumps(first, indent=2, sort_keys=True) + "\n",
            target.read_text(encoding="utf-8"),
        )

    def test_search_returns_limited_sorted_hits(self) -> None:
        """Search is case-insensitive and respects the limit."""
        (self.root / "handbook" / "b.md").write_text("# Beta\n\nAlpha again\n", encoding="utf-8")
        hits = self.checker.search(str(self.root), "alpha", limit=1)
        self.assertEqual(1, len(hits))
        self.assertEqual("handbook/a.md", hits[0][0])


class TestDocsCheckLlms(unittest.TestCase):
    """Contract: llms.txt entries resolve and published docs are listed."""

    def setUp(self) -> None:
        """Create a temporary site with llms.txt and one published doc."""
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.config = Config()
        site = self.root / self.config.DIAGRAM_PAGES_DIR
        (site / self.config.SITE_DOCS_SUBDIR).mkdir(parents=True)
        (site / self.config.SITE_DOCS_SUBDIR / "listed.md").write_text("# L\n", encoding="utf-8")
        (site / self.config.SITE_DOCS_SUBDIR / "orphan.md").write_text("# O\n", encoding="utf-8")
        (site / self.config.SITE_LLMS_TXT_FILENAME).write_text(
            "# Site\n\n- [listed](md/listed.md)\n- [gone](md/gone.md)\n", encoding="utf-8"
        )
        self.checker = DocsQualityChecker(self.config)

    def tearDown(self) -> None:
        """Remove the temporary site."""
        self.tmp.cleanup()

    def test_missing_target_is_error_and_unlisted_is_info(self) -> None:
        """Broken llms entries are errors; orphans are informational."""
        issues = self.checker.check(str(self.root), include_generated=False)
        codes = {(issue.code, issue.path) for issue in issues}
        self.assertIn(("DOCX004", "docs/llms.txt"), codes)
        self.assertTrue(any(code == "DOCX007" and "orphan.md" in path for code, path in codes))

    def test_stale_manifest_warns(self) -> None:
        """A recorded commit different from HEAD reports DOCX003."""
        agent = self.root / self.config.AGENT_OUTPUT_DIR
        agent.mkdir()
        (agent / "MANIFEST.json").write_text(json.dumps({"git_commit": "a" * 40}), encoding="utf-8")
        git = self.root / ".git"
        (git / "refs" / "heads").mkdir(parents=True)
        (git / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
        (git / "refs" / "heads" / "main").write_text("b" * 40 + "\n", encoding="utf-8")
        codes = [issue.code for issue in self.checker.check(str(self.root), include_generated=False)]
        self.assertIn("DOCX003", codes)
