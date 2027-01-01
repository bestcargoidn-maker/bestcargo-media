"""Musik orisinal Trust Cargo, 9 genre (disintesis dari nol, bebas royalti). Tiap Reels WAJIB genre beda (ELTON, 2 Jan 2027).

Usage: python3 -I musik_genre.py <genre> out.wav [seed] [drop] [aksen,..]   panjang selalu 32 ketukan; tempo ikut genre (BPM).
"""
import os, subprocess, sys, wave
import numpy as np

SR, BEATS = 44100, 32
# genre: tempo, nada dasar, ayunan, akor per bar (nada dasar, mayor/minor), pola 16 langkah
G = {
 "funk": dict(bpm=110, root=52, sw=.12, prog=[(0,'m7'),(0,'m7'),(5,'7'),(0,'m7')], kick="x..x..x...x..x..", snare="....x..g.g..x..g", clap="", hat="x.xxx.xxx.xxx.xx", oh="......x.......x.",
   bass="0..0.a.0..5.7.a.", bi="slap", ch="..x..x...x.x..x.", ci="clav", lead=["0..3..5.6.5.3...","7..a..c.a.7.5.3."], li="brass"),
 "koplo": dict(bpm=134, root=57, sw=0, prog=[(0,'m'),(-2,'M'),(-4,'M'),(-5,'M')], kick="x.....x.x.....x.", snare="", clap="....x.......x...", hat="..x...x...x...x.", oh="", ken="d.ttd.t.dttdt.tt",
   bass="0...7...0..07...", bi="finger", ch="..x...x...x...x.", ci="organ", lead=["7.8.7.5.3.5.7...","c...a.8.7.8.7.5."], li="suling"),
 "trap": dict(bpm=140, root=53, sw=0, prog=[(0,'m'),(0,'m'),(-4,'M'),(-2,'M')], kick="x.....x...x.....", snare="", clap="........x.......", hat="x.x.x.xxx.x.xxxx", oh="",
   bass="0.....0...0..3..", bi="808", ch="x...............", ci="pad", lead=["0...7...8...7...","c.a.7...3...5..."], li="bell"),
 "reggaeton": dict(bpm=100, root=55, sw=0, prog=[(0,'m'),(-4,'M'),(3,'M'),(-2,'M')], kick="x...x...x...x...", snare="...x..x....x..x.", clap="", hat="x.x.x.x.x.x.x.x.", oh="..............x.",
   bass="0..0..0.0..0..7.", bi="finger", ch="...x..x....x..x.", ci="pluck", lead=["7..7..8.7..5..3.","c..a..8.7..8..5."], li="flutepad"),
 "tropis": dict(bpm=114, root=60, sw=.06, prog=[(0,'M'),(-5,'M'),(-3,'m'),(5,'M')], kick="x...x...x...x...", snare="", clap="....x.......x...", hat="..x...x...x...x.", oh="..x...x...x...x.",
   bass="0..0..4.7..7..4.", bi="finger", ch="x..x..x.x..x..x.", ci="marimba", lead=["4.7.9.7.c...9.7.","c.9.7.4.7.9.c..."], li="steel"),
 "synthwave": dict(bpm=118, root=57, sw=0, prog=[(0,'m'),(-4,'M'),(-2,'M'),(3,'M')], kick="x...x...x...x...", snare="....x.......x...", clap="....x.......x...", hat="x.x.x.x.x.x.x.x.", oh="",
   bass="0.0.0.0.0.0.0.c.", bi="saw", ch="x...............", ci="pad", lead=["0.3.7.c.7.3.0.3.","c...f...e.c.a.7."], li="saw"),
}
OLD = {"festival": 0, "bounce": 1, "breakbeat": 2}   # gaya 128 BPM dari musik_trust.py
ALL = list(G) + list(OLD)
bpm_of = lambda g: 128 if g in OLD else G[g]["bpm"]


