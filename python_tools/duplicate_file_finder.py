#!/usr/bin/env python3
"""Find duplicate files by size and SHA-256 without deleting anything.

Usage: python duplicate_file_finder.py path/to/folder
Only regular files are scanned. Symbolic links are skipped.
"""
from __future__ import annotations

import argparse
import hashlib
from collections import defaultdict
from pathlib import Path


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    """Hash a file incrementally to keep memory use bounded."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(root: Path) -> list[list[Path]]:
    """Group files with identical sizes and SHA-256 hashes."""
    by_size: dict[int, list[Path]] = defaultdict(list)
    for path in root.rglob("*"):
        if path.is_symlink() or not path.is_file():
            continue
        try:
            by_size[path.stat().st_size].append(path)
        except OSError:
            continue

    by_hash: dict[tuple[int, str], list[Path]] = defaultdict(list)
    for size, paths in by_size.items():
        if len(paths) < 2:
            continue
        for path in paths:
            try:
                by_hash[(size, sha256_file(path))].append(path)
            except OSError:
                continue

    return [group for group in by_hash.values() if len(group) > 1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory to scan")
    args = parser.parse_args()

    if not args.directory.is_dir():
        parser.error(f"directory does not exist: {args.directory}")

    groups = find_duplicates(args.directory)
    if not groups:
        print("No duplicate files found.")
        return 0

    for index, group in enumerate(groups, start=1):
        print(f"\nDuplicate group {index}:")
        for path in group:
            print(f"  {path}")
    print(f"\nFound {len(groups)} duplicate group(s). No files were changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
