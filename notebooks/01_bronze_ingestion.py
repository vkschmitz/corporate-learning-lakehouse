# Databricks notebook source
# MAGIC %md
# MAGIC # 01 | Bronze ingestion
# MAGIC Reads the five synthetic CSV files from a Unity Catalog Volume and appends ingestion metadata.
# MAGIC This starter implementation uses a full refresh for reproducibility. Do not use it as an
# MAGIC incremental production pattern without adding source versioning and deduplication.

# COMMAND ----------
from datetime import datetime, timezone
from uuid import uuid4

from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "dev_learning")
dbutils.widgets.text("source_path", "/Volumes/dev_learning/bronze/landing/raw")
dbutils.widgets.dropdown("load_mode", "full_refresh", ["full_refresh"])

catalog = dbutils.widgets.get("catalog")
source_path = dbutils.widgets.get("source_path").rstrip("/")
load_mode = dbutils.widgets.get("load_mode")

if load_mode != "full_refresh":
    raise ValueError("Only full_refresh is implemented in this starter pipeline.")

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.bronze")
batch_id = str(uuid4())
source_system = "synthetic_lms"

sources = {
    "users": "user_id",
    "courses": "course_id",
    "enrollments": "enrollment_id",
    "learning_events": "event_id",
    "feedback": "feedback_id",
}

for table_name, primary_key in sources.items():
    file_path = f"{source_path}/{table_name}.csv"
    df = (
        spark.read
        .option("header", True)
        .option("mode", "FAILFAST")
        .csv(file_path)
        .withColumn("_ingested_at", F.current_timestamp())
        .withColumn("_source_file", F.lit(f"{table_name}.csv"))
        .withColumn("_source_system", F.lit(source_system))
        .withColumn("_batch_id", F.lit(batch_id))
    )

    if primary_key not in df.columns:
        raise ValueError(f"Required key {primary_key} missing from {file_path}")

    (
        df.write
        .format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .saveAsTable(f"{catalog}.bronze.{table_name}")
    )

    print(f"Loaded {table_name}: {df.count()} rows, batch_id={batch_id}")

print(f"Bronze full refresh completed. batch_id={batch_id}")
