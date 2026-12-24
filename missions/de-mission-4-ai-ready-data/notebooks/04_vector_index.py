# Databricks notebook source
# MAGIC %md
# MAGIC # PDFs to a vector index that stays in sync
# MAGIC 1. Parse the 40 PDFs with `ai_parse_document`, chunk the text (start with about 500 tokens, overlap 50), keep doc id, version, page.
# MAGIC 2. Write chunks to a Delta table with Change Data Feed on.
# MAGIC 3. Create a Delta Sync vector index on it (AI Search endpoint, formerly Vector Search, an embedding model endpoint).
# MAGIC 4. Replace 3 PDFs with the files in `docs_changed/`. Rerun the chunking with MERGE. Prove the index shows version 2.0 and no stale chunks.

# COMMAND ----------

spark.sql("""
CREATE OR REPLACE TABLE mission4.silver.policy_pages AS
SELECT path, ai_parse_document(content) AS parsed
FROM read_files('/Volumes/mission4/bronze/landing/retail/docs/', format => 'binaryFile')
""")

# COMMAND ----------

# TODO: explode parsed pages into chunks: chunk_id (stable: doc + page + position), doc_id, version, text
# TODO: ALTER TABLE ... SET TBLPROPERTIES (delta.enableChangeDataFeed = true)
# TODO: create the index with the Databricks AI Search client (first run: %pip install databricks-ai-search):
# from databricks.ai_search.client import AISearchClient
# client = AISearchClient()
# client.create_delta_sync_index(endpoint_name="mission4", index_name="mission4.gold.policy_index",
#     source_table_name="mission4.silver.policy_chunks", pipeline_type="TRIGGERED", primary_key="chunk_id",
#     embedding_source_column="text", embedding_model_endpoint_name="databricks-gte-large-en")

# COMMAND ----------

# TODO: 5 test questions with the expected policy. Measure how often the right document is in the top 3 (recall@3).
