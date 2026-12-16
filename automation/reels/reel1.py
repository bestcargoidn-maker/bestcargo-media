import sys; sys.path.insert(0, '.')
from engine import *
O = [("CHINA",190,640),("KOREA",540,560),("JEPANG",890,640),("VIETNAM",190,900),("BANGKOK",890,900)]
DX, DY = 540, 1240
paths = "".join(f'<path id="p{i}" d="M{x} {y} Q {(x+DX)/2 + (0 if x==540 else (-120 if x<540 else 120))} {(y+DY)/2} {DX} {DY}" fill="none" stroke="#FFDE59" stroke-width="7" stroke-linecap="round" stroke-dasharray="2000" stroke-dashoffset="2000" opacity=".9"/>' for i,(n,x,y) in enumerate(O))
chips = "".join(f'<div class="a chip" id="o{i}" style="left:{x-130}px;top:{y-48}px">{n}</div>' for i,(n,x,y) in enumerate(O))
planes = "".join(f'<div class="a pl" id="pl{i}">{svg(PLANE,70,"#fff")}</div>' for i in range(len(O)))
def svc(i, ic, name, est, sub):
    return f'''<div class="a card svc" id="s{i}" style="left:70px;top:{560+i*270}px"><div class="ic">{svg(ic,80,"#04183f")}</div>
    <div><div class="sn">{name}</div><div class="se">{est}</div>{f'<div class="ss">{sub}</div>' if sub else ''}</div></div>'''
