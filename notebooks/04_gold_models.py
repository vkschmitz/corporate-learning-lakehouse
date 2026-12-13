# Databricks notebook source
# MAGIC %md
# MAGIC # 04 | Gold dimensional model and marts
# MAGIC Builds eight Gold business objects from validated Silver entities.
# MAGIC The notebook checks the latest quality run and validates every output
# MAGIC before publishing. Existing targets are protected unless overwrite is
# MAGIC explicitly enabled through the widget.

# COMMAND ----------
from datetime import datetime, timezone
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "dev_learning")
dbutils.widgets.dropdown("allow_overwrite", "false", ["false", "true"])

catalog = dbutils.widgets.get("catalog").strip()
allow_overwrite = dbutils.widgets.get("allow_overwrite").lower() == "true"
silver = f"{catalog}.silver"
gold = f"{catalog}.gold"

if not catalog or "." in catalog:
    raise ValueError("catalog must be a single Unity Catalog catalog name")

EXPECTED_OBJECTS = [
    "dim_learner",
    "dim_course",
    "fact_enrollment",
    "fact_learning_event",
    "fact_feedback",
    "mart_course_feedback",
    "mart_course_performance",
    "mart_learning_engagement",
]

def table(schema, name):
    return spark.table(f"{catalog}.{schema}.{name}")

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Preflight: require a fully passing latest quality run

# COMMAND ----------
quality_name = f"{gold}.data_quality_results"
if not spark.catalog.tableExists(quality_name):
    raise RuntimeError(
        f"Missing quality results table {quality_name}. Run notebook 03 first."
    )

quality = spark.table(quality_name)
required_quality_columns = {
    "run_id", "check_id", "severity", "status", "checked_at"
}
missing_quality_columns = required_quality_columns - set(quality.columns)
if missing_quality_columns:
    raise RuntimeError(
        f"Quality results schema is missing columns: {sorted(missing_quality_columns)}"
    )

latest_check = quality.agg(F.max("checked_at").alias("latest_checked_at")).first()
latest_checked_at = latest_check["latest_checked_at"]
if latest_checked_at is None:
    raise RuntimeError("Quality results table is empty; Gold publication is blocked.")

latest_rows = quality.filter(F.col("checked_at") == F.lit(latest_checked_at))
latest_run_ids = [r["run_id"] for r in latest_rows.select("run_id").distinct().collect()]
if len(latest_run_ids) != 1:
    raise RuntimeError(
        "Could not identify one unambiguous latest quality run. "
        f"Latest checked_at={latest_checked_at}, run_ids={latest_run_ids}"
    )

latest_run_id = latest_run_ids[0]
latest_results = quality.filter(F.col("run_id") == F.lit(latest_run_id))
quality_summary = latest_results.agg(
    F.count("*").alias("check_count"),
    F.countDistinct("check_id").alias("distinct_check_count"),
    F.sum(F.when(F.col("status") == "FAIL", 1).otherwise(0)).alias("failed_count"),
    F.sum(F.when((F.col("severity") == "ERROR") & (F.col("status") == "FAIL"), 1).otherwise(0)).alias("critical_failed_count"),
).first()

if quality_summary["check_count"] < 17 or quality_summary["distinct_check_count"] != quality_summary["check_count"]:
    raise RuntimeError(
        f"Expected at least 17 distinct checks in latest quality run {latest_run_id}; "
        f"found {quality_summary['check_count']} rows and "
        f"{quality_summary['distinct_check_count']} distinct check IDs. Review notebook 03 output."
    )
if quality_summary["failed_count"] != 0 or quality_summary["critical_failed_count"] != 0:
    raise RuntimeError(
        f"Quality gate failed for run {latest_run_id}: "
        f"checks={quality_summary['check_count']}, "
        f"failed={quality_summary['failed_count']}, "
        f"critical_failed={quality_summary['critical_failed_count']}. Gold publication blocked."
    )

print(
    f"Preflight passed: quality run {latest_run_id}, "
    f"{quality_summary['check_count']} checks passed (minimum required: 17)."
)

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Read Silver sources and construct all eight outputs

# COMMAND ----------
users = table("silver", "users")
courses = table("silver", "courses")
enrollments = table("silver", "enrollments")
events = table("silver", "learning_events")
feedback = table("silver", "feedback")

dim_learner = users.select(
    "user_id", "name", "department", "persona", "country", "created_at"
)

dim_course = courses.select(
    "course_id", "course_name", "track", "level", "duration_hours",
    "language", "created_at"
)

fact_enrollment = (
    enrollments
    .withColumn(
        "days_to_completion",
        F.when(
            F.col("completion_date").isNotNull(),
            F.datediff("completion_date", "enrollment_date")
        )
    )
    .select(
        "enrollment_id", "user_id", "course_id", "status",
        "enrollment_date", "completion_date", "days_to_completion"
    )
)

fact_learning_event = events.select(
    "event_id", "user_id", "course_id", "event_type",
    "event_timestamp", "duration_minutes"
)

fact_feedback = feedback.select(
    "feedback_id", "user_id", "course_id", "rating", "submitted_at"
)

mart_course_feedback = (
    feedback.groupBy("course_id")
    .agg(
        F.countDistinct("feedback_id").alias("feedback_count"),
        F.avg("rating").alias("average_rating")
    )
)

course_enrollment = (
    enrollments.groupBy("course_id")
    .agg(
        F.countDistinct("enrollment_id").alias("enrollment_count"),
        F.countDistinct(
            F.when(F.col("status") == "completed", F.col("enrollment_id"))
        ).alias("completed_enrollment_count")
    )
)

