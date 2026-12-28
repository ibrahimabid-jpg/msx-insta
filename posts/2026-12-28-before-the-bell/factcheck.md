# Fact check: 2026-12-28-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch and the MSX 30 daily history feed. Snapshot fetched 28 Dec 2026 09:10 Muscat.

**As-of date.** Market Watch stamped its figures "2026-12-27 03:00 PM" (status Closed), and MSX published "Daily Statistics 27-12-2026" on 27 Dec at 15:25. MSX 30 7,510.811 (+0.57%) equals the history row for 2026-12-27. Checked with `--expect-date 2026-12-27`.

**Trading day.** Monday 28 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 28 Dec 09:14; its 2026 list ends with National Day Holiday, 25 Nov, 2 days).

`check_post.py` reports 0 typed numbers: every figure on the slides and in the caption is a ref.

## MSX snapshot numbers

| Number | Where | Source |
| --- | --- | --- |
| 7,510.811 (`market.msx30`) | slide 5 bignum, caption (EN and AR), alt text | snapshot, close of 27 Dec |
| +0.57% (`market.change_pct` 0.57) | slide 5 stats | snapshot; history 24 Dec 7,468.156 to 27 Dec 7,510.811 = +0.571% |
| +4.73% (`periods.month.change_pct` 4.7252) | slide 5 stats | snapshot: 30 Nov close 7,171.92 to 27 Dec close |
| +28.02% (`periods.ytd.change_pct` 28.0223) | slide 5 stats | snapshot: 31 Dec 2025 close 5,866.801 to 27 Dec close |
| "Five gains in a row" (`extra.streak.days` 5, typed as a word) | slide 5 headline, caption (EN and AR), alt text | history: 20 Dec 7,403.589; 21 Dec 7,418.468; 22 Dec 7,427.210; 23 Dec 7,456.301; 24 Dec 7,468.156; 27 Dec 7,510.811 |
| "Highest close since 20 Oct" (`extra.since.label_en`) | slide 5 bignum note | history: the last close at or above 7,510.811 before 27 Dec is 20 Oct 2026, 7,554.292 |
| "December's rise so far is already the biggest for any month since March" (`extra.month_best_since`) | slide 5 bignum note | history month-end closes: Mar +10.48%, Apr +2.46%, May -7.32%, Jun -3.21%, Jul -3.07%, Aug +4.49%, Sep -0.49%, Oct -2.92%, Nov -2.37%; December to 27 Dec +4.73% |

