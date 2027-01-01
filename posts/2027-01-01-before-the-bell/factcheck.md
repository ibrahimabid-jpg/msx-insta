# Fact check: 2027-01-01-before-the-bell (week in review)

**Slot version.** Friday 1 Jan 2027 (Asia/Muscat) is a weekend day on MSX, so this is the Friday "Week in 5 slides" version. The next session is Sunday 3 Jan 2027: it is not listed on https://www.msx.om/exchange-holidays.aspx (read this run; the first 2027 closure listed is 15 Jan, "Day of sultan Haitham accession to power"), and MSX circular 61/2026 names Sunday 03/01/2027 as a working date. Hence "Follow for Sunday's open".

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx, status Closed, as of 2026-12-31 03:00 PM, fetched 1 Jan 09:11 Muscat) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx), whose last row (31 Dec, 7,530.329) matches Market Watch and the 31 Dec closing-bell post's Daily Statistics check (7,530.33). `daily_statistics_published` is true ("Daily Statistics 31-12-2026", 15:30). Checked with `--expect-date 2026-12-31`.

## Claims checked against the snapshot

| Claim | Where | Check |
| --- | --- | --- |
| Week +0.83%, 7,468.156 to 7,530.329, 5 sessions | slide 1, caption, alt text | `periods.week`: start 24 Dec 7,468.156, end 31 Dec 7,530.329, change_pct 0.8325 |
| Sunday up, Monday and Tuesday down, low 7,470.968 on Tuesday, then two gains to the week's high on Thursday | slide 2 callout | `periods.week.series`: 27 Dec 7,510.811 (up), 28 Dec 7,504.608 (down), 29 Dec 7,470.968 (down, `low_date` 2026-12-29), 30 Dec 7,513.332 (up), 31 Dec 7,530.329 (up, `high_date` 2026-12-31) |
| OMR 242.2m traded in MSX 30 stocks this week | slide 1 stats | `periods.week.turnover_omr` 242,169,288.997, the sum of the history feed's daily MSX 30 turnover |
| December +5.00% | slide 1 stats, slide 3, caption | `periods.month.change_pct` 4.9974 (7,530.329 / 7,171.920 on 30 Nov - 1) |
| 2026 +28.35% | slide 1 stats, slide 3, caption | `periods.ytd.change_pct` 28.3549 (7,530.329 / 5,866.801 on 31 Dec 2025 - 1); same figure as the 31 Dec closing-bell post |
| 4 May peak 8,397.650 | slide 3 note | `periods.ytd.high` 8,397.65, `high_date` 2026-05-04 |
| 8,369.476 label on the chart | slide 3 | `periods.ytd.series` April point (30 Apr close); the note explains the 4 May peak sits between month-end points |

## Numbers in `extra` (referenced)

| Number | Where | Source / working |
| --- | --- | --- |
| Third up week in a row (`extra.weeks`) | slide 1 headline, caption EN/AR, alt text | `history.msx30`, last close of each Sunday-to-Thursday week: 10 Dec 7,287.093 (-0.07% on the week); 17 Dec 7,439.114 (+2.09%); 24 Dec 7,468.156 (+0.39%); 31 Dec 7,530.329 (+0.83%) |
| "Best month since March", March +10.48% (`extra.months.mar_pct` 10.4827), "after three down months" | slide 3 headline and callout, caption | Month-end closes in `periods.ytd.series`: Jan +7.90, Feb +16.79, Mar +10.48, Apr +2.46, May -7.32, Jun -3.21, Jul -3.07, Aug +4.49, Sep -0.49, Oct -2.92, Nov -2.37, Dec +5.00. No month from April to November beat 5.00% (August was 4.49%); September to November all fell |
| New share commission 2.2 per thousand (`extra.fees.new_per_1000`), from 1 Feb 2027; fund units included; VAT on top; minimum OMR 1 | slide 4, caption EN/AR, alt text | MSX circular 54/2026, "The Implementation of New Trading Commissions", issued 31 Dec 2026, opened and read this run (scanned PDF): https://www.msx.om/msmdocs/images/newsdocs/تعميم رقم (54-2026) بشان تطبيق عمولات التداول الجديدة.pdf. Annex (1): "Trading Commission on Shares and Units of Collective Investment Funds: 2.2 per thousand (0.0022)", split member 0.0015, MSX 0.0005, FSA 0.0001, MCD 0.0001; debt instruments 0.0005; "The minimum commission shall be OMR 1"; "Value Added Tax (VAT) shall apply to the total trading commissions"; effective "as of the trading session on Monday, 1 February 2027" |
| Today's share commission 3.5 per thousand (`extra.fees.now_per_1000`); minimum OMR 1 today | slide 4, caption | MSX Trading Fees page, read this run: https://www.msx.om/page.aspx?b1=Trading&b2=Trading-Info&mi=5&ti=Trading-Info, "Trading Commission / Shares": MSX 0.001, Brokerage Companies 0.0025, Total 0.0035; bonds total 0.0005; "Minimum commission One Rial" (MSX 300 baizas, brokers 700). Same table at https://www.msx.om/page.aspx?b1=Rules-and-Regulations&b2=Fees&fo=FeesTradingFees&t=RulesAndRegulations&ti=Trading-Fees |
| OMR 3.500 and OMR 2.200 on an OMR 1,000 trade (`extra.fees.now_on_1000`, `new_on_1000`, `example_omr`) | slide 4 stats, caption | 1,000 x 0.0035 = 3.500; 1,000 x 0.0022 = 2.200 (before VAT) |
| -37.14% (`extra.fees.change_pct` -37.1429) | slide 4 stats | 0.0022 / 0.0035 - 1 |
| "Shared with MSX and others" | slide 4 callout | Both tables: today MSX + brokers; from 1 Feb member + MSX + FSA + MCD |

Not used: the circular's note that same-session trades get 50% off (already MSX's Day Trade rule), and circular 61/2026 (32 securities eligible for market making from Sun 3 Jan), left for the week-ahead post. Overnight disclosures read and left out as minor: Abraj Energy Services (CFO resigns, acting CFO named; new Chief People Officer from 1 Jan) and Oman United Insurance (deputy CEO resigns, last day 25 Feb 2027).

## Typed numbers flagged by check_post.py

| Number | Where | Source / value at source |
| --- | --- | --- |
| 27 (27–31 Dec) | source line, caption, alt text | The week's five sessions: `periods.week.series` dates 27, 28, 29, 30, 31 Dec 2026 |
| 31 (27 to 31 December) | alt text | as above |
| 1 (1 February 2027) | alt text | Circular 54/2026: effective Monday, 1 February 2027 |
