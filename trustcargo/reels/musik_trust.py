"""Musik orisinal Trust Cargo (disintesis dari nol, bebas royalti): dance-pop energik 128 BPM.

Susunan: pembuka langsung berketuk + riser + snare roll -> DROP -> aksen di tiap pergantian adegan -> penutup.
Berbeda karakter dari musik Best Cargo (progresi, tempo, dan bunyi sendiri).

Usage: python3 -I musik_trust.py out.wav detik [bpm] [seed] [drop] [aksen]
  seed   nada dasar, melodi, dan gaya: seed % 3 -> 0 festival house, 1 future bounce, 2 breakbeat pop
  drop   ketukan ke berapa drop masuk (default 8)
  aksen  ketukan pergantian adegan dipisah koma, mis. 14,20,26
"""
import sys, wave
import numpy as np

arg = lambda i, d: sys.argv[i] if len(sys.argv) > i else d
out, secs = sys.argv[1], float(sys.argv[2])
bpm, seed = float(arg(3, 128)), int(arg(4, 1))
drop = int(arg(5, 8))
hits = [float(x) for x in arg(6, "").split(",") if x]
SR = 44100
N = int(SR * secs)
beat = 60 / bpm
total = secs / beat
nbeat = int(np.ceil(total - 1e-6))
rng = np.random.default_rng(seed * 7 + 11)
style = seed % 3
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR
bus = {k: np.zeros((N, 2)) for k in ("drum", "bass", "synth", "fx")}


def add(name, sig, b, g=1., pan=0.):
    """Tempel bunyi pada ketukan b. sig mono atau stereo, pan -1..1."""
    i = int(b * beat * SR); j = min(N, i + len(sig))
    if i >= N or i < 0: return
    if sig.ndim == 1:
        sig = np.stack([sig * np.cos((pan + 1) * np.pi / 4), sig * np.sin((pan + 1) * np.pi / 4)], 1) * 1.2
    bus[name][i:j] += sig[:j - i] * g


def filt(x, lo=0, hi=20000, soft=.25):
    """Band-pass halus lewat FFT."""
    f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-9
    h = 1 / (1 + (f / hi) ** (2 / soft))
    if lo: h = h / (1 + (lo / f) ** (2 / soft))
    return np.fft.irfft(np.fft.rfft(x, axis=0) * (h if x.ndim == 1 else h[:, None]), len(x), axis=0)


def tail(x, d=.006):
    n = min(len(x), int(d * SR)); x = x.copy(); r = np.linspace(1, 0, n)
    x[-n:] *= r if x.ndim == 1 else r[:, None]
    return x


def saw(f, t, ph=0.):
    """Gergaji band-limited: hanya harmonik di bawah 15 kHz."""
    k = np.arange(1, max(2, min(40, int(15000 / f))) + 1)
    return sum(np.sin(2 * np.pi * f * n * t + ph * n) / n for n in k) * .6


# ---------- drum ----------
def _kick():
    t = T(.34); f = 47 + 120 * np.exp(-t * 32) + 500 * np.exp(-t * 260)
    return tail(np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8.5) * 2.2))


def _clap():
    t = T(.28); x = rng.standard_normal(len(t)); e = np.exp(-t * 17) * .6
    for d in (0, .011, .022): e += np.where(t >= d, np.exp(-(t - d) * 130), 0)
    return tail(filt(x * e, 900, 9000)) * .75


def _snare():
    t = T(.2); x = filt(rng.standard_normal(len(t)), 1200, 11000) * np.exp(-t * 20)
    return tail(x * .8 + np.sin(2 * np.pi * (185 + 90 * np.exp(-t * 60)) * t) * np.exp(-t * 24) * .8)


def _hat(d):
    t = T(d * 5); return tail(filt(rng.standard_normal(len(t)), 7500, 17000) * np.exp(-t / d))


def _crash():
    t = T(1.8)
    return np.stack([tail(filt(rng.standard_normal(len(t)), 3500, 15000) * np.exp(-t * 2.8), .1) for _ in "LR"], 1)


KICK, CLAP, SNARE, HC, HO, CRASH = _kick(), _clap(), _snare(), _hat(.018), _hat(.07), _crash()

