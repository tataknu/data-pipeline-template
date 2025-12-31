# Databricks notebook source
# MAGIC %md
# MAGIC # Bronze to Silver DLT Pipeline
# MAGIC
# MAGIC Delta Live Tables pipeline for transforming bronze data to silver.

# COMMAND ----------

import dlt
from pyspark.sql import functions as F

# COMMAND ----------

# MAGIC %md
# MAGIC ## Bronze Tables (Raw Ingestion)

# COMMAND ----------

@dlt.table(
    name="bronze_raw_data",
    comment="Raw data ingested from source",
    table_properties={"quality": "bronze"}
)
def bronze_raw_data():
    """Ingest raw data into bronze layer."""
    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "parquet")
        .load("s3://your-bucket/raw/")
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ## Silver Tables (Cleaned & Transformed)

# COMMAND ----------

@dlt.table(
    name="silver_cleaned_data",
    comment="Cleaned and deduplicated data",
    table_properties={"quality": "silver"}
)
@dlt.expect_or_drop("valid_id", "id IS NOT NULL")
@dlt.expect_or_drop("valid_timestamp", "created_at IS NOT NULL")
def silver_cleaned_data():
    """Transform bronze to silver with quality expectations."""
    return (
        dlt.read_stream("bronze_raw_data")
        .dropDuplicates(["id"])
        .withColumn("processed_at", F.current_timestamp())
        .withColumn("year", F.year("created_at"))
        .withColumn("month", F.month("created_at"))
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ## Gold Tables (Business Aggregations)

# COMMAND ----------

@dlt.table(
    name="gold_daily_summary",
    comment="Daily aggregated metrics",
    table_properties={"quality": "gold"}
)
def gold_daily_summary():
    """Create daily summary aggregations."""
    return (
        dlt.read("silver_cleaned_data")
        .groupBy(F.date_trunc("day", "created_at").alias("date"))
        .agg(
            F.count("*").alias("record_count"),
            F.countDistinct("id").alias("unique_ids")
        )
    )
