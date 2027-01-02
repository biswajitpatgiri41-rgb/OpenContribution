from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python_tools"))

from csv_inspector import inspect_csv
from duplicate_file_finder import find_duplicates
from jsonl_validator import validate_jsonl


class PythonUtilityTests(unittest.TestCase):
    def test_csv_inspector_reports_shape_missing_and_numeric_summary(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.csv"
            path.write_text("name,score\nA,10\nB,\nC,20\n", encoding="utf-8")
            report = inspect_csv(path)

        self.assertEqual(report["rows"], 3)
        self.assertEqual(report["columns"], 2)
        self.assertEqual(report["missing_values"]["score"], 1)
        self.assertEqual(report["numeric_columns"]["score"]["mean"], 15.0)

    def test_jsonl_validator_reports_invalid_line_number(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.jsonl"
            path.write_text('{"ok": true}\nnot-json\n\n42\n', encoding="utf-8")
            errors = validate_jsonl(path)

        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0][0], 2)

    def test_duplicate_finder_groups_identical_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "first.txt").write_text("same content", encoding="utf-8")
            (root / "second.txt").write_text("same content", encoding="utf-8")
            (root / "different.txt").write_text("other content", encoding="utf-8")
            groups = find_duplicates(root)

        self.assertEqual(len(groups), 1)
        self.assertEqual({path.name for path in groups[0]}, {"first.txt", "second.txt"})


if __name__ == "__main__":
    unittest.main()
