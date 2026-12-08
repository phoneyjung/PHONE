#!/usr/bin/env python3
"""check_photos.py: ตรวจภาพชุด 01 ของทริปโตเกียวก่อนส่งให้ Claude

Usage: python3 tokyo-2026/codex/check_photos.py [photos_dir]
ผ่านเมื่อ: ไฟล์ครบ 12 ภาพ ขนาด 1536x1024 ไม่ใช่ภาพเปล่า และมีสีชาด (จุดเน้น 10%) ไม่น้อยและไม่มากเกิน
สัดส่วนสีครีม/กรมท่าแสดงเป็นข้อมูลประกอบ ไม่ทำให้ไม่ผ่าน เพราะภาพกลางคืนจะมืดกว่าปกติ
"""
import colorsys
import os
import sys

try:
    from PIL import Image, ImageStat
except ImportError:
    print("ต้องติดตั้ง Pillow ก่อน: pip install pillow")
    sys.exit(2)

NAMES = ["00-overview", "01-13dec", "02-14dec", "03-15dec", "04-16dec", "05-17dec",
         "06-18dec", "07-19dec", "08-20dec", "09-21dec", "10-22dec", "11-23dec"]
SIZE = (1536, 1024)
ACCENT_MIN, ACCENT_MAX = 0.003, 0.25   # สีชาดต้องมี แต่ไม่เกิน 1 ใน 4 ของภาพ


def shares(img):
    small = img.convert("RGB").resize((192, 128))
    light = navy = accent = 0
    raw = small.tobytes()
    px = [tuple(raw[i:i + 3]) for i in range(0, len(raw), 3)]
    for r, g, b in px:
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        deg = h * 360
        if v > 0.40 and s > 0.50 and (deg <= 25 or deg >= 345):
            accent += 1
        elif v > 0.72 and s < 0.35:
            light += 1
        elif v < 0.50 and (190 <= deg <= 245 or v < 0.22):
            navy += 1
    n = len(px)
    return light / n, navy / n, accent / n


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "photos")
    fails = 0
    print("ภาพ               ขนาด        ครีม   กรมท่า  ชาด    ผล")
    for name in NAMES:
        path = os.path.join(folder, name + ".png")
        if not os.path.isfile(path):
            print(f"{name:<17} ไม่มีไฟล์ {name}.png                         FAIL")
            fails += 1
            continue
        img = Image.open(path)
        problems = []
        if img.size != SIZE:
            problems.append(f"ขนาด {img.size[0]}x{img.size[1]} ต้องเป็น 1536x1024")
        if ImageStat.Stat(img.convert("L")).stddev[0] < 18:
            problems.append("ภาพเรียบเกินไป เหมือนภาพเปล่า")
        light, navy, accent = shares(img)
        if accent < ACCENT_MIN:
            problems.append("ไม่มีจุดเน้นสีชาด")
        elif accent > ACCENT_MAX:
            problems.append("สีชาดมากเกิน 25%")
        ok = "PASS" if not problems else "FAIL"
        fails += bool(problems)
        print(f"{name:<17} {img.size[0]}x{img.size[1]}   {light:5.0%}  {navy:5.0%}  {accent:5.1%}  {ok}")
        for p in problems:
            print("    - " + p)
    print("RESULT ALL PASS" if fails == 0 else f"RESULT FAIL ({fails} ภาพ)")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
