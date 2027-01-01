"""Gambar posting Beryl Holidays. Tiap spec dirender 2 ukuran: 1080x1350 (IG, Threads, Facebook) dan 1080x1920 (TikTok).

Dipakai lewat buat.py. Langsung: python3 -I beryl/render.py spec.json keluaran.jpg   -> keluaran.jpg + keluaran-tt.jpg
spec: {"layout", "warna": "tua|mint|pasir", "foto": ["id", ...] dari foto.csv, "label", "judul", "isi": [...], "ajakan"}
Layout dan jumlah foto/isi: lihat LAYOUT di bawah. isi boleh "teks" atau "judul|keterangan".
"""
import base64, csv, html, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WA, WA_LINK, IG, WEB = "0851-6666-6651", "https://wa.me/6285166666651", "@berylholidays", "berylholidays.com"
TUA, HIJAU, TERANG, AQUA, MINT, KUNING, KARANG, TINTA, PASIR = "#0a3f3c", "#11665e", "#1c8a7d", "#7fd3c4", "#cdefe7", "#ffd36b", "#f2644b", "#0b2f2d", "#f7f0e3"
# layout: (jumlah foto, isi minimal, isi maksimal, maks huruf judul, maks huruf tiap isi)
LAYOUT = {
    "poster": (1, 0, 1, 48, 120), "jendela": (1, 0, 1, 44, 120), "permata": (1, 0, 1, 44, 110), "mozaik": (3, 0, 1, 44, 110),
    "daftar": (1, 3, 4, 44, 64), "nomor": (1, 3, 5, 44, 60), "koper": (0, 4, 6, 40, 40), "tiket": (1, 3, 3, 40, 46),
    "rute": (3, 3, 3, 44, 70), "pilih": (2, 2, 2, 44, 28), "kuis": (1, 3, 3, 70, 32), "salahbenar": (0, 3, 3, 44, 90), "ucapan": (0, 1, 1, 48, 160),
}
TEMA = {"tua": dict(bg=TUA, fg="#fff", sub=MINT, ac=KUNING, kartu="#0f4f4b", logo="putih"),
        "mint": dict(bg="#dff5ef", fg=TUA, sub="#24534f", ac=KARANG, kartu="#fff", logo="warna"),
        "pasir": dict(bg=PASIR, fg=TUA, sub="#4a4f45", ac=HIJAU, kartu="#fff", logo="warna")}

with open(os.path.join(HERE, "foto.csv"), encoding="utf-8") as _f:
    FOTO = {r["id"]: r for r in csv.DictReader(_f)}
e = lambda s: html.escape(str(s or ""))


