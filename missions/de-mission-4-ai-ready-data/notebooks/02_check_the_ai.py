# Databricks notebook source
# MAGIC %md
# MAGIC # Check the AI against people
# MAGIC `labels_sample.csv` has 200 tickets labelled by a human. Compare, column by column.
# MAGIC Decide a rule: rows the AI is unsure about (or where two methods disagree) go to `mission4.silver.review_queue`.

# COMMAND ----------

from pyspark.sql import functions as F
labels = spark.read.option("header", True).csv("/Volumes/mission4/bronze/landing/retail/labels_sample.csv")
ai = spark.table("mission4.silver.tickets_enriched")
j = labels.alias("h").join(ai.alias("a"), "ticket_id")
for c in ["category", "item", "sentiment", "urgency"]:
    acc = j.select(F.avg((F.lower(F.col(f"h.{c}")) == F.lower(F.col(f"a.{c}"))).cast("int"))).first()[0]
    print(f"{c:10s} accuracy: {acc:.1%}")

# COMMAND ----------

# TODO: a confusion table for urgency. Which mistakes are expensive (high urgency marked low)?
# TODO: cost per 1,000 rows (from the system.billing tables or the model's price), and one column where a rule beats the AI.
