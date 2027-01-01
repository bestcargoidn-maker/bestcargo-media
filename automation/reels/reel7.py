"""Reel gaya `kalender-sobek`: kalender dinding disobek sepanjang 2026 lalu halaman 2027 membesar jadi langit kembang api (Tahun Baru).
usage: reel7.py out.mp4 musik.wav | reel7.py --still t1,t2 dir   (musik: music_kalender.py out.wav 24)"""
import sys; sys.path.insert(0, '.')
from engine import *
NV, KN, KR, OR = "#003479", "#FFDE59", "#F6F3EA", "#FFB800"
EYE = {"semangat": '<circle cx="-50" cy="-10" r="13"/><circle cx="50" cy="-10" r="13"/>',
       "ngantuk": '<path d="M-76-6q26 20 52 0M24-6q26 20 52 0" fill="none" stroke="#003479" stroke-width="11" stroke-linecap="round"/>',
       "kaget": f'<circle cx="-52" cy="-16" r="32" fill="#fff"/><circle cx="52" cy="-16" r="32" fill="#fff"/><circle cx="-52" cy="-16" r="12"/><circle cx="52" cy="-16" r="12"/>',
       "lega": '<path d="M-76-2q26-34 52 0M24-2q26-34 52 0" fill="none" stroke="#003479" stroke-width="11" stroke-linecap="round"/>'}
MOUTH = {"semangat": '<path d="M-44 36H44Q38 92 0 92T-44 36Z"/>', "ngantuk": '<ellipse cx="6" cy="54" rx="15" ry="11"/>',
         "kaget": '<ellipse cx="0" cy="66" rx="24" ry="33"/>', "lega": '<path d="M-44 34Q0 88 44 34" fill="none" stroke="#003479" stroke-width="12" stroke-linecap="round"/>'}
EXTRA = {"semangat": f'<path d="M-142-58Q0-112 142-58L134-100Q0-156-134-100Z" fill="{NV}"/><path d="M134-82l62-34-14 42 34 26-76-2Z" fill="{NV}"/>',
         "ngantuk": f'<g fill="{NV}" font-weight="900"><text class="z" x="130" y="-90" font-size="64">z</text><text class="z" x="182" y="-142" font-size="86">z</text></g>',
         "kaget": f'<g stroke="{NV}" stroke-width="13" stroke-linecap="round"><path d="M-176-112l-40-34M-116-160l-22-50M176-112l40-34M116-160l22-50"/></g>',
         "lega": f'<g transform="rotate(12) translate(0 -130) scale(.78)"><path d="M-78 0L0-150L78 0Q0 28-78 0Z" fill="{NV}"/><path d="M-50-54Q0-34 50-54L34-86Q0-72-34-86Z" fill="{KN}"/><circle cy="-152" r="22" fill="{OR}"/></g>'}
