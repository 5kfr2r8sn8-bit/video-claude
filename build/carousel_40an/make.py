"""Carousel 'Tak Nak Menyesal Menjelang 40-an?' dalam gaya nota (kertas grid, tajuk serif maroon, kad tulisan tangan).
python3 make.py && node shot.js -> out/NN.png (2160x2880)"""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
NAME = 'Ustazah Ruby'
CSS = """
@font-face{font-family:DMS;src:url(../assets/dm-serif-display-latin-400-normal.woff2)}
@font-face{font-family:Kalam;src:url(../assets/kalam-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Kalam;src:url(../assets/kalam-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Mont;src:url(../assets/Montserrat.ttf);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1440px;overflow:hidden}
body{background-color:#f2ede6;background-image:linear-gradient(rgba(150,130,110,.13) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(150,130,110,.13) 1.5px,transparent 1.5px);
 background-size:44px 44px;position:relative;font-family:Kalam}
body:after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,rgba(255,255,255,0) 55%,rgba(120,90,70,.10) 100%);pointer-events:none}
.wrap{position:absolute;left:84px;right:110px;top:120px;bottom:245px;display:flex;flex-direction:column}
h1{font-family:DMS;font-weight:400;color:#6f1420;font-size:104px;line-height:1.0;letter-spacing:-.5px;position:relative;margin-bottom:56px}
h1 em{font-style:normal;color:#c8202f}
h1 .num{color:#c8202f}
.scr{position:absolute;width:120px;height:120px}
.card{background:#fbf9f5;border-radius:12px;box-shadow:0 18px 40px rgba(80,50,30,.18),0 2px 6px rgba(80,50,30,.08);
 padding:54px 56px 70px;transform:rotate(-.7deg);position:relative;color:#1f1a17;margin-left:-8px}
.card p{font-size:var(--fs);line-height:1.38;margin-bottom:.55em}
.card p:last-child{margin-bottom:0}
.card ul{list-style:none;margin:0 0 .55em}
.card li{font-size:var(--fs);line-height:1.35;padding-left:1.0em;text-indent:-1.0em;margin-bottom:.12em}
.card li:before{content:"•  ";color:#c8202f;font-weight:700}
.card b{font-weight:700;color:#6f1420}
.card .arr{position:absolute;right:52px;bottom:26px;width:64px;height:34px}
.auth{position:absolute;left:84px;bottom:92px;display:flex;align-items:center;gap:22px;font-family:Mont;font-weight:600;font-size:36px;color:#7a1a26}
.auth:before{content:"";width:110px;height:3px;background:#7a1a26}
.pol{background:#fdfcf9;padding:26px 26px 96px;border-radius:6px;box-shadow:0 22px 46px rgba(80,50,30,.22),0 2px 6px rgba(80,50,30,.1);transform:rotate(1.4deg);position:relative;align-self:center;width:880px;flex:1;min-height:0;display:flex}
.pol .img{flex:1;background-size:cover;border-radius:3px}
.pol .arr{position:absolute;right:46px;bottom:28px;width:72px;height:38px}
.circ{position:absolute;right:80px;bottom:66px;width:96px;height:96px}
"""
ARR = '<svg class="arr" viewBox="0 0 64 34"><path d="M2 17 H58 M44 4 L60 17 L44 30" fill="none" stroke="#8a1a26" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CIRC = '<svg class="circ" viewBox="0 0 96 96"><path d="M86 52 A38 38 0 1 1 70 18" fill="none" stroke="#c8202f" stroke-width="4" stroke-linecap="round"/><path d="M28 50 H66 M54 38 L68 50 L54 62" fill="none" stroke="#c8202f" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SCR = '<svg class="scr" style="{pos}" viewBox="0 0 120 120"><g fill="none" stroke="#d1202f" stroke-width="7" stroke-linecap="round"><path d="M100 14 L30 60"/><path d="M24 64 L108 70"/><path d="M34 74 L90 104"/></g></svg>'

