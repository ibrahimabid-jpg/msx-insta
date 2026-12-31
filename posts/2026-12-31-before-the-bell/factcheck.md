# Fact check: 2026-12-31-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch and the MSX 30 daily history feed. Snapshot fetched 31 Dec 2026 09:11 Muscat.

**As-of date (corrected in the snapshot).** At 09:11 today Market Watch stamped its figures "2026-12-31 03:00 PM" (status Closed), before today's session had opened. Every figure is Wednesday 30 Dec's close: MSX 30 7,513.332 (+0.57%, +42.364 pts), 31 up, 13 down, 23 unchanged, turnover 55,418,972.761. These are identical to the 30 Dec closing-bell snapshot (fetched 30 Dec 15:47, stamped 2026-12-30) and to the history row for 2026-12-30 (close 7,513.332). MSX published "Daily Statistics 30-12-2026" at 15:23 on 30 Dec. So `market.as_of_date` in this post's snapshot is set to 2026-12-30 (the site's stamp is kept as `market.as_of_date_site`, with a note), and `daily_statistics_published` is recomputed for that date (true). Checked with `--expect-date 2026-12-30`. `periods` were built from history rows up to 2026-12-30 (the latest row), so they are unaffected.

**Trading day.** Thursday 31 Dec is not on https://www.msx.om/exchange-holidays.aspx (list data `exchange-holidays.aspx/List`, rendered 31 Dec ~09:13; the 2026 list ends with National Day Holiday, 25 Nov, 2 days). Today is the last session of 2026: 1 Jan 2027 is a Friday and MSX trades Sunday to Thursday.

`check_post.py`: PASS, 1 typed number (below). Every other figure on the slides and in the caption is a ref.

## MSX snapshot numbers

| Number | Where | Source |
| --- | --- | --- |
| +28.07% 2026 so far (`periods.ytd.change_pct` 28.0652) | slide 1 bignum, slide 4 stats, caption (EN and AR), alt text | snapshot: 31 Dec 2025 close 5,866.801 to 30 Dec 2026 close 7,513.332 |
| 7,513.332 (`market.msx30`) | slide 4 bignum, caption (EN and AR), alt text | snapshot, close of 30 Dec |
| 0.57% rise (`market.change_pct`) | slide 4 bignum note | snapshot; history 29 Dec 7,470.968 to 30 Dec 7,513.332 = +0.567% |
| 31 higher, 13 lower (`market.up`, `market.down`) | slide 4 bignum note | snapshot breadth (all traded securities) |
| +0.60% this week so far (`periods.week.change_pct` 0.6049) | slide 4 stats | snapshot: 24 Dec close 7,468.156 to 30 Dec close |
| +4.76% December so far (`periods.month.change_pct` 4.7604) | slide 4 stats | snapshot: 30 Nov close 7,171.92 to 30 Dec close |
| "December's best close" | slide 4 headline | `periods.month.high` 7,513.332, `high_date` 2026-12-30 (= the 30 Dec close) |

## Numbers and facts from outside the MSX snapshot (in `extra`, referenced)

