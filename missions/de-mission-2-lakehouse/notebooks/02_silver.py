# Databricks notebook source
# MAGIC %md
# MAGIC # Silver: clean, deduplicate and conform both companies to one shape
# MAGIC Target table `mission2.silver.orders`, one row per order:
# MAGIC
# MAGIC | column | type | from company A | from company B |
# MAGIC |---|---|---|---|
# MAGIC | order_id | string | order_id | orderNo |
# MAGIC | order_ts | timestamp | order_date | orderTs (epoch milliseconds, UTC) |
# MAGIC | customer_id | string | customer_id | custRef |
# MAGIC | region | string | customer_city -> region | regionCode via mapping.csv |
# MAGIC | item_id | string | item_id | sku via mapping.csv |
# MAGIC | quantity | int | quantity | qty |
# MAGIC | unit_price | decimal(12,2) | unit_price | priceInPaise / 100 |
# MAGIC | amount | decimal(14,2) | amount | qty * price |
# MAGIC | status | string | status | state: C completed, X cancelled, R returned |
# MAGIC | source_company | string | 'A' | 'B' |

# COMMAND ----------

dbutils.widgets.text("domain", "retail")
CATALOG = "mission2"
from pyspark.sql import functions as F, Window

CITY_REGION = {"Mumbai": "West", "Pune": "West", "Ahmedabad": "West", "Indore": "West", "Delhi": "North", "Jaipur": "North", "Lucknow": "North",
               "Bengaluru": "South", "Chennai": "South", "Hyderabad": "South", "Kochi": "South", "Kolkata": "East"}

# COMMAND ----------

# Company A. The export job sometimes writes the same order twice: keep the first one per order_id.
a = spark.table(f"{CATALOG}.bronze.company_a_orders")
w = Window.partitionBy("order_id").orderBy("order_date")
region = F.create_map(*[F.lit(x) for kv in CITY_REGION.items() for x in kv])
a_clean = (a.withColumn("rn", F.row_number().over(w)).filter("rn = 1")
           .select("order_id", F.to_timestamp("order_date").alias("order_ts"), "customer_id",
                   region[F.col("customer_city")].alias("region"), "item_id",
                   F.col("quantity").cast("int").alias("quantity"), F.col("unit_price").cast("decimal(12,2)").alias("unit_price"),
                   F.col("amount").cast("decimal(14,2)").alias("amount"), "status", F.lit("A").alias("source_company")))

# COMMAND ----------

# TODO: Company B -> the same columns. Join mapping.csv for sku and regionCode.
# TODO: union A and B, add checks (no null keys, quantity > 0, known item), and write mission2.silver.orders as Delta.
# TODO: count rows that failed a check and write them to mission2.silver.orders_rejected.
