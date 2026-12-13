"""Contract tests for the synthetic source CSVs. Run: python -m unittest discover -s tests -v"""
import csv
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

EXPECTED = {
    "users.csv": ["user_id", "name", "department", "persona", "country", "created_at"],
    "courses.csv": ["course_id", "course_name", "track", "level", "duration_hours", "language", "created_at"],
    "enrollments.csv": ["enrollment_id", "user_id", "course_id", "status", "enrollment_date", "completion_date"],
    "learning_events.csv": ["event_id", "user_id", "course_id", "event_type", "event_timestamp", "duration_minutes"],
    "feedback.csv": ["feedback_id", "user_id", "course_id", "rating", "comment", "submitted_at"],
}

def load_csv(filename):
    with (RAW / filename).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))

class RawContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = {name: load_csv(name) for name in EXPECTED}

    def test_expected_headers(self):
        for filename, expected in EXPECTED.items():
            with self.subTest(filename=filename):
                with (RAW / filename).open(encoding="utf-8", newline="") as handle:
                    self.assertEqual(next(csv.reader(handle)), expected)

    def test_primary_keys_are_present_and_unique(self):
        keys = {
            "users.csv": "user_id",
            "courses.csv": "course_id",
            "enrollments.csv": "enrollment_id",
            "learning_events.csv": "event_id",
            "feedback.csv": "feedback_id",
        }
        for filename, key in keys.items():
            values = [row[key] for row in self.data[filename]]
            with self.subTest(filename=filename):
                self.assertTrue(all(values))
                self.assertEqual(len(values), len(set(values)))

    def test_foreign_keys_resolve(self):
        users = {row["user_id"] for row in self.data["users.csv"]}
        courses = {row["course_id"] for row in self.data["courses.csv"]}
        for filename in ("enrollments.csv", "learning_events.csv", "feedback.csv"):
            for row in self.data[filename]:
                with self.subTest(filename=filename, row=row):
                    self.assertIn(row["user_id"], users)
                    self.assertIn(row["course_id"], courses)

    def test_enrollment_statuses_follow_the_source_contract(self):
        allowed = {"completed", "in_progress", "cancelled"}
        for row in self.data["enrollments.csv"]:
            self.assertIn(row["status"].strip().lower(), allowed)

    def test_ratings_are_between_one_and_five(self):
        for row in self.data["feedback.csv"]:
            self.assertGreaterEqual(int(row["rating"]), 1)
            self.assertLessEqual(int(row["rating"]), 5)

    def test_durations_are_nonnegative(self):
        for row in self.data["courses.csv"]:
            self.assertGreaterEqual(float(row["duration_hours"]), 0)
        for row in self.data["learning_events.csv"]:
            self.assertGreaterEqual(float(row["duration_minutes"]), 0)

    def test_learning_metric_baselines(self):
        enrollments = self.data["enrollments.csv"]
        completed = [row for row in enrollments if row["status"].strip().lower() == "completed"]
        self.assertEqual(len(enrollments), 10)
        self.assertEqual(len(completed), 7)
        self.assertAlmostEqual(100.0 * len(completed) / len(enrollments), 70.0)

        feedback = self.data["feedback.csv"]
        self.assertEqual(len(feedback), 5)
        self.assertAlmostEqual(sum(int(row["rating"]) for row in feedback) / len(feedback), 4.6)

        events = self.data["learning_events.csv"]
        self.assertEqual(len(events), 10)
        self.assertEqual(len({row["user_id"] for row in events}), 6)
        self.assertEqual(sum(int(row["duration_minutes"]) for row in events), 1025)

    def test_completed_enrollments_have_valid_completion_dates(self):
        for row in self.data["enrollments.csv"]:
            if row["status"].strip().lower() == "completed":
                self.assertTrue(row["completion_date"])
                self.assertGreaterEqual(date.fromisoformat(row["completion_date"]),
                                        date.fromisoformat(row["enrollment_date"]))

if __name__ == "__main__":
    unittest.main()
