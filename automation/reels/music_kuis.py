"""Musik asli gaya kuis: marimba + pizzicato + shaker, detik tebakan dan 'ding' jawaban. usage: music_kuis.py out.wav secs"""
import sys, wave, numpy as np
out, secs = sys.argv[1], float(sys.argv[2])
sr = 44100; N = int(sr*secs); M = np.zeros((N, 2)); rng = np.random.default_rng(29)
T1, T2 = 5.0, 8.0            # hitung mundur mulai / jawaban terbuka
def add(x, t, g=1., pan=.5):
    i = int(t*sr)
    if i >= N: return
    x = x[:N-i]; M[i:i+len(x), 0] += x*g*(1-pan)*2; M[i:i+len(x), 1] += x*g*pan*2
hz = lambda m: 440*2**((m-69)/12)
def mar(m, d=.22):
    t = np.arange(int(.9*sr))/sr; f = hz(m)
    return (np.sin(2*np.pi*f*t)*np.exp(-t/d) + .35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t/.05))*np.minimum(1, t/.002)
def piz(m):
    t = np.arange(int(.5*sr))/sr; f = hz(m)
    return sum(np.sin(2*np.pi*f*k*t)/k**1.6 for k in range(1, 6))*np.exp(-t/.13)*np.minimum(1, t/.004)
def noise(d, n=.12):
    x = np.diff(rng.standard_normal(int(n*sr)), prepend=0); return x*np.exp(-np.arange(len(x))/sr/d)
def kick():
    t = np.arange(int(.3*sr))/sr; return np.sin(2*np.pi*np.cumsum(48+70*np.exp(-t*30))/sr)*np.exp(-t*10)
def bell(m, d=.9):
    t = np.arange(int(2*sr))/sr; f = hz(m)
    return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/.2))*np.exp(-t/d)
def wood(f):
    t = np.arange(int(.12*sr))/sr; return np.sin(2*np.pi*f*t)*np.exp(-t/.025)
b = 60/112; e = b/2; sw = e*.16
ch = [(55,[67,71,74]),(52,[64,67,71]),(57,[69,72,76]),(50,[66,69,74])]   # G Em Am D
mel = [[0,None,1,2,None,1,2,None],[2,1,None,0,None,1,None,2],[0,1,2,None,2,None,1,0],[2,None,2,1,0,None,1,None]]
bar = 0
while bar*4*b < secs:
    root, c = ch[bar % 4]
    for s in range(8):
        t = bar*4*b + s*e + (sw if s % 2 else 0)
        quiet = T1 <= t < T2-.05
        if not quiet:
            n = mel[(bar + bar//4) % 4][s]
            if n is not None: add(mar(c[n]+(12 if (bar//4) % 2 and s > 4 else 0)), t, .34, .35+.04*s)
            add(noise(.02), t, .05 if s % 2 else .03, .7)
            if s in (0, 4): add(kick(), t, .55)
            if s in (2, 6): add(noise(.05), t, .11, .45); add(mar(c[0], .1), t, .12, .7)
        if s in (0, 3, 4, 7): add(piz(root-12+(7 if s in (3, 7) else 0)), t, .2 if quiet else .36)
    bar += 1
for k in range(3):
    add(wood(1250), T1+k, .5); add(wood(900), T1+k+.5, .35)
for i in range(16): add(noise(.03), T2-.8+i*.05, .02+.007*i)
for i, m in enumerate((79, 83, 86, 91)): add(bell(m), T2+i*.07, .16, .35+.1*i)
for t in (11.6, 15.9, 19.5): add(bell(86, .4), t, .07)
f = int(1.5*sr); M[-f:] *= np.linspace(1, 0, f)[:, None]
M = np.tanh(M*1.4); M *= .82/np.abs(M).max()
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((M*32767).astype(np.int16).tobytes()); w.close()
