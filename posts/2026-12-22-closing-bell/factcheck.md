# Fact check: 2026-12-22-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx), as of 22 Dec 2026, 03:00 PM, status Closed; "Daily Statistics 22-12-2026" published 15:23 (https://www.msx.om/rss.aspx?t=Daily). The snapshot was taken twice (15:47 and 15:54 Muscat); market, indices, top lists and ticker were identical.

Every Market Watch figure used in the post was cross-checked against MSX's official **Daily Statistics 22-12-2026** PDF (https://www.msx.om/msmdocs/downloads/en_1797938636856_Daily%20Statistics%20-%2022-12-2026.pdf, linked from Market Watch as "Muscat Stock Exchange - 03:23 PM", read in this run): MSX 30 7,427.21, +8.74 points, +0.12%; total turnover 44,797,885; trades 4,615; 71 traded, 27 up, 19 down, 25 stable; sector indices Financial +0.08%, Industry -0.25%, Services +0.38%, Shariah +0.17%; top 5 by value OTEL 12,131,399 (27.08%), LIVA 6,986,275 (15.60%), OQGN 5,896,586, BKSB 4,984,661, OQBI 3,575,983. All match.

Today is a trading day: Tuesday 22 Dec 2026 is not on https://www.msx.om/exchange-holidays.aspx (rendered in this run; the 2026 list ends with National Day Holiday, 25 Nov, 2 days), Market Watch shows a full session, and MSX published Daily Statistics for 22-12-2026. Wednesday 23 Dec is not on the list either ("Follow for Wednesday's open").