| Number or fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| Oman National Engineering & Investment disclosed a conditional award for the Jabal Abyad pumped storage project | slide 2 headline and text, caption (EN and AR), alt text | [ONES-30122026-16.pdf](https://www.msx.om/msmdocs/images/newsdocs/ONES-30122026-16.pdf), downloaded 31 Dec ~09:17 (1 page, scanned; read from the page image). MSX company news feed: letter time 12/30/2026 4:03 PM, posted "Dec 31, 2026 08:48 AM"; RSS published 2026-12-31T08:48:55+04:00 | "Nama Power and Water Procurement Company SAOC (PWP) issued, on 29 December 2026, a Letter of Conditional Project Award for the Jabal Abyad Pumped Energy Storage Project to the consortium comprising Oman National Engineering & Investment Co. SAOG and Energy Storage Company LLC, EDF Power Solutions SA and Green Universe Enterprise LLC." |
| Letter issued 29 Dec (`extra.ones_jabal_abyad.letter_date_en` / `_ar`) | slide 2 text (EN and AR) | same | "issued, on 29 December 2026" |
| A group of four, including the company and EDF Power Solutions ("four" typed as a word; Arabic "أربع") | slide 2 text (EN and AR) | same | consortium: ONEIC, Energy Storage Company LLC, EDF Power Solutions SA, Green Universe Enterprise LLC |
| Pumped hydro storage plant | slide 2 text, caption | same | "development and operation of a pumped hydro energy storage facility at Jabal Abyad" |
| Final award depends on meeting the buyer's conditions | slide 2 callout, slide 5 item 3, caption (EN and AR) | same | "The final award is subject to fulfilment of Nama Power and Water Procurement Company's requirements set out in its Letter of Conditional Project Award." Nama PWP is the buyer: the procurer of power and water |
| No cost and no company share in the disclosure | slide 2 note, slide 5 item 3, caption (EN and AR) | same, whole page read | No project cost, investment value, stake or percentage anywhere on the page. (Its only other sentence: "Based on the project's financial indicators, the project is expected to achieve its intended objectives in terms of returns." Not used: it gives no figures.) |
| Posted at 8:48am today (`extra.ones_jabal_abyad.posted_en`) | slide 2 note | MSX company news feed and RSS (above) | "Dec 31, 2026 08:48 AM"; RSS 08:48:55 |
| Oman Oil Marketing: 50-year agreement (`extra.ooms_stations.years`) | slide 3 text (EN and AR), caption | [OOMS-30122026-11.pdf](https://www.msx.om/msmdocs/images/newsdocs/OOMS-30122026-11.pdf), Ref OOMCO/2026/1086, dated 30 Dec, posted on MSX 31 Dec 08:38; downloaded ~09:17 (1 page, scanned; read from the page image) | "The agreement is effective from 30 December 2026 and extend for a contractual period of 50 years." |
| With the housing ministry, two service stations in Barka and Nakhal | slide 3 text (EN and AR), caption (EN and AR), alt text | same | "signed an investment agreement today, 30 December 2026, with the Ministry of Housing and Urban Planning, represented by the Directorate General of Housing and Urban Planning in Al Batinah South Governorate, for the establishment of two integrated service stations in the Wilayats of Barka and Nakhal." |
| About OMR 3.3m in all (`extra.ooms_stations.investment_omr` 3,300,000; AR `investment_omr_m` 3.3) | slide 3 text (EN and AR), caption | same | "a total investment value of approximately OMR 3.3 Million, covering a combined land area of 27,200 square metres" |
| Barka OMR 2.3m and Nakhal OMR 1.0m (`extra.ooms_stations.barka_omr`, `nakhal_omr`) | slide 3 note | ONA via Times of Oman, ["4 investment agreements signed in South Al Batinah"](https://timesofoman.com/article/181040-4-investment-agreements-signed-in-south-al-batinah), Wednesday 30 Dec 2026 19:03 (within 24 hours); read 31 Dec ~09:27 | Two service stations with Oman Oil Marketing "exceeding OMR3.3 million": Barka OMR 2.3 million on 15,000 sq m, Nakhal OMR 1 million on 12,200 sq m. 2.3 + 1.0 = 3.3 and 15,000 + 12,200 = 27,200, matching the company letter. This is the Oman economy headline for the slot: four investment agreements in South Al Batinah, total value over OMR 3.5 million |
| Sindbad Overseas Sukuk lists on MSX today | slide 1 checklist, slide 3 text (EN and AR), caption (EN and AR), alt text | [MSX Administrative Decision 186/2026, D-1011-2026.pdf](https://www.msx.om/msmdocs/images/newsdocs/D-1011-2026.pdf), issued 30 Dec, posted 31 Dec 08:56; downloaded ~09:17 (1 page, scanned; read from the page image) | "Listing of Sindbad Overseas Sukuk LLC (Series One)"; "Article (2): This decision shall be effective as of Thursday 31/12/2026." |
| OMR 50.8m (`extra.sindbad_sukuk.size_omr` 50,780,200; AR `size_omr_m` 50.8) | slide 3 text (EN and AR), caption | same | "allotment results approval at a size of OMR 50,780,200 divided into 507,802 SUK, at a value of OMR 100 per SUK" (507,802 × 100 = 50,780,200) |
| 7.25% a year (`extra.sindbad_sukuk.rate_pct`) | slide 3 text (EN and AR), caption | same | "and interest rate of 7.25 % per annum" |
| Until 22 Oct 2031 (`extra.sindbad_sukuk.maturity_en` / `_ar`) | slide 3 text (EN and AR) | same | "Article (1): The sukuk shall be listed in the Bonds and Sukuk Market until maturity date on 22/10/2031." |
| $87.37 Brent at 7:54am Muscat time (`extra.brent.value`, `time_muscat`) | slide 5 callout (EN; AR "صباح اليوم"), caption ("early this morning") | The National (Jennifer Gnana), ["Oil rises more than 3% after Houthi threat to Riyadh tower on final trading day of 2026"](https://www.thenationalnews.com/business/energy/2026/12/31/oil-rises-2-after-houthi-threat-to-riyadh-tower-on-final-trading-day-of-2026/), 31 Dec 2026, updated 04:08 UTC; read 31 Dec ~09:27 Muscat | "Brent, the benchmark for two thirds of the world's oil, was up 3.6 per cent at $87.37 a barrel at 7.54am UAE time." UAE time = UTC+4 = Muscat time |

## Typed number

| Number | Where | Source |
| --- | --- | --- |
| 3 (Arabic "الأحد 3 يناير", English "Sunday 3 Jan") | slide 5 item 2 | Calendar: 1 Jan 2027 is a Friday, 2 Jan a Saturday; MSX trades Sunday to Thursday (house rules). The MSX holidays page lists no 2027 dates yet, and 3 Jan is not an Oman public holiday. "MSX's first session of 2027" rests on this |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| Three company disclosures since Wednesday's close, apart from fund prices; one new sukuk listing | slide 1 checklist | MSX news feeds (`calendar-news.aspx?t=1/2/3&fr=12&to=12&ye=2026`, rendered ~09:15): posted after 30 Dec 15:00, company news (t=1) non-NAV items are OOMS (08:38), ONES (08:48), OETI (08:50); exchange news (t=2) none; decisions and circulars (t=3) only "Listing of Sindbad Overseas Sukuk (Series One)" (08:56). Company and circulars RSS re-read at 09:30: nothing newer than 08:56 apart from NAV notices |
| Oman Education & Training corrected an earlier disclosure; its board met on 29 Dec 2026, not 29 Jan | slide 3 note | [OETI-30122026-15.pdf](https://www.msx.om/msmdocs/images/newsdocs/OETI-30122026-15.pdf) (text PDF), posted 31 Dec 08:50: "The Board met on 29 December 2026. The disclosure incorrectly stated that the meeting took place on 29 January 2026." The disclosure corrected is "Resignation of the Board Secretary and Appointment of His Successor", 30 Dec |
| No dividend cut-offs today | slide 1 checklist | https://www.msx.om/dividends.aspx data (`dividends.aspx/MasterList`, rendered ~09:14): latest cut-offs BWPC 24 Jan 2027, PHPC "JAN 2027 **", OETI 1 Mar 2027; before that BACS 10 Dec 2026. Nothing on 31 Dec |
| No AGMs today | slide 1 checklist | MSX events calendar data (`events-calendar.aspx/List`, rendered ~09:20): the only item dated 31 Dec is the Sindbad sukuk listing; next dated item BWPC expected dividend 24 Jan 2027. FSA meetings list (https://fsa.gov.om/Home/AGMs?year=2026, rendered ~09:22): the table has no rows |
| Today's close is MSX 30's final number for 2026 | slide 1 bignum note, slide 5 item 1, caption | last session of 2026 (trading-day note above) |
| Term: conditional award | slide 2 callout, caption | plain explanation matching the ONES letter: the award goes to the consortium, final only once Nama PWP's requirements in the letter are met |

## Not used

- Brent change: The National gives +3.6% and Reuters (via TradingView, 0115 GMT) +$2.01 / 2.4% to $86.33, both implying a base near $84.3. Ada Derana gives a Wednesday settlement of $87.03, which does not fit that base (possibly a different contract month around the February contract's expiry). The base is unclear, so the post shows only the price and time.
- Why oil rose (The National: a Houthi threat against Riyadh): not an MSX matter, and left out.
- The project's size and timeline from ONA (23 Dec post: over OMR 1.363bn, about 2,000 MW): not re-opened in this run, and not in the company's disclosure, so not used.
- Who stands behind Sindbad Overseas Sukuk LLC: not stated in the MSX decision; not used.
- Times of Oman, "Major reforms and investments shape Oman's development journey in 2026" (30 Dec 18:23): a year-end review; not used for space.
- Oman Observer economy items (private-sector output, inflation): their dates could not be confirmed and the article pages could not be opened; not used.

## 14-day check

- Jabal Abyad / Wadi Dayqah pumped hydro storage and Oman National Engineering & Investment: featured 23 Dec (before the bell: the project's conditional award, reported by ONA, with "pumped hydro storage" explained, and the note that the company had not disclosed it) and 17 Dec (a PDO framework deal). Today's item is new: the company's own disclosure on MSX, the letter's date and issuer, the condition on the final award, and that it gives no cost or share. The new term is "conditional award"; "pumped hydro storage" is not re-explained.
- Oman Oil Marketing: calendar lines for its 22 Dec meeting (12 to 22 Dec) and a CFO appointment line on 21 Dec. Today's service-station agreement is a new disclosure that this slot must report.
- Sukuk: explained 12 Dec (19 days ago); bonds listings 17 Dec (Bank Dhofar) and 29 Dec (government development bonds 86 and 87). Today's sukuk is a different issuer and is reported as a listing, with no term box.
- Oman Education & Training: no earlier mention found in post.json files from 17 to 30 Dec (grep).
- MSX 30 close, week, month and year so far: daily slot items. The year-to-date line chart and the May peak (used 18 and 25 Dec) are left for the weekly review.
- Song: Them Changes – Thundercat, last used 23 Dec (8 days ago), `[fits]` "mixed or turning days" in `song_options.py`. Backup: Funkytown – Lipps Inc., last used 24 Dec (7 days ago), `[fits]`.
