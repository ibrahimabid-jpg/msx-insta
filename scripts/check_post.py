#!/usr/bin/env python3
"""Check a post before it can be published. Exits 1 if anything must be fixed.

    python scripts/check_post.py posts/2026-12-10-closing-bell

Checks
  * every {ref} and "ref" points at a real number in snapshot.json
  * the snapshot is from the trading day the post is about (--expect-date)
  * no advice words (buy, sell, target price, "will rise" ...) in English or Arabic
  * the not-advice line is present (closing slide or caption)
  * Instagram limits: 10 slides, 2,200 caption characters, 30 hashtags
  * slides and caption.txt exist (run render_post.py first)
Warns (does not fail) on numbers typed by hand instead of a {ref}: each one
must be listed in the fact-check table with its source.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from msx_refs import REF_IN_TEXT, RefError, resolve  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

BANNED_EN = [
    r"\bbuy\b", r"\bsell\b", r"\bhold\b", r"\baccumulate\b", r"target price", r"price target", r"\bentry\b", r"\bexit\b",
    r"will (rise|fall|go up|go down|double|crash)", r"guarantee", r"sure[- ]shot", r"don'?t miss", r"multibagger",
    r"\bsignal(s)?\b", r"stop[- ]loss",
]
BANNED_AR = [r"اشتر", r"\bبع\b", r"سعر مستهدف", r"سيرتفع", r"سينخفض", r"مضمون", r"توصية", r"فرصة لا تعوض"]
SKIP_DIGIT_KEYS = {"id", "slot", "date_label", "kicker", "snapshot", "created_at", "ref", "fmt", "from", "field", "n"}
DIGIT_OK = re.compile(r"MSX ?30|MSX30|\b(19|20)\d{2}\b|#\S+|\b\d{1,2} (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b|T\+\d|\d+/\d+")


def walk(obj, path=""):
    """Yield (key, value, path) for every string in the post."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from ((kk, vv, pp) for kk, vv, pp in walk(v, f"{path}.{k}" if path else k))
            if isinstance(v, str):
                yield k, v, f"{path}.{k}" if path else k
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("post_dir", type=Path)
    ap.add_argument("--expect-date", help="YYYY-MM-DD the snapshot must be as of (the trading day the post covers)")
    a = ap.parse_args()

    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    post = json.loads((a.post_dir / "post.json").read_text(encoding="utf-8"))
    snap_path = a.post_dir / post.get("snapshot", "snapshot.json")
    errors, warnings = [], []
    if not snap_path.exists():
        print(f"FAIL: {snap_path} is missing. Copy data/latest.json into the post folder.")
        sys.exit(1)
    snap = json.loads(snap_path.read_text(encoding="utf-8"))

    # 1. snapshot date
    as_of = snap.get("market", {}).get("as_of_date")
    if a.expect_date and as_of != a.expect_date:
        errors.append(f"snapshot is as of {as_of}, expected {a.expect_date}")

    # 2. refs resolve
    for key, value, where in walk(post):
        if key == "ref":
            try:
                resolve(snap, value)
            except (RefError, KeyError, ValueError) as exc:
                errors.append(f"{where}: ref '{value}' does not resolve ({exc})")
        for m in REF_IN_TEXT.finditer(value):
            try:
                resolve(snap, m.group(1))
            except (RefError, KeyError, ValueError) as exc:
                errors.append(f"{where}: '{{{m.group(0)[1:-1]}}}' does not resolve ({exc})")
    for b in (blk for s in post.get("slides", []) for blk in s.get("blocks", [])):
        if b.get("from"):
            try:
                resolve(snap, b["from"])
            except (RefError, KeyError) as exc:
                errors.append(f"block 'from': {b['from']} does not resolve ({exc})")

    # 3. advice language
    texts = [(w, v) for k, v, w in walk(post) if k not in ("ref", "fmt", "from", "field")]
    for where, text in texts:
        plain = REF_IN_TEXT.sub("", text)
        for pat in BANNED_EN:
            if re.search(pat, plain, flags=re.I):
                errors.append(f"{where}: advice wording /{pat}/ is not allowed: \"{plain[:80]}\"")
        for pat in BANNED_AR:
            if re.search(pat, plain):
                errors.append(f"{where}: Arabic advice wording /{pat}/ is not allowed")

    # 4. typed numbers (warn)
    for key, value, where in walk(post):
        if key in SKIP_DIGIT_KEYS:
            continue
        plain = DIGIT_OK.sub("", REF_IN_TEXT.sub("", value))
        for num in re.findall(r"[+\-]?\d[\d,]*(?:\.\d+)?%?", plain):
            warnings.append(f"{where}: typed number '{num}' (use a {{ref}} or list it in the fact-check table)")

    # 5. disclaimer, limits, files
    has_closing = any(s.get("closing") for s in post.get("slides", []))
    caption = post.get("caption", "")
    if not has_closing and cfg["disclaimer_en"].rstrip(".") not in caption:
        errors.append("no closing slide and the caption lacks the not-advice line")
    n = len(post.get("slides", []))
    if not 1 <= n <= 10:
        errors.append(f"{n} slides; Instagram allows 1 to 10")
    cap_file = a.post_dir / "caption.txt"
    final_caption = cap_file.read_text(encoding="utf-8") if cap_file.exists() else caption
    if len(final_caption) > 2200:
        errors.append(f"caption is {len(final_caption)} characters; Instagram allows 2,200")
    if len(re.findall(r"#\w+", final_caption)) > 30:
        errors.append("more than 30 hashtags")
    slides = sorted(a.post_dir.glob("slide-*.jpg"))
    if not slides:
        errors.append("no slide-*.jpg files; run render_post.py first")
    elif len(slides) != n:
        errors.append(f"{len(slides)} JPEGs but {n} slides in post.json; render again")
    if not cap_file.exists():
        errors.append("caption.txt missing; run render_post.py first")

    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("FAIL:", e)
    if errors:
        print(f"\n{len(errors)} problem(s). Fix them before publishing.")
        sys.exit(1)
    print(f"PASS: {a.post_dir.name} ({n} slides, snapshot as of {as_of}, {len(warnings)} typed number(s) to justify)")


if __name__ == "__main__":
    main()
