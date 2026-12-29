"""Reel gaya `kuis`: tebak ongkir dua kotak 5 kg (berat asli vs berat volume). usage: reel6.py out.mp4 musik.wav | reel6.py --still t1,t2 dir"""
import sys; sys.path.insert(0, '.')
from engine import *
NV, KN, KR = "#003479", "#FFDE59", "#F6F3EA"
def face(y=0, s=1, mood="o"):
    m = {"o": '<ellipse cx="0" cy="24" rx="9" ry="11" fill="#003479"/>', "u": '<path d="M-18 18q18 20 36 0" fill="none" stroke="#003479" stroke-width="8" stroke-linecap="round"/>'}[mood]
    return f'<g transform="translate(0 {y}) scale({s})"><g class="eye"><circle cx="-34" cy="0" r="9" fill="#003479"/><circle cx="34" cy="0" r="9" fill="#003479"/></g>{m}<circle cx="-56" cy="20" r="11" fill="#f49a6a" opacity=".6"/><circle cx="56" cy="20" r="11" fill="#f49a6a" opacity=".6"/></g>'
def box(w, h, label, mood, fs):
    return f'''<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="14" fill="#E3AE6B"/><rect x="{-w/2}" y="{-h}" width="{w}" height="{min(34,h*.2)}" rx="14" fill="#CF9550"/>
<rect x="-22" y="{-h}" width="44" height="{h*.3}" fill="{KN}"/>{face(-h*(.5 if w>250 else .6), min(1.5,w/170) if w>250 else .8, mood)}<text y="{-h*(.13 if w>250 else .08)}" text-anchor="middle" font-size="{fs}" font-weight="900" fill="{NV}">{label}</text>'''
def wa(cls, icon, l, n, bg, fg, ibg):
    return f'<div class="wn {cls}" style="background:{bg};color:{fg}"><i style="background:{ibg}">{svg(icon,64,NV)}</i><div><small>{l}</small><b>{n}</b></div></div>'
