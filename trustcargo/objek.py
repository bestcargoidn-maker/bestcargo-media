"""Pustaka objek 3D Trust Cargo (SVG orisinal, viewBox 400x400). Dipakai oleh render.py lewat "obj" di spec.

OBJEK[nama] -> string <svg>; KELOMPOK -> objek yang cocok per topik (dipakai next_layout.py).
"""
import math

NAVY, DEEP, BLUE, CYAN, SKY, GOLD = "#0A1F5C", "#061440", "#0B5ED7", "#3FC1FF", "#EAF3FF", "#FFC845"
WHITE3 = ("#ffffff", "#dbe8ff", "#b9d0f7")   # atas, kiri, kanan
BLUE3 = ("#5fb4ff", "#1f78ee", "#0b4fc4")
NAVY3 = ("#2c4da8", "#142f7d", "#0A1F5C")
CYAN3 = ("#a5e4ff", "#3FC1FF", "#1f97d6")
KRAFT3 = ("#EBC17F", "#D9A35B", "#B98140")
GOLD3 = ("#ffe08a", "#FFC845", "#d8961a")


class Iso:
    """Penggambar isometrik kecil: kumpulkan poligon lalu paskan ke 400x400."""
    def __init__(self):
        self.o, self.p = [], []

    def pt(self, a, b, z):
        q = ((a - b) * .866, (a + b) * .5 - z)
        self.p.append(q)
        return q

    def poly(self, pts, fill, extra=""):
        self.o.append('<polygon points="%s" fill="%s" %s/>' % (" ".join("%.1f,%.1f" % self.pt(*p) for p in pts), fill, extra))

    def box(self, a, b, z, la, lb, lz, c):
        A, B, Z = a + la, b + lb, z + lz
        self.poly([(a, b, Z), (A, b, Z), (A, B, Z), (a, B, Z)], c[0])
        self.poly([(a, B, z), (A, B, z), (A, B, Z), (a, B, Z)], c[1])
        self.poly([(A, b, z), (A, B, z), (A, B, Z), (A, b, Z)], c[2])

    def left(self, b, a0, a1, z0, z1, fill, extra=""):
        self.poly([(a0, b, z0), (a1, b, z0), (a1, b, z1), (a0, b, z1)], fill, extra)

    def right(self, a, b0, b1, z0, z1, fill, extra=""):
        self.poly([(a, b0, z0), (a, b1, z0), (a, b1, z1), (a, b0, z1)], fill, extra)

    def top(self, z, a0, a1, b0, b1, fill, extra=""):
        self.poly([(a0, b0, z), (a1, b0, z), (a1, b1, z), (a0, b1, z)], fill, extra)

    def disc(self, a, b, z, r, fill, plane="left"):
        ps = []
        for i in range(36):
            c, s = r * math.cos(i * math.pi / 18), r * math.sin(i * math.pi / 18)
            ps.append({"left": (a + c, b, z + s), "right": (a, b + c, z + s), "top": (a + c, b + s, z)}[plane])
        self.poly(ps, fill)

    def line(self, pts, color, w):
        self.o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'
                      % (" ".join("%.1f,%.1f" % self.pt(*p) for p in pts), color, w))

    def svg(self):
        xs, ys = [p[0] for p in self.p], [p[1] for p in self.p]
        w, h = max(xs) - min(xs), max(ys) - min(ys)
        k = 372 / max(w, h)
        return wrap('<g transform="translate(%.2f %.2f) scale(%.4f)">%s</g>' % (
            200 - (min(xs) + w / 2) * k, 200 - (min(ys) + h / 2) * k, k, "".join(self.o)))


DEFS = f"""<defs>
<linearGradient id="oW" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#cfe0ff"/></linearGradient>
<linearGradient id="oB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4aa3ff"/><stop offset="1" stop-color="#0B5ED7"/></linearGradient>
<linearGradient id="oN" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b50b4"/><stop offset="1" stop-color="#0A1F5C"/></linearGradient>
<linearGradient id="oC" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a5e8ff"/><stop offset="1" stop-color="#3FC1FF"/></linearGradient>
<linearGradient id="oG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe9a8"/><stop offset="1" stop-color="#f2ae22"/></linearGradient>
<radialGradient id="oS" cx=".32" cy=".28" r=".8"><stop offset="0" stop-color="#8fdcff"/><stop offset=".45" stop-color="#2a8cf0"/><stop offset="1" stop-color="#08389a"/></radialGradient>
</defs>"""


