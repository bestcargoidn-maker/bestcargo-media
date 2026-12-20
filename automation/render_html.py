"""Render Best Cargo feed images (1080x1350) with HTML/CSS + headless Chrome.

Usage: python3 render_html.py <style: bold|clean|ticket> spec.json out.png
spec: {"tag","title","highlight","points":[...],"cta","from":"KOREA","to":"JAKARTA","icon":"plane|ship"}
"""
import base64, html, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "assets/fonts/Montserrat.ttf")
LOGO = base64.b64encode(open(os.path.join(HERE, "assets/logo.png"), "rb").read()).decode()
WA = "0851-8818-8122"
PLANE = "M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z"
SHIP = ("M20 21c-1.39 0-2.78-.47-4-1.32-2.44 1.71-5.56 1.71-8 0C6.78 20.53 5.39 21 4 21H2v2h2c1.38 0 2.74-.35 4-.99 "
        "2.52 1.29 5.48 1.29 8 0 1.26.65 2.62.99 4 .99h2v-2h-2zM3.95 19H4c1.6 0 3.02-.88 4-2 .98 1.12 2.4 2 4 2s3.02-.88 "
        "4-2c.98 1.12 2.4 2 4 2h.05l1.89-6.68c.08-.26.06-.54-.06-.78s-.34-.42-.6-.5L20 10.62V6c0-1.1-.9-2-2-2h-3V1H9v3H6c-1.1 "
        "0-2 .9-2 2v4.62l-1.29.42c-.26.08-.48.26-.6.5s-.15.52-.06.78L3.95 19zM6 6h12v3.97L12 8 6 9.97V6z")
CHAT = "M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z"

BASE_CSS = """
@font-face{font-family:M;src:url('file://%s');font-weight:100 900}
@font-face{font-family:Script;src:url('file://%s/assets/fonts/Pacifico.ttf')}
@font-face{font-family:Brush;src:url('file://%s/assets/fonts/CaveatBrush.ttf')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:M,sans-serif}
.c{position:relative;width:1080px;height:1350px;overflow:hidden}
svg{display:block}
""" % (FONT, HERE, HERE)


import importlib.util as _u
_spec = _u.spec_from_file_location("render_page", os.path.join(HERE, "render_page.py"))
_rp = _u.module_from_spec(_spec); _spec.loader.exec_module(_rp)
FOOT_CSS = _rp.BASE.split("</style>")[0].split(".f2{")[1]
FOOT_CSS = ".f2{" + FOOT_CSS.replace("{{", "{").replace("}}", "}")


def cloud(x, y, w, color="#fff", op=.9):
    h = w * .45
    return (f'<g opacity="{op}" fill="{color}"><ellipse cx="{x+w*.5}" cy="{y+h*.65}" rx="{w*.5}" ry="{h*.35}"/>'
            f'<circle cx="{x+w*.35}" cy="{y+h*.45}" r="{h*.38}"/><circle cx="{x+w*.62}" cy="{y+h*.35}" r="{h*.48}"/></g>')


def box(x, y, w, rot=0, body="#E9B35F", tape="#003479"):
    h = w * .8
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.08}" fill="{body}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h*.18}" rx="{w*.06}" fill="#000" opacity=".12"/>'
            f'<rect x="{x+w*.42}" y="{y}" width="{w*.16}" height="{h}" fill="{tape}" opacity=".85"/>'
            f'<rect x="{x+w*.12}" y="{y+h*.6}" width="{w*.22}" height="{h*.22}" rx="3" fill="#fff" opacity=".9"/></g>')


def pin(x, y, s=1, color="#FFDE59"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0c-18 0-30 13-30 29 0 22 30 51 30 51s30-29 30-51C30 13 18 0 0 0z" fill="{color}"/>'
            f'<circle cx="0" cy="29" r="11" fill="#fff"/></g>')


def deco(items):
    return '<svg style="position:absolute;left:0;top:0;pointer-events:none" width="1080" height="1350">' + "".join(items) + "</svg>"


def icon(path, size, color):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="{color}" d="{path}"/></svg>'


def esc(s):
    return html.escape(s or "")


