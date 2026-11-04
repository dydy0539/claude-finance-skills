# Market reference for BDC

Use the section for the stock's home market. For cross-market peer baskets, compute each peer's return in its own currency against its own home index, and flag FX separately when the currency moved a lot over the window (e.g., yen or won swings can make a local-currency loss look very different in USD).

Secondary-source caveat applies everywhere: aggregator consensus, valuation-history and short-interest pages vary in coverage and freshness — always note the source and as-of date. For valuation history and peer multiples, **MarketScreener is the first source in every market** (it covers the US, Japan, Korea, Taiwan, China/HK and Europe — see SKILL.md Step 1). The "Valuation history" lines below are fallbacks for when a company or metric is missing there. If none has a band for a metric, mark it unavailable rather than rebuilding it by hand.

## United States
- **Market index:** S&P 500; Nasdaq-100 for large-cap tech; Russell 2000 for small caps.
- **Sector/industry:** SPDR sector ETFs (XLK, XLF, XLY, XLV, XLI, XLE…) for broad sectors; industry ETFs when closer — SMH/SOXX (semis), IGV (software), XBI (biotech), KRE (regional banks), XRT (retail), ITB/XHB (homebuilders), TAN (solar), etc.
- **Primary disclosures:** SEC EDGAR (8-K with earnings release, 10-Q/10-K), company IR for transcripts and decks.
- **Short interest:** exchange/FINRA twice-monthly data; % of float and days to cover via secondary sites. Activist short reports (Hindenburg-style) are worth an explicit search.
- **Execution signals:** quarterly guidance raises/cuts are the main event; pre-announcements (negative) are a strong signal.
- **Valuation history:** macrotrends (long P/E, P/B, P/S history), stockanalysis.com (ratios by year/quarter), GuruFocus (historical ranges and medians), Morningstar; sector multiples from SPDR/iShares ETF pages or S&P/FactSet earnings insight notes.

## Japan
- **Market index:** TOPIX (preferred for attribution), Nikkei 225; TSE Growth Market 250 for small/growth names.
- **Sector/industry:** TOPIX-17 sector indices or TOPIX-33 industry indices.
- **Primary disclosures:** TDnet (決算短信 tanshin, forecast revisions), EDINET (有価証券報告書), company IR. Tanshin is often Japanese-first; English versions may lag.
- **Positioning:** margin trading balances (信用買い残 / 信用売り残 and the ratio 信用倍率), weekly; JSF lending balances (貸借残); short-selling position reports (≥0.5% of shares) published via JPX — these name the holder.
- **Execution signals:** most companies give a full-year forecast (会社予想); **forecast revisions** (上方修正 / 下方修正) are the core signal. Mid-term plan (中期経営計画) target changes matter too. Fiscal years mostly end in March.
- **Consensus:** QUICK and IFIS consensus, usually seen via Nikkei, Kabutan, Minkabu.
- **Valuation history:** Kabutan and Minkabu (PER/PBR, with company-forecast-based forward PER), Buffett Code (multi-year PER/PBR/PSR), Nikkei; TOPIX and sector PER/PBR from JPX monthly statistics. Japanese "PER" usually uses the company forecast, not consensus — say which.

## South Korea
- **Market index:** KOSPI; KOSDAQ for small/growth names.
- **Sector/industry:** KRX sector indices (e.g., KRX Semiconductor, KRX Secondary Battery) or the relevant KOSPI 200 sector index.
- **Primary disclosures:** DART (dart.fss.or.kr), KIND; preliminary earnings (잠정실적) for large caps before full results.
- **Positioning:** foreign and institutional net buying/selling (외국인/기관 순매수) is often the main driver — check the trend over the window. Short-selling balance (공매도 잔고) via KRX — note the full short-selling ban ran from November 2023 until it resumed in March 2025, so comparisons spanning that period are distorted. Retail margin debt (신용융자) for crowded names.
- **Execution signals:** many Korean companies give no formal guidance; use preliminary earnings vs. consensus and call commentary.
- **Consensus:** FnGuide (via local press such as Hankyung, Maeil).
- **Valuation history:** Naver Finance and FnGuide company pages (PER/PBR history and band charts, 12M forward PER); KRX data for KOSPI/sector PER and PBR.

## Taiwan
- **Market index:** TAIEX; TPEx index for OTC-listed names.
- **Sector/industry:** TWSE sector indices (Semiconductor, Electronics, Electronic Components, etc.).
- **Primary disclosures:** MOPS (mops.twse.com.tw) — **monthly revenue is published by the 10th of the following month** and is the first execution check for any Taiwan name; quarterly results and investor conference materials.
- **Positioning:** three major institutional investors' net buying/selling (三大法人), especially foreign investors; margin short balance (融券) and securities-borrowing short sales (借券賣出).
- **Execution signals:** monthly revenue YoY/MoM trend; quarterly guidance where given (often qualitative except for the largest names).
- **Valuation history:** Goodinfo.tw PER and PBR river charts (本益比河流圖 / 股價淨值比河流圖) give the band directly; TWSE publishes daily PER/PBR/dividend yield per stock and sector averages.

## China A-shares
- **Market index:** CSI 300; CSI 500/1000 for mid/small caps; STAR 50 and ChiNext for growth/tech.
- **Sector/industry:** Shenwan (SW) industry indices.
- **Primary disclosures:** CNInfo (cninfo.com.cn), SSE/SZSE announcements. **Preliminary results notices (业绩预告)** are mandatory when profits change sharply and are a key early signal.
- **Positioning:** margin financing and securities lending balances (融资融券); short selling is a minor channel. Stock Connect northbound real-time net-flow data has not been published since 2024 — use quarterly Stock Connect holdings instead. Policy and regulatory actions are frequent drivers; check for them explicitly.
- **Execution signals:** formal guidance is rare; use preliminary notices, quarterly reports, and order/contract announcements.
- **Valuation history:** Eastmoney (东方财富) and Lixinger (理杏仁) for PE-TTM/PB/PS history with percentile (分位数); CSI and Shenwan industry valuation tables for sector multiples.

## Hong Kong (H-shares and HK listings)
- **Market index:** Hang Seng Index; HSCEI for H-shares; Hang Seng Tech for internet/tech.
- **Primary disclosures:** HKEXnews. Profit warnings and positive profit alerts are mandatory inside-information disclosures.
- **Positioning:** daily short-selling turnover (HKEX); aggregated reportable short positions (SFC, weekly with a lag); southbound flows via Stock Connect.
- **Valuation history:** AASTOCKS and Eastmoney HK pages for P/E and P/B history; Hang Seng Indexes factsheets for index P/E and yield.

## Europe
- **Market index:** STOXX Europe 600; home index too (DAX, CAC 40, FTSE 100/250, SMI, AEX, FTSE MIB, IBEX).
- **Sector/industry:** STOXX Europe 600 sector indices.
- **Primary disclosures:** company IR; RNS for UK; national regulator filings.
- **Positioning:** disclosed net short positions ≥0.5% of share capital are published by national regulators (FCA, BaFin, AMF, CONSOB, AFM, CNMV) and **name the funds** — check who is short and whether positions grew during the drawdown.
- **Execution signals:** full-year guidance changes and profit warnings; capital markets day target changes.
- **Valuation history:** stockanalysis.com and GuruFocus cover most large European listings; MarketScreener for forward P/E and EV ratios; STOXX index factsheets for sector multiples.

## ADRs and dual listings
Use the primary listing for attribution against the home index. Mention ADR-specific effects (ADR premium/discount, US-hours trading on overnight news) only if they matter to the step-down timeline.
