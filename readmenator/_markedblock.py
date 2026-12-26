"""Marked blocks inside user-owned text files (.gitignore, .gitattributes).

ReadMenator owns only the lines between its two markers; everything else
in the file belongs to the user and survives every refresh.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Sequence

logger = logging.getLogger(__name__)


def ensure_marked_block(target: Path, begin: str, end: str, lines: Sequence[str]) -> bool:
    """Create or refresh the block between two marker lines.

    Args:
        target: Text file to update; created when missing.
        begin: Opening marker line.
        end: Closing marker line.
        lines: Block content without the markers.

    Returns:
        True when the file was created or changed; False when it was already
        current, is a symlink, or could not be read or written.
    """
    if target.is_symlink():
        logger.warning("Refusing to write through symlink: %s", target)
        return False
    try:
        current = target.read_text(encoding="utf-8", errors="surrogateescape") if target.is_file() else ""
    except OSError:
        return False
    block = "\n".join([begin, *lines, end])
    start, stop = current.find(begin), current.find(end)
    if start >= 0 and stop > start:
        rebuilt = current[:start] + block + (current[stop + len(end):] or "\n")
    else:
        prefix = current.rstrip("\n") + "\n\n" if current.strip() else ""
        rebuilt = prefix + block + "\n"
    if rebuilt == current:
        return False
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(rebuilt, encoding="utf-8", errors="surrogateescape")
    except OSError:
        logger.warning("Could not write %s", target, exc_info=True)
        return False
    return True
