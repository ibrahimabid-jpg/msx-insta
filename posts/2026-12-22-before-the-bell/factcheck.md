# Fact check: 2026-12-22-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (as of 21 Dec 2026, 03:00 PM, status Closed; `daily_statistics_published` true) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). Snapshot fetched 22 Dec 2026 09:11 Muscat.

Today is a trading day: Tuesday 22 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered in this run; the 2026 list ends with National Day Holiday, 25 Nov, 2 days). The last close is Monday 21 Dec, so the post covers that close (`--expect-date 2026-12-21`).

`check_post.py` reports 0 typed numbers: every figure on the slides and in the caption is a ref.

| Number | Where | Source |
| --- | --- | --- |
| 7,418.468 (`market.msx30`) | slide 1 bignum, caption (EN and AR), alt text | snapshot, close of 21 Dec |
| +0.20% (`market.change_pct` 0.2) | slide 1 stats, caption ("0.20% rise") | snapshot |
| +3.44% (`periods.month.change_pct` 3.4377) | slide 1 stats | snapshot: 30 Nov close 7,171.92 to 21 Dec close 7,418.468 |
| +26.45% (`periods.ytd.change_pct` 26.4483) | slide 1 stats | snapshot: 31 Dec 2025 close 5,866.801 to 21 Dec close 7,418.468 |

