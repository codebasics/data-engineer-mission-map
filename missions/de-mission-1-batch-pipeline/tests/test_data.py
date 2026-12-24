"""These pass once you have run scripts/make_data.py. They check the input, not your code."""
import glob, os
import pandas as pd
from dotenv import load_dotenv
load_dotenv()
DOMAIN = os.getenv("DOMAIN", "retail")

def test_thirty_daily_files():
    assert len(glob.glob(f"data/{DOMAIN}/daily/*.csv")) == 30

def test_files_have_the_expected_columns():
    df = pd.read_csv(sorted(glob.glob(f"data/{DOMAIN}/daily/*.csv"))[0], dtype=str)
    assert list(df.columns) == ["txn_id", "txn_time", "customer_id", "item_id", "quantity", "unit_price", "amount", "status", "channel"]
