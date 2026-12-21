"""Render Trust Cargo feed images (1080x1350) with HTML/CSS + headless Chrome.

Usage: python3 -I render.py <style: pagi|siang|malam> spec.json out.png
spec: {"tag": "...", "title": "...", "highlight": "...", "points": ["..."] (maks 3), "cta": "...",
       "icon": "plane|ship|money|bag" (opsional)}
Slot: pagi = 08.00 (edukasi/tips), siang = 12.00 (promo layanan), malam = 19.00 (kepercayaan/FAQ/testimoni)
"""
import base64, html, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = json.load(open(os.path.join(HERE, "brand.json")))
FONT = os.path.join(HERE, "assets/fonts/Montserrat.ttf")
LOGO = base64.b64encode(open(os.path.join(HERE, "assets/logo-transparan.png"), "rb").read()).decode()
LOGO_W = base64.b64encode(open(os.path.join(HERE, "assets/logo-transparan-putih.png"), "rb").read()).decode()
WA, IG = BRAND["whatsapp"]["nomor"], BRAND["ig"]
NAVY, BLUE, CYAN, SKY = "#0A1F5C", "#0B5ED7", "#3FC1FF", "#EAF3FF"

ICONS = {
    "plane": "M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z",
    "ship": "M20 21c-1.39 0-2.78-.47-4-1.32-2.44 1.71-5.56 1.71-8 0C6.78 20.53 5.39 21 4 21H2v2h2c1.38 0 2.74-.35 4-.99 2.52 1.29 5.48 1.29 8 0 1.26.65 2.62.99 4 .99h2v-2h-2zM3.95 19H4c1.6 0 3.02-.88 4-2 .98 1.12 2.4 2 4 2s3.02-.88 4-2c.98 1.12 2.4 2 4 2h.05l1.89-6.68c.08-.26.06-.54-.06-.78s-.34-.42-.6-.5L20 10.62V6c0-1.1-.9-2-2-2h-3V1H9v3H6c-1.1 0-2 .9-2 2v4.62l-1.29.42c-.26.08-.48.26-.6.5s-.15.52-.06.78L3.95 19zM6 6h12v3.97L12 8 6 9.97V6z",
    "money": "M11.8 10.9c-2.27-.59-3-1.2-3-2.15 0-1.09 1.01-1.85 2.7-1.85 1.78 0 2.44.85 2.5 2.1h2.21c-.07-1.72-1.12-3.3-3.21-3.81V3h-3v2.16c-1.94.42-3.5 1.68-3.5 3.61 0 2.31 1.91 3.46 4.7 4.13 2.5.6 3 1.48 3 2.41 0 .69-.49 1.79-2.7 1.79-2.06 0-2.87-.92-2.98-2.1h-2.2c.12 2.19 1.76 3.42 3.68 3.83V21h3v-2.15c1.95-.37 3.5-1.5 3.5-3.55 0-2.84-2.43-3.81-4.7-4.4z",
    "bag": "M18 6h-2c0-2.21-1.79-4-4-4S8 3.79 8 6H6c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2zm-6-2c1.1 0 2 .9 2 2h-4c0-1.1.9-2 2-2zm6 16H6V8h2v2c0 .55.45 1 1 1s1-.45 1-1V8h4v2c0 .55.45 1 1 1s1-.45 1-1V8h2v12z",
}
WA_ICON = ('<svg width="40" height="40" viewBox="0 0 24 24"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 '
           '14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8 0-1.4.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 '
           '.6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>')

BASE_CSS = f"""
@font-face{{font-family:M;src:url('file://{FONT}');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;font-family:M,sans-serif}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden}}
svg{{display:block}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:150px;background:#fff;display:flex;align-items:center;padding:0 50px;gap:30px;
 border-top:8px solid {BLUE}}}
.ft .flg{{width:300px;height:96px;background:url(data:image/png;base64,{LOGO}) left center/contain no-repeat}}
.ft .wa{{margin-left:auto;display:flex;align-items:center;gap:18px}}
.ft .wi{{width:70px;height:70px;border-radius:50%;background:#25D366;display:grid;place-items:center}}
.ft .l{{font-size:22px;font-weight:700;color:#5b6b85}} .ft .n{{font-size:40px;font-weight:900;color:{NAVY};white-space:nowrap}}
"""


