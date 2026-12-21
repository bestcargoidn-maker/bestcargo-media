"""Trust Cargo Reels 1080x1920 (15 dtk): scene HTML + JS render(t) -> frame JPEG (Chrome) -> MP4 + musik orisinal.

Usage: python3 -I trustcargo/reels/reel.py spec.json out.mp4
spec: {"hook": "Mau import barang dari China?",
       "scenes": [{"title": "...", "sub": "...", "obj": "box|plane|ship|coin|phone", "symbol": "฿", "chat": ["q","a"]}, ... (3 scene)],
       "end": "1 tempat untuk semua kebutuhanmu", "seed": 3, "theme": "navy|blue",
       "services": ["Cargo Import", "Jastip", ...] (chip di penutup)}
"""
import json, os, shutil, subprocess, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import render as R  # noqa: E402

FPS, DUR = 30, 15.0
VIO, MINT = "#7B61FF", "#22D3B6"
# Tema video Trust Cargo: terang "aurora" (putih + gradasi cyan/ungu/mint), beda dari video Best Cargo yang navy/kuning.
BLOBS = ('<div class="a blob" id="b1" style="left:-260px;top:-200px;width:900px;height:900px;background:radial-gradient(circle,#9be3ff 0,transparent 65%)"></div>'
         '<div class="a blob" id="b2" style="left:420px;top:700px;width:1000px;height:1000px;background:radial-gradient(circle,#c9b8ff 0,transparent 65%)"></div>'
         '<div class="a blob" id="b3" style="left:-200px;top:1300px;width:800px;height:800px;background:radial-gradient(circle,#a8f5e4 0,transparent 65%)"></div>')
AURORA = f"""
.c.aurora{{background:#F6F8FF}} .aurora .grid{{background-image:linear-gradient(rgba(123,97,255,.10) 2px,transparent 2px),linear-gradient(90deg,rgba(123,97,255,.10) 2px,transparent 2px)}}
.aurora #lg{{background-image:url(data:image/png;base64,{R.LOGO})}}
.aurora .h,.aurora #hook,.aurora #et{{color:{R.NAVY};text-shadow:{R.x3('#c9d6ff',10,'rgba(60,60,140,.18)')}}}
.aurora #hook em,.aurora .gr{{background:linear-gradient(90deg,{VIO},{R.CYAN});-webkit-background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 8px 0 #dcd3ff)}}
.aurora .sub{{color:{VIO};text-shadow:none}}
.aurora .tag{{background:linear-gradient(90deg,{VIO},{R.CYAN});color:#fff;box-shadow:0 6px 0 #5a44d6,0 14px 24px rgba(90,68,214,.25)}}
.aurora #eig{{color:{R.NAVY}}} .aurora #svc span{{background:#fff;border-color:#dcd3ff;color:{R.NAVY};box-shadow:0 5px 0 #dcd3ff}}
.aurora #elogo{{box-shadow:0 18px 0 #dcd3ff,0 40px 80px rgba(60,60,140,.25)}}
.aurora #ewa{{background:linear-gradient(90deg,{VIO},{R.CYAN});box-shadow:0 14px 0 #5a44d6,0 40px 70px rgba(90,68,214,.35)}}
.aurora #ewa .l{{color:#efeaff}}
.blob{{filter:blur(10px);opacity:.9}}
"""
esc = R.esc


def obj(sc, i):
    o = sc.get("obj", "box")
    if o == "coin":
        inner = R.coins(540, 300, sc.get("symbol", "¥"), 1.25)
    elif o == "phone":
        inner = R.phone(330, -40, sc.get("chat"), 1.25, ry=-16)
    elif o in R.PATHS:
        inner = f'<div class="a" style="left:270px;top:-60px">{R.icon3d(o, 540)}</div>'
    else:
        inner = R.boxes(560, 260, 1.3)
    return f'<div class="a sc" id="o{i}" style="left:0;top:520px;width:1080px;height:700px">{inner}</div>'


