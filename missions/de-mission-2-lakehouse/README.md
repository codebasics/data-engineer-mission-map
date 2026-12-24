# Mission 2 · Lakehouse

**Medallion lakehouse on Databricks.** Your company has just bought a smaller rival. Two companies, two systems, two formats for the same transactions. Leadership wants one view by the end of the quarter.

> Learn first: the **Phase 3** topics in your Mission Map (Spark and Databricks, Delta Lake and medallion, one cloud).
> Build time: about 30 hours. Runs on **Databricks Free Edition**: https://www.databricks.com/learn/free-edition

## The brief

| | Company A (yours) | Company B (bought) |
|---|---|---|
| Format | CSV, one file a month | JSON lines, one file a month |
| Order id | `order_id` | `orderNo` |
| Time | `2025-03-01 14:05:00` | `orderTs` in epoch milliseconds, UTC |
| Item | `item_id` | `sku`, mapped in `mapping.csv` |
| Region | from `customer_city` | `regionCode`, mapped in `mapping.csv` |
| Price | rupees | `priceInPaise` |
| Status | completed, cancelled, returned | C, X, R |
| Mess | the same order exported twice now and then | a new field, `coupon_code`, appears in December |

Build **bronze, silver and gold** so the business sees one clean set of numbers, then load December incrementally without duplicates.

## Pick your company

```bash
python scripts/make_data.py --domain retail      # or finance, health, food, mfg, hr
```
About 110,000 rows for company A and 44,000 for company B, over 24 months, plus one new month. `expected.csv` holds the numbers your gold layer must match.

## Build checklist

- [ ] `00_setup`: catalog, schemas, volume; upload `data/<domain>/`
- [ ] `01_bronze`: land both companies, the mapping and the items, with source file and load time
- [ ] `02_silver`: conform both to one shape, deduplicate, check, quarantine failures
- [ ] `03_gold`: facts, dimensions and one wide table for BI, with comments on every column; match `expected.csv`
- [ ] `04_incremental`: MERGE December, handle `coupon_code` with schema evolution, run it twice with the same result
- [ ] `05_permissions_and_tuning`: analysts read gold only; make your slowest query faster and show the plan before and after
- [ ] A dashboard or a Genie space on `gold.sales_wide`

**Stretch:** rebuild silver and gold as a Lakeflow Spark Declarative Pipeline with expectations, and compare how much code you no longer need.

## Learn just enough, in this order

1. Databricks tutorial with an end-to-end project (Codebasics): https://www.youtube.com/watch?v=761SQ9Hxbic
2. FMCG merger project on Databricks (Codebasics): https://www.youtube.com/watch?v=U6ZUKWdfSLY
3. Medallion lakehouse, live: https://www.youtube.com/watch?v=s5gv46DcRSs
4. Spark Declarative Pipelines project (for the stretch): https://www.youtube.com/watch?v=bIIC44n2Dss

## Ship, show, prove

- **Ship:** export the notebooks to GitHub (Databricks Git folders), with an architecture diagram and the `expected.csv` check in the README.
- **Show:** post the before and after: two messy sources, one trusted gold table, and the query you made 2 times faster.
- **Prove:** answer these out loud:
  1. Why three layers? What does each one protect you from?
  2. A daily job became 3 times slower. How do you find out why in Spark?
  3. How did you make the incremental load safe to rerun?
  4. Who can see what in your lakehouse, and how is that enforced?
  5. What changes with 100 times the data, or data that arrives every second?

**Resume bullet:** Built a medallion lakehouse on Databricks that merged two companies' transactions, with incremental MERGE loads, schema evolution, Unity Catalog access control and a 2x faster gold query.

---

Part of the **Codebasics AI-Enabled Data Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.
