# Tests

Run local source contract tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

`test_raw_contracts.py` validates expected CSV headers, primary-key completeness/uniqueness, foreign-key references, rating range, non-negative durations, completed-enrollment date consistency, approved status values and expected baseline metric totals (10 enrollments, 7 completed, 70% completion, 5 feedback submissions, 4.6 average rating, 10 events, 6 active learners and 1,025 recorded minutes).

GitHub Actions runs these tests on pushes to `main`, pull requests and manual workflow dispatch. These tests validate the committed synthetic source files. Databricks notebook checks validate the Silver tables separately.