def wrap(body):
    return f'<svg width="100%" height="100%" viewBox="0 0 400 400" style="overflow:visible">{DEFS}{body}</svg>'


def ext(shape, side, depth=16, dx=.55):
    """Ekstrusi: tumpuk salinan bentuk (string dengan {f}) sebagai sisi tebal."""
    return "".join(f'<g transform="translate({i*dx:.1f} {i})">{shape.format(f=side)}</g>' for i in range(depth, 0, -1))


def solid(shape, front, side, depth=16):
    return ext(shape, side, depth) + shape.format(f=front)


def truk():
    g = Iso()
    for a in (45, 80, 225):
        g.disc(a, 4, 18, 18, "#0b1430")
    g.box(0, 0, 22, 270, 92, 14, NAVY3)
    g.box(0, 0, 36, 190, 92, 112, WHITE3)
    g.left(92, 0, 190, 62, 80, BLUE)
    g.left(92, 0, 190, 86, 92, CYAN)
    g.box(198, 4, 36, 66, 84, 78, BLUE3)
    g.right(264, 12, 80, 72, 106, "#d9f3ff")
    g.left(88, 214, 252, 72, 104, "#d9f3ff")
    g.right(264, 10, 26, 44, 56, GOLD)
    g.right(264, 66, 82, 44, 56, GOLD)
    for a in (45, 82, 228):
        g.disc(a, 93, 18, 19, "#0b1430"); g.disc(a, 94, 18, 9, "#c9d8f5")
    return g.svg()


def kontainer():
    g = Iso()
    def one(a, b, z, c, rib):
        g.box(a, b, z, 230, 90, 86, c)
        for i in range(14):
            g.left(b + 90, a + 10 + i * 15.6, a + 16 + i * 15.6, z + 8, z + 78, rib)
        for i in (1, 2, 3):
            g.right(a + 230, b + i * 22.5 - 1, b + i * 22.5 + 2, z + 6, z + 80, "#ffffffaa")
    one(0, 0, 0, BLUE3, "#0b4fc4")
    one(0, 0, 90, CYAN3, "#1f97d6")
    one(26, 0, 180, WHITE3, "#b9d0f7")
    return g.svg()


def gudang():
    g = Iso()
    g.box(-15, -15, -8, 270, 210, 8, ("#cfe0ff", "#9dbcf0", "#7fa3e0"))
    g.box(0, 0, 0, 240, 170, 110, WHITE3)
    g.poly([(0, 170, 110), (240, 170, 110), (240, 85, 165), (0, 85, 165)], "#1f78ee")
    g.poly([(0, 0, 110), (240, 0, 110), (240, 85, 165), (0, 85, 165)], "#5fb4ff")
    g.poly([(240, 0, 110), (240, 170, 110), (240, 85, 165)], "#b9d0f7")
    g.right(240, 40, 130, 0, 82, NAVY)
    for i in range(5):
        g.right(240, 44, 126, 50 + i * 6, 53 + i * 6, "#3FC1FF")
    for a in (22, 92, 162):
        g.left(170, a, a + 48, 45, 80, "#3FC1FF"); g.left(170, a + 22, a + 26, 45, 80, "#fff")
    g.box(262, 60, 0, 44, 44, 38, KRAFT3)
    g.box(262, 112, 0, 34, 34, 28, KRAFT3)
    return g.svg()


