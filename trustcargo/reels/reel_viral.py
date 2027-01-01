"""Trust Cargo Reels gaya VIRAL 1080x1920 (14-19 dtk, 32 ketukan; tempo ikut musik), dibuat supaya orang berhenti scroll lalu CHAT WA.

Usage: python3 -I trustcargo/reels/reel_viral.py spec.json out.mp4     (menulis juga sampul out.jpg)
       ONLY=0,3,7 python3 -I ...   -> hanya frame detik itu, di out.mp4.frames/

format "chat"  : pesan yang salah dicoret -> chat bolak-balik melelahkan -> 1 pesan yang benar -> ajakan chat
  {"format":"chat","tag":"..","hook":"Stop chat admin|kayak gini!","bad_msg":"..","bad_title":"..|..",
   "bad":[["me|ad","teks","10.02"],...maks 5],"good_title":"..|..","good":["baris pesan",...maks 5],"good_time":"10.00",
   "reply":"balasan admin","end":"..|..","save":"..","cover":"..|..","musik":"funk","seed":5}
format "salah" : 3 kesalahan -> yang benar
  {"format":"salah","tag":"..","hook":"..|..","icon":"📦","items":[{"icon":"🔋","salah":"..","benar":".."} x3],
   "end":"..|..","save":"..","cover":"..|..","musik":"tropis","seed":8}

musik: salah satu dari musik_genre.ALL. Ditolak kalau sudah dipakai di 6 Reels terakhir (dibaca dari "musik <genre>" di reels_log.csv).
ZONA AMAN IKLAN: semua teks penting ada di y 270-1250. Bagian bawah Reels tertutup caption & tombol iklan.
"""
import json, os, shutil, subprocess, sys, wave
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import render as R  # noqa: E402
sys.path.insert(0, HERE)
import musik_genre as MG  # noqa: E402

FPS = 30
esc = R.esc
TIM = {"chat": dict(drop=6, cuts=[15, 25]), "salah": dict(drop=6, cuts=[12, 18, 25])}
LIMIT = dict(hook=36, bad_msg=34, bad_title=40, good_title=40, reply=56, end=44, save=48, cover=44, tag=24)


def two(s):
    a, *b = esc(s).split("|")
    return a + (f"<em>{b[0]}</em>" if b else "")