def bold(s):
    ic = ICONS.get(s.get("icon"), PLANE)
    pts = "".join(f'<li><span class="ck">✓</span>{esc(p)}</li>' for p in s.get("points", []))
    return """<style>
.c{background:radial-gradient(circle at 85%% 10%%,#1f5fd1 0,#0a2f75 38%%,#04183f 100%%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.10) 2px,transparent 2px);background-size:34px 34px;
 mask-image:linear-gradient(160deg,#000 0,transparent 70%%)}
.stripe{position:absolute;right:-220px;top:170px;width:900px;height:120px;background:#FFDE59;transform:rotate(-28deg);opacity:.95}
.stripe2{position:absolute;right:-240px;top:320px;width:900px;height:26px;background:#FFDE59;transform:rotate(-28deg);opacity:.5}
.big{position:absolute;right:30px;top:60px;transform:rotate(-20deg);opacity:.95;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))}
.top{position:absolute;left:70px;top:70px;display:flex;align-items:center;gap:18px}
.logo{width:120px;height:120px;border-radius:30px;background:#fff url(data:image/png;base64,%s) center/88%% no-repeat;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.brand{color:#fff;font-weight:800;font-size:34px;letter-spacing:4px}.brand small{display:block;font-size:20px;letter-spacing:3px;color:#FFDE59;font-weight:600}
.flow{position:absolute;left:70px;right:70px;bottom:185px;display:flex;flex-direction:column;align-items:flex-start;gap:22px}
.tag{background:#FFDE59;color:#04183f;font-weight:800;font-size:28px;letter-spacing:3px;padding:12px 26px;border-radius:40px;text-transform:uppercase}
h1{color:#fff;font-weight:900;font-size:72px;line-height:1.05;text-shadow:0 6px 30px rgba(0,0,0,.4)}
h1 em{font-style:normal;color:#FFDE59;display:block;margin-top:10px}
.card{align-self:stretch;background:rgba(255,255,255,.10);border:1.5px solid rgba(255,255,255,.25);
 backdrop-filter:blur(10px);border-radius:32px;padding:22px 34px}
ul{list-style:none}li{color:#fff;font-size:34px;font-weight:600;margin:10px 0;display:flex;gap:18px;align-items:center}
.ck{flex:none;width:44px;height:44px;border-radius:50%%;background:#FFDE59;color:#04183f;font-weight:900;display:grid;place-items:center;font-size:26px}
.cta{display:inline-flex;align-items:center;gap:14px;background:#25D366;color:#fff;font-weight:800;font-size:32px;padding:14px 30px;border-radius:50px;box-shadow:0 10px 30px rgba(37,211,102,.4)}
%s
</style><div class="c"><div class="dots"></div><div class="stripe"></div><div class="stripe2"></div>
%s<div class="big">%s</div>
<div class="top"><div class="logo"></div><div class="brand">BEST CARGO<small>ONE CARGO FOR ALL COUNTRIES</small></div></div>
<div class="flow"><div class="tag">%s</div><h1>%s<em>%s</em></h1>
<div class="card"><ul>%s</ul></div><div class="cta">%s %s</div></div>
%s</div>""" % (
        LOGO, FOOT_CSS, deco([cloud(560, 470, 200, op=.18), cloud(820, 560, 150, op=.12), cloud(640, 120, 130, op=.15),
                    '<path d="M90 300 C 250 260, 330 380, 560 300" stroke="#FFDE59" stroke-width="5" stroke-dasharray="4 16" stroke-linecap="round" fill="none" opacity=".8"/>',
                    pin(80, 230, .8), box(860, 600, 130, -10, "#E9B35F"), box(940, 520, 80, 12, "#FFDE59")]),
        icon(ic, 420, "#ffffff"), esc(s.get("tag")), esc(s["title"]), esc(s.get("highlight")), pts,
        icon(CHAT, 34, "#fff"), esc(s.get("cta", "Chat WA")), _rp.footer("yellow"))


def clean(s):
    ic = ICONS.get(s.get("icon"), PLANE)
    pts = "".join(f'<div class="pt"><b>{i+1:02d}</b><span>{esc(p)}</span></div>' for i, p in enumerate(s.get("points", [])))
    return """<style>
.c{background:#F6F3EA}
.blob{position:absolute;right:-160px;top:-160px;width:720px;height:720px;border-radius:50%%;background:#FFDE59}
.blob2{position:absolute;right:120px;top:300px;width:200px;height:200px;border-radius:50%%;border:22px solid #003479}
.bigic{position:absolute;right:120px;top:90px;width:360px;height:360px;border-radius:50%%;background:#003479;display:grid;place-items:center;box-shadow:0 30px 60px rgba(0,52,121,.35)}

.logo{position:absolute;left:70px;top:60px;width:170px;height:170px;border-radius:24px;background:#fff url(data:image/png;base64,%s) center/contain no-repeat}
.flow{position:absolute;left:70px;right:70px;bottom:190px;display:flex;flex-direction:column;align-items:flex-start;gap:24px}
.tag{color:#003479;font-weight:800;font-size:28px;letter-spacing:4px;text-transform:uppercase;border-bottom:6px solid #FFDE59;padding-bottom:6px}
h1{color:#0b1b3a;font-weight:900;font-size:78px;line-height:1.04}
h1 em{white-space:nowrap;font-style:normal;background:linear-gradient(transparent 55%%,#FFDE59 55%%);padding:0 8px;color:#003479}
.pts{align-self:stretch;display:flex;gap:18px;margin-top:20px}
.pt{flex:1;background:#fff;border-radius:28px;padding:24px;box-shadow:0 10px 30px rgba(0,0,0,.08)}
.pt b{display:block;color:#FFB800;font-size:40px;font-weight:900;margin-bottom:8px}.pt span{color:#0b1b3a;font-size:27px;font-weight:600;line-height:1.25}
.ctab{display:inline-block;background:#003479;color:#FFDE59;font-weight:800;font-size:30px;padding:12px 28px;border-radius:40px}
%s
</style><div class="c"><div class="blob"></div><div class="blob2"></div>%s<div class="bigic">%s</div><div class="logo"></div>
<div class="flow"><div class="tag">%s</div><h1>%s <em>%s</em></h1><div class="pts">%s</div><div class="ctab">%s →</div></div>
%s</div>""" % (
        LOGO, FOOT_CSS, deco([cloud(300, 120, 180, "#003479", .08), cloud(80, 330, 150, "#003479", .07),
                    '<path d="M260 160 C 420 60, 560 260, 700 200" stroke="#003479" stroke-width="5" stroke-dasharray="4 16" stroke-linecap="round" fill="none" opacity=".5"/>',
                    pin(300, 250, .7, "#003479"), box(560, 330, 110, -8), box(500, 380, 70, 10, "#FFDE59")]),
        icon(ic, 220, "#FFDE59"), esc(s.get("tag")), esc(s["title"]), esc(s.get("highlight")), pts,
        esc(s.get("cta", "Chat WA")), _rp.footer("navy"))


