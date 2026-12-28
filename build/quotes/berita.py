"""Testimoni gaya BERITA TERGEMPAR: akhbar & TV. Guna: python3 berita.py"""
from make import D, NAME, PG, html

T = dict(nama='Pn Cheirley Jiwon', sumber='Testimoni Team G100',
         tajuk='Jual 20 Gram Emas, Bayar <em>Deposit Myvi!</em>',
         sub='Baru 3 tahun bekerja, beliau kumpul emas sedikit demi sedikit',
         isi='Walaupun baru tiga tahun bekerja, beliau berjaya mengumpul 20 gram emas hasil menabung sedikit demi sedikit. '
             'Akhirnya, simpanan emas tersebut digunakan untuk membayar deposit kereta impiannya.',
         sub2='Kumpul emas sedikit demi sedikit, dijual RM11,454 untuk deposit Myvi baru.',
         ticker=['20 GRAM EMAS = RM11,454', 'DEPOSIT MYVI BARU', '3 TAHUN BEKERJA', 'MENABUNG SEDIKIT DEMI SEDIKIT', 'IMPIAN TERCAPAI'])

COIN_CSS = """.coin{width:150px;height:150px;flex:none;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#e9bf4f 40%,#a87a17 100%);display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 7px rgba(255,255,255,.25),0 8px 20px rgba(0,0,0,.4)}
.ci{text-align:center;color:#5a3d00}.ci b{display:block;font:700 54px/1 Osw}.ci span{font:700 16px Mont;letter-spacing:3px}"""
COIN = """<div class="coin"><div class="ci"><b>20g</b><span>EMAS</span></div></div>"""


def akhbar(t):
    css = """body{background:#e9e2d2;background-image:radial-gradient(rgba(60,40,20,.07) 1px,transparent 1px);background-size:5px 5px}
.pp{position:absolute;left:110px;right:110px;top:150px;bottom:100px;color:#151515}
.mh{text-align:center;border-bottom:6px double #151515;padding-bottom:10px}.mh h1{font:400 96px/1 DMS;letter-spacing:1px}
.mh .ln{display:flex;justify-content:space-between;font:600 17px Mont;letter-spacing:3px;border-top:2px solid #151515;margin-top:10px;padding-top:8px}
.bt{display:inline-block;margin:22px 0 0 -6px;background:#d0141f;color:#fff;font:700 46px Osw;letter-spacing:3px;padding:6px 26px;transform:rotate(-2deg);box-shadow:6px 6px 0 #151515}
.hd{font:700 96px/1.02 Osw;text-transform:uppercase;margin-top:26px;letter-spacing:-1px}.hd em{font-style:normal;color:#d0141f}
.sb{font:italic 700 32px/1.25 Play;margin-top:16px;border-left:8px solid #d0141f;padding-left:18px}
.cols{display:flex;gap:30px;margin-top:30px;border-top:2px solid #151515;padding-top:24px}
.fig.ph{height:360px;background:url(../assets/cheirley.jpg) 72% 35%/cover;border:3px solid #151515;filter:grayscale(.15) contrast(1.05)}
.fig{width:400px;flex:none;background:#151515;height:330px;display:flex;align-items:center;justify-content:center;gap:12px;position:relative}
.fig .car{font-size:96px}.fig .ar{color:#f0c75e;font:700 70px Osw}.fig .cap{position:absolute;left:0;right:0;bottom:-34px;font:600 15px Mont;letter-spacing:2px;color:#444}
.tx{font:500 24px/1.45 Mont}.kr{display:flex;justify-content:space-between;align-items:center;margin-top:62px}.kp{display:inline-block;background:#d0141f;color:#fff;font:700 28px Mont;letter-spacing:1px;padding:12px 26px;border-radius:40px;box-shadow:0 6px 0 #151515;white-space:nowrap}.tx:first-letter{font:400 92px/.8 DMS;float:left;margin:6px 10px 0 0;color:#d0141f}
.ft{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:space-between;border-top:6px double #151515;padding-top:10px;font:700 19px Mont;letter-spacing:3px}
.nt{font:500 15px Mont;letter-spacing:1px;color:#555}"""
    body = f"""<div class="pp"><div class="mh"><h1>Berita Emas</h1><div class="ln"><span>EDISI KHAS</span><span>{t['sumber'].upper()}</span><span>HARGA: PERCUMA</span></div></div>
<div class="bt">BERITA TERGEMPAR!</div><div class="hd">{t['tajuk']}</div><div class="sb">{t['sub']}</div>
<div class="cols"><div class="fig ph"><div class="cap">FOTO: {t['nama'].upper()}</div></div>
<div><div class="tx">{t['isi']}</div></div></div><div class="kr"><div class="kp">📖 Kisah penuh di caption 👇</div><div class="nt">Pengalaman individu.<br>Hasil setiap orang berbeza.</div></div>
<div class="ft"><span>{NAME}</span><span>PUBLIC GOLD · {PG}</span></div></div>"""
    return html(css + COIN_CSS, body, 'akhbar')


