# Fact check: 2026-12-13-closing-bell

All market numbers come from `snapshot.json` (MSX Market Watch, as of 13 Dec 2026 15:00, status Closed; "Daily Statistics 13-12-2026" published 15:29) through refs. `check_post.py` reports 0 typed numbers. The numbers below come from outside Market Watch and sit in `snapshot.json` under `extra`.

| Number | Where | Source | Value at source |
| --- | --- | --- | --- |
| 46.28% (`extra.lifters_weight`) | slide 2 note, caption (EN and AR) | [MSX 30 components, 13 Dec 2026](https://www.msx.om/components.aspx) | Weights: OTEL 9.9710, OQEP 9.8500, BKSB 9.5370, OQGN 9.0920, OQBI 7.8280; sum 46.278 |
| 17 Nov (`extra.prev_higher_close`) | slide 1 callout (EN and AR), caption (EN and AR) | [MSX 30 daily history](https://www.msx.om/trend-chart.aspx), in `history.msx30` | 17 Nov 2026 close 7,356.386 is the last close at or above today's 7,345.940; every close from 18 Nov to 10 Dec is lower |
| 9 MW (`extra.rcci_whr_mw`) | slide 6 (EN and AR) | [Raysut Cement disclosure, 10 Dec 2026](https://www.msx.om/msmdocs/images/newsdocs/RCCI-10122026-36.pdf) | "its 9 MW Waste Heat Recovery (WHR) project at its Salalah plant" |
| OMR 11.1m (`extra.rcci_whr_investment`) | slide 6 (EN and AR) | same PDF | "total investment of approximately OMR 11.10 million" |
| OMR 5,000 (`extra.thin_trade_omr`) | slide 3 callout | `config.json` `thin_trade_omr` (house rule 5) | 5000 |

## Claims checked

- **Fallers beat risers:** `market.down` 29 against `market.up` 25 (17 unchanged, 71 securities traded). Breadth includes funds and sukuk: Jabal Reif fund (JREF) is in the gainers list and Bank Nizwa Sukuk (NSUK) in the losers list.
- **Inside the MSX 30, 13 rose and 12 fell:** `indices.MSX30.up` and `.down`; the components page agrees (13 up, 12 down, 5 flat, counting Ahli Bank, which did not trade).
- **"Weights its members by size" / "Five big members":** the components page lists each member's free-float market cap and weight. The five on slide 2 are five of the six largest weights (Bank Muscat, 9.839%, is the other, and it fell 0.24%). Weight times change for these five comes to about 0.82 percentage points, against the index's 0.81% rise, so "a few big risers can lift it" holds. This is my own estimate from the MSX weights and is not printed as a number.
- **Five of six top movers traded under OMR 5,000:** Taageer Finance OMR 11.1, Oman Qatar Insurance OMR 525, Al Hassan Engineering OMR 500, Majan College OMR 916, Sharqiyah Desalination OMR 48.675. Raysut Cement traded OMR 83,603.8.
- **No disclosure explains the moves:** I read the MSX company news (snapshot.aspx SnapNews / company-news.aspx) for all six. TFCI, OQIC and SHRQ have nothing since October. HECI has nothing since May 2024. RCCI's 10 Dec disclosure (the WHR project) says nothing about the share price. BACS's 10 Dec AGM resolutions approved a 7.7 baiza cash dividend and bonus shares (2 for every 33) for holders as of the AGM date (MSX dividends cutoff: 10 Dec 2026). That says nothing about the price either, but today was its first session after the cutoff, so the fall may be an entitlement adjustment. I did not say so because I could not confirm it.
- **Four of the five most traded closed higher:** OTEL +1.44%, ASCO +1.88%, OQBI +3.57%, BKSB +1.14%; BKMB -0.24%.
- **Services led the sectors; Financial and Industry almost flat:** SINSI +0.56%, MSXSI +0.35%, BKINV +0.04%, INDSI +0.01%.
- **Oman Arab Bank:** [OAB disclosure, published on MSX 13 Dec 2026](https://www.msx.om/msmdocs/images/newsdocs/OAB-13122026-52.pdf): "Mr. Ali Al Mani submitted his resignation as Chief Executive Officer of AIB on 10 December 2026 to assume his new role as Chief Executive Officer of Oman Arab Bank SAOG." OAB calls itself "the principal shareholder of alizz islamic bank SAOC". The post does not connect this to OAB's -2.17% move.
