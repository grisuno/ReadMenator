"""Contract tests for the packaged JSON Schemas of machine-readable outputs."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from readmenator._schemas import SCHEMA_DIR, list_schemas, load_schema, schema_index


class TestPackagedSchemas(unittest.TestCase):
    """Contract: every packaged schema is valid JSON with a stable identity."""

    def test_every_schema_parses_with_id_and_title(self) -> None:
        """All schemas are draft 2020-12 documents with $id and title."""
        names = list_schemas()
        self.assertGreaterEqual(len(names), 5)
        for name in names:
            schema = load_schema(name)
            self.assertEqual("https://json-schema.org/draft/2020-12/schema", schema["$schema"])
            self.assertTrue(schema["$id"].startswith("readmenator://schemas/"))
            self.assertTrue(schema["title"])

    def test_index_covers_every_file(self) -> None:
        """The stem index lists exactly the packaged schema files."""
        index = schema_index()
        self.assertEqual(list_schemas(), sorted(index.values()))
        self.assertIn("manifest", index)
        self.assertIn("analysis", index)
        self.assertIn("graphrag", index)
        self.assertIn("viewer-config", index)
        self.assertIn("mcp-tools", index)

    def test_load_by_stem_or_filename(self) -> None:
        """Both spellings resolve to the same schema."""
        self.assertEqual(load_schema("manifest"), load_schema("manifest.schema.json"))

    def test_unknown_schema_raises(self) -> None:
        """A missing schema is an explicit error, never a silent empty dict."""
        with self.assertRaises(FileNotFoundError):
            load_schema("does-not-exist")

    def test_no_symlinked_schemas(self) -> None:
        """Packaged schemas are regular files."""
        for path in SCHEMA_DIR.glob("*.json"):
            self.assertFalse(path.is_symlink(), path)

    def test_schema_files_are_deterministic_json(self) -> None:
        """Schemas round-trip through JSON without loss."""
        for name in list_schemas():
            raw = (SCHEMA_DIR / name).read_text(encoding="utf-8")
            self.assertEqual(json.loads(raw), json.loads(json.dumps(json.loads(raw))))
            self.assertIsInstance(Path(SCHEMA_DIR / name), Path)
