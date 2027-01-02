# Fact check: 2027-01-02-closing-bell

Saturday 2 Jan 2027 (Muscat), so the closing-bell slot runs its weekend version: a company spotlight on Renaissance Services (RNSS). No earlier post names Renaissance or RNSS (checked post.json on main and every `post/*` branch, 10 Dec 2026 to 2 Jan 2027). Spotlights in the last 30 days: Oman Cables, Abraj, NBO, Sembcorp Salalah, Galfar, Ooredoo. The latest MSX session is Thursday 31 Dec 2026 (`market.as_of_date`); Daily Statistics for 31-12-2026 is published.

Results numbers sit in `snapshot.json` under `extra` and are used through refs. They come from MSX's financial report archive for RNSS:

- Q3 2026, unaudited, **consolidated (group)**, RO thousands, approved by the board on 2 Nov 2026: https://www.msx.om/MSMDOCS/FinancialReports/RNSS_2026_Q3%20(Un-Audited)_e.zip (board approval also in https://www.msx.om/msmdocs/images/newsdocs/RNSS-02112026-44.pdf)
- Full year 2025, audited, approved 19 Feb 2026: https://www.msx.om/MSMDOCS/FinancialReports/RNSS_2025_Yearly%20(Audited)_e.zip

Percentage changes are computed from the statements in RO thousands. The chairman's table in the Q3 company report shows "Revenue 83.11 / 83.49" (RO m); that figure adds other income to revenue (81,985 + 1,128 = 83,113; 83,006 + 485 = 83,491). The post uses the income statement's revenue line.

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Revenue OMR 83.0m / 82.0m, -1.23% | slides 1, 3; caption (EN and AR); alt text | 3_RNSS_IncomeStatement, consolidated, 01/01-30/09 | 83,006 / 81,985; -1.230% |
| Food and consumables OMR 24.0m / 26.4m, +9.75% | slides 1, 3; caption (EN and AR) | same, "Cost of material consumed" | 24,040 / 26,385; +9.755%. Label: FY2025 audited 6_RNSS_Notes, note 20 gives "Cost of food and consumables 31,379", the same figure as the FY2025 income statement's "Cost of material consumed 31,379" |
| Gross profit OMR 11.7m / 7.8m, -32.87% ("fell by a third") | slides 1, 3; caption (EN and AR); alt text | same, "Gross profit" | 11,676 / 7,838; -32.871% |
| Gross margin 14.07% / 9.56% | slide 3 | computed | 11,676 / 83,006 = 14.066%; 7,838 / 81,985 = 9.560% |
| Net profit, whole group OMR 4.0m / 1.8m, -54.53% | slides 3, 5; caption | same, "Profit (loss) for period" | 3,985 / 1,812; -54.529% |
| Shareholders' share OMR 5.1m / 3.3m, -36.66% | slides 3, 5; caption | same, "Profit (loss), attributable to owners of parent" | 5,147 / 3,260; -36.662% |
| Partners' share -OMR 1.2m / -OMR 1.4m | slide 5; caption ("took OMR 1.4m of losses") | same, "Profit (loss), attributable to non-controlling interests" | (1,162) / (1,448) |
| Effects on gross profit, OMR m: -2.3 food and consumables, -1.0 revenue, -0.5 staff; other direct costs about flat | slide 4 | computed from the "Analysis of income and expense" | 26,385-24,040 = 2,345; 81,985-83,006 = -1,021; 31,401-30,888 = 513 (employee benefit expense in cost of sales); other: service +149, fuel -20, D&A -168, right-of-use -2 = net -41, so +0.04 to gross profit; total -3,838 = 7,838-11,676 |
| Price OMR 0.305, 31 Dec | slide 1 (ref `ticker.RNSS.price_omr`); caption source line | https://www.msx.om/snapshot.aspx?s=RNSS ("Close 0.305", "Last Trade Price 0.305", "Prev Close 0.306") | 0.305, matches the snapshot ticker |
| 31 (Arabic stat label "31 ديسمبر") | slide 1 (typed-number warning) | `market.as_of_date` | 2026-12-31 |
| Catering, cleaning, site upkeep; housing for contractors' workers in Duqm and the oilfields | slide 2 | Q3 6_RNSS_Notes, note 1 ("accommodation solutions, facilities management, ... contract catering, operations and maintenance"); FY2025 1_RNSS_CompanyReport ("Renaissance Village Duqm", "Permanent Accommodation for Contractors (PACs) portfolio within the oil and gas sector") | as stated |
| Long-standing clients in oil and gas and in health; works in Oman and the UAE | slide 2 | Q3 1_RNSS_CompanyReport | "contracts with longstanding clients in the oil and gas and health sectors"; "its workforce across Oman and the UAE" |
| Over 2,680 Omanis | slide 2 (typed-number warning) | Q3 1_RNSS_CompanyReport | "With over 2,680 Omani employees" (MSX's company page shows an older 2,350; the post uses the company's latest report) |
| Socat, catering and facilities firm in Oman for four decades, bought for OMR 1.356m | slide 2 (typed-number warning '1.356'); caption | https://www.msx.om/msmdocs/images/newsdocs/RNSS-12012026-0.pdf | "acquisition of 100% shares of Socat LLC at RO 1.356 mn"; "a leading provider of catering and facilities management services in Oman for the past four decades" |
| Socat joined on 1 Apr 2026 | slides 2, 4; caption ("in April") | https://www.msx.om/msmdocs/images/newsdocs/RNSS-31032026-19.pdf; Q3 notes, note 8 | "completed the acquisition of 100% ... with effect from April 1, 2026"; "The Group obtained control of SOCAT LLC (SOCAT) on 1 April 2026" |
| A big PDO contract ended on 30 Sep 2025 | slide 4 note | FY2025 1_RNSS_CompanyReport | "The loss of the PDO Soft FM contract, which concluded on September 30, 2025, affected revenue and earnings in the final quarter of the year" |
| Food prices in Oman up 8.4% in the year to September, "the company says" | slide 4 callout (EN and AR); caption | Q3 1_RNSS_CompanyReport | "Headline inflation year-on-year is 3.2% to September 2026. However, within that, food price inflation is 8.4% (source: NCSI - Oman)". Attributed to the company, which cites NCSI |
| Fixed-price contracts limit how much it can pass on | slide 4 callout; caption | Q3 1_RNSS_CompanyReport, Outlook | "the scope to pass cost increases on to clients under long-term fixed-price contracts is limited" |
| 54.8% of its Duqm contractor-housing business | slide 5 | Q3 6_RNSS_Notes, note 8; FY2025 6_RNSS_Notes, note 9 | "Renaissance Duqm Holding SAOC (RDH) 54.8%"; subsidiary of RDH: "Renaissance Duqm Accommodation Company SAOC ... 100% ... Build, own and operate permanent accommodation for contractors" |
| Preliminary full-year figures on 14 Jan last year | slide 6 | https://www.msx.om/company-news.aspx?s=RNSS&y=&f=&t=&i=all and https://www.msx.om/msmdocs/images/newsdocs/RNSS-14012026-17.pdf | "Jan 14, 2026 08:56 AM Initial Unaudited Preliminary Financials for the Year ended on 31 Dec 2025" |
| 2025 shareholders' share of profit OMR 6.5m | slide 6 (typed-number warning '6.5') | FY2025 3_RNSS_IncomeStatement, consolidated | "attributable to owners of parent 6,539" (RO 000) |
| Higher costs take time to be built into prices as contracts are retendered | slide 6 | Q3 1_RNSS_CompanyReport | "It will take some time for these cost increases to be absorbed in repricing of cyclical contract tenders" |
| Duqm occupancy rising July to September, still below what it expected at the start of 2026 | slide 6 | Q3 1_RNSS_CompanyReport | "Occupancy at both the Permanent Accommodation for Contractors (PACs) and Renaissance Village Duqm climbed in Q3"; "occupancy at Renaissance Village Duqm remains below the levels initially anticipated at the start of the year, it continues to rise steadily" |
| Dividend for 2025: 30 baisa a share, 20 ordinary plus 10 special | slide 6 callout (refs) | https://www.msx.om/msmdocs/images/newsdocs/RNSS-29032026-25.pdf; FY2025 1_RNSS_CompanyReport | AGM of 29 Mar 2026: "cash dividend distribution at the rate of 30bz per share"; board: "maintaining the dividend at 20bz per share and ... an additional special dividend of 10bz per share" |
| Dividend policy adopted in March, prefers a stable ordinary dividend | slide 6 callout | https://www.msx.om/msmdocs/images/newsdocs/RNSS-30032026-53.pdf | "Created on March 29, 2026"; ordinary dividend that is "Stable and predictable, with a preference for maintaining or progressively increasing dividends over time" |
| Unaudited group figures, approved by the board on 2 Nov 2026 | slide 3 note | statements footer; RNSS-02112026-44.pdf | "INTERIM CONDENSED FINANCIAL STATEMENTS WERE APPROVED BY THE BOARD OF DIRECTORS ON 02 Nov 2026" |
| 2 Jan 2027 (source line); 30 Sep 2026 (period end) | caption; footer | post date; statement period | — |

Comparability checks (not stated in the post, beyond the mix note on slide 4):

- The 2026 nine months include Socat from 1 April 2026; the 2025 nine months include the PDO Soft FM contract, which ended 30 Sep 2025. So part of the rise in food and consumables may come from the change in business mix, not only from prices. Slide 4 says "The mix changed too", and the post attributes the inflation figure to the company rather than claiming it explains the whole rise.
- The filings do not say which partly owned subsidiary produced the non-controlling interests' loss. The post says only that some subsidiaries have other owners and gives Renaissance Duqm Holding (54.8%) as an example of the structure, not as the cause. Other partly owned subsidiaries: Renaissance Sager Environment Solutions (51%) and Mekdam Tech Renaissance JV (50%).
- July to September alone, revenue rose (29,437 against 27,986) while gross profit fell (3,313 against 4,418); not used.

Not used: EBITDA (chairman's table, not in the statements), the chairman's "revenue" figure that includes other income, borrowings, any valuation ratio or dividend yield.