def kardus():
    """Kardus terbuka berisi barang."""
    g = Iso()
    g.poly([(0, 0, 130), (170, 0, 130), (170, 170, 130), (0, 170, 130)], "#7a4f1e")
    g.poly([(0, 0, 130), (170, 0, 130), (150, -60, 165), (20, -60, 165)], "#cf9850")
    g.poly([(0, 0, 130), (0, 170, 130), (-60, 150, 165), (-60, 20, 165)], "#c48c45")
    g.box(30, 30, 90, 60, 60, 110, BLUE3)
    g.box(100, 25, 90, 48, 60, 80, WHITE3)
    g.box(40, 100, 90, 90, 45, 62, CYAN3)
    g.poly([(0, 170, 0), (170, 170, 0), (170, 170, 130), (0, 170, 130)], "#D9A35B")
    g.poly([(170, 0, 0), (170, 170, 0), (170, 170, 130), (170, 0, 130)], "#B98140")
    g.left(170, 72, 98, 0, 130, BLUE)
    g.poly([(0, 170, 130), (170, 170, 130), (155, 225, 95), (15, 225, 95)], "#EBC17F")
    g.poly([(170, 0, 130), (170, 170, 130), (225, 155, 95), (225, 15, 95)], "#d6a765")
    return g.svg()


def timbangan():
    g = Iso()
    g.box(0, 0, 0, 220, 190, 26, NAVY3)
    g.box(12, 12, 26, 196, 166, 10, WHITE3)
    g.left(190, 70, 150, 4, 22, "#bff3ff")
    g.box(45, 35, 36, 125, 115, 100, KRAFT3)
    g.top(136, 96, 118, 35, 150, BLUE); g.left(150, 96, 118, 36, 136, BLUE)
    g.right(170, 60, 105, 60, 95, "#fff")
    return g.svg()


def palet():
    g = Iso()
    for b in (0, 75, 150):
        g.box(0, b, 0, 210, 20, 14, KRAFT3)
    g.box(0, 0, 14, 210, 170, 8, ("#e7bf82", "#c98f48", "#a87233"))
    cs = [KRAFT3, WHITE3, BLUE3, KRAFT3]
    n = 0
    for z in (22, 92):
        for a in (5, 107):
            for b in (4, 88):
                g.box(a, b, z, 96, 78, 68, cs[n % 4]); n += 1
    g.box(55, 40, 162, 96, 78, 60, CYAN3)
    return g.svg()


def uang():
    g = Iso()
    for i, c in enumerate([BLUE3, CYAN3, ("#d6f7e6", "#5fcf98", "#36a872")]):
        z, a, b = i * 46, (0, 12, -6)[i], (0, -8, 6)[i]
        g.box(a, b, z, 230, 112, 38, (c[0], "#eef4ff", "#cddcf6"))
        for k in range(5):
            g.left(b + 112, a, a + 230, z + 5 + k * 7, z + 6.5 + k * 7, "#a9c0e8")
            g.right(a + 230, b, b + 112, z + 5 + k * 7, z + 6.5 + k * 7, "#9ab3df")
        g.top(z + 38.2, a + 12, a + 218, b + 12, b + 100, c[1])
        g.top(z + 38.4, a + 92, a + 138, b, b + 112, "#fff")
        g.left(b + 112.3, a + 92, a + 138, z, z + 38, "#ffffff")
        g.disc(a + 45, b + 56, z + 38.6, 22, c[0], "top"); g.disc(a + 187, b + 56, z + 38.6, 22, c[0], "top")
    return g.svg()


def kalkulator():
    g = Iso()
    g.box(0, 0, 0, 170, 230, 26, NAVY3)
    g.top(26.3, 16, 154, 16, 66, "#bff3ff")
    for i in range(3):
        g.top(26.6, 100 + i * 17, 111 + i * 17, 28, 54, NAVY)
    for r in range(4):
        for c in range(4):
            col = BLUE3 if c == 3 else WHITE3
            if r == 3 and c == 3: col = GOLD3
            g.box(16 + c * 36, 80 + r * 36, 26, 28, 28, 9, col)
    return g.svg()


def derek():
    g = Iso()
    g.box(-20, -10, -14, 330, 130, 14, NAVY3)
    for a, b in ((20, 10), (20, 90), (110, 10), (110, 90)):
        g.box(a, b, 0, 14, 14, 210, BLUE3)
    g.box(-30, 20, 210, 340, 20, 18, CYAN3)
    g.box(-30, 72, 210, 340, 20, 18, CYAN3)
    g.box(20, 10, 228, 104, 94, 40, WHITE3)
    g.line([(230, 40, 210), (230, 40, 130)], "#0A1F5C", 4)
    g.line([(280, 80, 210), (280, 80, 130)], "#0A1F5C", 4)
    g.box(190, 26, 74, 120, 66, 56, GOLD3)
    for i in range(7):
        g.left(92, 198 + i * 16, 203 + i * 16, 80, 124, "#d8961a")
    g.box(170, 26, 0, 120, 66, 50, BLUE3)
    return g.svg()


