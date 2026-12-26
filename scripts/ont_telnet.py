#!/usr/bin/env python3
"""极简 telnet 客户端: 连接设备上自起的 busybox telnetd (2323 端口直连 shell, 无需登录)。"""
import socket, time

IAC, DONT, DO, WONT, WILL, SB, SE = 255, 254, 253, 252, 251, 250, 240


class Telnet:
    def __init__(self, host="192.168.1.1", port=2323, timeout=6):
        self.s = socket.create_connection((host, port), timeout=timeout)
        self.s.settimeout(timeout)
        self.buf = b""

    def _negotiate(self, data):
        out, i = bytearray(), 0
        while i < len(data):
            b = data[i]
            if b != IAC:
                out.append(b); i += 1; continue
            if i + 1 >= len(data):
                break
            cmd = data[i + 1]
            if cmd in (DO, DONT, WILL, WONT):
                opt = data[i + 2] if i + 2 < len(data) else 0
                if cmd == DO:
                    out += bytes([IAC, WONT, opt])
                elif cmd == WILL:
                    out += bytes([IAC, DONT, opt])
                i += 3
            elif cmd == SB:
                j = data.find(bytes([IAC, SE]), i)
                i = (j + 2) if j >= 0 else len(data)
            elif cmd == IAC:
                out.append(IAC); i += 2
            else:
                i += 2
        return bytes(out)

    def read_until(self, marker=b"# ", timeout=6):
        end = time.time() + timeout
        while time.time() < end:
            self.buf += self._negotiate(self._recv())
            idx = self.buf.find(marker)
            if idx >= 0:
                out, self.buf = self.buf[:idx + len(marker)], self.buf[idx + len(marker):]
                return out
        out, self.buf = self.buf, b""
        return out

    def _recv(self):
        try:
            return self.s.recv(65535)
        except socket.timeout:
            return b""

    def send(self, data):
        self.s.sendall(data.encode())

    def cmd(self, c, timeout=6, marker=b"# "):
        self.send(c + "\n")
        time.sleep(0.4)
        return self.read_until(marker, timeout).decode("utf-8", "replace")

    def close(self):
        try: self.s.close()
        except: pass
