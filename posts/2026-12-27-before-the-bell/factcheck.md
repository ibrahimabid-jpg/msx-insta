# Fact check: 2026-12-27-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch and the MSX 30 daily history feed. Snapshot fetched 27 Dec 2026 09:11 Muscat.

**As-of date.** Market Watch stamped its figures "2026-12-24 03:00 PM" (status Closed), and MSX published "Daily Statistics 24-12-2026" on 24 Dec at 15:25. Fri 25 and Sat 26 Dec are not trading days, so Thursday 24 Dec is the last close. MSX 30 7,468.156 (+0.16%) equals the history row for 2026-12-24. Checked with `--expect-date 2026-12-24`.

**Trading day.** Sunday 27 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 27 Dec 09:14; its 2026 list ends with National Day Holiday, 25 Nov, 2 days).

`check_post.py` reports 0 typed numbers: every figure on the slides and in the caption is a ref.

## MSX snapshot numbers

| Number | Where | Source |
| --- | --- | --- |
| 7,468.156 (`market.msx30`) | slide 6 bignum, caption (EN and AR), alt text | snapshot, close of 24 Dec |
| +0.16% (`market.change_pct` 0.16) | slide 6 stats | snapshot; history 23 Dec 7,456.301 to 24 Dec 7,468.156 = +0.159% |
| +0.39% (`periods.week.change_pct` 0.3904) | slide 6 stats | snapshot: 17 Dec close 7,439.114 to 24 Dec close |
| +27.30% (`periods.ytd.change_pct` 27.2952) | slide 6 stats, caption ("up 27.30% this year") | snapshot: 31 Dec 2025 close 5,866.801 to 24 Dec close |
| "Highest close since 20 Oct" (date typed) | slide 6 bignum note | history: the last close at or above 7,468.156 before 24 Dec is 20 Oct 2026, 7,554.292; every close from 21 Oct to 23 Dec is lower |

