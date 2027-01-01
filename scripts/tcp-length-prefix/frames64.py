import socket, socketserver, sys, time

class Meter(socketserver.BaseRequestHandler):
    def handle(self):
        data = b"\x00\x04A=17\x00\x05B=205"
        self.request.settimeout(3)
        self.request.sendall(data[:3])
        time.sleep(0.2)
        self.request.sendall(data[3:])

def take(conn, n):
    buf = bytearray()
    while len(buf) < n:
        part = conn.recv(min(4, n - len(buf)))
        if not part:
            raise EOFError(f"received {len(buf)} of {n}")
        buf.extend(part)
    return bytes(buf)

if len(sys.argv) == 1:
    with socketserver.TCPServer(("127.0.0.1", 19664), Meter) as srv:
        srv.serve_forever()
else:
    with socket.create_connection((sys.argv[1], int(sys.argv[2])), 5) as conn:
        for index in (1, 2):
            size = int.from_bytes(take(conn, 2), "big")
            if not 1 <= size <= 32:
                raise ValueError(size)
            print(index, size, take(conn, size).decode("ascii"))
