"""Wedding1: montaj perkahwinan untuk skrin dewan waktu bersanding (16:9, 1920x1080).
Portrait shots sit in the centre on a soft blurred copy of themselves; landscape shots fill the frame.
Each segment gets a slow Ken Burns move, segments are joined with soft xfades, titles are drawn on the left panel,
the akad nikah keeps its own audio (music ducked), everything else rides on a soft synthesized music bed."""
import json, os, subprocess, sys
W = 'rakaman/wedding1'; TMP = 'build/wedding1/seg'; OUT = 'final/wedding1_montaj.mp4'
FONTS = '.claude/skills/gac/assets/fonts'
TR = 0.7
P = lambda n: f'{W}/IMG_{n}.jpeg'
M = lambda n: f'{W}/IMG_{n}.mov'
# (kind, src, in/dur, out, speed, move, title, sub)
SEGS = [
    ('i', P(1642), 4.5, None, 1, 'zin', '', ''),                                   # papan selamat datang (nama & tarikh)
    ('i', P(1628), 3.8, None, 1, 'zout', 'Pengantin Lelaki', 'SANG RAJA SEHARI'),
    ('i', P(1652), 3.2, None, 1, 'zin', 'Upacara Akad Nikah', 'DENGAN NAMA ALLAH'),
    ('v', M(1656), 1.6, 35.4, 1.0, 'zin', '', ''),                                 # lafaz akad (suara asal)
    ('i', P(1661), 3.2, None, 1, 'zout', 'Tandatangan Dokumen', 'SAH SEBAGAI SUAMI ISTERI'),
    ('i', P(1659), 3.8, None, 1, 'zin', 'Doa Selamat', 'SEMOGA DIBERKATI'),
    ('i', P(1664), 3.2, None, 1, 'zout', 'Sarung Gelang', 'TANDA KASIH'),
    ('v', M(1666), 1.0, 8.5, 0.9, 'zin', 'Sarung Cincin', 'IKATAN SEHIDUP SEMATI'),
    ('i', P(1682), 3.2, None, 1, 'zout', '', ''),
    ('i', P(1686), 3.2, None, 1, 'zin', 'Penyerahan Hantaran', 'TANDA INGATAN'),
    ('i', P(1687), 3.8, None, 1, 'zout', 'Salam Pertama', 'SEBAGAI SUAMI ISTERI'),
    ('v', M(1696), 0.6, 7.4, 1.0, 'zin', '', ''),                                  # bunga api pancut menyala
    ('v', M(1697), 11.6, 15.4, 1.0, 'zout', '', ''),                               # melihat bunga api di langit
    ('v', M(1697), 33.3, 41.8, 1.0, 'zin', '', ''),                                # letupan + depang tangan (kemuncak)
    ('v', M(1697), 61.3, 65.3, 1.0, 'zout', '', ''),                               # bunga api atas siluet dalam asap
    ('i', P(1703), 6.5, None, 1, 'zin', '', ''),                                   # penutup: pengantin berdua
]
XF = ['fade', 'fade', 'smoothleft', 'fade', 'dissolve', 'fade', 'smoothright', 'fade', 'fade', 'circleopen', 'fadeblack', 'fade', 'fadewhite', 'fade', 'fadewhite']
os.makedirs(TMP, exist_ok=True); os.makedirs('final', exist_ok=True)
ENC = ['-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-g', '30', '-pix_fmt', 'yuv420p']

def run(c):
    r = subprocess.run(['ffmpeg', '-y', '-v', 'error'] + c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(1)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))

def zexpr(move, n):
    return f"1+0.08*on/{n}" if move == 'zin' else f"1.08-0.08*on/{n}"

parts, ds = [], []
for i, s in enumerate(SEGS):
    kind, src = s[0], s[1]; move = s[5]; p = f'{TMP}/s{i:02d}.mp4'
    if os.environ.get('REUSE') and os.path.exists(p): parts.append(p); ds.append(dur(p)); continue
    if kind == 'i':
        d = s[2]; n = int(d * 30)
        w, h = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src]).decode().strip().split(','))
        zp = f"zoompan=z='{zexpr(move, n)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:fps=30"
        if w > h:   # landscape photo fills the frame
            vf = f"[0:v]scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,{zp}:s=1920x1080[v]"
        else:       # portrait: centre column on a blurred copy
            vf = ("[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=45,eq=brightness=-0.05:saturation=0.9[bg];"
                  f"[b]scale=1216:2160:force_original_aspect_ratio=increase,crop=1216:2160,{zp}:s=608x1080[fg];[bg][fg]overlay=(W-w)/2:0[v]")
        run(['-loop', '1', '-i', src, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', str(d), '-filter_complex', vf,
             '-map', '[v]', '-map', '1:a'] + ENC + ['-c:a', 'pcm_s16le', p])
    else:
        a, b, sp = s[2], s[3], s[4]; d = (b - a) / sp
        z = f"scale=w='608*(1+0.08*t/{d:.2f})':h='1080*(1+0.08*t/{d:.2f})':eval=frame,crop=608:1080" if move == 'zin' else \
            f"scale=w='608*(1.08-0.08*t/{d:.2f})':h='1080*(1.08-0.08*t/{d:.2f})':eval=frame,crop=608:1080"
        vf = (f"[0:v]setpts=PTS/{sp},fps=30,split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=45,eq=brightness=-0.05:saturation=0.9[bg];"
              f"[b]scale=608:1080,{z},setsar=1[fg];[bg][fg]overlay=(W-w)/2:0[v]")
        at = 'anull' if sp == 1.0 else f'atempo={sp}'
        run(['-ss', str(a), '-t', str(b - a), '-i', src, '-filter_complex', vf + f";[0:a]{at},aresample=48000[a]", '-map', '[v]', '-map', '[a]'] + ENC + ['-c:a', 'pcm_s16le', p])
    parts.append(p); ds.append(dur(p))

