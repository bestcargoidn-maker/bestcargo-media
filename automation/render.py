"""Render a Best Cargo feed image (1080x1350) from a JSON spec.

Usage: python3 render.py spec.json out.png
spec: {"tag": "...", "title": "...", "highlight": "...", "points": ["..."], "cta": "..."}
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY, NAVY2, YELLOW, WHITE = (0, 52, 121), (0, 36, 88), (255, 222, 89), (255, 255, 255)
W, H = 1080, 1350
FONT = os.path.join(HERE, "assets/fonts/Montserrat.ttf")


def font(size, weight="Bold"):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def render(spec, out):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    # decorative arcs echoing the logo
    d.ellipse((800, -380, 1380, 200), outline=YELLOW, width=36)
    d.ellipse((-400, 900, 300, 1600), fill=NAVY2)
    x, y, maxw = 80, 230, W - 160

    tag = spec.get("tag", "").upper()
    if tag:
        tf = font(30, "Bold")
        tw = d.textlength(tag, font=tf)
        d.rounded_rectangle((x, y, x + tw + 48, y + 60), 30, fill=YELLOW)
        d.text((x + 24, y + 13), tag, font=tf, fill=NAVY)
        y += 110

    tf = font(72, "ExtraBold")
    for line in wrap(d, spec["title"], tf, maxw):
        d.text((x, y), line, font=tf, fill=WHITE)
        y += 92
    y += 10

    if spec.get("highlight"):
        hf = font(96, "Black")
        for line in wrap(d, spec["highlight"], hf, maxw):
            d.text((x, y), line, font=hf, fill=YELLOW)
            y += 110
        y += 10

    pf = font(40, "Medium")
    for p in spec.get("points", []):
        lines = wrap(d, p, pf, maxw - 60)
        d.ellipse((x, y + 14, x + 22, y + 36), fill=YELLOW)
        for line in lines:
            d.text((x + 50, y), line, font=pf, fill=WHITE)
            y += 54
        y += 18

    # footer card
    fy = H - 230
    d.rounded_rectangle((50, fy, W - 50, H - 50), 36, fill=WHITE)
    logo = Image.open(os.path.join(HERE, "assets/logo.png")).convert("RGB")
    logo = logo.crop((50, 60, 450, 420)).resize((178, 160))
    im.paste(logo, (80, fy + 10))
    cf = font(38, "ExtraBold")
    sf = font(30, "SemiBold")
    d.text((290, fy + 40), spec.get("cta", "Chat WA untuk cek harga"), font=cf, fill=NAVY)
    d.text((290, fy + 100), "WA 0851-8818-8122  •  @bestcargo.id", font=sf, fill=NAVY)
    im.save(out, quality=95)


if __name__ == "__main__":
    render(json.load(open(sys.argv[1])), sys.argv[2])
