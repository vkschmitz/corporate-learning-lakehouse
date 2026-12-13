# Databricks notebook source
# MAGIC %md
# MAGIC # 02 | Silver standardization
# MAGIC Standardizes types and text, normalizes enrollment status, and publishes typed Delta tables.

# COMMAND ----------
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "dev_learning")
catalog = dbutils.widgets.get("catalog")

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.silver")

def source(table):
    return spark.table(f"{catalog}.bronze.{table}")

def publish(df, table):
    (df.write.format("delta").mode("overwrite").option("overwriteSchema", "true")
       .saveAsTable(f"{catalog}.silver.{table}"))

users = (
    source("users")
    .select(
        F.trim("user_id").alias("user_id"),
        F.trim("name").alias("name"),
        F.trim("department").alias("department"),
        F.trim("persona").alias("persona"),
        F.trim("country").alias("country"),
        F.to_date("created_at").alias("created_at"),
        "_ingested_at", "_source_file", "_batch_id"
    )
)
courses = (
    source("courses")
    .select(
        F.trim("course_id").alias("course_id"),
        F.trim("course_name").alias("course_name"),
        F.trim("track").alias("track"),
        F.trim("level").alias("level"),
        F.col("duration_hours").cast("decimal(10,2)").alias("duration_hours"),
        F.trim("language").alias("language"),
        F.to_date("created_at").alias("created_at"),
        "_ingested_at", "_source_file", "_batch_id"
    )
)
enrollments = (
    source("enrollments")
    .select(
        F.trim("enrollment_id").alias("enrollment_id"),
        F.trim("user_id").alias("user_id"),
        F.trim("course_id").alias("course_id"),
        F.lower(F.trim("status")).alias("status"),
        F.to_date("enrollment_date").alias("enrollment_date"),
        F.to_date("completion_date").alias("completion_date"),
        "_ingested_at", "_source_file", "_batch_id"
    )
    .withColumn(
        "status",
        F.when(F.col("status").isin("completed", "in_progress", "cancelled"), F.col("status"))
         .otherwise(F.lit("unknown"))
    )
)
events = (
    source("learning_events")
    .select(
        F.trim("event_id").alias("event_id"),
        F.trim("user_id").alias("user_id"),
        F.trim("course_id").alias("course_id"),
        F.lower(F.trim("event_type")).alias("event_type"),
        F.to_timestamp("event_timestamp").alias("event_timestamp"),
        F.col("duration_minutes").cast("decimal(10,2)").alias("duration_minutes"),
        "_ingested_at", "_source_file", "_batch_id"
    )
)
feedback = (
    source("feedback")
    .select(
        F.trim("feedback_id").alias("feedback_id"),
        F.trim("user_id").alias("user_id"),
        F.trim("course_id").alias("course_id"),
        F.col("rating").cast("int").alias("rating"),
        F.col("comment").alias("comment"),
        F.to_date("submitted_at").alias("submitted_at"),
        "_ingested_at", "_source_file", "_batch_id"
    )
)

for df, table in [
    (users, "users"),
    (courses, "courses"),
    (enrollments, "enrollments"),
    (events, "learning_events"),
    (feedback, "feedback"),
]:
    publish(df, table)
    print(f"Published {catalog}.silver.{table}: {df.count()} rows")

print("Silver standardization completed. Run notebook 03 before publishing Gold.")
