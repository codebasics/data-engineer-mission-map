# Mission 1 · Batch Pipeline

**From messy files to a clean warehouse.** Every Monday an analyst spends 6 hours stitching exports together by hand, and the numbers never match finance. Build the pipeline that ends that.

> Learn first: the **Phase 1 and 2** topics in your Mission Map (Python, SQL, fundamentals, data modeling, your first pipeline, Docker).
> Build time: about 28 hours.

## The brief

Your company sends one CSV export of transactions per day, and a small API serves customers and items, 100 rows a page.
The files are messy, like real ones:

| Mess | What your pipeline must do |
|---|---|
| Exact duplicate rows | Keep one row per `txn_id` |
| Late rows: some of today's transactions arrive in a file 1 or 2 days later | Load them without double counting |
| An old system writes dates as `03/11/2026 13:21` | Parse both date formats |
| Amounts like `1,299.00` | Clean, then convert |
| A few invalid rows (negative quantity, no customer, unknown item) | Quarantine them with a reason, never drop silently |
| Customers move city during the month | Keep history with SCD Type 2 |
| The API fails about 5% of the time | Retry with backoff |

Load it all into a **star schema in Postgres** that answers 10 business questions, and check your answers against the expected ones.

## Pick your company

```bash
python scripts/make_data.py --domain retail     # or finance, health, food, mfg, hr, all
```

| Domain | Company | Transactions |
|---|---|---|
| `retail` | AtliQ Mart | orders |
| `finance` | AtliQ Bank | card transactions |
| `health` | AtliQ Health | claims |
| `food` | AtliQ Eats | food orders |
| `mfg` | AtliQ Hardware | work orders |
| `hr` | AtliQ Technologies | leave and payroll records |

You get `data/<domain>/daily/` (30 files), `business_questions.md` and `expected_answers.csv`. Set `DOMAIN` in `.env`.

## Build checklist

- [ ] Extract: read one day's file; call the paged API with retries and logging (`src/extract.py`)
- [ ] Transform: clean, validate, quarantine bad rows with a reason (`src/transform.py`). Make `pytest` pass
- [ ] Model: design the star schema in `sql/schema.sql`. One fact table, `dim_item`, `dim_customer` (SCD Type 2), `dim_date` (given). Write the grain as a comment
- [ ] Load: SCD Type 2 customers and an idempotent fact load (`src/load.py`)
- [ ] Prove idempotency: run the whole month twice. Row counts must not change
- [ ] Answer the 10 questions in `sql/answers/q1.sql` to `q10.sql`, then `python scripts/check_answers.py` until 10/10
- [ ] `docker compose up --build` runs everything with one command

**Stretch:** generate a data dictionary from the schema, and a run report for each day: rows read, loaded, rejected and why.

## Run it

```bash
pip install -r requirements.txt
cp .env.example .env
python scripts/make_data.py --domain retail
pytest                                    # 2 data tests pass now; the transform tests pass when you finish
docker compose up -d db                   # Postgres on localhost:5432
python scripts/mock_api.py --domain retail &
python src/pipeline.py --from 2026-11-01 --to 2026-11-30
python scripts/check_answers.py
```

## Learn just enough, in this order

1. Data engineering fundamentals for analysts (Codebasics): https://www.youtube.com/watch?v=V1HRrdi4nOs
2. Star vs snowflake schema, facts and dimensions (Codebasics): https://www.youtube.com/watch?v=hQvCOBv_-LE
3. SQL data warehouse from scratch (Data with Baraa): https://www.youtube.com/watch?v=9GVqKuTVANE
4. Docker tutorial for beginners (Codebasics): https://www.youtube.com/watch?v=_YEUMen_khg

## Ship, show, prove

- **Ship:** push with an architecture diagram, your schema diagram and the `check_answers.py` output in the README.
- **Show:** post the "6 hours every Monday to 2 minutes" story, with the diagram.
- **Prove:** answer these out loud:
  1. Why a star schema and not one wide table?
  2. A file arrives two days late. What does your pipeline do?
  3. What makes a pipeline idempotent, and how did you prove yours is?
  4. Q9 and Q10 give different answers. Why, and which one would you show the CEO?
  5. What changes when this has to handle 100 times the data?

**Resume bullet:** Built a Dockerised batch pipeline into a Postgres star schema with SCD Type 2, incremental and idempotent loads, quarantine for bad rows and pytest tests; answered 10 business questions with verified results.

---

Part of the **Codebasics AI-Enabled Data Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.
