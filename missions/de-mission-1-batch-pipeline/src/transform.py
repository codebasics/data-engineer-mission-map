"""Transform: validate and clean. Bad rows go to quarantine with a reason, never silently dropped."""
import pandas as pd

def parse_time(s: pd.Series) -> pd.Series:
    """Most rows look like 2026-11-03 13:21:01. An old system sends 03/11/2026 13:21 (day first).
    TODO: parse both formats. Any value that is neither becomes NaT (and that row is rejected)."""
    return pd.to_datetime(s, format="%Y-%m-%d %H:%M:%S", errors="coerce")

def clean_transactions(df: pd.DataFrame, known_items: set[str]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (good, rejected). rejected has every bad row plus a `reason` column.
    TODO, in this order:
      1. drop exact duplicate rows, then keep one row per txn_id
      2. amount like "1,299.00": remove the comma, then convert to a number
      3. quantity, unit_price and amount must be numbers; quantity > 0
      4. customer_id must not be empty; item_id must be a known item
      5. txn_time must parse (use parse_time)
    """
    good = df.copy()
    rejected = df.iloc[0:0].assign(reason=pd.Series(dtype=str))
    return good, rejected
