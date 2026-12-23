-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Permissions and tuning
-- MAGIC **Permissions.** Analysts read gold only. Create a group called `analysts` in your workspace first.

-- COMMAND ----------

GRANT USE CATALOG ON CATALOG mission2 TO `analysts`;
GRANT USE SCHEMA, SELECT ON SCHEMA mission2.gold TO `analysts`;
-- TODO: prove it. Which statement would show that analysts cannot read mission2.silver?

-- COMMAND ----------

-- MAGIC %md
-- MAGIC **Tuning.** Find your slowest gold query. Read its plan, then make it faster.

-- COMMAND ----------

EXPLAIN FORMATTED
SELECT region, date_trunc('month', order_ts) AS month, sum(amount) AS revenue
FROM mission2.silver.orders WHERE status = 'completed' GROUP BY ALL;

-- COMMAND ----------

-- TODO: try liquid clustering on the columns you filter by, then compare the run time:
-- ALTER TABLE mission2.silver.orders CLUSTER BY (order_ts, region);
-- OPTIMIZE mission2.silver.orders;
