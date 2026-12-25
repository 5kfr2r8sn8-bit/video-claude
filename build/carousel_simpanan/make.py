"""Carousel 'Simpanan Wajib Setiap Bulan' (format ikut contoh rujukan, isi ditulis semula untuk Ustazah Ruby).
python3 make.py -> html/NN.html ; node shot.js -> out/NN.jpg (1080x1440)"""
import os, html
D = os.path.dirname(os.path.abspath(__file__)); os.makedirs(D + '/html', exist_ok=True)
NAME = 'Ustazah Ruby'
CSS = """
@font-face{font-family:Inter;src:url(../assets/Inter.ttf);font-weight:100 900}
@font-face{font-family:Mont;src:url(../assets/Montserrat.ttf);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1440px;overflow:hidden}
body{font-family:Inter;color:#1d1d1f;background:#fff;position:relative}
.pill{position:absolute;top:92px;left:50%;transform:translateX(-50%);background:linear-gradient(180deg,#c8202f,#a3121f);color:#fff;
 font-weight:700;font-size:38px;padding:14px 64px;border-radius:12px;box-shadow:0 6px 18px rgba(160,20,30,.25);white-space:nowrap}
.pill b{color:#F6CF6A}
.body{position:absolute;left:96px;right:150px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;padding-top:60px}
h1{font-weight:800;font-size:72px;color:#c21d2c;letter-spacing:-.5px;line-height:1.08;margin-bottom:26px}
h2{font-weight:800;font-size:38px;margin:0 0 22px}
p{font-size:39px;line-height:1.42;margin:0 0 22px}
ul{list-style:none;margin:0 0 24px}
li{font-size:39px;line-height:1.42}
li:before{content:"- "}
.b li,.b{font-weight:800}
.red{color:#c21d2c;font-weight:800;font-size:44px;margin:10px 0 12px}
.note{font-size:27px;color:#6b6b6b;line-height:1.4;margin-top:10px}
.gold{display:inline-block;width:120px;height:6px;border-radius:3px;background:linear-gradient(90deg,#F6CF6A,#c9962a);margin-bottom:28px}
.body{bottom:110px}
.ico{width:150px;height:150px;border-radius:50%;background:#fdecee;display:flex;align-items:center;justify-content:center;font-size:82px;margin-bottom:26px;font-family:"Noto Color Emoji"}
.hl{color:#c21d2c;font-weight:800}
.foot{position:absolute;left:0;right:0;bottom:0;height:100px;background:linear-gradient(90deg,#6e0c16,#9b1422);display:flex;align-items:center;justify-content:space-between;padding:0 60px;color:#fff;font-size:30px;font-weight:600}
.foot b{color:#F6CF6A;font-weight:800}
.num{position:absolute;top:108px;right:64px;font-size:30px;font-weight:700;color:#b9b9b9}
.frow{display:flex;align-items:center;gap:40px;margin-bottom:10px}
.donut{width:290px;height:290px;border-radius:50%;flex:none;background:conic-gradient(#c21d2c 0 50%,#E7B958 50% 80%,#8e9399 80% 100%);display:flex;align-items:center;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.12)}
.donut div{width:160px;height:160px;border-radius:50%;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800;font-size:30px;color:#c21d2c;line-height:1.1}
.donut div small{font-size:20px;color:#888;font-weight:600}
ul.dot li:before{content:"";display:inline-block;width:24px;height:24px;border-radius:50%;margin-right:16px;vertical-align:-2px;background:var(--c)}
.cta{display:inline-block;background:linear-gradient(180deg,#FFE7A0,#F2C14E 60%,#D49B2A);color:#3a1d00;font-weight:800;font-size:30px;padding:18px 32px;border-radius:60px;margin:6px 0 24px;white-space:nowrap;box-shadow:0 8px 22px rgba(0,0,0,.3)}
/* photo slides */
.ph{position:absolute;left:0;right:0;top:0;height:900px;background-size:cover}
.fade{position:absolute;left:0;right:0;top:0;bottom:0;background:linear-gradient(180deg,rgba(110,12,22,0) 0px,rgba(110,12,22,0) 600px,#6e0c16 905px,#6e0c16 100%)}
.cov{position:absolute;left:84px;right:84px;top:930px}
.bar{border-left:10px solid #E7B958;padding-left:34px}
.cov h1{color:#fff;font-size:92px;font-weight:900;letter-spacing:-1px;line-height:1.02;margin:0;font-family:Inter}
.cov h1 em{font-style:normal;color:#F6CF6A}
.line{height:2px;background:rgba(255,255,255,.55);margin:34px 0 20px}
.row{display:flex;justify-content:space-between;font-weight:800;font-size:34px;color:#F6CF6A}
.row span:last-child{color:#fff}
.end{position:absolute;left:84px;right:120px;top:830px;color:#fff}
.end p{font-size:38px;line-height:1.42;margin-bottom:26px}
.end p b{font-weight:800}
.end .y{color:#F6CF6A;font-weight:800}
.end .pen{font-size:25px;color:rgba(255,255,255,.8);line-height:1.45;margin-top:16px}
"""
TOTAL = 10
def page(inner, pill=True, n=None):
    extra = ''
    if pill:
        extra = f'<div class="pill">{NAME}</div><div class="num">{n}/{TOTAL}</div>' \
                f'<div class="foot"><span><b>Ustazah Ruby</b> | PG01862577</span><span>Swipe &gt;</span></div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + extra + inner + '</body></html>'
