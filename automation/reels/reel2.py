import sys; sys.path.insert(0, '.')
from engine import *
SCALE = "M12 3c-1.27 0-2.4.8-2.82 2H3v2h1.95L2 14c-.47 2 1 3 3.5 3s4.06-1 3.5-3L6.05 7h3.12c.33.85.98 1.5 1.83 1.83V20H2v2h20v-2h-9V8.82c.85-.32 1.5-.97 1.82-1.82h3.13L15 14c-.47 2 1 3 3.5 3s4.06-1 3.5-3l-2.95-7H21V5h-6.17C14.4 3.8 13.27 3 12 3zm0 2a1 1 0 0 1 1 1 1 1 0 0 1-1 1 1 1 0 0 1-1-1 1 1 0 0 1 1-1zm-5.75 2.5L7.75 12h-3l1.5-4.5zm11.5 0L19.25 12h-3l1.5-4.5z"
iso = """<svg class="a" id="iso" width="1080" height="1920" style="left:0;top:0" viewBox="0 0 1080 1920">
<g id="isog" style="transform-origin:540px 1020px">
<polygon points="280,870 540,1020 540,1320 280,1170" fill="#FFDE59"/>
<polygon points="540,1020 800,870 800,1170 540,1320" fill="#E3B436"/>
<polygon points="540,720 800,870 540,1020 280,870" fill="#FFEC99"/>
<line x1="410" y1="795" x2="670" y2="945" stroke="#c48a1c" stroke-width="34"/>
<line x1="670" y1="945" x2="670" y2="1245" stroke="#b07a14" stroke-width="34"/>
<g id="lp" opacity="0"><line x1="560" y1="1360" x2="820" y2="1210" stroke="#fff" stroke-width="6"/><text x="735" y="1345" fill="#fff" font-family="M" font-weight="900" font-size="64">P</text></g>
<g id="ll" opacity="0"><line x1="520" y1="1360" x2="260" y2="1210" stroke="#fff" stroke-width="6"/><text x="300" y="1345" fill="#fff" font-family="M" font-weight="900" font-size="64">L</text></g>
<g id="lt" opacity="0"><line x1="840" y1="880" x2="840" y2="1170" stroke="#fff" stroke-width="6"/><text x="868" y="1045" fill="#fff" font-family="M" font-weight="900" font-size="64">T</text></g>
</g></svg>"""
def tip(i, txt, sub):
    return f'''<div class="a card tip" id="tp{i}" style="left:70px;top:{600+i*280}px"><div class="n">{i+1}</div>
    <div><div class="tt">{txt}</div><div class="ts">{sub}</div></div></div>'''
body = f"""
<style>{CTA_CSS}
.tip{{width:940px;height:240px;display:flex;align-items:center;gap:36px}}
.tip .n{{flex:none;width:130px;height:130px;border-radius:50%;background:#FFDE59;color:#04183f;font-size:76px;font-weight:900;display:grid;place-items:center}}
.tt{{font-size:52px;font-weight:900;line-height:1.1}} .ts{{font-size:32px;font-weight:600;color:#cfe0ff;margin-top:8px}}
.bv{{display:inline-block;background:#FFDE59;color:#04183f;padding:6px 30px;border-radius:24px;margin-top:12px}}
#biglogo{{background:#fff url(data:image/png;base64,{LOGO}) center/88% no-repeat;box-shadow:0 30px 80px rgba(0,0,0,.45)}}
</style>
<div class="head a" id="head"><div class="logo"></div><div class="brand">BEST CARGO<small>ONE CARGO FOR ALL COUNTRIES</small></div></div>

<div class="a" id="sc" style="left:560px;top:360px">{svg(SCALE,420,"rgba(255,222,89,.95)")}</div>
<div class="a tag" id="t1" style="left:70px;top:840px">Tips kargo</div>
<div class="a h" id="h1" style="left:70px;top:940px;width:980px;font-size:88px">Barangnya ringan,</div>
<div class="a h y" id="h2" style="left:70px;top:1050px;width:980px;font-size:88px">kok ongkirnya mahal?</div>

<div class="a m" id="b0" style="left:0;width:1080px;top:340px;text-align:center">Karena dihitung pakai<br><span class="bv">BERAT VOLUME</span></div>
{iso}
<div class="a card" id="fm" style="left:140px;width:800px;top:1430px;text-align:center;padding:24px"><div style="font-size:64px;font-weight:900">P × L × T</div><div style="font-size:30px;font-weight:600;color:#cfe0ff">bukan cuma berat di timbangan</div></div>

<div class="a m" id="q0" style="left:70px;top:390px;width:960px">3 tips biar <span class=y>ongkir hemat</span></div>
{tip(0,"Packing serapat mungkin","jangan banyak ruang kosong")}
{tip(1,"Ganti kardus kegedean","pakai ukuran yang pas")}
{tip(2,"Gabung barang kecil","jadikan satu paket")}

<div class="a h" id="g1" style="left:0;width:1080px;top:600px;text-align:center;font-size:92px">Bingung<br>ngitungnya?</div>
<div class="a m" id="g2" style="left:90px;width:900px;top:900px;text-align:center;font-size:56px">Kirim ukuran barangmu,<br>kami hitungin</div>
<div class="a" id="g3" style="left:0;width:1080px;top:1100px;text-align:center"><span style="display:inline-block;font-size:130px;font-weight:900;color:#04183f;background:#FFDE59;padding:6px 50px;border-radius:30px;transform:rotate(-4deg);box-shadow:0 24px 70px rgba(255,222,89,.4)">GRATIS</span></div>

{cta_html("Harga termurah,<br><span class=y>cek via WA!</span>")}
"""
js = r"""
function render(t){
  base(t); wipe(t,[3.6,9.4,15.2,18.2]);
  show('head',t,0.1,18.2,'down');
  show('sc',t,0.1,3.6,'pop',` rotate(${Math.sin(t*4)*10}deg)`);
  show('t1',t,0.25,3.6,'left'); show('h1',t,0.45,3.6,'up'); show('h2',t,1.3,3.6,'pop');
  // S2
  show('b0',t,3.7,9.4,'down'); show('iso',t,3.8,9.4,'pop');
  const g=$('isog'), grow=0.75+0.3*eo(P(t,4.2,1.6)); g.style.transform=`scale(${grow}) translateY(${Math.sin(t*2.5)*8}px)`;
  [['ll',5.6],['lp',6.1],['lt',6.6]].forEach(([id,a])=>$(id).setAttribute('opacity',eo(P(t,a,0.4))));
  show('fm',t,7.2,9.4,'up');
  // S3
  show('q0',t,9.5,15.2,'down');
  for(let i=0;i<3;i++) show('tp'+i,t,9.9+i*1.1,15.2,i%2?'right':'left');
  // S4
  show('g1',t,15.3,18.2,'pop'); show('g2',t,15.9,18.2,'up'); show('g3',t,16.5,18.2,'pop');
  // S5
  show('biglogo',t,18.3,99,'pop',` translateY(${Math.sin(t*2.4)*10}px)`);
  show('c1',t,18.6,99,'up'); show('c2',t,19.0,99,'pop',` scale(${1+0.04*Math.max(0,Math.sin((t-19.5)*6))})`); show('c4',t,19.25,99,'pop'); show('c3',t,19.4,99,'up');
}
"""
html = page(body, js)
if len(sys.argv) > 2: open('r2.html','w').write(html)
else: render(html, 21.5, sys.argv[1], 'm2.wav')
