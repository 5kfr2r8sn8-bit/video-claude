"""Rakaman9: rapatkan jeda (pengguna: "potong part yg diam, xperlu tunggu lama untuk mula bercakap").
Cari senyap >= MIN_GAP s dari tenaga suara bersih, tinggal KEEP s, potong video+audio asal, dan tulis peta masa
lama -> baru untuk spec / words. Usage: python3 tighten.py IN.mp4 VOICE_CLEAN.wav OUT_DIR"""
import json, os, subprocess, sys
import numpy as np
src, wav, out = sys.argv[1:4]
MIN_GAP, KEEP, LEAD = 0.32, 0.18, 0.10
os.makedirs(out, exist_ok=True)
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'],
                                 capture_output=True).stdout, np.int16).astype(float)
H = 160
e = np.array([20 * np.log10(np.sqrt((x[i:i + H] ** 2).mean()) + 1) for i in range(0, len(x) - H, H)])
act = e > np.percentile(e, 35) + 6
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                           capture_output=True, text=True).stdout)
gaps, k, n = [], 0, len(act)
while k < n:
    if not act[k]:
        s = k
        while k < n and not act[k]: k += 1
        gaps.append((s / 100, k / 100))
    else: k += 1
keep, t = [], None
first = next(i for i in range(n) if act[i]) / 100
t = max(0, first - LEAD)
for a, b in gaps:
    if b <= t or a < first: continue
    if b - a >= MIN_GAP and b < dur - 0.05:
        keep.append([t, a + KEEP / 2]); t = b - KEEP / 2
last = max(i for i in range(n) if act[i]) / 100
keep.append([t, min(dur, last + 0.35)])
keep = [[round(a, 3), round(b, 3)] for a, b in keep if b - a > 0.05]
parts = []
for i, (a, b) in enumerate(keep):
    p = os.path.join(out, f't{i:02d}.mov'); parts.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{a}', '-i', src, '-t', f'{b - a:.3f}', '-vf', 'fps=30,format=yuv420p',
                    '-af', 'aresample=48000,afade=t=in:d=0.012,areverse,afade=t=in:d=0.012,areverse',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-c:a', 'pcm_s16le', p], check=True)
lst = os.path.join(out, 'list.txt')
open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                '-movflags', '+faststart', os.path.join(out, 'cut3.mp4')], check=True)
json.dump({'keep': keep}, open(os.path.join(out, 'map.json'), 'w'))
print('pieces', len(keep), 'new duration', round(sum(b - a for a, b in keep), 2), 'from', round(dur, 2))
