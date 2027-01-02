# Contributing

Thanks for improving the Git and Python practice lab.

## Scope

Contributions should improve one of the following:

- Accuracy or clarity of a Git/GitHub practice note.
- A small, reusable Python utility.
- Tests, usage examples, or project documentation.

## Development expectations

- Keep changes focused and avoid unrelated formatting churn.
- Use descriptive commit messages.
- Prefer standard-library implementations for the small utilities.
- Keep file-inspection utilities read-only unless a separate write operation is explicitly requested and documented.
- Use temporary files in tests; do not depend on private or personal datasets.

## Verification

Run the test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

Also inspect the patch:

```bash
git diff --check
git status --short
```

## Security and data handling

Never commit API keys, passwords, tokens, personal documents, private datasets, virtual environments, or generated model files. Use synthetic test fixtures for examples.
