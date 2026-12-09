"""Packaged JSON Schemas for readmenator machine-readable outputs.

Agents consume MANIFEST.json, analysis.json, the GraphRAG index, the viewer
configuration, and the MCP tool catalogue. Shipping their schemas inside
the package means an agent can validate what it reads without network
access and without guessing field names.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

SCHEMA_DIR = Path(__file__).resolve().parent


def list_schemas() -> List[str]:
    """Return the packaged schema filenames, sorted.

    Returns:
        Names such as ``manifest.schema.json``.
    """
    return sorted(path.name for path in SCHEMA_DIR.glob("*.schema.json"))


def load_schema(name: str) -> Dict[str, object]:
    """Load one packaged schema by filename or stem.

    Args:
        name: ``manifest``, ``manifest.schema.json``, or any packaged name.

    Returns:
        Parsed JSON schema.

    Raises:
        FileNotFoundError: When no packaged schema matches.
    """
    filename = name if name.endswith(".json") else f"{name}.schema.json"
    path = SCHEMA_DIR / filename
    if not path.is_file() or path.is_symlink():
        raise FileNotFoundError(f"No packaged schema named {name!r}")
    return json.loads(path.read_text(encoding="utf-8"))


def schema_index() -> Dict[str, str]:
    """Return a stable name-to-filename index of the packaged schemas.

    Returns:
        Mapping of schema stem to filename.
    """
    return {name.replace(".schema.json", ""): name for name in list_schemas()}
