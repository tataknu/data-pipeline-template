# Databricks notebook source
# MAGIC %md
# MAGIC # Data Ingestion
# MAGIC
# MAGIC This notebook ingests raw data from the configured sources into the bronze layer.

# COMMAND ----------

from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Configuration

# COMMAND ----------

# Source configuration - customize for your data sources
SOURCE_PATH = "s3://your-bucket/raw/"
BRONZE_PATH = "s3://your-bucket/bronze/"

# COMMAND ----------

# MAGIC %md
# MAGIC ## Read Source Data

# COMMAND ----------

def read_source_data(source_path: str):
    """Read data from source location."""
    # Customize based on your source format (parquet, csv, json, etc.)
    return spark.read.format("parquet").load(source_path)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Write to Bronze Layer

# COMMAND ----------

def write_to_bronze(df, bronze_path: str):
    """Write data to bronze layer with schema evolution."""
    df.write \
        .format("delta") \
        .mode("append") \
        .option("mergeSchema", "true") \
        .save(bronze_path)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Main Execution

# COMMAND ----------

if __name__ == "__main__":
    # Read from source
    df = read_source_data(SOURCE_PATH)

    # Write to bronze
    write_to_bronze(df, BRONZE_PATH)

    print(f"Ingested {df.count()} records to bronze layer")
