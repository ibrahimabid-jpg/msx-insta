# Fact check: 2026-12-27-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx, status Closed, as of 2026-12-27 03:00 PM, fetched 27 Dec 15:47 Muscat) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). MSX published "Daily Statistics 27-12-2026" at 15:25 (`daily_statistics_published` true). Checked with `--expect-date 2026-12-27`. `check_post.py` found 0 typed numbers.

Today is a trading day: Sunday 27 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 27 Dec ~15:52; its 2026 list ends with National Day Holiday, 25 Nov, 2 days), and Market Watch shows 4,566 trades today. MSX 30 change check: 7,510.811 − 7,468.156 (24 Dec, `history.msx30`) = +42.655 = `market.change_pts`.

## Derived numbers (in `extra`, referenced)

| Number | Where | Source / working |
| --- | --- | --- |
| 7,500 level (`extra.level.value`) | slide 1 headline (EN, AR), caption (EN, AR), alt text | 27 Dec close 7,510.811 is above it. Last close above 7,500 before today: 20 Oct 7,554.292; every close 21 Oct to 24 Dec in `history.msx30` is below 7,500 (highest 7,468.156 on 24 Dec). So "back above" holds |
| Highest close since 20 Oct (`extra.since.label_en`, `label_ar`) | slide 1 subhead (EN, AR), caption (EN, AR) | 20 Oct close 7,554.292 > 7,510.811; every close 21 Oct to 24 Dec is lower |
| "Fifth in a row", "five gains" (words; `extra.streak.count` 5) | slide 1 subhead (EN, AR), slide 2 headline (EN, AR), caption (EN, AR), alt text | 20 Dec 7,403.589 fell from 17 Dec 7,439.114; then 21 Dec 7,418.468, 22 Dec 7,427.210, 23 Dec 7,456.301, 24 Dec 7,468.156, 27 Dec 7,510.811 each above the session before |
| Six-session chart (`extra.streak.series`) | slide 2 line chart | `history.msx30` rows 20 to 24 Dec; 27 Dec from `market.msx30` |
| +1.45% since 20 Dec (`extra.streak.gain_pct` 1.4482) | slide 2 callout (EN, AR) | 7,510.811 / 7,403.589 − 1 = +1.4482% |
| 87.73% (`extra.top5_share.value` 87.7299) | slide 5 callout (EN, AR), caption (EN, AR) | OTEL 16,960,445.028 + OQEP 11,284,411.747 + OQGN 8,173,006.724 + BKMB 5,287,504.941 + OQBI 4,239,956.106 = 45,945,324.546 (`top.most_active_turnover[0..4]`) / 52,371,348.33 (`market.turnover_omr`) |
| OMR 5,000 thin-trade line (`extra.thin.limit_omr`) | slide 3 callout | `config.json` `thin_trade_omr` (house rule 5). OPCI traded OMR 539.0, OFMI OMR 364.656 (shown 365); all other rows on slide 3 are above OMR 5,000 |
| +28.02% since end of 2025 (`extra.ytd.value` 28.0223) | slide 6 callout (EN, AR) | 7,510.811 / 5,866.801 (31 Dec 2025, `periods.ytd.start_close`) − 1 |
| "Four trading sessions are left in 2026" (word; `extra.sessions_left.value` 4) | slide 6 callout title and body (EN, AR) | https://www.msx.om/exchange-holidays.aspx: no 2026 holiday after 25 Nov; remaining Sun to Thu sessions: 28, 29, 30, 31 Dec |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| Slide 3 table shows company shares only; one bond left out | slide 3 table title | `top.gainers[2]` SBMB "Sohar International Bank Mandatory Convertabl Bonds 2026" +2.83% is a bond; next gainer AACT (+2.80%) is a share. Top 3 fallers RCCI, OEIO, OFMI are all shares |
| Al Anwar Ceramic posted plans for a porcelain tile plant this morning | slide 4 item 1, caption ("posted news") | [AACT-27122026-47.pdf](https://www.msx.om/msmdocs/images/newsdocs/AACT-27122026-47.pdf), opened this run; company RSS pubDate 27 Dec 09:08:37. Text: "approved on 24 December 2026 the plan to establish manufacturing facilities for large format porcelain tiles with an annual capacity of around 11 million square meters in two phases". No mention of the share price |
| Oman & Emirates Investment Holding is leaving the Abu Dhabi exchange and stays listed on MSX | slide 4 item 2, caption ("posted news") | [OEIO-27122026-52.pdf](https://www.msx.om/msmdocs/images/newsdocs/OEIO-27122026-52.pdf), opened this run (scanned; read from the page image); company RSS pubDate 27 Dec 09:12:09. Text: "Last Trading Day: Wednesday, 30 December 2026", "the delisting applies exclusively to the Abu Dhabi Securities Exchange (ADX), and that the Company's shares will remain listed on the Muscat Stock Exchange (MSX)". No mention of the share price |
| "No disclosure explains" Ahli Bank (+3.63%) and Raysut Cement (−2.40%) | slide 4 item 3 | Company RSS (https://www.msx.om/rss.aspx?t=Company) fetched 27 Dec 15:47: 20 items, newest OEIO 09:12; the only non-fund items are AACT and OEIO, the rest are fund NAV notices. This morning's run (27 Dec) found no other company disclosures since Thursday's close. Nothing from ABOB or RCCI |
| "Neither disclosure mentions the share price" | slide 4 callout (EN, AR), caption | both PDFs read in full this run (one page each) |
| Every sector index rose; order | slide 6 headline and bars | `indices`: BKINV +0.56%, MSXSI +0.56%, SINSI +0.32%, INDSI +0.13% |
| "Securities" for breadth (29 up, 16 down, 22 flat) | slide 2 callout, caption | `market.up/down/unchanged` sum to 67 = `market.traded_securities`, which includes bonds and funds, so the post says "securities", not "stocks" |
| "Sunday" for the close; next open "tomorrow" (Monday) | slide 1, closing slide, caption | 27 Dec 2026 is a Sunday; MSX trades Sunday to Thursday, next session 28 Dec |
| Oman Telecom led the money | caption ("led by Oman Telecom") | `top.most_active_turnover[0]` OTEL, OMR 16,960,445.028 |

## Render bug found while looking (not a number)

`list` items do not fill `{refs}` in `render_post.py` (raw `{top.gainers.AACT.change_pct|pct}` showed on slide 4 on the first render, while `check_post.py` still passed). The list items now carry no refs; the % moves are on slide 3.

## 14-day check

Read captions of the last 12 posts (post branches 21 to 27 Dec). This morning's before-the-bell explained the AACT and OEIO disclosures; this post only notes how the two shares closed and that the disclosures do not explain the moves, without repeating the details. Raysut Cement's 21 Dec debt disclosure is not used here. No company spotlight is repeated. Song "Back In Black" has not been used (song_options.py, pool refreshed 27 Dec); backup differs from today's before-the-bell backup.
