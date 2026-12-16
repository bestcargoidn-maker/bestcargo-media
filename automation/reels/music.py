"""Original synthesized upbeat loop (royalty-free, made from scratch). usage: music.py out.wav seconds bpm seed"""
import sys, numpy as np, wave
out, secs, bpm, seed = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
sr = 44100; N = int(sr * secs); L = np.zeros(N); R = np.zeros(N)
beat = 60 / bpm; rng = np.random.default_rng(seed)
def add(sig, t, pan=0.5, g=1.0):
    i = int(t * sr); j = min(N, i + len(sig))
    if i >= N: return
    L[i:j] += sig[:j-i] * g * (1-pan) * 2 * 0.5; R[i:j] += sig[:j-i] * g * pan * 2 * 0.5
def env(n, a=0.005, d=0.2):
    t = np.arange(n) / sr; return np.minimum(1, t / a) * np.exp(-t / d)
def kick():
    n = int(0.35*sr); t = np.arange(n)/sr; f = 50 + 90*np.exp(-t*25)
    return np.sin(2*np.pi*np.cumsum(f)/sr) * np.exp(-t*7)
def hat(d=0.04):
    n = int(0.1*sr); x = rng.standard_normal(n); x = np.diff(x, prepend=0); return x*env(n,0.001,d)*0.25
def clap():
    n = int(0.25*sr); x = rng.standard_normal(n); x = x - np.convolve(x, np.ones(30)/30, 'same'); return x*env(n,0.002,0.07)*0.5
def tone(freq, dur, kind='saw', d=0.3):
    n = int(dur*sr); t = np.arange(n)/sr
    if kind == 'saw':
        x = sum(np.sin(2*np.pi*freq*k*t)/k for k in range(1, 8))*0.6
    elif kind == 'pluck':
        x = (np.sin(2*np.pi*freq*t) + 0.4*np.sin(2*np.pi*freq*2*t) + 0.15*np.sin(2*np.pi*freq*3*t))
    else:
        x = np.sin(2*np.pi*freq*t)
    return x * env(n, 0.01, d)
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
# progression I-V-vi-IV in key chosen by seed
root = [60, 62, 57, 65][seed % 4]
prog = [[0,4,7],[7,11,14],[9,12,16],[5,9,12]]
bar = beat*4; nbars = int(secs/bar)+1
for b in range(nbars):
    ch = prog[b % 4]; t0 = b*bar
    intro = b < 1
    for k in range(4):
        if not intro or k >= 2: add(kick(), t0+k*beat, g=0.9)
        add(hat(), t0+k*beat+beat/2, pan=0.65, g=0.8)
        add(hat(0.015), t0+k*beat+beat/4*3, pan=0.35, g=0.5)
        if k in (1,3) and not intro: add(clap(), t0+k*beat, g=0.55)
    # bass on 8ths
    for e in range(8):
        f = mid(root + ch[0] - 24 + (12 if e % 4 == 3 else 0))
        add(tone(f, beat/2*0.9, 'sine', 0.15)*0.55, t0+e*beat/2, g=0.9)
    # pad chord
    for n_ in ch:
        add(tone(mid(root+n_), bar, 'saw', 1.2)*0.05, t0, pan=0.3+0.4*rng.random())
    # pluck arpeggio 16ths
    if not intro:
        pat = [0,1,2,1,0,2,1,2]
        for s in range(8):
            n_ = ch[pat[s]] + 12
            add(tone(mid(root+n_), beat/2, 'pluck', 0.12)*0.09, t0+s*beat/2, pan=0.25 if s % 2 else 0.75)
mix = np.stack([L, R], 1)
mix = np.tanh(mix * 1.3) ; mix /= np.abs(mix).max() / 0.85
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
