"""Testimoni gaya resit (photo mode). Guna: python3 testimoni.py"""
import os
from make import D, NAME, PG, zigzag, barcode, html

CSS = """body{background:radial-gradient(circle at 50% 38%,#3d3733,#121010 75%)}
.r{position:absolute;left:190px;top:170px;width:700px;height:1110px;transform:rotate(-2deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))}
.zt,.zb{display:block;line-height:0}.p{background:#f8f6f0;padding:34px 56px 30px;height:1082px;display:flex;flex-direction:column;font-family:Mono;color:#1d1b19}
.c{text-align:center}.h1{font-weight:700;font-size:28px;letter-spacing:4px}.sm{font-size:19px;letter-spacing:2px;color:#555}
.dl{border-top:3px dashed #9a958c;margin:16px 0}.row{display:flex;justify-content:space-between;gap:20px;font-size:21px;letter-spacing:1px;margin:5px 0}
.row b{font-weight:700;text-align:right}.qb{flex:1;min-height:0;display:flex;align-items:center}
.q{font-weight:700;font-size:48px;line-height:1.3;letter-spacing:-.5px}
.hl{color:#c62a2a;text-decoration:underline;text-decoration-thickness:5px;text-underline-offset:8px}
.big{font-weight:700;font-size:30px}.ft{font-size:16px;color:#777;letter-spacing:1px;margin-top:8px}
.stamp{position:absolute;right:40px;bottom:120px;transform:rotate(-12deg);border:5px solid rgba(198,42,42,.8);color:rgba(198,42,42,.85);
font:700 30px Mono;letter-spacing:4px;padding:8px 20px;border-radius:8px;background:rgba(248,246,240,.92);box-shadow:inset 0 0 0 3px #f8f6f0,inset 0 0 0 6px rgba(198,42,42,.6)}"""


def slide(t):
    rows = ''.join(f'<div class="row"><span>{k}</span><b>{v}</b></div>' for k, v in t['rows'])
    out = ''.join(f'<div class="row{" big" if i == len(t["out"]) - 1 else ""}"><span>{k}</span><b>{v}</b></div>' for i, (k, v) in enumerate(t['out']))
    body = f"""<div class="r"><span class="zt">{zigzag()}</span><div class="p">
<div class="c h1">★ RESIT PENYIMPAN EMAS ★</div><div class="c sm" style="margin-top:8px">{t['sumber']}</div>
<div class="dl"></div>{rows}<div class="dl"></div>
<div class="qb" data-box><div class="q" data-fit>“{t['quote']}”</div></div>
<div class="dl"></div>{out}<div class="dl"></div>
<div class="c">{barcode(t['seed'])}</div><div class="c sm" style="margin-top:8px">{NAME} · PUBLIC GOLD · {PG}</div>
<div class="c ft">Pengalaman individu. Hasil setiap orang berbeza.</div>
</div><span class="zb">{zigzag(top=False)}</span><div class="stamp">{t['stamp']}</div></div>"""
    return html(CSS, body, 'testimoni')


T = [dict(sumber='TESTIMONI TEAM G100', seed=7, stamp='TERCAPAI ✓',
          rows=[('NAMA', 'PN CHEIRLEY JIWON'), ('TEMPOH BEKERJA', '3 TAHUN'), ('CARA', 'MENABUNG SEDIKIT DEMI SEDIKIT')],
          quote='Jual 20 gram emas untuk bayar <span class="hl">deposit kereta Myvi.</span>',
          out=[('SIMPANAN', '20 GRAM EMAS'), ('DIGUNAKAN UNTUK', 'DEPOSIT MYVI'), ('STATUS', 'IMPIAN TERCAPAI')])]

if __name__ == '__main__':
    for i, t in enumerate(T):
        open(f'{D}/html/testi_{i + 1:02d}.html', 'w').write(slide(t))
    print(len(T), 'slides')
