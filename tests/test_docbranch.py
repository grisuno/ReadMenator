"""Contract tests for the docs branch publisher and linguist gitattributes."""

from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from typing import List

from readmenator._app import readmenatorApplication
from readmenator._config import Config
from readmenator._docbranch import DocsBranchPublisher
from readmenator._docmigrate import DocsMigrator
from readmenator._pages import PagesPublisher


class _FakeRunner:
    """Records git commands and accepts every push-stage call."""

    def __init__(self, origin: str = "https://github.com/owner/repo.git") -> None:
        self.calls: List[List[str]] = []
        self.origin = origin

    def __call__(self, command, cwd=None, **kwargs) -> subprocess.CompletedProcess:
        self.calls.append(list(command))
        out, code = "", 0
        if command[:3] == ["git", "remote", "get-url"]:
            out, code = (self.origin + "\n", 0) if self.origin else ("", 1)
        return subprocess.CompletedProcess(command, code, out, "")


def _site(root: Path, config: Config) -> None:
    """Minimal published site (index.html plus one map)."""
    site = root / config.DIAGRAM_PAGES_DIR
    (site / "maps").mkdir(parents=True)
    (site / "index.html").write_text("<html><body>gallery</body></html>\n")
    (site / "maps" / "architecture.html").write_text("<html></html>\n")
    (site / ".nojekyll").touch()


class TestDocsBranchGitattributes(unittest.TestCase):
    """Contract: .gitattributes marks generated outputs as linguist-generated."""

    def setUp(self) -> None:
        """Create a temporary project."""
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.publisher = DocsBranchPublisher(Config())

    def tearDown(self) -> None:
        """Remove the temporary project."""
        self.tmp.cleanup()

    def test_creates_block_with_generated_paths(self) -> None:
        """A missing .gitattributes is created with the generated block."""
        self.assertTrue(self.publisher.ensure_gitattributes(str(self.root)))
        text = (self.root / Config().GITATTRIBUTES_FILENAME).read_text(encoding="utf-8")
        self.assertIn("# readmenator:gitattributes:begin", text)
        self.assertIn("/readmenator-agent/** linguist-generated=true", text)
        self.assertIn("/docs/** linguist-generated=true", text)
        self.assertIn("/readmenator.mp4 linguist-generated=true", text)

    def test_is_idempotent(self) -> None:
        """A second run does not change the file."""
        self.publisher.ensure_gitattributes(str(self.root))
        before = (self.root / Config().GITATTRIBUTES_FILENAME).read_bytes()
        self.assertFalse(self.publisher.ensure_gitattributes(str(self.root)))
        self.assertEqual(before, (self.root / Config().GITATTRIBUTES_FILENAME).read_bytes())

    def test_preserves_existing_content_and_refreshes_block(self) -> None:
        """User entries survive and a stale block is replaced in place."""
        path = self.root / Config().GITATTRIBUTES_FILENAME
        path.write_text(
            "*.png binary text\n"
            "# readmenator:gitattributes:begin\n"
            "/old/** linguist-generated=true\n"
            "# readmenator:gitattributes:end\n"
            "*.zip -text\n",
            encoding="utf-8",
        )
        self.assertTrue(self.publisher.ensure_gitattributes(str(self.root)))
        text = path.read_text(encoding="utf-8")
        self.assertIn("*.png binary text", text)
        self.assertIn("*.zip -text", text)
        self.assertNotIn("/old/**", text)
        self.assertIn("/readmenator-wiki/** linguist-generated=true", text)

    def test_disabled_config_writes_nothing(self) -> None:
        """GITATTRIBUTES_ENABLED=False leaves the file alone."""
        publisher = DocsBranchPublisher(replace(Config(), GITATTRIBUTES_ENABLED=False))
        self.assertFalse(publisher.ensure_gitattributes(str(self.root)))
        self.assertFalse((self.root / Config().GITATTRIBUTES_FILENAME).exists())

    def test_symlink_target_refused(self) -> None:
        """A symlinked .gitattributes is never written through."""
        outside = self.root / "outside.txt"
        outside.write_text("keep\n")
        link = self.root / Config().GITATTRIBUTES_FILENAME
        link.symlink_to(outside)
        self.assertFalse(self.publisher.ensure_gitattributes(str(self.root)))
        self.assertEqual(outside.read_text(), "keep\n")


