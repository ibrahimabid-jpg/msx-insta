# Fact check: 2026-12-15-closing-bell

All market numbers come from `snapshot.json` (MSX Market Watch, as of 15 Dec 2026 15:00, status Closed; "Daily Statistics 15-12-2026" published 15:25) through refs. `check_post.py` reports 0 typed numbers. The day's change checks out against the history feed: 14 Dec close 7,410.764 + 43.068 = 7,453.832.

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| Fourth straight session of gains ("fourth", "Four up days", "الرابعة", "أربع جلسات") | slide 1 headline (EN and AR), slide 5 headline, caption, alt text; `extra.streak` | [MSX 30 daily history feed](https://www.msx.om/trend-chart.aspx) (`history.msx30`) + Market Watch close (`market.msx30`) | 8 Dec 7,282.717 → 9 Dec 7,246.393 (fall) → 10 Dec 7,287.093 → 13 Dec 7,345.940 → 14 Dec 7,410.764 → 15 Dec 7,453.832: four rises in a row |
| 20 Oct (20 أكتوبر) | slide 5 callout (EN and AR), caption (EN and AR); `extra.last_higher_close` | [MSX 30 daily history feed](https://www.msx.om/trend-chart.aspx) | Last close above 7,453.832 was 7,554.292 on 2026-10-20; every close from 21 Oct to 14 Dec was lower (highest 7,439.921 on 21 Oct) |
| 11.24% below the 4 May peak (4 مايو) | slide 5 callout (EN and AR); `extra.from_ytd_high` | [MSX 30 daily history feed](https://www.msx.om/trend-chart.aspx) (`periods.ytd.high`) | Highest 2026 close 8,397.650 on 2026-05-04; (7,453.832 / 8,397.650 − 1) × 100 = −11.239% |
| Six-session chart points and day labels (Tue 8 … Tue 15) | slide 5 line chart; `extra.recent.series` | [MSX 30 daily history feed](https://www.msx.om/trend-chart.aspx) + Market Watch | Closes listed in the streak row above |
| "SMN Power Holding" | slide 2 label (typed to fix MSX's title-casing "Smn") | `top.gainers.SMNP` | MSX name "Smn Power Holding" / "اس ام ان باور القابضة" |

Claims checked against the snapshot:

- Breadth: 62 securities traded, 26 up, 11 down, 25 unchanged. Value traded OMR 69,232,979; 5,543 trades.
- Sectors: Services +1.05%, Industry +0.08%, Financial +0.02% (Shariah index +0.38%). Services led the three sectors.
- "Power companies led the gainers" / "four of the top five gainer spots": top five gainers were SMN Power Holding +6.98%, Dhofar Generating (ظفار لتوليد الكهرباء) +5.13%, Albatinah Power +4.07%, Al Suwadi Power +3.62%, Raysut Cement +3.57%. The first four are power generators.
- Thin trades (house rule 5, under OMR 5,000): Taageer Finance −3.64% on OMR 563.00; Majan College −1.46% on OMR 945.00. Muscat Finance −2.90% traded OMR 7,100.25 (above the threshold). All three top gainers were above it (SMNP OMR 19,751; DGEN OMR 26,490; BATP OMR 219,276).
- Bank Muscat closed unchanged (0.418, 0.00%) with OMR 12,552,133 traded, second by value. Oman Telecom led value traded (OMR 14,036,139).
- "No MSX disclosure explains these moves": checked each company's disclosure list on msx.om (`snapshot.aspx/SnapNews`) and today's company RSS. Latest items: SMNP 9 Nov (board resolutions); DGEN 6 Dec (board member appointed); BATP 24 Nov (APSR preliminary approval for proposed merger); SUWP 29 Nov (same); TFCI 31 Oct (board resolutions); MFCI 31 Oct (board resolutions). None was published today or gives a reason for today's move. Today's RSS holds only fund NAVs and a JREF meeting notice.
- News check: a web search for today's power-stock moves found only 28 Mar 2026 articles (Times of Oman, GCC Business News) on new Nama PWP power purchase agreements. They say nothing about today's prices, so they are not used as a reason.
