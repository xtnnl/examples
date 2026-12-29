"""Payment delivery lab. Only synthetic data and a local SQLite database. Python 3.10+."""
import argparse
from contextlib import closing
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sqlite3

DB = Path("lab.sqlite")
ROUTE = "/hooks/yookassa"
REFERENCE = Path("provider.json")

def state():
    with closing(sqlite3.connect(DB)) as db:
        db.execute("CREATE TABLE IF NOT EXISTS access(order_id TEXT PRIMARY KEY, payment_id TEXT UNIQUE)")
        db.execute("CREATE TABLE IF NOT EXISTS inbox(seq INTEGER PRIMARY KEY, marker TEXT)")
        db.commit()
        grants = db.execute("SELECT COUNT(*) FROM access").fetchone()[0]
        hits = db.execute("SELECT COUNT(*) FROM inbox").fetchone()[0]
        last = db.execute("SELECT marker FROM inbox ORDER BY seq DESC LIMIT 1").fetchone()
        return dict(order="1042", status="paid" if grants else "pending",
                    hits=hits, last=last[0] if last else "-", grants=grants)

def reconcile(apply=False):
    # The local file models a trusted read. It never comes from the webhook.
    p = json.loads(REFERENCE.read_text(encoding="utf-8"))
    fields = {
        "payment_id": p["id"] == "pay-1042",
        "shop": p["recipient"]["account_id"] == "lab",
        "test": p["test"] is True,
        "order_id": p["metadata"]["order_id"] == "1042",
        "status": p["status"] == "succeeded" and p["paid"] is True,
        "amount": Decimal(p["amount"]["value"]) == Decimal("490.00"),
        "currency": p["amount"]["currency"] == "RUB",
        "refund": Decimal(p["refunded_amount"]["value"]) == 0
                  and p["refunded_amount"]["currency"] == "RUB"
    }
    for key, valid in fields.items():
        if not valid:
            return "review: " + key
    if not apply:
        return "match: succeeded, 490.00 RUB"
    with closing(sqlite3.connect(DB, timeout=5)) as db, db:
        cur = db.execute("INSERT INTO access VALUES (?,?) ON CONFLICT(order_id) DO NOTHING",
                         ("1042", p["id"]))
        return "applied" if cur.rowcount else "already_applied"

class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(4)
    def log_message(self, *_):
        pass
    def reply(self, status, body, kind="text/plain"):
        data = (body+"\n").encode()
        self.send_response(status)
        self.send_header("Content-Type", kind+"; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        self.reply(405, "POST only")
    def do_POST(self):
        if self.path != ROUTE:
            if self.server.strict:
                print("POST 404 route not found", flush=True)
                return self.reply(404, "route not found")
            # Deliberately reproduce an incorrectly configured catch-all.
            return self.reply(200, "<html>Shop</html>", "text/html")
        if self.headers.get_content_type() != "application/json":
            return self.reply(415,"JSON only")
        try:
            n = int(self.headers.get("Content-Length","0"))
            if not 0 < n <= 2048:
                return self.reply(413, "body size")
            msg = json.loads(self.rfile.read(n))
            if msg == {"probe":"lab-72"}:
                label = "lab-72"
            elif (msg["type"]=="notification" and msg["event"]=="payment.succeeded"
                  and msg["object"]["id"]=="pay-1042"):
                label = "pay-1042"
            else:
                return self.reply(400, "unknown")
        except (KeyError, ValueError, TypeError, RecursionError):
            return self.reply(400,"bad request")
        with closing(sqlite3.connect(DB)) as db, db:
            db.execute("INSERT INTO inbox(marker) VALUES (?)",(label,))
        if label == "lab-72":
            return self.reply(200,"probe: lab-72")
        result = reconcile(True)
        return self.reply(409 if result.startswith("review") else 200,result)

def serve(strict,port=3000):
    state()
    with ThreadingHTTPServer(("127.0.0.1",port),Handler) as server:
        server.strict = strict
        print("127.0.0.1:%s  %s" % (port,"strict" if strict else "fallback"),flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__=="__main__":
    ap = argparse.ArgumentParser()
    sub=ap.add_subparsers(dest="action",required=True)
    sub.add_parser("serve").add_argument("--strict",action="store_true")
    sub.add_parser("check").add_argument("--apply",action="store_true")
    sub.add_parser("status")
    a=ap.parse_args()
    if a.action=="serve":
        serve(a.strict)
    else:
        state()
        if a.action=="check":
            print(reconcile(a.apply))
        print("order={order}  {status}  grants={grants}\nhits={hits}  last={last}".format(**state()))
