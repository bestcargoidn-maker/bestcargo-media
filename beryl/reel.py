"""Reels/TikTok Beryl Holidays 1080x1920, 13-19 detik, foto asli + musik orisinal (mesin musik: trustcargo/reels/musik_genre.py).

Dipakai lewat buat.py. Langsung: python3 -I beryl/reel.py spec.json keluar.mp4   (menulis juga sampul keluar.jpg)
  ONLY=0,4,9 python3 -I beryl/reel.py ...  -> hanya frame detik itu, di keluar.mp4.frames/
spec: {"label", "hook" (maks 46 huruf), "foto": "id foto pembuka",
       "adegan": [{"foto","judul" (maks 26),"teks" (maks 70)} x4], "akhir" (maks 46), "ajakan" (maks 40), "musik", "seed": 1-12}
Teks penting berada di y 200-1450: bagian bawah tertutup caption TikTok dan Instagram.
"""
import json, os, shutil, subprocess, sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "trustcargo", "reels")]
import musik_genre as MG  # noqa: E402
import render as R  # noqa: E402

FPS, POTONG = 30, [6, 11, 16, 21, 26]
e = R.e
CSS = R.FONT + f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;background:{R.TUA};font-family:Figtree;color:#fff}}
.s{{position:absolute;inset:0;background:{R.TUA};overflow:hidden}}.p{{position:absolute;left:0;top:0;width:1080px;height:1180px;overflow:hidden}}
.p img{{width:100%;height:100%;object-fit:cover}}.p:after{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,#0a3f3c66 0,transparent 20%,transparent 72%,{R.TUA} 99.5%)}}
.t{{position:absolute;left:80px;right:130px;top:1090px}}.l{{font-weight:700;font-size:40px;color:{R.KUNING};margin-bottom:16px}}
h1{{font:400 112px/1.03 Marcellus;letter-spacing:-1px;text-wrap:balance}}.d{{font-size:47px;line-height:1.32;color:{R.MINT};font-weight:500;margin-top:22px}}
.k{{position:absolute;left:80px;top:215px;font-size:20px;background:#0007;padding:5px 12px;border-radius:6px}}
.n{{position:absolute;left:80px;top:890px;width:150px;height:170px;background:{R.KUNING};color:{R.TUA};clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);display:grid;place-items:center;font:400 92px/1 Marcellus}}
#E{{text-align:center}}#E img{{position:absolute;left:50%;top:330px;width:330px;margin-left:-165px}}#E h1{{position:absolute;left:90px;right:90px;top:760px;font-size:104px}}
#E .w{{position:absolute;left:130px;right:130px;top:1120px;height:150px;border-radius:24px;background:{R.KUNING};color:{R.TUA};display:flex;align-items:center;justify-content:center;gap:24px;font-size:68px;font-weight:800}}#E .w svg{{width:80px;color:#128c4a}}
#E p{{position:absolute;left:90px;right:90px;top:1300px;font-size:42px;color:{R.MINT};font-weight:500}}"""
JS = """const BT=__BT__,K=__K__,cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),$=i=>document.getElementById(i);
const HX=[[50,0],[100,25],[100,75],[50,100],[0,75],[0,25]];
function hex(p){const r=p*3.1;return 'polygon('+HX.map(([x,y])=>`${50+(x-50)*r}% ${45+(y-50)*r*.64}%`).join(',')+')'}
function up(el,p){if(el){el.style.opacity=cl(p*1.4);el.style.transform=`translateY(${(1-eo(p))*60}px)`}}
function render(t){const b=t/BT,A=[0,...K];
 A.forEach((a,i)=>{const s=$('S'+i)||$('E'),z=i<A.length-1?A[i+1]:99;const on=b>=a&&b<z+.9;s.style.visibility=on?'visible':'hidden';if(!on)return;
  const q=i?(b-a)/.85:1;s.style.clipPath=q>=1?'none':hex(eo(q));
  const im=s.querySelector('.p img');if(im){const d=(b-a)/(z-a);im.style.transform=`scale(${1.05+.10*d}) translateX(${(i%2?-1:1)*(d-.5)*22}px)`}
  if(i){up(s.querySelector('.n'),(b-a-.35)/.6);up(s.querySelector('h1'),(b-a-.5)/.6);up(s.querySelector('.d'),(b-a-.8)/.6);up(s.querySelector('p'),(b-a-1.6)/.6);
   const w=s.querySelector('.w');if(w){const g=(b-a-1)/.6;w.style.opacity=cl(g*2);w.style.transform=`scale(${(.7+.3*eo(g))*(1+(b>a+2?.025*Math.exp(-(b%1)*5):0))})`}
   const g=s.querySelector(':scope>img');if(g)g.style.transform=`scale(${.6+.4*eo((b-a)/.8)}) rotate(${(1-eo((b-a)/.8))*-30}deg)`}
 })}
function fit(){document.querySelectorAll('h1').forEach(x=>{let f=parseFloat(getComputedStyle(x).fontSize);const M=x.closest('#E')?330:x.closest('#S0')?360:240;while((x.offsetHeight>M||x.scrollWidth>x.clientWidth+1)&&f>56){f-=2;x.style.fontSize=f+'px'}})}"""


def musik_terakhir(n=5):
    import csv
    p = os.path.join(HERE, "log.csv")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return [r["warna"] for r in csv.DictReader(f) if r["layout"] == "reel"][-n:]


def periksa(s):
    salah = [f"{k} wajib, maks {n} huruf" for k, n in (("label", 34), ("hook", 46), ("akhir", 46), ("ajakan", 40)) if not s.get(k) or len(s[k]) > n]
    A = s.get("adegan", [])
    if len(A) != 4: salah.append("adegan harus 4")
    for a in A:
        if len(a["judul"]) > 26 or len(a["teks"]) > 70: salah.append(f"adegan {a['judul']!r}: judul maks 26, teks maks 70 huruf")
    F = [s.get("foto")] + [a["foto"] for a in A]
    salah += [f"foto {f} tidak ada" for f in F if f not in R.FOTO]
    if len(set(F)) != len(F): salah.append("foto di dalam satu video tidak boleh sama")
    boleh = [g for g in MG.ALL if g not in musik_terakhir()]
    if s.get("musik") not in boleh: salah.append(f"musik harus salah satu dari: {', '.join(boleh)}")
    return salah


def halaman(s):
    pic = lambda i: f'<div class="p"><img src="{R.data("foto/" + i + ".jpg", "image/jpeg")}"></div><div class="k">Foto: {e(R.FOTO[i]["fotografer"][:28])}, CC BY 2.0</div>'
    h = f'<div class="s" id="S0">{pic(s["foto"])}<div class="t"><div class="l">{e(s["label"])}</div><h1>{e(s["hook"])}</h1></div></div>'
    for n, a in enumerate(s["adegan"], 1):
        h += f'<div class="s" id="S{n}">{pic(a["foto"])}<div class="n">{n}</div><div class="t"><h1>{e(a["judul"])}</h1><div class="d">{e(a["teks"])}</div></div></div>'
    h += f'<div class="s" id="E"><img src="{R.IKON}"><h1>{e(s["akhir"])}</h1><div class="w">{R.WA_IKON}{R.WA}</div><p>{e(s["ajakan"])}<br>Beryl Holidays, {R.WEB}</p></div>'
    js = JS.replace("__BT__", repr(60 / MG.bpm_of(s["musik"]))).replace("__K__", json.dumps(POTONG))
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}<script>{js}</script></body></html>'


def jepret(a):
    from playwright.sync_api import sync_playwright
    url, work, jobs, sampul = a
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.goto(url)
        pg.evaluate("document.fonts.ready.then(fit)"); pg.wait_for_timeout(300)
        for i, t in jobs:
            pg.evaluate(f"render({t})"); pg.screenshot(path=f"{work}/f{i:04d}.jpg", type="jpeg", quality=90)
        if sampul:
            pg.evaluate("render(0.5)"); pg.screenshot(path=sampul, type="jpeg", quality=92)
        b.close()


def render(s, out):
    salah = periksa(s)
    if salah:
        raise ValueError("; ".join(salah))
    work = out + ".frames"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    hp = os.path.abspath(work + "/page.html")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(halaman(s))
    only, dur = os.environ.get("ONLY"), MG.BEATS * 60 / MG.bpm_of(s["musik"])
    jobs = list(enumerate([float(x) for x in only.split(",")] if only else [i / FPS for i in range(round(dur * FPS))]))
    n = 1 if only else max(1, min(4, os.cpu_count() or 2))
    with ProcessPoolExecutor(n) as ex:
        list(ex.map(jepret, [("file://" + hp, work, jobs[i::n], out[:-4] + ".jpg" if i == 0 else None) for i in range(n)]))
    if only:
        return
    wav = work + "/m.wav"
    MG.make(s["musik"], wav, s.get("seed", 3), POTONG[0], POTONG[1:])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{work}/f%04d.jpg", "-i", wav, "-af", f"volume=0.85,afade=t=out:st={dur - .6}:d=0.6",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], check=True)
    shutil.rmtree(work)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        render(json.load(f), sys.argv[2])
