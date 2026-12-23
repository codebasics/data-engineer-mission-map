"""Run sql/answers/q1.sql to q10.sql against your warehouse and compare with the expected answers.

    python scripts/check_answers.py
A number matches if it is within 0.5%. A list of (label, value) rows matches if the labels and order match.
"""
import csv, json, os, sys, pathlib
from sqlalchemy import create_engine, text
sys.path.insert(0, "src")
from config import DB_URL, DATA_DIR

eng = create_engine(DB_URL)
exp = list(csv.DictReader(open(f"{DATA_DIR}/expected_answers.csv")))
close = lambda a, b: abs(float(a) - float(b)) <= 0.005 * max(1, abs(float(b)))
ok = 0
for e in exp:
    n = e["id"][1:]; f = pathlib.Path(f"sql/answers/q{n}.sql"); want = json.loads(e["answer"])
    q = f.read_text().strip()
    if not q or all(l.strip().startswith("--") for l in q.splitlines()):
        print(f"{e['id']}  not written yet   {e['question']}"); continue
    try:
        with eng.connect() as c:
            rows = [tuple(r) for r in c.execute(text(q))]
        if isinstance(want, list) and want and isinstance(want[0], list):
            good = len(rows) >= len(want) and all(str(r[0]) == str(w[0]) and close(r[1], w[1]) for r, w in zip(rows, want))
        elif isinstance(want, list):
            good = len(rows) == 1 and str(rows[0][0]) == str(want[0]) and close(rows[0][1], want[1])
        else:
            good = len(rows) == 1 and close(rows[0][0], want)
        ok += good
        print(f"{e['id']}  {'PASS' if good else 'FAIL'}   {e['question']}" + ("" if good else f"\n      got {rows[:5]}\n      want {str(want)[:200]}"))
    except Exception as x:
        print(f"{e['id']}  ERROR  {x.__class__.__name__}: {str(x).splitlines()[0]}")
print(f"\n{ok}/10 correct")
