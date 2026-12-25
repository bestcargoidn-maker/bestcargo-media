"""Gaya `kamera-turun`: satu gerakan kamera dari langit ke ruang keluarga, lampu hias menyala mengikuti. Ucapan Natal, tanpa jualan.
usage: python3 reel5.py out.mp4 music.wav | python3 reel5.py --html out.html"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import BC, LOGO, JS_LIB, render
DUR = 19.5
R = random.Random(7)
SK = "#f6c7a8"
STAR = "M0-100L26-34 96-30 41 14 60 82 0 44-60 82-41 14-96-30-26-34Z"
pts = [(R.randint(20, 1060), R.randint(-200, 2650)) for _ in range(95)]
stars = "".join(f'<circle class="tw" cx="{x}" cy="{y}" r="{R.choice([3,4,5,7])}" fill="#fff"/>' for x, y in pts
                if not (130 < x < 950 and (300 < y < 700 or 1480 < y < 2030)))  # area teks dikosongkan (langit bergerak paralaks)

def house(x, w, y, wall, roof, cols, rows=1):
    s = f'<path d="M{x-30} {y}L{x+w/2} {y-w*.42}L{x+w+30} {y}Z" fill="{roof}"/><rect x="{x}" y="{y}" width="{w}" height="900" fill="{wall}"/>'
    g = w / cols
    for r in range(rows):
        for c in range(cols):
            wx, wy = x + g*c + g/2 - 34, y + 45 + r*150
            s += (f'<rect x="{wx}" y="{wy}" width="68" height="92" rx="8" fill="#021d4a"/><g class="win"><rect x="{wx-16}" y="{wy-16}" width="100" height="124" rx="24" fill="#FFDE59" opacity=".22"/>'
                  f'<rect x="{wx}" y="{wy}" width="68" height="92" rx="8" fill="#FFDE59"/></g><path d="M{wx+34} {wy}v92M{wx} {wy+46}h68" stroke="{wall}" stroke-width="7"/>')
    return s
town = (house(-60, 300, 2860, "#0f4aa8", "#0a3a8a", 2, 3) + house(270, 230, 2790, "#1557c9", "#0f4aa8", 2, 3) + house(540, 290, 2880, "#0f4aa8", "#0a3a8a", 2, 3)
        + house(860, 280, 2800, "#1557c9", "#0f4aa8", 2, 3))

def kid(i, hair, shirt):
    return f"""<g id="kid{i}"><path d="M-150 420C-150 200-80 130 0 130C80 130 150 200 150 420Z" fill="{shirt}"/><rect x="-30" y="80" width="60" height="80" rx="26" fill="#eeb591"/>
