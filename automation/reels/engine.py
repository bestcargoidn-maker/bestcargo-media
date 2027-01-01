"""Render a Best Cargo Reel: HTML scene (JS render(t)) -> PNG frames via Chrome -> MP4 with music."""
import base64, os, subprocess, sys, shutil
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright

BC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # automation/
FONT = BC + "/assets/fonts/Montserrat.ttf"
LOGO = base64.b64encode(open(BC + "/assets/logo.png", "rb").read()).decode()
PLANE = "M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z"
SHIP = ("M20 21c-1.39 0-2.78-.47-4-1.32-2.440 1.71-5.56 1.71-8 0C6.78 20.53 5.39 21 4 21H2v2h2c1.38 0 2.74-.35 4-.99 "
        "2.52 1.29 5.48 1.29 8 0 1.26.65 2.62.99 4 .99h2v-2h-2zM3.95 19H4c1.6 0 3.02-.88 4-2 .98 1.12 2.4 2 4 2s3.02-.88 "
        "4-2c.98 1.12 2.4 2 4 2h.05l1.890-6.68c.08-.26.06-.54-.06-.78s-.34-.42-.6-.5L20 10.62V6c0-1.1-.9-2-2-2h-3V1H9v3H6c-1.1 "
        "0-2 .9-2 2v4.62l-1.29.42c-.26.08-.48.26-.6.5s-.15.52-.06.78L3.95 19zM6 6h12v3.97L12 8 6 9.97V6z")
CHAT = "M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z"
BOX = "M21 16.5c0 .38-.21.71-.53.88l-7.9 4.44c-.16.12-.36.18-.57.18s-.41-.06-.57-.18l-7.9-4.44A.991.991 0 0 1 3 16.5v-9c0-.38.21-.71.53-.88l7.9-4.44c.16-.12.36-.18.57-.18s.41.06.57.18l7.9 4.44c.32.17.53.5.53.88v9zM12 4.15 6.04 7.5 12 10.85l5.96-3.35L12 4.15zM5 15.91l6 3.38v-6.71L5 9.21v6.7zm14 0v-6.7l-6 3.37v6.71l6-3.38z"
CHECK = "M9 16.17 4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"

def svg(path, size, color, cls=""):
    return f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="{color}" d="{path}"/></svg>'

BASE_CSS = """
@font-face{font-family:M;src:url('file://%s');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif;background:#04183f}
#c{position:relative;width:1080px;height:1920px;overflow:hidden;
 background:radial-gradient(circle at 80%% 12%%,#1f5fd1 0,#0a2f75 40%%,#04183f 100%%)}
#dots{position:absolute;inset:-60px;background-image:radial-gradient(rgba(255,255,255,.10) 2.5px,transparent 2.5px);background-size:40px 40px}
.a{position:absolute;opacity:0;will-change:transform,opacity}
.y,.h.y,.m .y{color:#FFDE59}
#wipe{position:absolute;left:-600px;top:-400px;width:2400px;height:520px;background:#FFDE59;transform:rotate(-28deg) translateY(-3000px);z-index:50}
#wipe2{position:absolute;left:-600px;top:-400px;width:2400px;height:60px;background:#fff;opacity:.6;z-index:49;transform:rotate(-28deg) translateY(-3000px)}
.head{position:absolute;left:70px;top:150px;display:flex;align-items:center;gap:20px;z-index:20}
.logo{width:110px;height:110px;border-radius:28px;background:#fff url(data:image/png;base64,%s) center/88%% no-repeat;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.brand{color:#fff;font-weight:800;font-size:34px;letter-spacing:4px}.brand small{display:block;font-size:19px;letter-spacing:3px;color:#FFDE59;font-weight:600}
.tag{background:#FFDE59;color:#04183f;font-weight:800;font-size:34px;letter-spacing:3px;padding:14px 30px;border-radius:50px;text-transform:uppercase;white-space:nowrap}
.h{color:#fff;font-weight:900;font-size:104px;line-height:1.05;text-shadow:0 8px 34px rgba(0,0,0,.45)}
.m{color:#fff;font-weight:800;font-size:64px;line-height:1.12;text-shadow:0 6px 26px rgba(0,0,0,.4)}
.card{background:rgba(255,255,255,.11);border:2px solid rgba(255,255,255,.25);border-radius:36px;padding:34px 40px;color:#fff}
.wa{background:#25D366;border-radius:70px;color:#fff;font-weight:800;font-size:46px;display:flex;align-items:center;justify-content:center;gap:20px;
 box-shadow:0 16px 50px rgba(37,211,102,.5);height:130px}
""" % (FONT, LOGO)

