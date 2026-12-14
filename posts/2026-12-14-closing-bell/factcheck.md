# Fact check: 2026-12-14-closing-bell

All market numbers come from `snapshot.json` (MSX Market Watch, as of 14 Dec 2026 15:00, status Closed; "Daily Statistics 14-12-2026" published 15:22) through refs. The day's change checks out against the history feed: 13 Dec close 7,345.940 + 64.824 = 7,410.764.

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 21 Oct (21 أكتوبر) | slide 1 headline (EN and AR), caption, alt text; via `extra.last_higher_close` | [MSX 30 daily history feed](https://www.msx.om/trend-chart.aspx) (`history.msx30` in the snapshot) | Last close above 7,410.764 was 7,439.921 on 2026-10-21; every close from 22 Oct to 13 Dec was lower (highest 7,379.414 on 22 Oct) |
| OMR 52.0m / 52 مليون ريال عُماني | slide 4 callout (EN via `extra.opsu_redemption`, AR typed) | [MSX Administrative Decision 170/2026](https://www.msx.om/msmdocs/images/newsdocs/D-170-2026.pdf) | "redemption of unsecured subordinated perpetual sukuk al-mudaraba trust certificates at an amount of 52,000,000 OMR at interest rate of 6.75% per annum" |
| 15 Dec / 15 ديسمبر | slide 4 callout (EN and AR) | [MSX Administrative Decision 170/2026](https://www.msx.om/msmdocs/images/newsdocs/D-170-2026.pdf) | "This decision shall be effective as from Tuesday 15/12/2026" |
| 2026 (bond names) | slide 2 labels | `top.losers` in the snapshot | MSX names "Omaniya.Fin.B.2026" / "سندات العمانية لخدمات التمويل 2026" and "Ahli Bank Cb 2026" / "سندات مجانية البنك الاهلي2026" |

Claims checked against the snapshot:

- Every sector index rose: Industry +1.08%, Services +0.89%, Financial +0.39% (Shariah index +1.08%). Industry led the three sectors.
- Oman Telecom led value traded (OMR 11,827,842); OQ Base Industries (SFZ) led volume (42,253,148 shares) at a lower price (0.235 vs 1.360).
- Thin trades (house rule 5, under OMR 5,000): Oman Qatar Insurance +9.71% on OMR 211.16; the three biggest fallers traded less: Omaniya Financial bonds 2026 OMR 98.02, Oman Education & Training Investments OMR 180.00, Ahli Bank bonds 2026 OMR 187.00. Raysut Cement (OMR 80,838) and Dhofar Generating (OMR 8,380) were above the threshold.
- "No MSX disclosure explains these moves": checked each company page's disclosure list on msx.om (snapshot.aspx, SnapNews) and today's company RSS. Latest items: OQIC 31 Oct (board resolutions); RCCI 10 Dec (waste heat recovery project); DGEN 6 Dec (board member); OETI 10 Dec (preliminary financials to 30 Nov); AOFS, issuer of the Omaniya bonds, 9 Dec (United Finance intent to merge); Ahli Bank 15 Oct (Q3 financials). None was published today or gives a reason for today's price move.
- Two of the three biggest fallers are bonds: their MSX names start with "سندات" (bonds).
