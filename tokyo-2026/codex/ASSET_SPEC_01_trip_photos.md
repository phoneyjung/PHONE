# ASSET_SPEC 01: ภาพประกอบโปรแกรมทริป 12 ภาพ · ฉบับ 4

ฉบับ 4 (2026-12-08): พ่อแม่ลูกอยู่ใกล้ชิดกัน น้าเว้นระยะเล็กน้อย
ฉบับ 3 (2026-12-08): ใส่บทบาทและส่วนสูงจริง พ่อ 175 น้า 162 แม่ 150 ลูก 115 ซม.
ฉบับ 2 (2026-12-08): แก้ลักษณะครอบครัวให้ตรงกับคนจริง ผู้ชาย 1 ผู้หญิง 2 เด็กผู้หญิง 1

ภาพหัวหน้าโปรแกรม 1 ภาพ และภาพประจำวันวันละ 1 ภาพ รวม 12 ภาพ
Claude จะตัดภาพเป็นสัดส่วนทอง 1.618 แล้ววางไว้บนหัวหน้าโปรแกรมแต่ละวัน

## ไฟล์ที่ต้องส่ง
- โฟลเดอร์: `tokyo-2026/photos/`
- ขนาด: **1536 × 1024 px** แนวนอน ไฟล์ PNG
- ชื่อไฟล์ตามตารางด้านล่างเท่านั้น
- branch: `codex/tokyo-photos-01`
- ตรวจ: `python3 tokyo-2026/codex/check_photos.py` ต้องได้ `RESULT ALL PASS`

## วิธีสร้าง
1. อ่าน `ART_GUIDE.md` ก่อน
2. ทุกภาพใช้พรอมป์ของภาพนั้น **ต่อท้ายด้วยข้อความกลาง** ด้านล่าง
3. สร้างภาพ `01` ก่อน แล้วใช้ `01` เป็นภาพอ้างอิงตอนสร้างภาพอื่นที่มีครอบครัว เพื่อให้ชุดของทุกคนตรงกัน
4. ภาพไหนออกมามีตัวหนังสือ โลโก้ หน้าคนชัด หรือของแฟรนไชส์ ให้สร้างใหม่

### ข้อความกลาง (ต่อท้ายทุกพรอมป์)
```
Photorealistic travel photograph, Japan, mid-December, shot on a full-frame camera with a 35mm lens, natural light, subtle film grain, true-to-life color. Color grading follows a 60-30-10 scheme: about 60% warm ivory and cream light tones (#FBF6EC), about 30% deep navy blue (#1B3A5C), and about 10% vermilion red-orange (#C8401A) used as the single accent. No other saturated colors. Composition on golden-ratio lines: the main subject sits about 38% or 62% across the frame, never centered, with calm negative space on the other side; keep important details away from the top and bottom edges. Any people are fictional, seen from behind or far away, faces not identifiable. No text, no readable signs, no logos, no brand names, no watermarks, no cartoon characters, nothing recognizable from any franchise. Landscape 3:2.
```

### ครอบครัว (ใส่ในพรอมป์ทุกภาพที่มีครอบครัว)
```
A Thai family of four. The father, about 175 cm tall and clearly the tallest, is in his late 30s with short neat black hair, a round face and a slightly stocky build, wearing a navy down jacket. The aunt, about 162 cm, is slim with a chin-length black bob and straight bangs, wearing a camel coat and a cream crossbody bag. The mother is petite at about 150 cm, fair-skinned, with long dark-brown hair in a low ponytail, wearing a long cream coat. Their 6-year-old daughter, about 115 cm, has long straight black hair past her shoulders with bangs and wears a cream puffer jacket, a vermilion knit beanie, a vermilion scarf and navy trousers. Keep their relative heights: the aunt is about half a head taller than the mother, and the girl's head reaches about the mother's chest. Grouping: the father, mother and daughter stay close together as one intimate unit (holding hands, an arm around each other, or carrying the girl), while the aunt stays about an arm's length apart, clearly with the family but not touching; she never stands between the father and mother or closer to the father than the mother is. Recognizable by hairstyle, height and build only; faces are not visible.
```

## รายการภาพ

| ไฟล์ | วัน | เรื่อง |
|---|---|---|
| `00-overview.png` | หัวภาพรวม | เจดีย์แดงกับภูเขาไฟฟูจิ |
| `01-13dec.png` | 12–13 ธ.ค. | ถึงญี่ปุ่น รับรถเช่า |
| `02-14dec.png` | 14 ธ.ค. | สวนสนุกริมอ่าว ดูพลุ |
| `03-15dec.png` | 15 ธ.ค. | วันพักที่โรงแรมริมอ่าว |
| `04-16dec.png` | 16 ธ.ค. | สวนสนุกช่วงคริสต์มาส |
| `05-17dec.png` | 17 ธ.ค. | ทะเลสาบคาวากุจิโกะกับฟูจิ |
| `06-18dec.png` | 18 ธ.ค. | เล่นหิมะ เลื่อนหิมะ วิวฟูจิ |
| `07-19dec.png` | 19 ธ.ค. | เมืองจำลองให้เด็กลองอาชีพ |
| `08-20dec.png` | 20 ธ.ค. | หอคอยสกายทรีช่วงฟ้าเริ่มมืด |
| `09-21dec.png` | 21 ธ.ค. | ทัวร์สตูดิโอถ่ายหนัง |
| `10-22dec.png` | 22 ธ.ค. | เอาต์เล็ตริมอ่าว |
| `11-23dec.png` | 23 ธ.ค. | สนามบิน วันกลับ |

