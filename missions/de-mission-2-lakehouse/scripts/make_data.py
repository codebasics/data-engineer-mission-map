"""Generate the Mission 2 data: two companies' transactions after a merger.

Usage:
    python scripts/make_data.py --domain retail       # writes data/retail/
Then upload data/<domain>/ to a Unity Catalog volume (see notebooks/00_setup.py).

data/<domain>/
    company_a/YYYY-MM.csv        your company: 24 months (Dec 2024 to Nov 2026), clean-ish CSV
    company_b/YYYY-MM.json       the company you bought: JSON lines, different names, codes and timestamps
    mapping.csv                  company B SKU and region codes -> company A item ids and regions
    new_month/                   December 2026 for both. Company B adds a new field: coupon_code
    expected.csv                 numbers your gold layer must reproduce
"""
import argparse, csv, json, random, datetime as dt, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from domains import DOMAINS, CITIES, REGIONS, FIRST, LAST

def months(start, n):
    y, m = start.year, start.month
    for _ in range(n):
        yield dt.date(y, m, 1)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)

def make(domain):
    r = random.Random(f"m2-{domain}")
    D = DOMAINS[domain]; out = pathlib.Path("data") / domain
    for sub in ("company_a", "company_b", "new_month"): (out / sub).mkdir(parents=True, exist_ok=True)
    items = [dict(item_id=f"I{i+1:03d}", item_name=n, category=c, price=p) for i, (n, c, p) in enumerate(D["items"])]
    sku = {it["item_id"]: f"SKU-{r.randint(1000, 9999)}" for it in items}
    rcode = {"North": "N1", "South": "S1", "East": "E1", "West": "W1"}
    with open(out / "mapping.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "code", "maps_to", "kind"])
        for k, v in sku.items(): w.writerow(["company_b", v, k, "item"])
        for k, v in rcode.items(): w.writerow(["company_b", v, k, "region"])
    json.dump(items, open(out / "items.json", "w"), indent=1)
    stat_b = {"completed": "C", "cancelled": "X", "returned": "R"}
    tot = {}
    def gen(month, last_day, a_file, b_file, new_field=False):
        na = nb = 0
        fa = open(a_file, "w", newline=""); wa = csv.writer(fa)
        wa.writerow(["order_id", "order_date", "customer_id", "customer_city", "item_id", "quantity", "unit_price", "amount", "status"])
        fb = open(b_file, "w")
        d = month
        while d <= last_day:
            for _ in range(r.randint(120, 180)):
                it = r.choice(items); q = r.choices([1, 2, 3, 4], [60, 25, 10, 5])[0]; p = round(it["price"] * r.uniform(.85, 1.05), 2)
                st = r.choices(list(stat_b), [86, 8, 6])[0]; city = r.choice(CITIES); na += 1
                oid = f"A{d:%y%m%d}{na:05d}"
                when, cust = f"{d} {r.randint(7,22):02d}:{r.randint(0,59):02d}:00", f"A{r.randint(1, 4000):05d}"
                wa.writerow([oid, when, cust, city, it["item_id"], q, p, round(q * p, 2), st])
                if st == "completed": tot[("A", d.year)] = round(tot.get(("A", d.year), 0) + q * p, 2)
            if r.random() < 0.03:  # the export job sometimes writes the same order twice
                wa.writerow([oid, f"{d} 23:59:00", cust, city, it["item_id"], q, p, round(q * p, 2), st])
            for _ in range(r.randint(40, 80)):
                it = r.choice(items); q = r.choices([1, 2, 3, 4], [60, 25, 10, 5])[0]; p = round(it["price"] * r.uniform(.8, 1.1), 2)
                st = r.choices(list(stat_b), [84, 9, 7])[0]; city = r.choice(CITIES); nb += 1
                ts = int(dt.datetime.combine(d, dt.time(r.randint(7, 22), r.randint(0, 59))).replace(tzinfo=dt.timezone.utc).timestamp() * 1000)
                rec = {"orderNo": f"B-{d:%Y%m%d}-{nb:05d}", "orderTs": ts, "custRef": f"B{r.randint(1, 1500):05d}", "regionCode": rcode[REGIONS[city]],
                       "sku": sku[it["item_id"]], "qty": q, "priceInPaise": int(round(p * 100)), "state": stat_b[st]}
                if new_field and r.random() < 0.3: rec["coupon_code"] = r.choice(["NEW50", "FEST10", "LOYAL5"])
                fb.write(json.dumps(rec) + "\n")
                if st == "completed": tot[("B", d.year)] = round(tot.get(("B", d.year), 0) + q * p, 2)
            d += dt.timedelta(days=1)
        fa.close(); fb.close(); return na, nb
    A = B = 0
    for m in months(dt.date(2024, 12, 1), 24):
        last = (m.replace(day=28) + dt.timedelta(days=4)).replace(day=1) - dt.timedelta(days=1)
        a, b = gen(m, last, out / "company_a" / f"{m:%Y-%m}.csv", out / "company_b" / f"{m:%Y-%m}.json"); A += a; B += b
    base = dict(tot)
    gen(dt.date(2026, 12, 1), dt.date(2026, 12, 31), out / "new_month" / "company_a_2026-12.csv", out / "new_month" / "company_b_2026-12.json", new_field=True)
    with open(out / "expected.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["check", "value"])
        for (c, y), v in sorted(base.items()): w.writerow([f"completed revenue, company {c}, {y} (before new month)", round(v, 2)])
        w.writerow(["completed revenue, both companies, Dec 2026 (after the incremental load)", round(sum(v for (c, y), v in tot.items() if y == 2026) - sum(v for (c, y), v in base.items() if y == 2026), 2)])
    print(f"{domain}: {D['co']}, company A {A:,} rows, company B {B:,} rows, 24 months + 1 new month -> {out}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--domain", default="retail")
    a = ap.parse_args()
    for d in (DOMAINS if a.domain == "all" else [a.domain]): make(d)
