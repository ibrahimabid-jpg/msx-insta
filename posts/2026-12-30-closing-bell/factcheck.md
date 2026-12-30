# Fact check: 2026-12-30-closing-bell

Market numbers come from `snapshot.json` through refs: MSX Market Watch (https://www.msx.om/market-watch-custom.aspx, status Closed, as of 2026-12-30 03:00 PM, fetched 30 Dec 15:47 Muscat) and the MSX 30 daily history feed (https://www.msx.om/trend-chart.aspx, last row 29 Dec). MSX published "Daily Statistics 30-12-2026" at 15:23 (`daily_statistics_published` true). Checked with `--expect-date 2026-12-30`.

**Trading day.** Wednesday 30 Dec is not on https://www.msx.om/exchange-holidays.aspx (rendered 30 Dec ~15:55 Muscat; its 2026 list ends with National Day Holiday, 25 Nov, 2 days). Market Watch shows 4,150 trades today.

**Cross-check against the Daily Statistics PDF** (https://www.msx.om/msmdocs/downloads/en_1798629781857_Daily%20Statistics%20-%2030-12-2026.pdf, linked from https://www.msx.om/downloads.aspx?b1=Publications&b2=Daily-Publications&c=3&ti=Daily-Publications, opened this run): MSX 30 7,513.33, +42.36 points, +0.57% (overview: 0.567%); total turnover 55,418,973 (29 Dec 35,898,799, +54.38%); trades 4,150; sector indices Financial +0.59%, Industry +0.86%, Services +0.52%, Shariah +0.71%; top 5 by value OTEL 13,315,248, OQEP 10,951,320, ASCO 9,255,433, OQGN 4,506,720, OQBI 4,444,076; top by volume ASCO 39,834,995 (24.47% of shares traded). All match the snapshot refs used. MSX 30 check: 7,470.968 (29 Dec, `history.msx30`) + 42.364 = 7,513.332 = `market.msx30`.

**Two snapshot problems found and avoided.**
1. `price_omr` in the snapshot is the last-trade price ("Last Pr"), not the official close. Official closes from the Daily Price Bulletin (https://www.msx.om/msmdocs/downloads/en_1798630187865_DailyTrading%20Price%20New.xlsx, opened this run) differ for some stocks: OQEP close 0.458 vs last trade 0.454; OTEL 1.364 vs 1.365; AMAT 0.100 vs 0.102; RCCI 0.170 vs 0.171. So no slide uses `price_omr`; the two prices shown come from `extra.close` (bulletin closes).
2. Aman Real Estate (AMAN, a real estate fund): Market Watch says -2.00%; the Daily Statistics top-5 losers and the Price Bulletin both say -4.00% (0.048, previous 0.050). Slide 4 lists company shares only, so AMAN is not shown and the disagreement does not reach the post. Worth fixing in `msx_snapshot.py` (owner).

All % changes and turnovers used for the six movers and the top five by value match the Price Bulletin exactly (OCCI +8.89%, 1,027.6; OUIC +4.19%, 89,007.75; RCCI +3.66%, 112,187.445; SMNP -4.32%, 3,712.85; AMAT -3.85%, 84,208.799; TFCI -1.85%, 1,462.466; volumes OTEL 9,771,147, OQEP 24,031,371, ASCO 39,834,995, OQGN 21,094,851, OQBI 19,842,197).

## Numbers in `extra` (referenced)

| Number | Where | Source / working |
| --- | --- | --- |
| +28.07% in 2026 so far (`extra.ytd.value` 28.0652) | slide 1 stats, caption (EN, AR) | 7,513.332 / 5,866.801 (31 Dec 2025, `periods.ytd.start_close`) - 1 |
| Asyad weight 4.59% (`extra.asco.weight_pct` 4.589) | slide 2 stats | https://www.msx.om/components.aspx (rendered 30 Dec ~15:55): ASCO Company Weight % 4.5890 |
| "More than a quarter of the index's gain"; Bank Muscat and Ominvest next (`extra.pull`) | slide 2 text (EN, AR), caption (EN, AR) | components.aspx weight x today's % change: ASCO 4.589 x 3.51% = +0.161 pp; BKMB 10.224 x 0.73% = +0.075; OMVS 3.532 x 1.97% = +0.070; next OCAI +0.052. Sum over all 30 members +0.571% vs actual +0.567%. 0.161 / 0.567 = 28% (0.161 / 0.571 = 28%), so "more than a quarter" holds either way |
| 16 members rose, 4 fell (`extra.pull.members_up/down`) | slide 2 callout (EN, AR) | components.aspx: 16 up, 4 down, 10 flat (JREF, SUWP, BATP did not trade). Market Watch MSX30 index row agrees: up 16, down 4 |
| 39.8m shares (`extra.asco.shares_m` 39.834995) | caption | Price Bulletin and Daily Statistics: ASYAD SHIPPING volume 39,834,995, top by volume |
| OMR 1.364 and OMR 0.236 (`extra.close.OTEL`, `extra.close.ASCO`) | slide 5 callout (EN, AR) | Price Bulletin "Close Pr.": OMAN TELECOM 1.364, ASYAD SHIPPING 0.236; Daily Statistics top-5-by-value closing prices agree |
| OMR 5,000 thin-trade line (`extra.thin.limit_omr`) | slide 4 callout | `config.json` `thin_trade_omr` (house rule 5). Under 5,000: OCCI 1,027.6; TFCI 1,462.466; SMNP 3,712.85. Over: OUIC, RCCI, AMAT. So "three" |
| Al Ramz Capital (`extra.omvs.provider`) | slide 6 callout | Ominvest disclosure (below) |

## Typed numbers flagged by check_post.py

| Number | Where | Source / value at source |
| --- | --- | --- |
| 4 (4 يناير 2027) | slide 6 callout, Arabic | Ominvest disclosure https://www.msx.om/msmdocs/images/newsdocs/OMVS-30122026-12.pdf: "Al Ramz Capital will commence trading in Ominvest shares independently from 4 January 2027"; Arabic text "اعتباراً من ٤ يناير ٢٠٢٧م" |
| 30 (30 ديسمبر 2027) | slide 6 callout, Arabic | same disclosure: "until the close of trading on 30 December 2027"; Arabic "بتاريخ ٣٠ ديسمبر ٢٠٢٧م" |
| 20 (منذ 20 أكتوبر) | caption, Arabic | `history.msx30`: the last close above 7,513.332 was 7,554.292 on 20 Oct 2026; every close from 21 Oct to 29 Dec is lower (highest 7,510.811 on 27 Dec) |

English dates ("20 Oct", "4 Jan 2027", "30 Dec 2027", "3 Dec") are allowed by the checker and come from the same sources; "3 Dec" is Asyad Shipping's latest MSX disclosure ("Asyad Shipping Company Expands its LNG Fleet", 3 Dec 2026 08:17, https://www.msx.om/company-news.aspx?s=ASCO&y=&f=&t=&i=all).

## Other facts typed as text

| Fact | Where | Source |
| --- | --- | --- |
| "Best close of December"; "highest close since 20 Oct" | slide 1 headline and note, caption, alt text | `history.msx30`: December closes 1-29 Dec peak at 7,510.811 (27 Dec) < 7,513.332; last higher close 7,554.292 on 20 Oct |
| "One session left in 2026"; "Thursday's close, the last of 2026" | slide 1 subhead, slide 6 note, caption | exchange-holidays.aspx (above): no holiday after 25 Nov; Thu 31 Dec is the only Sun-Thu session left |
| "Every sector index rose" | slide 3 headline, caption | `indices`: INDSI +0.86%, MSXSI +0.71%, BKINV +0.59%, SINSI +0.52%; Daily Statistics agrees |
| "Rose, fell and flat count every traded security, including bonds and funds" | slide 3 note | 31 + 13 + 23 = 67 = `market.traded_securities`; Daily Statistics shows bonds and sukuk traded today (2,207,390 units, OMR 2,207,251) |
| "No MSX disclosure explains" Asyad's move or any of the six | slide 2 callout, slide 4 callout, caption | MSX company news JSON per symbol (https://www.msx.om/company-news.aspx?s=SYMBOL&y=&f=&t=&i=all, fetched 30 Dec ~15:55): latest items ASCO 3 Dec (LNG fleet), OCCI 14 Oct (Q3 preliminary), OUIC 1 Nov (board resolutions), RCCI 21 Dec (settlement with Integrated Gas Co.), SMNP 9 Nov (board resolutions), AMAT 26 Oct (board resolutions), TFCI 31 Oct (board resolutions). Today's company RSS: only fund NAVs, OMVS (liquidity provider), OETI (board secretary change) and SAHS (unaudited results to 30 Nov 2026). A web search for Asyad Shipping news today found nothing explaining the move |
| Slide 4 shows company shares only | slide 4 table title | Top 3 gainers OCCI, OUIC, RCCI are shares. Losers: SMNP, AMAN (a fund, skipped), AMAT, then TFCI. "SMN Power Holding" typed to fix the snapshot's "Smn"; Arabic names from the snapshot |
| Oman Telecom "drew the most money from fewer shares" | slide 5 callout (EN, AR) | OTEL OMR 13.3m on 9,771,147 shares vs ASCO OMR 9.3m on 39,834,995 shares (table refs) |
| Liquidity provider: "a licensed firm a company hires to help keep its shares available to trade"; liquidity "how easily shares change hands" | slide 6 text (EN, AR), caption | https://www.msx.om/MarketMaking.aspx?p=lpb (rendered this run): a liquidity provider needs a market maker licence from the Financial Services Authority and "shall conclude a liquidity Provision contract with the issuing entity". Times of Oman (ONA), 14 Jan 2024, https://timesofoman.com/article/140819-msx-launches-new-liquidity-provider-services: the service aims "to maintain the availability of shares for purchase and shares for sale". Ominvest disclosure: aims "to enhance the liquidity of Ominvest's shares" |
| Ominvest appointed Al Ramz Capital; trading from 4 Jan 2027 to 30 Dec 2027; "the disclosure does not mention the share price" | slide 6 headline and callout, caption | Ominvest disclosure (scanned PDF, read as an image this run), posted on MSX 30 Dec 09:53: agreement effective one year from 1 Jan 2027 under MSX Resolution 73/2023; MSX approval 29 Dec 2026. It says nothing about the share price. Ominvest +1.97% (`ticker.OMVS.change_pct`; Price Bulletin 0.414 vs 0.406) |
| "Wednesday"; "tomorrow's open" (Thursday) | slide 1, closing slide, caption | 30 Dec 2026 is a Wednesday; 31 Dec is a trading day |

## 14-day check

Read captions of the last 10 posts (post branches 25-30 Dec) and the hooks of closing-bell posts back to 16 Dec. Not used before: what a liquidity provider is; shares traded vs money traded; Asyad Shipping (not featured in any post since 12 Dec). Ominvest appeared only in passing (14 and 23 Dec). Repeated only as context: "highest close since 20 Oct" (16, 24, 27 Dec; today's new fact is the best close of December), breadth (20 Dec, here a stat row), index weights (21 and 29 Dec, here applied to one stock), thin trades (24, 28, 29 Dec, a callout only).

## Song

`song_options.py --slot closing-bell` (pool refreshed 27 Dec, 3 days ago, no refresh needed). Picked "Break My Stride" (`[fits]`, a winning streak; last used 22 Dec, 8 days ago): the index shook off Tuesday's dip for its best close of December. Backup "golden hour (piano instrumental)" (never used). Neither is today's before-the-bell song (Every Breath You Take) or its backup (Them Changes).
