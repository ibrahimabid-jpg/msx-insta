#!/usr/bin/env python3
"""Render a post folder into Instagram-ready slides.

    python scripts/render_post.py posts/2026-12-10-closing-bell

Reads   posts/<id>/post.json      (what to say; see POST_FORMAT.md)
        posts/<id>/snapshot.json  (the MSX data the numbers come from)
Writes  posts/<id>/slide-01.jpg, slide-02.jpg, ...  (1080x1350 JPEG, the only
        image format Instagram's publishing API accepts)
        posts/<id>/caption.txt and alt.txt, with numbers filled in

Numbers are never typed by hand: blocks point at the snapshot with "ref"
(or {path|format} inside text), and this script fills them in.
It warns when text overflows a slide; --strict turns warnings into a failure.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import re

import jinja2
from markupsafe import Markup, escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from msx_refs import fill, fmt, resolve, tone_of  # noqa: E402
from msx_snapshot import launch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TEXT_KEYS = ("en", "ar", "label_en", "label_ar", "note_en", "title_en", "title_ar", "body_en", "body_ar", "note", "display_text", "start_label")


NUM_RUN = re.compile(r"([+\-]?\d[\d,]*(?:\.\d+)?%?|MSX ?\d+|OMR)")


def arnum(text) -> Markup:
    """Keep numbers like 0.57% or +40.70 reading left to right inside Arabic text."""
    if not text:
        return Markup("")
    parts = NUM_RUN.split(str(text))
    out = []
    for i, part in enumerate(parts):
        if i % 2:
            out.append(f'<span dir="ltr" style="unicode-bidi:isolate">{escape(part)}</span>')
        else:
            out.append(str(escape(part)))
    return Markup("".join(out))


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def fill_texts(obj: dict, snap: dict):
    for k in TEXT_KEYS:
        if isinstance(obj.get(k), str):
            obj[k] = fill(obj[k], snap)


def value_display(item: dict, snap: dict, default_fmt: str):
    """Work out (value, display, tone) for a bignum, stat, bar or cell."""
    value = None
    if item.get("ref"):
        value = resolve(snap, item["ref"])
        display = fmt(value, item.get("fmt", default_fmt))
    elif "value" in item:
        value = item["value"]
        display = fmt(value, item.get("fmt")) if isinstance(value, (int, float)) else fill(str(value), snap)
    else:
        display = fill(str(item.get("text", "")), snap)
    if item.get("prefix"):
        display = item["prefix"] + display
    if item.get("suffix"):
        display = display + item["suffix"]
    tone = item.get("tone", "auto" if value is not None and default_fmt in ("pct", "pts") else "")
    if tone == "auto":
        tone = tone_of(value)
    return value, display, tone


def expand_from_list(block: dict, snap: dict):
    """Tables and bars can be filled from a snapshot list, e.g. "from": "top.gainers"."""
    src = block.get("from")
    if not src:
        return
    rows = resolve(snap, src)
    n = int(block.get("n", 3))
    if block["type"] == "table":
        block["rows"] = []
        for i in range(min(n, len(rows))):
            row = []
            for col in block["columns"]:
                cell = {"ref": f"{src}[{i}].{col['field']}", "fmt": col.get("fmt", "text")}
                if col.get("ar_field"):
                    cell["ar"] = resolve(snap, f"{src}[{i}].{col['ar_field']}")
                if col.get("tone"):
                    cell["tone"] = col["tone"]
                if col.get("bold"):
                    cell["bold"] = True
                row.append(cell)
            block["rows"].append(row)
    elif block["type"] == "bars":
        field = block.get("field", "change_pct")
        block["items"] = [
            {
                "label_en": rows[i].get("name_en", rows[i].get("name", "")),
                "label_ar": rows[i].get("name_ar"),
                "ref": f"{src}[{i}].{field}",
                "fmt": block.get("fmt", "pct"),
            }
            for i in range(min(n, len(rows)))
        ]


def prepare(post: dict, snap: dict) -> dict:
    post = copy.deepcopy(post)
    for k in ("kicker", "date_label", "source_en", "tag"):
        if isinstance(post.get(k), str):
            post[k] = fill(post[k], snap)
    for slide in post["slides"]:
        if isinstance(slide.get("kicker"), str):
            slide["kicker"] = fill(slide["kicker"], snap)
        for b in slide.get("blocks", []):
            expand_from_list(b, snap)
            fill_texts(b, snap)
            t = b["type"]
            if t == "bignum":
                _, b["display"], b["tone"] = value_display(b, snap, "pct")
            elif t == "stats":
                for s in b["items"]:
                    fill_texts(s, snap)
                    _, s["display"], s["tone"] = value_display(s, snap, "text")
            elif t == "table":
                rows = []
                for row in b["rows"]:
                    cells = []
                    for cell in row:
                        cell = {"text": cell} if isinstance(cell, str) else dict(cell)
                        fill_texts(cell, snap)
                        _, cell["display"], cell["tone"] = value_display(cell, snap, cell.get("fmt", "text"))
                        cells.append(cell)
                    rows.append(cells)
                b["rows"] = rows
            elif t == "line":
                rows = resolve(snap, b["from"])
                yk, lk = b.get("y", "close"), b.get("label", "label")
                vals = [float(row[yk]) for row in rows]
                n = len(vals)
                W, H = 952, int(b.get("height", 340))
                top, bot, left, right = 50, 58, 14, 14
                lo, hi = min(vals), max(vals)
                pad = (hi - lo) * 0.2 or 1
                lo, hi = lo - pad, hi + pad
                X = lambda i: left + i * (W - left - right) / max(n - 1, 1)
                Y = lambda v: top + (hi - v) / (hi - lo) * (H - top - bot)
                pts = [(X(i), Y(v)) for i, v in enumerate(vals)]
                show = b.get("show", "all")
                imax, imin = vals.index(max(vals)), vals.index(min(vals))
                dots = []
                for i, (x, y) in enumerate(pts):
                    labelled = show == "all" or i in (0, n - 1) or (show == "extremes" and i in (imax, imin))
                    if i == 0 and not b.get("label_first", True):
                        labelled = False
                    dip = 0 < i < n - 1 and vals[i] < vals[i - 1] and vals[i] < vals[i + 1]
                    dots.append({
                        "x": round(x, 1), "y": round(y, 1), "xl": rows[i][lk],
                        "val": fmt(vals[i], b.get("fmt", "index")) if labelled else "",
                        "vy": round(y + 38 if dip else y - 20, 1),
                        "anchor": "start" if i == 0 else "end" if i == n - 1 else "middle",
                        "last": i == n - 1,
                    })
                b.update(W=W, H=H, dots=dots, base=H - bot,
                         poly=" ".join(f"{x:.1f},{y:.1f}" for x, y in pts),
                         area=f"M{pts[0][0]:.1f},{H - bot} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts) + f" L{pts[-1][0]:.1f},{H - bot} Z",
                         start_y=round(pts[0][1], 1) if b.get("start_line", True) else None,
                         uid=f"lg{id(b) % 100000}")
            elif t == "bars":
                vals = []
                for it in b["items"]:
                    fill_texts(it, snap)
                    v, it["display"], it["tone"] = value_display(it, snap, it.get("fmt", "pct"))
                    if not it["tone"]:
                        it["tone"] = tone_of(v)
                    vals.append(float(v or 0))
                diverging = b.get("diverging", any(v < 0 for v in vals))
                b["diverging"] = diverging
                peak = max((abs(v) for v in vals), default=1) or 1
                for it, v in zip(b["items"], vals):
                    if diverging:
                        w = abs(v) / peak * 50
                        it["width"], it["left"] = round(max(w, 0.6 if v else 0), 2), round(50 if v >= 0 else 50 - w, 2)
                    else:
                        it["width"], it["left"] = round(max(abs(v) / peak * 100, 0.6 if v else 0), 2), 0
    return post


def render(post_dir: Path, strict: bool = False, html_only: bool = False) -> list[Path]:
    post_dir = post_dir.resolve()
    cfg = load_json(ROOT / "config.json")
    post = load_json(post_dir / "post.json")
    snap = load_json(post_dir / post.get("snapshot", "snapshot.json"))
    if not post.get("source_en"):
        post["source_en"] = f"{cfg['default_source_en']}, {post.get('date_label', '')}".rstrip(", ")
    ready = prepare(post, snap)
    # Caption and alt text, with every {ref} filled in, for the publisher.
    (post_dir / "caption.txt").write_text(fill(post.get("caption", ""), snap).strip() + "\n", encoding="utf-8")
    if post.get("alt_text"):
        (post_dir / "alt.txt").write_text(fill(post["alt_text"], snap).strip() + "\n", encoding="utf-8")

    env = jinja2.Environment(loader=jinja2.FileSystemLoader(str(ROOT / "templates")), autoescape=True)
    env.filters["arnum"] = arnum
    tpl = env.get_template("slide.html.j2")
    build = post_dir / ".build"
    build.mkdir(exist_ok=True)
    for old in post_dir.glob("slide-*.jpg"):
        old.unlink()

    total = len(ready["slides"])
    pages = []
    for i, slide in enumerate(ready["slides"], start=1):
        html = tpl.render(post=ready, slide=slide, cfg=cfg, c=cfg["colors"], index=i, total=total,
                          fonts=(ROOT / "assets" / "fonts").as_uri(),
                          logo=(ROOT / "assets" / "logo.png").as_uri())
        page = build / f"slide-{i:02d}.html"
        page.write_text(html, encoding="utf-8")
        pages.append(page)
    if html_only:
        return pages

    from playwright.sync_api import sync_playwright

    outputs, problems = [], []
    with sync_playwright() as p:
        browser = launch(p)
        tab = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for i, page in enumerate(pages, start=1):
            tab.goto(page.as_uri())
            tab.evaluate("document.fonts.ready")
            tab.wait_for_timeout(150)
            over = tab.evaluate("""() => {
                const b = document.querySelector('.body');
                const tall = b ? b.scrollHeight - b.clientHeight : 0;
                const wide = [...document.querySelectorAll('.v, .main, h1, td, .val')]
                    .filter(e => e.scrollWidth > e.clientWidth + 1).length;
                return {tall, wide, page: document.documentElement.scrollWidth};
            }""")
            if over["tall"] > 2:
                problems.append(f"slide {i}: content is {over['tall']}px too tall; cut words or a row")
            if over["wide"] or over["page"] > 1080:
                problems.append(f"slide {i}: text runs wider than its box; shorten it")
            out = post_dir / f"slide-{i:02d}.jpg"
            tab.screenshot(path=str(out), type="jpeg", quality=92, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            outputs.append(out)
        browser.close()

    for msg in problems:
        print("WARNING:", msg)
    print(f"Rendered {len(outputs)} slides into {post_dir}")
    if strict and problems:
        sys.exit(2)
    return outputs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("post_dir", type=Path)
    ap.add_argument("--strict", action="store_true", help="fail if any slide overflows")
    ap.add_argument("--html-only", action="store_true", help="write the HTML pages only")
    a = ap.parse_args()
    render(a.post_dir, strict=a.strict, html_only=a.html_only)


if __name__ == "__main__":
    main()
