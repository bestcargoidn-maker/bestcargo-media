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
        print(f"HARI_BESAR={hb[today]}\nWARNA={color} {HEX[color]}\nFOOTER={FOOT[color]}\nLOG_TOPIK=hari besar {color} | {hb[today]}")
    else:
        print(f"LAYOUT={nxt}\nWARNA={color} {HEX[color]}\nLOG_TOPIK={nxt} | <topik>")


if __name__ == "__main__":
    main()
