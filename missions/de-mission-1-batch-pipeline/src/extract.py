"""Extract: read one day's file and call the paged API."""
import logging, time
import pandas as pd, requests
from config import DATA_DIR, API_URL

log = logging.getLogger("extract")

def read_daily_file(run_date: str) -> pd.DataFrame:
    """Read data/<domain>/daily/<run_date>.csv as text (dtype=str), so nothing is silently converted.
    Add two columns: source_file and loaded_at. Log the row count."""
    path = f"{DATA_DIR}/daily/{run_date}.csv"
    df = pd.read_csv(path, dtype=str)
    df["source_file"] = path
    df["loaded_at"] = pd.Timestamp.now(tz="UTC")
    log.info("read %s rows from %s", len(df), path)
    return df

def get_page(endpoint: str, page: int, params: dict | None = None, retries: int = 5) -> dict:
    """GET one page. TODO: retry on 5xx and timeouts with exponential backoff (1s, 2s, 4s...),
    give up after `retries` attempts with a clear error. Never retry a 4xx."""
    r = requests.get(f"{API_URL}/{endpoint}", params={"page": page, **(params or {})}, timeout=10)
    r.raise_for_status()
    return r.json()

def fetch_all(endpoint: str, params: dict | None = None) -> pd.DataFrame:
    """Read every page of an endpoint into one DataFrame.
    TODO: loop until page == pages. Log how many rows and pages you read."""
    first = get_page(endpoint, 1, params)
    rows = list(first["data"])
    # TODO: fetch pages 2..first["pages"]
    return pd.DataFrame(rows)
