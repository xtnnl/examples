import socket, socketserver, sys, time
from contextlib import ExitStack

now = time.monotonic
class Measure(socketserver.BaseRequestHandler):
    def handle(self):
        print("start", round(now(), 2), flush=True)
        time.sleep(2)
        self.request.settimeout(2)
        self.request.sendall(b"7")
        print("end", round(now(), 2), flush=True)

if len(sys.argv) == 1:
    with socketserver.TCPServer(("127.0.0.1", 19667), Measure) as srv:
        srv.serve_forever()
else:
    with ExitStack() as stack:
        start = now()
        sockets = []
        for i in (1, 2):
            s = socket.create_connection((sys.argv[1], int(sys.argv[2])), 8)
            sockets.append(stack.enter_context(s))
            print("connected", i, round(now() - start, 2))
        for i, s in enumerate(sockets, 1):
            print("read", i, s.recv(1), round(now() - start, 2))
