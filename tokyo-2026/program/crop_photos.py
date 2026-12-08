#!/usr/bin/env python3
"""crop_photos.py: ตัดภาพจาก Codex (1536x1024) เป็นสัดส่วนทอง 1080x667 สำหรับหัวรูปโปรแกรม

Usage: python3 crop_photos.py   (อ่าน ../photos/*.png เขียน photos/*.jpg)
ตัดบนและล่างออกเท่ากัน แล้วย่อเป็น 1080x667 (1080/667 = 1.619)
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "photos")
DST = os.path.join(HERE, "photos")
W, H = 1080, 667
os.makedirs(DST, exist_ok=True)
for f in sorted(os.listdir(SRC)):
    if not f.endswith(".png"):
        continue
    im = Image.open(os.path.join(SRC, f)).convert("RGB")
    ch = round(im.width * H / W)
    top = (im.height - ch) // 2
    im = im.crop((0, top, im.width, top + ch)).resize((W, H), Image.LANCZOS)
    out = os.path.join(DST, f[:-4] + ".jpg")
    im.save(out, quality=86, optimize=True, progressive=True)
    print(f, "->", os.path.relpath(out, HERE))
