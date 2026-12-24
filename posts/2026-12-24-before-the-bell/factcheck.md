# Fact check: 2026-12-24-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch and the MSX 30 daily history feed. Snapshot fetched 24 Dec 2026 09:11 Muscat.

**As-of date.** Market Watch stamped its figures "2026-12-23 03:00 PM" (status Closed), and the MSX homepage reads "MSX 30 | AS ON 03:00 PM | DEC 23, 2026 | CLOSED" (rendered 09:14). The figures are Wednesday 23 Dec's close: MSX 30 7,456.301 (+0.39%) equals the history row for 2026-12-23, and MSX's "Daily Statistics 23-12-2026" was published 23 Dec 15:29. No correction needed. Checked with `--expect-date 2026-12-23`.

Today is a trading day: Thursday 24 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 24 Dec 09:11; its 2026 list ends with National Day Holiday, 25 Nov, 2 days).

| Number | Where | Source |
| --- | --- | --- |
| 7,456.301 (`market.msx30`) | slide 1 bignum, slide 2 chart, caption (EN and AR), alt text | snapshot, close of 23 Dec |
| +0.39% (`market.change_pct` 0.39) | slide 1 stats | snapshot |
| +0.23% (`periods.week.change_pct` 0.231) | slide 1 stats | snapshot: 17 Dec close 7,439.114 to 23 Dec close 7,456.301 (recomputed: +0.2310%) |
| +3.97% (`periods.month.change_pct` 3.9652) | slide 1 stats | snapshot: 30 Nov close 7,171.920 to 23 Dec close (recomputed: +3.9652%) |
| 0.07% (`periods.month.from_high_pct` -0.0681) | slide 1 headline (EN and AR), caption (EN and AR), alt text | snapshot: 7,456.301 against December's highest close, 7,461.379 (recomputed: -0.0681%) |
| 7,461.379, 16 Dec (`periods.month.high`, `high_date` 2026-12-16) | slide 2 stats | snapshot; history row 2026-12-16 close 7,461.379. "16 Dec" typed in the label (date pattern) |
| 7,439.114, 17 Dec (`periods.week.start_close`) | slide 2 chart, stats and callout (EN and AR), caption (EN and AR), alt text | snapshot; history row 2026-12-17. "17 Dec" typed in the label (date pattern) |
| Week chart points 7,439.114 / 7,403.589 / 7,418.468 / 7,427.210 / 7,456.301 (`periods.week.series`) | slide 2 line chart | snapshot history rows 17, 20, 21, 22, 23 Dec |
| "Three gains in a row" (typed as a word) | slide 1 bignum note, slide 5 list, caption (EN and AR) | history: 20 Dec 7,403.589 (down); 21 Dec 7,418.468, 22 Dec 7,427.210, 23 Dec 7,456.301 (each up on the day before) |

