import socket, socketserver, sys

class Reader(socketserver.BaseRequestHandler):
    def handle(self):
        s = self.request
        s.settimeout(1.5)
        buf = bytearray()
        try:
            while len(buf) < 8 and not buf.endswith(b"\n"):
                part = s.recv(1)
                if not part:
                    break
                buf.extend(part)
        except socket.timeout:
            pass
        status = {b"BOX65\r": b"CR", b"BOX65\n": b"LF",
                  b"BOX65\r\n": b"OK"}.get(bytes(buf), b"OTHER")
        s.sendall(status + b"\n")

if len(sys.argv) == 1:
    with socketserver.TCPServer(("127.0.0.1", 19665), Reader) as srv:
        srv.serve_forever()
else:
    for suffix in (b"\r", b"\n", b"\r\n"):
        with socket.create_connection((sys.argv[1], int(sys.argv[2])), 6) as s:
            s.sendall(b"BOX65" + suffix)
            with s.makefile("rb") as f:
                print(suffix.hex(), f.readline(16).strip().decode("ascii"))