def ticket(s):
    ic = ICONS.get(s.get("icon"), PLANE)
    pts = "".join(f"<li>{esc(p)}</li>" for p in s.get("points", []))
    return """<style>
.c{background:#FFDE59}
.lines{position:absolute;inset:0;background:repeating-linear-gradient(-45deg,rgba(0,52,121,.06) 0 18px,transparent 18px 36px)}
.head{position:absolute;left:70px;right:70px;top:70px;display:flex;justify-content:space-between;align-items:center}
.logo{width:150px;height:150px;border-radius:50%%;background:#fff url(data:image/png;base64,%s) center/80%% no-repeat;border:6px solid #003479}
.tag{background:#003479;color:#FFDE59;font-weight:800;font-size:28px;letter-spacing:3px;padding:14px 28px;border-radius:12px;text-transform:uppercase}
h1{position:absolute;left:70px;right:300px;top:250px;color:#003479;font-weight:900;font-size:70px;line-height:1.04}
.tk{position:absolute;left:60px;right:60px;bottom:250px;height:470px;background:#003479;border-radius:40px;color:#fff;box-shadow:0 30px 60px rgba(0,30,80,.35)}
.tk:before,.tk:after{content:'';position:absolute;top:165px;width:70px;height:70px;border-radius:50%%;background:#FFDE59}
.tk:before{left:-35px}.tk:after{right:-35px}
.route{display:flex;align-items:center;justify-content:space-between;padding:50px 70px 0}
.route .k{font-size:22px;letter-spacing:4px;color:#9fb6e0;font-weight:700}.route .v{font-size:62px;font-weight:900;letter-spacing:2px}
.mid{flex:1;display:flex;align-items:center;gap:10px;margin:0 30px}.mid i{flex:1;border-top:4px dashed #FFDE59}
.cut{position:absolute;left:60px;right:60px;top:200px;border-top:4px dashed rgba(255,255,255,.35)}
.hl{position:absolute;left:70px;top:235px;font-size:56px;font-weight:900;color:#FFDE59}
ul{position:absolute;left:70px;right:70px;top:325px;list-style:none}li{font-size:32px;font-weight:600;margin:8px 0}li:before{content:'▸ ';color:#FFDE59}
.ctat{position:absolute;left:70px;bottom:175px;color:#003479;font-weight:900;font-size:36px}
%s
</style><div class="c"><div class="lines"></div>%s
<div class="head"><div class="logo"></div><div class="tag">%s</div></div>
<h1>%s</h1>
<div class="tk"><div class="route"><div><div class="k">DARI</div><div class="v">%s</div></div>
<div class="mid"><i></i>%s<i></i></div><div style="text-align:right"><div class="k">KE</div><div class="v">%s</div></div></div>
<div class="cut"></div><div class="hl">%s</div><ul>%s</ul></div>
<div class="ctat">%s 👇</div>
%s</div>""" % (
        LOGO, FOOT_CSS, deco([cloud(760, 230, 200, "#fff", .7), cloud(880, 330, 140, "#fff", .55),
                    box(860, 470, 140, 8), box(960, 420, 80, -12, "#003479", "#FFDE59")]),
        esc(s.get("tag")), esc(s["title"]), esc(s.get("from", "LUAR NEGERI")), icon(ic, 90, "#FFDE59"),
        esc(s.get("to", "INDONESIA")), esc(s.get("highlight")), pts, esc(s.get("cta", "Chat WA")), _rp.footer("navy"))


