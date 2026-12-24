# Databricks notebook source
# MAGIC %md
# MAGIC # Incremental load: one new month, safely
# MAGIC December 2026 arrives in `new_month/`. Company B added a field: `coupon_code`.
# MAGIC 1. Land the new files in bronze (append, with `_source_file`).
# MAGIC 2. MERGE into silver on order_id: insert new orders, update changed ones, never duplicate.
# MAGIC 3. Handle the new column: allow schema evolution, so `coupon_code` appears and old rows get NULL.
# MAGIC 4. Rebuild or MERGE gold.
# MAGIC 5. Run this notebook twice. Row counts must be the same after the second run.

# COMMAND ----------

CATALOG = "mission2"

# TODO: read new_month, conform with the same logic as 02_silver (move it into a function you can reuse)
# TODO: MERGE WITH SCHEMA EVOLUTION INTO mission2.silver.orders t USING updates s ON t.order_id = s.order_id
#       WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED THEN INSERT *
#       (WITH SCHEMA EVOLUTION adds coupon_code for you. It works on the serverless compute in Free Edition.)

# COMMAND ----------

display(spark.sql(f"SELECT count(*) AS orders, count(coupon_code) AS with_coupon FROM {CATALOG}.silver.orders WHERE order_ts >= '2026-12-01'"))
