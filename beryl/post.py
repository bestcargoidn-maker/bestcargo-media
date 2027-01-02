"""Terbitkan 5 posting Beryl Holidays: Instagram, Threads dan Halaman Facebook langsung lewat API Meta, TikTok lewat Buffer.

Usage: python3 -I beryl/post.py --cek                 cek token dan akun, tidak memposting
       python3 -I beryl/post.py <tanggal> [--coba]    jadwalkan Facebook dan TikTok; --coba hanya menampilkan rencana
       python3 -I beryl/post.py --sekarang            terbitkan Instagram dan Threads untuk slot yang jatuh tempo sekarang
       python3 -I beryl/post.py --hasil <tanggal>     status posting
Env: BERYL_IG_ACCESS_TOKEN, BERYL_THREADS_ACCESS_TOKEN (token akun @berylholidays, berlaku 60 hari)
     FB_PAGE_TOKEN (system user Meta yang punya akses ke Halaman Beryl Holidays), BUFFER_API_KEY (hanya TikTok)
API Meta tidak bisa menjadwalkan Instagram dan Threads, jadi keduanya diterbitkan tepat pada jamnya.
Hanya akun bernama berylholidays yang dipakai, jadi tidak mungkin tertukar dengan Best Cargo atau Trust Cargo.
Aman diulang: platform yang sudah punya ID di log.csv dilewati.
"""
import csv, datetime, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import buat, rencana  # noqa: E402

BUFFER, UNGGAH, GRAPH = "https://api.buffer.com", "https://uploads.buffer.com/uploads/url", "https://graph.facebook.com/v23.0"
IG, TH = "https://graph.instagram.com/v23.0", "https://graph.threads.net/v1.0"
RAW = "https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/beryl/hasil"
LAYANAN = ("ig", "threads", "tiktok", "facebook")
LANGSUNG = {"ig": ("BERYL_IG_ACCESS_TOKEN", IG, "user_id,username"), "threads": ("BERYL_THREADS_ACCESS_TOKEN", TH, "id,username")}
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


def graph(method, path, token, base=GRAPH, **params):
    q = urllib.parse.urlencode({**params, "access_token": token})
    url = f"{base}/{path}"
    return http(urllib.request.Request(url + "?" + q) if method == "GET" else urllib.request.Request(url, data=q.encode(), method="POST"))


polos = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())


def akun():
    """{platform: ("meta", id, token) | ("fb", id, token) | ("buffer", id, org)} dan daftar masalah."""
    hasil, masalah = {}, []
    ada = lambda v: os.environ.get(v, "").strip()
    for k, (var, base, kolom) in LANGSUNG.items():
        if not ada(var):
            masalah.append(f"{k}: {var} belum ada"); continue
        try:
            r = graph("GET", "me", ada(var), base, fields=kolom)
            if polos(r.get("username")) == "berylholidays":
                hasil[k] = ("meta", r.get("user_id") or r["id"], ada(var))
            else:
                masalah.append(f"{k}: token ini milik @{r.get('username')}, bukan @berylholidays, jadi tidak dipakai")
        except Gagal as e:
            masalah.append(f"{k}: {'token kedaluwarsa atau salah, buat token baru' if '190' in str(e) else e}")
    if not ada("BUFFER_API_KEY"):
        masalah.append("tiktok: BUFFER_API_KEY belum ada")
    else:
        try:
            for org in buffer("query{account{organizations{id}}}")["account"]["organizations"]:
                for c in buffer("query($i:ChannelsInput!){channels(input:$i){id name displayName service isDisconnected isLocked}}", i={"organizationId": org["id"]})["channels"]:
                    if c["service"] != "tiktok" or "berylholidays" not in polos(c["name"]) + " " + polos(c["displayName"]):
                        continue
                    if c["isDisconnected"] or c["isLocked"]:
                        masalah.append("tiktok: akun di Buffer terputus atau terkunci, sambungkan ulang di Buffer")
                    else:
                        hasil["tiktok"] = ("buffer", c["id"], org["id"])
            if "tiktok" not in hasil:
                masalah.append("tiktok: akun berylholidays belum terhubung di Buffer")
        except Gagal as e:
            masalah.append(f"tiktok, Buffer: {e}")
    if not ada("FB_PAGE_TOKEN"):
        masalah.append("facebook: FB_PAGE_TOKEN belum ada")
    else:
        try:
            for p in graph("GET", "me/accounts", ada("FB_PAGE_TOKEN"), fields="id,name,tasks,access_token", limit=100)["data"]:
                if "berylholidays" in polos(p["name"]) and "CREATE_CONTENT" in p.get("tasks", []):
                    hasil["facebook"] = ("fb", p["id"], p["access_token"])
            if "facebook" not in hasil:
                masalah.append("facebook: system user belum punya akses konten ke Halaman Beryl Holidays")
        except Gagal as e:
            masalah.append(f"facebook: {e}")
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


