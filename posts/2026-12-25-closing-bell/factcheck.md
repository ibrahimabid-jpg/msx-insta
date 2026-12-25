# Fact check: 2026-12-25-closing-bell

Friday, so the closing-bell slot runs its weekend version: a company spotlight on Sembcorp Salalah Power & Water (SSPW). No earlier post names Sembcorp Salalah or SSPW (checked captions, alt text, post.json and fact checks on main and every `post/*` branch, 10 to 25 Dec 2026). The latest MSX close is Thursday 24 Dec 2026 (`market.as_of_date`), used for the share price.

Results numbers sit in `snapshot.json` under `extra` and are used through refs. They come from MSX's financial report archive for SSPW, Q3 2026 unaudited, standalone, in OMR (actuals), uploaded 21 Oct 2026 and approved by the board on 21 Oct 2026:
https://www.msx.om/MSMDOCS/FinancialReports/SSPW_2026_Q3%20(Un-Audited)_e.zip (listed via https://www.msx.om/financial-reports.aspx, UploadDate "Oct 21, 2026").

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Net profit Jan to Sep 2026 / 2025: OMR 16.6m / 17.1m, -2.85% | slides 1, 3, 4; caption; alt text | 3_SSPW_IncomeStatement, 01/01-30/09; preliminary results disclosure, 11 Oct 2026 (https://www.msx.om/msmdocs/images/newsdocs/SSPW-11102026-39.pdf, body on https://www.msx.om/snapshot.aspx?s=SSPW news) | 16,567,588 / 17,054,293 = -2.854%; disclosure "(2.85)%" |
| Dividend 16 baisa (OMR 0.016) a share, Nov 2026 | slide 1; caption; alt text | https://www.msx.om/msmdocs/images/newsdocs/SSPW-21102026-45.pdf (board resolution, 21 Oct 2026); https://www.msx.om/snapshot.aspx?s=SSPW dividends | "cash dividend of 16 baizas per share ... registered ... on 1 November 2026"; MSX dividends: 2026 Cash 16, cut-off Nov 01, 2026 |
| Dividend 8 baisa (OMR 0.008) a share, Nov 2025 | slide 1; caption | https://www.msx.om/msmdocs/images/newsdocs/SSPW-27102025-48.pdf (board resolution, 27 Oct 2025, scanned; read as image); MSX dividends | "cash dividend of 8 baizas per share ... registered ... on 2 November 2025"; MSX dividends: 2025 Cash 8, cut-off Nov 02, 2025 (the only 2025 entry; 2026 also has only the one entry) |
| "doubled" | slide 1 headline; caption | the two dividends above | 16 / 8 = 2.0. The 9-month equity statements show no dividend declared Jan to Sep in either year |
| Share price OMR 0.256 | slides 1, 2 | `ticker.SSPW.price_omr` (MSX Market Watch, 24 Dec 2026); SSPW page shows Close 0.256 | 0.256 |
| 24 (24 Dec close) | slide 1, Arabic stat label (typed-number warning) | `market.as_of_date` | 2026-12-24 |
| 954,571,950 shares in issue | slide 2 | https://www.msx.om/snapshot.aspx?s=SSPW ("Issued Shares"); 2_SSPW_BalanceSheet "Number of outstanding shares"; notes, note 14 | 954,571,950 |
| Market value about OMR 244.4m | slide 2 | computed: 0.256 x 954,571,950 | 244,370,419 |
| 40.00% / 13.14% / 46.86% ownership | slide 2 (typed in a list item: the renderer does not fill refs in list items) | 6_SSPW_Notes, note 14, shareholders at 30 Sep 2026 | SOFIH (Sembcorp Oman First Investment Holding Co Ltd) 40.00%; IPWC (Inma Power & Water Company LLC) 13.14%; Public 46.86% |
| About half of the region's power and desalinated water demand, 2026 | slide 2 | 1_SSPW_CompanyReport (MD&A), section 3 | "contributed around 50% of the power demand and 50% of the desalinated water demand in the region for 9M2026" |
| Power sold -1.91% | slide 3; caption | MD&A section 1 and 4 | 1,599,856 MWh / 1,631,058 MWh - 1 = -1.913%; MD&A variance "-1.9%" |
| Revenue OMR 66.9m / 63.2m, +5.94% | slides 3, 4; caption | 3_SSPW_IncomeStatement; preliminary disclosure | 66,905,733 / 63,156,847 = +5.936%; disclosure "5.94%"; MD&A "Revenue rose 5.9%" |
| Revenue rose OMR 3.7m | slide 4 | computed from the income statement | 66,905,733 - 63,156,847 = 3,748,886 |
| Fuel and electricity OMR 23.9m / 20.8m, +15.30%; up OMR 3.2m | slide 4 | 3_SSPW_IncomeStatement, analysis of expense, "Fuel and electricity" | 23,940,481 / 20,763,889 = +15.299%; difference 3,176,592 |
| Service and maintenance OMR 13.4m / 10.6m, +26.23% | slide 4 | 3_SSPW_IncomeStatement, analysis of expense, "Service expenses" | 13,385,891 / 10,604,330 = +26.230% |
| Interest and finance costs OMR 0.8m / 2.5m, -69.13% | slide 4 | 3_SSPW_IncomeStatement, "Finance costs" | 764,131 / 2,475,044 = -69.127% |
| Loans owed 31 Dec 2025: OMR 25.5m | slide 5 | 2_SSPW_BalanceSheet, "Borrowings, current", 31/12/2025 (no non-current borrowings listed) | 25,526,520 |
| Loans owed 30 Sep 2026: OMR 0 | slide 5 | 2_SSPW_BalanceSheet, "Borrowings, current", 30/09/2026; notes, note 10 | 0; "no borrowings or interest rate swaps remained outstanding as at 30 September 2026" |
| Repaid 30 Jun 2026, three months before it was due | slide 5; caption | MD&A section 5 and 6; notes, note 10 | "fully repaid its term loan on 30 June 2026, ahead of its scheduled repayment date of 30 September 2026"; note 10 "On 30 June 2026, the Company fully prepaid its outstanding term loan facilities". (Note 9(b) says "full repayment ... on 30 September 2026"; the MD&A, note 10 and the balance sheet agree on June, so June is used.) |
| 30 (30 Jun, 30 Sep) in Arabic text and caption (typed-number warnings) | slide 5; caption | as above | 30 June 2026; 30 September 2026 |
| Total liabilities down 36.85% since December | slide 5 | 2_SSPW_BalanceSheet | 39,472,040 / 62,507,382 - 1 = -36.852%; MD&A "cutting total liabilities by approximately 37% to RO 39.5 million" |
| 31 (31 Dec 2025) in the Arabic stat label | slide 5 | balance sheet column date | 31/12/2025 |
| Dividend policy lists profit, cash flow, debt and loan terms | slide 5; caption | https://www.msx.om/msmdocs/images/newsdocs/SSPW-12022026-15.pdf (Dividend Distribution Policy, posted 15 Feb 2026), section 5 | "(a) net profits ... (b) cash flow generation, liquidity position ... (d) the Company's debt profile, financing arrangements, and compliance with financial covenants" |
| New contract 4 Apr 2027 to 3 Apr 2037; 465 MW and 15 MIGD of water | slide 6; caption | https://www.msx.om/msmdocs/images/newsdocs/SSPW-13102025-26.pdf (PWPA signed 12 Oct 2025, scanned; read as image); https://www.msx.om/msmdocs/images/newsdocs/SSPW-29092025-13.pdf (award accepted 29 Sep 2025); notes, note 1 | "commence on 4 April 2027 ... effective for a period of 10 years, ending on 3 April 2037"; "465 megawatts of power and 15 million imperial gallons (68,190 cubic metres) per day of water" |
| 445 MW today, same water capacity | slide 6 | MD&A section 3 | "the contracted capacity for the power plant is 445MW and 15MiGD (68,190 m3/day) for the water plant" |
| Current contract ends 3 Apr 2027 | slide 6 | https://www.msx.om/msmdocs/images/newsdocs/SSPW-24082025-5.pdf | "existing agreement, which is set to expire on 3 April 2027" |
| New ten-year gas supply deal from 4 Apr 2027 | slide 6 | notes, note 1 (ii) | "The Company also signed new NGSA for a period of 10 years starting from 4 April 2027 ending on April 2037" |
| 4 (4 Apr 2027) in Arabic text and caption (typed-number warnings) | slide 6; caption | as above | 4 April 2027 |
| Preliminary full-year figures on 13 Jan last year | slide 6 | https://www.msx.om/company-news.aspx?s=SSPW&y=&f=&t=&i=all | "Jan 13, 2026 09:16 AM Initial Unaudited Preliminary Financials for the Year ended on 31 Dec 2025" |
| Filed with MSX on 21 Oct 2026 | slide 4 note | financial-reports.aspx/List | UploadDate "Oct 21, 2026" |

Claims checked against the source:

- What it does and where: https://www.msx.om/snapshot.aspx?s=SSPW profile ("electricity generation and seawater desalination plant located between the towns of Taqah and Mirbat"); PWPA disclosure ("gas-fired combined cycle power plant and a reverse osmosis seawater desalination plant").
- One customer, Nama PWP: notes ("Under the terms of the PWPA, the Company's sales are billed wholly to PWP"); note 1 names "Nama Power & Water Procurement Company SAOC".
- Paid mainly for availability, take-or-pay: MD&A section 3 ("receives revenue based on the availability of its plant") and section 4 ("take-or-pay commercial arrangement with Nama Power and Water Procurement Company (PWP), under which variations in plant load factors do not have a material impact on profitability").
- Fuel charge covers the gas; pass-through: MD&A section 5 ("*Fuel is pass-through in nature"; "Fuel charge revenue is pass-through, calculated based on natural gas consumption"); notes, revenue policy ("Fuel charge is based actual fuel consumed adjusted for efficiency margin").
- Revenue rose mainly from a higher fuel charge: MD&A section 5 ("Revenue increased mainly due to higher fuel charge revenue and higher capacity charges").
- Higher maintenance outweighed lower interest: MD&A section 2 ("down 2.9%, as higher contractual service maintenance costs outweighed lower financing costs").
- "Sembcorp group company": notes, note 18 ("Sembcorp Oman First Investment Holding Co Ltd is the shareholder and Sembcorp Industries Limited (SIL) are exercising significant influence").
- No statement here links the dividend increase to the loan repayment: the company does not say so, so the post only sets the facts side by side and quotes the policy's factors.
- Left out: the cash balance (MD&A 12.8m vs balance sheet 16.7m, a definitions difference), the MSX listing date (MSX page says 30 Sep 2013, notes say 8 Oct 2013), and any tariff under the new contract (not given in the filings).