def koper():
    b = '<rect x="85" y="105" width="230" height="240" rx="34" fill="{f}"/>'
    ribs = "".join(f'<rect x="{x}" y="125" width="10" height="200" rx="5" fill="#fff" opacity=".28"/>' for x in (118, 156, 234, 272))
    return wrap('<path d="M150 108V48a14 14 0 0 1 14-14h72a14 14 0 0 1 14 14v60" fill="none" stroke="#8fa9d8" stroke-width="15"/>'
                '<circle cx="130" cy="366" r="17" fill="#0b1430"/><circle cx="282" cy="366" r="17" fill="#0b1430"/>'
                + solid(b, "url(#oB)", "#083c9c", 20) + ribs +
                '<rect x="182" y="105" width="36" height="240" fill="#0A1F5C"/><rect x="172" y="205" width="56" height="40" rx="10" fill="url(#oG)"/>'
                '<g transform="rotate(14 318 150)"><rect x="288" y="130" width="70" height="98" rx="12" fill="#fff"/><circle cx="323" cy="147" r="7" fill="#0B5ED7"/>'
                '<rect x="300" y="166" width="46" height="9" rx="4" fill="#3FC1FF"/><rect x="300" y="184" width="46" height="9" rx="4" fill="#cfe0ff"/><rect x="300" y="202" width="30" height="9" rx="4" fill="#cfe0ff"/></g>')


def tas():
    a = '<path d="M70 130h200l22 220H48z" fill="{f}"/>'
    b = '<path d="M205 190h130l16 162H190z" fill="{f}"/>'
    return wrap('<path d="M120 150V96a50 50 0 0 1 100 0v54" fill="none" stroke="#0A1F5C" stroke-width="12"/>' + solid(a, "url(#oW)", "#9cbcf0", 14)
                + '<path d="M120 150V100a50 50 0 0 1 100 0v50" fill="none" stroke="#0B5ED7" stroke-width="12" stroke-linecap="round"/>'
                '<path d="M112 250c0-40 56-40 56 0 0-40 56-40 56 0 0 34-56 62-56 62s-56-28-56-62z" transform="translate(-22 -28)" fill="#3FC1FF"/>'
                + solid(b, "url(#oB)", "#083c9c", 14) +
                '<path d="M238 206v-26a32 32 0 0 1 64 0v26" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/><circle cx="270" cy="284" r="26" fill="url(#oG)"/>')


def dompet():
    b = '<rect x="45" y="130" width="300" height="215" rx="36" fill="{f}"/>'
    return wrap('<g transform="rotate(-9 200 120)"><rect x="90" y="52" width="210" height="130" rx="12" fill="#5fcf98"/><circle cx="195" cy="104" r="28" fill="#d6f7e6"/></g>'
                '<g transform="rotate(5 200 120)"><rect x="96" y="76" width="215" height="130" rx="12" fill="url(#oC)"/><circle cx="203" cy="116" r="26" fill="#fff"/></g>'
                + solid(b, "url(#oN)", DEEP, 18) + '<rect x="60" y="146" width="270" height="183" rx="26" fill="none" stroke="#6d8fe0" stroke-width="4" stroke-dasharray="12 10"/>'
                + solid('<rect x="245" y="200" width="125" height="76" rx="26" fill="{f}"/>', "url(#oB)", "#083c9c", 8) + '<circle cx="285" cy="238" r="16" fill="url(#oG)"/>')


