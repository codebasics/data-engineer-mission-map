-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Turn free text into a table
-- MAGIC Upload `data/<domain>/` to a volume (as in Mission 2), then land the tickets in bronze.
-- MAGIC The paths below use `retail`. Change it to your industry, and use your own categories in `ai_classify`.
-- MAGIC Start with 50 rows. AI functions cost money per row: never run the full table until the 50 look right.

-- COMMAND ----------

CREATE CATALOG IF NOT EXISTS mission4;
CREATE SCHEMA IF NOT EXISTS mission4.bronze; CREATE SCHEMA IF NOT EXISTS mission4.silver; CREATE SCHEMA IF NOT EXISTS mission4.gold;
CREATE VOLUME IF NOT EXISTS mission4.bronze.landing;
CREATE OR REPLACE TABLE mission4.bronze.tickets AS
SELECT *, _metadata.file_path AS _source_file, current_timestamp() AS _loaded_at
FROM read_files('/Volumes/mission4/bronze/landing/retail/tickets/', format => 'json');

-- COMMAND ----------

-- Category with ai_classify: the labels are the categories in your company's data (see labels_sample.csv)
SELECT ticket_id, text,
       ai_classify(text, array('late delivery', 'damaged item', 'refund not received', 'wrong item', 'payment charged twice', 'return pickup missed')) AS category
FROM mission4.bronze.tickets LIMIT 50;

-- COMMAND ----------

-- TODO: item, sentiment and urgency. Try ai_extract for the item, ai_analyze_sentiment for sentiment,
-- and ai_query with a prompt that returns JSON for urgency, using responseFormat so the output has a fixed schema.
-- TODO: write mission4.silver.tickets_enriched with one row per ticket and the model name and run date as columns.
