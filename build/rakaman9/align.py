"""Betulkan masa perkataan Whisper (turbo selalu awal 0.5-1 s selepas jeda) dengan bunyi sebenar:
cari ketulan suara dari tenaga audio (dipisah oleh senyap >= 0.12 s), agihkan perkataan (teks Whisper kekal)
kepada ketulan secara berturutan (DP: masa Whisper + kadar sebutan), kemudian bahagikan masa dalam ketulan
ikut bilangan huruf. Usage: python3 align.py VOICE.wav WORDS_IN.json WORDS_OUT.json"""
import json, subprocess, sys
import numpy as np
wav, wi, wo = sys.argv[1:4]
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'],
                                 capture_output=True).stdout, np.int16).astype(float)
H = 160
e = np.array([20 * np.log10(np.sqrt((x[i:i + H] ** 2).mean()) + 1) for i in range(0, len(x) - H, H)])
act = e > np.percentile(e, 35) + 6
# runs of activity, gaps >= 12 frames split them
ch, k, n = [], 0, len(act)
while k < n:
    if act[k]:
        s = k
        while k < n and (act[k] or act[k:k + 12].any()): k += 1
        ch.append([s / 100, k / 100])
    else: k += 1
m = []   # merge tiny chunks into the previous one
for c in ch:
    if m and (c[1] - c[0] < 0.25 or c[0] - m[-1][1] < 0.05): m[-1][1] = c[1]
    else: m.append(c)
ch = m
W = json.load(open(wi))
L = [max(1, len(w['w'].strip(',.?!'))) for w in W]
rate = sum(L) / sum(b - a for a, b in ch)          # letters per second of speech
mid = [(w['s'] + w['e']) / 2 for w in W]
C, N, INF = len(ch), len(W), 1e18
def dist(t, c): a, b = ch[c]; return 0 if a <= t <= b else min(abs(t - a), abs(t - b))
# dp[c][i]: best cost with chunks < c holding words < i ; every chunk gets >= 1 word unless skipped (noise)
dp = np.full((C + 1, N + 1), INF); bk = {}
dp[0][0] = 0
for c in range(C):
    dur = ch[c][1] - ch[c][0]
    for i in range(N + 1):
        if dp[c][i] >= INF: continue
        if dp[c][i] + 2.0 * dur < dp[c + 1][i]:   # chunk with no words (cough, noise, other voice)
            dp[c + 1][i] = dp[c][i] + 2.0 * dur; bk[(c + 1, i)] = i
        cs, d = 0, 0
        for j in range(i, min(N, i + 25)):
            cs += L[j]; d += dist(mid[j], c)
            cost = dp[c][i] + 1.5 * (cs / rate - dur) ** 2 + d
            if cost < dp[c + 1][j + 1]: dp[c + 1][j + 1] = cost; bk[(c + 1, j + 1)] = i
i, out = N, []
for c in range(C, 0, -1):
    p = bk[(c, i)]
    if p < i: out.append((c - 1, p, i))
    i = p
for c, p, q in out:
    a, b = ch[c]; tot = sum(L[p:q]); t = a
    for j in range(p, q):
        d = (b - a) * L[j] / tot
        W[j]['s'], W[j]['e'] = round(t, 3), round(t + d, 3); t += d
json.dump(W, open(wo, 'w'), ensure_ascii=False)
print('chunks', C, 'words', N)
