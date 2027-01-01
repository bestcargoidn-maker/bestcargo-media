"""Periksa dan render 5 posting dari beryl/antrean/<tanggal>.json ke beryl/hasil/<tanggal>/.

Usage: python3 -I beryl/buat.py <tanggal> [slot ...] [--periksa]     --periksa: hanya cek teks, tanpa render
Juga membuat /tmp/beryl-<tanggal>.jpg berisi semua gambar untuk dilihat sebelum posting.

Isi berkas: {"tanggal": "...", "posting": [ {"slot", "topik", "negara", "spec": {...}, "ig": "...", "threads": ["bagian 1", ...],
             "topik_threads": "Travel", "tiktok_judul": "...", "tiktok": "...", "facebook": "..."} x5 ]}
spec gambar: lihat render.py. spec slot malam: lihat reel.py (tanpa "layout").
"""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reel, render, rencana  # noqa: E402

LARANG = [(r"\bRp\.?\s*\d|\bIDR\b|\bUSD\b|\$\s?\d|\d\s*(juta|jt|ribu|rb)\b", "harga atau nominal uang"),
          (r"\b(diskon|promo|cashback|termurah|paling murah|dijamin|100%|garansi)\b", "klaim promo atau jaminan"),
          (r"\b(testimoni|kata pelanggan|klien kami|sudah memberangkatkan|sejak 20\d\d|ribuan (orang|pelanggan))\b", "testimoni atau pengalaman yang belum ada"),
          (r"\b(izin resmi|ASITA|PPIU|PIHK|IATA)\b", "izin atau keanggotaan yang tidak ada di dokumen"),
          (r"\u2014", "tanda pisah panjang")]


def muat(tgl):
    with open(os.path.join(HERE, "antrean", f"{tgl}.json"), encoding="utf-8") as f:
        d = json.load(f)
    if d["tanggal"] != tgl:
        sys.exit("tanggal di dalam berkas tidak sama dengan nama berkas")
    return d["posting"]


def foto(p):
    s = p["spec"]
    return [s["foto"]] + [a["foto"] for a in s["adegan"]] if p["slot"] == "malam" else s.get("foto", [])


def periksa(tgl, P):
    salah = []
    if [p["slot"] for p in P] != list(rencana.SLOT):
        salah.append(f"harus 5 posting berurutan: {', '.join(rencana.SLOT)}")
    hasil, pakai, rows = rencana.rencana(tgl)
    R = {h["slot"]: h for h in hasil}
    hari_ini = []
    for p in P:
        s, n = p["spec"], p["slot"]
        x = []
        x += (reel if n == "malam" else render).periksa(s)
        if n != "malam":
            if s.get("layout") not in R[n]["layout"]: x.append(f"layout harus {' atau '.join(R[n]['layout'])}")
            if s.get("warna") != R[n]["warna"]: x.append(f"warna harus {R[n]['warna']}")
        for f in foto(p):
            if f in pakai or f in hari_ini: x.append(f"foto {f} baru saja dipakai")
            hari_ini.append(f)
        if any(r["topik"].lower() == p["topik"].lower() for r in rows[-150:]): x.append("topik sudah pernah dipakai dalam 30 hari")
        for k, m in (("ig", 2200), ("tiktok", 2000), ("facebook", 5000), ("tiktok_judul", 88), ("topik", 90), ("topik_threads", 50)):
            if not p.get(k) or len(p[k]) > m: x.append(f"{k} wajib, maks {m} huruf")
        T = p.get("threads") or []
        if not 1 <= len(T) <= 4 or any(len(t) > 480 for t in T): x.append("threads: 1-4 bagian, maks 480 huruf per bagian")
        for k in ("ig", "tiktok"):
            if len(re.findall(r"#\w", p.get(k, ""))) > 5: x.append(f"{k}: maks 5 hashtag")
        if R[n]["layout"] != ["ucapan"]:
            for k, t in (("ig", p.get("ig", "")), ("facebook", p.get("facebook", "")), ("threads", " ".join(T))):
                if render.WA not in t: x.append(f"{k}: nomor WA {render.WA} belum ada")
        semua = json.dumps(p, ensure_ascii=False)
        x += [f"jangan memuat {arti}: {m.group(0)!r}" for pola, arti in LARANG for m in [re.search(pola, semua, re.I)] if m]
        salah += [f"[{n}] {y}" for y in x]
    return salah


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    tgl, hanya = a[0], a[1:]
    P = muat(tgl)
    salah = periksa(tgl, P)
    if salah:
        sys.exit("DITOLAK:\n- " + "\n- ".join(salah))
    print("teks dan aturan: lolos")
    if "--periksa" in sys.argv:
        return
    out = os.path.join(HERE, "hasil", tgl)
    os.makedirs(out, exist_ok=True)

    def satu(p):
        try:
            render.render(p["spec"], os.path.join(out, p["slot"] + ".jpg"))
        except ValueError as e:
            return f"[{p['slot']}] {e}"
    with ThreadPoolExecutor(4) as ex:
        salah = [x for x in ex.map(satu, [p for p in P if p["slot"] != "malam" and (not hanya or p["slot"] in hanya)]) if x]
    if salah:
        sys.exit("DITOLAK:\n- " + "\n- ".join(salah))
    for p in P:
        if p["slot"] == "malam" and (not hanya or "malam" in hanya):
            reel.render(p["spec"], os.path.join(out, "malam.mp4"))
    from PIL import Image
    L = Image.new("RGB", (5 * 440, 550 + 782), "white")
    for i, p in enumerate(P):
        for suf, y, h in (("", 0, 540), ("-tt", 550, 768)):
            f = os.path.join(out, p["slot"] + suf + ".jpg")
            if os.path.exists(f):
                im = Image.open(f); im.thumbnail((432, h)); L.paste(im, (i * 440, y))
    L.save(f"/tmp/beryl-{tgl}.jpg", quality=88)
    print(f"selesai: beryl/hasil/{tgl}/  lihat /tmp/beryl-{tgl}.jpg")


if __name__ == "__main__":
    main()
