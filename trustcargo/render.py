"""Render gambar feed Trust Cargo (1080x1350): 24 layout x 29 objek, warna navy | sky | blue.

Usage: python3 -I trustcargo/render.py <layout> spec.json out.png --warna <navy|sky|blue> [--uji]
  LAYOUT dan WARNA dari `python3 -I trustcargo/next_layout.py <slot>`. Render DITOLAK kalau layout/objek/warna melanggar
  aturan anti-dobel (lihat next_layout.py). --uji melewati pengecekan, hanya untuk contoh yang tidak diposting.
spec: {"tag","title","highlight","points":[3 poin],"cta",
       "obj": salah satu dari OBJEK= yang dicetak next_layout.py,
       "symbol": "¥|HK$|฿|₫|RM"             (untuk obj coin),
       "chat": ["pertanyaan","jawaban"]      (untuk layout phone / obj phone),
       "from": "CHINA", "to": "INDONESIA"   (untuk layout route)}
Layout lama (warna tetap): hero, card, steps, phone, split, route. Layout baru: layout_baru.py. Objek baru: objek.py.
"""
import base64, html, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import layout_baru, objek
BRAND = json.load(open(os.path.join(HERE, "brand.json")))
FONT = os.path.join(HERE, "assets/fonts/Montserrat.ttf")
b64 = lambda p: base64.b64encode(open(os.path.join(HERE, p), "rb").read()).decode()
LOGO, LOGO_W = b64("assets/logo-transparan.png"), b64("assets/logo-transparan-putih.png")
WA, IG = BRAND["whatsapp"]["nomor"], BRAND["ig"]
NAVY, DEEP, BLUE, CYAN, SKY, GOLD = "#0A1F5C", "#061440", "#0B5ED7", "#3FC1FF", "#EAF3FF", "#FFC845"
BG = {"hero": "navy", "card": "sky", "steps": "blue", "phone": "navy", "split": "sky", "route": "blue"}

PATHS = {
    "plane": "M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z",
    "ship": "M20 21c-1.39 0-2.78-.47-4-1.32-2.44 1.71-5.56 1.71-8 0C6.78 20.53 5.39 21 4 21H2v2h2c1.38 0 2.74-.35 4-.99 2.52 1.29 5.48 1.29 8 0 1.26.65 2.62.99 4 .99h2v-2h-2zM3.95 19H4c1.6 0 3.02-.88 4-2 .98 1.12 2.4 2 4 2s3.02-.88 4-2c.98 1.12 2.4 2 4 2h.05l1.89-6.68c.08-.26.06-.54-.06-.78s-.34-.42-.6-.5L20 10.62V6c0-1.1-.9-2-2-2h-3V1H9v3H6c-1.1 0-2 .9-2 2v4.62l-1.29.42c-.26.08-.48.26-.6.5s-.15.52-.06.78L3.95 19zM6 6h12v3.97L12 8 6 9.97V6z",
}
WA_ICON = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 '
           '14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8 0-1.4.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 '
           '.6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>')