### 00-overview.png
```
Classic winter view from a hillside park above Fujiyoshida: a vermilion five-story pagoda in the lower left, standing on the 38% vertical line, with snow-capped Mount Fuji rising on the 62% line behind it. Early morning, pale cream sky near the horizon deepening to navy at the top, soft mist over the town below. No people.
```

### 01-13dec.png
```
Early winter morning at a car rental lot near a Japanese airport. The family is loading four large suitcases into a white minivan with no visible badges. The girl pulls a small cream suitcase at the 62% line. Low golden sunrise light, long soft shadows, navy sky fading to cream at the horizon.
```

### 02-14dec.png
```
Blue hour at a theme-park waterfront harbor in Japan: soft fireworks bursting over calm navy water, warm cream lights glowing from generic old harbor-town buildings along the quay. The father, with the girl on his shoulders, and the mother stand close together at the railing seen from behind at the 38% line, the aunt a little apart. No recognizable park landmarks, no volcano, no castle, no characters, no logos.
```

### 03-15dec.png
```
Calm late morning inside a bright bayside hotel room: a large window shows Tokyo Bay under a pale winter sky. Cream bedding and curtains, a vermilion throw blanket at the foot of the bed. The mother reads a picture book with the girl on the bed, seen from the side and behind so faces are not visible, placed on the 62% line. Soft diffused daylight.
```

### 04-16dec.png
```
Festive Christmas evening in a theme-park plaza: a tall Christmas tree covered in warm cream lights, garlands along generic Victorian-style shopfronts, a soft glow of a night parade in the far distance. The father, mother and girl walk away from the camera holding hands at the 38% line, the aunt a step to the side. No castle, no characters, no character-shaped headbands, no logos.
```

### 05-17dec.png
```
Lakeside park at Lake Kawaguchi in December: Mount Fuji with fresh snow reflected in calm navy water, dry golden-cream grasses along the shore, crisp pale winter light. The family walks small on a lakeside path at the 62% line, the girl's vermilion beanie the only strong color. Horizon at 38% of the height.
```

### 06-18dec.png
```
Children's snow play area at a ski resort near Mount Fuji: the girl, wearing a navy rental ski suit with her vermilion beanie and scarf, slides down a gentle slope on a cream plastic sled, seen from the side at a distance at the 38% line, her father and mother watching nearby. Mount Fuji fills the background on the 62% line under a crisp clear sky, bright cream snow everywhere.
```

### 07-19dec.png
```
Indoor child-sized city for role-play jobs: miniature streets with small storefronts and a small fire engine, warm cream indoor lighting, navy shadows. The girl, seen from behind, wears a small navy firefighter jacket and helmet while walking toward the fire engine with other small children, at the 62% line. No logos, no brand names, no readable signs.
```

### 08-20dec.png
```
Tokyo Skytree at blue hour seen from a quiet riverside street in Sumida: the tower glows cool white against a deep navy sky on the 62% line, warm cream street lamps line the river. The family walks along the river at the 38% line carrying a shopping bag, the girl in her vermilion beanie.
```

### 09-21dec.png
```
Inside a vast movie-studio soundstage during a guided tour: towering plain painted set walls, film lights on stands and overhead rigging, warm cream spotlights cutting through haze, deep navy shadows. The family walks in seen from behind at the 38% line, the girl holding a small vermilion souvenir bag. A generic film studio only: no props, costumes, sets, symbols or characters from any existing film, no castle, no wands, no robes.
```

### 10-22dec.png
```
Open-air outlet mall beside Tokyo Bay at golden hour: low cream-colored buildings with wooden walkways, navy evening sky to the east, the family carrying a few plain shopping bags at the 62% line, the girl in her vermilion beanie skipping ahead. No store logos, no readable signs.
```

### 11-23dec.png
```
Airport departure hall in the late afternoon: tall glass windows, a parked airliner with plain white livery and no markings outside in soft cream sunset light, navy shadows across the floor. The father and mother stand close together with a luggage cart stacked with six suitcases, silhouetted at the 38% line, the girl sitting on a suitcase in her vermilion beanie between them, the aunt a little apart.
```

## Claude ตรวจอะไรบ้าง
1. สคริปต์: ไฟล์ครบ 12 ภาพ ขนาด 1536×1024 ไม่ใช่ภาพเปล่า และมีจุดเน้นสีชาดแต่ไม่เกิน
2. ตาเปล่า: เหมือนภาพถ่ายจริง ไม่มีตัวหนังสือหรือโลโก้ ไม่เห็นหน้าคนชัด ชุดครอบครัวตรงกันทุกภาพ จุดสนใจอยู่บนเส้นสัดส่วนทอง และสีใกล้ 60-30-10