def md(t):  # *x* -> em, **x** -> b
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t); return re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
def card(blocks, arrow=True):
    out = []
    for b in blocks:
        if isinstance(b, list): out.append('<ul>' + ''.join(f'<li>{md(x)}</li>' for x in b) + '</ul>')
        else: out.append(f'<p>{md(b)}</p>')
    return '<div class="card" id="card">' + ''.join(out) + (ARR if arrow else '') + '</div>'
def page(title, blocks, scr='right:-30px;top:-34px', last=False, fs=46):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="--fs:{fs}px">'
            f'<div class="wrap"><h1 id="h">{md(title)}{SCR.format(pos=scr) if scr else ""}</h1>{card(blocks, not last)}</div>'
            f'<div class="auth">{NAME}</div>{"" if last else CIRC}'
            """<script>(function(){const c=document.getElementById('card'),w=document.querySelector('.wrap');let fs=parseFloat(getComputedStyle(document.body).getPropertyValue('--fs'));
            const lim=()=>w.getBoundingClientRect().bottom;while(c.getBoundingClientRect().bottom>lim()&&fs>26){fs-=1;document.body.style.setProperty('--fs',fs+'px');}
            document.title='fs='+fs;})();</script></body></html>""")

def photo(title, img, pos='50% 50%', scr='right:0px;top:-40px', size='cover', h=None):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="wrap"><h1 style="font-size:92px;margin-bottom:60px">{md(title)}{SCR.format(pos=scr) if scr else ""}</h1>'
            f'<div class="pol" style="{f"flex:none;height:{h}px" if h else ""}"><div class="img" style="background-image:url(../assets/{img});background-position:{pos};background-size:{size}"></div>{ARR}</div></div>'
            f'<div class="auth">{NAME}</div>{CIRC}</body></html>')

