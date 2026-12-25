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
def page(inner, pill=True):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + \
        (f'<div class="pill">{NAME}</div>' if pill else '') + inner + '</body></html>'
def ul(items, bold=False): return f'<ul class="{"b" if bold else ""}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

S = []
S.append(page("""<div class="ph" style="background-image:url(../assets/ruby_emas.jpg);background-size:118% auto;background-position:38% 24%"></div><div class="fade"></div>
<div class="cov"><div class="bar"><h1>SIMPANAN WAJIB<br>SETIAP BULAN<br><em>MULAKAN 2027!</em></h1></div>
<div class="line"></div><div class="row"><span>FORMULA 50/30/20</span><span>SWIPE KIRI &gt;</span></div></div>""", pill=False))
S.append(page('<div class="body"><h1>Formula 50/30/20</h1><p>Setiap kali dapat gaji, terus bahagikan:</p>'
  + ul(['50% Keperluan', '30% Kehendak', '20% Simpanan'], True)
  + '<div class="red">Contoh gaji RM2,500:</div>' + ul(['Keperluan: RM1,250', 'Kehendak: RM750', 'Simpanan: RM500'])
  + '<p>Simpanan ni pula dibahagi kepada 3 bahagian.</p></div>'))
S.append(page('<div class="body"><h1>Bayar Diri Sendiri Dulu</h1><p>Dapat gaji, terus asingkan 20% sebelum belanja yang lain.</p>'
  + '<p>RM500 dipecah kepada 3:</p>' + ul(['RM200 Dana Kecemasan', 'RM150 Sinking Fund', 'RM150 Simpanan Jangka Panjang'], True)
  + '<p>Setiap ringgit ada tugas sendiri.</p></div>'))
S.append(page('<div class="body"><h1>1. Dana Kecemasan</h1><h2>Simpan di: akaun simpanan yang mudah dikeluarkan</h2>'
  + '<p>Untuk perkara yang tak dijangka akan berlaku.</p><p style="margin-bottom:4px">Contoh:</p>'
  + ul(['Rawatan klinik', 'Kereta rosak', 'Hilang punca pendapatan']) + '</div>'))
S.append(page('<div class="body"><h1>2. Sinking Fund</h1><h2>Simpan di: akaun berasingan (bukan akaun gaji)</h2>'
  + '<p>Simpanan jangka pendek untuk perkara yang kita tahu pasti akan berlaku.</p><p style="margin-bottom:4px">Contoh:</p>'
  + ul(['Roadtax kereta', 'Persiapan raya', 'Yuran sekolah anak']) + '</div>'))
S.append(page('<div class="body"><h1>3. Simpanan Jangka Panjang</h1><h2>Simpan di: emas (Public Gold)</h2>'
  + '<p>Untuk matlamat 2 hingga 3 tahun ke atas.</p><p style="margin-bottom:4px">Contoh:</p>'
  + ul(['Kahwin', 'Umrah / Haji', 'Rumah']) + '</div>'))
S.append(page('<div class="body"><h1>Duit vs Emas</h1><p class="b" style="font-weight:800">Jangka pendek: simpan duit.<br>Jangka panjang: pertimbangkan emas.</p>'
  + ul(['Duit tunai: mudah guna bila perlu', 'Emas: simpanan dalam bentuk aset fizikal'])
  + '<p>Duit yang tak dirancang memang takkan membesar.</p>'
  + '<div class="note">Harga emas boleh turun naik. Prestasi lalu bukan jaminan masa depan.</div></div>'))
S.append(page('<div class="body"><h1>Mula Selagi Mampu</h1><p>Selagi masih ada rezeki gaji, manfaatkan masa, tenaga dan duit yang ada untuk persiapan hari tua.</p>'
  + '<p class="b" style="font-weight:800">Pilih dengan bijak.</p><p class="b" style="font-weight:800">Susah sekarang, atau susah kemudian?</p></div>'))
S.append(page('<div class="body"><h1>Pesan Pengasas Public Gold</h1><span class="gold"></span>'
  + '<p>"Untuk selamatkan keluarga, beli emas.</p><p>Untuk bantu negara, simpan emas.</p><p>Untuk ikut agama, guna emas."</p>'
  + '<p style="font-size:31px;color:#555">Dato\' Seri Louis Ng, Pengasas Public Gold</p>'
  + '<p class="b" style="font-weight:800;margin-top:14px">Mula asingkan simpanan bulan ini.</p></div>'))
S.append(page("""<div class="ph" style="background-image:url(../assets/ruby_dinding.jpg);background-size:1300px auto;background-repeat:no-repeat;background-position:right top;background-color:#6e0c16;height:860px"></div>
<div class="fade" style="background:linear-gradient(180deg,rgba(110,12,22,0) 0,rgba(110,12,22,0) 560px,#6e0c16 740px,#6e0c16 100%)"></div>
<div class="end"><p><b>Setiap post di sini</b> untuk bantu anda urus duit dan mula simpan emas.</p>
<p>Follow <span class="y">Ustazah Ruby &amp; Cik Wan | PG</span> untuk ilmu emas &amp; kewangan.</p>
<p class="y">Ustazah Ruby | Public Gold PG01862577</p>
<div class="pen">Penafian: Perkongsian ini untuk tujuan pendidikan sahaja dan bukan nasihat kewangan. Sesuaikan dengan situasi kewangan anda sendiri.</div></div>""", pill=False))
for i, h in enumerate(S): open(f'{D}/html/{i:02d}.html', 'w').write(h)
print(len(S), 'slides')
