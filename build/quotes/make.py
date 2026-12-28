"""Slaid kata-kata (quote) Ustazah Ruby: 4 gaya. Guna: STYLE=resit|wang|neon|majalah python3 make.py"""
import math, os, random, re

D = os.path.dirname(os.path.abspath(__file__))
NAME, PG = 'USTAZAH RUBY', 'PG01862577'

QUOTES = [
    ('Do not save what is left after spending, but spend what is left [[after saving.]]', 'Warren Buffett'),
    ("The goal isn't more money. The goal is living life on your [[own terms.]]", 'Chris Brogan'),
    ('A wise person should have money in their [[head]], but not in their {{heart.}}', 'Jonathan Swift'),
    ('Beware of {{little}} expenses. A small leak will sink a [[great]] ship.', 'Benjamin Franklin'),
    ("Too many people spend money they earned… to buy things they {{don't want}}… to impress people they {{don't like.}}", 'Will Rogers'),
]

FONTS = ''.join(f"@font-face{{font-family:'{n}';src:url(../assets/{f});font-weight:{w};font-style:{s}}}" for n, f, w, s in [
    ('Mono', 'space-mono-latin-400-normal.woff2', 400, 'normal'), ('Mono', 'space-mono-latin-700-normal.woff2', 700, 'normal'),
    ('Play', 'playfair-display-latin-700-normal.woff2', 700, 'normal'), ('Play', 'playfair-display-latin-800-normal.woff2', 800, 'normal'),
    ('Play', 'playfair-display-latin-700-italic.woff2', 700, 'italic'), ('Cinzel', 'cinzel-latin-700-normal.woff2', 700, 'normal'),
    ('DMS', 'dm-serif-display-latin-400-normal.woff2', 400, 'normal'), ('Mont', 'Montserrat.ttf', '100 900', 'normal'),
    ('Osw', 'oswald-latin-700-normal.woff2', 700, 'normal'), ('Kalam', 'kalam-latin-700-normal.woff2', 700, 'normal')])

BASE = FONTS + "*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1440px;overflow:hidden;position:relative}"

FIT = """<script>document.fonts.ready.then(()=>{document.querySelectorAll('[data-fit]').forEach(q=>{
const box=q.closest('[data-box]');let fs=parseFloat(getComputedStyle(q).fontSize);
while(box.scrollHeight>box.clientHeight+1&&fs>24){fs-=1;q.style.fontSize=fs+'px'}})})</script>"""


def fmt(q):
    q = q.replace("'", '’')
    q = re.sub(r'\[\[(.+?)\]\]', r'<span class="hl">\1</span>', q)
    return re.sub(r'\{\{(.+?)\}\}', r'<span class="hl2">\1</span>', q)


def html(css, body, title):
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{BASE}{css}</style></head><body>{body}{FIT}</body></html>'


# ---------- A. RESIT ----------
def zigzag(w=700, t=26, h=14, top=True):
    pts = [(0, h if top else 0)]
    for i in range(0, w + t, t):
        pts += [(i + t / 2, 0 if top else h), (min(i + t, w), h if top else 0)]
    pts += [(w, h if top else 0)]
    pts += [(w, h), (0, h)] if top else [(w, 0), (0, 0)]
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"><polygon fill="#f8f6f0" points="{" ".join(f"{x},{y}" for x, y in pts)}"/></svg>'


def barcode(seed):
    r, x, s = random.Random(seed), 0, ''
    while x < 470:
        w = r.choice([2, 2, 3, 4, 6]); s += f'<rect x="{x}" width="{w}" height="78"/>'; x += w + r.choice([2, 3, 4])
    return f'<svg width="470" height="78" fill="#1d1b19">{s}</svg>'