## Numbers from outside Market Watch's own fields (in `extra`, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Value traded fell 23.24% (`extra.daily_stats.value_change_pct` -23.24) | slide 1 subhead (EN and AR), slide 2 table, caption (EN and AR), alt text | Daily Statistics 22-12-2026, page 1 | "Var% (Daily)" Total Turnover -23.24%; overview: "decline of -23.2% compared with last trading session which recorded Rial 58.364 million". Check: 44,797,885 / 58,363,900 - 1 = -23.24% |
| Monday value traded OMR 58.4m (`extra.daily_stats.prev_turnover_omr` 58,363,900; `extra.ar.prev_value`) | slide 2 table | Daily Statistics 22-12-2026, page 1 | 21/Dec/2026 Total Turnover 58,363,900 (also matches the 21 Dec snapshot on post/2026-12-21-closing-bell: 58,363,900.438) |
| Tuesday value traded OMR 44.8m (`extra.daily_stats.turnover_omr`; `extra.ar.value`) | slide 2 table, Arabic caption | Daily Statistics 22-12-2026 | 22/Dec/2026 Total Turnover 44,797,885 (= `market.turnover_omr` 44,797,885.26) |
| Trades 4,398 → 4,615, +4.93% (`extra.daily_stats.prev_trades`, `.trades`, `.trades_change_pct`) | slide 2 table; "trades went up" in slide 1, caption, alt text | Daily Statistics 22-12-2026 | No. of Trades 4,398 (21 Dec) and 4,615 (22 Dec); Var% 4.93% |
| Number of trades per security (`extra.trades.*`): OTEL 114, LIVA 4, OQGN 578, BKSB 568, OQBI 591, OCHL 4, NBII 1, AMCI 4, SFMI 1, BACS 7, DIDI 2 | slide 3 table and headline, slide 4 table, caption (EN and AR) | "No Of Trades" on https://www.msx.om/snapshot.aspx?s=SYMBOL for each symbol, rendered in this run (15:50–15:56) | as listed. LIVA page: Volume 25,404,637, Last Trade Volume 6,351,159, Turnover 6,986,275, Prev Close 0.339, Close 0.339 (4 × 6,351,159 ≈ 25,404,637) |
| MSX 30 up 26.60% since the end of 2025 (`extra.ytd.value` 26.5973) | slide 5 callout (EN and AR) | MSX 30 history feed https://www.msx.om/trend-chart.aspx (`periods.ytd.start_close` 5,866.801 on 2025-12-31) and today's close 7,427.21 (Daily Statistics) | 7,427.210 / 5,866.801 - 1 = 26.5973% |
| Arabic money strings (`extra.ar.*`): 58.4 / 44.8 / 7.0 مليون ريال عماني | slide 3 Arabic headline, Arabic caption | same values as above, rounded like `omr_m` | 58,363,900; 44,797,885; LIVA 6,986,275 |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| OMR 5,000 | slide 4 note, caption | `config.json` `thin_trade_omr` (house rule 5) | 5000. Turnover today: OCHL OMR 1,111.35, NBII 1,298.20, AMCI 2,624.05, SFMI 103.80, BACS 3,575.26, DIDI 557.00, all under 5,000 |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| "A second straight rise" / "rose again" / "for a second day" | slides 1, caption (EN and AR) | `history.msx30` and Daily Statistics | 17 Dec 7,439.114; 20 Dec 7,403.589 (down); 21 Dec 7,418.468 (+0.20%); 22 Dec 7,427.21 (+0.12%) |
| "Seven trading sessions are left in 2026" | slide 5 callout (EN and AR) | MSX exchange holidays page (no holiday after 25–26 Nov in 2026) and the calendar | Sun–Thu trading days after today: 23, 24, 27, 28, 29, 30, 31 Dec = 7 |
| Inside MSX 30: 9 rose, 8 fell | slide 2 callout | Market Watch indices row MSX30 (`indices.MSX30`) | up 9, down 8, unchanged 9 |
| "More deals for less money means the average deal was smaller" | slide 2 text | Daily Statistics | 58,363,900 / 4,398 ≈ OMR 13,271 per trade on Monday; 44,797,885 / 4,615 ≈ OMR 9,707 on Tuesday (not printed) |
| Liva Group "drew the second-most money" and "its price did not move" | slide 3 callout, caption (EN and AR) | Daily Statistics top 5 by value; https://www.msx.om/snapshot.aspx?s=LIVA | LIVA 2nd, 6,986,275 (15.60% of total); Prev Close 0.339, Close 0.339, change 0.00% |
| Top gainers and fallers among company shares | slide 4 | Daily Statistics "Top 5 Gainers / Top 5 Loser Based on Var % of Share Prices", Market Watch top lists, and each snapshot page | Official gainers: OCHL +10.00% (0.150→0.165), NBII +10.00% (5.901→6.491), OFB6 +7.69% (bond, left out), AMCI +5.77% (0.260→0.275), UFCI +3.33%. Official losers: SFMI -7.55% (0.649→0.600), AMAN -5.46% (fund, left out), BACS -3.70% (0.135→0.130), DIDI -2.11% (0.284→0.278), PRFD -1.73% (fund, left out). Market segments per snapshot pages: OCHL, NBII, AMCI, SFMI, BACS Parallel Market; DIDI Regular Market; OFB6 Bonds Market; AMAN Collective Investment Funds Market |
| "No MSX disclosure explains these moves" | slide 4 note | MSX company news calendar (https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026) and each company's news tab on snapshot.aspx, rendered in this run | Today's company news: fund NAVs only. Latest items: OCHL 4 Nov (board resolutions); NBII 18 Nov (MSX discussion session link); AMCI 31 Oct (board resolutions); SFMI 14 Dec (new wholly owned subsidiary); BACS 16 Dec (preliminary financials to 30 Nov); DIDI 15 Nov (board resolutions). None was published today or gives a reason for today's price move. Circulars today concern two closed (SAOC) companies, OCTAL Holding and AASAAL |
| "Bonds and funds are left out" | slide 4 note | as above | OFB6 (Omaniya Financial bonds 2026), AMAN and PRFD (real estate funds) |

## 14-day check

- Liva Group: mentioned in one line on 14 Dec before-the-bell (published; board approved 2027 plans). Not featured since. Today it appears because of the trade count behind its value traded.
- Number of trades as a lesson: not used in the last 14 days. Related but different: 14 Dec ("check turnover before reading a % move", value = shares × price) and 17 Dec draft (busiest trading since 28 Oct).
- Breadth (20 Dec draft) and index weights (21 Dec draft) appear here only as context.

## Data notes (not published)

- **Market Watch's change % for AMAN is wrong today.** Market Watch, the top-losers tab and `snapshot.json` show AMAN -9.09% (change -0.005); its snapshot page shows Prev Close 0.055 and Close 0.052, and the official Daily Statistics shows -5.46%. Similar for PRFD: Market Watch -0.58%, Daily Statistics -1.73% (0.173 → 0.170). Both are funds and are left out of the post. Future runs should check top movers against the Daily Statistics PDF.
- Market Watch's `price_omr` is the last traded price. Today it differs from the official close for DBIH, MFCI, NAPI, NS25, NS26, NSUK, PRFD, RCCI and SIB1. No prices are printed in this post.