class TestDocsBranchPagesUrl(unittest.TestCase):
    """Contract: Pages URL inferred from the origin remote, overridable."""

    def test_github_https(self) -> None:
        """https remote maps to owner.github.io."""
        self.assertEqual(
            DocsBranchPublisher.infer_pages_url("https://github.com/owner/repo.git"),
            "https://owner.github.io/repo/",
        )

    def test_github_ssh_and_scp_forms(self) -> None:
        """ssh:// and git@ remotes map to the same Pages URL."""
        self.assertEqual(
            DocsBranchPublisher.infer_pages_url("git@github.com:owner/repo.git"),
            "https://owner.github.io/repo/",
        )
        self.assertEqual(
            DocsBranchPublisher.infer_pages_url("ssh://git@github.com/owner/repo"),
            "https://owner.github.io/repo/",
        )

    def test_gitlab_com(self) -> None:
        """gitlab.com maps to owner.gitlab.io."""
        self.assertEqual(
            DocsBranchPublisher.infer_pages_url("git@gitlab.com:owner/repo.git"),
            "https://owner.gitlab.io/repo/",
        )

    def test_unknown_host_is_empty(self) -> None:
        """Self-hosted remotes yield no inference."""
        self.assertEqual(DocsBranchPublisher.infer_pages_url("git@git.example.com:team/repo.git"), "")

    def test_local_path_is_empty(self) -> None:
        """Local remotes yield no inference."""
        self.assertEqual(DocsBranchPublisher.infer_pages_url("/srv/git/repo.git"), "")

    def test_config_override_wins(self) -> None:
        """DOC_PAGES_URL set in Config beats the inferred URL."""
        with tempfile.TemporaryDirectory() as tmp:
            publisher = DocsBranchPublisher(replace(Config(), DOC_PAGES_URL="https://docs.example.dev/"))
            self.assertEqual(publisher.pages_url(tmp), "https://docs.example.dev/")


def _git(cwd: Path, *args: str) -> str:
    """Run git for a test fixture and return its stdout."""
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
    done = subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.test", *args],
        cwd=cwd, capture_output=True, text=True, check=True, env=env,
    )
    return done.stdout.strip()


class _RealRepo(unittest.TestCase):
    """Fixture: a real repository with tracked docs and a local bare origin."""

    def setUp(self) -> None:
        """Create the repository, its site, and its remote."""
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.root, self.remote = base / "work", base / "origin.git"
        self.root.mkdir()
        self.cfg = replace(Config(), PROJECT_PAGES_URL="https://owner.github.io/repo/")
        _git(base, "init", "-q", "--bare", str(self.remote))
        _git(self.root, "init", "-q", "-b", "main")
        _git(self.root, "remote", "add", "origin", str(self.remote))
        (self.root / "app.py").write_text("print(1)\n")
        _site(self.root, self.cfg)
        api = self.root / self.cfg.APIDOCS_OUTPUT_DIR
        api.mkdir()
        (api / "index.html").write_text("<html>api</html>\n")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "first")
        self.publisher = DocsBranchPublisher(self.cfg)

    def tearDown(self) -> None:
        """Remove the repository."""
        self.tmp.cleanup()

    def branch_files(self, where: Path) -> List[str]:
        """List the files of the docs branch in a repository."""
        return _git(where, "ls-tree", "-r", "--name-only", f"refs/heads/{self.cfg.DOC_BRANCH_NAME}").splitlines()