def resit(q, a, i, n):
    css = """body{background:radial-gradient(circle at 50% 38%,#3d3733,#121010 75%)}
.r{position:absolute;left:190px;top:170px;width:700px;height:1110px;transform:rotate(-2deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))}
.zt,.zb{display:block;line-height:0}.p{background:#f8f6f0;padding:34px 56px 30px;height:1082px;display:flex;flex-direction:column;font-family:Mono;color:#1d1b19}
.c{text-align:center}.h1{font-weight:700;font-size:30px;letter-spacing:5px}.sm{font-size:20px;letter-spacing:2px;color:#555}
.dl{border-top:3px dashed #9a958c;margin:22px 0}.row{display:flex;justify-content:space-between;font-size:21px;letter-spacing:1px;margin:5px 0}
.row b{font-weight:700}.qb{flex:1;min-height:0;display:flex;align-items:center}
.q{font-weight:700;font-size:50px;line-height:1.34;letter-spacing:-.5px}
.hl,.hl2{color:#c62a2a;text-decoration:underline;text-decoration-thickness:5px;text-underline-offset:8px}
.stamp{position:absolute;right:40px;bottom:96px;transform:rotate(-13deg);border:5px solid rgba(198,42,42,.8);color:rgba(198,42,42,.85);
font:700 30px Mono;letter-spacing:4px;padding:8px 20px;border-radius:8px;background:rgba(248,246,240,.92);box-shadow:inset 0 0 0 3px #f8f6f0,inset 0 0 0 6px rgba(198,42,42,.6)}
.pg{position:absolute;right:120px;bottom:70px;font:700 22px Mono;color:#8d877f;letter-spacing:3px}"""
    body = f"""<div class="r"><span class="zt">{zigzag()}</span><div class="p">
<div class="c h1">★ NOTA KEWANGAN ★</div><div class="c sm" style="margin-top:8px">{NAME} · PUBLIC GOLD</div><div class="c sm">No. {PG}</div>
<div class="dl"></div><div class="row"><span>ITEM: NASIHAT HARI INI</span><span>QTY 1</span></div><div class="dl"></div>
<div class="qb" data-box><div class="q" data-fit>“{fmt(q)}”</div></div>
<div class="dl"></div><div class="row"><span>OLEH</span><b>{a.upper()}</b></div><div class="row"><span>HARGA</span><b>PERCUMA</b></div>
<div class="row"><span>NILAI</span><b>SEUMUR HIDUP</b></div><div class="dl"></div>
<div class="c">{barcode(i)}</div><div class="c sm" style="margin-top:10px">TERIMA KASIH ♡</div>
</div><span class="zb">{zigzag(top=False)}</span><div class="stamp">DISAHKAN ✓</div></div><div class="pg">{i + 1:02d}/{n:02d}</div>"""
    return html(css, body, 'resit')


def resit_cover():
    css = """body{background:radial-gradient(circle at 50% 38%,#3d3733,#121010 75%)}
.r{position:absolute;left:190px;top:170px;width:700px;height:1110px;transform:rotate(-2deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))}
.zt,.zb{display:block;line-height:0}.p{background:#f8f6f0;padding:34px 56px 30px;height:1082px;display:flex;flex-direction:column;font-family:Mono;color:#1d1b19}
.c{text-align:center}.h1{font-weight:700;font-size:30px;letter-spacing:5px}.sm{font-size:20px;letter-spacing:2px;color:#555}
.dl{border-top:3px dashed #9a958c;margin:16px 0}.row{display:flex;justify-content:space-between;font-size:23px;letter-spacing:1px;margin:4px 0}
.row b{font-weight:700}.t{font-weight:700;font-size:64px;line-height:1.12;letter-spacing:-1px}.t .n{font-size:130px;line-height:.9;display:block;color:#c62a2a}
.hl{color:#c62a2a;text-decoration:underline;text-decoration-thickness:6px;text-underline-offset:9px}.st{font-size:28px;margin-top:14px;color:#444}
.tot{font-weight:700;font-size:28px}.sw{font:700 26px Mono;letter-spacing:3px;margin-top:6px}
.stamp{position:absolute;right:70px;top:270px;transform:rotate(10deg);border:5px solid rgba(198,42,42,.8);color:rgba(198,42,42,.85);
font:700 28px Mono;letter-spacing:4px;padding:8px 18px;border-radius:8px;background:rgba(248,246,240,.92);box-shadow:inset 0 0 0 3px #f8f6f0,inset 0 0 0 6px rgba(198,42,42,.6)}"""
    rows = ''.join(f'<div class="row"><span>{i + 1:02d} {a.upper()}</span><b>✓</b></div>' for i, (_, a) in enumerate(QUOTES))
    body = f"""<div class="r"><span class="zt">{zigzag()}</span><div class="p">
<div class="c h1">★ NOTA KEWANGAN ★</div><div class="c sm" style="margin-top:8px">{NAME} · PUBLIC GOLD</div><div class="c sm">No. {PG}</div>
<div class="dl"></div><div class="t"><span class="n">5</span>NASIHAT <span class="hl">KEWANGAN</span></div><div class="st">dari tokoh-tokoh dunia</div>
<div class="dl"></div>{rows}<div class="dl"></div>
<div class="row tot"><span>JUMLAH</span><span>5 NASIHAT</span></div><div class="row"><span>HARGA</span><b>PERCUMA</b></div>
<div class="dl"></div><div class="c">{barcode(99)}</div><div class="c sw">SWIPE UNTUK BACA →</div>
</div><span class="zb">{zigzag(top=False)}</span><div class="stamp">WAJIB BACA</div></div>"""
    return html(css, body, 'resit_cover')


