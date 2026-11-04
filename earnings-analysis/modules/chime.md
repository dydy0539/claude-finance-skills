# Chime Financial (CHME) — Company-Specific Module

Read this module when analyzing Chime earnings. It extends the core earnings-analysis skill with neobank-specific operating metrics (active members, engagement, ARPAM), interchange economics and Durbin Amendment exposure, credit-product adoption, banking-partner dependency, and the engagement mechanics of Chime's fee-free digital-banking model.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per CHIME3") instead of restating it. For CHIME the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Thesis pillars and scoring rubric | **CHIME Thesis Tracker** (rubric only — no separate scorecard renders) | CHIME10 applies it |
| Active members, net adds, retention, direct-deposit penetration, purchase volume per member | **CHIME1** | CHIME5/6 point here for DD and engagement reads |
| Revenue-line table (payments / platform) | **core 3d** (CHIME2a supplies the rows — no second table) | — |
| Platform-revenue decomposition, ARPAM and its sources, cohort curves | **CHIME2** | — |
| Implied interchange rate, Durbin mechanics, partner asset thresholds, legislative watch | **CHIME3** | CHIME8b points here; 3j does not repeat |
| Credit portfolio, credit quality, attach rate, Credit Builder | **CHIME4** | — |
| Deposits, savings balances / APY, banking-partner structure and relationship health, partner regulatory actions | **CHIME5** | CHIME6e and CHIME8 point here; 3j does not repeat |
| SpotMe, early direct deposit, Chime+, multi-product attach | **CHIME6** | — |
| GAAP / adjusted profitability | **core 3b**, annotated per CHIME7a | — |
| Opex leverage, CAC and payback | **CHIME7b / 7c** | — |
| SBC, share count, IPO-stage dilution (lockups, secondaries, insider sales) | **CHIME Dilution & Share-Count Notes** (core 3g renders the tables) | CHIME7d points there; 3j does not repeat |
| FCF (deposit / portfolio flows stripped) | **core 3g**, per CHIME7f instruction | — |
| Competitive map and non-Durbin regulation (CFPB, charter debate, EWA, MTLs) | **CHIME8** | — |
| Guidance table, forward IOMA | **core 3e**, annotated per the Definitions row | — |
| Catch-all items | **core 3j**, with CHIME9's prompts folded into the same list | — |
| Bottom line | **CHIME10 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated Q1 2026 — re-verify every print

Keep every hard-coded number here and nowhere else; update this block when a new print is analyzed. Sections describe *what to look for*, not last quarter's values.

- **Members:** 10.2M active members, +19% YoY. Retention rate ~76%.
- **ARPAM:** $263 annualized, +5% YoY.
- **Revenue mix:** payments revenue ~67% of total, platform-related ~33%; debit interchange ~72–75% of total revenue.
- **Profitability:** first GAAP-profitable quarter Q1 2026 — $53M net income, 8% margin; adj EBITDA margin ~18%.
- **Banking partners:** The Bancorp Bank and Stride Bank, both below the $10B Durbin asset threshold.
- **Product parameters:** SpotMe up to $200 fee-free overdraft (direct-deposit-qualified, optional tip); Instant Loans up to $500, three-month term, no credit check for pre-approved DD users; secured card 1.5% cash back with direct deposit.
- **Calibration bands:** active-member growth 15%+ healthy / <10% flag; retention ≥76% healthy / <70% flag; ARPAM growth 5%+ healthy; CAC payback <12 months healthy (<6 excellent) / >18 flag; Chime+ penetration >10% of actives = meaningful; credit attach ≥10% meaningful / <5% marginal; a single banking partner holding >70% of deposits = single point of failure.
- **Pre-IPO investors** (sell-down watch): Sequoia, DST Global, General Atlantic, Tiger Global, among others.

---

## Chime Context

Chime is a digital-first consumer banking platform on a banking-as-a-service model. Chime is **not a bank** — FDIC-insured partners hold member deposits, issue debit and credit cards, and originate loans; Chime provides the technology, brand, acquisition, and member experience. The value proposition — no monthly fees, no minimum balances, no overdraft fees, early direct deposit — inverts the traditional fee model for younger, paycheck-to-paycheck consumers underserved by incumbents.

**Structural characteristics (each owned by the section named):**

