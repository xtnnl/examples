"""Учебный магазин. Только для двух тестовых событий. Python 3.10+."""
import json
import sqlite3
import threading
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE / 'shop.sqlite'
EVENTS = [json.loads((HERE / f).read_text()) for f in ('pickup.json', 'delivered.json')]
lock = threading.Lock()
attempts = []


def apply_event(data):
    # Один ряд = одно извещение в локальной очереди. Ничего не отправляем.
    if data not in EVENTS:
        return 400, 'unexpected_event'
    with closing(sqlite3.connect(DB)) as db, db:
        db.execute('BEGIN IMMEDIATE')
        if db.execute('SELECT 1 FROM outbox WHERE event_id=?', (data['id'],)).fetchone():
            return 200, 'duplicate'
        if data == EVENTS[1] and not db.execute('SELECT 1 FROM outbox').fetchone():
            return 409, 'pickup_required'
        db.execute('INSERT INTO outbox VALUES (?,?)', (data['id'], data['status']))
    return 200, 'queued'


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, body, mime='text/plain'):
        raw = body.encode()
        self.send_response(code)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


class Hook(Handler):
    def do_GET(self):
        self.reply(404, 'Not found')

    def do_POST(self):
        self.connection.settimeout(4)
        if self.path not in ('/hook', '/hooks'):
            return self.reply(404, 'Not found')
        try:
            n = int(self.headers.get('Content-Length', '0'))
            if not 0 < n <= 512 or self.headers.get_content_type() != 'application/json':
                raise ValueError()
            data = json.loads(self.rfile.read(n))
        except (ValueError, TimeoutError, RecursionError):
            return self.reply(400, 'Invalid data')
        with lock:
            code, result = (404, 'not_found') if self.path != '/hooks' else apply_event(data)
            if data in EVENTS:
                attempts.insert(0, [self.path, code, result, data['id']])
                del attempts[5:]
        self.reply(code, json.dumps({'result': result}) + '\n')


class Dashboard(Handler):
    def do_GET(self):
        if self.path == '/':
            return self.reply(200, (HERE / 'shop.html').read_text(), 'text/html')
        if self.path != '/state':
            return self.reply(404, 'Not found')
        with lock, closing(sqlite3.connect(DB)) as db:
            rows = db.execute('SELECT * FROM outbox ORDER BY rowid').fetchall()
            body = json.dumps({'attempts': attempts, 'outbox': rows})
        self.reply(200, body, 'application/json')


if __name__ == '__main__':
    with closing(sqlite3.connect(DB)) as db:
        db.execute('CREATE TABLE IF NOT EXISTS outbox(event_id TEXT PRIMARY KEY, status TEXT UNIQUE)')
    with ThreadingHTTPServer(('127.0.0.1', 3000), Hook) as api, \
         ThreadingHTTPServer(('127.0.0.1', 8080), Dashboard) as ui:
        threading.Thread(target=api.serve_forever, daemon=True).start()
        print('Заказ   http://127.0.0.1:8080')
        print('Вебхук  POST /hooks  ·  порт 3000')
        try:
            ui.serve_forever()
        except KeyboardInterrupt:
            api.shutdown()
