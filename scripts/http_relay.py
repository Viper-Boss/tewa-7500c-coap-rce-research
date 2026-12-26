"""Tiny HTTP command relay: device pulls /cmd.txt, posts output to /up."""
import http.server, socketserver, os, time, threading

BASE = os.path.dirname(os.path.abspath(__file__))
CMD = os.path.join(BASE, "c2_cmd.txt")
OUT = os.path.join(BASE, "c2_out.log")
PORT = 8000


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/cmd.txt":
            try:
                data = open(CMD, "rb").read()
            except FileNotFoundError:
                data = b""
            if not data:
                data = b"sleep 3"
            self.send_response(200)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        elif self.path.startswith("/file/"):
            name = os.path.basename(self.path)
            fp = os.path.join(BASE, name)
            try:
                data = open(fp, "rb").read()
                self.send_response(200)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            except FileNotFoundError:
                self.send_response(404)
                self.send_header("Content-Length", "0")
                self.end_headers()
        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    def do_POST(self):
        if self.path == "/up":
            n = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(n) if n else b""
            with open(OUT, "ab") as f:
                f.write(f"\n===== {time.strftime('%H:%M:%S')} =====\n".encode())
                f.write(body)
            self.send_response(200)
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"ok")
        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    def log_message(self, fmt, *args):
        print(time.strftime("[%H:%M:%S]"), fmt % args, flush=True)


socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), H) as srv:
    print("C2 relay on 0.0.0.0:8000", flush=True)
    srv.serve_forever()