CSS = R.BASE_CSS.replace("height:1350px", "height:1920px") + f"""
.c.v{{background:linear-gradient(165deg,#6A3DF5 0,#3C5BFF 48%,#12BDEB 100%)}}
.bl{{border-radius:50%;filter:blur(40px)}}
.ray{{left:-700px;top:-300px;width:2480px;height:2480px;background:repeating-conic-gradient(rgba(255,255,255,.075) 0 9deg,transparent 9deg 18deg);border-radius:50%}}
.sc{{left:0;top:0;width:1080px;height:1920px;opacity:0}}
.big{{left:60px;right:60px;text-align:center;color:#fff;font-weight:900;line-height:1.04;letter-spacing:-2px;text-shadow:0 8px 0 rgba(30,15,110,.38),0 24px 44px rgba(20,10,80,.35)}}
.big em{{display:block;font-style:normal;color:#A8FFE9}}
.tg{{left:0;right:0;text-align:center}} .tg span{{display:inline-block;background:#fff;color:#5A35E8;font-weight:900;font-size:34px;letter-spacing:2px;padding:16px 34px;border-radius:40px;box-shadow:0 8px 0 rgba(30,15,110,.3)}}
.bub{{position:relative;font-weight:700;color:#10231b;border-radius:30px;box-shadow:0 4px 0 rgba(0,0,0,.1)}}
.me{{background:#D6FBC8;border-bottom-right-radius:6px;margin-left:auto}} .ad{{background:#fff;border-bottom-left-radius:6px;margin-right:auto}}
.bub i{{font-style:normal;font-size:.62em;color:#6d8579;margin-left:16px;font-weight:600;white-space:nowrap}}
.row{{display:flex;opacity:0}}
.ph{{left:90px;width:900px;height:1500px;border-radius:80px;background:#0b1030;padding:22px;box-shadow:0 50px 100px rgba(15,8,70,.5)}}
.scr{{width:100%;height:100%;border-radius:60px;overflow:hidden;background:#ECE5DC;position:relative}}
.hd{{height:128px;background:#0B6156;display:flex;align-items:center;gap:22px;padding:0 36px;color:#fff;font-weight:800;font-size:40px}}
.hd .av{{width:84px;height:84px;border-radius:50%;background:#fff url(data:image/png;base64,{R.LOGO}) center/88% no-repeat}}
.hd small{{display:block;font-size:25px;font-weight:600;color:#bfe6dd}}
.ms{{padding:30px 28px;display:flex;flex-direction:column;gap:20px}} .ms .bub{{font-size:49px;padding:20px 30px;max-width:86%;line-height:1.22}}
.ms .bub p{{opacity:0}}
.st{{color:#fff;font-weight:900;text-align:center;border-radius:28px;padding:22px 40px;white-space:nowrap}}
.ilu{{left:0;right:0;text-align:center;color:rgba(255,255,255,.85);font-size:24px;font-weight:600}}
.wa{{left:90px;width:900px;height:210px;border-radius:110px;background:linear-gradient(180deg,#3BE477,#17B04F);display:flex;align-items:center;justify-content:center;gap:30px;box-shadow:0 16px 0 #0d8a3a,0 44px 70px rgba(10,20,80,.4);color:#fff}}
.wa .l{{font-size:36px;font-weight:800}} .wa .n{{font-size:80px;font-weight:900;line-height:1;white-space:nowrap}}
.cd{{left:80px;width:920px;border-radius:56px;background:#fff;text-align:center;box-shadow:0 20px 0 rgba(30,15,110,.28),0 60px 90px rgba(20,10,80,.35);padding:150px 50px 54px}}
.cd .t{{font-weight:900;font-size:74px;line-height:1.08;color:#1B1464}}
.ck{{position:absolute;left:50%;top:-105px;margin-left:-105px;width:210px;height:210px;border-radius:50%;color:#fff;display:grid;place-items:center;border:14px solid #fff}}
.ic{{font-size:250px;line-height:1;text-align:center;left:0;right:0;font-family:'Noto Color Emoji'}}
#pr{{left:80px;width:920px;top:270px;display:flex;gap:16px}} #pr b{{flex:1;height:14px;border-radius:9px;background:rgba(255,255,255,.3);overflow:hidden}} #pr b u{{display:block;height:100%;width:0;background:#fff;border-radius:9px}}
#fl{{left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0;z-index:90}}
"""
X = '<svg width="{0}" height="{0}" viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19" stroke="#fff" stroke-width="4.4" stroke-linecap="round"/></svg>'
V = '<svg width="{0}" height="{0}" viewBox="0 0 24 24"><path d="M4 12.5l5.5 5.5L20 6.5" stroke="#fff" stroke-width="4.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BG = ('<div class="a ray" id="ray"></div><div class="a bl" id="b1" style="left:-200px;top:200px;width:620px;height:620px;background:rgba(255,92,200,.38)"></div>'
      '<div class="a bl" id="b2" style="left:600px;top:1150px;width:700px;height:700px;background:rgba(40,255,214,.38)"></div>')


def big(id_, s, top, size):
    return f'<div class="a big fit" id="{id_}" style="top:{top}px;font-size:{size}px">{two(s)}</div>'


def bubble(who, txt, tm=""):
    return f'<div class="row"><div class="bub {who}">{esc(txt)}{f"<i>{esc(tm)}</i>" if tm else ""}</div></div>'


def phone(id_, top, inner):
    return (f'<div class="a ph" id="{id_}" style="top:{top}px"><div class="scr"><div class="hd"><div class="av"></div><div>Admin Trust Cargo'
            f'<small>online</small></div></div><div class="ms">{inner}</div></div></div>')