def greeting(s):
    """Holiday greeting: no selling, only logo + WA. spec: {"title":"Selamat Hari Ibu","sub":"...","emoji":"💐","bg1":"#003479","bg2":"#0a4fb8","accent":"#FFDE59"}"""
    bg1, bg2, ac = s.get("bg1", "#003479"), s.get("bg2", "#1557c9"), s.get("accent", "#FFDE59")
    return """<style>
.c{background:radial-gradient(circle at 50%% 38%%,%s 0,%s 75%%)}
.ring{position:absolute;left:50%%;top:430px;width:900px;height:900px;margin-left:-450px;margin-top:-450px;border-radius:50%%;border:3px solid rgba(255,255,255,.15)}
.ring2{position:absolute;left:50%%;top:430px;width:640px;height:640px;margin-left:-320px;margin-top:-320px;border-radius:50%%;border:2px dashed rgba(255,255,255,.25)}
.sp{position:absolute;color:%s;opacity:.85;font-size:44px}
.emo{position:absolute;left:0;right:0;top:250px;text-align:center;font-size:240px;line-height:1}
.ttl{position:absolute;left:70px;right:70px;top:560px;text-align:center;color:#fff;font-weight:900;font-size:92px;line-height:1.05;text-shadow:0 8px 30px rgba(0,0,0,.35)}
.ttl em{font-style:normal;color:%s;display:block;font-size:72px;letter-spacing:3px;margin-bottom:14px}
.sub{position:absolute;left:110px;right:110px;top:900px;text-align:center;color:rgba(255,255,255,.92);font-size:36px;font-weight:500;line-height:1.35}
.foot{position:absolute;left:50%%;bottom:70px;transform:translateX(-50%%);display:flex;align-items:center;gap:22px;background:#fff;border-radius:80px;padding:14px 40px 14px 14px;box-shadow:0 14px 40px rgba(0,0,0,.3)}
.logo{width:120px;height:120px;border-radius:50%%;background:#fff url(data:image/png;base64,%s) center/92%% no-repeat}
.wa{color:#003479;font-weight:800;font-size:34px;white-space:nowrap}.wa small{display:block;font-size:24px;font-weight:700;color:#5b6b85}
</style><div class="c"><div class="ring"></div><div class="ring2"></div>
<div class="sp" style="left:120px;top:160px">✦</div><div class="sp" style="right:150px;top:230px">✦</div>
<div class="sp" style="left:180px;top:820px;font-size:30px">✦</div><div class="sp" style="right:120px;top:760px;font-size:56px">✦</div>
<div class="emo">%s</div><div class="ttl"><em>%s</em>%s</div><div class="sub">%s</div>
<div class="foot"><div class="logo"></div><div class="wa">BEST CARGO<small>WA %s · @bestcargo.id</small></div></div></div>""" % (
        bg2, bg1, ac, ac, LOGO, s.get("emoji", "✨"), esc(s.get("pre", "SELAMAT")), esc(s["title"]), esc(s.get("sub", "")), WA)


# ---------------------------------------------------------------------------
# Layout tambahan (Des 2026): 9 layout berputar, warna tetap per slot grid
#   slot navy : bold, split, poster
#   slot krem : clean, magazine, steps
#   slot kuning: ticket, chat, stamp
# Elemen bisa diganti per hari lewat spec "icon": plane|ship|box|globe|truck|money
BOX_IC = "M21 7.5 12 3 3 7.5v9L12 21l9-4.5v-9zM12 5.2l6.3 3.1L12 11.4 5.7 8.3 12 5.2zM5 10l6 3v5.7l-6-3V10zm8 8.7V13l6-3v5.7l-6 3z"
GLOBE = ("M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-2.9a15.7 15.7 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8zM12 4c.8 1.2 1.5 2.5 1.9 4h-3.8"
         "c.4-1.5 1.1-2.8 1.9-4zM4.3 14a8.2 8.2 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4H4.3zm.8 2h2.9c.3 1.3.8 2.5 1.4 3.6A8 8 0 0 1 5.1 16zM8 8H5.1"
         "a8 8 0 0 1 4.3-3.6C8.8 5.5 8.3 6.7 8 8zm4 12c-.8-1.2-1.5-2.5-1.9-4h3.8c-.4 1.5-1.1 2.8-1.9 4zm2.3-6H9.7a14.7 14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 4z"
         "m.3 5.6c.6-1.1 1.1-2.3 1.4-3.6h2.9a8 8 0 0 1-4.3 3.6zm1.8-5.6a16.5 16.5 0 0 0 0-4h3.4a8.2 8.2 0 0 1 0 4h-3.4z")
TRUCK = ("M20 8h-3V4H3c-1.1 0-2 .9-2 2v11h2a3 3 0 0 0 6 0h6a3 3 0 0 0 6 0h2v-5l-3-4zM6 18.5a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3z"
         "m13.5-9 2 2.5H17V9.5h2.5zM18 18.5a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3z")
MONEY = ("M11.8 10.9c-2.3-.6-3-1.2-3-2.1 0-1.1 1-1.9 2.7-1.9 1.8 0 2.4.8 2.5 2.1h2.2c-.1-1.7-1.1-3.3-3.2-3.8V3h-3v2.2C8.1 5.6 6.5 6.8 6.5 8.8"
         "c0 2.4 2 3.6 4.9 4.3 2.6.6 3.1 1.5 3.1 2.5 0 .7-.5 1.9-2.7 1.9-2.1 0-2.9-.9-3-2.1H6.6c.1 2.2 1.8 3.5 3.7 3.9V21h3v-2.2"
         "c1.9-.4 3.5-1.5 3.5-3.6 0-2.9-2.5-3.9-4.9-4.4z")
ICONS = {"plane": PLANE, "ship": SHIP, "box": BOX_IC, "globe": GLOBE, "truck": TRUCK, "money": MONEY}


def _ic(s, default="plane"):
    return ICONS.get(s.get("icon", default), PLANE)


def _fill(tpl, **kw):
    for k, v in kw.items():
        tpl = tpl.replace("@@" + k + "@@", v)
    return tpl


