"""Rakaman9 (persediaan haji): buang jeda panjang + ulangan ayat terakhir (1:38-1:43), sambung segmen satu-satu,
dan petakan masa perkataan ke garis masa baru (words.json) dengan pembetulan Whisper.
Usage: python3 cut.py RAW.mov WORDS.json ANALYSIS.json OUT_DIR"""
import json, os, subprocess, sys
raw, wj, aj, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
START, END = 0.95, 94.9            # selepas 94.65 = ulangan "Saya bantu terangkan..." (buang)
GAP = 0.24                         # jeda yang tinggal pada setiap potongan
sil = [s for s in json.load(open(aj))['silences'] if s[1] - s[0] >= 0.4 and s[0] < END]
keep, t = [], START
for a, b in sil:
    if a <= t: t = max(t, b - GAP / 2); continue
    keep.append([t, a + GAP / 2]); t = b - GAP / 2
if t < END: keep.append([t, END])
keep = [[round(a, 3), round(b, 3)] for a, b in keep if b - a > 0.2]
segs = []
for i, (a, b) in enumerate(keep):
    p = os.path.join(out, f'seg{i:02d}.mp4'); segs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{a}', '-i', raw, '-t', f'{b - a:.3f}',
                    '-vf', 'fps=30,format=yuv420p', '-af', 'aresample=48000,afade=t=in:d=0.015,areverse,afade=t=in:d=0.015,areverse',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-c:a', 'pcm_s16le', p.replace('.mp4', '.mov')], check=True)
lst = os.path.join(out, 'list.txt')
open(lst, 'w').write(''.join(f"file '{os.path.abspath(p.replace('.mp4', '.mov'))}'\n" for p in segs))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                '-movflags', '+faststart', os.path.join(out, 'cut.mp4')], check=True)
offs, acc = [], 0.0
for a, b in keep: offs.append((a, b, acc)); acc += b - a
def m(x):
    for a, b, o in offs:
        if x < a: return o            # dalam jeda yang dibuang: lompat ke segmen seterusnya
        if x <= b: return o + x - a
    return acc
FIX = {'menunakan': 'menunaikan', 'pemulihan': 'produk', 'keedah': 'kaedah', 'cash': 'syarat', 'tetamunya': 'tetamu-Nya'}
W = []
for w in json.load(open(wj)):
    if w['s'] >= END: continue
    t = FIX.get(w['w'], w['w'])
    if w['w'] == 'haji' and 88 < w['s'] < 90: t = 'HAJI'
    s, e = m(w['s']), m(w['e'])
    W.append({**w, 'w': t, 's': round(s, 3), 'e': round(max(e, s + 0.12), 3)})
json.dump(W, open(os.path.join(out, 'words.json'), 'w'), ensure_ascii=False)
json.dump({'keep': keep, 'duration': round(acc, 3)}, open(os.path.join(out, 'cuts.json'), 'w'))
print('segments', len(keep), 'duration', round(acc, 2))