BASE_CSS = f"""
@font-face{{font-family:M;src:url('file://{FONT}');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;font-family:M,sans-serif}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.c.navy{{background:radial-gradient(circle at 80% 15%,#1747b8 0,{NAVY} 45%,{DEEP} 100%)}}
.c.sky{{background:radial-gradient(circle at 80% 10%,#fff 0,{SKY} 45%,#cfe2ff 100%)}}
.c.blue{{background:radial-gradient(circle at 20% 10%,#2f86ff 0,{BLUE} 45%,#0838a0 100%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.06) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.06) 2px,transparent 2px);
 background-size:60px 60px;transform:perspective(900px) rotateX(58deg) translateY(330px) scale(2.2);transform-origin:50% 100%}}
.sky .grid{{background-image:linear-gradient(rgba(11,94,215,.08) 2px,transparent 2px),linear-gradient(90deg,rgba(11,94,215,.08) 2px,transparent 2px)}}
.a{{position:absolute}}
.p3{{perspective:1400px}}
svg{{display:block}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:150px;display:flex;align-items:center;padding:0 50px;gap:30px;z-index:30}}
.ft.w{{background:#fff;box-shadow:0 -10px 40px rgba(0,0,0,.25)}} .ft.n{{background:{NAVY}}}
.ft .flg{{width:300px;height:96px;background:url(data:image/png;base64,{LOGO}) left center/contain no-repeat}}
.ft.n .flg{{background-image:url(data:image/png;base64,{LOGO_W})}}
.ft .wa{{margin-left:auto;display:flex;align-items:center;gap:18px}}
.ft .wi{{width:72px;height:72px;border-radius:50%;background:linear-gradient(145deg,#4BE07F,#1FAE52);display:grid;place-items:center;box-shadow:0 6px 0 #168a40,0 12px 20px rgba(0,0,0,.25)}}
.ft .l{{font-size:22px;font-weight:700;color:#5b6b85}} .ft .nn{{font-size:42px;font-weight:900;color:{NAVY};white-space:nowrap}}
.ft.n .l{{color:#9fb6e0}} .ft.n .nn{{color:#fff}}
.tag{{display:inline-block;font-weight:800;font-size:27px;letter-spacing:4px;padding:14px 28px;border-radius:40px;text-transform:uppercase;
 background:linear-gradient(180deg,#6fd3ff,{CYAN});color:{DEEP};box-shadow:0 6px 0 #1f8fc7,0 14px 24px rgba(0,0,0,.25)}}
.btn{{white-space:nowrap;display:inline-flex;align-items:center;gap:18px;font-weight:800;font-size:31px;padding:12px 14px 12px 30px;border-radius:18px;color:#fff;
 border:3px solid {CYAN};background:rgba(63,193,255,.12);letter-spacing:.5px}}
.btn:after{{content:'➜';display:grid;place-items:center;width:52px;height:52px;border-radius:12px;background:{CYAN};color:{DEEP};font-size:28px;box-shadow:0 5px 0 #1f8fc7}}
.sky .btn{{color:{NAVY};border-color:{BLUE};background:rgba(11,94,215,.08)}} .sky .btn:after{{background:{BLUE};color:#fff;box-shadow:0 5px 0 {NAVY}}}
"""


def esc(s):
    return html.escape(s or "")


def x3(color, depth=12, shadow="rgba(0,0,0,.35)"):
    """text-shadow untuk teks timbul 3D."""
    return ",".join(f"0 {i}px 0 {color}" for i in range(1, depth + 1)) + f",0 {depth+8}px 26px {shadow}"


def footer(theme="w"):
    return (f'<div class="ft {theme}"><div class="flg"></div><div class="wa"><div class="wi">{WA_ICON.format(s=40)}</div>'
            f'<div><div class="l">Chat WhatsApp · {esc(IG)}</div><div class="nn">{esc(WA)}</div></div></div></div>')


def cuboid(x, y, w, h, d, rx=-18, ry=-32, c1="#D9A35B", c2="#B98140", c3="#EBC17F", tape=BLUE, label=""):
    """Kardus 3D (CSS preserve-3d)."""
    f = lambda tr, W, H, col, inner="": (f'<div style="position:absolute;left:{-W/2}px;top:{-H/2}px;width:{W}px;height:{H}px;background:{col};'
                                         f'transform:{tr};box-shadow:inset 0 0 0 3px rgba(0,0,0,.08)">{inner}</div>')
    tp = lambda W, H: f'<div style="position:absolute;left:{W/2-W*.09}px;top:0;width:{W*.18}px;height:100%;background:{tape};opacity:.9"></div>'
    lab = (f'<div style="position:absolute;left:{w*.08}px;bottom:{h*.1}px;width:{w*.34}px;height:{h*.3}px;background:#fff;border-radius:6px;'
           f'font:800 {max(12,int(w*.07))}px M;color:{NAVY};display:grid;place-items:center">{esc(label)}</div>') if label else ""
    return (f'<div class="a p3" style="left:{x}px;top:{y}px;width:0;height:0"><div style="transform-style:preserve-3d;transform:rotateX({rx}deg) rotateY({ry}deg)">'
            + f(f"translateZ({d/2}px)", w, h, c1, tp(w, h) + lab)
            + f(f"rotateY(90deg) translateZ({w/2}px)", d, h, c2)
            + f(f"rotateY(-90deg) translateZ({w/2}px)", d, h, c2)
            + f(f"rotateX(90deg) translateZ({h/2}px)", w, d, c3, tp(w, d))
            + f(f"rotateY(180deg) translateZ({d/2}px)", w, h, c1)
            + '</div></div>')


