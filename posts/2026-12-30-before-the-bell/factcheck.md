# Fact check: 2026-12-30-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch and the MSX 30 daily history feed. Snapshot fetched 30 Dec 2026 09:11 Muscat.

**As-of date.** Market Watch stamped its figures "2026-12-29 03:00 PM" (status Closed), and MSX published "Daily Statistics 29-12-2026" on 29 Dec at 15:25. MSX 30 7,470.968 (-0.45%) equals the history row for 2026-12-29. Checked with `--expect-date 2026-12-29`.

**Trading day.** Wednesday 30 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 30 Dec 09:12; its 2026 list ends with National Day Holiday, 25 Nov, 2 days).

`check_post.py` reports 0 typed numbers: every figure on the slides and in the caption is a ref. Number words typed as text ("three" projects; Arabic "جلستان", "جلستين", "ثلاثة") are listed below.

## MSX snapshot numbers

| Number | Where | Source |
| --- | --- | --- |
| 7,470.968 (`market.msx30`) | slide 3 bignum, caption (EN and AR), alt text | snapshot, close of 29 Dec |
| 0.45% fall (`market.change_pct` -0.45) | slide 3 bignum note | snapshot; history 28 Dec 7,504.608 to 29 Dec 7,470.968 = -0.448% |
| 7,468.156, last week's close (`periods.week.start_close`) | slide 3 bignum note | snapshot; history row 24 Dec 7,468.156 (Thursday, the last session of last week) |
| +0.04% this week so far (`periods.week.change_pct` 0.0377) | slide 3 stats; "almost flat" in slide 3 headline | snapshot: 24 Dec close 7,468.156 to 29 Dec 7,470.968 |
| +4.17% December so far (`periods.month.change_pct` 4.1697) | slide 3 stats | snapshot: 30 Nov close 7,171.92 to 29 Dec close |
| +27.34% 2026 so far (`periods.ytd.change_pct` 27.3431) | slide 3 stats | snapshot: 31 Dec 2025 close 5,866.801 to 29 Dec close |

## Numbers and facts from outside the MSX snapshot (in `extra`, referenced)