def split(s):
    """Navy: nama negara raksasa outline + panel kuning miring + 3 kartu poin."""
    pts = "".join(f'<div class="xp"><i>{i+1}</i><span>{esc(p)}</span></div>' for i, p in enumerate(s.get("points", [])))
    big = esc(s.get("from") or s.get("tag") or "BEST CARGO")
    return _fill("""<style>
.c{background:#003479}
.ghost{position:absolute;left:-20px;top:270px;font-weight:900;font-size:170px;letter-spacing:-4px;color:transparent;-webkit-text-stroke:3px rgba(255,222,89,.35);white-space:nowrap;line-height:1}
.panel{position:absolute;right:-140px;top:-160px;width:600px;height:680px;background:#FFDE59;transform:rotate(12deg);border-radius:60px}
.xic{position:absolute;right:80px;top:90px;width:300px;height:300px;border-radius:50%;background:#003479;display:grid;place-items:center;border:14px solid #fff;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.xlogo{position:absolute;left:70px;top:60px;width:110px;height:110px;border-radius:24px;background:#fff url(data:image/png;base64,@@LOGO@@) center/86% no-repeat}
.xtag{position:absolute;left:70px;top:190px;color:#FFDE59;font-weight:800;font-size:26px;letter-spacing:4px;text-transform:uppercase;border:3px solid #FFDE59;border-radius:12px;padding:8px 18px}
.flow{position:absolute;left:70px;right:70px;bottom:190px;display:flex;flex-direction:column;gap:26px}
h1{color:#fff;font-weight:900;font-size:76px;line-height:1.03;max-width:900px}
h1 em{font-style:normal;color:#003479;background:#FFDE59;padding:2px 18px;border-radius:14px;display:inline-block;margin-top:14px;transform:rotate(-2deg)}
.ps{display:flex;gap:16px}
.xp{flex:1;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.22);border-radius:26px;padding:22px 20px}
.xp i{display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:#FFDE59;color:#003479;font-style:normal;font-weight:900;font-size:28px;margin-bottom:12px}
.xp span{color:#fff;font-size:27px;font-weight:600;line-height:1.25}
.cta{align-self:flex-start;background:#25D366;color:#fff;font-weight:800;font-size:30px;padding:14px 30px;border-radius:50px;display:flex;gap:12px;align-items:center}
@@FOOTCSS@@
</style><div class="c"><div class="ghost">@@BIG@@</div><div class="panel"></div>
@@DECO@@<div class="xic">@@ICON@@</div><div class="xlogo"></div><div class="xtag">@@TAG@@</div>
<div class="flow"><h1>@@TITLE@@<br><em>@@HL@@</em></h1><div class="ps">@@PTS@@</div><div class="cta">@@CHAT@@ @@CTA@@</div></div>
@@FOOT@@</div>""", LOGO=LOGO, FOOTCSS=FOOT_CSS, BIG=big, ICON=icon(_ic(s), 190, "#FFDE59"),
        DECO=deco([cloud(60, 450, 170, op=.10), box(880, 470, 110, 10)]),
        TAG=esc(s.get("tag")), TITLE=esc(s["title"]), HL=esc(s.get("highlight")), PTS=pts,
        CHAT=icon(CHAT, 32, "#fff"), CTA=esc(s.get("cta", "Chat WA")), FOOT=_rp.footer("yellow"))


def poster(s):
    """Navy: poster tipografi simetris, lingkaran konsentris, highlight raksasa di tengah."""
    pts = '<b>•</b>'.join(f"<span>{esc(p)}</span>" for p in s.get("points", []))
    return _fill("""<style>
.c{background:radial-gradient(circle at 50% 42%,#0b4fb3 0,#003479 45%,#021d4a 100%)}
.r{position:absolute;left:50%;top:560px;border-radius:50%;transform:translate(-50%,-50%);border:2px solid rgba(255,222,89,.25)}
.xlogo{position:absolute;left:50%;top:60px;transform:translateX(-50%);width:130px;height:130px;border-radius:50%;background:#fff url(data:image/png;base64,@@LOGO@@) center/86% no-repeat;border:5px solid #FFDE59}
.xtag{position:absolute;left:0;right:0;top:225px;text-align:center;color:#FFDE59;font-weight:800;font-size:28px;letter-spacing:8px;text-transform:uppercase}
.xic{position:absolute;left:50%;top:300px;transform:translateX(-50%) rotate(-12deg);opacity:.95}
h1{position:absolute;left:80px;right:80px;top:470px;text-align:center;color:#fff;font-weight:800;font-size:58px;line-height:1.12}
.hl{position:absolute;left:30px;right:30px;top:640px;text-align:center;white-space:nowrap;color:#FFDE59;font-weight:900;font-size:86px;line-height:1;letter-spacing:-2px;text-shadow:0 10px 30px rgba(0,0,0,.35)}
.pts{position:absolute;left:60px;right:60px;top:820px;display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:12px 18px;color:#fff;font-size:30px;font-weight:600}
.pts b{color:#FFDE59}
.cta{position:absolute;left:50%;top:1035px;transform:translateX(-50%);white-space:nowrap;background:#FFDE59;color:#003479;font-weight:900;font-size:34px;padding:18px 44px;border-radius:60px;box-shadow:0 12px 30px rgba(0,0,0,.35)}
@@FOOTCSS@@
</style><div class="c"><div class="r" style="width:1000px;height:1000px"></div><div class="r" style="width:760px;height:760px;border-style:dashed"></div>
<div class="r" style="width:520px;height:520px;border-color:rgba(255,255,255,.12)"></div>@@DECO@@
<div class="xlogo"></div><div class="xtag">@@TAG@@</div><div class="xic">@@ICON@@</div>
<h1>@@TITLE@@</h1><div class="hl">@@HL@@</div><div class="pts">@@PTS@@</div><div class="cta">@@CTA@@ 💬</div>
@@FOOT@@</div>""", LOGO=LOGO, FOOTCSS=FOOT_CSS, ICON=icon(_ic(s), 150, "#ffffff"),
        DECO=deco([cloud(60, 380, 200, op=.12), cloud(820, 300, 190, op=.12), box(90, 860, 90, -12, "#FFDE59"), box(920, 880, 90, 10)]),
        TAG=esc(s.get("tag")), TITLE=esc(s["title"]), HL=esc(s.get("highlight")), PTS=pts,
        CTA=esc(s.get("cta", "Chat WA")), FOOT=_rp.footer("yellow"))