- **Interchange dependency is the central structural feature** — revenue concentration in one line is higher than almost any public fintech: a powerful current margin profile via the Durbin exemption, and an existential regulatory risk (CHIME3).
- **ARPAM is the unit-economics KPI** — the neobank ARPU; expands via interchange volume per member, credit attach, and subscription adoption (CHIME2).
- **Direct deposit is the engagement anchor** — the single best predictor of member LTV; converts a "try it" user into a primary banking relationship (CHIME1).
- **Banking-partner dependency** — the operating model rests on Bancorp and Stride (CHIME5).

**Three thesis pillars** (statements and rubric in the Thesis Tracker; verdicts in CHIME10): (A) member growth + engagement deepening — CHIME1, CHIME6; (B) revenue diversification beyond interchange — CHIME2, CHIME3, CHIME4, CHIME6c; (C) profitable unit economics at scale — CHIME7, CHIME2.

---

## Chime Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Chime) | Owner |
|---|---|---|
| **Payments revenue** | Predominantly debit interchange; a function of active members × transactions per member × average transaction size × interchange rate. | 3d / CHIME3 |
| **Platform-related revenue** | ATM fees, lending / credit product revenue (interest and fees from Instant Loans and the secured card), Chime+ subscription revenue, other ancillary services. | 3d / CHIME2b |
| **Active member** | Confirm Chime's definition each print (any transaction in trailing 12 months vs trailing quarter vs monthly) — it drives ARPAM computation and comparability. | CHIME1 |
| **ARPAM** | Average revenue per active member, annualized. | CHIME2 |
| **Durbin Amendment** | 2010 (Dodd-Frank) cap on debit interchange for banks above $10B in assets; issuers below earn the exempt (higher) rate, roughly 2–3x the regulated rate. | CHIME3 |
| **Fiscal year** | Calendar year (Q1 = Jan–Mar). Q4 strongest for interchange (holiday spend); Q1 can be soft; tax-refund season (Q1–Q2) drives deposit inflows and acquisition. | CHIME5 / 3j |
| **Guidance cadence** | Recently public — practices still forming. Populate core 3e with whatever lines are guided; the *selection* of guided metrics is itself signal about what management wants the market to focus on. Forward IOMA per core 3e on adj EBITDA if OI is not guided (label it). | 3e |

---

## CHIME Thesis Tracker (rubric — applied in CHIME10; no separate scorecard renders)