def boxes(x, y, s=1.0):
    return (f'<div class="a" style="left:{x}px;top:{y}px;width:0;height:0">'
            f'<div class="a" style="left:{-170*s}px;top:{130*s}px;width:{460*s}px;height:{70*s}px;border-radius:50%;background:rgba(0,0,0,.28);filter:blur(18px)"></div>'
            + cuboid(-80 * s, 40 * s, 210 * s, 170 * s, 190 * s, label="TRUST")
            + cuboid(130 * s, 70 * s, 170 * s, 140 * s, 160 * s, ry=-40)
            + cuboid(20 * s, -120 * s, 160 * s, 130 * s, 150 * s, ry=-24, label="FRAGILE")
            + '</div>')


def icon3d(name, size, top="#fff", side="#9cc3ff", depth=16, rot=-14):
    """Ikon SVG yang diekstrusi jadi 3D (tumpukan layer)."""
    p = PATHS[name]
    layers = "".join(f'<svg class="a" style="left:{i*0.6}px;top:{i}px" width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="{side}" d="{p}"/></svg>'
                     for i in range(depth, 0, -1))
    return (f'<div style="position:relative;width:{size}px;height:{size+depth}px;transform:rotate({rot}deg);filter:drop-shadow(0 40px 30px rgba(0,0,0,.4))">'
            f'{layers}<svg class="a" style="left:0;top:0" width="{size}" height="{size}" viewBox="0 0 24 24">'
            f'<defs><linearGradient id="g{name}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="{top}"/></linearGradient></defs>'
            f'<path fill="url(#g{name})" d="{p}"/></svg></div>')


def coins(x, y, sym="¥", s=1.0):
    """Tumpukan koin 3D + simbol mata uang."""
    def coin(cx, cy, r, n):
        out = "".join(f'<div class="a" style="left:{cx-r}px;top:{cy-i*9*s}px;width:{2*r}px;height:{r*.62}px;border-radius:50%;'
                      f'background:linear-gradient(90deg,#c98a12,#f2b93b 40%,#a86f08);box-shadow:inset 0 -3px 0 rgba(0,0,0,.15)"></div>' for i in range(n))
        t = cy - n * 9 * s
        return out + (f'<div class="a" style="left:{cx-r}px;top:{t}px;width:{2*r}px;height:{r*.62}px;border-radius:50%;'
                      f'background:radial-gradient(circle at 35% 30%,#fff3c4,{GOLD} 45%,#e0a21f);box-shadow:inset 0 0 0 {6*s}px rgba(255,255,255,.35)"></div>')
    big = int(150 * s)
    return (f'<div class="a" style="left:{x}px;top:{y}px;width:0;height:0">'
            f'<div class="a" style="left:{-260*s}px;top:{150*s}px;width:{560*s}px;height:{80*s}px;border-radius:50%;background:rgba(0,0,0,.25);filter:blur(16px)"></div>'
            + coin(-150 * s, 120 * s, 95 * s, 6) + coin(130 * s, 130 * s, 85 * s, 4) + coin(0, 110 * s, 105 * s, 10)
            + f'<div class="a" style="left:{-big/2-40*s}px;top:{-330*s}px;width:{big+80*s}px;height:{big+80*s}px;border-radius:50%;'
              f'background:radial-gradient(circle at 35% 30%,#fff6cf,{GOLD} 50%,#d8961a);display:grid;place-items:center;'
              f'box-shadow:0 {14*s}px 0 #b97a0d,0 {40*s}px {50*s}px rgba(0,0,0,.35);transform:rotate(-12deg)">'
              f'<span style="font:900 {int(110*s)}px M;color:#9a6206;text-shadow:0 3px 0 #fff3c4">{esc(sym)}</span></div>'
            + '</div>')


