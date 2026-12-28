"""Bunyi kesan untuk video berita TV. python3 sfx.py OUT.wav [--nocount]"""
import subprocess, sys
NC = '--nocount' in sys.argv
D = '/home/user/video-claude/build/hf/node_modules/hyperframes/dist/skills/media-use/audio/assets/sfx/'
C = [(0.00, 'impact-bass-1', 1.0), (0.15, 'notification', 0.9), (0.60, 'whoosh', 0.9), (2.40, 'pop', 1.0)]
t = 2.6
while t < 4.15 and not NC:                       # tik-tik nombor bergerak, makin perlahan
    C.append((t, 'click-soft', 0.55)); t += 0.07 + 0.10 * (t - 2.6) / 1.6
C += ([(2.55, 'sparkle', 0.9), (2.55, 'chime', 0.5)] if NC else [(4.20, 'sparkle', 0.9), (4.20, 'chime', 0.6)]) + [ (4.40, 'whoosh-short', 0.9), (4.60, 'whoosh', 1.0), (5.15, 'impact-bass-2', 0.7),
      (6.00, 'whoosh-short', 0.9), (6.90, 'ping', 0.5), (8.40, 'pop', 1.0)]
args, fl = ['ffmpeg', '-v', 'error', '-y'], []
for i, (at, n, v) in enumerate(C):
    args += ['-i', D + n + '.mp3']
    ms = int(at * 1000)
    fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={ms}|{ms}[a{i}]')
fl.append(''.join(f'[a{i}]' for i in range(len(C))) + f'amix=inputs={len(C)}:normalize=0:duration=longest,apad=whole_dur=11,atrim=0:11,volume=0.95,alimiter=limit=0.85:level=false[o]')
subprocess.run(args + ['-filter_complex', ';'.join(fl), '-map', '[o]', sys.argv[1]], check=True)
print(len(C), 'cues')