class TestDocsBranchPublish(_RealRepo):
    """Contract: snapshot commits, ownership, push, and failure messages."""

    def test_publish_without_site_asks_for_pages(self) -> None:
        """A missing index.html points the user at `readmenator . pages`."""
        (self.root / self.cfg.DIAGRAM_PAGES_DIR / "index.html").unlink()
        result = self.publisher.publish(str(self.root))
        self.assertIn("pages", result.message)
        self.assertFalse(result.committed or result.pushed)

    def test_commit_puts_site_at_root_and_folders_beside_it(self) -> None:
        """The branch holds the site at its root plus the mapped output folders."""
        result = self.publisher.commit(str(self.root))
        self.assertTrue(result.committed, result.message)
        files = self.branch_files(self.root)
        self.assertEqual(files, sorted(files))
        self.assertEqual(result.files, files)
        for name in ("index.html", "maps/architecture.html", "apidocs/index.html", ".nojekyll"):
            self.assertIn(name, files)
        self.assertNotIn("app.py", files)

    def test_commit_leaves_index_and_worktree_untouched(self) -> None:
        """Staged and unstaged user changes survive a snapshot unchanged."""
        (self.root / "staged.py").write_text("a = 1\n")
        _git(self.root, "add", "staged.py")
        (self.root / "app.py").write_text("print(2)\n")
        before = _git(self.root, "status", "--porcelain"), _git(self.root, "ls-files", "-s"), _git(self.root, "rev-parse", "HEAD")
        self.publisher.commit(str(self.root))
        after = _git(self.root, "status", "--porcelain"), _git(self.root, "ls-files", "-s"), _git(self.root, "rev-parse", "HEAD")
        self.assertEqual(before, after)

    def test_snapshots_are_parentless_and_unchanged_trees_keep_the_commit(self) -> None:
        """The branch never accumulates history, and a no-op rebuild adds no commit."""
        ref = f"refs/heads/{self.cfg.DOC_BRANCH_NAME}"
        self.publisher.commit(str(self.root))
        first = _git(self.root, "rev-parse", ref)
        self.publisher.commit(str(self.root))
        self.assertEqual(_git(self.root, "rev-parse", ref), first)
        (self.root / self.cfg.DIAGRAM_PAGES_DIR / "index.html").write_text("<html>two</html>\n")
        self.publisher.commit(str(self.root))
        self.assertNotEqual(_git(self.root, "rev-parse", ref), first)
        self.assertEqual(_git(self.root, "rev-list", "--count", ref), "1")

    def test_symlinks_are_not_published(self) -> None:
        """Symlinked files and folders never reach the branch."""
        secret = Path(self.tmp.name) / "secret"
        secret.mkdir()
        (secret / "key.txt").write_text("k")
        site = self.root / self.cfg.DIAGRAM_PAGES_DIR
        (site / "key.txt").symlink_to(secret / "key.txt")
        (site / "folder").symlink_to(secret)
        self.publisher.commit(str(self.root))
        self.assertFalse([name for name in self.branch_files(self.root) if "key" in name or "folder" in name])

    def test_foreign_branch_is_never_overwritten(self) -> None:
        """A docs branch someone else created is left alone, locally and remotely."""
        _git(self.root, "branch", self.cfg.DOC_BRANCH_NAME)
        tip = _git(self.root, "rev-parse", self.cfg.DOC_BRANCH_NAME)
        result = self.publisher.publish(str(self.root))
        self.assertFalse(result.committed)
        self.assertIn("not created by readmenator", result.message)
        self.assertEqual(_git(self.root, "rev-parse", f"refs/heads/{self.cfg.DOC_BRANCH_NAME}"), tip)
        _git(self.root, "push", "-q", "origin", f"{tip}:refs/heads/{self.cfg.DOC_BRANCH_NAME}")
        _git(self.root, "branch", "-D", self.cfg.DOC_BRANCH_NAME)
        _git(self.root, "update-ref", "-d", f"refs/remotes/origin/{self.cfg.DOC_BRANCH_NAME}")
        result = self.publisher.publish(str(self.root))
        self.assertFalse(result.pushed)
        self.assertIn("not created by readmenator", result.message)
        self.assertEqual(_git(self.remote, "rev-parse", f"refs/heads/{self.cfg.DOC_BRANCH_NAME}"), tip)

    def test_checked_out_branch_is_refused(self) -> None:
        """The branch the user stands on is never moved under their feet."""
        publisher = DocsBranchPublisher(replace(self.cfg, DOC_BRANCH_NAME="main"))
        head = _git(self.root, "rev-parse", "HEAD")
        result = publisher.commit(str(self.root))
        self.assertFalse(result.committed)
        self.assertIn("checked out", result.message)
        self.assertEqual(_git(self.root, "rev-parse", "HEAD"), head)

    def test_invalid_branch_name_is_refused(self) -> None:
        """Option-like and malformed names never reach git as arguments."""
        for name in ("--force", "a..b", "with space"):
            result = DocsBranchPublisher(replace(self.cfg, DOC_BRANCH_NAME=name)).commit(str(self.root))
            self.assertFalse(result.committed, name)
            self.assertIn("not a valid branch name", result.message)

    def test_push_replaces_only_the_docs_branch(self) -> None:
        """A second publish replaces the remote snapshot and nothing else."""
        self.assertTrue(self.publisher.publish(str(self.root)).pushed)
        (self.root / self.cfg.DIAGRAM_PAGES_DIR / "index.html").write_text("<html>two</html>\n")
        result = self.publisher.publish(str(self.root))
        self.assertTrue(result.pushed, result.message)
        self.assertIn("https://owner.github.io/repo/", result.message)
        heads = _git(self.remote, "for-each-ref", "--format=%(refname)")
        self.assertEqual(heads, f"refs/heads/{self.cfg.DOC_BRANCH_NAME}")
        self.assertEqual(self.branch_files(self.remote), self.branch_files(self.root))

    def test_refresh_pushes_only_after_the_first_explicit_publish(self) -> None:
        """A rebuild never creates the remote branch on its own."""
        self.assertFalse(self.publisher.refresh(str(self.root)).pushed)
        self.assertEqual(_git(self.remote, "for-each-ref"), "")
        self.publisher.publish(str(self.root))
        (self.root / self.cfg.DIAGRAM_PAGES_DIR / "index.html").write_text("<html>two</html>\n")
        self.assertTrue(self.publisher.refresh(str(self.root)).pushed)
        quiet = DocsBranchPublisher(replace(self.cfg, DOC_BRANCH_AUTO_PUSH=False))
        self.assertFalse(quiet.refresh(str(self.root)).pushed)

    def test_published_url_needs_the_remote_branch(self) -> None:
        """README links switch to the site only once the branch is on the remote."""
        self.publisher.commit(str(self.root))
        self.assertEqual(self.publisher.published_url(str(self.root)), "")
        self.publisher.publish(str(self.root))
        self.assertEqual(self.publisher.published_url(str(self.root)), "https://owner.github.io/repo/")

    def test_without_origin_the_commit_stays_local(self) -> None:
        """No origin remote means a local commit and an explicit message."""
        _git(self.root, "remote", "remove", "origin")
        result = self.publisher.publish(str(self.root))
        self.assertTrue(result.committed)
        self.assertFalse(result.pushed)
        self.assertIn("no origin remote", result.message)

    def test_dry_run_stages_without_git(self) -> None:
        """Dry run copies the branch content into DOC_DRY_RUN_DIR and calls no git."""
        runner = _FakeRunner()
        result = DocsBranchPublisher(self.cfg, runner=runner).publish(str(self.root), dry_run=True)
        out = Path(result.output_dir)
        self.assertTrue((out / "index.html").is_file() and (out / ".nojekyll").is_file())
        self.assertIn("maps/architecture.html", result.files)
        self.assertEqual(runner.calls, [])

    def test_hand_written_docs_folder_is_never_the_site(self) -> None:
        """Without our gallery in docs/, the site is built in SITE_DIR."""
        shutil.rmtree(self.root / self.cfg.DIAGRAM_PAGES_DIR / "maps")
        self.assertEqual(self.publisher.site_dir(str(self.root)).name, self.cfg.SITE_DIR)

    def test_enable_pages_uses_branch_source(self) -> None:
        """Pages is switched to the docs branch through gh argument lists."""
        runner = _FakeRunner()
        enabled, message = DocsBranchPublisher(self.cfg, runner=runner).enable_pages(str(self.root))
        self.assertTrue(enabled, message)
        call = runner.calls[-1]
        self.assertEqual(call[:4], ["gh", "api", "--method", "PUT"])
        self.assertIn("repos/owner/repo/pages", call)
        self.assertIn("build_type=legacy", call)
        self.assertIn(f"source[branch]={self.cfg.DOC_BRANCH_NAME}", call)

    def test_generated_paths_cover_outputs_and_video(self) -> None:
        """The gitattributes list names every generated output plus the video."""
        paths = self.publisher.generated_paths()
        for name in (self.cfg.AGENT_OUTPUT_DIR, self.cfg.DIAGRAM_PAGES_DIR,
                     self.cfg.GRAPHRAG_OUTPUT_DIR, self.cfg.SITE_VIDEO_FILENAME):
            self.assertIn(name, paths)


