"""Daily kurs IG Story VIDEO (1080x1920, ~17s, 3D CSS animation + original music).

Usage: python3 kurs_video.py out.mp4 [data.csv]   (no csv -> live sheet)
       python3 kurs_video.py preview.png [data.csv] --stills
"""
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "reels"))
from kurs_story import parse, fetch
from engine2 import page, render, stills, extrude, LOGO, NAVY, YEL, svg, CHAT

FLAG = lambda cc: "data:image/svg+xml;base64," + __import__("base64").b64encode(open(f"{HERE}/flags/{cc}.svg", "rb").read()).decode()

# Simple original landmark silhouettes (viewBox 0 0 400 300), drawn for this project.
LAND = {
 "th": '<path d="M200 10 L210 70 L222 70 L230 120 L250 120 L262 180 L290 180 L300 240 L340 240 L350 300 H50 L60 240 L100 240 L110 180 L138 180 L150 120 L170 120 L178 70 L190 70Z"/><path d="M60 300 L70 210 L80 300ZM320 300 L330 210 L340 300Z"/>',
 "cn": '<path d="M0 300 V210 H30 V190 H50 V210 H80 L120 170 V150 H140 V170 L200 120 L260 170 V150 H280 V170 L320 210 H350 V190 H370 V210 H400 V300Z"/><path d="M150 120 H250 L230 95 H170Z M165 95 H235 L215 70 H185Z M182 70 H218 L200 40Z"/>',
 "my": '<path d="M120 300 V80 L135 50 L150 80 V300Z M250 300 V80 L265 50 L280 80 V300Z M150 170 H250 V185 H150Z M132 50 L135 0 L138 50Z M262 50 L265 0 L268 50Z"/><path d="M0 300 V250 H60 V220 H90 V300Z M310 300 V230 H350 V260 H400 V300Z"/>',
 "vn": '<path d="M0 300 C40 200 70 140 110 150 C140 160 150 230 170 300Z M150 300 C190 180 230 120 270 140 C300 160 310 240 330 300Z M300 300 C330 230 360 210 400 220 V300Z"/><path d="M190 280 Q230 300 280 280 L270 270 Q230 285 200 270Z M232 270 V220 L262 258Z"/>',
 "hk": '<path d="M0 300 V220 H30 V180 H55 V230 H80 V140 H105 V230 H120 V100 L135 60 L150 100 V300Z M150 300 V170 H180 V120 H200 V300Z M200 300 V40 L220 10 L240 40 V300Z M240 300 V150 H270 V190 H300 V130 H325 V210 H350 V180 H375 V240 H400 V300Z"/>',
 "sg": '<path d="M60 300 V120 H130 V300Z M165 300 V120 H235 V300Z M270 300 V120 H340 V300Z M40 105 H360 Q350 80 320 85 H80 Q50 80 40 105Z"/>',
 "us": '<path d="M195 300 V140 H180 V110 H195 L200 40 L205 110 H220 V140 H205 V300Z M80 300 V200 H130 V300Z M270 300 V180 H330 V300Z"/>',
}

