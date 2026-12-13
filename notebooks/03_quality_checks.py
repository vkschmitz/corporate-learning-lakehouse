# Databricks notebook source
# MAGIC %md
# MAGIC # 03 | Data quality gates
# MAGIC Executes blocking structural and relationship checks against Silver tables.
# MAGIC A failed critical check raises an exception and must block Gold publication.

# COMMAND ----------
from datetime import datetime, timezone
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "dev_learning")
catalog = dbutils.widgets.get("catalog")
run_id = str(__import__("uuid").uuid4())
checked_at = datetime.now(timezone.utc).isoformat()

def table(name):
    return spark.table(f"{catalog}.silver.{name}")

users = table("users")
courses = table("courses")
enrollments = table("enrollments")
events = table("learning_events")
feedback = table("feedback")

checks = []

def record(check_id, dataset, rule, issue_count, evaluated, severity="ERROR"):
    checks.append({
        "run_id": run_id,
        "check_id": check_id,
        "dataset_name": dataset,
        "rule_name": rule,
        "severity": severity,
        "records_evaluated": int(evaluated),
        "issue_count": int(issue_count),
        "status": "PASS" if int(issue_count) == 0 else "FAIL",
        "checked_at": checked_at,
    })

def count_issues(df):
    return df.count()

def uniqueness(df, key, dataset):
    evaluated = df.count()
    duplicates = df.groupBy(key).count().filter(F.col("count") > 1).count()
    nulls = df.filter(F.col(key).isNull()).count()
    record(f"{dataset}_{key}_unique", dataset, f"{key} must be non-null and unique", duplicates + nulls, evaluated)

for df, key, dataset in [
    (users, "user_id", "users"),
    (courses, "course_id", "courses"),
    (enrollments, "enrollment_id", "enrollments"),
    (events, "event_id", "learning_events"),
    (feedback, "feedback_id", "feedback"),
]:
    uniqueness(df, key, dataset)

record("course_duration_nonnegative", "courses", "duration_hours must be non-negative",
       courses.filter(F.col("duration_hours").isNull() | (F.col("duration_hours") < 0)).count(), courses.count())
record("event_duration_nonnegative", "learning_events", "duration_minutes must be non-negative",
       events.filter(F.col("duration_minutes").isNull() | (F.col("duration_minutes") < 0)).count(), events.count())
record("feedback_rating_range", "feedback", "rating must be between 1 and 5",
       feedback.filter(F.col("rating").isNull() | (~F.col("rating").between(1, 5))).count(), feedback.count())
record("enrollment_status_domain", "enrollments", "status must be an approved value",
       enrollments.filter(~F.col("status").isin("completed", "in_progress", "cancelled")).count(), enrollments.count())
record("completion_date_required", "enrollments", "completed enrollment must have completion_date",
       enrollments.filter((F.col("status") == "completed") & F.col("completion_date").isNull()).count(), enrollments.count())
record("completion_date_order", "enrollments", "completion_date must not precede enrollment_date",
       enrollments.filter(F.col("completion_date") < F.col("enrollment_date")).count(), enrollments.count())

user_keys = users.select("user_id").distinct()
course_keys = courses.select("course_id").distinct()
for dataset, df in [("enrollments", enrollments), ("learning_events", events), ("feedback", feedback)]:
    missing_users = df.join(user_keys, "user_id", "left_anti").count()
    missing_courses = df.join(course_keys, "course_id", "left_anti").count()
    record(f"{dataset}_user_fk", dataset, "user_id must reference Silver users", missing_users, df.count())
    record(f"{dataset}_course_fk", dataset, "course_id must reference Silver courses", missing_courses, df.count())

results = spark.createDataFrame(checks)
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.gold")
(results.write.format("delta").mode("append").saveAsTable(f"{catalog}.gold.data_quality_results"))

display(results.orderBy("status", "dataset_name", "check_id"))

failed = [r for r in checks if r["severity"] == "ERROR" and r["status"] == "FAIL"]
if failed:
    raise RuntimeError(f"{len(failed)} critical data quality checks failed. See {catalog}.gold.data_quality_results, run_id={run_id}")

print(f"All {len(checks)} blocking quality checks passed. run_id={run_id}")
