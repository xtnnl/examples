"""Приёмник изолированных учебных запросов. Python 3.10+."""
import importlib
import json
import re
import sys
import urllib.parse
from collections import OrderedDict
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 18631
HOST = '127.0.0.1'


def load(name):
    if not re.fullmatch('[a-z]+', name):
        raise SystemExit('Ожидается имя примера без расширения')
    return importlib.import_module('cases.' + name)


def encode(data, form=False):
    if form:
        return urllib.parse.urlencode(data).encode(), 'application/x-www-form-urlencoded'
    return json.dumps(data, ensure_ascii=False).encode(), 'application/json'


class Receiver(BaseHTTPRequestHandler):
    timeout = 5
    def log_message(self, *args):
        pass  # Ни заголовки, ни содержимое запроса в журнал не попадают.

    def reply(self, status, message):
        body = (message + '\n').encode()
        self.send_response(status)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != '/' + self.server.case:
            return self.reply(404, 'path')
        run = self.headers.get('X-Lab-Run', '')
        if not re.fullmatch(r'[a-f0-9]{24}', run):
            return self.reply(400, 'use probe.py')
        if self.headers.get('Transfer-Encoding') or len(self.headers.get_all('Content-Length', [])) != 1:
            return self.reply(400, 'length')
        try:
            n = int(self.headers['Content-Length'])
            if not 0 < n <= 8192:
                return self.reply(413, 'size')
            data = self.rfile.read(n)
            spec = self.server.spec
            form = getattr(spec, 'FORM', False)
            rows = spec.SAMPLES
            index, state = self.server.active.get(run, (0, {}))
            if index >= len(rows):
                return self.reply(409, 'complete')
            example, mime = encode(rows[index], form)
            if self.headers.get_content_type() != mime:
                return self.reply(415, 'content type')
            if data != example:
                return self.reply(409, 'fixture or order')
            if form:
                event = dict(urllib.parse.parse_qsl(data.decode(), keep_blank_values=True))
            else:
                event = json.loads(data)
            result = spec.review(event, state)
            self.server.active[run] = (index + 1, state)
            if len(self.server.active) > 64:
                self.server.active.popitem(last=False)
            print(f'{self.server.case} #{index+1} {result}', flush=True)
            return self.reply(200, result)
        except (KeyError, ValueError, TypeError, IndexError, AttributeError):
            return self.reply(400, 'fixture fields')


def serve(name, port=PORT):
    spec = load(name)
    server = HTTPServer((HOST, port), Receiver)
    server.spec = spec
    server.active = OrderedDict()
    server.case = name
    return server


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Пример запуска: python3 lab.py album')
    with serve(sys.argv[1]) as http:
        print(f'POST http://{HOST}:{PORT}/{http.case}', flush=True)
        try:
            http.serve_forever()
        except KeyboardInterrupt:
            pass
