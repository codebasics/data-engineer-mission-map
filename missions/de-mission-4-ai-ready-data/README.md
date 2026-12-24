# Mission 4 · AI-Ready Data

**The data behind the company's AI.** Your company sits on thousands of tickets and PDFs nobody can query. Leadership wants dashboards on what customers complain about, and an internal assistant that answers from the policy documents. Both fail if the data under them is wrong. Build that data, and prove it is right.

> Learn first: the **Phase 5** topics in your Mission Map (AI inside pipelines, semantic layer and governance, vector search).
> Build time: about 30 hours. Runs on **Databricks Free Edition** (AI Functions, AI Search, Genie): https://www.databricks.com/learn/free-edition
> Not on Databricks? Use an LLM API with structured output, Postgres with pgvector, and a semantic model in dbt. Same checklist.

## The brief

| You get | You build |
|---|---|
| 5,000 free-text tickets (`tickets/tickets.jsonl`) | A table: category, item, sentiment, urgency |
| 200 human labels (`labels_sample.csv`) | Accuracy per column, and a review queue for unsure rows |
| 30 business questions (`questions.csv`) | A governed gold table, metric definitions and a Genie space scored on them |
| 40 policy PDFs, and new versions of 3 (`docs/`, `docs_changed/`) | A vector index that updates when a document changes |

## Pick your company

```bash
pip install reportlab
python scripts/make_data.py --domain retail      # or finance, health, food, mfg, hr
```

## Build checklist

- [ ] `01_enrich`: land tickets in bronze; add category, item, sentiment and urgency with AI functions on 50 rows first, then all
- [ ] `02_check_the_ai`: accuracy against 200 human labels; low-confidence rows to a review queue; cost per 1,000 rows
- [ ] Decide where a rule beats the AI (at least one column), and say why in the README
- [ ] `03_semantic_layer`: gold table with a comment on every column; metrics defined once; a Genie space scored on the 30 questions, before and after your fixes
- [ ] `04_vector_index`: parse, chunk, index; replace 3 PDFs and prove the index has only version 2.0 for them
- [ ] `05_access`: support agents cannot see customer ids; managers can

**Stretch:** give an AI agent read-only access to your gold tables through an MCP server, and log every query it runs.

## Learn just enough, in this order

1. Lakebase project: AI-written reasons and Genie (Codebasics): https://www.youtube.com/watch?v=2BkUARkg85Q
2. A senior data engineer's AI workflow (Codebasics): https://www.youtube.com/watch?v=4xUdRSf5Vs0
3. Databricks AI Functions: https://docs.databricks.com/aws/en/large-language-models/ai-functions
4. Databricks AI Search (formerly Vector Search): https://docs.databricks.com/aws/en/vector-search/vector-search
5. How to manage AI agents in production (Codebasics): https://www.youtube.com/watch?v=vpuOkeuCjhU

## Ship, show, prove

- **Ship:** push the notebooks with the accuracy table, the Genie score before and after, and the index sync proof in the README.
- **Show:** post the Genie score going from, say, 18/30 to 27/30, and what you changed. That is the data engineer's job in the AI era.
- **Prove:** answer these out loud:
  1. How do you know the AI's labels are right? What did you do with the ones that are not?
  2. A PDF changed. How does the vector index stay in sync, and how do you prove it?
  3. Why define a semantic layer before giving business users Genie?
  4. Would you let an AI agent write to production tables? What guardrails?
  5. What changes with 100 times the data, or data that arrives every second?

**Resume bullet:** Built an AI-ready data layer: LLM enrichment of 5,000 tickets checked against human labels, a governed Genie space scored on 30 questions, and a synced vector index over 40 policy documents.

---

Part of the **Codebasics AI-Enabled Data Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.
