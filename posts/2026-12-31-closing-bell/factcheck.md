# Fact check: 2026-12-31-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx, status Closed, as of 2026-12-31 03:00 PM, fetched 31 Dec 15:47 Muscat) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx, last row 30 Dec). MSX published "Daily Statistics 31-12-2026" at 15:30 (`daily_statistics_published` true). Checked with `--expect-date 2026-12-31`.

**Trading day.** Thursday 31 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 31 Dec ~15:57 Muscat; its list ends with National Day Holiday, 25 Nov 2026, 2 days, and shows no 2027 dates yet). Market Watch shows 6,200 trades today. It is the last Sunday-to-Thursday session of 2026, so today's close is the year's final close. The next Sunday-to-Thursday day is Sun 3 Jan 2027, hence "Follow for Sunday's open".

**Cross-check against the Daily Statistics PDF** (https://www.msx.om/MSMDOCS/downloads/en_1798716604126_Daily%20Statistics%20-%2031-12-2026.pdf, linked from https://www.msx.om/downloads.aspx?b1=Publications&b2=Daily-Publications&c=3&ti=Daily-Publications, opened this run): MSX 30 7,530.33, +17.00 points, +0.23% (overview 0.226%); total turnover 68,119,990; trades 6,200; sector indices Financial 13,744.31 (+0.62%), Industry 9,892.16 (+0.04%), Services 3,090.38 (+0.44%), Shariah 625.25 (-0.02%); top 5 by value OQEP 10,769,504 (0.455), OQGN 9,788,149 (0.219), OTEL 9,773,377 (1.362), BKSB 9,104,022 (0.180), ASCO 8,087,882 (0.239). All match the snapshot refs used. MSX 30 check: 7,513.332 (30 Dec, `history.msx30`) + 16.997 = 7,530.329 = `market.msx30`.

**Daily Price Bulletin** (https://www.msx.om/MSMDOCS/downloads/en_1798717112174_DailyTrading%20Price%20New.xlsx, linked from the Daily Price Bulletins page, opened this run): % change and turnover for all six movers on slide 5 match the snapshot exactly: OCHL +10.00% (0.165 vs 0.150), 474.178; OFCI +9.524% (0.023 vs 0.021), 1,597,987.942; OETI +6.383% (2.000 vs 1.880), 3,217.86; OAB -3.719% (0.233 vs 0.242), 482,441.375; AMII -2.857% (0.068 vs 0.070), 9,516.055; BKSB -1.639% (0.180 vs 0.183), 9,104,021.884. For the top five by value, the bulletin close equals the last-trade price, so `price_omr` on slide 6 is the official close.

**Snapshot problems found and avoided** (worth fixing in `msx_snapshot.py`, owner):
1. Breadth: Market Watch says 34 up / 18 down / 21 flat. Daily Statistics says 35 / 18 / 20 of 73 traded, and the Price Bulletin also counts 35 up and 18 down. Slide 7 uses the Daily Statistics counts (`extra.ds`), not `market.up/down/unchanged`.
2. Oman Fisheries: Market Watch `price_omr` 0.024 is the last trade; the official close is 0.023 (bulletin and Daily Statistics). The post uses `extra.ofci.close`.
3. Funds again: Oman REIT Fund is -1.85% on Market Watch but -4.63% in Daily Statistics and the bulletin (0.103 vs 0.108); Aman Real Estate is +2.08% on Market Watch but +4.17% in the bulletin (0.050 vs 0.048). Same pattern as AMAN on 30 Dec. Slide 5 lists company shares only, so neither reaches the post. Government Sukuk12 (+12.22%, top gainer) is a sukuk and is also left out.

## Numbers in `extra` (referenced)

| Number | Where | Source / working |
| --- | --- | --- |
| 2026: +28.35% (`extra.ytd.value` 28.3549) | slide 1 subhead and stats, slide 2 stats, caption EN/AR, alt text | 7,530.329 (today's close; Daily Statistics 7,530.33) / 5,866.801 (31 Dec 2025, `periods.ytd.start_close`) - 1 |
| 2025: +28.19% (`extra.y2025.value` 28.1912) | slide 1 subhead, slide 2 stats, caption EN/AR | Full trend-chart feed https://www.msx.om/trend-chart.aspx (6,086 closes from 2001, fetched this run): 5,866.801 (31 Dec 2025) / 4,576.601 (31 Dec 2024) - 1. Consistent with Muscat Daily, 4 Jan 2026, "MSX tops GCC with 28% gain" (https://www.muscatdaily.com/2026/01/04/msx-tops-gcc-with-28-gain-ranks-among-worlds-best-performing-markets/, headline seen in search, not relied on) |
| "Best year since 2007" (`extra.best`) | slide 1 headline, caption EN/AR, alt text | Same feed, change from each year's last close: 2007 +61.88%; 2008 -39.78; 2009 +17.05; 2010 +6.06; 2011 -15.69; 2012 +1.15; 2013 +18.64; 2014 -7.19; 2015 -14.77; 2016 +6.96; 2017 -11.82; 2018 -15.21; 2019 -7.92; 2020 -8.10; 2021 +12.87; 2022 +17.63; 2023 -7.07; 2024 +1.39; 2025 +28.19; 2026 +28.35. No year from 2008 to 2025 beat 28.35%. Only 2003, 2005 and 2007 did (since 2001, where the feed starts). 2007 and 2008 year-end levels (9,035.46, 5,441.12) match the widely reported MSM 30 closes |
| Two years: +64.54%; simple sum 56.54% (`extra.two_year`) | slide 2 stats and text, caption EN/AR | 7,530.329 / 4,576.601 - 1 = 64.54%; check 1.283549 x 1.281912 = 1.645398. Sum of the rounded yearly figures 28.35 + 28.19 = 56.54 |
| Month-end line (`extra.year.series`) | slide 3 chart | `periods.ytd.series` (month-end closes from the history feed), December point set to today's close 7,530.329 because the feed ends at 30 Dec |
| Up 42.66% by end-April (`extra.year.apr_pct`) | slide 3 text EN/AR | 8,369.476 (30 Apr) / 5,866.801 - 1 |
| Peak 8,397.650 on 4 May (`periods.ytd.high`, `high_date` 2026-05-04) | slide 3 text EN/AR, caption | snapshot `periods.ytd`; today's close is lower, so the year's high stands |
| 10.33% below the high (`extra.year.from_high_pct` -10.3281) | slide 3 text EN/AR, caption | 7,530.329 / 8,397.65 - 1 |
| Daily value traded 2025 OMR 20.4m, 2026 OMR 52.6m, +157.81% (`extra.ds.avg_turnover_*`) | slide 4 stats and text, caption EN/AR | Daily Statistics table "Average Trading During Year 2026 Compared to Year 2025", Total Turnover: AVG of 2025 20,414,148; AVG during 2026 52,629,232; Var% 157.81% |
| Trades per day 8,336 vs 2,721 (`extra.ds.avg_trades_*`) | slide 4 text EN/AR | same table, No. of Trades: 2,721 and 8,336 (Var% 206.36%) |
| Market value +23.35%, about OMR 39.8bn (`extra.ds.mcap_ytd_pct`, `mcap_bn` 39.7715) | slide 4 callout EN/AR | Daily Statistics "Daily Market Capitalization (Million Rial)": total 31/12/2026 39,771.50; End-2025 32,011.28; YTD% 23.35%. Overview: "reaching around Rial 39.77 Billion". The table covers the regular, parallel, under-monitoring, bonds and sukuk, alternative, funds and closed-company markets, hence "every listed share, bond, sukuk and fund" |
| 35 rose, 18 fell, 20 flat, 73 traded (`extra.ds`) | slide 7 stats and note | Daily Statistics scoreboard: Companies Traded 73, Increased 35, Declined 18, Stable 20 |
| Oman Fisheries: 88.4m shares, OMR 1.6m, 2 baisa, 0.021 to 0.023 (`extra.ofci`) | slide 6 callout EN/AR, caption | Price Bulletin: volume 88,420,979; turnover 1,597,987.942; close 0.023; previous 0.021; diff 0.002. Daily Statistics: top by volume, 88,420,979 shares (28.31% of all), closing 0.023 |
| OMR 5,000 thin-trade line (`extra.thin.limit_omr`) | slide 5 callout | `config.json` `thin_trade_omr` (house rule 5). Under 5,000: OCHL 474.178, OETI 3,217.86. Over: OFCI, OAB, AMII (9,516.055), BKSB. So "two" |

## Typed numbers flagged by check_post.py

| Number | Where | Source / value at source |
| --- | --- | --- |
| 4 (في 4 مايو) | slide 3 text, Arabic | `periods.ytd.high_date` 2026-05-04 (history feed: highest 2026 close 8,397.65 on 4 May). The English "4 May" is allowed by the checker |

Years typed (2007, 2025, 2026) are allowed by the checker and come from the sources above.

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| "No MSX disclosure explains any of the six" / "the day's biggest moves" | slide 5 callout, caption | MSX company news JSON per symbol (https://www.msx.om/company-news.aspx?s=SYMBOL&y=&f=&t=&i=all, fetched 31 Dec ~15:58): latest items OCHL 4 Nov (board resolutions), OFCI 3 Nov (new general manager), OETI 31 Dec 08:50 "Corrective Declaration" (https://www.msx.om/msmdocs/images/newsdocs/OETI-30122026-15.pdf, opened: corrects the board-meeting date in its 30 Dec board-secretary disclosure to 29 Dec 2026; nothing on price or business), OAB 13 Dec (alizz islamic bank CEO resignation), AMII 8 Dec (H1 discussion session link), BKSB 28 Dec (compliance officer approval). Today's company RSS: fund NAVs, the OETI corrective declaration and ONES (Jabal Abyad conditional award, covered this morning). Web search for Oman Fisheries news found nothing on today's move |
| "Financial led the sectors" | slide 7 headline | `indices`: BKINV +0.62% > SINSI +0.44% > INDSI +0.04%; Daily Statistics agrees |
| "Compounding": the second year's gain built on the first | slide 2 text, caption | arithmetic above (1.2819 x 1.2835 = 1.6454) |
| "Past years say nothing about the next one" | slide 2 note | editorial caveat (house rule: education only, no forecasts) |
| Oman Education & Training | slide 5 table | shortened from the snapshot's "Oman Education & Training Investments" to fit; Arabic full name from the snapshot |

## 14-day check

Read captions of the last 12 posts (post branches 25-31 Dec) and searched post.json files back to 17 Dec. New: the year's final score against past years, compounding, 2026 vs 2025 trading averages. Repeated only as context: market value (explained 29 Dec; here one callout line with the year change), Oman Fisheries' low price (mentioned in passing 20 Dec; here it is the day's most traded stock by shares), thin trades (a callout, as on 28-30 Dec). This morning's before-the-bell set up "today's close sets the final score"; this post delivers it.

## Song

`song_options.py --slot closing-bell` (pool refreshed 27 Dec, 4 days ago, no refresh needed). The `[fits]` options were Upside Down (a reversal, wrong for a green day) and Funkytown (this morning's backup, skipped so the day's posts cannot clash). Picked The Blue Danube Waltz (never used in the last 7 days; last used 21 Dec): calm classical for New Year's Eve and an unhurried look back at 2026. Backup golden hour (piano instrumental), never used. Neither is this morning's song (Them Changes) or its backup.
