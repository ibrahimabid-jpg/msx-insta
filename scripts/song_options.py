#!/usr/bin/env python3
"""List the songs a post may use today, so songs rotate and never repeat within a week.

    python scripts/song_options.py --slot closing-bell [--kind company-spotlight] [--days 7]

Reads data/songs.json and every song.txt already written, both in posts/ on this
checkout and on the origin/post/* branches (most posts now live only on their
pull-request branch). Prints the songs that fit the slot first, least recently
used first, and leaves out any song used in the last --days days.
"""
import argparse
import datetime as dt
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout


def used_songs():
    """{post id: first line of its song.txt} from this checkout and origin/post/* branches."""
    used = {}
    for f in (ROOT / "posts").glob("*/song.txt"):
        used[f.parent.name] = f.read_text(encoding="utf-8").splitlines()[0] if f.stat().st_size else ""
    for ref in git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/post/").split():
        post_id = ref.split("/", 2)[-1]
        text = git("show", f"{ref}:posts/{post_id}/song.txt")
        if text:
            used.setdefault(post_id, text.splitlines()[0])
    return used


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", required=True, help="before-the-bell, closing-bell or kahwa-explainer")
    ap.add_argument("--kind", default="", help="weekend version, e.g. week-in-review, week-ahead, company-spotlight")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--today", default=dt.datetime.now(dt.timezone(dt.timedelta(hours=4))).date().isoformat())
    a = ap.parse_args()

    pool = json.loads((ROOT / "data" / "songs.json").read_text(encoding="utf-8"))
    today = dt.date.fromisoformat(a.today)
    age = (today - dt.date.fromisoformat(pool["refreshed_on"])).days

    last_used = {}  # title (lower case) -> latest date used
    for post_id, line in used_songs().items():
        m = re.match(r"(\d{4}-\d{2}-\d{2})", post_id)
        if not m:
            continue
        day = dt.date.fromisoformat(m.group(1))
        t = re.match(r"\s*Song:\s*(.+?)\s+[–-]\s+", line)  # "Song: <title> – <artist>"
        if t:
            title = t.group(1).strip().lower()
            last_used[title] = max(day, last_used.get(title, dt.date.min))

    wanted = {a.slot, a.kind} - {""}
    rows = []
    for s in pool["songs"]:
        when = last_used.get(s["title"].lower())
        if when and (today - when).days < a.days and when != today:
            continue
        if when == today:
            continue  # another post today already has it
        fits = bool(wanted & set(s["slots"]))
        rows.append((not fits, when or dt.date.min, s))
    rows.sort(key=lambda r: (r[0], r[1]))

    print(f"Song pool refreshed {pool['refreshed_on']} ({age} days ago)"
          + ("  -> REFRESH IT (run_slot.md step 3b)" if age >= 7 else ""))
    for not_fit, when, s in rows:
        tag = "fits " if not not_fit else "other"
        last = "never used" if when == dt.date.min else f"last used {when}"
        print(f"[{tag}] {s['title']} - {s['artist']}  | {s['fits']}  | {last}")
    if not rows:
        print("Every song was used in the last week: add new ones (step 3b) before picking.")


if __name__ == "__main__":
    main()
