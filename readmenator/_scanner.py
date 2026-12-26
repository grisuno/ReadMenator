"""Secure polyglot directory traversal and file analysis.

The scanner walks a directory tree, applies security and size checks,
resolves each supported file through ParserFactory, and returns a
flat list of Node and Edge objects that form the knowledge graph.
"""

from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Dict, FrozenSet, List, Optional, Set, Tuple

from readmenator._config import Config
from readmenator._models import Edge, Node, Symbol
from readmenator._progress import ProgressReporter
from readmenator._walk import walk_files
from readmenator.parsers import create_parser

logger = logging.getLogger(__name__)

_PREPROC_DIRECTIVES = frozenset({
    "if", "ifdef", "ifndef", "elif", "else", "endif",
    "define", "undef", "include", "pragma", "error",
    "warning", "line",
})

_ALWAYS_IGNORED = frozenset({".git", "__pycache__", ".pytest_cache", ".readmenator_cache"})


class PolyglotScanner:
    """Recursive directory scanner with security and size guards.

    Rejects symlinks, enforces file-size and directory-depth limits,
    skips ignored directories, and silently catches parse errors
    so a single misbehaving file never breaks the full scan.

    Supports privacy mode (strips snippets and docstrings) and
    gitignore-aware scanning for more accurate project coverage.
    """

    def __init__(self, config: Config) -> None:
        """Initialise the scanner with application configuration.

        Args:
            config: Settings including ignore dirs, size limits, etc.
        """
        self._config = config
        self._gitignore_patterns: List[re.Pattern] = []
        self.last_skip_counts: Dict[str, int] = {}
        self.last_gitignored_examples: List[str] = []

    def _ignored_names(self) -> FrozenSet[str]:
        """Return the directory names excluded under the current SCAN_MODE."""
        if self._config.SCAN_MODE == "all":
            return _ALWAYS_IGNORED
        return frozenset(self._config.IGNORE_DIRS)

    def _is_ignored(self, path: Path) -> bool:
        """Return ``True`` if any path component matches IGNORE_DIRS."""
        names = self._ignored_names()
        return any(part in names for part in path.parts)

    def is_generated(self, rel_path: Path) -> bool:
        """Return ``True`` for artifacts readmenator itself wrote into the project.

        Rescanning its own output (agent docs, wiki, rules, maps, refactor
        scripts) would feed generated noise back into the graph and skew
        indexes, centrality, and purposes on every rebuild.

        Args:
            rel_path: Path relative to the scan root.

        Returns:
            Whether the path belongs to a readmenator-generated artifact.
        """
        if not self._config.SKIP_GENERATED_OUTPUTS or not rel_path.parts:
            return False
        cfg = self._config
        output_dirs = {
            cfg.AGENT_OUTPUT_DIR, cfg.WIKI_OUTPUT_DIR, cfg.RULE_GEN_OUTPUT_DIR,
            cfg.DIAGRAM_OUTPUT_DIR, cfg.SITE_DIR, cfg.CACHE_DIR,
            cfg.GH_WIKI_DRY_RUN_DIR, cfg.GRAPHRAG_OUTPUT_DIR,
            cfg.COMPONENTS_OUTPUT_DIR, cfg.APIDOCS_OUTPUT_DIR, cfg.DOC_DRY_RUN_DIR,
        }
        if rel_path.parts[0] in output_dirs:
            return True
        prefixes = tuple(cfg.GENERATED_FILE_PREFIXES) + (cfg.REFACTORIZER_SCRIPT_PREFIX,)
        return rel_path.name.startswith(prefixes)

    def _load_gitignore(self, root: Path) -> None:
        """Parse .gitignore patterns using regex (no external deps)."""
        gitignore_path = root / ".gitignore"
        if not gitignore_path.is_file():
            self._gitignore_patterns = []
            return
        try:
            patterns: List[str] = []
            for line in gitignore_path.read_text(encoding="utf-8", errors="ignore").split("\n"):
                stripped = line.strip()
                if not stripped or stripped.startswith("#"):
                    continue
                if stripped.startswith("!"):
                    continue
                regex_pattern = self._gitignore_glob_to_regex(stripped)
                if regex_pattern:
                    patterns.append(regex_pattern)
            self._gitignore_patterns = [re.compile(p) for p in patterns]
        except (OSError, re.error):
            self._gitignore_patterns = []

    @staticmethod
    def _gitignore_glob_to_regex(pattern: str) -> str:
        """Convert a .gitignore glob pattern to a regex pattern."""
        pattern = pattern.rstrip("/")
        anchored = "/" in pattern and not pattern.startswith("**/")
        pattern = pattern.lstrip("/")
        regex_parts: List[str] = []
        i = 0
        while i < len(pattern):
            c = pattern[i]
            if c == "*":
                if i + 1 < len(pattern) and pattern[i + 1] == "*":
                    regex_parts.append(".*")
                    i += 2
                    if i < len(pattern) and pattern[i] == "/":
                        i += 1
                    continue
                else:
                    regex_parts.append("[^/]*")
                    i += 1
            elif c == "?":
                regex_parts.append("[^/]")
                i += 1
            elif c == ".":
                regex_parts.append("\\.")
                i += 1
            elif c == "[":
                end = pattern.find("]", i)
                if end == -1:
                    regex_parts.append(re.escape(c))
                    i += 1
                else:
                    regex_parts.append(pattern[i:end + 1])
                    i = end + 1
            else:
                regex_parts.append(re.escape(c))
                i += 1
        if not regex_parts:
            return ""
        prefix = "^" if anchored else "(^|/)"
        return f"{prefix}{''.join(regex_parts)}(/|$)"

    def _is_gitignored(self, rel_path: str) -> bool:
        """Check if a relative path matches any .gitignore pattern."""
        if not self._gitignore_patterns:
            return False
        for pattern in self._gitignore_patterns:
            if pattern.search(rel_path):
                return True
        return False

    def _validate_path_security(self, path: Path) -> bool:
        """Reject symlinks and files exceeding MAX_FILE_SIZE_MB."""
        try:
            if path.is_symlink():
                return False
            if path.is_file():
                size_mb = path.stat().st_size / (1024.0 * 1024.0)
                if size_mb > self._config.MAX_FILE_SIZE_MB:
                    return False
            return True
        except OSError:
            return False

    def _check_directory_depth(self, path: Path, root: Path) -> bool:
        """Return ``True`` if *path* is within MAX_DIRECTORY_DEPTH of *root*."""
        try:
            rel_path = path.relative_to(root)
            return len(rel_path.parts) <= self._config.MAX_DIRECTORY_DEPTH
        except ValueError:
            return False

    def _extract_file_doc(self, content: str) -> str:
        """Extract a file-level docstring from the first lines of a source file.

        Walks the first FILE_HEADER_MAX_LINES lines looking for a contiguous
        block of comments, a Python module docstring, or a shebang followed
        by comments. Returns the concatenated comment text.

        Args:
            content: Raw file content as a string.

        Returns:
            Extracted file-level docstring or empty string.
        """
        if not content:
            return ""
        lines = content.split("\n")
        max_lines = min(self._config.FILE_HEADER_MAX_LINES, len(lines))
        doc_lines: List[str] = []
        collecting = False
        for i in range(max_lines):
            line = lines[i].strip()
            if not line:
                if collecting:
                    doc_lines.append("")
                continue
            if line.startswith("#!") and i == 0:
                continue
            if not collecting and (line.startswith('"""') or line.startswith("'''")):
                fence = line[:3]
                rest = line[3:]
                if fence in rest:
                    doc_lines.append(rest.split(fence)[0].strip())
                    break
                if rest:
                    doc_lines.append(rest.strip())
                collecting = True
                for j in range(i + 1, max_lines):
                    body = lines[j].strip()
                    if fence in body:
                        head = body.split(fence)[0].strip()
                        if head:
                            doc_lines.append(head)
                        break
                    doc_lines.append(body)
                break
            if line.startswith("#"):
                cleaned = line.lstrip("#").strip()
                if re.search(r"coding[:=]", cleaned):
                    continue
                first_token = cleaned.split()[0].lower() if cleaned.split() else ""
                if first_token in _PREPROC_DIRECTIVES:
                    continue
                doc_lines.append(cleaned)
                collecting = True
            elif line.startswith("//"):
                cleaned = line.lstrip("/").strip()
                doc_lines.append(cleaned)
                collecting = True
            elif line.startswith("/*") or line.startswith("/**"):
                collecting = True
                cleaned = line.lstrip("/*").rstrip("*/").lstrip("*").strip()
                doc_lines.append(cleaned)
                if "*/" in line:
                    break
            elif collecting and ("*/" in line):
                cleaned = line.rstrip("*/").lstrip("*").strip()
                if cleaned:
                    doc_lines.append(cleaned)
                break
            elif collecting:
                break
            else:
                break
        doc = " ".join(doc_lines).strip()
        return doc

    def _emit_progress(
        self, processed: int, scanned: int, total: int,
        progress: Optional[ProgressReporter] = None,
    ) -> None:
        """Report scan progress through the progress bar or batch log lines.

        Args:
            processed: Number of candidate files visited so far.
            scanned: Number of files successfully parsed so far.
            total: Number of candidate files in the scan.
            progress: Optional progress reporter for the active rebuild.
        """
        batch = self._config.PROGRESS_REPORT_BATCH
        if progress is not None:
            if processed % batch == 0 or processed == total:
                progress.scan_progress(processed, scanned, total)
        elif scanned > 0 and scanned % batch == 0:
            logger.info("Scanned %d files...", scanned)

    def scan(self, root: Path) -> Tuple[List[Node], List[Edge]]:
        """Walk *root* recursively and produce (nodes, edges) for the graph.

        Security checks (symlinks, size, depth, ignore dirs) are applied
        per file. Parse failures are silently caught so a single broken
        file never blocks the rest of the scan.

        Returns:
            A tuple of (list of Node, list of Edge). Edges represent
            ``imports`` relationships between scanned files.
        """
        nodes, edges, _ = self._scan_impl(root)
        return nodes, edges

    def scan_with_content(
        self, root: Path, progress: Optional[ProgressReporter] = None
    ) -> Tuple[List[Node], List[Edge], Dict[str, str]]:
        """Scan and also return raw file contents for deeper analysis.

        Args:
            root: Directory to scan.
            progress: Optional progress reporter for the active rebuild.

        Returns:
            Tuple of (nodes, edges, content_map) where content_map maps
            node_id to raw file content.
        """
        return self._scan_impl(root, progress)

    def _parse_source(
        self, rel_path_str: str, content: str, label: str, privacy: bool,
    ) -> Optional[Tuple[Node, List[Edge]]]:
        """Parse one source file into a node and its edges.

        Shared by the filesystem scan and by the git history replay, so a
        historical tree is parsed exactly like the working copy.

        Args:
            rel_path_str: Path of the file relative to the scan root.
            content: Raw file content.
            label: Display label of the node (usually the file name).
            privacy: When true, docstrings and signatures are stripped.

        Returns:
            The parsed node with its edges, or ``None`` when parsing failed.
        """
        extension = Path(rel_path_str).suffix
        parser = create_parser(extension, rel_path_str, self._config)
        if parser is None:
            return None
        try:
            file_doc = self._extract_file_doc(content) if not privacy else ""
            parser.parse(content)

            if privacy:
                parser.symbols = [
                    Symbol(s.name, s.kind, s.line, "", "")
                    for s in parser.symbols
                ] if hasattr(parser, "symbols") else parser.symbols

            node = Node(
                node_id=rel_path_str,
                label=label,
                kind="module",
                language=extension.lstrip("."),
                doc=file_doc,
                symbols=parser.symbols,
            )
            edges: List[Edge] = []
            for imp in parser.imports:
                edges.append(Edge(source=rel_path_str, target=imp, relation="imports"))

            for caller, callee in parser.calls:
                if caller and callee:
                    edges.append(
                        Edge(
                            source=f"{rel_path_str}::{caller}",
                            target=f"{rel_path_str}::{callee}",
                            relation="calls",
                        )
                    )
                elif callee:
                    edges.append(
                        Edge(
                            source=rel_path_str,
                            target=callee,
                            relation="calls",
                        )
                    )

            for child, parent in parser.inherits:
                edges.append(
                    Edge(
                        source=f"{rel_path_str}::{child}",
                        target=parent,
                        relation="inherits",
                    )
                )
            return node, edges
        except Exception:
            return None

    def scan_contents(
        self, contents: Dict[str, str]
    ) -> Tuple[List[Node], List[Edge], Dict[str, str]]:
        """Scan an in-memory file map instead of the filesystem.

        Used to replay historical trees read from git: the same parsers,
        the same file-level doc extraction, the same generated-output
        filtering, but over contents that already live in memory.

        Args:
            contents: Mapping of relative file path to raw file content.

        Returns:
            Tuple of (list of Node, list of Edge, content map).
        """
        nodes: List[Node] = []
        edges: List[Edge] = []
        content_map: Dict[str, str] = {}
        privacy = self._config.PRIVACY_MODE
        for rel_path_str in sorted(contents):
            rel_path = Path(rel_path_str)
            if self._is_ignored(rel_path):
                continue
            if self.is_generated(rel_path):
                continue
            if not self._check_directory_depth(rel_path, Path(".")):
                continue
            content = contents[rel_path_str]
            parsed = self._parse_source(rel_path_str, content, rel_path.name, privacy)
            if parsed is None:
                continue
            node, file_edges = parsed
            nodes.append(node)
            edges.extend(file_edges)
            content_map[rel_path_str] = content
        return nodes, edges, content_map

    def _scan_impl(
        self, root: Path, progress: Optional[ProgressReporter] = None
    ) -> Tuple[List[Node], List[Edge], Dict[str, str]]:
        """Internal scan implementation returning nodes, edges, and content.

        Args:
            root: Directory to scan.
            progress: Optional progress reporter for the active rebuild.
        """
        nodes: List[Node] = []
        edges: List[Edge] = []
        content_map: Dict[str, str] = {}

        if not root.is_dir():
            raise ValueError(f"Path is not a valid directory: {root}")

        root = root.resolve()
        privacy = self._config.PRIVACY_MODE

        if self._config.GITIGNORE_AWARE:
            self._load_gitignore(root)

        scanned_count = 0
        skip_counts: Dict[str, int] = {
            "security": 0, "ignored_dir": 0, "gitignored": 0,
            "depth": 0, "unsupported_ext": 0, "parse_error": 0,
            "generated": 0,
        }
        gitignored_examples: List[str] = []

        file_paths, skip_counts["ignored_dir"] = walk_files(root, self._ignored_names())
        if progress is not None:
            progress.scan_total(len(file_paths))
        for processed, file_path in enumerate(file_paths, 1):
            try:
                if not file_path.is_file():
                    continue

                if not self._validate_path_security(file_path):
                    skip_counts["security"] += 1
                    continue

                rel_path = file_path.relative_to(root)
                if self._is_ignored(rel_path):
                    skip_counts["ignored_dir"] += 1
                    continue

                if self.is_generated(rel_path):
                    skip_counts["generated"] += 1
                    continue

                rel_path_str = rel_path.as_posix()
                if self._is_gitignored(rel_path_str):
                    skip_counts["gitignored"] += 1
                    if len(gitignored_examples) < 10:
                        gitignored_examples.append(rel_path_str)
                    continue

                if not self._check_directory_depth(file_path, root):
                    skip_counts["depth"] += 1
                    continue

                extension = file_path.suffix

                if create_parser(extension, rel_path_str, self._config) is None:
                    skip_counts["unsupported_ext"] += 1
                    continue

                try:
                    content = file_path.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    skip_counts["parse_error"] += 1
                    continue

                parsed = self._parse_source(rel_path_str, content, file_path.name, privacy)
                if parsed is None:
                    skip_counts["parse_error"] += 1
                    continue
                node, file_edges = parsed
                nodes.append(node)
                content_map[rel_path_str] = content
                edges.extend(file_edges)

                scanned_count += 1
            finally:
                self._emit_progress(processed, scanned_count, len(file_paths), progress)

        self.last_skip_counts = dict(skip_counts)
        self.last_gitignored_examples = list(gitignored_examples)
        total_skipped = sum(skip_counts.values())
        if total_skipped:
            logger.info(
                "Scan coverage: %d files scanned, %d skipped "
                "(ignored_dir=%d gitignored=%d unsupported_ext=%d "
                "security=%d depth=%d parse_error=%d generated=%d)",
                scanned_count, total_skipped,
                skip_counts["ignored_dir"], skip_counts["gitignored"],
                skip_counts["unsupported_ext"], skip_counts["security"],
                skip_counts["depth"], skip_counts["parse_error"],
                skip_counts["generated"],
            )
            if gitignored_examples:
                logger.info(
                    "Gitignored examples: %s",
                    ", ".join(gitignored_examples[:10]),
                )

        return nodes, edges, content_map
