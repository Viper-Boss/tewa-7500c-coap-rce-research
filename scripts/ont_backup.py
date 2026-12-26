#!/usr/bin/env python3
"""全量备份编排: 设备端导出全部 MTD 分区 + UBI 卷 + 配置/应用目录 -> 推送到 PC。

用法:
  1) PC:  python backup_receiver.py            (监听 0.0.0.0:8001, 存入 ./backup/)
  2) PC:  放行防火墙入站 8001 (Windows: netsh advfirewall firewall add rule ...)
  3) PC:  python ont_backup.py --pc-ip 192.168.1.<你的IP>
仅用于自有设备授权备份。
"""
import sys, time
from ont_coap import rce
from ont_telnet import Telnet

HOST = "192.168.1.1"
# 与设备 /proc/mtd 对应的分区大小 (字节), 用于完整性核对
MTD_EXPECT = {
    0: 0x80000, 1: 0x100000, 2: 0x100000, 3: 0x80000, 4: 0x80000,
    5: 0xA00000, 6: 0xA00000, 7: 0x4600000, 8: 0x4600000, 9: 0x80000,
}


def main():
    pc_ip = "192.168.1.77"
    args = sys.argv[1:]
    for i, a in enumerate(args):
        if a == "--pc-ip":
            pc_ip = args[i + 1]

    print("[1] 部署设备端导出脚本 ...")
    script = f'''cat > /tmp/dumpall.sh << "EOF"
#!/bin/sh
cd /tmp
for i in 0 1 2 3 4 5 6 7 8 9; do
  /bin/curl -s -m 600 -X POST --data-binary @/dev/mtdblock$i "http://{pc_ip}:8001/mtd$i.bin" && echo "mtd$i sent" >> /tmp/bk.log
done
/bin/busybox dd if=/dev/ubiblock0_0 of=/tmp/rfs0.bin bs=1M
/bin/curl -s -m 600 -X POST --data-binary @/tmp/rfs0.bin "http://{pc_ip}:8001/ubiblock0_0.rootfs.bin" && echo rootfs sent >> /tmp/bk.log
/bin/busybox rm -f /tmp/rfs0.bin
/bin/busybox dd if=/dev/ubiblock0_1 of=/tmp/rfs1.bin bs=1M
/bin/curl -s -m 600 -X POST --data-binary @/tmp/rfs1.bin "http://{pc_ip}:8001/ubiblock0_1.overlay.bin" && echo overlay sent >> /tmp/bk.log
/bin/busybox rm -f /tmp/rfs1.bin
/bin/busybox tar -cf /tmp/cfgwork.tar /config/work 2>/dev/null
/bin/curl -s -m 300 -X POST --data-binary @/tmp/cfgwork.tar "http://{pc_ip}:8001/cfgwork.tar" && echo cfg sent >> /tmp/bk.log
/bin/busybox tar -cf /tmp/app.tar /usr/cmcc_app 2>/dev/null
/bin/curl -s -m 600 -X POST --data-binary @/tmp/app.tar "http://{pc_ip}:8001/cmcc_app.tar" && echo app sent >> /tmp/bk.log
echo ALLDONE > /tmp/backup_done
EOF
chmod +x /tmp/dumpall.sh
/bin/busybox setsid /bin/sh /tmp/dumpall.sh > /tmp/dump.log 2>&1 &
echo LAUNCHED'''
    r = rce(script, timeout=8)
    if r is None:
        raise SystemExit("[!] CoAP 无响应")
    print("    设备端已在后台推送 (每分区几十秒~几分钟, mtd10 布局区不可裸读已跳过)")

    print("[2] 进度查询: 设备上 cat /tmp/bk.log; 出现 ALLDONE 即完成")
    print("[3] PC 端 backup/ 目录核对文件大小 (与 /proc/mtd 对照)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