def ul(items, bold=False, cls=''): return f'<ul class="{"b" if bold else ""} {cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def ico(e): return f'<div class="ico">{e}</div>'
H = lambda t: f'<span class="hl">{t}</span>'
N = lambda t: f'<span style="font-weight:400">{t}</span>'
C = lambda c, t: f'<li style="--c:{c}">{t}</li>'

S = []
S.append(page("""<div class="ph" style="background-image:url(../assets/ruby_emas.jpg);background-size:118% auto;background-position:38% 24%"></div><div class="fade"></div>
<div class="cov"><div class="bar"><h1>SIMPANAN WAJIB<br>SETIAP BULAN<br><em>BERMULA 2027!</em></h1></div>
<div class="line"></div><div class="row"><span>FORMULA 50/30/20</span><span>SWIPE KIRI &gt;</span></div></div>""", pill=False))
S.append(page('<div class="body"><h1>Formula 50/30/20</h1><p>Setiap kali dapat gaji, terus bahagikan:</p>'
  + '<div class="frow"><ul class="b dot" style="margin:0">' + C('#c21d2c', H('50%') + ' Keperluan') + C('#E7B958', H('30%') + ' Kehendak') + C('#8e9399', H('20%') + ' Simpanan')
  + '</ul><div class="donut"><div>RM2,500<small>gaji</small></div></div></div>'
  + '<div class="red">Contoh gaji RM2,500:</div>' + ul(['Keperluan: ' + H('RM1,250'), 'Kehendak: ' + H('RM750'), 'Simpanan: ' + H('RM500')])
  + '<p>Simpanan ni pula dibahagi kepada 3 bahagian.</p></div>', n=2))
S.append(page('<div class="body">' + ico('💰') + '<h1>Bayar Diri Sendiri Dulu</h1><p>Dapat gaji, terus asingkan ' + H('20%') + ' sebelum bayar orang lain.</p>'
  + '<p>' + H('RM500') + ' dipecah kepada 3:</p>' + ul([H('RM200') + ' Dana Kecemasan ' + N('(myASNB)'), H('RM150') + ' Sinking Fund ' + N('(Bank Islam / MAE)'), H('RM150') + ' Jangka Panjang ' + N('(Public Gold)')], True)
  + '<p>Setiap ringgit ada tugas sendiri.</p></div>', n=3))
