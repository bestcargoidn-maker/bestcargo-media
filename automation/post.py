"""Publish one image post to Instagram and Threads via Meta's official APIs.

Usage: python3 post.py <public_image_url> <caption_ig.txt> <caption_threads.txt> [--dry-run]
Env: IG_ACCESS_TOKEN, THREADS_ACCESS_TOKEN (set in the project's cloud environment).
"""
import json, os, sys, time, urllib.parse, urllib.request

IG = "https://graph.instagram.com/v23.0"
TH = "https://graph.threads.net/v1.0"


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


def post_instagram(image_url, caption):
    tok = os.environ["IG_ACCESS_TOKEN"]
    me = call("GET", f"{IG}/me", {"fields": "user_id,username", "access_token": tok})
    uid = me["user_id"]
    c = call("POST", f"{IG}/{uid}/media", {"image_url": image_url, "caption": caption, "access_token": tok})
    wait_ready(IG, c["id"], tok)
    return call("POST", f"{IG}/{uid}/media_publish", {"creation_id": c["id"], "access_token": tok})


def post_threads(image_url, text):
    tok = os.environ["THREADS_ACCESS_TOKEN"]
    uid = call("GET", f"{TH}/me", {"fields": "id", "access_token": tok})["id"]
    c = call("POST", f"{TH}/{uid}/threads",
             {"media_type": "IMAGE", "image_url": image_url, "text": text, "access_token": tok})
    time.sleep(30)  # Meta recommends waiting before publishing
    return call("POST", f"{TH}/{uid}/threads_publish", {"creation_id": c["id"], "access_token": tok})


if __name__ == "__main__":
    url, ig_cap, th_cap = sys.argv[1], open(sys.argv[2]).read(), open(sys.argv[3]).read()
    if "--dry-run" in sys.argv:
        print("DRY RUN\nimage:", url, "\nIG:\n", ig_cap, "\nThreads:\n", th_cap)
        sys.exit(0)
    print("instagram:", post_instagram(url, ig_cap))
    print("threads:", post_threads(url, th_cap))
