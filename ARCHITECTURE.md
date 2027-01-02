# Repository Architecture

This repository has two independent learning areas. They share Git history and project conventions, but the Python utilities do not depend on the Git practice notes.

## 1. Git and GitHub learning material

- `PRACTICE_LOG.md` contains short, numbered exercises.
- Each exercise explains one Git concept and includes a command to inspect or practice it.
- Examples that can discard work, rewrite history, or affect shared branches include a safety note.

## 2. Python utilities

The `python_tools/` directory contains standalone command-line programs:

- `csv_inspector.py` reads CSV rows and reports shape, missing values, and numeric summaries.
- `jsonl_validator.py` parses non-empty JSON Lines records and reports malformed line numbers.
- `duplicate_file_finder.py` hashes regular files and groups exact duplicates without changing them.

The utilities use only the Python standard library. They do not share mutable state or write to the inspected input paths.

## 3. Tests

`tests/test_python_tools.py` exercises the CSV, JSONL, and duplicate-detection functions with temporary test data. The tests should never require real user datasets.

Run all tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

## 4. Repository boundaries

- Keep sample data synthetic and small.
- Do not commit local credentials, environment files, virtual environments, caches, or downloaded model weights.
- Keep new utilities independent where practical; introduce third-party dependencies only when the standard library is insufficient.
- Document destructive behavior before adding it. The existing duplicate finder is intentionally read-only.
