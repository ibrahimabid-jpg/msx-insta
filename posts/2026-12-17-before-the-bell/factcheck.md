# Fact check: 2026-12-17-before-the-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (as of 16 Dec 2026, 15:00, status Closed; "Daily Statistics 16-12-2026" published 15:41) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx). Today is a trading day: Thursday 17 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered in this run; the 2026 list ends with National Day Holiday, 25 Nov, 2 days).

"December so far" (+4.04%) is `periods.month.change_pct`: 30 Nov close 7,171.92 to 16 Dec close 7,461.379.

"A fifth straight rise" and "highest close since 20 Oct" (slide 1 bignum note, caption): computed from `history.msx30` in the snapshot. Closes 9 Dec 7,246.393, 10 Dec 7,287.093, 13 Dec 7,345.940, 14 Dec 7,410.764, 15 Dec 7,453.832, 16 Dec 7,461.379 (five rises in a row). The last close at or above 7,461.379 was 20 Oct 2026 (7,554.292).

## Numbers from outside the MSX snapshot (in `extra`, referenced, not typed)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| OMR 154.0m (`extra.bkdb_at1.size_omr` 154,000,000) | slide 2 bignum, caption | [MSX Administrative Decision 172/2026](https://www.msx.om/msmdocs/images/newsdocs/D-172-2026.pdf), issued 16 Dec 2026, posted 17 Dec 08:54; [Bank Dhofar letter](https://www.msx.om/msmdocs/images/newsdocs/BKDB-16122026-18.pdf), 16 Dec 2026, posted 16 Dec 19:46 | Decision: "allotment results approval at a size of OMR 154,000,000 divided into 154,000 bonds"; letter: "successful issuance of ﷼ 154,000,000 Additional Tier 1 perpetual capital securities ... by way of private placement" |
| 154,000 bonds (`extra.bkdb_at1.bonds`) | slide 2 stats | MSX Decision 172/2026 (above) | "divided into 154,000 bonds" (Arabic: "مقسمة إلى 154,000 سند") |
| 6.50% a year (`extra.bkdb_at1.interest_pct` 6.5) | slide 2 stats, caption (EN and AR) | MSX Decision 172/2026 (above) | "interest rate of 6.5% per annum" (Arabic: "وبفائدة سنوية قدرها 6.5%") |
| 5-year deal (`extra.ones_pdo.years`) | caption; "five-year" / "لخمس سنوات" typed in slide 4 headline | [ONEIC letter](https://www.msx.om/msmdocs/images/newsdocs/ONES-16122026-40.pdf), 16 Dec 2026, posted on MSX 16 Dec 16:56 | "The agreement is for a period of 5 years, commencing from date of award" |
| Brent $88.0 (`extra.brent.value` 87.99) | slide 5 bignum, caption | [Reuters via Investing.com](https://www.investing.com/news/commodities-news/oil-prices-rise-as-middle-east-tanker-attacks-revive-supply-concerns-5091414) (Yuka Obayashi and Trixie Yap, Dec 17); same text on [24 News HD, 17 Dec 09:55 PKT](https://www.24newshd.tv/17-Dec-2026/oil-prices-extend-gains-tanker-attacks-continue-middle-east) | "Brent futures climbed $1.81, or 2.1%, to $87.99 a barrel by 0339 GMT" (07:39 Muscat) |
| Up 2.10% (`extra.brent.change_pct` 2.1) | slide 5 bignum note | same Reuters text | "climbed $1.81, or 2.1%" |
| Brent cross-check (not shown) | — | [Reuters via Yahoo Finance](https://finance.yahoo.com/energy/articles/oil-prices-rise-middle-east-012801310.html), earlier update | "Brent futures climbed 50 cents, or 0.6%, to $86.68 a barrel by 0103 GMT" (same previous settle, 86.18) |

## Typed numbers and dates (WARN lines from check_post.py, plus dates)

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| BDB3 (the "3" warning) | slide 2 bignum note | MSX Decision 172/2026 (above) | "Perpetual Subordinated Bonds for Bank Dhofar (BDB3)" |
| AT1 / Tier 1 (the "1" warnings) | slide 3 headline and list, caption, alt text | Bank Dhofar letter (above) | "Additional Tier 1 perpetual capital securities (the "AT1 Bonds")" |
| 154 مليون ريال عُماني | caption, Arabic paragraph | MSX Decision 172/2026 (above) | "OMR 154,000,000" / "154,000,000 ر.ع" |
| 132 and 33 kV | slide 4 list | ONEIC letter (above) | "Framework Agreement for 132 & 33 kV Overhead Line (OHL) and Sub-Station (SS) Projects for North & South Oman Off Plot Area" |
| 172/2026, effective 17 Dec | slide 2 note, caption | MSX Decision 172/2026 (above) | "Administrative Decision (172/2026)"; "This decision shall be effective as of Thursday 17/12/2026" |
| 22 Dec (Oman Oil Marketing) | slide 5 list | https://fsa.gov.om/Home/AGMs?year=2026 (fetched in this run) | "OMAN OIL MARKETING SAOG, Ordinary General Meeting, 2026-12-22 16:00, Upcoming, online" (the only entry listed) |
| 20 Oct | slide 1, caption | snapshot `history.msx30` (above) | 20 Oct 2026 close 7,554.292 |
| 16 Dec / 17 Dec 2026 | notes, caption source line | post date and disclosure dates | — |

## Other facts typed as text

| Fact | Where | Source | Value at source |
| --- | --- | --- | --- |
| Bonds are "placed privately" / "raised privately" / اكتتاب خاص | slide 2 | Bank Dhofar letter (above) | "by way of private placement to investors" / "عن طريق الاكتتاب الخاص للمستثمرين" |
| FSA and Central Bank of Oman approved the issue (attributed to Bank Dhofar) | slide 2 note | Bank Dhofar letter (above) | "has received the approvals of both the Financial Services Authority and the Central Bank of Oman" |
| Listed on the Bonds and Sukuk market from today | slides 1, 2, caption | MSX Decision 172/2026 (above) | "Article (1): The bonds shall be listed in the Bonds and Sukuk." effective 17/12/2026 |
| Perpetual = no fixed repayment date | slide 3, caption | Decision 172/2026 title ("Perpetual Subordinated Bonds"); Bank Dhofar's earlier AT1 prospectus, [Dec 2023](https://www.bankdhofar.com/media/4b4jnb2h/bd-at1-prospectus-en-_-dec-2023.pdf) | prospectus: "Perpetual capital securities qualifying as an Additional Tier I Capital Instrument under CBO guidelines"; "no fixed or final redemption date" (from the fetched summary of the conditions) |
| AT1 counts toward the capital a bank must keep under CBO rules | slide 3 | same prospectus | "qualifying as an Additional Tier I Capital Instrument under CBO guidelines"; references CBO "Guidelines on Regulatory Capital under Basel III" |
| Subordinated = paid after depositors and ordinary creditors | slide 3, caption (EN and AR) | Decision 172/2026 title ("Subordinated"); prospectus definitions | "Senior Obligations: All unsubordinated payment obligations of the Bank (including deposit holders and general creditors)"; the bonds rank junior to Senior Obligations |
| Per-bond face value **not used** | — | Decision 172/2026 | English text says "OMR 100 per bond", Arabic says "1000 ر.ع للسند"; 154,000,000 / 154,000 = 1,000, so the English is likely a typo. Left out. |
| ONES framework deal from PDO, north and south Oman, no value given, revenue depends on work orders | slide 4, caption | ONEIC letter (above) | "Petroleum Development Oman has awarded the Company, on 15/12/2026, Framework Agreement..."; "The financial impact will depend on the scope and value of work orders issued under the agreement" (no contract value stated) |
| Oman Cement named Abdullah Al Siyabi investor relations manager | slide 4 | [Oman Cement letter](https://www.msx.om/msmdocs/images/newsdocs/OCOI-15122026-58.pdf), dated 15 Dec 2026, posted on MSX 16 Dec 16:53 | "the appointment of Mr. Abdullah Al Siyabi as Investor Relations Manager" |
| Brent higher "on supply worries after tanker attacks in the Middle East" | slide 5 | Reuters (above) | "fresh attacks on tankers in the Middle East revived concerns about disruptions to supplies"; also "a surprise drawdown in US crude inventories" |
| ProMeritum opening its first office outside the UK at IFC Oman | slide 5 | [Times of Oman, by ONA, 16 Dec 2026 15:34](https://timesofoman.com/article/180442-oman-investment-authority-attracts-british-hedge-fund-promeritum) | OIA attracted British hedge fund ProMeritum Investment Management "to open its first office outside the UK at IFC Oman"; first hedge fund to start operations in Oman |
| No dividend cut-off dates today | slides 1, 5, caption | https://www.msx.om/dividends.aspx (`MasterList` for 2026 and 2027, fetched in this run) | last dated cut-off BACS 10 Dec 2026; next dated OETI 1 Mar 2027; BWPC and PHPC "JAN 2027"; none on 17 Dec |
| No general meetings today | slides 1, 5, caption | FSA AGM list (above) | only upcoming entry is 22 Dec |

## Disclosures since Wednesday's close (checked 09:15 Muscat)

From https://www.msx.om/calendar-news.aspx?t=1&fr=12&to=12&ye=2026 and the company RSS: Bank Dhofar AT1 issue (16 Dec 19:46), ONEIC tender award (16 Dec 16:56), Oman Cement IR appointment (16 Dec 16:53), plus routine fund NAV notices (17 Dec 07:38–07:44). Circulars (https://www.msx.om/calendar-news.aspx?t=3&fr=12&to=12&ye=2026): Decision 172/2026 (17 Dec 08:54) is the only new one since the close; C-52 (Shariah list, 16 Dec 10:05) came before it and was covered on 16 Dec.

The two most material (Bank Dhofar letter with MSX Decision 172/2026, and the ONEIC letter) were opened and read in full; both are scanned images and were read from the rendered pages.

14-day check: Bank Dhofar, Oman National Engineering & Investment, Oman Cement, ProMeritum/OIA and AT1 bonds do not appear in any post on `main` or on an open post branch from the last 14 days. (Ominvest's perpetual sukuk delisting was mentioned on 14 Dec; today's item is a different issuer and instrument.)
