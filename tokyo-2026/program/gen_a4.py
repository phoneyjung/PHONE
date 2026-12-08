"""gen_a4.py: โปรแกรมทริปแบบ A4 น่ารัก 12 หน้า (ปก + 11 วัน) เขียนเป็น html/book.html

ภาพการ์ตูนจาก Codex อยู่ที่ ../art/ (cover.png, spots/pXX-*.png) ยังไม่มีภาพไหนจะใช้ช่องสำรองแทน
สี 60-30-10: ครีม #FBF6EC · กรมท่า #1B3A5C · ชาด #C8401A
"""
import html
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data import DAYS, HOTELS, OVERVIEW  # noqa: E402
from spots import COVER_SPOT, DAY_SPOTS, SPOTS  # noqa: E402

ART = os.path.join(HERE, "..", "art")
SMALL = os.path.join(HERE, "art_small")
OUT = os.path.join(HERE, "html")
NM = os.path.join(HERE, "node_modules", "@fontsource")
os.makedirs(OUT, exist_ok=True)
os.makedirs(SMALL, exist_ok=True)
e = html.escape
TOTAL = 1 + len(DAYS)


def font_faces():
    css = ""
    for fam, pkg, weights in (("Mali", "mali", (400, 500, 600, 700)),
                              ("Looped", "ibm-plex-sans-thai-looped", (400, 500, 600, 700))):
        for w in weights:
            for sub in ("thai", "latin"):
                f = os.path.join(NM, pkg, "files", f"{pkg}-{sub}-{w}-normal.woff2")
                if os.path.isfile(f):
                    css += (f"@font-face{{font-family:'{fam}';font-weight:{w};"
                            f"src:url('file://{f}') format('woff2')}}\n")
    return css


def small(src, name, width):
    """ย่อภาพเป็น JPG เก็บใน art_small/ เพื่อให้ PDF ไม่ใหญ่เกิน"""
    if not os.path.isfile(src):
        return None
    out = os.path.join(SMALL, f"{name}-{width}.jpg")
    if not os.path.isfile(out) or os.path.getmtime(out) < os.path.getmtime(src):
        from PIL import Image
        im = Image.open(src).convert("RGB")
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        im.save(out, quality=88, optimize=True)
    return "file://" + out


def spot_img(sid, width=360):
    slug, name, _ = SPOTS[sid]
    src = small(os.path.join(ART, "spots", slug + ".png"), slug, width)
    if src:
        return f"<img src='{src}' alt=''>"
    return f"<div class='ph'><span>{e(name)}</span></div>"


ICON = {
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 17h14M3 17v-4l2-5h14l2 5v4"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/></svg>',
    "walk": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="13" cy="4" r="2"/><path d="M10 21l2-6 3 3v3M8 12l3-4 3 3 3 1M11 8l-1 5"/></svg>',
    "plane": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.5 21l1.5-6-6-2v-2l7 1 3-7h2l-1 7 5 1v2l-5 1-1 5z"/></svg>',
    "bed": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18V7M3 13h18v5M21 13a3 3 0 0 0-3-3h-7v3"/><circle cx="7" cy="10.5" r="1.5"/></svg>',
    "train": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 21l1.5-4M15 21l-1.5-4"/></svg>',
}
BADGE = {"ใช้รถ": ("car", "car"), "ไม่ใช้รถ": ("walk", ""), "รถไฟ": ("train", ""), "บิน": ("plane", "")}
MODE = {"ใช้รถ": "ขับรถเอง", "ไม่ใช้รถ": "เดิน + รถไฟ Disney", "รถไฟ": "นั่งรถไฟ", "บิน": "บิน"}

