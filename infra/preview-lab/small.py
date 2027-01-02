"""Bounded paths for brief demonstrations on loopback. No file browser."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer, HTTPServer

def start(port, route, parallel=False):
    class Handler(BaseHTTPRequestHandler):
        timeout = 8

        def log_message(self, *_):
            pass

        def do_GET(self):
            status, text, *kind = route(self.path)
            data = (text + '\n').encode()
            self.send_response(status)
            self.send_header('Content-Type', (kind[0] if kind else 'text/plain') + '; charset=utf-8')
            self.send_header('Content-Length', str(len(data)))
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(data)

    engine = ThreadingHTTPServer if parallel else HTTPServer
    with engine(('127.0.0.1', port), Handler) as server:
        print('http://127.0.0.1:' + str(server.server_port), flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
