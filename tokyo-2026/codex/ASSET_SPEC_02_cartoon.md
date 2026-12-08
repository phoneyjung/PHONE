# ASSET_SPEC 02: ภาพการ์ตูนโปรแกรมทริป A4 · ฉบับ 1

ภาพการ์ตูนน่ารักสำหรับโปรแกรม A4 12 หน้า: ชีตครอบครัว 1 ภาพ หน้าปก 1 ภาพ และภาพสถานที่ทรงกลม 29 ภาพ รวม 31 ภาพ

## ไฟล์ที่ต้องส่ง
- `tokyo-2026/art/family.png` 1536×1024 · `tokyo-2026/art/cover.png` 1536×1024
- `tokyo-2026/art/spots/<ชื่อไฟล์>.png` 1024×1024 ทั้ง 29 ภาพตามตารางด้านล่าง
- branch: `codex/tokyo-art-02` · ห้าม push เข้า main
- ตรวจ: `python3 tokyo-2026/codex/check_art.py` ต้องได้ `RESULT ALL PASS`

## วิธีสร้าง
1. อ่าน `ART_GUIDE_02_cartoon.md` ก่อน
2. ทุกพรอมป์ต่อท้ายด้วย **ข้อความสไตล์** และภาพสถานที่ต่อท้ายด้วย **ข้อความรูปแบบวงกลม** ด้วย
3. สร้าง `family.png` ก่อน แล้วแนบเป็นภาพอ้างอิงทุกภาพที่มีครอบครัว (cover, p02, p16, p19, p29)
4. สร้าง p01 เสร็จแล้วใช้เป็นภาพอ้างอิงสไตล์ของภาพสถานที่ที่เหลือ ทุกภาพจะได้เป็นชุดเดียวกัน
5. ภาพไหนมีตัวหนังสือ โลโก้ หรือของแฟรนไชส์ ให้สร้างใหม่

### ข้อความสไตล์ (ต่อท้ายทุกพรอมป์)
```
Cute original storybook illustration for a family travel planner: soft rounded shapes, gentle hand-drawn navy outlines (#1B3A5C), flat colors with light paper grain and minimal shading, simple and readable at small size. Palette 60-30-10: about 60% warm cream and beige (#FBF6EC, #F3EADA), about 30% navy blues (#1B3A5C, #24496F), about 10% vermilion (#C8401A) with at least one small vermilion detail; small touches of soft sky blue, snow white, wood tan and peach (#F2B49F) allowed; no neon, bright green or bright purple. Original style only, do not imitate Disney, Pixar, Studio Ghibli, Sanrio, Pokemon or any existing character, park, film or brand. No text, letters, numbers, signs, logos or watermarks.
```

### ข้อความรูปแบบวงกลม (ต่อท้ายภาพสถานที่)
```
The scene sits inside a circular vignette that fills about 90% of the square canvas; everything outside the circle is flat solid #FBF6EC with no shadow or border. Square 1:1.
```

### ครอบครัว (ใส่ในพรอมป์ที่มีครอบครัว)
```
The cartoon family of four: the father, about 175 cm and the tallest, with short neat black hair, a round face and a slightly stocky build, in a navy down jacket and navy trousers; the mother, petite at about 150 cm, fair-skinned, with long dark-brown hair in a low ponytail, in a long cream coat; their 6-year-old daughter, about 115 cm, with long straight black hair past her shoulders and bangs, in a cream puffer jacket, vermilion knit beanie, vermilion scarf and navy trousers; and the aunt, about 162 cm, slim, with a chin-length black bob and straight bangs, in a camel coat with a cream crossbody bag. Simple cute faces with dot eyes and rosy cheeks, not based on any real person. The father, mother and daughter stay close together; the aunt stays about an arm's length apart.
```

## family.png
```
Character reference sheet: the four family members standing side by side in a friendly front view, full body, on one shared ground line over a flat #FBF6EC background so their heights can be compared. From left: father, mother, daughter, then a small gap, then the aunt. Each holds a natural pose; the girl holds her mother's hand. Landscape 3:2.
```