## Numbers from outside the MSX snapshot (in `extra`, referenced)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| About 11 million m² a year (`extra.aact_expansion.capacity_total_m_sqm`) | slide 1 bignum, slide 2 table, caption (EN and AR), alt text | [Al Anwar Ceramic Tiles disclosure, AACT-27122026-47.pdf](https://www.msx.om/msmdocs/images/newsdocs/AACT-27122026-47.pdf), dated 24 Dec 2026, posted on MSX 27 Dec 09:08 (company news calendar and RSS) | "an annual capacity of around 11 million square meters in two phases" |
| About 6.0 million m² a year, first phase (`phase1_m_sqm`) | slide 2 table, caption (EN and AR) | same | "The first phase with an annual capacity of around 6.0 million square meters to be taken up immediately" |
| 5.0 million m² a year, second phase (`phase2_m_sqm`) | slide 2 table, caption | same | "the second phase with an additional volume of 5.0 million square meters per annum at an appropriate time after the implementation of the first phase" |
| Board approval 24 Dec (`board_date`) | slide 1 note | same | "has approved on 24 December 2026 the plan to establish manufacturing facilities for large format porcelain tiles" |
| Posted 9:08am (`posted_at`) | slide 1 note, caption | MSX company news calendar (calendar-news.aspx?t=1&fr=12&to=12&ye=2026): "Dec 27, 2026 09:08 AM", AACT, "Board Approval for Strategic Expansion"; company RSS pubDate 12/27/2026 9:08:37 AM | |
| OMR 15.4m revenue, nine months (`extra.aact_9m.revenue_2026` 15,361,217) | slide 3 stats, caption | [AACT initial unaudited results, AACT-08102026-47.pdf](https://www.msx.om/msmdocs/images/newsdocs/AACT-08102026-47.pdf), dated 8 Oct 2026, posted on MSX 11 Oct 08:31; board approved the statements 26 Oct (AACT-26102026-55.pdf) | "Gross Revenue 15,361,217" (nine months to 30 Sep 2026), against "14,123,238" |
| +8.77% revenue (`revenue_change_pct` 8.7655) | slide 3 stats | computed: 15,361,217 / 14,123,238 − 1 | company table shows "8.8%" |
| OMR 943,511 net profit (`net_profit_2026`) | slide 3 text (EN and AR) | same results PDF | "Net Profit for the period after Tax 943,511" |
| OMR 473,909 a year earlier (`net_profit_2025`) | slide 3 text (EN and AR) | same | "473,909" |
| +99.09% net profit (`net_profit_change_pct` 99.0912) | slide 3 stats | computed: 943,511 / 473,909 − 1 | company table shows "99.1%" |
| Wed 30 Dec, last ADX trading day (`extra.oeio_adx.last_trading_day_adx`) | slide 5 table, caption | [Oman & Emirates Investment Holding disclosure, OEIO-27122026-52.pdf](https://www.msx.om/msmdocs/images/newsdocs/OEIO-27122026-52.pdf), dated 27 Dec 2026, posted on MSX 27 Dec 09:12 (scanned; read from the page image) | "Last Trading Day: Wednesday, 30 December 2026." |
| Thu 31 Dec, delisting effective (`delisting_effective`, `_ar`) | slide 5 table, caption (AR) | same | "Effective Delisting Date: Thursday, 31 December 2026." |
| Shares stay listed on MSX | slide 5 table, caption (EN and AR) | same | "the delisting applies exclusively to the Abu Dhabi Securities Exchange (ADX), and that the Company's shares will remain listed on the Muscat Stock Exchange (MSX)" |
| Shareholders approved it at the AGM | slide 5 callout | same | "resolutions of the Annual Ordinary General Meeting, specifically agenda item No. 11, under which the shareholders approved the delisting" (disclosure dated 7 July 2026) |
| Depositories handle the remaining steps | slide 5 note | same | "Abu Dhabi Depository (AD CSD) will coordinate with Muscat Clearing and Depository Company (MCD) to complete the remaining procedures" |
| $90.8 Brent (`extra.brent.value` 90.80) | slide 7 stats, caption | Reuters via [bdnews24](https://bdnews24.com/business/8wk2b5grbk), published 25 Dec 2026 10:51 (04:51 UTC); same figures in [The Nation](https://www.nationthailand.com/news/world/40075037), 25 Dec | "Brent futures settled up 15 cents, or 0.17 percent, to $90.80 a barrel" (Thursday 24 Dec) |
| +0.17% (`extra.brent.change_pct`) | slide 7 stats | same | "up 15 cents, or 0.17 percent" |
| Oil did not trade Friday | slide 7 note | same Reuters report; also Khaleej Times (Reuters), 24 Dec | "The contracts will not trade on Friday for the Christmas holiday." No trading on the weekend, so Thursday's settle is the latest price this Sunday morning |
| 5 places, 58th of 153, for 2024 (`extra.unido.*`) | slide 7 callout (EN and AR) | [Times of Oman, "Oman advances 5 places globally in industrial competitiveness"](https://timesofoman.com/article/180834-oman-advances-5-places-globally-in-industrial-competitiveness), "Saturday 26/December/2026 14:42 PM" (within 24 hours of this post), Ministry of Commerce, Industry and Investment Promotion officials | "advanced in the Competitive Industrial Performance Index from 63rd place globally in 2023 to 58th place out of 153 economies in 2024"; index "issued by the United Nations Industrial Development Organization (UNIDO)" |
| Bond issue 51 matures today (`extra.gb51.issue`) | slide 7 callout (EN and AR), alt text | MSX exchange news, "Bonds & Sukuk Suspension", 21 Dec 2026 09:31 (calendar-news.aspx?t=2&fr=12&to=12&ye=2026) | "GOV. BONDS ISS 51 (GB51) (OM0000000659) till the maturity date on Sunday 27/12/2026" |
| 5 sessions left in 2026 (`extra.sessions_left.value`) | slide 6 bignum note | [MSX exchange holidays](https://www.msx.om/exchange-holidays.aspx), rendered 27 Dec 09:14 | Sunday to Thursday from 27 to 31 Dec: 27, 28, 29, 30, 31 Dec; no 2026 holiday after 25 Nov |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| Two company disclosures since Thursday's close, apart from fund prices | slide 1 callout | MSX company news calendar (t=1, December), rendered 09:16 and again 09:28, and company RSS (09:11 and 09:27): after Thursday's close the only non-fund items are AACT (27 Dec 09:08) and OEIO (27 Dec 09:12). All others are "Daily/Weekly Net Asset Value / NAV" fund notices posted 27 Dec 08:22 to 08:52. Before those, the newest non-fund item is National Mineral Water, 21 Dec 09:14 |
| No new circulars | (not stated on slides; checked) | Circulars RSS and calendar (t=3): newest are Decisions 174/2026 and 175/2026, 22 Dec 19:31 |
| No dividend cut-offs today | slide 1 callout | https://www.msx.om/dividends.aspx (rendered 27 Dec 09:15): upcoming BWPC Jan 24, 2027; PHPC "JAN 2027 **"; OETI Mar 01, 2027; latest past BACS Dec 10, 2026. None on 27 Dec |
| No AGMs today | slide 1 callout | MSX events calendar (https://www.msx.om/events-calendar.aspx, rendered 27 Dec): the only 27 Dec item is "SUKUK Suspension SMOI" (09:05). FSA meetings list (https://fsa.gov.om/Home/AGMs?year=2026, rendered 09:15): table has no rows. Next known meeting: Jabal REIF unitholders, Tue 29 Dec (covered 26 Dec) |
| "Lets it enter the porcelain tile segment" | slide 2 headline ("a step into porcelain") and note | AACT disclosure: "complements the company's existing ceramic tiles portfolio and enables it to participate in the growing porcelain tile segment" |
| "Work starts now" on the first phase | slide 2 table, slide 4 list, caption | AACT disclosure: first phase "to be taken up immediately". No production date is given |
| No cost, funding or production date | slide 4 list, caption | AACT disclosure: none is stated; "Any additional material information in relation to the above will be published in due course" |
| Term: capacity; term: dual listing; maturity = repayment of face value | slides 2, 5, 7 | general definitions, worded as plain explanations; no figures |

## 14-day check

- Al Anwar Ceramic Tiles, Oman & Emirates Investment Holding, porcelain tiles, dual listing / ADX, UNIDO ranking and bond maturity: not in any `post.json` or `caption.txt` on `main` or an open post branch from 13 to 26 Dec (AACT appears only in snapshot files and a price note in the 21 Dec fact check).
- MSX 30 close and "last week of 2026": daily slot items. The 26 Dec post framed the week ahead; today's market slide only restates the close.
- Brent: a daily item in this slot.

## Not used

- AACT's share price: Market Watch's `price_omr` is the last traded price, which has differed from the official close for AACT before (21 Dec fact check), so it is left out.
- Foreign investors' weekly buying on MSX (Times of Oman, 26 Dec): foreign flows were covered on 23 Dec.
- OMVS Sukuk 2026 (SMOI) suspended until 30 Dec for a profit distribution (MSX exchange news, 27 Dec 09:05): left out for space.
- Brent's reason (Reuters: Trump ruled out immediate military action against Iran): left out for space.
