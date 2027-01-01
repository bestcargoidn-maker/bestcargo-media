"""Pilih tema, sudut, dan format utas Threads hari ini; cek naskahnya; catat hasilnya (permintaan ELTON 2 Jan 2027:
"utas lebih bervariasi", "setiap hari wajib berbeda", "utas yang viral").

  python3 -I utas/next_utas.py <best|trust> <slot>                       pilih (slot best = harian; trust = pagi|siang|malam)
  python3 -I utas/next_utas.py <best|trust> <slot> --cek /tmp/th.txt     tolak naskah yang mirip/melanggar (exit 1)
  python3 -I utas/next_utas.py <best|trust> <slot> --catat /tmp/th.txt <threads_id>   setelah terbit
Log: automation/utas_log.csv (best), trustcargo/utas_log.csv (trust).
"""
import csv, datetime, difflib, os, re, subprocess, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "trustcargo"))
LOG = {"best": os.path.join(ROOT, "automation/utas_log.csv"), "trust": os.path.join(ROOT, "trustcargo/utas_log.csv")}
KOLOM = ["tanggal", "slot", "tema", "sudut_id", "format", "hook", "threads_id"]
JEDA_FORMAT = 5
FORMAT = {
    "mitos": "Patahkan anggapan umum. Kalimat 1 = anggapannya dibantah, lalu alasannya, lalu yang benar.",
    "kesalahan": "Mulai dari akibat yang nyesek, baru mundur ke penyebabnya dan cara menghindari.",
    "banding": "A lawan B. Tiap bagian 1 sisi perbandingan, akhiri dengan patokan memilih yang tegas.",
    "dialog": "Tulis sebagai potongan chat (A: / B:), lalu bedah kenapa chat itu berhasil/gagal. Sebut sebagai contoh, bukan kejadian nyata.",
    "kamus": "1 istilah per bagian: arti singkat + contoh kalimat sehari-hari. Bikin orang ingin menyimpan.",
    "langkah": "Urutan waktu, tiap bagian 1 tahap dengan 1 detail yang jarang orang tahu.",
    "checklist": "Daftar pendek siap simpan. Bagian 1 langsung kasih 1 isi daftar, jangan cuma janji.",
    "kuis": "Kasih soal + pilihan jawaban di bagian 1. Jawaban baru di bagian 2, lalu penjelasan.",
    "peringatan": "Tunjukkan modus/tanda bahaya secara konkret, lalu tindakan yang tepat. Jangan menuduh nama/pihak tertentu.",
    "opini": "Ambil posisi tegas di kalimat pertama, kasih alasan, akui sisi lawannya, ajak orang membantah.",
    "hitung": "Hitungan nyata berat/ukuran langkah demi langkah (TANPA rupiah, ongkir, atau kurs).",
}
TEMA_BEST = ["IMPORT kargo", "Penukaran uang", "EXPORT", "Alipay", "Barang Import", "Ekspedisi terpercaya"]
# tema Best Cargo hari itu -> tema Trust Cargo yang dihindari
BENTROK = {"IMPORT kargo": ["Logistik"], "Penukaran uang": ["RMB", "Mata uang Asia"], "EXPORT": ["Logistik"],
           "Alipay": ["Alipay", "WeChat Pay"], "Barang Import": ["Logistik", "Belanja China"],
           "Ekspedisi terpercaya": ["Logistik", "Keamanan"]}
LAYANAN = {"Cargo import": ["Logistik", "Belanja China"], "Jasa ekspedisi": ["Logistik"], "Jastip": ["Jastip"],
           "Tukar uang": ["RMB", "Mata uang Asia"], "Alipay": ["Alipay"], "WeChat Pay": ["WeChat Pay"]}
TOPIK = {"trust": {"Logistik": "Cargo | Cargo Import | Jasa Ekspedisi", "RMB": "Tukar Uang | Money Changer", "Alipay": "Alipay",
                   "WeChat Pay": "WeChat Pay", "Jastip": "Jastip", "Mata uang Asia": "Baht (khusus Thailand) | Tukar Uang | Money Changer",
                   "Belanja China": "Cargo Import", "Keamanan": "Ekspedisi Terpercaya"},
         "best": {"IMPORT kargo": "IMPORT", "Penukaran uang": "Penukaran Uang", "EXPORT": "EXPORT", "Alipay": "Alipay",
                  "Barang Import": "Barang Import", "Ekspedisi terpercaya": "Ekpedisi Terpercaya"}}
WA = {"best": ["0813-8138-9388", "0851-8818-8122"], "trust": ["0851-1391-8588"]}


