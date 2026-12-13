# Fact check: 2026-12-13-before-the-bell

Trading day: Sunday 13 Dec 2026 is not on the MSX holiday list (https://www.msx.om/exchange-holidays.aspx; the last 2026 holiday listed is National Day, 25 Nov). So this is the trading-day version of the slot.

## Snapshot date correction

The snapshot was taken at 09:11 Muscat time, before the open. MSX Market Watch stamps today's date (2026-12-13) on the previous session's figures. Every value in `market`, `indices`, `top` and `ticker` is identical to the 10 Dec 2026 snapshot (`posts/2026-12-10-closing-bell/snapshot.json`). The MSX 30 history feed ends on 2026-12-10 at 7,287.093, and the latest Daily Statistics item is "Daily Statistics 10-12-2026". So in this post's `snapshot.json`, `market.as_of_date` is set to `2026-12-10` (the raw value is kept in `market.as_of_date_raw`), and `check_post.py` was run with `--expect-date 2026-12-10`.

All MSX market numbers (MSX 30 close 7,287.093, +0.57%, +40.70 points, 23 up, 20 down, OMR 42.3m traded) come from `snapshot.json` through refs.

## Numbers from outside the MSX snapshot

Each one is stored in `snapshot.json` under `extra` and referenced from there.

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| OMR 11.1m | slide 3 bignum | [Raysut Cement disclosure, 10 Dec 2026](https://www.msx.om/msmdocs/images/newsdocs/RCCI-10122026-36.pdf) | "total investment of approximately OMR 11.10 million, including the main contract and additional technical services" |
| 9 MW | slide 3 note, caption (EN and AR) | same RCCI disclosure | "its 9 MW Waste Heat Recovery (WHR) project at its Salalah plant" |
| 7 years | slide 3 note | same RCCI disclosure | "outstanding principal under the main EPC contract repayable over a period of seven years" |
| 7.7 baiza | slide 4 stat and note | [Majan College AGM resolutions, 10 Dec 2026](https://www.msx.om/msmdocs/images/newsdocs/BACS-10122026-39.pdf) | "cash dividends ... at a rate of 7.7 baiza per share" |
| OMR 0.0077 | slide 4 note | [MSX dividends table](https://www.msx.om/dividends.aspx) | BACS, cut-off Dec 10, 2026, Cash 0.0077, Bonus 6.06% |
| 2 for 33 | slide 4 stat | BACS disclosure | "two bonus shares for every 33 shares held" |
| 6.06% | slide 4 stat | BACS disclosure | "maximum increase of 6,000,000 shares (6.06% of the share capital)" |
| USD 84.77, -6.00% | slide 5 bignum, caption | [EnergyNow, 11 Dec 2026](https://energynow.com/2026/12/closing-the-week-oil-prices-plunge-on-iran-peace-hopes-wti-and-brent-lose-more-than-7-for-the-week/) (cites Reuters and The Wall Street Journal) | "Brent crude closed Friday at US$84.77 per barrel, down US$5.41, or 6.00%, from Thursday's settlement." Matches [MLQ.ai citing Reuters](https://mlq.ai/news/oil-drops-over-2-as-us-house-iran-vote-and-israels-new-government-ease-supply-fears/) and [Trading Economics](https://tradingeconomics.com/commodity/brent-crude-oil). Friday's settlement is the latest Brent price on a Sunday morning. |
| 12.50% | slide 5 callout (EN and AR) | [Times of Oman, Sat 12 Dec 2026 16:32](https://timesofoman.com/article/180268-omans-oil-exports-top-262mn-barrels-by-end-of-october-2026), NCSI data | oil production to end-October 2026 up 12.5%: 341 million barrels vs 303.2 million a year earlier |
| 22 Dec | slide 6 list | [FSA AGM list, 2026](https://fsa.gov.om/Home/AGMs?year=2026) | OMAN OIL MARKETING SAOG, Ordinary General Meeting, 2026-12-22 16:00, Upcoming, online |
| Jan 2027 | slide 6 list | [MSX dividends table](https://www.msx.om/dividends.aspx) | BWPC and PHPC cut-off "JAN 2027 **" ("expected Date of cash dividends as per company disclosure") |
| 10 Dec, 11 Dec, 12 Dec | slide notes | dates of the documents above | |

## Claims checked

- Disclosures since Thursday's close: from MSX company news (https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026) and the Company RSS feed. Raysut Cement WHR (published 10 Dec 15:12), Majan College AGM resolutions (10 Dec 17:54) and OQEP Block 62 (11 Dec 10:59). OQEP was left out because it featured in the last two posts. Since then, only fund NAV reports (Company RSS, 13 Dec 08:41 onwards).
- "No new MSX circulars since Thursday's close": the newest circulars and decisions (167, 168 and 169-2026) were published on 10 Dec at 09:36–09:37, before that session's close (RSS `t=Circulars` and the circulars list `calendar-news.aspx?t=3`).
- "No cut-off dates today": the MSX dividends table has no 13 Dec date. The newest cut-off is BACS on 10 Dec. The next ones are BWPC and PHPC (expected Jan 2027) and OETI (1 Mar 2027).
- "AGMs: none today": the FSA 2026 AGM list shows only Oman Oil Marketing on 22 Dec. The MSX events calendar has no entry for 13 Dec.
- Majan College dividend and bonus shares go to shareholders as of the AGM date (10 Dec), as the disclosure states.
- Raysut Cement price moves are not mentioned. The snapshot has RCCI at 0.145 (LTP) with -4.67%, which implies a 0.143 close, and turnover was only OMR 3,873.