def ending(s):
    return (f'<div class="a sc" id="E"><div class="a" id="lg" style="left:290px;top:270px;width:500px;height:170px;border-radius:44px;background:#fff url(data:image/png;base64,{R.LOGO}) center/84% no-repeat;box-shadow:0 12px 0 rgba(30,15,110,.28)"></div>'
            + big("et", s["end"], 500, 104)
            + f'<div class="a wa" id="wa" style="top:900px">{R.WA_ICON.format(s=116)}<div><div class="l">Chat WhatsApp, gratis tanya</div><div class="n">{esc(R.WA)}</div></div></div>'
            f'<div class="a ic" id="hand" style="left:850px;right:auto;top:1085px;font-size:150px">👆</div>'
            f'<div class="a tg" id="sv" style="top:1190px"><span style="letter-spacing:0;background:rgba(255,255,255,.18);color:#fff;box-shadow:none;border:3px solid rgba(255,255,255,.5)">{esc(s["save"])}</span></div></div>')


def body_chat(s):
    bad = "".join(bubble(*m) for m in s["bad"][:5])
    good = '<div class="row"><div class="bub me" style="min-width:70%">' + "".join(f"<p>{esc(x)}</p>" for x in s["good"][:5]) + f'<i style="float:right">{esc(s.get("good_time", "10.00"))} ✓✓</i></div></div>' + bubble("ad", s["reply"])
    return (f'<div class="a sc" id="H"><div class="a tg" id="ht" style="top:280px"><span>{esc(s["tag"])}</span></div>' + big("hk", s["hook"], 390, 140)
            + f'<div class="a" id="hb" style="left:70px;right:70px;top:790px"><div class="bub me" style="font-size:{min(84, int(1450 / len(s["bad_msg"]) * 1.5))}px;padding:60px 50px;border-radius:60px;text-align:center;font-weight:800;box-shadow:0 20px 0 rgba(20,90,50,.3),0 50px 80px rgba(20,10,80,.4)">{esc(s["bad_msg"])}</div></div>'
            f'<div class="a" id="xx" style="left:760px;top:1010px;width:250px;height:250px;border-radius:50%;background:#FF2E63;border:16px solid #fff;display:grid;place-items:center;box-shadow:0 30px 60px rgba(120,0,50,.45)">{X.format(155)}</div></div>'
            f'<div class="a sc" id="A">{big("at", s["bad_title"], 265, 84)}{phone("ap", 480, bad)}</div>'
            f'<div class="a sc" id="B">{big("bt", s["good_title"], 265, 84)}{phone("bp", 480, good)}</div>') + ending(s)


def body_salah(s):
    it = ""
    for i, x in enumerate(s["items"][:3]):
        card = lambda k, col, ic, lab, txt: (f'<div class="a cd" id="{k}{i}" style="top:740px"><div class="ck" style="background:{col}">{ic.format(130)}</div>'
                                             f'<div style="font-weight:900;font-size:40px;letter-spacing:5px;color:{col};margin-bottom:16px">{lab}</div><div class="t">{esc(txt)}</div></div>')
        it += (f'<div class="a sc" id="S{i}"><div class="a ic" id="i{i}" style="top:330px">{esc(x["icon"])}</div>'
               + card("x", "#FF2E63", X, "SALAH", x["salah"]) + card("v", "#12B886", V, "YANG BENAR", x["benar"]) + "</div>")
    return (f'<div class="a sc" id="H"><div class="a tg" id="ht" style="top:280px"><span>{esc(s["tag"])}</span></div>' + big("hk", s["hook"], 390, 140)
            + f'<div class="a ic" id="hb" style="top:860px;font-size:360px">{esc(s["icon"])}</div>'
            f'<div class="a" id="xx" style="left:590px;top:1010px;width:230px;height:230px;border-radius:50%;background:#FF2E63;border:14px solid #fff;display:grid;place-items:center;box-shadow:0 30px 60px rgba(120,0,50,.45)">{X.format(140)}</div></div>'
            '<div class="a" id="pr"><b><u></u></b><b><u></u></b><b><u></u></b></div>' + it) + ending(s)