def esc(s):
    return html.escape(s or "")


def icon(name, size, color):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="{color}" d="{ICONS.get(name, ICONS["plane"])}"/></svg>'


def footer():
    return (f'<div class="ft"><div class="flg"></div><div class="wa"><div class="wi">{WA_ICON}</div>'
            f'<div><div class="l">Chat WhatsApp · {esc(IG)}</div><div class="n">{esc(WA)}</div></div></div></div>')


def waves(color, op):
    return (f'<svg style="position:absolute;left:0;top:0" width="1080" height="1350"><g fill="none" stroke="{color}" opacity="{op}" stroke-linecap="round">'
            '<path d="M-60 430 C 260 300, 620 520, 1140 330" stroke-width="26"/><path d="M-60 500 C 300 380, 640 600, 1140 420" stroke-width="10"/>'
            '</g></svg>')


def pagi(s):
    """Edukasi/tips: latar terang, poin bernomor."""
    pts = "".join(f'<div class="pt"><b>{i+1}</b><span>{esc(p)}</span></div>' for i, p in enumerate(s.get("points", [])))
    return f"""<style>
.c{{background:linear-gradient(180deg,{SKY} 0,#fff 70%)}}
.arc{{position:absolute;right:-260px;top:-260px;width:760px;height:760px;border-radius:50%;border:60px solid {BLUE};opacity:.12}}
.arc2{{position:absolute;right:-120px;top:-120px;width:480px;height:480px;border-radius:50%;background:{BLUE};opacity:.9}}
.bi{{position:absolute;right:60px;top:60px;width:300px;height:300px;display:grid;place-items:center}}
.tag{{position:absolute;left:70px;top:80px;background:{NAVY};color:#fff;font-weight:800;font-size:26px;letter-spacing:4px;padding:14px 28px;border-radius:40px;text-transform:uppercase}}
h1{{position:absolute;left:70px;right:70px;top:400px;color:{NAVY};font-weight:900;font-size:76px;line-height:1.05}}
h1 em{{font-style:normal;color:{BLUE};display:block}}
.pts{{position:absolute;left:70px;right:70px;bottom:270px;display:flex;flex-direction:column;gap:20px}}
.pt{{display:flex;align-items:center;gap:26px;background:#fff;border-radius:28px;padding:22px 30px;box-shadow:0 12px 30px rgba(10,31,92,.10);border-left:10px solid {CYAN}}}
.pt b{{flex:none;width:64px;height:64px;border-radius:50%;background:{BLUE};color:#fff;font-size:34px;font-weight:900;display:grid;place-items:center}}
.pt span{{color:{NAVY};font-size:32px;font-weight:600;line-height:1.25}}
.cta{{position:absolute;left:70px;bottom:185px;color:{BLUE};font-weight:800;font-size:32px}}
</style><div class="c"><div class="arc"></div><div class="arc2"></div><div class="bi">{icon(s.get("icon","plane"),200,"#fff")}</div>
<div class="tag">{esc(s.get("tag"))}</div><h1>{esc(s["title"])}<em>{esc(s.get("highlight"))}</em></h1>
<div class="pts">{pts}</div><div class="cta">{esc(s.get("cta","Tanya dulu via WA"))} →</div>{footer()}</div>"""


