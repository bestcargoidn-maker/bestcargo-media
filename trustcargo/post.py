"""Trust Cargo: publish one image post to Instagram and Threads via Meta's official APIs.

Usage: python3 post.py <public_image_url> <caption_ig.txt> <caption_threads.txt> [--dry-run]
       python3 post.py --reel <public_mp4_url> <caption_ig.txt> <caption_threads.txt> [--dry-run]
Env: TRUST_IG_ACCESS_TOKEN, TRUST_THREADS_ACCESS_TOKEN (Threads dilewati kalau token belum ada) (set in the project's cloud environment).
"""
import json, os, sys, time, urllib.parse, urllib.request

IG_LOGIN = "https://graph.instagram.com/v23.0"  # token IGAA... (Instagram Login)
IG_FB = "https://graph.facebook.com/v23.0"      # token EAA... (Facebook Login for Business / system user)
IG_USER_ID = os.environ.get("TRUST_IG_USER_ID", "17841466185559499")  # @trustcargo.id
TH = "https://graph.threads.net/v1.0"
# Topik Threads yang diizinkan (ejaan persis dari pemilik). Baris pertama th.txt: "TOPIK: <salah satu>".
THREADS_TOPICS = ["Cargo Import", "Cargo", "Jasa Ekspedisi", "Jastip", "Alipay", "WeChat Pay", "Baht", "Money Changer", "Tukar Uang", "Ekspedisi Terpercaya"]
TOPIC = {}


def split_topic(text):
    """Ambil baris 'TOPIK: ...' dari awal caption Threads; kembalikan (topik, teks tanpa baris itu)."""
    first, _, rest = text.lstrip().partition("\n")
    if first.upper().startswith("TOPIK:"):
        t = first.split(":", 1)[1].strip()
        if t not in THREADS_TOPICS:
            raise ValueError(f"topik Threads '{t}' tidak ada di daftar {THREADS_TOPICS}")
        return t, rest.lstrip("\n")
    return None, text


def topic_params():
    return {"topic_tag": TOPIC["t"]} if TOPIC.get("t") else {}


def call(method, url, params):
    data = urllib.parse.urlencode(params).encode()
    if method == "GET":
        req = urllib.request.Request(url + "?" + data.decode())
    else:
        req = urllib.request.Request(url, data=data, method="POST")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def wait_ready(base, cid, token, field="status_code"):
    for _ in range(30):
        st = call("GET", f"{base}/{cid}", {"fields": field, "access_token": token}).get(field)
        if st == "FINISHED":
            return
        if st == "ERROR":
            raise RuntimeError(f"container {cid} error")
        time.sleep(5)
    raise TimeoutError(cid)


def ig_target():
    """Pick the Instagram API host from the token type: EAA... -> graph.facebook.com, else graph.instagram.com."""
    tok = os.environ["TRUST_IG_ACCESS_TOKEN"].strip()
    if tok.startswith("EA"):
        return IG_FB, IG_USER_ID, tok
    uid = call("GET", f"{IG_LOGIN}/me", {"fields": "user_id", "access_token": tok})["user_id"]
    return IG_LOGIN, uid, tok


def post_instagram(image_url, caption):
    IG, uid, tok = ig_target()
    c = call("POST", f"{IG}/{uid}/media", {"image_url": image_url, "caption": caption, "access_token": tok})
    wait_ready(IG, c["id"], tok)
    return call("POST", f"{IG}/{uid}/media_publish", {"creation_id": c["id"], "access_token": tok})


def post_threads(image_url, text):
    tok = os.environ["TRUST_THREADS_ACCESS_TOKEN"]
    uid = call("GET", f"{TH}/me", {"fields": "id", "access_token": tok})["id"]
    c = call("POST", f"{TH}/{uid}/threads",
             {"media_type": "IMAGE", "image_url": image_url, "text": text, "access_token": tok, **topic_params()})
    time.sleep(30)  # Meta recommends waiting before publishing
    return call("POST", f"{TH}/{uid}/threads_publish", {"creation_id": c["id"], "access_token": tok})


