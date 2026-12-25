"""Trust Cargo: video Story kurs harian (1080x1920, 15 dtk) gaya papan bandara split-flap 3D.

Usage: python3 -I trustcargo/kurs/kurs_video.py data.json out.mp4
data.json: {"tanggal": "21 Desember 2026", "kurs": {"RMB": "2.820", "HKD": "2.398", "THB": "555", "MYR": "4.495", "VND": "0,74"}}
Mata uang yang dilayani HANYA: RMB, HKD, THB (Baht), VND, MYR. Mata uang lain diabaikan.
Angka = harga jual dalam Rupiah per 1 unit.
"""
import base64, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "reels"))
sys.path.insert(0, os.path.dirname(HERE))
import render as R  # noqa: E402
from reel import capture, BLOBS, VIO  # noqa: E402

CUR = [("RMB", "Yuan China", "cn", "¥"), ("HKD", "Dolar Hong Kong", "hk", "HK$"), ("THB", "Baht Thailand", "th", "฿"),
       ("MYR", "Ringgit Malaysia", "my", "RM"), ("VND", "Dong Vietnam", "vn", "₫")]
DUR = 15.0  # tepat 32 ketukan di 128 BPM; drop saat papan muncul, aksen saat tombol WA muncul
FLAG = lambda cc: "data:image/svg+xml;base64," + base64.b64encode(open(f"{HERE}/flags/{cc}.svg", "rb").read()).decode()


