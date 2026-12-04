# Affirm Holdings (AFRM) — Company-Specific Module

Read this module when analyzing Affirm earnings. It extends the core earnings-analysis skill with BNPL-specific operating metrics (GMV, consumer engagement, take rate), credit-quality tracking, the funding pipeline, the RLTC unit-economics framework, and product-adoption dynamics unique to Affirm's model.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per AFRM4") instead of restating it. For AFRM the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Thesis pillars and scoring rubric | **AFRM Thesis Tracker** (rubric only — no separate scorecard renders) | AFRM11 applies it |
| GMV, active consumers, transactions per consumer, repeat rate, AOV | **AFRM1** | reference only |
| Revenue-line table (merchant network / interest / card network / other) | **core 3d** (AFRM2a supplies the rows and reads — no second table) | — |
| Take rate and the causes of take-rate compression / expansion | **AFRM2** | AFRM3c points here for the 0% APR take-rate effect |
| Product GMV mix, Affirm Card, 0% APR programs, new products (incl. international, ML underwriting) | **AFRM3** | 3j does not repeat international / ML items |
| Delinquency, losses, provisions, allowance coverage, vintages, credit seasonality | **AFRM4** | — |
| Funding capacity, partners, ABS execution, cost of funds (and its RLTC effect) | **AFRM5** | AFRM6 points here for cost-of-funds |
| RLTC decomposition and RLTC/GMV reads | **AFRM6** | RLTC guidance rows go to core 3e per AFRM6c |
| Merchant counts, verticals, top-merchant concentration (Amazon / Shopify) | **AFRM7** | AFRM1 points here for concentration |
| Adj / GAAP operating income, net income, EPS | **core 3b**, annotated per AFRM8a | — |
| Opex leverage by line | **AFRM8b** | — |
| SBC, share count, dilution regime | **AFRM Dilution & Share-Count Notes** (core 3g renders the tables) | AFRM8c points there |
| FCF (portfolio flows stripped) | **core 3g**, per AFRM8e instruction | — |
| Competitive and regulatory watch | **AFRM9** | — |
| Guidance table, forward IOMA | **core 3e**, annotated per AFRM6c (no separate module table) | — |
| Catch-all items | **core 3j**, with AFRM10's prompts folded into the same list | — |
| Bottom line | **AFRM11 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated FY2025 / Q4 FY25 (June 2025 FYE) — re-verify every print

Keep every hard-coded number here and nowhere else; update this block when a new print is analyzed. Sections describe *what to look for*, not last quarter's values.

- **Profitability:** first full-year operating income in FY2025 — ~$118M, ~10% margin. Market debate has moved from "ever profitable?" to "sustainable and expanding?"
- **Affirm Card:** recent GMV growth run-rate ~135% YoY.
- **0% APR:** recent growth run-rate 60%+, outpacing the platform.
- **Funding:** total capacity $26B+, growing ~55% YoY; 20+ unique ABS offerings and $10B+ cumulative issuance; historical forward-flow partners include New York Life, Prudential, Liberty Mutual, CPPIB.
- **Merchants:** 478K active merchants, +42% YoY.
- **Credit:** loan modification rate 0.17% in FY2025 vs 0.64% in FY2024; historical 30+ day DQ range 2–4% (roughly 3–4x lower than traditional credit cards).
- **Historical healthy bands (calibration):** network take rate ~3.0–3.5%; RLTC/GMV ~3.5–4.5%; repeat rate >90% healthy / <85% flag; NCO rate <5% of average loans.
- **Competitive / regulatory dates:** Apple wound down Apple Pay Later mid-2024 and shifted to partnering with Affirm and others via Apple Pay; CFPB 2024 interpretive rule classified BNPL lenders as credit-card providers (dispute-resolution and refund requirements); Klarna IPO targeted 2025–2026; UK FCA BNPL regulation pending.
- **Capital structure:** no active buyback program; no convertible debt outstanding (verify each quarter in the 10-Q).

---

## Affirm Context

