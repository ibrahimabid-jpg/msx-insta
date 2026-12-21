# Fact check: 2026-12-21-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (as of 20 Dec 2026, 03:00 PM, status Closed; "Daily Statistics 20-12-2026" published 20 Dec 15:29) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). Snapshot fetched 21 Dec 2026 09:11 Muscat.

Today is a trading day: Monday 21 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered in this run; the 2026 list ends with National Day Holiday, 25 Nov, 2 days). The last close is Sunday 20 Dec, so the post covers that close (`--expect-date 2026-12-20`).

| Number | Where | Source |
| --- | --- | --- |
| 7,403.589 (`market.msx30`) | slide 1 bignum, caption (EN and AR), alt text | snapshot, close of 20 Dec |
| -0.48% (`market.change_pct`) | slide 1 stats, caption ("down 0.48%") | snapshot |
| +3.23% (`periods.month.change_pct` 3.2302) | slide 1 stats | snapshot: 30 Nov close 7,171.92 to 20 Dec close 7,403.589 |
| +26.19% (`periods.ytd.change_pct` 26.1947) | slide 1 stats | snapshot: 31 Dec 2025 close 5,866.801 to 20 Dec close 7,403.589 |

## Numbers from outside the MSX snapshot (in `extra`, referenced)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 27,487,280 treasury shares (`extra.oqep_treasury.shares`) | slide 2 bignum, caption (EN and AR), alt text | [OQEP disclosure](https://www.msx.om/msmdocs/images/newsdocs/OQEP-20122026-0.pdf), dated 20 Dec 2026, posted on MSX 21 Dec 2026 09:08 | "announces the completion of the disposal of all 27,487,280 treasury shares acquired under its share buyback programme"; Arabic: "جميع أسهم الخزينة البالغ عددها 27,487,280 سهماً" |
| Buyback ended 9 Feb 2026 (`extra.oqep_treasury.buyback_ended`) | slide 2 bignum note | same disclosure | "The Company announced its share buyback programme on 23 July 2025, which concluded on 9 February 2026." |
| Final sale in the final quarter of 2026 (`extra.oqep_treasury.final_sale`) | slide 2 bignum note | same disclosure | "The final sale was completed during the final quarter of this year as confirmed by the Company' appointed broker." (letter dated 20 Dec 2026) |
| One year to dispose; Article 91 | slide 2 callout and note (the "91" is a WARN, below) | same disclosure | "in accordance with Article (91) of the Regulation for Public Joint Stock Companies issued by the Financial Services Authority (FSA), which stipulates that repurchased shares must be disposed of within one year from the completion of the share buyback programme." The post attributes this to the company ("the company says") |
| 5% to 7% a year (`extra.abrj_div_policy.growth_range`, `growth_range_ar`) | slide 3 bignum, caption (EN and AR), alt text | [Abraj dividend distribution policy](https://www.msx.om/msmdocs/images/newsdocs/ABRJ-21122026-24.pdf), posted on MSX 21 Dec 2026 09:04 (scanned PDF: read from the page images, page 2) | Section 2.5: "The Company intends to implement a progressive dividend with an annual increase between five (5) and seven (7) percent over the Policy duration." Arabic: "تتراوح بين خمسة بالمائة (5%) وسبعة بالمائة (7%)" |
| 2026 to 2028 (`extra.abrj_div_policy.years`, `years_ar`) | slide 3 headline (EN and AR), caption (EN and AR) | same policy, page 3 | Section 2.9: "This policy applies for the three (3) fiscal years ending on the 31st of December 2026, 2027, and 2028 with payout in the subsequent years and remains subject to revision, at the discretion of the Company's Board." |
| Board approved 17 Dec 2026 (`extra.abrj_div_policy.approved`) | slide 3 bignum note | same policy, page 1 | "approved the Dividend Distribution Policy at its meeting held on 17th December 2026" |
| Paid once a year; board proposes, AGM votes, board can revise | slide 3 bignum note and callout, caption | same policy | 2.3: "The Board shall submit its formal recommendation for dividend payment to the Shareholders for approval at the Shareholders' Annual General Meeting"; 2.4: shareholders "retain the exclusive authority to approve or reject the Board's dividend recommendation"; 2.7: "Dividends will be paid annually, subject to the recommendation of the Board of Directors and approval from the AGM"; 2.9: "remains subject to revision, at the discretion of the Company's Board" |
| Brent $90.5 (`extra.brent.value` 90.50) | slide 4 bignum, caption | Reuters, Helen Clark, Perth, 21 Dec 2026, via [Yahoo Finance](https://finance.yahoo.com/energy/articles/oil-prices-rise-supply-worries-012520817.html); same Reuters text on [Business Recorder](https://www.brecorder.com/news/40454580/oil-prices-rise-on-supply-worries-stoked-by-middle-east-attacks), 21 Dec 07:51 PKT | "Brent futures rose 48 cents, or 0.53%, to $90.50 a barrel by 0116 GMT." (05:16 Muscat). Cross-check: [The Nation (Thailand)](https://www.nationthailand.com/news/world/40074861), 21 Dec: Brent for February "rose 0.6% to US$90.57 a barrel" at 7.37am Singapore time |
| Up 0.53% (`extra.brent.change_pct`) | slide 4 bignum note | same Reuters report | "rose 48 cents, or 0.53%" |
| Reason: attacks on tankers and oil facilities | slide 4 bignum note | same Reuters report | "Oil prices rose in early trade on Monday on persistent concerns about attacks on oil and gas facilities and tankers by Iran and Yemen's Iran-aligned Houthis." |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 91 (Article 91) | slide 2 note | OQEP disclosure (above) | "Article (91) of the Regulation for Public Joint Stock Companies issued by the Financial Services Authority" |
| 112 | slide 4 list (typed because the renderer does not fill `{refs}` inside `list` items; stored as `extra.tenders.count`) | [Oman Observer, Qasim Al Maashani, 20 Dec 2026](https://www.omanobserver.om/article/1201425/business/oman-awards-ro-804-million-in-government-tenders); same figures in [Oman Observer, 20 Dec 2026](https://www.omanobserver.om/article/1201406/business/economy/oman-steps-up-oversight-of-government-projects) | "Oman has awarded 112 government tenders worth approximately RO 804 million so far this year" — "announced on Sunday, December 20, 2026, by Eng Badr bin Salem al Maamari, Chairman of the Projects, Tenders and Local Content Authority, at a media briefing" |
| OMR 804m ("about") | slide 4 list (typed, same reason; stored as `extra.tenders.value_m`) | same articles | "approximately RO 804 million" |
| 20 (in "20 and 21 Dec 2026") | caption source line | dates of the disclosures: OQEP and Oman Oil Marketing letters dated 20 Dec 2026, Abraj policy posted 21 Dec 2026 | see the MSX company news calendar, below |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| Three company disclosures since Sunday's close | slide 1 callout | MSX company news calendar (https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026, rendered 21 Dec ~09:12) and the company RSS in the snapshot: after Sunday's 15:00 close the only items are OQEP (treasury shares, posted 21 Dec 09:08), Oman Oil Marketing (CFO, 09:06) and Abraj (dividend policy, 09:04). The last item before them is a UOIF fund NAV, posted 20 Dec 12:51, before the close |
| No new circulars since the close | (not stated, checked) | https://www.msx.om/calendar-news.aspx?t=3&fr=12&to=12&ye=2026: latest is Decision 172/2026, 17 Dec 08:54 |
| Oman Oil Marketing named Issa Al Saadi CFO | slide 4 list | [OOMS disclosure](https://www.msx.om/msmdocs/images/newsdocs/OOMS-20122026-31.pdf), dated 20 Dec 2026: "has appointed Issa Nasser Al Saadi as Chief Financial Officer, effective from 17 December 2026, with the approval of the Oman Investment Authority" |
| Oman Oil Marketing's general meeting is tomorrow, 22 Dec | slide 4 list | https://fsa.gov.om/Home/AGMs?year=2026 (rendered 21 Dec 09:13): "OMAN OIL MARKETING SAOG, Ordinary General Meeting, 2026-12-22 16:00, Open, online". The only other entry is Hotels Management Co. International, AGM and EGM, 24 Dec 20:00 |
| No dividend record dates today | slides 1 and 4 | https://www.msx.om/dividends.aspx (rendered 21 Dec ~09:12): latest dated cut-off BACS 10 Dec 2026; next BWPC 24 Jan 2027 (page date; BWPC's disclosure gives record date 14 Jan 2027), PHPC "JAN 2027 **", OETI 1 Mar 2027. None on 21 Dec |
| No AGMs today | slides 1 and 4 | FSA AGM list (above): entries on 22 and 24 Dec only. MSX events calendar (https://www.msx.om/events-calendar.aspx) rendered with no events in its page text |
| OQEP "sold" the shares | slide 2 headline, caption | the disclosure says "disposal" and "The final sale was completed" |

## 14-day check

- OQ Exploration and Production: mentioned in passing on 12 Dec (Block 62 investment, week in review), 13 Dec (a mover) and 20 Dec (flat among the most traded). Treasury shares and buybacks have not been a topic in any post on `main` or an open post branch from 7 to 20 Dec.
- Abraj Energy Services was the company spotlight on 18 Dec (backlog and nine-month results; PR #15, not yet merged). Today's item is a new disclosure on a different topic, its first dividend distribution policy, posted this morning; it gets one slide as news, not another profile.
- Oman Oil Marketing's meeting has been listed as a calendar item since 12 Dec; the CFO appointment is new.
- Government tenders: not covered in the last 14 days.

## Not used

- A value for OQEP's share sale: the disclosure gives no sale price, so no OMR figure is shown.
- Abraj's previous dividend: not needed to explain the policy, and not opened in this run.