starts = [0.0]
for k in range(1, len(parts)): starts.append(round(starts[-1] + ds[k - 1] - TR, 3))
total = starts[-1] + ds[-1]

# video chain (xfade) + akad audio only (other segments muted), titles via drawtext
inputs = sum([['-i', p] for p in parts], [])
fc = [f"[{k}:v]settb=AVTB,fps=30,format=yuv420p,setsar=1[n{k}]" for k in range(len(parts))]   # same timebase for xfade
prev = '[n0]'
for k in range(1, len(parts)):
    o = f'[x{k}]'; fc.append(f"{prev}[n{k}]xfade=transition={XF[(k - 1) % len(XF)]}:duration={TR}:offset={starts[k]:.3f}{o}"); prev = o

def esc(t): return t.replace(':', r'\:').replace("'", r"\'")
def text(t, a, b, size, font, color, y, x='(656-text_w)/2', fade=0.6):
    al = f"if(lt(t,{a}),0,if(lt(t,{a + fade}),(t-{a})/{fade},if(lt(t,{b - fade}),1,if(lt(t,{b}),({b}-t)/{fade},0))))"
    return (f"drawtext=fontfile={FONTS}/{font}:text='{esc(t)}':fontsize={size}:fontcolor={color}:x={x}:y={y}:"
            f"alpha='{al}':shadowcolor=black@0.55:shadowx=0:shadowy=3:enable='between(t,{a},{b})'")
dt = []
for i, s in enumerate(SEGS):
    if s[6]:
        a = starts[i] + TR + 0.2; b = starts[i] + ds[i] - 0.15
        if i == 8: continue
        if i == 7: b = starts[9] - 0.1          # 'Sarung Cincin' over the video and the ring photo
        dt.append(text(s[6], a, b, 64, 'InstrumentSerif-Italic.ttf', 'white', 478))
        dt.append(text(s[7], a + 0.3, b, 26, 'Montserrat.ttf', '0xF3DFA6', 572))
# akad: show the groom's answer as a caption (words from build/wedding1/akad.srt, groom speaks ~28.5-34.2 s in the clip)
ak = starts[3] - 1.6
dt.append(text('“Saya terima nikahnya', ak + 28.5, ak + 34.6, 52, 'InstrumentSerif-Italic.ttf', 'white', 470, x='(656-text_w)/2'))
dt.append(text('dengan mas kahwinnya sebanyak yang tersebut”', ak + 30.9, ak + 34.6, 30, 'InstrumentSerif-Italic.ttf', 'white', 545, x='(656-text_w)/2'))
dt.append(text('Upacara Akad Nikah', starts[3] + 0.9, starts[3] + 6.0, 64, 'InstrumentSerif-Italic.ttf', 'white', 470))
dt.append(text('LAFAZ IJAB & KABUL', starts[3] + 1.2, starts[3] + 6.0, 26, 'Montserrat.ttf', '0xF3DFA6', 572))
# end card on the couple photo
e = starts[-1] + TR
RX = '1264+(656-text_w)/2'
dt.append(text('Selamat Pengantin Baru', e + 0.3, total - 0.05, 72, 'InstrumentSerif-Italic.ttf', 'white', 400, x=RX))
dt.append(text('Azuani & Aizat', e + 1.0, total - 0.05, 60, 'InstrumentSerif-Italic.ttf', '0xEED9A0', 495, x=RX))
dt.append(text('13 DISEMBER 2026', e + 1.6, total - 0.05, 24, 'Montserrat.ttf', 'white', 585, x=RX))
dt.append(text('Semoga berkekalan hingga ke Jannah', e + 2.4, total - 0.05, 34, 'InstrumentSerif-Italic.ttf', 'white', 650, x=RX))
dt = []   # pengguna (Wedding1): tak perlu tulisan, cukup gambar & video
if False: fc.append(f"movie=build/wedding1/sides.png,format=rgba[sides];{prev}[sides]overlay=0:0:format=auto[sh]")   # soft dark sides so the titles read
fc.append(f"{prev}fade=t=in:d=1.0,fade=t=out:st={total - 1.2:.2f}:d=1.2[vout]")
# audio: akad segment's own sound (others are silent/near-silent and muted), placed at its start
ai = 3
fc.append(f"[{ai}:a]volume=1.6,afade=t=in:d=0.4,afade=t=out:st={ds[ai] - 0.6:.2f}:d=0.6,adelay={int(starts[ai] * 1000)}|{int(starts[ai] * 1000)},apad[akad]")
json.dump({'starts': starts, 'ds': ds, 'total': total, 'akad': [starts[ai], starts[ai] + ds[ai]]}, open('build/wedding1/marks.json', 'w'))
run(inputs + ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[akad]', '-t', f'{total:.3f}'] + ENC + ['-c:a', 'pcm_s16le', 'build/wedding1/video_akad.mov'])
print(round(total, 2), [round(x, 2) for x in starts])