def paspor():
    b = '<rect x="110" y="60" width="205" height="285" rx="22" fill="{f}"/>'
    return wrap('<g transform="rotate(-14 200 200)"><rect x="60" y="70" width="150" height="270" rx="14" fill="url(#oW)"/><rect x="60" y="70" width="150" height="52" rx="14" fill="#3FC1FF"/>'
                '<path d="M60 250h150" stroke="#9cbcf0" stroke-width="4" stroke-dasharray="8 8"/><rect x="76" y="146" width="70" height="12" rx="6" fill="#9cbcf0"/><rect x="76" y="172" width="100" height="12" rx="6" fill="#cfe0ff"/></g>'
                '<g transform="rotate(9 212 200)">' + solid(b, "url(#oN)", DEEP, 16) +
                '<circle cx="212" cy="180" r="56" fill="none" stroke="#FFC845" stroke-width="7"/><ellipse cx="212" cy="180" rx="24" ry="56" fill="none" stroke="#FFC845" stroke-width="5"/>'
                '<path d="M156 180h112M166 150h92M166 210h92" stroke="#FFC845" stroke-width="5"/><rect x="152" y="268" width="120" height="13" rx="6" fill="#FFC845"/><rect x="172" y="294" width="80" height="10" rx="5" fill="#FFC845" opacity=".7"/></g>')


def kalender():
    b = '<rect x="55" y="75" width="280" height="265" rx="34" fill="{f}"/>'
    cells = "".join(f'<rect x="{84+c*58}" y="{178+r*48}" width="42" height="34" rx="9" fill="{"#0B5ED7" if (r,c)==(1,2) else "#d3e3ff"}"/>' for r in range(3) for c in range(4))
    return wrap(solid(b, "url(#oW)", "#8fb2ec", 20) + '<path d="M55 150v-41a34 34 0 0 1 34-34h212a34 34 0 0 1 34 34v41z" fill="url(#oB)"/>'
                + "".join(f'<rect x="{x}" y="48" width="20" height="58" rx="10" fill="#0A1F5C"/>' for x in (115, 255)) + cells
                + '<circle cx="318" cy="318" r="48" fill="#083c9c" transform="translate(4 8)"/><circle cx="318" cy="318" r="48" fill="url(#oC)"/><path d="M296 318l16 17 29-33" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>')


def jam():
    t = "".join(f'<rect x="195" y="82" width="10" height="{24 if i%3==0 else 13}" rx="5" fill="#0A1F5C" transform="rotate({i*30} 200 200)"/>' for i in range(12))
    return wrap(solid('<circle cx="200" cy="200" r="158" fill="{f}"/>', "url(#oB)", "#083c9c", 22) + '<circle cx="200" cy="200" r="128" fill="url(#oW)"/>' + t +
                '<path d="M200 200V122" stroke="#0A1F5C" stroke-width="15" stroke-linecap="round"/><path d="M200 200l58 34" stroke="#0B5ED7" stroke-width="12" stroke-linecap="round"/><circle cx="200" cy="200" r="15" fill="url(#oG)"/>')


def perisai():
    b = '<path d="M200 30l140 48v110c0 92-62 150-140 180C122 338 60 280 60 188V78z" fill="{f}"/>'
    return wrap(solid(b, "url(#oB)", "#083c9c", 20) + '<path d="M200 66l106 36v88c0 70-46 116-106 142z" fill="#fff" opacity=".16"/>'
                '<path d="M132 200l48 50 92-102" fill="none" stroke="#083c9c" stroke-width="34" stroke-linecap="round" stroke-linejoin="round" transform="translate(4 9)"/>'
                '<path d="M132 200l48 50 92-102" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>')


def lup():
    return wrap('<g transform="translate(-6 0)"><path d="M262 262l88 88" stroke="#061440" stroke-width="46" stroke-linecap="round" transform="translate(6 14)"/><path d="M262 262l88 88" stroke="#FFC845" stroke-width="46" stroke-linecap="round"/>'
                + ext('<circle cx="170" cy="170" r="122" fill="none" stroke="{f}" stroke-width="34"/>', "#083c9c", 18) +
                '<circle cx="170" cy="170" r="122" fill="#d9f3ff" fill-opacity=".9" stroke="url(#oB)" stroke-width="34"/>'
                '<rect x="112" y="132" width="116" height="92" rx="10" fill="#D9A35B"/><rect x="112" y="132" width="116" height="20" rx="8" fill="#EBC17F"/><rect x="158" y="132" width="24" height="92" fill="#0B5ED7"/>'
                '<path d="M88 150a86 86 0 0 1 52-58" stroke="#fff" stroke-width="13" stroke-linecap="round" fill="none"/></g>')


