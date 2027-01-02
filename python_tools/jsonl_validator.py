#!/usr/bin/env python3
"""Validate newline-delimited JSON and report malformed line numbers.

Usage: python jsonl_validator.py path/to/events.jsonl
The source file is opened read-only and is never changed.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def validate_jsonl(path: Path) -> list[tuple[int, str]]:
    """Return (line number, error) pairs for invalid non-empty lines."""
    errors: list[tuple[int, str]] = []
    with path.open("r", encoding="utf-8-sig") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append((line_number, exc.msg))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl_file", type=Path, help="Path to a .jsonl file")
    args = parser.parse_args()

    if not args.jsonl_file.is_file():
        parser.error(f"file does not exist: {args.jsonl_file}")

    try:
        errors = validate_jsonl(args.jsonl_file)
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f"Error: {exc}\n")

    if errors:
        print(f"Found {len(errors)} invalid line(s):")
        for line_number, message in errors:
            print(f"  line {line_number}: {message}")
        return 1

    print("Valid JSONL: every non-empty line contains valid JSON.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