## Numbers from outside the MSX snapshot (in `extra`, referenced)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| OMR 39.7bn loans and financing, end of October 2026 (`extra.bank_credit.loans_bn` 39.70) | slide 1 bignum, slide 2 stats, caption (EN and AR), alt text | [Times of Oman, "Total loans and financing granted by banks in Oman rise to OMR39.7bn"](https://timesofoman.com/article/180869-total-loans-and-financing-granted-by-banks-in-oman-rise-to-omr397bn), by ONA, Sunday 27 Dec 2026 14:35 (within 24 hours of this post) | "rose by 14.2 percent by the end of October 2026, reaching approximately OMR39.70 billion" (commercial banks and Islamic windows) |
| OMR 34.7bn a year earlier (`loans_prev_bn` 34.73) | slide 1 note, slide 2 text, caption (EN and AR) | same | "compared to approximately OMR34.73 billion by the end of October 2025" |
| OMR 25.3bn private-sector deposits (`deposits_bn` 25.27) | slide 2 stats, caption | same; NCSI preliminary data | "total private sector deposits increased by 13.3 percent to reach approximately OMR25.27 billion by the end of October 2026" |
| OMR 22.3bn a year earlier (`deposits_prev_bn` 22.30) | slide 2 text, caption | same | "compared to approximately OMR22.30 billion by the end of October 2025" |
| 5.31% average loan rate (`loan_rate_pct` 5.308) | slide 2 stats, caption (EN and AR) | same | "the average interest rate on total loans declined to 5.308 percent by the end of October 2026" |
| 5.44% a year earlier (`loan_rate_prev_pct` 5.444) | slide 2 text, caption | same | "compared to approximately 5.444 percent by the end of October 2025" |
| $90.25 Brent (`extra.brent.value`) | slide 6 stats, caption | Reuters (Sam Li, Lewis Jackson), "Oil falls as US push for direct talks with Iran reduces Middle East tensions", via [Business Recorder](https://www.brecorder.com/news/40455589/oil-falls-as-us-push-for-direct-talks-with-iran-reduces-middle-east-tensions) (28 Dec 08:35 PKT) and [WHBL](https://whbl.com/2026/12/27/oil-falls-as-us-push-for-direct-talks-with-iran-reduces-middle-east-tensions/) (dateline Beijing, 28 Dec) | "Brent futures were down 55 cents, or 0.61%, at $90.25 a barrel at 0139 GMT" |
| -0.61% (`extra.brent.change_pct`) | slide 6 stats ("since Thursday's settle") | same | "down 55 cents, or 0.61%". Previous settle: Thursday 24 Dec, $90.80 (27 Dec fact check, Reuters); futures did not trade Friday 25 Dec for Christmas ([Trading Economics](https://tradingeconomics.com/commodity/brent-crude-oil), 25 Dec item). 90.80 − 0.55 = 90.25 |
| 5:39am Muscat time (`extra.brent.time_muscat`) | slide 6 note | same | 0139 GMT = 05:39 Muscat (UTC+4) |
| 4 sessions left in 2026 (`extra.sessions_left.value`) | slide 6 note, caption | [MSX exchange holidays](https://www.msx.om/exchange-holidays.aspx), rendered 28 Dec 09:14 | Mon 28, Tue 29, Wed 30, Thu 31 Dec; no 2026 holiday after 25 Nov |
| Tue 29 Dec at 4pm, Jabal REIF vote on new units (`extra.jref_meeting`) | slide 6 callout (EN and AR), alt text | [Jabal REIF notice, JREF-15122026-24.pdf](https://www.msx.om/msmdocs/images/newsdocs/JREF-15122026-24.pdf), reopened 28 Dec 09:22 | EGM and OGM "ﯾوم اﻟﺛﻼﺛﺎء ... 04:00 م اﻟﻣواﻓﻖ 29/12/2026", online; EGM item 1: approve issuing new investment units by secondary public offering. A second meeting on Wed 30 Dec 4pm applies only if there is no quorum (not on the slide) |
| Sea Glider Bond (1) suspended until Thu 31 Dec (`extra.gbsg`) | slide 6 callout (EN and AR), alt text | MSX exchange news "Bonds Suspension GBSG", 28 Dec 09:07 ([calendar-news t=2](https://www.msx.om/calendar-news.aspx?t=2&fr=12&to=12&ye=2026); also events-calendar.aspx/List) | "Sea Glider Bond(1) (GBSG) (OM0000010534) have been suspended from trading until Thursday 31/12/2026, due to an interest distribution process." |
| Mazin Ali Al-Mamari; approval 27 Dec; posted 7:35am (`extra.bksb_cco`) | slide 4 text and note, caption | [Sohar International Bank disclosure, BKSB-27122026-45.pdf](https://www.msx.om/msmdocs/images/newsdocs/BKSB-27122026-45.pdf) (scanned; read from the page image); MSX company news calendar "Dec 28, 2026 07:35 AM" | "announce its receipt of the Central Bank of Oman's approval for the appointment of Mr. Mazin Ali Al-Mamari in the position of Chief Compliance Officer, on this date, the 27th of December 2026". Arabic name as in the disclosure: "مازن بن علي المعمري" |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| One company disclosure since Sunday's close, apart from fund prices | slide 1 callout, slide 4 note | MSX company news calendar (t=1, December), rendered 09:16 and 09:23: after Sunday 15:00 the only non-fund item is BKSB (28 Dec 07:35); others are fund NAV notices. Company RSS at 09:12 and 09:25: 20 items, all "Daily/Weekly Net Asset Value / NAV", newest 09:11. The previous non-fund items, AACT and OEIO, were posted 27 Dec 09:08 and 09:12, before Sunday's session (covered 27 Dec) |
| No new circulars | slide 1 callout, caption | Circulars RSS at 09:25 and calendar (t=3): newest are Decisions 174/2026 and 175/2026, 22 Dec 19:31 |
| No dividend cut-offs today | slide 1 callout, caption | https://www.msx.om/dividends.aspx (rendered 28 Dec 09:15): upcoming BWPC Jan 24, 2027; PHPC "JAN 2027 **"; OETI Mar 01, 2027; latest past BACS Dec 10, 2026. MSX events calendar data (events-calendar.aspx/List): no dividend item on 28 Dec |
| No AGMs today | slide 1 callout, caption | MSX events calendar data (events-calendar.aspx/List, 28 Dec 09:17): the only 28 Dec item is "Bonds Suspension GBSG". FSA meetings list (https://fsa.gov.om/Home/AGMs?year=2026, rendered 09:14): table has no rows. MSX company news: next meeting notice is Jabal REIF, Tue 29 Dec |
| Brent "early this morning" / "this morning" | slide 6 label, caption | Reuters time stamp 0139 GMT (05:39 Muscat) on Monday 28 Dec |
| Term: average loan rate; net interest income; compliance officer; "deposits fund much of what a bank lends" | slides 2, 3, 4, caption | general definitions, worded as plain explanations; no figures |

## Not used

- ONA's growth rates (loans +14.2%, deposits +13.3%): the rounded amounts give +14.31% for loans, which does not reproduce 14.2%, so the slides show the amounts only (same approach as the 26 Dec fact check).
- Broad money (M2), M1, currency issued, CBO foreign assets and the rial's effective exchange rate from the same ONA article: left out for space.
- OQEP feature in Times of Oman (27 Dec 14:43): company PR-style interview; OQEP figures were in recent posts' market tables.
- Brent's reason (Reuters: a US push for direct talks with Iran): left out to keep the slide short.
- Trading Economics' 90.62 for 28 Dec has no time stamp, so the timed Reuters figure is used.

## 14-day check

- Bank credit, deposits and loan rates, net interest income, compliance officers: not the subject of any `post.json` or `caption.txt` on `main` or a post branch from 14 to 27 Dec (grep for loan, lending, credit, deposit).
- Sohar International Bank: named on 23 Dec (closing bell) as one of two index movers; today it appears only as the one overnight disclosure, which this slot must report.
- Jabal REIF: a calendar line on 15 and 26 Dec; here one calendar line again (tomorrow's vote).
- MSX 30 close, streak and month so far: daily slot items. December's "biggest month since March" comparison is new.
- Song: Somewhere I Belong – Linkin Park, last used 21 Dec (7 days ago); the only `[fits]` option from `song_options.py`.
