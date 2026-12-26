"""Moves tracked generated documentation out of the code branch.

Runs only after the docs branch holds a current snapshot. Nothing is
deleted from disk: the outputs leave the git index (a staged change the
user reviews and commits) and a marked ``.gitignore`` block keeps them out.
Hand-written files that share a folder with generated ones stay tracked.
"""

from __future__ import annotations

import logging
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, List, Optional

from readmenator._config import Config
from readmenator._folder_readme import is_generated_folder_readme
from readmenator._gitmeta import clean_git_env
from readmenator._markedblock import ensure_marked_block
from readmenator._pages import PagesPublisher

logger = logging.getLogger(__name__)

Runner = Callable[..., subprocess.CompletedProcess]

_BEGIN = "# readmenator:docbranch:begin"
_END = "# readmenator:docbranch:end"


@dataclass
class MigrationResult:
    """Outcome of moving outputs out of the code branch.

    Attributes:
        untracked: Paths removed from the git index (still on disk).
        ignore_changed: Whether the .gitignore block changed.
        workflow_retired: Whether the obsolete Pages workflow was removed.
        message: Human-readable status line ("" when nothing changed).
    """

    untracked: List[str] = field(default_factory=list)
    ignore_changed: bool = False
    workflow_retired: bool = False
    message: str = ""


class DocsMigrator:
    """Untracks generated outputs once the docs branch carries them."""

    def __init__(self, config: Config, runner: Optional[Runner] = None) -> None:
        """Store configuration and the subprocess runner (injectable for tests).

        Args:
            config: DOC_BRANCH_* settings and output names.
            runner: Callable compatible with ``subprocess.run``.
        """
        self._config = config
        self._run = runner or subprocess.run

    def moved_paths(self) -> List[str]:
        """Return the outputs that leave the code branch, relative to the root.

        Inside ``DIAGRAM_PAGES_DIR`` only the names the site generator writes
        are listed, so hand-written pages beside them remain in the branch.

        Returns:
            Sorted paths; directories end with a slash.
        """
        cfg = self._config
        paths = set()
        for field_name in cfg.DOC_BRANCH_MOVED_OUTPUTS:
            value = str(getattr(cfg, field_name)).strip().strip("/")
            if value and value not in (".", "..") and "../" not in value + "/":
                paths.add(value + ("/" if field_name.endswith("_DIR") else ""))
        site = cfg.DIAGRAM_PAGES_DIR.strip().strip("/")
        if site and site != ".":
            folders = (cfg.DIAGRAM_MAPS_SUBDIR, cfg.SITE_DOCS_SUBDIR)
            files = (
                "index.html", cfg.SITE_LLMS_TXT_FILENAME, cfg.SITE_LLMS_FULL_FILENAME, cfg.SITE_VIDEO_FILENAME,
                cfg.SITE_VIDEO_POSTER_FILENAME, cfg.PAGES_NOJEKYLL_FILENAME, cfg.PAGES_ROBOTS_FILENAME,
                cfg.PAGES_SITEMAP_FILENAME, cfg.PAGES_404_FILENAME,
            )
            paths.update(f"{site}/{name.strip('/')}/" for name in folders if name.strip("/"))
            paths.update(f"{site}/{name}" for name in files if name)
        return sorted(paths)

    def migrate(self, project_root: str) -> MigrationResult:
        """Untrack moved outputs, ignore them, and retire the old workflow.

        Args:
            project_root: Project root of a git checkout.

        Returns:
            MigrationResult; empty when the project is already migrated.
        """
        cfg = self._config
        root = Path(project_root).resolve()
        result = MigrationResult()
        moved = self._moved_here(root)
        listing = self._call(["git", "ls-files", "-z", "--", *[f":(literal){path.rstrip('/')}" for path in moved]], root)
        if listing is None:
            result.message = "Generated docs stay tracked: git could not list the index"
            return result
        tracked = [path for path in listing.split("\0") if path and not self._hand_written(root, path)]
        if tracked and self._call(
            ["git", "rm", "--cached", "--quiet", "--pathspec-from-file=-", "--pathspec-file-nul"], root,
            stdin="\0".join(f":(literal){path}" for path in tracked),
        ) is None:
            result.message = (
                "Generated docs stay tracked: git refused to unstage them "
                "(commit or reset your staged changes to those files, then rebuild)"
            )
            return result
        result.untracked = tracked
        result.ignore_changed = ensure_marked_block(
            root / cfg.GITIGNORE_FILENAME, _BEGIN, _END,
            [f"# Generated docs live in the '{cfg.DOC_BRANCH_NAME}' branch.", *[f"/{path}" for path in moved]],
        )
        if tracked:
            result.workflow_retired = self._retire_workflow(root)
            result.message = (
                f"{len(tracked)} generated files moved from this branch to '{cfg.DOC_BRANCH_NAME}' "
                "(kept on disk; review and commit the staged removal)"
            )
        return result

    def _moved_here(self, root: Path) -> List[str]:
        """Return moved paths, leaving out site names when docs/ is not our gallery."""
        cfg = self._config
        site = cfg.DIAGRAM_PAGES_DIR.strip().strip("/")
        maps = root / site / cfg.DIAGRAM_MAPS_SUBDIR.strip().strip("/")
        ours = (root / site / "index.html").is_file() and maps.is_dir()
        return [path for path in self.moved_paths() if ours or not path.startswith(site + "/")]

    def _hand_written(self, root: Path, path: str) -> bool:
        """Return whether a tracked path is a folder README the user wrote."""
        cfg = self._config
        parent, _, name = path.rpartition("/")
        if name != cfg.FOLDER_README_FILENAME or "/" in parent or not (root / path).is_file():
            return False
        return not is_generated_folder_readme(root / path, cfg)

    def _retire_workflow(self, root: Path) -> bool:
        """Remove the generated workflow that deployed the site from the code branch.

        Only a file identical to what ReadMenator generates is removed; an
        edited one belongs to the user and is reported instead.

        Args:
            root: Project root directory.

        Returns:
            True when the workflow left the work tree and the index.
        """
        pages = PagesPublisher(self._config)
        target = pages.workflow_path(str(root))
        if target.is_symlink() or not target.is_file():
            return False
        try:
            current = target.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return False
        if current.strip() != pages.render_workflow().strip():
            logger.warning("%s still deploys the old docs folder; remove it if you do not need it", target)
            return False
        relative = target.relative_to(root).as_posix()
        return self._call(["git", "rm", "--quiet", "--ignore-unmatch", "--", relative], root) is not None

    def _call(self, command: List[str], root: Path, stdin: Optional[str] = None) -> Optional[str]:
        """Run git without a shell and return stdout, or None on failure."""
        try:
            result = self._run(
                command, cwd=str(root), capture_output=True, text=True, input=stdin,
                timeout=self._config.DOC_BRANCH_TIMEOUT_S, check=False, env=clean_git_env(),
            )
        except (OSError, ValueError, subprocess.SubprocessError):
            return None
        if result.returncode != 0:
            logger.debug("Command failed (%s): %s", result.returncode, " ".join(command[:3]))
            return None
        return result.stdout or ""