html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;src:url('file://{FONT}');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;font-family:M;background:{KN};position:relative}}
.s{{position:absolute;inset:0;overflow:hidden}} .p{{position:absolute;left:0;width:1080px;text-align:center}}
svg text{{font-family:M}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(0,52,121,.07) 3px,transparent 3px),linear-gradient(90deg,rgba(0,52,121,.07) 3px,transparent 3px);background-size:90px 90px}}
#logo{{position:absolute;left:470px;top:150px;width:140px;height:140px;border-radius:40px;background:#fff url(data:image/png;base64,{LOGO}) center/88% no-repeat;box-shadow:0 8px 24px rgba(0,52,121,.22);z-index:9}}
#q{{font-weight:900;font-size:640px;line-height:1;color:#fff}}
.opt{{position:absolute;width:430px;height:190px;border-radius:40px;border:8px solid {NV};background:#fff;color:{NV};font-weight:900;font-size:50px;display:flex;align-items:center;justify-content:center;gap:22px}}
.opt b{{width:92px;height:92px;border-radius:50%;background:{NV};color:{KN};display:grid;place-items:center;font-size:56px}}
.big{{font-weight:900;color:{NV};line-height:1.06}}
.bar{{position:absolute;left:130px;height:130px;border-radius:30px;width:820px;background:rgba(255,255,255,.14)}} .bar u{{position:absolute;left:0;top:0;bottom:0;border-radius:30px;text-decoration:none}}
.bl{{position:absolute;left:130px;color:#fff;font-weight:800;font-size:44px}}
.wn{{position:absolute;left:90px;width:900px;height:210px;border-radius:48px;display:flex;align-items:center;gap:34px;padding:0 44px}}
.wn i{{flex:none;width:124px;height:124px;border-radius:50%;display:grid;place-items:center}} .wn small{{display:block;font-size:36px;font-weight:700}} .wn b{{font-size:72px;font-weight:900;line-height:1.1;white-space:nowrap}}
</style>
<div class=s id=s1 style="background:{KN}">
 <div class=p id=q style="top:330px">?</div>
 <div class="p big" id=a1 style="top:930px;font-size:70px">Dua paket, sama-sama</div>
 <div class="p big" id=a2 style="top:1020px;font-size:250px">5 kg</div>
 <div class="p" id=a3 style="top:1330px"><span style="display:inline-block;background:{NV};color:{KN};font-weight:900;font-size:76px;padding:24px 46px;border-radius:36px">Ongkirnya sama?</span></div>
</div>
<div class=s id=s2 style="background:{KR}"><div class=grid></div>
 <div class="p big" id=b1 style="top:345px;font-size:88px">Ayo tebak!</div>
 <div class="p big" id=r1 style="top:335px;font-size:128px">BEDA!</div>
 <div class="p big" id=r2 style="top:478px;font-size:52px">Kotak besar bisa kena<br>ongkir lebih mahal</div>
 <svg style="position:absolute;left:0;top:0" width=1080 height=1920>
  <path d="M540 860V1235M400 1240H680" stroke="{NV}" stroke-width="28" stroke-linecap="round"/>
  <g id=beam><path d="M250 0H830" transform="translate(-540 0)" stroke="{NV}" stroke-width="24" stroke-linecap="round"/></g>
  <circle cx=540 cy=860 r=30 fill="{KN}" stroke="{NV}" stroke-width=12 />
  <g id=pl><path d="M0 0L-120 180H120Z" fill="none" stroke="{NV}" stroke-width="7"/><path d="M-160 180H160" stroke="{NV}" stroke-width="22" stroke-linecap="round"/><g id=kb1 transform="translate(0 170)">{box(190,180,"5 kg","u",42)}</g><text y="250" text-anchor="middle" font-size="42" font-weight="800" fill="{NV}">Buku</text></g>
  <g id=pr><path d="M0 0L-120 180H120Z" fill="none" stroke="{NV}" stroke-width="7"/><path d="M-190 180H190" stroke="{NV}" stroke-width="22" stroke-linecap="round"/><g id=kb2 transform="translate(0 170)">{box(350,360,"5 kg","o",62)}</g><text y="250" text-anchor="middle" font-size="42" font-weight="800" fill="{NV}">Boneka</text></g>
 </svg>
 <div class=opt id=o1 style="left:90px;top:1310px"><b>A</b>Sama</div><div class=opt id=o2 style="left:560px;top:1310px"><b>B</b>Beda</div>
 <svg id=cd style="position:absolute;left:440px;top:465px" width=200 height=200><circle cx=100 cy=100 r=84 fill="{NV}"/><circle id=ring cx=100 cy=100 r=84 fill="none" stroke="{KN}" stroke-width=18 pathLength=100 stroke-dasharray="100 100" transform="rotate(-90 100 100)"/><text id=num x=100 y=136 text-anchor=middle font-size=104 font-weight=900 fill="#fff">3</text></svg>
</div>
<div class=s id=s3 style="background:{NV}">
 <div class="p big" id=d1 style="top:345px;font-size:82px;color:#fff">Kiriman udara juga<br>dihitung dari <span style="color:{KN}">ukuran</span></div>
 <svg style="position:absolute;left:0;top:0" width=1080 height=1920><g id=dim transform="translate(500 960)">
  <path d="M-170-250L-90-320H250L170-250Z" fill="#F0C58B"/><path d="M170-250L250-320V-70L170 0Z" fill="#C08643"/><rect x=-170 y=-250 width=340 height=250 fill="#E3AE6B"/><rect x=-28 y=-250 width=56 height=80 fill="{KN}"/>{face(-110,1.3,"u")}
  <g stroke="{KN}" stroke-width=10 stroke-linecap=round fill=none><path class=dl pathLength=100 d="M-170 40H170"/><path class=dl pathLength=100 d="M205 30L285-40"/><path class=dl pathLength=100 d="M-210 0V-250"/></g>
  <g font-size=50 font-weight=900 fill="{KN}"><text class=dt x=0 y=100 text-anchor=middle>Panjang</text><text class=dt x=270 y=34>Lebar</text><text class=dt x=-235 y=-108 text-anchor=end>Tinggi</text></g></g></svg>
 <div class=bl id=e1 style="top:1120px">Berat asli</div><div class=bar id=e2 style="top:1180px;height:90px"><u id=f1 style="background:#fff"></u></div>
 <div class=bl id=e3 style="top:1300px">Berat volume (P × L × T)</div><div class=bar id=e4 style="top:1360px;height:90px"><u id=f2 style="background:{KN}"></u></div>
 <div class="p" id=e5 style="top:1475px;color:{KN};font-weight:900;font-size:46px">Yang dipakai: yang lebih besar</div>
</div>
<div class=s id=s4 style="background:#fff"><div class=grid></div>
 <div class="p big" id=g1 style="top:345px;font-size:104px">Biar hemat,<br>packing rapat!</div>
 <svg style="position:absolute;left:0;top:0" width=1080 height=1920><path d="M160 1190H920" stroke="{NV}" stroke-width=16 stroke-linecap=round />
  <rect id=gh x=290 y=680 width=500 height=500 rx=18 fill="none" stroke="{NV}" stroke-width=8 stroke-dasharray="26 20" opacity=.45 />
  <g id=sq transform="translate(540 1182)">{box(500,500,"","u",10)}</g></svg>
 <div class="p big" id=g2 style="top:1250px;font-size:56px">Ganti kardus yang kebesaran,<br>kurangi ruang kosong</div>
</div>
<div class=s id=s5 style="background:{KN}">
 <div class="p big" id=h1 style="top:360px;font-size:92px">Bingung<br>ngitungnya?</div>
 <div class="p big" id=h2 style="top:590px;font-size:50px;font-weight:700">Kirim ukuran barangmu,<br>kami bantu hitung</div>
 {wa("w1",BOX,"Kirim barang / Logistik","0813-8138-9388",NV,"#fff",KN)}{wa("w2",COIN,"Tukar uang / Money changer","0851-8818-8122","#fff",NV,KN)}
 <div class="p big" id=h3 style="top:1330px;font-size:46px">Chat WhatsApp · @bestcargo.id</div>
</div>
<div id=logo></div><style>.w1{{top:790px}}.w2{{top:1040px}}</style>
<script>{JS_LIB}
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, all=c=>[...document.querySelectorAll(c)];
function pop(e,t,a,d=.45){{const p=P(t,a,d);e.style.opacity=p>0?1:0;e.style.transform=`scale(${{p>0?.3+.7*bk(p):0}})`}}
function up(e,t,a){{const p=eo(P(t,a,.5));e.style.opacity=p;e.style.transform=`translateY(${{(1-p)*70}}px)`}}
const C=[0,3.2,11.6,15.9,19.5],O=[[540,960],[540,1420],[835,900],[500,1000],[540,1150]];
function render(t){{
 for(let i=0;i<5;i++){{const e=$('s'+(i+1)),p=i?io(P(t,C[i]-.3,.6)):1;
  e.style.visibility=(p>0&&(i==4||t<C[i+1]+.4))?'visible':'hidden';e.style.clipPath=p<1?`circle(${{p*1700}}px at ${{O[i][0]}}px ${{O[i][1]}}px)`:'none'}}
 $('logo').style.transform=`rotate(${{Math.sin(t*2)*3}}deg)`;
 // 1
 $('q').style.transform=`rotate(${{Math.sin(t*5)*9}}deg) scale(${{1+.05*Math.sin(t*4)}})`;
 $('a2').style.transform=`scale(${{1+.06*Math.max(0,Math.sin(t*5.6))}})`;$('a3').style.transform=`rotate(${{t>1.2&&t<2.2?Math.sin(t*28)*2.5:0}}deg)`;
 // 2
 const ans=t>=8, k=ans?1-Math.exp(-(t-8)*3.2)*Math.cos((t-8)*8):0, ang=(ans?0:Math.sin(t*2.4)*1.6)+k*13, r=ang*Math.PI/180;
 $('beam').setAttribute('transform',`translate(540 860) rotate(${{ang}})`);
 $('pl').setAttribute('transform',`translate(${{540-290*Math.cos(r)}} ${{860-290*Math.sin(r)}})`);
 $('pr').setAttribute('transform',`translate(${{540+290*Math.cos(r)}} ${{860+290*Math.sin(r)}})`);
 up($('b1'),t,3.4);if(ans)$('b1').style.opacity=0;
 pop($('r1'),t,8);up($('r2'),t,8.35);
 pop($('o1'),t,4.1);pop($('o2'),t,4.4);
 if(ans){{const p=eo(P(t,8,.4));$('o1').style.opacity=1-.7*p;$('o2').style.background='{KN}';$('o2').style.transform=`scale(${{1+.1*p+.02*Math.sin(t*7)}})`}}else $('o2').style.background='#fff';
 const c=t-5;pop($('cd'),t,4.7,.3);if(ans)$('cd').style.opacity=0;
 $('num').textContent=3-cl(Math.floor(c),0,2);$('ring').setAttribute('stroke-dasharray',(100-cl(c/3,0,1)*100)+' 100');
 all('.eye').forEach(e=>e.setAttribute('transform',(t%2.3)<.12?'scale(1 .1)':'scale(1 1)'));
 // 3
 up($('d1'),t,11.8);
 all('.dl').forEach((e,i)=>{{const p=eo(P(t,12.3+i*.3,.5));e.style.opacity=p>0?1:0;e.setAttribute('stroke-dasharray',p*100+' 200')}});
 all('.dt').forEach((e,i)=>e.style.opacity=P(t,12.5+i*.3,.3));
 up($('e1'),t,13.3);up($('e2'),t,13.3);up($('e3'),t,13.6);up($('e4'),t,13.6);
 $('f1').style.width=28*eo(P(t,13.5,.6))+'%';$('f2').style.width=88*eo(P(t,13.9,.9))+'%';pop($('e5'),t,14.5);
 // 4
 up($('g1'),t,16.1);up($('g2'),t,17.3);
 const s=1-.46*bk(P(t,17,.6))*(t>17?1:0),w=t<17?1+.02*Math.sin(t*14):1;$('sq').setAttribute('transform',`translate(540 1182) scale(${{s*w}} ${{s/w}})`);
 $('gh').style.opacity=.45*P(t,17,.3);
 // 5
 up($('h1'),t,19.7);up($('h2'),t,20);pop(all('.w1')[0],t,20.3);pop(all('.w2')[0],t,20.6);up($('h3'),t,20.9);
}}</script>"""
if sys.argv[1] == "--still":
    d = sys.argv[3]; os.makedirs(d, exist_ok=True); open(d+"/p.html", "w").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.on("pageerror", lambda e: print("JS", e))
        pg.goto("file://"+os.path.abspath(d)+"/p.html"); pg.wait_for_timeout(600)
        for t in sys.argv[2].split(","):
            pg.evaluate(f"render({t})"); pg.screenshot(path=f"{d}/{float(t):05.2f}.png")
        b.close()
else: render(html, 24.5, sys.argv[1], sys.argv[2])
