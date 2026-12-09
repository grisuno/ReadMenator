"""Contract tests for the gh-driven GitHub Pages publisher."""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path
from typing import Dict, List, Optional

from readmenator._config import Config
from readmenator._pages import PagesPublisher


class _FakeGh:
    """Records gh/git commands and returns scripted stdout per command prefix."""

    def __init__(self, responses: Optional[Dict[str, str]] = None, fail: tuple = ()) -> None:
        self.calls: List[List[str]] = []
        self.responses = responses or {}
        self.fail = fail

    def __call__(self, command, cwd=None, **kwargs) -> subprocess.CompletedProcess:
        self.calls.append(list(command))
        joined = " ".join(command)
        if any(token in joined for token in self.fail):
            return subprocess.CompletedProcess(command, 1, "", "boom")
        out = ""
        for prefix, value in self.responses.items():
            if joined.startswith(prefix):
                out = value
                break
        return subprocess.CompletedProcess(command, 0, out, "")


class TestPagesWorkflow(unittest.TestCase):
    """Contract: the generated Pages workflow is marked and idempotent."""

    def setUp(self) -> None:
        """Create a temporary project."""
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.publisher = PagesPublisher(Config())

    def tearDown(self) -> None:
        """Remove the temporary project."""
        self.tmp.cleanup()

    def test_renders_marked_workflow_for_pages_path(self) -> None:
        """The workflow deploys PAGES_PATH and carries the readmenator markers."""
        text = self.publisher.render_workflow()
        self.assertIn("# readmenator:pages:begin", text)
        self.assertIn("# readmenator:pages:end", text)
        self.assertIn("path: './docs/'", text)
        self.assertIn("actions/deploy-pages@v5", text)
        self.assertIn("workflow_dispatch:", text)

    def test_writes_then_is_idempotent(self) -> None:
        """A second run leaves the workflow file byte-identical."""
        self.assertTrue(self.publisher.ensure_workflow(str(self.root)))
        target = self.publisher.workflow_path(str(self.root))
        before = target.read_bytes()
        self.assertFalse(self.publisher.ensure_workflow(str(self.root)))
        self.assertEqual(before, target.read_bytes())

    def test_never_overwrites_user_owned_workflow(self) -> None:
        """A workflow without the marker belongs to the user."""
        target = self.publisher.workflow_path(str(self.root))
        target.parent.mkdir(parents=True)
        target.write_text("name: Mine\non: push\n", encoding="utf-8")
        self.assertFalse(self.publisher.ensure_workflow(str(self.root)))
        self.assertEqual("name: Mine\non: push\n", target.read_text(encoding="utf-8"))

    def test_refuses_symlinked_workflow(self) -> None:
        """A symlinked target is never written through."""
        outside = self.root / "outside.yml"
        outside.write_text("keep\n", encoding="utf-8")
        target = self.publisher.workflow_path(str(self.root))
        target.parent.mkdir(parents=True)
        target.symlink_to(outside)
        self.assertFalse(self.publisher.ensure_workflow(str(self.root)))
        self.assertEqual("keep\n", outside.read_text(encoding="utf-8"))


