#!/usr/bin/env python3
"""Show images on the Cooler Master MasterLiquid Core LCD 6" (2516:023a) from Linux.

The USB protocol is described in docs/PROTOCOL.md.
"""
import glob, io, json, os, random, select, sys, time
from PIL import Image

REPORT_LEN = 1024


def frame(payload):
    """5A len16 payload sum8 5A, escaping 5A as 5B01 and 5B as 5B02 between both 5A."""
    n = len(payload) + 5
    body = bytes([n >> 8, n & 0xFF]) + payload
    body += bytes([sum(body) & 0xFF])
    body = body.replace(b"\x5b", b"\x5b\x02").replace(b"\x5a", b"\x5b\x01")
    return b"\x5a" + body + b"\x5a"


def unframe(resp):
    data = resp[1:] if resp[0] == 0x20 else resp
    if data[:1] != b"\x5a":
        return data.rstrip(b"\0")
    end = data.find(b"\x5a", 1)
    body = data[1:end].replace(b"\x5b\x01", b"\x5a").replace(b"\x5b\x02", b"\x5b")
    return body[2:-1].decode(errors="replace")


def find_hidraw():
    for d in glob.glob("/sys/class/hidraw/hidraw*"):
        uevent = open(f"{d}/device/uevent").read()
        if "2516" in uevent.upper() and "023A" in uevent.upper():
            return "/dev/" + os.path.basename(d)
    sys.exit("Core LCD (2516:023a) not found")


class CoreLCD:
    def __init__(self, path=None):
        self.fd = os.open(path or find_hidraw(), os.O_RDWR)
        self.seq = 1

    def _write(self, buf):
        os.write(self.fd, bytes(buf).ljust(REPORT_LEN, b"\0"))

    def _read(self, timeout=1.0):
        r, _, _ = select.select([self.fd], [], [], timeout)
        return os.read(self.fd, REPORT_LEN) if r else None

    def post(self, cmd, payload):
        body = json.dumps(payload, separators=(",", ":"))
        text = (f"POST {cmd} 1\r\nSeqNumber={self.seq}\r\nDate={int(time.time())}\r\n"
                f"ContentType=json\r\nContentLength={len(body)}\r\n\r\n{body}")
        self.seq += 1
        self._write(b"\x1e" + frame(text.encode()))
        resp = self._read()
        return unframe(resp) if resp else None

    def send_jpeg(self, data):
        frame_id = random.randint(0, 59)
        total = (len(data) + 999) // 1000
        for i in range(total):
            chunk = data[i * 1000:(i + 1) * 1000]
            n = len(chunk) + 0x14
            hdr = bytes([0x1F, 0x5C, n >> 8, n & 0xFF, frame_id,
                         total >> 8, total & 0xFF, i >> 8, i & 0xFF, 1]).ljust(24, b"\0")
            self._write(hdr + chunk)


def to_jpeg(img, size):
    img = img.convert("RGB").resize(size)
    q = 85
    while True:
        b = io.BytesIO(); img.save(b, "JPEG", quality=q)
        if b.tell() <= 0x28000 or q <= 10:
            return b.getvalue()
        q -= 10


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: corelcd.py <image> [width height]")
    size = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (960, 480)
    lcd = CoreLCD()
    print("realtimeDisplay ->", lcd.post("realtimeDisplay", {"enable": True}))
    time.sleep(0.2)
    lcd.send_jpeg(to_jpeg(Image.open(sys.argv[1]), size))
    print("image sent; reply:", lcd._read(0.5))