CSS = font_faces() + """
:root{--cream:#FBF6EC;--sand:#F3EADA;--line:#E7DDCC;--navy:#1B3A5C;--navy2:#24496F;--ink:#172B3F;
--muted:#5D6C7B;--red:#C8401A;--redsoft:#F8E4DC;--peach:#F2B49F}
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#DDD5C6}
body{font-family:'Looped',sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.page{width:794px;height:1123px;margin:0 auto;position:relative;overflow:hidden;background:var(--cream);
  break-after:page;page-break-after:always}
.page:last-child{break-after:auto;page-break-after:auto}
.mali{font-family:'Mali',sans-serif}
img{display:block;width:100%;height:100%;object-fit:cover}
.ph{width:100%;height:100%;display:grid;place-items:center;text-align:center;padding:10px;
  background:repeating-linear-gradient(45deg,#F3EADA 0 10px,#EFE4D1 10px 20px);color:var(--navy2);
  font:600 12px/1.3 'Mali',sans-serif}
.pf{position:absolute;left:36px;right:36px;bottom:16px;display:flex;justify-content:space-between;
  font-size:11px;color:var(--muted)}
.pf b{color:var(--navy);font-weight:600}
/* ---------- หัวหน้ารายวัน ---------- */
.dh{background:var(--navy);color:var(--cream);padding:24px 36px 22px;border-radius:0 0 30px 30px;
  display:grid;grid-template-columns:96px minmax(0,1fr);gap:22px;align-items:center;position:relative;overflow:hidden}
.dh:before{content:"";position:absolute;right:-70px;top:-90px;width:260px;height:260px;border-radius:50%;
  border:26px solid rgba(251,246,236,.06)}
.dh:after{content:"";position:absolute;right:120px;bottom:14px;width:10px;height:10px;border-radius:50%;
  background:var(--peach);box-shadow:26px -18px 0 -2px rgba(242,180,159,.6),54px 4px 0 -3px rgba(242,180,159,.45)}
.num{width:96px;height:96px;border-radius:50%;background:var(--red);color:#fff;display:flex;flex-direction:column;
  align-items:center;justify-content:center;box-shadow:0 0 0 6px rgba(251,246,236,.16);position:relative;z-index:1}
.num small{font:600 12px/1 'Mali';opacity:.9}
.num b{font:700 44px/1 'Mali';margin:2px 0}
.dh h1{font:700 30px/1.25 'Mali';margin:0;position:relative;z-index:1}
.dh .date{font-size:15px;font-weight:500;color:#DCE6F0;margin:3px 0 0}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:11px}
.chip{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;font-weight:500;padding:4px 12px;border-radius:999px;
  background:rgba(251,246,236,.12);border:1px solid rgba(251,246,236,.3)}
.chip svg{width:15px;height:15px}
.sec{font:700 16px/1 'Mali';color:var(--navy);margin:16px 36px 9px;display:flex;align-items:center;gap:8px}
.sec:before{content:"";width:10px;height:10px;border-radius:50%;background:var(--red)}
.sec i{font-style:normal;font:500 11.5px 'Looped';color:var(--muted);margin-left:auto}
/* ---------- การ์ดสถานที่ ---------- */
.spots{display:grid;gap:12px;margin:0 36px}
.spots.n2{grid-template-columns:repeat(2,minmax(0,1fr))}
.spots.n3{grid-template-columns:repeat(3,minmax(0,1fr))}
.spots.n4{grid-template-columns:repeat(4,minmax(0,1fr))}
.spot{background:#fff;border:1.5px dashed var(--line);border-radius:20px;padding:12px 8px 10px;text-align:center}
.spots.n2 .spot,.spots.n3 .spot{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:center;
  text-align:left;padding:10px 14px 10px 10px}
.ring{width:118px;height:118px;margin:0 auto;border-radius:50%;overflow:hidden;
  box-shadow:0 0 0 4px #fff,0 0 0 6px var(--line)}
.spots.n3 .ring{width:96px;height:96px}
.spot b{display:block;font:700 14px/1.25 'Mali';color:var(--navy);margin-top:9px}
.spots.n2 .spot b,.spots.n3 .spot b{margin-top:0;font-size:15px}
.spot span{display:block;font-size:11.5px;line-height:1.35;color:var(--muted);margin-top:2px}
.spot em{display:inline-block;font-style:normal;font:700 11px 'Looped';color:var(--red);background:var(--redsoft);
  border-radius:999px;padding:1px 8px;margin-top:5px}
/* ---------- ตารางเวลา ---------- */
.tl{list-style:none;margin:0 36px;padding:4px 0;background:#fff;border:1.5px solid var(--line);border-radius:20px}
.tl li{display:grid;grid-template-columns:58px 16px minmax(0,1fr) 36px;align-items:center;column-gap:6px;
  padding:4px 14px 4px 14px;min-height:35px}
.tl li+li{border-top:1px dashed var(--line)}
.tl .t{font-weight:700;font-size:14px;color:var(--red);font-variant-numeric:tabular-nums}
.tl .dot{width:10px;height:10px;border-radius:50%;background:var(--line);justify-self:center}
.tl .c b{display:block;font-weight:600;font-size:14px;line-height:1.3;color:var(--navy)}
.tl .c span{display:block;font-size:11.5px;line-height:1.35;color:var(--muted)}
.tl .mini{width:32px;height:32px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px #fff,0 0 0 3.5px var(--line)}
.tl .mini .ph{font-size:0;padding:0}
.tl li.hl{background:linear-gradient(90deg,var(--redsoft),rgba(248,228,220,0) 80%)}
.tl li.hl .dot{background:var(--red);box-shadow:0 0 0 4px rgba(200,64,26,.15)}
.tl li.sep{display:block;min-height:0;padding:6px 16px;font:700 12.5px 'Mali';color:var(--navy2);background:var(--sand)}
.tl li.sep:first-child{border-radius:18px 18px 0 0;margin-top:-4px}
.tl li.sep+li{border-top:0}
/* ---------- กล่องท้าย ---------- */
.boxes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 36px 0}
.boxes.one{grid-template-columns:1fr}
.box{border-radius:18px;padding:12px 16px 12px}
.box h3{font:700 14px/1.2 'Mali';margin:0 0 6px}
.box ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:4px}
.box li{font-size:12px;line-height:1.4;padding-left:16px;position:relative}
.box li:before{content:"";position:absolute;left:2px;top:6px;width:7px;height:7px;border-radius:50%}
.note{background:#fff;border:1.5px solid var(--line)}
.note h3{color:var(--red)}
.note li:before{background:var(--red)}
.alt{background:var(--navy);color:var(--cream)}
.alt h3{color:var(--peach)}
.alt li:before{background:var(--peach)}
/* ---------- ปก ---------- */
.cv-img{height:436px;position:relative;overflow:hidden;border-radius:0 0 34px 34px;background:var(--navy)}
.cv-img .ph{font-size:16px}
.cv-title{position:absolute;left:20px;bottom:20px;background:rgba(251,246,236,.95);border-radius:24px;
  padding:12px 20px 11px;box-shadow:0 6px 18px rgba(27,58,92,.18)}
.cv-title small{display:block;font:700 12px 'Looped';letter-spacing:.08em;color:var(--red)}
.cv-title h1{font:700 42px/1.1 'Mali';color:var(--navy);margin:2px 0 0}
.cv-title p{margin:4px 0 0;font-size:14px;font-weight:500;color:var(--navy2)}
.hotels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:18px 36px 0}
.hotel{background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:9px 12px;border-top:6px solid var(--navy)}
.hotel.h1{border-top-color:var(--red)}
.hotel.h2{border-top-color:#7C93AD}
.hotel small{display:block;font-size:11px;font-weight:600;color:var(--muted)}
.hotel b{display:block;font:700 13px/1.3 'Mali';color:var(--navy);margin-top:2px}
.days{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 12px;margin:0 36px}
.dayc{display:grid;grid-template-columns:48px 40px minmax(0,1fr) auto;gap:8px;align-items:center;background:#fff;
  border:1.5px solid var(--line);border-radius:16px;padding:6px 10px 6px 6px;border-left:6px solid var(--line)}
.dayc.g0{border-left-color:var(--navy)}
.dayc.g1{border-left-color:var(--red)}
.dayc.g2{border-left-color:#7C93AD}
.dayc .mini{width:48px;height:48px;border-radius:50%;overflow:hidden}
.dayc .mini .ph{font-size:0;padding:0}
.dayc .d{text-align:center;line-height:1}
.dayc .d b{display:block;font:700 22px 'Mali';color:var(--navy)}
.dayc .d span{font-size:10.5px;font-weight:600;color:var(--muted)}
.dayc .m b{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;font:700 13px/1.25 'Mali';color:var(--ink)}
.dayc .m span{display:block;font-size:10.5px;line-height:1.3;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.badge{display:inline-flex;align-items:center;gap:4px;font-size:10.5px;font-weight:600;border-radius:999px;padding:3px 8px;
  background:var(--sand);color:var(--navy);white-space:nowrap}
.badge svg{width:13px;height:13px}
.badge.car{background:var(--navy);color:var(--cream)}
.flight{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:14px 36px 0}
.flight div{background:var(--navy);color:var(--cream);border-radius:16px;padding:10px 16px}
.flight small{display:block;font:700 11px 'Mali';color:var(--peach)}
.flight b{display:block;font-size:13.5px;line-height:1.4;font-weight:600}
"""


