"""Auto-boost the best recent Trust Cargo Reel, separately from Best Cargo (own campaign, own budget, same ad account).

Usage: python3 -I trustcargo/boost.py [--dry-run | --check]
Env: TRUST_IG_ACCESS_TOKEN (insights), META_ADS_TOKEN (ads_management), META_AD_ACCOUNT_ID (digits only), TRUST_FB_PAGE_ID
Rules:
- One campaign "Trust Cargo Auto Boost" with campaign budget (CBO) = DAILY_BUDGET_IDR. Never higher.
- Every BOOST_EVERY_DAYS days pick the best cargo REELS (only Reels, never feed posts) from the last 14 days (not a holiday greeting,
  not already boosted), pause the previous ad set, start a new ad set + ad for the winner.
- Holiday greetings are never boosted. Each Reel is advertised for at most MAX_BOOST_DAYS days: every ad set gets an
  end_time, so Meta stops it on time even if this script does not run.
- State in boost_log.csv.
"""
import csv, datetime as dt, json, os, sys, urllib.parse, urllib.request

DAILY_BUDGET_IDR = 80000           # owner (22 Dec 2026): Rp80.000 per day for Trust Cargo
BOOST_EVERY_DAYS = 3
MAX_BOOST_DAYS = 5                 # owner (22 Dec 2026): each Reel is advertised for at most 5 days
CAMPAIGN = "Trust Cargo Auto Boost"
IG_USERNAME = "trustcargo.id"
WIB = dt.timezone(dt.timedelta(hours=7))
IG = "https://graph.instagram.com/v23.0"
FB = "https://graph.facebook.com/v23.0"
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "boost_log.csv")
POSTLOG = os.path.join(HERE, "reels", "reels_log.csv")  # owner: ONLY Reels videos are boosted
# Same scope as Best Cargo: cargo/jastip Reels only, no currency exchange or payment services, no holiday greetings, no tests.
SKIP_WORDS = ("money", "tukar", "kurs", "valas", "baht", "alipay", "wechat", "hari besar", "ucapan", "uji")
DRY = "--dry-run" in sys.argv


def call(method, url, params):
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url + ("?" + data.decode() if method == "GET" else ""),
                                 data=None if method == "GET" else data, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {url.split('?')[0]} -> {e.code}: {e.read().decode()[:500]}")


def ig_base(tok):
    return FB if tok.startswith("EA") else IG


def today():
    return (dt.datetime.now(WIB)).date()


def read_csv(p):
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []


def score(media_id, tok):
    base = ig_base(tok)
    try:
        d = call("GET", f"{base}/{media_id}/insights", {"metric": "reach,saved,shares,likes,comments", "access_token": tok})
        m = {x["name"]: x["values"][0]["value"] if "values" in x else x.get("total_value", {}).get("value", 0) for x in d["data"]}
    except RuntimeError:
        m = call("GET", f"{base}/{media_id}", {"fields": "like_count,comments_count", "access_token": tok})
        m = {"likes": m.get("like_count", 0), "comments": m.get("comments_count", 0)}
    return m.get("reach", 0) * 0.02 + m.get("likes", 0) + 3 * m.get("comments", 0) + 4 * m.get("saved", 0) + 4 * m.get("shares", 0), m