def kirim_buffer(cid, org, p, url, video, waktu):
    berkas = url + (".mp4" if video else "-tt.jpg")
    try:
        media = {"id": aset_id(berkas, org)}
    except Gagal as e:
        print(f"  tiktok: salin berkas ke Buffer gagal ({e}), dicoba lewat URL")
        media = {"url": berkas}
    r = buffer(BUAT, i={"channelId": cid, "schedulingType": "automatic", "mode": "customScheduled",
                        "dueAt": waktu.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"), "text": p["tiktok"],
                        "assets": [{"video": {**media, "metadata": {"thumbnailOffset": 500}}} if video else {"image": media}],
                        "metadata": {"tiktok": {"isBrandOrganic": True, **({} if video else {"title": p["tiktok_judul"]})}}})["createPost"]
    if not r.get("post"):
        raise Gagal(r.get("message", str(r)))
    return "buffer:" + r["post"]["id"]


def siap(base, cid, tok, kolom):
    for _ in range(40):
        st = graph("GET", cid, tok, base, fields=kolom).get(kolom)
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            raise Gagal(f"Meta tidak bisa memproses berkas ({st})")
        time.sleep(5)
    raise Gagal("berkas terlalu lama diproses Meta")


def kirim_ig(uid, tok, p, url, video):
    isi = dict(media_type="REELS", video_url=url + ".mp4", cover_url=url + ".jpg", share_to_feed="true") if video else dict(image_url=url + ".jpg")
    c = graph("POST", f"{uid}/media", tok, IG, caption=p["ig"], **isi)["id"]
    siap(IG, c, tok, "status_code")
    return "ig:" + graph("POST", f"{uid}/media_publish", tok, IG, creation_id=c)["id"]


def kirim_threads(uid, tok, p, url, video):
    """Bagian pertama dengan gambar atau video, bagian berikutnya sebagai balasan (utas)."""
    awal = None
    for n, teks in enumerate(p["threads"]):
        try:
            isi = dict(media_type="TEXT", reply_to_id=akhir) if n else dict(topic_tag=p["topik_threads"], **(
                dict(media_type="VIDEO", video_url=url + ".mp4") if video else dict(media_type="IMAGE", image_url=url + ".jpg")))
            c = graph("POST", f"{uid}/threads", tok, TH, text=teks, **isi)["id"]
            siap(TH, c, tok, "status")
            akhir = graph("POST", f"{uid}/threads_publish", tok, TH, creation_id=c)["id"]
            awal = awal or akhir
        except Gagal as e:
            if not awal:
                raise
            print(f"  threads: bagian {n + 1} tidak terkirim ({e}), bagian pertama sudah terbit"); break
    return "threads:" + awal


def kirim_fb(pid, tok, p, url, video, waktu):
    w = dict(published="false", scheduled_publish_time=int(waktu.timestamp()))
    if video:
        return "fb:" + graph("POST", f"{pid}/videos", tok, file_url=url + ".mp4", description=p["facebook"], **w)["id"]
    r = graph("POST", f"{pid}/photos", tok, url=url + ".jpg", message=p["facebook"], **w)
    return "fb:" + (r.get("post_id") or r["id"])


def tulis_log(rows):
    with open(rencana.LOG, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, rencana.KOLOM); w.writeheader(); w.writerows(rows)


def baris(rows, tgl, p):
    """Baris log untuk slot ini, dibuat kalau belum ada."""
    r = next((x for x in rows if x["tanggal"] == tgl and x["slot"] == p["slot"]), None)
    if not r:
        s, video = p["spec"], p["slot"] == "malam"
        r = dict.fromkeys(rencana.KOLOM, "") | dict(tanggal=tgl, slot=p["slot"], jam=rencana.SLOT[p["slot"]][0], layout="reel" if video else s["layout"],
                                                     warna=s["musik"] if video else s["warna"], foto=" ".join(buat.foto(p)), negara=p["negara"], topik=p["topik"])
        rows.append(r)
    return r


