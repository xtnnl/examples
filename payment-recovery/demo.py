import base64, json, sqlite3, sys
from getpass import getpass
from http.client import HTTPSConnection, HTTPException
from http.server import BaseHTTPRequestHandler, HTTPServer
from uuid import UUID

order = "demo-62"
pid = "pay-62"
amount = {"value": "100.00", "currency": "RUB"}
if sys.argv[1:] == ["--shop"]:
    pid = str(UUID(input("Payment ID: ").strip()))
    shop = input("shopId: ").strip()
    key = getpass("Test key: ")
    auth = base64.b64encode(f"{shop}:{key}".encode()).decode()
elif sys.argv[1:]:
    sys.exit("Use --shop or no arguments")

def lookup():
    if pid == "pay-62":
        return {"id": pid, "test": True, "status": "succeeded",
                "amount": amount, "metadata": {"order_id": order}}
    api = HTTPSConnection("api.yookassa.ru", timeout=5)
    try:
        api.request("GET", "/v3/payments/" + pid,
                    headers={"Authorization": "Basic " + auth})
        response = api.getresponse()
        if response.status != 200:
            raise OSError("Payment lookup failed")
        return json.load(response)
    finally:
        api.close()

db = sqlite3.connect("lesson.db")
db.execute("CREATE TABLE IF NOT EXISTS paid (order_id TEXT PRIMARY KEY, payment_id TEXT)")

class Hook(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, message):
        print(status, message, flush=True)
        self.send_response(status)
        self.end_headers()

    def do_POST(self):
        self.connection.settimeout(5)
        if self.path != "/hooks/yookassa/test":
            return self.reply(404, "path")
        try:
            n = int(self.headers.get("Content-Length", "0"))
            if not 0 < n <= 65536:
                raise ValueError
            event = json.loads(self.rfile.read(n))
            if (event["event"] != "payment.succeeded"
                    or event["object"]["id"] != pid):
                raise ValueError
        except (ValueError, KeyError, TypeError, RecursionError, OSError):
            return self.reply(400, "reject")
        try:
            p = lookup()
            if not (p["test"] is True and p["id"] == pid
                    and p["status"] == "succeeded"
                    and p["metadata"]["order_id"] == order
                    and p["amount"] == amount):
                return self.reply(409, "mismatch")
            with db:
                db.execute("INSERT OR IGNORE INTO paid VALUES (?, ?)", (order, pid))
                saved = db.execute("SELECT payment_id FROM paid WHERE order_id = ?",
                                   (order,)).fetchone()
        except (OSError, HTTPException, ValueError, KeyError, TypeError, sqlite3.Error):
            return self.reply(503, "check API or DB")
        if saved != (pid,):
            return self.reply(409, "another payment")
        self.reply(200, "paid")

HTTPServer(("127.0.0.1", 3000), Hook).serve_forever()
