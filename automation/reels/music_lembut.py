"""Musik lembut orisinal (kotak musik 3/4 + pad), dibuat dari nol. usage: music_lembut.py out.wav detik bpm nada_dasar(midi)"""
import sys, wave
import numpy as np
out, secs, bpm, root = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
sr = 44100; N = int(sr * secs); mix = np.zeros((N, 2)); beat = 60 / bpm
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(x, t, g, pan=.5):
    i = int(t * sr); x = x[:max(0, N - i)]
    mix[i:i+len(x), 0] += x * g * (1 - pan); mix[i:i+len(x), 1] += x * g * pan
def box(m, d=1.8):
    t = np.arange(int(d * sr)) / sr; f = hz(m)
    return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6) + .35*np.sin(2*np.pi*2*f*t)*np.exp(-t*4) + .12*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*14)) * np.minimum(1, t/.003)
def pad(m, d):
    t = np.arange(int(d * sr)) / sr; f = hz(m)
    e = np.minimum(1, t/.5) * np.minimum(1, (d - t)/.5)
    return e * sum(np.sin(2*np.pi*f*k*(1+v)*t)/k**2 for k in (1, 2, 3) for v in (-.0015, .0015))
chords = [[0,4,7],[-3,0,4],[5,9,12],[7,11,14]]           # I vi IV V
tune = [[7,None,4],[9,7,None],[12,None,9],[11,9,7],[7,None,12],[16,14,12],[17,None,16],[14,None,11]]
bar = 3 * beat
for b in range(int(secs / bar) + 1):
    c, t0 = chords[b % 4], b * bar
    for n in c: add(pad(root + n - 12, bar + .5), t0, .07)
    add(box(root + c[0] - 24, 1.5), t0, .5)
    for k in (1, 2):
        for n in c[1:]: add(box(root + n - 12, 1), t0 + k*beat, .13, .35)
    if b >= 1:
        for k, n in enumerate(tune[(b - 1) % 8]):
            if n is not None: add(box(root + n + 12), t0 + k*beat, .34, .62)
for d, g in ((.31, .28), (.47, .16)):                     # gema halus
    k = int(d * sr); mix[k:] += mix[:-k, ::-1] * g
mix *= .8 / np.abs(mix).max()
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())