def footer(n):
    return (f"<div class='pf'><span>ทริปโตเกียว <b>12–23 ธ.ค. 2026</b> · ผู้ใหญ่ 3 เด็ก 1</span>"
            f"<span>หน้า {n} / {TOTAL}</span></div>")


def cover():
    src = small(os.path.join(ART, "cover.png"), "cover", 1588)
    img = f"<img src='{src}' alt=''>" if src else "<div class='ph'><span>ภาพการ์ตูนหน้าปกจาก Codex<br>ครอบครัว 4 คน · ฟูจิ · โตเกียว</span></div>"
    hotels = "".join(f"<div class='hotel h{i}'><small>{e(d)} · {e(n)}</small><b>{e(name)}</b></div>"
                     for i, (name, d, n) in enumerate(HOTELS))
    cards = ""
    for d, dow, t, sub, badge, g in OVERVIEW:
        ic, bc = BADGE[badge]
        gcls = f"g{g}" if g is not None else ""
        cards += (f"<div class='dayc {gcls}'><div class='mini'>{spot_img(COVER_SPOT[d], 160)}</div>"
                  f"<div class='d'><b>{d}</b><span>{e(dow)}</span></div>"
                  f"<div class='m'><b>{e(t)}</b><span>{e(sub)}</span></div>"
                  f"<span class='badge {bc}'>{ICON[ic]}{e(badge)}</span></div>")
    return f"""<section class='page cover'>
<div class='cv-img'>{img}<div class='cv-title'><small>FAMILY TRIP · TOKYO · FUJI</small>
<h1>ทริปโตเกียว</h1><p>12–23 ธันวาคม 2026<br>ผู้ใหญ่ 3 เด็ก 1 · 10 คืน</p></div></div>
<div class='hotels'>{hotels}</div>
<h2 class='sec'>12 วันของเรา<i>สีขอบซ้าย = ที่พักคืนนั้น</i></h2>
<div class='days'>{cards}</div>
<div class='flight'><div><small>ขาไป</small><b>ออกสุวรรณภูมิ 12 ธ.ค. 23:45<br>ถึงนาริตะ 13 ธ.ค. 07:30</b></div>
<div><small>ขากลับ</small><b>ออกนาริตะ 23 ธ.ค. 17:00<br>ถึงสุวรรณภูมิ 22:15</b></div></div>
{footer(1)}</section>"""


