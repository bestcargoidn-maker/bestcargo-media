"""Jadwalkan 5 posting Beryl Holidays ke Instagram, Threads, TikTok (lewat Buffer) dan Halaman Facebook.

Usage: python3 -I beryl/post.py --cek                 cek token dan akun, tidak memposting
       python3 -I beryl/post.py <tanggal> [--coba]    jadwalkan; --coba hanya menampilkan rencana
       python3 -I beryl/post.py --hasil <tanggal>     status posting yang sudah dijadwalkan
Env: BUFFER_API_KEY (buat di https://publish.buffer.com/settings/api)
     FB_PAGE_TOKEN  (hanya dipakai kalau Halaman Facebook tidak terhubung di Buffer)
Hanya akun bernama berylholidays yang dipakai, jadi tidak mungkin tertukar dengan Best Cargo atau Trust Cargo.
Aman diulang: platform yang sudah punya ID di log.csv dilewati.
"""
import csv, datetime, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import buat, rencana  # noqa: E402

BUFFER, UNGGAH, GRAPH = "https://api.buffer.com", "https://uploads.buffer.com/uploads/url", "https://graph.facebook.com/v23.0"
RAW = "https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/beryl/hasil"
LAYANAN = {"ig": "instagram", "threads": "threads", "tiktok": "tiktok", "facebook": "facebook"}
WIB = datetime.timezone(datetime.timedelta(hours=7))


class Gagal(Exception):
    pass


def http(req):
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise Gagal(f"HTTP {e.code}: {e.read().decode(errors='replace')[:400]}") from None
    except (OSError, ValueError) as e:
        raise Gagal(f"jaringan: {e}") from None


def buffer(query, **variables):
    r = http(urllib.request.Request(BUFFER, data=json.dumps({"query": query, "variables": variables}).encode(), method="POST",
             headers={"Authorization": "Bearer " + os.environ["BUFFER_API_KEY"].strip(), "Content-Type": "application/json", "User-Agent": "beryl-post/1.0"}))
    if r.get("errors"):
        raise Gagal("; ".join(e.get("message", "?") for e in r["errors"])[:400])
    return r["data"]


def graph(method, path, token, **params):
    q = urllib.parse.urlencode({**params, "access_token": token})
    url = f"{GRAPH}/{path}"
    return http(urllib.request.Request(url + "?" + q) if method == "GET" else urllib.request.Request(url, data=q.encode(), method="POST"))


polos = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())


def akun():
    """{platform: ("buffer", id) | ("fb", id, token)} dan daftar masalah."""
    hasil, masalah = {}, []
    if os.environ.get("BUFFER_API_KEY", "").strip():
        try:
            for org in buffer("query{account{organizations{id}}}")["account"]["organizations"]:
                ch = buffer("query($i:ChannelsInput!){channels(input:$i){id name displayName service isDisconnected isLocked}}", i={"organizationId": org["id"]})["channels"]
                for c in ch:
                    k = next((k for k, v in LAYANAN.items() if v == c["service"]), None)
                    if not k or "berylholidays" not in polos(c["name"]) + " " + polos(c["displayName"]):
                        continue
                    if c["isDisconnected"] or c["isLocked"]:
                        masalah.append(f"{k}: akun di Buffer terputus atau terkunci, sambungkan ulang di Buffer")
                    else:
                        hasil[k] = ("buffer", c["id"], org["id"])
        except Gagal as e:
            masalah.append(f"Buffer: {e}")
    else:
        masalah.append("BUFFER_API_KEY belum ada")
    if "facebook" not in hasil and os.environ.get("FB_PAGE_TOKEN", "").strip():
        try:
            for p in graph("GET", "me/accounts", os.environ["FB_PAGE_TOKEN"].strip(), fields="id,name,tasks,access_token", limit=100)["data"]:
                if "berylholidays" in polos(p["name"]) and "CREATE_CONTENT" in p.get("tasks", []):
                    hasil["facebook"] = ("fb", p["id"], p["access_token"])
        except Gagal as e:
            masalah.append(f"Facebook: {e}")
    masalah += [f"{k}: akun berylholidays belum tersambung" for k in LAYANAN if k not in hasil]
    return hasil, masalah


