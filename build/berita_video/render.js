// AT=0.5,3 node render.js  -> stills in out/ ; otherwise frames/ for FPS*DUR
const { chromium } = require('playwright'); const path = require('path');
const FPS = +(process.env.FPS || 30), DUR = +(process.env.DUR || 11), SC = +(process.env.SC || 1);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: SC });
  await p.goto('file://' + path.join(__dirname, process.env.HTML || 'index.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const at = process.env.AT;
  if (at) {
    for (const t of at.split(',')) { await p.evaluate(x => seek(x), +t); await p.screenshot({ path: path.join(__dirname, 'out', (process.env.PRE || '') + `still_${t}.png`) }); }
  } else {
    const n = Math.round(FPS * DUR);
    for (let i = 0; i < n; i++) {
      await p.evaluate(x => seek(x), i / FPS);
      await p.screenshot({ path: path.join(__dirname, process.env.FR || 'frames', `f${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 96 });
    }
  }
  await b.close();
})();
