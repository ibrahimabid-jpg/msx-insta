#!/usr/bin/env python3
"""Publish rendered posts to Instagram with Meta's Content Publishing API
(Instagram API with Instagram Login, host graph.instagram.com; Facebook or
business tokens starting EAA go to graph.facebook.com automatically).

    python scripts/publish_instagram.py posts/2026-12-10-closing-bell [more folders]
    python scripts/publish_instagram.py --pending      # every post not yet published
    python scripts/publish_instagram.py --whoami       # check the token, print your IG user ID
    python scripts/publish_instagram.py --pending --dry-run

Environment variables
    IG_ACCESS_TOKEN   long-lived Instagram user token (from the Meta app dashboard)
    IG_USER_ID        your Instagram professional account ID (see --whoami)
    IMAGE_BASE_URL    public web address of this repo's files, e.g.
                      https://raw.githubusercontent.com/<you>/<repo>/<commit>
                      Instagram downloads each JPEG from this address, so the
                      files must be public when the post is published.
    IG_API_VERSION    optional, default v25.0

What it does for a post folder (slide-01.jpg ... + caption.txt)
    1 slide   -> one image container -> publish
    2-10      -> one carousel-item container per slide -> a carousel container
                 with the caption -> publish
    then saves published.json with the media ID and permalink, so a post is
    never published twice.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
VERSION = os.environ.get("IG_API_VERSION", "v25.0")


def api_base(token: str) -> str:
    """Instagram-login tokens (IG...) use graph.instagram.com; Facebook / business
    system-user tokens (EAA...) use graph.facebook.com. The publishing calls are the same."""
    if os.environ.get("IG_API_BASE"):
        return f"{os.environ['IG_API_BASE']}/{VERSION}"
    host = "https://graph.facebook.com" if token.startswith("EAA") else "https://graph.instagram.com"
    return f"{host}/{VERSION}"
MUSCAT = dt.timezone(dt.timedelta(hours=4))


class PublishError(RuntimeError):
    pass


def call(method: str, path: str, token: str, **params):
    """Call the Graph API with simple retries on network and 5xx errors."""
    url = f"{api_base(token)}/{path.lstrip('/')}"
    for attempt in range(4):
        try:
            if method == "GET":
                r = requests.get(url, params={**params, "access_token": token}, timeout=60)
            else:
                r = requests.post(url, data={**params, "access_token": token}, timeout=60)
        except requests.RequestException as exc:
            if attempt == 3:
                raise PublishError(f"network error calling {path}: {exc}")
            time.sleep(5 * (attempt + 1))
            continue
        if r.status_code >= 500 and attempt < 3:
            time.sleep(5 * (attempt + 1))
            continue
        body = r.json() if r.headers.get("content-type", "").startswith("application/json") else {"raw": r.text}
        if r.status_code >= 400 or "error" in body:
            err = body.get("error", body)
            raise PublishError(f"{method} {path} failed ({r.status_code}): {err.get('message', err)}")
        return body
    raise PublishError(f"{path}: gave up after retries")


def wait_ready(container_id: str, token: str, minutes: float = 5):
    """Poll a container until Instagram has processed it."""
    deadline = time.time() + minutes * 60
    while time.time() < deadline:
        status = call("GET", container_id, token, fields="status_code").get("status_code")
        if status in ("FINISHED", "PUBLISHED"):
            return
        if status in ("ERROR", "EXPIRED"):
            raise PublishError(f"container {container_id} is {status}")
        time.sleep(5)
    raise PublishError(f"container {container_id} not ready after {minutes} minutes")


def check_public(url: str):
    try:
        r = requests.head(url, timeout=30, allow_redirects=True)
    except requests.RequestException as exc:
        raise PublishError(f"cannot reach {url}: {exc}")
    if r.status_code != 200:
        raise PublishError(f"{url} answered {r.status_code}; the image must be public (is the repo public?)")


def publish(post_dir: Path, *, user_id: str, token: str, base_url: str, dry_run: bool = False) -> dict | None:
    post_dir = post_dir.resolve()
    done = post_dir / "published.json"
    if done.exists():
        print(f"skip {post_dir.name}: already published")
        return None
    slides = sorted(post_dir.glob("slide-*.jpg"))
    cap_file = post_dir / "caption.txt"
    if not slides or not cap_file.exists():
        raise PublishError(f"{post_dir.name}: run render_post.py first (needs slide-*.jpg and caption.txt)")
    if len(slides) > 10:
        raise PublishError(f"{post_dir.name}: {len(slides)} slides; Instagram allows 10")
    caption = cap_file.read_text(encoding="utf-8").strip()
    alt = (post_dir / "alt.txt").read_text(encoding="utf-8").strip() if (post_dir / "alt.txt").exists() else ""
    rel = post_dir.relative_to(ROOT).as_posix()
    urls = [f"{base_url.rstrip('/')}/{rel}/{s.name}" for s in slides]

    print(f"{post_dir.name}: {len(slides)} slide(s)")
    for u in urls:
        print("   ", u)
    if dry_run:
        print("    dry run: nothing sent to Instagram")
        return None
    for u in urls:
        check_public(u)

    if len(urls) == 1:
        params = {"image_url": urls[0], "caption": caption}
        if alt:
            params["alt_text"] = alt
        creation_id = call("POST", f"{user_id}/media", token, **params)["id"]
        wait_ready(creation_id, token)
    else:
        children = []
        for u in urls:
            cid = call("POST", f"{user_id}/media", token, image_url=u, is_carousel_item="true")["id"]
            wait_ready(cid, token)
            children.append(cid)
        creation_id = call("POST", f"{user_id}/media", token, media_type="CAROUSEL",
                           children=",".join(children), caption=caption)["id"]
        wait_ready(creation_id, token)

    media_id = call("POST", f"{user_id}/media_publish", token, creation_id=creation_id)["id"]
    info = call("GET", media_id, token, fields="permalink,timestamp")
    record = {
        "media_id": media_id,
        "permalink": info.get("permalink"),
        "instagram_timestamp": info.get("timestamp"),
        "published_at": dt.datetime.now(MUSCAT).isoformat(timespec="seconds"),
        "slides": len(urls),
    }
    done.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"    published: {record['permalink']}")
    return record


def pending_posts(max_age_hours: float):
    """Post folders with slides + caption but no published.json, oldest first.
    Posts whose post.json "created_at" is older than max_age_hours are skipped,
    so an old backlog is never published by surprise."""
    now = dt.datetime.now(MUSCAT)
    for d in sorted((ROOT / "posts").glob("*/")):
        if (d / "published.json").exists() or not (d / "caption.txt").exists():
            continue
        try:
            created = json.loads((d / "post.json").read_text(encoding="utf-8")).get("created_at")
            age_h = (now - dt.datetime.fromisoformat(created)).total_seconds() / 3600 if created else 0
        except (ValueError, OSError):
            age_h = 0
        if max_age_hours and age_h > max_age_hours:
            print(f"skip {d.name}: created {age_h:.0f} h ago (older than --max-age-hours)")
            continue
        yield d


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("post_dirs", nargs="*", type=Path, help="post folders to publish")
    ap.add_argument("--pending", action="store_true", help="publish every post folder not yet published")
    ap.add_argument("--whoami", action="store_true", help="check the token and print the account's user ID")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-age-hours", type=float, default=36, help="with --pending, skip posts rendered longer ago")
    a = ap.parse_args()

    # Tolerate stray spaces, line breaks or quotes copied in with the secrets.
    token = os.environ.get("IG_ACCESS_TOKEN", "").strip().strip("\"'").strip()
    os.environ["IG_USER_ID"] = os.environ.get("IG_USER_ID", "").strip().strip("\"'").strip()
    if a.whoami:
        if not token:
            sys.exit("Set IG_ACCESS_TOKEN first.")
        uid_seen = os.environ.get("IG_USER_ID", "")
        print(f"Token: starts with '{token[:3]}', {len(token)} characters. "
              f"IG_USER_ID: {len(uid_seen)} characters, {'all digits' if uid_seen.isdigit() else 'not all digits'}.")
        if token.startswith("EAA"):
            uid = os.environ.get("IG_USER_ID", "")
            if not uid:
                sys.exit("System-user token: save your Instagram account ID as IG_USER_ID, then run this again.")
            acct = call("GET", uid, token, fields="id,username,name,media_count")
            print(json.dumps(acct, indent=2))
            print("\nToken works: it can reach @%s." % acct.get("username"))
            return
        me = call("GET", "me", token, fields="user_id,username,account_type")
        print(json.dumps(me, indent=2))
        print("\nUse user_id as IG_USER_ID.")
        return

    targets = list(pending_posts(a.max_age_hours)) if a.pending else [d for d in a.post_dirs if d.is_dir()]
    if not targets:
        print("Nothing to publish.")
        return

    user_id = os.environ.get("IG_USER_ID", "")
    base_url = os.environ.get("IMAGE_BASE_URL", "")
    if not a.dry_run and not (token and user_id and base_url):
        sys.exit("Set IG_ACCESS_TOKEN, IG_USER_ID and IMAGE_BASE_URL (see the top of this file).")
    base_url = base_url or "https://raw.githubusercontent.com/<you>/<repo>/<commit>"
    failed = 0
    for d in targets:
        try:
            publish(d, user_id=user_id, token=token, base_url=base_url, dry_run=a.dry_run)
        except PublishError as exc:
            failed += 1
            print(f"ERROR {d.name}: {exc}")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
