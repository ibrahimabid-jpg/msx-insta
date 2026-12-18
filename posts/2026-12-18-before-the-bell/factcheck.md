# Fact check: 2026-12-18-before-the-bell (Week in review, 13–17 Dec 2026)

Friday 18 Dec 2026 is not a trading day (MSX trades Sunday to Thursday), so this is the slot's Friday version: "Week in 5 slides" from `periods.week` and `periods.ytd`.

Market numbers come from `snapshot.json` through refs. Snapshot taken 18 Dec 2026, 09:11 Muscat: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx), as of 17 Dec 2026, 15:00, status Closed; "Daily Statistics 17-12-2026" published 15:34. The MSX 30 daily history feed is https://www.msx.om/trend-chart.aspx (`history.msx30`, ends 17 Dec 2026; its 17 Dec close 7,439.114 equals Market Watch's MSX 30 close, and its 17 Dec turnover 68,047,529.651 equals `indices.MSX30.turnover_omr`).

The history feed has every Sunday-to-Thursday session from 27 Sep to 17 Dec 2026 except 25 and 26 Nov, which are the National Day Holiday (2 days from 25 Nov) on https://www.msx.om/exchange-holidays.aspx (opened in this run). So the weekly comparisons below are not distorted by missing days.

## Numbers from refs (checked by hand against the snapshot)

| Number | Where | Path | Check |
| --- | --- | --- | --- |
| +2.09% week | slide 1 subhead, bignum; caption; alt text | `periods.week.change_pct` 2.0862 | 7,439.114 / 7,287.093 - 1 |
| 7,439.114 | slide 1, slide 2 chart, slide 4 chart, caption | `periods.week.end_close` | Market Watch close 17 Dec |
| 7,287.093 | slide 1 note, slide 2 chart | `periods.week.start_close` | `history.msx30` 10 Dec |
| +3.73% December | slide 1 stats, slide 4 callout | `periods.month.change_pct` 3.7256 | 7,439.114 / 7,171.920 (30 Nov) - 1 |
| +26.80% in 2026 | slide 1 stats, caption | `periods.ytd.change_pct` 26.8002 | 7,439.114 / 5,866.801 (31 Dec 2025) - 1 |
| 7,461.379 week high | slide 2 chart and callout | `periods.week.high` (16 Dec) | `history.msx30` |
| 0.30% Thursday fall | slide 2 callout | `market.change_pct` -0.30 | 7,439.114 / 7,461.379 - 1 = -0.2984% |
| OMR 282.7m in MSX 30 stocks | slide 3 subhead, caption | `periods.week.turnover_omr` 282,749,816.015 | sum of the five daily turnovers below |
| 8,397.650 on 4 May | slide 4 callout | `periods.ytd.high`, `periods.ytd.high_date` 2026-05-04 | `history.msx30` maximum |
| 11.41% below the peak | slide 4 callout, caption | `periods.ytd.from_high_pct` -11.4143 | 7,439.114 / 8,397.650 - 1 |

## Numbers added under `extra` (derived from `history.msx30`, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Daily value traded in MSX 30 stocks: 53.1, 41.1, 65.9, 54.7, 68.0 (OMR m) (`extra.week_days.days[0..4].turnover_omr_m`) | slide 3 bars | `history.msx30` turnover, 13–17 Dec | 53,109,905.182; 41,060,682.861; 65,854,418.195; 54,677,280.126; 68,047,529.651 |
| Last week OMR 226.2m (`extra.prev_week.turnover_omr`) | used for the change below | `history.msx30`, 6–10 Dec | 46,764,911.760 + 45,458,179.464 + 48,972,090.450 + 46,887,197.257 + 38,156,444.439 = 226,238,823.370 |
| Up 24.98% on last week (`extra.turnover_change.value` 24.9785) | slide 3 subhead (EN and AR) | as above | 282,749,816.015 / 226,238,823.370 - 1 |
| "Best week since early October" (`extra.best_week_since`) | slide 1 headline (EN and AR), caption (EN and AR), alt text | `history.msx30`, Thursday-to-Thursday closes | Week of 4–8 Oct: 7,598.512 (1 Oct) to 7,832.249 (8 Oct) = +3.08%. Every week since was smaller: 11–15 Oct -1.97%, 18–22 Oct -3.89%, 25–29 Oct -0.45%, 1–5 Nov -0.95%, 8–12 Nov +1.08%, 15–19 Nov -1.29%, 22–24 Nov -0.98%, 29 Nov–3 Dec +1.44%, 6–10 Dec -0.07% |
| "The most in a week since late October" (`extra.busiest_week_since`) | slide 3 subhead (EN and AR), caption (EN and AR) | `history.msx30` turnover by week | Week of 25–29 Oct: OMR 290,912,702.033, above this week. Every week since was lower: 168.9m, 191.2m, 227.7m, 118.2m, 261.7m, 226.2m |
| "Highest close since 20 Oct" (`extra.high_since`) | slide 2 callout (EN and AR), caption | `history.msx30` | 20 Oct 2026 close 7,554.292 is the latest close above 7,461.379 (16 Dec) |
| "Four up days, then a dip" / "Four straight gains" (typed words) | slide 2 headline, caption | `periods.week.series` | Sun 13 7,345.940; Mon 14 7,410.764; Tue 15 7,453.832; Wed 16 7,461.379 (each higher than the day before, starting from 7,287.093); Thu 17 7,439.114 (lower) |
| "Up over a quarter" (typed words) | slide 4 headline (EN and AR) | `periods.ytd.change_pct` | 26.80% |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 13 (13–17 Dec 2026) | `source_en` footer, caption source line, alt text | `periods.week.series` dates | This week's sessions: 13, 14, 15, 16, 17 Dec 2026 |
| 17 (13 to 17 December) | alt text | as above | last session 17 Dec 2026 = `market.as_of_date` |
| 4 (4 مايو) | slide 4 callout, Arabic | `periods.ytd.high_date` | 2026-05-04 |

"4 May", "20 Oct" and "17 Dec" in English pass the checker's date pattern; they come from `periods.ytd.high_date`, `extra.high_since.date` and `market.as_of_date`.

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| "Sunday's open" on the closing slide | slide 5 | MSX trades Sunday to Thursday; Saturday 19 Dec is not a trading day, and no holiday is listed for 20 Dec on https://www.msx.om/exchange-holidays.aspx |
| Turnover counts MSX 30 stocks only, not the whole market | slide 3 title and subhead, caption | The history feed's turnover equals `indices.MSX30.turnover_omr` (17 Dec: 68,047,529.651), while whole-market turnover that day was `market.turnover_omr` 79,127,452.209 |