def dokumen():
    b = '<rect x="75" y="58" width="245" height="295" rx="26" fill="{f}"/>'
    rows = "".join(f'<rect x="126" y="{142+i*62}" width="38" height="38" rx="10" fill="#0B5ED7"/><path d="M135 {161+i*62}l8 9 14-17" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<rect x="180" y="{147+i*62}" width="{94-i*14}" height="11" rx="5" fill="#9cbcf0"/><rect x="180" y="{166+i*62}" width="{60+i*8}" height="9" rx="4" fill="#d3e3ff"/>' for i in range(3))
    return wrap(solid(b, "url(#oN)", DEEP, 18) + '<rect x="98" y="92" width="200" height="240" rx="12" fill="#fff"/><rect x="142" y="38" width="112" height="56" rx="18" fill="url(#oG)"/><circle cx="198" cy="58" r="9" fill="#0A1F5C"/>' + rows)


def pin():
    b = '<path d="M200 30c-68 0-116 50-116 114 0 84 116 186 116 186s116-102 116-186c0-64-48-114-116-114z" fill="{f}"/>'
    return wrap('<ellipse cx="200" cy="348" rx="130" ry="34" fill="#3FC1FF" opacity=".35"/><ellipse cx="200" cy="348" rx="78" ry="20" fill="#3FC1FF" opacity=".6"/>'
                + solid(b, "url(#oB)", "#083c9c", 16) + '<circle cx="200" cy="142" r="56" fill="#fff"/><path d="M172 126l28-15 28 15v32l-28 15-28-15z" fill="#D9A35B"/><path d="M172 126l28 15 28-15-28-15z" fill="#EBC17F"/><path d="M200 141v32" stroke="#B98140" stroke-width="4"/>')


def headset():
    return wrap('<path d="M72 230v-34a128 128 0 0 1 256 0v34" fill="none" stroke="#083c9c" stroke-width="34" transform="translate(6 12)"/><path d="M72 230v-34a128 128 0 0 1 256 0v34" fill="none" stroke="url(#oB)" stroke-width="34"/>'
                '<path d="M322 290c0 50-40 66-96 66" fill="none" stroke="#0A1F5C" stroke-width="15" stroke-linecap="round"/>'
                + solid('<rect x="40" y="200" width="70" height="116" rx="32" fill="{f}"/><rect x="290" y="200" width="70" height="116" rx="32" fill="{f}"/>', "url(#oW)", "#8fb2ec", 14)
                + solid('<rect x="182" y="334" width="62" height="36" rx="18" fill="{f}"/>', "url(#oG)", "#b97a0d", 7)
                + '<path d="M146 182h108a22 22 0 0 1 22 22v44a22 22 0 0 1-22 22h-46l-30 26v-26h-32a22 22 0 0 1-22-22v-44a22 22 0 0 1 22-22z" fill="url(#oC)"/><circle cx="164" cy="227" r="10" fill="#fff"/><circle cx="200" cy="227" r="10" fill="#fff"/><circle cx="236" cy="227" r="10" fill="#fff"/>')


def bola():
    return wrap('<path d="M330 90a175 175 0 0 1-210 252" fill="none" stroke="#FFC845" stroke-width="15" stroke-linecap="round"/><rect x="186" y="352" width="28" height="22" fill="#d8961a"/><rect x="120" y="368" width="160" height="22" rx="11" fill="url(#oG)"/>'
                '<circle cx="195" cy="185" r="148" fill="url(#oS)"/><g fill="#d9f3ff"><path d="M95 110c30-40 70-50 92-40s-6 40-30 44-14 34-40 36-44-10-22-40z"/><path d="M212 130c34-18 92-10 104 24s-16 74-40 92-34-20-26-44-58-46-38-72z"/><path d="M110 208c24-8 56 8 58 34s-18 52-32 56-48-78-26-90z"/><path d="M224 288c16-8 34-2 28 10s-46 6-28-10z"/></g>'
                '<g fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="4"><ellipse cx="195" cy="185" rx="62" ry="148"/><path d="M47 185h296M68 112h254M68 258h254"/></g>')