JS_LIB = r"""
const cl=(x,a,b)=>Math.max(a,Math.min(b,x));
const P=(t,a,d)=>cl((t-a)/d,0,1);
const eo=x=>1-Math.pow(1-x,3);
const bk=x=>{const c1=2.2,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
// show element between tin..tout with an entry style
function show(id,t,tin,tout,kind='up',extra=''){
  const el=$(id); if(!el) return;
  const i=P(t,tin,0.55), o=P(t,tout-0.3,0.3);
  let op=Math.min(eo(i),1-o), tr='';
  if(kind=='up') tr=`translateY(${(1-eo(i))*90}px)`;
  else if(kind=='pop') tr=`scale(${0.2+0.8*bk(i)})`;
  else if(kind=='left') tr=`translateX(${(1-eo(i))*-700}px)`;
  else if(kind=='right') tr=`translateX(${(1-eo(i))*700}px)`;
  else if(kind=='down') tr=`translateY(${(1-eo(i))*-90}px)`;
  tr+=` scale(${1-0.08*o})`+extra;
  el.style.opacity=op; el.style.transform=tr;
}
function wipe(t,cuts){
  let y=-3000;
  for(const c of cuts){const p=P(t,c-0.35,0.7); if(p>0&&p<1){y=-1900+eo(p)*3800;}}
  $('wipe').style.transform=`rotate(-28deg) translateY(${y}px)`;
  $('wipe2').style.transform=`rotate(-28deg) translateY(${y+620}px)`;
}
function base(t){ $('dots').style.transform=`translate(${(t*14)%40}px,${(t*9)%40}px)`; }
"""

def page(body, js):
    return f"<!doctype html><html><head><meta charset=utf-8><style>{BASE_CSS}</style></head><body><div id=c><div id=dots></div>{body}<div id=wipe></div><div id=wipe2></div></div><script>{JS_LIB}{js}</script></body></html>"

def render(html, dur, out, music, fps=30, workers=1):
    work = out + ".frames"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    hp = os.path.abspath(work + "/page.html"); open(hp, "w").write(html)
    n = int(dur * fps)
    def part(w):  # tiap pekerja merender frame w, w+workers, ...
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
            pg = b.new_page(viewport={"width": 1080, "height": 1920})
            pg.goto("file://" + hp); pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(500)
            for i in range(w, n, workers):
                pg.evaluate(f"render({i/fps})")
                pg.screenshot(path=f"{work}/f{i:04d}.jpg", type="jpeg", quality=92)
            b.close()
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(part, range(workers)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{work}/f%04d.jpg", "-i", music,
                    "-af", f"afade=t=out:st={dur-1.5}:d=1.5", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19",
                    "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    return work

CTA_CSS = """
.wa2{background:#25D366;border-radius:44px;color:#fff;display:flex;align-items:center;gap:26px;padding:0 44px;height:160px;box-shadow:0 16px 50px rgba(37,211,102,.45)}
.wa2.alt{background:#fff;color:#04183f;box-shadow:0 16px 50px rgba(0,0,0,.35)}
.wa2 .ic2{flex:none;width:92px;height:92px;border-radius:50%;background:rgba(255,255,255,.22);display:grid;place-items:center}
.wa2.alt .ic2{background:#FFDE59}
.wa2 .l{font-size:30px;font-weight:700;letter-spacing:1px;opacity:.95}.wa2 .n{font-size:58px;font-weight:900;line-height:1.05}
"""
COIN = "M11.8 10.9c-2.27-.59-3-1.2-3-2.15 0-1.09 1.01-1.85 2.7-1.85 1.78 0 2.44.85 2.5 2.1h2.21c-.07-1.72-1.12-3.3-3.21-3.81V3h-3v2.16c-1.94.42-3.5 1.68-3.5 3.61 0 2.31 1.91 3.46 4.7 4.13 2.5.6 3 1.48 3 2.41 0 .69-.49 1.79-2.7 1.79-2.06 0-2.87-.92-2.98-2.1h-2.2c.12 2.19 1.76 3.42 3.68 3.83V21h3v-2.15c1.95-.37 3.5-1.5 3.5-3.55 0-2.84-2.43-3.81-4.7-4.4z"
def cta_html(title):
    return f"""<div class="a" id="biglogo" style="left:390px;top:400px;width:300px;height:300px;border-radius:70px"></div>
<div class="a h" id="c1" style="left:0;width:1080px;top:750px;text-align:center;font-size:80px">{title}</div>
<div class="a wa2" id="c2" style="left:90px;width:900px;top:1000px"><div class="ic2">{svg(BOX,56,"#fff")}</div><div><div class="l">CARGO / LOGISTIK</div><div class="n">0813-8138-9388</div></div></div>
<div class="a wa2 alt" id="c4" style="left:90px;width:900px;top:1190px"><div class="ic2">{svg(COIN,56,"#04183f")}</div><div><div class="l">MONEY EXCHANGE</div><div class="n">0851-8818-8122</div></div></div>
<div class="a" id="c3" style="left:0;width:1080px;top:1385px;text-align:center;color:#fff;font-size:40px;font-weight:800;letter-spacing:2px">Chat via WhatsApp · @bestcargo.id</div>"""