## cover.png
```
Cover illustration: the cartoon family standing together on a snowy hilltop path, front three-quarter view, the girl waving. Behind them Mount Fuji sits on the right at the 62% vertical line, a small vermilion five-story pagoda on a nearby hill, and far away a Tokyo skyline with one tall slender white tower. Gentle snow falling, sunrise sky from cream near the horizon to navy at the top. The family stands around the 62% vertical line. Keep the lower-left area (about 45% of the width and 35% of the height) calm and simple because a title card is placed there. Landscape 3:2, full bleed.
```

## ภาพสถานที่ 29 ภาพ

| ไฟล์ | ชื่อในโปรแกรม | มีครอบครัว |
|---|---|---|
| `spots/p01-suvarnabhumi.png` | สุวรรณภูมิ · บินคืนวันเสาร์ | - |
| `spots/p02-narita-car.png` | รับรถที่นาริตะ · รถตู้คันใหญ่ของเรา | มี |
| `spots/p03-aeon-narita.png` | AEON Mall Narita · กินข้าว ซื้อของ | - |
| `spots/p04-hilton-bay.png` | Hilton Tokyo Bay · โรงแรมริมอ่าว 4 คืน | - |
| `spots/p05-seaside-park.png` | Tokyo DisneySea · สวนสนุกริมทะเล | - |
| `spots/p06-gondola.png` | เรือกอนโดลา · ล่องคลองชมท่าเรือ | - |
| `spots/p07-fireworks.png` | พลุคริสต์มาส · ประมาณ 20:30 | - |
| `spots/p08-monorail.png` | รถไฟรอบรีสอร์ต · นั่งวนชมวิว | - |
| `spots/p09-ikspiari.png` | IKSPIARI · ถนนช้อปปิ้ง | - |
| `spots/p10-buffet.png` | มื้อกลางวันบุฟเฟต์ · Chef Mickey | - |
| `spots/p11-night-parade.png` | Tokyo Disneyland · พาเหรดไฟกลางคืน | - |
| `spots/p12-oishi-park.png` | Oishi Park · ทะเลสาบกับฟูจิ | - |
| `spots/p13-music-forest.png` | Music Forest · กล่องดนตรี สวนยุโรป | - |
| `spots/p14-onsen-hotel.png` | Hotel Regina · ออนเซ็น วิวฟูจิ | - |
| `spots/p15-chureito.png` | Chureito Pagoda · เจดีย์แดงกับฟูจิ | - |
| `spots/p16-snow-play.png` | Fujiten · เลื่อนหิมะ หัดสกี | มี |
| `spots/p17-illumination.png` | Sagamiko Illumillion · ไฟประดับทั้งเขา | - |
| `spots/p18-ueno-hotel.png` | MONday Ueno · บ้านพัก 5 คืน | - |
| `spots/p19-kid-city.png` | KidZania Tokyo · น้องลองทำอาชีพ | มี |
| `spots/p20-bay-mall.png` | LaLaport Toyosu · ห้างริมอ่าว | - |
| `spots/p21-electronics-toys.png` | Yodobashi Akiba · กล้อง ของเล่น | - |
| `spots/p22-skytree.png` | Tokyo Skytree · ชมพระอาทิตย์ตก | - |
| `spots/p23-solamachi.png` | Solamachi · ร้านขนม ของฝาก | - |
| `spots/p24-film-studio.png` | สตูดิโอทัวร์ · เบื้องหลังหนังดัง | - |
| `spots/p25-sky-penguins.png` | Sunshine Aquarium · เพนกวินว่ายเหนือหัว | - |
| `spots/p26-umihotaru.png` | Umihotaru · จุดพักกลางทะเล | - |
| `spots/p27-outlet.png` | Mitsui Outlet · ช้อปปิ้ง tax-free | - |
| `spots/p28-takeya.png` | TAKEYA · ตึกม่วง ขนม ของฝาก | - |
| `spots/p29-fly-home.png` | บินกลับบ้าน · ออก 17:00 | มี |