# ---------- B. WANG KERTAS (guilloche) ----------
def guilloche(cx=540, cy=720):
    p = ''
    for k in range(36):
        ph = k * 2 * math.pi / 36
        pts = []
        for j in range(721):
            t = j * 2 * math.pi / 720
            r = 430 + 70 * math.sin(14 * t + ph) + 30 * math.sin(5 * t - ph)
            pts.append(f'{cx + r * math.cos(t):.1f},{cy + r * math.sin(t):.1f}')
        p += f'<polyline points="{" ".join(pts)}"/>'
    for k in range(24):
        ph = k * 2 * math.pi / 24
        pts = []
        for j in range(721):
            t = j * 2 * math.pi / 720
            r = 760 + 50 * math.sin(22 * t + ph)
            pts.append(f'{cx + r * math.cos(t):.1f},{cy + r * math.sin(t):.1f}')
        p += f'<polyline points="{" ".join(pts)}"/>'
    return f'<svg class="g" width="1080" height="1440" fill="none" stroke="#c9a24a" stroke-width="1">{p}</svg>'


def wang(q, a, i, n):
    micro = ('USTAZAH RUBY • SIMPAN EMAS • ' * 12)
    css = """body{background:radial-gradient(circle at 50% 45%,#12392f,#061612 80%)}.g{position:absolute;inset:0;opacity:.2}
.fr{position:absolute;inset:46px;border:2px solid rgba(201,162,74,.75)}.fr2{position:absolute;inset:60px;border:1px solid rgba(201,162,74,.5)}
.mt{position:absolute;left:70px;right:70px;font:600 12px Mont;letter-spacing:3px;color:rgba(201,162,74,.6);white-space:nowrap;overflow:hidden;text-align:center}
.no{position:absolute;top:250px;left:150px;font:700 22px Mono;color:#c9a24a;letter-spacing:3px}
.qm{position:absolute;left:130px;top:250px;font:800 300px/1 Play;color:#c9a24a;opacity:.9}
.qb{position:absolute;left:150px;width:790px;top:470px;height:560px;display:flex;align-items:center}
.q{font:700 70px/1.22 Play;color:#fbf7ee;text-shadow:0 3px 14px rgba(0,0,0,.45)}
.hl{color:#e9c46a;text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:10px}
.hl2{color:#f08a6e;text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:10px}
.au{position:absolute;right:140px;top:1060px;font:700 34px Cinzel;color:#c9a24a;letter-spacing:4px}
.seal{position:absolute;left:50%;transform:translateX(-50%);top:1170px;text-align:center;color:#c9a24a}
.seal b{display:block;font:700 28px Cinzel;letter-spacing:6px}.seal span{font:500 17px Mont;letter-spacing:3px;opacity:.8}
.pg{position:absolute;right:150px;top:252px;font:700 22px Mono;color:#c9a24a;letter-spacing:3px}"""
    body = f"""{guilloche()}<div class="fr"></div><div class="fr2"></div><div class="mt" style="top:66px">{micro}</div><div class="mt" style="bottom:66px">{micro}</div>
<div class="qm">“</div><div class="pg">{i + 1:02d}/{n:02d}</div><div class="qb" data-box><div class="q" data-fit>{fmt(q)}</div></div>
<div class="au">— {a.upper()}</div><div class="seal"><b>{NAME}</b><span>PUBLIC GOLD · {PG}</span></div>"""
    return html(css, body, 'wang')