S.append(page('<div class="body">' + ico('🏥') + '<h1>1. Dana Kecemasan</h1><h2>Simpan di: myASNB</h2>'
  + '<p>Untuk perkara yang tak dijangka akan berlaku.</p><p style="margin-bottom:4px">Contoh:</p>'
  + ul(['Rawatan klinik', 'Kereta rosak', 'Diberhentikan kerja']) + '</div>', n=4))
S.append(page('<div class="body">' + ico('🚗') + '<h1>2. Sinking Fund</h1><h2>Simpan di: Bank Islam / MAE</h2>'
  + '<p>Simpanan jangka pendek untuk perkara yang kita tahu pasti akan berlaku.</p><p style="margin-bottom:4px">Contoh:</p>'
  + ul(['Roadtax kereta', 'Hari perayaan', 'Melancong']) + '</div>', n=5))
S.append(page('<div class="body">' + ico('🕋') + '<h1>3. Simpanan Jangka Panjang</h1><h2>Simpan di: Public Gold / Tabung Haji</h2>'
  + '<p>Untuk matlamat ' + H('2 hingga 3 tahun') + ' ke atas.</p><p style="margin-bottom:4px">Contoh:</p>'
  + ul(['Kahwin', 'Umrah / Haji', 'Rumah']) + '</div>', n=6))
S.append(page('<div class="body">' + ico('⚖️') + '<h1>Duit vs Emas</h1><p style="font-weight:800">Jangka pendek: simpan duit.<br>Jangka panjang: simpan emas.</p>'
  + ul(['ASB: dividen sekitar ' + H('5-6%') + ' setahun', 'Emas: purata kenaikan sekitar ' + H('8-10%') + ' setahun'])
  + '<p>Prestasi lepas bukan jaminan. Tapi duit yang tak dirancang memang takkan membesar.</p></div>', n=7))
S.append(page('<div class="body">' + ico('⏳') + '<h1>Muda Hanya Sekali</h1><p>Sementara masih muda dan bujang, manfaatkan masa, tenaga dan duit yang ada untuk bina kekayaan di hari tua.</p>'
  + '<p style="font-weight:800">Choose wisely.</p><p style="font-weight:800">Susah sekarang, atau ' + H('susah kemudian?') + '</p></div>', n=8))
S.append(page('<div class="body">' + ico('💬') + '<h1>Pesan Mentor Saya</h1>'
  + '<p>\u201cMiskin di usia muda adalah pengalaman.</p><p>Tetapi miskin di usia tua adalah ' + H('penjara kehidupan') + '.\u201d</p>'
  + '<p style="font-weight:800">Mula asingkan simpanan bulan ini.</p></div>', n=9))
S.append(page("""<div class="ph" style="background-image:url(../assets/ruby_dinding.jpg);background-size:1300px auto;background-repeat:no-repeat;background-position:right top;background-color:#6e0c16;height:860px"></div>
<div class="fade" style="background:linear-gradient(180deg,rgba(110,12,22,0) 0,rgba(110,12,22,0) 520px,#6e0c16 700px,#6e0c16 100%)"></div>
<div class="end" style="top:740px"><div class="cta">💬 Komen <b>EMAS</b> untuk mula simpanan jangka panjang</div>
<p><b>Setiap post di sini</b> untuk upgrade cara anda urus duit dan bina aset.</p>
<p>Follow <span class="y">Ustazah Ruby &amp; Cik Wan | PG</span> untuk ilmu emas &amp; kewangan.</p>
<p class="y">Ustazah Ruby | Public Gold PG01862577</p>
<div class="pen">Penafian: Perkongsian ini untuk tujuan pendidikan sahaja dan bukan nasihat kewangan. Sesuaikan dengan situasi kewangan anda sendiri.</div></div>""", pill=False))
for i, h in enumerate(S): open(f'{D}/html/{i:02d}.html', 'w').write(h)
print(len(S), 'slides')
