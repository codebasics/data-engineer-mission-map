"""Load: dimensions, SCD Type 2 customers, and an idempotent fact load into Postgres."""
from sqlalchemy import create_engine, text
from config import DB_URL

engine = create_engine(DB_URL)

def run_sql_file(path: str):
    with engine.begin() as c:
        c.execute(text(open(path).read()))

def load_items(items):
    """TODO: upsert dim_item (INSERT ... ON CONFLICT (item_id) DO UPDATE)."""

def load_customers_scd2(customers, as_of: str):
    """TODO: SCD Type 2 on dim_customer.
    For each customer from the API (as of the run date):
      * new customer            -> insert a row, valid_from = as_of, valid_to = 9999-12-31, is_current = true
      * city or segment changed -> close the current row (valid_to = as_of - 1 day, is_current = false), insert a new one
      * nothing changed         -> do nothing
    Running it twice for the same day must not create extra rows."""

def load_facts(good, run_date: str):
    """TODO: idempotent load into fact_transaction.
    Late rows mean a file can hold rows from earlier days, so key on txn_id, not on the file date:
    INSERT ... ON CONFLICT (txn_id) DO NOTHING (or a MERGE). Look up customer_key for the customer's
    row that was valid at txn_time, so revenue by region is right historically (business question Q9)."""

def load_rejected(rejected, run_date: str):
    """TODO: append to quarantine_transaction with the reason and run_date."""