class TestPagesSiteFiles(unittest.TestCase):
    """Contract: .nojekyll, robots, 404, sitemap and CNAME are deterministic."""

    def setUp(self) -> None:
        """Create a temporary site."""
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "maps").mkdir()
        (self.root / "index.html").write_text("<html></html>\n", encoding="utf-8")
        (self.root / "maps" / "graph-force.html").write_text("<html></html>\n", encoding="utf-8")
        self.publisher = PagesPublisher(Config())

    def tearDown(self) -> None:
        """Remove the temporary site."""
        self.tmp.cleanup()

    def test_writes_nojekyll_robots_404_and_sorted_sitemap(self) -> None:
        """The sitemap lists every HTML page sorted, under the base URL."""
        written = self.publisher.write_site_files(str(self.root), "https://example.github.io/repo/")
        self.assertIn(".nojekyll", written)
        self.assertIn("robots.txt", written)
        self.assertIn("404.html", written)
        self.assertIn("sitemap.xml", written)
        self.publisher.write_site_files(str(self.root), "https://example.github.io/repo/")
        sitemap = (self.root / "sitemap.xml").read_text(encoding="utf-8")
        locs = [line for line in sitemap.splitlines() if "<loc>" in line]
        self.assertEqual(2, len(locs))
        self.assertIn("https://example.github.io/repo/index.html", locs[0])
        self.assertIn("https://example.github.io/repo/maps/graph-force.html", locs[1])
        self.assertNotIn("404.html", sitemap)
        robots = (self.root / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Sitemap: https://example.github.io/repo/sitemap.xml", robots)

    def test_without_base_url_no_sitemap(self) -> None:
        """No absolute URL means no sitemap and no Sitemap line."""
        written = self.publisher.write_site_files(str(self.root))
        self.assertNotIn("sitemap.xml", written)
        self.assertNotIn("Sitemap:", (self.root / "robots.txt").read_text(encoding="utf-8"))

    def test_keeps_hand_written_404(self) -> None:
        """A 404 without the generator marker is never overwritten."""
        custom = self.root / "404.html"
        custom.write_text("<html>mine</html>\n", encoding="utf-8")
        self.publisher.write_site_files(str(self.root))
        self.assertEqual("<html>mine</html>\n", custom.read_text(encoding="utf-8"))

    def test_domain_writes_cname(self) -> None:
        """A custom domain lands in CNAME."""
        self.publisher.write_site_files(str(self.root), domain="docs.example.com")
        self.assertEqual("docs.example.com\n", (self.root / "CNAME").read_text(encoding="utf-8"))

    def test_404_escapes_project_branding(self) -> None:
        """Branding is escaped at the HTML boundary."""
        config = Config(PROJECT_NAME="<script>", PROJECT_DESCRIPTION="a & b")
        PagesPublisher(config).write_site_files(str(self.root))
        text = (self.root / "404.html").read_text(encoding="utf-8")
        self.assertIn("&lt;script&gt;", text)
        self.assertIn("a &amp; b", text)
        self.assertNotIn("<script>", text)


class TestPagesGh(unittest.TestCase):
    """Contract: gh calls are argument lists with a graceful fallback."""

    def setUp(self) -> None:
        """Create a temporary project with a published site."""
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "index.html").write_text("<html></html>\n", encoding="utf-8")

    def tearDown(self) -> None:
        """Remove the temporary project."""
        self.tmp.cleanup()

    def test_dry_run_touches_nothing(self) -> None:
        """Dry run lists commands without writing files or calling gh."""
        runner = _FakeGh()
        result = PagesPublisher(Config(), runner).publish(str(self.root), dry_run=True)
        self.assertEqual([], runner.calls)
        self.assertFalse((self.root / ".github").exists())
        self.assertTrue(result.commands)
        self.assertIn("Dry run", result.message)

    def test_publish_without_site_asks_for_pages(self) -> None:
        """Missing docs/index.html is reported, never deployed."""
        (self.root / "docs" / "index.html").unlink()
        runner = _FakeGh()
        result = PagesPublisher(Config(), runner).publish(str(self.root))
        self.assertEqual([], runner.calls)
        self.assertIn("readmenator . pages", result.message)

    def test_enable_uses_post_then_put(self) -> None:
        """Pages is created with POST and updated with PUT."""
        config = Config()
        absent = _FakeGh({"gh repo view": "owner/repo\n"}, fail=("repos/owner/repo/pages",))
        first = PagesPublisher(config, absent).enable(str(self.root))
        self.assertFalse(first.enabled)
        self.assertTrue(any("--method POST" in " ".join(call) for call in absent.calls))

        responses = {
            "gh repo view": "owner/repo\n",
            "gh api repos/owner/repo/pages --jq": "https://owner.github.io/repo/\n",
            "gh api repos/owner/repo/pages": '{"html_url": "https://owner.github.io/repo/"}\n',
        }
        present = _FakeGh(responses)
        second = PagesPublisher(config, present).enable(str(self.root))
        self.assertTrue(second.enabled)
        self.assertTrue(any("--method PUT" in " ".join(call) for call in present.calls))

    def test_deploy_triggers_and_watches_latest_run(self) -> None:
        """The workflow is dispatched and its run id watched."""
        runner = _FakeGh({
            "gh repo view": "owner/repo\n",
            "gh run list": "42\n",
        })
        result = PagesPublisher(Config(), runner).deploy(str(self.root), watch=True)
        joined = [" ".join(call) for call in runner.calls]
        self.assertTrue(any(call.startswith("gh workflow run") for call in joined))
        self.assertTrue(any(call == "gh run watch 42 --exit-status" for call in joined))
        self.assertIn("triggered", result.message)

    def test_falls_back_to_origin_when_gh_fails(self) -> None:
        """Without gh, the slug comes from the origin remote."""
        runner = _FakeGh({"git remote get-url": "git@github.com:owner/repo.git\n"}, fail=("gh repo view",))
        slug = PagesPublisher(Config(), runner).repo_slug(str(self.root))
        self.assertEqual("owner/repo", slug)

    def test_missing_gh_reports_actionable_message(self) -> None:
        """No slug and no repo means an actionable message, never a crash."""
        runner = _FakeGh(fail=("gh ", "git "))
        result = PagesPublisher(Config(), runner).enable(str(self.root))
        self.assertFalse(result.enabled)
        self.assertIn("origin remote", result.message)

    def test_commands_are_argument_lists_never_shell(self) -> None:
        """Every recorded command is a list starting with gh or git."""
        runner = _FakeGh({"gh repo view": "owner/repo\n"})
        PagesPublisher(Config(), runner).publish(str(self.root), enable=True)
        for call in runner.calls:
            self.assertIsInstance(call, list)
            self.assertIn(call[0], ("gh", "git"))
