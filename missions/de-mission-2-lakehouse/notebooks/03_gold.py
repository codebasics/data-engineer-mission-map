# Databricks notebook source
# MAGIC %md
# MAGIC # Gold: what the business reads
# MAGIC Build:
# MAGIC * `mission2.gold.dim_item`, `mission2.gold.dim_date`, `mission2.gold.dim_region`
# MAGIC * `mission2.gold.fact_orders`: one row per order, keys to the dimensions
# MAGIC * `mission2.gold.sales_wide`: one denormalised table for BI and Genie, with clear column names and comments
# MAGIC
# MAGIC Then check your numbers against `expected.csv` in the volume.

# COMMAND ----------

CATALOG = "mission2"
# TODO: build the tables above from mission2.silver.orders

# COMMAND ----------

# Check: completed revenue by company and year must match expected.csv (within 0.1%).
display(spark.sql(f"""
  SELECT source_company, year(order_ts) AS year, round(sum(amount), 2) AS completed_revenue
  FROM {CATALOG}.silver.orders WHERE status = 'completed'
  GROUP BY ALL ORDER BY ALL"""))

# COMMAND ----------

# TODO: add a COMMENT to every gold table and column. Genie and your teammates read them.
