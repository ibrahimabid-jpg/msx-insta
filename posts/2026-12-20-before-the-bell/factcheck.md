# Fact check: 2026-12-20-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (as of 17 Dec 2026, 03:00 PM, status Closed; "Daily Statistics 17-12-2026" published 17 Dec 15:34) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). Snapshot fetched 20 Dec 2026 09:11 Muscat.

Today is a trading day: Sunday 20 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered in this run; the 2026 list ends with National Day Holiday, 25 Nov, 2 days). The last close is Thursday 17 Dec, so the post covers that close (`--expect-date 2026-12-17`).

| Number | Where | Source |
| --- | --- | --- |
| 7,439.114 (`market.msx30`) | slide 1 bignum, caption, alt text | snapshot, close of 17 Dec |
| -0.30% (`market.change_pct`) | slide 1 stats | snapshot |
| +2.09% (`periods.week.change_pct` 2.0862) | slide 1 stats, caption | snapshot: 10 Dec close 7,287.093 to 17 Dec close 7,439.114 |
| +3.73% (`periods.month.change_pct` 3.7256) | slide 1 stats | snapshot: 30 Nov close 7,171.92 to 17 Dec close 7,439.114 |

## Numbers from outside the MSX snapshot (in `extra`, referenced where the renderer allows)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 4.82 baiza a share (`extra.bwpc_div.baiza`, kept as the string "4.82" because `num1` would round it to 4.8) | slide 2 bignum, caption (EN and AR), alt text | [Barka Water and Power disclosure](https://www.msx.om/msmdocs/images/newsdocs/BWPC-19122026-53.pdf), dated 17 Dec 2026, posted on MSX 20 Dec 2026 09:10 | "The Board has approved distribution of an interim cash dividend of Baiza 4.82 (Baizas four & 82/100 only) per share"; Arabic: "توزيع أرباح نقدية مرحلية بمقدار 4.82 بيسة" |
| Record date 14 Jan 2027 (`extra.bwpc_div.record_date`, `record_date_ar`) | slide 2 stats, slide 3 list (typed), caption (EN and AR) | same disclosure | "to the shareholders who will be registered in the Company's shareholders register on 14 January 2027 (the Record Date)" |
| Payments start 24 Jan 2027 (`extra.bwpc_div.pay_from`, `pay_from_ar`) | slide 2 stats, slide 3 list (typed), caption (EN and AR) | same disclosure | "The start date for transferring dividends will be 24 January 2027." |
| Board approval 16 Dec | slide 2 bignum note (typed date) | same disclosure | "the meeting of the Board of Directors ('Board') held on 16 December 2026" |
| AGM authority 12 Mar 2026 | slide 2 note (typed date) | same disclosure | "in accordance with the authorisation given by the company shareholders at the AGM held on 12th March 2026" |
| Brent $90.0 (`extra.brent.value` 90.01) | slide 4 bignum, caption | [Reuters via Euronext Live](https://live.euronext.com/en/financial-news/oil-set-weekly-gain-middle-east-tanker-attacks), Shadia Nasralla, London, 18 Dec 2026 | "Brent futures settled at $90.01 a barrel, up 36 cents, or 0.4%" (February contract). Same settle on [EnergyNow, 18 Dec](https://energynow.com/2026/12/oil-prices-rebound-more-than-5-this-week-as-middle-east-tanker-attacks-renew-supply-concerns-wti-closes-at-81-25-brent-at-90-01/): "Brent crude closed Friday at US$90.01 per barrel" |
| Up 6.18% last week (`extra.brent.week_change_pct`) | slide 4 bignum note | EnergyNow (above) | "The international benchmark gained US$5.24, or 6.18%, for the week." Reuters: "Brent was set for a weekly gain of over 6%". Cross-check: 11 Dec settle $84.77 (FinanceFeeds, 12 Dec); 90.01 / 84.77 - 1 = 6.18% |
| Reason: attacks on tankers in the Middle East | slide 4 bignum note | Reuters (above) | "following escalating attacks by Iran on tankers in the Middle East" |
| 15 Nov 2026, T+2, two business days (`extra.t2.effective`, `effective_ar`) | slide 3 list (typed date), caption (EN and AR) | [Times of Oman, by ONA, 18 Nov 2026](https://timesofoman.com/article/179323-muscat-clearing-and-depository-begins-implementing-new-t2-settlement-cycle); [Oman Observer, 30 Nov 2026](https://www.omanobserver.om/article/1200450/business/mcd-introduces-t2-settlement-cycle-in-oman) | ONA: "announced the successful implementation of the new settlement cycle (T+2) in the Omani capital market, effective 15 November 2026", "instead of three business days under the previous cycle (T+3)". Observer: "The T+2 system, which took effect on November 15, 2026" |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 1,000 baiza = OMR 1 (the "1,000" and "1" warnings) | slide 2 bignum note | Currency definition, not market data: the Omani rial is divided into 1,000 baisa (no page opened for it in this run) | 1 OMR = 1,000 baiza |
| 44.40% | slide 4 list (typed because the renderer does not fill `{refs}` inside `list` items; value also stored as `extra.fsa_funds.change_pct` 44.4) | [Times of Oman, Times News Service, Saturday 19 Dec 2026 14:58](https://timesofoman.com/article/180552-omans-investment-fund-capital-surges-444-to-omr-151-billion), citing Financial Services Authority data | investment fund capital "rose by 44.4 percent year-on-year to OMR 1.51 billion" at the end of Q3 2026 |
| OMR 1.51bn | slide 4 list (typed, same reason; stored as `extra.fsa_funds.capital_bn`) | same article | "OMR 1.51 billion". Breakdown: investment funds "capital rising by 52.8 percent to OMR 1.29 billion"; REITs up 9.5% to OMR 223.3 million (1.29bn + 0.2233bn = 1.51bn, so "REITs included" is right) |
| 22 Dec (Oman Oil Marketing AGM, Tuesday) | slide 4 list | https://fsa.gov.om/Home/AGMs?year=2026 (rendered 20 Dec 09:13) | "OMAN OIL MARKETING SAOG, Ordinary General Meeting, 2026-12-22 16:00, Open, online" (the only entry) |

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| "Only one company posted news over the weekend, apart from fund prices" | caption, slide 1 headline ("a quiet weekend") | MSX company news calendar for December (https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026, rendered 09:13) and the company RSS (re-checked 09:26): since Thursday's 15:00 close the only non-NAV item is BWPC's board resolution (posted 20 Dec 09:10). Everything else is daily/weekly fund NAV notices (20 Dec 08:24–08:33). Oman Reinsurance's rating notice was posted 17 Dec 13:21, before the close, and was covered on 19 Dec. |
| No new circulars since the close | (not stated, checked) | https://www.msx.om/calendar-news.aspx?t=3&fr=12&to=12&ye=2026: latest is Decision 172/2026, 17 Dec 08:54 |
| No dividend record (cut-off) dates today | slides 1 and 4, caption | https://www.msx.om/dividends.aspx (rendered 09:13): latest dated cut-off BACS 10 Dec 2026; next dated OETI 1 Mar 2027; BWPC and PHPC "JAN 2027 **" (expected). None on 20 Dec |
| No general meetings today | slides 1 and 4, caption | FSA AGM list (above): only entry is 22 Dec. MSX events calendar (https://www.msx.om/events-calendar.aspx) rendered with no events in its page text |
| Record date = shareholders on the register that day get the dividend | slide 3 | BWPC disclosure wording: "shareholders who will be registered in the Company's shareholders register on 14 January 2027 (the Record Date)" |
| A purchase on the record date itself settles too late | slide 3 callout, caption | follows from T+2 (above): a trade on day T settles two business days later, after the record date |
| Oil futures do not trade over the weekend, so Friday's settle is the latest price | slide 4 label "Friday's settle", caption "settled Friday" | Reuters settle dated Friday 18 Dec; no later price exists before the Sunday-evening reopen |

## Not used

- BWPC share price: the snapshot's `ticker.BWPC.price_omr` is 0.16, while the MSX ticker strip shows 0.158, so the ticker value looks rounded to 2 decimals. No dividend yield is shown.
- Oman Observer's "Oman inflation hits 2.5% in November": the article could not be opened in this run, so its date and figures are unverified. Left out.

## 14-day check

Barka Water and Power, record dates, T+2 settlement and the FSA fund-capital figures do not appear as a featured topic in any post on `main` or on an open post branch from 6 to 20 Dec. (Power companies were mentioned as a group among gainers on 15 Dec; Oman Oil Marketing's AGM was listed on 17 and 19 Dec as a calendar item and appears here again only as today's calendar.)