<circle r="112" fill="{SK}"/>{hair}<g class="eye"><circle cx="-38" cy="8" r="11" fill="#3a2a24"/><circle cx="38" cy="8" r="11" fill="#3a2a24"/></g>
<g class="hap" fill="none" stroke="#3a2a24" stroke-width="8" stroke-linecap="round"><path d="M-54 10q16-18 32 0M22 10q16-18 32 0"/></g>
<g fill="#f49aa6" opacity=".75"><circle cx="-68" cy="38" r="16"/><circle cx="68" cy="38" r="16"/></g><path d="M-22 46q22 24 44 0" stroke="#b5485c" stroke-width="8" fill="none" stroke-linecap="round"/></g>"""
h1 = '<path d="M-116 6C-128-150 128-150 116 6C90-20 70-60 52-78C10-40-60-30-116 6Z" fill="#1f1a1a"/>'
h2 = '<path d="M-116 10C-124-150 124-150 116 10C80-14 30-34 0-74C-30-34-80-14-116 10Z" fill="#4a2c22"/><circle cx="-128" cy="-20" r="42" fill="#4a2c22"/><circle cx="128" cy="-20" r="42" fill="#4a2c22"/><circle cx="-104" cy="-46" r="13" fill="#FFDE59"/><circle cx="104" cy="-46" r="13" fill="#FFDE59"/>'
half = lambda d: (f'<path d="M0-74A{74} 74 0 0 {0 if d<0 else 1} 0 74L{10*d} 40 {-6*d} 10 {9*d}-22Z" fill="#F2A71B"/><path d="M0-58A58 58 0 0 {0 if d<0 else 1} {40*d}-40" stroke="#FFDE59" stroke-width="10" fill="none" opacity=".8"/>'
    f'<path d="M{18*d}-30l{26*d} 14M{18*d} 6l{32*d} 6" stroke="#c97f10" stroke-width="7" stroke-linecap="round"/>')

def gift(x, y, w, h, c, r):
    return (f'<g class="gf"><g transform="translate({x} {y})"><rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="10" fill="{c}"/><rect x="-13" y="{-h}" width="26" height="{h}" fill="{r}"/>'
            f'<path d="M0 {-h}C-60 {-h-60}-80 {-h+6} 0 {-h}C80 {-h+6} 60 {-h-60} 0 {-h}Z" fill="{r}"/></g></g>')
balls = "".join(f'<circle class="ball" cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(500,860,13,"#FFDE59"),(585,900,14,"#fff"),(470,960,15,"#F2A71B"),(560,1000,14,"#FFDE59"),(630,1030,14,"#F2A71B"),(425,1070,16,"#FFDE59"),(520,1100,15,"#fff"),(610,1130,16,"#FFDE59"),(690,1140,15,"#fff"),(395,1150,15,"#F2A71B")])
cat = """<g id="cat" transform="translate(850 1236)"><path id="tail" d="M70-20C140-20 130-90 100-96" stroke="#F6F3EA" stroke-width="24" fill="none" stroke-linecap="round"/><ellipse cy="-42" rx="98" ry="52" fill="#F6F3EA"/><path d="M20-92q22 30 10 62M52-86q18 26 8 50" stroke="#F2A71B" stroke-width="13" fill="none" stroke-linecap="round"/>
<g transform="translate(-72-52)"><path d="M-46-20L-42-72-10-44ZM46-20L42-72 10-44Z" fill="#F2A71B"/><ellipse rx="54" ry="46" fill="#F6F3EA"/><path d="M-32-2q10 11 20 0M12-2q10 11 20 0M-8 14l8 7 8-7" stroke="#3a2a24" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>"""
GAR = "M540 930C640 1240 1010 1200 1000 1650S1040 2250 985 2480C850 2760 330 2560 120 2640C10 2690 60 3300 60 3840S40 4500 60 4900S30 5900 60 6240C90 6480 330 6470 540 6440"
lines = [("Hari ini,", "semua rumah terasa lebih hangat."), ("Ada yang pulang,", "ada yang titip rindu dari jauh."), ("Ada yang rebutan", "nastar terakhir.")]
cols = [("#FFDE59", "#fff"), ("#FFDE59", "#fff"), ("#F29F05", "#003479")]
texts = "".join(f'<div class="tx" id="x{i}" style="top:{1920*i+320}px"><div class="a1" style="color:{c[0]}">{a}</div><div class="a2" style="color:{c[1]}">'
    + " ".join(f'<span class="w">{w}</span>' for w in b.split()) + '</div></div>' for i, ((a, b), c) in enumerate(zip(lines, cols)))
html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;src:url('file://{BC}/assets/fonts/Montserrat.ttf');font-weight:100 900}}
@font-face{{font-family:Script;src:url('file://{BC}/assets/fonts/Pacifico.ttf')}}
@font-face{{font-family:Brush;src:url('file://{BC}/assets/fonts/CaveatBrush.ttf')}}
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#021d4a}}
#w{{position:absolute;left:0;top:0;width:1080px;height:7680px}} #w>svg{{position:absolute;left:0;top:0;overflow:visible}}
.tx{{position:absolute;left:110px;width:860px;text-align:center}}
.a1{{font-family:Script;font-size:72px;line-height:1.35}} .a2{{font-family:Brush;font-size:110px;line-height:.98}} .w{{display:inline-block}}
#logo{{position:absolute;left:465px;top:130px;width:150px;height:150px;border-radius:50%;background:#fff url(data:image/png;base64,{LOGO}) center/88% no-repeat;box-shadow:0 8px 24px rgba(0,0,0,.18)}}
#sub{{position:absolute;left:130px;width:820px;top:{3840+590}px;text-align:center;font-family:Script;font-size:54px;color:#003479}}
.f{{position:absolute;left:0;width:1080px;text-align:center}}
#f1{{top:{5760+285}px;font-family:Script;color:#003479;font-size:76px;line-height:1.3}} #f2{{top:{5760+375}px;font-family:Brush;color:#003479;font-size:190px;line-height:.95}}
#f3{{top:{5760+562}px;font-family:M;font-weight:800;color:#003479;font-size:36px}}
#f4{{top:{5760+1262}px;font-family:Brush;color:#FFDE59;font-size:54px;line-height:1.04}}
#nm{{position:absolute;left:80px;width:920px;top:{5760+1395}px;height:145px;border-radius:26px;background:#F6F3EA;display:flex;font-family:M;color:#003479;text-align:center;align-items:center}}
#nm div{{flex:1;font-size:25px;font-weight:700}} #nm b{{display:block;font-size:44px;font-weight:900;margin-top:4px}} #nm div+div{{border-left:3px solid rgba(0,52,121,.2)}}
</style><div id="w"><svg width="1080" height="7680" viewBox="0 0 1080 7680">
<defs><linearGradient id="sky" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#021d4a"/><stop offset=".55" stop-color="#003479"/><stop offset="1" stop-color="#1557c9"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="#FFDE59" stop-opacity=".75"/><stop offset="1" stop-color="#FFDE59" stop-opacity="0"/></radialGradient></defs>
<rect y="-300" width="1080" height="4200" fill="url(#sky)"/><g id="st">{stars}</g>
<g>{town}</g>
<path d="M540 3300L1500 3860H-420Z" fill="#F2A71B"/><path d="M540 3300L1500 3860H1400L540 3362-320 3860H-420Z" fill="#FFDE59"/>
<circle cx="540" cy="3600" r="78" fill="#021d4a"/><circle cx="540" cy="3600" r="66" fill="#FFDE59"/><path d="M540 3534v132M474 3600h132" stroke="#021d4a" stroke-width="10"/>
<rect y="3840" width="1080" height="1920" fill="#F6F3EA"/><g fill="#efe6cc">{"".join(f'<rect x="{x}" y="3840" width="60" height="1920"/>' for x in range(30,1080,120))}</g>
<rect y="3820" width="1080" height="70" fill="#003479"/>
<rect y="5760" width="1080" height="1920" fill="#FFDE59"/><rect y="5700" width="1080" height="70" fill="#003479"/>
<g transform="translate(0 5760)"><circle id="tg" cx="540" cy="930" r="420" fill="#fff" opacity=".4"/><rect y="1222" width="1080" height="900" fill="#003479"/><rect y="1206" width="1080" height="22" fill="#fff"/>
 <g id="tree"><rect x="512" y="1170" width="56" height="60" fill="#7a4b2a"/><path d="M540 960L770 1190Q540 1240 310 1190Z" fill="#2f6b3c"/><path d="M540 840L710 1050Q540 1095 370 1050Z" fill="#3a8049"/><path d="M540 710L650 915Q540 950 430 915Z" fill="#48965a"/>{balls}</g>
 {gift(250,1236,140,120,"#fff","#F2A71B")}{gift(375,1240,110,84,"#0a4aa3","#fff")}{gift(655,1240,110,96,"#F2A71B","#003479")}{cat}
</g>
<path id="gar" d="{GAR}" fill="none" stroke="#0b1f45" stroke-width="7"/><g id="bul"></g>
<g transform="translate(0 3840)">
 <g id="k1">{kid(1,h1,"#003479")}</g><g id="k2">{kid(2,h2,"#F2A71B")}</g>
 <rect x="-20" y="1210" width="1120" height="650" fill="#0a4aa3"/><path d="M-20 1210H1100V1330{"".join(f'Q{1055-90*i} 1390 {1010-90*i} 1330' for i in range(13))}Z" fill="#fff"/><rect x="-20" y="1192" width="1120" height="30" fill="#FFDE59"/>
 <ellipse cx="540" cy="1184" rx="190" ry="26" fill="#cfdcf0"/><ellipse cx="540" cy="1174" rx="180" ry="20" fill="#fff"/>
 <g id="n1">{half(-1)}</g><g id="n2">{half(1)}</g>
 <path id="a1" fill="none" stroke="#003479" stroke-width="66" stroke-linecap="round"/><path id="a2" fill="none" stroke="#F2A71B" stroke-width="66" stroke-linecap="round"/>
 <circle id="d1" r="38" fill="{SK}"/><circle id="d2" r="38" fill="{SK}"/>
</g>
<g id="hs"><circle r="330" fill="url(#gl)"/><path d="{STAR}" fill="#FFDE59" stroke="#F2A71B" stroke-width="8" stroke-linejoin="round" transform="scale(1.5)"/></g>
<g id="ts"><circle r="150" fill="url(#gl)"/><path d="{STAR}" fill="#fff" stroke="#F2A71B" stroke-width="12" stroke-linejoin="round" transform="scale(.5)"/></g>
</svg>{texts}<div id="sub">...akhirnya dibagi dua.</div>
<div class="f" id="f1">Selamat</div><div class="f" id="f2">Hari Natal</div><div class="f" id="f3">25 Desember 2026</div>
<div class="f" id="f4">Semoga damai dan sukacitanya<br>betah lama di rumahmu.</div>
<div id="nm"><div>Kirim barang / Logistik<b>0813-8138-9388</b></div><div>Tukar uang / Money changer<b>0851-8818-8122</b></div></div></div>
<div id="logo"></div><script>{JS_LIB}""" + r"""
const T=[0,4,8.1,12.6], io=x=>x<.5?8*x*x*x*x:1-Math.pow(-2*x+2,4)/2, S=(e,v)=>(typeof e=='string'?$(e):e).setAttribute('transform',v), L=(a,b,x)=>a+(b-a)*x;
const gar=$('gar'), len=gar.getTotalLength(), NB=Math.floor(len/95), BC=['#FFDE59','#ffffff','#F2A71B','#8fc0ff'], bs=[];
for(let i=1;i<NB;i++){const p=gar.getPointAtLength(i*95),g=document.createElementNS('http://www.w3.org/2000/svg','g');
  g.setAttribute('transform',`translate(${p.x} ${p.y})`);g.innerHTML=`<circle class="g" r="46" fill="${BC[i%4]}" opacity=".28"/><rect x="-8" y="-4" width="16" height="16" rx="3" fill="#0b1f45"/><path d="M0 8C20 18 18 44 0 52C-18 44-20 18 0 8Z" fill="#5b6b8c"/><path class="b" d="M0 8C20 18 18 44 0 52C-18 44-20 18 0 8Z" fill="${BC[i%4]}" stroke="#0b1f45" stroke-opacity=".25" stroke-width="3"/>`;
  $('bul').appendChild(g);bs.push([i*95/len,g.querySelector('.g'),g.querySelector('.b'),p.y]);}
const K=[[.9,930],[3.6,1750],[5.4,2650],[7.6,3700],[9.4,4500],[12,5700],[14,6440],[14.4,7000]];
function head(t){if(t<K[0][0])return 0;for(let i=1;i<K.length;i++)if(t<K[i][0])return L(K[i-1][1],K[i][1],(t-K[i-1][0])/(K[i][0]-K[i-1][0]));return 9999;}
const wins=[...document.querySelectorAll('.win')], tw=[...document.querySelectorAll('.tw')], gf=[...document.querySelectorAll('.gf')], ball=[...document.querySelectorAll('.ball')];
function render(t){
  let c=0; for(let i=1;i<4;i++) c+=io(P(t,T[i]-.75,1.5)); const y=c*1920;
  $('w').style.transform=`translateY(${-y}px)`; S('st',`translate(0 ${y*.35})`);
  tw.forEach((e,i)=>e.style.opacity=.35+.6*Math.abs(Math.sin(t*(1+i%4*.35)+i)));
  const h=head(t);
  bs.forEach(([u,g,b,yy],i)=>{const on=P(h-yy,-60,120), f=.82+.18*Math.sin(t*5+i*1.7); b.style.opacity=on; g.style.opacity=on*.3*f;});
  const s0=P(t,.05,.8); S('hs',`translate(540 930) rotate(${Math.sin(t*1.8)*7}) scale(${(.55+.45*bk(s0))*(1+.03*Math.sin(t*4))})`);
  wins.forEach((e,i)=>e.style.opacity=P(t,4.2+((i*7)%wins.length)*.11,.18));
  // teks
  for(let i=0;i<3;i++){const a=i?T[i]+.15:-.5,e=$('x'+i);e.querySelector('.a1').style.opacity=P(t,a,.35);
    [...e.querySelectorAll('.w')].forEach((w,k)=>{const q=P(t,a+.35+k*.15,.4);w.style.opacity=q;w.style.transform=`scale(${.6+.4*bk(q)})`;});}
  // nastar
  const re=io(P(t,9,.8)), sp=eo(P(t,10.6,.6)), sh=(t>9.8&&t<10.6)?Math.sin(t*38)*7:0, dx=sp*150, up=sp*70;
  const hx1=L(330,478,re)+sh-dx, hx2=L(750,602,re)+sh+dx, hy=L(1330,1110,re)-up;
  $('a1').setAttribute('d',`M150 1220Q${L(200,250,sp)} 1290 ${hx1-20} ${hy+14}`); $('a2').setAttribute('d',`M930 1220Q${L(880,830,sp)} 1290 ${hx2+20} ${hy+14}`);
  $('a1').style.opacity=$('a2').style.opacity=$('d1').style.opacity=$('d2').style.opacity=re>0.02?1:0;
  S('d1',`translate(${hx1} ${hy})`);S('d2',`translate(${hx2} ${hy})`);
  S('n1',`translate(${540+sh-dx} ${1090-up}) rotate(${-14*sp})`);S('n2',`translate(${540+sh+dx} ${1090-up}) rotate(${14*sp})`);
  const bob=Math.sin(t*3)*6, hop=Math.abs(Math.sin(P(t,10.7,1.2)*Math.PI*2))*28;
  S('k1',`translate(${200+re*25} ${900+bob-hop}) rotate(${re*6-sp*10})`);S('k2',`translate(${880-re*25} ${900-bob-hop}) rotate(${-re*6+sp*10})`);
  document.querySelectorAll('.eye').forEach((e,i)=>{e.setAttribute('transform',`translate(${i?-12:12} 8)`);e.style.opacity=sp>.3?0:1;});
  document.querySelectorAll('.hap').forEach(e=>e.style.opacity=sp>.3?1:0);
  $('sub').style.opacity=P(t,10.8,.35); $('sub').style.transform=`rotate(-2deg) translateY(${(1-eo(P(t,10.8,.5)))*30}px)`;
  // penutup
  S('tree',`translate(540 1200) rotate(${Math.sin(t*1.5)*.7}) translate(-540 -1200)`);
  const lit=P(t,14,.4); S('ts',`translate(540 6462) rotate(${Math.sin(t*2)*8}) scale(${(.6+.4*bk(lit))*(1+.05*Math.sin(t*4)*lit)})`);
  $('tg').style.opacity=lit*(.38+.08*Math.sin(t*3));
  ball.forEach((e,i)=>e.style.opacity=.35+.65*P(t,14+i*.06,.2)*(.8+.2*Math.sin(t*5+i*2)));
  gf.forEach((e,i)=>{const q=P(t,13.5+i*.18,.5);e.style.opacity=q>0?1:0;S(e,`translate(0 ${(1-bk(q))*-120})`);});
  $('tail').setAttribute('d',`M70-20C140-20 ${130+Math.sin(t*2.4)*18}-90 ${100+Math.sin(t*2.4)*30}-96`);
  const q=(id,s,k=50)=>{const v=eo(P(t,s,.55));$(id).style.opacity=v;$(id).style.transform=`translateY(${(1-v)*k}px)`;};
  q('f1',13.2);const v=P(t,13.5,.6);$('f2').style.opacity=Math.min(1,v*3);$('f2').style.transform=`scale(${.6+.4*bk(v)}) rotate(-2deg)`;q('f3',14);q('f4',14.7);q('nm',15.3,80);
}
render(0)</script>"""
if __name__ == "__main__":
    if sys.argv[1] == "--html": open(sys.argv[2], "w").write(html)
    else: render(html, DUR, sys.argv[1], sys.argv[2])
