"""Run the pipeline for one day or a range of days.

    python src/pipeline.py --date 2026-11-01
    python src/pipeline.py --from 2026-11-01 --to 2026-11-30
"""
import argparse, datetime as dt, logging
import extract, transform, load

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
log = logging.getLogger("pipeline")

def run(day: str):
    log.info("run %s: start", day)
    items = extract.fetch_all("items")
    customers = extract.fetch_all("customers", {"as_of": day})
    load.load_items(items)
    load.load_customers_scd2(customers, day)
    good, bad = transform.clean_transactions(extract.read_daily_file(day), set(items["item_id"]))
    load.load_facts(good, day)
    load.load_rejected(bad, day)
    log.info("run %s: %s rows loaded, %s rejected", day, len(good), len(bad))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--date"); ap.add_argument("--from", dest="start"); ap.add_argument("--to", dest="end")
    a = ap.parse_args()
    load.run_sql_file("sql/schema.sql")
    if a.date:
        run(a.date)
    else:
        d, end = dt.date.fromisoformat(a.start), dt.date.fromisoformat(a.end)
        while d <= end:
            run(str(d)); d += dt.timedelta(days=1)
