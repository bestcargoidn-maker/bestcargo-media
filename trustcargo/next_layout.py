"""Pilih layout feed Trust Cargo berikutnya: 6 layout bergiliran, warna latar navy -> sky -> blue
(3 posting sehari = 1 baris grid IG yang serasi). Layout yang sama baru muncul lagi setelah 6 posting.

Usage: python3 -I trustcargo/next_layout.py   -> mencetak LAYOUT=<nama> dan WARNA=<navy|sky|blue>
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
SEQ = ["hero", "card", "steps", "phone", "split", "ticket"]
COLOR = {"hero": "navy", "card": "sky", "steps": "blue", "phone": "navy", "split": "sky", "ticket": "blue"}

rows = list(csv.DictReader(open(os.path.join(HERE, "log.csv"))))
last = next((r["layout"] for r in reversed(rows) if r.get("layout") in SEQ), None)
nxt = SEQ[(SEQ.index(last) + 1) % len(SEQ)] if last else SEQ[0]
print(f"LAYOUT={nxt}\nWARNA={COLOR[nxt]}")