def siang(s):
    """Promo layanan: latar navy gelap, judul besar, checklist."""
    pts = "".join(f'<li><span class="ck">✓</span>{esc(p)}</li>' for p in s.get("points", []))
    return f"""<style>
.c{{background:radial-gradient(circle at 85% 12%,{BLUE} 0,#0B2E86 40%,#06143F 100%)}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 2px,transparent 2px);background-size:34px 34px;
 -webkit-mask-image:linear-gradient(160deg,#000 0,transparent 70%)}}
.big{{position:absolute;right:20px;top:40px;transform:rotate(-14deg);opacity:.95;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))}}
.lg{{position:absolute;left:70px;top:70px;width:380px;height:120px;background:url(data:image/png;base64,{LOGO_W}) left center/contain no-repeat}}
.flow{{position:absolute;left:70px;right:70px;bottom:200px;display:flex;flex-direction:column;align-items:flex-start;gap:24px}}
.tag{{background:{CYAN};color:{NAVY};font-weight:800;font-size:28px;letter-spacing:3px;padding:12px 26px;border-radius:40px;text-transform:uppercase}}
h1{{color:#fff;font-weight:900;font-size:78px;line-height:1.04;text-shadow:0 6px 30px rgba(0,0,0,.4)}}
h1 em{{font-style:normal;color:{CYAN};display:block;margin-top:8px}}
.card{{align-self:stretch;background:rgba(255,255,255,.10);border:1.5px solid rgba(255,255,255,.25);border-radius:32px;padding:20px 34px}}
ul{{list-style:none}}li{{color:#fff;font-size:34px;font-weight:600;margin:12px 0;display:flex;gap:18px;align-items:center}}
.ck{{flex:none;width:46px;height:46px;border-radius:50%;background:{CYAN};color:{NAVY};font-weight:900;display:grid;place-items:center;font-size:26px}}
.cta{{background:#25D366;color:#fff;font-weight:800;font-size:32px;padding:14px 32px;border-radius:50px;box-shadow:0 10px 30px rgba(37,211,102,.4)}}
</style><div class="c"><div class="dots"></div>{waves(CYAN, .35)}<div class="big">{icon(s.get("icon","plane"),400,"#fff")}</div><div class="lg"></div>
<div class="flow"><div class="tag">{esc(s.get("tag"))}</div><h1>{esc(s["title"])}<em>{esc(s.get("highlight"))}</em></h1>
<div class="card"><ul>{pts}</ul></div><div class="cta">💬 {esc(s.get("cta","Chat WA sekarang"))}</div></div>{footer()}</div>"""


def malam(s):
    """Kepercayaan/FAQ/testimoni: kartu putih di atas biru, kutipan besar."""
    pts = "".join(f"<li>{esc(p)}</li>" for p in s.get("points", []))
    return f"""<style>
.c{{background:linear-gradient(160deg,{BLUE} 0,{NAVY} 100%)}}
.tag{{position:absolute;left:70px;top:80px;color:#fff;font-weight:800;font-size:28px;letter-spacing:5px;text-transform:uppercase;border-bottom:6px solid {CYAN};padding-bottom:8px}}
.bi{{position:absolute;right:70px;top:60px;opacity:.9}}
.card{{position:absolute;left:60px;right:60px;top:250px;bottom:210px;background:#fff;border-radius:44px;padding:70px 64px;box-shadow:0 30px 70px rgba(0,0,0,.35)}}
.q{{position:absolute;right:50px;top:-110px;font-size:240px;line-height:1;color:{CYAN};font-weight:900;opacity:.9}}
h1{{color:{NAVY};font-weight:900;font-size:74px;line-height:1.06}}
h1 em{{font-style:normal;color:{BLUE};display:block;margin-top:6px}}
ul{{list-style:none;margin-top:46px}}li{{color:{NAVY};font-size:35px;font-weight:600;line-height:1.3;margin:24px 0;padding-left:60px;position:relative}}
li:before{{content:'';position:absolute;left:0;top:10px;width:30px;height:30px;border-radius:8px;background:{CYAN}}}
.cta{{position:absolute;left:64px;bottom:60px;color:{BLUE};font-weight:900;font-size:34px}}
.stars{{position:absolute;right:64px;bottom:60px;color:#FFB800;font-size:40px;letter-spacing:4px}}
</style><div class="c">{waves("#fff", .10)}<div class="tag">{esc(s.get("tag"))}</div>
<div class="card"><div class="q">”</div><h1>{esc(s["title"])}<em>{esc(s.get("highlight"))}</em></h1><ul>{pts}</ul>
<div class="cta">{esc(s.get("cta","Chat WA sekarang"))} 👇</div><div class="stars">★★★★★</div></div>{footer()}</div>"""


STYLES = {"pagi": pagi, "siang": siang, "malam": malam}


def render(style, spec, out):
    doc = "<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (
        BASE_CSS, STYLES[style](spec))
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(doc)
    subprocess.run([os.environ.get("CHROME", "google-chrome"), "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--hide-scrollbars", "--allow-file-access-from-files", "--force-device-scale-factor=1",
                    "--virtual-time-budget=3000", "--window-size=1080,1350", f"--screenshot={os.path.abspath(out)}",
                    "file://" + f.name], check=True, capture_output=True, timeout=90)
    os.unlink(f.name)


if __name__ == "__main__":
    render(sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3])
