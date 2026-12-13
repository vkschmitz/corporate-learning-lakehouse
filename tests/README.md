# Tests

Run local source contract tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

`test_raw_contracts.py` validates expected CSV headers, primary-key completeness/uniqueness, foreign-key references, rating range, non-negative durations and completed-enrollment date consistency.

GitHub Actions runs these tests on pushes to `main`, pull requests and manual workflow dispatch. These tests validate the committed synthetic source files. Databricks notebook checks validate the Silver tables separately.
