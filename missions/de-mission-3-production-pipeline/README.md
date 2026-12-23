# Mission 3 · Production Pipeline

**Scheduled, tested, loud when it breaks.** Your pipeline works on your laptop. Now it has to run every night without you. Last month a broken file silently zeroed the revenue dashboard and nobody noticed for 3 days. Make sure that can never happen again.

> Learn first: the **Phase 4** topics in your Mission Map (dbt, Airflow, data quality and CI/CD, Kafka and streaming).
> Build time: about 28 hours.

## The brief

14 nightly files arrive in `data/<domain>/incoming/`. Three are broken on purpose:

| Day | What is wrong | What your pipeline must do |
|---|---|---|
| 5 | A column is missing | Stop before loading. Alert names the column |
| 9 | Every amount is 0 | Stop before publishing. The dashboard keeps yesterday's numbers |
| 12 | An exact copy of day 11 | Load nothing new. Warn that it looks like a duplicate |

The rules are in `data_contract.yaml` (what the source promises) and `sla.md` (what you promise the business). `expected.md` says what a healthy run does each day.

## Pick your company

```bash
python scripts/make_data.py --domain retail      # or finance, health, food, mfg, hr
```

## Build checklist

- [ ] Contract check before loading: finish `check_contract` in `src/ingest.py` until `pytest` passes
- [ ] Idempotent ingest: `ON CONFLICT (txn_id) DO NOTHING`; exit code 2 for a duplicate file
- [ ] dbt: staging (given), one intermediate model, `fct_daily_revenue` and one dimension, with descriptions on every model
- [ ] At least 25 dbt tests: generic, accepted values, relationships, the given singular test, and source freshness
- [ ] Airflow DAG (`dags/nightly_revenue.py`): retries, a clear failure alert, publish only when tests pass, catch-up for backfill
- [ ] Backfill all 14 days. Days 5, 9 and 12 behave as in `expected.md`; nothing is counted twice
- [ ] CI: copy `ci/dbt-ci.yml` to `.github/workflows/` so every pull request runs `dbt build`
- [ ] A runbook section in your README: how to rerun a day, how to backfill a month, who to tell

**Stretch:** add a streaming leg. Send new transactions to a Kafka topic (or Event Hubs) and update one table every minute with Spark Structured Streaming, handling one late event.

## Run it

```bash
pip install -r requirements.txt
cp .env.example .env
python scripts/make_data.py --domain retail
pytest                                         # 2 pass now, 2 pass when your contract checks are done
docker compose up -d                           # Postgres + Airflow on http://localhost:8080
python src/ingest.py --date 2026-11-01
cd dbt && dbt build --profiles-dir .
```

## Learn just enough, in this order

1. What is Apache Airflow? (Codebasics): https://www.youtube.com/watch?v=P6gsMOoXFLU
2. dbt for data analytics and engineering (Luke Barousse): https://www.youtube.com/watch?v=1Bf049kXV2g
3. dbt data tests: https://docs.getdbt.com/docs/build/data-tests
4. Airflow tutorial for beginners (coder2j): https://www.youtube.com/watch?v=K9AnJ9_ZAXE
5. GitHub Actions docs: https://docs.github.com/actions

## Ship, show, prove

- **Ship:** push with the lineage graph (`dbt docs`), a screenshot of the DAG and the runbook in the README.
- **Show:** post the day 9 story: the bug that zeroed a dashboard, and the test that now catches it in minutes.
- **Prove:** answer these out loud:
  1. A broken file arrived at 2 am. Walk me through what your pipeline did.
  2. How do you backfill 3 months without double counting?
  3. What do you test in a data pipeline, and what do you not?
  4. When is dbt worth it over plain SQL scripts?
  5. What changes with 100 times the data, or data that arrives every second?

**Resume bullet:** Productionised a data pipeline with Airflow and dbt: 25+ data quality tests, data contracts, CI on every pull request, backfills and failure alerts.

---

Part of the **Codebasics AI-Enabled Data Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.
