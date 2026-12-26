# Fact check: 2026-12-26-closing-bell

Saturday, so the closing-bell slot runs its weekend version: a company spotlight on Galfar Engineering & Contracting (GECS). No earlier post names Galfar or GECS (checked captions, alt text, post.json and fact checks on main and every `post/*` branch, 10 to 26 Dec 2026). Spotlights in the last 30 days: Oman Cables, Abraj, NBO, Sembcorp Salalah. The latest MSX close is Thursday 24 Dec 2026 (`market.as_of_date`), used for the share price.

Results numbers sit in `snapshot.json` under `extra` and are used through refs. They come from MSX's financial report archive for GECS, Q3 2026 unaudited, **consolidated (group)** figures in RO thousands, approved by the board on 11 Nov 2026:
https://www.msx.om/MSMDOCS/FinancialReports/GECS_2026_Q3%20(Un-Audited)_e.zip (files dated 11112026; board approval confirmed in https://www.msx.om/msmdocs/images/newsdocs/GECS-11112026-47.pdf).

The preliminary results disclosure of 15 Oct 2026 (https://www.msx.om/msmdocs/images/newsdocs/GECS-15102026-50.pdf, scanned, read as image) gave slightly different group figures (revenue 225,487; net profit 3,852). The post uses only the final board-approved statements of 11 Nov.

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| Net profit Jan to Sep 2026 / 2025: OMR 3.8m / 0.8m, +381.01% | slides 1, 3; caption; alt text | 3_GECS_IncomeStatement, consolidated, 01/01-30/09, "Net Profit / (Loss) for the period"; 1_GECS_CompanyReport table "Net profit after tax including discontinued operations" | 3,800 / 790 = 4.810x, +381.013% |
| Cash used by operations OMR 0.8m (2026); OMR 33.2m brought in (2025) | slide 1; caption; alt text | 4_GECS_CashFlowStatements, consolidated, "Net cash flows from (used in) operating activities" | (786) and 33,201 |
| Share price OMR 0.159 | slide 1 | `ticker.GECS.price_omr` (MSX Market Watch, 24 Dec 2026); https://www.msx.om/snapshot.aspx?s=GECS shows Close 0.159 | 0.159 |
| 24 (24 Dec close) | slide 1, Arabic stat label (typed-number warning) | `market.as_of_date` | 2026-12-24 |
| Founded 1975, listed 2007 | slide 2 (typed in a list item; years are not flagged) | https://www.msx.om/snapshot.aspx?s=GECS | "Established In: Aug 17, 1975"; "Listed Date Aug 12, 2007" |
| 26.5% share in the UAE–Oman rail link joint venture | slide 2 (typed in a list item: the renderer does not fill refs in list items) | 6_GECS_Notes, note 16 Joint Operation | "holds a 26.5% economic interest in the NPC/NICC/GALFAR/TRISTAR Joint Venture (NNGT JV) ... formed to execute the UAE–Oman Railway Link Project (Abu Dhabi–Sohar)" |
| Close to 5,000 Omanis at the parent company | slide 2 (typed in a list item) | 1_GECS_CompanyReport, page 2 | "with close to 5,000 Omanis employed by the Parent Company alone" |
| Revenue OMR 195.0m / 223.1m, +14.41% | slide 3 | 3_GECS_IncomeStatement, consolidated | 195,024 / 223,134; +14.414% |
| Gross profit OMR 11.3m / 16.3m, +44.15% | slide 3 | 3_GECS_IncomeStatement, consolidated | 11,329 / 16,331; +44.152% |
| Finance costs OMR 4.5m / 5.0m, +10.92% | slide 3 | 3_GECS_IncomeStatement, consolidated | 4,498 / 4,989; +10.916% |
| Net margin 1.70% (2026) / 0.41% (2025) | slide 3 | computed from the income statement | 3,800 / 223,134 = 1.703%; 790 / 195,024 = 0.405% |
| Approved by the board on 11 Nov 2026 | slide 3 note | statements footer; GECS-11112026-47.pdf | "APPROVED BY THE BOARD OF DIRECTORS ON 11 Nov 2026" |
| Billed, not yet paid OMR 90.3m / 107.7m | slide 4 | 6_GECS_Notes, note 5(b), consolidated, "Contract billed receivables" | Dec 2025 90,272; Sep 2026 107,729 |
| Work done, not yet billed OMR 77.4m / 87.3m | slide 4 | note 5(b), "Contract work-in-progress"; "contract assets primarily relate to ... work completed but not billed" | 77,354; 87,277 |
| Client advances not yet earned OMR 61.6m / 44.1m | slide 4; caption ("advances from clients shrank") | note 5(b), "Contract liabilities relating to project revenue (unearned advance)"; "advance consideration received from customers" | 61,635; 44,094 |
| Borrowings incl. leases OMR 99.6m (31 Dec 2025) / 112.0m (30 Sep 2026) | slide 5; caption | 6_GECS_Notes, capital risk management, gearing table, consolidated, "Total borrowings (Including lease liabilities)" | 99,561; 112,031 |
| 31, 30 in Arabic stat labels (typed-number warnings) | slide 5 | balance sheet column dates | 31/12/2025; 30/09/2026 |
| Cash OMR 5.8m / 8.5m | slide 5 | 2_GECS_BalanceSheet, consolidated, "Total cash and cash equivalents"; same as cash flow statement closing and opening cash | 5,779; 8,539 |
| Order backlog OMR 558m (30 Sep 2026) / 745m (Dec 2025) | slide 6; caption | 6_GECS_Notes, note 2.4 going concern; 1_GECS_CompanyReport | "strong order book of 558 million (Dec 2025: 745 million)"; "order backlog of approximately OMR 558 million". (The report also gives ~OMR 702m at the end of Q1; not used) |
| Arbitration award net US$18.9m (about OMR 7.29m), received 30 Sep 2026, vs Petrofac E&C Oman | slide 6 | https://www.msx.om/msmdocs/images/newsdocs/GECS-01102026-36.pdf | "on 30 September 2026, the Company received the final award ... between Petrofac E&C Oman (Claimant) and Galfar (Respondent) ... net amount awarded in favour of Galfar is US$18,930,469 (approximately OMR 7.29 million)" |
| Preliminary full-year figures on 14 Jan last year | slide 6 | https://www.msx.om/company-news.aspx?s=GECS&y=&f=&t=&i=all | "Jan 14, 2026 08:34 AM Initial Unaudited Preliminary Financials for the Year ended on 31 Dec 2025" |
| 26 Dec 2026 (source line); 30 Sep 2026 (period end) | caption | post date; statement period | — |

Claims checked against the source:

- What it does: 6_GECS_Notes, note 1 ("road, bridge and airport construction, oil and gas including EPC works, civil and mechanical construction ..."); company report ("key projects across the oil and gas, roads, utilities, and urban development sectors").
- Parent company vs group: note 2.1 ("The consolidated and separate financial statements"); the statements show both columns. All money figures in the post are consolidated.
- Profit is booked as work gets done: note 5(a), contract revenue recognised "Over time" (212,339 of 223,134).
- Bills awaiting payment rose and client advances shrank: note 5(b) as above. The cash flow statement shows an increase in trade and other receivables of 20,063 against a decrease of 6,395 a year earlier. The post does not say the borrowing was caused by the cash gap; it only sets the figures side by side.
- Frozen non-essential capital spending: note 2.4 ("Non-essential capital expenditure has been frozen").
- Covenant waivers and talks: note 2.4 ("obtained waiver letters from banks whenever they have not been able to comply with a covenant and are currently in discussions with the banks to align the covenants to their future forecasts"). Note 27 also says "During the year the Parent Company was in breach of loan covenants on borrowings with five banks" with waivers from all but one; the period that wording covers is unclear (it may be carried over from the annual accounts), so the post does not use the count.
- "The board says it is concerned by a long wait for big new awards": company report ("The Company remains concerned about the prolonged absence of significant new project awards"). MSX company news shows no "Tender Award" disclosure in 2026; the last was 1 Dec 2025 (GECS-02122025-58.pdf, OMR 8.8m SQU contract). Not stated in the post.
- "Galfar says it will act to collect it": GECS-01102026-36.pdf ("The Company will take the necessary legal steps in relation to the enforcement and recovery of the amounts awarded in its favour").
- Board's to-do list: company report outlook ("immediate priorities will therefore remain focused on securing commercially viable new projects, sustaining profitability, strengthening cash flows"; "accelerating the recovery of outstanding receivables").
- Left out: market value. MSX's company page lists 202,986,446 issued shares, but the balance sheet shows 290,650 thousand shares (issued capital RO 29,065k at RO 0.100 par), so the figure could not be confirmed. Also left out: the Al Khalij Heavy Equipment stake sale (OMR 832,000, approved 6 Oct 2026) and the new dividend policy (11 Nov 2026), to keep the post focused and avoid repeating the dividend-policy angle from the 25 Dec spotlight.