def phone(x, y, chat, s=1.0, ry=-22):
    q, a = (chat + ["", ""])[:2] if chat else ("Kak, bisa kirim barang dari luar negeri?", "Bisa kak! Admin bantu cek dulu ya 😊")
    bub = lambda t, me: (f'<div style="align-self:{"flex-end" if me else "flex-start"};max-width:78%;background:{"#DCF8C6" if me else "#fff"};'
                         f'border-radius:22px;padding:16px 20px;font:600 {int(26*s)}px/1.3 M;color:#1b2b4a;box-shadow:0 3px 8px rgba(0,0,0,.12)">{esc(t)}</div>')
    W, H = int(330 * s), int(640 * s)
    return (f'<div class="a p3" style="left:{x}px;top:{y}px"><div style="transform:rotateY({ry}deg) rotateX(8deg) rotateZ(4deg);transform-style:preserve-3d">'
            f'<div style="width:{W}px;height:{H}px;border-radius:{48*s}px;background:#0d1530;padding:{14*s}px;'
            f'box-shadow:{int(18*s)}px {int(4*s)}px 0 #050a1c,{int(24*s)}px {int(6*s)}px 0 #0a1230,30px 60px 70px rgba(0,0,0,.45)">'
            f'<div style="width:100%;height:100%;border-radius:{36*s}px;overflow:hidden;background:#e7ddd3;display:flex;flex-direction:column">'
            f'<div style="height:{90*s}px;background:#075E54;display:flex;align-items:center;gap:12px;padding:0 18px;color:#fff;font:800 {int(24*s)}px M">'
            f'<div style="width:{50*s}px;height:{50*s}px;border-radius:50%;background:#fff url(data:image/png;base64,{LOGO}) center/90% no-repeat"></div>Trust Cargo</div>'
            f'<div style="flex:1;display:flex;flex-direction:column;gap:{16*s}px;padding:{20*s}px">{bub(q, False)}{bub(a, True)}</div></div></div></div></div>')


def hero_obj(s, x, y, scale=1.0):
    o = s.get("obj", "box")
    if o == "coin":
        return coins(x, y, s.get("symbol", "¥"), scale)
    if o == "phone":
        return phone(x - 160 * scale, y - 320 * scale, s.get("chat"), scale)
    if o in objek.OBJEK:
        S = 480 * scale
        return ob(s, x - S / 2, y - S / 2, S)
    if o in PATHS:
        return f'<div class="a" style="left:{x-200*scale}px;top:{y-220*scale}px">{icon3d(o, int(400*scale))}</div>'
    return boxes(x, y, scale)


# ---------------- layouts ----------------

def hero(s):
    pts = "".join(f'<li><span>◆</span>{esc(p)}</li>' for p in s.get("points", []))
    return f"""<style>
.lg{{left:70px;top:60px;width:330px;height:110px;background:url(data:image/png;base64,{LOGO_W}) left center/contain no-repeat}}
h1{{left:70px;right:70px;top:560px;color:#fff;font-weight:900;font-size:80px;line-height:1.02;text-shadow:{x3('#06123a',10)}}}
h1 em{{display:block;font-style:normal;color:{CYAN};text-shadow:{x3('#1a6fa8',10)}}}
ul{{left:70px;right:70px;top:880px;list-style:none;display:flex;gap:16px;flex-wrap:wrap}}
li{{background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.25);color:#fff;font-weight:700;font-size:28px;padding:14px 22px;border-radius:22px;display:flex;gap:12px;align-items:center}}
li span{{color:{CYAN};font-weight:900;font-size:20px}}
.ctaw{{left:70px;top:1060px}}
</style><div class="c navy"><div class="grid"></div><div class="a lg"></div><div class="a" style="left:70px;top:200px"><div class="tag">{esc(s.get("tag"))}</div></div>
{hero_obj(s, 760, 330, 1.0)}
<h1 class="a">{esc(s["title"])}<em>{esc(s.get("highlight"))}</em></h1><ul class="a">{pts}</ul>
<div class="a ctaw"><div class="btn">{esc(s.get("cta","Chat WA sekarang"))}</div></div>{footer("w")}</div>"""