body = f"""
<style>{CTA_CSS}
.chip{{width:260px;height:96px;border-radius:50px;background:#fff;color:#04183f;font-weight:900;font-size:40px;letter-spacing:2px;display:grid;place-items:center;box-shadow:0 12px 30px rgba(0,0,0,.35);z-index:5}}
.pl{{left:0;top:0;width:70px;height:70px;z-index:6;filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))}}
#dest{{left:240px;top:{DY-80}px;width:600px;height:200px;border-radius:40px;background:#FFDE59;color:#04183f;text-align:center;padding-top:34px;z-index:7;box-shadow:0 20px 60px rgba(255,222,89,.35)}}
#dest b{{display:block;font-size:62px;font-weight:900;letter-spacing:4px}} #dest span{{font-size:34px;font-weight:700}}
.svc{{width:940px;height:230px;display:flex;align-items:center;gap:36px}}
.svc .ic{{flex:none;width:140px;height:140px;border-radius:50%;background:#FFDE59;display:grid;place-items:center}}
.sn{{font-size:44px;font-weight:700;color:#cfe0ff}} .se{{font-size:72px;font-weight:900;color:#fff;line-height:1.05}} .ss{{font-size:30px;font-weight:700;color:#FFDE59}}
#stamp{{left:90px;top:760px;width:900px;text-align:center}}
#stamp .t1{{font-size:96px;font-weight:900;color:#fff}}
#stamp .t2{{display:inline-block;margin-top:10px;font-size:122px;font-weight:900;color:#04183f;background:#FFDE59;padding:10px 46px;border-radius:30px;transform:rotate(-5deg);box-shadow:0 24px 70px rgba(255,222,89,.4)}}
.pill{{left:0;width:1080px;text-align:center;font-size:48px;font-weight:800;color:#fff}}
.pill span{{display:inline-flex;align-items:center;gap:16px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);border-radius:60px;padding:20px 40px}}
#biglogo{{background:#fff url(data:image/png;base64,{LOGO}) center/88% no-repeat;box-shadow:0 30px 80px rgba(0,0,0,.45)}}
</style>
<div class="head a" id="head"><div class="logo"></div><div class="brand">BEST CARGO<small>ONE CARGO FOR ALL COUNTRIES</small></div></div>

<div class="a" id="bx" style="left:620px;top:380px">{svg(BOX,380,"rgba(255,222,89,.95)")}</div>
<div class="a tag" id="t1" style="left:70px;top:820px">Import barang?</div>
<div class="a h" id="h1" style="left:70px;top:900px;width:960px">Belanja dari luar negeri?</div>
<div class="a h y" id="h2" style="left:70px;top:1170px;width:960px">Bingung ngirimnya?</div>

<div class="a m" id="r0" style="left:70px;top:340px;width:960px;text-align:center">Kami kirim dari <span class=y>banyak negara</span></div>
<svg class="a" id="routes" width="1080" height="1920" style="left:0;top:0">{paths}</svg>
{chips}{planes}
<div class="a" id="dest"><b>INDONESIA</b><span>Jakarta · Medan · Pekanbaru</span></div>
<div class="a pill" id="more" style="top:1470px;font-size:32px"><span>+ Malaysia, Singapore, Hongkong, Taiwan, Filipina</span></div>

<div class="a m" id="q0" style="left:70px;top:380px;width:960px">Pilih jalur <span class=y>sesuai kebutuhan</span></div>
{svc(0,PLANE,"Udara Express","6–8 hari","")}
{svc(1,PLANE,"Udara Reguler","7–11 hari","")}
{svc(2,SHIP,"Jalur Laut","4–8 minggu","paling hemat buat barang banyak")}
<div class="a" id="q4" style="left:70px;top:1390px;font-size:28px;color:#9fb6e0;font-weight:600">*estimasi, bisa beda per negara asal</div>

<div class="a" id="stamp"><div class="t1">Harganya?</div><div class="t2">TERMURAH</div></div>
<div class="a pill" id="k1" style="top:1230px"><span>{svg(CHECK,50,"#FFDE59")}Barang aman sampai tujuan</span></div>
<div class="a pill" id="k2" style="top:1360px"><span>{svg(CHECK,50,"#FFDE59")}Konsultasi gratis</span></div>

{cta_html("Cek ongkir<br><span class=y>sekarang!</span>")}
"""
js = r"""
const O=%d;
function render(t){
  base(t); wipe(t,[3.6,9.2,14,17.4]);
  show('head',t,0.1,17.4,'down');
  // S1
  show('bx',t,0.1,3.6,'pop',` rotate(${-8+Math.sin(t*2.5)*6}deg) translateY(${Math.sin(t*3)*14}px)`);
  show('t1',t,0.25,3.6,'left'); show('h1',t,0.45,3.6,'up'); show('h2',t,1.4,3.6,'pop');
  // S2
  show('r0',t,3.7,9.2,'down'); show('routes',t,3.7,9.2,'up'); show('dest',t,3.9,9.2,'pop'); show('more',t,6.6,9.2,'up');
  for(let i=0;i<O;i++){
    const ts=4.1+i*0.35; show('o'+i,t,ts,9.2,'pop');
    const p=$('p'+i), L=p.getTotalLength(), k=eo(P(t,ts+0.2,1.2));
    p.setAttribute('stroke-dasharray', `${L} ${L}`); p.setAttribute('stroke-dashoffset', L*(1-k));
    // plane loops along the path
    const pl=$('pl'+i); const cyc=((t-(ts+0.3))/1.8)%%1; 
    if(t>ts+0.3 && t<9.0){ const u=eo(cyc), a=p.getPointAtLength(L*u), b=p.getPointAtLength(Math.min(L,L*u+2));
      const ang=Math.atan2(b.y-a.y,b.x-a.x)*180/Math.PI+90;
      pl.style.opacity=Math.min(1, cyc*6, (1-cyc)*6) * (1-P(t,8.9,0.3)); pl.style.transform=`translate(${a.x-35}px,${a.y-35}px) rotate(${ang}deg)`;}
    else pl.style.opacity=0;
  }
  // S3
  show('q0',t,9.3,14,'down');
  for(let i=0;i<3;i++) show('s'+i,t,9.6+i*0.45,14,i%%2?'right':'left');
  show('q4',t,11.2,14,'up');
  // S4
  show('stamp',t,14.1,17.4,'pop'); show('k1',t,14.9,17.4,'up'); show('k2',t,15.3,17.4,'up');
  // S5
  show('biglogo',t,17.5,99,'pop',` translateY(${Math.sin(t*2.4)*10}px)`);
  show('c1',t,17.8,99,'up'); show('c2',t,18.2,99,'pop',` scale(${1+0.04*Math.max(0,Math.sin((t-18.7)*6))})`); show('c4',t,18.45,99,'pop'); show('c3',t,18.6,99,'up');
}
""" % len(O)
html = page(body, js)
if len(sys.argv) > 2:  # preview stills
    open('r1.html','w').write(html)
else:
    render(html, 21, sys.argv[1], 'm1.wav')
