"""18 layout tambahan Trust Cargo. Semua bisa memakai 3 warna latar (navy | sky | blue).

Tiap fungsi: f(s, w, K) -> isi HTML; s = spec, w = warna latar, K = modul render (logo, tag, tombol, footer, objek).
Elemen berkelas "fit" punya lebar/tinggi tetap; hurufnya otomatis mengecil sampai muat (lihat FIT_JS di render.py).
"""
NAVY, DEEP, BLUE, CYAN, SKY, GOLD = "#0A1F5C", "#061440", "#0B5ED7", "#3FC1FF", "#EAF3FF", "#FFC845"
T = {"navy": dict(fg="#fff", hl=CYAN, sh="#06123a", hs="#1a6fa8", pn="rgba(255,255,255,.10)", bd="rgba(111,211,255,.45)", ft="w", mid="#16368f", ln="rgba(255,255,255,.28)"),
     "sky": dict(fg=NAVY, hl=BLUE, sh="#b7d2fb", hs="#b7d2fb", pn="#ffffff", bd="#b7d2fb", ft="n", mid="#c3dbff", ln="rgba(11,94,215,.3)"),
     "blue": dict(fg="#fff", hl="#bfe9ff", sh="#0a3c94", hs="#0a3c94", pn="rgba(6,20,64,.45)", bd="rgba(191,233,255,.45)", ft="w", mid="#0a49b0", ln="rgba(255,255,255,.32)")}


def _pts(s):
    return (s.get("points") or [])[:3]


def _h(s, K, t, x, y, w, h, fs, al="left", d=8, block=True):
    return (f'<h1 class="a fit" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{fs}px;text-align:{al};color:{t["fg"]};'
            f'text-shadow:{K.x3(t["sh"], d, "rgba(0,0,0,.18)")}">{K.esc(s["title"])}{"<br>" if block else " "}'
            f'<em style="color:{t["hl"]};text-shadow:{K.x3(t["hs"], d, "rgba(0,0,0,.18)")}">{K.esc(s.get("highlight"))}</em></h1>')


def _flat(s, K, x, y, w, h, fs, al="left", c1=NAVY, c2=BLUE):
    return (f'<h1 class="a fit" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{fs}px;text-align:{al};color:{c1}">'
            f'{K.esc(s["title"])} <em style="color:{c2}">{K.esc(s.get("highlight"))}</em></h1>')


def _txt(K, txt, x, y, w, h, fs, color, extra=""):
    return f'<div class="a fit" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{fs}px;font-weight:700;line-height:1.22;color:{color};{extra}">{K.esc(txt)}</div>'


def _svg(body):
    return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{body}</svg>'


def resi(s, w, K):
    t = T[w]
    rows = "".join(f'<div class="a" style="left:60px;top:{470+i*92}px;width:58px;height:58px;border-radius:16px;background:{BLUE};color:#fff;display:grid;place-items:center;font-size:32px;font-weight:900">✓</div>'
                   + _txt(K, p, 140, 466 + i * 92, 480, 70, 32, NAVY, "display:flex;align-items:center;") for i, p in enumerate(_pts(s)))
    import random
    r, x, bars = random.Random(s["title"]), 60, ""
    while x < 620:
        b = r.choice([5, 8, 12]); bars += f'<rect x="{x}" y="0" width="{b}" height="70" fill="{NAVY}"/>'; x += b + r.choice([5, 7, 10])
    zz = " ".join(f"L{i*34} {900 if i%2 else 926}" for i in range(21))
    return f"""{K.logo(w, 70, 60)}{K.tag(s, "right:70px;top:80px")}
<div class="a" style="left:70px;top:215px;width:680px;height:930px;transform:rotate(-3deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.35))">
<svg class="a" width="680" height="930"><path d="M0 0H680V900 {' '.join(f'L{680-i*34} {926 if i%2 else 900}' for i in range(1,21))} Z" fill="#fff"/><rect width="680" height="22" fill="{CYAN}"/>
<path d="M60 435H620M60 760H620" stroke="#b7d2fb" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/><g transform="translate(0 795)">{bars}</g></svg>
{_flat(s, K, 60, 70, 560, 340, 68)}{rows}</div>
{K.ob(s, 640, 560, 420)}{K.btn(s, "right:50px;top:1072px", solid=True)}"""


