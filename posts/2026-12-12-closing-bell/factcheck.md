# Fact check: 2026-12-12-closing-bell

Saturday, so the closing-bell slot runs its weekend version: a company spotlight on Oman Cables Industry (OCAI), which no earlier post has featured. Not an MSX holiday (checked https://www.msx.om/exchange-holidays.aspx; no December 2026 holidays listed).

Results numbers sit in `snapshot.json` under `extra` and are used through refs. They come from the group (consolidated) figures in MSX's financial report archive for OCAI, Q3 2026 unaudited, uploaded 27 Oct 2026:
https://www.msx.om/MSMDOCS/FinancialReports/OCAI_2026_Q3%20(Un-Audited)_e.zip (listed on https://www.msx.om/financial-reports.aspx)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Sales, Jan to Sep 2026 / 2025: OMR 262.2m / 213.7m | slides 1, 3; caption | Income statement (3_OCAI_IncomeStatement), consolidated revenue; board report | 262,152,928 / 213,694,395; board report: "RO 262.2 million compared to RO 213.7 million" |
| Sales growth +22.68% | slides 1, 3, 4; caption; alt text | computed from the two revenue figures | 262,152,928 / 213,694,395 - 1 = 22.677% |
| Gross profit OMR 29.3m / 28.1m, +4.20% | slide 3 | Income statement, consolidated gross profit | 29,326,667 / 28,143,319 |
| Net profit OMR 17.1m / 17.6m, -2.76% | slides 1, 3; caption; alt text | Income statement, consolidated net profit; board report | 17,068,361 / 17,552,966; board report: "RO 17.1 million compared to RO 17.6 million" |
| EPS OMR 0.190 / 0.196 | slide 3 | Income statement, consolidated basic EPS | 0.190 / 0.196 |
| Cost of sales +25.48% | slide 4 | Income statement, consolidated cost of sales | 232,826,261 / 185,551,076 - 1 = 25.478% |
| Gross margin 11.19% / 13.17% | slide 4; caption | computed: gross profit / revenue | 11.187% / 13.170% |
| OMR 0.112 / 0.132 gross profit per rial of sales | slide 4 | computed: gross profit / revenue | 0.1119 / 0.1317 |
| Net profit Jul to Sep 2026 / 2025: OMR 5.6m / 6.2m | slide 5 | Income statement, consolidated, 01/07 to 30/09 | 5,624,414 / 6,237,244 |
| Dividend 95.5 baisa for 2025 (91.5 for 2024) | slide 5 | Notes (6_OCAI_Notes), note 3 Dividend | "a dividend of 95.5 baisa per share ... for the year 2025"; "For the year 2024 a dividend of 91.5 baisa per share" |
| 89,700,000 shares in issue | slide 2 | https://www.msx.om/snapshot.aspx?s=OCAI ("Issued Shares"); balance sheet "Number of outstanding shares" | 89,700,000 |
| Share price OMR 3.100 | slides 1, 2 | `ticker.OCAI.price_omr` (MSX Market Watch, 10 Dec 2026); OCAI page shows Close 3.100 | 3.100 |
| Market value about OMR 278.1m | slide 2 | computed: 3.100 x 89,700,000 | 278,070,000 |
| 10 (10 Dec close) | slide 1, Arabic stat label | `market.as_of_date` | 2026-12-10 |
| 1984 (founded), 2002 (listed) | slide 2 | https://www.msx.om/snapshot.aspx?s=OCAI | "Established In: Mar 21, 1984"; "Listed Date: Mar 19, 2002" |
| 27 Oct 2026 (filed) | slide 3 note | financial-reports.aspx list; board approval line in the statements | UploadDate "Oct 27, 2026"; "approved by the Board of Directors on 27.10.2026" |

Claims checked against the source:

- What it makes: MSX company profile, "Manufacturing and Selling of Low, Medium and High Voltage Power Cables, Conductors and Building Wires".
- Two fully owned subsidiaries: Notes, note 1: Oman Aluminium Processing Industries SPC (Sohar) and Associated Cables Private Limited (India), each 100% owned.
- Head office in Rusayl, Muscat: MSX company profile, "PO Box 25, PC 124, Rusayl - Muscat".
- Board's explanation: Board report, Oman Cables (Parent) section: "revenue growth, supported by higher metal prices, stronger domestic market demand, and increased contributions from the renewable energy sector." The slide says this is about the parent company's sales.
- Net profit for Q3 2026 was below Q3 2025 (5.6m vs 6.2m). The 2025 dividend was higher than the 2024 one (95.5 vs 91.5 baisa).