def card(s):
    pts = "".join(f'<div class="pt"><b>{i+1}</b><span>{esc(p)}</span></div>' for i, p in enumerate(s.get("points", [])))
    return f"""<style>
.cd{{left:70px;top:330px;width:640px;transform:perspective(1400px) rotateY(14deg) rotateX(4deg);transform-origin:left center;background:#fff;border-radius:40px;padding:50px 46px;
 box-shadow:-14px 14px 0 {BLUE},-26px 26px 0 {NAVY},30px 50px 80px rgba(10,31,92,.3)}}
.cd h1{{color:{NAVY};font-weight:900;font-size:62px;line-height:1.05}} .cd h1 em{{display:block;font-style:normal;color:{BLUE}}}
.pt{{display:flex;align-items:center;gap:20px;margin-top:26px}}
.pt b{{flex:none;width:58px;height:58px;border-radius:18px;background:linear-gradient(145deg,{CYAN},{BLUE});color:#fff;font-size:30px;font-weight:900;display:grid;place-items:center;box-shadow:0 6px 0 {NAVY}}}
.pt span{{color:{NAVY};font-size:31px;font-weight:600;line-height:1.25}}
.lg{{left:70px;top:70px;width:320px;height:100px;background:url(data:image/png;base64,{LOGO}) left center/contain no-repeat}}
</style><div class="c sky"><div class="grid"></div><div class="a lg"></div><div class="a" style="left:70px;top:200px"><div class="tag">{esc(s.get("tag"))}</div></div>
{hero_obj(s, 860, 470, 0.72)}
<div class="a cd"><h1>{esc(s["title"])}<em>{esc(s.get("highlight"))}</em></h1>{pts}</div>
<div class="a" style="left:70px;top:1075px"><div class="btn">{esc(s.get("cta","Tanya dulu via WA"))}</div></div>{footer("n")}</div>"""


def steps(s):
    p = s.get("points", [])[:3]
    st = "".join(
        f'<div class="a st" style="left:{70+i*320}px;top:{1000-(i+1)*130}px;height:{(i+1)*130}px"><div class="top"></div><div class="fr"><b>{i+1}</b></div></div>'
        f'<div class="a sl" style="left:{70+i*320}px;top:{1000-(i+1)*130-150}px">{esc(t)}</div>' for i, t in enumerate(p))
    return f"""<style>
.lg{{left:70px;top:60px;width:330px;height:110px;background:url(data:image/png;base64,{LOGO_W}) left center/contain no-repeat}}
h1{{left:70px;right:70px;top:240px;color:#fff;font-weight:900;font-size:72px;line-height:1.03;text-shadow:{x3('#0a3c94',9)}}}
h1 em{{display:inline-block;margin-top:18px;font-style:normal;color:#fff;background:{NAVY};padding:4px 22px;border-radius:16px;box-shadow:0 10px 0 #050f33;text-shadow:none}}
.st{{width:300px}} .st .fr{{position:absolute;inset:0;background:linear-gradient(180deg,#fff,#d6e6ff);border-radius:0 0 10px 10px;display:grid;place-items:center}}
.st .fr b{{font-size:90px;font-weight:900;color:{BLUE};text-shadow:{x3('#9cc3ff',6,'rgba(0,0,0,.1)')}}}
.st .top{{position:absolute;left:0;right:0;top:-40px;height:40px;background:#9fd8ff;transform:skewX(-40deg);transform-origin:bottom left}}
.st:after{{content:'';position:absolute;right:-34px;top:-40px;width:34px;height:calc(100% + 40px);background:#7fa8e6;transform:skewY(-50deg);transform-origin:top left}}
.sl{{width:290px;color:#fff;font-size:27px;font-weight:700;line-height:1.25;text-shadow:0 3px 10px rgba(0,0,0,.3)}}
</style><div class="c blue"><div class="grid"></div><div class="a lg"></div><div class="a" style="right:70px;top:80px"><div class="tag">{esc(s.get("tag"))}</div></div>
<h1 class="a">{esc(s["title"])}<br><em>{esc(s.get("highlight"))}</em></h1>{st}
<div class="a" style="left:70px;top:1060px"><div class="btn">{esc(s.get("cta","Chat WA sekarang"))}</div></div>{footer("w")}</div>"""


