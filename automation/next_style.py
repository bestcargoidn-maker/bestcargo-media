"""Tentukan layout feed hari ini supaya template selalu berganti tapi grid 3 kolom tetap senada.

Urutan 9 layout (warna latar berulang navy -> krem -> kuning, layout tidak berulang dalam 9 hari):
  bold, magazine, chat, split, steps, ticket, poster, clean, stamp
Hari besar MENGISI slot warnanya sendiri (posting ucapan memakai warna latar slot itu), jadi pola warna grid tidak putus.

Usage: python3 -I automation/next_style.py [YYYY-MM-DD]
"""
import csv, os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
SEQ = ["bold", "magazine", "chat", "split", "steps", "ticket", "poster", "clean", "stamp"]
COLOR = {"bold": "navy", "split": "navy", "poster": "navy", "clean": "krem", "magazine": "krem", "steps": "krem",
         "ticket": "kuning", "chat": "kuning", "stamp": "kuning"}
PILAR = [("IMPORT kargo (promo rute)", "IMPORT"), ("Penukaran uang / money changer", "Penukaran Uang"),
         ("EXPORT (kirim ke luar negeri)", "EXPORT"), ("Alipay", "Alipay"),
         ("Barang Import / edukasi", "Barang Import"), ("Ekspedisi terpercaya / FAQ", "Ekpedisi Terpercaya")]
PILAR_START = "2026-12-20"  # hari pertama rotasi 6 lini usaha (20 Des = IMPORT)
HEX = {"navy": "#003479", "krem": "#F6F3EA", "kuning": "#FFDE59"}
FOOT = {"navy": "{{FOOTER_YELLOW}}", "krem": "{{FOOTER_NAVY}}", "kuning": "{{FOOTER_NAVY}}"}


def main():
    today = sys.argv[1] if len(sys.argv) > 1 else (datetime.datetime.utcnow() + datetime.timedelta(hours=7)).strftime("%Y-%m-%d")
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, "log.csv"))) if r["tanggal"] < today]
    pos, after = -1, 0
    for r in rows:
        st = r["topik"].split("|")[0].strip().lower()
        if st in SEQ:
            pos, after = SEQ.index(st), 0
        else:
            after += 1  # hari besar / lainnya tetap memakai 1 slot
    nxt = SEQ[(pos + 1 + after) % len(SEQ)]
    color = COLOR[nxt]
    hb = {r["tanggal"]: r["hari_besar"] for r in csv.DictReader(open(os.path.join(HERE, "data/hari_besar.csv")))}
    if today in hb:
        print(f"HARI_BESAR={hb[today]}\nWARNA={color} {HEX[color]}\nFOOTER={FOOT[color]}\nTOPIK_THREADS=Ekpedisi Terpercaya\nLOG_TOPIK=hari besar {color} | {hb[today]}")
    else:
        n = sum(1 for r in rows if r["tanggal"] >= PILAR_START and r["tanggal"] not in hb)
        p, t = PILAR[n % len(PILAR)]
        print(f"LAYOUT={nxt}\nWARNA={color} {HEX[color]}\nPILAR={p}\nTOPIK_THREADS={t}\nLOG_TOPIK={nxt} | {p}: <topik>")


if __name__ == "__main__":
    main()
