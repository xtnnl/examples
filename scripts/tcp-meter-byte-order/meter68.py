import socket, socketserver, struct, sys

class Source(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.settimeout(2)
        self.request.sendall(bytes.fromhex("01 02"))

if len(sys.argv) == 1:
    with socketserver.TCPServer(("127.0.0.1", 19668), Source) as srv:
        srv.serve_forever()
else:
    with socket.create_connection((sys.argv[1], int(sys.argv[2])), 5) as conn:
        with conn.makefile("rb") as stream:
            raw = stream.read(2)
    if len(raw) != 2:
        raise EOFError(raw.hex())
    print("hex", raw.hex())
    for fmt in (">h", "<h", ">H"):
        print(fmt, struct.unpack(fmt, raw)[0] / 10)
