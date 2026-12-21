# Fact check: 2026-12-21-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx), as of 21 Dec 2026, 03:00 PM, status Closed; "Daily Statistics 21-12-2026" published 15:29 (https://www.msx.om/rss.aspx?t=Daily). The snapshot was taken twice (15:47 and 16:05 Muscat) and market, indices, top lists and ticker were identical. The MSX 30 daily history feed is https://www.msx.om/trend-chart.aspx (`history.msx30`, ends 20 Dec).

Today is a trading day: Monday 21 Dec 2026 is not on https://www.msx.om/exchange-holidays.aspx (rendered in this run; the 2026 list ends with National Day Holiday, 25 Nov, 2 days), Market Watch shows a full session, and MSX published Daily Statistics for 21-12-2026. Tuesday 22 Dec is not on the list either ("Follow for Tuesday's open").

## Numbers from outside Market Watch's own fields (in `extra`, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Bank Muscat weight 10.22% (`extra.bkmb_weight.value` 10.224) | slide 2 stats, caption (EN and AR) | [MSX 30 components](https://www.msx.om/components.aspx), list dated 2026-12-21, rendered in this run | BKMB CompWt 10.2240, the largest of the 30 (next: OTEL 9.7860, BKSB 9.6580, OQEP 8.9880). Weights sum to 100.001 |
| 47.25% (`extra.top2_share.value` 47.2503) | slide 3 note, caption | Market Watch | (OTEL turnover 14,018,106.170 + BKMB turnover 13,558,988.203) / market turnover 58,363,900.438 x 100 |
| Official closes 1.332 / 0.413 / 0.457 / 0.179 / 0.232 (`extra.close.*`) | slide 3 table | Market Watch MarketTicker `ClosePrice`, and the "Close" field on https://www.msx.om/snapshot.aspx?s=OTEL (and BKMB, OQEP) rendered in this run | OTEL ClosePrice 1.332 (last trade 1.333, which is what `price_omr` holds, so the table uses the official close); BKMB 0.413; OQEP 0.457; BKSB 0.179; OQBI 0.232. Each change % matches the close against the previous close (OTEL 1.332 / 1.340 = -0.60%) |
| OMR 49.3m owed (`extra.rcci_settlement.total` 49,339,932; `total_ar`) | slide 6 bignum, caption (EN and AR), alt text | [Raysut Cement disclosure, 21 Dec 2026](https://www.msx.om/msmdocs/images/newsdocs/RCCI-20122026-17.pdf), posted on MSX 21 Dec 2026 09:11 | "bringing the total outstanding indebtedness, following the waiver of the related interest and penalties, to OMR 49,339,932. This amount is to be settled in three instalments extending until the end of 2031" |
| OMR 9.8m interest waived (`extra.rcci_settlement.waived` 9,754,795; `waived_ar`) | slide 6 bignum note, caption (EN and AR) | same PDF | "accrued interest amounting to OMR 9,754,795 has been waived" |
| OMR 15.0m, cheque dated 22 Dec 2026 (`p1`, `p1_when`) | slide 7 table | same PDF | "the Company delivered to Integrated Gas Company a cheque for OMR 15,000,000, dated 22 December 2026, representing the first instalment" (delivered Thursday 17 Dec 2026) |
| OMR 23.8m during 2027 (`p2`, `p2_when`) | slide 7 table | same PDF | "The second instalment, amounting to OMR 23,800,000, will be paid during 2027, no later than 31 December 2027" |
| OMR 10.5m on 31 Dec 2031 (`p3`, `p3_when`) | slide 7 table | same PDF | "the third instalment, amounting to OMR 10,539,932, will be paid on 31 December 2031". Check: 15,000,000 + 23,800,000 + 10,539,932 = 49,339,932 |
| Share capital doubled to OMR 40.0m (`capital_to`, `capital_to_ar`; `capital_from` 20m) | slide 7 callout (EN and AR) | same PDF; RCCI snapshot page shows paid-up capital 40,000,000 | "the successful increase in the Company's share capital from OMR 20 million to OMR 40 million" |
| "Still studying other ways to fund itself" | slide 7 callout | same PDF | "the Board of Directors ... continues to evaluate various appropriate financing options and instruments aimed at supporting the Company's ability to meet its financial obligations" |
| "Part of a financial restructuring" | slide 7 callout | same PDF | "This settlement represents a strategic milestone in the Company's financial restructuring process" |

## Typed numbers (WARN lines from check_post.py)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| OMR 5,000 | slide 5 note | `config.json` `thin_trade_omr` (house rule 5) | 5000. Turnover today: BMPB OMR 920.00, MGMC OMR 418.70, OCHL OMR 45.00, OMCB OMR 538.61 (all under 5,000); RCCI OMR 157,105.92, AMII OMR 6,109.02 (above) |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| "Ends a two-day fall" | slide 1 headline, caption (EN and AR) | `history.msx30` and Market Watch | 16 Dec 7,461.379; 17 Dec 7,439.114 (down); 20 Dec 7,403.589 (down); today 7,418.468 (+0.20%) |
| Bank Muscat "did most of the lifting" / "counted for more than any other move" / "carried mostly by one big bank" | slides 1 and 2, caption, alt text | MSX 30 components (weights and % change, 21 Dec) | My estimate, not printed as a number: weight x change gives BKMB about +0.176 percentage points out of a net of about +0.207 for all 30 members (index: +0.20%). Next biggest single effects: ASCO +0.084, OQBI +0.068, OTEL -0.059. Without BKMB the members net to about +0.03 |
| "MSX 30 gives bigger companies more weight" | slide 2 text | MSX 30 components page | The page lists each member's total market cap, an adjusted market cap (`AdjCap`) and its weight; the larger members carry the larger weights (my reading of the table; the post says only "bigger companies") |
| Inside MSX 30: 9 rose, 9 fell | slide 2 callout, caption | Market Watch indices row MSX30 (`indices.MSX30`) | up 9, down 9, unchanged 10; components page agrees (9 up, 9 down) |
| Sector indices: Industry fell most, Shariah index fell, Services and Financial edged up | slide 4 | Market Watch indices | BKINV +0.10%, INDSI -0.35%, SINSI +0.12%, MSXSI -0.22% |
| Raysut Cement is the top gainer | caption | Market Watch top gainers | RCCI +2.41% is `top.gainers[0]`; official close 0.170 vs previous close 0.166 (its last trade was 0.169) |
| Two of the six biggest moves are bonds | slide 5 note | https://www.msx.om/snapshot.aspx?s=BMPB and ?s=OMCB (rendered in this run) | both listed under "Bonds Market": Bank Muscat perpetual Tier 1 bonds and Ominvest mandatory convertible bonds 2024 |
| No disclosure explains the moves | slide 5 note, slide 6 callout, caption | MSX news tabs (https://www.msx.om/snapshot.aspx?s=SYMBOL) and the company news calendar (https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026), rendered in this run | BMPB and OMCB: no news since July 2026 or none at all; MGMC latest 8 Nov; OCHL latest 4 Nov; AMII latest 8 Dec (MSX discussion session link). RCCI posted the settlement disclosure at 09:11; it says nothing about the share price. Today's other company news: NMWI board secretary, OQEP treasury shares, OOMS CFO, ABRJ dividend policy, fund NAVs |
| "Disclosed this morning" | caption | MSX company news calendar | RCCI item posted Dec 21, 2026 09:11 AM |
| No disclosure today from Bank Muscat | (not stated, checked) | https://www.msx.om/snapshot.aspx?s=BKMB | latest news item 6 Dec 2026 (closure of the Kuwait branch); so the post gives no reason for its rise |

## 14-day check

- Bank Muscat: listed among the most traded on 15, 17 and 20 Dec, never featured. Today it is the main index driver.
- Index weighting: the 14 Dec before-the-bell (published) said in one line that bigger companies weigh more. Today's post uses it only to explain Bank Muscat's effect and names the actual weight; the lesson of the post is reading a disclosure next to a price move.
- Raysut Cement: appeared in 12 and 13 Dec drafts (WHR project), which were closed without publishing. Today's settlement disclosure is new news about a top mover.
- Breadth was the lesson on 20 Dec; here it is only one line of context.

## Data note (not published)

Market Watch's `price_omr` is the last traded price. Today it differs from the official close for AACT, EDO2, MBS3, NS26, OFCI, OMIF, OMVS, OTEL, RCCI and SIB1. Only OTEL's price appears in this post, and the table shows the official close (1.332).
