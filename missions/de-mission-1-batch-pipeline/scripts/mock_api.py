"""A small local API that serves customers and items, 100 rows a page, like a real SaaS API.

    python scripts/mock_api.py --domain retail       # http://localhost:8000

Endpoints:
    GET /customers?page=1&as_of=2026-11-15    customers as they were on that date
    GET /items?page=1
Response: {"page": 1, "pages": 5, "total": 500, "data": [...]}
About 5% of requests fail with HTTP 503 on purpose. Your extract code must retry.
"""
import argparse, csv, json, random, pathlib, sys, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from domains import REGIONS
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ap = argparse.ArgumentParser(); ap.add_argument("--domain", default="retail"); ap.add_argument("--port", type=int, default=8000)
ap.add_argument("--fail-rate", type=float, default=0.05)
A = ap.parse_args()
BASE = pathlib.Path("data") / A.domain / "api"
HIST = list(csv.DictReader(open(BASE / "customer_history.csv")))
ITEMS = json.load(open(BASE / "items.json"))
PAGE = 100

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = dict(urllib.parse.parse_qsl(u.query))
        if random.random() < A.fail_rate:
            return self.send(503, {"error": "Service temporarily unavailable. Try again."})
        if u.path == "/customers":
            as_of = q.get("as_of", "9999-12-30")
            rows = [{k: v for k, v in h.items() if k not in ("valid_from", "valid_to")} | {"region": REGIONS[h["city"]], "updated_at": h["valid_from"]}
                    for h in HIST if h["valid_from"] <= as_of <= h["valid_to"]]
        elif u.path == "/items":
            rows = ITEMS
        else:
            return self.send(404, {"error": "Not found. Try /customers or /items"})
        page = max(1, int(q.get("page", 1))); pages = max(1, -(-len(rows) // PAGE))
        self.send(200, {"page": page, "pages": pages, "total": len(rows), "data": rows[(page - 1) * PAGE: page * PAGE]})
    def send(self, code, body):
        b = json.dumps(body).encode(); self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def log_message(self, *a): pass

print(f"Mock API for {A.domain} on http://localhost:{A.port} (fail rate {A.fail_rate:.0%})")
ThreadingHTTPServer(("0.0.0.0", A.port), H).serve_forever()