# ---------- C. MIHRAB ----------
STAR = """<svg width="0" height="0" style="position:absolute"><defs><pattern id="st" width="120" height="120" patternUnits="userSpaceOnUse">
<g fill="none" stroke="#c39124" stroke-width="1.4"><rect x="35" y="35" width="50" height="50"/><rect x="35" y="35" width="50" height="50" transform="rotate(45 60 60)"/>
<path d="M0 60h25M95 60h25M60 0v25M60 95v25"/><circle cx="0" cy="0" r="12"/><circle cx="120" cy="0" r="12"/><circle cx="0" cy="120" r="12"/><circle cx="120" cy="120" r="12"/></g>
</pattern></defs></svg><svg class="pat" width="1080" height="1440"><rect width="1080" height="1440" fill="url(#st)"/></svg>"""


def mihrab(q, a, i, n):
    css = """body{background:radial-gradient(circle at 50% 40%,#13604e,#0a3329 85%)}.pat{position:absolute;inset:0;opacity:.17}
.arch{position:absolute;left:150px;top:190px;width:780px;height:1060px;background:#f6efe0;border-radius:390px 390px 26px 26px;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.arch:before{content:'';position:absolute;inset:16px;border:3px solid #c39124;border-radius:374px 374px 16px 16px}
.arch:after{content:'';position:absolute;inset:26px;border:1px solid #c39124;border-radius:364px 364px 10px 10px}
.in{position:absolute;left:80px;right:80px;top:150px;bottom:70px;display:flex;flex-direction:column;align-items:center;text-align:center;z-index:2}
.orn{font-size:46px;color:#c39124;line-height:1}.tag{font:700 22px Cinzel;letter-spacing:6px;color:#b8862b;margin:14px 0 0}
.qb{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}
.q{font:700 62px/1.28 Play;color:#0f3d33}
.hl{color:#a6761c;text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:9px}
.hl2{color:#b23a3a;text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:9px}
.au{font:700 30px Cinzel;letter-spacing:4px;color:#0f4d3f}.ln{width:120px;height:2px;background:#c39124;margin:22px auto}
.br{position:absolute;left:0;right:0;top:1272px;text-align:center;color:#e3c27a}.br b{font:700 26px Cinzel;letter-spacing:6px}
.br span{display:block;font:500 16px Mont;letter-spacing:3px;opacity:.85;margin-top:4px}
.pg{font:700 20px Mono;color:#b8862b;letter-spacing:3px;margin-top:10px}"""
    body = f"""{STAR}<div class="arch"><div class="in"><div class="orn">✦</div><div class="tag">KATA-KATA HIKMAH</div>
<div class="qb" data-box><div class="q" data-fit>“{fmt(q)}”</div></div><div class="ln"></div><div class="au">{a.upper()}</div><div class="pg">{i + 1:02d}/{n:02d}</div></div></div>
<div class="br"><b>{NAME}</b><span>PUBLIC GOLD · {PG}</span></div>"""
    return html(css, body, 'mihrab')


# ---------- C. NEON ----------
BRICK = """<svg class="brk" width="1080" height="1440"><defs><pattern id="bk" width="140" height="120" patternUnits="userSpaceOnUse">
<rect width="140" height="120" fill="#141015"/><g fill="#2b2027"><rect x="3" y="3" width="134" height="54" rx="3"/><rect x="-67" y="63" width="134" height="54" rx="3"/><rect x="73" y="63" width="134" height="54" rx="3"/></g>
</pattern></defs><rect width="1080" height="1440" fill="url(#bk)"/></svg>"""


