"""Musik Natal orisinal (4/4, petikan gitar + lonceng + kerincing), melodi dibuat dari nol. usage: music_lonceng.py out.wav detik bpm nada_dasar(midi)"""
import sys, wave
import numpy as np
out, secs, bpm, root = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
sr = 44100; N = int(sr * secs); mix = np.zeros((N, 2)); beat = 60 / bpm
rng = np.random.default_rng(25)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(x, t, g, pan=.5):
    i = int(t * sr)
    if i >= N: return
    x = x[:N - i]; mix[i:i+len(x), 0] += x * g * (1 - pan); mix[i:i+len(x), 1] += x * g * pan
def pluck(m, d=1.4):                                       # Karplus-Strong
    p = int(sr / hz(m)); n = int(d * sr); y = np.zeros(n); y[:p] = np.convolve(rng.uniform(-1, 1, p), np.ones(4)/4, 'same')
    for s in range(p, n, p):
        prev = y[s-p:s]; seg = .497 * (prev + np.roll(prev, 1)); y[s:s+p] = seg[:n-s]
    return y
def bell(m, d=2.2):
    t = np.arange(int(d * sr)) / sr; f = hz(m)
    return sum(a * np.sin(2*np.pi*f*r*t) * np.exp(-t*k) for r, a, k in ((1, 1, 2.2), (2.76, .4, 4), (5.4, .18, 8), (.5, .25, 2)))
def jingle():
    n = int(.12 * sr); t = np.arange(n) / sr
    return sum(np.sin(2*np.pi*f*t + f) for f in (6100, 7350, 8900, 10200)) * np.exp(-t*38) / 4
chords = [[0,4,7,12],[5,9,12,17],[-3,0,4,9],[7,11,14,19]]  # I IV vi V
tune = [[4,None,7,9],[12,9,None,5],[4,7,9,None],[11,None,14,7],[16,14,12,None],[9,None,12,17],[16,None,12,9],[14,11,7,None]]
bar = 4 * beat
for b in range(int(secs / bar) + 1):
    c, t0 = chords[b % 4], b * bar
    add(pluck(root + c[0] - 24, 2), t0, .8); add(pluck(root + c[0] - 12, 1.6), t0 + 2*beat, .5)
    for e, k in enumerate([0, 2, 1, 3, 2, 1, 3, 2]): add(pluck(root + c[k] - 12), t0 + e*beat/2, .38, .3)
    if b >= 1:
        for e in range(8): add(jingle(), t0 + e*beat/2, .13 if e % 2 else .07, .7)
    for k, n in enumerate(tune[b % 8]):
        if n is not None and (b or k == 0): add(bell(root + n + 12), t0 + k*beat, .22, .6)
for d, g in ((.23, .25), (.41, .15)):
    k = int(d * sr); mix[k:] += mix[:-k, ::-1] * g
mix *= .8 / np.abs(mix).max()
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())
