import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from data import HOTELS, OVERVIEW, DAYS

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "node_modules/@fontsource/ibm-plex-sans-thai/files")
OUT = os.path.join(HERE, "html")
os.makedirs(OUT, exist_ok=True)
e = html.escape
PHOTOS = os.path.join(HERE, "photos")
PHOTO_NAMES = ["00-overview", "01-13dec", "02-14dec", "03-15dec", "04-16dec", "05-17dec",
               "06-18dec", "07-19dec", "08-20dec", "09-21dec", "10-22dec", "11-23dec"]
PHOTO_TOPIC = ["เจดีย์แดงกับฟูจิ", "รับรถเช่า", "ริมอ่าว ดูพลุ", "วันพักที่โรงแรม", "สวนสนุกช่วงคริสต์มาส",
               "ทะเลสาบคาวากุจิโกะ", "เล่นหิมะ วิวฟูจิ", "เมืองจำลองลองอาชีพ", "สกายทรีช่วงค่ำ",
               "สตูดิโอถ่ายหนัง", "เอาต์เล็ตริมอ่าว", "สนามบิน วันกลับ"]


def photo(i, cls, label=True):
    """<img> of photos/NN.jpg when Codex has delivered it, otherwise a palette placeholder."""
    for ext in (".jpg", ".png"):
        f = os.path.join(PHOTOS, PHOTO_NAMES[i] + ext)
        if os.path.isfile(f):
            return f"<div class='{cls}'><img src='file://{f}' alt=''></div>"
    lab = f"<span>รอภาพจาก Codex · {e(PHOTO_TOPIC[i])}</span>" if label else ""
    return f"<div class='{cls} ph'>{lab}</div>"

faces = ""
for w in (400, 500, 600, 700):
    for sub, rng in (("thai", "U+0E01-0E5B,U+200C-200D,U+25CC"), ("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2190-2199,U+2212,U+2215,U+FEFF,U+FFFD")):
        faces += f"@font-face{{font-family:'Plex';font-weight:{w};src:url('file://{FONT}/ibm-plex-sans-thai-{sub}-{w}-normal.woff2') format('woff2');unicode-range:{rng}}}\n"

