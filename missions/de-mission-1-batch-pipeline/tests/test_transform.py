"""These fail until you implement src/transform.py. Make them pass, then add your own."""
import sys; sys.path.insert(0, "src")
import pandas as pd
from transform import clean_transactions, parse_time

ROW = dict(txn_id="T1", txn_time="2026-11-03 13:21:01", customer_id="C0001", item_id="I001", quantity="2", unit_price="100", amount="200", status="completed", channel="app")

def test_both_date_formats_parse():
    s = parse_time(pd.Series(["2026-11-03 13:21:01", "03/11/2026 13:21"]))
    assert s.notna().all() and (s.dt.day == 3).all() and (s.dt.month == 11).all()

def test_duplicates_are_removed():
    good, _ = clean_transactions(pd.DataFrame([ROW, ROW]), {"I001"})
    assert len(good) == 1

def test_bad_rows_are_quarantined_with_a_reason():
    bad = [dict(ROW, txn_id="T2", quantity="-1"), dict(ROW, txn_id="T3", customer_id=""), dict(ROW, txn_id="T4", item_id="I999")]
    good, rejected = clean_transactions(pd.DataFrame([ROW] + bad), {"I001"})
    assert list(good.txn_id) == ["T1"] and len(rejected) == 3 and rejected["reason"].notna().all()

def test_amount_with_comma():
    good, _ = clean_transactions(pd.DataFrame([dict(ROW, amount="1,299.00")]), {"I001"})
    assert float(good.amount.iloc[0]) == 1299.0
