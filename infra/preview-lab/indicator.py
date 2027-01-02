import socket
import socketserver
import sys
import os
from small import start

class Station(socketserver.StreamRequestHandler):
    def handle(self):
        self.connection.settimeout(1)
        if self.rfile.readline(16) == b'STATE\n':
            self.wfile.write(b'READY\n')

def indicator(path):
    if path != '/lamp':
        return 404, 'missing'
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            s.connect('station.sock')
            s.sendall(b'STATE\n')
            with s.makefile('rb') as reply:
                if reply.readline(16) == b'READY\n':
                    return 200, 'green'
    except OSError:
        pass
    return 503, 'no signal'

if sys.argv[1:] == ['station']:
    os.umask(0o077)
    with socketserver.UnixStreamServer('station.sock', Station) as app:
        try:
            app.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            os.unlink('station.sock')
elif sys.argv[1:] == ['web']:
    start(19561, indicator)
else:
    raise SystemExit('indicator.py station | web')