**The point of this report is to verify or falsify the three-pillar CHIME thesis.** The pillar statements and rubric below are the scoring standard; the verdict table itself is CHIME10 (written once, in Step 4's slot). Valuation is intentionally out of scope.

| Pillar | Statement |
|---|---|
| **A. Member growth + engagement deepening** | Active members growing at scale while engagement per member deepens — direct-deposit penetration rising, purchase volume per member increasing, multi-product attach expanding, retention best-in-class among neobanks. |
| **B. Revenue diversification beyond interchange** | Structural interchange dependency falling via scaled credit products, growing platform revenue, and non-interchange ARPAM — building resilience against Durbin expansion. |
| **C. Profitable unit economics at scale** | ARPAM minus member-level costs supports sustained GAAP profitability, operating leverage emerges as the base scales, and CAC payback is reasonable vs member LTV. |

**Scoring rubric:**

| Pillar | Evidence lives in | [+] Positive | [~] Mixed | [-] Negative |
|---|---|---|---|---|
| A | CHIME1, CHIME6 | Active members ≥15% YoY; DD penetration rising or stable at high levels; purchase volume per member up YoY; retention at/above band; multi-product attach rising; SpotMe usage growing | Member growth decelerating to low double digits but per-member engagement improving, OR member growth holding but DD penetration plateauing — one dimension softening | Member growth <10% AND engagement flattening / declining; retention below the flag band; DD penetration declining (secondary-account usage) |
| B | CHIME2, CHIME3, CHIME4, CHIME6c | Platform revenue growing faster than payments as a share of total; credit originations scaling without credit deterioration; ARPAM expansion partly non-interchange; Chime+ subscribers growing; interchange % of revenue declining even modestly | Credit still <10% of revenue; ARPAM growth entirely interchange-driven; Chime+ slower than expected — narrative credible but not yet in the numbers | Platform revenue stagnant / declining as % of total; credit loss rates limit scaling; no visible path below ~70% interchange dependency; Durbin risk unmitigated |
| C | CHIME7, CHIME2 | GAAP net income positive and growing; adj EBITDA margin expanding; opex growing slower than revenue; CAC payback inside the healthy band; SBC % of revenue declining; FCF positive | GAAP profitable but margins flat (no leverage), OR profitable but dependent on disruptable interchange economics; CAC rising but offset by higher ARPAM | GAAP profitability lost or margins compressing; opex outgrowing revenue; CAC payback beyond the flag band; SBC burden rising; profitability guidance walked back |

**Composite rule:** all three [+] → thesis intact and strengthening; two [+] and one [~] → intact with one named watch item; any [-] → thesis challenged on that dimension, and CHIME10's close is reframed around the broken pillar.

---

## CHIME1. Members & Engagement

Top-of-funnel health: active members and engagement depth determine the revenue base. This section owns the direct-deposit and per-member engagement reads.

### CHIME1a. Member Metrics

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Total members (cumulative) | | | | |
| Active members (trailing period — note definition) | | | | |
| Net new active members (quarter) | | | | |
| Direct deposit members (if disclosed) | | | | |
| Direct deposit penetration (DD members ÷ active members) | | | | |
| Member retention rate | | | | |

### CHIME1b. Engagement Metrics

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Total purchase volume (debit card spend) | | | | |
| Purchase volume per active member | | | | |
| Total transactions | | | | |
| Transactions per active member | | | | |
| Average transaction size (implied: volume ÷ transactions) | | | | |

### CHIME1c. Engagement Reads

- **Active-member growth** vs the calibration bands: decelerating below the flag band = saturation in the core demographic, competitive pressure (Cash App, SoFi — CHIME8), or rising CAC (CHIME7c) — the growth-story risk.
- **DD penetration rising** = members using Chime as their primary bank — the single best engagement signal (DD members carry higher ARPAM and lower churn). **Declining** = opening but not committing — red flag for LTV and retention.
- **Purchase volume per member rising** = existing members spending more — the interchange-side ARPAM lever even at flat member counts.
- **Average transaction size falling while transaction count rises** = routine, smaller purchases (groceries, transit, subscriptions) — positive for depth; a declining transaction *count* is the concerning signal.
- **Retention** vs the bands.

---

## CHIME2. Revenue & ARPAM Decomposition

Revenue = active members × ARPAM. This section owns the ARPAM read and the diversification evidence.

### CHIME2a. Revenue Breakdown — rows for core 3d (no separate table)

Core 3d renders the revenue-line table for CHIME with rows **Payments revenue (interchange-driven) | Platform-related revenue | Total revenue** and columns Result | YoY Δ% | % of total | Driver — Press Release | Driver — Earnings Call. The read is the mix shift: platform share rising = diversification in the numbers (Pillar B).

### CHIME2b. Platform Revenue Decomposition (if disclosed)

| Component | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| ATM fee revenue | | | | |
| Lending / credit product revenue | | | | |
| Chime+ subscription revenue | | | | |
| Other platform revenue | | | | |

### CHIME2c. ARPAM

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| ARPAM (annualized) | | | | |
| ARPAM from payments revenue (implied) | | | | |
| ARPAM from platform revenue (implied) | | | | |

### CHIME2d. ARPAM Reads

- **ARPAM growth** vs the calibration band = each member generating more revenue.
- **Driven primarily by interchange** = core engine working but diversification not yet contributing → Pillar B mixed. **Driven by platform revenue** = diversification happening → Pillar B positive.
- **Flat or declining** = weakening engagement (lower spend per member) or newer cohorts diluting the blend — investigate by cohort if disclosed.
- **Cohort aging curves** (if disclosed) are the highest-quality signal: older cohorts should show higher ARPAM than newer ones at the same age (platform improvement); newer cohorts lower at the same age = saturation into lower-value demographics.

---

## CHIME3. Interchange Economics & Durbin Amendment Exposure

No parallel in any other module: revenue concentration in debit interchange creates an existential regulatory risk tracked every quarter. This section owns all Durbin and interchange-rate reads.

### CHIME3a. Interchange Economics

| Metric | Result | YoY Δ | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Total debit card purchase volume | | | | |
| Payments revenue (interchange) | | | | |
| Implied interchange rate (payments rev ÷ purchase volume) | | | | |
| Interchange rate YoY change (bps) | | | | |

### CHIME3b. Durbin Amendment Mechanics

Chime's partners sit below the threshold (Definitions), so Chime earns the exempt rate. If Durbin were expanded — to smaller banks, to fintech partners of smaller banks, or to all debit interchange regardless of issuer size — interchange revenue per transaction could fall 40–60%; at Chime's concentration that is structurally devastating absent significant diversification.

| Item | Status / Update | Source |
|---|---|---|
| Bancorp Bank total assets (vs. $10B threshold) | | 10-Q / earnings materials |
| Stride Bank total assets (vs. $10B threshold) | | 10-Q / earnings materials |
| Legislative activity on Durbin expansion | | Earnings call / regulatory filings |
| Federal Reserve rulemaking on interchange | | Earnings call / regulatory filings |
| Credit Card Competition Act (CCCA) status | | Earnings call / regulatory filings |
| Management commentary on interchange risk | | Earnings call |
| Any disclosed hedging or mitigation strategy | | Earnings call / shareholder letter |

### CHIME3c. Durbin Reads

- **Partner assets well below $10B** = exemption safe for now. **Approaching $10B** = significant flag — a partner crossing loses the exemption on its transactions; watch for Chime adding partners to manage per-partner concentration (partner structure per CHIME5b).
- **Legislative momentum** — even without passage, depresses valuation; track sponsors, committee activity, lobbying / contingency commentary.
- **Management proactively discussing diversification** = risk recognized and mitigation funded — positive long-term even if it implies near-term margin pressure. **No Durbin commentary** — or a deflected analyst question — is itself a flag.
- **Implied interchange rate declining** = attribute to (a) network rate changes (Visa/Mastercard), (b) merchant-category mix, or (c) early regulatory pressure; small bps moves have outsized revenue impact at Chime's volume.

---

## CHIME4. Credit Products & Loan Health

Credit is early-stage — the diversification narrative, not the core business (unlike Affirm, where credit is the business). Track adoption velocity and credit quality together.

### CHIME4a. Credit Product Portfolio

| Product | Outstanding Balance / Volume | YoY Δ% | Active Users | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|---|
| Secured Credit Card (Credit Builder) | | | | | |
| Instant Loans | | | | | |
| Credit Builder (original product) | | | | | |
| **Total credit portfolio** | | | | | |

### CHIME4b. Credit Quality

| Metric | Result | YoY Δ | Sequential Δ | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|---|
| 30+ day delinquency rate | | | | | |
| Net charge-off rate (annualized) | | | | | |
| Provision for credit losses | | | | | |
| Allowance for credit losses | | | | | |
| Provision as % of credit revenue | | | | | |

### CHIME4c. Credit Product Reads

- **Secured card adoption growing** = low-risk (deposit-backed), builds credit history and deepens engagement; the cash-back-with-DD loop reinforces CHIME1's anchor.
- **Instant Loans scaling** = the higher-risk, higher-reward bet on a thin-file population — watch loss rates closely. Spiking losses are expected early (new product, new models), but losses above what management guided or implied = underwriting immaturity; Chime's credit models are far less proven than Affirm's decade of iteration.
- **Credit revenue rising as % of platform revenue** = diversification working at the revenue line (CHIME2b).
- **Provision growing faster than credit revenue** = products not yet unit-economics positive — acceptable early, concerning if the trajectory does not improve.
- **Attach rate (credit users ÷ active members)** — estimate if not disclosed; grade vs the calibration bands.

### CHIME4d. Credit Builder Impact

Track any disclosed data on average credit-score improvement for Credit Builder users, aggregated impact data or testimonials, and whether Credit Builder usage predicts adoption of other credit products. It is both a product metric and a brand metric — "Chime helped me build credit" is an acquisition and retention narrative.

---

## CHIME5. Deposits & Banking Partner Structure

Deposits are the liability side of Chime's (partner-held) balance sheet; growth signals trust and engagement depth. This section owns the banking-partner relationship and partner-regulatory reads.

### CHIME5a. Deposit Metrics

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Total member deposits | | | | |
| Average deposit balance per active member | | | | |
| Direct deposit volume (inflows) | | | | |
| Savings account members / balances (if disclosed) | | | | |
| High-yield savings APY offered vs. competitors | | | | |

### CHIME5b. Banking Partner Structure

| Item | Status | Notes |
|---|---|---|
| The Bancorp Bank — relationship health | | Contract renewals, renegotiations, fee-structure / interchange-share changes |
| Stride Bank — relationship health | | Same |
| Deposit allocation between partners | | If disclosed |
| Savings Sweep Program status | | Cross-bank FDIC coverage |
| Any new banking partner additions | | |
| Any regulatory actions against banking partners | | Consent orders, asset caps, fintech-partnership restrictions (OCC / state regulators) |

### CHIME5c. Deposit & Partner Reads

- **Deposit growth outpacing member growth** = more per capita — supports the primary-relationship thesis; **lagging** = secondary-account usage or higher-yield competition.
- **Average balance rising** = higher-capacity members joining or existing members consolidating — either is positive.
- **Savings APY competitive** = yield used as an acquisition / retention tool; materially below Ally, Marcus, SoFi = outflow risk.
- **Partner concentration** vs the calibration band; diversification reduces dependency risk.
- **Partner term changes** (e.g. a larger interchange share demanded) directly compress Chime's economics — flag any renegotiation.
- **Regulatory action against a partner** = immediate operational risk — could constrain onboarding or transaction processing; investigate scope, remediation timeline, and backup capacity at the other partner.

---

## CHIME6. Product Adoption & Engagement Deepening

Multi-product attach is the key to member LTV and ARPAM expansion. Direct-deposit penetration itself is CHIME1's read; savings balances / APY are CHIME5a's.

### CHIME6a. SpotMe Deep Dive

SpotMe (parameters in Reference Anchors) is the signature feature and the most important engagement and retention tool.

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| SpotMe eligible members (if disclosed) | | | | |
| SpotMe usage rate (% of eligible who use) | | | | |
| SpotMe volume (total $ advanced) | | | | |
| SpotMe tip revenue (if disclosed) | | | | |
| SpotMe loss rate (% not repaid) | | | | |

**Reads:** usage rising = members substituting fee-free overdraft for traditional overdraft or payday lending; usage declining = improved financial health (positive) or alternatives found (investigate). Loss rate stable and low = the DD qualifying criterion works as a credit screen; **loss rate rising = consumer-stress signal** — cross-reference macro commentary (3j). Tip revenue rising = members see value and pay voluntarily; falling = cost sensitivity or novelty fading.

### CHIME6b. Early Direct Deposit

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Members using early direct deposit | | | | |
| Average days early (if disclosed) | | | | |

Early DD (paychecks 1–2 days before traditional settlement) is the primary acquisition and retention hook; track adoption and feature changes (regulatory classification risk per CHIME8b).

### CHIME6c. Chime+ (Premium Tier)

| Metric | Result | YoY Δ% | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Chime+ subscribers | | | | |
| Chime+ as % of active members | | | | |
| Chime+ subscription revenue | | | | |
| Chime+ ARPAM premium vs. free tier | | | | |

**Reads:** subscribers growing = willingness-to-pay on top of a free product — directly addresses Pillar B; penetration vs the calibration band; ARPAM premium meaningfully above free tier = real expansion lever rather than cannibalized interchange; high churn = feature set or pricing not sustaining value.

### CHIME6d. Multi-Product Attach

| Metric | Result | YoY Δ | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Members using 2+ products | | | | |
| Members using 3+ products | | | | |
| Average products per active member | | | | |

**Read:** attach rising = platform deepening (checking + savings + credit + SpotMe) — drives ARPAM and retention; flat = members not discovering beyond their initial use case — product-marketing / awareness issue.

### CHIME6e. High-Yield Savings

Renders in CHIME5a (savings members, balances, APY vs competitors) — no separate table.

---

## CHIME7. Profitability & GAAP Path

Tracks whether profitability (milestone in Reference Anchors) is sustained and operating leverage is emerging.

### CHIME7a. Profitability Metrics — rows for core 3b (no separate table)

Core 3b renders GAAP net income and margin, adjusted EBITDA and margin, GAAP operating income and margin with Driver — Press Release / Earnings Call columns. CHIME reads under it:

- **GAAP net income positive and growing** = the model works at scale; **positive but flat / declining** = revenue growth absorbed by cost growth — identify the lines via CHIME7b.
- **Adj EBITDA margin expanding** = underlying efficiency improving even where GAAP is distorted by SBC or one-timers.
- **GAAP-vs-adjusted gap** = the SBC component; post-IPO vesting waves can distort GAAP for several quarters (Dilution Notes).

### CHIME7b. Operating Expense Leverage

| Line Item | Result | % of Revenue | YoY Δ% | YoY Δ (% of Rev) |
|---|---|---|---|---|
| Member support / servicing | | | | |
| Technology & development | | | | |
| Sales & marketing | | | | |
| General & administrative | | | | |
| Provision for credit losses | | | | |
| **Total operating expenses** | | | | |

**Read:** S&M % of revenue declining = CAC leverage — brand driving organic acquisition; rising = acquisition getting more expensive (competition or saturation of the low-CAC organic channel). Brand spend (sponsorships, campaigns, referral changes) is judged here by whether it converts to efficient acquisition.

### CHIME7c. Customer Acquisition & Unit Economics

| Metric | Result | YoY Δ | Driver — Press Release | Driver — Earnings Call |
|---|---|---|---|---|
| Sales & marketing expense | | | | |
| Implied CAC (S&M ÷ net new active members) | | | | |
| CAC payback period (CAC ÷ quarterly ARPAM, annualized) | | | | |
| Member LTV / CAC ratio (if disclosed or estimable) | | | | |

**Read:** payback vs the calibration bands; stretching = CAC rising or ARPAM flattening — name which.

### CHIME7d. SBC & Dilution

No table here — SBC expense, SBC % of revenue, and diluted share count render in core 3g per the **CHIME Dilution & Share-Count Notes**.

### CHIME7e. Profitability Reads

Reads are carried in CHIME7a–7c; nothing further renders here.

### CHIME7f. Free Cash Flow — instruction for core 3g

Chime's cash flow statement may carry large movements tied to member deposits (held at partners) and credit-portfolio changes. Compute FCF in core 3g **isolating operating-business cash generation from balance-sheet flows**; note the methodology.

---

## CHIME8. Competitive & Regulatory Watch

### CHIME8a. Competitive Dynamics

- **SoFi** — the most direct public comp; holds a bank charter (deposits and lending on its own balance sheet, but bank regulation) vs Chime's BaaS model (no bank regulation, partner dependency). Benchmark member growth, revenue per member, lending economics.
- **Cash App (Block)** — massive distribution (55M+ monthly transacting actives); direct deposit, debit, BNPL via Afterpay; P2P network effects but less "primary banking" focus. Track banking-product disclosures in Block's earnings.
- **Ally** — largest online-only bank; higher savings yields, full product suite; more affluent, older demographic but competes for digital-first positioning.
- **Traditional banks' digital offerings** — Chase, BofA, Wells cannot match fee-free positioning but have breadth, branches, trust; track fee eliminations / no-fee launches.
- **Other neobanks** — Varo (charter), Current, Dave, MoneyLion — smaller, less funded; track for consolidation or breakout growth.

### CHIME8b. Regulatory Environment (non-Durbin — Durbin is CHIME3)

- **CFPB oversight of fintechs** — scrutiny of earned-wage access, overdraft alternatives, lending to underserved consumers; track enforcement and rulemaking.
- **Fintech charter debate** — whether large fintechs should hold bank charters (direct federal regulation); any Chime move toward its own charter (ILC, OCC fintech, state) would fundamentally change economics — hold deposits directly, eliminate partner dependency, but face capital requirements. Flag even exploratory commentary.
- **State money-transmitter licenses** — disputes or new requirements.
- **Earned-wage-access regulation** — state rules that could reclassify early DD (CHIME6b) and change product economics.
- Partner-regulator actions (OCC / state) are read in **CHIME5c**.

### CHIME8c. Reads

- **SoFi growing members faster** = share pressure — which demographics or products?
- **Cash App DD incentives** = escalation against Chime's engagement anchor; watch DD penetration (CHIME1).
- **Major bank eliminating overdraft fees** = validates the positioning but makes "no fees" table stakes.
- **CFPB action against a neobank** = read-through risk even if not targeted; compare the conduct at issue with Chime's practices.

---

## CHIME9. CHIME-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Everything else that used to sit here has an owner (M&A, subsequent events, generic executive and accounting changes, Q&A capture → core 3j; banking-partner changes → CHIME5b; charter developments → CHIME8b; IPO lockups, secondaries, insider sales, capital structure → Dilution Notes / core 3g; brand and marketing efficiency → CHIME7b; Q&A topic list — Durbin, member growth, ARPAM, credit, SoFi / Cash App, GAAP path, partners — each has an owning section above).

- **Founder-CEO continuity and key hires** — Chris Britt's leadership is part of the thesis; a new Chief Credit Officer or similar hire can signal credit-product acceleration.
- **Definition and accounting changes** — interchange revenue-recognition timing, CECL provisioning as the credit book grows, any change in how ARPAM or active members are defined, new non-GAAP metrics — flag prominently; definition changes distort comparisons.
- **Macro and consumer-health commentary** — spending, employment, savings, paycheck-to-paycheck dynamics; Chime's base is lower-income, younger, and more macro-sensitive than the average financial. Tax-refund-season commentary (Q1–Q2) is a recurring seasonal topic.
- **International interest** — Chime is US-only; any signal of expansion (UK, Canada, LatAm), even hypothetical, is a strategic shift.
- **Technology and fraud** — core-platform changes, fraud losses and prevention milestones (synthetic identity, account takeover), app-performance metrics, feature launches not captured in CHIME6.

If none surface, write "no CHIME-specific overlay items this quarter."

---

## CHIME10. Chime-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration: each row carries a rubric verdict ([+] / [~] / [-] per the Thesis Tracker), one line of evidence, and the section where the evidence lives.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| A. Member growth + engagement — active-member growth and retention, DD penetration, purchase volume per member, multi-product attach, SpotMe, Chime+ adoption | | | CHIME1 / CHIME6 |
| B. Revenue diversification — platform share of revenue, credit scaling vs loss rates, non-interchange ARPAM, Chime+ revenue; interchange rate stability and Durbin status (partner assets, legislation, mitigation) | | | CHIME2 / CHIME3 / CHIME4 |
| C. Profitability & operating leverage — GAAP sustained, adj EBITDA margin, opex vs revenue, CAC payback, GAAP-to-adjusted gap | | | CHIME7 |
| Competitive & structural backdrop (modifier, not a pillar) — SoFi / Cash App / banks, non-Durbin regulation, banking-partner stability | | | CHIME5 / CHIME8 |

**Close (2–3 sentences):** the composite rule outcome (Thesis Tracker), any 3j or dilution-regime item material enough to shift the read (at a recently-IPO'd company, lockup expirations, insider sales, and analyst initiations can be quarter-defining even though non-operational — per Dilution Notes), and any change to consensus model drivers (active-member growth, ARPAM, interchange rate, platform-revenue mix, credit loss rates, adj EBITDA margin) implied by the results.

---

## CHIME Dilution & Share-Count Notes

Calibration for core 3g's share-count and forward-dilution blocks (this section owns the IPO-stage dilution read).

- **IPO-stage dynamics:** lockup expirations (typically 90–180 days post-IPO) can create selling pressure without fundamental news; pre-IPO RSUs and options vest and become tradeable post-lockup, so early public-quarter SBC may run disproportionately high — track whether it normalizes; follow-on / secondary offerings are common in the first 12–18 months; pre-IPO investors (Reference Anchors) typically sell down over 12–24 months — track 13F changes and Form 4 insider sales.
- **No buyback expected** at this stage; capital goes to growth and balance-sheet building.
- **Trailing YoY diluted share count:** from the income statement; expect significant creep in the first post-IPO quarters as pre-IPO RSUs vest, then normalization.
- **Forward guide block:** likely "n/a — not guided"; if EPS and net income are both guided, back into implied shares and mark derived.
- **Cross-check:** frame on whether SBC per active member is declining even as absolute SBC rises — the relevant dilution-quality read for a high-growth neobank.
- **Regime change:** any secondary announcement, lockup expiration date, large insider sales, convertible issuance, or credit-facility change — flag with size and use of proceeds; management's stated capital-allocation priorities are read here.

---

## Source-Attribution Discipline

Across every table in this module:

- **Driver — Press Release**: pull only from the official earnings release, the shareholder letter, and any supplemental tables. Quote management's stated reason, paraphrased to 5–10 words.
- **Driver — Earnings Call**: pull only from prepared remarks and Q&A. Same length discipline.
- If a source does not state a driver for a metric: write **"not disclosed"**. Do not guess. Do not pull from prior quarters or sell-side notes.
- If only one source addresses a driver: fill that column, mark the other "not disclosed".
- For composite drivers (e.g., "higher DD penetration and Card spend"), list the primary one and put a secondary in brackets.