def bento(s, w, K):
    t = T[w]
    p = _pts(s)
    cell = lambda x, y, W, H, bg, inner="": f'<div class="a" style="left:{x}px;top:{y}px;width:{W}px;height:{H}px;border-radius:44px;background:{bg};box-shadow:0 12px 0 {t["sh"]},0 26px 40px rgba(0,0,0,.22);overflow:hidden">{inner}</div>'
    num = lambda i, c: f'<div class="a" style="left:32px;top:24px;font-size:58px;font-weight:900;color:{c}">0{i}</div>'
    big = "#fff" if w != "sky" else NAVY
    tc, hc = (NAVY, BLUE) if w != "sky" else ("#fff", CYAN)
    out = cell(60, 200, 960, 300, big, _flat(s, K, 44, 38, 870, 226, 96, c1=tc, c2=hc))
    out += cell(60, 530, 540, 560, f"linear-gradient(150deg,{CYAN},{BLUE})", K.ob(s, 60, 70, 420))
    sty = [("#fff", NAVY, BLUE), (GOLD, NAVY, "#9a6206"), (NAVY if w != "navy" else BLUE, "#fff", CYAN)]
    n = max(1, len(p)); H = (560 - 26 * (n - 1)) // n
    for i, q in enumerate(p):
        bg, c, nc = sty[i]
        out += cell(630, 530 + i * (H + 26), 390, H, bg, num(i + 1, nc) + _txt(K, q, 124, 18, 245, H - 36, 31, c, "display:flex;align-items:center;"))
    return K.logo(w, 70, 60) + K.tag(s, "right:60px;top:80px") + out + K.btn(s, "left:60px;top:1112px", small=True)