def cek_berkas(url, video):
    for u in ([url + ".mp4", url + ".jpg"] if video else [url + ".jpg", url + "-tt.jpg"]):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=30):
                pass
        except OSError as e:
            sys.exit(f"berkas belum bisa dibuka: {u} ({e}). Push dulu ke main, tunggu sebentar, lalu ulangi.")


def jam_slot(tgl, slot):
    return datetime.datetime.fromisoformat(f"{tgl}T{rencana.SLOT[slot][0]}:00").replace(tzinfo=WIB)


def kirim(platform, tgl, P, A, waktu_untuk):
    """Kirim tiap slot ke platform yang diminta. Log ditulis setelah setiap kiriman berhasil."""
    rows, gagal = rencana.riwayat(), False
    for p in P:
        slot, video, url = p["slot"], p["slot"] == "malam", f"{RAW}/{tgl}/{p['slot']}"
        waktu = waktu_untuk(slot)
        if not waktu:
            continue
        cek_berkas(url, video)
        r = baris(rows, tgl, p)
        tulis_log(rows)
        for k in platform:
            if r[k] or k not in A:
                continue
            _, i, t = A[k]
            try:
                r[k] = {"ig": lambda: kirim_ig(i, t, p, url, video), "threads": lambda: kirim_threads(i, t, p, url, video),
                        "facebook": lambda: kirim_fb(i, t, p, url, video, waktu), "tiktok": lambda: kirim_buffer(i, t, p, url, video, waktu)}[k]()
                print(f"[{slot}] {k}: " + ("terbit" if k in LANGSUNG else f"terjadwal {waktu:%H:%M} WIB"))
            except Gagal as e:
                gagal = True
                print(f"[{slot}] {k}: GAGAL, {e}")
            tulis_log(rows)
    return gagal


def muat(tgl):
    P = buat.muat(tgl)
    salah = buat.periksa(tgl, P)
    if salah:
        sys.exit("DITOLAK:\n- " + "\n- ".join(salah))
    return P


def jadwalkan(tgl, coba):
    P = muat(tgl)
    if coba:
        for p in P:
            print(f"\n{jam_slot(tgl, p['slot']):%d %b %H:%M} WIB [{p['slot']}] {p['topik']}\n  IG: {p['ig'][:80]!r}\n  Threads: {len(p['threads'])} bagian\n  TikTok: {p['tiktok_judul']}")
        return
    A, masalah = akun()
    for m in masalah:
        print("PERHATIAN", m)
    if not A:
        sys.exit("BELUM ADA AKUN YANG TERSAMBUNG, tidak ada yang dijadwalkan")
    sekarang = datetime.datetime.now(WIB)

    def waktu(slot):
        w = jam_slot(tgl, slot)
        if sekarang - w > datetime.timedelta(minutes=90):
            print(f"[{slot}] dilewati, jamnya sudah lewat"); return None
        return max(w, sekarang + datetime.timedelta(minutes=15))  # batas minimal Facebook 10 menit
    if kirim(("facebook", "tiktok"), tgl, P, A, waktu):
        sys.exit(1)


def sekarang():
    kini = datetime.datetime.now(WIB)
    tgl = f"{kini:%Y-%m-%d}"
    tempo = {s for s in rencana.SLOT if -10 <= (kini - jam_slot(tgl, s)).total_seconds() / 60 <= 90}
    if not tempo:
        sys.exit("tidak ada slot yang jatuh tempo sekarang")
    if not os.path.exists(os.path.join(HERE, "antrean", tgl + ".json")):
        sys.exit(f"BELUM ADA KONTEN untuk {tgl}")
    P = muat(tgl)
    A, masalah = akun()
    for m in masalah:
        if m.startswith(tuple(LANGSUNG)):
            print("PERHATIAN", m)
    if not set(A) & set(LANGSUNG):
        sys.exit("INSTAGRAM DAN THREADS BELUM TERSAMBUNG")
    if kirim(tuple(LANGSUNG), tgl, P, A, lambda s: kini if s in tempo else None):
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
                    st = {"fb": "dijadwalkan di Facebook", "ig": "terbit", "threads": "terbit"}.get(asal, "BELUM TERBIT")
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
    elif "--sekarang" in sys.argv:
        sekarang()
    elif len(a) != 1:
        sys.exit(__doc__)
    elif "--hasil" in sys.argv:
        hasil(a[0])
    else:
        jadwalkan(a[0], "--coba" in sys.argv)
