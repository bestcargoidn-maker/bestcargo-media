"""Ambil kurs hari ini dari Google Sheet kurs (sama dengan sheet 'UPDATE KURS HARIAN') -> JSON untuk kurs_video.py.
Hanya RMB, HKD, THB, MYR, VND. Angka = harga jual.

Usage: python3 -I trustcargo/kurs/kurs_data.py out.json   -> mencetak tanggal sheet (YYYY-MM-DD) dan isi kurs
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "automation", "kurs"))
from kurs_story import parse, fetch, BULAN  # hanya membaca sheet, tidak mengubah file Best Cargo

tanggal, items = parse(fetch())
kurs = {c: p for c, _, _, p in items if c in ("RMB", "HKD", "THB", "MYR", "VND")}
d, m, y = tanggal.split()
print(f"TANGGAL_SHEET={y}-{BULAN.index(m)+1:02d}-{int(d):02d}")
json.dump({"tanggal": tanggal, "kurs": kurs}, open(sys.argv[1], "w"), ensure_ascii=False)
print(json.dumps(kurs, ensure_ascii=False))