# 60-30-10: cream base, navy structure, vermilion accent
CSS = faces + """
:root{--cream:#FBF6EC;--card:#FFFFFF;--navy:#1B3A5C;--navy2:#24496F;--ink:#172B3F;--muted:#5D6C7B;
--line:#E7DDCC;--red:#C8401A;--redsoft:#F8E4DC;--sand:#F3EADA}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;background:var(--cream);color:var(--ink);font-family:'Plex',sans-serif;-webkit-font-smoothing:antialiased}
.head{background:var(--navy);color:var(--cream);padding:64px 72px 52px;position:relative;overflow:hidden}
.head:after{content:"";position:absolute;right:-120px;top:-120px;width:412px;height:412px;border-radius:50%;border:40px solid rgba(251,246,236,.06)}
.eyebrow{font-size:26px;font-weight:600;letter-spacing:.06em;color:#F2B49F}
.daynum{display:inline-flex;align-items:center;gap:14px}
.daynum b{background:var(--red);color:#fff;border-radius:999px;padding:4px 20px;font-size:26px;letter-spacing:.04em}
h1{font-size:68px;line-height:1.18;font-weight:700;margin-top:14px;text-wrap:balance}
.date{font-size:34px;font-weight:500;margin-top:6px;color:#DCE6F0}
.chips{display:flex;flex-wrap:wrap;gap:14px;margin-top:30px}
.chip{display:inline-flex;align-items:center;gap:12px;background:rgba(251,246,236,.12);border:1.5px solid rgba(251,246,236,.28);border-radius:999px;padding:10px 24px;font-size:27px;font-weight:500}
.chip svg{width:30px;height:30px;flex:none}
.body{padding:40px 56px 26px}
.tl{list-style:none;background:var(--card);border:1.5px solid var(--line);border-radius:28px;padding:10px 0;position:relative}
.tl li{display:grid;grid-template-columns:150px 40px minmax(0,1fr);align-items:start;padding:16px 32px 16px 28px;position:relative}
.tl li+li{border-top:1.5px solid var(--sand)}
.tl .t{font-size:32px;font-weight:700;color:var(--red);font-variant-numeric:tabular-nums;letter-spacing:.01em;padding-top:2px}
.tl .dot{width:16px;height:16px;border-radius:50%;background:var(--line);margin-top:17px;justify-self:center}
.tl .c b{display:block;font-size:33px;font-weight:600;line-height:1.35;color:var(--navy)}
.tl .c span{display:block;font-size:26px;line-height:1.45;color:var(--muted);margin-top:2px}
.tl li.hl{background:linear-gradient(90deg,var(--redsoft),rgba(248,228,220,0) 85%)}
.tl li.hl .dot{background:var(--red);box-shadow:0 0 0 6px rgba(200,64,26,.15)}
.tl li.sep{display:block;padding:18px 28px 10px;font-size:26px;font-weight:700;color:var(--navy2);letter-spacing:.03em;background:var(--sand)}
.tl li.sep+li{border-top:0}
.box{margin-top:26px;border-radius:24px;padding:26px 32px}
.box h3{font-size:28px;font-weight:700;margin-bottom:10px}
.box ul{list-style:none;display:flex;flex-direction:column;gap:8px}
.box li{font-size:27px;line-height:1.45;padding-left:34px;position:relative}
.box li:before{content:"";position:absolute;left:4px;top:15px;width:12px;height:12px;border-radius:50%}
.alt{background:var(--navy);color:var(--cream)}
.alt h3{color:#F2B49F}
.alt li:before{background:#F2B49F}
.alt ol{list-style:none;display:flex;flex-direction:column;gap:10px;counter-reset:a}
.alt ol li{padding-left:56px}
.alt ol li:before{counter-increment:a;content:counter(a);width:38px;height:38px;top:2px;left:0;background:#F2B49F;color:var(--navy);font-weight:700;font-size:24px;display:grid;place-items:center}
.note{background:var(--card);border:1.5px solid var(--line)}
.note h3{color:var(--red)}
.note li:before{background:var(--red)}
.foot{display:flex;justify-content:space-between;align-items:center;padding:12px 64px 40px;font-size:23px;color:var(--muted)}
.foot b{color:var(--navy);font-weight:600}
/* photos: hero 1080x667 = golden ratio 1.618 */
.hero{width:1080px;height:667px;overflow:hidden;position:relative;background:var(--navy)}
.hero img,.thumb img{width:100%;height:100%;object-fit:cover;display:block}
.ph{background:linear-gradient(160deg,#1B3A5C 0%,#24496F 38%,#E9DCC6 82%,#FBF6EC 100%)}
.ph:after{content:"";position:absolute;left:61.8%;top:38.2%;width:86px;height:86px;margin:-43px 0 0 -43px;border-radius:50%;background:var(--red)}
.hero.ph span{position:absolute;left:40px;bottom:32px;font-size:26px;font-weight:600;color:var(--navy);background:rgba(251,246,236,.85);border-radius:999px;padding:8px 22px}
.hero + .head{padding-top:44px}
.thumb{width:150px;height:93px;border-radius:14px;overflow:hidden;position:relative;background:var(--sand)}
.thumb.ph{background:linear-gradient(160deg,#1B3A5C 0%,#24496F 38%,#E9DCC6 82%,#FBF6EC 100%)}
.thumb.ph:after{width:22px;height:22px;margin:-11px 0 0 -11px}
.thumb.none{display:grid;place-items:center;background:var(--sand);color:var(--navy)}
.thumb.none svg{width:40px;height:40px}
/* overview */
.ov .head{padding:72px 72px 56px}
.ov h1{font-size:104px;line-height:1.05;margin-top:10px}
.ov .date{font-size:36px}
.hotels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;padding:36px 56px 0}
.hotel{background:var(--card);border:1.5px solid var(--line);border-radius:22px;padding:20px 22px;border-top:8px solid var(--navy)}
.hotel.h1{border-top-color:var(--red)}
.hotel.h2{border-top-color:#7C93AD}
.hotel small{display:block;font-size:22px;font-weight:600;color:var(--muted)}
.hotel b{display:block;font-size:26px;line-height:1.3;font-weight:700;color:var(--navy);margin-top:4px;min-height:68px}
.hotel span{display:block;font-size:24px;font-weight:600;color:var(--red);margin-top:6px}
.days{list-style:none;margin:26px 56px 0;background:var(--card);border:1.5px solid var(--line);border-radius:28px;overflow:hidden}
.days li{display:grid;grid-template-columns:104px 150px minmax(0,1fr) auto;align-items:center;gap:20px;padding:14px 24px 14px 0;position:relative}
.days li+li{border-top:1.5px solid var(--sand)}
.days li:before{content:"";position:absolute;left:0;top:0;bottom:0;width:8px;background:var(--line)}
.days li.g0:before{background:var(--navy)}
.days li.g1:before{background:var(--red)}
.days li.g2:before{background:#7C93AD}
.days .d{text-align:center;padding-left:8px}
.days .d b{display:block;font-size:46px;line-height:1;font-weight:700;color:var(--navy);font-variant-numeric:tabular-nums}
.days .d span{display:block;font-size:22px;font-weight:600;color:var(--muted);margin-top:4px}
.days .m b{display:block;font-size:31px;line-height:1.3;font-weight:700;color:var(--ink)}
.days .m span{display:block;font-size:24px;line-height:1.35;color:var(--muted);margin-top:2px}
.badge{display:inline-flex;align-items:center;gap:8px;font-size:22px;font-weight:600;border-radius:999px;padding:6px 16px;background:var(--sand);color:var(--navy);white-space:nowrap}
.badge svg{width:24px;height:24px}
.badge.car{background:var(--navy);color:var(--cream)}
.badge.train{background:var(--redsoft);color:var(--red)}
.flight{margin:26px 56px 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.flight div{background:var(--navy);color:var(--cream);border-radius:22px;padding:20px 24px}
.flight small{display:block;font-size:22px;font-weight:600;color:#F2B49F}
.flight b{display:block;font-size:28px;line-height:1.35;font-weight:600;margin-top:4px}
.legend{display:flex;flex-wrap:wrap;gap:18px 28px;margin:22px 64px 0;font-size:22px;color:var(--muted)}
.legend i{display:inline-block;width:22px;height:22px;border-radius:6px;vertical-align:-4px;margin-right:8px}
"""