def phone_l(s):
    pts = "".join(f'<li>{esc(p)}</li>' for p in s.get("points", []))
    return f"""<style>
.lg{{left:70px;top:60px;width:330px;height:110px;background:url(data:image/png;base64,{LOGO_W}) left center/contain no-repeat}}
h1{{left:70px;width:560px;top:300px;color:#fff;font-weight:900;font-size:66px;line-height:1.04;text-shadow:{x3('#06123a',9)}}}
h1 em{{display:block;font-style:normal;color:{CYAN};text-shadow:{x3('#1a6fa8',9)}}}
ul{{left:70px;width:540px;top:740px;list-style:none}}
li{{color:#fff;font-size:31px;font-weight:600;line-height:1.3;margin:22px 0;padding-left:50px;position:relative}}
li:before{{content:'';position:absolute;left:0;top:6px;width:30px;height:30px;border-radius:9px;background:linear-gradient(145deg,#8fe0ff,{CYAN});box-shadow:0 5px 0 #1f8fc7}}
.ring{{left:560px;top:250px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(63,193,255,.35),transparent 65%)}}
</style><div class="c navy"><div class="grid"></div><div class="a ring"></div><div class="a lg"></div><div class="a" style="left:70px;top:200px"><div class="tag">{esc(s.get("tag"))}</div></div>
{phone(640, 260, s.get("chat"), 1.12)}
<h1 class="a">{esc(s["title"])}<em>{esc(s.get("highlight"))}</em></h1><ul class="a">{pts}</ul>
<div class="a" style="left:70px;top:1060px"><div class="btn">{esc(s.get("cta","Chat WA sekarang"))}</div></div>{footer("w")}</div>"""


def split(s):
    pts = "".join(f'<div class="ch">{esc(p)}</div>' for p in s.get("points", []))
    return f"""<style>
.lg{{left:70px;top:70px;width:320px;height:100px;background:url(data:image/png;base64,{LOGO}) left center/contain no-repeat}}
.pn{{left:540px;top:0;width:620px;height:1200px;background:linear-gradient(160deg,{BLUE},{NAVY});transform:skewX(-8deg);box-shadow:-20px 0 0 {CYAN},-40px 30px 60px rgba(10,31,92,.3)}}
h1{{left:70px;width:470px;top:330px;color:{NAVY};font-weight:900;font-size:62px;line-height:1.03;text-shadow:{x3('#b7d2fb',8,'rgba(10,31,92,.15)')}}}
h1 em{{display:block;font-style:normal;color:{BLUE}}}
.chs{{left:70px;width:520px;top:720px;display:flex;flex-direction:column;gap:16px}}
.ch{{background:#fff;color:{NAVY};font-weight:700;font-size:28px;padding:18px 24px;border-radius:20px;box-shadow:0 7px 0 #b7d2fb,0 16px 24px rgba(10,31,92,.12);border-left:10px solid {CYAN}}}
</style><div class="c sky"><div class="grid"></div><div class="a pn"></div><div class="a lg"></div><div class="a" style="left:70px;top:200px"><div class="tag">{esc(s.get("tag"))}</div></div>
{hero_obj(s, 830, 600, 1.0)}
<h1 class="a">{esc(s["title"])}<em>{esc(s.get("highlight"))}</em></h1><div class="a chs">{pts}</div>
<div class="a" style="left:70px;top:1080px"><div class="btn">{esc(s.get("cta","Chat WA sekarang"))}</div></div>{footer("n")}</div>"""


