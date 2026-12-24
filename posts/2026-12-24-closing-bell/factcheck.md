# Fact check: 2026-12-24-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx, status Closed, as of 2026-12-24 03:00 PM, fetched 24 Dec 15:47 Muscat) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). MSX published "Daily Statistics 24-12-2026" at 15:25. Checked with `--expect-date 2026-12-24`. `check_post.py` found 0 typed numbers.

Today is a trading day: Thursday 24 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 24 Dec ~16:00; its 2026 list ends with National Day Holiday, 25 Nov, 2 days), and Market Watch shows 5,326 trades today.

## Derived numbers (in `extra`, referenced)

| Number | Where | Source / working |
| --- | --- | --- |
| +0.39% week (`extra.week.value` 0.3904) | slide 1 stats, slide 2 callout (EN, AR), caption (EN, AR), alt text | 24 Dec close 7,468.156 (`market.msx30`) / 17 Dec close 7,439.114 (`history.msx30`) - 1 = +0.3904% |
| 7,439.114 last week's close (`extra.week.from_close`) | slide 2 chart and callout | `history.msx30` row 2026-12-17 |
| Week chart 7,439.114 / 7,403.589 / 7,418.468 / 7,427.210 / 7,456.301 / 7,468.156 (`extra.week.series`) | slide 2 line chart | `history.msx30` rows 17, 20, 21, 22, 23 Dec; 24 Dec from `market.msx30` |
| +2.09% last week (`extra.week.prev_week_pct` 2.0862) | slide 2 callout (EN, AR) | 17 Dec 7,439.114 / 10 Dec 7,287.093 - 1 (both `history.msx30`) |
| "Two weeks up in a row", "second straight up week" (words) | slide 2 callout title, caption | week to 17 Dec +2.09%; week to 10 Dec 7,292.234 (3 Dec) to 7,287.093 = -0.07%; this week +0.39% |
| "Fourth in a row", "four gains" (words) | slide 1 subhead (EN, AR), slide 2 headline (EN, AR), caption (EN, AR) | `extra.streak`: 20 Dec 7,403.589 fell from 7,439.114; 21 Dec 7,418.468, 22 Dec 7,427.210, 23 Dec 7,456.301, 24 Dec 7,468.156 each above the day before |
| "A dip on Sunday" | slide 2 headline | 20 Dec (Sunday) 7,403.589 vs 17 Dec 7,439.114: -0.48% |
| Highest close since 20 Oct (`extra.since.label_en`, `label_ar`) | slide 1 headline (EN, AR), caption (EN, AR) | 20 Oct close 7,554.292 > 7,468.156; every close 21 Oct to 23 Dec in `history.msx30` is lower (highest 7,461.379 on 16 Dec) |
| OMR 22.4m (`extra.flat_pair.value` 22,423,716.303; `value_m` 22.4 for Arabic) | slide 3 callout (EN, AR), caption (EN, AR) | OQEP 11,868,266.016 + OQGN 10,555,450.287 (`top.most_active_turnover`); both `change_pct` 0.00, `change_omr` 0.000 ("closed at yesterday's price", "closed unchanged") |
| OMR 5,000 thin-trade line (`extra.thin.limit_omr`) | slide 4 callout | `config.json` `thin_trade_omr` (house rule 5) |
| "Five of these six" (words; `extra.thin.count` 5 of 6) | slide 4 callout | turnover: SPSI 312.61, TAOI 29.25, OUIC 3,257.95, ABOB 1,833.50, AJSS 4,879.134 (under 5,000); MFCI 7,383.386 (over) |
| +27.30% since end of 2025 (`extra.ytd.value` 27.2952) | slide 5 callout (EN, AR) | 7,468.156 / 5,866.801 (31 Dec 2025, `periods.ytd.start_close`) - 1 |
| "Five trading sessions are left in 2026" (word; `extra.sessions_left.value` 5) | slide 5 callout (EN, AR) | https://www.msx.om/exchange-holidays.aspx: no 2026 holiday after 25 Nov; Sun to Thu 27, 28, 29, 30, 31 Dec |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| Table on slide 4 shows company shares only; two bonds left out | slide 4 table title | `top.losers[0]` LGCB "Liva Conv.Bonds 24" -5.00% and `top.losers[1]` SBMB "Sohar International Bank Mandatory Convertabl Bonds 2026" -4.50% are bonds; next three fallers ABOB, MFCI, AJSS are shares. Top 3 gainers SPSI, TAOI, OUIC are all shares |
| No MSX disclosure explains the biggest moves | slide 4 callout, caption | Company RSS (https://www.msx.om/rss.aspx?t=Company) fetched 24 Dec 15:47: 19 items, all "Daily Net Asset Value / NAV" (24 Dec 07:53 to 12:17). This morning's run (24 Dec 09:11 to 09:21) found no company disclosures since Wednesday's close apart from fund NAVs (newest non-fund item: National Mineral Water, 21 Dec) |
| Sector order and "Financial dipped" | slide 5 headline and bars | `indices`: INDSI +0.56%, MSXSI +0.21%, SINSI +0.05%, BKINV -0.03% |
| "Thursday" for the close; next open "Sunday" | slide 1, closing slide, caption | 24 Dec 2026 is a Thursday; MSX trades Sunday to Thursday, next session 27 Dec |