def make(name, out, seed=1, drop=6, cuts=()):
    if name in OLD:
        s = seed - seed % 3 + OLD[name]
        subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "musik_trust.py"), out, "15", "128", str(s), str(drop), ",".join(map(str, cuts))], check=True)
        return
    g = G[name]; beat = 60 / g["bpm"]; N = int(BEATS * beat * SR); rng = np.random.default_rng(seed * 13 + len(name))
    root = g["root"] + [0, 2, -2, 1, -1][seed % 5]
    B = {k: np.zeros((N, 2)) for k in ("dr", "ba", "mu")}
    tt = lambda d: np.arange(int(d * SR)) / SR
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)

    def add(bus, x, b, v=1., pan=0.):
        i = int(b * beat * SR)
        if 0 <= i < N:
            x = x[:N - i] * v; B[bus][i:i + len(x), 0] += x * np.cos((pan + 1) * np.pi / 4); B[bus][i:i + len(x), 1] += x * np.sin((pan + 1) * np.pi / 4)

    def band(x, lo, hi):
        f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-9
        return np.fft.irfft(np.fft.rfft(x) / (1 + (lo / f) ** 4) / (1 + (f / hi) ** 4), len(x))

    def harm(f, t, amps, k=0.):  # aditif; k = nada tinggi lebih cepat padam
        return sum(a * np.sin(2 * np.pi * f * (n + 1) * t) * np.exp(-t * k * n) for n, a in enumerate(amps) if a and f * (n + 1) < 15000)

    def fin(x, t, atk=.004, rel=.02):
        return x * np.minimum(1, t / atk) * np.minimum(1, (t[-1] - t) / rel)
    saw = [1 / (n + 1) for n in range(24)]; sq = [1 / (n + 1) if n % 2 == 0 else 0 for n in range(20)]

    def inst(kind, m, d):
        f = hz(m)
        if kind == "808": t = tt(max(d, .9)); return fin(np.tanh(1.8 * np.sin(2 * np.pi * np.cumsum(f * (1 + 1.2 * np.exp(-t * 35))) / SR)) * np.exp(-t * 2.4), t)
        if kind == "slap": t = tt(min(d, .3)); return fin(harm(f, t, saw[:14], 3.5) * np.exp(-t * 6) + .25 * band(rng.standard_normal(len(t)), 1500, 5000) * np.exp(-t * 120), t, .002)
        if kind == "finger": t = tt(min(d * 1.1, .5)); return fin(harm(f, t, [1, .5, .25, .12, .06], 2) * np.exp(-t * 3.5), t, .006)
        if kind == "clav": t = tt(.16); return fin(harm(f, t, sq, 2.5) * np.exp(-t * 13), t, .001)
        if kind == "organ": t = tt(.2); return fin(harm(f, t, [1, .7, .5, .35, 0, .2, 0, .2]) * .6, t)
        if kind == "pluck": t = tt(.4); return fin(harm(f, t, saw[:12], 5) * np.exp(-t * 8), t, .002)
        if kind == "marimba": t = tt(.6); return fin(np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .4 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 28), t, .002) * 1.2
        if kind == "steel": t = tt(.9); return fin((np.sin(2 * np.pi * f * t) + .6 * np.sin(4.01 * np.pi * f * t) * np.exp(-t * 3) + .25 * np.sin(6.03 * np.pi * f * t) * np.exp(-t * 6)) * np.exp(-t * 4), t, .003)
        if kind == "bell": t = tt(1.4); return fin(np.sin(2 * np.pi * f * t + 2.2 * np.exp(-t * 5) * np.sin(2 * np.pi * f * 3.5 * t)) * np.exp(-t * 3), t, .002)
        if kind == "pad": t = tt(d); return fin(sum(harm(f * q, t, saw[:10], .2) for q in (.995, 1, 1.006)) * .35, t, .03, .12)
        t = tt(d * 1.05); vib = 2 * np.pi * np.cumsum(f * (1 + .007 * np.sin(2 * np.pi * 5.8 * t) * np.minimum(1, t * 6))) / SR
        if kind == "suling": return fin((np.sin(vib) + .28 * np.sin(2 * vib) + .1 * np.sin(3 * vib)) + .07 * band(rng.standard_normal(len(t)), 2000, 7000), t, .025, .04)
        if kind == "flutepad": return fin(np.sin(vib) + .4 * np.sin(2 * vib) + .22 * np.sin(3 * vib) + .15 * np.sin(4 * vib), t, .012, .04)
        if kind == "brass": return fin(sum(np.sin(n * vib) / n ** 1.1 * np.minimum(1, t / (.01 + .008 * n)) for n in range(1, 12)) * .8, t, .008, .03)
        return fin(sum(harm(f * q, t, saw[:16]) for q in (.997, 1.004)) * .5 * np.exp(-t * 1.5), t, .005, .03)
    ck = {}
    def note(kind, m, d):
        k = (kind, m, round(d, 3))
        if k not in ck: ck[k] = inst(*k)
        return ck[k]
    nz = lambda d: rng.standard_normal(int(d * SR))
    t = tt(.3); KICK = np.sin(2 * np.pi * np.cumsum(48 + 110 * np.exp(-t * 34)) / SR) * np.exp(-t * 9) + .2 * np.exp(-t * 400)
    t = tt(.2); SN = band(nz(.2), 900, 9000) * np.exp(-t * 20) * 1.1 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 26) * .7
    t = tt(.25); CL = band(nz(.25), 900, 7000) * (np.exp(-t * 20) * .5 + sum(np.where(t >= o, np.exp(-np.maximum(t - o, 0) * 130), 0) for o in (0, .011, .022)))
    HH = band(nz(.06), 7000, 16000) * np.exp(-tt(.06) * 60); OH = band(nz(.25), 6500, 16000) * np.exp(-tt(.25) * 14); CR = band(nz(1.6), 3500, 15000) * np.exp(-tt(1.6) * 3)
    t = tt(.28); DUM = np.sin(2 * np.pi * np.cumsum(95 + 90 * np.exp(-t * 14)) / SR) * np.exp(-t * 11)
    t = tt(.14); TAK = np.sin(2 * np.pi * np.cumsum(430 + 160 * np.exp(-t * 50)) / SR) * np.exp(-t * 34) + band(nz(.14), 1800, 6000) * np.exp(-t * 60) * .6
    hx = lambda c: int(c, 16)
    tri = {"m": (0, 3, 7), "M": (0, 4, 7), "m7": (0, 3, 7, 10), "7": (0, 4, 7, 10)}
    for st in range(BEATS * 4):
        b = st / 4; p = st % 16; bar = st // 16; pre = b < drop
        if drop - 1 <= b < drop or b >= BEATS - 1: continue     # jeda sebelum drop, ruang untuk akor penutup
        bs = b + (g["sw"] / 2 if st % 2 else 0); on = lambda k: k in g and g[k] and g[k][p] not in "."
        if on("kick"): add("dr", KICK, bs, .7 if pre else 1)
        if on("snare"): add("dr", SN, bs, (.22 if g["snare"][p] == "g" else .8) * (.6 if pre else 1), .05)
        if on("clap"): add("dr", CL, bs, .4 if pre else .7)
        if on("hat"): add("dr", HH, bs, (.5 if p % 4 else .8) * (.6 if pre else .9), .3)
        if on("oh") and not pre: add("dr", OH, bs, .45, -.3)
        if on("ken"): add("dr", DUM if g["ken"][p] == "d" else TAK, bs, (.95 if g["ken"][p] == "d" else .6) * (.75 if pre else 1), -.2 if p % 2 else .2)
        r, q = g["prog"][bar % 4]
        c = g["bass"][p]
        if c != ".":
            iv = (3 if q[0] == "m" else 4) if c in "34" else hx(c); m = root - 24 + r + iv; m += 12 if m < 29 else 0
            ln = next((k for k in range(1, 17) if g["bass"][(p + k) % 16] != "."), 4)
            add("ba", note(g["bi"], m, ln * beat / 4), bs, .55 if pre else 1)
        if g["ch"][p] == "x":
            d = 4 * beat if g["ci"] == "pad" else beat / 2
            if g["ci"] == "pad": d = min(d, (BEATS - 1 - b) * beat, ((drop - 1 - b) * beat if pre else 99))
            for k, iv in enumerate(tri[q]):
                m = root + 12 + (r + iv) % 12 - (12 if root > 58 else 0)
                add("mu", note(g["ci"], m, d), bs, .2 if pre else .3, (k - 1) * .45)
        which = 1 if any(b >= x for x in cuts[:1]) and bar % 2 else 0    # melodi berkembang setelah adegan pertama
        L = g["lead"][which]; c = L[p]
        if c != ".":
            ln = next((k for k in range(1, 17) if L[(p + k) % 16] != "."), 4)
            iv = hx(c)
            if name == "koplo" and r == -5 and iv == 10: iv = 11   # nada penuntun di akor V
            m = root + 12 + iv; m += 12 if m < 64 else 0
            x = note(g["li"], m, ln * beat / 4); v = .3 if pre else .46
            add("mu", x, bs, v, -.1); add("mu", x, bs + .75, v * .25, .6)
    for h in (0, drop, *cuts): add("dr", CR, h, .45 if h else .25, .2)
    for h in (drop, *cuts):
        for k in range(4): add("dr", TAK if name == "koplo" else SN, h - 1 + k / 4, .25 + .17 * k, (k - 1.5) * .3)
    e = BEATS - 1; r, q = g["prog"][0]   # penutup: hentakan ke nada dasar, terasa selesai
    for iv in tri[q]: add("mu", note("pluck" if g["ci"] == "pad" else g["ci"], root + 12 + iv, beat), e, .6)
    add("mu", note(g["li"], root + 24, beat * .9), e, .45); add("ba", note(g["bi"], root - 12, beat * .9), e, 1); add("dr", KICK, e, 1); add("dr", CL, e, .7)
    lo = B["ba"]; rms = lambda x: np.sqrt((x[int(drop * beat * SR):] ** 2).mean()) + 1e-9
    mix = B["dr"] / rms(B["dr"]) * 1. + lo / rms(lo) * .75 + B["mu"] / rms(B["mu"]) * .95
    ir = nz(.7)[:, None] * np.exp(-tt(.7) * 8)[:, None]; n = N + len(ir); w = np.fft.irfft(np.fft.rfft(B["mu"], n, axis=0) * np.fft.rfft(ir, n, axis=0), n, axis=0)[:N]
    mix += w / rms(w) * .16
    F = np.fft.rfftfreq(N, 1 / SR) + 1e-9; mix = np.fft.irfft(np.fft.rfft(mix, axis=0) / (1 + (30 / F[:, None]) ** 6), N, axis=0)
    mix = np.tanh(mix / rms(mix) * .27 * 1.15); mix *= .70 / np.abs(mix).max()
    with wave.open(out, "wb") as wv:
        wv.setparams((2, 2, SR, 0, "NONE", "")); wv.writeframes((mix * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    a = sys.argv
    make(a[1], a[2], int(a[3]) if len(a) > 3 else 1, int(a[4]) if len(a) > 4 else 6, tuple(float(x) for x in a[5].split(",")) if len(a) > 5 else (15, 25))