def route(s):
    """Rute: bola dunia 3D dengan busur rute + 2 pin."""
    pts = "".join(f'<div class="rc"><i>{i+1:02d}</i>{esc(p)}</div>' for i, p in enumerate(s.get("points", [])))
    ic = "ship" if s.get("obj") == "ship" else "plane"
    return f"""<style>
.lg{{left:70px;top:60px;width:330px;height:110px;background:url(data:image/png;base64,{LOGO_W}) left center/contain no-repeat}}
h1{{left:70px;right:70px;top:210px;color:#fff;font-weight:900;font-size:68px;line-height:1.03;text-shadow:{x3('#0a3c94',9)}}}
h1 em{{display:block;font-style:normal;color:#bfe9ff}}
.gl{{left:190px;top:430px;width:700px;height:700px;border-radius:50%;
 background:radial-gradient(circle at 32% 28%,#7fd6ff 0,#2a8cf0 30%,#0b4fc4 60%,#062a7a 100%);
 box-shadow:inset -40px -50px 90px rgba(0,0,30,.55),0 40px 90px rgba(0,0,0,.4),0 0 0 14px rgba(255,255,255,.08)}}
.gl svg{{position:absolute;inset:0}}
.pin{{background:#fff;color:{NAVY};font-weight:900;font-size:30px;padding:12px 22px;border-radius:16px;box-shadow:0 7px 0 #9fc4ff,0 16px 30px rgba(0,0,0,.35);white-space:nowrap}}
.pin:after{{content:'';position:absolute;left:50%;bottom:-16px;margin-left:-12px;border:12px solid transparent;border-top-color:#fff}}
.rcs{{left:70px;right:70px;top:880px;display:flex;gap:14px}}
.rc{{flex:1;background:rgba(6,20,64,.72);border:2px solid rgba(63,193,255,.5);border-radius:22px;padding:18px;color:#fff;font-size:25px;font-weight:700;line-height:1.25;backdrop-filter:blur(6px)}}
.rc i{{display:block;font-style:normal;color:{CYAN};font-size:30px;font-weight:900;margin-bottom:6px}}
</style><div class="c blue"><div class="grid"></div><div class="a lg"></div><div class="a" style="right:70px;top:80px"><div class="tag">{esc(s.get("tag"))}</div></div>
<h1 class="a">{esc(s["title"])}<em>{esc(s.get("highlight"))}</em></h1>
<div class="a gl"><svg viewBox="0 0 700 700"><g fill="none" stroke="rgba(255,255,255,.18)" stroke-width="3">
<ellipse cx="350" cy="350" rx="345" ry="120"/><ellipse cx="350" cy="350" rx="345" ry="250"/><ellipse cx="350" cy="350" rx="120" ry="345"/><ellipse cx="350" cy="350" rx="250" ry="345"/><line x1="5" y1="350" x2="695" y2="350"/></g>
<path d="M150 330 Q350 60 560 300" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round"/>
<circle cx="150" cy="330" r="16" fill="{CYAN}" stroke="#fff" stroke-width="6"/><circle cx="560" cy="300" r="16" fill="{CYAN}" stroke="#fff" stroke-width="6"/></svg>
<div class="a" style="left:300px;top:110px;transform:rotate({0 if ic == "ship" else 70}deg)">{icon3d(ic, 110, depth=8, rot=0)}</div></div>
<div class="a pin" style="left:240px;top:670px">{esc(s.get("from","LUAR NEGERI"))}</div>
<div class="a pin" style="left:640px;top:640px">{esc(s.get("to","INDONESIA"))}</div>
<div class="a rcs">{pts}</div>
<div class="a" style="left:70px;top:1070px"><div class="btn">{esc(s.get("cta","Konsultasi gratis via WA"))}</div></div>{footer("w")}</div>"""


