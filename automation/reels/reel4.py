"""Gaya `bunga-tumbuh`: cerita Hari Ibu, benih jadi bunga. Tanpa elemen kargo/jualan.
usage: python3 reel4.py out.mp4 music.wav | python3 reel4.py --html out.html"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import BC, LOGO, JS_LIB, render
DUR = 21
HEART = "M0 30C-8 22-34 4-34-14C-34-34-8-38 0-18C8-38 34-34 34-14C34 4 8 22 0 30Z"
petal = lambda n, r0, l, w, col, off=0: "".join(
    f'<ellipse class="pt" cx="0" cy="{-(r0+l/2)}" rx="{w}" ry="{l/2}" fill="{col}" transform="rotate({360*i/n+off})"/>' for i in range(n))
smile = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke-linecap="round" stroke-width="7">'
    '<path d="M-42 0q14-15 28 0M14 0q14-15 28 0" stroke="#3a2a24"/><path d="M-18 24q18 20 36 0" stroke="#b5485c"/>'
    '<g fill="#f49aa6" stroke="none" opacity=".75"><circle cx="-50" cy="22" r="13"/><circle cx="50" cy="22" r="13"/></g></g>')
SK, HAIR = "#f6c7a8", "#4a2c22"
lines = [("Dulu,", "aku cuma benih kecil."), ("Tiap hari Ibu siram,", "pakai sabar."),
         ("Waktu hujan deras,", "Ibu jadi payungnya."), ("Sekarang aku mekar,", "karena Ibu.")]
cols = [("#F29F05", "#003479"), ("#003479", "#003479"), ("#FFDE59", "#fff"), ("#8a4b00", "#003479")]
texts = "".join(f'<div class="tx" id="x{i}"><div class="a1" style="color:{c[0]}">{a}</div><div class="a2" style="color:{c[1]}">'
    + " ".join(f'<span class="w">{w}</span>' for w in b.split()) + '</div></div>' for i, ((a, b), c) in enumerate(zip(lines, cols)))
html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;src:url('file://{BC}/assets/fonts/Montserrat.ttf');font-weight:100 900}}
@font-face{{font-family:Script;src:url('file://{BC}/assets/fonts/Pacifico.ttf')}}
@font-face{{font-family:Brush;src:url('file://{BC}/assets/fonts/CaveatBrush.ttf')}}
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#F6F3EA}}
.bg,svg.sc{{position:absolute;inset:0}}
.tx{{position:absolute;left:60px;width:960px;top:330px;text-align:center;opacity:0}}
.a1{{font-family:Script;font-size:74px;line-height:1.35}} .a2{{font-family:Brush;font-size:124px;line-height:1}}
.w{{display:inline-block}}
#logo{{position:absolute;left:465px;top:130px;width:150px;height:150px;border-radius:50%;background:#fff url(data:image/png;base64,{LOGO}) center/88% no-repeat;box-shadow:0 8px 24px rgba(0,0,0,.12)}}
#fin{{position:absolute;left:0;width:1080px;top:285px;text-align:center}}
#f1{{font-family:Script;color:#F29F05;font-size:84px;line-height:1.3}} #f2{{font-family:Brush;color:#003479;font-size:210px;line-height:.85}}
#f3{{font-family:M;font-weight:800;color:#003479;font-size:38px;margin-top:14px}}
#f4{{position:absolute;left:90px;width:900px;top:1232px;text-align:center;font-family:Brush;color:#003479;font-size:62px;line-height:1.05}}
#nm{{position:absolute;left:80px;width:920px;top:1370px;height:150px;border-radius:40px;background:#003479;display:flex;font-family:M;color:#fff;text-align:center;align-items:center}}
#nm div{{flex:1;font-size:25px;font-weight:700}} #nm b{{display:block;font-size:44px;font-weight:900;color:#FFDE59;margin-top:4px}} #nm div+div{{border-left:3px solid rgba(255,255,255,.25)}}
</style>
<div class="bg" id="b1" style="background:#FFEFA8"></div><div class="bg" id="b2" style="background:#003479"></div>
<div class="bg" id="b3" style="background:#FFDE59"></div><div class="bg" id="b4" style="background:#F6F3EA"></div>
<svg class="sc" viewBox="0 0 1080 1920">
 <g id="rays" transform="translate(540 850)">{"".join(f'<path d="M0 0L-75-1500H75Z" fill="#fff" opacity=".28" transform="rotate({i*30})"/>' for i in range(12))}</g>
 <g id="rain" stroke="#8fb4ec" stroke-width="6" stroke-linecap="round"></g>
 <g id="cam">
  <path id="hill" d="M-1200 1440Q540 1310 2280 1440V2600H-1200Z" fill="#7a4a30"/>
  <path d="M-1200 1440Q540 1310 2280 1440V1476Q540 1346-1200 1476Z" fill="#5fa04e"/>
  <g id="seed" transform="translate(540 1440)"><ellipse rx="50" ry="38" fill="#e2a55c"/><ellipse rx="50" ry="38" fill="none" stroke="#b97a35" stroke-width="5"/>{smile(0,-4,.5)}</g>
  <path id="stem" fill="none" stroke="#4c8c3e" stroke-width="20" stroke-linecap="round"/>
  {"".join(f'<path id="lf{i}" d="M0 0C40-70 130-80 185-30C130 25 50 30 0 0Z" fill="#6db35a"/>' for i in range(4))}
  <g id="flower"><g id="pet">{petal(14,62,120,36,"#F2A71B",13)}{petal(14,58,105,32,"#FFC93C")}</g>
   <g id="bud"><path d="M-46 30C-60-30-20-70 0-84C20-70 60-30 46 30Z" fill="#6db35a"/><path d="M-18-40Q0-120 18-40Z" fill="#FFC93C"/></g>
   <g id="cen"><circle r="80" fill="#8a5a35"/><circle r="66" fill="#f0c48a"/>{smile(0,-6,.8)}</g></g>
 </g>
 <g id="can"><path d="M190 60L620 160" stroke="#0a4aa3" stroke-width="96" stroke-linecap="round"/><path d="M150 50L215 66" stroke="{SK}" stroke-width="66" stroke-linecap="round"/>
  <path d="M110-60C240-90 240 110 110 90" fill="none" stroke="#003479" stroke-width="24"/><path d="M-90 40L-215-70" stroke="#003479" stroke-width="34"/><path d="M-250-50L-190-112" stroke="#F2A71B" stroke-width="26" stroke-linecap="round"/>
  <path d="M-100-90H110L125 120H-115Z" fill="#003479"/><rect x="-108" y="0" width="226" height="40" fill="#FFC93C"/><circle cx="150" cy="50" r="38" fill="{SK}"/></g>
 <g id="drops" fill="#3f86e0"></g>
 <g id="umb"><path d="M0-10V400" stroke="#d9e4f7" stroke-width="16"/><path d="M-560 640L-10 390" stroke="#F2A71B" stroke-width="90" stroke-linecap="round"/><circle cy="385" r="42" fill="{SK}"/>
  <path d="M-330 0C-310-250 310-250 330 0Q275-45 220 0Q165-45 110 0Q55-45 0 0Q-55-45-110 0Q-165-45-220 0Q-275-45-330 0Z" fill="#FFDE59"/>
  <path d="M-110 0Q-55-45 0 0Q55-45 110 0C105-110 60-170 0-188C-60-170-105-110-110 0Z" fill="#F2A71B"/><path d="M0-186V-222" stroke="#d9e4f7" stroke-width="14" stroke-linecap="round"/></g>
 <g id="low"><path d="M-20 1690Q540 1570 1100 1690V1940H-20Z" fill="#5fa04e"/>{"".join(f'<g transform="translate({x} {y})"><path d="M0 0V70" stroke="#3f7a33" stroke-width="9"/>{petal(8,10,30,11,c)}<circle r="13" fill="#8a5a35"/></g>' for x,y,c in [(90,1650,"#FFDE59"),(230,1690,"#F6F3EA"),(400,1625,"#FFC93C"),(560,1700,"#FFDE59"),(720,1628,"#F6F3EA"),(870,1700,"#FFC93C"),(1000,1650,"#FFDE59")])}</g>
 <g id="big"><g id="ring">{petal(18,225,120,48,"#F2A71B",10)}{petal(18,215,105,44,"#FFC93C")}</g>
  <circle r="240" fill="#FFEFA8" stroke="#8a5a35" stroke-width="14"/><clipPath id="cp"><circle r="233"/></clipPath>
  <g clip-path="url(#cp)"><g id="duo">
   <circle cx="-75" cy="-178" r="48" fill="{HAIR}"/><ellipse cx="-68" cy="-45" rx="118" ry="122" fill="{HAIR}"/>
   <path d="M-260 260C-250 110-150 80-68 80C30 80 90 140 100 260Z" fill="#003479"/><rect x="-96" y="40" width="54" height="66" rx="24" fill="#eeb591"/>
   <ellipse cx="-66" cy="-30" rx="94" ry="100" fill="{SK}"/><path d="M-164-40C-160-150-20-170 28-70C-30-70-80-85-100-110C-110-80-130-55-164-40Z" fill="#5a3528"/>
   {smile(-60,-18,1)}<circle cx="-160" cy="8" r="8" fill="#FFC93C"/>
   <path d="M0 270C0 175 45 150 100 150C165 150 200 190 205 270Z" fill="#fff"/><path d="M8 215H200M2 245H205" stroke="#F2A71B" stroke-width="13"/>
   <circle cx="92" cy="72" r="82" fill="{SK}"/><path d="M8 70C0-40 175-50 178 62C150 60 110 45 90 22C70 50 40 65 8 70Z" fill="#1f1a1a"/>{smile(92,84,.85)}
   <path d="M-215 245C-120 170 20 190 118 212" fill="none" stroke="#0a4aa3" stroke-width="58" stroke-linecap="round"/><circle cx="135" cy="214" r="30" fill="{SK}"/>
  </g></g></g>
 <g id="hearts">{"".join(f'<path id="ht{i}" d="{HEART}" fill="{["#F2A71B","#003479","#f49aa6"][i%3]}"/>' for i in range(10))}</g>
</svg>
<div id="logo"></div>{texts}
<div id="fin"><div id="f1">Selamat</div><div id="f2">Hari Ibu</div><div id="f3">22 Desember 2026</div></div>
<div id="f4">Makasih ya, Bu. Untuk semuanya.</div>
<div id="nm"><div>Kirim barang / Logistik<b>0813-8138-9388</b></div><div>Tukar uang / Money changer<b>0851-8818-8122</b></div></div>
<script>{JS_LIB}""" + r"""
const T=[0,3.7,7.3,10.9,14.6], io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, S=(id,v)=>$(id).setAttribute('transform',v), O=(id,v)=>$(id).style.opacity=v;
const L=(a,b,x)=>a+(b-a)*x;
$('rain').innerHTML=Array.from({length:70},()=>'<line/>').join('');
$('drops').innerHTML=Array.from({length:14},()=>'<path d="M0-18C10-2 13 4 13 10A13 13 0 0 1-13 10C-13 4-10-2 0-18Z"/>').join('');
function render(t){
  // latar: lingkaran membesar dari tanaman
  for(let i=1;i<5;i++) $('b'+i).style.clipPath=`circle(${io(P(t,T[i]-.35,.9))*1750}px at 540px ${i==4?850:1250}px)`;
  // tumbuh
  const g=.10*eo(P(t,1.9,1.4))+.34*io(P(t,4.9,2.1))+.2*io(P(t,8.2,2.2))+.36*io(P(t,10.8,1.3)), H=565*g, sw=Math.sin(t*1.7)*.02;
  const z=L(2.1,1,.55*io(P(t,3.4,1.6))+.45*io(P(t,7,1.6)))*(1+.25*P(t,T[4]-.2,.6));
  S('cam',`translate(540 1400) scale(${z}) translate(-540 -1400)`); O('cam',1-P(t,T[4]-.1,.4));
  S('seed',`translate(540 ${L(1010,1375,Math.min(1,Math.pow(P(t,.1,.6),2)))+55*io(P(t,1.6,.6))}) rotate(${Math.sin(t*5)*6*(1-P(t,1.5,.3))})`); O('seed',1-P(t,2.6,.6));
  const px=u=>540+Math.sin(u*3.1)*38*g+sw*620*u*u*g, py=u=>1378-H*u;
  $('stem').setAttribute('d','M'+Array.from({length:21},(_,i)=>px(i/20)+' '+py(i/20)).join('L')); O('stem',g>0?1:0);
  [.04,.2,.36,.5].forEach((h,i)=>{const s=bk(cl((g-h)/.12,0,1))*(g>h?1:0),u=g?Math.min(1,h/g*.85):0,d=i%2?-1:1;
    S('lf'+i,`translate(${px(u)} ${py(u)}) scale(${d*s*L(.85,1,i%2)} ${s}) rotate(${-14+Math.sin(t*2+i)*5})`);});
  const bl=P(t,11.7,.9), bd=P(t,6,.8);
  S('flower',`translate(${px(1)} ${py(1)}) rotate(${Math.sin(t*1.7)*4})`);
  S('bud',`scale(${eo(bd)*(1-P(t,11.7,.25))})`); S('pet',`scale(${bl?bk(bl)*1.12:0}) rotate(${(1-eo(bl))*-90})`); S('cen',`scale(${bl?bk(bl)*1.1:0})`);
  S('rays',`translate(540 850) rotate(${t*9})`); O('rays',P(t,11.5,.6)*(1-P(t,T[4]-.2,.5)));
  // siram
  const c=eo(P(t,3.9,.7))*(1-io(P(t,6.7,.6)));
  S('can',`translate(${L(1500,850,c)} 960) rotate(${-24*io(P(t,4.5,.5))*(1-P(t,6.4,.4))})`);
  [...$('drops').children].forEach((e,i)=>{const f=((t*1.3+i*.137)%1),st=t-f/1.3,on=st>4.9&&st<6.35&&c>.9;
    e.setAttribute('transform',`translate(${622-f*95+((i*37)%60)-30} ${985+f*f*390})`);e.style.opacity=on?1:0;});
  // hujan + payung
  const r=P(t,7.5,.4)*(1-P(t,10.3,.6)), u=bk(P(t,8,.7))*(1-io(P(t,10.5,.5)));
  S('umb',`translate(${L(-700,540,u)} ${900+Math.sin(t*2.5)*8}) rotate(${17+Math.sin(t*2.1)*2})`);
  [...$('rain').children].forEach((e,i)=>{const x=(i*173)%1120-20,f=(t*(1.1+(i%5)*.09)+i*.381)%1,y=660+f*760,hid=u>.6&&Math.abs(x-540)<330&&y>740;
    e.setAttribute('x1',x);e.setAttribute('x2',x-8);e.setAttribute('y1',y);e.setAttribute('y2',y+46);e.style.opacity=hid?0:r*.8*Math.min(1,f*6);});
  // teks cerita
  for(let i=0;i<4;i++){const a=T[i]+(i?.35:.3),o=P(t,T[i+1]-.35,.3),e=$('x'+i);e.style.opacity=P(t,a,.35)*(1-o);e.style.transform=`translateY(${-40*o}px)`;
    [...e.querySelectorAll('.w')].forEach((w,k)=>{const q=P(t,a+.45+k*.17,.4);w.style.opacity=q;w.style.transform=`translateY(${(1-eo(q))*50}px) rotate(${(1-eo(q))*8}deg)`;});}
  // penutup
  const b=P(t,14.8,.9); S('big',`translate(540 935) scale(${b?bk(b)*.86:0})`); S('ring',`rotate(${t*7})`); S('duo',`translate(4 8) rotate(${Math.sin(t*1.9)*2.5})`);
  const q=(id,s,k=60)=>{const v=eo(P(t,s,.6));$(id).style.opacity=v;$(id).style.transform=`translateY(${(1-v)*k}px)`;};
  S('low',`translate(0 ${(1-eo(P(t,14.9,.8)))*400})`); q('f1',15.2); const v=P(t,15.5,.6);O('f2',Math.min(1,v*3));$('f2').style.transform=`scale(${.5+.5*bk(v)}) rotate(-3deg)`; q('f3',16); q('f4',16.7); q('nm',17.3,90);
  for(let i=0;i<10;i++){const f=((t-15.6)*.2+i*.1)%1,on=t>15.6+i*.12&&f>0,sd=i%2?1:-1;
    S('ht'+i,`translate(${540+sd*(385+(i*29)%90)+Math.sin(t*2+i)*14} ${1190-f*560}) scale(${.55+(i%4)*.14})`);O('ht'+i,on?Math.sin(Math.PI*f)*.9:0);}
}
render(0)</script>"""
if __name__ == "__main__":
    if sys.argv[1] == "--html": open(sys.argv[2], "w").write(html)
    else: render(html, DUR, sys.argv[1], sys.argv[2])