def post_threads_utas(image_url, parts):
    """Threads chain (utas): first part with image, each next part as a reply to the previous one."""
    tok = os.environ["TRUST_THREADS_ACCESS_TOKEN"]
    uid = call("GET", f"{TH}/me", {"fields": "id", "access_token": tok})["id"]
    ids, prev = [], None
    for i, text in enumerate(parts):
        params = {"text": text, "access_token": tok}
        if i == 0:
            params.update(topic_params())
        if i == 0 and image_url:
            params.update(media_type="IMAGE", image_url=image_url)
        else:
            params["media_type"] = "TEXT"
        if prev:
            params["reply_to_id"] = prev
        c = call("POST", f"{TH}/{uid}/threads", params)
        time.sleep(30)
        prev = call("POST", f"{TH}/{uid}/threads_publish", {"creation_id": c["id"], "access_token": tok})["id"]
        ids.append(prev)
    return ids


def reel_cover(video_url):
    """Sampul berjudul ada di sebelah mp4 (nama sama, .jpg). None kalau tidak ada."""
    url = video_url.rsplit(".", 1)[0] + ".jpg"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30) as r:
            return url if r.status == 200 else None
    except OSError:
        return None


def post_instagram_reel(video_url, caption):
    IG, uid, tok = ig_target()
    params = {"media_type": "REELS", "video_url": video_url, "caption": caption, "share_to_feed": "true", "access_token": tok}
    cover = reel_cover(video_url)
    try:
        c = call("POST", f"{IG}/{uid}/media", {**params, "cover_url": cover} if cover else params)
        wait_ready(IG, c["id"], tok)
    except (OSError, RuntimeError) as e:
        if not cover:
            raise
        print("sampul ditolak, diulang tanpa sampul (belum ada yang terbit):", e)
        cover = None
        c = call("POST", f"{IG}/{uid}/media", params)
        wait_ready(IG, c["id"], tok)
    print("sampul:", cover or "frame pertama video")
    return call("POST", f"{IG}/{uid}/media_publish", {"creation_id": c["id"], "access_token": tok})


def post_threads_video(video_url, text):
    tok = os.environ["TRUST_THREADS_ACCESS_TOKEN"]
    uid = call("GET", f"{TH}/me", {"fields": "id", "access_token": tok})["id"]
    c = call("POST", f"{TH}/{uid}/threads",
             {"media_type": "VIDEO", "video_url": video_url, "text": text, "access_token": tok, **topic_params()})
    wait_ready(TH, c["id"], tok, field="status")
    return call("POST", f"{TH}/{uid}/threads_publish", {"creation_id": c["id"], "access_token": tok})


if __name__ == "__main__":
    if "--reel" in sys.argv:
        a = [x for x in sys.argv[1:] if not x.startswith("--")]
        url, ig_cap, th_cap = a[0], open(a[1]).read(), open(a[2]).read()
        TOPIC["t"], th_cap = split_topic(th_cap)
        if "--dry-run" in sys.argv:
            print("DRY RUN reel", url, "sampul:", reel_cover(url)); sys.exit(0)
        print("instagram reel:", post_instagram_reel(url, ig_cap))
        print("threads video:", post_threads_video(url, th_cap))
        sys.exit(0)
    url, ig_cap, th_cap = sys.argv[1], open(sys.argv[2]).read(), open(sys.argv[3]).read()
    TOPIC["t"], th_cap = split_topic(th_cap)
    if "--dry-run" in sys.argv:
        print("DRY RUN\nimage:", url, "\nIG:\n", ig_cap, "\nThreads topik:", TOPIC.get("t"), "\nThreads:\n", th_cap)
        sys.exit(0)
    print("instagram:", post_instagram(url, ig_cap))
    if not os.environ.get("TRUST_THREADS_ACCESS_TOKEN", "").strip():
        print("threads: DILEWATI (TRUST_THREADS_ACCESS_TOKEN belum ada)"); sys.exit(0)
    if "\n---\n" in th_cap:  # utas: parts separated by a line with ---
        print("threads utas:", post_threads_utas(url, [x.strip() for x in th_cap.split("\n---\n") if x.strip()]))
    else:
        print("threads:", post_threads(url, th_cap))
