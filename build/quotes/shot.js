const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: +(process.env.DSF||2) });
  const dir = path.join(__dirname, 'html'); for (const f of fs.readdirSync(dir).sort()) {
    await p.goto('file://' + path.join(dir, f)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    await p.reload(); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    console.log(f, await p.title());
    await p.screenshot({ path: path.join(__dirname, 'out', f.replace('.html', '.png')) }); }
  await b.close(); })();
