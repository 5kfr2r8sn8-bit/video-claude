"""Video siri testimoni berita TV daripada index.html (templat #01). python3 make_video.py NO"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
V = {
 2: dict(img='ulrica.jpg', pos='50% 30%', hdfs=74, bdl='MULA SIMPAN EMAS', bdv='SEJAK 2023', count=None, side='right',
         hd='Simpanan Emas Jadi <em>Hadiah Kahwin Anak!</em>',
         sb='Bukan sekadar gold bar, beliau hadiahkan seutas rantai emas hasil menabung di GAP.',
         who='PN ULRICA SYLVESTER ANTIS · TEAM G100',
         tk=['SIMPAN EMAS SEJAK 2023', 'HADIAH PERKAHWINAN ANAK', 'GOLD BAR + RANTAI EMAS', 'MENABUNG SIKIT-SIKIT DI GAP', 'KONSISTEN']),
 3: dict(img='hasmilah.jpg', pos='50% 92%', bdl='HASIL SIMPANAN EMAS', bdv='UMRAH ✈', count=None, side='left', bdtop=352,
         hd='Hadiahkan <em>Umrah Buat Ibu Ayah!</em>',
         sb='Bukan kerana banyak duit, tetapi kerana ada matlamat.',
         who='CIK HASMILAH HASAN · TESTIMONI TEAM G100',
         tk=['HADIAH UMRAH BUAT IBU AYAH', 'HASIL SIMPANAN EMAS', 'MENABUNG SEDIKIT DEMI SEDIKIT', 'ADA MATLAMAT']),
}
NT = 'Pengalaman individu. Hasil setiap orang berbeza.'


def build(no):
    v = V[no]; s = open(f'{D}/index.html').read()
    R = [("url(../quotes/assets/cheirley.jpg) 60% 40%/cover", f"url(../quotes/assets/{v['img']}) {v['pos']}/cover"),
         ("url(../quotes/assets/cheirley.jpg) 62% 36%/cover", f"url(../quotes/assets/{v['img']}) {v['pos']}/cover"),
         ('<div id="bd"><span>20 GRAM EMAS DIJUAL</span><b id="rm">RM11,454</b></div>', f'<div id="bd"><span>{v["bdl"]}</span><b id="rm">{v["bdv"]}</b></div>'),
         ('Jual 20 Gram Emas, Bayar <em>Deposit Myvi!</em>', v['hd']),
         ('Kumpul emas sedikit demi sedikit, dijual RM11,454 untuk deposit Myvi baru.', v['sb']),
         ('PN CHEIRLEY JIWON · TESTIMONI TEAM G100', v['who']),
         ('Pengalaman individu. Harga emas berubah setiap hari; prestasi lalu bukan jaminan masa depan.', NT),
         ("const T=['20 GRAM EMAS = RM11,454','DEPOSIT MYVI BARU','3 TAHUN BEKERJA','MENABUNG SEDIKIT DEMI SEDIKIT','IMPIAN TERCAPAI'];", 'const T=' + json.dumps(v['tk'], ensure_ascii=False) + ';'),
         ("const c=eo(seg(t,2.6,4.2));$('rm').textContent='RM'+Math.round(11454*c).toLocaleString('en-US');", '')]
    if v['side'] == 'right':
        R.append(("#bd{position:absolute;left:150px;top:620px;", "#bd{position:absolute;right:150px;top:620px;"))
        R.append(("box-shadow:0 10px 24px rgba(0,0,0,.5);transform-origin:left bottom}", "box-shadow:0 10px 24px rgba(0,0,0,.5);transform-origin:right bottom}"))
    if v.get('bdtop'):
        R.append(("#bd{position:absolute;left:150px;top:620px;", f"#bd{{position:absolute;left:300px;top:{v['bdtop']}px;"))
        R.append(("box-shadow:0 10px 24px rgba(0,0,0,.5);transform-origin:left bottom}", "box-shadow:0 10px 24px rgba(0,0,0,.5);transform-origin:left top}"))
    R.append(("#who{position:absolute;left:120px;top:1228px;color:#ffd65a;font:700 31px Mont", "#who{position:absolute;left:120px;top:1228px;color:#ffd65a;font:700 29px Mont;white-space:nowrap"))
    if v.get('hdfs'):
        R.append(("font:700 84px/1.04 Osw;text-transform:uppercase", f"font:700 {v['hdfs']}px/1.04 Osw;text-transform:uppercase"))
    for a, b in R:
        assert a in s, a; s = s.replace(a, b)
    open(f'{D}/index_{no:02d}.html', 'w').write(s)


if __name__ == '__main__':
    for n in map(int, sys.argv[1:]): build(n)
    print('ok')