## Numbers from outside the MSX snapshot (in `extra`, referenced)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| $90.2 Brent (`extra.brent.value` 90.23) | slide 4 stats, caption | Reuters, dateline Dec 24, via [Investing.com](https://www.investing.com/news/commodities-news/oil-prices-drop-as-supply-fears-recede-after-trump-rules-out-immediate-iran-action-5103601) | "Brent futures fell 42 cents, or 0.5%, to $90.23 a barrel by 0330 GMT" |
| -42 cents (`extra.brent.change_cents`) | slide 4 stats | same report | "fell 42 cents" |
| -3.46% Wednesday (`extra.brent.settle_wed_change_pct`) | slide 4 stats | Reuters (NEW YORK) via [Business Standard](https://www.business-standard.com/markets/commodities/oil-prices-fall-over-3-as-trump-rules-out-immediate-action-against-iran-126122400042_1.html), first published 24 Dec 09:05 IST | "Brent crude futures finished down $3.25, or 3.46 per cent, at $90.65 a barrel" |
| 0330 GMT, 07:30 Muscat (typed) | slide 4 note | Investing.com/Reuters report above; Muscat is GMT+4 | "by 0330 GMT" |
| 2027 holidays: 13 and 14 Jan, 8 to 12 Mar, 16 to 19 May, 6 Jun, 15 Aug, 24 and 25 Nov, 26 Dec (`extra.holidays_2027.*`, Arabic forms `*_ar`) | slide 3 table and note | [Times of Oman, "Oman announces public holidays for 2027"](https://timesofoman.com/article/180736-oman-announces-public-holidays-for-2027), Wed 23 Dec 11:57, citing the Oman News Agency | "Accession Day, which will be observed on Thursday, January 14, 2027, while the National Day holiday will fall on Wednesday and Thursday, November 24 and 25"; "The Eid Al Fitr holiday will begin on Monday, March 8, and continue until Friday, March 12, 2027"; "The Eid Al Adha holiday has been scheduled from Sunday, May 16, to Wednesday, May 19"; "Isra and Mi'raj for the Hijri year 1448 will fall on Wednesday, January 13, while the Hijri New Year will be observed on Sunday, June 6"; "The Prophet Mohammed's birthday will be observed on Sunday, August 15, while Isra and Mi'raj for the Hijri year 1449 will fall on Sunday, December 26." |
| 1449 AH (typed) | slide 3 note | same article | "Isra and Mi'raj for the Hijri year 1449" |
| Six sessions left (`extra.sessions_left.value` 6, typed as a word) | slide 5 list | [MSX exchange holidays](https://www.msx.om/exchange-holidays.aspx), rendered 24 Dec 09:11 | Sunday to Thursday from 24 to 31 Dec: 24, 27, 28, 29, 30, 31 Dec; no 2026 holiday after 25 Nov |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| No company disclosures since Wednesday's close apart from fund prices | slide 1 callout, caption (EN and AR) | Company RSS (https://www.msx.om/rss.aspx?t=Company, fetched 09:11 and 09:21): 14 items, all "Daily Net Asset Value / NAV", 24 Dec 07:53 to 08:09. MSX company news calendar (calendar-news.aspx?t=1&fr=12&to=12&ye=2026, rendered 09:11 and 09:21) and the homepage news feed (api.aspx/latestnews): newest items are fund NAVs on 23 Dec (UOIF 15:16, OGWF 12:29); newest non-fund item National Mineral Water, 21 Dec 09:14. Opened two NAV PDFs (NBOGEF-23122026-27.pdf, BMTF-23122026-13.pdf): routine daily NAV notices for 22 Dec |
| No new MSX circulars | slide 1 callout, caption | Circulars RSS (09:11 and 09:21) and homepage decisions feed: newest are Decisions 174/2026 and 175/2026, 22 Dec 19:31, before Wednesday's session (covered in the 23 Dec post) |
| No dividend cut-offs today | slide 1 callout | https://www.msx.om/dividends.aspx (rendered 24 Dec 09:1x): upcoming BWPC Jan 24, 2027; PHPC "JAN 2027 **"; OETI Mar 01, 2027; latest past BACS Dec 10, 2026. None on 24 Dec |
| No general meetings today | slide 1 callout | [FSA general meetings list](https://fsa.gov.om/Home/AGMs?year=2026), rendered 24 Dec 09:15: table has no rows. MSX events calendar (https://www.msx.om/events-calendar.aspx) rendered with no events. Next known meeting: Jabal Real Estate Investment Fund EGM and OGM, Tue 29 Dec 16:00 (JREF notice, MSX, 15 Dec), not used |
| MSX's 2027 holiday list is not out yet | slide 3 note | exchange holidays page above lists only 2026 |
| 2027 holidays approved by the Council of Ministers | slide 3 note, caption (EN and AR) | Times of Oman / ONA article above: "The Council of Ministers has approved the holiday calendar for the year, according to the Oman News Agency." |
| Why Brent moved | slide 4 headline and text | Reuters via Business Standard: "Oil prices settled more than 3 per cent lower on Wednesday after US President Donald Trump said no military action against Iran was planned for now, while a firmer dollar and a rise in US crude inventories added downward price pressure in thin holiday trading." Reuters via Investing.com: "Oil prices extended losses on Thursday after US President Donald Trump ruled out immediate military action against Iran" |
| CBO board endorsed a macroprudential policy on Wednesday, aimed at risks across the banking and financial system | slide 5 list, caption source line | [Times of Oman / ONA, "CBO Board of Directors holds its fourth meeting of 2026"](https://timesofoman.com/article/180753-cbo-board-of-directors-holds-its-fourth-meeting-of-2026), Wed 23 Dec 16:45: "held its fourth meeting of 2026 on Wednesday"; "endorsed the Macroprudential Policy, which aims to strengthen financial stability, mitigate systemic risks, and enhance the resilience of the banking and financial sectors" |
| Thursday is the last session of the MSX week; a close above last week's close means a weekly gain | slide 2 callout, slide 5 list, caption | MSX trades Sunday to Thursday (exchange holidays page and the snapshot's week definition, Sunday to the as-of day against last week's final close) |
| "Follow for Sunday's open" (closing slide) | slide 6 | Friday and Saturday are not trading days; the next session is Sunday 27 Dec |

## 14-day check

- 2027 public holidays: not covered in any post on `main` or an open post branch from 10 to 23 Dec.
- Central Bank of Oman, macroprudential policy: not covered.
- December high / weekly close framing: the 23 Dec closing-bell post covered non-Omani flows and the third straight gain; today's angle (distance to December's best close, the weekly close) is new.
- Brent: a daily item in this slot.

## Not used

- Jabal Real Estate Investment Fund's meetings on 29 Dec: featured on 16 Dec; left out for space.
- SEZAD's OMR 32.5m Duqm road projects and the North Al Sharqiyah Investment Forum (Times of Oman, 23 Dec): left out for space.
- Brent's Wednesday settle price ($90.65): only its % change is shown, to avoid rounding a two-decimal price.