def qris():
    """HP dengan layar bayar (pola kotak hiasan, bukan QR asli, tanpa logo pihak lain)."""
    b = '<rect x="105" y="22" width="190" height="350" rx="36" fill="{f}"/>'
    import random
    r = random.Random(4)
    dots = "".join(f'<rect x="{138+c*12.5:.1f}" y="{118+q*12.5:.1f}" width="11" height="11" rx="2.5" fill="#0A1F5C"/>' for q in range(10) for c in range(10)
                   if not ((q < 4 and (c < 4 or c > 5)) or (q > 5 and c < 4)) and r.random() < .5)
    eyes = "".join(f'<rect x="{x}" y="{y}" width="30" height="30" rx="7" fill="none" stroke="#0B5ED7" stroke-width="8"/><rect x="{x+10}" y="{y+10}" width="10" height="10" rx="2" fill="#0B5ED7"/>' for x, y in ((142, 122), (229, 122), (142, 209)))
    return wrap('<g transform="rotate(7 200 200)">' + solid(b, "#0b1430", "#050a1c", 18) + '<rect x="117" y="36" width="166" height="322" rx="26" fill="url(#oW)"/><rect x="172" y="46" width="56" height="12" rx="6" fill="#0b1430"/>'
                '<rect x="140" y="78" width="78" height="14" rx="7" fill="#9cbcf0"/>' + dots + eyes +
                '<rect x="138" y="278" width="124" height="42" rx="21" fill="url(#oB)"/><path d="M186 299l10 10 18-20" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def lakban():
    return wrap('<path d="M240 300h140v44H225z" fill="#1f78ee"/><path d="M380 300l-10 11 10 11-10 11 10 11z" fill="#0b4fc4"/>'
                + ext('<circle cx="180" cy="195" r="150" fill="{f}"/>', "#083c9c", 40, .9) + '<circle cx="180" cy="195" r="150" fill="url(#oB)"/><circle cx="180" cy="195" r="120" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="4"/>'
                '<circle cx="180" cy="195" r="86" fill="#D9A35B"/><circle cx="180" cy="195" r="70" fill="#7a4f1e"/><path d="M118 226a70 70 0 0 0 130-12 90 90 0 0 1-130 12z" fill="#EBC17F"/>')


def surat():
    b = '<rect x="45" y="110" width="310" height="215" rx="28" fill="{f}"/>'
    return wrap(solid(b, "url(#oW)", "#8fb2ec", 18) + '<path d="M55 128l132 108a22 22 0 0 0 28 0l130-108" fill="none" stroke="#3FC1FF" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
                '<path d="M60 308l92-86M340 308l-92-86" stroke="#b9d0f7" stroke-width="9" stroke-linecap="round"/>'
                + solid('<circle cx="338" cy="112" r="42" fill="{f}"/>', "url(#oG)", "#b97a0d", 8) + '<path d="M338 90v26M338 130v3" stroke="#0A1F5C" stroke-width="11" stroke-linecap="round"/>')


OBJEK = {f.__name__: f for f in (truk, kontainer, gudang, kardus, timbangan, palet, uang, kalkulator, derek, koper, tas, dompet, paspor,
                                 kalender, jam, perisai, lup, dokumen, pin, headset, bola, qris, lakban, surat)}

# Objek per topik ("box","plane","ship","coin","phone" = objek lama di render.py)
KELOMPOK = {
    "cargo/ekspedisi": ["truk", "kontainer", "gudang", "derek", "palet", "box", "plane", "ship", "bola", "pin"],
    "packing/barang": ["kardus", "timbangan", "lakban", "lup", "dokumen", "box"],
    "jastip": ["tas", "koper", "kardus", "pin", "bola", "plane", "surat"],
    "tukar uang": ["uang", "dompet", "paspor", "kalkulator", "koper", "coin"],
    "alipay/wechat pay": ["qris", "dompet", "kalkulator", "tas", "coin", "uang"],
    "faq/kepercayaan": ["perisai", "headset", "jam", "kalender", "dokumen", "lup", "surat", "phone"],
}
SEMUA = sorted({o for v in KELOMPOK.values() for o in v})
