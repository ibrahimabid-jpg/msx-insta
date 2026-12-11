"""Shared helpers: look up numbers in a snapshot by reference, and format them.

A reference is a dotted path into snapshot.json:
    market.msx30                       -> 7287.093
    market.change_pct                  -> 0.57
    top.gainers[0].change_pct          -> first gainer's % change
    top.losers.OETI.price_omr          -> list items can be picked by symbol
    ticker.OQEP.price_omr              -> any listed company by symbol
    indices.Financial.change_pct       -> indices by name or symbol

In any text field of post.json you can embed a reference as {path|format}:
    "MSX 30 closed at {market.msx30|index}"  ->  "MSX 30 closed at 7,287.093"

Formats:
    index   7,287.093          pct      +0.57%         pct_abs  0.57%
    pts     +40.70             omr      0.417          omr_unit OMR 0.417
    omr_m   OMR 42.3m          omr_k    OMR 4.7k       omr_round OMR 198
    int     23                 num      149,922,851
    num1    1,234.5            text     value as is
"""
from __future__ import annotations

import re

REF_IN_TEXT = re.compile(r"\{([a-zA-Z_][\w\.\[\]\-&]*)(?:\|([a-z_0-9]+))?\}")


class RefError(KeyError):
    pass


def _pick(items, key):
    if key.isdigit():
        i = int(key)
        if i >= len(items):
            raise RefError(f"index {i} out of range ({len(items)} items)")
        return items[i]
    for item in items:
        if not isinstance(item, dict):
            continue
        if key.upper() in (str(item.get("symbol", "")).upper(), str(item.get("name", "")).upper()):
            return item
    raise RefError(f"no item '{key}'")


def resolve(snapshot: dict, path: str):
    """Return the value at `path` in the snapshot, or raise RefError."""
    node = snapshot
    for part in re.findall(r"[^\.\[\]]+", path):
        if isinstance(node, list):
            node = _pick(node, part)
        elif isinstance(node, dict):
            if part not in node:
                raise RefError(f"'{part}' not found in path '{path}'")
            node = node[part]
        else:
            raise RefError(f"cannot go into '{part}' in path '{path}'")
    return node


def fmt(value, style: str | None = None) -> str:
    if value is None:
        return "n/a"
    if style in (None, "", "text") or isinstance(value, str):
        return str(value)
    v = float(value)
    if style == "index":
        return f"{v:,.3f}"
    if style == "pct":
        return "0.00%" if round(v, 2) == 0 else f"{v:+.2f}%"
    if style == "pct_abs":
        return f"{abs(v):.2f}%"
    if style == "pts":
        return "0.00" if round(v, 2) == 0 else f"{v:+,.2f}"
    if style == "omr":
        return f"{v:.3f}"
    if style == "omr_unit":
        return f"OMR {v:.3f}"
    if style == "omr_round":
        return f"OMR {v:,.0f}"
    if style == "omr_m":
        return f"OMR {v / 1e6:,.1f}m"
    if style == "omr_k":
        return f"OMR {v / 1e3:,.1f}k"
    if style == "int":
        return f"{round(v):,}"
    if style == "num":
        return f"{v:,.0f}"
    if style == "num1":
        return f"{v:,.1f}"
    raise ValueError(f"unknown format '{style}'")


def tone_of(value) -> str:
    try:
        v = float(value)
    except (TypeError, ValueError):
        return "flat"
    return "up" if v > 0 else "down" if v < 0 else "flat"


def fill(text: str, snapshot: dict) -> str:
    """Replace every {path|format} in text with the formatted snapshot value."""
    if not isinstance(text, str):
        return text
    return REF_IN_TEXT.sub(lambda m: fmt(resolve(snapshot, m.group(1)), m.group(2)), text)
