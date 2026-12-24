-- Databricks notebook source
-- MAGIC %md
-- MAGIC # One definition per metric, then Genie
-- MAGIC 1. Build `mission4.gold.tickets` with clear names and a COMMENT on every column.
-- MAGIC 2. Define the metrics once (a metric view), so "high urgency share" means the same thing everywhere.
-- MAGIC 3. Create a Genie space on the gold table and the metric view. Add instructions and 5 example questions.
-- MAGIC 4. Ask the 30 questions in `questions.csv`. Score how many Genie gets right. Fix names, comments and instructions, then score again.

-- COMMAND ----------

-- TODO: CREATE OR REPLACE TABLE mission4.gold.tickets (...) COMMENT '...' AS SELECT ... FROM mission4.silver.tickets_enriched;
-- TODO: ALTER TABLE mission4.gold.tickets ALTER COLUMN urgency COMMENT 'high, medium or low, as judged from the ticket text';

-- COMMAND ----------

-- TODO: a metric view. See https://docs.databricks.com/aws/en/uc-semantics/metric-views/
-- Measures to define: tickets, high_urgency_tickets, high_urgency_share, negative_share. Dimensions: month, channel, category, item.
