# Fact check: 2026-12-20-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx), as of 20 Dec 2026, 03:00 PM, status Closed; "Daily Statistics 20-12-2026" published 15:29 (https://www.msx.om/rss.aspx?t=Daily). The snapshot was taken twice (15:47 and about 16:40) and market, indices, top lists and ticker were identical. The MSX 30 daily history feed is https://www.msx.om/trend-chart.aspx (`history.msx30`, ends 17 Dec). Today is a trading day: Sunday, a full session on Market Watch, and a Daily Statistics notice for 20-12-2026.

## Numbers from outside Market Watch's own fields (in `extra`, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| "Second straight fall" (typed words) | slide 1 bignum note, caption (EN and AR) | `history.msx30` and Market Watch (`extra.prev_day`) | 17 Dec 7,439.114 vs 16 Dec 7,461.379 = -0.2984%; today 7,403.589 vs 7,439.114 = -0.4775% (Market Watch -0.48) |
| December +3.23% (`extra.month.value` 3.2302) | slide 2 callout (EN and AR), caption (EN and AR) | `history.msx30` 30 Nov close and Market Watch close | (7,403.589 / 7,171.920 - 1) x 100 = 3.2302 |
| 30 Nov close 7,171.920 (`extra.month.from_close`) | slide 2 callout | `history.msx30` | 2026-11-30: 7,171.92 |
| "30 Nov" (typed date) | slide 2 callout (EN) | `history.msx30` | last close of November is 30 Nov 2026 |
| Oman Telecom 28.75% of all money traded (`extra.otel_share.value` 28.7469) | slide 4 note, caption | Market Watch | OTEL turnover 16,615,271.498 / market turnover 57,798,516.343 x 100 |
| Oman Fisheries 0.021 to 0.022 (`extra.ofci.prev_close`, `extra.ofci.close`) | slide 6 stats | https://www.msx.om/snapshot.aspx?s=OFCI (rendered in this run) | PrevClose 0.021, ClosePrice 0.022, ChangeVal 0.001, Change 4.76, 24 trades, turnover 16,471 |
| "One baiza" / "a single baiza" / "one-baiza step" (typed words) | slide 6 headline and text (EN and AR), caption, alt text | as above | ChangeVal 0.001 OMR = 1 baiza |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| OMR 5,000 | slide 5 note | `config.json` `thin_trade_omr` (house rule 5) | 5000. Turnover today: OCHL OMR 1,729.63, OQIC OMR 110.16, OFMI OMR 1,389.90 (all under 5,000); ABMB OMR 114,165.74, OFCI OMR 16,471.04, OAB OMR 423,545.80 (all above) |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| "More than twice / over twice as many fell as rose" | slide 1 callout (EN and AR) | Market Watch `market.down`, `market.up` | 30 fell, 11 rose; 30 / 11 = 2.7 |
| "Inside MSX 30: 17 down, 2 up, 9 flat" | slide 2, caption | Market Watch indices row MSX30 (`indices.MSX30`) | up 2, down 17, unchanged 9 |
| Every sector index fell; Services fell the most | slide 3, caption | Market Watch indices | BKINV -0.31%, INDSI -0.43%, SINSI -0.66%, MSXSI (Shariah) -0.26% |
| Services: none rose | slide 3 callout | Market Watch indices row SINSI | up 0, down 12, unchanged 3 |
| "Four of these five fell; OQ Exploration and Production was flat" | slide 4 note | Market Watch top by value | OTEL -0.74%, BKMB -1.69%, OQEP 0.00%, BKSB -0.56%, OQBI -0.43% |
| Oman Arab Bank had the day's biggest % fall | caption | Market Watch top losers | OAB -6.84% is `top.losers[0]` |
| No MSX disclosure explains the top movers | slide 5 note, caption | MSX news tabs rendered in this run (https://www.msx.om/snapshot.aspx?s=SYMBOL) and company RSS https://www.msx.om/rss.aspx?t=Company | OAB latest 13 Dec 2026 (CEO resignation at subsidiary alizz islamic bank), nothing since; ABMB no news items; OFCI latest 3 Nov 2026 (new general manager); OCHL latest 4 Nov 2026 (board resolutions); OQIC latest 31 Oct 2026 (board resolutions); OFMI latest 10 Nov 2026 (renaming to Atyab Group). Today's company RSS: fund NAVs and Barka Water and Power board resolutions only. Web search for Oman Arab Bank news (English and Arabic) found no outlet explaining today's move; a Gulf News item on a Bank Nizwa proposal for alizz islamic bank is from July 2026 and was not used. |
| Ahli Bank Bonds 25 is a bond | slide 5 (name as listed) | https://www.msx.om/snapshot.aspx?s=ABMB | GroupEn "Bonds Market"; PrevClose 0.105, ClosePrice 0.121; 8 trades |
| "Monday's open" on the closing slide | slide 7 | MSX trades Sunday to Thursday | Monday 21 Dec 2026 is a trading day; the 19 Dec week-ahead post found no MSX holidays this week |

## Data note (not published)

Market Watch's `price_omr` is the last traded price (LTP). Today LTP differs from the official close for 4 symbols only (BACS, NS25, RCCI, SBMB), none of which appear in this post. Prices shown (OTEL 1.340, BKMB 0.406, OQEP 0.455, BKSB 0.179, OQBI 0.230, OFCI 0.022) equal the MarketTicker `ClosePrice` field.
