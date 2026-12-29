import io
import json
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr, redirect_stdout
from http.client import HTTPConnection
from threading import Barrier, Thread

from api import Workshop


class TestWorkshop(unittest.TestCase):
    def setUp(self):
        self.server = Workshop(("127.0.0.1", 0))
        thread = Thread(target=self.server.serve_forever, args=(0.02,))
        thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(thread.join)
        self.addCleanup(self.server.shutdown)

    def request(self, method="GET", path="/api/slots", body=None, mime="application/json"):
        conn = HTTPConnection(*self.server.server_address, timeout=4)
        try:
            conn.request(method, path, body, {"Content-Type": mime})
            response = conn.getresponse()
            self.assertEqual(response.getheader("Cache-Control"), "no-store")
            return response.status, json.load(response)
        finally:
            conn.close()

    def book(self):
        return self.request("POST", body='{"time":"15:00"}')

    def test_booking_and_stale_list(self):
        slots = [{"time": t, "booked": False} for t in ("12:00", "15:00", "18:00")]
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(self.request(), (200, {"slots": slots}))
            self.assertEqual(self.book(), (201, {"time": "15:00", "code": "MK-1500"}))
            self.assertEqual(self.book(), (409, {"error": "taken"}))
            slots[1]["booked"] = True
            self.assertEqual(self.request(), (200, {"slots": slots}))
        self.assertEqual(out.getvalue(), "201  15:00  MK-1500\n409  15:00  taken\n")
        self.assertEqual(err.getvalue(), "")

    def test_simultaneous_visitors(self):
        gate = Barrier(4, timeout=4)

        def reserve(_):
            gate.wait()
            return self.book()

        with redirect_stdout(io.StringIO()), ThreadPoolExecutor(max_workers=4) as pool:
            replies = list(pool.map(reserve, range(4)))
        self.assertEqual(replies.count((201, {"time": "15:00", "code": "MK-1500"})), 1)
        self.assertEqual(replies.count((409, {"error": "taken"})), 3)

    def test_exact_path(self):
        for path in ("/", "/slots", "/api/slots/", "//api/slots", "/api/slots?time=15"):
            for method in ("GET", "POST"):
                with self.subTest(method=method, path=path):
                    self.assertEqual(self.request(method, path)[0], 404)

    def test_reject_invalid_booking(self):
        for body in ("{", "null", "[]", "{}", '{"time":42}', '{"time":"14:00"}',
                     '{"time":"15:00","name":"Ada"}', b"\xff"):
            with self.subTest(body=body):
                self.assertEqual(self.request("POST", body=body)[0], 400)
        self.assertEqual(self.request("POST", body="x" * 129)[0], 413)
        self.assertEqual(self.request("POST", body="{}", mime="text/plain")[0], 415)
        self.assertFalse(any(slot["booked"] for slot in self.request()[1]["slots"]))


if __name__ == "__main__":
    unittest.main()
