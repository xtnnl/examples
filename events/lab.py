"""Локальный опыт с фиксированными данными. Только Python 3.10+."""
import argparse
import importlib
import json
import re
from collections import OrderedDict
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PORT = 18731


def select(remote=False):
    names = sorted(f.stem for f in Path(__file__).with_name("cases").glob("[a-z]*.py"))
    parser = argparse.ArgumentParser()
    parser.add_argument("case", choices=names)
    if remote:
        parser.add_argument("target", nargs="?")
    args = parser.parse_args()
    return args, importlib.import_module("cases." + args.case)


def sample(case, i):
    data = case.events[i]
    head = {"Content-Type": "application/json"}
    if hasattr(case, "headers"):
        head.update(case.headers[i])
    return head, json.dumps(data, ensure_ascii=False).encode()


def server(case, name):
    runs = OrderedDict()

    class Test(BaseHTTPRequestHandler):
        timeout = 5

        def log_message(self, *_):
            pass

        def reply(self, status, result):
            body = result.encode()
            self.send_response(status)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            if self.path != "/" + name:
                return self.reply(404, "path")
            run = self.headers.get("X-Test-Run", "")
            if not re.fullmatch("[a-f0-9]{32}", run):
                return self.reply(400, "run")
            i, memory = runs.get(run, (0, {}))
            h, raw = sample(case, i)
            if self.headers.get_all("Content-Length") != [str(len(raw))] or "Transfer-Encoding" in self.headers:
                return self.reply(400, "size")
            if any(self.headers.get_all(k) != [v] for k, v in h.items()):
                return self.reply(400, "headers")
            if name == "cloud" and {k.lower() for k in self.headers if k.lower().startswith("ce-")} != {k.lower() for k in h if k.lower().startswith("ce-")}:
                return self.reply(400, "attributes")
            body = self.rfile.read(len(raw))
            if body != raw:
                return self.reply(422, "sample")
            event = json.loads(body)
            if name == "cloud":
                answer = case.review(event, memory, self.headers)
            else:
                answer = case.review(event, memory)
            if i + 1 == len(case.events):
                runs.pop(run, None)
            else:
                runs[run] = i + 1, memory
                if len(runs) > 32:
                    runs.popitem(last=False)
            self.reply(200, answer)

    return HTTPServer(("127.0.0.1", PORT), Test)


if __name__ == "__main__":
    args, mod = select()
    with server(mod, args.case) as app:
        print(f"POST http://127.0.0.1:{PORT}/{args.case}", flush=True)
        try:
            app.serve_forever()
        except KeyboardInterrupt:
            pass
