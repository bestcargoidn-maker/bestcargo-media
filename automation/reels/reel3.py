import sys; sys.path.insert(0, '.')
from engine import *
def item(sid, i, top, txt):
    return f'<div class="a pill2" id="{sid}{i}" style="top:{top+i*150}px"><span>{svg(CHECK,52,"#04183f","ck")}{txt}</span></div>'
def mode(pre, icon, title, est, items, top=560):
    return (f'<div class="a card big" id="{pre}c" style="left:70px;top:{top}px"><div class="ic">{svg(icon,110,"#04183f")}</div>'
            f'<div><div class="sn">{title}</div><div class="se">{est}</div></div></div>'
            + "".join(item(pre+"i", i, top+330, t) for i, t in enumerate(items)))
body = f"""
<style>{CTA_CSS}
.big{{width:940px;height:270px;display:flex;align-items:center;gap:40px}}
.big .ic{{flex:none;width:170px;height:170px;border-radius:50%;background:#FFDE59;display:grid;place-items:center}}
.sn{{font-size:76px;font-weight:900;color:#fff;line-height:1.05}} .se{{font-size:36px;font-weight:700;color:#FFDE59;margin-top:6px}}
.pill2{{left:70px;width:940px;font-size:46px;font-weight:800;color:#fff}}
.pill2 span{{display:flex;align-items:center;gap:24px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.28);border-radius:60px;padding:22px 34px}}
.pill2 .ck{{flex:none;background:#FFDE59;border-radius:50%;padding:6px}}
.vs{{left:0;width:1080px;text-align:center;top:700px}}
.vs .ico{{display:inline-grid;place-items:center;width:300px;height:300px;border-radius:50%;background:#FFDE59;margin:0 40px;box-shadow:0 24px 70px rgba(255,222,89,.35)}}
#vsx{{left:0;width:1080px;top:790px;text-align:center;font-size:110px;font-weight:900;color:#fff;z-index:3}}
#stamp{{left:90px;top:640px;width:900px;text-align:center}}
#stamp .t1{{font-size:96px;font-weight:900;color:#fff}}
#stamp .t2{{display:inline-block;margin-top:16px;font-size:100px;line-height:1.05;font-weight:900;color:#04183f;background:#FFDE59;padding:18px 46px;border-radius:30px;transform:rotate(-4deg);box-shadow:0 24px 70px rgba(255,222,89,.4)}}
.pill{{left:0;width:1080px;text-align:center;font-size:48px;font-weight:800;color:#fff}}
.pill span{{display:inline-flex;align-items:center;gap:16px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);border-radius:60px;padding:20px 40px}}
#biglogo{{background:#fff url(data:image/png;base64,{LOGO}) center/88% no-repeat;box-shadow:0 30px 80px rgba(0,0,0,.45)}}
</style>
<div class="head a" id="head"><div class="logo"></div><div class="brand">BEST CARGO<small>ONE CARGO FOR ALL COUNTRIES</small></div></div>

<div class="a vs" id="vsl" style="text-align:left;left:110px;width:auto"><div class="ico">{svg(PLANE,190,"#04183f")}</div></div>
<div class="a vs" id="vsr" style="text-align:right;left:auto;right:110px;width:auto"><div class="ico">{svg(SHIP,190,"#04183f")}</div></div>
<div class="a" id="vsx">VS</div>
<div class="a tag" id="t1" style="left:70px;top:1110px">Mau import barang?</div>
<div class="a h" id="h1" style="left:70px;top:1200px;width:960px">Kirim lewat</div>
<div class="a h y" id="h2" style="left:70px;top:1320px;width:960px">Udara atau Laut?</div>

<div class="a m" id="u0" style="left:70px;top:370px;width:960px">Pilih <span class=y>UDARA</span> kalau...</div>
{mode("u", PLANE, "Udara", "Express 6–8 hari · Reguler 7–11 hari", ["Butuh cepat / urgent", "Barang kecil & ringan", "Sampel, fashion, aksesoris"])}

<div class="a m" id="l0" style="left:70px;top:370px;width:960px">Pilih <span class=y>LAUT</span> kalau...</div>
{mode("l", SHIP, "Laut", "Estimasi 4–8 minggu", ["Barang banyak / berat", "Stok jualan, furnitur", "Mau ongkir paling hemat"])}
<div class="a" id="note" style="left:70px;top:1340px;font-size:28px;color:#9fb6e0;font-weight:600">*estimasi, bisa beda per negara asal</div>

<div class="a" id="stamp"><div class="t1">Masih bingung?</div><div class="t2">KAMI BANTU<br>PILIHKAN</div></div>
<div class="a pill" id="k1" style="top:1200px"><span>{svg(CHECK,50,"#FFDE59")}Konsultasi gratis</span></div>
<div class="a pill" id="k2" style="top:1330px"><span>{svg(CHECK,50,"#FFDE59")}Harga termurah & bersaing</span></div>

{cta_html("Cek ongkir<br><span class=y>sekarang!</span>")}
"""
js = r"""
function render(t){
  base(t); wipe(t,[3.8,9.0,14.2,17.4]);
  show('head',t,0.1,17.4,'down');
  // S1
  show('vsl',t,0.1,3.8,'left',` translateY(${Math.sin(t*3)*12}px)`);
  show('vsr',t,0.3,3.8,'right',` translateY(${Math.cos(t*3)*12}px)`);
  show('vsx',t,0.8,3.8,'pop');
  show('t1',t,1.0,3.8,'left'); show('h1',t,1.3,3.8,'up'); show('h2',t,1.9,3.8,'pop');
  // S2 udara
  show('u0',t,3.9,9.0,'down'); show('uc',t,4.2,9.0,'left');
  for(let i=0;i<3;i++) show("ui"+i,t,5.2+i*0.7,9.0,i%2?'right':'left');
  // S3 laut
  show('l0',t,9.1,14.2,'down'); show('lc',t,9.4,14.2,'right'); show('note',t,9.6,14.2,'up');
  for(let i=0;i<3;i++) show("li"+i,t,10.4+i*0.7,14.2,i%2?'left':'right');
  // S4
  show('stamp',t,14.3,17.4,'pop'); show('k1',t,15.1,17.4,'up'); show('k2',t,15.5,17.4,'up');
  // S5
  show('biglogo',t,17.5,99,'pop',` translateY(${Math.sin(t*2.4)*10}px)`);
  show('c1',t,17.8,99,'up'); show('c2',t,18.2,99,'pop',` scale(${1+0.04*Math.max(0,Math.sin((t-18.7)*6))})`); show('c4',t,18.45,99,'pop'); show('c3',t,18.6,99,'up');
}
"""
html = page(body, js)
if len(sys.argv) > 2: open('r3.html','w').write(html)
else: render(html, 21.5, sys.argv[1], 'm3.wav')
