import sys, yaml, pandas as pd
sys.path.insert(0, "src")
from ingest import check_contract
C = yaml.safe_load(open("data_contract.yaml"))
GOOD = dict(txn_id="T000001", txn_time="2026-11-01 10:00:00", customer_id="C0001", customer_city="Pune", item_id="I001",
            category="Grocery", quantity="1", unit_price="10", amount="10", status="completed", channel="app")

def test_good_file_passes():
    assert check_contract(pd.DataFrame([GOOD] * 200), C) == []

def test_missing_column_fails():
    assert any("category" in p for p in check_contract(pd.DataFrame([GOOD] * 200).drop(columns="category"), C))

def test_zero_amounts_fail():   # fails until you add the min check: this is the day 9 bug
    assert check_contract(pd.DataFrame([dict(GOOD, amount="0")] * 200), C)

def test_bad_status_fails():    # fails until you add the accepted values check
    assert check_contract(pd.DataFrame([dict(GOOD, status="done")] * 200), C)
