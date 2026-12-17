"""Best Cargo Reels v2: 3 styles (bold/clean/ticket) with CSS 3D. render(t) JS -> frames -> mp4."""
import base64, os, subprocess, shutil
from playwright.sync_api import sync_playwright
from engine import FONT, LOGO, PLANE, SHIP, CHAT, BOX, CHECK, COIN, svg

NAVY, YEL = "#003479", "#FFDE59"
WAPATH = CHAT

def cloud(x, y, w, color="#fff", op=.6, id_=""):
    return (f'<svg class="cl" id="{id_}" style="position:absolute;left:{x}px;top:{y}px;opacity:{op}" width="{w}" height="{w*.55:.0f}" viewBox="0 0 100 55">'
            f'<path fill="{color}" d="M20 50 Q0 50 4 36 Q8 24 22 28 Q24 10 44 10 Q60 10 64 24 Q80 18 86 32 Q100 36 94 46 Q90 50 80 50Z"/></svg>')

def cuboid(id_, w, h, d, c1="#E8B25E", c2="#D49A45", c3="#F2C77E", tape="#B9792B", extra_front="", extra_side=""):
    """CSS 3D cardboard box. wrapper must be child of perspective container."""
    f = lambda tr, W, H, col, inner="", t=True: (f'<div style="position:absolute;left:{-W/2}px;top:{-H/2}px;width:{W}px;height:{H}px;background:{col};'
        f'transform:{tr};backface-visibility:hidden;box-shadow:inset 0 0 0 3px rgba(0,0,0,.08)">'
        + (f'<div style="position:absolute;left:{W/2-W*0.09}px;top:0;width:{W*0.18}px;height:100%;background:{tape};opacity:.85"></div>' if t else '') + inner + '</div>')
    return (f'<div class="a3" id="{id_}" style="position:absolute;width:0;height:0;transform-style:preserve-3d">'
            f'<div id="{id_}i" style="position:absolute;transform-style:preserve-3d">'
            + f(f"translateZ({d/2}px)", w, h, c1, extra_front, True)
            + f(f"rotateY(180deg) translateZ({d/2}px)", w, h, c1, "", True)
            + f(f"rotateY(90deg) translateZ({w/2}px)", d, h, c2, extra_side, False)
            + f(f"rotateY(-90deg) translateZ({w/2}px)", d, h, c2, "", False)
            + f(f"rotateX(90deg) translateZ({h/2}px)", w, d, c3, "", True)
            + f(f"rotateX(-90deg) translateZ({h/2}px)", w, d, c2, "", False)
            + '</div></div>')

def extrude(color, depth=14, shadow="rgba(0,0,0,.35)"):
    return ",".join(f"{i}px {i}px 0 {color}" for i in range(1, depth + 1)) + f",{depth+6}px {depth+10}px 30px {shadow}"

def footer(variant):
    bg, fg, lab = ("#FFDE59", NAVY, "#0a2f75") if variant == "yellow" else (NAVY, "#fff", YEL)
    ic = f'<div style="flex:none;width:70px;height:70px;border-radius:50%;background:#25D366;display:grid;place-items:center">{svg(WAPATH,38,"#fff")}</div>'
    col = lambda l, n: f'<div style="display:flex;align-items:center;gap:16px;flex:1">{ic}<div><div style="font-size:24px;font-weight:700;color:{lab}">{l}</div><div style="font-size:40px;font-weight:900;color:{fg};letter-spacing:.5px">{n}</div></div></div>'
    return (f'<div class="a" id="foot" style="left:30px;width:1020px;top:1460px;height:150px;border-radius:34px;background:{bg};display:flex;align-items:center;padding:0 30px;gap:20px;'
            f'box-shadow:0 20px 50px rgba(0,0,0,.3);z-index:40">{col("Kirim barang / Logistik","0813-8138-9388")}'
            f'<div style="width:3px;height:90px;background:{lab};opacity:.35"></div>{col("Tukar uang / Money changer","0851-8818-8122")}</div>')

def endcard(variant, title):
    """variant: bold|clean|ticket. two number buttons."""
    tcol = "#fff" if variant == "bold" else NAVY
    logo_r = "50%" if variant == "ticket" else "70px"
    b1 = ("#25D366", "#fff", "#e9fff1")
    b2 = ("#fff", NAVY, "#5b6b85") if variant == "bold" else (NAVY, "#fff", YEL)
    btn = lambda id_, top, c, icon, lab, num: (f'<div class="a" id="{id_}" style="left:90px;width:900px;top:{top}px;height:170px;border-radius:44px;background:{c[0]};display:flex;align-items:center;gap:28px;padding:0 44px;box-shadow:0 22px 50px rgba(0,0,0,.3)">'
        f'<div style="flex:none;width:100px;height:100px;border-radius:50%;background:{"rgba(255,255,255,.22)" if c[0]!="#fff" else YEL};display:grid;place-items:center">{icon}</div>'
        f'<div><div style="font-size:30px;font-weight:700;color:{c[2]}">{lab}</div><div style="font-size:62px;font-weight:900;color:{c[1]};line-height:1.05">{num}</div></div></div>')
    return (f'<div class="a" id="elogo" style="left:390px;top:330px;width:300px;height:300px;border-radius:{logo_r};background:#fff url(data:image/png;base64,{LOGO}) center/86% no-repeat;'
            f'box-shadow:0 30px 70px rgba(0,0,0,.35){";border:10px solid "+NAVY if variant=="ticket" else ""}"></div>'
            f'<div class="a" id="et" style="left:0;width:1080px;top:690px;text-align:center;font-size:84px;font-weight:900;line-height:1.08;color:{tcol}">{title}</div>'
            + btn("eb1", 960, b1, svg(BOX, 58, "#fff"), "Kirim barang / Logistik", "0813-8138-9388")
            + btn("eb2", 1160, b2, svg(COIN, 58, "#fff" if b2[0] != "#fff" else NAVY), "Tukar uang / Money changer", "0851-8818-8122")
            + f'<div class="a" id="eh" style="left:0;width:1080px;top:1370px;text-align:center;font-size:40px;font-weight:800;letter-spacing:2px;color:{tcol}">Chat via WhatsApp · @bestcargo.id</div>')

