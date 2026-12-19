# Fact check: 2026-12-19-closing-bell

Saturday, so the closing-bell slot runs its weekend version: a company spotlight on National Bank of Oman (NBOB). No earlier post has featured or named NBO (checked captions, alt text, post.json and fact checks on main and every `post/*` branch). The latest MSX close is Thursday 17 Dec 2026 (`market.as_of_date`), used for the share price.

Results numbers sit in `snapshot.json` under `extra` and are used through refs. They come from MSX's financial report archive for NBOB, Q3 2026 unaudited, consolidated, in OMR (actuals), uploaded 27 Oct 2026 and approved by the board on 27 Oct 2026:
https://www.msx.om/MSMDOCS/FinancialReports/NBOB_2026_Q3%20(Un-Audited)_e.zip (listed via https://www.msx.om/financial-reports.aspx).

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Net profit Jan to Sep 2026 / 2025: OMR 57.6m / 51.8m, +11.22% | slides 1, 3, 4; caption; alt text | 3_NBOB_IncomeStatement, 01/01-30/09 | 57,575,000 / 51,768,000; +11.217%. Chairperson's report: "57.6 million, a growth of 11.2 per cent" |
| EPS OMR 0.027 (2026) and OMR 0.027 (2025) | slide 1; caption; alt text | 3_NBOB_IncomeStatement "Basic earnings per share attributable to owners of parent"; notes, note 23 | 0.027 / 0.027 |
| Net interest income OMR 90.7m / 82.1m, +10.51% | slide 3 | 3_NBOB_IncomeStatement: net interest income + net income from Islamic financing and investments | 83,293,000 + 7,386,000 = 90,679,000; 76,132,000 + 5,921,000 = 82,053,000. Chairperson's report: "90.7 million, an increase of 10.5 per cent" |
| Fees and other income OMR 44.1m / 39.1m, +12.94% | slide 3 | 3_NBOB_IncomeStatement: commission and fee income + net investment income + other operating income | 21,140,000 + 9,981,000 + 12,989,000 = 44,110,000; 21,143,000 + 5,419,000 + 12,494,000 = 39,056,000. Chairperson's report: "Fee Income ... 44.1 million compared to 39.1 million, an increase of 12.9 per cent" |
| Running costs OMR 54.6m / 49.2m, +10.97% | slide 3 | 3_NBOB_IncomeStatement: staff + G&A + depreciation | 32,224,000 + 17,131,000 + 5,270,000 = 54,625,000; 30,532,000 + 13,852,000 + 4,841,000 = 49,225,000. Chairperson's report: "54.6 million, compared to 49.2 million ... 11.0 per cent" |
| Bad-loan (impairment) charges OMR 14.0m / 11.0m, +27.57% | slide 3; "grew faster than profit" on slide 6 | 3_NBOB_IncomeStatement "Impairment loss ... recognised in profit or loss" | 13,999,000 / 10,974,000. Chairperson's report: "Net Impairment ... 14.0 million, compared to 11.0 million ... 27.6 per cent" |
| Perpetual bond interest OMR 14.1m / 8.3m | slide 4; caption (English and Arabic) | notes, note 23 "Less: Interest on tier 1 perpetual bond"; 5_NBOB_StockHolderEquity "Interest paid on tier1 capital securities" | 14,056 / 8,317 (OMR '000); 14,056,000 / 8,317,000 |
| Left for shareholders OMR 43.5m in both years | slide 4; caption | notes, note 23 "Profit attributable to shareholders" | 43,519 / 43,451 (OMR '000) |
| USD 450m perpetual bonds issued Nov 2025 | slide 4 | https://www.msx.om/msmdocs/images/newsdocs/NBOB-19112025-10.pdf (MSX disclosure, 19 Nov 2025); notes, note 14 | "issuance of U.S. $450,000,000 Perpetual Tier 1 Capital Securities"; note 14 "November 2025 USD 450 million (173.3 million)" |
| USD 300m perpetual bonds redeemed on 1 Apr 2026 | slide 4 | https://www.msx.om/msmdocs/images/newsdocs/NBOB-17032026-23.pdf (MSX disclosure, 17 Mar 2026); 5_NBOB_StockHolderEquity | "will redeem the Capital Securities ... on 1 April 2026"; perpetual Tier 1 balance change (115,500,000) in 2026. Cancellation notice on MSX 2 Apr 2026 (NBOB-01042026-14.pdf) |
| 1,625,946,355 shares in issue | slide 2 | https://www.msx.om/snapshot.aspx?s=NBOB ("Issued Shares"); balance sheet "Number of shares outstanding" | 1,625,946,355; balance sheet 1625946000 |
| Share price OMR 0.519 | slides 1, 2 | `ticker.NBOB.price_omr` (MSX Market Watch, 17 Dec 2026); NBOB page shows Close 0.519 | 0.519 |
| 17 (17 Dec close) | slide 1, stat labels (typed-number warning on the Arabic label) | `market.as_of_date` | 2026-12-17 |
| Market value about OMR 843.9m | slide 2 | computed: 0.519 x 1,625,946,355 | 843,866,158 |
| Non-performing loans 4.45% (Sep 2026), 4.51% (Sep 2025) | slide 5 | notes, note 22.1, CBO classification tables | (8,603 + 10,780 + 190,405) / 4,711,054 = 4.453%; (5,451 + 34,013 + 156,627) / 4,345,194 = 4.513%. Bank reports "Gross non-performing loan ratio 4.5" for both dates |
| Capital adequacy 17.23% (Sep 2026), 16.38% (Sep 2025) | slide 5 | notes, note 27 | 853,526 / 4,953,567 = 17.231%; 748,866 / 4,571,882 = 16.380%. Bank reports risk asset ratio 17.2% and 16.4%; Chairperson's report "Total Capital Adequacy Ratio ... 17.2 per cent" |
| Cost-to-income 40.53% (Jan to Sep 2026), 40.65% (2025) | slide 5 | computed from 3_NBOB_IncomeStatement | 54,625,000 / 134,789,000 = 40.526%; 49,225,000 / 121,109,000 = 40.645% |
| Dividend 10.5 baisa for 2025, 9.4 baisa for 2024 | slide 6 | https://www.msx.om/msmdocs/images/newsdocs/NBOB-28012026-1.pdf (MSX disclosure, 28 Jan 2026); https://www.msx.om/snapshot.aspx?s=NBOB (dividends); 5_NBOB_StockHolderEquity | "cash dividends of OMR 0.0105 per share" for 2025; MSX dividends: 2026 Cash 10.5, 2025 Cash 9.4; cash dividend paid 17,072,000 (2026) and 15,284,000 (2025) = 0.0105 and 0.0094 per share |
| CEO resignation effective 31 Mar 2027 | slide 6 | https://www.msx.om/msmdocs/images/newsdocs/NBOB-01112026-36.pdf (MSX disclosure, 1 Nov 2026) | "Mr. Abdullah bin Zahran Al Hinai has submitted his resignation ... for personal reasons. The Board of Directors accepted his resignation, effective 31 March 2027"; the board "will take the necessary measures to ensure the implementation of the succession plan" |
| Preliminary full-year figures on 13 Jan; dividend proposal on 28 Jan (last year) | slide 6 | https://www.msx.om/company-news.aspx?s=NBOB&y=&f=&t=&i=all | "Jan 13, 2026 02:16 PM Initial Unaudited Preliminary Financials for the Year ended on 31 Dec 2025"; proposal letter dated 28 Jan 2026 (board met that day), posted 29 Jan 2026 |
| Dividend needed CBO and shareholder approval | slide 6 | NBOB-28012026-1.pdf | "This proposal is subject to the Central Bank of Oman's approval and the shareholders' approval at the upcoming annual general meeting" |
| Founded in 1973 | slide 2 | notes, note 1; https://www.msx.om/snapshot.aspx?s=NBOB ("Established In: Feb 28, 1973") | "established in the Sultanate of Oman in 1973" |

Claims checked against the source:

- What it does: notes, note 1 ("retail, wholesale, investment and Islamic banking services"); note 28 (Wholesale serves "Corporate, Government and Financial Institutions"); Chairperson's report ("NBO Muzn Islamic Banking").
- Mainly Oman, branches in the UAE, closing Egypt: notes, note 1 ("overseas branches in the United Arab Emirates and Egypt"; "in the process of closing down its operations in Egypt and has sought necessary approvals"); note 28 geographic split, operating income Oman 129,041 of 134,789 (OMR '000).
- Largest shareholders: notes, note 26 (Commercial Bank of Qatar 34.90%, Suhail Salim Abdullah Al Mukhaini Bahwan 14.75%; only holders of 10% or more are listed).
- Perpetual bonds "no repayment date, ranking just above shareholders": notes, note 14 ("No fixed date of maturity"; "rank just above the ordinary shareholders").
- EPS is profit after perpetual bond interest divided by shares: notes, note 23 ("profit for the period after interest on perpetual tier 1 capital, by the weighted average number of shares").
- Net interest income is NBO's biggest source of income: 90,679,000 of 134,789,000 total operating income.
- "Net interest income includes Islamic financing" (slide 3 note): the table line adds net income from Islamic financing and investments, as the Chairperson's report does.
- No NBO disclosure on MSX after 1 Nov 2026 (company news list checked 19 Dec 2026).
- The "listed on MSX since 2002" date on the MSX company page was left out: it looks like a system date, and could not be confirmed.