def page(spec):
    sc = spec["scenes"][:3]
    scenes = "".join(
        obj(s, i) + f'<div class="a sc" id="t{i}" style="left:70px;right:70px;top:1260px"><div class="tag">{esc(s.get("tag", ""))}</div>'
        f'<div class="h">{esc(s["title"])}</div><div class="sub">{esc(s.get("sub", ""))}</div></div>' for i, s in enumerate(sc))
    css = R.BASE_CSS.replace("height:1350px", "height:1920px") + f"""
.sc{{opacity:0}} .h{{margin-top:26px;color:#fff;font-weight:900;font-size:92px;line-height:1.03;text-shadow:{R.x3('#06123a',12)}}}
.sub{{margin-top:22px;color:{R.CYAN};font-weight:800;font-size:50px;line-height:1.15;text-shadow:0 4px 18px rgba(0,0,0,.4)}}
#hook{{left:70px;right:70px;top:620px;text-align:center;color:#fff;font-weight:900;font-size:118px;line-height:1.02;text-shadow:{R.x3('#06123a',14)}}}
#hook em{{display:block;font-style:normal;color:{R.CYAN};text-shadow:{R.x3('#1a6fa8',14)}}}
#lg{{left:330px;top:150px;width:420px;height:140px;background:url(data:image/png;base64,{R.LOGO_W}) center/contain no-repeat}}
#elogo{{left:140px;top:470px;width:800px;height:260px;background:#fff url(data:image/png;base64,{R.LOGO}) center/86% no-repeat;border-radius:50px;box-shadow:0 18px 0 #9fc4ff,0 40px 80px rgba(0,0,0,.45)}}
#et{{left:70px;right:70px;top:820px;text-align:center;color:#fff;font-weight:900;font-size:84px;line-height:1.08;text-shadow:{R.x3('#06123a',10)}}}
#ewa{{left:110px;width:860px;top:1130px;height:200px;border-radius:100px;background:linear-gradient(180deg,#4BE07F,#1FAE52);display:flex;align-items:center;gap:30px;padding:0 50px;
 box-shadow:0 14px 0 #168a40,0 40px 70px rgba(0,0,0,.4)}}
#ewa .l{{color:#eafff1;font-size:34px;font-weight:700}} #ewa .n{{color:#fff;font-size:76px;font-weight:900;line-height:1}}
#eig{{left:0;right:0;top:1400px;text-align:center;color:#fff;font-size:44px;font-weight:800}}
#svc{{left:70px;right:70px;top:1520px;display:flex;flex-wrap:wrap;gap:16px;justify-content:center}}
#svc span{{background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.3);color:#fff;font-weight:800;font-size:32px;padding:14px 26px;border-radius:40px}}
#flash{{left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0;z-index:90}}
.grid{{transform:perspective(900px) rotateX(60deg) translateY(700px) scale(2.6)}}
""" + AURORA
    hook = esc(spec["hook"]).split("|")
    hook_html = hook[0] + (f"<em>{hook[1]}</em>" if len(hook) > 1 else "")
    svc = "".join(f"<span>{esc(x)}</span>" for x in spec.get("services", ["Cargo Import", "Jastip", "Tukar Uang", "Alipay", "WeChat Pay"]))
    body = f"""<div class="c {spec.get("theme", "aurora")}" id="c">{BLOBS}<div class="grid" id="grid"></div><div class="a" id="lg"></div>
<div class="a" id="hook">{hook_html}</div>{R.boxes(540, 1350, 1.1).replace('class="a"', 'class="a" id="hb"', 1)}
{scenes}
<div class="a" id="elogo"></div><div class="a" id="et">{esc(spec.get("end", "1 tempat untuk semua kebutuhanmu"))}</div>
<div class="a" id="ewa">{R.WA_ICON.format(s=110)}<div><div class="l">Chat WhatsApp</div><div class="n">{esc(R.WA)}</div></div></div>
<div class="a" id="eig">{esc(R.IG)}</div><div class="a" id="svc">{svc}</div><div class="a" id="flash"></div></div>"""
    js = r"""
const cl=(x,a,b)=>Math.max(a,Math.min(b,x)), P=(t,a,d)=>cl((t-a)/d,0,1), eo=x=>1-Math.pow(1-x,3);
const bk=x=>{const c1=2.2,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
function show(id,t,a,b,k){const el=$(id); if(!el) return; const i=P(t,a,.5), o=P(t,b-.3,.3); let tr='';
 if(k=='up') tr=`translateY(${(1-eo(i))*140}px)`; else if(k=='pop') tr=`scale(${.2+.8*bk(i)})`;
 else if(k=='left') tr=`translateX(${(1-eo(i))*-900}px)`; else if(k=='right') tr=`translateX(${(1-eo(i))*900}px)`;
 el.style.opacity=Math.min(eo(i),1-o); el.style.transform=tr+` scale(${1-.1*o})`;}
const S=[[3.2,6.6],[6.6,10],[10,13]];
function render(t){
 $('grid').style.backgroundPosition=`0 ${t*120}px`; ['b1','b2','b3'].forEach((b,i)=>{const e=$(b); if(e) e.style.transform=`translate(${Math.sin(t*.6+i*2)*70}px,${Math.cos(t*.5+i)*60}px)`;});
 show('hook',t,.1,3.2,'pop'); show('hb',t,.5,3.2,'up');
 S.forEach((s,i)=>{show('o'+i,t,s[0],s[1],i%2?'left':'right'); show('t'+i,t,s[0]+.25,s[1],'up');
   const el=$('o'+i); if(el){const f=Math.sin((t-s[0])*2.2)*14; el.style.transform+=` translateY(${f}px) rotate(${Math.sin(t*1.3)*2}deg)`;}});
 show('elogo',t,13,99,'pop'); show('et',t,13.3,99,'up'); show('ewa',t,13.6,99,'up'); show('eig',t,13.9,99,'up'); show('svc',t,14.1,99,'up');
 if(t>14) $('ewa').style.transform+=` scale(${1+.04*Math.sin(t*10)})`;
 let fl=0; for(const c of [3.2,6.6,10,13]){const d=Math.abs(t-c); if(d<.18) fl=Math.max(fl,1-d/.18);} $('flash').style.opacity=fl*.55;
}"""
    return f"<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>{body}<script>{js}</script></body></html>"


def capture(html, out, dur=DUR, seed=3, bpm=100):
    """HTML dengan fungsi JS render(t) -> MP4 1080x1920 + musik orisinal."""
    work = out + ".frames"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    hp = os.path.abspath(work + "/page.html"); open(hp, "w").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        only = os.environ.get("ONLY")  # mis. ONLY=1,4.5,8 untuk cek beberapa frame saja
        times = [float(x) for x in only.split(",")] if only else [i / FPS for i in range(int(dur * FPS))]
        for i, t in enumerate(times):
            pg.evaluate(f"render({t})")
            pg.screenshot(path=f"{work}/f{i:04d}.jpg", type="jpeg", quality=90)
        b.close()
    if os.environ.get("ONLY"):
        return
    wav = work + "/m.wav"
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "musik_trust.py"), wav, str(dur), str(bpm), str(seed)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{work}/f%04d.jpg", "-i", wav,
                    "-af", f"afade=t=out:st={dur-1.5}:d=1.5", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                    "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    shutil.rmtree(work)


def main(spec_path, out):
    spec = json.load(open(spec_path))
    capture(page(spec), out, DUR, spec.get("seed", 3))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
