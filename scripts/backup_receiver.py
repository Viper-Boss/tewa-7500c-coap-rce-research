#!/usr/bin/env python3
"""备份接收服务：POST /<name> 保存到 backup/ 目录。"""
import http.server, socketserver, os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backup")
os.makedirs(BASE, exist_ok=True)


class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        name = os.path.basename(self.path.strip("/")) or "unnamed"
        n = int(self.headers.get("Content-Length", 0))
        with open(os.path.join(BASE, name), "wb") as f:
            remain = n
            while remain > 0:
                chunk = self.rfile.read(min(remain, 1 << 20))
                if not chunk:
                    break
                f.write(chunk)
                remain -= len(chunk)
        print(f"[saved] {name} {n} bytes", flush=True)
        self.send_response(200)
        self.send_header("Content-Length", "2")
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *a):
        pass


socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", 8001), H) as srv:
    print("backup receiver on 0.0.0.0:8001", flush=True)
    srv.serve_forever()
