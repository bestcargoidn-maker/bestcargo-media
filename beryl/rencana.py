"""Rencana 5 posting Beryl Holidays untuk satu tanggal: jam, tema, negara, layout, warna, foto. Mencegah desain dan foto berulang.

Usage: python3 -I beryl/rencana.py [YYYY-MM-DD]   (kosong = besok WIB)
"""
import csv, datetime, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reel, render  # noqa: E402

SLOT = {  # slot: (jam WIB, tema, layout yang cocok)
    "pagi": ("07:10", "Inspirasi destinasi: satu tempat, kenapa layak didatangi", ["poster", "jendela", "permata", "mozaik", "tiket"]),
    "tips": ("10:10", "Tips praktis: packing, bandara, dokumen, uang, internet, keamanan", ["nomor", "koper", "daftar", "salahbenar"]),
    "siang": ("12:10", "Pengetahuan: ide rute, musim terbaik, budaya dan etika, makanan", ["rute", "daftar", "mozaik", "nomor", "permata"]),
    "sore": ("16:10", "Interaksi: pilih A atau B, tebak tempat, cerita pengikut", ["pilih", "kuis"]),
    "malam": ("19:10", "Video Reels/TikTok: 4 tempat atau 4 tips, 13-19 detik", ["reel"]),
}
UTAMA = ["Jepang", "Korea Selatan", "China"]  # disebut ELTON; muncul lebih sering
LAIN = ["Turki", "Thailand", "Singapura", "Swiss", "Vietnam", "Indonesia", "Hong Kong", "Yunani", "Taiwan", "Maladewa", "Malaysia", "Dubai"]
KOLOM = "tanggal,slot,jam,layout,warna,foto,negara,topik,ig,threads,tiktok,facebook".split(",")
LOG = os.path.join(HERE, "log.csv")
JEDA_FOTO = 20  # foto tidak dipakai lagi dalam 20 posting (4 hari)


def riwayat():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def besok():
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=31)).strftime("%Y-%m-%d")


def hari_besar(tgl):
    with open(os.path.join(HERE, "..", "automation", "data", "hari_besar.csv"), encoding="utf-8") as f:
        return next((r["hari_besar"] for r in csv.DictReader(f) if r["tanggal"] == tgl), None)


def foto_dipakai(rows):
    return [x for r in rows[-JEDA_FOTO:] for x in r["foto"].split()]


def rencana(tgl):
    rows = [r for r in riwayat() if r["tanggal"] < tgl]
    lama = lambda nilai, kolom, data: max((i for i, r in enumerate(data) if nilai in r[kolom].split("; ")), default=-1)
    n = datetime.date.fromisoformat(tgl).toordinal()
    u = UTAMA[n % 3:] + UTAMA[:n % 3]
    l = sorted(LAIN, key=lambda x: (lama(x, "negara", rows), LAIN.index(x)))
    pakai = foto_dipakai(rows)
    cukup = lambda x: sum(r["negara"] == x and i not in pakai for i, r in render.FOTO.items()) >= 5  # video perlu 5 foto berbeda
    video = [x for x in ([u[2]] if n % 2 else []) + l[2:] + [u[2]] + l if cukup(x)] or ["campuran beberapa negara"]
    negara = {"pagi": u[0], "tips": "bebas", "siang": u[1], "sore": f"{l[0]}, {l[1]}", "malam": video[0]}
    hasil = []
    for i, (slot, (jam, tema, lay)) in enumerate(SLOT.items()):
        d = [r for r in rows if r["slot"] == slot]
        pilihan = sorted(lay, key=lambda x: (lama(x, "layout", d), lay.index(x)))[:2]
        hb = hari_besar(tgl) if slot == "pagi" else None
        hasil.append(dict(slot=slot, jam=jam, tema=f"Ucapan {hb}, tanpa jualan" if hb else tema, negara="-" if hb else negara[slot],
                          layout=["ucapan"] if hb else pilihan, warna="-" if slot == "malam" else ["tua", "mint", "pasir"][(n + i) % 3]))
    return hasil, pakai, rows


if __name__ == "__main__":
    tgl = sys.argv[1] if len(sys.argv) > 1 else besok()
    hasil, pakai, rows = rencana(tgl)
    print(f"TANGGAL {tgl}   berkas: beryl/antrean/{tgl}.json")
    for h in hasil:
        print(f"\n[{h['slot']}] {h['jam']} WIB | {h['tema']}\n  negara: {h['negara']} | layout: {' atau '.join(h['layout'])} | warna: {h['warna']}")
        if h["slot"] == "malam":
            print("  musik: " + ", ".join(g for g in reel.MG.ALL if g not in reel.musik_terakhir()))
    print("\nFOTO YANG BOLEH DIPAKAI (id tempat; t = tegak):")
    for neg in dict.fromkeys(r["negara"] for r in render.FOTO.values()):
        print(f"  {neg}: " + "; ".join(f"{i} {r['tempat']}{' t' if r['bentuk'] == 'tegak' else ''}" for i, r in render.FOTO.items() if r["negara"] == neg and i not in pakai))
    print("\nTOPIK 30 HARI TERAKHIR (jangan diulang):")
    for r in rows[-150:]:
        print(f"  {r['tanggal']} {r['slot']}: {r['topik']}")
