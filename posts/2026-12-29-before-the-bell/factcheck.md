# Fact check: 2026-12-29-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch and the MSX 30 daily history feed. Snapshot fetched 29 Dec 2026 09:11 Muscat.

**As-of date.** Market Watch stamped its figures "2026-12-28 03:00 PM" (status Closed), and MSX published "Daily Statistics 28-12-2026" on 28 Dec at 15:21. MSX 30 7,504.608 (-0.08%) equals the history row for 2026-12-28. Checked with `--expect-date 2026-12-28`.

**Trading day.** Tuesday 29 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 29 Dec 09:11; its 2026 list ends with National Day Holiday, 25 Nov, 2 days).

`check_post.py` reports 0 typed numbers: every figure on the slides and in the caption is a ref.

## MSX snapshot numbers

| Number | Where | Source |
| --- | --- | --- |
| 7,504.608 (`market.msx30`) | slide 4 bignum, caption (EN and AR), alt text | snapshot, close of 28 Dec |
| -0.08% (`market.change_pct` -0.08) | slide 4 bignum note (as 0.08%) and stats | snapshot; history 27 Dec 7,510.811 to 28 Dec 7,504.608 = -0.083% |
| +4.64% (`periods.month.change_pct` 4.6388) | slide 4 stats | snapshot: 30 Nov close 7,171.92 to 28 Dec close |
| +27.92% (`periods.ytd.change_pct` 27.9165) | slide 4 stats | snapshot: 31 Dec 2025 close 5,866.801 to 28 Dec close |
| "Ended a run of five gains in a row" (typed as words) | slide 4 bignum note | history: 20 Dec 7,403.589; 21 Dec 7,418.468; 22 Dec 7,427.210; 23 Dec 7,456.301; 24 Dec 7,468.156; 27 Dec 7,510.811 (five rises); 28 Dec 7,504.608 (fall) |

