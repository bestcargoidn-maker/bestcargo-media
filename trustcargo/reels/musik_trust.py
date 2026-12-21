"""Musik orisinal Trust Cargo (dibuat dari nol, bebas royalti): tropical / chill-house dengan marimba,
akor pluck offbeat, sub bass, shaker swing, dan efek 'pumping'. Berbeda karakter dari musik Best Cargo.

Usage: python3 -I musik_trust.py out.wav detik [bpm] [seed]
seed mengubah nada dasar, pola melodi marimba, dan suasana (minor/mayor).
"""
import sys, wave
import numpy as np

out, secs = sys.argv[1], float(sys.argv[2])
bpm = float(sys.argv[3]) if len(sys.argv) > 3 else 100
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
sr = 44100; N = int(sr * secs); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(seed + 100)
beat = 60 / bpm; bar = beat * 4
mid = lambda m: 440 * 2 ** ((m - 69) / 12)


def add(sig, t, pan=.5, g=1.):
    i = int(t * sr); j = min(N, i + len(sig))
    if i >= N or j <= i: return
    L[i:j] += sig[:j - i] * g * (1 - pan); R[i:j] += sig[:j - i] * g * pan


def env(n, a=.004, d=.25):
    t = np.arange(n) / sr; return np.minimum(1, t / a) * np.exp(-t / d)


def marimba(f, d=.5):
    n = int(d * sr); t = np.arange(n) / sr
    return (np.sin(2*np.pi*f*t) * np.exp(-t*7) + .35*np.sin(2*np.pi*f*3.93*t) * np.exp(-t*22) + .15*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40))


def pluck(f, d=.22):
    n = int(d * sr); t = np.arange(n) / sr
    x = np.sign(np.sin(2*np.pi*f*t)) * .3 + np.sin(2*np.pi*f*t) * .7
    x = np.convolve(x, np.ones(6)/6, "same")
    return x * env(n, .003, .07)


def kick():
    n = int(.3*sr); t = np.arange(n)/sr; f = 45 + 70*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/sr) * np.exp(-t*9) * 1.1


def shaker(g=.18):
    n = int(.07*sr); x = rng.standard_normal(n); x = np.diff(x, prepend=0); x = np.diff(x, prepend=0)
    return x * env(n, .01, .02) * g


def snap():
    n = int(.12*sr); x = rng.standard_normal(n); t = np.arange(n)/sr
    return (x*.5 + np.sin(2*np.pi*1800*t)*.4) * env(n, .001, .03) * .45


minor = seed % 2 == 0
root = [57, 59, 60, 62, 55, 53][seed % 6]
# minor: i-VI-III-VII  |  mayor: I-iii-IV-V (beda dari progresi Best Cargo)
prog = [[0, 3, 7], [-4, 0, 3], [3, 7, 10], [-2, 2, 5]] if minor else [[0, 4, 7], [4, 7, 11], [5, 9, 12], [7, 11, 14]]
scale = [0, 3, 5, 7, 10, 12, 15] if minor else [0, 2, 4, 7, 9, 12, 14]
motif = [int(x) for x in rng.choice(len(scale), 8)]
rhythm = [0, 1.5, 2, 3, 3.5, 4.5, 5, 6.5]  # posisi dalam 8 ketukan (2 bar)

duck = np.ones(N)
nb = int(secs / bar) + 1
for b in range(nb):
    t0 = b * bar; ch = prog[b % 4]; intro = b == 0
    for k in range(4):
        tk = t0 + k * beat
        if not intro:
            add(kick(), tk, g=.9)
            i = int(tk * sr); j = min(N, i + int(beat * .6 * sr))
            if i < N: duck[i:j] = np.minimum(duck[i:j], .35 + .65 * np.linspace(0, 1, j - i))
        if k in (1, 3) and not intro: add(snap(), tk, pan=.55)
        for s in range(4):  # shaker swing 16ths
            sw = .03 if s % 2 else 0
            add(shaker(.22 if s == 2 else .12), tk + s * beat / 4 + sw, pan=.7)
        # akor pluck di offbeat
        for n_ in ch:
            add(pluck(mid(root + 12 + n_)) * .16, tk + beat / 2, pan=.35 + .3 * rng.random())
    # sub bass
    for e in [0, 1.5, 2.5, 3]:
        n = int(beat * .9 * sr); tt = np.arange(n) / sr
        add(np.sin(2*np.pi*mid(root - 12 + ch[0])*tt) * env(n, .01, .35) * .55, t0 + e * beat)
    # marimba melodi (mulai bar 2)
    if b >= 1:
        for i_, pos in enumerate(rhythm):
            if pos >= 4 * (1 + (b % 2)) or pos < 4 * (b % 2): continue
            note = root + 24 + scale[motif[i_] % len(scale)] + (ch[0] if abs(ch[0]) < 6 else 0)
            add(marimba(mid(note)) * .28, t0 + (pos - 4 * (b % 2)) * beat, pan=.3 if i_ % 2 else .7)

# pumping hanya pada pad/akor & bass (seluruh mix agar terasa 'tropical')
L *= duck; R *= duck
mix = np.stack([L, R], 1)
# reverb sederhana
for dly, g in [(.031, .25), (.047, .2), (.073, .15), (.11, .1)]:
    d = int(dly * sr); mix[d:] += mix[:-d] * g
mix = np.tanh(mix * 1.2); mix /= np.abs(mix).max() / .85
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
