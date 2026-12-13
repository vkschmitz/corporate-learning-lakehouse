# Databricks notebook source
# MAGIC %md
# MAGIC # 04 | Gold dimensional model and marts
# MAGIC Builds conformed dimensions, facts and pre-aggregated marts. Fact tables are aggregated
# MAGIC independently before joining to avoid fan-out between enrollments and feedback.

# COMMAND ----------
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "dev_learning")
catalog = dbutils.widgets.get("catalog")
gold = f"{catalog}.gold"
silver = f"{catalog}.silver"

def read(name):
    return spark.table(f"{silver}.{name}")

def publish(df, name):
    (df.write.format("delta").mode("overwrite").option("overwriteSchema", "true")
       .saveAsTable(f"{gold}.{name}"))

users = read("users")
courses = read("courses")
enrollments = read("enrollments")
events = read("learning_events")
feedback = read("feedback")

dim_learner = users.select("user_id", "name", "department", "persona", "country", "created_at")
dim_course = courses.select("course_id", "course_name", "track", "level", "duration_hours", "language", "created_at")

fact_enrollment = (
    enrollments
    .withColumn("days_to_completion",
        F.when(F.col("completion_date").isNotNull(),
               F.datediff("completion_date", "enrollment_date")))
    .select("enrollment_id", "user_id", "course_id", "status",
            "enrollment_date", "completion_date", "days_to_completion")
)
fact_learning_event = events.select(
    "event_id", "user_id", "course_id", "event_type", "event_timestamp", "duration_minutes"
)
fact_feedback = feedback.select(
    "feedback_id", "user_id", "course_id", "rating", "submitted_at"
)

feedback_mart = (
    feedback.groupBy("course_id")
    .agg(
        F.countDistinct("feedback_id").alias("feedback_count"),
        F.avg("rating").alias("average_rating")
    )
)
publish(feedback_mart, "mart_course_feedback")

course_enrollment = (
    enrollments.groupBy("course_id")
    .agg(
        F.countDistinct("enrollment_id").alias("enrollment_count"),
        F.countDistinct(F.when(F.col("status") == "completed", F.col("enrollment_id"))).alias("completed_enrollment_count")
    )
)
mart_course_performance = (
    courses.select("course_id", "course_name", "track", "level")
    .join(course_enrollment, "course_id", "left")
    .join(feedback_mart, "course_id", "left")
    .fillna({"enrollment_count": 0, "completed_enrollment_count": 0, "feedback_count": 0})
    .withColumn(
        "completion_rate_pct",
        F.when(F.col("enrollment_count") == 0, F.lit(None))
         .otherwise(100.0 * F.col("completed_enrollment_count") / F.col("enrollment_count"))
    )
)
publish(mart_course_performance, "mart_course_performance")

event_enriched = (
    events.join(users.select("user_id", "department"), "user_id", "left")
          .join(courses.select("course_id", "track"), "course_id", "left")
          .withColumn("activity_month", F.date_trunc("month", "event_timestamp").cast("date"))
)
mart_learning_engagement = (
    event_enriched.groupBy("activity_month", "department", "track")
    .agg(
        F.countDistinct("user_id").alias("active_learners"),
        F.countDistinct("event_id").alias("learning_event_count"),
        F.sum("duration_minutes").alias("recorded_learning_minutes")
    )
)
publish(mart_learning_engagement, "mart_learning_engagement")

for df, name in [
    (dim_learner, "dim_learner"),
    (dim_course, "dim_course"),
    (fact_enrollment, "fact_enrollment"),
    (fact_learning_event, "fact_learning_event"),
    (fact_feedback, "fact_feedback"),
]:
    publish(df, name)
    print(f"Published {gold}.{name}: {df.count()} rows")

print("Gold model publication completed.")
