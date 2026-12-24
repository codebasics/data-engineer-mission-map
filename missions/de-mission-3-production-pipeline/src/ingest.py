"""Load one day's file into raw.transactions, after checking it against data_contract.yaml.

    python src/ingest.py --date 2026-11-05
Exit code 0 = loaded, 1 = contract failed (nothing loaded), 2 = duplicate file (nothing new).
"""
import argparse, os, sys, logging
import pandas as pd, yaml
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
load_dotenv()   # reads .env
DOMAIN = os.getenv("DOMAIN", "retail")
DB_URL = os.getenv("DB_URL", "postgresql+psycopg2://de:de@localhost:5432/warehouse")

def check_contract(df: pd.DataFrame, contract: dict) -> list[str]:
    """Return a list of problems; empty means the file keeps the contract.
    Done for you: missing columns and volume. TODO: required, unique, min, accepted values."""
    problems = [f"missing column: {c}" for c in contract["columns"] if c not in df.columns]
    v = contract["volume"]
    if not v["min_rows"] <= len(df) <= v["max_rows"]:
        problems.append(f"row count {len(df)} outside {v['min_rows']} to {v['max_rows']}")
    return problems

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--date", required=True); a = ap.parse_args()
    path = f"data/{DOMAIN}/incoming/transactions_{a.date}.csv"
    df = pd.read_csv(path, dtype=str)
    problems = check_contract(df, yaml.safe_load(open("data_contract.yaml")))
    if problems:
        logging.error("CONTRACT FAILED for %s: %s", path, "; ".join(problems)); sys.exit(1)
    eng = create_engine(DB_URL)
    with eng.begin() as c:
        c.execute(text("CREATE SCHEMA IF NOT EXISTS raw"))
        c.execute(text("""CREATE TABLE IF NOT EXISTS raw.transactions (txn_id text PRIMARY KEY, txn_time text, customer_id text, customer_city text,
                          item_id text, category text, quantity text, unit_price text, amount text, status text, channel text,
                          source_file text, loaded_at timestamptz default now())"""))
        # TODO: insert with ON CONFLICT (txn_id) DO NOTHING, count how many rows were new.
        #       If 0 rows are new, log a warning that the file looks like a duplicate and exit with code 2.
    logging.info("loaded %s", path)

if __name__ == "__main__":
    main()
