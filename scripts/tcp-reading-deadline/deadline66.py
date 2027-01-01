import socket, socketserver, sys, time

class Slow(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.settimeout(2)
        for i in range(5):
            if i:
                time.sleep(0.6)
            try:
                self.request.sendall(b"x")
            except OSError:
                return

if len(sys.argv) == 1:
    with socketserver.TCPServer(("127.0.0.1", 19666), Slow) as srv:
        srv.serve_forever()
else:
    for mode in ("each", "total"):
        with socket.create_connection((sys.argv[1], int(sys.argv[2])), 5) as s:
            start = time.monotonic()
            count = 0
            status = "complete"
            while count < 5:
                left = 1 if mode == "each" else start + 1 - time.monotonic()
                if left <= 0:
                    status = "deadline"
                    break
                s.settimeout(left)
                try:
                    part = s.recv(1)
                except socket.timeout:
                    status = "timeout"
                    break
                if not part:
                    status = "EOF"
                    break
                count += 1
            print(mode, count, status, round(time.monotonic() - start, 2))
