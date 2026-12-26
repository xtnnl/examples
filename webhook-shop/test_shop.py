import http.client
import json
import sqlite3
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import shop


class TestShop(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        for mock in (patch.object(shop, "DB", Path(tmp.name) / "db.sqlite"),
                     patch.object(shop, "attempts", [])):
            mock.start()
            self.addCleanup(mock.stop)
        with closing(sqlite3.connect(shop.DB)) as db:
            db.execute("CREATE TABLE outbox(event_id TEXT PRIMARY KEY, status TEXT UNIQUE)")
        self.api = shop.ThreadingHTTPServer(("127.0.0.1", 0), shop.Hook)
        self.addCleanup(self.api.server_close)
        threading.Thread(target=self.api.serve_forever, daemon=True).start()
        self.addCleanup(self.api.shutdown)

    def send(self, event, path="/hooks"):
        with closing(http.client.HTTPConnection(*self.api.server_address, timeout=5)) as client:
            client.request("POST", path, json.dumps(event), {"Content-Type": "application/json"})
            response = client.getresponse()
            return response.status, json.load(response)["result"]

    def rows(self):
        with closing(sqlite3.connect(shop.DB)) as db:
            return db.execute("SELECT event_id FROM outbox ORDER BY rowid").fetchall()

    def test_delivery(self):
        first, second = shop.EVENTS
        self.assertEqual(self.send(first, "/hook"), (404, "not_found"))
        self.assertEqual(self.rows(), [])
        self.assertEqual(self.send(first), (200, "queued"))
        self.assertEqual(self.send(first), (200, "duplicate"))
        self.assertEqual(self.rows(), [("evt-73",)])
        self.assertEqual(self.send(second), (200, "queued"))
        self.assertEqual(self.rows(), [("evt-73",), ("evt-74",)])

    def test_out_of_order_or_unknown(self):
        self.assertEqual(self.send(shop.EVENTS[1]), (409, "pickup_required"))
        self.assertEqual(self.send({"id": "unknown"}), (400, "unexpected_event"))
        self.assertEqual(self.rows(), [])

    def test_concurrent_retries(self):
        with ThreadPoolExecutor(max_workers=4) as pool:
            responses = list(pool.map(self.send, [shop.EVENTS[0]] * 4))
        self.assertCountEqual(responses, [(200, "queued")] + [(200, "duplicate")] * 3)
        self.assertEqual(self.rows(), [("evt-73",)])