def tv(t):
    tick = '  ◆  '.join(t['ticker'])
    css = """body{background:radial-gradient(ellipse at 50% 35%,#1d4fb8,#0a1f55 55%,#040b22 100%)}
.ray{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 38%,rgba(255,255,255,.05) 0 6deg,transparent 6deg 14deg)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:60px 60px}
.live{position:absolute;left:130px;top:250px;display:flex;gap:12px;align-items:center}
.live b{background:#e3141f;color:#fff;font:700 30px Osw;letter-spacing:3px;padding:4px 18px}.live span{color:#fff;font:700 26px Osw;letter-spacing:3px;display:flex;align-items:center;gap:10px}
.live i{width:16px;height:16px;border-radius:50%;background:#ff3b3b;box-shadow:0 0 14px #ff3b3b}
.vis{position:absolute;left:0;right:0;top:370px;display:flex;justify-content:center;align-items:center;gap:40px}
.vis .coin{width:250px;height:250px}.vis .ci b{font-size:92px}.vis .ci span{font-size:24px}
.vis .ar{color:#ffd65a;font:700 110px Osw;text-shadow:0 0 30px rgba(255,214,90,.6)}.vis .car{font-size:190px;filter:drop-shadow(0 10px 25px rgba(0,0,0,.5))}
.ph{position:absolute;left:130px;right:130px;top:322px;height:350px;background:url(../assets/cheirley.jpg) 60% 38%/cover;border:4px solid #fff;box-shadow:0 20px 50px rgba(0,0,0,.5)}
.rec{position:absolute;left:18px;top:14px;color:#fff;font:700 22px Osw;letter-spacing:2px;display:flex;gap:8px;align-items:center;text-shadow:0 2px 6px #000}.rec i{width:14px;height:14px;border-radius:50%;background:#ff3b3b}
.bd{position:absolute;left:24px;bottom:22px;background:linear-gradient(135deg,#ffe58a,#e2b23a 55%,#b9841c);color:#3a2600;padding:10px 22px 8px;border-radius:10px;box-shadow:0 8px 20px rgba(0,0,0,.45);transform:rotate(-2deg)}
.bd span{display:block;font:700 18px Mont;letter-spacing:2px}.bd b{display:block;font:700 64px/1 Osw}
.lt{position:absolute;left:130px;right:130px;top:690px}
.tag{display:inline-block;background:#e3141f;color:#fff;font:700 50px Osw;letter-spacing:4px;padding:6px 26px;transform:skewX(-8deg)}
.hd{background:#fff;color:#0a1f55;font:700 70px/1.05 Osw;text-transform:uppercase;padding:20px 28px;border-left:14px solid #e3141f}.hd em{font-style:normal;color:#e3141f}
.sb{background:#0a1f55;color:#fff;font:600 30px/1.3 Mont;padding:16px 28px;border-left:14px solid #ffd65a}
.who{color:#ffd65a;font:700 28px Mont;letter-spacing:2px;margin-top:22px}.kp2{display:inline-block;margin-top:16px;background:#e3141f;color:#fff;font:700 28px Mont;padding:12px 26px;border-radius:40px;box-shadow:0 0 0 3px #fff}.nt{color:#c9d4f2;font:500 15px Mont;margin-top:8px;white-space:nowrap}
.tk{position:absolute;left:0;right:0;top:1262px;height:70px;background:#ffd65a;display:flex;align-items:center;overflow:hidden}
.tk b{background:#e3141f;color:#fff;font:700 30px Osw;letter-spacing:2px;height:100%;display:flex;align-items:center;padding:0 22px 0 130px;flex:none}
.tk span{font:700 28px Osw;color:#0a1f55;white-space:nowrap;padding-left:24px;letter-spacing:1px}
.br{position:absolute;right:130px;top:254px;color:#fff;font:700 22px Mont;letter-spacing:3px;text-align:right}.br span{display:block;font-size:15px;opacity:.75;margin-top:4px}"""
    body = f"""<div class="ray"></div><div class="grid"></div><div class="live"><b>BERITA TERGEMPAR</b><span><i></i>LIVE</span></div>
<div class="br">{NAME}<span>PUBLIC GOLD · {PG}</span></div>
<div class="ph"><div class="rec"><i></i>REC</div><div class="bd"><span>20 GRAM EMAS DIJUAL</span><b>RM11,454</b></div></div>
<div class="lt"><div class="tag">TERKINI</div><div class="hd">{t['tajuk']}</div><div class="sb">{t['sub2']}</div>
<div class="who">{t['nama'].upper()} · {t['sumber'].upper()}</div><div class="kp2">📖 Kisah penuh di caption 👇</div><div class="nt">Pengalaman individu. Harga emas berubah setiap hari; prestasi lalu bukan jaminan masa depan.</div></div>
<div class="tk"><b>TERKINI</b><span>{tick}  ◆  {tick}</span></div>"""
    return html(COIN_CSS + css, body, 'tv')


if __name__ == '__main__':
    open(f'{D}/html/berita_akhbar.html', 'w').write(akhbar(T))
    open(f'{D}/html/berita_tv.html', 'w').write(tv(T))
    print('ok')