def check():
    tok, acct = os.environ["META_ADS_TOKEN"], "act_" + os.environ["META_AD_ACCOUNT_ID"].replace("act_", "")
    a = call("GET", f"{FB}/{acct}", {"fields": "name,currency,account_status,disable_reason,funding_source_details", "access_token": tok})
    print("Akun iklan:", a.get("name"), "| mata uang:", a.get("currency"), "| status:", a.get("account_status"),
          "(1=aktif) | metode bayar:", "ada" if a.get("funding_source_details") else "TIDAK TERBACA")
    accts = call("GET", f"{FB}/{acct}/connected_instagram_accounts", {"fields": "id,username", "access_token": tok})["data"]
    print("IG terhubung ke akun iklan:", [x.get("username") for x in accts] or "TIDAK ADA")
    print("@" + IG_USERNAME, "siap diiklankan:", "YA" if IG_USERNAME in [x.get("username") for x in accts] else "BELUM")
    if not os.environ.get("TRUST_FB_PAGE_ID"):
        print("Page: TRUST_FB_PAGE_ID belum diisi")
        return
    try:
        pg = call("GET", f"{FB}/{os.environ['TRUST_FB_PAGE_ID']}", {"fields": "name", "access_token": tok})
        print("Page:", pg.get("name"))
    except RuntimeError as e:
        print("Page tidak terbaca:", e)
    if a.get("currency") != "IDR":
        print("PERINGATAN: mata uang bukan IDR, budget harus disesuaikan sebelum boost dijalankan.")


def find_campaign(acct, tok):
    camps = call("GET", f"{FB}/{acct}/campaigns", {"fields": "id,name,daily_budget,effective_status", "access_token": tok, "limit": 100})["data"]
    return next((c for c in camps if c["name"] == CAMPAIGN), None)


def enforce_max_days():
    """Every active ad set in the campaign must end within MAX_BOOST_DAYS of its start."""
    tok, acct = os.environ["META_ADS_TOKEN"], "act_" + os.environ["META_AD_ACCOUNT_ID"].replace("act_", "")
    camp = find_campaign(acct, tok)
    if not camp:
        return
    now = dt.datetime.now(WIB)
    for a in call("GET", f"{FB}/{camp['id']}/adsets", {"fields": "id,name,effective_status,start_time,end_time", "access_token": tok, "limit": 100})["data"]:
        if a["effective_status"] != "ACTIVE":
            continue
        limit = dt.datetime.strptime(a["start_time"], "%Y-%m-%dT%H:%M:%S%z") + dt.timedelta(days=MAX_BOOST_DAYS)
        end = dt.datetime.strptime(a["end_time"], "%Y-%m-%dT%H:%M:%S%z") if a.get("end_time") else None
        if now >= limit:
            if not DRY:
                call("POST", f"{FB}/{a['id']}", {"status": "PAUSED", "access_token": tok})
            print(f"Sudah {MAX_BOOST_DAYS} hari, dihentikan: {a['name']}")
            continue
        if end is None or end > limit:
            if not DRY:
                call("POST", f"{FB}/{a['id']}", {"end_time": int(limit.timestamp()), "access_token": tok})
            end = limit
        print(f"Sedang jalan: {a['name']}, berhenti otomatis {end.astimezone(WIB):%Y-%m-%d %H:%M} WIB")


