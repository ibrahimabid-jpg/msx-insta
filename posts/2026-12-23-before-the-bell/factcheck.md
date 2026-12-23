# Fact check: 2026-12-23-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch and the MSX 30 daily history feed. Snapshot fetched 23 Dec 2026 09:11 Muscat.

**As-of date corrected.** At 09:11 on 23 Dec, before the session opened, Market Watch stamped its figures "2026-12-23 03:00 PM" (status Closed). The figures are Tuesday 22 Dec's close: MSX 30 7,427.210 (+0.12%) equals the history row for 2026-12-22, and MSX's "Daily Statistics 22-12-2026" was published 22 Dec 15:23. In the post's `snapshot.json`, `market.as_of_date` is set to `2026-12-22`; the original stamp is kept in `market.as_of_date_raw`, with a note in `market.as_of_note`. Checked with `--expect-date 2026-12-22`.

Today is a trading day: Wednesday 23 Dec is not on https://www.msx.om/exchange-holidays.aspx (its data feed, rendered in this run, ends the 2026 list with National Day Holiday, 25 Nov, 2 days).

| Number | Where | Source |
| --- | --- | --- |
| 7,427.210 (`market.msx30`) | slide 1 bignum, caption (EN and AR), alt text | snapshot, close of 22 Dec |
| +0.12% (`market.change_pct` 0.12) | slide 1 stats, caption ("0.12% rise") | snapshot |
| +3.56% (`periods.month.change_pct` 3.5596) | slide 1 stats | snapshot: 30 Nov close 7,171.920 to 22 Dec close 7,427.210 |
| +26.60% (`periods.ytd.change_pct` 26.5973) | slide 1 stats | snapshot: 31 Dec 2025 close 5,866.801 to 22 Dec close 7,427.210 |