def magazine(s):
    """Krem: gaya sampul majalah, blok navy vertikal, highlight tulisan tangan."""
    pts = "".join(f'<li><b>{i+1:02d}</b>{esc(p)}</li>' for i, p in enumerate(s.get("points", [])))
    return _fill("""<style>
.c{background:#F6F3EA}
.bar{position:absolute;left:0;top:0;bottom:150px;width:120px;background:#003479}
.vt{position:absolute;left:60px;top:640px;transform:translate(-50%,-50%) rotate(-90deg);white-space:nowrap;color:#FFDE59;font-weight:800;font-size:30px;letter-spacing:10px;text-transform:uppercase}
.xlogo{position:absolute;right:70px;top:60px;width:150px;height:150px;border-radius:50%;background:#fff url(data:image/png;base64,@@LOGO@@) center/86% no-repeat;box-shadow:0 8px 24px rgba(0,0,0,.08)}
.issue{position:absolute;left:180px;top:80px;color:#003479;font-weight:800;font-size:24px;letter-spacing:5px}
.issue span{display:block;width:120px;height:8px;background:#FFDE59;margin-top:12px}
.circ{position:absolute;right:-130px;top:260px;width:560px;height:560px;border-radius:50%;background:#FFDE59}
.xic{position:absolute;right:60px;top:380px;transform:rotate(8deg)}
h1{position:absolute;left:180px;right:400px;top:200px;color:#0b1b3a;font-weight:900;font-size:80px;line-height:1.02}
.hl{position:absolute;left:180px;top:660px;font-family:Brush;color:#003479;font-size:110px;line-height:1;transform:rotate(-4deg);transform-origin:left}
.hl:after{content:'';display:block;height:14px;width:100%;background:#FFDE59;margin-top:-8px;border-radius:8px;opacity:.9}
ul{position:absolute;left:180px;right:70px;top:820px;list-style:none}
li{display:flex;align-items:center;gap:22px;color:#0b1b3a;font-size:31px;font-weight:600;padding:12px 0;border-bottom:2px solid rgba(0,52,121,.15)}
li b{color:#003479;font-weight:900;font-size:34px;min-width:56px}
.cta{position:absolute;left:180px;bottom:180px;color:#003479;font-weight:900;font-size:32px}
@@FOOTCSS@@
</style><div class="c"><div class="circ"></div><div class="bar"></div><div class="vt">@@TAG@@</div>
@@DECO@@<div class="xic">@@ICON@@</div><div class="xlogo"></div><div class="issue">BEST CARGO · INFO<span></span></div>
<h1>@@TITLE@@</h1><div class="hl">@@HL@@</div><ul>@@PTS@@</ul><div class="cta">→ @@CTA@@</div>
@@FOOT@@</div>""", LOGO=LOGO, FOOTCSS=FOOT_CSS, ICON=icon(_ic(s), 300, "#003479"),
        DECO=deco([cloud(700, 250, 150, "#003479", .08), box(900, 1020, 100, -10)]),
        TAG=esc(s.get("tag")), TITLE=esc(s["title"]), HL=esc(s.get("highlight")), PTS=pts,
        CTA=esc(s.get("cta", "Chat WA")), FOOT=_rp.footer("navy")).replace("font-family:Brush",
        "font-family:Brush").replace("@font-face", "@font-face")