class TestDocsMigration(_RealRepo):
    """Contract: tracked generated docs leave the code branch, nothing is lost."""

    def setUp(self) -> None:
        """Track hand-written files beside the generated ones."""
        super().setUp()
        (self.root / "docs" / "guide.md").write_text("# Hand written\n")
        (self.root / self.cfg.GITIGNORE_FILENAME).write_text("*.pyc\n")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "second")
        self.migrator = DocsMigrator(self.cfg)

    def test_generated_outputs_are_untracked_and_kept_on_disk(self) -> None:
        """The index loses generated files; disk and hand-written files do not."""
        result = self.migrator.migrate(str(self.root))
        tracked = _git(self.root, "ls-files").splitlines()
        self.assertEqual(sorted(tracked), [".gitignore", "app.py", "docs/guide.md"])
        self.assertIn("docs/index.html", result.untracked)
        self.assertTrue((self.root / "docs" / "index.html").is_file())
        self.assertTrue((self.root / self.cfg.APIDOCS_OUTPUT_DIR / "index.html").is_file())
        ignored = (self.root / ".gitignore").read_text()
        self.assertTrue(ignored.startswith("*.pyc\n"))
        self.assertIn("/docs/maps/", ignored.splitlines())
        self.assertNotIn("/docs/", ignored.splitlines())
        self.assertEqual(_git(self.root, "status", "--porcelain", "--untracked-files=all", "docs/index.html"), "D  docs/index.html")

    def test_second_migration_changes_nothing(self) -> None:
        """An already migrated project is left alone."""
        self.migrator.migrate(str(self.root))
        before = (self.root / ".gitignore").read_bytes()
        result = self.migrator.migrate(str(self.root))
        self.assertEqual((result.untracked, result.ignore_changed, result.message), ([], False, ""))
        self.assertEqual((self.root / ".gitignore").read_bytes(), before)

    def test_staged_user_changes_are_not_lost(self) -> None:
        """git refuses to drop a staged edit; the migration reports it and stops."""
        target = self.root / "docs" / "index.html"
        target.write_text("staged\n")
        _git(self.root, "add", "docs/index.html")
        target.write_text("newer\n")
        result = self.migrator.migrate(str(self.root))
        self.assertEqual(result.untracked, [])
        self.assertIn("stay tracked", result.message)
        self.assertEqual(_git(self.root, "show", ":docs/index.html"), "staged")
        self.assertNotIn("readmenator", (self.root / ".gitignore").read_text())

    def test_hand_written_docs_folder_is_untouched(self) -> None:
        """A docs folder without our gallery keeps every file tracked."""
        _git(self.root, "rm", "-rq", "docs/maps")
        result = self.migrator.migrate(str(self.root))
        self.assertIn("docs/index.html", _git(self.root, "ls-files").splitlines())
        self.assertNotIn("/docs/", (self.root / ".gitignore").read_text())
        self.assertTrue(result.untracked)

    def test_hand_written_folder_readme_stays_tracked(self) -> None:
        """A README the user wrote inside an output folder is not removed."""
        readme = self.root / self.cfg.APIDOCS_OUTPUT_DIR / "README.md"
        readme.write_text("# mine\n")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "readme")
        self.migrator.migrate(str(self.root))
        self.assertIn(f"{self.cfg.APIDOCS_OUTPUT_DIR}/README.md", _git(self.root, "ls-files").splitlines())

    def test_only_an_unedited_generated_workflow_is_retired(self) -> None:
        """The generated Pages workflow goes away; an edited one is kept."""
        pages = PagesPublisher(self.cfg)
        workflow = pages.workflow_path(str(self.root))
        for edited in (True, False):
            pages.ensure_workflow(str(self.root))
            if edited:
                workflow.write_text(workflow.read_text() + "# mine\n")
            _git(self.root, "add", "-Af")
            _git(self.root, "commit", "-q", "--allow-empty", "-m", "workflow")
            result = self.migrator.migrate(str(self.root))
            self.assertEqual(result.workflow_retired, not edited)
            self.assertEqual(workflow.exists(), edited)


