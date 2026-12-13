"""Tests for production-only business taxonomy guardrails."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAG_SQL = ROOT / "sql" / "30_classification_tags.sql"
RUNBOOK = ROOT / "docs" / "governance" / "unity_catalog_setup_runbook.md"


class GovernanceGuardrailTests(unittest.TestCase):
    def test_tag_script_is_read_only(self):
        source = TAG_SQL.read_text(encoding="utf-8")
        executable_lines = [
            line for line in source.splitlines()
            if line.strip() and not line.lstrip().startswith("--")
        ]
        executable_sql = "\n".join(executable_lines)
        self.assertRegex(executable_sql, r"(?i)\bSELECT\b")
        self.assertNotRegex(
            executable_sql,
            r"(?i)\b(ALTER|CREATE|DROP|GRANT|REVOKE|SET\s+TAG)\b",
        )

    def test_tag_script_does_not_assign_business_taxonomy_to_dev(self):
        source = TAG_SQL.read_text(encoding="utf-8")
        self.assertNotRegex(
            source,
            r"(?im)^\s*ALTER\s+TABLE\s+dev_learning\.(bronze|silver|gold)\.",
        )

    def test_runbook_enforces_production_boundary(self):
        source = RUNBOOK.read_text(encoding="utf-8").lower()
        self.assertIn("do not apply official business domain/subdomain tags", source)
        self.assertIn("approved production", source)
        self.assertIn("development gold", source)


if __name__ == "__main__":
    unittest.main()