| Number or fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| Jabal REIF: every item approved at Tuesday's EGM and OGM | slide 1 headline and subhead, slide 2, caption (EN and AR), alt text | [Jabal REIF resolutions, JREF-29122026-21.pdf](https://www.msx.om/msmdocs/images/newsdocs/JREF-29122026-21.pdf), downloaded 30 Dec 09:18 (2 pages, scanned; read from the page images) | "The Extra Ordinary General Meeting ("EGM") and Ordinary General Meeting ("OGM") of the Fund was held at 4:00 pm on Tuesday, 29 December 2026"; "The unitholders of the Fund adopted the following resolutions in the EGM": items 1 to 4; "in the OGM": items 1 and 2. These are all the agenda items in the 15 Dec notice (EGM 1 to 4, OGM 1 and 2, per the 29 Dec fact check) |
| No second meeting today | slide 1 subhead, caption (EN and AR) | same, plus the 15 Dec notice as quoted in the 29 Dec fact check: the second meeting on 30 Dec "at 04:00 PM" applied only "If the quorum requirement ... is not fulfilled" | The meetings were held and resolutions adopted on 29 Dec, so the quorum fallback does not apply |
| Posted Tuesday at 4:41pm (`extra.jref.posted_en`) | slide 2 note | MSX company news, [newsbytype.aspx?type=1&month=12&year=2026](https://www.msx.om/newsbytype.aspx?type=1&month=12&year=2026) and its data feed `calendar-news.aspx?t=1&fr=12&to=12&ye=2026`, read 30 Dec 09:17 | "12/29/2026 4:41:21 PM", JREF, "Announcement of the Extra Ordinary General Meeting & Ordinary General Meeting resolutions" |
| Board can prepare and approve the prospectus | slide 2 item 1, caption (EN and AR) | resolutions, EGM item 4 | "authorization of the Board of Directors ... to take all necessary actions ... including, but not limited to: preparing and approving the prospectus in connection with the secondary public offering" |
| New units offered to the public, to pay for property | slide 2 item 2, caption (EN and AR) | resolutions, EGM items 1 and 4 | "issuance of new investment units in the Fund by way of a secondary public offering"; "sale and purchase agreements relating to the acquisition of properties to be funded out of the proceeds of the secondary public offering" |
| Capital updated only after the offering closes and units list on MSX | slide 2 item 3 | resolutions, EGM item 2 | amend Article 5(1) "to reflect the actual final capital resulting from the secondary public offering, provided that this amendment shall take effect only after the offering is closed and all procedures relating to the issuance, allotment, and listing of the new investment units on the Muscat Stock Exchange are completed" |
| Owners also approved the related-party deals | slide 2 note | resolutions, OGM item 1 | "approve the related party transactions" |
| No size, price or date for the offering | slide 2 note, caption (EN and AR) | resolutions, both pages viewed in full | No offering size, unit price, unit count or timetable anywhere in the document |
| Oman & Emirates Investment Holding: last trading day on ADX today (`extra.oeio_adx.last_trading_day_adx`) | slide 5 item 1, caption | [OEIO-27122026-52.pdf](https://www.msx.om/msmdocs/images/newsdocs/OEIO-27122026-52.pdf), downloaded 30 Dec 09:20 (1 page, scanned; read from the page image); MSX company news "12/27/2026 9:12:00 AM" | "Last Trading Day: Wednesday, 30 December 2026." |
| Delisting takes effect Thursday (`extra.oeio_adx.delisting_effective`) | slide 5 item 2 | same | "Effective Delisting Date: Thursday, 31 December 2026." |
| Its MSX listing stays | slide 5 item 1, caption | same | "the delisting applies exclusively to the Abu Dhabi Securities Exchange (ADX), and that the Company's shares will remain listed on the Muscat Stock Exchange (MSX)" |
| $88.35 Brent this morning (`extra.brent.value`) | slide 4 stats, caption | Reuters (Jeslyn Lerh, Emily Chow), "Oil falls more than 1% as US stockpiles rise", Singapore, Dec 30, via [Yahoo Finance](https://finance.yahoo.com/markets/commodities/articles/oil-falls-more-1-us-044059177.html) (posted Tue 29 Dec 8:40 PM PST = 04:40 GMT 30 Dec); read 30 Dec ~09:22 Muscat | "Brent crude futures fell $1.02, or 1.1%, to $88.35 a barrel at 0420 GMT" |
| -$1.02 since the last settle (`extra.brent.change_display`) | slide 4 stats | same | "fell $1.02"; Reuters measures the change from the previous settlement ("oil benchmarks settling lower in the previous session") |
| 0420 GMT, 8:20am Muscat (`extra.brent.time_gmt`, `time_muscat`) | slide 4 note | same | 0420 GMT = 08:20 Muscat (UTC+4) |
| Three wind and solar projects opened Tuesday (typed as words) | slide 4 headline and text (EN and AR), caption, alt text | Times of Oman (Times News Service), ["Oman inaugurates three renewable energy projects with combined capacity of 327MW"](https://timesofoman.com/article/181000-oman-inaugurates-three-renewable-energy-projects-with-combined-capacity-of-327mw), Tuesday 29 Dec 2026 19:59 (within 24 hours); read 30 Dec ~09:24 | "Three renewable energy projects with a combined export capacity of 327 MW were officially inaugurated on Tuesday." Projects: Riyah 1 and Riyah 2 (wind, 36 turbines) and North Oman Solar |
| 327 MW (`extra.renewables.capacity_mw`) | slide 4 stats, caption ("327 megawatts in all") | same | "combined export capacity of 327 MW"; Riyah 1 and 2 "combined export capacity of 222 MW" + North Oman Solar "export capacity of 105 MW" = 327 |
| About OMR 110m (`extra.renewables.investment_omr_m`) | slide 4 text (EN and AR) | same | "The Riyah 1, Riyah 2 and North Oman Solar have a combined investment value of OMR110 million"; also "a combined investment of around OMR110 million" |
| Petroleum Development Oman is the offtaker | slide 4 text (EN and AR) | same | "As the offtaker of all three projects, PDO is integrating approximately 327 MW of renewable power into its operations"; PDO buys the power "under 18-year power purchase agreements" |
| 2 sessions left in 2026 (`extra.sessions_left.value`; Arabic "جلستان" / "جلستين") | slide 3 headline (EN and AR), caption (EN and AR), alt text | [MSX exchange holidays](https://www.msx.om/exchange-holidays.aspx), rendered 30 Dec 09:12 | Wed 30 and Thu 31 Dec; no 2026 holiday after 25 Nov. Hence "Thursday: the last session of 2026" on slide 5 |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| One company disclosure since Tuesday's close, apart from fund prices | slide 1 checklist | MSX company news data feed (`calendar-news.aspx?t=1`, December), read 30 Dec 09:18: after Tuesday 15:00 the only item is JREF (29 Dec 16:41). Exchange news (t=2) and circulars (t=3): no items after Tuesday 15:00. Company RSS at 09:11: 14 items, all "Daily Net Asset Value / NAV" fund notices posted 30 Dec 08:26 to 08:32 |
| No new circulars | slide 1 checklist | Circulars RSS at 09:11 and circulars feed (t=3) at 09:18: newest are Decisions 178/2026 and 179/2026 (government development bonds 86 and 87), posted 29 Dec before Tuesday's close and covered in the 29 Dec closing bell |
| No dividend cut-offs today | slide 1 checklist | https://www.msx.om/dividends.aspx data (`dividends.aspx/MasterList`, 30 Dec 09:14): cut-offs from December on are BATP and SUWP 1 Dec, AJSS 7 Dec, BACS 10 Dec, BWPC 24 Jan 2027, OETI 1 Mar 2027, PHPC "JAN 2027 **" |
| No AGMs today | slide 1 checklist | MSX events calendar data (`events-calendar.aspx/List`, 30 Dec 09:14): no item dated 30 Dec (latest dated items: 29 Dec bond listings, then BWPC 24 Jan 2027). FSA meetings list (https://fsa.gov.om/Home/AGMs?year=2026, rendered 09:21): the table has no rows. Jabal REIF's fallback meeting is not needed (above) |
| Terms: prospectus ("the document that sets out an offering's terms"), offtaker ("the buyer that agreed in advance to take their power") | slide 2, slide 4, caption | general definitions worded as plain explanations; offtaker wording matches the 18-year power purchase agreements in the Times of Oman article |
| "Look there for the offering's size and price" | slide 5 item 3 | a prospectus is where an offering's terms are set out; the resolutions themselves give no size or price. No date is claimed |

## Not used

- Reuters' 1.1% fall for Brent: the slide shows the dollar change instead; the previous settle is not stated in the article (88.35 + 1.02 = 89.37 is implied, not quoted).
- Investing.com's 00:49 GMT figure ($88.90, -1.4%): superseded by the later Reuters 0420 GMT price.
- Renewable project details (1,372 GWh a year, CO2 avoided, OQ Alternative Energy 51% / TotalEnergies 49%, local content): left out for space.
- Oman Observer, "Oman economy to grow 3.3% amid Gulf disruption": dated 1 Dec, outside the 24-hour window.
- Times of Oman, "Meeting in North Al Batinah discusses economic projects" (ONA, 29 Dec): no market figures.
- Jabal REIF's unit price (OMR 0.106 in the snapshot ticker): not needed for the vote story.

## 14-day check

- Jabal REIF: featured 15 Dec (offering announced), 26 and 28 Dec (calendar lines) and 29 Dec (the vote, with "related-party transaction" and "quorum" explained). Today's item is the outcome, which this slot must report as the only company disclosure since the close. New material: the result, the steps the vote allows (prospectus, offering, capital update) and the term "prospectus", which appears in no `post.json` on main or any post branch from 12 to 29 Dec (grep). "Related-party" and "quorum" are not re-explained.
- Oman & Emirates Investment Holding: its ADX exit was reported 27 Dec (before the bell, with "dual listing" explained). Today is the last trading day it named, so it is one watch-list line, with no term box.
- Renewable energy, wind and solar projects, offtaker: not featured from 16 to 29 Dec (grep: "renewable" only on 12 Dec closing bell; "wind" only in a 23 Dec pumped-hydro definition; PDO named on 17 and 18 Dec for an unrelated contract award).
- MSX 30 close, week, month and year so far, sessions left: daily slot items.
- Song: Every Breath You Take – The Police, last used 23 Dec (7 days ago); `[fits]` "watch list" in `song_options.py`. Backup Them Changes – Thundercat, last used 23 Dec.