JS = r"""
const BT=__BT__, K=__K__, F="__F__";
const cl=(x,a,b)=>Math.max(a,Math.min(b,x)), P=(b,a,d)=>cl((b-a)/d,0,1), eo=x=>1-Math.pow(1-x,3);
const bk=x=>{const c=2.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=i=>document.getElementById(i), T=(i,tr,o)=>{const e=$(i); if(!e)return; e.style.transform=tr; if(o!==undefined)e.style.opacity=o;};
const ev=[]; // ketukan bunyi, dibaca Python
function sc(id,b,a,z){const on=b>=a&&b<z; $(id).style.opacity=on?1:0; return on;}
const punch=b=>Math.exp(-(b%1)*5);
const shake=(b,a,g)=>b>=a&&b<a+1?`translate(${Math.sin(b*70)*g*(1-(b-a))}px,${Math.cos(b*57)*g*(1-(b-a))}px)`:'';
function rows(el,b,times){[...el.querySelectorAll('.row')].forEach((r,i)=>{const p=P(b,times[i]??99,.45); r.style.opacity=p>0?1:0;
  const me=r.firstElementChild.classList.contains('me'); r.style.transform=`scale(${.5+.5*bk(p)})`; r.style.transformOrigin=me?'100% 100%':'0 100%';});}
const BAD=[6.6,8,9.2,10.5,11.7], GL=[15.8,16.6,17.4,18.2,19], GR=[15.6,21];
function render(t){const b=t/BT;
 $('ray').style.transform=`rotate(${t*9}deg)`; T('b1',`translate(${Math.sin(t)*90}px,${Math.cos(t*.8)*90}px)`); T('b2',`translate(${Math.cos(t*.9)*90}px,${Math.sin(t*.7)*90}px)`);
 if(sc('H',b,-1,6)){ // frame 0 sudah penuh supaya orang langsung paham
  const q=b>=2?shake(b,2,26):''; T('hk',`scale(${1+.035*punch(b)}) ${q}`); T('hb',`${q} rotate(${-3+Math.sin(t*3)*1.5}deg) scale(${(1+.03*punch(b))*(1+.05*(b>=2?Math.exp(-(b-2)*3):0))})`);
  const p=P(b,1.7,.35); T('xx',`scale(${p>0?3-2*eo(p):0}) rotate(${(1-p)*-60}deg)`,p>0?1:0);}
 if(F=='chat'){
  if(sc('A',b,6,15)){const p=eo(P(b,6,.7)); T('ap',`translateY(${(1-p)*900}px) ${shake(b,13,14)}`); T('at',`scale(${.6+.4*bk(P(b,6,.5))})`); rows($('ap'),b,BAD);}
  if(sc('B',b,15,25)){const p=eo(P(b,15,.7)); T('bp',`translateY(${(1-p)*900}px)`); T('bt',`scale(${(.6+.4*bk(P(b,15,.5)))*(1+.02*punch(b))})`); rows($('bp'),b,GR);
   $('bp').querySelectorAll('p').forEach((e,i)=>{const q=P(b,GL[i],.35); e.style.opacity=q; e.style.transform=`translateX(${(1-eo(q))*60}px)`;});}
 } else {
  const S=[6,12,18,25]; $('pr').style.opacity=(b>=6&&b<25)?1:0;
  [0,1,2].forEach(i=>{document.querySelectorAll('#pr u')[i].style.width=P(b,S[i],S[i+1]-S[i])*100+'%';
   if(sc('S'+i,b,S[i],S[i+1])){const a=S[i], m=a+2.6;
    T('i'+i,`scale(${bk(P(b,a,.6))*(1+.05*punch(b))}) rotate(${Math.sin(t*4)*6}deg)`);
    const p=P(b,a+.2,.5), q=P(b,m,.35), r=P(b,m+.2,.45);
    T('x'+i,`translateX(${(1-eo(p))*(i%2?-1100:1100)}px) ${shake(b,a+.7,14)} perspective(1600px) rotateY(${q*90}deg)`,q<1?1:0);
    T('v'+i,`perspective(1600px) rotateY(${(1-bk(r))*-90}deg)`,r>0?1:0);}});
 }
 if(sc('E',b,25,999)){const k=P(b,25,.6); T('lg',`scale(${bk(k)})`); T('et',`scale(${.6+.4*bk(P(b,25.3,.5))})`,eo(P(b,25.3,.3)));
  T('wa',`scale(${bk(P(b,26,.6))*(1+(b>27?.05*punch(b):0))})`,P(b,26,.2)); T('sv',`translateY(${(1-eo(P(b,27.5,.6)))*80}px)`,P(b,27.5,.4));
  T('hand',`translate(${(1-eo(P(b,27,.8)))*300}px,${(1-eo(P(b,27,.8)))*300-22*punch(b)}px)`,P(b,27,.3));}
 let f=0; for(const c of K){const d=b-c; if(d>=0&&d<.5) f=Math.max(f,1-d/.5);} $('fl').style.opacity=f*.6;
}
function fit(){document.querySelectorAll('.fit,.cd .t').forEach(e=>{let f=parseFloat(getComputedStyle(e).fontSize); const M=e.id=='hk'?370:e.id=='et'?350:e.classList.contains('t')?260:200;
 while((e.scrollWidth>e.clientWidth+1||e.offsetHeight>M)&&f>40){f-=3; e.style.fontSize=f+'px';}});}
"""