def papan(s, w, K):
    t = T[w]
    rows = "".join(f'<div class="a" style="left:60px;top:{470+i*118}px;width:640px;height:96px;border-radius:24px;background:{SKY}"></div>'
                   f'<div class="a" style="left:80px;top:{486+i*118}px;width:64px;height:64px;border-radius:16px;border:7px solid {BLUE};background:#fff"></div>'
                   f'<svg class="a" style="left:84px;top:{474+i*118}px" width="86" height="80" viewBox="0 0 86 80"><path d="M12 42l20 20L74 10" fill="none" stroke="{BLUE}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                   + _txt(K, p, 180, 470 + i * 118, 495, 96, 33, NAVY, "display:flex;align-items:center;") for i, p in enumerate(_pts(s)))
    return f"""<div class="a" style="left:120px;top:110px;width:840px;height:980px;border-radius:56px;background:linear-gradient(160deg,#E2B06C,#B98140);box-shadow:0 18px 0 #8a5c26,0 50px 70px rgba(0,0,0,.4)">
<div class="a" style="left:40px;top:80px;width:760px;height:860px;border-radius:26px;background:#fff">{K.logo("sky", 250, 60, 260)}{_flat(s, K, 60, 180, 640, 265, 66, "center")}{rows}</div>
<div class="a" style="left:260px;top:-50px;width:320px;height:120px;border-radius:36px 36px 20px 20px;background:linear-gradient(#e9f1ff,#93b3e8);box-shadow:0 10px 0 #5f83c2"></div>
<div class="a" style="left:394px;top:-28px;width:52px;height:52px;border-radius:50%;background:{NAVY}"></div></div>
{K.tag(s, "left:60px;top:1030px")}{K.ob(s, 770, 900, 280)}{K.btn(s, "left:60px;top:1118px", small=True)}"""


def jalan(s, w, K):
    t = T[w]
    road = "M210 1230 C 210 1040 860 1080 860 900 S 250 880 250 730 S 700 680 700 560"
    pos = [(262, 750), (850, 910), (300, 1105)]
    out = ""
    for i, p in enumerate(_pts(s)):
        x, y = pos[i]
        out += (f'<svg class="a" style="left:{x-50}px;top:{y-125}px;filter:drop-shadow(0 10px 8px rgba(0,0,0,.35))" width="100" height="130" viewBox="0 0 100 130"><path d="M50 4C22 4 4 24 4 50c0 34 46 76 46 76s46-42 46-76C96 24 78 4 50 4z" fill="{GOLD}"/><circle cx="50" cy="48" r="30" fill="#fff"/>'
                f'<text x="50" y="62" text-anchor="middle" font-family="M" font-weight="900" font-size="40" fill="{NAVY}">{i+1}</text></svg>')
    a = "#0b1430" if w != "sky" else "#26407f"
    lbl = lambda x, y, W, p: f'<div class="a" style="left:{x}px;top:{y}px;width:{W}px;height:92px;border-radius:24px;background:#fff;box-shadow:0 8px 0 {CYAN},0 18px 26px rgba(0,0,0,.25)">' + _txt(K, p, 26, 6, W - 52, 80, 30, NAVY, "display:flex;align-items:center;") + "</div>"
    P = [(335, 655), (365, 820), (375, 1020)]
    lb = "".join(lbl(P[i][0], P[i][1], 410, p) for i, p in enumerate(_pts(s)))
    return (K.logo(w, 70, 60) + K.tag(s, "right:70px;top:80px") + _h(s, K, t, 70, 215, 940, 250, 78)
            + _svg(f'<path d="{road}" fill="none" stroke="rgba(0,0,0,.25)" stroke-width="120" stroke-linecap="round" transform="translate(0 16)"/><path d="{road}" fill="none" stroke="{a}" stroke-width="112" stroke-linecap="round"/><path d="{road}" fill="none" stroke="{CYAN}" stroke-width="7" stroke-dasharray="34 30"/>')
            + K.ob(s, 690, 455, 330) + out + lb)


def orbit(s, w, K):
    t = T[w]
    rings = "".join(f'<ellipse cx="540" cy="790" rx="{r}" ry="{r*.62:.0f}" fill="none" stroke="{t["hl"]}" stroke-opacity="{o}" stroke-width="{sw}" {d}/>'
                    for r, o, sw, d in ((250, .7, 5, 'stroke-dasharray="6 16" stroke-linecap="round"'), (365, .5, 4, ""), (490, .3, 3, 'stroke-dasharray="20 18"')))
    pos = [(50, 545), (690, 615), (90, 975)]
    pl = "".join(f'<div class="a" style="left:{pos[i][0]}px;top:{pos[i][1]}px;width:340px;height:112px;border-radius:60px;background:#fff;box-shadow:0 9px 0 {CYAN},0 22px 30px rgba(0,0,0,.28)">'
                 f'<div class="a" style="left:12px;top:12px;width:88px;height:88px;border-radius:50%;background:linear-gradient(145deg,{CYAN},{BLUE});color:#fff;font-size:44px;font-weight:900;display:grid;place-items:center">{i+1}</div>'
                 + _txt(K, p, 114, 10, 205, 92, 27, NAVY, "display:flex;align-items:center;") + "</div>" for i, p in enumerate(_pts(s)))
    return (K.logo(w, 375, 50) + f'<div class="a" style="left:0;right:0;top:170px;text-align:center">{K.tag(s)}</div>' + _h(s, K, t, 70, 262, 940, 230, 74, "center")
            + _svg(f'<circle cx="540" cy="790" r="300" fill="{CYAN}" opacity=".16"/>' + rings) + K.ob(s, 355, 600, 370) + pl + K.btn(s, "right:60px;top:1070px"))


def podium(s, w, K):
    t = T[w]
    cyl = lambda y, r, h, a, b, c: (f'<path d="M{540-r} {y}v{h}a{r} {r*.2:.0f} 0 0 0 {2*r} 0v-{h}z" fill="{b}"/><path d="M{540+r*.45:.0f} {y}v{h+r*.17:.0f}a{r} {r*.2:.0f} 0 0 0 {r*.55:.0f} -{r*.17:.0f}v-{h}z" fill="{c}" opacity=".6"/><ellipse cx="540" cy="{y}" rx="{r}" ry="{r*.2:.0f}" fill="{a}"/>')
    ch = "".join(f'<div style="flex:1;height:112px;border-radius:26px;background:#fff;box-shadow:0 8px 0 {CYAN};position:relative">{_txt(K, p, 16, 8, 268, 96, 27, NAVY, "display:flex;align-items:center;justify-content:center;text-align:center;")}</div>' for p in _pts(s))
    return (_svg(f'<defs><linearGradient id="sp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><path d="M430 0H650L900 960H180z" fill="url(#sp)"/>'
                 + cyl(965, 430, 60, "#8fd9ff", "#1f78ee", "#0b4fc4") + cyl(900, 320, 60, "#ffffff", "#cfe0ff", "#9cbcf0"))
            + K.logo(w, 70, 60) + K.tag(s, "right:70px;top:80px") + _h(s, K, t, 70, 215, 940, 240, 78, "center") + K.ob(s, 330, 475, 420)
            + f'<div class="a" style="left:60px;right:60px;top:1050px;display:flex;gap:24px">{ch}</div>')


def jendela(s, w, K):
    t = T[w]
    win = f"""<div class="a" style="left:560px;top:190px;width:460px;height:700px;border-radius:230px;background:linear-gradient(145deg,#fff,#b9cff2);box-shadow:0 22px 0 {t['sh']},0 50px 70px rgba(0,0,0,.35)">
<div class="a" style="left:46px;top:46px;width:368px;height:608px;border-radius:184px;background:linear-gradient(#1f78ee,#7fd6ff 60%,#eaf8ff);box-shadow:inset 0 18px 30px rgba(0,20,80,.45);overflow:hidden">
<svg class="a" width="368" height="608"><g fill="#fff"><ellipse cx="60" cy="540" rx="150" ry="60"/><ellipse cx="250" cy="575" rx="190" ry="70"/><circle cx="130" cy="505" r="60"/><circle cx="285" cy="520" r="70"/><g opacity=".7"><ellipse cx="90" cy="150" rx="70" ry="18"/><ellipse cx="290" cy="95" rx="60" ry="15"/></g></g></svg></div>
{K.ob(s, 50, 170, 360)}</div>"""
    rows = "".join(f'<div class="a" style="left:70px;top:{765+i*98}px;width:470px;height:82px;border-radius:41px;background:{t["pn"]};border:3px solid {t["bd"]}">'
                   f'<div class="a" style="left:22px;top:20px;width:36px;height:36px;border-radius:50%;background:{GOLD}"></div>' + _txt(K, p, 78, 4, 370, 68, 28, t["fg"], "display:flex;align-items:center;") + "</div>" for i, p in enumerate(_pts(s)))
    return K.logo(w, 70, 60) + K.tag(s, "left:70px;top:205px") + win + _h(s, K, t, 70, 320, 470, 420, 72) + rows + K.btn(s, "left:70px;top:1080px")


def cari(s, w, K):
    t = T[w]
    lup = f'<svg width="60" height="60" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7" fill="none" stroke="{BLUE}" stroke-width="3.2"/><path d="M15.5 15.5L22 22" stroke="{BLUE}" stroke-width="3.6" stroke-linecap="round"/></svg>'
    rows = "".join(f'<div class="a" style="left:0;top:{i*110}px;width:900px;height:110px;border-top:3px solid #dfeaff"><div class="a" style="left:36px;top:26px;opacity:.75;transform:scale(.7)">{lup}</div>'
                   + _txt(K, p, 118, 8, 670, 92, 34, NAVY, "display:flex;align-items:center;") + f'<div class="a" style="right:40px;top:28px;font-size:40px;font-weight:900;color:{CYAN}">↗</div></div>' for i, p in enumerate(_pts(s)))
    return (K.logo(w, 375, 50) + f'<div class="a" style="left:0;right:0;top:165px;text-align:center">{K.tag(s)}</div>'
            + f'<div class="a" style="left:90px;top:285px;width:900px;height:560px;border-radius:54px;background:#fff;box-shadow:0 16px 0 {t["sh"]},0 44px 60px rgba(0,0,0,.3);overflow:hidden"><div class="a" style="left:40px;top:72px">{lup}</div>'
            + _txt(K, s["title"], 125, 20, 700, 170, 60, NAVY, "font-weight:900;line-height:1.05;display:flex;align-items:center;")
            + f'<div class="a" style="right:44px;top:62px;width:7px;height:86px;background:{BLUE}"></div><div class="a" style="left:0;top:212px;width:900px;height:360px">{rows}</div></div>'
            + f'<h1 class="a fit" style="left:70px;top:905px;width:560px;height:170px;font-size:78px;color:{t["hl"]};text-shadow:{K.x3(t["hs"], 8)}">{K.esc(s.get("highlight"))}</h1>'
            + K.ob(s, 660, 770, 380) + K.btn(s, "left:70px;top:1090px"))


def kipas(s, w, K):
    t = T[w]
    st = [(-13, 70, 690, "#fff", NAVY, BLUE), (0, 375, 650, f"linear-gradient(160deg,{CYAN},#1f97d6)", DEEP, "#fff"), (13, 680, 690, "#fff", NAVY, BLUE)]
    cards = ""
    for i in (0, 2, 1):
        if i < len(_pts(s)):
            r, x, y, bg, c, nc = st[i]
            cards += (f'<div class="a" style="left:{x}px;top:{y}px;width:330px;height:400px;border-radius:40px;background:{bg};transform:rotate({r}deg);box-shadow:0 14px 0 {t["sh"]},0 34px 44px rgba(0,0,0,.35)">'
                      f'<div class="a" style="left:32px;top:14px;font-size:130px;font-weight:900;color:{nc}">{i+1}</div><div class="a" style="left:34px;top:185px;width:80px;height:10px;border-radius:5px;background:{GOLD}"></div>'
                      + _txt(K, _pts(s)[i], (34, 34, 78)[i], 215, (212, 262, 225)[i], 160, 34, c) + "</div>")
    return K.logo(w, 70, 60) + K.tag(s, "left:70px;top:200px") + _h(s, K, t, 70, 300, 580, 320, 74) + K.ob(s, 670, 190, 360) + cards + K.btn(s, "left:350px;top:1112px", small=True, solid=True)


def catatan(s, w, K):
    t = T[w]
    lines = "".join(f'<path d="M0 {y}H820" stroke="#cfe0ff" stroke-width="4"/>' for y in range(150, 880, 74))
    ring = "".join(f'<div class="a" style="left:{60+i*78}px;top:-34px;width:26px;height:84px;border-radius:14px;background:linear-gradient(90deg,#8fa9d8,#fff,#7f9ace);box-shadow:0 5px 8px rgba(0,0,0,.3)"></div>' for i in range(10))
    rows = "".join(f'<div class="a" style="left:70px;top:{440+i*118}px;width:62px;height:62px;border-radius:50%;border:7px solid {CYAN};color:{BLUE};font-size:34px;font-weight:900;display:grid;place-items:center">{i+1}</div>'
                   + _txt(K, p, 156, 425 + i * 118, 380, 94, 33, NAVY, "display:flex;align-items:center;") for i, p in enumerate(_pts(s)))
    return (K.logo(w, 70, 50) + K.tag(s, "right:70px;top:66px")
            + f'<div class="a" style="left:130px;top:235px;width:820px;height:850px;border-radius:30px;background:{t["mid"]};transform:rotate(4deg)"></div>'
            + f'<div class="a" style="left:130px;top:225px;width:820px;height:850px;border-radius:30px;background:#fff;transform:rotate(-1.5deg);box-shadow:0 34px 50px rgba(0,0,0,.3)"><svg class="a" width="820" height="850">{lines}</svg>{ring}'
            + _flat(s, K, 70, 90, 690, 300, 76) + rows + "</div>"
            + K.ob(s, 670, 690, 380) + K.btn(s, "left:70px;top:1095px", solid=True))


def angka(s, w, K):
    t = T[w]
    n = len(_pts(s))
    rows = "".join(f'<div class="a" style="left:500px;top:{590+i*150}px;width:520px;height:126px;border-bottom:4px solid {t["ln"]}"><div class="a" style="left:0;top:36px;width:52px;height:52px;border-radius:14px;transform:rotate(45deg);background:{GOLD}"></div>'
                   + _txt(K, p, 90, 8, 420, 104, 38, t["fg"], "display:flex;align-items:center;") + "</div>" for i, p in enumerate(_pts(s)))
    return (f'<div class="a" style="left:28px;top:440px;font-size:700px;line-height:1;font-weight:900;color:{CYAN if w != "sky" else BLUE};text-shadow:{K.x3(t["hs"] if w != "sky" else NAVY, 26)}">{n}</div>'
            + K.logo(w, 70, 60) + K.tag(s, "right:70px;top:80px") + _h(s, K, t, 70, 215, 940, 260, 82) + rows + K.ob(s, 60, 890, 290) + K.btn(s, "right:60px;top:1072px"))


def pintu(s, w, K):
    """Pintu kontainer dengan tulisan dicat."""
    t = T[w]
    c = {"navy": ("#0d2a78", "#1d47ad"), "sky": ("#cfe1fd", "#f5f9ff"), "blue": ("#0a4fbe", "#2f86ff")}[w]
    rib = f"repeating-linear-gradient(90deg,{c[1]} 0 34px,{c[0]} 34px 46px,{c[0]} 46px 76px,{c[1]} 76px 88px)"
    bar = "".join(f'<div class="a" style="left:{x}px;top:0;width:20px;height:1200px;background:linear-gradient(90deg,#dfe9fb,#7f9ace)"></div><div class="a" style="left:{x-14}px;top:{y}px;width:48px;height:70px;border-radius:10px;background:{GOLD};box-shadow:0 6px 0 #b97a0d"></div>' for x, y in ((38, 560), (1022, 560)))
    rows = "".join(f'<div style="flex:1;height:130px;border-radius:14px;border:5px solid {t["fg"]};position:relative;background:{c[0]}">' + _txt(K, p, 14, 6, 262, 108, 28, t["fg"], "display:flex;align-items:center;justify-content:center;text-align:center;") + "</div>" for p in _pts(s))
    return (f'<div class="a" style="inset:0;background:{rib};opacity:.8"></div>' + bar + K.logo(w, 100, 60) + K.tag(s, "right:100px;top:80px")
            + f'<div class="a" style="left:100px;top:210px;width:880px;height:650px;background:{c[0]};border:6px solid {t["fg"]};border-radius:20px"></div>'
            + _h(s, K, t, 145, 250, 790, 260, 82, "left", 4) + K.ob(s, 520, 500, 420)
            + f'<div class="a" style="left:145px;top:560px;font-weight:900;font-size:36px;line-height:1.5;letter-spacing:4px;color:{t["hl"]}">TRUST<br>CARGO<br><span style="font-size:24px;letter-spacing:2px;color:{t["fg"]}">KIRIM · TITIP · TUKAR</span></div>'
            + f'<div class="a" style="left:100px;width:880px;top:895px;display:flex;gap:20px">{rows}</div>' + K.btn(s, "left:100px;top:1072px", solid=True))


def notif(s, w, K):
    t = T[w]
    cards = ""
    for i, p in enumerate(_pts(s)):
        cards += (f'<div class="a" style="left:{410-i*30}px;top:{520+i*172}px;width:{600}px;height:146px;border-radius:40px;background:rgba(255,255,255,.96);box-shadow:0 20px 34px rgba(0,0,0,.28)">'
                  f'<div class="a" style="left:22px;top:24px;width:98px;height:98px;border-radius:26px;background:{SKY} url(data:image/png;base64,{K.LOGO}) center/88% no-repeat"></div>'
                  f'<div class="a" style="left:142px;top:20px;font-size:23px;font-weight:800;color:{BLUE}">Trust Cargo</div><div class="a" style="right:28px;top:22px;font-size:21px;font-weight:600;color:#8a9ab8">baru saja</div>'
                  + _txt(K, p, 142, 50, 430, 84, 32, NAVY, "display:flex;align-items:center;") + "</div>")
    bell = f'<svg class="a" style="left:900px;top:425px" width="110" height="120" viewBox="0 0 110 120"><path d="M55 8c-24 0-36 18-36 42v26L6 92h98L91 76V50C91 26 79 8 55 8z" fill="{GOLD}"/><circle cx="55" cy="104" r="13" fill="#d8961a"/><circle cx="88" cy="22" r="18" fill="#ff4d5e"/></svg>'
    return K.logo(w, 70, 60) + K.tag(s, "right:70px;top:80px") + _h(s, K, t, 70, 215, 800, 270, 80) + bell + K.ob(s, 30, 600, 390) + cards + K.btn(s, "left:70px;top:1080px")


def label(s, w, K):
    """Label koper gantung."""
    t = T[w]
    rows = "".join(f'<div class="a" style="left:60px;top:{478+i*92}px;width:20px;height:58px;border-radius:10px;background:{CYAN if i%2 else BLUE}"></div>' + _txt(K, p, 104, 468 + i * 92, 470, 78, 33, NAVY, "display:flex;align-items:center;") for i, p in enumerate(_pts(s)))
    return f"""{_svg(f'<path d="M530 250C470 120 620 60 720 -20" fill="none" stroke="{GOLD}" stroke-width="16" stroke-linecap="round"/>')}
{K.logo(w, 70, 60, 290)}{K.tag(s, "right:60px;top:110px")}
<div class="a" style="left:80px;top:200px;width:760px;height:850px;transform:rotate(-5deg);filter:drop-shadow(0 16px 0 {t['sh']}) drop-shadow(0 34px 34px rgba(0,0,0,.3))">
<svg class="a" width="760" height="850"><path fill-rule="evenodd" d="M170 0H590L760 150V810a40 40 0 0 1-40 40H40a40 40 0 0 1-40-40V150zM380 44a36 36 0 1 0 .1 0z" fill="#fff"/><path d="M0 760H760V810a40 40 0 0 1-40 40H40a40 40 0 0 1-40-40z" fill="{BLUE}"/><circle cx="380" cy="80" r="47" fill="none" stroke="{CYAN}" stroke-width="13"/></svg>
{_flat(s, K, 60, 160, 640, 290, 70)}{rows}<div class="a" style="left:60px;top:776px;font-size:30px;font-weight:800;letter-spacing:5px;color:#fff">TERPERCAYA</div></div>
{K.ob(s, 640, 690, 390)}{K.btn(s, "left:70px;top:1095px")}"""


def ombak(s, w, K):
    t = T[w]
    wv = lambda y, amp, c, o=0: f'<path d="M0 {y} ' + " ".join(f'Q{x+67.5} {y+(amp if (k+o)%2 else -amp)} {x+135} {y}' for k, x in enumerate(range(0, 1080, 135))) + f' V1350 H0z" fill="{c}"/>'
    rows = "".join(f'<div style="flex:1;position:relative;height:150px">{_txt(K, p, 0, 58, 290, 92, 29, "#fff", "text-align:center;")}<div class="a" style="left:120px;top:0;width:50px;height:50px;border-radius:50%;background:{GOLD};color:{NAVY};font-weight:900;font-size:28px;display:grid;place-items:center">{i+1}</div></div>' for i, p in enumerate(_pts(s)))
    sun = f'<circle cx="540" cy="700" r="260" fill="{GOLD}" opacity=".95"/><circle cx="540" cy="700" r="330" fill="{GOLD}" opacity=".16"/>'
    cl = lambda x, y, k: f'<g transform="translate({x} {y}) scale({k})" fill="#fff" opacity=".85"><ellipse cx="90" cy="50" rx="90" ry="26"/><circle cx="66" cy="34" r="30"/><circle cx="106" cy="26" r="36"/></g>'
    return (_svg(sun + cl(60, 540, 1) + cl(850, 610, .9) + wv(850, 34, "#7fd6ff")) + K.ob(s, 340, 480, 400) + _svg(wv(890, 34, CYAN, 1) + wv(935, 30, "#1f78ee") + wv(985, 26, "#0a3c94", 1))
            + K.logo(w, 375, 50) + f'<div class="a" style="left:0;right:0;top:160px;text-align:center">{K.tag(s)}</div>' + _h(s, K, t, 70, 250, 940, 210, 74, "center")
            + f'<div class="a" style="left:75px;right:75px;top:1030px;display:flex;gap:30px">{rows}</div>')


def hexa(s, w, K):
    t = T[w]
    hx = lambda cx, cy, r, f, st="": f'<polygon points="{" ".join(f"{cx+r*c:.0f},{cy+r*q:.0f}" for c, q in ((0,-1),(.866,-.5),(.866,.5),(0,1),(-.866,.5),(-.866,-.5)))}" fill="{f}" stroke-linejoin="round" {st}/>'
    P = [(290, 890), (560, 1010), (830, 890)]
    body = "".join(hx(x, y, r, t["mid"], 'opacity=".5"') for x, y, r in ((1010, 150, 120), (60, 640, 110), (1040, 1120, 110), (30, 1130, 90)))
    body += hx(560, 700 + 14, 205, t["sh"]) + hx(560, 700, 205, CYAN)
    body += "".join(hx(x, y + 14, 165, "#7fa8e6") + hx(x, y, 165, "#fff") for x, y in P)
    P2 = "".join(f'<div class="a" style="left:{x-40}px;top:{y-138}px;width:80px;text-align:center;font-size:62px;font-weight:900;color:{BLUE}">{i+1}</div>' + _txt(K, p, x - 122, y - 58, 244, 130, 29, NAVY, "display:flex;align-items:center;justify-content:center;text-align:center;") for i, ((x, y), p) in enumerate(zip(P, _pts(s))))
    return _svg(body) + K.logo(w, 70, 60) + K.tag(s, "right:70px;top:80px") + _h(s, K, t, 70, 215, 900, 240, 76) + K.ob(s, 390, 500, 340) + P2


def laptop(s, w, K):
    t = T[w]
    rows = "".join(f'<div class="a" style="left:40px;top:{238+i*88}px;width:400px;height:74px;border-radius:18px;background:{SKY};border-left:10px solid {CYAN}">' + _txt(K, p, 20, 2, 360, 70, 27, NAVY, "display:flex;align-items:center;") + "</div>" for i, p in enumerate(_pts(s)))
    return f"""{K.logo(w, 70, 60)}{K.tag(s, "right:70px;top:80px")}
<h1 class="a fit" style="left:70px;top:215px;width:940px;height:140px;font-size:88px;text-align:center;color:{t['hl']};text-shadow:{K.x3(t['hs'], 9)}">{K.esc(s.get('highlight'))}</h1>
<div class="a" style="left:110px;top:390px;width:860px;height:590px;border-radius:36px 36px 0 0;background:#0b1430;box-shadow:0 0 0 4px #5f78b5"></div>
<div class="a" style="left:136px;top:416px;width:808px;height:545px;border-radius:16px 16px 0 0;background:#fff;overflow:hidden"><div class="a" style="left:0;top:0;width:808px;height:50px;background:{SKY}"></div>
{"".join(f'<div class="a" style="left:{22+i*32}px;top:15px;width:20px;height:20px;border-radius:50%;background:{c}"></div>' for i, c in enumerate(("#ff6b6b", GOLD, "#5fcf98")))}
<div class="a" style="left:140px;top:10px;width:520px;height:30px;border-radius:15px;background:#fff;color:#7f93b8;font-size:18px;font-weight:600;padding:3px 20px">trustcargo.id</div>
{_txt(K, s["title"], 40, 72, 728, 146, 56, NAVY, "font-weight:900;line-height:1.05;display:flex;align-items:center;")}{rows}</div>
<svg class="a" style="left:20px;top:980px" width="1040" height="90"><path d="M90 0H950L1036 50Q1040 74 1010 74H30Q0 74 4 50z" fill="#c3d3f0"/><path d="M4 50Q0 78 30 78H1010Q1040 78 1036 50z" fill="#7f9ace"/><path d="M430 0H610L600 16H440z" fill="#8fa9d8"/></svg>
{K.ob(s, 590, 640, 400)}{K.btn(s, "left:70px;top:1092px")}"""


def pita(s, w, K):
    t = T[w]
    cs = [("#fff", NAVY, "#9cbcf0"), (CYAN, DEEP, "#1a7fb8"), (GOLD, NAVY, "#b97a0d")]
    rows = ""
    for i, p in enumerate(_pts(s)):
        bg, c, sh = cs[i]
        W, y = 620 + i * 110, 640 + i * 140
        rows += (f'<svg class="a" style="left:0;top:{y}px;filter:drop-shadow(0 16px 16px rgba(0,0,0,.25))" width="{W+20}" height="126"><path d="M0 12H{W}L{W-56} 65L{W} 118H0z" fill="{sh}"/><path d="M0 0H{W}L{W-56} 53L{W} 106H0z" fill="{bg}"/></svg>'
                 f'<div class="a" style="left:70px;top:{y+12}px;font-size:66px;font-weight:900;color:{c}">{i+1}</div>' + _txt(K, p, 140, y + 6, W - 230, 94, 34, c, "display:flex;align-items:center;"))
    return (_svg(f'<circle cx="1000" cy="520" r="430" fill="{t["mid"]}" opacity=".55"/>') + K.logo(w, 70, 60) + K.tag(s, "left:70px;top:200px") + _h(s, K, t, 70, 300, 600, 310, 78)
            + K.ob(s, 640, 330, 410) + rows + K.btn(s, "left:70px;top:1082px"))


LAYOUT = {f.__name__: f for f in (resi, bento, papan, jalan, orbit, podium, jendela, cari, kipas, catatan, angka, pintu, notif, label, ombak, hexa, laptop, pita)}