def data(path, mime):
    with open(os.path.join(HERE, path), "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode()


LOGO = {k: data(f"aset/logo-horizontal-{k}.svg", "image/svg+xml") for k in ("putih", "warna")}
IKON = data("aset/ikon-warna.svg", "image/svg+xml")
FONT = (f"@font-face{{font-family:Marcellus;src:url({data('aset/marcellus.woff2', 'font/woff2')})}}"
        f"@font-face{{font-family:Figtree;src:url({data('aset/figtree.woff2', 'font/woff2')});font-weight:300 900}}")
WA_IKON = ('<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8 0-1.4.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 '
           '.6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>')
CSS = FONT + """
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:var(--h);overflow:hidden}
.c{position:relative;width:1080px;height:var(--h);background:var(--bg);color:var(--fg);font-family:Figtree;display:flex;flex-direction:column;overflow:hidden}
h1{font:400 104px/1.04 Marcellus;letter-spacing:-1px;text-wrap:balance}
.label{font-weight:700;font-size:30px;color:var(--ac)}
.sub{font-size:39px;line-height:1.36;color:var(--sub);font-weight:500}
.ft{display:flex;align-items:center;justify-content:space-between;padding:0 70px;height:138px;flex:none;margin-top:auto;position:relative;z-index:5}
.ft img{height:62px}.ft .wa{display:flex;align-items:center;gap:14px;font-weight:700;font-size:35px;white-space:nowrap}.ft svg{width:44px;color:#25a862}
.tt .ft{margin-bottom:300px}.tt.c{padding-top:110px}
.f{position:relative;overflow:hidden;flex:none}.f>img{width:100%;height:100%;object-fit:cover;display:block}
.kr{position:absolute;right:16px;bottom:12px;font-size:17px;font-weight:500;color:#fff;background:#0007;padding:4px 10px;border-radius:6px;white-space:nowrap}
.isi{padding:0 70px;display:flex;flex-direction:column;gap:26px;flex:1;min-height:0;justify-content:center}
.aj{display:inline-block;align-self:flex-start;background:var(--ac);color:var(--acfg);font-weight:700;font-size:34px;padding:18px 32px;border-radius:12px}
ol,ul{list-style:none;display:flex;flex-direction:column}li b{font-weight:700}li span{display:block;color:var(--sub);font-weight:500}
"""


def foto(i, style="", kredit=True):
    r = FOTO[i]
    k = f'<div class="kr">Foto: {e(r["fotografer"][:28])}, CC BY 2.0</div>' if kredit else ""
    return f'<div class="f" style="{style}"><img src="{data("foto/" + i + ".jpg", "image/jpeg")}">{k}</div>'


def pecah(x):
    a, _, b = str(x).partition("|")
    return f"<b>{e(a)}</b>" + (f"<span>{e(b)}</span>" if b else "")


def kepala(s, size=None):
    h = f' style="font-size:{size}px"' if size else ""
    return (f'<div class="label">{e(s["label"])}</div>' if s.get("label") else "") + f'<h1 class="fit"{h}>{e(s["judul"])}</h1>'


def sub(s):
    return f'<p class="sub">{e(s["isi"][0])}</p>' if s.get("isi") else ""


def ajakan(s):
    return f'<div class="aj">{e(s["ajakan"])}</div>' if s.get("ajakan") else ""


def badan(s, tt):
    L, F, I = s["layout"], s.get("foto", []), s.get("isi", [])
    t = lambda a, b: b if tt else a
    if L == "poster":
        return (f'<div style="position:absolute;inset:0 0 auto 0;height:{t(800, 1040)}px">{foto(F[0], "height:100%", False)}'
                f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 62%,var(--bg) 99%)"></div></div>'
                f'<div class="kr" style="top:{t(24, 130)}px;bottom:auto">Foto: {e(FOTO[F[0]]["fotografer"][:28])}, CC BY 2.0</div>'
                f'<div class="isi" style="justify-content:flex-end;padding-bottom:20px;position:relative">{kepala(s, 100)}{sub(s)}{ajakan(s)}</div>')
    if L == "jendela":
        return (f'<div style="padding:{t(64, 20)}px 70px 0">{foto(F[0], f"height:{t(640, 760)}px;border-radius:470px 470px 20px 20px")}</div>'
                f'<div class="isi" style="text-align:center;align-items:center">{kepala(s)}{sub(s)}{ajakan(s).replace("class=", "style=align-self:center class=")}</div>')
    if L == "permata":
        return (f'<div style="height:{t(700, 820)}px;position:relative;flex:none"><div style="position:absolute;left:60px;right:-120px;top:{t(-60, 0)}px;height:{t(740, 800)}px;'
                f'clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%)">{foto(F[0], "height:100%", False)}</div>'
                f'<div style="position:absolute;left:0;top:{t(430, 520)}px;width:250px;height:280px;background:var(--ac);clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);opacity:.92"></div>'
                f'<div class="kr" style="bottom:0">Foto: {e(FOTO[F[0]]["fotografer"][:28])}, CC BY 2.0</div></div>'
                f'<div class="isi">{kepala(s)}{sub(s)}{ajakan(s)}</div>')
    if L == "mozaik":
        H = t(700, 860)
        return (f'<div style="display:grid;grid-template-columns:3fr 2fr;grid-template-rows:1fr 1fr;gap:12px;height:{H}px;flex:none">{foto(F[0], "grid-row:1/3;height:" + str(H) + "px")}'
                f'{foto(F[1], "min-height:0")}{foto(F[2], "min-height:0")}</div><div class="isi">{kepala(s)}{sub(s)}{ajakan(s)}</div>')
    if L == "daftar":
        li = "".join(f'<li style="padding:{t(17, 24)}px 0;border-top:2px solid color-mix(in srgb,var(--fg) 20%,transparent);font-size:37px;line-height:1.3">{pecah(x)}</li>' for x in I)
        return f'{foto(F[0], f"height:{t(430, 560)}px")}<div class="isi" style="gap:20px">{kepala(s, 80)}<ol>{li}</ol></div>'
    if L == "nomor":
        li = "".join(f'<li style="display:flex;gap:30px;align-items:center;font-size:46px;line-height:1.26"><i style="font:400 104px/1 Marcellus;color:var(--ac);width:80px;flex:none;text-align:center">{n}</i><div>{pecah(x)}</div></li>' for n, x in enumerate(I, 1))
        return (f'<div style="display:flex;gap:40px;padding:{t(64, 20)}px 70px 0;align-items:center"><div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:18px">{kepala(s, 84)}</div>'
                f'{foto(F[0], "width:330px;height:380px;border-radius:20px")}</div><div class="isi"><ol style="gap:{t(26, 40)}px">{li}</ol></div>')
    if L == "koper":
        li = "".join(f'<li style="display:flex;gap:24px;align-items:center;font-size:40px;font-weight:600;padding:{t(20, 30)}px 0"><svg width="52" viewBox="0 0 24 24" style="flex:none"><rect x="1.5" y="1.5" width="21" height="21" rx="6" fill="none" stroke="{HIJAU}" stroke-width="2"/><path d="M6.5 12.5l4 4 7.5-9" fill="none" stroke="{KARANG}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><div>{pecah(x)}</div></li>' for x in I)
        return (f'<div class="isi" style="gap:34px">{kepala(s)}<div style="position:relative;margin-top:70px;background:#fff;color:{TUA};--sub:#24534f;border-radius:40px;padding:34px 54px;box-shadow:0 24px 50px #0a3f3c33">'
                f'<div style="position:absolute;left:50%;top:-62px;width:300px;height:64px;margin-left:-150px;border:18px solid {TERANG};border-bottom:0;border-radius:30px 30px 0 0"></div><ul>{li}</ul></div>{ajakan(s)}</div>')
    if L == "tiket":
        k = "".join(f'<div><div style="font-size:25px;color:#50706c;font-weight:600">{e(x.partition("|")[0])}</div><div style="font-size:37px;font-weight:700;line-height:1.2">{e(x.partition("|")[2])}</div></div>' for x in I)
        return (f'<div class="isi"><div style="background:#fff;color:{TUA};border-radius:34px;overflow:hidden;box-shadow:0 30px 60px #0005">{foto(F[0], f"height:{t(480, 620)}px")}'
                f'<div style="padding:40px 50px 34px;--ac:{KARANG}">{kepala(s, 92)}</div>'
                f'<div style="position:relative;border-top:5px dashed #0a3f3c44;margin:0 50px"><i style="position:absolute;left:-78px;top:-30px;width:56px;height:56px;border-radius:50%;background:var(--bg)"></i><i style="position:absolute;right:-78px;top:-30px;width:56px;height:56px;border-radius:50%;background:var(--bg)"></i></div>'
                f'<div style="padding:34px 50px 44px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{k}</div></div>{ajakan(s)}</div>')
    if L == "rute":
        li = "".join(f'<li style="display:flex;gap:36px;align-items:center;font-size:38px;line-height:1.28">{foto(f, f"width:{t(215, 270)}px;height:{t(215, 270)}px;border-radius:50%;border:8px solid var(--ac)", False)}<div>{pecah(x)}</div></li>' for f, x in zip(F, I))
        kr = ", ".join(dict.fromkeys(FOTO[f]["fotografer"][:22] for f in F))
        return (f'<div class="isi" style="gap:40px;padding-top:50px">{kepala(s, 88)}<ol style="gap:{t(28, 44)}px;position:relative">{li}</ol><div style="font-size:18px;color:var(--sub)">Foto: {e(kr)}, CC BY 2.0</div></div>')
    if L == "pilih":
        b = lambda f, h, x: f'<div style="position:relative;flex:1;min-height:0">{foto(f, "height:100%")}<div style="position:absolute;left:36px;bottom:36px;background:#fff;color:{TUA};border-radius:14px;padding:12px 28px 14px;font-size:42px;font-weight:700"><span style="color:{KARANG};font-weight:800">{h}</span>&nbsp; {e(x)}</div></div>'
        return (f'<div style="padding:{t(50, 20)}px 70px 40px;display:flex;flex-direction:column;gap:14px;flex:none">{kepala(s, 84)}</div>'
                f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:12px">{b(F[0], "A", I[0])}{b(F[1], "B", I[1])}</div>')
    if L == "kuis":
        li = "".join(f'<li style="background:var(--kartu);border-radius:16px;padding:20px 30px;font-size:40px;font-weight:600;display:flex;gap:26px"><i style="font-style:normal;color:var(--ac);font-weight:800">{"ABC"[n]}</i>{e(x)}</li>' for n, x in enumerate(I))
        return f'{foto(F[0], f"height:{t(540, 700)}px")}<div class="isi">{kepala(s, 72)}<ol style="gap:16px">{li}</ol></div>'
    if L == "salahbenar":
        li = "".join(f'<li style="background:var(--kartu);border-radius:22px;padding:28px 34px;font-size:36px;line-height:1.3"><div style="color:{KARANG if s["warna"] != "tua" else "#ff9d8a"};font-weight:600;text-decoration:line-through;text-decoration-thickness:3px">{e(x.partition("|")[0])}</div><div style="font-weight:700;margin-top:10px">{e(x.partition("|")[2])}</div></li>' for x in I)
        return f'<div class="isi" style="gap:40px">{kepala(s, 92)}<ol style="gap:{t(24, 38)}px">{li}</ol>{ajakan(s)}</div>'
    if L == "ucapan":
        return (f'<div class="isi" style="text-align:center;align-items:center;gap:44px"><img src="{IKON}" style="width:{t(330, 380)}px">{kepala(s, 120)}{sub(s)}</div>')
    raise KeyError(L)


FIT = """<script>document.fonts.ready.then(()=>{const H=document.querySelector('.c');
document.querySelectorAll('h1.fit').forEach(x=>{let f=parseFloat(getComputedStyle(x).fontSize);const M=f*1.04*3.1;
while((x.scrollWidth>x.clientWidth+1||x.offsetHeight>M)&&f>44){f-=2;x.style.fontSize=f+'px'}});
let n=0;document.querySelectorAll('.isi').forEach(x=>{while(x.scrollHeight>x.clientHeight+2&&n<45){n++;
x.querySelectorAll('h1,li,.sub,.aj').forEach(y=>y.style.fontSize=parseFloat(getComputedStyle(y).fontSize)*.985+'px')}
if(x.scrollHeight>x.clientHeight+2)document.title='PENUH'});if(!document.title)document.title='OK'})</script>"""


def periksa(s):
    """Daftar kesalahan spec (kosong = boleh dirender)."""
    if s.get("layout") not in LAYOUT:
        return [f"layout harus salah satu dari {', '.join(LAYOUT)}"]
    nf, a, b, mj, mi = LAYOUT[s["layout"]]
    F, I, salah = s.get("foto", []), s.get("isi", []), []
    if s.get("warna") not in TEMA: salah.append("warna harus tua, mint, atau pasir")
    if len(F) != nf: salah.append(f"{s['layout']} perlu {nf} foto")
    salah += [f"foto {f} tidak ada di foto.csv" for f in F if f not in FOTO]
    if not a <= len(I) <= b: salah.append(f"{s['layout']} perlu {a}-{b} isi")
    if not s.get("judul") or len(s["judul"]) > mj: salah.append(f"judul wajib, maks {mj} huruf")
    salah += [f"isi maks {mi} huruf: {x!r}" for x in I if len(x) > mi]
    if len(s.get("label", "")) > 40: salah.append("label maks 40 huruf")
    if len(s.get("ajakan", "")) > 34: salah.append("ajakan maks 34 huruf")
    if s["layout"] in ("tiket", "salahbenar"): salah += [f"isi perlu tanda | : {x!r}" for x in I if "|" not in x]
    return salah


def halaman(s, tt):
    T = TEMA[s["warna"]]
    v = f'--h:{1920 if tt else 1350}px;--bg:{T["bg"]};--fg:{T["fg"]};--sub:{T["sub"]};--ac:{T["ac"]};--acfg:{TUA if s["warna"] == "tua" else "#fff"};--kartu:{T["kartu"]}'
    ft = f'<div class="ft"><img src="{LOGO[T["logo"]]}"><div class="wa">{WA_IKON}{WA}</div></div>'
    return f'<!doctype html><html style="{v}"><head><meta charset="utf-8"><title></title><style>{CSS}</style></head><body><div class="c{" tt" if tt else ""}">{badan(s, tt)}{ft}</div>{FIT}</body></html>'


def chrome(doc, out, w, h):
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "a.html")
        with open(p, "w", encoding="utf-8") as f:
            f.write(doc)
        # Tinggi jendela dilebihkan supaya bagian bawah tidak terpotong oleh Chrome, lalu dipotong tepat.
        cmd = [os.environ.get("CHROME", "google-chrome"), "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=4000",
               f"--window-size={w},{h + 200}", f"--screenshot={d}/a.png", "--dump-dom", "file://" + p]
        dom = subprocess.run(cmd, check=True, capture_output=True, timeout=120, text=True).stdout
        if not os.path.exists(f"{d}/a.png"):
            subprocess.run([c for c in cmd if c != "--dump-dom"], check=True, capture_output=True, timeout=120)
        im = Image.open(f"{d}/a.png").convert("RGB").crop((0, 0, w, h))
        im.save(out, quality=93, subsampling=0)
    return "<title>PENUH" not in dom


def render(s, out):
    salah = periksa(s)
    if salah:
        raise ValueError("; ".join(salah))
    for tt, p in ((False, out), (True, out[:-4] + "-tt.jpg")):
        if not chrome(halaman(s, tt), p, 1080, 1920 if tt else 1350):
            raise ValueError(f"teks terlalu panjang untuk layout {s['layout']}, pendekkan")


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        render(json.load(f), sys.argv[2])
