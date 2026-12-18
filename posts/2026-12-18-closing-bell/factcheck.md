# Fact check: 2026-12-18-closing-bell

Friday, so the closing-bell slot runs its weekend version: a company spotlight on Abraj Energy Services (ABRJ). No earlier post has featured or even named Abraj (checked captions, alt text, post.json, fact checks and top-mover tables on main and every `post/*` branch). The latest MSX close is Thursday 17 Dec 2026 (`market.as_of_date`), used for the share price.

Results numbers sit in `snapshot.json` under `extra` and are used through refs. They come from MSX's financial report archive for ABRJ, Q3 2026 unaudited, uploaded 27 Oct 2026 (approved by the board on 26 Oct 2026):
https://www.msx.om/MSMDOCS/FinancialReports/ABRJ_2026_Q3%20(Un-Audited)_e.zip (listed via https://www.msx.om/financial-reports.aspx). Abraj reports standalone figures in OMR thousands.

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Backlog OMR 920.0m | slides 1, 6; caption; alt text | 1_ABRJ_CompanyReport (earnings release) | "estimated balance of OMR 920 million at the end of Q3" |
| Drilling and workover backlog OMR 733.0m; well services OMR 187.0m | slide 4 | 1_ABRJ_CompanyReport | "Drilling & Workover segment was OMR 733 million, of which 89% is firm"; "Well Services segment was OMR 187 million" |
| 5.9 times revenue over the last twelve months | slide 1; caption | 1_ABRJ_CompanyReport | "Total backlog over 12-month trailing revenue ('book-to-bill ratio') was 5.9x as of 30 September 2026" |
| Revenue Jan to Sep 2026 / 2025: OMR 117.4m / 108.8m, +7.83% | slides 1, 3; caption; alt text | 3_ABRJ_IncomeStatement, 01/01-30/09 | 117,355 / 108,830 (OMR '000); 117,355 / 108,830 - 1 = 7.833% |
| Revenue Jul to Sep 2026 / 2025: OMR 42.0m / 35.9m, +17.10% | slide 3 | 3_ABRJ_IncomeStatement, 01/07-30/09 | 42,025 / 35,887; +17.104% |
| Net profit Jan to Sep 2026 / 2025: OMR 14.6m / 14.0m, +4.57% | slides 1, 3 | 3_ABRJ_IncomeStatement, 01/01-30/09 | 14,603 / 13,965; +4.569% |
| Capital spending Jan to Sep 2026 / 2025: OMR 49.1m / 22.7m, +116.69% ("more than doubled") | slides 3, 5 | 4_ABRJ_CashFlowStatements, "Purchase of property, plant and equipment"; earnings release "Capital Expenditures 49.1 / 22.6" | 49,133 / 22,674; +116.693% |
| Net debt 30 Sep 2026: OMR 122.2m | slide 5; caption | 2_ABRJ_BalanceSheet, computed; earnings release "Net Debt 122.2" | borrowings 96,161 + 28,464 + lease liabilities 2,557 + 980 - cash 5,956 = 122,206 |
| Net debt 30 Sep 2025: OMR 104.5m | slide 5 | 2_ABRJ_BalanceSheet, computed; earnings release "Net Debt 104.5" | 75,941 + 32,094 + 2,525 + 833 - 6,930 = 104,463 |
| 2026 revenue forecast OMR 160.0m to 163.0m; raised twice | slide 6 | 1_ABRJ_CompanyReport | "Full-year revenue guidance is upgraded for a second time in a row from OMR 150 to 160 million ... to OMR 160 to 163 million" |
| PDO workover contract about OMR 100.0m; nine rigs; five years | slide 6 | https://www.msx.om/msmDocs/Images/NewsDocs/ABRJ-27102026-33.pdf (MSX disclosure, 27 Oct 2026); earnings release | "nine (9) workover units for Petroleum Development Oman over a period of five (5) years"; "estimated to be around 100 million Omani Riyals" |
| 770,200,000 shares in issue | slide 2 | https://www.msx.om/snapshot.aspx?s=ABRJ ("Issued Shares"); balance sheet "Number of outstanding shares" | 770,200,000 |
| Share price OMR 0.440 | slides 1, 2 | `ticker.ABRJ.price_omr` (MSX Market Watch, 17 Dec 2026); ABRJ page shows Close 0.440 | 0.440 |
| 17 (17 Dec close) | slide 1, Arabic stat label (typed-number warning) | `market.as_of_date` | 2026-12-17 |
| Market value about OMR 338.9m | slide 2 | computed: 0.440 x 770,200,000 | 338,888,000 |
| Listed on MSX since March 2023 | slide 2 | https://www.msx.om/snapshot.aspx?s=ABRJ | "Listed Date: Mar 14, 2023" |
| 27 Oct 2026 (filed) | slide 3 note | financial-reports.aspx/List | UploadDate "Oct 27, 2026" |

Claims checked against the source:

- What it does: notes, note 1 (onshore drilling, workover, fracturing and other oilfield services) and the earnings release ("Oman's leading onshore drilling contractor").
- Where it works and clients: notes, note 22 (revenue from Oman and Kuwait; Oman 109,458 of 117,355); earnings release "including PDO, Shell, Chevron, and Occidental".
- Subsidiary of OQ, controlled by the Oman Investment Authority: notes, note 1 ("subsidiary of OQ SAOC"; "ultimate controlling party is Oman Investment Authority").
- Where the growth came from: earnings release, "we resumed operations for 3 rigs that were idle for most of 2025, in addition to starting up the third rig with Kuwait Gulf Oil Company"; "higher frac activity supported YoY growth".
- Most of the drilling backlog is firm, the rest is option period: earnings release, "89% is firm, and the rest is related to the option period".
- Bank loans for new rigs: earnings release, "Capex spending amounted to OMR 49.1 million and was financed through drawdowns of bank loans of OMR 39.0 million".
- Six new PDO rigs, first two started September and October, last due early 2028: earnings release ("first rig of the Wave III batch ... started operations with PDO by late September"; "second rig ... started operations mid-October"; "last of the newbuild rigs starting in Q1'28").
- PDO workover deal not yet in the OMR 920m backlog: the earnings release says it "will be added to the backlog in the fourth quarter of 2026"; the 27 Oct disclosure says "will be added to the Company's backlog in Q4'27". The two documents disagree on the quarter, so the post says only that it is not in the backlog figure yet, which both support.
- No Abraj disclosure on MSX after 2 Nov 2026 (https://www.msx.om/company-news.aspx?s=ABRJ&y=&f=&t=&i=all, checked 18 Dec 2026).
