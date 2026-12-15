# Fact check: 2026-12-15-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (as of 14 Dec 2026, 15:00, status Closed; "Daily Statistics 14-12-2026" published 15:22) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). Today is a trading day: Tuesday 15 Dec is not on https://www.msx.om/exchange-holidays.aspx (the 2026 list ends with National Day, 25 Nov).

## Derived numbers (in `extra.streak`, computed from `history.msx30`)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Three straight gains | slide 1 headline, slide 2, caption, alt text | `history.msx30`: 9 Dec 7,246.393 → 10 Dec 7,287.093 → 13 Dec 7,345.940 → 14 Dec 7,410.764; 8 Dec was 7,282.717, so 9 Dec was a fall | three higher closes in a row |
| Each rise bigger than the last; Monday's +64.82 the largest | slide 1 bignum note, caption | `extra.streak.daily_gains` | +40.70 (10 Dec), +58.847 (13 Dec), +64.824 (14 Dec); in % 0.56 (MSX's own figure that day: 0.57), 0.81, 0.88 |
| +2.27% since Wednesday; +164.37 points | slide 1 stats, slide 2 text, caption | `extra.streak.gain_pct` 2.2683, `gain_pts` 164.371 | 7,410.764 / 7,246.393 − 1 |
| Line chart values Tue 8 to Mon 14 | slide 2 | `extra.streak.series` (copied from `history.msx30`) | 7,282.717; 7,246.393; 7,287.093; 7,345.940; 7,410.764 |

## Typed numbers and dates

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 29 Dec / 29 ديسمبر | slide 3, caption (EN and AR) | [JREF notice, MSX, 15 Dec 2026 08:54](https://www.msx.om/msmdocs/images/newsdocs/JREF-15122026-24.pdf) | "will be held on Tuesday at 04:00 PM on 29/12/2026, via the electronic platform" |
| 30 Dec (second meeting date) | slide 3 | same notice | "If the quorum requirement ... is not fulfilled, a second Extra Ordinary General Meeting & Ordinary General Meeting ... shall be held on Wednesday at 04:00 PM on 30/12/2026" |
| 30 Dec (Joint Dialogue Committee) | slide 4 | [Times of Oman, "Oman to extend minimum wage to public and private sectors", 14 Dec 2026 17:38](https://timesofoman.com/article/180365-oman-to-extend-minimum-wage-to-public-and-private-sectors) | "the proposals approved by the Cabinet will be presented to the Joint Dialogue Committee on December 30"; the new minimum wage to be announced after that |
| 22 Dec (Oman Oil Marketing) | slide 5 | https://fsa.gov.om/Home/AGMs?year=2026 | "OMAN OIL MARKETING SAOG, Ordinary General Meeting, 2026-12-22 16:00, Upcoming, online" (the only December meeting listed) |
| $84.4 Brent (`extra.brent.value`) | slide 5, caption | [HDFC Sky, 15 Dec 2026, published 09:53 IST = 08:23 Muscat](https://hdfcsky.com/news/brent-crude-oil-price-today-december-15-2026-brent-slips-0-4percent-ato-84-4-as-2027-supply-glut-concerns-outweigh-saudi-output-cuts) | "Brent crude futures fell 0.4% to $84.4 per barrel" |
| Brent cross-check | (not shown) | [News Karnataka, 15 Dec 2026 9:21 am](https://newskarnataka.com/business/oil-prices-today-brent-crude-near-84/15122026/) | "$84.50 a barrel, down 0.23%". Trading Economics only had a stored copy from 14 Dec (85.67), so not used |
| "a little lower on worries about extra supply in 2027" | slide 5, slide 1 ("oil a little softer") | HDFC Sky (above); News Karnataka (above) | "expectations of a global supply surplus in 2027 continued to outweigh production cuts by Saudi Arabia"; "expectations of a worldwide supply surplus in 2027 outweighed escalating security risks" |
| 15 (December 2026) | alt text, slide 3 note | post date / JREF notice date | 15 Dec 2026 |
| 14 Dec 2026 | slide 4 note, caption | Times of Oman timestamp; MSX data date | "Monday 14/December/2026 17:38 PM" |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| One new company disclosure since Monday's close (Jabal Real Estate Investment Fund), apart from routine fund NAV notices | slides 1 and 3 | https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026 (Companies News), re-checked 09:22 Muscat; company RSS | latest items: JREF 15 Dec 08:54; before that OGWF NAV 14 Dec 10:16 |
| Agenda: new units through a secondary public offering; proceeds for property purchases; related-party transactions | slide 3, caption | JREF notice (above) | EGM item 1 "approve the issuance of new investment units in the Fund by way of a secondary public offering"; item 4 "sale and purchase agreements relating to the acquisition of properties to be funded out of the proceeds of the secondary public offering"; OGM item 1 "approve the related party transactions" |
| No new MSX circulars since Monday's close | slides 1 and 3 | https://www.msx.om/calendar-news.aspx?t=3&fr=12&to=12&ye=2026 | latest: decision 170/2026 (OPSU de-listing), 14 Dec 14:38, before the 15:00 close (covered in the 14 Dec closing-bell post) |
| No dividend cut-off dates today | slides 1 and 5, caption | https://www.msx.om/dividends.aspx (`dividends.aspx/MasterList`, 2026 and 2027) | last dated cut-off BACS 10 Dec 2026; next dated OETI 1 Mar 2027; BWPC and PHPC "JAN 2027"; none on 15 Dec |
| No general meetings today | slides 1 and 5, caption | FSA AGM list (above) | only December entry is 22 Dec |
| Oman will extend the minimum wage to public and private sectors; said by the Ministry of Labour undersecretary on Monday | slide 4, caption | Times of Oman (above) | "Oman will expand the minimum wage to cover both the public and private sectors, His Excellency Engineer Khalid bin Salem Al-Ghamari, Undersecretary of the Ministry of Labour, has announced." No figure given |

Left out: Ominvest perpetual sukuk (OPSU) leaving MSX from today; it was featured in last night's closing-bell post (14-day repeat rule). Omantel AI data centre story (Oman Observer): its page could not be opened in this run, so its date and figures were not verified.