def day(dd):
    n = dd["n"]
    ic, _ = BADGE[dd["badge"]]
    sp = DAY_SPOTS.get(n, [])
    at = {}
    for sid, tm in sp:
        at.setdefault(tm, sid)
    cards = ""
    for sid, tm in sp:
        _, name, cap = SPOTS[sid]
        cards += (f"<div class='spot'><div class='ring'>{spot_img(sid)}</div><div><b>{e(name)}</b>"
                  f"<span>{e(cap)}</span><em>{e(tm)}</em></div></div>")
    rows = ""
    for r in dd["rows"]:
        if r[0] == "sep":
            rows += f"<li class='sep'>{e(r[1])}</li>"
            continue
        t, ti, de, hl = r
        mini = f"<div class='mini'>{spot_img(at[t], 160)}</div>" if t in at else "<span></span>"
        span = f"<span>{e(de)}</span>" if de else ""
        rows += (f"<li class='{'hl' if hl else ''}'><span class='t'>{e(t)}</span><span class='dot'></span>"
                 f"<div class='c'><b>{e(ti)}</b>{span}</div>{mini}</li>")
    boxes = []
    if dd.get("notes"):
        boxes.append("<div class='box note'><h3>ข้อควรจำ</h3><ul>"
                     + "".join(f"<li>{e(x)}</li>" for x in dd["notes"]) + "</ul></div>")
    if dd.get("alt"):
        h, items = dd["alt"]
        boxes.append(f"<div class='box alt'><h3>{e(h)}</h3><ul>"
                     + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul></div>")
    bx = f"<div class='boxes {'one' if len(boxes) == 1 else ''}'>{''.join(boxes)}</div>" if boxes else ""
    return f"""<section class='page day' id='d{n}'>
<header class='dh'><div class='num'><small>วันที่</small><b>{n}</b><small>จาก {len(DAYS)}</small></div>
<div><h1>{e(dd['title'])}</h1><p class='date'>{e(dd['date'])} 2026</p>
<div class='chips'><span class='chip'>{ICON['bed']}{e(dd['hotel'])}</span><span class='chip'>{ICON[ic]}{e(MODE[dd['badge']])}</span></div></div></header>
<h2 class='sec'>ที่เที่ยววันนี้</h2>
<div class='spots n{len(sp)}'>{cards}</div>
<h2 class='sec'>ตารางเวลา</h2>
<ol class='tl'>{rows}</ol>
{bx}
{footer(n + 1)}</section>"""


def main():
    body = cover() + "".join(day(d) for d in DAYS)
    doc = (f"<!doctype html><html lang='th'><head><meta charset='utf-8'><title>ทริปโตเกียว A4</title>"
           f"<style>{CSS}</style></head><body>{body}</body></html>")
    path = os.path.join(OUT, "book.html")
    open(path, "w", encoding="utf-8").write(doc)
    print("wrote", os.path.relpath(path, HERE), TOTAL, "pages")


if __name__ == "__main__":
    main()