## Numbers from outside the MSX snapshot (in `extra`, referenced)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| AASAAL International: 0.5m shares before, 45.5m after (`extra.aasaal.shares_before_m`, `shares_after_m`) | slide 2 table | [MSX Administrative Decision 174/2026](https://www.msx.om/msmdocs/images/newsdocs/قرار%20اداري%20رقم%20(174-2026)%20بشأن%20زيادة%20رأسمال%20شركة%20اصال%20العالمية%20للاستثمار.pdf), issued 21 Dec, in the MSX circulars RSS 22 Dec 19:31 (scanned; read from the page image) | "Outstanding Number of Shares 500,000"; "Number of shares increase 45,000,000"; "Post-increment Number of Shares 45,500,000"; "through Private placement"; "listed in the Third Market"; "effective as of Monday 21/12/2026" |
| Octal Holding: 494.2m before, 417.2m after, 77.0m cut (`extra.octal.shares_before_m`, `shares_after_m`, `shares_cut_m`) | slide 2 table and text (EN and AR) | [MSX Administrative Decision 175/2026](https://www.msx.om/msmdocs/images/newsdocs/قرار%20اداري%20رقم%20(175-2026)%20بشأن%20تخفيض%20راسمال%20اوكتال%20القابضة%20شركة%20اصال%20العالمية%20للاستثمار.pdf), issued 21 Dec, in the RSS 22 Dec 19:31 (scanned) | "Outstanding Number of Shares 494,231,360"; "Number of reduced shares 77,000,000"; "Post- Decrement Number of Shares 417,231,360"; "decreased in the Third Market"; effective "Monday 21/12/2026" |
| "from 21 Dec" (typed `21` in the Arabic table title; English uses a date pattern) | slide 2 table title | both decisions | "effective as of Monday 21/12/2026" |
| Over OMR 1.363bn (`extra.wadi_dayqah.investment_omr_bn`) | slide 3 bignum, caption (EN and AR), alt text | [Times of Oman / ONA, "Tenders worth more than OMR137 million awarded"](https://timesofoman.com/article/180712-tenders-worth-more-than-omr137-million-awarded), Tue 22 Dec 20:19 | "conditional award of the Wadi Dayqah pumped hydropower storage project, with an investment value of over OMR1.363 billion." The companion ONA story says "Investment exceeds OMR1.36 billion" |
| About 2,000 MW (`extra.wadi_dayqah.capacity_mw`) | slide 3 stats | [Times of Oman / ONA, Wadi Dayqah project awarded](https://timesofoman.com/article/180707-al-jabal-al-abyad-wadi-dayqah-pumped-hydropower-storage-project-awarded), Tue 22 Dec 18:22 | "The targeted generation capacity is about 2,000 megawatts" |
| About 18,000 MWh (`extra.wadi_dayqah.storage_mwh`) | slide 3 stats | same article | "with storage capacity of roughly 18,000 megawatt-hours" |
| First quarter of 2033 (`extra.wadi_dayqah.cod`) | slide 3 note | same article | "the project's current timeline targets the start of commercial operation in the first quarter of 2033" |
| $93.4 Brent (`extra.brent.value` 93.42) | slide 4 stats, caption | Reuters (Sudarshan Varadhan), dateline Dec 23, via [Business Recorder](https://www.brecorder.com/news/40454929/oil-prices-fall-slightly-after-trump-says-no-iran-attack-plan), also on [Investing.com](https://www.investing.com/news/commodities-news/oil-prices-fall-slightly-after-trump-says-no-iran-attack-plan-5101838) and [Yahoo Finance](https://finance.yahoo.com/energy/articles/oil-prices-fall-slightly-trump-015746713.html) | "Brent crude futures fell 48 cents, or 0.5%, to $93.42 a barrel by 0150 GMT" |
| -48 cents (`extra.brent.change_cents`) | slide 4 stats | same report | "fell 48 cents" |
| 0150 GMT, 05:50 Muscat (typed) | slide 4 note | same report; Muscat is GMT+4 | "by 0150 GMT" |
| Seven sessions left (`extra.sessions_left.value` 7, typed as a word) | slide 5 list | [MSX exchange holidays](https://www.msx.om/exchange-holidays.aspx), data feed rendered 23 Dec | Sunday to Thursday from 23 to 31 Dec: 23, 24, 27, 28, 29, 30, 31 Dec; no 2026 holiday after 25 Nov |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| No company disclosures since Tuesday's close apart from fund prices | slide 1 callout, caption (EN and AR) | MSX company news calendar (https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026), read at 09:13 and again 09:23: newest item OMAN GATEWAY FUND NAV, 22 Dec 10:57; newest non-fund item National Mineral Water, 21 Dec 09:14. MSX company news page (newsbytype.aspx?type=1) and the homepage company news box agree. The company RSS (fetched 09:11 and 09:23) holds 16 items, all "Daily Net Asset Value / NAV", posted 23 Dec 08:33 to 08:58 |
| Two MSX decisions on closed companies | slide 1 callout, slide 2, caption | MSX circulars RSS: Decision 174/2026 (AASAAL International CO S.A.O.C) and 175/2026 (OCTAL HOLDING Co. SAOC), both 22 Dec 19:31. The previous circular is 172/2026, 17 Dec |
| No dividend cut-offs today | slide 1 callout | https://www.msx.om/dividends.aspx (data feed rendered 23 Dec): upcoming BWPC Jan 24, 2027; PHPC "JAN 2027 **"; OETI Mar 01, 2027; latest past BACS Dec 10, 2026. None on 23 Dec |
| No general meetings today | slide 1 callout | [FSA general meetings list](https://fsa.gov.om/Home/AGMs?year=2026), rendered 23 Dec 09:13: only entry is Oman Oil Marketing, 2026-12-22 16:00, Closed. MSX events calendar (https://www.msx.om/events-calendar.aspx) rendered with no events |
| "private placement: new shares sold to chosen investors" | slide 2 text | Decision 174/2026 states the method ("through Private placement"); the gloss is the standard meaning of the term |
| SAOC: closed joint stock company, closely held, less formal than an SAOG | slide 2 callout | Curtis, Mallet-Prevost, Colt & Mosle, Oman Law Blog, "What is the difference between an SAOC and an LLC?" (https://omanlawblog.curtis.com/search/label/SAOCs): "the SAOC, which is a closely held or 'closed joint stock' company"; "it is not as formal as the public joint stock company, or SAOG." The decisions' Arabic titles use ش.م.ع.م (closed) |
| Third Market is separate from the Regular and Parallel markets | slide 2 note | Zawya (OEPPA), "First Omani industrial city listed on MSX's Third Market" (https://www.zawya.com/en/economy/gcc/first-omani-industrial-city-listed-on-msxs-third-market-kroflc5h): "Alongside the Regular and Parallel markets, the Third Market of the MSX provides a regulated trading platform for equities ..." |
| Conditionally awarded on Tuesday | slide 3 bignum note, caption | ONA articles above: "conditional award" (Tender Board, 180712); "whose tender the Projects, Tenders and Local Content Authority awarded on Tuesday" (180707) |
| How pumped hydro storage works | slide 3 callout, caption | ONA article 180707: "uses surplus electricity, especially electricity produced from renewable sources, to pump water from the lower reservoir to the upper reservoir"; "water flows from the upper reservoir to the lower reservoir through turbines linked to electrical generators" |
| Consortium led by EDF Power Solutions, includes Oman National Engineering & Investment | slide 5 list, caption (EN and AR) | ONA article 180707: "the developer consortium led by France's EDF Power Solutions. The consortium includes Oman National Engineering and Investment Company, Takhzeen Oman and Green Universe Enterprise." |
| Oman National Engineering & Investment is listed on MSX and has not disclosed the project | slide 5 list, caption | MSX company news: symbol ONES, "OMAN NATIONAL ENGINEERING & INVESTMENT", disclosures "Tender Award" 7 Dec and 16 Dec 2026; nothing on Wadi Dayqah as of 23 Dec 09:23 |
| Why Brent moved | slide 4 headline and text | Reuters report above: "the benchmark prices rose more than 3% after Houthi fighters in Yemen said they had attacked Saudi energy facilities"; prices fell "after US President Donald Trump said there were no plans to attack Iran" |
| Oman Oil Marketing's meeting resolutions not on MSX yet | slide 5 list | MSX company news calendar, 09:23: latest OOMS item is "Appointment of Chief Financial Officer", 21 Dec 09:06. Companies post resolutions after the vote, e.g. Majan College (10 Dec) and Aljazeera Services (7 Dec) |
| No MSX holidays for the rest of December | slide 5 list | exchange holidays feed above |

## 14-day check

- AASAAL International, Octal Holding, the Third Market, SAOC: not covered in any post on `main` or an open post branch from 9 to 22 Dec.
- Wadi Dayqah and pumped hydro storage: not covered.
- Oman National Engineering & Investment: one line on 17 Dec (PDO framework deal, "also overnight"). Today's item is a different event (the Wadi Dayqah consortium) and sits under the Oman headline, not a company feature.
- Oman Oil Marketing: its meeting was a slide on 22 Dec; today it is only a one-line follow-up in "What to watch next".

## Not used

- Hotels Management Co. International's 24 Dec AGM and EGM (in yesterday's post): no longer on the FSA list this morning, and no MSX disclosure explains why. Left out rather than repeat an unconfirmed date.
- Octal Holding's issued capital (OMR 250,338,816) and AASAAL's (OMR 45,500,000): not needed for the share-count story.
- Brent's "more than 3%" rise on Tuesday: Reuters gives no settle price; written as "jumped" without the number.
- Tender Board total (OMR 137,997,010) and Oman LNG's shared liquefaction unit works (ONA, 22 Dec 20:35): left out for space.
