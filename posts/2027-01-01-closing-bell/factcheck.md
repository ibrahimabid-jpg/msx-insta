# Fact check: 2027-01-01-closing-bell

Friday 1 Jan 2027 (Muscat), so the closing-bell slot runs its weekend version: a company spotlight on Ooredoo Oman (ORDS, legal name Omani Qatari Telecommunication Company SAOG). No earlier post names Ooredoo or ORDS (checked post.json on main and every `post/*` branch, 12 Dec 2026 to 1 Jan 2027). Spotlights in the last 30 days: Oman Cables, Abraj, NBO, Sembcorp Salalah, Galfar. The latest MSX session is Thursday 31 Dec 2026 (`market.as_of_date`); Daily Statistics for 31-12-2026 is published.

Results numbers sit in `snapshot.json` under `extra` and are used through refs. They come from MSX's financial report archive for ORDS:

- Q3 2026, unaudited, **consolidated (group)**, RO thousands, approved by the board on 20 Oct 2026: https://www.msx.om/MSMDOCS/FinancialReports/ORDS_2026_Q3%20(Un-Audited)_e.zip (board approval also in https://www.msx.om/msmdocs/images/newsdocs/ORDS-20102026-5.pdf)
- Full year 2025, audited, approved 8 Feb 2026: https://www.msx.om/MSMDOCS/FinancialReports/ORDS_2025_Yearly%20(Audited)_e.zip

