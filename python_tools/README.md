# Python Utilities

Small, practical command-line tools for data handling and everyday development.
All scripts use only the Python standard library and work with Python 3.10+.

## Tools

### 1. CSV Inspector

Summarizes a CSV file's row/column counts, missing values, and basic numeric
statistics. It reads the input only; it does not edit the dataset.

    python csv_inspector.py data.csv

### 2. JSONL Validator

Checks each non-empty line in a JSON Lines file and reports malformed line
numbers. Useful when preparing logs or datasets for machine-learning pipelines.

    python jsonl_validator.py records.jsonl

### 3. Duplicate File Finder

Finds byte-identical files using file size and SHA-256. It prints duplicate
groups but never deletes, moves, or modifies files.

    python duplicate_file_finder.py ./downloads

## Notes

- Run commands from this directory, or provide the script's full path.
- Use python --version to check your interpreter.
- These tools are intentionally dependency-free.
- Review paths and reports before taking any manual action.
