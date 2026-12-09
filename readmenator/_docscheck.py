"""Documentation quality checks for humans and agents.

The project ships a large, generated documentation surface (agent docs,
wiki, GraphRAG reports, API reference, static site) plus hand-written
handbook pages. This module keeps that surface honest with deterministic,
offline checks:

- relative markdown links resolve;
- ``#anchor`` targets exist in the destination document;
- generated docs are not stale against the recorded git commit;
- placeholder leftovers never reach published markdown;
- oversized documents are reported;
- ``llms.txt`` links point at real files and every published doc is listed;
- a machine-readable ``DOCS.json`` manifest describes the corpus.

Every finding carries a stable code (DOCX00x), severity, path, and line so
CI and agents can gate on it.
"""

from __future__ import annotations

import hashlib
import json
import logging
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from readmenator._config import Config
from readmenator._folder_readme import is_generated_folder_readme
from readmenator._gitmeta import read_git_head

logger = logging.getLogger(__name__)

_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
_FENCE_RE = re.compile(r"^\s*(```|~~~)")
_PLACEHOLDER_RE = re.compile(r"(\{\{\s*[a-zA-Z0-9_.\-]+\s*\}\}|\{config\.[a-zA-Z0-9_.]+\})")
_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.\-]*:")


@dataclass
class DocsIssue:
    """One documentation finding.

    Attributes:
        code: Stable rule code (DOCX001...).
        severity: error, warning, or info.
        path: Project-relative file path ("" for corpus-level findings).
        line: 1-based line number (0 when not tied to a line).
        message: Human-readable explanation.
    """

    code: str
    severity: str
    path: str
    line: int
    message: str

    def line_text(self) -> str:
        """Render one grep-friendly line.

        Returns:
            ``SEVERITY CODE path:line message`` with empty fields omitted.
        """
        where = self.path + (f":{self.line}" if self.line else "")
        return f"{self.severity.upper()} {self.code} {where} {self.message}".strip()


@dataclass
class DocsManifest:
    """Machine-readable documentation inventory.

    Attributes:
        files: Per-file records (path, title, lines, chars, approx_tokens, sha256).
        generated_by: Producer name and version marker.
        git_commit: Commit the corpus was checked at ("" when unknown).
    """

    files: List[Dict[str, object]] = field(default_factory=list)
    generated_by: str = "readmenator docs-check"
    git_commit: str = ""

    def to_dict(self) -> Dict[str, object]:
        """Serialize deterministically (sorted keys, no timestamps).

        Returns:
            JSON-ready mapping.
        """
        return {
            "schema_version": 1,
            "generated_by": self.generated_by,
            "git_commit": self.git_commit,
            "files": self.files,
        }


