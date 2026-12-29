"""Учебная мастерская. Записи хранятся до перезапуска процесса."""

import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock


TIMES = ("12:00", "15:00", "18:00")


class Workshop(ThreadingHTTPServer):
    def __init__(self, address):
        super().__init__(address, Handler)
        self.booked = set()
        self.lock = Lock()


class Handler(BaseHTTPRequestHandler):
    timeout = 5

    def log_message(self, *args):
        # Стандартный журнал пишет IP и URL. Для опыта нужны только итоги записи.
        pass

    def reply(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def is_slots_path(self):
        # Проверяем исходный путь до нормализации двойного слеша в http.server.
        return self.requestline.split()[1] == "/api/slots"

    def do_GET(self):
        if not self.is_slots_path():
            return self.reply(404, {"error": "not_found"})
        with self.server.lock:
            slots = [{"time": t, "booked": t in self.server.booked} for t in TIMES]
        self.reply(200, {"slots": slots})

    def do_POST(self):
        if not self.is_slots_path():
            return self.reply(404, {"error": "not_found"})
        if self.headers.get_content_type() != "application/json":
            return self.reply(415, {"error": "expected_json"})
        lengths = self.headers.get_all("Content-Length", [])
        if len(lengths) != 1 or "Transfer-Encoding" in self.headers:
            return self.reply(400, {"error": "invalid_length"})
        try:
            size = int(lengths[0])
            if not 0 < size <= 128:
                return self.reply(413, {"error": "invalid_size"})
            data = json.loads(self.rfile.read(size).decode("utf-8"))
        except ValueError:
            return self.reply(400, {"error": "invalid_json"})
        if not isinstance(data, dict) or set(data) != {"time"} or data["time"] not in TIMES:
            return self.reply(400, {"error": "invalid_slot"})

        # Проверка и запись неделимы, даже если два человека нажали одновременно.
        time = data["time"]
        with self.server.lock:
            if time in self.server.booked:
                print(f"409  {time}  taken", flush=True)
                status, result = 409, {"error": "taken"}
            else:
                self.server.booked.add(time)
                code = "MK-" + time.replace(":", "")
                print(f"201  {time}  {code}", flush=True)
                status, result = 201, {"time": time, "code": code}
        self.reply(status, result)


if __name__ == "__main__":
    with Workshop((os.getenv("DEMO_BIND", "127.0.0.1"), 8000)) as server:
        server.serve_forever()
