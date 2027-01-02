# Git and Python Practice Lab

A compact learning repository for two related areas:

1. **Git and GitHub workflows** — practical notes on commits, branches, reviews, history, recovery, and repository maintenance.
2. **Small Python utilities** — dependency-free command-line tools for inspecting datasets and validating files.

The aim is to keep examples small, reproducible, and easy to review.

## Repository contents

| Path | Purpose |
| --- | --- |
| [PRACTICE_LOG.md](PRACTICE_LOG.md) | 80 numbered Git/GitHub practice notes with commands and safety context |
| [python_tools/](python_tools/) | CSV inspection, JSONL validation, and duplicate-file discovery |
| [tests/](tests/) | Unit tests for the Python utilities |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Repository boundaries and development flow |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribution and verification expectations |

## Python utilities

All utilities use the Python standard library and read input files without modifying them.

- **CSV Inspector** — reports dataset dimensions, missing-value counts, and numeric summaries.
- **JSONL Validator** — reports malformed non-empty JSON Lines records with their line numbers.
- **Duplicate File Finder** — groups byte-identical files by size and SHA-256; it never deletes or moves files.

Usage instructions and examples are in [python_tools/README.md](python_tools/README.md).

## Run the tests

Python 3.10 or later is recommended. From the repository root:

```bash
python -m unittest discover -s tests -v
```

Run an individual utility from its directory:

```bash
python python_tools/csv_inspector.py path/to/data.csv
python python_tools/jsonl_validator.py path/to/records.jsonl
python python_tools/duplicate_file_finder.py path/to/folder
```

## Development workflow

1. Create a focused branch for one exercise or utility improvement.
2. Keep each change small and describe its purpose in the commit message.
3. Add or update tests when behavior changes.
4. Run the test suite and inspect `git diff --check`.
5. Never commit local datasets containing private information, virtual environments, generated model weights, API keys, or other secrets.

## Notes

The root-level `new_file.py` and `train.py` are retained as earlier practice files and are not part of the documented utility interface or test suite. The actively maintained tools live in `python_tools/`.
