"""Cover siri testimoni (gaya berita TV), 1080x1920, isi penting dalam zon grid 3:4 (y 240-1680).
python3 cover.py  -> out/cover_NN.png"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
S = [dict(no=1, img='cheirley.jpg', pos='62% 36%', a='20 GRAM EMAS', b='= DEPOSIT MYVI!', bdl='DIJUAL', rm='RM11,454', who='PN CHEIRLEY JIWON · TEAM G100', fs=112, bdp='left:24px;bottom:22px'),
     dict(no=2, img='ulrica.jpg', pos='50% 30%', a='HADIAH KAHWIN', b='UNTUK ANAK!', bdl='MULA SIMPAN EMAS', rm='SEJAK 2023', who='PN ULRICA SYLVESTER ANTIS · TEAM G100', fs=104, bdp='right:24px;bottom:22px'),
     dict(no=3, img='hasmilah.jpg', pos='50% 92%', a='HADIAH UMRAH', b='BUAT IBU AYAH!', bdl='HASIL SIMPANAN EMAS', rm='UMRAH ✈', who='CIK HASMILAH HASAN · TEAM G100', fs=112, bdp='left:180px;top:22px')]

TPL = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Osw;src:url(../../quotes/assets/oswald-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Mont;src:url(../../quotes/assets/Montserrat.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#050f2a}}
#bg{{position:absolute;inset:-80px;background:url(../../quotes/assets/{img}) {pos}/cover;filter:blur(38px) saturate(.8);transform:scale(1.1)}}
#ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,14,40,.8),rgba(6,22,62,.72) 45%,rgba(3,10,30,.93))}}
#gl{{position:absolute;width:1400px;height:1400px;left:-160px;top:-200px;background:radial-gradient(circle,rgba(70,140,255,.28),transparent 60%)}}
.top{{position:absolute;left:120px;right:120px;top:330px;display:flex;justify-content:space-between;align-items:center}}
.live{{display:flex;gap:14px;align-items:center}}.live b{{white-space:nowrap;background:#e3141f;color:#fff;font:700 40px Osw;letter-spacing:3px;padding:4px 22px}}
.live span{{color:#fff;font:700 32px Osw;letter-spacing:3px;display:flex;align-items:center;gap:10px}}.live i{{width:22px;height:22px;border-radius:50%;background:#ff3b3b;box-shadow:0 0 16px #ff3b3b}}
.no{{background:linear-gradient(135deg,#ffe58a,#e2b23a 55%,#b9841c);color:#3a2600;font:700 32px Osw;letter-spacing:2px;padding:6px 20px;border-radius:10px;white-space:nowrap}}
.ph{{position:absolute;left:120px;width:840px;top:430px;height:600px;border:6px solid #fff;background:url(../../quotes/assets/{img}) {pos}/cover;box-shadow:0 24px 60px rgba(0,0,0,.55)}}
.bd{{position:absolute;{bdp};background:linear-gradient(135deg,#ffe58a,#e2b23a 55%,#b9841c);color:#3a2600;padding:12px 26px 10px;border-radius:12px;box-shadow:0 10px 24px rgba(0,0,0,.5);transform:rotate(-2deg)}}
.bd span{{display:block;font:700 22px Mont;letter-spacing:2px}}.bd b{{display:block;font:700 92px/1 Osw}}
.hd{{position:absolute;left:120px;width:840px;top:1070px;background:#fff;padding:22px 32px;border-left:18px solid #e3141f;font:700 {fs}px/1.02 Osw;color:#0a1f55;text-transform:uppercase}}
.hd em{{font-style:normal;color:#e3141f;display:block}}
.st{{position:absolute;left:0;right:0;top:1372px;height:84px;background:#ffd65a;display:flex;align-items:center}}
.st b{{background:#e3141f;color:#fff;font:700 38px Osw;letter-spacing:2px;height:100%;display:flex;align-items:center;padding:0 26px 0 120px}}
.st span{{font:700 36px Osw;color:#0a1f55;letter-spacing:2px;padding-left:26px}}
.who{{position:absolute;left:120px;top:1482px;color:#ffd65a;font:700 31px Mont;white-space:nowrap;letter-spacing:2px}}
.br{{position:absolute;left:120px;top:1542px;color:#fff;font:700 26px Mont;letter-spacing:4px}}.br span{{font-size:18px;opacity:.75;margin-left:14px;letter-spacing:3px}}
</style></head><body><div id="bg"></div><div id="ov"></div><div id="gl"></div>
<div class="top"><div class="live"><b>BERITA TERGEMPAR</b><span><i></i>LIVE</span></div><div class="no">TESTIMONI #{no:02d}</div></div>
<div class="ph"><div class="bd"><span>{bdl}</span><b>{rm}</b></div></div>
<div class="hd">{a}<em>{b}</em></div>
<div class="st"><b>TERKINI</b><span>TESTIMONI PENYIMPAN EMAS</span></div>
<div class="who">{who}</div><div class="br">USTAZAH RUBY<span>PUBLIC GOLD · PG01862577</span></div>
</body></html>"""

JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
for(const f of process.argv.slice(2)){await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:f.replace('.html','.png')});}await b.close();})();"""

if __name__ == '__main__':
    fs = []
    for s in S:
        f = f'{D}/out/cover_{s["no"]:02d}.html'; open(f, 'w').write(TPL.format(**s)); fs.append(f)
    open(f'{D}/out/_shot.js', 'w').write(JS)
    subprocess.run(['node', f'{D}/out/_shot.js'] + fs, check=True)
    print('ok', len(fs))