ICON = {
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 17h14M3 17v-4l2-5h14l2 5v4"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/></svg>',
    "train": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 21l1.5-4M15 21l-1.5-4"/><circle cx="9" cy="14" r=".6"/><circle cx="15" cy="14" r=".6"/></svg>',
    "walk": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="13" cy="4" r="2"/><path d="M10 21l2-6 3 3v3M8 12l3-4 3 3 3 1M11 8l-1 5"/></svg>',
    "plane": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.5 21l1.5-6-6-2v-2l7 1 3-7h2l-1 7 5 1v2l-5 1-1 5z"/></svg>',
    "bed": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18V7M3 13h18v5M21 13a3 3 0 0 0-3-3h-7v3"/><circle cx="7" cy="10.5" r="1.5"/></svg>',
}
BADGE = {"ใช้รถ": ("car", "car"), "ไม่ใช้รถ": ("walk", ""), "รถไฟ": ("train", "train"), "บิน": ("plane", "")}


def page(title, body, cls=""):
    return f"<!doctype html><html lang='th'><head><meta charset='utf-8'><title>{e(title)}</title><style>{CSS}</style></head><body class='{cls}'>{body}</body></html>"


def foot(left, right):
    return f"<div class='foot'><span>ทริปโตเกียว <b>12–23 ธ.ค. 2026</b> · ผู้ใหญ่ 3 เด็ก 1</span><span>{e(right)}</span></div>"