Affirm is a buy-now-pay-later (BNPL) platform that underwrites consumer point-of-sale loans across e-commerce and in-store merchants. Unlike credit cards: no late fees, no deferred interest, no revolving balances — each loan has a fixed schedule with total cost disclosed upfront.

**Structural characteristics (each owned by the section named):**

- **GMV is the top-line KPI, not revenue** — revenue ≈ GMV × take rate. GMV growth is the headline (AFRM1); take rate is the unit-economics metric (AFRM2).
- **Two-sided network** — consumer acquisition feeds merchant value (approval rates, AOV, repeat purchases); merchant breadth feeds consumer utility. Both sides must grow (AFRM1 / AFRM7).
- **Affirm holds credit risk** — it underwrites every transaction and bears the losses; credit quality is the structural constraint on growth, not a line item (AFRM4).
- **Funding-dependent origination** — warehouse / ABS / forward-flow stack and its cost set unit economics (AFRM5 → AFRM6).

**Three thesis pillars** (statements and rubric in the Thesis Tracker; verdicts in AFRM11): (A) GMV growth + consumer flywheel — AFRM1, AFRM3, AFRM7; (B) credit quality + funding durability — AFRM4, AFRM5; (C) profitable unit economics at scale — AFRM2, AFRM6, AFRM8.

---

## Affirm Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Affirm) | Owner |
|---|---|---|
| **Merchant network revenue** | Fees charged to merchants as a % of GMV at checkout — the core take-rate line. | 3d / AFRM2 |
| **Interest income** | Interest on loans held on Affirm's balance sheet (not sold / securitized); grows with portfolio size and mix toward longer-duration interest-bearing products. | 3d / AFRM2 |
| **Card network revenue** | Interchange and network fees from the Affirm Card (Visa-branded debit card converting any purchase into an installment plan after the fact); did not exist pre-FY2023 — purely incremental. | 3d / AFRM3b |
| **GMV** | Gross merchandise volume — total dollar value of transactions on the platform. | AFRM1 |
| **Network take rate** | Total revenue ÷ GMV; **merchant fee take rate** = merchant network revenue ÷ GMV. | AFRM2 |
| **RLTC** | Revenue Less Transaction Costs — revenue minus loss on loan purchase commitments, provision, funding costs, processing & servicing; the gross-contribution margin per $ of GMV before opex. | AFRM6 |
| **Fiscal year** | Ends June 30. Q1 = Jul–Sep, Q2 = Oct–Dec (holiday, seasonally strongest GMV), Q3 = Jan–Mar, Q4 = Apr–Jun. | AFRM4 (credit lag) |
| **Guidance cadence** | Next-quarter and full-year guides on GMV, revenue, RLTC, and adjusted operating income / loss. No subscriber or user-count guidance. | 3e / AFRM6c |

---

## AFRM Thesis Tracker (rubric — applied in AFRM11; no separate scorecard renders)