def neon(q, a, i, n):
    css = """body{background:#0e0b0f}.brk{position:absolute;inset:0}
.vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 46%,rgba(255,60,150,.16),rgba(8,6,10,.55) 55%,rgba(5,4,6,.92) 100%)}
.box{position:absolute;left:130px;top:300px;width:820px;height:820px;border:5px solid #ffd9ec;border-radius:36px;
box-shadow:0 0 8px #fff,0 0 22px #ff3d9a,0 0 50px #ff3d9a,inset 0 0 22px #ff3d9a}
.qb{position:absolute;left:190px;top:350px;width:700px;height:620px;display:flex;align-items:center;justify-content:center;text-align:center}
.q{font:700 72px/1.18 Osw;color:#fff;text-transform:uppercase;letter-spacing:1px;text-shadow:0 0 4px #fff,0 0 14px #ff4fa3,0 0 34px #ff2d8a,0 0 70px #ff2d8a}
.hl{color:#fff6d6;text-shadow:0 0 4px #fff,0 0 14px #ffc93c,0 0 34px #ffb300,0 0 70px #ffb300}
.hl2{color:#e6fbff;text-shadow:0 0 4px #fff,0 0 14px #3de2ff,0 0 34px #00c3ff,0 0 70px #00c3ff}
.au{position:absolute;left:0;right:0;top:995px;text-align:center;font:700 50px Kalam;color:#fff6d6;text-shadow:0 0 4px #fff,0 0 14px #ffc93c,0 0 34px #ffb300}
.br{position:absolute;left:0;right:0;top:1190px;text-align:center;font:600 24px Mont;letter-spacing:8px;color:#fff;text-shadow:0 0 10px #ff3d9a}
.br span{display:block;font-size:16px;letter-spacing:4px;margin-top:8px;opacity:.8}
.pg{position:absolute;right:150px;top:250px;font:700 22px Mono;color:#ffd9ec;letter-spacing:3px;text-shadow:0 0 10px #ff3d9a}"""
    body = f"""{BRICK}<div class="vg"></div><div class="box"></div><div class="pg">{i + 1:02d}/{n:02d}</div>
<div class="qb" data-box><div class="q" data-fit>{fmt(q)}</div></div><div class="au">~ {a} ~</div>
<div class="br">{NAME}<span>PUBLIC GOLD · {PG}</span></div>"""
    return html(css, body, 'neon')


# ---------- D. MAJALAH ----------
def majalah(q, a, i, n):
    css = """body{background:#f2ebdf;background-image:radial-gradient(rgba(120,90,60,.06) 1px,transparent 1px);background-size:6px 6px}
.top{position:absolute;left:130px;right:130px;top:240px;display:flex;justify-content:space-between;font:600 20px Mont;letter-spacing:4px;color:#6f1420;border-bottom:2px solid #1a1a1a;padding-bottom:14px}
.qm{position:absolute;left:110px;top:250px;font:400 460px/1 DMS;color:#c8202f}
.qb{position:absolute;left:140px;width:800px;top:560px;height:500px;display:flex;align-items:flex-start}
.q{font:800 70px/1.14 Play;color:#161616;letter-spacing:-.5px}
.hl,.hl2{background:linear-gradient(104deg,transparent 1%,#f5c84c 3%,#f5c84c 96%,transparent 99%) 0 72%/100% 46% no-repeat;-webkit-box-decoration-break:clone;padding:0 6px;margin:0 -4px}
.hl2{background-image:linear-gradient(104deg,transparent 1%,#f4a3a0 3%,#f4a3a0 96%,transparent 99%)}
.au{position:absolute;left:140px;top:1110px;display:flex;align-items:center;gap:22px;font:italic 700 40px Play;color:#c8202f}
.au i{display:block;width:90px;height:3px;background:#c8202f}
.bot{position:absolute;left:130px;right:130px;top:1255px;display:flex;justify-content:space-between;align-items:flex-end;border-top:2px solid #1a1a1a;padding-top:14px;font:600 18px Mont;letter-spacing:3px;color:#444}
.bot b{font:400 44px/1 DMS;color:#161616;letter-spacing:0}"""
    body = f"""<div class="top"><span>ISU {i + 1:02d} — KEWANGAN</span><span>{NAME}</span></div><div class="qm">“</div>
<div class="qb" data-box><div class="q" data-fit>{fmt(q)}</div></div><div class="au"><i></i>{a}</div>
<div class="bot"><span>PUBLIC GOLD · {PG}</span><b>{i + 1:02d}/{n:02d}</b></div>"""
    return html(css, body, 'majalah')


STYLES = {'resit': resit, 'wang': wang, 'mihrab': mihrab, 'neon': neon, 'majalah': majalah}

if __name__ == '__main__':
    os.makedirs(f'{D}/html', exist_ok=True)
    styles = os.environ.get('STYLE', 'resit,wang,neon,majalah').split(',')
    idx = [int(x) for x in os.environ.get('ONLY', ','.join(map(str, range(len(QUOTES))))).split(',')]
    for s in styles:
        for i in idx:
            q, a = QUOTES[i]
            open(f'{D}/html/{s}_{i:02d}.html', 'w').write(STYLES[s](q, a, i, len(QUOTES)))
    if os.environ.get('COVER'): open(f'{D}/html/resit_cover.html', 'w').write(resit_cover())
    print(len(styles) * len(idx), 'slides')
