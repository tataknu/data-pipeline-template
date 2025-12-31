# Databricks notebook source
# MAGIC %md
# MAGIC # Data Transformation
# MAGIC
# MAGIC This notebook transforms data from bronze to silver layer.

# COMMAND ----------

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.getOrCreate()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Configuration

# COMMAND ----------

BRONZE_PATH = "s3://your-bucket/bronze/"
SILVER_PATH = "s3://your-bucket/silver/"

# COMMAND ----------

# MAGIC %md
# MAGIC ## Read Bronze Data

# COMMAND ----------

def read_bronze_data(bronze_path: str):
    """Read data from bronze layer."""
    return spark.read.format("delta").load(bronze_path)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Transform Data

# COMMAND ----------

def transform_data(df):
    """Apply business transformations."""
    return df \
        .dropDuplicates() \
        .withColumn("processed_at", F.current_timestamp()) \
        .withColumn("year", F.year("created_at")) \
        .withColumn("month", F.month("created_at"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Write to Silver Layer

# COMMAND ----------

def write_to_silver(df, silver_path: str):
    """Write transformed data to silver layer."""
    df.write \
        .format("delta") \
        .mode("overwrite") \
        .partitionBy("year", "month") \
        .save(silver_path)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Main Execution

# COMMAND ----------

if __name__ == "__main__":
    # Read bronze
    df = read_bronze_data(BRONZE_PATH)

    # Transform
    df_transformed = transform_data(df)

    # Write to silver
    write_to_silver(df_transformed, SILVER_PATH)

    print(f"Transformed {df_transformed.count()} records to silver layer")