def page(data):
    rows = [(c, n, cc, sym, data["kurs"][c]) for c, n, cc, sym in CUR if data["kurs"].get(c)]
    esc = R.esc
    board = ""
    for i, (code, name, cc, sym, price) in enumerate(rows):
        tiles = "".join(f'<span class="tl" data-r="{i}" data-k="{k}">{esc(ch)}</span>' for k, ch in enumerate(price))
        board += (f'<div class="row" id="r{i}"><div class="fl" style="background-image:url({FLAG(cc)})"></div>'
                  f'<div class="nm"><b>1 {code}</b><span>{esc(name)}</span></div>'
                  f'<div class="pr"><small>Rp</small>{tiles}</div></div>')
    syms = json.dumps([s for _, _, _, s, _ in rows])
    css = R.BASE_CSS.replace("height:1350px", "height:1920px") + f"""
.c{{background:#F6F8FF}} .blob{{filter:blur(10px)}}
.grid{{transform:perspective(900px) rotateX(62deg) translateY(760px) scale(2.8);background-image:linear-gradient(rgba(123,97,255,.10) 2px,transparent 2px),linear-gradient(90deg,rgba(123,97,255,.10) 2px,transparent 2px)}}
#lg{{left:330px;top:110px;width:420px;height:140px;background:url(data:image/png;base64,{R.LOGO}) center/contain no-repeat}}
#coin{{left:390px;top:290px;width:300px;height:300px;border-radius:50%;display:grid;place-items:center;
 background:radial-gradient(circle at 35% 30%,#fff6cf,{R.GOLD} 50%,#d8961a);box-shadow:0 0 0 10px rgba(255,255,255,.25),0 40px 70px rgba(0,0,0,.45)}}
#coin span{{display:inline-block;font:900 110px M;color:#9a6206;text-shadow:0 4px 0 #fff3c4}}
#ttl{{left:0;right:0;top:600px;text-align:center;color:{R.NAVY};font-weight:900;font-size:120px;line-height:1;letter-spacing:-1px;text-shadow:{R.x3('#c9d6ff',12,'rgba(60,60,140,.18)')}}}
#ttl em{{display:block;font-style:normal;font-size:70px;letter-spacing:10px;margin-top:10px;background:linear-gradient(90deg,{VIO},{R.CYAN});-webkit-background-clip:text;color:transparent;text-shadow:none}}
#dt{{left:0;right:0;top:820px;text-align:center}}
#dt span{{display:inline-block;background:linear-gradient(90deg,{VIO},{R.CYAN});color:#fff;font-weight:900;font-size:40px;padding:14px 44px;border-radius:50px;box-shadow:0 8px 0 #5a44d6,0 20px 40px rgba(90,68,214,.3)}}
#bd{{left:50px;right:50px;top:910px;padding:26px;border-radius:44px;background:rgba(255,255,255,.7);
 box-shadow:0 0 0 4px #fff,0 18px 0 #dcd3ff,0 50px 90px rgba(60,60,140,.25);transform-origin:50% 0}}
.row{{display:flex;align-items:center;gap:24px;height:118px;padding:0 22px;border-radius:26px;background:#fff;box-shadow:0 4px 0 #ece8ff;margin-bottom:12px;opacity:0}}
.row:last-child{{margin-bottom:0}}
.fl{{flex:none;width:92px;height:92px;border-radius:50%;background:center/cover;box-shadow:0 0 0 5px #fff,0 0 0 8px #e3dcff,0 8px 18px rgba(60,60,140,.3)}}
.nm{{flex:1;display:flex;flex-direction:column;color:{R.NAVY}}} .nm b{{font-size:46px;font-weight:900}} .nm span{{font-size:26px;font-weight:600;color:#8a86b8}}
.pr{{display:flex;align-items:center;gap:6px;perspective:500px}} .pr small{{color:{VIO};font-size:34px;font-weight:800;margin-right:8px}}
.tl{{display:inline-grid;place-items:center;width:58px;height:86px;border-radius:12px;font-size:58px;font-weight:900;color:#fff;
 background:linear-gradient(180deg,#8a74ff 50%,#6d55f0 50%);box-shadow:inset 0 -3px 0 rgba(0,0,0,.2),0 6px 10px rgba(90,68,214,.3);transform-origin:50% 50%}}
#shine{{left:-400px;top:910px;width:200px;height:700px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.7),transparent);transform:skewX(-20deg)}}
#nt{{left:0;right:0;top:{910+len(rows)*130+52+40}px;text-align:center;color:#6b6896;font-size:28px;font-weight:600;opacity:0}}
#wa{{left:110px;width:860px;top:{910+len(rows)*130+52+100}px;height:150px;border-radius:80px;background:linear-gradient(90deg,{VIO},{R.CYAN});
 display:flex;align-items:center;justify-content:center;gap:24px;box-shadow:0 12px 0 #5a44d6,0 30px 60px rgba(90,68,214,.35);opacity:0}}
#wa .l{{color:#efeaff;font-size:28px;font-weight:700}} #wa .n{{color:#fff;font-size:60px;font-weight:900;line-height:1}}
"""
    body = f"""<div class="c" id="c">{BLOBS}<div class="grid" id="grid"></div><div class="a" id="lg"></div>
<div class="a" id="coin"><span id="sym">¥</span></div>
<div class="a" id="ttl">KURS<em>HARI INI</em></div><div class="a" id="dt"><span>{esc(data["tanggal"])}</span></div>
<div class="a" id="bd">{board}</div><div class="a" id="shine"></div>
<div class="a" id="nt">Harga jual per 1 unit · bisa berubah sewaktu-waktu</div>
<div class="a" id="wa">{R.WA_ICON.format(s=80)}<div><div class="l">Tukar uang? Chat WhatsApp</div><div class="n">{esc(R.WA)}</div></div></div></div>"""
    js = """
const cl=(x,a,b)=>Math.max(a,Math.min(b,x)), P=(t,a,d)=>cl((t-a)/d,0,1), eo=x=>1-Math.pow(1-x,3);
const bk=x=>{const c1=2.2,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id); const SY=%s; const tiles=[...document.querySelectorAll('.tl')];
function render(t){
 $('grid').style.backgroundPosition=`0 ${t*90}px`; ['b1','b2','b3'].forEach((b,i)=>{const e=$(b); if(e) e.style.transform=`translate(${Math.sin(t*.6+i*2)*70}px,${Math.cos(t*.5+i)*60}px)`;});
 const a=P(t,.1,.6); $('lg').style.opacity=a; $('lg').style.transform=`translateY(${(1-eo(a))*-80}px)`;
 const c=P(t,.3,.8); $('coin').style.opacity=c;
 $('coin').style.transform=`perspective(900px) scale(${.3+.7*bk(c)}) rotateY(${(t*220)%%360}deg) translateY(${Math.sin(t*2)*10}px)`;
 const ang=(t*220)%%360; $('sym').style.transform=`scaleX(${Math.cos(ang*Math.PI/180)<0?-1:1})`; $('sym').textContent=SY[Math.floor(((t*220+90)%%(360*SY.length))/360)%%SY.length];
 const h=P(t,.6,.6); $('ttl').style.opacity=h; $('ttl').style.transform=`scale(${.4+.6*bk(h)})`;
 const d=P(t,1.1,.5); $('dt').style.opacity=d; $('dt').style.transform=`translateY(${(1-eo(d))*60}px)`;
 const b=P(t,1.8,.7); $('bd').style.opacity=b; $('bd').style.transform=`perspective(1400px) rotateX(${(1-eo(b))*70+Math.sin(t*.9)*2}deg)`;
 document.querySelectorAll('.row').forEach((r,i)=>{const p=P(t,2.3+i*.703,.4); r.style.opacity=p; r.style.transform=`translateX(${(1-eo(p))*-120}px)`;});
 tiles.forEach(el=>{const r=+el.dataset.r,k=+el.dataset.k, s=2.44+r*.703+k*.07, p=P(t,s,.35);
   el.style.transform=`rotateX(${(1-eo(p))*-180}deg)`; el.style.opacity=p>0?1:0;});
 const sh=P(t,6.5,1.2); $('shine').style.left=(-400+sh*1700)+'px';
 const n=P(t,7.2,.5); $('nt').style.opacity=n;
 const w=P(t,7.5,.6); $('wa').style.opacity=w; $('wa').style.transform=`translateY(${(1-eo(w))*120}px) scale(${1+(t>8.4?.05*Math.exp(-((t*128/60)%%1)*5):0)})`;
}""" % syms
    return f"<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>{body}<script>{js}</script></body></html>"


if __name__ == "__main__":
    capture(page(json.load(open(sys.argv[1]))), sys.argv[2], DUR,
            seed=datetime.date.today().toordinal() % 12 + 1, drop=4, cuts=[16, 24])  # musik berganti tiap hari