def main():
    enforce_max_days()
    boosts = read_csv(LOG)
    if boosts:
        last = dt.date.fromisoformat(boosts[-1]["tanggal"])
        if (today() - last).days < BOOST_EVERY_DAYS:
            print(f"Boost terakhir {last}, belum {BOOST_EVERY_DAYS} hari. Tidak ada perubahan.")
            return
    boosted = {b["ig_media_id"] for b in boosts}
    holidays = {r["tanggal"] for r in read_csv(os.path.join(HERE, "..", "automation", "data", "hari_besar.csv"))}
    week_ago = today() - dt.timedelta(days=14)
    cands = [r for r in read_csv(POSTLOG)
             if r["ig_id"] and r["ig_id"] not in boosted and r["tanggal"] not in holidays
             and dt.date.fromisoformat(r["tanggal"]) >= week_ago
             and not any(w in r["topik"].lower() for w in SKIP_WORDS)]
    if not cands:
        print("Tidak ada Reels kargo baru yang layak di-boost; boost yang sedang jalan dibiarkan.")
        return
    igtok = os.environ["TRUST_IG_ACCESS_TOKEN"].strip()
    scored = sorted(((score(r["ig_id"], igtok), r) for r in cands), key=lambda x: -x[0][0])
    (best_score, metrics), best = scored[0]
    print("Pemenang:", best["tanggal"], best["topik"], metrics)
    if DRY:
        return

    tok, acct, page = os.environ["META_ADS_TOKEN"], "act_" + os.environ["META_AD_ACCOUNT_ID"].replace("act_", ""), os.environ["TRUST_FB_PAGE_ID"]
    cur = call("GET", f"{FB}/{acct}", {"fields": "currency", "access_token": tok}).get("currency")
    if cur != "IDR":
        raise RuntimeError(f"Mata uang akun iklan {cur}, bukan IDR. Boost dibatalkan supaya batas Rp100rb/hari tidak salah.")
    accts = call("GET", f"{FB}/{acct}/connected_instagram_accounts", {"fields": "id,username", "access_token": tok})["data"]
    ig_user = next((a["id"] for a in accts if a.get("username") == IG_USERNAME), None)  # never fall back to another brand
    if not ig_user:
        raise RuntimeError("Akun IG @trustcargo.id belum terhubung ke akun iklan (Business Settings > Akun Instagram > Tetapkan akun iklan).")

    # creative first: if Meta rejects the Reel, nothing else is touched
    creative = call("POST", f"{FB}/{acct}/adcreatives", {
        "name": f"Creative {best['tanggal']}", "object_id": page, "instagram_user_id": ig_user,
        "source_instagram_media_id": best["ig_id"], "access_token": tok})

    # campaign with hard cap (reuse if exists)
    camp = find_campaign(acct, tok)
    if not camp:
        camp = call("POST", f"{FB}/{acct}/campaigns", {
            "name": CAMPAIGN, "objective": "OUTCOME_ENGAGEMENT", "status": "ACTIVE",
            "special_ad_categories": "[]", "daily_budget": DAILY_BUDGET_IDR,
            "bid_strategy": "LOWEST_COST_WITHOUT_CAP", "access_token": tok})
    elif int(camp.get("daily_budget") or 0) > DAILY_BUDGET_IDR:
        call("POST", f"{FB}/{camp['id']}", {"daily_budget": DAILY_BUDGET_IDR, "access_token": tok})

    # pause all running ad sets in this campaign so only the new winner spends
    for a in call("GET", f"{FB}/{camp['id']}/adsets", {"fields": "id,effective_status", "access_token": tok, "limit": 100})["data"]:
        if a["effective_status"] == "ACTIVE":
            call("POST", f"{FB}/{a['id']}", {"status": "PAUSED", "access_token": tok})

    adset = call("POST", f"{FB}/{acct}/adsets", {
        "name": f"Boost {best['tanggal']} {best['topik']}"[:100], "campaign_id": camp["id"], "status": "ACTIVE",
        "end_time": int((dt.datetime.now(WIB) + dt.timedelta(days=MAX_BOOST_DAYS)).timestamp()),
        "billing_event": "IMPRESSIONS", "optimization_goal": "POST_ENGAGEMENT", "destination_type": "ON_POST",
        "promoted_object": json.dumps({"page_id": page}),
        "targeting": json.dumps({"geo_locations": {"countries": ["ID"]}, "age_min": 20, "age_max": 55,
                                 "publisher_platforms": ["instagram"], "instagram_positions": ["stream", "reels"],
                                 "targeting_automation": {"advantage_audience": 0}}),
        "access_token": tok})
    ad = call("POST", f"{FB}/{acct}/ads", {"name": f"Ad {best['tanggal']}", "adset_id": adset["id"],
                                          "creative": json.dumps({"creative_id": creative["id"]}), "status": "ACTIVE",
                                          "access_token": tok})
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["tanggal", "ig_media_id", "post_tanggal", "topik", "adset_id", "ad_id"])
        w.writerow([today().isoformat(), best["ig_id"], best["tanggal"], best["topik"], adset["id"], ad["id"]])
    print(f"Boost aktif: {best['topik']} (ad {ad['id']}), budget kampanye maks Rp{DAILY_BUDGET_IDR:,}/hari")


if __name__ == "__main__":
    check() if "--check" in sys.argv else main()
