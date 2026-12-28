# Fact check: 2026-12-28-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx, status Closed, as of 2026-12-28 03:00 PM, fetched 28 Dec 15:47 Muscat) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). MSX published "Daily Statistics 28-12-2026" at 15:21 (`daily_statistics_published` true). Checked with `--expect-date 2026-12-28`. `check_post.py` found 0 typed numbers.

**Trading day.** Monday 28 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 28 Dec ~15:50 Muscat; its 2026 list ends with National Day Holiday, 25 Nov, 2 days), and Market Watch shows 5,194 trades today.

**Cross-check against the Daily Statistics PDF** (https://www.msx.om/msmdocs/downloads/en_1798456882915_Daily%20Statistics%20-%2028-12-2026.pdf, opened this run): MSX 30 7,504.61, -6.20 points, -0.083%; total turnover 47,081,779; trades 5,194; 71 traded, 20 up, 27 down, 24 stable; sector indices Financial -0.03%, Industry +0.08%, Services -0.06%, Shariah +0.05%; top 5 by value OTEL 17,209,812, OQEP 9,837,480, BKSB 7,357,473, OQGN 4,073,151, OQBI 2,445,709; closing prices of every security shown match Market Watch. MSX 30 change check: 7,504.608 - 7,510.811 (27 Dec, `history.msx30`) = -6.203 = `market.change_pts`.

## Derived numbers (in `extra`, referenced)

| Number | Where | Source / working |
| --- | --- | --- |
| 7,500 level (`extra.level.value`) | slide 1 subhead (EN, AR), caption | 28 Dec close 7,504.608 > 7,500 |
| "Five-day winning run", "five gains" ends (words; `extra.streak.count` 5) | slide 1 headline (EN, AR), caption (EN, AR), alt text | `history.msx30`: 20 Dec 7,403.589 (fell from 17 Dec 7,439.114); 21 Dec 7,418.468; 22 Dec 7,427.210; 23 Dec 7,456.301; 24 Dec 7,468.156; 27 Dec 7,510.811 each higher; 28 Dec 7,504.608 lower |
| 0.65% average 2026 daily move (`extra.moves.avg_abs_pct` 0.6549) | slide 2 stats and callout (EN, AR), caption (EN, AR) | mean of the absolute % change of all 245 sessions from 1 Jan 2026 to 27 Dec 2026 in `history.msx30` (first change vs 31 Dec 2025 close 5,866.801). Including today it would be 0.6526%, which also shows as 0.65% |
| 19 sessions moved less (`extra.moves.smaller_count`) | slide 2 stats and callout (EN, AR), caption (EN, AR) | sessions with an absolute change below today's 0.0826% (6.203 / 7,510.811): 26 Jan, 26 Feb, 6 Apr, 8 Apr, 5 May, 23 Jul, 30 Jul, 17 Aug, 19 Aug, 25 Aug, 2 Sep, 6 Sep, 13 Sep, 23 Sep, 24 Sep, 8 Oct, 23 Nov, 3 Dec, 6 Dec. Closest: 23 Jul +0.081% and 23 Nov +0.081%, both below 0.0826% |
| 245 earlier 2026 sessions (`extra.moves.prior_sessions`) | slide 2 callout (EN, AR), caption (EN, AR) | count of 2026 rows in `history.msx30` up to 27 Dec; equals `periods.ytd.sessions` (245) |
| "One of 2026's smallest daily moves" (words) | caption (EN, AR) | 226 of 245 earlier sessions moved more |
| OMR 52.6m 2026 daily average; OMR 20.4m 2025 (`extra.daily_stats.avg_2026_omr`, `avg_2025_omr`, `_m`) | slide 5 callout (EN, AR) | Daily Statistics PDF page 1, "Average Trading During Year 2026 Compared to Year 2025", Total Turnover: AVG of 2025 20,414,148; AVG during of 2026 52,622,931 |
| Monday's OMR 47.1m / 47.1 مليون (`market.turnover_omr`; `extra.daily_stats.today_m`) | slide 1 stats, slide 5 callout (EN, AR) | Market Watch 47,081,779.332; PDF total turnover 47,081,779 |
| OMR 5,000 thin-trade line (`extra.thin.limit_omr`) | slide 4 callout, caption | `config.json` `thin_trade_omr` (house rule 5). Turnover: OEIO 3,179.049; SFMI 1,062.18; OCHL 15.00; DGEN 4,173.10; BACS 1,488.948 (all under 5,000); TAOI 13,476.292 (over) |
| +27.92% since end of 2025 (`extra.ytd.value` 27.9165) | slide 6 callout (EN, AR) | 7,504.608 / 5,866.801 (31 Dec 2025, `periods.ytd.start_close`) - 1 |
| "Three sessions left"; "Tuesday to Thursday close out 2026" (words; `extra.sessions_left.value` 3) | slide 6 callout (EN, AR) | exchange-holidays.aspx: no 2026 holiday after 25 Nov; remaining Sun to Thu sessions: 29, 30, 31 Dec |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| Slide 4 table shows company shares only; one bond left out | slide 4 table title, caption ("among company shares") | `top.losers[0]` UFCB "United.Fina Bonds" / "سندات متحدة تمويل" -9.30% is a bond (OMR 266.916 traded). Next three fallers OCHL, DGEN, BACS are shares. Top 3 gainers OEIO, SFMI, TAOI are shares. "Oman & Emirates Holding" is typed for OEIO because MSX's short name is "Oman Emirates Ho." (Arabic from the snapshot) |
| "No MSX disclosure explains these moves" | slide 4 callout, caption | MSX company news JSON per symbol (https://www.msx.om/company-news.aspx?s=SYMBOL&y=&f=&t=&i=all, fetched 28 Dec ~16:05): latest items OEIO 27 Dec (ADX delisting; does not mention the share price, see 27 Dec fact check), SFMI 14 Dec (new subsidiary), TAOI 7 Dec (board resolution), OCHL 4 Nov (board resolutions), DGEN 6 Dec (board member), BACS 16 Dec (preliminary financials). Today's company RSS (https://www.msx.om/rss.aspx?t=Company) and the MSX news calendar (https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026): only fund NAVs and Sohar International Bank's compliance-officer approval today. None gives a reason for a price move |
| Inside MSX 30: 7 rose, 11 fell (`indices.MSX30.up/down`) | slide 3 callout (EN, AR) | Market Watch MSX30 index row: up 7, down 11, unchanged 8. https://www.msx.om/components.aspx (rendered this run) agrees: 7 up, 11 down, 12 flat (4 of them did not trade) |
| OQ Base Industries "pulled it down hardest"; Oman Telecom "held it up most" | slide 3 callout (EN, AR) | components.aspx "Company Weight %" x today's % change: OQBI 7.780 x -1.316% = -0.102 points of index %; OTEL 9.786 x +0.805% = +0.079. Next largest: BKSB -0.052, BKMB -0.050, OCAI +0.047. Sum over all 30 members -0.085% vs actual -0.083%, so the estimate holds (`extra.pull`) |
| "Breadth counts every traded security, including bonds and funds"; "securities" in caption | slide 3 note, caption | `market.up/down/unchanged` 20 + 27 + 24 = 71 = `market.traded_securities`; Daily Statistics "No. of Companies Traded 71" includes bonds (UFCB, NSUK) and funds (OMRF) |
| Sector order and "barely moved" | slide 6 headline and bars | `indices`: INDSI +0.08%, MSXSI +0.05%, BKINV -0.03%, SINSI -0.06%; all within 0.1% |
| "Monday" for the close; next open "tomorrow" (Tuesday) | slides 1 to 3, closing slide, caption | 28 Dec 2026 is a Monday; 29 Dec is a trading day |

## 14-day check

Read captions of the last 12 posts (post branches 22 to 28 Dec). Today's lesson (size a move against a normal day) has not been used. Not repeated: thin trades as the lesson (22 Dec, 24 Dec), foreign flows (23 Dec), index weights as the lesson (23 Dec; here one line on slide 3 only), top-5 concentration (27 Dec; slide 5 shows the table but the callout is the 2026 vs 2025 trading average, not used before). Galfar (spotlight 26 Dec) is not mentioned. Takaful Oman appeared on 24 Dec only as a thin-trade mover; here it is the one mover above OMR 5,000.

## Song

"I'm With You" (Avril Lavigne) is the only `[fits]` option from `song_options.py --slot closing-bell` (pool refreshed 27 Dec), last used 20 Dec, and its note matches a small red day. Backup "The Blue Danube Waltz", last used 21 Dec; not today's before-the-bell song (Somewhere I Belong) or backup (golden hour).
