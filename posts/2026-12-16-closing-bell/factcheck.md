# Fact check: 2026-12-16-closing-bell

All market numbers come from `snapshot.json` (MSX Market Watch, as of 16 Dec 2026 15:00, status Closed; "Daily Statistics 16-12-2026" published 15:41) through refs. `check_post.py` reports 0 typed numbers. The day's change checks out against the history feed: 15 Dec close 7,453.832 + 7.547 = 7,461.379 (+0.1012%, shown as +0.10%).

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| Fifth straight session of gains ("fifth", "Five gains in a row", "الخامسة", "مكسب خامس") | slide 1 headline (EN and AR), slide 2 headline, caption (EN and AR), alt text; `extra.streak` | [MSX 30 daily history feed](https://www.msx.om/trend-chart.aspx) (`history.msx30`) + Market Watch close (`market.msx30`) | 8 Dec 7,282.717 → 9 Dec 7,246.393 (fall) → 10 Dec 7,287.093 → 13 Dec 7,345.940 → 14 Dec 7,410.764 → 15 Dec 7,453.832 → 16 Dec 7,461.379: five rises in a row |
| Daily changes +0.56%, +0.81%, +0.88%, +0.58%, +0.10% and day labels | slide 2 bars; `extra.streak.days` | same | (close / previous close − 1) × 100: 0.5617, 0.8076, 0.8824, 0.5812, 0.1012. Today's is the smallest of the five ("today's step was the smallest") |
| 2.97% over the five sessions | slide 2 callout (EN and AR), caption; `extra.five_session` | same | (7,461.379 / 7,246.393 − 1) × 100 = 2.9668% |
| 20 Oct (20 أكتوبر) | slide 2 callout (EN and AR), caption (EN and AR); `extra.last_higher_close` | [MSX 30 daily history feed](https://www.msx.om/trend-chart.aspx) | Last close above 7,461.379 was 7,554.292 on 2026-10-20; every close from 21 Oct to 15 Dec was lower (highest 7,453.832 on 15 Dec) |
| 11.15% below the 4 May peak (4 مايو) | slide 2 callout (EN and AR); `extra.from_ytd_high` | [MSX 30 daily history feed](https://www.msx.om/trend-chart.aspx) (`periods.ytd.high`) | Highest 2026 close 8,397.650 on 2026-05-04; (7,461.379 / 8,397.650 − 1) × 100 = −11.149% |
| 75.45% of value traded by the top five | slide 4 note; `extra.top5_value_share` | [MSX Market Watch](https://www.msx.om/market-watch-custom.aspx) (snapshot) | OTEL 12,846,512 + BKMB 11,966,410 + OQBI 10,121,974 + ASCO 4,169,763 + OQEP 3,935,131 = 43,039,790; ÷ market turnover 57,045,724 = 75.448% |
| 34 Shariah-compliant companies and funds, third quarter, purification amount (نسبة التطهير) | slide 5 callout (EN and AR); `extra.shariah_list`; caption source line | [MSX Circular 52/2026](https://www.msx.om/msmdocs/images/newsdocs/C-52-2026.pdf) (circulars RSS, 16 Dec 10:05) | "List of Shariah Compliant Companies & Purification Ratios Q3 2026", rows 1 to 34 (includes four real-estate funds: AMAN, JREF, OMRF, PRFD), per AAOIFI; each row has a purification ratio in OMR (e.g. ORDS 0.00448, SAHS 0.01791, many 0.00000). Circular: "The current MSX Shariah Index sample would not be affected by this disclosure." |

Claims checked against the snapshot:

- Breadth: 76 securities traded, 30 up, 14 down, 32 unchanged. Value traded OMR 57,045,724; 5,832 trades.
- Sectors: Services +0.46%, Industry +0.43%, Financial −0.18% (Shariah index +0.01%). Financial was the only one of the three sectors to fall; Services led.
- Oman Telecom led value traded (OMR 12,846,512), down 0.37%; Bank Muscat second (OMR 11,966,410), unchanged at 0.418.
- Thin trades (house rule 5, under OMR 5,000): Construction Material Industries +5.56% on OMR 76.00; Oman Fisheries +4.76% on OMR 1,115.53; Oman Packaging −2.08% on OMR 235.00. Almaha Ceramics +5.77% traded OMR 5,460 (just above the threshold), Oman United Insurance −3.23% OMR 9,201.90, Raysut Cement −2.87% OMR 54,132.67.
- "No MSX disclosure explains these moves": checked each company's disclosure list on msx.om (`snapshot.aspx` SnapNews) and today's company RSS. Latest items: AMCI 31 Oct (board resolutions); CMII 29 Oct (board resolutions); OFCI 3 Nov (new general manager); OUIC 1 Nov (board resolutions); RCCI 10 Dec (waste heat recovery project) and 1 Dec (rights issue allotment); OPCI 14 Oct (Q3 preliminary financials). None was published today or gives a reason for today's move. Today's company RSS holds only fund NAVs.
- News check: web searches for Raysut Cement and for today's MSX session found no named-outlet article explaining today's moves.
- Purification definition (giving away the share of income from non-compliant sources) is general Islamic-finance terminology, not a number.
