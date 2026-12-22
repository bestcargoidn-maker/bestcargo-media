"""Trust Cargo: render desain ucapan hari besar (1080x1350) dari template HTML bebas.

Usage: python3 -I trustcargo/render_hari_besar.py trustcargo/hari_besar/<file>.html out.png
Placeholder di HTML: {{LOGO}} (logo warna), {{LOGO_W}} (logo putih), {{WA}}, {{IG}},
{{FOOTER_LIGHT}} / {{FOOTER_DARK}} (strip kecil logo + WA di bawah).
Font: M (Montserrat), Hand (Kalam Bold, tulisan tangan), HandR (Kalam Regular).
Tiap hari besar WAJIB punya ilustrasi SVG orisinal sesuai tema harinya (bukan ikon kargo).
"""
import base64, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "assets/fonts")
B = json.load(open(os.path.join(HERE, "brand.json")))
b64 = lambda p: "data:image/png;base64," + base64.b64encode(open(os.path.join(HERE, p), "rb").read()).decode()
LOGO, LOGO_W = b64("assets/logo-transparan.png"), b64("assets/logo-transparan-putih.png")
WA, IG = B["whatsapp"]["nomor"], B["ig"]
WA_SVG = ('<svg width="30" height="30" viewBox="0 0 24 24"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8 0-1.4.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>')


def footer(dark):
    bg, fg, lg = ("rgba(10,31,92,.92)", "#fff", LOGO_W) if dark else ("rgba(255,255,255,.88)", "#0A1F5C", LOGO)
    return (f'<div style="position:absolute;left:40px;right:40px;bottom:36px;height:96px;border-radius:48px;background:{bg};display:flex;align-items:center;'
            f'padding:0 22px 0 34px;gap:20px;box-shadow:0 10px 30px rgba(0,0,0,.12);z-index:50">'
            f'<div style="width:230px;height:70px;background:url({lg}) left center/contain no-repeat"></div>'
            f'<div style="margin-left:auto;display:flex;align-items:center;gap:14px;color:{fg};font:800 30px M">'
            f'<span style="font:600 22px M;opacity:.75">{IG}</span>'
            f'<span style="width:52px;height:52px;border-radius:50%;background:#25D366;display:grid;place-items:center">{WA_SVG}</span>{WA}</div></div>')


BASE = f"""<style>
@font-face{{font-family:M;src:url('file://{F}/Montserrat.ttf');font-weight:100 900}}
@font-face{{font-family:Hand;src:url('file://{F}/Kalam-Bold.ttf')}}
@font-face{{font-family:HandR;src:url('file://{F}/Kalam-Regular.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;font-family:M,sans-serif}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden}}
</style>"""


def render(src, out):
    doc = (open(src).read().replace("{{LOGO}}", LOGO).replace("{{LOGO_W}}", LOGO_W).replace("{{WA}}", WA).replace("{{IG}}", IG)
           .replace("{{FOOTER_LIGHT}}", footer(False)).replace("{{FOOTER_DARK}}", footer(True)))
    doc = "<!doctype html><html><head><meta charset='utf-8'>" + BASE + "</head><body>" + doc + "</body></html>"
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(doc)
    subprocess.run([os.environ.get("CHROME", "google-chrome"), "--headless=new", "--no-sandbox", "--hide-scrollbars",
                    "--allow-file-access-from-files", "--force-device-scale-factor=1", "--virtual-time-budget=3000",
                    "--window-size=1080,1350", f"--screenshot={os.path.abspath(out)}", "file://" + f.name],
                   check=True, capture_output=True, timeout=120)
    os.unlink(f.name)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