BASE_CSS = """
@font-face{font-family:M;src:url('file://%s');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif}
#c{position:relative;width:1080px;height:1920px;overflow:hidden;perspective:1500px;perspective-origin:50%% 45%%}
.a,.a3{position:absolute;opacity:0}
.a3{opacity:1;visibility:hidden}
#wipe{position:absolute;left:-600px;top:-400px;width:2400px;height:520px;transform:rotate(-28deg) translateY(-3000px);z-index:60}
#wipe2{position:absolute;left:-600px;top:-400px;width:2400px;height:60px;opacity:.6;z-index:59;transform:rotate(-28deg) translateY(-3000px)}
""" % FONT

JS = r"""
const cl=(x,a,b)=>Math.max(a,Math.min(b,x)), P=(t,a,d)=>cl((t-a)/d,0,1);
const eo=x=>1-Math.pow(1-x,3), bk=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
function T(o){return `translate3d(${o.x||0}px,${o.y||0}px,${o.z||0}px) rotateX(${o.rx||0}deg) rotateY(${o.ry||0}deg) rotateZ(${o.rz||0}deg) scale(${o.s??1})`}
// 3D entry/exit. kinds: flipX flipY zoom pop up left right drop
function sh(id,t,tin,tout,kind='up',ex={},dur=0.7){
  const el=$(id); if(!el) return;
  const raw=P(t,tin,dur), i=eo(raw), b=bk(raw), o=eo(P(t,tout-0.35,0.35));
  let k={x:0,y:0,z:0,rx:0,ry:0,rz:0,s:1};
  if(kind=='flipX'){k.rx=(1-b)*-95;}
  else if(kind=='flipY'){k.ry=(1-b)*100;}
  else if(kind=='flipYr'){k.ry=(1-b)*-100;}
  else if(kind=='zoom'){k.z=(1-i)*-2200;k.rz=(1-i)*-12;}
  else if(kind=='pop'){k.s=0.15+0.85*b;}
  else if(kind=='up'){k.y=(1-i)*120;k.rx=(1-i)*-40;}
  else if(kind=='left'){k.x=(1-i)*-800;k.ry=(1-i)*-60;}
  else if(kind=='right'){k.x=(1-i)*800;k.ry=(1-i)*60;}
  else if(kind=='drop'){k.y=(1-i)*-200;k.rx=(1-b)*90;}
  // exit: push back in depth
  k.z+=-500*o; k.ry+= 25*o;
  for(const key in ex) if(key!='s') k[key]=(k[key]||0)+ex[key];
  if(ex.s!==undefined) k.s=k.s*ex.s;
  const op=Math.min(i>0?Math.min(1,raw*3):0,1-o);
  if(el.classList.contains('a3')){ el.style.visibility=(raw>0&&o<1)?'visible':'hidden'; k.s*=Math.max(0.001,1-o); }
  else el.style.opacity=op;
  el.style.transform=T(k);
}
function wipe(t,cuts){let y=-3000;for(const c of cuts){const p=P(t,c-0.35,0.7);if(p>0&&p<1)y=-1900+eo(p)*3800;}
  $('wipe').style.transform=`rotate(-28deg) translateY(${y}px)`;$('wipe2').style.transform=`rotate(-28deg) translateY(${y+620}px)`;}
function spin(id,o){const e=$(id); if(e) e.style.transform=T(o);}
"""

def page(css, body, js, wipe_col, wipe2_col="#fff"):
    return (f"<!doctype html><html><head><meta charset=utf-8><style>{BASE_CSS}{css}#wipe{{background:{wipe_col}}}#wipe2{{background:{wipe2_col}}}</style></head>"
            f"<body><div id=c>{body}<div id=wipe></div><div id=wipe2></div></div><script>{JS}{js}</script></body></html>")

def render(html, dur, out, music, fps=30):
    work = out + ".frames"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    hp = os.path.abspath(work + "/page.html"); open(hp, "w").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.goto("file://" + hp); pg.wait_for_timeout(600)
        for i in range(int(dur * fps)):
            pg.evaluate(f"render({i/fps})"); pg.screenshot(path=f"{work}/f{i:04d}.jpg", type="jpeg", quality=92)
        b.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{work}/f%04d.jpg", "-i", music,
                    "-af", f"afade=t=out:st={dur-1.5}:d=1.5", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    shutil.rmtree(work, ignore_errors=True)

def stills(html, name, times):
    hp = os.path.abspath(name + ".html"); open(hp, "w").write(html)
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + hp); pg.wait_for_timeout(500); ims = []
        for t in times:
            pg.evaluate(f"render({t})"); pg.screenshot(path="tmp.png"); ims.append(Image.open("tmp.png").convert("RGB").resize((360, 640)))
        b.close()
    sheet = Image.new("RGB", (360 * len(ims), 640))
    for i, im in enumerate(ims): sheet.paste(im, (i * 360, 0))
    sheet.save(name + "_sheet.png"); print("errors:", errs)