def steps(s):
    """Krem: alur langkah vertikal bernomor + kartu judul navy."""
    pts = "".join(f'<div class="xst"><div class="xn">{i+1}</div><div class="xt">{esc(p)}</div></div>' for i, p in enumerate(s.get("points", [])))
    return _fill("""<style>
.c{background:#F6F3EA;background-image:radial-gradient(rgba(0,52,121,.08) 2px,transparent 2px);background-size:30px 30px}
.head{position:absolute;left:60px;right:60px;top:60px;height:470px;background:#003479;border-radius:44px;overflow:hidden}
.head:after{content:'';position:absolute;right:-90px;bottom:-90px;width:330px;height:330px;border-radius:50%;background:#FFDE59}
.xlogo{position:absolute;left:50px;top:44px;width:110px;height:110px;border-radius:50%;background:#fff url(data:image/png;base64,@@LOGO@@) center/86% no-repeat}
.xtag{position:absolute;left:180px;top:76px;color:#FFDE59;font-weight:800;font-size:26px;letter-spacing:4px;text-transform:uppercase}
h1{position:absolute;left:50px;right:280px;top:190px;color:#fff;font-weight:900;font-size:66px;line-height:1.05}
h1 em{font-style:normal;color:#FFDE59}
.xic{position:absolute;right:30px;bottom:30px;z-index:2;transform:rotate(-15deg)}
.line{position:absolute;left:130px;top:600px;height:420px;border-left:6px dashed #003479;opacity:.35}
.sts{position:absolute;left:70px;right:70px;top:580px;display:flex;flex-direction:column;gap:34px}
.xst{display:flex;align-items:center;gap:30px}
.xn{flex:none;width:120px;height:120px;border-radius:50%;background:#FFDE59;border:8px solid #003479;display:grid;place-items:center;color:#003479;font-weight:900;font-size:54px}
.xt{flex:1;background:#fff;border-radius:26px;padding:26px 30px;color:#0b1b3a;font-size:32px;font-weight:700;box-shadow:0 10px 30px rgba(0,0,0,.07)}
.cta{position:absolute;right:70px;bottom:180px;background:#003479;color:#FFDE59;font-weight:800;font-size:30px;padding:14px 30px;border-radius:40px}
@@FOOTCSS@@
</style><div class="c"><div class="head"><div class="xlogo"></div><div class="xtag">@@TAG@@</div>
<h1>@@TITLE@@ <em>@@HL@@</em></h1><div class="xic">@@ICON@@</div></div>
<div class="line"></div><div class="sts">@@PTS@@</div><div class="cta">@@CTA@@ →</div>
@@FOOT@@</div>""", LOGO=LOGO, FOOTCSS=FOOT_CSS, ICON=icon(_ic(s), 200, "#003479"),
        TAG=esc(s.get("tag")), TITLE=esc(s["title"]), HL=esc(s.get("highlight")), PTS=pts,
        CTA=esc(s.get("cta", "Chat WA")), FOOT=_rp.footer("navy"))


def chat(s):
    """Kuning: percakapan chat (pelanggan bertanya, Best Cargo menjawab)."""
    pts = "".join(f"<li>{esc(p)}</li>" for p in s.get("points", []))
    q = esc(s.get("question") or s["title"])
    return _fill("""<style>
.c{background:#FFDE59}
.wave{position:absolute;inset:0;background:repeating-radial-gradient(circle at 0 0,transparent 0 60px,rgba(0,52,121,.05) 60px 64px)}
.top{position:absolute;left:0;right:0;top:0;height:170px;background:#003479;display:flex;align-items:center;gap:22px;padding:0 60px}
.xlogo{width:110px;height:110px;border-radius:50%;background:#fff url(data:image/png;base64,@@LOGO@@) center/86% no-repeat}
.nm{color:#fff;font-weight:800;font-size:36px}.nm small{display:block;color:#7CF0A6;font-size:24px;font-weight:600}
.xtag{margin-left:auto;background:#FFDE59;color:#003479;font-weight:800;font-size:24px;letter-spacing:3px;padding:10px 20px;border-radius:12px;text-transform:uppercase}
.xb{position:absolute;border-radius:36px;padding:30px 36px;box-shadow:0 12px 30px rgba(0,30,80,.18)}
.q{left:60px;right:260px;top:230px;background:#fff;color:#0b1b3a;font-size:44px;font-weight:800;line-height:1.15;border-top-left-radius:6px}
.a{left:200px;right:60px;top:480px;background:#003479;color:#fff;border-top-right-radius:6px}
.a .hl{color:#FFDE59;font-weight:900;font-size:58px;line-height:1.05;margin-bottom:14px}
.a ul{list-style:none}.a li{font-size:31px;font-weight:600;margin:10px 0;display:flex;gap:14px}.a li:before{content:'✓';color:#7CF0A6;font-weight:900}
.tm{display:block;text-align:right;font-size:20px;opacity:.6;margin-top:10px;font-weight:600}
.cta{position:absolute;left:60px;right:60px;bottom:180px;height:96px;background:#fff;border-radius:50px;display:flex;align-items:center;padding:0 16px 0 36px;color:#7a869a;font-size:30px;font-weight:600}
.cta i{margin-left:auto;width:72px;height:72px;border-radius:50%;background:#25D366;display:grid;place-items:center}
.xic{position:absolute;left:60px;top:640px;transform:rotate(-10deg)}
@@FOOTCSS@@
</style><div class="c"><div class="wave"></div>@@DECO@@<div class="xic">@@ICON@@</div>
<div class="top"><div class="xlogo"></div><div class="nm">Best Cargo<small>● online, siap bantu</small></div><div class="xtag">@@TAG@@</div></div>
<div class="xb q">@@Q@@<span class="tm">10.00 ✓✓</span></div>
<div class="xb a"><div class="hl">@@HL@@</div><ul>@@PTS@@</ul><span class="tm">10.01 ✓✓</span></div>
<div class="cta">@@CTA@@<i>@@CHAT@@</i></div>
@@FOOT@@</div>""", LOGO=LOGO, FOOTCSS=FOOT_CSS, ICON=icon(_ic(s), 120, "#003479"),
        DECO=deco([cloud(820, 220, 170, "#fff", .6), box(880, 330, 110, 12, "#E9B35F")]),
        TAG=esc(s.get("tag")), Q=q, HL=esc(s.get("highlight")), PTS=pts, CHAT=icon(CHAT, 36, "#fff"),
        CTA=esc(s.get("cta", "Chat WA")), FOOT=_rp.footer("navy"))