**The point of this report is to verify or falsify the three-pillar AFRM thesis.** The pillar statements and rubric below are the scoring standard; the verdict table itself is AFRM11 (written once, in Step 4's slot). Valuation is intentionally out of scope.

| Pillar | Statement |
|---|---|
| **A. GMV growth + consumer flywheel** | High GMV growth driven by both new consumer acquisition and deepening engagement (rising transactions per active consumer, repeat rate >90%), with the Affirm Card accelerating the shift from checkout-only to always-on BNPL wallet. |
| **B. Credit quality + funding durability** | Disciplined underwriting with stable-to-improving delinquency and loss rates, while diversifying and scaling the funding pipeline (warehouse, ABS, forward-flow) at declining cost of funds. |
| **C. Profitable unit economics at scale** | RLTC/GMV stable or expanding, operating leverage emerging as GMV scales, and a credible, on-track path to sustained GAAP profitability. |

**Scoring rubric:**

| Pillar | Evidence lives in | [+] Positive | [~] Mixed | [-] Negative |
|---|---|---|---|---|
| A | AFRM1, AFRM3, AFRM7 | GMV ≥20% YoY; active consumers double-digit; transactions per consumer rising; repeat rate >90%; Card GMV triple-digit and driving frequency; merchant count expanding into new verticals | Either GMV growth or consumer metrics softening, not both (e.g. GMV low-teens but transactions per consumer rising; or GMV strong but Card decelerating meaningfully) | GMV <15% AND engagement flattening / declining (transactions per consumer flat, repeat rate dropping); Card stalling; merchant churn or concentration surfacing |
| B | AFRM4, AFRM5 | 30+ DQ stable or down YoY; provision/GMV stable or down; NCO below the calibration band; funding capacity growing faster than originations; tight ABS spreads; forward-flow partners expanding; cost of funds flat or down | DQ ticking up modestly but inside Affirm's stated range, OR capacity adequate but cost of funds rising, OR one channel stressed while others compensate — with a credible management explanation | DQ materially above prior year AND provision spiking AND/OR capacity tightening vs origination needs; ABS spreads widening sharply; any warehouse-line reduction or lost forward-flow partner; management hedging on credit |
| C | AFRM2, AFRM6, AFRM8 | RLTC/GMV stable or expanding; adj OI positive and growing; GAAP OI positive or losses narrowing fast; opex growing slower than revenue; SBC % of revenue falling | RLTC/GMV compressing modestly but explained by deliberate 0% APR mix or merchant-pricing investment with stabilization signaled; OR profitable but no leverage yet (opex in line with revenue) | RLTC/GMV compressing with no credible stabilization path; GAAP losses widening; opex outgrowing revenue; SBC burden rising; profitability timeline walked back |

**Composite rule:** all three [+] → thesis intact and strengthening; two [+] and one [~] → intact with one named watch item; any [-] → thesis challenged on that dimension, and AFRM11's close is reframed around the broken pillar and what must be true for it to recover.

---

## AFRM1. GMV, Active Consumers & Engagement

Top-of-funnel health. GMV is the headline KPI; consumer metrics explain what drives it.

### AFRM1a. GMV

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Total GMV | | | | |
| GMV ex-largest merchant (if disclosed) | | | | |

### AFRM1b. Consumer Metrics

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Active consumers (trailing 12-month) | | | | |
| Net new active consumers (quarter) | | | | |
| Transactions per active consumer | | | | |
| Total transactions | | | | |
| Repeat consumer rate (% of transactions from returning users) | | | | |

### AFRM1c. Engagement Reads

- **Transactions per active consumer rising YoY** = the flywheel is working — the single best proof-point for the always-on-wallet thesis (Card mechanics per AFRM3b).
- **Transactions per consumer flat or declining** = acquisition outpacing engagement, OR existing consumers pulling back — determine whether mix (many new one-time users) or behavioral.
- **Active consumers growing but GMV decelerating** = AOV declining, possibly Card / pay-in-4 cannibalizing higher-ticket longer-term loans; acceptable if frequency compensates.
- **Repeat rate** vs the healthy / flag bands in Reference Anchors.
- Top-merchant concentration is read in **AFRM7b**, not here.

---

## AFRM2. Revenue & Take Rate Decomposition

Revenue ≈ GMV × take rate; this section owns the take-rate read and what drives revenue growth relative to GMV growth.

### AFRM2a. Revenue Breakdown — rows for core 3d (no separate table)

Core 3d renders the revenue-line table for AFRM with rows **Merchant network revenue | Interest income | Card network revenue | Other revenue | Total revenue, net** and columns Result | YoY Δ% | % of total revenue | Driver — Press Release | Driver — Earnings Call. Reads under it:

- **Interest income growing faster than merchant revenue** = mix shifting toward interest-bearing loans held on balance sheet: more revenue per $ of GMV, but more credit risk and capital intensity — name the trade-off.
- **Card network revenue growing rapidly** = Card adoption scaling (adoption metrics per AFRM3b).

### AFRM2b. Take Rate

| Metric | Result | YoY Δ bps | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Network take rate (total revenue ÷ GMV) | | | | |
| Merchant fee take rate (merchant network rev ÷ GMV) | | | | |

### AFRM2c. Take Rate Reads (this section owns compression / expansion attribution)

- **Stable within the calibration band** = merchant economics holding as GMV scales.
- **Compressing** = attribute to (a) deliberate 0% APR merchant-subsidized mix (mechanically no interest income, only merchant fees — healthy if it drives GMV and merchant-fee revenue grows proportionally; this is the primary source of the street's take-rate debate), (b) merchant pricing pressure from competition (unhealthy), or (c) mix toward lower-take-rate verticals / merchants. Management typically frames compression as growth investment — test that.
- **Expanding** = pricing-power signal: higher merchant fees, richer interest income from longer-duration loans, or Card interchange adding a stream.

---

## AFRM3. Product Mix & Adoption

Affirm has evolved from single checkout financing to a multi-product platform; the mix drives take rate (AFRM2), credit profile (AFRM4), and engagement (AFRM1).

### AFRM3a. Product GMV Mix

| Product | GMV | % of Total GMV | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|---|
| 0% APR (merchant-subsidized) | | | | | |
| Interest-bearing (consumer-pays) | | | | | |
| Pay-in-4 / short-term (pay-in-X) | | | | | |
| Affirm Card | | | | | |
| Longer-term installments (6–60 months) | | | | | |

Categories overlap (Card transactions can be 0% APR or pay-in-4). Track whatever granularity Affirm discloses and note when categories do not sum to 100%.

### AFRM3b. Affirm Card Deep Dive

The most strategically important product for the flywheel: it converts Affirm from a checkout-only tool into an always-on BNPL wallet usable anywhere Visa is accepted.

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Affirm Card GMV | | | | |
| Affirm Card as % of total GMV | | | | |
| Active Affirm Cards (if disclosed) | | | | |
| Affirm Card transactions per cardholder | | | | |

**Reads:** Card GMV growing 100%+ = adoption accelerating, the primary frequency driver; decelerating below 50% = curve flattening — early-adopter saturation or product issues. Card % of GMV rising = shift to higher-frequency, lower-AOV transactions — positive for engagement; the take-rate effect (lower merchant fees, added interchange) is read in AFRM2c. Transactions per cardholder rising = used as a primary payment method.

### AFRM3c. 0% APR & Merchant-Subsidized Programs

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| 0% APR GMV | | | | |
| 0% APR as % of total GMV | | | | |
| Number of merchants offering 0% programs | | | | |

**Read:** 0% APR GMV growing faster than the platform = merchants find value subsidizing interest — bullish for merchant retention and positioning vs credit cards. The mechanical take-rate effect of rising 0% mix is AFRM2c's read.

### AFRM3d. New Product & Feature Tracking

Capture launches, feature additions, and strategic initiatives — for each: what it is, current scale if disclosed, management's framing:

- **Adaptive Checkout** (AI-driven personalized payment options at checkout)
- **Affirm Money** (high-yield savings)
- **International expansion** (UK, Canada, other markets) — early-stage; international GMV as % of total, new launches; acceleration or pull-back is directionally significant
- **In-store / offline adoption** (POS terminal integrations)
- **AI/ML underwriting** — proprietary per-transaction (not per-consumer) models; model deployments, approval-rate changes, new data sources — relevant to growth (approval → GMV) and to credit (AFRM4)

---

## AFRM4. Credit Quality & Loan Performance

The central risk section: a BNPL company that grows GMV by loosening underwriting is building on sand.

### AFRM4a. Delinquency & Loss Metrics

| Metric | Result | YoY Δ | Sequential Δ | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|---|
| 30+ day delinquency rate (% of loan portfolio) | | | | | |
| 60+ day delinquency rate (if disclosed) | | | | | |
| 90+ day delinquency rate (if disclosed) | | | | | |
| Net charge-off rate (annualized) | | | | | |
| Loan modification rate (% of outstanding principal) | | | | | |

### AFRM4b. Provision & Allowance

| Metric | Result | YoY Δ% | As % of GMV | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|---|
| Provision for credit losses | | | | | |
| Allowance for credit losses (balance sheet) | | | | | |
| Allowance as % of loans held for investment | | | | | |

### AFRM4c. Credit Quality Reads (this section owns credit seasonality)

- **Seasonality:** holiday-quarter (Q2) originations show losses 1–2 quarters later — YoY is the cleaner comparison; sequential direction matters for trend detection. Track both.
- **30+ DQ stable / declining YoY** = discipline holding as GMV scales (historical band in Reference Anchors).
- **30+ DQ rising YoY** = attribute to (a) macro deterioration, (b) deliberate mix into riskier cohorts for growth, or (c) seasoning of a fast-growing book — management usually differentiates; capture their explanation.
- **Loan modification rate declining** = consumers repaying on original terms.
- **Provision/GMV rising with DQ flat** = front-loading reserves (conservative, generally positive); with DQ rising = expected losses rising.
- **Allowance coverage (allowance ÷ 30+ DQ loans):** rising = bigger cushion; **declining coverage + rising DQ = significant red flag**.

### AFRM4d. Vintage Performance

Loss curves by origination cohort are the gold standard — whether recent cohorts perform better or worse than prior cohorts at the same age.

| Vintage | Loss Rate at 6 Months | Loss Rate at 12 Months | vs. Prior-Year Vintage |
|---|---|---|---|
| | | | |

If not in earnings materials, note "not disclosed in earnings — available in ABS servicer reports (SEC filings)" and flag for separate analysis if needed.

---

## AFRM5. Funding & Liquidity Pipeline

Origination capacity depends on capital access: a three-layer stack of warehouse lines (short-term), ABS issuance (medium-term), and forward-flow agreements (committed buyers). Its cost sets unit economics.

### AFRM5a. Funding Capacity

| Item | This Quarter | Prior Quarter | YoY Δ | YoY Δ% |
|---|---|---|---|---|
| Total funding capacity | | | | |
| Warehouse facility capacity (committed) | | | | |
| Untapped / available warehouse capacity | | | | |
| Total ABS issuance (cumulative) | | | | |
| ABS issued this quarter (if disclosed) | | | | |
| Forward-flow commitments (if disclosed) | | | | |

### AFRM5b. Funding Mix & Partners

Document: **warehouse lenders** (named counterparties, expansions, additions — diversification is a structural health signal); **ABS investors** (deal count, oversubscription, spread levels, cadence and execution quality); **forward-flow partners** (long-term recurring relationships — additions or losses are significant; names in Reference Anchors); **cost of funds** (implied weighted-average funding cost — direction).

### AFRM5c. Funding Reads (this section owns the cost-of-funds → RLTC link)

- **Capacity growing faster than GMV** = headroom expanding; **lagging GMV** = capacity could bind — watch warehouse utilization vs limits.
- **ABS spreads tightening** = market confidence, directly lowers cost of funds (report specific spreads); **widening** = raises cost of funds and compresses RLTC — check whether Affirm-specific or market-wide.
- **New forward-flow partner** = structural diversification; **loss of one** = significant negative — investigate cause.
- **Cost of funds declining is an RLTC/GMV tailwind even at flat take rates** — currently one of the most important margin levers (AFRM6 decomposes; do not re-explain there).

---

## AFRM6. Unit Economics — RLTC Framework

### AFRM6a. RLTC Decomposition

| Metric | Result | YoY Δ% | As % of GMV | YoY Δ bps (% of GMV) |
|---|---|---|---|---|
| Total revenue | | | | |
| Less: Transaction costs | | | | |
| ↳ Loss on loan purchase commitments | | | | |
| ↳ Provision for credit losses | | | | |
| ↳ Funding costs | | | | |
| ↳ Processing & servicing | | | | |
| **Revenue Less Transaction Costs (RLTC)** | | | | |
| **RLTC as % of GMV** | | | | |

The transaction-cost decomposition varies by quarter — use the disclosed granularity and note presentation changes.

### AFRM6b. RLTC Reads

- **RLTC/GMV stable within the calibration band** = the gap between take rate and transaction costs per $ of GMV holding.
- **Expanding** = unit-level operating leverage — the strongest quality signal (drivers: cost of funds per AFRM5c, credit per AFRM4, or take rate per AFRM2).
- **Compressing** = decompose which transaction-cost line is eating the take rate: provision (credit), funding (rates), or processing (scaling inefficiency).
- **RLTC growing faster than GMV** = each incremental GMV dollar more profitable; **slower** = unit economics diluting — needs a credible stabilization path.

### AFRM6c. RLTC vs Guidance — annotations for core 3e (no separate table)

Populate core 3e's next-quarter and FY tables with Affirm's guided lines: **GMV, revenue, RLTC ($), RLTC as % of GMV (derived), adjusted operating income / loss**; add a Beat / Miss column vs the prior guide range for RLTC $ and RLTC/GMV. Forward IOMA per core 3e on adjusted operating income. No user-count guide exists — mark "n/a — not guided."

---

## AFRM7. Merchant Network & Verticals

The merchant side of the network: breadth drives consumer utility; concentration is the durability risk (this section owns the concentration read).

### AFRM7a. Merchant Metrics

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Active merchants | | | | |
| Total integrated merchants | | | | |
| New merchant partnerships announced | | | | |

### AFRM7b. Vertical & Concentration

Track GMV by vertical if disclosed (e-commerce, travel, electronics, general merchandise, services). Key dynamics:

- **Amazon** — historically the largest single merchant; any commentary on relationship health, exclusivity, or competitive threats (Amazon launching its own BNPL or partnering elsewhere) is thesis-critical.
- **Shopify** — Shop Pay Installments powered by Affirm gives broad SMB access; track integration depth and any change in terms.
- **Travel** — high-AOV, interest-bearing, high take-rate; track its share of GMV.
- **Offline / in-store** — early-stage penetration of brick-and-mortar POS; opens TAM beyond e-commerce.
- **Enterprise pipeline** — large integrations take 6–12 months to ramp; announced-but-not-live partnerships are a leading indicator.
- **Concentration:** flag any single merchant >15% of GMV (if disclosed or derivable) — loss or renegotiation would be material; declining top-merchant share = structurally healthier.

### AFRM7c. Merchant Reads

- **Active merchants growing 30%+** = coverage scaling, new use cases opening; **below 15%** = saturation or competition — is it slowing adds or churn?

---

## AFRM8. Profitability & GAAP Path

Tracks whether profitability (milestone in Reference Anchors) is sustained and margins can expand.

### AFRM8a. Profitability Metrics — rows for core 3b (no separate table)

Core 3b renders adjusted operating income and margin, GAAP operating income and margin, GAAP net income, and adjusted EPS (if disclosed) with Driver — Press Release / Earnings Call columns. AFRM reads under it:

- **Adj OI positive and growing** = the model works at current scale (RLTC exceeds operating costs).
- **GAAP OI positive** = the milestone crossed without excluding SBC — meaningful vs peers that stay GAAP-unprofitable on heavy SBC.
- **GAAP-vs-adjusted gap narrowing** = SBC burden falling relative to revenue; **widening** = SBC outgrowing revenue — flag (share-count consequence per Dilution Notes).

### AFRM8b. Operating Expense Leverage

| Line Item | Result | % of Revenue | YoY Δ% | YoY Δ (% of Rev) |
|---|---|---|---|---|
| Technology & data analytics | | | | |
| Sales & marketing | | | | |
| General & administrative | | | | |
| **Total operating expenses (ex-transaction costs)** | | | | |

**Read:** opex growing slower than revenue = leverage emerging — technology & data analytics should show it as fixed costs amortize over more GMV, while sales & marketing may grow with merchant acquisition. Opex growing faster = investment cycle (international, new products) or structural — determine which.

### AFRM8c. SBC & Dilution

No table here — SBC expense, SBC % of revenue, and diluted share count render in core 3g per the **AFRM Dilution & Share-Count Notes**.

### AFRM8d. Profitability Reads

Reads are carried in AFRM8a (P&L) and AFRM8b (opex); nothing further renders here.

### AFRM8e. Free Cash Flow — instruction for core 3g

Affirm's cash flow statement runs loan origination and sale activity through operating and investing sections. Compute FCF in core 3g **after stripping portfolio-related flows** to isolate operating-business cash generation; if Affirm provides an adjusted FCF figure, use it and note the methodology. Capex = PP&E + capitalized software.

---

## AFRM9. Competitive & Regulatory Watch

### AFRM9a. Competitive Dynamics

The BNPL field consolidated from ~15 meaningful players in 2021 to a small scaled set:

- **Klarna** — closest global competitor; Europe-focused shopping-app model vs Affirm's US merchant-integration model; its profitability inflection preceded Affirm's. Track disclosed GMV, loss rates, positioning.
- **Afterpay (Block)** — embedded in Cash App / Square; less standalone brand identity and periodically de-prioritized. Track Cash App BNPL milestones.
- **PayPal Pay Later** — distribution advantage via its merchant base; less sophisticated underwriting and BNPL brand. Track PayPal's BNPL disclosures.
- **Apple** — direct offering wound down (date in Reference Anchors), a significant de-risking; track any direct re-entry.
- **Traditional cards / banks** — Chase, Citi, Amex "pay over time" features target existing cardholders without merchant integration; watch adoption disclosures.

### AFRM9b. Regulatory Environment

- **CFPB** — the interpretive rule (Reference Anchors); track enforcement, rulemaking, and administration changes.
- **State licensing** — new state BNPL requirements affecting cost or market access.
- **TILA compliance** — Affirm's "no hidden fees" positioning is a regulatory-tied advantage; any challenge is thesis-relevant.
- **International frameworks** — UK FCA (pending), EU consumer credit directive — relevant as international expansion (AFRM3d) scales.

### AFRM9c. Reads

- **Klarna IPO with strong metrics** = validates the model, positive read-through, but sharpens side-by-side take-rate / loss-rate / growth comparison.
- **Apple re-entering directly** = re-escalation; check the Apple Pay integration.
- **CFPB enforcement** = near-term cost / distraction — industry-wide practices or Affirm-specific conduct?
- **Scaled bank BNPL product** = does it displace Affirm at merchants or target different segments?

---

## AFRM10. AFRM-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Everything else that used to sit here has an owner (M&A, subsequent events, generic executive and accounting changes, Q&A capture → core 3j; international expansion and ML underwriting → AFRM3d; capital-structure and equity events → Dilution Notes / core 3g; Q&A topic list — take rate, credit, Card, Amazon/Shopify, GAAP path, Klarna — each has an owning section above).

- **Founder-CEO continuity** — Max Levchin's leadership is part of the thesis; his prepared remarks often carry the most useful strategic color. Flag any departure, board, or organizational change.
- **Loan-accounting and disclosure changes** — held-for-investment vs held-for-sale classification, fair-value methodology, segment reporting; BNPL accounting is still evolving and changes distort period comparisons.
- **Macro and consumer-health commentary** — spending, unemployment, savings, credit conditions; Affirm's base skews younger and lower-income than card users, so it is more macro-sensitive. Track tonal shifts.

If none surface, write "no AFRM-specific overlay items this quarter."

---

## AFRM11. AFRM-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration: each row carries a rubric verdict ([+] / [~] / [-] per the Thesis Tracker), one line of evidence, and the section where the evidence lives.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| A. GMV growth + consumer flywheel — GMV growth, transactions per consumer, repeat rate, Card frequency, merchant breadth | | | AFRM1 / AFRM3 / AFRM7 |
| B. Credit quality + funding durability — DQ and provision/GMV direction, vintages, capacity vs originations, ABS spreads, cost of funds, partners | | | AFRM4 / AFRM5 |
| C. Profitable unit economics — take rate (deliberate vs competitive compression), RLTC/GMV, adj and GAAP OI, opex leverage, SBC % of revenue | | | AFRM2 / AFRM6 / AFRM8 |
| Competitive & regulatory backdrop (modifier, not a pillar) — Amazon / Shopify intact, Klarna, banks, Apple, CFPB | | | AFRM7b / AFRM9 |

**Close (2–3 sentences):** the composite rule outcome (Thesis Tracker), any 3j item material enough to shift the read, and any change to consensus model drivers (GMV growth, take rate, RLTC/GMV, provision rate, active consumers, transactions per consumer) implied by the results.

---

## AFRM Dilution & Share-Count Notes

Calibration for core 3g's share-count and forward-dilution blocks (this section owns the dilution read).

- **SBC is the primary dilution source;** no active buyback program (Reference Anchors). Track SBC as % of revenue and per $ of GMV — the cleaner read given GMV growth dominates the scaling story.
- **No convertible debt outstanding** — verify each quarter in the 10-Q; if Affirm issues converts, update this section.
- **Trailing YoY diluted share count:** from the income statement; expect modest creep from SBC vesting.
- **Forward guide block:** Affirm does not guide year-end share count — mark "n/a — not guided." If EPS and net income are both guided, back into implied shares and mark derived.
- **Cross-check vs buyback spend:** not applicable. Frame the verdict on whether SBC dilution per $ of GMV is declining even as absolute SBC rises — the relevant dilution-quality read at Affirm's stage.
- **Regime change:** an authorized buyback program or significant equity issuance (secondary, convert, warrant exercise) flips the framing — flag any such announcement; capital-allocation priority (growth vs buyback vs balance sheet) is read here.

---

## Source-Attribution Discipline

Across every table in this module:

- **Driver — Press Release**: pull only from the official earnings release, the shareholder letter, and any supplemental tables. Quote management's stated reason, paraphrased to 5–10 words.
- **Driver — Earnings Call**: pull only from prepared remarks and Q&A. Same length discipline.
- If a source does not state a driver for a metric: write **"not disclosed"**. Do not guess. Do not pull from prior quarters or sell-side notes.
- If only one source addresses a driver: fill that column, mark the other "not disclosed".
- For composite drivers (e.g., "higher merchant fees and Affirm Card interchange"), list the primary one and put a secondary in brackets.

---

## AFRM-FW. Affirm Filing Watch (applies `filing-check.md` F-6)

**Filing pass only.** This block is not rendered in the earnings report. `filing-check.md` F-6 renders it when the 10-Q / 10-K is read; each row names the section whose read it updates.

For a lender the filing is the credit and funding record. The release gives headline delinquency; the notes give the tables behind it.

| Watch item | Where it sits in the filing | Feeds | What would change the read |
|---|---|---|---|
| Loans by internal credit-score band and origination period; delinquency aging; charge-offs by origination period | Loans held for investment and allowance note | AFRM4a delinquency; AFRM4d vintages | Recent vintages worse than older ones at the same age; mix moving toward lower score bands while headline delinquency looks stable |
| Allowance roll-forward — provision, charge-offs, recoveries; allowance as % of loans | Same note | AFRM4b provision and allowance | Allowance rate falling while delinquency rises (the module's red flag), now from primary tables |
| Funding facilities — capacity, drawn, maturity and rate for each; securitization trusts, consolidated and not | Funding debt, securitization and VIE notes | AFRM5a capacity; AFRM5b mix and partners | Maturities bunching; advance rates or pricing worsening on renewal; one facility carrying a rising share |
| Loan sales — volume sold, gain on sale, retained interests and servicing assets with their fair-value marks | Loan sale / fair value notes | AFRM2 take rate; AFRM5 forward-flow | Gain-on-sale margin compressing; reliance on one buyer; marks on retained interests turning negative |
| Concentration — largest merchant partner's share of GMV or revenue; originating bank partner share | Concentration disclosure; risk factors | AFRM7b; core 3d-2 | The module's 15% flag tested against the disclosed figure; any change in the bank-partner mix |
| Partner warrants and commercial agreement assets — amortization, vesting, remaining balance | Commercial agreement / equity notes | AFRM8 profitability; Dilution & Share-Count Notes | Amortization rolling off (a margin tailwind that is not operating leverage); new warrants granted on a renewal |
| Convertible notes, buyback authorization, share classes | Debt and equity notes; Part II repurchases | Dilution & Share-Count Notes | The module says to verify each quarter that no convertible debt is outstanding — this row is that check |
| Interest-rate sensitivity | Market risk section | AFRM5c cost of funds → RLTC | Disclosed sensitivity moving against the direction management described |
| Regulatory and legal matters | Legal proceedings; risk-factor changes | AFRM9b | New inquiries, new state or federal rules named in risk factors |
