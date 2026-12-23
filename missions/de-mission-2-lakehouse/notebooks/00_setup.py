# Databricks notebook source
# MAGIC %md
# MAGIC # Mission 2 · Setup
# MAGIC 1. On your laptop: `python scripts/make_data.py --domain retail` (or your industry).
# MAGIC 2. Run this notebook to create the catalog, schemas and a volume.
# MAGIC 3. Upload the folder `data/<domain>/` into the volume: Catalog Explorer > your volume > Upload. Keep the subfolders.
# MAGIC
# MAGIC Using S3 or Azure Data Lake Storage instead? Create an external location and point `RAW` at it. Same notebooks.

# COMMAND ----------

dbutils.widgets.text("domain", "retail")
DOMAIN = dbutils.widgets.get("domain")
CATALOG = "mission2"
spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
for s in ["raw", "bronze", "silver", "gold"]:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{s}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {CATALOG}.raw.landing")
RAW = f"/Volumes/{CATALOG}/raw/landing/{DOMAIN}"
print("Upload data/" + DOMAIN + "/ to", RAW)

# COMMAND ----------

display(dbutils.fs.ls(RAW))  # you should see company_a, company_b, new_month, mapping.csv, items.json, expected.csv