def build(date, items):
    n = len(items); T0 = 2.6; D = 1.9; SUM = T0 + n * D + 0.2; DUR = SUM + 5.0
    cards = ""
    for i, (code, name, cc, price) in enumerate(items):
        cards += f'''<div class="a card" id="k{i}">
 <svg class=land viewBox="0 0 400 300" preserveAspectRatio="xMidYMax meet"><g>{LAND.get(cc,"")}</g></svg>
 <div class=flag id="f{i}" style="background-image:url({FLAG(cc)})"></div>
 <div class=cn>{name}</div><div class=cc>1 {code}</div><div class=hj>HARGA JUAL</div><div class=pv><small>Rp</small><span id="v{i}" data-v="{price}">{price}</span></div></div>'''
    gap = min(172, 880 // max(n, 1))
    rows = "".join(f'''<div class="a row" style="top:{465 + i * gap}px" id="r{i}">
 <div class=rbar><div class=rn><b>{code}</b><span>{name}</span></div><div class=rp><small>Rp</small>{price}</div></div>
 <div class=rf style="background-image:url({FLAG(cc)})"></div></div>''' for i, (code, name, cc, price) in enumerate(items))
    sky = "".join(f'<svg viewBox="0 0 400 300" style="width:{w}px;height:{h}px"><g>{LAND[c]}</g></svg>' for c, w, h in
                  [("th", 200, 150), ("cn", 260, 130), ("my", 200, 190), ("hk", 220, 150), ("vn", 200, 100)])
    css = f"""
#c{{background:radial-gradient(circle at 75% 10%,#1f5fd1 0,#0a2f75 42%,#04183f 100%)}}
#dots{{position:absolute;inset:-80px;background-image:radial-gradient(rgba(255,255,255,.10) 2.5px,transparent 2.5px);background-size:40px 40px}}
.coin{{position:absolute;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3b0,#FFDE59 45%,#c9a520);box-shadow:0 0 0 8px rgba(201,165,32,.6),0 20px 40px rgba(0,0,0,.4);display:grid;place-items:center;font-weight:900;font-size:56px;color:#8a6a00}}
#logo{{left:440px;top:170px;width:200px;height:200px;border-radius:50%;background:#fff url(data:image/png;base64,{LOGO}) center/86% no-repeat;box-shadow:0 20px 50px rgba(0,0,0,.4)}}
#mc{{left:0;width:1080px;top:410px;text-align:center;color:{YEL};font-weight:800;font-size:34px;letter-spacing:8px}}
#h1{{left:0;width:1080px;top:520px;text-align:center;font-weight:900;font-size:200px;line-height:1;color:#fff;text-shadow:{extrude('#0a2a6b',16)}}}
#h2{{left:0;width:1080px;top:730px;text-align:center;font-weight:900;font-size:150px;line-height:1;color:{YEL};text-shadow:{extrude('#a8800c',18,'rgba(0,0,0,.5)')}}}
#ib{{left:0;width:1080px;top:1110px;display:flex;justify-content:center;gap:20px}}
#ib div{{background:#E3262F;color:#fff;font-weight:800;font-size:40px;padding:14px 34px;border-radius:50px;box-shadow:0 10px 0 #9e141b}} #ib b{{color:{YEL}}}
#dt{{left:240px;width:600px;top:960px;height:96px;border-radius:60px;background:{YEL};color:#04183f;font-weight:900;font-size:46px;display:grid;place-items:center;box-shadow:0 14px 0 #c9a520,0 30px 40px rgba(0,0,0,.4)}}
.card{{left:90px;top:330px;width:900px;height:1180px;border-radius:60px;background:linear-gradient(170deg,#FFF8E6 0,#fff 55%,#FFE89a 100%);box-shadow:0 30px 0 #c9a520,0 60px 90px rgba(0,0,0,.5);overflow:hidden;text-align:center;color:#04183f}}
.land{{position:absolute;left:0;bottom:0;width:900px;height:300px;background:linear-gradient(#FFE89a00,#FFD34a)}} .land g{{fill:#0a2f75;opacity:.85}}
.flag{{position:absolute;left:290px;top:50px;width:320px;height:320px;border-radius:50%;border:14px solid #fff;background-position:center;background-size:cover;box-shadow:0 18px 0 rgba(0,0,0,.15),0 30px 50px rgba(0,0,0,.3)}}
.cn{{position:absolute;left:0;right:0;top:405px;font-size:52px;font-weight:700;opacity:.75}}
.cc{{position:absolute;left:0;right:0;top:465px;font-size:150px;font-weight:900;letter-spacing:-2px;text-shadow:{extrude('#c9d6ee',10,'rgba(0,0,0,.15)')}}}
.eq{{position:absolute;left:0;right:0;top:700px;font-size:90px;font-weight:900;color:#c9a520}}
.pv{{position:absolute;left:40px;right:40px;top:665px;height:200px;z-index:2;padding-top:10px;border-radius:40px;background:{NAVY};color:{YEL};font-size:150px;font-weight:900;display:flex;align-items:center;justify-content:center;gap:16px;box-shadow:0 16px 0 #021a45}}

.hj{{position:absolute;left:300px;width:300px;top:632px;z-index:3;background:#E3262F;color:#fff;font-weight:900;font-size:30px;letter-spacing:3px;padding:8px 0;border-radius:30px;box-shadow:0 6px 0 #9e141b}}
.pv small{{font-size:60px;color:#fff}}
@font-face{{font-family:Script;src:url('file://{HERE}/../assets/fonts/Pacifico.ttf')}}
#st{{left:0;width:1080px;top:70px;text-align:center}}
#st b{{font-size:150px;font-weight:900;color:#fff;line-height:1;text-shadow:{extrude('#0a2a6b',12)}}}
#st i{{font-family:Script;font-style:normal;font-size:110px;color:{YEL};margin-left:18px;text-shadow:0 8px 0 #a8800c,0 16px 30px rgba(0,0,0,.4)}}
#st span{{display:inline-block;margin-top:18px;background:{YEL};color:#04183f;font-weight:900;font-size:40px;padding:8px 36px;border-radius:50px;box-shadow:0 8px 0 #c9a520}}
#bd{{left:0;width:1080px;top:365px;display:flex;justify-content:center;gap:16px}}
#bd div{{background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.35);color:#fff;font-weight:800;font-size:30px;padding:10px 26px;border-radius:40px;white-space:nowrap}}
#bd div:first-child{{background:#E3262F;border-color:#E3262F}}
#bd b{{color:{YEL}}}
.row{{left:50px;width:980px;height:150px}}
.rbar{{position:absolute;left:70px;right:0;top:10px;height:130px;border-radius:70px;display:flex;overflow:hidden;box-shadow:0 12px 0 #021a45,0 26px 40px rgba(0,0,0,.4)}}
.rn{{width:390px;padding-left:110px;background:linear-gradient(#fff,#e9eef8);color:#04183f;display:flex;flex-direction:column;justify-content:center}}
.rn b{{font-size:56px;font-weight:900;line-height:1}} .rn span{{font-size:25px;font-weight:700;opacity:.7}}
.rp{{flex:1;background:linear-gradient(100deg,#FFE680,{YEL} 40%,#f5c400);color:#04183f;font-size:92px;font-weight:900;display:flex;align-items:center;justify-content:flex-end;padding-right:44px;white-space:nowrap;letter-spacing:-1px}}
.rp small{{font-size:36px;margin-right:12px;opacity:.8}}
.rf{{position:absolute;left:0;top:0;width:150px;height:150px;border-radius:50%;border:9px solid #fff;background-size:cover;background-position:center;box-shadow:0 10px 26px rgba(0,0,0,.45)}}
#sky{{left:0;width:1080px;top:1290px;height:200px;display:flex;align-items:flex-end;justify-content:center;gap:0}}
#sky g{{fill:#3f78d8;opacity:.55}}
#note{{left:0;width:1080px;top:1505px;text-align:center;color:#fff;opacity:.85;font-size:26px;font-weight:600}}
.wa{{top:1550px;width:460px;height:120px;border-radius:30px;background:#fff;color:#04183f;display:flex;align-items:center;gap:16px;padding:0 22px;box-shadow:0 10px 0 #c9d6ee}}
.wa .i{{flex:none;width:70px;height:70px;border-radius:50%;background:#25D366;display:grid;place-items:center}}
.wa .l{{font-size:22px;font-weight:700}} .wa .n{{font-size:38px;font-weight:900;white-space:nowrap}}
#ig{{left:0;width:1080px;top:1700px;text-align:center;color:{YEL};font-weight:800;font-size:34px}}
"""
    wa = lambda id_, x, l, num: f'<div class="a wa" id="{id_}" style="left:{x}px"><div class=i>{svg(CHAT,38,"#fff")}</div><div><div class=l>{l}</div><div class=n>{num}</div></div></div>'
    coins = "".join(f'<div class="coin" id="co{i}" style="left:{x}px;top:{y}px">{s}</div>' for i, (x, y, s) in enumerate([(80, 1250, "Rp"), (880, 1350, "$"), (860, 120, "¥"), (60, 300, "฿")]))
    body = f"""<div id=dots></div>{coins}
<div class=a id=logo></div><div class=a id=mc>BEST CARGO · MONEY CHANGER</div>
<div class=a id=h1>KURS</div><div class=a id=h2>HARI INI</div><div class=a id=dt>{date}</div><div class=a id=ib><div><b>Rate</b> termurah</div><div>Proses <b>1 menit</b></div></div>
{cards}
<div class=a id=st><b>KURS</b><i>hari ini</i><br><span>{date}</span></div>
<div class=a id=bd><div>HARGA JUAL</div><div><b>Rate</b> termurah</div><div>Proses <b>1 menit</b></div></div>
<div class=a id=sky>{sky}</div>{rows}
<div class=a id=note>Kurs dapat berubah sewaktu-waktu. Hubungi WA untuk konfirmasi.</div>
{wa('w1',70,'Tukar uang','0851-8818-8122')}{wa('w2',550,'Kirim barang / Logistik','0813-8138-9388')}
<div class=a id=ig>@bestcargo.id</div>"""
    js = f"""
const N={n},T0={T0},D={D},SUM={SUM};
function fmt(s,k){{const dec=s.includes(',')?s.split(',')[1].length:0; const v=parseFloat(s.replace(/\\./g,'').replace(',','.'))*k;
  return v.toLocaleString('id-ID',{{minimumFractionDigits:dec,maximumFractionDigits:dec}});}}
function render(t){{
  for(let i=0;i<4;i++){{const c=$('co'+i); c.style.transform=`translateY(${{Math.sin(t*1.5+i*2)*30}}px) rotateY(${{Math.sin(t*2+i)*55}}deg)`;}}
  sh('logo',t,0.1,T0,'flipY',{{ry:Math.sin(t*2)*20}}); sh('mc',t,0.4,T0,'up');
  sh('h1',t,0.6,T0,'zoom',{{ry:Math.sin(t*1.8)*14, rx:6}}); sh('h2',t,1.0,T0,'flipX',{{ry:Math.sin(t*1.8+1)*14}}); sh('dt',t,1.5,T0,'pop'); sh('ib',t,1.8,T0,'flipX');
  for(let i=0;i<N;i++){{
    const a=T0+i*D; sh('k'+i,t,a,a+D+0.1,i%2?'flipYr':'flipY',{{ry:Math.sin(t*1.7)*8, rx:Math.cos(t*1.3)*5}},0.6);
    const f=$('f'+i); f.style.transform=`perspective(800px) rotateY(${{Math.sin(t*3)*18}}deg) rotateX(${{Math.cos(t*2.4)*8}}deg)`;
    const v=$('v'+i); v.textContent=fmt(v.dataset.v, eo(P(t,a+0.3,0.9)));
  }}
  sh('st',t,SUM,99,'flipX'); sh('bd',t,SUM+0.2,99,'pop'); sh('sky',t,SUM+0.3,99,'up');
  for(let i=0;i<N;i++) sh('r'+i,t,SUM+0.25+i*0.15,99,i%2?'right':'left',{{ry:Math.sin(t*1.5+i)*4}});
  const e=SUM+0.4+N*0.15; sh('note',t,e,99,'up'); sh('w1',t,e+0.15,99,'flipX'); sh('w2',t,e+0.3,99,'flipX'); sh('ig',t,e+0.5,99,'up');
  wipe(t,[T0,SUM]);
}}"""
    return page(css, body, js, YEL, "#fff"), DUR


if __name__ == "__main__":
    out = sys.argv[1]; args = [a for a in sys.argv[2:] if not a.startswith("--")]
    date, items = parse(open(args[0]).read() if args else fetch())
    html, dur = build(date, items)
    if "--stills" in sys.argv:
        stills(html, out.rsplit(".", 1)[0], [1.9, 3.3, 3.8 + 1.9, 2.6 + 5 * 1.9 + 3])
    else:
        wav = out + ".wav"
        subprocess.run([sys.executable, os.path.join(HERE, "..", "reels", "music.py"), wav, str(dur + 1), "118", "3"], check=True)
        render(html, dur, out, wav); os.unlink(wav)
    print(date, items, round(dur, 1))
