# Fact check: 2026-12-16-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (as of 15 Dec 2026, 15:00, status Closed; "Daily Statistics 15-12-2026" published 15:25) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). Today is a trading day: Wednesday 16 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered in this run; the 2026 list ends with National Day Holiday, 25 Nov, 2 days).

"December so far" (+3.93%) is `periods.month.change_pct`: 30 Nov close 7,171.92 to 15 Dec close 7,453.832.

## Numbers from outside the MSX snapshot (in `extra`, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Sahara Hospitality net profit OMR 2.4m, −11.26% (`extra.sahs.net_profit`, `net_profit_chg_pct`) | slide 2 table, caption | [SAHS-15122026-41.pdf](https://www.msx.om/msmdocs/images/newsdocs/SAHS-15122026-41.pdf), MSX company news 16 Dec 08:35 | "Net Income after Tax 2,416,855 / 2,723,492 / (11.26)", 12 months ended 30/11/2026 vs 30/11/2025, initial |
| Sahara revenue OMR 13.1m, −6.36% (`extra.sahs.revenue`, `revenue_chg_pct`) | slide 2 note | same PDF | "Total Revenue 13,094,007 / 13,982,979 / (6.36)" |
| Majan College group net profit OMR 275.7k, +32.61% (`extra.bacs.net_profit_consolidated*`) | slide 2 table, caption | [BACS-15122026-29.pdf](https://www.msx.om/msmdocs/images/newsdocs/BACS-15122026-29.pdf), MSX company news 16 Dec 08:38 | Consolidated "Net profit after tax 275,664 / 207,873", Sep–Nov 2026 vs Sep–Nov 2025, initial and unaudited; MSX page shows 32.61% |
| Majan College parent-only net profit OMR 256.3k, −4.15% (`extra.bacs.net_profit_standalone*`) | slide 2 table, caption | same PDF | Standalone "Net profit after tax 256,322 / 267,428"; MSX page shows (4.15)% |
| 99,000,000 / 6,000,000 / 105,000,000 shares (`extra.bacs.shares_before`, `bonus_shares`, `shares_after`) | slide 3 | [MSX decision 171/2026](https://www.msx.om/msmdocs/images/newsdocs/D-171-2026.pdf), issued 15 Dec 2026 | "Outstanding Number of Shares 99,000,000; Number of Bonus Shares 6,000,000; Post-increment Number of Shares 105,000,000; Issued Capital OMR 10,500,000" |
| 6.06% more shares (`extra.bacs.bonus_pct`) | slide 3 bignum note | computed 6,000,000 / 99,000,000; cross-check https://www.msx.om/dividends.aspx (`MasterList`, 2026) | BACS bonus share "6.06%" |
| GDB issue 86: OMR 80.0m, 5 years, 4.75% (`extra.gdb.issue86_*`) | slide 4 table, caption | [Times of Oman, 16 Dec 2026 07:27](https://timesofoman.com/article/180423-oman-issues-government-development-bonds-worth-omr100m-via-auction) | "Issue No. 86 is worth OMR80 million, with green shoe option (not exceeding OMR20 million), a maturity period of 5 years and a coupon rate of 4.75% p.a." |
| GDB issue 87: OMR 20.0m, 10 years, 4.95% (`extra.gdb.issue87_*`) | slide 4 table, caption | same article | "issue No. 87 is worth OMR20 million, with green shoe option (not exceeding OMR10 million), a maturity period of 10 years and a coupon rate of 4.95% p.a." |
| Brent $83.6 (`extra.brent.value` 83.58) | slide 5 bignum, caption | [Reuters via Business Recorder, 16 Dec 2026 07:46 PKT](https://www.brecorder.com/news/40453873/oil-prices-edge-higher-on-us-inventory-draw); same text on [Yahoo Finance](https://finance.yahoo.com/energy/articles/oil-prices-edge-higher-us-020410136.html) | "Brent futures rose 41 cents, or 0.49%, to $83.58 a barrel as of 0134 GMT" (05:34 Muscat) |
| Brent cross-check (not shown) | — | [HDFC Sky, 16 Dec 2026 09:44 IST = 08:14 Muscat](https://hdfcsky.com/news/brent-crude-oil-price-today-december-16-2026-brent-rises-0-9percent-to-83-9-supply-glut-fears-cap-recovery) | "Brent crude futures rose 0.9% to $83.9 per barrel" |

## Typed numbers and dates (WARN lines from check_post.py, plus dates)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| No. 86 / الإصدار 86, No. 87 / الإصدار 87 | slide 4 table | Times of Oman (above) | "Issue No. 86", "issue No. 87" |
| 22 Dec / 22 ديسمبر (bids close) | slide 4 text (EN and AR) | Times of Oman (above) | "opened for subscription from 16 to 22 December, 2026" |
| 23 Dec / 23 ديسمبر (auction) | slide 4 text (EN and AR) | Times of Oman (above) | "the auction will be held on Wednesday, 23 December 2026" |
| "open today" (16 Dec) | slide 4 headline, slide 1, caption | Times of Oman (above) | subscription "from 16 to 22 December" |
| "twice a year" | slide 4 callout | Times of Oman (above) | "Interest ... will be paid semiannually on 27 June and 27 December" |
| "can then trade on MSX" | slide 4 text | Times of Oman (above) | "can also be traded at prevailing market rates through the Muscat Stock Exchange (MSX)" |
| 171/2026, effective 16 Dec | slide 3 note | MSX decision 171/2026 (above) | "This decision shall be effective as from Wednesday 16/12/2026"; capital increase "listed in the Parallel Market" |
| AGM on 10 Dec | slide 3 note | MSX decision 171/2026 (above) | "The resolution passed by the AGM at the meeting held on 10/12/2026, to offer Bonus shares" |
| 51/2026 (zakat circular) | slide 5 note | [MSX circular C-51-2026](https://www.msx.om/msmdocs/images/newsdocs/C-51-2026.pdf), 15 Dec 2026 20:03 | "Circular No. (51/2026) ... Zakat of listed Shares & Units according to the Financial Statements of the Third Quarter, 2026 ... in accordance to the standards of ... (AAOIFI)" |
| 22 Dec (Oman Oil Marketing) | slide 5 | https://fsa.gov.om/Home/AGMs?year=2026 | "OMAN OIL MARKETING SAOG, Ordinary General Meeting, 2026-12-22 16:00, Upcoming, online" (the only entry listed) |
| 16 Dec 2026 | slide 2 note, slide 4 note, alt text | post date / disclosure dates | 16 Dec 2026 |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| Company disclosures since Tuesday's close: Majan College and Sahara Hospitality results, plus routine fund NAV notices only | slides 1, 2 | https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026 and company RSS, checked 09:15 Muscat | BACS 16 Dec 08:38, SAHS 16 Dec 08:35; before those, UOIF NAV 15 Dec 14:53 (before the close) |
| New circulars since Tuesday's close: zakat list (C-51) and Majan College capital increase (D-171) | slides 1, 3, 5 | https://www.msx.om/calendar-news.aspx?t=3&fr=12&to=12&ye=2026 | 15 Dec 20:03 and 20:02; previous one 14 Dec 14:38 |
| No dividend cut-off dates today | slides 1, 5, caption | https://www.msx.om/dividends.aspx (`MasterList`, 2026 and 2027) and `events-calendar.aspx/List` | last dated cut-off BACS 10 Dec 2026; next dated OETI 1 Mar 2027; BWPC and PHPC "JAN 2027"; none on 16 Dec |
| No general meetings today | slide 5, caption | FSA AGM list (above); MSX events calendar | only upcoming entry is 22 Dec |
| Oil "a little firmer"; "a small rebound after oil's four-month low on Tuesday" | slide 1, slide 5 | Reuters (above) | "Oil prices had fallen about 2% to four-month lows on Tuesday"; Brent "rose 41 cents, or 0.49%" |
| Sahara Hospitality Arabic name ضيافة الصحراء | slide 2 | SAHS PDF letterhead | "شركة ضيافة الصحراء (ش.م.ع.ع)" |
| Majan "group" = consolidated (المجمعة), "parent only" = standalone (المنفردة) | slide 2 | BACS PDF | column heads "Standalone / المنفردة" and "Consolidated / المجمعة" |

14-day check: none of Sahara Hospitality, Majan College, zakat or government bonds appears in a post on `main` from the last 14 days. (A 13 Dec before-the-bell draft that mentioned Majan College's AGM was closed without publishing.)
