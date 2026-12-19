"""Soft wedding piano bed (synthesized, no copyright): I-V-vi-IV in C at 70 bpm, arpeggiated piano, warm pad, bass,
a slow top melody and a simple reverb. Usage: python3 music.py SECONDS OUT.wav"""
import sys, wave, numpy as np
SR = 48000; total = float(sys.argv[1]); out = sys.argv[2]
bpm = 70; beat = 60 / bpm; bar = 4 * beat
n = int(SR * (total + 4)); L = np.zeros(n); R = np.zeros(n)
mf = lambda m: 440 * 2 ** ((m - 69) / 12)

def piano(m, d=2.2, v=0.25):
    t = np.arange(int(SR * d)) / SR; f = mf(m)
    x = sum(a * np.sin(2 * np.pi * f * k * t + k) for k, a in ((1, 1), (2, .45), (3, .22), (4, .1), (5, .05)))
    env = np.minimum(1, t / 0.006) * np.exp(-t * (1.6 + m / 60))
    return v * x * env
def pad(ms, d, v=0.05):
    t = np.arange(int(SR * d)) / SR
    x = sum(np.sin(2 * np.pi * mf(m) * t) + 0.3 * np.sin(2 * np.pi * mf(m) * 1.003 * t) for m in ms)
    env = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.0)
    return v * x * env
def add(x, at, pan=0.0):
    s = int(SR * at)
    if s >= n: return
    e = min(n, s + len(x)); x = x[:e - s]
    L[s:e] += x * (1 - pan) ; R[s:e] += x * (1 + pan)

chords = [(48, [60, 64, 67]), (47, [59, 62, 67]), (45, [57, 60, 64]), (41, [57, 60, 65])]   # C, G/B, Am, F
melody = [[76, 74, 72, 74], [74, 71, 72, 74], [72, 71, 69, 72], [69, 72, 77, 76]]
t0, k = 0.0, 0
while t0 < total:
    root, tri = chords[k % 4]
    add(pad(tri, bar * 2 + 1.0), t0)
    add(piano(root - 12, 4.0, 0.22), t0); add(piano(root, 3.0, 0.12), t0)
    arp = [tri[0], tri[1], tri[2], tri[1] + 12, tri[2], tri[1], tri[0] + 12, tri[1]]
    for b in range(2):
        for i, m in enumerate(arp):
            add(piano(m, 1.8, 0.11 + 0.03 * (i == 0)), t0 + b * bar + i * beat / 2, pan=0.25 * np.sin(i))
    if k >= 2:   # melody enters after the intro
        for i, m in enumerate(melody[k % 4]):
            add(piano(m, 2.6, 0.15), t0 + i * beat * 2, pan=-0.1)
    t0 += bar * 2; k += 1
for d, g in ((0.031, .35), (0.047, .3), (0.083, .25), (0.127, .2), (0.211, .15), (0.337, .1)):   # simple reverb
    s = int(SR * d); L[s:] += g * R[:-s] * 0.6; R[s:] += g * L[:-s] * 0.6
st = np.stack([L, R], 1)[:int(SR * total)]
fade = int(SR * 3); st[-fade:] *= np.linspace(1, 0, fade)[:, None]; st[:int(SR * 1.5)] *= np.linspace(0, 1, int(SR * 1.5))[:, None]
st = st / (np.abs(st).max() + 1e-9) * 0.8
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close(); print('ok', out)