BUAT = "mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on PostActionSuccess{post{id status}} ... on MutationError{message}}}"


ASET = {}


def aset_id(url, org):
    """Salin berkas ke Buffer lewat URL publik, kembalikan id aset yang siap dipakai."""
    if url not in ASET:
        r = http(urllib.request.Request(UNGGAH, data=json.dumps({"url": url, "metadata": {"name": url.rsplit("/", 1)[1], "organizationId": org}}).encode(), method="POST",
                 headers={"Authorization": "Bearer " + os.environ["BUFFER_API_KEY"].strip(), "Content-Type": "application/json", "Prefer": "wait=60", "User-Agent": "beryl-post/1.0"}))
        jeda = 5
        while r.get("status", "ready") != "ready":  # jawaban 200 = sudah siap, 202 = masih diproses
            if r["status"] != "processing" or jeda > 100:
                raise Gagal(f"Buffer tidak bisa menyiapkan {url}")
            time.sleep(jeda); jeda *= 2
            n = buffer("query($i:AssetsInput!){assets(input:$i){edges{node{id status}}}}", i={"organizationId": org, "ids": [r["id"]]})["assets"]["edges"]
            r = n[0]["node"] if n else r
        ASET[url] = r["id"]
    return ASET[url]


def isi_buffer(k, cid, p, media, video, waktu):
    """Daftar input createPost yang dicoba berurutan. media = {"id": ..} atau {"url": ..}"""
    aset = [{"video": {**media, **({"metadata": {"thumbnailOffset": 500}} if k in ("ig", "tiktok") else {})}}] if video else [{"image": media}]
    i = {"channelId": cid, "schedulingType": "automatic", "mode": "customScheduled", "dueAt": waktu.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
         "text": p["threads"][0] if k == "threads" else p[k], "assets": aset}
    if k == "ig":
        i["metadata"] = {"instagram": {"type": "reel" if video else "post", "shouldShareToFeed": True}}
    elif k == "facebook":
        i["metadata"] = {"facebook": {"type": "reel" if video else "post"}}
    elif k == "tiktok":
        i["metadata"] = {"tiktok": {"isBrandOrganic": True, **({} if video else {"title": p["tiktok_judul"]})}}
    else:
        i["metadata"] = {"threads": {"type": "post", "topic": p["topik_threads"]}}
    coba = [i]
    if k == "threads" and len(p["threads"]) > 1:
        u = {**{a: b for a, b in i.items() if a != "assets"}, "metadata": {"threads": {"type": "thread", "topic": p["topik_threads"],
             "thread": [{"text": t, **({"assets": [{x: media for x in aset[0]}]} if n == 0 else {})} for n, t in enumerate(p["threads"])]}}}
        coba = [u, i]
    return coba


def kirim_buffer(k, cid, org, p, url, video, waktu):
    berkas = url + (".mp4" if video else "-tt.jpg" if k == "tiktok" else ".jpg")
    try:
        media = {"id": aset_id(berkas, org)}
    except Gagal as e:
        print(f"  {k}: salin berkas ke Buffer gagal ({e}), dicoba lewat URL")
        media = {"url": berkas}
    coba = isi_buffer(k, cid, p, media, video, waktu)
    for n, x in enumerate(coba):
        r = buffer(BUAT, i=x)["createPost"]
        if r.get("post"):
            return "buffer:" + r["post"]["id"]
        if n == len(coba) - 1:
            raise Gagal(r.get("message", str(r)))
        print(f"  {k}: utas ditolak ({r.get('message')}), dicoba sebagai satu posting")


def kirim_fb(pid, tok, p, url, video, waktu):
    w = dict(published="false", scheduled_publish_time=int(waktu.timestamp()))
    if video:
        return "fb:" + graph("POST", f"{pid}/videos", tok, file_url=url + ".mp4", description=p["facebook"], **w)["id"]
    r = graph("POST", f"{pid}/photos", tok, url=url + ".jpg", message=p["facebook"], **w)
    return "fb:" + (r.get("post_id") or r["id"])