def sun(m):
    return f'''<svg class="sun" width="560" height="470" viewBox="-280 -270 560 470"><g class="bob">
<circle r="150" fill="{KN if m!="kaget" else OR}"/><g fill="{NV}">{EYE[m]}{MOUTH[m]}</g>
<circle cx="-98" cy="34" r="20" fill="#f4935f" opacity=".65"/><circle cx="98" cy="34" r="20" fill="#f4935f" opacity=".65"/>{EXTRA[m]}</g></svg>'''
def month(n, name, line, m): return f'<div class=pg id=p{n}><div class=mo>{name}</div>{sun(m)}<div class=ln>{line}</div></div>'
def num(n, d, bg, fg): return f'<div class=pg id=p{n} style="background:{bg};color:{fg}"><div class=nm>{d}</div></div>'
html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;src:url('file://{FONT}');font-weight:100 900}}
@font-face{{font-family:S;src:url('file://{BC}/assets/fonts/Pacifico.ttf')}} @font-face{{font-family:B;src:url('file://{BC}/assets/fonts/CaveatBrush.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;font-family:M;position:relative;background:{KR}}}
.s{{position:absolute;inset:0;overflow:hidden}} .p{{position:absolute;left:0;width:1080px;text-align:center}}
#wall{{background:repeating-linear-gradient(90deg,#F6F3EA 0 90px,#EFE9D8 90px 180px)}}
.logo{{position:absolute;border-radius:50%;background:#fff url(data:image/png;base64,{LOGO}) center/74% no-repeat}}
#cal{{position:absolute;left:130px;top:470px;width:820px;height:1010px;transform-origin:50% -60px}}
#back{{position:absolute;inset:0;border-radius:26px;background:#D9D2BD;transform:translate(14px,18px)}}
#hd{{position:absolute;left:0;top:0;width:820px;height:130px;background:{NV};border-radius:26px 26px 0 0;z-index:30;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:900;font-size:60px;letter-spacing:10px}}
#hd i{{position:absolute;top:-34px;width:26px;height:80px;border-radius:13px;background:{OR}}}
.pg{{position:absolute;left:0;top:118px;width:820px;height:892px;background:#fff;color:{NV};border-radius:0 0 26px 26px;transform-origin:12% 0;text-align:center}}
.mo{{position:absolute;top:62px;width:100%;font-weight:900;font-size:112px;letter-spacing:-1px}}
.sun{{position:absolute;left:130px;top:200px}} .ln{{position:absolute;top:690px;width:100%;font-family:B;font-size:82px;line-height:1}}
.nm{{font-weight:900;font-size:720px;line-height:892px}}
#sky{{background:{NV};transform-origin:50% 0}} #sky .p{{color:#fff}}
#wa .w{{position:absolute;left:90px;width:900px;height:200px;display:flex;align-items:center;gap:36px;border-top:6px solid {NV};color:{NV}}}
.w i{{flex:none;width:116px;height:116px;border-radius:30px;background:{KN};display:grid;place-items:center}} .w small{{display:block;font-size:36px;font-weight:700}} .w b{{font-size:78px;font-weight:900;line-height:1.1;white-space:nowrap}}
</style>
<div class=s id=wa><div class=logo style="left:440px;top:290px;width:200px;height:200px" id=lg3></div>
 <div class=p id=k1 style="top:540px;font-family:S;font-size:84px;color:{NV}">Salam hangat</div>
 <div class=p id=k2 style="top:710px;font-weight:800;font-size:48px;line-height:1.25;color:{NV}">dari keluarga besar Best Cargo</div>
 <div class=w id=w1 style="top:880px"><i>{svg(CHAT,62,NV)}</i><div><small>Kirim barang / Logistik</small><b>0813-8138-9388</b></div></div>
 <div class=w id=w2 style="top:1090px;border-bottom:6px solid {NV};height:212px"><i>{svg(CHAT,62,NV)}</i><div><small>Tukar uang / Money changer</small><b>0851-8818-8122</b></div></div>
 <div class=p id=k3 style="top:1350px;font-weight:800;font-size:44px;color:{NV}">@bestcargo.id</div></div>
<div class=s id=wall><div class=logo style="left:465px;top:200px;width:150px;height:150px;box-shadow:0 6px 20px rgba(0,52,121,.18)"></div>
 <div id=cal><div id=back></div>
 <div class=pg id=p8 style="background:{NV}"></div>
 {num(7,1,KN,NV)}{num(6,2,"#fff",NV)}{num(5,3,OR,NV)}
 {month(4,"Desember","Ternyata sampai juga!","lega")}{month(3,"Agustus","Lho, kok udah Agustus?","kaget")}{month(2,"April","Rencananya... nanti deh","ngantuk")}{month(1,"Januari","Semangat bikin rencana!","semangat")}
 <div class=pg id=p0 style="background:{KN}"><div class=p style="width:820px;top:130px;font-family:B;font-size:120px;line-height:1">Setahun kemarin<br>tuh rasanya...</div><div class=p style="width:820px;top:430px;font-weight:900;font-size:290px;letter-spacing:-8px">2026</div></div>
 <div id=hd><i style="left:170px"></i><i style="right:170px"></i><span id=yr>2026</span></div></div></div>
<div class=s id=sky><svg style="position:absolute;inset:0" width=1080 height=1920><g id=fw></g><g id=cf></g></svg>
 <div class=logo id=lg2 style="left:465px;top:200px;width:150px;height:150px"></div>
 <div class=p id=g1 style="top:610px;font-family:S;font-size:120px">Selamat</div>
 <div class=p id=g2 style="top:800px;font-family:B;font-size:216px;line-height:1;color:{KN}">Tahun Baru</div>
 <div class=p id=g3 style="top:985px;font-weight:900;font-size:300px;line-height:1;letter-spacing:-6px"><span>2</span><span>0</span><span>2</span><span>7</span></div>
 <div class=p id=g4 style="top:1330px;font-weight:700;font-size:48px;line-height:1.35">Semoga rencananya jalan,<br>dan hatinya tetap ringan.</div></div>
<style>#g3 span{{display:inline-block}}</style>
<script>{JS_LIB}
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, all=c=>[...document.querySelectorAll(c)], T=[2,4,6,8,10,11,12,13], Z=13.15, E=19.5;
function up(e,t,a){{const p=eo(P(t,a,.5));e.style.opacity=p;e.style.transform=`translateY(${{(1-p)*60}}px)`}}
function pop(e,t,a){{const p=P(t,a,.45);e.style.opacity=p>0?1:0;e.style.transform=`scale(${{p>0?.4+.6*bk(p):0}})`}}
const rag=(()=>{{let s='';for(let i=40;i>=0;i--)s+=`,${{i*2.5}}% ${{i%2?0:1.2+(i*7%5)*.45}}%`;return `polygon(0 100%,100% 100%${{s}})`}})();
const F=[[250,420,230,13.2],[830,390,260,14.1],[190,1560,180,15.1],[890,1540,210,16.2],[540,470,190,17.3],[900,560,200,18.4],[200,520,210,16.7]];
function fire(t){{let h='';F.forEach(([x,y,R,a],j)=>{{const p=P(t,a,1.9);if(p<=0||p>=1)return;const r=R*eo(Math.min(1,p*1.5)),o=1-Math.pow(p,3);
 for(let i=0;i<20;i++){{const q=i*Math.PI/10+j,l=i%2?r:r*.68,c=Math.cos(q),s=Math.sin(q),g=70*p*p,k=i%2?'{KN}':(j%2?'#fff':'{OR}');
 h+=`<path d="M${{x+c*l*.55}} ${{y+s*l*.55+g*.6}}L${{x+c*l*.9}} ${{y+s*l*.9+g}}" stroke="${{k}}" stroke-width="8" stroke-linecap="round" opacity="${{o}}"/><circle cx="${{x+c*l}}" cy="${{y+s*l+g}}" r="7" fill="${{k}}" opacity="${{o}}"/>`}}}});$('fw').innerHTML=h;
 h='';if(t>13.3)for(let i=0;i<46;i++){{const x=(i*233)%1080+Math.sin(t*2+i)*26,y=-60+(t-13.3)*(230+(i*37)%170)-((i*191)%1100);if(y>-40)h+=`<rect x="-12" y="-7" width="24" height="14" rx="3" fill="${{['{KN}','#fff','{OR}'][i%3]}}" opacity=".85" transform="translate(${{x}} ${{y}}) rotate(${{t*160+i*50}}) scale(1 ${{Math.cos(t*6+i)}})"/>`}}$('cf').innerHTML=h}}
function render(t){{
 const sky=t>=Z;
 $('wall').style.visibility=t<Z+.75?'visible':'hidden';
 for(let i=0;i<8;i++){{const e=$('p'+i),p=P(t,T[i]-.12,.85);e.style.visibility=p<1?'visible':'hidden';
  // sudut kanan terangkat dulu, lalu lepas dan jatuh
  const a=eo(cl(p/.35,0,1)),b=cl((p-.25)/.75,0,1),d=i%2?-1:1;e.style.transformOrigin=d>0?'12% 0':'88% 0';
  e.style.clipPath=p>0?rag:'none';e.style.zIndex=p>0?40:20-i;
  e.style.transform=`translate(${{d*-260*b}}px,${{1750*b*b}}px) rotate(${{d*(9*a+34*b)}}deg)`}}
 let sw=Math.sin(t*2.2)*.7;for(const x of T)if(t>x)sw+=Math.sin((t-x)*16)*2.2*Math.exp(-(t-x)*5);
 $('cal').style.transform=`rotate(${{sw}}deg)`; $('yr').textContent=t>=13?'2027':'2026';
 all('.bob').forEach((e,i)=>e.setAttribute('transform',`translate(0 ${{-Math.abs(Math.sin(t*6.283))*16}}) rotate(${{Math.sin(t*3.14)*5}})`));
 all('.z').forEach((e,i)=>e.setAttribute('opacity',.35+.65*Math.abs(Math.sin(t*3-i))));
 all('.nm').forEach((e,i)=>{{const k=12-i;e.style.transform=`scale(${{1+.12*Math.exp(-Math.max(0,t-k)*6)}})`}});
 // halaman 2027 membesar jadi langit
 const z=io(P(t,Z,.6)),q=P(t,E-.1,.9),b=q*q;
 $('sky').style.visibility=sky&&q<1?'visible':'hidden';
 const L=130*(1-z),TT=588*(1-z),B=1480+440*z;
 $('sky').style.clipPath=q>0?rag:`inset(${{TT}}px ${{L}}px ${{1920-B}}px ${{L}}px round ${{26*(1-z)}}px)`;
 $('sky').style.transformOrigin='10% 0';$('sky').style.transform=`translate(${{-200*b}}px,${{2300*b}}px) rotate(${{24*eo(q)*q}}deg)`;
 fire(t); pop($('lg2'),t,13.6); up($('g1'),t,13.7); pop($('g2'),t,14);
 all('#g3 span').forEach((e,i)=>{{const p=P(t,14.4+i*.12,.5);e.style.opacity=p>0?1:0;e.style.transform=`translateY(${{(1-bk(p))*-120+Math.sin(t*4-i*.7)*(p>=1?9:0)}}px)`}});
 up($('g4'),t,15.4);
 pop($('lg3'),t,19.9);up($('k1'),t,20);up($('k2'),t,20.15);up($('w1'),t,20.3);up($('w2'),t,20.45);up($('k3'),t,20.6);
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
else: render(html, 24, sys.argv[1], sys.argv[2], workers=3)