Percentage changes are computed from the statements in RO thousands, so net profit shows +99.48% (12,749 / 6,391). The company's own release rounds to millions first and shows 98.4% (12.7 / 6.4); the post does not quote that figure.

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Revenue OMR 181.8m / 183.7m, +1.03% | slides 1, 3; caption; alt text | 3_ORDS_IncomeStatement, consolidated, 01/01-30/09 | 181,792 / 183,668; +1.032% |
| Staff costs OMR 26.3m / 20.8m, -20.91% | slides 1, 3; caption | same, "Employee benefits expense" | 26,296 / 20,798; -20.908% |
| Depreciation and amortisation OMR 48.3m / 45.4m, -5.95% | slide 3 | same, "Depreciation, depletion and amortisation" | 48,310 / 45,434; -5.953% |
| Operating profit OMR 11.8m / 18.9m, +59.84% | slide 3 | same, "Profit (loss) from operating activities" | 11,836 / 18,919; +59.843% |
| Net profit OMR 6.4m / 12.7m, +99.48% | slides 1, 3; caption (EN and AR); alt text | same, "Profit (loss) for period" | 6,391 / 12,749; +99.484% |
| Effects on operating profit, OMR m: +5.5 staff, +2.9 D&A, +1.9 revenue, -2.6 network and other, -0.6 royalty; 7.1 in all | slide 4 | computed from the income statement | 26,296-20,798 = 5,498; 48,310-45,434 = 2,876; 183,668-181,792 = 1,876; 80,220-82,781 = -2,561 (service expenses, "Operation and maintenance expenses"); 15,268-15,849 = -581 (royalty); other income 113-138 = -25; total 7,083 = 18,919-11,836 |
| Royalty goes to the government | slide 4 label | 6_ORDS_Notes, note 9.1 | "royalty is payable to the Government of the Sultanate of Oman based on 10% ..." |
| Price OMR 0.345, 31 Dec | slide 1 | https://www.msx.om/snapshot.aspx?s=ORDS ("Close 0.345", "Prev Close 0.345", 0.00%); snapshot.aspx/SnapLast4years: 2026 price 0.345 | 0.345. Note: the Market Watch ticker in the snapshot (`ticker.ORDS.price_omr`) holds the last trade, 0.343 (an odd lot of 3,450 shares at 14:55), not the close, so the post uses `extra.ords_close` |
| 31 (Arabic stat label "31 ديسمبر") | slide 1 (typed-number warning) | `market.as_of_date` | 2026-12-31 |
| Mobile licence from 2005 | slide 2 (list item) | 6_ORDS_Notes, note 1 | "In accordance with Royal Decree 17/2005, effective 19 February 2005, the Company was granted a licence to provide mobile telecommunication services" |
| Listed on MSX since 2010 | slide 2 (list item) | https://www.msx.om/snapshot.aspx?s=ORDS | "Listed Date Sep 30, 2010" |
| Part of Qatar's Ooredoo group; ultimate controlling party Qatar Investment Authority | slide 2 | 6_ORDS_Notes, note 1 | "The ultimate parent of the Company is Ooredoo Q.P.S.C. ... The ultimate controlling party of the Group is Qatar Investment Authority" |
| About 2.8 million mobile customers | slide 2 (typed-number warning) | 1_ORDS_CompanyReport (Q3 2026) | postpaid 973,965 + prepaid 1,829,928 = 2,803,893 at 30 Sep 2026 |
| 162,551 fixed-line customers | slide 2 (typed-number warning) | 1_ORDS_CompanyReport (Q3 2026) | "the fixed service customer base increased by 5% to 162,551 customers" |
| Legal name Omani Qatari Telecommunication Company SAOG | slide 2 callout | 6_ORDS_Notes, note 1; statements header | as stated |
| Restructuring disclosed Dec 2025, roles below senior leadership | slide 5; caption | https://www.msx.om/msmdocs/images/newsdocs/ORDS-16122025-34.pdf (scanned; read as image), dated 16 Dec 2025 | board decision of 12 Nov 2025 "for an organizational restructuring related to non-senior leadership roles"; Arabic: "هيكلة الوظائف غير التنفيذية العليا" |
| Restructuring cost about OMR 16m, recorded in 2025 | slide 5; caption (EN and AR) | FY2025 audited 6_ORDS_Notes, note 6.2 | "The Group recognised RO 16 million relating to this programme in the employee salaries and associated costs". (The Dec 2025 disclosure estimated approximately OMR 15 million; the post uses the booked figure) |
| Expected savings about OMR 8m a year from 2026 | slide 5; caption | ORDS-16122025-34.pdf | "expected to deliver positive annual financial benefits of approximately OMR 8 million in 2026 and the years ahead" |
| "this year's lower operating costs reflect its cost-cutting" | slide 5 | 1_ORDS_CompanyReport (Q3 2026) | "The decrease is mainly driven by lower OPEX reflecting continued cost optimization initiatives" |
| 2025 full-year net profit OMR 0.9m, hit by the restructuring | slide 6 (typed-number warning '0.9'); caption (EN and AR) | FY2025 3_ORDS_IncomeStatement, consolidated; 1_ORDS_CompanyReport | 909 (RO 000); "Net profit for the year 2025 decreased by 92.32% to OMR 0.91 million ... impacted by one off cost related to organizational restructuring. This is partially offset by service fees waiver." |
| Preliminary full-year figures on 14 Jan last year | slide 6 | MSX company news for ORDS (https://www.msx.om/company-news.aspx?s=ORDS&y=&f=&t=&i=all) and https://www.msx.om/msmdocs/images/newsdocs/ORDS-14012026-46.pdf | "Jan 14, 2026 03:24 PM Initial Unaudited Preliminary Financials for the Year ended on 31 Dec 2025" |
| Service fee waived for 2025 only, about OMR 7.1m | slide 6 (typed-number warning '7.1') | https://www.msx.om/msmdocs/images/newsdocs/ORDS-05012026-18.pdf; FY2025 notes, note 27 | "a one-off waiver of the service fees by Ooredoo Group ... for the financial year 2025. The amount waived is approximately OMR 7.1 million" |
| Service fee charged in 2026: OMR 5.4m to September | slide 6 (typed-number warning '5.4') | Q3 2026 6_ORDS_Notes, related party transactions, nine months to 30 Sep 2026 | "Service fee 5,418" (RO 000) |
| Postpaid customers grew 10% in a year | slide 6 (typed-number warning '10%') | 1_ORDS_CompanyReport (Q3 2026) | "the mobile postpaid customer base grew by 10% year-on-year to 973,965 customers" (company's own rounded figure, attributed with "the company says") |
| Prepaid 1,829,928 from 1,961,667 | slide 6 (typed-number warnings) | 1_ORDS_CompanyReport (Q3 2026) | "Mobile prepaid customers totaled 1,829,928, compared to 1,961,667 a year earlier" |
| Dividend 11.53 baisa a share for 2025, same as for 2024 | slide 6 callout (ref `extra.ords_div_fy25_baisa`) | FY2025 1_ORDS_CompanyReport; Q3 2026 notes, note 14; snapshot.aspx/SnapDividends | "dividend distribution of 11.53 Baisas per share for the year 2025 (2024: 11.53 Baisas)"; paid in March 2026 after the AGM of 15 Mar 2026 |
| Dividends can come from profits kept from earlier years | slide 6 callout | ORDS-16122025-34.pdf; FY2025 balance sheet | "The Company has strong retained earnings, ensuring the company's ability to continue its dividends payments"; retained earnings 167,638 (RO 000) at 31 Dec 2025 against a 2025 dividend of about OMR 7.5m and profit of 909 |
| Unaudited group figures, approved by the board on 20 Oct 2026 | slide 3 note | statements footer; ORDS-20102026-5.pdf | "INTERIM CONDENSED FINANCIAL STATEMENTS WERE APPROVED BY THE BOARD OF DIRECTORS ON 20 Oct 2026" |
| 1 Jan 2027 (source line); 30 Sep 2026 (period end) | caption; footer | post date; statement period | — |

Comparability checks (not stated in the post):

- The OMR 7.1m service-fee waiver was booked after September 2025: the nine-month related-party note shows the fee charged in both periods (5,320 in 2025, 5,418 in 2026), so the nine-month comparison is not flattered by it.
- The OMR 16m restructuring cost fell in Q4 2025 (board decision 12 Nov 2025): full-year 2025 employee costs were 49,950 against 26,296 for the first nine months. So the nine-month 2025 figures do not include it either.
- The 2025 nine-month cash-flow column in the Q3 2026 filing has sign errors (investing shown as +42,690, cash up 85,220 while the balance sheet shows 3,769); no cash-flow figures are used.
- The post says the company links lower operating costs to its cost-cutting; it does not claim the restructuring alone explains the staff-cost fall.

Not used: EBITDA (OMR 86.7m in the CEO's comment could not be rebuilt from the statements), the company's rounded percentages (98.4%, 57.1%), market value and any valuation ratio.
