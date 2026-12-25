"""Rakaman10 (haji pakej, 200 g): words.json + spec.json for sebelah_hf.py (Gaya Kelas Emas)."""
import json, sys
src, out = sys.argv[1], sys.argv[2]          # aligned words json, build/hf/r10
W = json.load(open(src))
P = {9: 'kewangannya.', 10: 'Sebab', 21: 'tersusun.', 34: 'pakej.', 48: 'sebenar.', 67: 'masa.', 134: 'saya', 136: 'PAKEJ.', 137: 'Kita', 2: 'haji,'}
for i, w in P.items(): W[i]['w'] = w
json.dump(W, open(out + '/words.json', 'w'), ensure_ascii=False)
t = lambda i: W[i]['s']
D = 60.7
spec = {
 "video": "assets/cut.mp4", "duration": D, "split_at": 4.95, "focus_y": 30, "total": 7, "bg": "white",
 "music_db": None, "sfx_gain_db": -4,
 "hook": {"label": "HAJI PAKEJ", "title": "Sasaran *200 gram emas* untuk haji pakej"},
 "captions": {"words": "words.json", "early": [{"until": 4.95, "top": 1190}],
   "keys": ["haji", "200 gram", "emas", "pakej", "kewangan", "PAKEJ", "jaminan", "sasaran", "berlesen", "lebih awal"]},
 "broll": [
  {"t": [t(25), t(35)], "img": "assets/emas2x100g.jpg", "fit": "contain"},
  {"t": [t(39), t(49)], "illus": {"kind": "bars", "title": "Sikit-sikit *jadi bukit*",
     "bars": [["Mula", 25, "50g"], ["Terus", 50, "100g"], ["Sasaran", 100, "200g"]], "note": "Contoh ilustrasi sahaja"}},
  {"t": [t(53), t(68)], "illus": {"kind": "icon", "icon": "shield", "title": "Semak *kos terkini*"}},
  {"t": [t(69), t(85)], "img": "assets/emas250g.jpg", "fit": "contain"},
  {"t": [t(112), t(121)], "img": "assets/kaabah.jpg", "pos": "50% 45%"},
 ],
 "sections": [
  {"t": [4.95, t(22)], "tag": "REALITI", "n": 1, "title": "Rancang *kewangan* juga",
   "items": [["v", "Impian besar perlu persediaan"], ["v", "Disiplin kewangan tersusun"]], "at": [t(14), t(17)]},
  {"t": [t(22), t(35)], "tag": "SASARAN", "n": 2, "title": "*200 gram* emas",
   "items": [["v", "Sasaran aspirasi"], ["v", "Untuk tabung haji pakej"]], "at": [t(29), t(32)]},
  {"t": [t(35), t(49)], "tag": "CARA", "n": 3, "title": "Pecahkan *sasaran*",
   "items": [["v", "Tak perlu kumpul sekaligus"], ["v", "Tahunan atau bulanan"], ["v", "Ikut kemampuan sebenar"]], "at": [t(35), t(43), t(47)]},
  {"t": [t(49), t(68)], "tag": "SEMAK KOS", "n": 4, "title": "Semak kos *pakej terkini*",
   "items": [["v", "Pengendali haji berlesen"], ["", "Harga pakej boleh berubah"]], "at": [t(58), t(62)]},
  {"t": [t(68), t(95)], "tag": "FAHAM RISIKO", "n": 5, "title": "Faham *risiko* emas",
   "items": [["", "Harga emas turun naik"], ["", "Beza harga beli & jual"], ["", "Caj transaksi"]], "at": [t(80), t(86), t(93)]},
  {"t": [t(95), t(105)], "tag": "INGAT", "n": 6, "title": "Bukan *jaminan*",
   "items": [["x", "Emas bukan jaminan nilai tertentu"]], "at": [t(96)]},
  {"t": [t(105), t(121)], "tag": "MULA AWAL", "n": 7, "title": "Mula merancang *lebih awal*",
   "items": [["v", "Hala tuju kewangan yang jelas"]], "at": [t(117)]},
  {"t": [t(121), D], "cta": True, "logo": "assets/public_gold_logo.png", "title": "Nak saya bantu susun *sasaran*?",
   "pills": ["💬 DM PAKEJ", "Rancang langkah pertama"], "at": [t(136), t(138)]},
 ]}
json.dump(spec, open(out + '/spec.json', 'w'), ensure_ascii=False, indent=1)
print('ok', D)