def tulis_log(rows):
    with open(rencana.LOG, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, rencana.KOLOM); w.writeheader(); w.writerows(rows)


def jadwalkan(tgl, coba):
    P = buat.muat(tgl)
    salah = buat.periksa(tgl, P)
    if salah:
        sys.exit("DITOLAK:\n- " + "\n- ".join(salah))
    A, masalah = ({}, []) if coba else akun()
    for m in masalah:
        print("PERHATIAN", m)
    if not coba and not A:
        sys.exit("BELUM ADA AKUN YANG TERSAMBUNG, tidak ada yang dijadwalkan")
    rows, gagal, sekarang = rencana.riwayat(), False, datetime.datetime.now(WIB)
    for p in P:
        slot, video, url = p["slot"], p["slot"] == "malam", f"{RAW}/{tgl}/{p['slot']}"
        jam = rencana.SLOT[slot][0]
        waktu = datetime.datetime.fromisoformat(f"{tgl}T{jam}:00").replace(tzinfo=WIB)
        if coba:
            print(f"\n{waktu:%d %b %H:%M} WIB [{slot}] {p['topik']}\n  IG: {p['ig'][:80]!r}\n  Threads: {len(p['threads'])} bagian\n  TikTok: {p['tiktok_judul']}")
            continue
        r = next((x for x in rows if x["tanggal"] == tgl and x["slot"] == slot), None)
        telat = (sekarang - waktu).total_seconds() / 60
        if telat > 90:
            print(f"[{slot}] dilewati, jam {jam} sudah lewat"); continue
        if telat > -15:
            waktu = sekarang + datetime.timedelta(minutes=15)  # batas minimal Facebook 10 menit
        for u in ([url + ".mp4"] if video else [url + ".jpg", url + "-tt.jpg"]):
            try:
                with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=30):
                    pass
            except OSError as e:
                sys.exit(f"berkas belum bisa dibuka: {u} ({e}). Push dulu ke main, tunggu sebentar, lalu ulangi.")
        if not r:
            s = p["spec"]
            r = dict.fromkeys(rencana.KOLOM, "") | dict(tanggal=tgl, slot=slot, jam=jam, layout="reel" if video else s["layout"], warna=s["musik"] if video else s["warna"],
                                                         foto=" ".join(buat.foto(p)), negara=p["negara"], topik=p["topik"])
        for k in LAYANAN:
            if r[k] or k not in A:
                continue
            try:
                r[k] = kirim_buffer(k, A[k][1], A[k][2], p, url, video, waktu) if A[k][0] == "buffer" else kirim_fb(A[k][1], A[k][2], p, url, video, waktu)
                print(f"[{slot}] {k}: terjadwal {waktu:%H:%M} WIB")
            except Gagal as e:
                gagal = True
                print(f"[{slot}] {k}: GAGAL, {e}")
            if r not in rows and any(r[x] for x in LAYANAN):
                rows.append(r)
            if r in rows:
                tulis_log(rows)
    if gagal:
        sys.exit(1)


def hasil(tgl):
    for r in rencana.riwayat():
        if r["tanggal"] != tgl:
            continue
        for k in LAYANAN:
            asal, _, i = r[k].partition(":")
            try:
                if asal == "buffer":
                    x = buffer("query($i:PostInput!){post(input:$i){status externalLink error{message}}}", i={"id": i})["post"]
                    st = f"{x['status']} {x.get('externalLink') or ''} {(x.get('error') or {}).get('message', '')}"
                else:
                    st = "dijadwalkan di Facebook" if asal == "fb" else "TIDAK TERJADWAL"
            except Gagal as e:
                st = f"tidak bisa dicek: {e}"
            print(f"[{r['slot']}] {k}: {st}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--cek" in sys.argv:
        A, m = akun()
        for k in LAYANAN:
            print(f"{k}: {'siap lewat ' + A[k][0] if k in A else 'BELUM'}")
        print("\n".join("PERHATIAN " + x for x in m))
    elif len(a) != 1:
        sys.exit(__doc__)
    elif "--hasil" in sys.argv:
        hasil(a[0])
    else:
        jadwalkan(a[0], "--coba" in sys.argv)
