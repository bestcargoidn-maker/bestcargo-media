"""Musik asli gaya kalender-sobek: ukulele, bas, tepuk tangan, suara kertas sobek, terompet & kembang api. usage: music_kalender.py out.wav secs"""
import sys, wave, numpy as np
out, secs = sys.argv[1], float(sys.argv[2])
sr = 44100; N = int(sr*secs); M = np.zeros((N, 2)); rng = np.random.default_rng(2027); b = .5   # 120 bpm
TEARS, BIG, CLOSE = (2, 4, 6, 8, 10, 11, 12, 13), 13.0, 19.5
def add(x, t, g=1., pan=.5):
    i = int(t*sr)
    if i >= N: return
    x = x[:N-i]; M[i:i+len(x), 0] += x*g*(1-pan)*2; M[i:i+len(x), 1] += x*g*pan*2
hz = lambda m: 440*2**((m-69)/12)
def uke(m, d=.8):
    p = int(sr/hz(m)); n = int(d*sr); y = np.zeros(n); y[:p] = np.convolve(rng.uniform(-1, 1, p), np.ones(3)/3, 'same')
    for s in range(p, n, p):
        v = y[s-p:s]; y[s:s+p] = (.494*(v+np.roll(v, 1)))[:n-s]
    return y
def bass(m, d=.42):
    t = np.arange(int(d*sr))/sr; f = hz(m); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*4)*np.minimum(1, t/.006)
def brass(m, d):
    t = np.arange(int(d*sr))/sr; ph = 2*np.pi*hz(m)*t + .05*np.sin(2*np.pi*5.5*t)*np.minimum(1, t*3)
    return sum(np.sin(k*ph)/k**1.25*np.minimum(1, t/(.02+.012*k)) for k in range(1, 9))*np.minimum(1, (d-t)/.06)*(.7+.3*np.exp(-t*6))
def noise(n, k):
    return rng.standard_normal(int(n*sr))*np.exp(-np.arange(int(n*sr))/sr*k)
def hp(x): return np.diff(x, prepend=0)
def kick():
    t = np.arange(int(.3*sr))/sr; return np.sin(2*np.pi*np.cumsum(50+80*np.exp(-t*32))/sr)*np.exp(-t*11)
def clap():
    y = np.zeros(int(.2*sr))
    for d in (0, .011, .022): x = hp(noise(.16, 30)); i = int(d*sr); y[i:i+len(x)] += x
    return y
def tear():
    n = int(.32*sr); g = np.repeat(rng.uniform(.1, 1, n//180+1), 180)[:n]; return hp(rng.standard_normal(n))*g*np.hanning(n)
def boom():
    low = np.convolve(noise(1.1, 4), np.ones(220)/220, 'same')*9; n = len(low)
    return low + hp(rng.standard_normal(n))*(rng.random(n) > .996)*np.exp(-np.arange(n)/sr*2)*2.2
ch = [(52, [64,68,71,76]), (49, [64,68,73,76]), (57, [64,69,73,76]), (59, [63,66,71,75])]      # E C#m A B
bar = 0
while bar*2 < secs:
    r, c = ch[bar % 4]
    for s in range(8):
        t = bar*2 + s*.25
        cd, full = 10 <= t < BIG, BIG <= t < CLOSE
        if cd:                                        # hitung mundur: cuma kick + roll
            if s % 2 == 0: add(kick(), t, .7)
            add(hp(noise(.06, 50)), t, .03+.05*(t-10)/3); continue
        if s in (0, 2, 3, 5, 6):                      # pola genjrengan
            for k, m in enumerate(c if s != 3 else c[::-1]): add(uke(m), t+k*.012, .17, .32+.1*k)
        if s in (0, 3, 4, 6): add(bass(r-12+(7 if s == 6 else 0)), t, .42)
        if s in (0, 4) and t >= 2: add(kick(), t, .6)
        if s in (2, 6) and t >= 2: add(clap(), t, .24 if full else .15, .55)
        if full: add(hp(noise(.04, 70)), t+.125, .07, .7)
    bar += 1
# siulan kecil bagian awal
for t, m in ((2.5,76),(2.75,80),(3,83),(3.5,80),(4.5,80),(4.75,76),(5,73),(6.5,76),(6.75,81),(7,85),(7.5,81),(8.5,83),(8.75,87),(9,90),(9.5,83)):
    q = np.arange(int(.3*sr))/sr; add(np.sin(2*np.pi*hz(m)*q+.15*np.sin(2*np.pi*6*q))*np.exp(-q*7)*np.minimum(1, q/.01), t, .16, .65)
# terompet
for t, m, d in ((13,76,.3),(13.33,76,.15),(13.5,80,.24),(13.75,83,.24),(14,85,.7),(14.75,83,.24),(15,80,.45),(15.5,76,.45),(16,76,.3),(16.5,81,.45),(17,85,.45),(17.5,81,.45),(18,83,.7),(18.75,87,.24),(19,83,.4),(20,80,.4),(20.5,83,.4),(21,88,1.5)):
    add(brass(m, d), t, .105, .42); add(brass(m-12, d), t, .05, .6)
for t in TEARS + (CLOSE,): add(tear(), t-.05, .3)
for t, p in ((13.1,.3),(14.1,.7),(15.1,.2),(16.2,.75),(17.3,.4),(18.4,.65)): add(boom(), t, .3, p)
f = int(1.5*sr); M[-f:] *= np.linspace(1, 0, f)[:, None]
M = np.tanh(M*1.3); M *= .82/np.abs(M).max()
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((M*32767).astype(np.int16).tobytes()); w.close()