### p01-suvarnabhumi.png · สุวรรณภูมิ
```
A friendly white airplane taking off into a navy night sky full of tiny stars, above a modern airport terminal with a long curved roof glowing with warm cream lights, a thin crescent moon.
```

### p02-narita-car.png · รับรถที่นาริตะ
```
The cartoon family loading suitcases into a big white minivan with no badges in a sunny winter airport parking lot, a small control tower behind. The father lifts a suitcase, the mother holds the girl's hand, the aunt stands a little apart with her bag.
```

### p03-aeon-narita.png · AEON Mall Narita
```
A big friendly shopping mall building with a glass entrance and winter trees, a shopping cart in front filled with water bottles, snacks and a bento box.
```

### p04-hilton-bay.png · Hilton Tokyo Bay
```
A tall white bayside hotel tower beside a calm navy sea with gentle waves, warm lit windows, a few seagulls, clear winter sky.
```

### p05-seaside-park.png · Tokyo DisneySea
```
A whimsical seaside amusement-park harbor at dusk: old harbor-town buildings, a small lighthouse, strings of warm lights reflected in the water. No volcano, no castle, no characters.
```

### p06-gondola.png · เรือกอนโดลา
```
A cute gondola boat with a gondolier in a striped shirt gliding along a narrow canal between cream harbor-town houses with flower boxes and lanterns.
```

### p07-fireworks.png · พลุคริสต์มาส
```
Golden and vermilion fireworks bursting over a calm navy bay at night, tiny silhouettes of people watching from a railing.
```

### p08-monorail.png · รถไฟรอบรีสอร์ต
```
A small rounded monorail train gliding on an elevated track above winter trees and a sparkling bay; its windows are plain circles only, no character shapes.
```

### p09-ikspiari.png · IKSPIARI
```
A charming shopping street of European-style cream buildings with striped awnings, lanterns, Christmas wreaths and cobblestones.
```

### p10-buffet.png · มื้อกลางวันบุฟเฟต์
```
A cozy restaurant buffet table with Christmas cookies, pancakes, fruit, a small cake, plates and a vermilion napkin under warm lights. No characters, no mouse shapes.
```

### p11-night-parade.png · Tokyo Disneyland
```
A dreamy night parade float covered in sparkling lights rolling past a giant Christmas tree in a theme-park plaza, with falling confetti. No castle, no characters, no mouse shapes.
```

### p12-oishi-park.png · Oishi Park
```
The shore of Lake Kawaguchi with snow-capped Mount Fuji reflected in calm water, a lakeside path with golden dry grasses, a little wooden bench.
```

### p13-music-forest.png · Music Forest
```
A European-style garden with a fountain and rose arches, a big antique music box with its lid open in the front, Mount Fuji peeking in the distance.
```

### p14-onsen-hotel.png · Hotel Regina
```
A steaming outdoor hot-spring bath with rocks and a wooden fence, a big window view of Mount Fuji at sunset, folded towels and a small wooden bucket. No people.
```

### p15-chureito.png · Chureito Pagoda
```
A vermilion five-story pagoda on a hillside with snow-capped Mount Fuji behind it, winter trees and a stone staircase.
```

### p16-snow-play.png · Fujiten
```
The cartoon girl in a navy ski suit with her vermilion beanie and scarf sliding down a gentle snowy slope on a cream sled, her father and mother cheering together at the bottom, small kids' skis standing in the snow, Mount Fuji behind.
```

### p17-illumination.png · Sagamiko Illumillion
```
A hillside covered in sparkling illuminations: a rainbow-like arch of lights, a glowing light tunnel and light-covered trees under a navy night sky.
```

### p18-ueno-hotel.png · MONday Ueno
```
A cozy modern apartment-hotel building on a quiet city street at night with warm windows, a small convenience store glowing on the corner with no logos, and a white minivan driving into the building's garage.
```

### p19-kid-city.png · KidZania Tokyo
```
The cartoon girl wearing a small navy firefighter jacket and helmet, holding a little hose next to a kid-sized vermilion fire engine in an indoor miniature city street. No logos or signs.
```