class DocsQualityChecker:
    """Offline documentation linter and manifest writer."""

    def __init__(self, config: Config) -> None:
        """Store configuration.

        Args:
            config: DOCS_CHECK_* settings and output directories.
        """
        self._config = config

    def roots(
        self,
        project_root: str,
        include_generated: bool = True,
        include_site: bool = False,
    ) -> List[Path]:
        """Collect markdown documents to check.

        Args:
            project_root: Project root directory.
            include_generated: Include the generated output directories.
            include_site: Also lint the static site's markdown mirror, which
                duplicates sources and rewrites their relative links.

        Returns:
            Sorted, de-duplicated list of regular markdown files.
        """
        cfg = self._config
        base = Path(project_root).resolve()
        found: Dict[str, Path] = {}
        authored = [base / "README.md", base / "CONTRIBUTING.md", base / "SECURITY.md",
                    base / "AGENTS.md", base / "CLAUDE.md", base / "CHANGELOG.md"]
        handbook = base / cfg.DOCS_CHECK_HANDBOOK_DIR
        if handbook.is_dir():
            authored.extend(sorted(handbook.rglob("*.md")))
        generated_dirs = [cfg.AGENT_OUTPUT_DIR, cfg.WIKI_OUTPUT_DIR, cfg.GRAPHRAG_OUTPUT_DIR,
                          cfg.APIDOCS_OUTPUT_DIR, cfg.COMPONENTS_OUTPUT_DIR]
        all_paths: List[Path] = list(authored)
        if include_generated:
            for dirname in generated_dirs:
                directory = base / dirname
                if directory.is_dir():
                    all_paths.extend(sorted(directory.rglob("*.md")))
        site_docs = base / cfg.DIAGRAM_PAGES_DIR / cfg.SITE_DOCS_SUBDIR
        if (include_site or cfg.DOCS_CHECK_LINT_SITE_MIRROR) and site_docs.is_dir():
            all_paths.extend(sorted(site_docs.rglob("*.md")))
        candidates: Iterable[Path] = all_paths
        for path in candidates:
            if path.is_symlink() or not path.is_file():
                continue
            if is_generated_folder_readme(path, cfg):
                continue
            try:
                rel = path.relative_to(base).as_posix()
            except ValueError:
                continue
            found[rel] = path
        return [found[key] for key in sorted(found)]

    def check(
        self,
        project_root: str,
        include_generated: bool = True,
        include_site: bool = False,
    ) -> List[DocsIssue]:
        """Run every documentation check.

        Args:
            project_root: Project root directory.
            include_generated: Include generated output directories.
            include_site: Also lint the static site's markdown mirror.

        Returns:
            Findings sorted by severity, path, line, and code.
        """
        base = Path(project_root).resolve()
        issues: List[DocsIssue] = []
        paths = self.roots(str(base), include_generated, include_site)
        for path in paths:
            issues.extend(self._check_file(path, base))
        issues.extend(self._check_staleness(base))
        issues.extend(self._check_llms(base))
        order = {"error": 0, "warning": 1, "info": 2}
        return sorted(issues, key=lambda i: (order.get(i.severity, 3), i.path, i.line, i.code))

    def _check_file(self, path: Path, base: Path) -> List[DocsIssue]:
        """Check one markdown file for links, anchors, placeholders, and size."""
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return [DocsIssue("DOCX000", "error", self._rel(path, base), 0, "unreadable file")]
        rel = self._rel(path, base)
        issues: List[DocsIssue] = []
        lines = text.splitlines()
        if len(lines) > self._config.DOCS_CHECK_MAX_LINES:
            issues.append(DocsIssue(
                "DOCX005", "warning", rel, 1,
                f"{len(lines)} lines exceeds DOCS_CHECK_MAX_LINES={self._config.DOCS_CHECK_MAX_LINES}",
            ))
        anchors_cache: Dict[Path, set] = {path: self._anchors(lines)}
        fenced = False
        for number, line in enumerate(lines, 1):
            if _FENCE_RE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in _PLACEHOLDER_RE.finditer(line):
                issues.append(DocsIssue(
                    "DOCX006", "error", rel, number, f"unrendered placeholder {match.group(0)}",
                ))
            for target in _LINK_RE.findall(line):
                issues.extend(self._check_link(target, path, rel, number, anchors_cache))
        return issues

    def _check_link(
        self,
        target: str,
        path: Path,
        rel: str,
        line: int,
        anchors_cache: Dict[Path, set],
    ) -> List[DocsIssue]:
        """Validate one markdown link target."""
        if not target or target.startswith(("#", "/")) or _SCHEME_RE.match(target):
            return []
        file_part, _, anchor = target.partition("#")
        file_part = file_part.split("?", 1)[0]
        if not file_part:
            target_path = path
        else:
            target_path = (path.parent / file_part).resolve()
        if not target_path.exists():
            return [DocsIssue("DOCX001", "error", rel, line, f"broken link: {target}")]
        if anchor and target_path.suffix.lower() == ".md" and target_path.is_file():
            anchors = anchors_cache.get(target_path)
            if anchors is None:
                try:
                    anchors = self._anchors(target_path.read_text(encoding="utf-8", errors="replace").splitlines())
                except OSError:
                    anchors = set()
                anchors_cache[target_path] = anchors
            if anchor.lower() not in anchors:
                return [DocsIssue("DOCX002", "warning", rel, line, f"missing anchor: {target}")]
        return []

    @staticmethod
    def _anchors(lines: List[str]) -> set:
        """Return the GitHub-style heading anchors of a document."""
        anchors = set()
        fenced = False
        for line in lines:
            if _FENCE_RE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            match = _HEADING_RE.match(line)
            if not match:
                continue
            slug = match.group(2).strip().lower()
            slug = re.sub(r"[^\w\s\-]", "", slug)
            slug = re.sub(r"\s+", "-", slug)
            anchors.add(slug)
        return anchors

    def _check_staleness(self, base: Path) -> List[DocsIssue]:
        """Warn when MANIFEST.json records a different commit than HEAD."""
        manifest = base / self._config.AGENT_OUTPUT_DIR / "MANIFEST.json"
        if not manifest.is_file():
            return []
        try:
            recorded = str(json.loads(manifest.read_text(encoding="utf-8")).get("git_commit") or "")
        except (OSError, ValueError):
            return [DocsIssue("DOCX003", "warning", self._rel(manifest, base), 0, "unreadable MANIFEST.json")]
        head = read_git_head(str(base)).get("commit") or ""
        if recorded and head and not head.startswith(recorded) and not recorded.startswith(head):
            return [DocsIssue(
                "DOCX003", "warning", self._rel(manifest, base), 0,
                f"generated at {recorded[:12]} but HEAD is {head[:12]}: run `readmenator . --rebuild`",
            )]
        return []

    def _check_llms(self, base: Path) -> List[DocsIssue]:
        """Validate llms.txt links and coverage against the published docs."""
        cfg = self._config
        llms = base / cfg.DIAGRAM_PAGES_DIR / cfg.SITE_LLMS_TXT_FILENAME
        if not llms.is_file():
            return []
        rel = self._rel(llms, base)
        issues: List[DocsIssue] = []
        try:
            text = llms.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return [DocsIssue("DOCX000", "error", rel, 0, "unreadable llms.txt")]
        listed = set()
        for target in _LINK_RE.findall(text):
            if _SCHEME_RE.match(target):
                continue
            file_part = target.partition("#")[0]
            resolved = (llms.parent / file_part).resolve()
            listed.add(resolved)
            if not resolved.exists():
                issues.append(DocsIssue("DOCX004", "error", rel, 0, f"llms entry missing target: {target}"))
        docs_root = base / cfg.DIAGRAM_PAGES_DIR / cfg.SITE_DOCS_SUBDIR
        if docs_root.is_dir():
            for path in sorted(docs_root.rglob("*.md")):
                if path.is_symlink() or not path.is_file():
                    continue
                if is_generated_folder_readme(path, cfg):
                    continue
                if path.resolve() not in listed:
                    issues.append(DocsIssue(
                        "DOCX007", "info", self._rel(path, base), 0, "published doc not listed in llms.txt",
                    ))
        return issues

    def build_manifest(self, project_root: str) -> DocsManifest:
        """Build the machine-readable corpus manifest.

        Args:
            project_root: Project root directory.

        Returns:
            DocsManifest with deterministic per-file records.
        """
        base = Path(project_root).resolve()
        manifest = DocsManifest(git_commit=read_git_head(str(base)).get("commit") or "")
        for path in self.roots(str(base), include_generated=True):
            try:
                raw = path.read_bytes()
            except OSError:
                continue
            text = raw.decode("utf-8", errors="replace")
            lines = text.splitlines()
            title = ""
            for line in lines:
                match = _HEADING_RE.match(line)
                if match:
                    title = match.group(2).strip()
                    break
            manifest.files.append({
                "path": self._rel(path, base),
                "title": title,
                "lines": len(lines),
                "chars": len(text),
                "approx_tokens": (len(text) + 3) // 4,
                "sha256": hashlib.sha256(raw).hexdigest(),
            })
        return manifest

    def write_manifest(self, project_root: str) -> Path:
        """Write ``DOCS.json`` into the agent output directory.

        Args:
            project_root: Project root directory.

        Returns:
            Path of the written manifest.
        """
        cfg = self._config
        base = Path(project_root).resolve()
        target = base / cfg.AGENT_OUTPUT_DIR / cfg.DOCS_MANIFEST_FILENAME
        if target.is_symlink():
            logger.warning("Refusing to write through symlink: %s", target)
            return target
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(
                json.dumps(self.build_manifest(str(base)).to_dict(), indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )
        except OSError:
            logger.warning("Could not write %s", target, exc_info=True)
        return target

    def search(self, project_root: str, query: str, limit: int = 20) -> List[Tuple[str, int, str]]:
        """Grep-like search across the documentation corpus.

        Args:
            project_root: Project root directory.
            query: Case-insensitive substring.
            limit: Maximum matching lines returned.

        Returns:
            ``(path, line, text)`` tuples sorted by path then line.
        """
        needle = query.strip().lower()
        if not needle:
            return []
        hits: List[Tuple[str, int, str]] = []
        for path in self.roots(project_root, include_generated=True):
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            rel = self._rel(path, Path(project_root).resolve())
            for number, line in enumerate(text.splitlines(), 1):
                if needle in line.lower():
                    hits.append((rel, number, line.strip()[:240]))
                    if len(hits) >= limit:
                        return hits
        return hits

    @staticmethod
    def _rel(path: Path, base: Path) -> str:
        """Return a project-relative POSIX path when possible."""
        try:
            return path.resolve().relative_to(base).as_posix()
        except (ValueError, OSError):
            return path.name
