#!/usr/bin/env python3
"""Inspect a CSV file and print a compact data-quality report.

Uses only the Python standard library. It does not modify the input file.
Usage: python csv_inspector.py path/to/data.csv
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any


def inspect_csv(path: Path) -> dict[str, Any]:
    """Return dimensions, missing-value counts, and basic numeric summaries."""
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV is empty or has no header row.")

        columns = list(reader.fieldnames)
        counts: Counter[str] = Counter()
        missing: Counter[str] = Counter()
        numeric: dict[str, list[float]] = {name: [] for name in columns}
        rows = 0

        for row in reader:
            rows += 1
            for name in columns:
                value = (row.get(name) or "").strip()
                if not value:
                    missing[name] += 1
                    continue
                try:
                    number = float(value)
                    if math.isfinite(number):
                        numeric[name].append(number)
                except ValueError:
                    pass
                counts[name] += 1

    summaries: dict[str, dict[str, float | int]] = {}
    for name, values in numeric.items():
        if values and len(values) == counts[name]:
            summaries[name] = {
                "count": len(values),
                "min": min(values),
                "max": max(values),
                "mean": sum(values) / len(values),
            }

    return {
        "file": str(path),
        "rows": rows,
        "columns": len(columns),
        "column_names": columns,
        "missing_values": {name: missing[name] for name in columns},
        "numeric_columns": summaries,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="Path to a CSV file")
    args = parser.parse_args()

    if not args.csv_file.is_file():
        parser.error(f"file does not exist: {args.csv_file}")

    try:
        report = inspect_csv(args.csv_file)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
