"""Generate the Mission 1 data for one company: 30 daily files with real-world mess, plus the API source.

Usage:
    python scripts/make_data.py --domain retail          # writes data/retail/
    python scripts/make_data.py --domain all             # all six companies

What you get in data/<domain>/:
    daily/YYYY-MM-DD.csv     one export per day. Mess on purpose: duplicates, late rows (in a later file),
                             mixed date formats, amounts with commas, a few invalid rows
    api/                     what the mock API serves (do not read these files in your pipeline; call the API)
    business_questions.md    10 questions your warehouse must answer
    expected_answers.csv     the right answers, to check yours against (python scripts/check_answers.py)
"""
import argparse, csv, json, random, datetime as dt, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from domains import DOMAINS, CITIES, REGIONS, FIRST, LAST

START = dt.date(2026, 11, 1)
DAYS = 30

def make(domain, seed=7):
    r = random.Random(f"{domain}-{seed}")
    D = DOMAINS[domain]
    out = pathlib.Path("data") / domain
    (out / "daily").mkdir(parents=True, exist_ok=True); (out / "api").mkdir(parents=True, exist_ok=True)

    items = [dict(item_id=f"I{i+1:03d}", item_name=n, category=c, list_price=p) for i, (n, c, p) in enumerate(D["items"])]
    custs = []
    for i in range(500):
        city = r.choice(CITIES)
        custs.append(dict(customer_id=f"C{i+1:04d}", name=f"{r.choice(FIRST)} {r.choice(LAST)}", city=city,
                          segment=r.choice(["New", "Regular", "Premium"]), signup_date=str(START - dt.timedelta(days=r.randint(30, 900)))))
    # history: some customers move city on day 10 and day 20 (slowly changing dimension)
    history = [dict(c, valid_from=str(START - dt.timedelta(days=1)), valid_to="9999-12-31") for c in custs]
    for move_day in (10, 20):
        day = START + dt.timedelta(days=move_day - 1)
        for c in r.sample(custs, 40):
            cur = [h for h in history if h["customer_id"] == c["customer_id"] and h["valid_to"] == "9999-12-31"][0]
            new_city = r.choice([x for x in CITIES if x != cur["city"]])
            cur["valid_to"] = str(day - dt.timedelta(days=1))
            history.append(dict(cur, city=new_city, valid_from=str(day), valid_to="9999-12-31"))
    with open(out / "api" / "customer_history.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(history[0])); w.writeheader(); w.writerows(history)
    json.dump(items, open(out / "api" / "items.json", "w"), indent=1)

    def city_on(cid, day):
        for h in history:
            if h["customer_id"] == cid and h["valid_from"] <= str(day) <= h["valid_to"]:
                return h["city"]

    truth, files = [], {START + dt.timedelta(days=d): [] for d in range(DAYS + 2)}
    n = 0
    for d in range(DAYS):
        day = START + dt.timedelta(days=d)
        for _ in range(r.randint(180, 320)):
            n += 1
            it = r.choice(items); q = r.choices([1, 2, 3, 4, 5], [55, 25, 10, 6, 4])[0]
            price = round(it["list_price"] * r.uniform(0.85, 1.05), 2)
            ts = dt.datetime.combine(day, dt.time(r.randint(7, 22), r.randint(0, 59), r.randint(0, 59)))
            row = dict(txn_id=f"T{n:06d}", txn_time=ts.isoformat(sep=" "), customer_id=r.choice(custs)["customer_id"], item_id=it["item_id"],
                       quantity=q, unit_price=price, amount=round(q * price, 2),
                       status=r.choices(["completed", "cancelled", "returned"], [86, 8, 6])[0], channel=r.choice(["app", "web", "store"]))
            truth.append(row)
            lag = r.choices([0, 1, 2], [94, 4, 2])[0]          # late rows land in a later file
            files[day + dt.timedelta(days=lag)].append(dict(row))
    cols = list(truth[0])
    last = START + dt.timedelta(days=DAYS - 1)
    for day in [d for d in files if d > last]:  # late rows past the month land in the last file
        files[last] += files.pop(day)
    for day, rows in files.items():
        mess = []
        for row in rows:
            x = dict(row)
            if r.random() < 0.02:  # a different date format from an old system
                x["txn_time"] = dt.datetime.fromisoformat(x["txn_time"]).strftime("%d/%m/%Y %H:%M")
            if r.random() < 0.01:
                x["amount"] = f"{float(x['amount']):,.2f}"
            mess.append(x)
            if r.random() < 0.02:
                mess.append(dict(x))  # exact duplicate
        for _ in range(r.randint(1, 3)):  # invalid rows that must be rejected, not loaded
            bad = dict(r.choice(rows)); bad["txn_id"] = "T9" + str(r.randint(10000, 99999))
            k = r.choice(["quantity", "customer_id", "item_id"])
            bad[k] = {"quantity": -1, "customer_id": "", "item_id": "I999"}[k]
            mess.append(bad)
        r.shuffle(mess)
        with open(out / "daily" / f"{day}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(mess)

    # expected answers from the clean truth
    done = [t for t in truth if t["status"] == "completed"]
    item = {i["item_id"]: i for i in items}
    rev = round(sum(t["amount"] for t in done), 2)
    def top(keyf, k=None):
        agg = {}
        for t in done: agg[keyf(t)] = round(agg.get(keyf(t), 0) + t["amount"], 2)
        s = sorted(agg.items(), key=lambda x: -x[1]); return s[:k] if k else s
    byday = top(lambda t: t["txn_time"][:10], 1)[0]
    nonc = [t for t in truth if t["status"] != "cancelled"]
    region_at = top(lambda t: REGIONS[city_on(t["customer_id"], t["txn_time"][:10])])
    region_now = {}
    cur_city = {h["customer_id"]: h["city"] for h in history if h["valid_to"] == "9999-12-31"}
    for t in done: k = REGIONS[cur_city[t["customer_id"]]]; region_now[k] = round(region_now.get(k, 0) + t["amount"], 2)
    Q = [
        ("Q1", "Total revenue from completed " + D["txn"] + " in November 2026", rev),
        ("Q2", "Revenue by " + D["item"] + " category, highest first", top(lambda t: item[t["item_id"]]["category"])),
        ("Q3", "Top 5 " + D["items_pl"] + " by revenue", [(item[k]["item_name"], v) for k, v in top(lambda t: t["item_id"], 5)]),
        ("Q4", "Number of distinct customers with 5 or more completed transactions", sum(1 for c in {t["customer_id"] for t in done} if sum(t["customer_id"] == c for t in done) >= 5)),
        ("Q5", "Average value of a completed transaction", round(rev / len(done), 2)),
        ("Q6", "Revenue by channel", top(lambda t: t["channel"])),
        ("Q7", "Return rate: returned transactions as a % of all transactions that were not cancelled", round(100 * sum(t["status"] == "returned" for t in nonc) / len(nonc), 2)),
        ("Q8", "The day with the highest revenue, and its revenue", list(byday)),
        ("Q9", "Revenue by region, using the customer's city AT THE TIME of the transaction (needs SCD Type 2)", region_at),
        ("Q10", "Revenue by region using the customer's CURRENT city (compare with Q9: why do they differ?)", sorted(region_now.items(), key=lambda x: -x[1])),
    ]
    with open(out / "expected_answers.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "question", "answer"])
        for q in Q: w.writerow([q[0], q[1], json.dumps(q[2])])
    with open(out / "business_questions.md", "w") as f:
        f.write(f"# {D['co']}: the 10 questions your warehouse must answer\n\nWrite one SQL file per question in `sql/answers/` (q1.sql to q10.sql).\n"
                "Each query should return one value, or rows of (label, value). Then run `python scripts/check_answers.py`.\n\n")
        for q in Q: f.write(f"- **{q[0]}.** {q[1]}\n")
    print(f"{domain}: {D['co']}, {len(truth)} clean {D['txn']}, {DAYS} daily files, 500 customers ({len(history) - 500} city changes), {len(items)} {D['items_pl']} -> {out}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--domain", default="retail", help="retail, finance, health, food, mfg, hr or all")
    a = ap.parse_args()
    for d in (DOMAINS if a.domain == "all" else [a.domain]):
        make(d)
