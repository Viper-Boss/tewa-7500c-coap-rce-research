#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TEWA-7500C (SCTY/天邑, HGS 平台) Web 登录协议复现。

协议流程:
  1. GET /getChallengeStr -> 返回 49+ 字节: [32B key][16B iv][AES-256-CTR 密文]
     其中 challenge = 32 字节十六进制字符串 (即 AES key)
  2. response = md5(challenge + ":" + password)
  3. 明文 append = "UTestMisc=<user>&responseChallenge=<response>"
  4. 密文 body = AES-256-CTR(append, key=challenge, iv=challenge[:16])
  5. POST /lgDevice (application/octet-stream)

特殊分支 (与前端 JS 一致): 密码含 "+"、长度 32、或用户名含 "daemon" 时
额外追加 "&data=<password>" 明文字段。

仅用于自有设备授权安全测试。
"""
import sys, json, hashlib, urllib.request, urllib.parse

from Crypto.Cipher import AES

BASE = "http://192.168.1.1"


def aes_ctr(data: bytes, key: bytes, iv: bytes) -> bytes:
    ctr = AES.new(key, AES.MODE_CTR, nonce=b"", initial_value=iv)
    return ctr.encrypt(data) if len(data) else ctr.decrypt(data)


def decrypt_resp(buf: bytes) -> dict:
    if len(buf) >= 49:
        key, iv, ct = buf[:32], buf[32:48], buf[48:]
        return json.loads(aes_ctr(ct, key, iv).decode("utf-8", "replace"))
    return json.loads(buf.decode("utf-8", "replace"))


def get_challenge():
    r = urllib.request.urlopen(BASE + "/getChallengeStr", timeout=10)
    data = decrypt_resp(r.read())
    return data


def login(user: str, pwd: str):
    ch = get_challenge()
    challenge = ch["challenge"]
    rc = hashlib.md5((challenge + ":" + pwd).encode()).hexdigest()
    append = "UTestMisc=" + urllib.parse.quote(user) + "&responseChallenge=" + rc
    if "+" in pwd or len(pwd) == 32 or "daemon" in user:
        append += "&data=" + urllib.parse.quote(pwd)
    key = challenge.encode()
    iv = challenge[:16].encode()
    body = aes_ctr(append.encode(), key, iv)
    req = urllib.request.Request(
        BASE + "/lgDevice", data=body,
        headers={"Content-Type": "application/octet-stream",
                 "Accept": "application/json",
                 "Referer": BASE + "/login.html"})
    resp = urllib.request.urlopen(req, timeout=10)
    return resp.status, resp.read(), resp.getheader("Set-Cookie")


if __name__ == "__main__":
    user, pwd = sys.argv[1], sys.argv[2]
    status, body, cookie = login(user, pwd)
    print("[HTTP]", status)
    print("[resp]", body[:300])
    print("[cookie]", cookie)
