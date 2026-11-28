#!/usr/bin/env python3
"""
Upload 9:16 vertical Shorts MP4s to Instagram Reels via Meta Graph API (resumable local upload).
Reads credentials from .instagram_config.json (access_token, ig_user_id).
Usage:
  python3 scripts/instagram_upload.py --check
  python3 scripts/instagram_upload.py --video path/to/short.mp4 --caption "Caption #Shorts"
"""
import argparse, hashlib, json, os, sys, time, urllib.error, urllib.parse, urllib.request

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG_PATH = os.path.join(ROOT_DIR, ".instagram_config.json")
PUBLISHED_PATH = os.path.join(ROOT_DIR, ".instagram_published.json")
API_VER = "v21.0"
HTTP_TIMEOUT = 60


def api_req(url, data=None, headers=None, method=None, retries=3):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            body = e.read().decode()
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                time.sleep(2 ** (attempt + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {body}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < retries - 1:
                time.sleep(2 ** (attempt + 1))
                continue
            raise RuntimeError(f"Network/timeout error: {e}")


def discover_ig_account(tok):
    url = f"https://graph.facebook.com/{API_VER}/me/accounts?fields=id,name,instagram_business_account{{id,username,name}}&access_token={urllib.parse.quote(tok)}"
    pages = api_req(url).get("data", [])
    for p in pages:
        if "instagram_business_account" in p:
            ig = p["instagram_business_account"]
            return ig["id"], ig.get("username", ""), p["id"], p.get("name", "")
    return None, None, None, None


def _auto_thumb_offset_ms(video_path, explicit_ms=None):
    if explicit_ms is not None:
        val = int(explicit_ms)
        return None if val < 0 else val
    if video_path:
        try:
            import subprocess
            r = subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "default=noprint_wrappers=1:nokey=1", video_path],
                capture_output=True, text=True, check=True,
            )
            dur_s = float(r.stdout.strip())
            return max(4000, int(dur_s * 0.85 * 1000))
        except Exception:
            pass
    return 15000


def upload_reel(video_path, caption, cfg, video_url=None, thumb_offset_ms=None):
    tok = cfg["access_token"]
    ig_id = cfg.get("ig_user_id")
    if not ig_id:
        ig_id, uname, page_id, pname = discover_ig_account(tok)
        if not ig_id:
            raise RuntimeError("No linked Instagram Professional account found on any Facebook Page. Link your IG Professional account to a Facebook Page and regenerate the token.")
        cfg.update({"ig_user_id": ig_id, "ig_username": uname, "page_id": page_id})
        json.dump(cfg, open(CFG_PATH, "w"), indent=2)

    offset_ms = _auto_thumb_offset_ms(video_path, thumb_offset_ms)
    create_url = f"https://graph.facebook.com/{API_VER}/{ig_id}/media"
    if video_url:
        # 1a. Create Reels container from public HTTPS URL (avoids rupload sync timeout)
        params = urllib.parse.urlencode({
            "media_type": "REELS",
            "video_url": video_url,
            "caption": caption,
            "thumb_offset": offset_ms,
            "access_token": tok,
        }).encode()
        res = api_req(create_url, data=params, method="POST")
        creation_id = res["id"]
        print(f"Created IG Reel container {creation_id} from URL...")
    else:
        file_size = os.path.getsize(video_path)
        # 1b. Create Reels container with resumable upload
        pdict = {
            "media_type": "REELS",
            "upload_type": "resumable",
            "caption": caption,
            "access_token": tok,
        }
        if offset_ms is not None:
            pdict["thumb_offset"] = offset_ms
        params = urllib.parse.urlencode(pdict).encode()
        res = api_req(create_url, data=params, method="POST")
        creation_id = res["id"]
        upload_uri = res["uri"]
        print(f"Created IG Reel container {creation_id}, uploading {file_size / (1024*1024):.1f} MB...")

        # 2. Upload binary MP4 to rupload.facebook.com using curl (matches Meta rupload spec)
        import subprocess
        res_curl = subprocess.run([
            "curl", "--http1.1", "-sS", "-X", "POST", upload_uri,
            "-H", f"Authorization: OAuth {tok}",
            "-H", "offset: 0",
            "-H", f"file_size: {file_size}",
            "-H", "Expect:",
            "--data-binary", f"@{video_path}",
        ], capture_output=True, text=True, check=True)
        up_res = json.loads(res_curl.stdout)
        print("Upload response:", up_res)
        if not up_res.get("success"):
            raise RuntimeError(f"rupload failed: {up_res}")

    # 3. Poll container status until FINISHED
    status_url = f"https://graph.facebook.com/{API_VER}/{creation_id}?fields=status_code,status&access_token={urllib.parse.quote(tok)}"
    finished = False
    for _ in range(40):
        st = api_req(status_url)
        code = st.get("status_code")
        if code == "FINISHED":
            finished = True
            break
        if code == "ERROR":
            raise RuntimeError(f"IG processing error: {st}")
        time.sleep(3)
    if not finished:
        raise RuntimeError(f"Container {creation_id} did not reach FINISHED status in time")

    # 4. Publish
    pub_url = f"https://graph.facebook.com/{API_VER}/{ig_id}/media_publish"
    pub_res = api_req(pub_url, data=urllib.parse.urlencode({"creation_id": creation_id, "access_token": tok}).encode(), method="POST")
    media_id = pub_res.get("id")
    if not media_id:
        raise RuntimeError(f"media_publish returned no id: {pub_res}")
    print("Published Reel! Media ID:", media_id)
    return pub_res


