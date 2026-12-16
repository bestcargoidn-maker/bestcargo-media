"""Render a free-form HTML design (1080x1350) to PNG with headless Chrome.

Usage: python3 render_page.py design.html out.png
In the HTML you can use: {{LOGO}} (data URL of the logo), {{FOOTER_NAVY}} / {{FOOTER_YELLOW}}
(150px footer with both WA numbers: logistik 0813-8138-9388, money changer 0851-8818-8122), and font families
M (Montserrat), Script (Pacifico), Brush (Caveat Brush). The body is 1080x1350.
"""
import base64, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "assets/fonts")
LOGO = "data:image/png;base64," + base64.b64encode(open(os.path.join(HERE, "assets/logo.png"), "rb").read()).decode()
BASE = f"""<style>
@font-face{{font-family:M;src:url('file://{F}/Montserrat.ttf');font-weight:100 900}}
@font-face{{font-family:Script;src:url('file://{F}/Pacifico.ttf')}}
@font-face{{font-family:Brush;src:url('file://{F}/CaveatBrush.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;font-family:M,sans-serif}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.f2{{position:absolute;left:0;right:0;bottom:0;height:150px;display:flex;align-items:center;justify-content:center;gap:0}}
.f2 .b{{flex:1;display:flex;align-items:center;gap:18px;padding:0 40px}}
.f2 .b+.b{{border-left:3px solid currentColor}}
.f2 .ic{{flex:none;width:64px;height:64px;border-radius:50%;display:grid;place-items:center}}
.f2 .l{{font-size:23px;font-weight:700;letter-spacing:.5px;opacity:.85}}
.f2 .n{{font-size:38px;font-weight:900;letter-spacing:.5px;white-space:nowrap}}
.f2.navy{{background:#003479;color:#fff}} .f2.navy .ic{{background:#FFDE59}} .f2.navy .n{{color:#FFDE59}}
.f2.yellow{{background:#FFDE59;color:#003479}} .f2.yellow .ic{{background:#003479}}
.f2 .b+.b{{border-color:rgba(127,127,127,.35)}}
</style>"""
WA_ICON = '<svg width="38" height="38" viewBox="0 0 24 24"><path fill="{c}" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8 0-1.4.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'


def footer(theme):
    c = "#003479" if theme == "navy" else "#FFDE59"
    ic = WA_ICON.format(c=c)
    return (f'<div class="f2 {theme}">'
            f'<div class="b"><div class="ic">{ic}</div><div><div class="l">Kirim barang / Logistik</div><div class="n">0813-8138-9388</div></div></div>'
            f'<div class="b"><div class="ic">{ic}</div><div><div class="l">Tukar uang / Money changer</div><div class="n">0851-8818-8122</div></div></div>'
            '</div>')


def render(src, out):
    doc = (open(src).read().replace("{{LOGO}}", LOGO)
           .replace("{{FOOTER_NAVY}}", footer("navy")).replace("{{FOOTER_YELLOW}}", footer("yellow")))
    doc = "<!doctype html><html><head><meta charset='utf-8'>" + BASE + "</head><body>" + doc + "</body></html>"
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(doc)
    subprocess.run([os.environ.get("CHROME", "google-chrome"), "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--hide-scrollbars", "--allow-file-access-from-files", "--force-device-scale-factor=1",
                    "--virtual-time-budget=3000", "--window-size=1080,1350", f"--screenshot={os.path.abspath(out)}",
                    "file://" + f.name], check=True, capture_output=True, timeout=90)
    os.unlink(f.name)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