def stamp(s):
    """Kuning: kartu pos miring dengan perangko dan cap pos."""
    pts = "".join(f"<li>{esc(p)}</li>" for p in s.get("points", []))
    return _fill("""<style>
.c{background:#FFDE59}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(0,52,121,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(0,52,121,.07) 2px,transparent 2px);background-size:60px 60px}
.xlogo{position:absolute;left:60px;top:55px;width:130px;height:130px;border-radius:50%;background:#fff url(data:image/png;base64,@@LOGO@@) center/86% no-repeat;border:5px solid #003479}
.xtag{position:absolute;left:215px;top:95px;color:#003479;font-weight:900;font-size:30px;letter-spacing:4px;text-transform:uppercase}
.card{position:absolute;left:60px;right:60px;top:230px;height:800px;background:#F6F3EA;border-radius:20px;transform:rotate(-2.5deg);box-shadow:0 30px 60px rgba(0,30,80,.25);
 border:14px solid #fff;outline:6px dashed rgba(0,52,121,.18);outline-offset:-30px}
.air{position:absolute;left:0;right:0;top:0;height:22px;background:repeating-linear-gradient(-45deg,#003479 0 26px,#F6F3EA 26px 40px,#e63946 40px 66px,#F6F3EA 66px 80px)}
.xst{position:absolute;right:40px;top:60px;width:200px;height:240px;background:#003479;display:grid;place-items:center;
 border:10px dotted #F6F3EA;outline:5px solid #003479;transform:rotate(4deg)}
.pm{position:absolute;right:150px;top:240px;width:220px;height:220px;border-radius:50%;border:5px solid rgba(0,52,121,.55);color:rgba(0,52,121,.6);
 display:grid;place-items:center;text-align:center;font-weight:900;font-size:24px;letter-spacing:3px;transform:rotate(-18deg)}
h1{position:absolute;left:50px;right:300px;top:80px;color:#003479;font-weight:900;font-size:70px;line-height:1.04}
.hl{position:absolute;left:50px;top:440px;font-family:Script;color:#003479;font-size:68px;line-height:1.2}
.hl:after{content:'';display:block;height:10px;background:#FFDE59;margin-top:-6px;border-radius:6px}
ul{position:absolute;left:50px;right:50px;top:570px;list-style:none}
li{font-size:31px;font-weight:600;color:#0b1b3a;padding:10px 0;border-bottom:2px dashed rgba(0,52,121,.25)}li:before{content:'✈ ';color:#003479}
.cta{position:absolute;left:60px;bottom:185px;color:#003479;font-weight:900;font-size:34px}
@@FOOTCSS@@
</style><div class="c"><div class="grid"></div><div class="xlogo"></div><div class="xtag">@@TAG@@</div>@@DECO@@
<div class="card"><div class="air"></div><div class="xst">@@ICON@@</div><div class="pm">BEST<br>CARGO<br>★ ID ★</div>
<h1>@@TITLE@@</h1><div class="hl">@@HL@@</div><ul>@@PTS@@</ul></div>
<div class="cta">@@CTA@@ 👇</div>
@@FOOT@@</div>""", LOGO=LOGO, FOOTCSS=FOOT_CSS, ICON=icon(_ic(s), 150, "#FFDE59"),
        DECO=deco([cloud(840, 80, 180, "#fff", .7), box(870, 1030, 120, 8)]),
        TAG=esc(s.get("tag")), TITLE=esc(s["title"]), HL=esc(s.get("highlight")), PTS=pts,
        CTA=esc(s.get("cta", "Chat WA")), FOOT=_rp.footer("navy"))


SLOT_COLOR = {"bold": "navy", "split": "navy", "poster": "navy", "clean": "krem", "magazine": "krem", "steps": "krem",
              "ticket": "kuning", "chat": "kuning", "stamp": "kuning"}


STYLES = {"bold": bold, "clean": clean, "ticket": ticket, "greeting": greeting,
          "split": split, "poster": poster, "magazine": magazine, "steps": steps, "chat": chat, "stamp": stamp}


def render(style, spec, out):
    doc = "<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (
        BASE_CSS, STYLES[style](spec))
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(doc)
    chrome = os.environ.get("CHROME", "google-chrome")
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--allow-file-access-from-files", "--force-device-scale-factor=1",
                    "--window-size=1080,1350", f"--screenshot={os.path.abspath(out)}", "file://" + f.name],
                   check=True, capture_output=True, timeout=90)
    os.unlink(f.name)


if __name__ == "__main__":
    render(sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3])