def bank():
    out, brand, tema = [], None, None
    for x in open(os.path.join(HERE, "bank.txt"), encoding="utf-8"):
        x = x.strip()
        if x.startswith("## "):
            brand, tema = [p.strip() for p in x[3:].split("|")]
        elif x and not x.startswith("#"):
            p = [q.strip() for q in x.split("|")]
            a, z = p[2].split("..") if len(p) > 2 else ("", "")
            out.append({"id": f"{zlib.crc32((brand + p[1]).encode()):08x}", "brand": brand, "tema": tema,
                        "format": p[0].split(","), "sudut": p[1], "dari": a, "sampai": z})
    return out


def baca(path):
    return list(csv.DictReader(open(path, encoding="utf-8"))) if os.path.exists(path) else []


def best_tema(hari):
    """Tema Best Cargo hari itu ('' kalau hari besar)."""
    for r in baca(os.path.join(ROOT, "automation/log.csv")):
        if r["tanggal"] == hari:
            return next((t for t in TEMA_BEST if t.lower() in r["topik"].lower()), "")
    o = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "automation/next_style.py"), hari],
                       capture_output=True, text=True, timeout=30).stdout
    return next((t for t in TEMA_BEST if "PILAR=" + t in o), "")


def hari_besar(hari):
    return any(r["tanggal"] == hari for r in baca(os.path.join(ROOT, "automation/data/hari_besar.csv")))


def terakhir(rows, kolom, nilai):
    return max((i for i, r in enumerate(rows) if r[kolom] == nilai), default=-1)


def tema_pilihan(brand, slot, hari, rows, btema, layanan):
    """Daftar tema yang boleh, urut prioritas."""
    if brand == "best":
        return [btema] if btema else []
    if slot == "siang":
        boleh = LAYANAN[layanan]
    else:
        ini = {r["tema"] for r in rows if r["tanggal"] == hari}
        kemarin = {r["tema"] for r in rows if r["slot"] == slot and r["tanggal"] < hari} and \
                  {[r["tema"] for r in rows if r["slot"] == slot and r["tanggal"] < hari][-1]}
        siang = set() if any(r["tanggal"] == hari and r["slot"] == "siang" for r in rows) else set(LAYANAN[layanan])
        boleh = [t for t in TOPIK["trust"] if t not in ini | kemarin | siang and t not in BENTROK.get(btema, [])]
    return sorted(boleh, key=lambda t: terakhir(rows, "tema", t))


def pilih(brand, slot, hari, rows, btema, layanan):
    tema = tema_pilihan(brand, slot, hari, rows, btema, layanan)
    tahan = [r["format"] for r in rows if r["format"]][-JEDA_FORMAT:]
    calon = []
    for b in bank():
        if b["brand"] != brand or b["tema"] not in tema:
            continue
        pernah = terakhir(rows, "sudut_id", b["id"])
        if b["dari"] and (not b["dari"] <= hari <= b["sampai"] or pernah >= 0):
            continue  # musiman: hanya dalam rentangnya, sekali saja
        f = next((f for f in b["format"] if f not in tahan), None)
        # musiman dulu; lalu sudut yang belum (atau paling lama) dipakai; lalu format yang segar; lalu tema terlama
        calon.append(((not b["dari"], pernah, f is None, tema.index(b["tema"])), b, f or b["format"][0]))
    if not calon:
        raise SystemExit("bank.txt tidak punya sudut untuk tema " + str(tema))
    _, b, f = min(calon, key=lambda c: c[0])
    return b, f


def bagian(teks):
    return [x.strip() for x in teks.split("\n---\n") if x.strip()]


def hook_dari(teks):
    p = bagian(teks)[0].splitlines()
    return " ".join(x for x in p if x.strip() and not x.upper().startswith("TOPIK:"))[:200]


def polos(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower())