S = [
 page('<span style="font-size:118px;line-height:1.0">Tak nak<br>menyesal<br>menjelang <em style="white-space:nowrap">40‑an?</em></span>',
      ['5 perkara yang saya harap seseorang beritahu saya ketika umur 20-an.',
       'Kesihatan. Kewangan. Hubungan. Makanan. Hobi.'], scr="left:440px;top:-14px", fs=56),
 page('<span class="num">1.</span> Kesihatan',
      ['Pergi gym atau bersukan bukan semata-mata nak nampak fit. **Bina kekuatan. Bina otot.**',
       'Jaga tubuh sebelum tubuh mula menuntut perhatian kita. Selepas umur 30 tahun, otot akan mula melemah dari semasa ke semasa.',
       'Bila dah masuk 70-an, perkara yang nampak mudah hari ini, seperti membuka botol air atau bangun dari kerusi, mungkin tidak lagi semudah sekarang.',
       'Jangan tunggu badan mula lemah baru nak mula jaga kesihatan. **Bina tubuh yang kuat ketika masih muda.**'], scr='left:560px;top:-36px'),
 photo('Bina tubuh yang kuat ketika <em>masih muda.</em>', 'gym.jpg', '58% 50%', scr=None, h=640),
 page('<span class="num">2.</span> Kewangan',
      [['Belajar tentang aliran tunai (cashflow).', 'Faham tentang hutang: hutang baik vs hutang jahat.', 'Belajar tentang pelaburan.',
        'Bina lebih daripada satu sumber pendapatan, ini sangat penting pada zaman ekonomi yang sekarang.', 'Belajar mengurus duit, bukan sekadar cari duit.',
        'Fokus bina aset bukannya liabiliti. Contohnya **emas** atau hartanah.'],
       'Sebab kewangan yang baik bukan tentang menjadi kaya semata-mata. **Ia tentang mempunyai kebebasan untuk memilih bagaimana kita mahu menjalani kehidupan.**'], scr='left:610px;top:-36px'),
 photo('Fokus bina <em>aset</em>, bukannya liabiliti.', 'emas.jpg', '50% 55%', scr=None),
 page('<span class="num">3.</span> Hubungan',
      ['Fokus jaga 2 hubungan: **hubungan dengan Allah & hubungan sesama manusia.**',
       ['Jaga hubungan dengan Allah: ini adalah asas kepada segala-galanya.', 'Luangkan masa berkualiti dengan orang yang penting: keluarga, pasangan dan anak-anak.',
        'Bina networking dengan orang yang boleh meningkatkan kemahiran dan kerjaya kita.',
        'Kelilingi diri dengan kawan yang mendorong kita menjadi versi diri yang lebih baik. Persekitaran kita banyak membentuk tabiat, cara fikir dan masa depan kita.'],
       '**Jadi, pilih circle dengan bijak.**'], scr='left:590px;top:-36px'),
 photo('Jaga hubungan dengan Allah: <em>asas kepada segala‑galanya.</em>', 'kaabah.jpg', '50% 46%', scr=None),
 page('<span class="num">4.</span> Makanan',
      ['Dulu saya tak berapa faham tentang ‘kesan’ dari apa yang kita makan.',
       'Tak tahu pun sangat tentang ‘cut sugar’, pengambilan protein atau nutrien lain.',
       'Perlahan saya mula belajar supaya lebih mudah saya kawal apa yang masuk dalam badan.',
       'Sebab akhirnya, **apa yang kita makan akan mempengaruhi tenaga, emosi dan kesihatan kita untuk jangka panjang.**'], scr='left:580px;top:-36px', fs=48),
 photo('Apa yang kita makan mempengaruhi <em>tenaga & emosi.</em>', 'makanan.jpg', '40% 60%', scr=None),
 page('<span class="num">5.</span> Hobi',
      ['Buat sesuatu yang tak semestinya ada kaitan dengan kerja. Membaca, melukis, memasak, berkebun, fotografi, berkuda atau berenang.',
       'Atau apa sahaja yang membuat kita bahagia tanpa perlu sentiasa berfikir, “Benda ni produktif ke tak?”',
       'Tak semua perkara dalam hidup perlu menghasilkan duit atau pencapaian. Ada perkara yang kita lakukan hanya kerana ia membuat kita bahagia.',
       'Kalau susah nak mula, cuba sertai mana-mana kelab yang membawa kepada kebaikan, ajak kawan atau hadir ke acara yang menarik.',
       '**Hidup bukan tentang kerja sahaja.**'], scr='left:420px;top:-36px'),
 photo('Hidup bukan tentang <em>kerja sahaja.</em>', 'membaca.jpg', '50% 50%', scr=None, size='150%'),
 page('Nampak macam <em>simple</em>, kan?',
      ['Kesihatan. Kewangan. Hubungan. Makanan. Hobi.',
       'Tapi persoalannya... **Adakah kita betul-betul melaburkan masa dan tenaga untuk kelima-lima perkara ini?**',
       'Sebab kita selalu sibuk bekerja, sampai terlupa untuk membina diri dan kehidupan yang kita sebenarnya mahu.',
       'Jadi, yang mana satu yang anda sedang usahakan sekarang? **Share pendapat anda di komen.**'], scr='right:10px;top:-40px', fs=48),
 page('Nak upgrade kewangan & bina <em>aset emas?</em>',
      ['Bagi yang nak upgrade kewangan & bina aset emas untuk masa depan, **komen EMAS** atau rujuk pinned video saya di profile, untuk saya bantu sebaiknya.',
       'Jemput follow **Ustazah Ruby & Cik Wan | PG**',
       '**Ustazah Ruby | Public Gold PG01862577**'], scr='right:-10px;top:-40px', last=True, fs=50),
]
PAL = {'asal': ('#6f1420', '#c8202f'), 'emas': ('#3b2a1e', '#b8862b'), 'zamrud': ('#0f4d3f', '#c39124'),
       'plum': ('#5a2340', '#cf5f8a'), 'navy': ('#1d2f55', '#c39124')}
pal = os.environ.get('PAL', 'zamrud'); HD, AC = PAL[pal]
def recolor(h):
    for c in ('#6f1420', '#7a1a26', '#8a1a26'): h = h.replace(c, HD)
    for c in ('#c8202f', '#d1202f'): h = h.replace(c, AC)
    return h
only = os.environ.get('ONLY')
for i, h in enumerate(S):
    if only is None or str(i) in only.split(','): open(f'{D}/html/{i:02d}.html', 'w').write(recolor(h))
print(len(S), 'slides')
