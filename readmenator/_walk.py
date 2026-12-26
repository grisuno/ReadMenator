"""Pruned project traversal shared by the scanners.

``Path.rglob`` visits every file below ``.git``, ``node_modules``, or a
virtual environment only to discard it afterwards. This walker never
descends into an ignored directory, which dominates the cost of a scan on
projects with large dependency trees.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Callable, Iterable, List, Tuple


def walk_files(root: Path, ignored_names: Iterable[str], skip_directory: Callable[[Path], bool] = lambda _rel: False,
               ) -> Tuple[List[Path], int]:
    """List the files under *root* without entering ignored directories.

    Symlinked directories are never followed; symlinked files are listed
    so callers can count and reject them.

    Args:
        root: Resolved directory to walk.
        ignored_names: Directory names never entered.
        skip_directory: Extra predicate over the root-relative directory.

    Returns:
        Tuple of (files sorted by path, number of pruned directories).
    """
    names = frozenset(ignored_names)
    found: List[Path] = []
    pruned = 0
    for current, directories, files in os.walk(root, followlinks=False):
        base = Path(current)
        relative = base.relative_to(root)
        kept: List[str] = []
        for name in directories:
            if name in names or skip_directory(relative / name):
                pruned += 1
            else:
                kept.append(name)
        directories[:] = kept
        found.extend(base / name for name in files)
    found.sort()
    return found, pruned