## Numbers from outside the MSX snapshot (in `extra`, referenced)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 4pm (`extra.ooms_meeting.time`, `time_ar`) | slide 2 headline (EN and AR), caption (EN and AR) | [FSA general meetings list](https://fsa.gov.om/Home/AGMs?year=2026), rendered 22 Dec 09:12 | "OMAN OIL MARKETING SAOG, Ordinary General Meeting, 2026-12-22 16:00, Closed [vote status], online" |
| OMR 11.6m net profit, Jan to Sep 2026 (`extra.ooms_9m.net_profit_2026` 11,567,000) | slide 2 stats, caption | [Oman Oil Marketing results disclosure](https://www.msx.om/msmdocs/images/newsdocs/OOMS-12112026-56.pdf), dated 12 Nov 2026, on MSX 12 Nov 15:05 (scanned; read from the page image) | Group "Net Profit After Tax", YTD 30-Sep-26: "11,567" (RO 000) |
| OMR 5.7m, same months of 2025 (`extra.ooms_9m.net_profit_2025` 5,737,000) | slide 2 stats, caption | same disclosure | YTD 30-Sep-25: "5,737" (RO 000); the company shows +102% |
| "roughly doubled" | slide 2 text | computed: 11,567 / 5,737 − 1 = +101.62% (`extra.ooms_9m.net_profit_change_pct`) | company table: 102% |
| +15.47% revenue (`extra.ooms_9m.revenue_change_pct` 15.4735) | slide 2 text (EN and AR) | computed from the same table: 726,885 / 629,482 − 1 | company table shows "15%" |
| OMR 726.9m revenue (`extra.ooms_9m.revenue_2026` 726,885,000; `revenue_2026_m` 726.885) | slide 2 text (EN and AR) | same disclosure | Group "Revenue" YTD 30-Sep-26: "726,885" (RO 000) |
| 130 job titles (`extra.omanisation.job_titles`) | slide 3 bignum, caption (EN and AR), alt text | [Times of Oman, from ONA](https://timesofoman.com/article/180656-phased-omanisation-becomes-mandatory-for-130-job-titles-in-oil-and-gas), "Monday 21/December/2026 16:15 PM" | "The initiative covers 130 job titles to be filled by national talent at contracting and service companies" |
| January 2027 (`extra.omanisation.start`, `start_ar`) | slide 3 bignum note, caption (EN and AR), alt text | same article | "It takes effect in January 2027." The Ministry of Energy and Minerals announced, through the Energy and Minerals Sector Employment Governance Committee, "a move to the mandatory phase of its phased Omanisation initiative" |
| Began in 2024 (year, typed) | slide 3 callout | same article | "Since its launch in 2024 ..." |
| $90.5 Brent (`extra.brent.value` 90.49) | slide 4 stats, caption | Reuters (Vedika Thorat), dateline Dec 22, via [Investing.com](https://www.investing.com/news/commodities-news/oil-holds-steady-as-middle-east-risks-offset-rising-supply-5099288) | "Brent crude futures fell 12 cents, or 0.1%, to $90.49 a barrel by 0444 GMT" (08:44 Muscat). Earlier Reuters version on [Business Recorder](https://www.brecorder.com/news/40454754/oil-holds-steady-as-middle-east-risks-offset-rising-supply): $90.73, up 12 cents, by 0100 GMT; the later time stamp is used |
| 12 cents (`extra.brent.change_cents_abs`) | slide 4 text (EN and AR) | same Reuters report | "fell 12 cents" |
| Reason for Brent's move | slide 4 text | same Reuters report | "markets weighed the impact of a surge in Saudi crude exports, which hit their highest since February" ... "against persistent ship attacks in the Strait of Hormuz" |
| 4.28% T-bill yield (`extra.tbill.yield_pct` 4.28379) | slide 4 stats | [Times of Oman, from ONA](https://timesofoman.com/article/180668-omans-central-bank-raises-omr4250-through-treasury-bills), "Monday 21/December/2026 19:17 PM" | "The average discount rate and the average yield reached 4.23852% and 4.28379%, respectively." Cross-check: price "OMR98.943 for every OMR100" over 91 days gives (100/98.943 − 1) × 365/91 = 4.285%, so the yield is annualised |
| 91 days (`extra.tbill.days`) | slide 4 stats label (EN and AR), alt text | same article | "for a maturity period of 91 days" |
| OMR 27.5m raised (`extra.tbill.raised`, `raised_m`) | slide 4 callout (EN and AR) | same article | "Oman's central bank raised OMR27.5 million by way of allotting treasury bills on Monday." (The headline's OMR42.50 total, which adds OMR 15m of Islamic bills, is not stated in the body and is not used) |
| Eight sessions left in 2026 (`extra.sessions_left.value` 8, typed as a word) | slide 5 list | [MSX exchange holidays](https://www.msx.om/exchange-holidays.aspx), rendered 22 Dec | Sunday to Thursday from 22 Dec to 31 Dec: 22, 23, 24, 27, 28, 29, 30, 31 Dec; no 2026 holiday after 25 Nov |
| 24 Dec, Hotels Management Co. International AGM and EGM | slide 5 list | [FSA general meetings list](https://fsa.gov.om/Home/AGMs?year=2026) | "HOTELS MANAGEMENT CO. INT. SAOG, Annual General Meeting & Extra Ordinary General Meeting, 2026-12-24 20:00, Open, online" |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| No company disclosures since Monday's close apart from fund prices; no new circulars | slide 1 callout, caption (EN and AR), alt text | MSX company news calendar (https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026), rendered at about 09:14 and again 09:27: the latest non-fund item is National Mineral Water, change of board secretary, posted 21 Dec 09:14, before Monday's session. The snapshot's company RSS (fetched 09:11) tops out at a fund NAV posted 21 Dec 12:04. The live company RSS at 09:27 holds 8 items, all "Daily Net Asset Value / NAV", posted 22 Dec 09:23 to 09:26. Circulars calendar (t=3) and RSS: latest is Decision 172/2026, 17 Dec 08:54 |
| One shareholder meeting today | slide 1 callout | FSA list: the only entries are Oman Oil Marketing (22 Dec) and Hotels Management Co. International (24 Dec). MSX events calendar (https://www.msx.om/events-calendar.aspx) rendered with no events in its page text |
| No dividend record dates today | slide 1 callout | https://www.msx.om/dividends.aspx (rendered 22 Dec): latest past cut-off BACS 10 Dec 2026; next BWPC Jan 24, 2027, PHPC "JAN 2027 **", OETI Mar 01, 2027. None on 22 Dec |
| Brent "a little lower" | slide 1 callout | Reuters, above: down 12 cents |
| "Today's is an ordinary general meeting, held online" | slide 2 callout | FSA list: "Ordinary General Meeting", location "online" |
| Term: general meeting (board members, dividends, the auditor) | slide 2 callout | Addleshaw Goddard, "AGMs in Oman: a practical readiness guide (2026 cycle)", 16 Jan 2026 (https://www.addleshawgoddard.com/en/insights/insights-briefings/2026/dispute-resolution/annual-general-meetings-oman-practical-readiness-guide-2026-cycle/): "shareholders vote on the board report, the auditor's report and the audited financial statements"; "board elections or removals"; "the proposed dividend distribution, directors' remuneration and sitting fees"; "the appointment of the auditor" |
| Omanisation applies at oil and gas contracting and service companies | slide 3 bignum note, caption | Times of Oman/ONA article above: "at contracting and service companies"; it reports operating companies separately (above 93% Omanisation by end-2025) |
| Companies disclose meeting resolutions on MSX after the vote | slide 5 list | MSX company news calendar: e.g. Oman Cement "Announcement of the Ordinary General Meeting resolutions" (18 Nov), Aljazeera Services (7 Dec), Majan College (10 Dec) |

## 14-day check

- Oman Oil Marketing: listed as a calendar item on 19 Dec (week ahead) and 21 Dec (new CFO, meeting tomorrow). It has not had its results or a slide of its own in any post on `main` or an open post branch from 8 to 21 Dec. Today's slide is about its meeting, which is today.
- Omanisation, treasury bills and general meetings as a term: not covered in the last 14 days. Government tenders (21 Dec) and November inflation (published 19 Dec, outside the 24-hour window) were not used.
- Hotels Management Co. International: not featured in the last 14 days.

## Not used

- The agenda of Oman Oil Marketing's meeting: no meeting notice is among its MSX disclosures for October to December 2026, and the FSA list shows only the type, time and place. The post does not say what is being voted on.
- Hotels Management Co. International's results (25 Oct board disclosure): its loss figure is written as "RO (713,014) thousand", so the unit is unclear. Left out.
- Omanisation percentages (66% to 75%, 93%) and "10,000 jobs": not needed for the explainer, and whole-number percentages would clash with the 2-decimal house format.
- Oman Observer economy stories: their article pages could not be opened in this run.