def logo(w, x, y, W=330):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{W}px;height:{W//3}px;background:url(data:image/png;base64,{LOGO if w == "sky" else LOGO_W}) left center/contain no-repeat"></div>'


def tag(s, pos=None):
    d = f'<div class="tag">{esc(s.get("tag"))}</div>'
    return f'<div class="a" style="{pos};z-index:5">{d}</div>' if pos else d


def btn(s, pos, small=False, solid=False):
    st = ("zoom:.86;" if small else "") + (f"background:{BLUE};color:#fff;border-color:{CYAN};box-shadow:0 10px 24px rgba(0,0,0,.3);" if solid else "")
    return f'<div class="a" style="{pos};z-index:6"><div class="btn" style="{st}">{esc(s.get("cta", "Konsultasi gratis via WA"))}</div></div>'


def ob(s, x, y, S):
    """Objek utama di kotak S x S (x, y = pojok kiri atas)."""
    o = s.get("obj", "kardus")
    if o in objek.OBJEK:
        inner = objek.OBJEK[o]()
    elif o == "coin":
        k = S / 600; inner = coins(S / 2, S / 2 + 70 * k, s.get("symbol", "¥"), k)
    elif o == "phone":
        k = S / 720; inner = phone(S / 2 - 165 * k, S / 2 - 320 * k, s.get("chat"), k)
    elif o in PATHS:
        inner = icon3d(o, int(S * .94), side="#7fb0f5")
    else:
        inner = boxes(S / 2, S / 2, S / 560)
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{S}px;height:{S}px;z-index:4;filter:drop-shadow(0 22px 20px rgba(0,0,0,.28))">{inner}</div>'


# Kecilkan huruf elemen .fit sampai muat di kotaknya (minimal 20px).
FIT_JS = """<script>document.fonts.ready.then(()=>{document.querySelectorAll('.fit').forEach(e=>{let f=parseFloat(getComputedStyle(e).fontSize);
const over=()=>{return e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2};
while(over()&&f>20){f-=1;e.style.fontSize=f+'px'}})})</script>"""

STYLES = {"hero": hero, "card": card, "steps": steps, "phone": phone_l, "split": split, "route": route}
SEMUA_LAYOUT = list(STYLES) + list(layout_baru.LAYOUT)


def isi(style, spec, warna=None):
    if style in STYLES:
        return STYLES[style](spec)
    w = warna or "navy"
    return (f'<style>h1{{font-weight:900;line-height:1.04}}h1 em{{font-style:normal}}</style><div class="c {w}"><div class="grid"></div>'
            + layout_baru.LAYOUT[style](spec, w, sys.modules[__name__]) + footer(layout_baru.T[w]["ft"]) + "</div>")


def render(style, spec, out, warna=None):
    doc = "<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>%s%s</body></html>" % (
        BASE_CSS, isi(style, spec, warna), FIT_JS)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(doc)
    subprocess.run([os.environ.get("CHROME", "google-chrome"), "--headless=new", "--no-sandbox", "--hide-scrollbars",
                    "--allow-file-access-from-files", "--force-device-scale-factor=1", "--virtual-time-budget=3000",
                    "--window-size=1080,1350", f"--screenshot={os.path.abspath(out)}", "file://" + f.name],
                   check=True, capture_output=True, timeout=120)
    os.unlink(f.name)


if __name__ == "__main__":
    a = sys.argv[1:]
    warna = a.pop(a.index("--warna") + 1) if "--warna" in a else None
    uji = "--uji" in a
    a = [x for x in a if not x.startswith("--")]
    spec = json.load(open(a[1]))
    if not uji:
        import next_layout
        salah = next_layout.periksa(a[0], warna, spec.get("obj"))
        if salah:
            sys.exit("DITOLAK (anti-dobel): " + "; ".join(salah) + ". Jalankan next_layout.py dan ikuti hasilnya.")
    render(a[0], spec, a[2], warna)