def get_page_token(user_tok, page_id=None):
    url = f"https://graph.facebook.com/{API_VER}/me/accounts?fields=id,name,access_token&access_token={urllib.parse.quote(user_tok)}"
    pages = api_req(url).get("data", [])
    for p in pages:
        if not page_id or p["id"] == str(page_id):
            return p["id"], p["access_token"]
    raise RuntimeError("No accessible Facebook Page found for user token.")


def upload_fb_reel(video_path, caption, cfg):
    """Upload a local MP4 Reel to the linked Facebook Page via Graph API v21.0 video_reels."""
    user_tok = cfg["access_token"]
    page_id, page_tok = get_page_token(user_tok, cfg.get("page_id"))
    file_size = os.path.getsize(video_path)

    # 1. Start upload session
    start_url = f"https://graph.facebook.com/{API_VER}/{page_id}/video_reels"
    start_res = api_req(
        start_url,
        data=urllib.parse.urlencode({"upload_phase": "start", "access_token": page_tok}).encode(),
        method="POST",
    )
    video_id = start_res["video_id"]
    upload_url = start_res["upload_url"]
    print(f"Created FB Reel session {video_id}, uploading {file_size / (1024*1024):.1f} MB...")

    # 2. Upload binary MP4 to rupload.facebook.com
    import subprocess
    res_curl = subprocess.run([
        "curl", "--http1.1", "-sS", "-X", "POST", upload_url,
        "-H", f"Authorization: OAuth {page_tok}",
        "-H", "offset: 0",
        "-H", f"file_size: {file_size}",
        "-H", "Expect:",
        "--data-binary", f"@{video_path}",
    ], capture_output=True, text=True, check=True)
    up_res = json.loads(res_curl.stdout)
    if not up_res.get("success"):
        raise RuntimeError(f"FB rupload failed: {up_res}")

    # 3. Finish & Publish
    fin_res = api_req(
        start_url,
        data=urllib.parse.urlencode({
            "upload_phase": "finish",
            "video_id": video_id,
            "video_state": "PUBLISHED",
            "description": caption,
            "access_token": page_tok,
        }).encode(),
        method="POST",
    )
    if not fin_res.get("success"):
        raise RuntimeError(f"FB video_reels finish failed: {fin_res}")
    print("Published FB Reel! Video ID:", video_id)
    return {"id": video_id, "success": True}


def load_cfg():
    cfg = json.load(open(CFG_PATH)) if os.path.exists(CFG_PATH) else {}
    if os.environ.get("IG_ACCESS_TOKEN"):
        cfg["access_token"] = os.environ["IG_ACCESS_TOKEN"]
    if os.environ.get("IG_USER_ID"):
        cfg["ig_user_id"] = os.environ["IG_USER_ID"]
    return cfg


def pub_key(video_path, video_url):
    if video_url:
        return f"url:{video_url}"
    h = hashlib.sha256()
    with open(video_path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return f"sha256:{h.hexdigest()}"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--video")
    ap.add_argument("--video-url")
    ap.add_argument("--caption", default="")
    ap.add_argument("--thumb-offset", type=int, default=None, help="Cover frame offset in ms (auto middle frame if omitted)")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    cfg = load_cfg()
    if args.check:
        ig_id, uname, page_id, pname = discover_ig_account(cfg["access_token"])
        print(f"Page: {pname} ({page_id}) -> IG: @{uname} ({ig_id})")
        if ig_id:
            cfg.update({"ig_user_id": ig_id, "ig_username": uname, "page_id": page_id})
            json.dump(cfg, open(CFG_PATH, "w"), indent=2)
    elif args.video_url or args.video:
        key = pub_key(args.video, args.video_url)
        pub_db = json.load(open(PUBLISHED_PATH)) if os.path.exists(PUBLISHED_PATH) else {}
        if key in pub_db and not args.force:
            print(f"Already published (Media ID: {pub_db[key]['id']}). Pass --force to republish.")
            sys.exit(0)
        res = upload_reel(args.video, args.caption, cfg, video_url=args.video_url, thumb_offset_ms=args.thumb_offset)
        pub_db[key] = {"id": res.get("id"), "caption": args.caption[:80], "ts": int(time.time())}
        json.dump(pub_db, open(PUBLISHED_PATH, "w"), indent=2)
