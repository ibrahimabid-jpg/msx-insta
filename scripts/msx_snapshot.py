#!/usr/bin/env python3
"""Take a snapshot of the Muscat Stock Exchange (MSX) and save it as JSON.

How it works
  1. Opens the public Market Watch page (https://www.msx.om/market-watch-custom.aspx)
     in headless Chrome, exactly like a visitor's browser does.
  2. Keeps the JSON the page loads for itself: MSX 30, breadth, turnover,
     sector indices, the ticker and the top-gainers list.
  3. Asks the page for its other "Top" tabs (losers, most active by volume and
     by turnover), the same request a click on those tabs sends.
  4. Reads the MSX RSS feeds for company disclosures, circulars and the
     "Daily Statistics" notice.

Usage
  python scripts/msx_snapshot.py                    # writes data/latest.json
  python scripts/msx_snapshot.py --out data/x.json  # choose the file

MSX market data is delayed by 15 minutes and is MSX's copyright.
Credit "Source: Muscat Stock Exchange" on every post that uses it.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

MARKET_URL = "https://www.msx.om/market-watch-custom.aspx"
HISTORY_URL = "https://www.msx.om/trend-chart.aspx"  # MSX 30 daily closes since 2001 (the site's own chart feed)
RSS_URL = "https://www.msx.om/rss.aspx?t={}"
MUSCAT = dt.timezone(dt.timedelta(hours=4))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

# The page's own "Top" tabs. G = gainers, L = losers, V = most active by volume, T = by turnover.
TOP_TABS = {"G": "gainers", "L": "losers", "V": "most_active_volume", "T": "most_active_turnover"}
CAPTURE = {"MarketToday", "GetMarketToday", "MarketTodayDateTime", "GetIndicesPerformance", "MarketTicker", "TopGLVT"}


# ---------------------------------------------------------------- helpers
def num(value):
    """'7,287.093' -> 7287.093, '' or None -> None."""
    if value is None:
        return None
    s = str(value).replace(",", "").replace("%", "").strip()
    if s in ("", "-", "--"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def clean(text):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(text or ""))).strip()


ACRONYMS = {"Oq": "OQ", "Sfz": "SFZ", "Reit": "REIT", "Saog": "SAOG", "Omr": "OMR", "Hsbc": "HSBC", "Nbo": "NBO", "Spv": "SPV", "Oman Reit": "Oman REIT"}


def title_name(text):
    """'OQ GAS NETWORKS' -> 'OQ Gas Networks'."""
    out = []
    for w in clean(text).title().split(" "):
        core = w.strip("()[],.-")
        out.append(w.replace(core, ACRONYMS[core]) if core in ACRONYMS else w)
    return " ".join(out)


def payload(body):
    """MSX endpoints answer {"d": [...]} or {"d": "<json string with Data>"}."""
    if body is None:
        return []
    d = body.get("d") if isinstance(body, dict) else body
    if isinstance(d, str):
        try:
            d = json.loads(d)
        except json.JSONDecodeError:
            return []
    if isinstance(d, dict):
        d = d.get("Data") or []
    return d or []


def signed(value, direction):
    """MSX sends unsigned changes plus an Up/Down flag on some endpoints."""
    v = num(value)
    if v is None:
        return None
    if str(direction).lower().startswith("down") and v > 0:
        return -v
    return v


def to_iso_date(text):
    for fmt in ("%b %d, %Y", "%d-%m-%Y", "%m/%d/%Y %I:%M:%S %p"):
        try:
            return dt.datetime.strptime(clean(text), fmt).date().isoformat()
        except (ValueError, TypeError):
            continue
    return None


def launch(p):
    """Use Playwright's Chromium if installed, else a system Chrome."""
    args = ["--no-sandbox", "--disable-dev-shm-usage"]
    try:
        return p.chromium.launch(headless=True, args=args)
    except Exception:
        pass
    path = os.environ.get("CHROME_PATH") or next(
        (c for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser") if Path(c).exists()), None
    )
    if path:
        return p.chromium.launch(headless=True, executable_path=path, args=args)
    return p.chromium.launch(headless=True, channel="chrome", args=args)


# ---------------------------------------------------------------- market page
def fetch_market_json():
    from playwright.sync_api import sync_playwright

    captured: dict = {}
    with sync_playwright() as p:
        browser = launch(p)
        page = browser.new_page(user_agent=UA)

        def on_response(resp):
            name = resp.url.rsplit("/", 1)[-1].split("?")[0]
            if name in CAPTURE and name != "TopGLVT":
                try:
                    captured[name] = resp.json()
                except Exception:
                    pass

        page.on("response", on_response)
        page.goto(MARKET_URL, wait_until="domcontentloaded", timeout=90_000)
        # Wait until the page has loaded the data we need (up to ~60 s).
        needed = {"GetIndicesPerformance", "MarketTicker", "MarketTodayDateTime"}
        for _ in range(120):
            if needed <= captured.keys() and ("GetMarketToday" in captured or "MarketToday" in captured):
                break
            page.wait_for_timeout(500)
        page.wait_for_timeout(1_000)
        for code in TOP_TABS:
            captured[f"TopGLVT_{code}"] = page.evaluate(
                """async (code) => {
                    const r = await fetch('/api.aspx/TopGLVT', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json; charset=utf-8'},
                        body: JSON.stringify({Type: code})
                    });
                    return r.ok ? await r.json() : null;
                }""",
                code,
            )
        browser.close()
    return captured


def stock(row):
    return {
        "symbol": clean(row.get("Symbol")),
        "name_en": title_name(row.get("ShortNameEn") or row.get("LongNameEn")),
        "name_ar": clean(row.get("ShortNameAr") or row.get("LongNameAr")),
        "price_omr": num(row.get("LTP") or row.get("ClosePrice")),
        "change_pct": num(row.get("Change")),
        "change_omr": num(row.get("ChangeVal")),
        "volume": num(row.get("Volume")),
        "turnover_omr": num(row.get("Turnover")),
    }


def build_market(c):
    today = (payload(c.get("GetMarketToday")) or payload(c.get("MarketToday")) or [{}])[0]
    when = (payload(c.get("MarketTodayDateTime")) or [{}])[0]
    direction = today.get("Image")
    market = {
        "status": clean(today.get("StatusEn")),
        "as_of_date": to_iso_date(when.get("AsOnDateEn")) or to_iso_date(today.get("DateEn")),
        "as_of_time": clean(when.get("AsOnTimeEn")),
        "msx30": num(today.get("MSX30")),
        "change_pct": signed(today.get("Change"), direction),
        "change_pts": signed(today.get("ChangeValue"), direction),
        "turnover_omr": num(today.get("Turnover")),
        "volume": num(today.get("Volume")),
        "trades": num(today.get("Trades")),
        "traded_securities": num(today.get("SecTrades")),
        "up": num(today.get("Up")),
        "down": num(today.get("Down")),
        "unchanged": num(today.get("Unchanged")),
    }
    indices = []
    for row in payload(c.get("GetIndicesPerformance")):
        d = row.get("Image")
        indices.append({
            "name": clean(row.get("Title")),
            "symbol": clean(row.get("index_symbol")),
            "value": num(row.get("MSX30")),
            "change_pct": signed(row.get("Change"), d),
            "change_pts": signed(row.get("ChangeValue"), d),
            "turnover_omr": num(row.get("Turnover")),
            "up": num(row.get("Up")),
            "down": num(row.get("Down")),
            "unchanged": num(row.get("Unchanged")),
        })
    top = {}
    for code, key in TOP_TABS.items():
        rows = [stock(r) for r in payload(c.get(f"TopGLVT_{code}"))]
        if key == "losers":
            for r in rows:  # make sure losers carry a minus sign
                if r["change_pct"] and r["change_pct"] > 0:
                    r["change_pct"] = -r["change_pct"]
                if r["change_omr"] and r["change_omr"] > 0:
                    r["change_omr"] = -r["change_omr"]
        top[key] = rows
    ticker = [stock(r) for r in payload(c.get("MarketTicker"))]
    return market, indices, top, ticker


# ---------------------------------------------------------------- RSS
def read_rss(kind):
    req = urllib.request.Request(RSS_URL.format(kind), headers={"User-Agent": UA})
    try:
        raw = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    except Exception as exc:  # feed down: record it, do not crash the run
        return [{"error": str(exc)}]
    items = []
    for block in re.findall(r"<item>(.*?)</item>", raw, flags=re.S | re.I):
        def tag(name):
            m = re.search(rf"<{name}>(.*?)</{name}>", block, flags=re.S | re.I)
            return clean(re.sub(r"<!\[CDATA\[|\]\]>", "", m.group(1))) if m else ""
        pub = tag("pubDate")
        try:
            when = dt.datetime.strptime(pub, "%m/%d/%Y %I:%M:%S %p").replace(tzinfo=MUSCAT).isoformat()
        except ValueError:
            when = pub
        link = tag("link").replace("msx.om//", "msx.om/")
        desc = clean(re.sub(r"<[^>]+>", " ", html.unescape(tag("description"))))
        items.append({"title": tag("title"), "published": when, "link": link or None, "description": desc or None})
    return items


# ---------------------------------------------------------------- history
DAY = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTH = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def read_history(days=400):
    """Daily MSX 30 closes (and the turnover of its stocks) from the site's chart feed."""
    req = urllib.request.Request(HISTORY_URL, headers={"User-Agent": UA})
    try:
        data = json.loads(urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace"))
    except Exception as exc:
        return [], str(exc)
    rows = [{"date": r["Date"][:10], "close": num(r.get("Value")), "turnover_omr": num(r.get("Volume"))}
            for r in data if num(r.get("Value"))]
    rows.sort(key=lambda r: r["date"])
    return rows[-days:], None


def _summary(prev, days):
    start, end = prev["close"], days[-1]["close"]
    closes = [d["close"] for d in days]
    return {
        "start_date": prev["date"], "start_close": start,
        "end_date": days[-1]["date"], "end_close": end,
        "change_pts": round(end - start, 3), "change_pct": round((end / start - 1) * 100, 4),
        "high": max(closes), "low": min(closes),
        "high_date": days[closes.index(max(closes))]["date"], "low_date": days[closes.index(min(closes))]["date"],
        "from_high_pct": round((end / max(closes) - 1) * 100, 4),
        "turnover_omr": round(sum(d["turnover_omr"] or 0 for d in days), 3),
        "sessions": len(days),
    }


def build_periods(hist, as_of):
    """Week (Sunday to the as-of day), month to date and year to date, from daily closes."""
    rows = [r for r in hist if r["date"] <= (as_of or "9999")]
    if len(rows) < 2:
        return {}
    last = dt.date.fromisoformat(rows[-1]["date"])
    out = {}
    week_start = (last - dt.timedelta(days=(last.weekday() + 1) % 7)).isoformat()  # back to Sunday
    week = [r for r in rows if r["date"] >= week_start]
    before = [r for r in rows if r["date"] < week_start]
    if week and before:
        prev = before[-1]
        out["week"] = _summary(prev, week)
        out["week"]["series"] = [
            {"label": f"{DAY[dt.date.fromisoformat(r['date']).weekday()]} {int(r['date'][8:])}", "date": r["date"], "close": r["close"]}
            for r in [prev] + week
        ]
    month = [r for r in rows if r["date"][:7] == rows[-1]["date"][:7]]
    before = [r for r in rows if r["date"] < rows[-1]["date"][:7] + "-01"]
    if month and before:
        out["month"] = _summary(before[-1], month)
    year = rows[-1]["date"][:4]
    ytd = [r for r in rows if r["date"][:4] == year]
    before = [r for r in rows if r["date"] < f"{year}-01-01"]
    if ytd and before:
        out["ytd"] = _summary(before[-1], ytd)
        series = [{"label": "Start", "date": before[-1]["date"], "close": before[-1]["close"]}]
        for m in sorted({r["date"][:7] for r in ytd}):
            last_in_month = [r for r in ytd if r["date"][:7] == m][-1]
            series.append({"label": MONTH[int(m[5:]) - 1], "date": last_in_month["date"], "close": last_in_month["close"]})
        out["ytd"]["series"] = series
    return out


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="data/latest.json")
    args = ap.parse_args()

    captured = fetch_market_json()
    market, indices, top, ticker = build_market(captured)
    if market["msx30"] is None:
        sys.exit("MSX page did not return index data; try again in a few minutes.")

    daily = read_rss("Daily")
    stats_date = None
    if market["as_of_date"]:
        y, m, d = market["as_of_date"].split("-")
        stats_date = f"{d}-{m}-{y}"
    snapshot = {
        "fetched_at": dt.datetime.now(MUSCAT).isoformat(timespec="seconds"),
        "sources": {
            "market_watch": MARKET_URL,
            "disclosures": RSS_URL.format("Company"),
            "circulars": RSS_URL.format("Circulars"),
            "daily_statistics": RSS_URL.format("Daily"),
        },
        "market": market,
        "daily_statistics_published": any(stats_date and stats_date in (i.get("title") or "") for i in daily),
        "indices": indices,
        "top": top,
        "disclosures": read_rss("Company"),
        "circulars": read_rss("Circulars"),
        "daily_statistics": daily,
        "ticker": ticker,
    }
    hist, hist_err = read_history()
    snapshot["history"] = {"source": HISTORY_URL, "msx30": hist, **({"error": hist_err} if hist_err else {})}
    snapshot["periods"] = build_periods(hist, market["as_of_date"])
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
    m = market
    print(f"MSX 30 {m['msx30']:,.3f} ({m['change_pct']:+.2f}%) as of {m['as_of_date']} {m['as_of_time']} "
          f"| up {m['up']:.0f} down {m['down']:.0f} | {len(snapshot['disclosures'])} disclosures -> {out}")


if __name__ == "__main__":
    main()
