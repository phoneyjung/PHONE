// แปลง html/book.html เป็น PDF ขนาด A4 และรูป PNG ทีละหน้า (กว้าง 1588 px = A4 ที่ 192 dpi)
// ใช้: node shot_a4.js            ทำทุกหน้า
//      node shot_a4.js 1 7        ทำ PNG เฉพาะหน้า 1 และ 7 (PDF ทำทุกครั้ง)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const file = 'file://' + path.join(__dirname, 'html', 'book.html');
  const out = path.join(__dirname, 'a4');
  fs.mkdirSync(out, { recursive: true });
  const only = process.argv.slice(2).map(Number);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await page.goto(file);
  await page.evaluate(() => document.fonts.ready);
  // หน้าไหนเนื้อหาล้นลงไปทับท้ายหน้า แจ้งเตือน
  const over = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
    const pb = p.getBoundingClientRect().bottom - 34;
    let max = 0;
    for (const c of p.children) {
      if (c.classList.contains('pf')) continue;
      max = Math.max(max, c.getBoundingClientRect().bottom);
    }
    return { page: i + 1, spare: Math.round(pb - max) };
  }));
  for (const o of over) console.log(`หน้า ${o.page}: เหลือที่ ${o.spare}px${o.spare < 0 ? '  ⚠️ ล้น' : ''}`);
  await page.pdf({ path: path.join(out, 'tokyo-program-a4.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  const pages = await page.$$('.page');
  for (let i = 0; i < pages.length; i++) {
    if (only.length && !only.includes(i + 1)) continue;
    const name = `page-${String(i + 1).padStart(2, '0')}.png`;
    await pages[i].screenshot({ path: path.join(out, name) });
  }
  console.log('PDF + PNG ->', path.relative(__dirname, out));
  await browser.close();
})();