mart_course_performance = (
    courses.select("course_id", "course_name", "track", "level")
    .join(course_enrollment, "course_id", "left")
    .join(mart_course_feedback, "course_id", "left")
    .fillna({
        "enrollment_count": 0,
        "completed_enrollment_count": 0,
        "feedback_count": 0
    })
    .withColumn(
        "completion_rate_pct",
        F.when(
            F.col("enrollment_count") == 0,
            F.lit(None).cast("double")
        ).otherwise(
            100.0 * F.col("completed_enrollment_count") /
            F.col("enrollment_count")
        )
    )
)

event_enriched = (
    events
    .join(users.select("user_id", "department"), "user_id", "left")
    .join(courses.select("course_id", "track"), "course_id", "left")
    .withColumn(
        "activity_month",
        F.date_trunc("month", "event_timestamp").cast("date")
    )
)

mart_learning_engagement = (
    event_enriched
    .groupBy("activity_month", "department", "track")
    .agg(
        F.countDistinct("user_id").alias("active_learners"),
        F.countDistinct("event_id").alias("learning_event_count"),
        F.sum("duration_minutes").alias("recorded_learning_minutes")
    )
)

outputs = {
    "dim_learner": dim_learner,
    "dim_course": dim_course,
    "fact_enrollment": fact_enrollment,
    "fact_learning_event": fact_learning_event,
    "fact_feedback": fact_feedback,
    "mart_course_feedback": mart_course_feedback,
    "mart_course_performance": mart_course_performance,
    "mart_learning_engagement": mart_learning_engagement,
}

if set(outputs) != set(EXPECTED_OBJECTS):
    raise RuntimeError(
        f"Gold output manifest mismatch. Expected={EXPECTED_OBJECTS}, "
        f"actual={sorted(outputs)}"
    )

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Validate all outputs before writing any Gold business table

# COMMAND ----------
PRIMARY_KEYS = {
    "dim_learner": "user_id",
    "dim_course": "course_id",
    "fact_enrollment": "enrollment_id",
    "fact_learning_event": "event_id",
    "fact_feedback": "feedback_id",
    "mart_course_feedback": "course_id",
    "mart_course_performance": "course_id",
}

validation_results = []
for name, df in outputs.items():
    row_count = df.count()
    if row_count == 0:
        raise RuntimeError(f"Gold output {name} is empty; publication blocked.")

    key = PRIMARY_KEYS.get(name)
    if key:
        null_keys = df.filter(F.col(key).isNull()).count()
        duplicate_keys = (
            df.groupBy(key).count().filter(F.col("count") > 1).count()
        )
        if null_keys or duplicate_keys:
            raise RuntimeError(
                f"Gold output {name} failed key validation: "
                f"null_keys={null_keys}, duplicate_keys={duplicate_keys}."
            )

    validation_results.append({
        "object_name": name,
        "row_count": row_count,
        "primary_key": key or "composite: activity_month, department, track",
    })

# Referential integrity checks for facts.
learner_keys = dim_learner.select("user_id").distinct()
course_keys = dim_course.select("course_id").distinct()

for name in ["fact_enrollment", "fact_learning_event", "fact_feedback"]:
    df = outputs[name]
    missing_learners = df.join(learner_keys, "user_id", "left_anti").count()
    missing_courses = df.join(course_keys, "course_id", "left_anti").count()
    if missing_learners or missing_courses:
        raise RuntimeError(
            f"Gold output {name} failed referential integrity: "
            f"missing_learners={missing_learners}, "
            f"missing_courses={missing_courses}."
        )

print("All eight Gold outputs passed pre-publication validation.")
for item in validation_results:
    print(item)

# COMMAND ----------
# MAGIC %md
# MAGIC ## 4. Publish Gold outputs
# MAGIC By default, existing target tables are protected. Set allow_overwrite=true
# MAGIC only for an intentional rerun after reviewing the existing objects.
# MAGIC Writes occur table by table, not as one cross-table transaction. If a write
# MAGIC fails partway through, inspect the published objects before an intentional rerun.

# COMMAND ----------
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {gold}")

existing_targets = [
    f"{gold}.{name}"
    for name in EXPECTED_OBJECTS
    if spark.catalog.tableExists(f"{gold}.{name}")
]

if existing_targets and not allow_overwrite:
    raise RuntimeError(
        "Gold target tables already exist and overwrite is disabled. "
        "Review these objects; set allow_overwrite=true only for an intentional "
        f"replacement: {existing_targets}"
    )

write_mode = "overwrite" if allow_overwrite else "errorifexists"
published_at = datetime.now(timezone.utc).isoformat()

for name in EXPECTED_OBJECTS:
    writer = outputs[name].write.format("delta").mode(write_mode)
    if allow_overwrite:
        writer = writer.option("overwriteSchema", "true")
    writer.saveAsTable(f"{gold}.{name}")
    print(f"Published {gold}.{name}: {outputs[name].count()} rows")

# COMMAND ----------
# MAGIC %md
# MAGIC ## 5. Post-publication inventory

# COMMAND ----------
published = []
for name in EXPECTED_OBJECTS:
    full_name = f"{gold}.{name}"
    if not spark.catalog.tableExists(full_name):
        raise RuntimeError(f"Post-publication validation failed: {full_name} is missing.")
    df = spark.table(full_name)
    published.append({
        "object_name": full_name,
        "row_count": df.count(),
        "columns": len(df.columns),
        "status": "PASS",
    })

if len(published) != 8:
    raise RuntimeError(f"Expected 8 published Gold objects; found {len(published)}.")

print(f"Gold publication completed at {published_at}.")
for item in published:
    print(item)
