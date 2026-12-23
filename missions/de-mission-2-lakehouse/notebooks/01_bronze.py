# Databricks notebook source
# MAGIC %md
# MAGIC # Bronze: land the raw data, change nothing
# MAGIC Keep every row exactly as it came, plus where it came from and when you loaded it.
# MAGIC Bronze is your safety net: if silver logic is wrong, you rebuild from here.

# COMMAND ----------

dbutils.widgets.text("domain", "retail")
DOMAIN, CATALOG = dbutils.widgets.get("domain"), "mission2"
RAW = f"/Volumes/{CATALOG}/raw/landing/{DOMAIN}"
from pyspark.sql import functions as F

# COMMAND ----------

# Company A: CSV. Read everything as strings in bronze; types come in silver.
a = (spark.read.option("header", True).csv(f"{RAW}/company_a/")
     .withColumn("_source_file", F.col("_metadata.file_path"))
     .withColumn("_loaded_at", F.current_timestamp()))
a.write.mode("overwrite").saveAsTable(f"{CATALOG}.bronze.company_a_orders")

# COMMAND ----------

# TODO: Company B is JSON lines. Land it in mission2.bronze.company_b_orders the same way.
# Hint: spark.read.json(...). Do not rename anything yet.

# COMMAND ----------

# TODO: land mapping.csv and items.json as bronze tables too.
# Then check: row counts per source file. Any file with 0 rows is a problem.
