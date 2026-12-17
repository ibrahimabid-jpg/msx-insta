# Fact check: 2026-12-17-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx), as of 17 Dec 2026, 15:00, status Closed; "Daily Statistics 17-12-2026" published 15:34. The snapshot was taken twice (15:47 and about 16:15) and market, indices and top lists were identical. The MSX 30 daily history feed is https://www.msx.om/trend-chart.aspx (`history.msx30`, ends 16 Dec). Today is a trading day: Market Watch shows a full session for Thursday 17 Dec.

## Numbers from outside Market Watch's own fields (in `extra`, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Daily changes +0.56%, +0.81%, +0.88%, +0.58%, +0.10% (`extra.run.days[0..4].change_pct`) | slide 2 bars | `history.msx30` (MSX trend-chart feed) | Closes 9 Dec 7,246.393; 10 Dec 7,287.093; 13 Dec 7,345.940; 14 Dec 7,410.764; 15 Dec 7,453.832; 16 Dec 7,461.379. 8 Dec 7,282.717 > 9 Dec, so the run started 10 Dec. |
| Thu 17 Dec -0.30% | slide 2 bars (ref `market.change_pct`) | Market Watch | -0.30; check: 7,439.114 / 7,461.379 - 1 = -0.2984% |
| "Five up days / five straight gains / five-day rise" (typed words) | slides 1, 2, caption, alt text | same closes as above | five rises in a row, 10 to 16 Dec, then a fall on 17 Dec |
| Week +2.09% (`extra.week.value` 2.0862) | slide 2 callout, caption (EN and AR) | Market Watch close 7,439.114 vs `history.msx30` 10 Dec close 7,287.093 | (7,439.114 / 7,287.093 - 1) x 100 = 2.0862 |
| Last Thursday's close 7,287.093 (`extra.week.from_close`) | slide 2 callout | `history.msx30` | 10 Dec 2026: 7,287.093 |
| 24.20% of all MSX trading (`extra.oqbi_share.value` 24.1991) | slide 3 bignum, caption (EN and AR) | Market Watch | OQBI turnover 19,148,145.138 / market turnover 79,127,452.209 x 100 |
| "Almost a quarter" (typed words) | slide 3 headline (EN and AR) | as above | 24.20% |
| MSX 30 stocks OMR 68.0m, busiest since 28 Oct (`indices.MSX30.turnover_omr`, `extra.last_busier`) | slide 4 headline and note, caption (EN and AR), song note | Market Watch indices row MSX30 (turnover 68,047,529.651) and `history.msx30` turnover | The history feed's turnover is the same measure (its 13 to 16 Dec values equal `indices.MSX30.turnover_omr` in those days' snapshots: 53,109,905.182; 41,060,682.861; 65,854,418.195; 54,677,280.126). Most recent higher day: 28 Oct 2026, 93,025,074.436. Highest from 29 Oct to 16 Dec: 66,224,112.792 on 3 Dec, below today. |
| "Four of these five fell" (typed word) | slide 4 note | Market Watch top by value | OQBI -2.94%, OTEL -0.22%, BKMB -1.20%, OMIF -0.48%, OQEP +0.66% |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| OMR 5,000 / 5,000 ريال | slide 5 callout (EN and AR) | `config.json` `thin_trade_omr` (house rule 5) | 5000. Turnover today: MCDE OMR 137.37, OFBS OMR 686.40, OUIC OMR 30.90, DGEN OMR 2,199.42, OFCI OMR 735.71 (all under 5,000); AMCI OMR 13,831.12 (the exception, "except Almaha") |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| No MSX disclosure explains OQ Base Industries' fall | slide 3, caption | OQBI news tab on https://www.msx.om/snapshot.aspx?s=OQBI (rendered in this run); company RSS https://www.msx.om/rss.aspx?t=Company | Latest OQBI item: "Announcing the Resolutions of Board Meeting", 29 Oct 2026. Today's company RSS: Oman Re credit rating and fund NAVs only. No OQBI cash dividend cut-off today on https://www.msx.om/dividends.aspx (its last was 15 Oct 2026). |
| No disclosure explains the top gainers and fallers | slide 5 | MSX news tabs for AMCI, DGEN, OFCI, OFBS (rendered in this run), company RSS | AMCI latest 31 Oct 2026 (board resolutions); DGEN latest 6 Dec 2026 (appointing a board member); OFCI latest 3 Nov 2026 (new general manager); OFBS none. MCDE and OUIC traded OMR 137 and OMR 31, so no further search. |
| OFBS is a bond | slide 5 label "(bond)" | https://www.msx.om/snapshot.aspx?s=OFBS | "ALOMANIYA.F.B23 (OFBS) Bonds Market"; Arabic name "سندات العمانية للتمويل مجانية 2023"; one trade, OMR 686 |
| Financial was the only sector index to rise | slides 1, 6, caption | Market Watch indices | BKINV +0.27%, SINSI -0.11%, INDSI -0.50% (MSXSI Shariah -0.10%) |
| Bank Muscat was the most traded bank, fell 1.20% | slide 6 callout | Market Watch top by value | BKMB OMR 11.7m, -1.20%; next bank BKSB OMR 3.1m; every bank outside the top 10 by value traded under ASCO's OMR 1.2m |
| "Sunday's open" on the closing slide | slide 7 | MSX trades Sunday to Thursday | Friday 18 and Saturday 19 Dec are not trading days |

## Data note (not published)

Market Watch's `price_omr` is the last traded price (LTP). For 7 symbols today it differs from the official close (e.g. DGEN LTP 0.083 vs close 0.081, OMVS 0.408 vs 0.410). This post shows prices only for the five most traded by value, where LTP equals the close (OQBI 0.231, OTEL 1.350, BKMB 0.413, OMIF 0.206, OQEP 0.455, checked against the MarketTicker `ClosePrice` field).
