"""Static contract tests for the Gold notebook's safety and output manifest."""
import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "04_gold_models.py"

EXPECTED_GOLD_OBJECTS = {
    "dim_learner",
    "dim_course",
    "fact_enrollment",
    "fact_learning_event",
    "fact_feedback",
    "mart_course_feedback",
    "mart_course_performance",
    "mart_learning_engagement",
}


class GoldNotebookContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = NOTEBOOK.read_text(encoding="utf-8")
        cls.python_source = "\n".join(
            line for line in cls.source.splitlines()
            if not line.startswith("# MAGIC") and not line.startswith("# COMMAND")
        )
        cls.tree = ast.parse(cls.python_source)

    def test_notebook_python_syntax(self):
        self.assertIsNotNone(self.tree)

    def test_expected_eight_gold_outputs_are_declared(self):
        match = re.search(
            r"EXPECTED_OBJECTS\s*=\s*\[(.*?)\]",
            self.source,
            flags=re.DOTALL,
        )
        self.assertIsNotNone(match)
        declared = set(re.findall(r'"([a-z_]+)"', match.group(1)))
        self.assertEqual(declared, EXPECTED_GOLD_OBJECTS)

    def test_latest_quality_gate_precedes_publication(self):
        self.assertIn("data_quality_results", self.source)
        self.assertIn("quality_summary[\"check_count\"] != 17", self.source)
        self.assertIn("quality_summary[\"failed_count\"] != 0", self.source)
        self.assertLess(
            self.source.index("Preflight passed"),
            self.source.index("## 4. Publish Gold outputs"),
        )

    def test_existing_targets_are_protected_by_default(self):
        self.assertIn('dbutils.widgets.dropdown("allow_overwrite", "false"', self.source)
        self.assertIn("if existing_targets and not allow_overwrite:", self.source)
        self.assertIn('write_mode = "overwrite" if allow_overwrite else "errorifexists"', self.source)

    def test_all_outputs_validated_before_first_write(self):
        self.assertLess(
            self.source.index("All eight Gold outputs passed pre-publication validation."),
            self.source.index("writer.saveAsTable"),
        )

    def test_notebook_does_not_drop_or_truncate_objects(self):
        forbidden = re.compile(r"\b(DROP\s+TABLE|DROP\s+SCHEMA|TRUNCATE\s+TABLE)\b", re.I)
        self.assertIsNone(forbidden.search(self.source))


if __name__ == "__main__":
    unittest.main()
