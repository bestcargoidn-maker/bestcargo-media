"""Publish one video (or image) to the @bestcargo.id Instagram Story via the official Graph API.

Usage: python3 post_story.py <public_mp4_or_png_url> [--dry-run]
Env: IG_ACCESS_TOKEN. Reuses the token/host logic of ../post.py.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from post import call, wait_ready, ig_target

url = sys.argv[1]
if "--dry-run" in sys.argv:
    print("DRY RUN story", url); sys.exit(0)
IG, uid, tok = ig_target()
key = "video_url" if url.lower().endswith(".mp4") else "image_url"
c = call("POST", f"{IG}/{uid}/media", {"media_type": "STORIES", key: url, "access_token": tok})
wait_ready(IG, c["id"], tok)
print("instagram story:", call("POST", f"{IG}/{uid}/media_publish", {"creation_id": c["id"], "access_token": tok}))
