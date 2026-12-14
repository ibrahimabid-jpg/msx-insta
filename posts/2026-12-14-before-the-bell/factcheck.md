# Fact check: 2026-12-14-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (as of 13 Dec 2026, 15:00) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). The history's 13 Dec close, 7,345.940, matches Market Watch, and MSX published "Daily Statistics 13-12-2026" (RSS, 13 Dec 15:29). Today is a trading day: 14 Dec is not on https://www.msx.om/exchange-holidays.aspx.

## Typed numbers (check_post.py warnings)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 17 Nov / 17 نوفمبر | slide 1 headline (EN and AR), caption | `history.msx30` in snapshot.json (MSX trend-chart feed); also `extra.msx30_prev_higher_close` | 17 Nov 2026 close 7,356.386 is the last close above 13 Dec's 7,345.940; every close from 18 Nov to 10 Dec is lower |
| 30 (companies) | slide 2 callout | MSX 30 index name; `indices.MSX30` breadth 13 up, 12 down, 4 unchanged (29 traded constituents) | index of 30 companies |
| 5 (Top 5) | slide 3 table title | table rows `top.most_active_turnover[0..4]` | 5 rows |
| 08:05 | slide 5 note | https://tradingeconomics.com/commodity/brent-crude-oil%20, page copy retrieved 2026-12-14 04:05 UTC (08:05 Muscat) | "Brent rose to 85.67 USD/Bbl on December 14, 2026, up 1.06% from the previous day." |
| 14 (December 2026) | alt text | post date | 14 Dec 2026 |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| Salalah Mills set up Salasil Trading and Distribution SPC, wholly owned; aim: clarify responsibilities, support governance | slide 4, caption | [SFMI disclosure, 13 Dec 2026 (posted 14 Dec 08:24)](https://www.msx.om/msmdocs/images/newsdocs/SFMI-13122026-47.pdf) | "established Salasil Trading and Distribution SPC on 3 December 2026, as a single-person company wholly owned by Salalah Mills Company SAOG ... clarify responsibilities and support the application of corporate governance principles" |
| A'Saffa Foods: 2027 budget and five-year projections | slide 4, caption | [SPFI disclosure, 13 Dec 2026 (posted 14 Dec 08:26)](https://www.msx.om/msmdocs/images/newsdocs/SPFI-13122026-1.pdf) | "Approved Budget for the year 2027. Approved the 5 years Projections." |
| Liva Group: 2027 operations plan | slide 4, caption | [LIVA disclosure, 14 Dec 2026 (posted 09:16)](https://www.msx.om/msmdocs/images/newsdocs/LIVA-13122026-22.pdf) | "Approval of the Group's operations plan for the year 2027." |
| Three company disclosures since Sunday's close | slide 1 callout | https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026 (Companies News) | SFMI, SPFI, LIVA, plus routine fund NAV notices |
| No new MSX circulars since 10 Dec | slides 1 and 4 | https://www.msx.om/calendar-news.aspx?t=3&fr=12&to=12&ye=2026 | latest: decisions 167-169/2026 on 10 Dec |
| No dividend cut-off dates today | slides 1 and 5, caption | https://www.msx.om/dividends.aspx (`dividends.aspx/MasterList`, 2026 and 2027) | last cut-off BACS 10 Dec 2026; next OETI 1 Mar 2027; none on 14 Dec |
| No general meetings today; next Oman Oil Marketing OGM, 22 Dec | slide 5, caption | https://fsa.gov.om/Home/AGMs?year=2026 (MSX's AGMs link) | "OMAN OIL MARKETING SAOG, Ordinary General Meeting, 2026-12-22 16:00, Upcoming, online" |
| Brent $85.7 (`extra.brent.value` 85.67, num1) | slide 5, caption | https://tradingeconomics.com/commodity/brent-crude-oil%20 | 85.67 (85.708 in its summary block), 14 Dec 2026 |
| Brent cross-check | (not shown) | [HDFC Sky, 14 Dec 09:52 IST](https://hdfcsky.com/news/brent-crude-oil-price-today-december-14-2026-brent-rises-0-8percent-to-85-5-after-four-month-low-houthi-attacks-stoke-supply-concerns); [Times of India/PTI copy on newsgolive, 14 Dec](https://newsgolive.com/crude-oil-price-today-brent-trades-near-85-per-barrel-whats-the-outlook/) | $85.5 (+0.8%); $85.27 (+0.59%); prior ICE settle $84.77 |
| "rebounding from a four-month low", "oil a little firmer" | slides 1 and 5 | Trading Economics news "Brent Hits 4-Month Low" (11 Dec 2026); price above prior settle 84.77 | as stated |

Claims checked against the snapshot: market-wide 25 rose, 29 fell, 17 unchanged (`market.up/down/unchanged`); inside MSX 30, 13 rose and 12 fell (`indices.MSX30`); Oman Telecom led value traded with OMR 10.5m and closed at 1.335.

Left out: an Oman economy headline from the last 24 hours. Oman Observer listed several, but no article page could be opened in this run to confirm its date, so none was used.