## Numbers and facts from outside the MSX snapshot (in `extra`, referenced)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Jabal REIF meetings today at 4pm, online (`extra.jref_meeting.time_en`/`time_ar`) | slide 1 subhead, caption (EN and AR) | [Jabal REIF notice, JREF-15122026-24.pdf](https://www.msx.om/msmdocs/images/newsdocs/JREF-15122026-24.pdf), downloaded and read 29 Dec 09:16 (4 pages: Arabic, English) | "Extra Ordinary General Meeting & Ordinary General Meeting, which will be held on Tuesday at 04:00 PM on 29/12/2026, via the electronic platform ... (www.mcd.om) ... (Online)" |
| Second meeting Wednesday at 4pm if no quorum (`extra.jref_meeting.second_en`/`second_ar`) | slide 3 quorum callout, slide 6 list, caption (EN and AR) | same | "If the quorum requirement ... is not fulfilled, a second Extra Ordinary General Meeting & Ordinary General Meeting ... shall be held on Wednesday at 04:00 PM on 30/12/2026" |
| Notice posted 15 Dec (`extra.jref_meeting.posted_en`) | slide 2 note | MSX company news calendar (calendar-news.aspx?t=1, December), rendered 29 Dec 09:14 | "Dec 15, 2026 08:54 AM | JREF | Notice For Extra Ordinary General Meeting & Ordinary General Meeting" |
| Ballot items | slide 2 list, slide 1 subhead, caption | same notice | EGM 1: "issuance of new investment units in the Fund by way of a secondary public offering ... as detailed in the explanatory note in Annexure 1"; EGM 2: amend Article 5(1) on capital "to reflect the actual final capital resulting from the secondary public offering ... only after the offering is closed"; EGM 4: authorise the board to sign "sale and purchase agreements relating to the acquisition of properties to be funded out of the proceeds of the secondary public offering"; OGM 1: "approve the related party transactions (as detailed in the attached annexure)" |
| "Gives no size or price for the offering; the annexes are not attached" | slide 2 note, caption | same notice, all 4 pages viewed | No offering size, price or unit count anywhere in the PDF; Annexure 1 and 2 and the related-party annexure are referred to but not included |
| "Online voting" | slide 6 list | same notice | "Voting on any of the agenda items begins no more than three days before the date of the General Meeting until the voting process ends on the day of the General Meeting" |
| Oman Cables: new Director of Internal Audit, Risk and Compliance joined (`extra.ocai`, described in words) | slide 1 checklist, caption | [OCAI-29122026-13.pdf](https://www.msx.om/msmdocs/images/newsdocs/OCAI-29122026-13.pdf) (scanned; read from the page image); MSX company news "Dec 29, 2026 09:09 AM" | "the appointed Director Internal Audit, Risk and Compliance, Ibtisam Al Dhawi has joined the Company to carry out her duties on 28 December 2026"; Arabic: "مديرة التدقيق الداخلي والمخاطر والامتثال" |
| $90.56 Brent this morning (`extra.brent.value`) | slide 5 stats, caption | Reuters (Noel John), "Oil edges up as Hormuz attacks stoke supply concern", via [Business Standard](https://www.business-standard.com/markets/commodities/oil-prices-edge-higher-as-hormuz-shipping-attacks-stoke-supply-concern-126122900056_1.html) (29 Dec 7:35 AM IST) and [Investing.com](https://au.investing.com/news/commodities-news/oil-edges-up-as-hormuz-attacks-stoke-supply-concern-4855404) | "Brent crude futures were up 41 cents, or 0.5%, at $90.56 a barrel by 0105 GMT" |
| $90.15 Monday's settle (`extra.brent.prev_settle`) | slide 5 stats | same | "Brent futures settled down 65 cents, or 0.7%, at $90.15 a barrel on Monday." Consistent with the 24 Dec settle of $90.80 (27 Dec fact check): 90.80 − 0.65 = 90.15; 90.15 + 0.41 = 90.56 |
| 5:05am Muscat time (`extra.brent.time_muscat`) | slide 5 note | same | 0105 GMT = 05:05 Muscat (UTC+4) |
| OMR 45.0m treasury bills on Monday (`extra.tbill.raised`, `raised_m`) | slide 5 text (EN and AR), caption | [Times of Oman, by ONA, "Oman's central bank issues treasury bills worth OMR45mn"](https://cdn-4.timesofoman.com/article/180948-omans-central-bank-issues-treasury-bills-worth-omr45mn), Monday 28 Dec 2026 19:58 (within 24 hours); also ONA homepage item "Tender Results of Government Treasury Bills Worth RO 45 million Issued", 28 Dec | "Oman's central bank raised OMR45 million by way of allotting treasury bills on Monday." Parts: 28 days OMR 21m, 91 days OMR 23m, 182 days OMR 1m (sum 45) |
| 4.29% three-month T-bill yield (`extra.tbill.y91_pct` 4.29186) | slide 5 stats | same | 91 days: "average yield" 4.29186%; average accepted price OMR 98.941 per OMR 100 |
| "Sold below face value" | slide 5 text | same | average accepted prices below OMR 100 for every OMR 100: 99.705 (28 days), 98.941 (91 days), 97.950 (182 days) |
| 3 sessions left in 2026 (`extra.sessions_left.value`) | slide 4 headline (EN and AR), caption, alt text | [MSX exchange holidays](https://www.msx.om/exchange-holidays.aspx), rendered 29 Dec 09:11 | Tue 29, Wed 30, Thu 31 Dec; no 2026 holiday after 25 Nov. Hence "Thursday: the last session of 2026" on slide 6 |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| One company disclosure since Monday's close, apart from fund prices | slide 1 checklist, caption | MSX company news calendar (t=1, December), rendered 29 Dec 09:14 and again 09:28: after Monday 15:00 the only non-fund item is OCAI (29 Dec 09:09); all others are daily or weekly NAV notices. Company RSS at 09:11: 13 items, 12 NAV notices plus OCAI. The previous non-fund item, BKSB (28 Dec 07:35), came before Monday's session and was covered on 28 Dec |
| No new circulars | slide 1 checklist, caption | Circulars RSS at 09:11 and calendar (t=3) at 09:14 and 09:28: newest are Decisions 174/2026 and 175/2026, 22 Dec 19:31 |
| No dividend cut-offs today | slide 1 checklist, caption | https://www.msx.om/dividends.aspx data (dividends.aspx/MasterList, 29 Dec 09:15): cut-offs from December on are BATP and SUWP 1 Dec, AJSS 7 Dec, BACS 10 Dec, BWPC 24 Jan 2027, OETI 1 Mar 2027, PHPC "JAN 2027 **". MSX events calendar data (events-calendar.aspx/List): no item dated 29 Dec |
| Only meeting today is Jabal REIF's | slide 1 subhead (implied), slide 6 | MSX events calendar data: no 29 Dec meeting item; FSA meetings list (https://fsa.gov.om/Home/AGMs?year=2026, rendered 09:24) has no rows; 2027 list starts with Abraj Energy Services OGM on 17 Jan 2027; MSX company news: the Jabal REIF notice is the only meeting notice for 29 Dec |
| Terms: related-party transaction, quorum, extraordinary vs ordinary meeting, treasury bill as a short loan to the government | slides 2, 3, 5, caption | general definitions worded as plain explanations; "Today, owners vote on such deals" is OGM item 1 of the notice; T-bill wording matches the ONA article ("short-term ... instruments issued by the Ministry of Finance") |
| Brent "this morning" / "early this morning" | slide 5 label, caption | Reuters time stamp 0105 GMT (05:05 Muscat) on Tuesday 29 Dec |

## Not used

- Reuters' 0.5% rise for Brent: computed from the two prices it is 0.45%, so the slide shows the two prices instead of a percentage.
- Reuters' reason (attacks on shipping in the Strait of Hormuz) and WTI: left out for space.
- CEOWORLD's $90.06 (a 27 Dec snapshot, not Reuters) and Business Recorder's $89.73 (Monday intraday, 1630 GMT): superseded by the Reuters settle and Tuesday price above.
- T-bill 28-day and 182-day yields (3.85410%, 4.19731%) and the CBO lending rate (4.75%): left out for space.
- Tatarstan president's visit to the Oman Investment Authority (ONA, 28 Dec): no market figures.
- Jabal REIF's unit price (OMR 0.106 in the snapshot ticker): not needed for the vote story.

## 14-day check

- Jabal REIF: its secondary public offering was announced, with the term explained, on 15 Dec (before the bell), and it was a calendar line on 26 and 28 Dec. The 15 Dec list also named the agenda in one line (new units to fund property purchases, plus related-party deals) and the 30 Dec fallback, without explaining either. Today is the vote itself, which this slot must report as today's meeting. The post does not re-explain "secondary public offering"; its new material is what each meeting decides and two terms not explained in any post from 15 to 28 Dec, related-party transaction and quorum (grep of `post.json` on all post branches: no "quorum"; "related-party" only in that 15 Dec agenda line).
- Treasury bills: the term was explained on 22 Dec (before the bell). Today it is the one Oman economy headline from the last 24 hours (ONA's only other economy item was the Tatarstan visit), shown as a single figure and one line, with no term box.
- Oman Cables: not featured in any post from 15 to 28 Dec; here one checklist line.
- MSX 30 close, month and year so far, sessions left: daily slot items.
- Song: Pump It – The Black Eyed Peas, last used 22 Dec (7 days ago); the only `[fits]` option from `song_options.py`. Backup Training Season – Dua Lipa, last used 20 Dec.
