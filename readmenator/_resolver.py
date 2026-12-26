"""Import path resolver for the readmenator knowledge graph.

Maps raw import strings (e.g. ``"os"``, ``"../utils"``, ``"java.util.List"``)
to actual file node IDs within the scanned project so that dependency-
tracing operations work on concrete files rather than opaque strings.
"""

from __future__ import annotations

import posixpath
import re
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from readmenator._config import Config


class ImportResolver:
    """Resolves raw import strings to project file paths.

    Uses heuristics tuned to each language's import conventions:
    Python dots to slashes, Java dots to directory separators,
    relative-path resolution, and extensionless module detection.
    """

    _PYTHON_STDLIB: Set[str] = {
        "abc", "aifc", "argparse", "array", "ast", "asynchat", "asyncio",
        "asyncore", "atexit", "audioop", "base64", "bdb", "binascii", "binhex",
        "bisect", "builtins", "bz2", "calendar", "cgi", "cgitb", "chunk",
        "cmath", "cmd", "code", "codecs", "codeop", "collections", "colorsys",
        "compileall", "concurrent", "configparser", "contextlib", "contextvars",
        "copy", "copyreg", "cProfile", "crypt", "csv", "ctypes", "curses",
        "dataclasses", "datetime", "dbm", "decimal", "difflib", "dis",
        "distutils", "doctest", "email", "encodings", "enum", "errno",
        "faulthandler", "fcntl", "filecmp", "fileinput", "fnmatch", "formatter",
        "fractions", "ftplib", "functools", "gc", "getopt", "getpass",
        "gettext", "glob", "grp", "gzip", "hashlib", "heapq", "hmac", "html",
        "http", "idlelib", "imaplib", "imghdr", "imp", "importlib", "inspect",
        "io", "ipaddress", "itertools", "json", "keyword", "lib2to3", "linecache",
        "locale", "logging", "lzma", "mailbox", "mailcap", "marshal", "math",
        "mimetypes", "mmap", "modulefinder", "multiprocessing", "netrc", "nis",
        "nntplib", "numbers", "operator", "optparse", "os", "ossaudiodev",
        "parser", "pathlib", "pdb", "pickle", "pickletools", "pipes", "pkgutil",
        "platform", "plistlib", "poplib", "posix", "posixpath", "pprint",
        "profile", "pstats", "pty", "pwd", "py_compile", "pyclbr", "pydoc",
        "queue", "quopri", "random", "re", "readline", "reprlib", "resource",
        "rlcompleter", "runpy", "sched", "secrets", "select", "selectors",
        "shelve", "shlex", "shutil", "signal", "site", "smtpd", "smtplib",
        "sndhdr", "socket", "socketserver", "spwd", "sqlite3", "ssl", "stat",
        "statistics", "string", "stringprep", "struct", "subprocess", "sunau",
        "symbol", "symtable", "sys", "sysconfig", "syslog", "tabnanny",
        "tarfile", "telnetlib", "tempfile", "termios", "test", "textwrap",
        "threading", "time", "timeit", "tkinter", "token", "tokenize",
        "trace", "traceback", "tracemalloc", "tty", "turtle", "turtledemo",
        "types", "typing", "unicodedata", "unittest", "urllib", "uu",
        "uuid", "venv", "warnings", "wave", "weakref", "webbrowser",
        "winreg", "winsound", "wsgiref", "xdrlib", "xml", "xmlrpc",
        "zipapp", "zipfile", "zipimport", "zlib",
    }

    def __init__(
        self,
        file_ids: List[str],
        root: str = ".",
        extensions: Optional[Tuple[str, ...]] = None,
        include_dirs: Optional[Tuple[str, ...]] = None,
    ):
        """Initialise the resolver with all known file paths.

        Args:
            file_ids: List of relative file paths from the scan.
            root: Root directory for relative-path resolution.
            extensions: Known source extensions, defaults to Config.
            include_dirs: Extra include search dirs (``-I`` style).
        """
        self._file_ids: Set[str] = set(file_ids)
        self._root: str = root
        self._extensions: Tuple[str, ...] = extensions or Config().SUPPORTED_EXTENSIONS
        self._include_dirs: Tuple[str, ...] = include_dirs or Config().SCAN_INCLUDE_DIRS
        self._stem_index: Dict[str, List[str]] = self._build_stem_index(file_ids)
        self._dir_index: Dict[str, Set[str]] = self._build_dir_index(file_ids)
        self._basename_index: Dict[str, List[str]] = {}
        for fid in sorted(self._file_ids):
            self._basename_index.setdefault(fid.split("/")[-1], []).append(fid)
        self._resolved: Dict[Tuple[str, str], Optional[str]] = {}

    def _build_stem_index(self, file_ids: List[str]) -> Dict[str, List[str]]:
        """Map file stems (without extension) to their full paths."""
        index: Dict[str, List[str]] = {}
        for fid in file_ids:
            stem = Path(fid).stem
            if stem not in index:
                index[stem] = []
            index[stem].append(fid)
        return index

    def _build_dir_index(self, file_ids: List[str]) -> Dict[str, Set[str]]:
        """Map directory paths to the files they contain."""
        index: Dict[str, Set[str]] = {}
        for fid in file_ids:
            parent = str(Path(fid).parent)
            if parent not in index:
                index[parent] = set()
            index[parent].add(fid)
        for key in list(index.keys()):
            parts = key.split("/") if key != "." else []
            for i in range(1, len(parts) + 1):
                prefix = "/".join(parts[:i])
                if prefix not in index:
                    index[prefix] = set()
                index[prefix].update(index[key])
        return index

    def resolve(self, import_str: str, source_file: str = "") -> Optional[str]:
        """Resolve an import string to a concrete project file path.

        Args:
            import_str: The raw import string from the parser.
            source_file: The file that contains the import (for relative resolution).

        Returns:
            Matching file node ID or ``None`` if no match found.
        """
        if not import_str:
            return None
        key = (import_str, posixpath.dirname(source_file) if source_file else "")
        if key not in self._resolved:
            self._resolved[key] = self._resolve_uncached(import_str, source_file)
        return self._resolved[key]

    def _resolve_uncached(self, import_str: str, source_file: str) -> Optional[str]:
        """Try every resolution strategy in precedence order.

        Only the directory of *source_file* takes part in resolution, which
        is what makes the per-directory memo of resolve() exact.

        Args:
            import_str: Non-empty raw import string.
            source_file: The file that contains the import.

        Returns:
            Matching file node ID or ``None``.
        """
        raw = import_str[4:] if import_str.startswith("sys:") else import_str

        candidate = self._resolve_include_dirs(raw)
        if candidate:
            return candidate

        candidate = self._resolve_relative(raw, source_file)
        if candidate:
            return candidate

        candidate = self._resolve_extensionless(raw, source_file)
        if candidate:
            return candidate

        candidate = self._resolve_directory_init(raw, source_file)
        if candidate:
            return candidate

        candidate = self._resolve_root_package(raw)
        if candidate:
            return candidate

        candidate = self._resolve_module_dotpath(raw)
        if candidate:
            return candidate

        candidate = self._resolve_suffix_match(raw)
        if candidate:
            return candidate

        candidate = self._resolve_basename_match(raw)
        if candidate:
            return candidate

        candidate = self._resolve_stem_match(raw)
        if candidate:
            return candidate

        return None

    def resolve_all(self, import_str: str, source_file: str = "") -> List[str]:
        """Resolve *import_str* to all possible matching project file paths.

        Args:
            import_str: The raw import string.
            source_file: The file that contains the import.

        Returns:
            List of matching file node IDs (may be empty).
        """
        results: List[str] = []
        result = self.resolve(import_str, source_file)
        if result:
            results.append(result)
        return results

    def _resolve_include_dirs(self, import_str: str) -> Optional[str]:
        """Resolve *import_str* against configured ``-I`` include dirs.

        Args:
            import_str: Raw header path without ``sys:`` prefix.

        Returns:
            Matching file node ID or ``None``.
        """
        if not self._include_dirs:
            return None
        clean = import_str.lstrip("/")
        for inc in self._include_dirs:
            base = inc.strip().strip("/")
            cand = f"{base}/{clean}" if base else clean
            cand = posixpath.normpath(cand)
            if cand in self._file_ids:
                return cand
        return None

    def _resolve_relative(self, import_str: str, source_file: str) -> Optional[str]:
        """Resolve a relative import (starts with ``.`` or ``..``)."""
        if not import_str.startswith("."):
            return self._resolve_verbatim(import_str, source_file)
        source_dir = str(Path(source_file).parent) if source_file else ""
        base = Path(source_dir) if source_dir != "." else Path("")
        candidate_path = posixpath.normpath((base / import_str).as_posix())
        if candidate_path in self._file_ids:
            return candidate_path
        for ext in self._extensions:
            with_ext = candidate_path + ext
            if with_ext in self._file_ids:
                return with_ext
        init_path = f"{candidate_path}/__init__.py"
        if init_path in self._file_ids:
            return init_path
        return None

    def _resolve_verbatim(self, import_str: str, source_file: str) -> Optional[str]:
        """Resolve a path-like import verbatim against the source directory.

        Covers quoted C-family includes such as ``"utils.h"`` or
        ``"lib/net.h"`` which name a project file relative to the
        including file.
        """
        source_dir = str(Path(source_file).parent) if source_file else ""
        if "/" not in import_str and "." not in import_str:
            return None
        if source_dir and source_dir != ".":
            candidate = posixpath.normpath(f"{source_dir}/{import_str}")
        else:
            candidate = posixpath.normpath(import_str)
        if candidate in self._file_ids:
            return candidate
        return None

    def _resolve_extensionless(self, import_str: str, source_file: str) -> Optional[str]:
        """Resolve a bare module name by appending known extensions."""
        source_dir = str(Path(source_file).parent) if source_file else ""
        for ext in self._extensions:
            candidate = f"{source_dir}/{import_str}{ext}" if source_dir and source_dir != "." else f"{import_str}{ext}"
            if candidate in self._file_ids:
                return candidate
        return None

    def _resolve_directory_init(self, import_str: str, source_file: str) -> Optional[str]:
        """Resolve as a package directory with __init__ or index file."""
        source_dir = str(Path(source_file).parent) if source_file else ""
        base = f"{source_dir}/{import_str}" if source_dir and source_dir != "." else import_str
        for init_name in ("__init__.py", "index.js", "index.ts", "mod.rs", "lib.rs"):
            candidate = f"{base}/{init_name}"
            if candidate in self._file_ids:
                return candidate
        return None

    def _resolve_root_package(self, import_str: str) -> Optional[str]:
        """Resolve a bare top-level name to a root package ``__init__.py``.

        Python prefers a package directory over a same-named module, so
        ``import pkg`` must map to ``pkg/__init__.py`` even when a
        ``pkg.py`` launcher shim exists; stem matching would otherwise
        pick the shim and fabricate dependency cycles.
        """
        if not import_str or any(sep in import_str for sep in ("/", ".", "\\")):
            return None
        candidate = f"{import_str}/__init__.py"
        if candidate in self._file_ids:
            return candidate
        return None

    def _resolve_module_dotpath(self, import_str: str) -> Optional[str]:
        """Resolve a dotted module path (Python/Java convention)."""
        if "." not in import_str:
            return None
        if import_str.startswith("."):
            return None
        parts = import_str.split(".")
        if any(p in self._PYTHON_STDLIB for p in parts[:1]):
            return None
        candidate_path = "/".join(parts)
        candidates = [
            f"{candidate_path}.py",
            f"{candidate_path}/__init__.py",
            f"{candidate_path}.js",
            f"{candidate_path}/index.js",
            candidate_path,
        ]
        for candidate in candidates:
            if candidate in self._file_ids:
                return candidate
        return None

    def _resolve_suffix_match(self, import_str: str) -> Optional[str]:
        """Match a slash-qualified include against project path suffixes.

        Covers include-directory style references such as
        ``"kernel/mm.h"`` mapping to ``"include/kernel/mm.h"``. Only
        unambiguous matches resolve.
        """
        if "/" not in import_str:
            return None
        wanted = "/" + import_str.lstrip("/")
        siblings = self._basename_index.get(wanted.split("/")[-1], [])
        matches = [fid for fid in siblings if fid.endswith(wanted)]
        if len(matches) == 1:
            return matches[0]
        return None

    def _resolve_basename_match(self, import_str: str) -> Optional[str]:
        """Match by exact file basename including extension.

        Covers the classic C pair pattern where ``kernel.h`` is
        included but ``kernel.c`` shares its stem: stem matching
        stays ambiguous while the basename is unique. Only
        unambiguous matches resolve.
        """
        clean = import_str.split("/")[-1]
        if "." not in clean:
            return None
        matches = self._basename_index.get(clean, [])
        if len(matches) == 1:
            return matches[0]
        return None

    def _resolve_stem_match(self, import_str: str) -> Optional[str]:
        """Match by file stem only (last resort)."""
        clean_name = import_str.split("/")[-1]
        clean_name = self._strip_extension(clean_name)
        matches = self._stem_index.get(clean_name, [])
        if len(matches) == 1:
            return matches[0]
        return None

    def _strip_extension(self, name: str) -> str:
        """Remove a trailing known source extension from a file name.

        Args:
            name: Base file name which may carry an extension.

        Returns:
            The file stem used for stem index lookups.
        """
        lowered = name.lower()
        for ext in self._extensions:
            if lowered.endswith(ext.lower()) and len(name) > len(ext):
                stem = name[: -len(ext)]
                if "." not in stem:
                    return stem
        return name.split(".")[-1] if "." in name else name