def sfx_times(s):
    """(ketukan, bunyi): x = stempel salah, in/out = bunyi pesan, ok = benar, w = desir pergantian."""
    if s["format"] == "chat":
        bad = list(zip([6.6, 8, 9.2, 10.5, 11.7], s["bad"]))
        return [(1.95, "x")] + [(b, "out" if m[0] == "me" else "in") for b, m in bad] + [(b, "tik") for b in [15.8, 16.6, 17.4, 18.2, 19][:len(s["good"])]] + [(21, "in"), (21.5, "ok"), (26, "ok")]
    return [(1.95, "x")] + [e for a in (6, 12, 18) for e in ((a + .7, "x"), (a + 2.8, "ok"))] + [(26, "ok")]


def mix(wav, s):
    with wave.open(wav) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), np.int16).astype(float).reshape(-1, ch) / 32768
    def tone(fs, d, dec):
        t = np.arange(int(d * sr)) / sr
        return sum(np.sin(2 * np.pi * f * np.maximum(t - o, 0)) * (t >= o) * np.exp(-np.maximum(t - o, 0) * dec) for f, o in fs)
    bank = {"in": tone([(880, 0), (1318, .07)], .35, 14), "out": tone([(660, 0), (990, .05)], .25, 20), "tik": tone([(1760, 0)], .08, 60),
            "ok": tone([(1046, 0), (1318, .08), (1568, .16)], .7, 7), "x": np.sign(tone([(140, 0), (148, 0)], .4, 9)) * np.exp(-np.arange(int(.4 * sr)) / sr * 9)}
    gain = {"in": .3, "out": .3, "tik": .22, "ok": .24, "x": .3}
    x *= .78
    for b, k in sfx_times(s):
        i = int(b * 60 / MG.bpm_of(s["musik"]) * sr); y = bank[k][:max(0, len(x) - i)]; x[i:i + len(y)] += y[:, None] * gain[k]
    x = np.tanh(x * 1.05)
    with wave.open(wav, "w") as w:
        w.setparams((ch, 2, sr, 0, "NONE", "")); w.writeframes((x * 32000).astype(np.int16).tobytes())