def cek(brand, slot, teks, rows, tema):
    salah, teks = [], teks.replace("\r", "")
    baris1 = teks.strip().splitlines()[0]
    boleh = [re.sub(r"\(.*?\)", "", t).strip() for t in TOPIK[brand][tema].split("|")]
    if not baris1.startswith("TOPIK:") or baris1.split(":", 1)[1].strip() not in boleh:
        salah.append(f"baris pertama harus 'TOPIK: ' + salah satu dari {boleh}")
    p = bagian(teks)
    p[0] = p[0].split("\n", 1)[1].strip() if "\n" in p[0] else ""
    lo, hi = (1, 3) if slot == "siang" else (4, 6)
    if not lo <= len(p) <= hi:
        salah.append(f"jumlah bagian {len(p)}, harus {lo}-{hi}")
    salah += [f"bagian {i} {len(x)} karakter (maks 450)" for i, x in enumerate(p, 1) if len(x) > 450]
    kal = p[0].splitlines()[0] if p[0] else ""
    if len(kal) > 110:
        salah.append(f"kalimat pembuka {len(kal)} karakter, maks 110")
    if re.search(r"\b(\d|tiga|empat|lima) (hal|info|tips|langkah|cara|pertanyaan)\b", p[0], re.I):
        salah.append("hook memakai pola lama 'N hal/info/langkah ini'; tulis isinya langsung")
    if re.match(r"(banyak yang|pernah nggak|siapa yang|yang mau)\b", kal, re.I):
        salah.append("pembuka 'Banyak yang / Pernah nggak / Siapa yang / Yang mau' sudah terlalu sering dipakai")
    if teks.count("😅") > 0:
        salah.append("emoji 😅 sudah ada di hampir semua posting lama; pakai yang lain atau tanpa emoji")
    if re.search(r"#\w", teks):
        salah.append("jangan pakai hashtag")
    if re.search(r"\brp\.? ?\d|\d ?(ribu|rb|juta|jt)\b|(kurs|rate)\D{0,15}\d", teks, re.I):
        salah.append("ada angka harga/kurs")
    if re.search(r"(komen|ketik|tulis)\W+(ya|yes|mau|info)\b", teks, re.I):
        salah.append("pancingan 'komen MAU/YES' menurunkan jangkauan; pakai pertanyaan sungguhan")
    if brand == "trust" and re.search(r"\bSGD\b|\bUSD\b|S\$|US\$|dolar (singapura|amerika)", teks, re.I):
        salah.append("Trust Cargo tidak melayani SGD/USD")
    if "?" not in p[-1]:
        salah.append("bagian terakhir harus berisi pertanyaan")
    salah += [f"nomor WA {w} belum ada di bagian terakhir" for w in WA[brand] if w not in p[-1]]
    if len(p) > 1 and any(w in x for w in WA[brand] for x in p[:-1]):
        salah.append("nomor WA cukup di bagian terakhir")
    h = polos(hook_dari(teks))
    for r in rows + baca(LOG["trust" if brand == "best" else "best"]):
        s = difflib.SequenceMatcher(None, h, polos(r["hook"]), autojunk=False).ratio()
        if s > 0.6 or h[:25] == polos(r["hook"])[:25]:
            salah.append(f"hook terlalu mirip posting {r['tanggal']}: {r['hook'][:70]}")
    return salah


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in LOG or a[1] not in (["harian"] if a[0] == "best" else ["pagi", "siang", "malam"]):
        raise SystemExit(__doc__)
    brand, slot = a[:2]
    hari = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)).strftime("%Y-%m-%d")
    rows = baca(LOG[brand])
    if any(r["tanggal"] == hari and r["slot"] == slot for r in rows):
        raise SystemExit("SUDAH_ADA: utas slot ini sudah tercatat hari ini")
    if hari_besar(hari) and slot in ("harian", "pagi"):
        raise SystemExit("HARI_BESAR: slot ini ucapan hari besar, tanpa utas")
    btema, layanan = best_tema(hari), ""
    if brand == "trust":
        import next_layout
        feed = [r for r in next_layout.riwayat() if not (slot == "siang" and r["tanggal"] == hari and r["slot"] == "siang")]  # --catat jalan setelah log.csv diisi
        layanan = next_layout.layanan_siang(feed, next_layout.best_hari_ini(hari)[1])[0]
    b, f = pilih(brand, slot, hari, rows, btema, layanan)
    if "--cek" in a:
        s = cek(brand, slot, open(a[a.index("--cek") + 1], encoding="utf-8").read(), rows, b["tema"])
        print("\n".join("TOLAK: " + x for x in s) or "OK")
        sys.exit(bool(s))
    if "--catat" in a:
        i = a.index("--catat")
        baru = not os.path.exists(LOG[brand])
        with open(LOG[brand], "a", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            if baru:
                w.writerow(KOLOM)
            w.writerow([hari, slot, b["tema"], b["id"], f, hook_dari(open(a[i + 1], encoding="utf-8").read()), a[i + 2]])
        print("tercatat")
        pakai = {r["sudut_id"] for r in rows} | {b["id"]}
        sisa = sum(x["brand"] == brand and x["tema"] == b["tema"] and not x["dari"] and x["id"] not in pakai for x in bank())
        if sisa < 4:
            print(f"BANK_TIPIS: tema '{b['tema']}' tinggal {sisa} sudut baru. Tambahkan 4 sudut baru di utas/bank.txt (akhir tema itu), lalu commit.")
        sys.exit()
    print(f"TEMA={b['tema']}\nSUDUT={b['sudut']}\nFORMAT={f}: {FORMAT[f]}\nTOPIK_THREADS={TOPIK[brand][b['tema']]}")
    if brand == "trust":
        print(f"TEMA_BEST_CARGO_HARI_INI={btema or 'hari besar'} (jangan bahas ini)")
    print("FORMAT_TERAKHIR=" + ", ".join(r["format"] for r in rows if r["format"])[-120:])
    print("HOOK_TERAKHIR (jangan mirip):")
    for r in rows[-8:]:
        print("  -", r["hook"][:110])
