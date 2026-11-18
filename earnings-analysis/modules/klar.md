# Klarna Group plc (KLAR) — Company-Specific Module

Read this module when analyzing Klarna earnings. It extends the core earnings-analysis skill with four thesis pillars derived from the existing fintech modules: the BNPL frame from `afrm.md` (GMV, take rate, credit, funding, contribution per dollar of volume), the diversification and per-user monetization frame from `chime.md` (revenue beyond the founding product, product attach, revenue per active user), and the digital-bank earnings-quality discipline used for lenders (credit read by product and cohort, one-off ledger, ROE in place of ROIC). Affirm is the closest competitor and the default cross-read.

**Organizing principles.**
- **TMD is the profit unit and GMV the volume unit, and neither is clean.** Transaction margin dollars move with three things that are not underlying economics: provisioning timing (expected credit losses are booked at origination, revenue accrues over the loan's life), loan sales (a sale books a gain up front and removes the provision), and FX. No TMD change is credited to the business until those three are stripped (KL6c).
- **Growth costs margin first.** When Fair Financing originations accelerate, TMD falls before it rises; when they slow, TMD is flattered. Every margin read is paired with the origination growth rate that produced it (KL4c).
- **Two businesses at two maturities.** The U.S. (fast growth, low but rising TMD margin) and ex-U.S. (slow growth, mature margin) are read separately everywhere a regional split exists. Blended figures hide the mix effect.
- **Management attributions are hypotheses.** Germany softness blamed on the consumer, provisions credited to underwriting, margin gains credited to mix — each is tested against peers and outside data with the claim-check method (KL10).
- **The reporting frame keeps moving.** North-star metric, guidance lines, receivable classification and metric definitions have each changed since the IPO. Changes are logged once (KL9c) and comparisons are re-based before any growth rate is quoted.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table and interpretive point is written **once**, in its owning section; every other section cites it by ID ("per KL6").

| Topic | Owner | Everyone else |
|---|---|---|
| Documents, IFRS / non-IFRS definitions, like-for-like basis, receivable classification, calendar, guidance cadence | **Definitions table** | cite the rule, never restate it |
| Thesis pillars and scoring rubric | **KLAR Thesis Tracker** (rubric only — no separate scorecard renders) | KL13 applies it |
| GMV (total, regional, LfL), active consumers, ARPAC, frequency | **KL1** | KL10 supplies the Germany / Europe cross-check |
| Revenue-line table and take rate | **core 3d** (KL2a supplies the rows — no second table) / **KL2** | KL6 cites take rate, never recomputes it |
| Product GMV mix, Fair Financing, Klarna Card, memberships, balances and savings, services and advertising, Apple Upgrade, product stage ladder | **KL3** | 3j does not repeat product launches |
| Provisions, delinquency by product, Fair Financing cohorts, growth-timing test, offload-adjusted provision read | **KL4** | KL6 cites the credit line, never re-explains it |
| Deposits, forward flow and loan sales, gains on receivables, receivable classification and the fair-value switch watch, funding cost, capital, U.S. bank charter | **KL5** | KL6 cites funding cost; KL11 cites the charter |
| TMD decomposition, TMD % of GMV, TMD margin, U.S. vs ex-U.S. curve, comparability adjustments | **KL6** | every section cites KL6 for margin |
| Merchants, payment-service-provider distribution, Fair Financing availability, marquee partners, category mix | **KL7** | — |
| Adjusted opex by line, drop-through, IFRS bridge, tax and non-controlling interest leak, productivity | **KL8** (core 3b renders AOI / operating income / net income) | — |
| Guidance annotations, beat history, implied-quarter math, reframing log, CFO transition | **KL9** (annotates core 3e) | — |
| Peer and outside-data intake, attribution ledger, Affirm cross-read | **KL10** | every section cites KL10 verdicts |
| Competitive and regulatory watch | **KL11** | — |
| Catch-all | **core 3j**, with KL12's prompts folded into the same list | — |
| Bottom line | **KL13 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| SBC, share count, dilution regime | **KLAR Dilution & Share-Count Notes** (core 3g renders the tables) | KL8 points there |
| IOMA and ROE conventions, trend-chart additions, cash-flow treatment, valuation hook, durable franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Reference Anchors — last updated Q3 2026 (quarter to Sep 30, 2026; reported Nov 17, 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Sections describe *what to look for*, not last quarter's values. Source tags: **[ER]** earnings release (6-K Ex. 99.2, the long document with financial statements); **[PR]** press release (6-K Ex. 99.1); **[Call-3P]** call content captured from third-party summaries — **RE-VERIFY against the primary transcript** before relying on it; **[3P]** third-party, labeled; **[Notes]** Yi's Q2-26 tracking notes; **(derived)** computed here.

**Seeding caveat.** This block was seeded on Nov 18, 2026 from web extracts of the Q3-26 6-K exhibits, before a full "run earnings" pass on Q3-26. Treat every figure as provisional until the first run reconciles it to the primary PDF.

**Quarterly arc** ($M unless stated):

| Quarter | GMV $B | Revenue | TMD (margin on revenue) | TMD % GMV (derived) | U.S. TMD | Ex-U.S. TMD | AOI (margin) | Net income | Provisions % GMV |
|---|---|---|---|---|---|---|---|---|---|
| Q3-25 | 32.7 | 903 | 281 (31%) | 0.86% | 17 | 263 | (14) (−1.6%) | (95) | 0.72% |
| Q4-25 | 38.7 [Call-3P] | ≈1,090 (derived from AOI margin) | 372 (34%) | ≈0.96% | 64 | 308 | 47 (4.3%) | (26) | 0.65% [Call-3P] |
| Q1-26 | ≈33.7 (derived from FY-implied math) | ≈1,013 (derived) | 389 (38.4%) | ≈1.15% | 106 | 283 | 68 (6.7%) | 1 | — |
| Q2-26 | 36.6 | 1,042 | 446 (42.8%) | 1.22% | 88 | 358 | 91 (8.7%) | 9 | 0.52% |
| Q3-26 | 36.1 | 1,009 | 371 (36.8%) | 1.03% | 70 | 301 | 21 (2.1%) | (65) | 0.56% |

**Q3-26 detail** [ER unless tagged]:
- **Growth:** GMV +10% (+11% LfL); revenue +12% (+12% LfL); TMD +32% (+33% LfL). U.S. GMV $8.2B, +24%, 23% of total; ex-U.S. $27.8B, +7% (+8% LfL). U.S. GMV "close to 30%" quarter-to-date in Q4 [Call-3P].
- **Consumers:** 122M active (+7%; 114M a year earlier); ARPAC $34.0 (+21%).
- **Revenue lines:** transaction and service revenue 683 (+8%); gains on consumer receivables, net of fair-value movements 53 (prior-year column blank in the extract — verify); interest income 273 (+1%). Take rate 2.80% (+3 bps). Revenue growth excluding the gains line ≈ +6% (derived — verify the prior-year presentation first).
- **Transaction costs:** processing and servicing 255 (+23%), 0.71% of GMV (Q2-26 0.64%); provision for credit losses 201 (−14%), 0.56% of GMV; funding costs 182 (+1%), of which interest costs on funding 131 and fair-value adjustment on loans sold / held for sale 51; ≈0.50% of GMV (derived). Total 638 (+3%).
- **Regions:** U.S. revenue +25%; U.S. TMD margin 18% (6% a year earlier; Q2-26 ≈23% [Notes]). Ex-U.S. TMD margin 49% (+≈4 pts). Mature markets "close to 60%" [PR].
- **Products:** Fair Financing GMV 5,243 (+61%), 15% of GMV; 43% of U.S. GMV, 6% of ex-U.S. GMV; U.S. Fair Financing $3.6B (+73%) [PR]; trailing-12-month Fair Financing volume U.S. $12.5B (+140%), ex-U.S. $6.0B (+50%). Pay Later +6%, about three quarters of GMV. Pay in Full ≈$3.5B, 10%. Klarna Card volume $4.5B (more than doubled); used by 6% of active consumers (11% in the U.S.); 2.6M paying card subscribers. Subscription revenue 43; annualized run-rate 178 at September. Services and advertising revenue 588 in FY25, +30% year to date. Category mix: apparel & accessories 32% (36%), home & electronics 22% (21%), events & services 14% (9%).
- **Credit:** U.S. Pay Later 30+ days past due 1.4% (1.7%), 60+ 1.2% (1.5%); U.S. Fair Financing 30+ 3.7% (3.5%), attributed by management to financing on the card [3P]; later-2025 Fair Financing cohorts inside the 3–4% charge-off range; ex-U.S. book improved QoQ and YoY (no figures). Book turns ≈10x a year; average balance $124; average duration ≈40 days.
- **Funding:** consumer deposits 12,733, 88% of funding; forward-flow loan sales ≈$7.7B in the quarter.
- **Merchants:** 1.35M (+59%; +142K QoQ); Fair Financing available at 283K merchants, 21% (256K at Q2-26; 150K, 18%, a year earlier). Default-on payment-service-provider partners named: J.P. Morgan Payments, Adyen, Worldline, Worldpay (Global Payments), Fiserv (Clover live at 100K U.S. in-store locations in October; Commerce Hub added), Mollie (agreement updated). Launches: Southwest Airlines, J.Crew, Marks & Spencer, Lands' End, CarParts.com. Apple Upgrade live since July 2026.
- **Opex (adjusted):** technology and product development 108 (+11%); sales and marketing 100 (+18%); customer service and operations 52 (+4%); general and administrative 90 (+43%); total 350 (+19%). IFRS bridge: AOI 21 − depreciation, amortization and impairments 22 − share-based payments 54 (+38%, annual cycle) + restructuring and other 2 = operating loss (53).
- **Below the line:** pre-tax loss (50); income tax expense (15) despite the loss; net loss (65); non-controlling interests 6 (AT1 coupons [Notes]); loss attributable to shareholders (71); EPS $(0.19). Nine months: revenue 3,063; operating loss (9); tax (47); net loss (55).
- **Balance sheet (Sep 30, 2026 vs Dec 31, 2025):** consumer receivables at amortized cost 8,244 (10,459), at FVOCI 1,393 (386), at FVTPL 364 (400); other financial assets at amortized cost 518 (nil); cash 3,536; debt securities 2,796; deposits 12,733 (13,003); notes and other borrowings 1,728; equity excluding non-controlling interests 2,363 (2,507); total equity 2,594. Nine-month operating cash flow (383) vs 2,006.
- **Returns (derived):** IOMA (AOI basis) = (21 − (−14)) ÷ (1,009 − 903) ≈ 33%. ΔTMD ÷ ΔRevenue = 90 ÷ 106 ≈ 85%. Drop-through ΔAOI ÷ ΔTMD = 35 ÷ 90 ≈ 39% (management's since-2023 figure ≈56% [Notes]).
- **Stock:** ≈$14.5 on Nov 17, 2026 [3P]; IPO $40 in September 2025; ≈378M shares [Notes].

**Guidance path:**

| Given at | Period | GMV | Revenue | TMD | AOI | Outcome |
|---|---|---|---|---|---|---|
| Q1-26 (May) | FY26 | >$155B | >2.80% of GMV (>$4.34B) | >1.04% of GMV (>$1.61B) | >6.9% of revenue (>$299M) | GMV and revenue cut in August |
| Q2-26 (Aug) | FY26 | $149–151B | $4.08–4.16B (2.74–2.75%) | $1.62–1.65B (1.09%) | $280–300M | reiterated in November |
| Q2-26 (Aug) | Q3-26 | $35–36B | $940–980M | $340–360M | $5–15M | actual 36.1 / 1,009 / 371 / 21 |
| Q3-26 (Nov) | FY26 | reiterated | reiterated | reiterated, now excluding the ≈2 bps fair-value pull-forward | reiterated | — |
| Q3-26 (Nov) | Q4-26 implied | $42.6–44.6B | $1,017–1,097M | $414–444M | $100–120M | positive net income expected; net gains on receivables above Q3's 53 |

- **Guide comparability, Q3-26 (derived — verify):** the August guide assumed the fair-value presentation change (KL5c), which was to cut reported revenue by ≈10 bps of GMV (≈$36M a quarter) and add ≈2 bps of full-year GMV to TMD. The change did not happen. On the basis actually reported, the comparable revenue guide was ≈$976–1,016M, so the revenue "beat" is mostly the cancelled accounting change. The TMD and AOI beats were achieved without the assumed pull-forward and are cleaner.
- **Guide beat history on TMD and AOI:** above the high end in Q1-26, Q2-26 and Q3-26. Q4-25 TMD missed guidance on upfront provisioning [Call-3P].
- **Q4-26 implied step:** GMV +18% to +24% QoQ. Management said quarter-to-date trends were above expectations and that it is tracking above guidance on AOI, TMD and revenue and within range on GMV [Call-3P]. Q4 TMD % of GMV expected slightly lower on seasonality [Call-3P]. FX assumptions: EUR 1.120, SEK 0.100, GBP 1.329.
- **Long-term markers (no dates):** Fair Financing 3–4% transaction margin over a loan's life (more than 3x Pay Later per dollar); U.S. TMD margin toward the ≈60% of mature markets; 50% TMD margin and 25% AOI margin group targets [Notes, Q2-26 Q&A].

**Dated events:** IPO September 2025 (NYSE). FY26 GMV and revenue guide cut and CFO / CMO departures announced Aug 18, 2026; stock fell ≈22% that day [Notes]. U.S. bank charter application (Utah industrial bank, "Klarna Bank USA", Utah DFI and FDIC) filed July 2026; U.S. savings accounts launched June 2026, deposits held at partner bank WebBank [3P]. New CFO Chris Koegel (ex-Robinhood) named Nov 12, 2026, effective January 2027, succeeding Niclas Neglén; Brandon Gracey (ex-Shopify) hired to lead North America [3P — verify]. Fair-value presentation change planned in August 2026, withdrawn in November 2026 [ER, Call-3P].

**Calibration bands (module settings — revise as history builds):** provisions 0.50–0.65% of GMV on a like offload basis; U.S. Fair Financing cohort charge-offs 3–4% (management's band); U.S. Pay Later 30+ days past due 1.2–1.8%; deposits ≥80% of funding; processing and servicing ≤0.70% of GMV; drop-through ΔAOI ÷ ΔTMD ≥50% on a trailing-four-quarter basis; ex-U.S. TMD margin 48–55%.

---

## Klarna Context

Klarna is a Swedish-founded payments and consumer-credit network, a licensed bank in Europe since 2017, listed on the NYSE as a foreign private issuer. Consumers pay at checkout in full, interest-free over a short period, or over a longer financed term; merchants pay Klarna a fee on the volume. Around that core it is adding a card, paid memberships, deposit and savings balances, and advertising — management's "everyday finance network" and neobank framing.

**Structural characteristics (each owned by the section named):**
- **A short-duration book funded by deposits.** Most volume is interest-free Pay Later that turns over roughly ten times a year; European retail deposits fund most of it (KL4, KL5). This is the main structural difference from Affirm, which is longer-duration and funded in capital markets.
- **Merchant fees first, interest second.** Transaction and service revenue is the larger line; interest income grows with Fair Financing (KL2).
- **Fair Financing is the margin and the risk.** It earns several times Pay Later per dollar over a loan's life, books its losses up front, and is where U.S. growth comes from (KL3, KL4, KL6).
- **Distribution is moving from direct integrations to default-on payment service providers.** Merchant count now grows much faster than volume, so merchant count alone is not a growth read (KL7).
- **The U.S. is the growth market and the margin gap.** U.S. margin on revenue is a fraction of mature-market margin; closing it is the profit thesis (KL6d).

**Four thesis pillars** (statements and rubric in the Thesis Tracker; verdicts in KL13): (A) network growth and revenue per consumer — KL1, KL7; (B) shift from BNPL to everyday finance — KL3; (C) credit quality and funding durability — KL4, KL5; (D) unit economics and operating leverage — KL2, KL6, KL8.

---

## Klarna Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section. Confirm each definition against the current release; flag any change in KL9c.

| Term | Definition (Klarna) | Owner |
|---|---|---|
| **Documents** | Results are furnished on Form 6-K. **Ex. 99.2, the earnings release, is the must-have** (it carries the financial statements, KPI tables, non-IFRS reconciliations and the outlook); Ex. 99.1 is a short press release. Optional: the presentation and the supplementary investor-relations credit materials (realized losses, cohort data). Klarna files no 10-Q; the annual report is a 20-F. | core Step 0 |
| **Accounting basis** | IFRS, presented in USD. Functional currencies are mainly SEK, EUR and GBP, so FX moves reported growth. | KL1 / KL2 |
| **Like-for-like (LfL)** | Year-over-year change with current-period amounts translated at prior-period exchange rates — an FX adjustment only. It does not adjust for loan sales, accounting presentation or divested books. | KL1 / KL6c |
| **GMV** | Value of completed purchases in the period, excluding fees and later returns, settlements and disputes. | KL1 |
| **Total revenue** | Transaction and service revenue (merchant fees, consumer service fees, subscriptions, advertising and services) + gains on consumer receivables, net of fair-value movements (loan-sale and fair-value gains) + interest income. | core 3d / KL2 |
| **Take rate** | Total revenue ÷ GMV. | KL2 |
| **Transaction costs** | Processing and servicing costs + provision for credit losses + funding costs. Funding costs = interest costs on funding + fair-value adjustment on loans sold or held for sale. | KL6 |
| **Transaction margin dollars (TMD)** | Total revenue − transaction costs; non-IFRS; management's stated north-star metric since 2026. **TMD margin** = TMD ÷ revenue. Klarna's analogue of Affirm's RLTC (crosswalk in KL10b). | KL6 |
| **Adjusted operating income (AOI)** | Operating profit excluding depreciation, amortization and impairments, share-based payments, and restructuring / IPO-related costs. Adjusted operating expenses use the same exclusions. | core 3b / KL8 |
| **Active consumers** | Consumers who made a purchase or payment with a Klarna product **or logged into the app** in the past 12 months. The log-in leg makes it broader than Affirm's transacting definition. | KL1 |
| **ARPAC** | Trailing-12-month revenue ÷ active consumers. | KL1 |
| **Merchants** | Unique brand-and-market combinations on the network — one brand in ten markets counts ten times. | KL7 |
| **Products** | **Pay in Full** (immediate payment); **Pay Later** (interest-free, short-term — pay in 30 days or in a few instalments); **Fair Financing** (longer-term instalment credit, interest-bearing or merchant-subsidized); **Klarna Card** (debit card with pay-later and financing options); memberships / subscriptions; balance and savings accounts. | KL3 |
| **Receivable classification** | Consumer receivables sit in three measurement buckets: amortized cost (held to collect; expected-credit-loss provision at origination), FVOCI (held to collect and sell) and FVTPL (held for sale; gain at origination, no provision). The mix depends on how much of a portfolio Klarna intends to sell. | KL5c |
| **Fiscal calendar and seasonality** | Calendar year. Q4 is peak GMV. TMD as a % of GMV is seasonally lower in Q4 (peak volume provisioned up front) and builds into Q1. Q3 carries the annual share-based-payment grant cycle. | KL6 / KL8 |
| **Guidance cadence** | Next quarter and full year on four lines: GMV, revenue, TMD, AOI. At the Q3 print the Q4 figure is implied (full year less nine months). | core 3e / KL9 |
| **Calendar alignment with Affirm** | Klarna Q1 / Q2 / Q3 / Q4 = Affirm fiscal Q3 / Q4 / Q1 / Q2. Affirm reports roughly two weeks before or after Klarna depending on the quarter. | KL10 |

---

## KLAR Thesis Tracker (rubric — applied in KL13; no separate scorecard renders)

**The point of this report is to verify or falsify the four-pillar KLAR thesis.** The verdict table is KL13 (written once, in Step 4's slot). Valuation is out of scope here and runs in the universal valuation module.

| Pillar | Statement |
|---|---|
| **A. Network growth and revenue per consumer** | Volume keeps compounding at a healthy rate on a like-for-like basis, led by the U.S. and by wider distribution, while revenue per active consumer rises faster than the consumer count — growth from depth, not only from reach. |
| **B. From BNPL to everyday finance** | Fair Financing, the card, memberships, balances and advertising grow faster than Pay Later and become a visible share of volume, revenue and margin, in Europe as well as the U.S. |
| **C. Credit quality and funding durability** | Losses stay inside management's bands product by product and cohort by cohort as the mix shifts toward longer credit, and deposits plus loan sales fund the growth without straining capital or leaning on gains. |
| **D. Unit economics and operating leverage** | TMD grows faster than GMV for reasons that survive the comparability adjustments, the U.S. margin converges toward mature-market levels, at least half of each new TMD dollar reaches AOI, and IFRS net income turns durably positive. |

**Scoring rubric:**

| Pillar | Evidence lives in | [+] Positive | [~] Mixed | [-] Negative |
|---|---|---|---|---|
| A | KL1, KL7 | GMV LfL growth mid-teens or better; U.S. GMV ≥25%; ARPAC growth double-digit and ahead of consumer growth; ex-U.S. stable or accelerating; volume per merchant not collapsing as merchant count jumps | GMV LfL 8–15% with U.S. and ARPAC still strong, OR group growth holding but carried by one region or one partner ramp | GMV LfL <8%, or U.S. growth <15%, or ARPAC growth falling to single digits; ex-U.S. contracting LfL; a guided volume step missed |
| B | KL3 | Fair Financing and card volume growing several times the group rate; card penetration of active consumers rising each quarter; subscription and advertising revenue large enough to move take rate; European Fair Financing accelerating | Strong growth off small bases with no visible effect yet on take rate or TMD; U.S.-only adoption; Pay in Full flat | New-product growth decelerating sharply before reaching scale; card penetration stalling; new-product delinquency forcing a pull-back |
| C | KL4, KL5 | Provisions % of GMV flat or down on a like offload basis; delinquency stable or down in both U.S. products; Fair Financing cohorts inside the band; deposits ≥80% of funding; loan-sale capacity growing with named buyers; capital ratios comfortable | One product's delinquency rising inside management's explanation (mix, seasoning), OR provisions falling mainly because more loans were sold, OR funding adequate but gains on sale carrying a growing share of TMD | Cohorts above the band; delinquency rising in both products; provisions % of GMV up with growth slowing; a lost or shrunk loan-sale programme; deposit outflow; capital constraining originations |
| D | KL2, KL6, KL8 | TMD % of GMV up YoY after KL6c adjustments; U.S. TMD margin (trailing four quarters) rising; drop-through ≥50%; adjusted opex growing slower than TMD; IFRS net income positive | TMD growth strong but mostly timing, offload or FX; U.S. margin falling sequentially while up YoY; AOI positive but IFRS net income negative on share-based payments and tax | TMD % of GMV down YoY on a comparable basis; U.S. margin stalling well below mature levels; opex outgrowing TMD; AOI guide cut; profitability timeline walked back |

**Composite rule:** all four [+] → thesis intact and strengthening; three [+] and one [~] → intact with one named watch item; two or more [~] → intact but unproven, name what the next print must show; any [-] → thesis challenged on that dimension, and KL13's close is reframed around the broken pillar and what must be true for it to recover.

---

## KL1. Volume, Consumers & Revenue per Consumer

### KL1a. GMV

| Metric | Result | YoY Δ% (reported) | YoY Δ% (LfL) | Driver — Earnings Release | Driver — Earnings Call |
|---|---|---|---|---|---|
| Total GMV | | | | | |
| U.S. GMV (and share of total) | | | | | |
| Ex-U.S. GMV | | | | | |
| Germany, and any other market management sizes or discusses | | | | | |
| Quarter-to-date growth commentary for the next quarter | | | | | |

### KL1b. Consumers

| Metric | Result | YoY Δ% | Driver — Earnings Release | Driver — Earnings Call |
|---|---|---|---|---|
| Active consumers | | | | |
| Net adds (QoQ and YoY) | | | | |
| ARPAC (reported and LfL) | | | | |
| GMV per active consumer (trailing 12 months, derived) | | | | |
| Purchase frequency / share of consumers using two or more products (if disclosed) | | | | |

### KL1c. Reads

- **Reported vs LfL gap** = FX. Quote LfL as the growth rate and reported as the dollar figure. When the gap changes sign (tailwind to headwind), say so — the guide is set in reported dollars at stated FX rates (KL9).
- **U.S. vs ex-U.S.:** compute each region's contribution to total GMV growth in points. The U.S. carrying most of the growth on under a quarter of the volume is the current pattern; the read is whether ex-U.S. is stable, slowing or shrinking LfL.
- **Germany** is the largest market by volume and the stated soft spot. Management's explanation (weak consumer, softer retail) is a blame claim owned by KL10 — do not accept or reject it here.
- **ARPAC growing faster than consumers** = monetization depth, the stated second phase of the strategy. Decompose ARPAC growth into GMV per consumer × take rate; growth that comes only from take rate is a mix effect (KL2c), not engagement.
- **Active-consumer growth** is diluted as a signal by the log-in leg of the definition. A consumer count growing while GMV per consumer falls = reach without depth.
- **Volume step in the guide:** when the guide implies an unusual sequential step (peak quarter, new partner ramps), state the implied QoQ growth and compare it with the same quarter in prior years.

---

## KL2. Revenue & Take Rate

### KL2a. Revenue breakdown — rows for core 3d (no separate table)

Core 3d renders the revenue-line table with rows **Transaction and service revenue | Gains on consumer receivables, net of fair-value movements | Interest income | Total revenue**, and columns Result | YoY Δ% | LfL Δ% | % of total | % of GMV | Driver — Earnings Release | Driver — Earnings Call. Add memo rows when disclosed: subscription revenue; services and advertising revenue; **revenue excluding the gains line**.

### KL2b. Take rate

| Metric | Result | YoY Δ bps | Driver — Earnings Release | Driver — Earnings Call |
|---|---|---|---|---|
| Take rate (total revenue ÷ GMV) | | | | |
| Transaction and service revenue ÷ GMV | | | | |
| Interest income ÷ GMV | | | | |
| Gains on receivables ÷ GMV | | | | |
| U.S. vs ex-U.S. take rate (if derivable) | | | | |

### KL2c. Reads (this section owns take-rate attribution)

- **Attribute every take-rate move** to (a) product mix toward Fair Financing (more interest income), (b) regional mix toward the U.S., (c) loan sales (interest income given up, gains booked), (d) merchant pricing — lower fees for default-on distribution or large partners, (e) subscriptions and advertising, (f) FX.
- **Revenue growth with and without the gains line.** Gains depend on how much was sold and at what price; a quarter whose revenue growth sits mostly in gains has lower-quality growth than one where transaction and service revenue leads. Check that the prior-year period presents gains on the same line before computing the ex-gains rate.
- **Interest income flat while Fair Financing volume grows fast** = the loans are being sold (income moves to gains and to the buyer) — confirm in KL5b before calling it a problem.
- **Transaction and service revenue growing slower than GMV** = merchant-fee yield compressing: test for PSP-channel pricing and large-partner terms (KL7c).

---

## KL3. Product Mix & the Shift to Everyday Finance

### KL3a. Product GMV mix

| Product | GMV | % of GMV | YoY Δ% | U.S. share / growth | Ex-U.S. share / growth | Driver — Release | Driver — Call |
|---|---|---|---|---|---|---|---|
| Pay Later | | | | | | | |
| Pay in Full | | | | | | | |
| Fair Financing | | | | | | | |

### KL3b. Fair Financing

| Metric | Result | YoY Δ% | Driver — Release | Driver — Call |
|---|---|---|---|---|
| Fair Financing GMV (quarter and trailing 12 months) — U.S. | | | | |
| Fair Financing GMV — ex-U.S. | | | | |
| Fair Financing as % of U.S. GMV / of ex-U.S. GMV | | | | |
| Share of European consumers using it (if disclosed) | | | | |
| Lifetime transaction-margin target vs any realized cohort margin disclosed | | | | |

**Reads:** Fair Financing growing several times the group rate is the engine of pillars B and D and the main exposure in pillar C — every Fair Financing growth figure is paired with its delinquency and cohort row in KL4. European Fair Financing is management's stated priority for the coming year: a European growth rate that does not accelerate is a gap against that plan. A lifetime margin target is a claim until cohort data shows it (KL4d).

### KL3c. Klarna Card

| Metric | Result | YoY Δ% | Driver — Release | Driver — Call |
|---|---|---|---|---|
| Card volume and % of GMV | | | | |
| Card users, and % of active consumers (group / U.S.) | | | | |
| Paying card subscribers | | | | |
| Frequency uplift for card users (as disclosed) | | | | |
| Share of card volume that is financed vs paid in full (if disclosed) | | | | |

**Reads:** penetration of active consumers is the adoption measure; volume growth off a small base is not. The card extends Klarna to merchants that have not integrated it, so card volume is partly a substitute for checkout volume — ask what share is incremental. Card economics differ from checkout: interchange instead of a negotiated merchant fee, and higher processing cost (KL6b). Financing on the card is the stated cause of higher Fair Financing delinquency — that is a KL4 test.

### KL3d. Memberships, balances, services and advertising

| Metric | Result | YoY Δ% | Driver — Release | Driver — Call |
|---|---|---|---|---|
| Subscription revenue and annualized run-rate | | | | |
| Paying subscribers | | | | |
| Services and advertising revenue | | | | |
| Balance / savings accounts: customers and balances by region | | | | |

**Read:** these lines carry almost no credit or funding cost, so each dollar raises TMD margin more than a dollar of interest income. Size them against total revenue each print; percentage growth alone overstates them.

### KL3e. Product stage ladder (credits primary disclosure only)

For each newer product or programme — Klarna Card, memberships, U.S. savings, Apple Upgrade (device leasing), in-store point of sale, shopping assistant and agent-led checkout, any stablecoin or transfer product, and anything launched since the last print — assign one stage: **S0 announced → S1 live → S2 metrics disclosed → S3 material (≥5% of GMV, revenue or TMD) → S4 margin contribution disclosed.** Record the evidence and the date. A product whose metrics stop being disclosed drops one stage and is listed in KL9c.

---

## KL4. Credit Quality

The central risk section. Klarna's book is short, so problems surface and clear quickly; the mix is lengthening, so that protection is weakening.

### KL4a. Provisions and losses

| Metric | Result | YoY Δ | QoQ Δ | Driver — Release | Driver — Call |
|---|---|---|---|---|---|
| Provision for credit losses ($) | | | | | |
| Provisions % of GMV | | | | | |
| Provisions % of GMV, offload-adjusted (KL4c) | | | | | |
| Realized losses / write-offs % of GMV (supplementary materials) | | | | | |
| Allowance and coverage of receivables at amortized cost (if disclosed) | | | | | |

### KL4b. Delinquency by product

| Metric | Result | YoY Δ | QoQ Δ | Driver — Release | Driver — Call |
|---|---|---|---|---|---|
| U.S. Pay Later 30+ / 60+ days past due | | | | | |
| U.S. Fair Financing 30+ / 60+ days past due | | | | | |
| Ex-U.S. delinquency (figures or direction) | | | | | |
| Card-originated financing delinquency (if split out) | | | | | |

### KL4c. Reads (this section owns the growth-timing and offload tests)

- **Growth-timing test.** Provisions are booked at origination; revenue follows. Compare provisions growth with Fair Financing origination growth: provisions growing slower than originations can mean better credit, more loans sold, or a shift to products with lower expected loss. Name which.
- **Offload adjustment.** Loans sold or classified as held for sale carry no provision. Compute provisions as a % of GMV **retained** where the release allows (GMV less loans sold in the period), and show it beside the headline ratio. If it cannot be computed, write "not computable" and treat a falling headline ratio alongside rising loan sales as unproven credit improvement.
- **Management's two stated causes** — better underwriting and more offloading — are a credit claim tested in KL10c.
- **Delinquency denominators grow fast.** A fast-growing book dilutes delinquency ratios; a flat ratio during rapid growth can hide deterioration. Where possible, lag the denominator one quarter.
- **Mix explanations must be sized.** "Delinquency rose because of card financing" requires the card's share of the Fair Financing book and its delinquency to explain the move. If neither is disclosed, the explanation is unverified.
- **Divergence between products** (Pay Later improving, Fair Financing worsening) is the expected pattern of a book moving up the duration curve. Deterioration in both is the signal that the consumer, not the mix, has changed.
- **Seasonality:** peak-season originations show losses one to two quarters later; YoY is the cleaner comparison.

### KL4d. Fair Financing cohort tracker

| Origination cohort | Expected charge-off band | Latest realized / projected | vs prior cohort at same age | Source |
|---|---|---|---|---|
| | | | | |

Carry every cohort management has discussed (the Q2-2025 U.S. cohort was flagged as elevated; later-2025 cohorts as inside the band). A cohort that stops being mentioned stays in the table marked "no update". If the supplementary materials give curves, use them; otherwise write "not disclosed in earnings materials".

---

## KL5. Funding, Loan Sales & Capital

### KL5a. Funding

| Item | This quarter | Prior quarter | Prior-year quarter | Note |
|---|---|---|---|---|
| Consumer deposits, and % of total funding | | | | |
| Deposit mix by market and term (if disclosed) | | | | |
| Notes payable and other borrowings | | | | |
| Interest costs on funding ($, and % of average funding, derived) | | | | |
| Funding costs % of GMV | | | | |

### KL5b. Loan sales

| Item | This quarter | Prior quarter | Prior-year quarter | Note |
|---|---|---|---|---|
| Loans sold through forward flow and other programmes ($) | | | | |
| Loans sold as % of GMV, and of Fair Financing GMV | | | | |
| Gains on consumer receivables, net of fair-value movements | | | | |
| Fair-value adjustment on loans sold / held for sale (in funding costs) | | | | |
| **Net loan-sale result** (gains − fair-value adjustment), $ and % of TMD | | | | |
| Buyers, programme sizes, renewals, new programmes | | | | |

### KL5c. Receivable classification and the fair-value switch watch

| Item | This quarter | Prior quarter | Dec 31 | Note |
|---|---|---|---|---|
| Consumer receivables at amortized cost | | | | |
| Consumer receivables at FVOCI | | | | |
| Consumer receivables at FVTPL | | | | |
| Other financial assets at amortized cost (nature, per the notes) | | | | |

**Switch watch.** If Klarna sells enough of a portfolio, new originations in it must be measured at fair value through profit or loss: revenue and transaction costs both fall, the margin over the loan's life is booked as a gain at origination, and provisions on those loans disappear. Management planned this for U.S. and German Fair Financing in August 2026 and withdrew it in November 2026. Each print: (1) state whether any portfolio changed classification; (2) track the FVOCI and FVTPL balances as the early indicator; (3) if a switch happens, compute revenue, transaction costs and TMD on both bases, using the company's "excluding" rows where given; (4) record in KL9c any guidance issued on one basis and reported on another.

### KL5d. Capital and the U.S. bank charter

| Item | Status / figure | Source |
|---|---|---|
| Equity excluding non-controlling interests; tangible equity | | balance sheet |
| Regulatory capital ratios of the banking entity (if disclosed) | | release / annual report |
| AT1 and other capital instruments; coupons through non-controlling interests | | release |
| U.S. bank charter application — stage: filed → conditional approval → final approval → operating | | release / call |
| U.S. deposits: balances, partner bank | | release / call |

### KL5e. Reads (this section owns the funding-cost and loan-sale reads)

- **Deposits are the cost advantage** over capital-markets-funded peers. Watch the deposit share of funding, deposit balances against receivables, and any outflow. Management describes deposits as largely fixed for about twelve months, so funding cost lags rate moves — when rates fall, the benefit arrives late; test that against the interest-cost line.
- **Loan sales serve capital, not funding.** They free equity and remove provisions. The questions are how much of TMD the net loan-sale result supplies, and whether that share is rising. A TMD beat delivered by a larger net loan-sale result is lower quality than one delivered by yield or cost.
- **Loan sales give up future income.** Rising sales with flat interest income is expected; say what the retained book earns.
- **Equity falling while the business reports adjusted profit** = share-based payments, tax and AT1 coupons outrunning earnings; capital is then being consumed by growth. Tie to the Dilution Notes.
- **Charter:** approval would let U.S. deposits fund U.S. loans directly and remove the partner bank. Until a regulator acts, record the stage only.

---

## KL6. Unit Economics — the TMD Framework

### KL6a. TMD decomposition

| Line | Result | YoY Δ% | % of GMV | YoY Δ bps (% of GMV) | % of revenue |
|---|---|---|---|---|---|
| Total revenue (per KL2) | | | | | |
| Processing and servicing costs | | | | | |
| Provision for credit losses (per KL4) | | | | | |
| Funding costs (per KL5) | | | | | |
| ↳ Interest costs on funding | | | | | |
| ↳ Fair-value adjustment on loans sold / held for sale | | | | | |
| **Transaction margin dollars** | | | | | |
| TMD before provisions (memo) | | | | | |

### KL6b. Reads

- **Bridge the YoY change in TMD % of GMV** into its four legs — take rate, processing and servicing, provisions, funding — in bps. State which leg did the work.
- **Processing and servicing** is the line to watch for scaling cost: card processing, PSP and network fees, servicing of longer loans. Growing faster than GMV for consecutive quarters = the newer products carry structurally higher variable cost; check whether revenue from the same products covers it.
- **TMD margin on revenue** and **TMD % of GMV** can diverge: a cancelled or adopted presentation change, or a larger share of loans sold, moves revenue and costs together and lifts margin on revenue without changing dollars. Lead with TMD dollars and % of GMV.
- **TMD growing faster than GMV** is the thesis; credit it only after KL6c.
- **Seasonality:** compare Q4 and Q1 TMD % of GMV with the same quarter a year earlier, never with the preceding quarter.

### KL6c. Comparability adjustments (owned here — run before any TMD verdict)

| Adjustment | Effect on TMD this quarter | Effect on the prior-year quarter | Source |
|---|---|---|---|
| FX (reported vs LfL growth) | | | release |
| Net loan-sale result (KL5b) — change YoY | | | release |
| Provisions avoided on loans sold or reclassified (estimate only if the release gives the inputs) | | | release / notes |
| Presentation or classification changes (KL5c) | | | release |
| Divested or acquired books; one-off items management quantifies | | | release |
| **Underlying TMD growth** (after the rows above) | | | derived |

If a row cannot be quantified from primary documents, write "not quantified" and say in which direction it biases the headline. Underlying TMD growth, not reported, is what the rubric scores.

### KL6d. U.S. vs ex-U.S. margin curve

| Metric | U.S. | Ex-U.S. | Group |
|---|---|---|---|
| Revenue (and growth) | | | |
| TMD (and growth) | | | |
| TMD margin on revenue — quarter | | | |
| TMD margin on revenue — trailing four quarters | | | |
| TMD % of GMV | | | |
| Gap to mature-market margin (pts) | | | |

**Reads:** quarterly U.S. TMD is volatile because U.S. Fair Financing provisions land up front — score the **trailing-four-quarter** margin and report the quarter beside it. A YoY rise with a sequential fall is the usual pattern after a strong origination quarter; two consecutive sequential falls in the trailing figure is a stall. Ex-U.S. margin below the mature level reflects newer European markets and European Fair Financing ramping; track its direction. Estimate the group margin at constant regional margins to show how much of the group change is mix.

---

## KL7. Merchant Network & Distribution

### KL7a. Merchants and channels

| Metric | Result | YoY Δ% | QoQ adds | Driver — Release | Driver — Call |
|---|---|---|---|---|---|
| Merchants | | | | | |
| GMV per merchant (trailing 12 months, derived) | | | | | |
| Merchants offering Fair Financing, and % of merchants | | | | | |
| Default-on PSP partners live, and any volume or location figures | | | | | |
| In-store locations live | | | | | |

### KL7b. Partner ledger

One row per named partner or programme, carried across prints: PSPs and acquirers (J.P. Morgan Payments, Adyen, Worldline, Worldpay / Global Payments, Fiserv Clover and Commerce Hub, Stripe, Mollie), platforms (Shopify), wallets (Apple Pay, Google Pay), marquee merchants (Walmart through OnePay, Airbnb, eBay, DoorDash and others named), Apple Upgrade. Columns: **Partner | Type | Stage (signed → live → ramping → volume disclosed) | Latest disclosure | Exclusivity or default status | Date.** A partner that drops out of the materials is kept with "no update".

### KL7c. Reads

- **Merchant count is a distribution measure, not a demand measure.** PSP default-on integrations add merchants in bulk; GMV per merchant falls mechanically. The test of the PSP strategy is volume: U.S. GMV growth, in-store volume, and Fair Financing availability converting to Fair Financing GMV.
- **Channel pricing.** Volume through a PSP shares economics with the PSP. If transaction and service revenue grows slower than GMV while PSP volume ramps, the channel is diluting yield (KL2c).
- **Concentration.** Flag any partner disclosed or derivable at more than 10% of GMV or of U.S. GMV, and any exclusivity ending. Large U.S. partnerships were won from competitors and can be lost the same way (KL11a).
- **Category mix** shifting from apparel toward travel, events, services and electronics raises ticket size and Fair Financing share, and with them duration and credit exposure (KL4).
- **Peak-quarter ramps** named in advance as drivers of a guided step are scored against that step in KL9.

---

## KL8. Profitability & Operating Leverage

### KL8a. Profit lines — rows for core 3b (no separate table)

Core 3b renders TMD, adjusted operating income and margin, IFRS operating profit and margin, pre-tax result, net income, net income attributable to shareholders, and EPS, with driver columns. Reads under it:

- **AOI to IFRS operating profit:** itemize depreciation and amortization, share-based payments, restructuring and other. Share-based payments are a real cost; a company that is AOI-positive and IFRS-negative is not yet profitable for shareholders.
- **Below the line:** itemize other income, income tax and non-controlling interests. Klarna has booked tax expense in loss-making periods (profitable entities taxed, losses elsewhere not recognized) and pays AT1 coupons through non-controlling interests. State the "leak" each quarter: IFRS operating profit − net income attributable to shareholders.

### KL8b. Adjusted operating expenses

| Line | Result | YoY Δ% | % of revenue | % of TMD | YoY Δ pts (% of TMD) |
|---|---|---|---|---|---|
| Technology and product development | | | | | |
| Sales and marketing | | | | | |
| Customer service and operations | | | | | |
| General and administrative | | | | | |
| **Total adjusted operating expenses** | | | | | |
| IFRS non-transaction operating expenses (memo) | | | | | |

### KL8c. Operating-leverage reads

- **Drop-through = ΔAOI ÷ ΔTMD, YoY** — the share of each new TMD dollar that reaches AOI. Report the quarter and the trailing four quarters, against management's long-run figure in Reference Anchors. A quarter far below it needs a named cause (seasonal investment, a cost line, a one-off).
- **TMD growth ÷ adjusted-opex growth** is management's preferred ratio; report it but score drop-through.
- **Any line growing faster than TMD** is named with management's reason. General and administrative growth is tested for run-rate items: public-company cost, U.S. charter and compliance build, leadership transition, legal.
- **Productivity and AI:** capture headcount, revenue or TMD per employee, customer-service automation and any quantified AI saving. Credit only figures stated in the primary documents; a customer-service line growing far slower than volume is the corroboration.
- **"Investment quarter" framing** (a low AOI guide explained by timing) is scored one quarter later: did the next quarter's AOI recover by at least the amount attributed to timing?

---

## KL9. Guidance, Credibility & the Reframing Log (annotates core 3e)

### KL9a. Guidance annotations

Populate core 3e's next-quarter and full-year tables with the four guided lines — **GMV, revenue (and % of GMV), TMD (and % of GMV), AOI (and % of revenue)** — plus Beat / In range / Miss against the prior guide for each. Forward IOMA per the Appendix. Additional rules:

- **Implied quarter.** When the next quarter is implied by the full-year guide, show the arithmetic (full-year range − year-to-date actual), the implied YoY and QoQ growth, and the same quarter's QoQ growth in the prior two years.
- **Basis check.** Before scoring a beat, confirm the guide and the actual are on the same accounting and FX basis. Restate the guide to the reported basis when a presentation change was assumed and did not occur, or the reverse, and score the restated comparison.
- **"Reiterated" is not "unchanged".** When a guide is reiterated while one of its assumptions is removed or added, state the direction of the implicit change.
- **Unscripted run-rate statements** ("tracking above guidance", quarter-to-date growth) are recorded with the speaker and scored at the next print.

### KL9b. Credibility table

| Guide given | Line | Range | Actual | Position | Basis-adjusted position | Explanation |
|---|---|---|---|---|---|---|

Carry the last six guides. Report the hit rate separately for GMV, revenue, TMD and AOI — Klarna's pattern has been volume and revenue cut while margin lines beat.

### KL9c. Reframing log (owned here)

One row per change in what Klarna asks to be judged on or how it presents itself: north-star metric, guided lines, metric definitions, accounting presentation announced or withdrawn, disclosures added or dropped, long-term targets added, changed or no longer repeated. Columns: **Date | What changed | Stated reason | Effect on comparability | Still open?** Seed entries are in Reference Anchors (GMV to TMD as north star; fair-value presentation planned then withdrawn; FY26 volume and revenue guide cut).

### KL9d. CFO transition

Until two prints after the new CFO's start: record changes in guidance philosophy (ranges, lines guided, conservatism), any re-basing of metrics or targets, first-year outlook framing, and reserve or provisioning-policy changes. An incoming CFO often re-bases; a re-base that lowers the bar is logged in KL9c, not treated as a miss or a beat.

---

## KL10. Cross-Examination — Peers, Outside Data & Attribution Test

This section applies the **claim-check skill's method** to Klarna's standing claims every print: turn each claim into a testable prediction, gather peer and outside evidence, size-check it, give a verdict. For a new "why did Klarna perform this way" question beyond the ledger, run claim-check in full. This section owns all peer data and attribution verdicts.

**(a) Intake (extends core Step 0; never blocks the report):**

| Source | Role | Status | Timing vs KLAR |
|---|---|---|---|
| Affirm (AFRM) — same calendar quarter per the Definitions alignment | Closest competitor: U.S. growth, credit, unit economics | Required — use the release in Yi's Affirm folder or fetch it | usually reports first |
| PayPal (Pay Later disclosures), Block (Afterpay / Cash App Pay Later) | U.S. and European BNPL volume cross-check | Optional | before KLAR |
| Adyen, Zalando, other European e-commerce and payments prints | European and German online demand | Optional | before KLAR |
| German and euro-area retail sales and online retail data (Destatis, Eurostat, HDE) | Tests the Germany claim | Required when Germany is cited [3P] | monthly |
| U.S. card-issuer credit data (delinquency and charge-off trends) | Tests U.S. credit claims | Optional [3P] | monthly / quarterly |

Label any peer cell from a different period "stale — [period]" and mark the verdict provisional.

**(b) Crosswalk with Affirm — check before comparing anything.** TMD ≈ RLTC in purpose, not in content: both deduct provisions, funding and processing, but Affirm also deducts loss on loan purchase commitment and its gain on sales sits in revenue differently; Klarna's active consumers include app log-ins; Klarna's GMV is ≈three-quarters interest-free short-term, Affirm's is mostly longer instalment loans; Klarna is deposit-funded, Affirm capital-markets-funded; Klarna reports IFRS (expected loss at origination in three stages), Affirm US GAAP (lifetime CECL). **Rule: compare growth rates and bps changes, never levels,** and compare U.S. with U.S. where Klarna gives a U.S. figure.

**(c) Attribution ledger (owned here).** One row per driver Klarna cites:

| Klarna claim | Credit / blame | If true, we should see… | Outside evidence | Peer evidence | Size check | Verdict |
|---|---|---|---|---|---|---|

**Standing claims to carry each print:**
1. **Ex-U.S. and German softness is the consumer and the market** (blame) → German online retail and peers with German exposure slowing by a similar amount in the same period; Klarna's share at German merchants not falling.
2. **FX turned from tailwind to headwind** (blame) → the reported-vs-LfL gap matches the currency moves at the stated rates.
3. **U.S. growth comes from distribution and Fair Financing, not looser credit** (credit) → U.S. delinquency flat or down by product; Affirm's U.S. growth and credit moving similarly; approval or pricing changes disclosed.
4. **Provisions fell on better underwriting and more offloading** (credit) → offload-adjusted provisions (KL4c) also down; cohorts inside the band; delinquency not rising. Split the fall between the two causes.
5. **Fair Financing delinquency is up because of card financing** (blame on mix) → card share and card delinquency large enough to explain the move (KL4c).
6. **Margin expansion is mix and efficiency** (credit) → underlying TMD growth after KL6c still ahead of GMV; processing and servicing not rising as a % of GMV.
7. **Low AOI in an "investment quarter" is timing** (blame on timing) → the next quarter recovers by the stated amount (KL8c).
8. **Merchant-led acquisition is far cheaper than banks'** (credit) → sales and marketing per net new active consumer and per new card user, against Chime, SoFi or Affirm where disclosed.

**Verdict scale — blame claims:** **MARKET** (outside data or a major peer shows the same driver in the same period at a comparable size) · **ABSORBABLE → EXECUTION GAP** (peers faced it and held results) · **KLARNA-SPECIFIC** · **UNVERIFIABLE** (carry as untested; never default to "external"). **Credit claims:** **CORROBORATED** · **PARTLY** (true but too small to explain the move) · **NOT CORROBORATED**. **Recurring-excuse rule:** the same external driver cited three or more consecutive quarters without corroboration is reclassified KLARNA-SPECIFIC.

**(d) Affirm cross-read — minimum rows** (growth and change only):

| Spread (same calendar quarter) | This Q | Prior Q |
|---|---|---|
| Klarna U.S. GMV growth − Affirm GMV growth (pts) | | |
| Klarna take-rate Δ − Affirm revenue % of GMV Δ (bps YoY) | | |
| Klarna TMD % of GMV Δ − Affirm RLTC % of GMV Δ (bps YoY) | | |
| Klarna U.S. Fair Financing 30+ delinquency Δ − Affirm 30+ delinquency Δ (bps YoY) | | |
| Klarna adjusted-opex growth − Affirm adjusted-opex growth (pts) | | |

**Read:** a spread that improves because the peer deteriorated is not improvement — say so.

---

## KL11. Competitive & Regulatory Watch

### KL11a. Competitive dynamics

- **Affirm** — the direct U.S. rival for large merchants, wallets and platforms; partnerships have moved between the two. Track every named win, loss or shared (non-exclusive) placement, and Affirm's entry into Klarna's European markets.
- **PayPal** — largest BNPL volume in Germany and a default at many European checkouts; the most relevant competitor for the ex-U.S. slowdown.
- **Block (Afterpay / Cash App)**, **Zip**, **Sezzle** — U.S. short-term BNPL.
- **Card issuers and networks** — instalment features on existing cards; network instalment products.
- **Neobanks** (Revolut, Chime, SoFi, Cash App, Nubank's international push) — competitors for the card, the balance and the "everyday" relationship that pillar B depends on.
- **Agent-led and assistant-led checkout** — who controls payment selection when an AI agent completes the purchase; record Klarna's stated integrations and any volume.

### KL11b. Regulation

- **U.K.:** BNPL brought under FCA regulation (affordability checks, disclosures) — track the effect on U.K. approval rates, volume and cost.
- **EU:** revised Consumer Credit Directive applying to interest-free short-term credit — implementation dates by market and stated impact; Swedish regulator (Finansinspektionen) actions on the banking entity.
- **U.S.:** CFPB stance on BNPL; state licensing; credit-bureau furnishing of BNPL loans; the bank charter process (stage owned by KL5d).
- **Customs and cross-border rules** affecting low-value e-commerce imports — cited by management as a European volume factor; treat as a blame claim (KL10c).

### KL11c. Reads

- A large partner moving to non-exclusive or to a rival = pillar A watch item; size it from the partner ledger.
- New affordability rules that cut approval rates show up first in Pay Later volume in that market — check the regional growth row before accepting "no material impact".

---

## KL12. KLAR-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items with an owner above are not repeated here (CFO transition → KL9d; presentation changes → KL9c; charter → KL5d; partners → KL7b; product launches → KL3e; regulation → KL11b).

- **Founder-CEO and control** — Sebastian Siemiatkowski's role, voting structure, large-holder sales (Sequoia and other pre-IPO holders), board changes, the incoming North America lead and CMO succession.
- **Tax** — the effective rate, why tax is paid in loss periods, unrecognized deferred tax assets, any tax dispute or structural change.
- **Unexplained balance-sheet lines** — any new or fast-growing line (for example other financial assets at amortized cost), large moves in debt securities or cash, and the reason given.
- **Legal and conduct** — litigation, regulatory fines, anti-money-laundering findings, data or AI-conduct matters, in any market.
- **AI and workforce statements** — headcount plans, AI replacing roles, reversals of earlier statements; these have moved the stock and the brand before.
- **Macro and consumer commentary** — by region; tone changes on the U.S. consumer, Germany and the Nordics.
- **Capital markets** — follow-on or secondary offerings, lock-up expiries, convertible or AT1 issuance, any buyback discussion (also in the Dilution Notes).
- **M&A and divestitures** — acquisitions, sale of portfolios or non-core units, and their effect on comparisons.
- **Subsequent events** — anything between quarter-end and the report date, including out-of-cycle announcements made the week before results.
- **Q&A items that fit nowhere else** — including any question management declined to answer.
- **Anything new** — a topic management raised for the first time this quarter that none of KL1–KL11 covers. Capture it even if it cannot be quantified; if it recurs next quarter, propose a section for it.

If none surface, write "no KLAR-specific overlay items this quarter."

---

## KL13. KLAR-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration: each row carries a rubric verdict ([+] / [~] / [-] per the Thesis Tracker), one line of evidence, and the section where the evidence lives.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| A. Network growth and revenue per consumer — GMV LfL, U.S. vs ex-U.S., ARPAC, distribution converting to volume | | | KL1 / KL7 |
| B. From BNPL to everyday finance — Fair Financing, card penetration, memberships, advertising, stage ladder | | | KL3 |
| C. Credit quality and funding durability — offload-adjusted provisions, delinquency by product, cohorts, deposits, net loan-sale result, capital | | | KL4 / KL5 |
| D. Unit economics and operating leverage — underlying TMD growth, U.S. margin curve, drop-through, IFRS net income | | | KL2 / KL6 / KL8 |
| Guidance and credibility (modifier) — basis-adjusted position vs guide, implied next-quarter step, reframing-log entries | | | KL9 |
| Attribution (modifier) — which management explanations were corroborated, which were not | | | KL10 |
| Competitive and regulatory backdrop (modifier) | | | KL11 |

**Close (2–3 sentences):** the composite-rule outcome; the single item most likely to change the read next quarter; and any change to the model drivers implied by the print (GMV growth by region, take rate, provisions % of GMV, TMD % of GMV, U.S. TMD margin, adjusted opex growth, share-based payments).

---

## KLAR Dilution & Share-Count Notes

Calibration for core 3g's share-count and forward-dilution blocks (this section owns the dilution read).

- **Share-based payments are the main dilution source,** with an annual grant cycle that peaks in Q3. Track them as a % of revenue and of TMD, and against AOI — while share-based payments exceed AOI, adjusted profit is not shareholder profit.
- **No buyback.** Capital goes to growth and regulatory capital. A buyback announcement while IFRS net income is negative would be a regime change — flag it.
- **Recently listed:** lock-up expiries, secondary sales by pre-IPO holders and insider sales can move the stock without operating news; record dates and sizes.
- **AT1 instruments** sit in non-controlling interests; their coupons reduce income attributable to shareholders. EPS is computed on attributable income.
- **Share count:** take basic and diluted weighted shares from the income statement; diluted equals basic in loss periods — note the anti-dilutive instruments excluded. No share-count guide: mark "n/a — not guided".
- **Verdict framing:** is share-based payment per dollar of TMD falling year over year, and is equity per share rising?

---

## Appendix: Conventions, Chart Additions, Valuation Hook & Durable Franchises

**IOMA conventions (owned here; render in core 3c-1 and 3e):**
- **Default: "IOMA (AOI basis)"** = ΔAdjusted operating income ÷ ΔRevenue, YoY — the core definition.
- **Two companion rows, always shown beside it:** **ΔTMD ÷ ΔRevenue** (how much of new revenue survives transaction costs) and **drop-through, ΔAOI ÷ ΔTMD** (owned by KL8c). IOMA is their product, so the pair shows whether a change came from unit economics or from opex.
- **Presentation changes distort the denominator.** If a period's revenue is affected by a presentation change (KL5c), compute IOMA on the comparable basis and label it; TMD-based drop-through is unaffected and becomes the lead figure.
- **Forward IOMA** from the guided revenue and AOI midpoints against the prior-year actuals, quarter and full year; add forward drop-through from the TMD guide.
- **IOMA (IFRS)** on request only.

**ROE conventions (core 3c-2 financials exception — owned here):**
- **ROE replaces ROIC.** Klarna is a licensed bank; deposits are operating funding, so invested capital is not meaningful. Label it ROE and say why.
- **Normalized net income** = net income attributable to shareholders ± quantified one-off items (restructuring, IPO-related costs, impairments, gains or losses on portfolio or business sales, discrete tax items), each tax-effected, same treatment in the prior-year quarter. Share-based payments stay in. AT1 coupons are already excluded from attributable income.
- **Denominator:** average equity excluding non-controlling interests. Add a **ROTE** row on average tangible equity (less goodwill and intangibles).
- **Tax:** Klarna's reported rate is not usable while it books tax on losses; use the statutory rate of the main operating entity (Sweden 20.6%) for tax-effecting one-offs and name it.
- **When normalized income is negative,** report the figure, mark the interpretation n/m, and add a memo row: annualized AOI less share-based payments, tax-effected, ÷ average equity — an indicative earning-power return, labeled as such.
- **Hurdle:** ≈12% cost of equity (module setting for a growth-stage consumer lender).

**Cash flow (instruction for core 3g):** operating cash flow is dominated by movements in deposits, receivables and loan sales and is not a measure of cash earnings. Render the statement lines, do not compute a conventional FCF, and state instead: adjusted operating income less share-based payments, tax paid and capitalized software; and the change in equity excluding non-controlling interests.

**Trend-chart additions (core Step 2b):** Klarna has no gross-profit line — put **TMD** in that slot (role `profit`, margin on revenue), and chart **GMV** in the bookings slot (role `bookings`, YoY growth; note LfL growth under the chart). Charted cost lines: the three transaction-cost lines, then the four adjusted opex lines. Operating income on the guided basis (AOI), with a second chart for IFRS operating profit. GMV, revenue, TMD and AOI carry next-quarter and full-year guides; at the Q3 print the Q4 column is "implied".

**Valuation hook (for the universal valuation module):** P/E is not meaningful while IFRS income is near zero. Use price ÷ trailing TMD, price ÷ forward AOI, price ÷ book and tangible book, and price ÷ sales; compare with Affirm on market cap ÷ RLTC and ÷ adjusted operating income, noting the crosswalk limits in KL10b.

**Named durable franchises (Waymo / TPU precedent — track explicitly every quarter):** Pay Later, Pay in Full, Fair Financing, Klarna Card, Klarna balance and savings accounts, the Klarna app; partners and programmes J.P. Morgan Payments, Adyen, Worldline, Worldpay, Fiserv Clover, Stripe, Shopify, Apple Pay, Google Pay, Apple Upgrade, Walmart / OnePay, eBay, Airbnb, DoorDash; U.S. partner bank WebBank and the proposed Klarna Bank USA; competitor franchises Affirm (and Affirm Card), PayPal Pay Later, Afterpay / Cash App. Membership tier names, AI assistant names and campaign names rotate — capture those at runtime only.

---

## Source-Attribution Discipline

Across every table in this module:

- **Driver — Earnings Release:** pull only from the 6-K exhibits (earnings release and press release) and the company's supplementary tables. Paraphrase management's stated reason in 5–10 words.
- **Driver — Earnings Call:** pull only from prepared remarks and Q&A in the primary transcript. Same length discipline. Call summaries and highlights articles are not a source.
- If a source states no driver for a metric: write **"not disclosed"**. Do not guess. Do not pull from prior quarters or sell-side notes.
- If only one source addresses a driver: fill that column, mark the other "not disclosed".
- Peer and outside data appear only in KL10 and KL11, tagged with source and period.
