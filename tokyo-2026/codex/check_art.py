#!/usr/bin/env python3
"""check_art.py: ตรวจภาพการ์ตูนชุด 02 (โปรแกรมทริป A4) ก่อนส่งให้ Claude

Usage: python3 tokyo-2026/codex/check_art.py [art_dir]
ผ่านเมื่อ: ไฟล์ครบ 31 ภาพ ขนาดถูก ไม่ใช่ภาพเปล่า มีจุดสีชาด
และภาพสถานที่ (spots) มุมทั้ง 4 เป็นสีพื้น #FBF6EC (นอกวงกลม)
"""
import colorsys
import os
import sys

try:
    from PIL import Image, ImageStat
except ImportError:
    print("ต้องติดตั้ง Pillow ก่อน: pip install pillow")
    sys.exit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "program"))
from spots import SPOTS  # noqa: E402

BG = (0xFB, 0xF6, 0xEC)
TOL = 16          # ต่างจากสีพื้นได้ไม่เกินเท่านี้ต่อช่องสี
ACCENT_MIN = 0.002


def accent_share(img):
    small = img.convert("RGB").resize((160, 160 * img.height // img.width))
    raw = small.tobytes()
    n = hit = 0
    for i in range(0, len(raw), 3):
        h, s, v = colorsys.rgb_to_hsv(raw[i] / 255, raw[i + 1] / 255, raw[i + 2] / 255)
        deg = h * 360
        n += 1
        if v > 0.40 and s > 0.50 and (deg <= 25 or deg >= 345):
            hit += 1
    return hit / n


def corners_ok(img):
    rgb = img.convert("RGB")
    w, h = rgb.size
    s = 36
    for x, y in ((6, 6), (w - s - 6, 6), (6, h - s - 6), (w - s - 6, h - s - 6)):
        mean = ImageStat.Stat(rgb.crop((x, y, x + s, y + s))).mean
        if any(abs(m - b) > TOL for m, b in zip(mean, BG)):
            return False
    return True


def main():
    art = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "art")
    items = [("family", (1536, 1024), False), ("cover", (1536, 1024), False)]
    items += [(os.path.join("spots", slug), (1024, 1024), True) for slug, _, _ in SPOTS.values()]
    fails = 0
    for name, size, is_spot in items:
        path = os.path.join(art, name + ".png")
        if not os.path.isfile(path):
            print(f"FAIL  {name}.png  ไม่มีไฟล์")
            fails += 1
            continue
        img = Image.open(path)
        problems = []
        if img.size != size:
            problems.append(f"ขนาด {img.size[0]}x{img.size[1]} ต้องเป็น {size[0]}x{size[1]}")
        if ImageStat.Stat(img.convert("L")).stddev[0] < 18:
            problems.append("ภาพเรียบเกินไป เหมือนภาพเปล่า")
        acc = accent_share(img)
        if acc < ACCENT_MIN:
            problems.append("ไม่มีจุดสีชาด")
        if is_spot and not corners_ok(img):
            problems.append("มุมภาพไม่ใช่สีพื้น #FBF6EC (ภาพต้องอยู่ในวงกลม นอกวงกลมเป็นสีพื้น)")
        fails += bool(problems)
        print(f"{'PASS' if not problems else 'FAIL'}  {name}.png  ชาด {acc:.1%}")
        for p in problems:
            print("      - " + p)
    print("RESULT ALL PASS" if fails == 0 else f"RESULT FAIL ({fails} ภาพ)")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
