#!/usr/bin/env python3
"""crop_photos.py: ตัดภาพจาก Codex (1536x1024) เป็นสัดส่วนทอง 1080x667 สำหรับหัวรูปโปรแกรม

Usage: python3 crop_photos.py [โฟลเดอร์ภาพต้นฉบับ]   (ค่าเริ่มต้น ../photos/*.png เขียน photos/*.jpg)
ตัดบนและล่างออก แล้วย่อเป็น 1080x667 (1080/667 = 1.619)
ปกติตัดบนล่างเท่ากัน ภาพที่เส้นขอบฟ้าอยู่กลางเกินไปกำหนดใน ANCHOR (0 = ตัดล่างหมด, 1 = ตัดบนหมด)
"""
import os
import sys
from PIL import Image

# 05: ขอบน้ำอยู่ราว 47% ของความสูง ตัดด้านบนทั้งหมดให้ขยับขึ้นไปใกล้เส้น 38% มากขึ้น
ANCHOR = {"05-17dec": 1.0}

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "photos")
DST = os.path.join(HERE, "photos")
W, H = 1080, 667
os.makedirs(DST, exist_ok=True)
for f in sorted(os.listdir(SRC)):
    if not f.endswith(".png"):
        continue
    im = Image.open(os.path.join(SRC, f)).convert("RGB")
    ch = round(im.width * H / W)
    top = round((im.height - ch) * ANCHOR.get(f[:-4], 0.5))
    im = im.crop((0, top, im.width, top + ch)).resize((W, H), Image.LANCZOS)
    out = os.path.join(DST, f[:-4] + ".jpg")
    im.save(out, quality=86, optimize=True, progressive=True)
    print(f, "->", os.path.relpath(out, HERE))
