"""Pilih desain posting feed Trust Cargo berikutnya, dengan jaminan tidak dobel (permintaan ELTON 25 Des 2026).

Aturan:
- Layout: yang paling lama tidak dipakai; tidak boleh ada di JEDA_LAYOUT posting terakhir (3 posting/hari).
- Objek: tidak boleh ada di JEDA_OBJEK posting terakhir.
- Warna latar bergiliran navy -> sky -> blue (identitas Trust Cargo, 1 baris grid IG serasi).
- Beda dari Best Cargo di hari yang sama: layout yang susunannya mirip tidak dipakai, dan lini usaha Best Cargo hari itu dihindari.

Usage: python3 -I trustcargo/next_layout.py <pagi|siang|malam>
Log: trustcargo/log.csv kolom layout, warna, obj.
"""
import csv, datetime, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import objek

LAMA = {"hero": "navy", "phone": "navy", "card": "sky", "split": "sky", "steps": "blue", "route": "blue"}  # warna tetap
BARU = ["resi", "ombak", "bento", "kipas", "jendela", "laptop", "pintu", "catatan", "hexa", "podium", "cari", "jalan",
        "notif", "label", "pita", "angka", "papan", "orbit"]
SEMUA = BARU + list(LAMA)
WARNA = ["navy", "sky", "blue"]
JEDA_LAYOUT, JEDA_OBJEK = 18, 8
MIRIP_BEST = {"steps": ["steps"], "split": ["split"], "chat": ["phone", "notif"], "bold": ["hero"], "poster": ["hero"],
              "ticket": ["resi", "label"], "clean": ["card"], "stamp": ["label"], "magazine": []}
OBJ_KHUSUS = {"phone": ["phone"], "route": ["ship", "plane"], "steps": ["-"]}  # layout yang objeknya sudah tertentu
LAYANAN = ["Cargo import", "Jastip", "Tukar uang", "Alipay", "WeChat Pay", "Jasa ekspedisi"]
# lini usaha Best Cargo (kata di PILAR) -> layanan Trust Cargo yang dihindari hari itu
BENTROK = {"IMPORT": ["Cargo import"], "Barang Import": ["Cargo import"], "Penukaran": ["Tukar uang"], "EXPORT": ["Jasa ekspedisi"],
           "Alipay": ["Alipay", "WeChat Pay"], "Ekspedisi terpercaya": ["Jasa ekspedisi"]}


def riwayat():
    """Baris feed (termasuk ucapan hari besar), urut lama -> baru."""
    return list(csv.DictReader(open(os.path.join(HERE, "log.csv"), encoding="utf-8")))


def warna_berikut(rows):
    last = next((r["warna"] for r in reversed(rows) if r.get("warna") in WARNA), "blue")
    return WARNA[(WARNA.index(last) + 1) % 3]


def best_hari_ini(hari):
    """(layout, topik) Best Cargo hari ini: dari log kalau sudah posting, kalau belum dari rencananya."""
    auto = os.path.join(HERE, "..", "automation")
    try:
        for r in csv.DictReader(open(os.path.join(auto, "log.csv"), encoding="utf-8")):
            if r["tanggal"] == hari:
                lay, _, top = r["topik"].partition("|")
                return lay.strip().lower(), top.strip()
        out = subprocess.run([sys.executable, "-I", os.path.join(auto, "next_style.py"), hari], capture_output=True, text=True, timeout=30).stdout
        d = dict(x.split("=", 1) for x in out.splitlines() if "=" in x)
        return d.get("LAYOUT", ""), d.get("PILAR", d.get("HARI_BESAR", ""))
    except Exception:
        return "", ""


def hari_wib():
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)).strftime("%Y-%m-%d")


def calon_layout(rows, warna, best_layout):
    pakai = [r["layout"] for r in rows]
    tahan = set(pakai[-JEDA_LAYOUT:]) | set(MIRIP_BEST.get(best_layout, []))
    akhir = {l: max((i for i, p in enumerate(pakai) if p == l), default=-1) for l in SEMUA}
    obj = set(objek_boleh(rows)) | {"-"}
    cocok = [l for l in SEMUA if LAMA.get(l, warna) == warna and (l not in OBJ_KHUSUS or obj & set(OBJ_KHUSUS[l]))]
    ok = [l for l in cocok if l not in tahan] or [l for l in cocok if l not in pakai[-9:]]
    return sorted(ok, key=lambda l: akhir[l])


def objek_boleh(rows):
    tahan = {r.get("obj") for r in rows[-JEDA_OBJEK:]}
    return [o for o in objek.SEMUA if o not in tahan]


def layanan_siang(rows, best_topik):
    """Promo siang berikutnya: yang paling lama tidak dipromosikan dan tidak sama dengan lini Best Cargo hari ini."""
    hindar = {x for k, v in BENTROK.items() if k.lower() in best_topik.lower() for x in v}
    kunci = {"Cargo import": "cargo import", "Jastip": "jastip", "Tukar uang": "tukar uang", "Alipay": "alipay", "WeChat Pay": "wechat", "Jasa ekspedisi": "jasa ekspedisi"}
    s = [r["topik"].lower() for r in rows if r["slot"] == "siang"]
    akhir = {l: max((i for i, t in enumerate(s) if t.startswith(kunci[l])), default=-1) for l in LAYANAN}
    return sorted([l for l in LAYANAN if l not in hindar], key=lambda l: akhir[l])[0], sorted(hindar)


def periksa(layout, warna, obj):
    """Dipakai render.py: daftar pelanggaran (kosong = boleh)."""
    rows, salah = riwayat(), []
    w = warna_berikut(rows)
    if warna != w:
        salah.append(f"warna harus {w}")
    if layout not in calon_layout(rows, w, best_hari_ini(hari_wib())[0]):
        salah.append(f"layout {layout} baru saja dipakai, mirip Best Cargo hari ini, atau tidak cocok dengan warna {w}")
    if layout in OBJ_KHUSUS and obj not in OBJ_KHUSUS[layout]:
        salah.append(f"obj untuk layout {layout} harus salah satu dari {OBJ_KHUSUS[layout]}")
    if obj != "-" and obj not in objek_boleh(rows):
        salah.append(f"obj {obj} baru dipakai di {JEDA_OBJEK} posting terakhir atau tidak dikenal")
    return salah


if __name__ == "__main__":
    slot = sys.argv[1] if len(sys.argv) > 1 else ""
    rows, hari = riwayat(), hari_wib()
    w = warna_berikut(rows)
    bl, bt = best_hari_ini(hari)
    lay = calon_layout(rows, w, bl)[0]
    print(f"LAYOUT={lay}\nWARNA={w}")
    boleh = set(objek_boleh(rows)) | {"-"}
    if lay in OBJ_KHUSUS:
        print("OBJEK=" + " | ".join(o for o in OBJ_KHUSUS[lay] if o in boleh))
    else:
        print("OBJEK (pilih 1 yang cocok dengan topik):")
        for k, v in objek.KELOMPOK.items():
            print(f"  {k}: " + ", ".join(o for o in v if o in boleh))
    if slot == "siang":
        l, h = layanan_siang(rows, bt)
        print(f"LAYANAN={l}")
    print(f"BEST_CARGO_HARI_INI={bl} | {bt}  (WAJIB beda topik, sudut bahasan, dan judul)")