### p20-bay-mall.png · LaLaport Toyosu
```
A modern shopping mall by the bay with a wooden boardwalk, deck chairs, big glass windows and small boats on the water in the late afternoon.
```

### p21-electronics-toys.png · Yodobashi Akiba
```
A cheerful electronics and toy store interior: shelves of cameras, a small robot toy, a model train set and building-block boxes with no branding, a shopping basket in front.
```

### p22-skytree.png · Tokyo Skytree
```
Tokyo Skytree, a tall slender white lattice tower, against a sunset sky turning navy, small city buildings below and a river with a little boat.
```

### p23-solamachi.png · Solamachi
```
A cute dessert and souvenir shop counter with soft-serve ice cream, crepes and cookie boxes tied with vermilion ribbons, warm lights, the base of a tall tower seen through the window.
```

### p24-film-studio.png · สตูดิโอทัวร์
```
A big film-studio soundstage: a director's chair, a blank clapperboard with no writing, spotlights on stands, a camera on a dolly track and a painted backdrop of a snowy forest. No wizards, wands, castles, steam trains or anything from a specific movie.
```

### p25-sky-penguins.png · Sunshine Aquarium
```
Cute penguins swimming through a clear water tank overhead against a bright blue sky, seen from below, with rooftop buildings at the edges and little bubbles.
```

### p26-umihotaru.png · Umihotaru
```
A long ship-shaped rest-area island in the middle of a calm sea, a long bridge running out to it, seagulls and soft morning light.
```

### p27-outlet.png · Mitsui Outlet
```
An open-air outlet mall with low cream buildings, wooden walkways, string lights and a pile of plain shopping bags, some vermilion, winter trees and the bay in the distance.
```

### p28-takeya.png · TAKEYA
```
A tall muted lavender-purple discount-store building on a busy Tokyo street corner with stacks of colorful snack boxes and candy in front. No readable text or logos.
```

### p29-fly-home.png · บินกลับบ้าน
```
The cartoon family at a big airport window with a luggage cart stacked with six suitcases, looking at a plain white airplane at sunset. The father and mother stand close together, the girl waves from between them, the aunt stands a little apart.
```

## Claude ตรวจอะไรบ้าง
1. สคริปต์: ไฟล์ครบ 31 ภาพ ขนาดถูก ไม่ใช่ภาพเปล่า มุมภาพสถานที่เป็นสีพื้น #FBF6EC และมีจุดสีชาด
2. ตาเปล่า: น่ารักเป็นชุดเดียวกัน อ่านออกเมื่อย่อเหลือ 3 ซม. ไม่มีตัวหนังสือหรือโลโก้ ไม่เหมือนการ์ตูนเจ้าอื่น ครอบครัวตรงตามตารางและยืนตามกฎ

## ฉบับ 2 · 2026-12-08 · แก้ 2 ภาพ
ต่อท้ายด้วยข้อความสไตล์กลางและข้อความรูปแบบวงกลมเหมือนเดิม

### p25-sky-penguins.png · Sunshine Aquarium (แทนฉบับ 1)
```
Cute penguins swimming through a clear water tank overhead, seen from below, so they look like they are flying in the sky, framed by a cozy cream rooftop terrace with a small vermilion awning at the bottom. Calm muted colors only: the water in deep navy fading to soft dusty sky blue, never saturated cyan; a pale cream-blue winter sky with two soft clouds; warm cream and beige rooftop. Keep about 60% cream and beige, 30% navy blues, 10% vermilion, matching the calm blues of the night and sea scenes in the set.
```

### p28-takeya.png · TAKEYA (แทนฉบับ 1)
```
A tall muted lavender-purple discount-store building on a quiet Tokyo street corner, with neat stacks of colorful snack boxes and candy under a vermilion-and-cream striped awning in front. Only three or four simple shoppers drawn large and clear. Behind it just a few plain low buildings and a soft sky, with no towers or landmarks. Big simple shapes that stay readable when printed small. No readable text or logos.
```

