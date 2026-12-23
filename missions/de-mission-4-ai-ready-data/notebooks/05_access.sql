-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Who can see what
-- MAGIC * Support agents: read gold tickets, but not customer_id (use a column mask).
-- MAGIC * Managers: everything in gold.
-- MAGIC * An AI agent (stretch, through MCP): read-only on gold, every query logged, never write access.

-- COMMAND ----------

-- TODO: CREATE FUNCTION mission4.gold.mask_customer(id STRING) RETURN CASE WHEN is_account_group_member('managers') THEN id ELSE 'hidden' END;
-- TODO: ALTER TABLE mission4.gold.tickets ALTER COLUMN customer_id SET MASK mission4.gold.mask_customer;
-- TODO: GRANT SELECT ON TABLE mission4.gold.tickets TO `support_agents`;