# ---------- harmoni ----------
root = [57, 55, 59, 54, 56, 58, 60][seed % 7]  # minor natural
# akor relatif nada dasar minor; semuanya beda dari I-V-vi-IV Best Cargo
prog = [[(0, 'm'), (-4, 'M'), (3, 'M'), (-2, 'M')],
        [(-4, 'M'), (-2, 'M'), (0, 'm'), (3, 'M')],
        [(0, 'm'), (5, 'm'), (-4, 'M'), (-2, 'M')]][(seed // 3) % 3]
tri = {'m': (0, 3, 7), 'M': (0, 4, 7)}
PENTA = [0, 3, 5, 7, 10]


def chord(b):
    r, q = prog[int(b // 4) % 4]
    return r, [r + x for x in tri[q]]


def voicing(b):
    """Akor dirapatkan ke satu wilayah nada supaya perpindahannya mulus."""
    return sorted(root + 12 + (n - 3) % 12 + 3 for n in chord(b)[1])


def stab(notes, d, bright=6000):
    """Supersaw stereo."""
    t = T(d); s = np.zeros((len(t), 2))
    for m in notes:
        for k, det in enumerate((-.14, -.08, -.03, .03, .08, .14)):
            s[:, k % 2] += saw(mid(m + det), t, rng.random() * 6.28)
    e = np.minimum(1, t / .004) * np.exp(-t / (d * .7))
    return tail(filt(s, 180, bright) * e[:, None], .015) / (len(notes) * 1.6)


def lead(m, d):
    t = T(d); f = mid(m)
    if style == 1:   # 'vokal' sintetis: gergaji lewat dua forman, nada meluncur naik
        f2 = f * 2 ** (-2 * np.exp(-t * 45) / 12)
        ph = 2 * np.pi * np.cumsum(f2) / SR
        x = sum(np.sin(ph * n) / n for n in range(1, 16))
        x = filt(x, 600, 1300) * 1.1 + filt(x, 2300, 3300) * .9 + x * .22
    elif style == 2:  # brass pendek
        x = saw(f, t) + saw(f * 1.004, t, 1.) ; x = filt(x, 200, 3800) * .7
    else:             # pluck cerah
        x = saw(f, t) * .6 + np.sin(2 * np.pi * f * 2 * t) * .4 * np.exp(-t * 14)
    return tail(x * np.minimum(1, t / .004) * np.exp(-t / (d * .55)), .01)


def bassnote(m, d):
    t = T(d); f = mid(m)
    if style == 1: f = f * 2 ** (5 * np.exp(-t * 40) / 12)
    ph = 2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR
    x = np.sin(ph) + .55 * np.sin(2 * ph) + .32 * np.sin(3 * ph) + .2 * np.sin(4 * ph) + .1 * np.sin(6 * ph)
    return tail(np.tanh(x * 1.5) * np.minimum(1, t / .004) * np.exp(-t / (d * 1.4)), .012)


# hook melodi 2 bar, diulang supaya mudah diingat; nada kuat = nada akor
RHY = [[0, .75, 1.5, 2, 2.75, 3.5, 4, 4.75, 5.5, 6, 6.5, 7],
       [0, .5, 1.25, 2, 2.5, 3.25, 4, 4.5, 5.25, 6, 6.75, 7.25],
       [0, .75, 1.5, 2.5, 3, 4, 4.75, 5.5, 6.5, 7, 7.5]][style]
walk = np.cumsum(rng.choice([-1, 1, 1, -1, 2, -2, 0], len(RHY)))


def note(i, b):
    lad = sorted({root + 24 + o + p for o in (-12, 0, 12) for p in PENTA})
    m = lad[int(np.clip(6 + walk[i] - walk.mean(), 3, 11))]
    if i % 2 == 0:
        ct = [root + 12 * o + c for o in (1, 2, 3) for c in chord(b)[1]]
        m = min(ct, key=lambda c: abs(c - m))
    return m


STAB = [[0, .75, 1.5, 2.5, 3.25], [.5, 1.5, 2.5, 3.5], [0, .75, 1.5, 2, 2.75, 3.5]][style]
BASS = [[.5, 1.5, 2.5, 3.5, 3.75], [0, .75, 1.5, 2.25, 3, 3.5], [0, .5, .75, 1.5, 2, 2.5, 3.25, 3.5]][style]
KICKS = [[0, 1, 2, 3], [0, 1, 2, 3], [0, .75, 2, 2.5]][style]

# ---------- susun ----------
kicks = []
for b in range(nbeat):
    pre, q, bar0 = b < drop, b % 4, b - b % 4
    gap = b == drop - 1   # jeda sebelum drop
    last = b >= total - 1.01
    if not gap and not last:
        for k in ([q] if pre else KICKS):
            if int(k) == q: add("drum", KICK, bar0 + k, .85 if pre else 1.); kicks.append(bar0 + k)
        if q % 2: add("drum", CLAP, b, .55 if pre else .8)
        if q % 2 and style == 2 and not pre: add("drum", SNARE, b, .7)
    for s in range(4):
        if gap or last: break
        if s == 2: add("drum", HO, b + .5, .20 if pre else .34, .15)
        else: add("drum", HC, b + s / 4, (.10 if s else .16) * (1 if pre else 1.4), -.3 if s == 1 else .3)
    if not pre and b % 8 == 7 and not last:   # fill
        for s in (0, .25, .5, .75): add("drum", SNARE, b + s, .25 + s * .4, s - .4)
if drop >= 4:   # snare roll
    ln = min(4, drop // 2)
    p = drop - ln
    while p < drop - .5:
        x = (p - drop + ln) / ln
        add("drum", SNARE, p, .12 + .38 * x); p += .5 if x < .5 else .25

for bar0 in range(0, nbeat, 4):
    r, _ = chord(bar0); v = voicing(bar0)
    for p in STAB:
        b = bar0 + p
        if b >= total - 1 or drop - 1 <= b < drop: continue
        x = min(1, b / max(drop, 1))
        s = stab(v, beat * .55, 900 + 2600 * x) if b < drop else stab(v + [v[0] + 12], beat * .6, 7500)
        add("synth", s, b, .5 if b < drop else .62)
    for p in BASS:
        b = bar0 + p
        if b >= total - 1 or drop - 1 <= b < drop: continue
        low = root - 24 + (r if r > -4 else r + 12) + (12 if p == BASS[-1] else 0)
        add("bass", bassnote(low if mid(low) > 41 else low + 12, beat * .48), b, .3 if b < drop else .6)
for b0 in range(0, nbeat, 8):
    for i, p in enumerate(RHY):
        b = b0 + p
        if b >= total - 1 or drop - 1 <= b < drop: continue
        d = beat * .5
        g = .2 if b < drop else .34
        add("synth", lead(note(i, b), d), b, g, -.15)
        add("synth", lead(note(i, b), d), b + .75, g * .28, .7 if i % 2 else -.7)   # echo ping-pong

# riser, impact, aksen adegan
def riser(nb):
    t = T(nb * beat); x = t / t[-1]; n = rng.standard_normal(len(t))
    lo, hi = filt(n, 400, 2500), filt(n, 3000, 14000)
    tone = np.sin(2 * np.pi * np.cumsum(220 * 2 ** (x * 2.2)) / SR) * .3
    return tail((lo * (1 - x) + hi * x + tone) * x ** 2, .02)


def boom():
    t = T(.9); return tail(np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t * 9)) / SR) * np.exp(-t * 4.5), .05)


if drop >= 4: add("fx", riser(min(drop - .25, 6)), drop - min(drop - .25, 6) - .25, .34)
for b, g in [(0, .5), (drop, 1.)] + [(h, .6) for h in hits]:
    add("fx", CRASH, b, .30 * g); add("fx", boom(), b, .5 * g)
for h in hits:
    add("fx", riser(1), h - 1, .16)
# penutup: satu hentakan akor
e = total - 1
v = voicing(e)
add("synth", stab(v + [v[0] + 12], beat * 1.0, 8000), e, .8); add("drum", KICK, e, 1.); add("drum", CLAP, e, .7)
add("bass", bassnote(root - 12 + chord(e)[0], beat * .9), e, .6)

# ---------- mixing ----------
duck = np.ones(N)
for b in kicks:
    i = int(b * beat * SR); n = int(beat * .62 * SR); j = min(N, i + n)
    if i < N: duck[i:j] = np.minimum(duck[i:j], (.22 + .78 * np.linspace(0, 1, n) ** 1.3)[:j - i])
ir_t = T(1.1)
ir = np.stack([filt(rng.standard_normal(len(ir_t)), 350, 7000) * np.exp(-ir_t * 5.5) for _ in "LR"], 1); ir /= np.sqrt((ir ** 2).sum(0))


def reverb(x):
    n = N + len(ir)
    return np.fft.irfft(np.fft.rfft(x, n, axis=0) * np.fft.rfft(ir, n, axis=0), n, axis=0)[:N]


synth = filt(bus["synth"], 170, 17000)
synth = synth + reverb(synth) * .22
# speaker HP hampir tidak memutar nada di bawah 150 Hz: melodi & perkusi atas harus tetap menonjol
drum = bus["drum"] * .62 + filt(bus["drum"], 1000, 18000) * .9
mix = drum + bus["bass"] * duck[:, None] * .42 + synth * duck[:, None] * 1.9 + (bus["fx"] + reverb(bus["fx"]) * .15) * .8
mix = filt(mix, 28, 18500)
mix = mix / np.sqrt((mix[int(drop * beat * SR):] ** 2).mean()) * .27   # kekerasan sama untuk semua seed
mix = np.tanh(mix * 1.15)
mix *= .70 / np.abs(mix).max()  # ruang supaya tidak pecah setelah dikompres AAC
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
