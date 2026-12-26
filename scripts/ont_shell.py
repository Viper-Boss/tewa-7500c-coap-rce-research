#!/usr/bin/env python3
"""命令行辅助: python ont_shell.py '<远程命令>' [超时秒] —— 通过 2323 telnet 执行。"""
import sys
from ont_telnet import Telnet


def main():
    cmd = sys.argv[1]
    timeout = float(sys.argv[2]) if len(sys.argv) > 2 else 8
    t = Telnet(timeout=6)
    t.read_until(timeout=8)
    out = t.cmd(cmd, marker=b"$ ", timeout=timeout)
    t.close()
    print("\n".join(out.split("\n")[1:]).replace("\r", ""))


if __name__ == "__main__":
    main()