def page(s):
    k = TIM[s["format"]]
    js = JS.replace("__BT__", repr(60 / MG.bpm_of(s["musik"]))).replace("__K__", json.dumps([k["drop"], *k["cuts"]])).replace("__F__", s["format"])
    inner = (body_chat if s["format"] == "chat" else body_salah)(s)
    return (f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class="c v">{BG}{inner}<div class="a" id="fl"></div></div><script>{js}</script></body></html>')


def shoot(a):
    url, work, jobs, cover = a
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.goto(url)
        pg.evaluate("document.fonts.ready.then(()=>{document.querySelectorAll('.sc').forEach(e=>e.style.opacity=1); fit()})"); pg.wait_for_timeout(400)
        for i, t in jobs:
            pg.evaluate(f"render({t})"); pg.screenshot(path=f"{work}/f{i:04d}.jpg", type="jpeg", quality=90)
        if cover:  # sampul = adegan hook dengan tanda silang, semua isi di area grid profil 3:4
            pg.evaluate("t=>{const h=document.getElementById('hk'); h.innerHTML=t; h.style.fontSize='140px'; render(4*BT); document.getElementById('fl').style.opacity=0; fit(); render(4*BT)}", cover[1])
            pg.screenshot(path=cover[0], type="jpeg", quality=92)
        b.close()


def used_music(n=6):
    import csv
    p = os.path.join(HERE, "reels_log.csv")
    rows = [r["topik"] for r in csv.DictReader(open(p))][-n:] if os.path.exists(p) else []
    return [g for g in MG.ALL if any(f"musik {g}" in t for t in rows)]


def validate(s):
    bad = [f"{k} maks {n} karakter: {s[k]!r}" for k, n in LIMIT.items() if k in s and len(s[k]) > n]
    if s["format"] == "chat":
        bad += [f"pesan maks 40 karakter: {m[1]!r}" for m in s["bad"] if len(m[1]) > 40] + [f"baris maks 30 karakter: {x!r}" for x in s["good"] if len(x) > 30]
    else:
        bad += [f"{k} maks 42 karakter: {x[k]!r}" for x in s["items"] for k in ("salah", "benar") if len(x[k]) > 42]
        if len(s["items"]) != 3: bad.append("items harus 3")
    if "0851" in json.dumps({k: v for k, v in s.items()}): bad.append("nomor WA sudah otomatis, jangan ditulis di spec")
    free = [g for g in MG.ALL if g not in used_music()]
    if s.get("musik") not in free: bad.append(f"musik {s.get('musik')!r} tidak ada atau baru dipakai di 6 Reels terakhir. Pilih: {', '.join(free)}")
    if bad: sys.exit("SPEC DITOLAK:\n- " + "\n- ".join(bad))


def main(spec, out):
    s = json.load(open(spec)); validate(s)
    work = out + ".frames"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    hp = os.path.abspath(work + "/page.html"); open(hp, "w").write(page(s))
    only = os.environ.get("ONLY"); dur = round(MG.BEATS * 60 / MG.bpm_of(s["musik"]) * FPS) / FPS
    jobs = list(enumerate([float(x) for x in only.split(",")] if only else [i / FPS for i in range(round(dur * FPS))]))
    n = 1 if only else max(1, min(4, (os.cpu_count() or 2) - 1))
    cov = (os.path.splitext(out)[0] + ".jpg", two(s.get("cover") or s["hook"]))
    with ProcessPoolExecutor(n) as ex:
        list(ex.map(shoot, [("file://" + hp, work, jobs[i::n], cov if i == 0 else None) for i in range(n)]))
    if only: return
    k = TIM[s["format"]]; wav = work + "/m.wav"
    MG.make(s["musik"], wav, s.get("seed", 3), k["drop"], k["cuts"])
    mix(wav, s)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{work}/f%04d.jpg", "-i", wav, "-af", f"afade=t=out:st={dur-.25}:d=0.25",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    shutil.rmtree(work)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
