# Fact check: 2026-12-25-before-the-bell (Week in review, 20–24 Dec 2026)

Friday 25 Dec 2026 is not a trading day (MSX trades Sunday to Thursday), so this is the slot's Friday version: "Week in 5 slides" from `periods.week` and `periods.ytd`.

Market numbers come from `snapshot.json` through refs. Snapshot taken 25 Dec 2026, 09:11 Muscat: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx), as of 24 Dec 2026, 15:00, status Closed; "Daily Statistics 24-12-2026" published 15:25. The MSX 30 daily history feed is https://www.msx.om/trend-chart.aspx (`history.msx30`, ends 24 Dec 2026; its 24 Dec close 7,468.156 equals Market Watch's MSX 30 close, and its 24 Dec turnover 54,999,010.302 equals `indices.MSX30.turnover_omr`).

The history feed has every Sunday-to-Thursday session from 26 Jul to 24 Dec 2026 except 27 Aug (Holy Prophet Birthday Holiday) and 25–26 Nov (National Day Holiday, 2 days), both on https://www.msx.om/exchange-holidays.aspx (opened in this run, rendered in a browser). So the month and week comparisons below are not distorted by missing days.

## Numbers from refs (checked by hand against the snapshot)

| Number | Where | Path | Check |
| --- | --- | --- | --- |
| +0.39% week | slide 1 subhead and bignum; caption; alt text | `periods.week.change_pct` 0.3904 | 7,468.156 / 7,439.114 - 1 |
| 7,468.156 | slide 1 subhead and stats; slides 2 and 4 charts; caption; alt text | `periods.week.end_close` | Market Watch close 24 Dec |
| 7,439.114 | slide 1 note, slide 2 chart | `periods.week.start_close` | `history.msx30` 17 Dec |
| 7,403.589 week low (Sunday) | slide 2 chart and callout | `periods.week.low`, `low_date` 2026-12-20 | `history.msx30` |
| +0.16% Thursday | slide 2 callout | `market.change_pct` 0.16 | 7,468.156 / 7,456.301 - 1 = +0.159% |
| +4.13% December so far | slide 1 stats, slide 3 bars, caption | `periods.month.change_pct` 4.1305 | 7,468.156 / 7,171.920 (30 Nov) - 1 |
| 7,171.920 | slide 3 callout | `periods.month.start_close` (`start_date` 2026-11-30) | `history.msx30` 30 Nov |
| +27.30% in 2026 | slide 1 stats, slide 4 callout, caption | `periods.ytd.change_pct` 27.2952 | 7,468.156 / 5,866.801 (31 Dec 2025) - 1 |
| 8,397.650 on 4 May | slide 4 callout | `periods.ytd.high`, `high_date` 2026-05-04 | maximum of `history.msx30` |
| 11.07% below the peak | slide 4 callout, caption | `periods.ytd.from_high_pct` -11.0685 | 7,468.156 / 8,397.650 - 1 |
| Month-end chart points (8,369.476 Apr high label etc.) | slide 4 chart | `periods.ytd.series` | month-end closes in `history.msx30` |

## Numbers added under `extra` (derived from sources opened in this run, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| "Highest close since 20 Oct" (`extra.high_since`) | slide 1 subhead (EN and AR), slide 1 headline ("best close since October"), caption (EN and AR), alt text | `history.msx30` (https://www.msx.om/trend-chart.aspx) | 20 Oct 2026 close 7,554.292 is the latest close at or above 7,468.156; no close from 21 Oct to 23 Dec reaches it |
| Aug +4.49%, Sep -0.49%, Oct -2.92%, Nov -2.37% (`extra.months.items[0..3].change_pct`) | slide 3 bars; "three down months" in slide 3 headline and caption | `history.msx30` month-end closes | 30 Jul 7,277.197 → 31 Aug 7,604.011 (+4.4909%); 31 Aug → 30 Sep 7,566.818 (-0.4891%); 30 Sep → 29 Oct 7,346.188 (-2.9158%); 29 Oct → 30 Nov 7,171.920 (-2.3722%) |
| +2.09% the week before (`extra.prev_week.change_pct` 2.0862) | caption | `history.msx30` | 10 Dec 7,287.093 → 17 Dec 7,439.114 |
| 5 sessions left in 2026 (`extra.sessions_left.value`) | slide 3 note, caption (EN and AR) | https://www.msx.om/exchange-holidays.aspx (opened 25 Dec 2026, 09:13) | 2026 list ends with National Day Holiday, 25 Nov, (2) days; no holiday 27–31 Dec, so Sun 27, Mon 28, Tue 29, Wed 30, Thu 31 Dec are sessions |
| "A second up week" (typed words) | slide 1 headline (EN and AR) | `history.msx30` | 13–17 Dec +2.09%, 20–24 Dec +0.39% |
| "A Sunday dip, then four gains" / "rose four days in a row" (typed words) | slide 2 headline and callout, caption | `periods.week.series` | Thu 17 7,439.114; Sun 20 7,403.589 (lower); Mon 21 7,418.468; Tue 22 7,427.210; Wed 23 7,456.301; Thu 24 7,468.156 (each higher than the day before) |
| "Ended the week at its high" | slide 2 callout | `periods.week.high` 7,468.156, `high_date` 2026-12-24 | equals the Thursday close |
| "Up over a quarter" (typed words) | slide 4 headline (EN and AR) | `periods.ytd.change_pct` | 27.30% |
| "With a week to go" (typed words) | slide 4 headline (EN and AR) | `extra.sessions_left` | five sessions, 27–31 Dec |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 20 (20–24 Dec 2026) | `source_en` footer, caption source line | MSX daily statistics feed (`daily_statistics` in the snapshot) | "Daily Statistics 20-12-2026" to "Daily Statistics 24-12-2026": five sessions |
| 20, 24 (20 to 24 December 2026) | alt text | as above | as above |
| 30 (30 نوفمبر) | slide 3 callout, Arabic | `periods.month.start_date` | 2026-11-30 |
| 4 (4 مايو) | slide 4 callout, Arabic | `periods.ytd.high_date` | 2026-05-04 |

No company is named in this post, so the owner-holdings rule does not apply. No numbers come from outside MSX.