class TestDocsBranchAppWiring(_RealRepo):
    """Contract: the application publishes, migrates, and relinks the README."""

    def setUp(self) -> None:
        """Add a tracked README to the repository."""
        super().setUp()
        self.cfg = replace(
            self.cfg, VIDEO_ENABLED=False, GH_WIKI_ENABLED=False, SKILLS_ENABLED=False,
            COMPONENTS_ENABLED=False, GRAPHRAG_ENABLED=False, DIAGRAM_ENABLED=False,
        )
        (self.root / "README.md").write_text("# Proj\n\nA tiny project.\n", encoding="utf-8")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "readme")

    def test_publish_links_readme_to_the_site_and_is_idempotent(self) -> None:
        """After a push the README opens moved outputs on the deployed site."""
        app = readmenatorApplication(self.cfg)
        result = app.publish_doc_branch(str(self.root))
        self.assertTrue(result.pushed, result.message)
        readme = (self.root / "README.md").read_text(encoding="utf-8")
        site = "https://owner.github.io/repo/"
        for link in (f"[Docs site]({site})", f"({site}maps/graph-force.html)", f"({site}apidocs/index.html)",
                     f"({site}readmenator.mp4)"):
            self.assertIn(link, readme)
        for gone in ("](./readmenator-maps/)", "](./docs/)", "](./readmenator-apidocs/)"):
            self.assertNotIn(gone, readme)
        self.assertIn(f"](./{self.cfg.OUTPUT_FILENAME})", readme)
        app.publish_doc_branch(str(self.root))
        self.assertEqual((self.root / "README.md").read_text(encoding="utf-8"), readme)

    def test_local_commit_keeps_repository_links(self) -> None:
        """Without a remote branch the README never links to a dead site."""
        readmenatorApplication(self.cfg).publish_doc_branch(str(self.root), push=False)
        self.assertNotIn("Docs site", (self.root / "README.md").read_text(encoding="utf-8"))

    def test_rebuild_moves_tracked_docs_to_the_branch(self) -> None:
        """A plain rebuild fills the branch and untracks the generated outputs."""
        readmenatorApplication(self.cfg).rebuild(str(self.root))
        tracked = _git(self.root, "ls-files").splitlines()
        self.assertIn("app.py", tracked)
        self.assertFalse([name for name in tracked if name.endswith(".html")])
        self.assertIn("index.html", self.branch_files(self.root))
        self.assertEqual(_git(self.remote, "for-each-ref"), "")

    def test_rebuild_without_gallery_builds_the_site_apart(self) -> None:
        """A project that never ran `pages` gets a docs branch and keeps docs/ free."""
        _git(self.root, "rm", "-rq", "docs")
        readmenatorApplication(self.cfg).rebuild(str(self.root))
        self.assertFalse((self.root / "docs").exists())
        self.assertIn("index.html", self.branch_files(self.root))

    def test_rebuild_with_the_branch_off_changes_no_git_state(self) -> None:
        """DOC_BRANCH_ENABLED=False restores the previous behaviour."""
        before = _git(self.root, "ls-files")
        readmenatorApplication(replace(self.cfg, DOC_BRANCH_ENABLED=False)).rebuild(str(self.root))
        self.assertEqual(_git(self.root, "ls-files"), before)
        self.assertEqual(_git(self.root, "for-each-ref", "refs/heads/docs"), "")

    def test_failed_commit_never_migrates(self) -> None:
        """When the branch cannot be written, every output stays tracked."""
        _git(self.root, "branch", self.cfg.DOC_BRANCH_NAME)
        before = _git(self.root, "ls-files")
        readmenatorApplication(self.cfg).rebuild(str(self.root))
        self.assertEqual(_git(self.root, "ls-files"), before)


if __name__ == "__main__":
    unittest.main()
