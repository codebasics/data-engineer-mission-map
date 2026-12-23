"""Generate Mission 3 data: 14 nightly files, 3 of them broken on purpose.

Usage:  python scripts/make_data.py --domain retail      -> data/retail/incoming/

Broken on purpose (your pipeline must catch each one, loudly):
    day 5   a column is missing (the source system changed its export)
    day 9   every amount is 0 (the silent bug that zeroed the revenue dashboard)
    day 12  the file is an exact copy of day 11 (sent twice by mistake)
expected.md lists what a healthy pipeline reports for each day.
"""
import argparse, csv, random, datetime as dt, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from domains import DOMAINS, CITIES, REGIONS

START = dt.date(2026, 11, 1)
COLS = ["txn_id", "txn_time", "customer_id", "customer_city", "item_id", "category", "quantity", "unit_price", "amount", "status", "channel"]

def make(domain):
    r = random.Random(f"m3-{domain}"); D = DOMAINS[domain]
    out = pathlib.Path("data") / domain / "incoming"; out.mkdir(parents=True, exist_ok=True)
    items = [(f"I{i+1:03d}", c, p) for i, (n, c, p) in enumerate(D["items"])]
    n, days = 0, []
    for d in range(14):
        day = START + dt.timedelta(days=d); rows = []
        for _ in range(r.randint(250, 350)):
            n += 1; iid, cat, price = r.choice(items); q = r.choice([1, 1, 1, 2, 2, 3]); p = round(price * r.uniform(.9, 1.05), 2)
            rows.append(dict(txn_id=f"T{n:06d}", txn_time=f"{day} {r.randint(7,22):02d}:{r.randint(0,59):02d}:{r.randint(0,59):02d}",
                             customer_id=f"C{r.randint(1, 900):04d}", customer_city=r.choice(CITIES), item_id=iid, category=cat, quantity=q,
                             unit_price=p, amount=round(q * p, 2), status=r.choices(["completed", "cancelled", "returned"], [86, 8, 6])[0],
                             channel=r.choice(["app", "web", "store"])))
        days.append((day, rows))
    for i, (day, rows) in enumerate(days, 1):
        cols = list(COLS)
        if i == 5: cols.remove("category")
        if i == 9:
            for x in rows: x["amount"] = 0
        if i == 12: rows = days[10][1]
        with open(out / f"transactions_{day}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    (out.parent / "expected.md").write_text(
        "# What a healthy pipeline does each night\n\n"
        "| Day | File | What should happen |\n|---|---|---|\n" +
        "\n".join(f"| {i} | transactions_{START + dt.timedelta(days=i-1)}.csv | " +
                  {5: "Stop before loading: the contract check fails (column `category` is missing). Alert says which column.",
                   9: "Stop before publishing: every amount is 0. The volume or value check fails. Alert says which check.",
                   12: "Load nothing new: every txn_id already exists. Warn that the file looks like a duplicate of day 11."}.get(i, "Load, test, publish. All checks pass.") + " |"
                  for i in range(1, 15)) + "\n")
    print(f"{domain}: {D['co']}, 14 files ({n:,} rows), broken on days 5, 9 and 12 -> {out}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--domain", default="retail"); a = ap.parse_args()
    for d in (DOMAINS if a.domain == "all" else [a.domain]): make(d)
