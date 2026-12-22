"""Salin postingan baru Instagram (foto, carousel, Reels) ke Halaman Facebook brand yang sama.

Pakai: python3 -I facebook/sync.py bestcargo|trustcargo [--check | --dry-run]
  --check    hanya cek izin token dan Halaman, tidak memposting
  --dry-run  tampilkan yang akan diposting, tidak memposting
Env: FB_PAGE_TOKEN (pengguna sistem dengan pages_manage_posts, pages_read_engagement, pages_show_list),
     IG_ACCESS_TOKEN / TRUST_IG_ACCESS_TOKEN untuk membaca Instagram.
Anti dobel: ID IG yang ada di facebook/log_<brand>.csv dilewati, begitu juga caption yang sudah tampil di
Halaman (misalnya karena fitur berbagi otomatis dari Instagram menyala). Story tidak disalin.
"""
import csv, json, os, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

API = "https://graph.facebook.com/v23.0"
HERE = os.path.dirname(os.path.abspath(__file__))
START = datetime(2026, 12, 22, 16, 0, tzinfo=timezone.utc)  # postingan sebelum fitur ini dibuat tidak disalin
MAX_AGE = timedelta(days=3)
MAX_PER_RUN = 5
BRANDS = {
    "bestcargo": {"page": "1500616363139601", "ig": "17841403530906197", "ig_token": "IG_ACCESS_TOKEN"},
    "trustcargo": {"page": "1566009683270320", "ig": "17841466185559499", "ig_token": "TRUST_IG_ACCESS_TOKEN"},
}


def call(method, path, token, **params):
    data = urllib.parse.urlencode({**params, "access_token": token}).encode()
    url = f"{API}/{path}"
    req = urllib.request.Request(url + "?" + data.decode()) if method == "GET" else \
        urllib.request.Request(url, data=data, method=method)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        try:
            err = json.loads(body)["error"]
            body = f"kode {err.get('code')}: {err.get('message')}"
        except (ValueError, KeyError):
            pass
        raise RuntimeError(f"{method} {path.split('?')[0]} gagal, {body}") from None


def norm(text):
    return " ".join((text or "").split())


def log_path(brand):
    return os.path.join(HERE, f"log_{brand}.csv")


def logged_ids(brand):
    if not os.path.exists(log_path(brand)):
        return set()
    with open(log_path(brand), newline="") as f:
        return {row["ig_id"] for row in csv.DictReader(f)}


def write_log(brand, media, fb_id):
    new = not os.path.exists(log_path(brand))
    with open(log_path(brand), "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["waktu_ig", "ig_id", "fb_id", "ig_link"])
        w.writerow([media["timestamp"], media["id"], fb_id, media.get("permalink", "")])


def page_access(page, token):
    """Kembalikan (token Halaman, daftar masalah izin)."""
    problems = []
    granted = {p["permission"] for p in call("GET", "me/permissions", token)["data"] if p["status"] == "granted"}
    for need in ("pages_manage_posts", "pages_read_engagement", "pages_show_list"):
        if need not in granted:
            problems.append(f"token belum punya izin {need}")
    pages = {p["id"]: p for p in call("GET", "me/accounts", token, fields="id,name,tasks,access_token", limit=100)["data"]}
    p = pages.get(page)
    if not p:
        return None, problems + [f"pengguna sistem belum diberi akses ke Halaman {page}"]
    if "CREATE_CONTENT" not in p.get("tasks", []):
        problems.append(f"pengguna sistem belum punya izin Konten di Halaman {p['name']}")
    return p.get("access_token"), problems


def publish(page, tok, m):
    caption = m.get("caption") or ""
    kind = m["media_type"]
    if kind == "VIDEO":
        return call("POST", f"{page}/videos", tok, file_url=m["media_url"], description=caption)["id"]
    if kind == "CAROUSEL_ALBUM":
        photos = [c["media_url"] for c in m["children"]["data"] if c["media_type"] == "IMAGE"]
        if not photos:
            raise RuntimeError("carousel tanpa foto, tidak didukung")
        ids = [call("POST", f"{page}/photos", tok, url=u, published="false")["id"] for u in photos]
        attached = {f"attached_media[{i}]": json.dumps({"media_fbid": x}) for i, x in enumerate(ids)}
        return call("POST", f"{page}/feed", tok, message=caption, **attached)["id"]
    r = call("POST", f"{page}/photos", tok, url=m["media_url"], message=caption)
    return r.get("post_id") or r["id"]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or args[0] not in BRANDS:
        sys.exit(__doc__)
    brand, cfg = args[0], BRANDS[args[0]]
    token = os.environ.get("FB_PAGE_TOKEN", "").strip()
    if not token:
        print("facebook: DILEWATI (FB_PAGE_TOKEN belum ada)")
        return
    tok, problems = page_access(cfg["page"], token)
    if problems:
        sys.exit("facebook: IZIN KURANG\n- " + "\n- ".join(problems))
    if "--check" in sys.argv:
        print(f"facebook: izin {brand} lengkap")
        return

    media = call("GET", f"{cfg['ig']}/media", os.environ[cfg["ig_token"]].strip(), limit=15,
                 fields="id,timestamp,media_type,media_url,permalink,caption,children{media_type,media_url}")["data"]
    since = max(START, datetime.now(timezone.utc) - MAX_AGE)
    done = logged_ids(brand)
    todo = [m for m in media if m["id"] not in done
            and datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z") >= since]
    todo = sorted(todo, key=lambda m: m["timestamp"])[:MAX_PER_RUN]
    if not todo:
        print("facebook: tidak ada postingan IG baru")
        return
    posts = call("GET", f"{cfg['page']}/posts", tok, fields="id,message", limit=50)["data"]
    on_page = {norm(p["message"]): p["id"] for p in posts if p.get("message")}

    failed = False
    for m in todo:
        title = norm(m.get("caption"))[:60]
        existing = on_page.get(norm(m.get("caption"))) if m.get("caption") else None
        if "--dry-run" in sys.argv:
            print("DRY RUN", "sudah ada" if existing else "akan diposting", m["media_type"], m["permalink"], title)
            continue
        if existing:
            write_log(brand, m, existing)
            print("facebook: sudah ada di Halaman, dicatat saja:", existing, title)
            continue
        try:
            fb_id = publish(cfg["page"], tok, m)
        except (RuntimeError, OSError, KeyError) as e:
            failed = True
            print("facebook: GAGAL", m["permalink"], e)
            continue
        write_log(brand, m, fb_id)
        print("facebook: terposting", fb_id, title)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
