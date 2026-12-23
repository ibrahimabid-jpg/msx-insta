# Fact check: 2026-12-23-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx), as of 23 Dec 2026, 03:00 PM, status Closed; "Daily Statistics 23-12-2026" published 15:29 (https://www.msx.om/rss.aspx?t=Daily). The snapshot was taken twice (15:47 and about 16:15) and market, indices, top lists and ticker were identical. Today is a trading day: Wednesday, a full session, and https://www.msx.om/exchange-holidays.aspx (rendered in this run) lists no holiday in December after the 25–26 Nov National Day break, so Thursday 24 Dec ("tomorrow's open" on the closing slide) is a trading day too.

Cross-check against the MSX Daily Statistics PDF for 23-12-2026 (https://www.msx.om/msmdocs/downloads/en_1798025365226_Daily%20Statistics%20-%2023-12-2026.pdf): MSX 30 7,456.30, +29.09, +0.39%; total turnover 46,640,794; trades 5,000; 68 traded, 17 up, 24 down, 27 stable. Closing prices of every security shown (OTEL 1.360, OQEP 0.458, BKSB 0.184, ASCO 0.228, OQBI 0.228, LGCB 0.100, OMCB 0.155, TAOI 0.063, OFCI 0.021, MGMC 0.143) match the PDF's scoreboard and the MSX 30 components list, so last traded price = official close for all of them.

## Numbers from outside Market Watch's own fields (in `extra`, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Oman Telecom 30.02% of all money traded (`extra.daily_stats.otel_share_pct`) | slide 3 note | Daily Statistics PDF, page 2, "Top 5 Securities Traded Based on Value" | OMAN TELECOM 14,002,396, "Turnover % out of Total" 30.02% (check: 14,002,396 / 46,640,794 = 30.022%) |
| Omani bought OMR 36.5m, sold OMR 38.4m (`extra.daily_stats.omani_buy_omr`, `omani_sell_omr`) | slide 4 table | Daily Statistics PDF, page 2, "Buy & Sell by Groups" | Buy turnover OMANIS 36,476,212; Sell turnover OMANIS 38,364,115 |
| Non-Omani bought OMR 10.2m / 10.2 مليون, sold OMR 8.3m / 8.3 مليون (`extra.daily_stats.non_omani_buy_omr`, `non_omani_sell_omr`, `_m`) | slide 4 table, caption (EN and AR) | same table; page 1 overview | Buy: GCC 7,869,421 + ARABS 8,244 + FOREIGN 2,286,917 = 10,164,582 (overview: "bought by Non-Omanis ... Rial 10,165 thousand, 21.79%"). Sell: GCC 6,411,577 + ARABS 89,976 + FOREIGN 1,775,126 = 8,276,679 (overview: "Rial 8,277 thousand ... 17.75%") |
| Net OMR 1.9m / 1.9 مليون (`extra.daily_stats.non_omani_net_omr`, `non_omani_net_m`) | slide 4 callout (EN and AR), caption | page 1 overview | "net foreign investment on the market Increased to Rial 1,888 thousand by 4.05%"; 10,164,582 - 8,276,679 = 1,887,903 |
| "Omani investors were net sellers by the same amount" (typed words) | slide 4 callout (EN and AR), caption | page 2 | Buy and sell totals are both 46,640,794; Omani 36,476,212 - 38,364,115 = -1,887,903 |
| Institutions 88.75% of buying (`extra.daily_stats.institutions_buy_pct`) | slide 4 note | page 2, Buy, Turnover (%) by Groups | Institutions total 88.75%, Individuals 11.25% |
| "Second- and third-biggest members"; Bank Muscat "the biggest" (typed words) | slide 5 callout (EN and AR), caption ("two of its biggest members") | https://www.msx.om/components.aspx (rendered in this run, `extra.weights`) | CompWt, Date 2026-12-23: BKMB 10.2240, OTEL 9.7860, BKSB 9.6580, then OQEP 8.9880, OQGN 8.8550, OQBI 7.7800 |
| "Their gains outweighed falls in Bank Muscat and OQ Base Industries"; "two big names did the lifting" (typed words) | slide 5 callout, slide 1 subhead, caption | components list weights x PerChange | OTEL 9.786 x 2.49% = +0.244 pts of index %; BKSB 9.658 x 2.22% = +0.214; BKMB 10.224 x -1.21% = -0.124; OQBI 7.780 x -1.72% = -0.134. Sum over all 30 members = +0.386%, against the actual +0.392%, so the estimate holds. OTEL + BKSB (+0.458) alone exceed the index's whole gain |
| "Third day in a row" / "للجلسة الثالثة على التوالي" (typed words; `extra.streak`) | slide 1 headline, caption (EN and AR), alt text | `history.msx30` (https://www.msx.om/trend-chart.aspx) and today's close | 17 Dec 7,439.114 -> 20 Dec 7,403.589 (fall) -> 21 Dec 7,418.468 -> 22 Dec 7,427.210 -> 23 Dec 7,456.301 (three rises) |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| OMR 5,000 | slide 2 callout | `config.json` `thin_trade_omr` (house rule 5) | 5000. Turnover today: LGCB OMR 3,000.00, OMCB OMR 264.59, TAOI OMR 108.30, MGMC OMR 715.00 (four under 5,000); OTEL OMR 14,002,396 and OFCI OMR 19,721.65 (above) |
| 2024 (bond labels) | slide 2 bar labels | `top.gainers` names and the Daily Statistics scoreboard | "LIVA CONV.BONDS 24" / "سندات ليفا قابلة للتحول الالزامي 2024"; "OMINVEST BONDS 24" / "سندات اومنفست القابلة للتحول الإلزامي 2024" |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| The top two gainers are mandatory convertible bonds | slide 2 callout | MSX Arabic names in the snapshot and the PDF | both names read "سندات ... القابلة للتحول الإلزامي" (bonds, mandatorily convertible) |
| No MSX disclosure explains any of the six top moves (incl. Oman Telecom and Sohar International Bank) | slide 2 callout, slide 3 note, caption | MSX news tabs, https://www.msx.om/snapshot.aspx?s=SYMBOL (SnapNews, fetched in this run), and today's company RSS https://www.msx.om/rss.aspx?t=Company | OTEL latest 19 Nov 2026 (MSX discussion session link); BKSB latest 15 Oct 2026 (Q3 preliminary financials); LGCB no news items; LIVA (issuer) latest 14 Dec 2026 (board resolutions); OMCB latest 1 Jul 2026 (bondholder meeting resolutions); OMVS (issuer) latest 12 Nov 2026 (board resolutions); TAOI latest 7 Dec 2026 (board resolution); OFCI latest 3 Nov 2026 (new general manager); MGMC latest 8 Nov 2026 (set-off of accumulated losses). Today's company RSS: fund NAVs only. Web searches for Omantel and Sohar International news found nothing explaining today's moves |
| Services led, Industry slipped | slide 5 | Market Watch indices; PDF "Indices Performance" | SINSI +0.55%, BKINV +0.03%, INDSI -0.25%, MSXSI +0.14% |

## Data note (not published)

`periods.*` in the snapshot still end on 22 Dec (the history feed had not added today's close when both snapshots were taken), so this post uses no `periods` value.
