"""Tampilkan utas/posting Threads yang paling banyak dilihat, supaya gaya hari ini meniru yang terbukti ramai.
Usage: python3 -I utas/performa.py <best|trust>     Env: THREADS_ACCESS_TOKEN / TRUST_THREADS_ACCESS_TOKEN (hanya membaca)."""
import csv, json, os, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://graph.threads.net/v1.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get(path, **k):
    with urllib.request.urlopen(f"{API}/{path}?" + urllib.parse.urlencode(k), timeout=25) as r:
        return json.load(r)["data"]


def main(brand):
    tok = os.environ["THREADS_ACCESS_TOKEN" if brand == "best" else "TRUST_THREADS_ACCESS_TOKEN"].strip()
    posts = get("me/threads", fields="id,text,timestamp", limit=50, access_token=tok)

    def lihat(p):
        try:
            return get(p["id"] + "/insights", metric="views", access_token=tok)[0]["values"][0]["value"]
        except Exception:
            return None
    with ThreadPoolExecutor(6) as ex:
        data = [(v, p) for v, p in zip(ex.map(lihat, posts), posts) if v is not None and p.get("text")]
    data.sort(key=lambda x: -x[0])
    print("PALING RAMAI (tiru gaya pembukanya, jangan topiknya):")
    for v, p in data[:6]:
        print(f"  {v}x dilihat | {p['timestamp'][:10]} | {' '.join(p['text'].split())[:160]}")
    log = {r["threads_id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "automation" if brand == "best" else "trustcargo", "utas_log.csv"), encoding="utf-8"))}
    for kolom in ("format", "tema"):
        g = {}
        for v, p in data:
            k = log.get(p["id"], {}).get(kolom)
            if k:
                g.setdefault(k, []).append(v)
        if g:
            print(f"RATA-RATA per {kolom}: " + ", ".join(f"{k} {sum(v) / len(v):.0f} ({len(v)})" for k, v in sorted(g.items(), key=lambda x: -sum(x[1]) / len(x[1]))))


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    except Exception as e:
        print("performa DILEWATI:", type(e).__name__)  # jangan menggagalkan posting, jangan cetak URL/token
