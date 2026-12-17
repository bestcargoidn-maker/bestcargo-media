"""Render the daily kurs Instagram Story (1080x1920) from the 'UPDATE KURS HARIAN' Google Sheet.

Usage: python3 kurs_story.py out.png [data.csv]
Without data.csv the sheet is fetched live (gviz CSV of gid=0). The latest dated row is used.
Columns: TANGGAL, then one column per currency (header text contains the code, e.g. 'MATA UANG BAHT', 'RMB').
"""
import base64, csv, io, os, re, subprocess, sys, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
F = os.path.join(ROOT, "assets/fonts")
SHEET = "https://docs.google.com/spreadsheets/d/11JGi-8vg0KHqy-iin72y2CYx1khyQBiJGghyRK2ojLE/gviz/tq?tqx=out:csv&gid=0"
BULAN = "Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember".split()
# header keyword -> (code, name, country flag code)
CUR = [("BAHT", "THB", "Baht Thailand", "th"), ("THB", "THB", "Baht Thailand", "th"),
       ("RMB", "RMB", "Yuan China", "cn"), ("CNY", "RMB", "Yuan China", "cn"),
       ("MYR", "MYR", "Ringgit Malaysia", "my"), ("VND", "VND", "Dong Vietnam", "vn"),
       ("HKD", "HKD", "Dolar Hong Kong", "hk"), ("SGD", "SGD", "Dolar Singapura", "sg"),
       ("USD", "USD", "Dolar Amerika", "us")]


def fetch():
    with urllib.request.urlopen(SHEET, timeout=60) as r:
        return r.read().decode("utf-8")


def parse(text):
    rows = [r for r in csv.reader(io.StringIO(text)) if any(c.strip() for c in r)]
    head, data = rows[0], [r for r in rows[1:] if re.match(r"\d{1,2}/\d{1,2}/\d{4}", r[0].strip())]
    last = data[-1]
    d, m, y = map(int, last[0].strip().split("/"))
    items = []
    for h, v in zip(head[1:], last[1:]):
        if not v.strip():
            continue
        for key, code, name, cc in CUR:
            if key in h.upper():
                items.append((code, name, cc, clean(v)))
                break
    return f"{d} {BULAN[m-1]} {y}", items


def clean(v):
    """'฿555' -> '555', 'RM4.480' -> '4.480', '0,73 ₫' -> '0,73' (Indonesian number format kept)."""
    m = re.search(r"\d[\d.,]*", v)
    return m.group(0).rstrip(".,") if m else v.strip()


WA = '<svg width="34" height="34" viewBox="0 0 24 24"><path fill="#003479" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8 0-1.4.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'


def html(date, items):
    logo = "data:image/png;base64," + base64.b64encode(open(os.path.join(ROOT, "assets/logo.png"), "rb").read()).decode()
    n = len(items)
    rowh = min(165, int(800 / max(n, 1)))
    rows = "".join(f"""<div class=row style="height:{rowh-22}px">
<div class=code>{code}</div><div class=nm><b>1 {code}</b><span>{name}</span></div>
<div class=pr><small>Rp</small>{price}</div></div>""" for code, name, cc, price in items)
    return f"""<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:M;src:url('file://{F}/Montserrat.ttf');font-weight:100 900}}
@font-face{{font-family:Script;src:url('file://{F}/Pacifico.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif}}
.c{{position:relative;width:1080px;height:1920px;background:#003479;color:#fff;overflow:hidden}}
.dot{{position:absolute;border-radius:50%;background:#FFDE59;opacity:.08}}
.top{{position:absolute;top:110px;left:0;right:0;text-align:center}}
.logo{{width:150px;height:150px;border-radius:50%;background:#fff;display:inline-grid;place-items:center;overflow:hidden}}
.logo img{{width:132px}}
.mc{{margin-top:18px;font-size:30px;font-weight:700;letter-spacing:6px;color:#FFDE59}}
h1{{font-size:118px;font-weight:900;line-height:1;margin-top:26px;letter-spacing:-2px}}
h1 em{{font-family:Script;font-style:normal;font-weight:400;color:#FFDE59;font-size:110px;letter-spacing:0}}
.date{{display:inline-block;margin-top:30px;background:#FFDE59;color:#003479;font-weight:800;font-size:38px;padding:12px 38px;border-radius:50px}}
.list{{position:absolute;top:650px;left:70px;right:70px;display:flex;flex-direction:column;gap:22px}}
.row{{background:#FFF8E6;color:#003479;border-radius:28px;display:flex;align-items:center;padding:0 40px;gap:30px}}
.code{{flex:none;width:110px;height:110px;border-radius:50%;background:#003479;color:#FFDE59;display:grid;place-items:center;font-weight:900;font-size:38px}}
.nm{{flex:1;display:flex;flex-direction:column}} .nm b{{font-size:44px;font-weight:900}} .nm span{{font-size:28px;font-weight:600;opacity:.7}}
.pr{{font-size:66px;font-weight:900;white-space:nowrap}} .pr small{{font-size:32px;font-weight:700;margin-right:8px;vertical-align:middle}}
.note{{position:absolute;top:1452px;left:0;right:0;text-align:center;font-size:27px;font-weight:600;opacity:.75}}
.wa{{position:absolute;top:1510px;left:70px;right:70px;display:flex;gap:20px}}
.wa .b{{flex:1;background:#FFDE59;color:#003479;border-radius:26px;padding:22px 24px;display:flex;align-items:center;gap:16px}}
.wa .ic{{flex:none;width:62px;height:62px;border-radius:50%;background:#fff;display:grid;place-items:center}}
.wa .l{{font-size:22px;font-weight:700}} .wa .n{{font-size:36px;font-weight:900;white-space:nowrap}}
.ig{{position:absolute;top:1670px;left:0;right:0;text-align:center;font-size:28px;font-weight:700;color:#FFDE59}}
</style></head><body><div class=c>
<div class=dot style="width:700px;height:700px;right:-300px;top:-250px"></div>
<div class=dot style="width:500px;height:500px;left:-260px;bottom:300px"></div>
<div class=top><div class=logo><img src="{logo}"></div><div class=mc>BEST CARGO · MONEY CHANGER</div>
<h1>KURS <em>hari ini</em></h1><div class=date>{date}</div></div>
<div class=list>{rows}</div>
<div class=note>Kurs dapat berubah sewaktu-waktu. Hubungi WA untuk konfirmasi.</div>
<div class=wa><div class=b><div class=ic>{WA}</div><div><div class=l>Tukar uang</div><div class=n>0851-8818-8122</div></div></div><div class=b><div class=ic>{WA}</div><div><div class=l>Kirim barang / Logistik</div><div class=n>0813-8138-9388</div></div></div></div>
<div class=ig>@bestcargo.id</div>
</div></body></html>"""


def render(out, text):
    date, items = parse(text)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html(date, items))
    subprocess.run([os.environ.get("CHROME", "google-chrome"), "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--hide-scrollbars", "--allow-file-access-from-files", "--force-device-scale-factor=1",
                    "--virtual-time-budget=3000", "--window-size=1080,1920", f"--screenshot={os.path.abspath(out)}",
                    "file://" + f.name], check=True, capture_output=True, timeout=90)
    os.unlink(f.name)
    return date, items


if __name__ == "__main__":
    out = sys.argv[1]
    text = open(sys.argv[2]).read() if len(sys.argv) > 2 else fetch()
    print(render(out, text))