def overview():
    hotels = "".join(
        f"<div class='hotel h{i}'><small>{e(d)} · {e(n)}</small><b>{e(name)}</b></div>"
        for i, (name, d, n) in enumerate(HOTELS))
    rows = ""
    for d, dow, t, sub, badge, g in OVERVIEW:
        ic, bc = BADGE[badge]
        gcls = f"g{g}" if g is not None else ""
        k = int(d) - 12   # 13 ธ.ค. = ภาพ 01 ... 23 ธ.ค. = ภาพ 11
        th = photo(k, "thumb", False) if k >= 1 else f"<div class='thumb none'>{ICON['plane']}</div>"
        rows += (f"<li class='{gcls}'><div class='d'><b>{d}</b><span>{e(dow)}</span></div>{th}"
                 f"<div class='m'><b>{e(t)}</b><span>{e(sub)}</span></div>"
                 f"<span class='badge {bc}'>{ICON[ic]}{e(badge)}</span></li>")
    body = f"""
{photo(0, 'hero')}
<div class='head'><p class='eyebrow'>FAMILY TRIP · TOKYO · FUJI</p><h1>ทริปโตเกียว</h1>
<p class='date'>12–23 ธันวาคม 2026 · ผู้ใหญ่ 3 เด็ก 1 · พัก 10 คืน</p></div>
<div class='hotels'>{hotels}</div>
<ul class='days'>{rows}</ul>
<div class='flight'><div><small>ขาไป</small><b>ออกสุวรรณภูมิ 12 ธ.ค. 23:45<br>ถึงนาริตะ 13 ธ.ค. 07:30</b></div>
<div><small>ขากลับ</small><b>ออกนาริตะ 23 ธ.ค. 17:00<br>ถึงสุวรรณภูมิ 22:15</b></div></div>
<p class='legend'><span><i style='background:var(--navy)'></i>พัก Hilton</span><span><i style='background:var(--red)'></i>พักฟูจิ</span><span><i style='background:#7C93AD'></i>พัก Ueno</span><span>รายละเอียดแต่ละวันอยู่ในรูปถัดไป</span></p>
{foot('', 'ภาพรวม')}"""
    return page("ทริปโตเกียว ภาพรวม", body, "ov")


def day(dd):
    ic, _ = BADGE[dd["badge"]]
    lis = ""
    for r in dd["rows"]:
        if r[0] == "sep":
            lis += f"<li class='sep'>{e(r[1])}</li>"
            continue
        t, ti, de, hl = r
        span = f"<span>{e(de)}</span>" if de else ""
        lis += f"<li class='{'hl' if hl else ''}'><span class='t'>{e(t)}</span><span class='dot'></span><div class='c'><b>{e(ti)}</b>{span}</div></li>"
    extra = ""
    if dd.get("alt"):
        h, items = dd["alt"]
        tag = "ol" if len(items) > 2 else "ul"
        extra += f"<div class='box alt'><h3>{e(h)}</h3><{tag}>" + "".join(f"<li>{e(x)}</li>" for x in items) + f"</{tag}></div>"
    if dd.get("notes"):
        extra += "<div class='box note'><h3>ข้อควรจำ</h3><ul>" + "".join(f"<li>{e(x)}</li>" for x in dd["notes"]) + "</ul></div>"
    badge_label = {"ใช้รถ": "ขับรถเอง", "ไม่ใช้รถ": "ไม่ใช้รถ เดินและรถไฟ Disney", "รถไฟ": "นั่งรถไฟ จอดรถไว้ที่โรงแรม", "บิน": "บิน"}[dd["badge"]]
    body = f"""
{photo(dd['n'], 'hero')}
<div class='head'><span class='daynum'><b>วันที่ {dd['n']} / 11</b></span>
<h1>{e(dd['title'])}</h1><p class='date'>{e(dd['date'])}</p>
<div class='chips'><span class='chip'>{ICON['bed']}{e(dd['hotel'])}</span><span class='chip'>{ICON[ic]}{e(badge_label)}</span></div></div>
<div class='body'><ul class='tl'>{lis}</ul>{extra}</div>
{foot('', f"วันที่ {dd['n']} จาก 11")}"""
    return page(f"วันที่ {dd['n']}", body)


open(os.path.join(OUT, "00-overview.html"), "w").write(overview())
for dd in DAYS:
    open(os.path.join(OUT, f"{dd['n']:02d}-day.html"), "w").write(day(dd))
print("ok", len(DAYS) + 1)
