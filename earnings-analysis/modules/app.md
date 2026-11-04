# AppLovin (APP) — Company-Specific Module

Read this module when analyzing AppLovin earnings. It extends the core earnings-analysis skill with AXON AI engine product-evolution tracking, the e-commerce expansion thesis, the extraordinarily high Adj EBITDA margin profile, the leveraged capital structure inherited from the gaming roll-up era, and the discontinued-operations comp handling for periods that still included the Apps segment.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per A3") instead of restating it. For APP the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Continuing-ops comp rule (Advertising-segment prior-year base for revenue, Adj EBITDA, IOMA) | **Definitions** (one statement) | A1, A4, A8 cite it, never restate |
| Revenue, sequential growth, QoQ Adj EBITDA flow-through | **A1** (QoQ rows have no core equivalent) | 3a carries the YoY revenue line |
| AXON model iteration, product suite (AppDiscovery / MAX / Adjust / Wurl), network scale, privacy adaptation | **A2** | A9 points here for privacy-framework items |
| E-commerce: self-serve status, go-live conversion, advertiser breadth, ROAS claims, GenAI creative, campaign types, TAM framing | **A3** | — |
| Margin lines (Adj EBITDA, margin, GAAP OI, NI, FCF, FCF margin) | **core 3b / 3g** (A4 supplies the APP reads — no second table) | — |
| IOMA calibration (trailing and forward) | **A4** | A8 points here |
| Cost buckets (infra/compute, R&D/headcount, S&M) | **A5** | — |
| SBC, buyback mechanics ("repurchased & withheld"), share count, FCF per diluted share, insider selling | **A6** on the core 3g tables (no second table) | — |
| Debt, net leverage, interest, capital-allocation posture, Tripledot stake | **A7** on the core 3f/3g tables (no second table) | — |
| Guidance forms, no-forward-GAAP-reconciliation note, beat-and-raise | **core 3e**, annotated per **A8** | — |
| Competitive set, regulatory/privacy, M&A, leadership, accounting, macro, seasonality | **core 3j**, with A9's prompts folded into the same list | — |
| Bottom line | **A10 replaces core Step 4** — one bottom line | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated Q4 2025 / early 2026 — re-verify every print

Keep every hard-coded number here and nowhere else; update when a new print is analyzed.

- **Apps divestiture:** sold to Tripledot Studios, closed June 30, 2025, for $400M cash plus ~20% of Tripledot's fully-diluted equity (retained stake sits as a non-current asset). Press releases Q1 2024–Q1 2025 broke out "Advertising Revenue" and "Apps Revenue" separately ("Advertising" was renamed from "Software Platform" in Q1 2025).
- **Margins / leverage calibration:** Adj EBITDA margin 80–84%+ at scale; QoQ flow-through ~95% cited Q4 2025; trailing IOMA >70% in strong quarters, >80% observed; <50% = yellow flag (trailing and forward).
- **E-commerce:** self-serve referral-only with GA targeted H1 2026; go-live conversion ~57% disclosed; prospecting campaigns launched Q4 2025; Stagwell agency partnership March 2026; management TAM framing: non-gaming 5–10x gaming; >1B daily users; advertiser run-rate >$11B; early e-commerce ROAS cited as comparable to Meta Audience Network. Third-party (label as such): analyst estimates of FY2026 e-commerce revenue ~$1.0–1.5B.
- **Cost base:** ~900 employees (late 2025).
- **Capital structure:** ~$3.5B long-term debt (Q3 2025); cash $1.7B (Q3 2025) → $2.5B (Q4 2025); FY2025 buybacks $2.58B; incremental $3.2B authorization added late 2025, ~$3.3B remaining; goodwill ~$1.5B.
- **Leadership:** CEO Adam Foroughi; CFO Matt Stumpf.

---

## AppLovin Context

AppLovin is an AI-powered advertising platform for mobile and web performance marketing. The core technology is **AXON**, a machine-learning engine optimizing targeting and bidding in real time, powering the demand side (**AppDiscovery**) and the supply side (**MAX** mediation), with **Adjust** (measurement) and **Wurl** (CTV) completing the suite (product tracking in A2).

APP is a **single-segment company** since the Apps divestiture (Definitions). Revenue is consolidated under a unified MAX/AXON auction and **is not broken out by advertiser vertical** (gaming vs e-commerce) — vertical diversification must be judged from operating metrics, rollout cadence, and management commentary (A3).

**Investment thesis — five pillars** (each owned by one section; verdicts in A10): (1) **revenue growth durability** on a very large base (A1); (2) **AXON competitive moat** — model iteration, proprietary MAX training data, full-stack integration vs Unity, Google AdMob, Meta Audience Network, The Trade Desk (A2); (3) **e-commerce / non-gaming expansion** — the single biggest bull/bear debate: can a return-signal loop built for game installs translate to web e-commerce (A3); (4) **margin trajectory** — are 80%+ Adj EBITDA margins structurally sustainable (A4/A5); (5) **per-share value creation** — buybacks and FCF vs SBC dilution and the leveraged balance sheet (A6/A7).

---

## APP Reporting Structure — Definitions

Definitions only; interpretive reads live in the owning section.

| Term | Definition (APP) | Owner |
|---|---|---|
| **Revenue** | Consolidated advertising-platform revenue from Q2 2025 onward — no segment or vertical breakdown. | A1 |
| **Adjusted EBITDA** | Net income adjusted for discontinued ops (net of tax), interest, other income/expense (excl. certain recurring items), taxes, D&A and write-offs, non-operating FX, SBC, transaction and restructuring costs, other non-core items. **The primary non-GAAP metric, the guided metric, and the IOMA numerator.** | 3b / A4 |
| **Adjusted EBITDA margin** | Adj EBITDA ÷ revenue; guided directly. | A4 |
| **Free cash flow** | OCF less PP&E purchases and finance-lease principal payments. **Includes both continuing and discontinued ops in transition periods (H1 2025)** — flag when comparing against pure continuing-ops quarters. | 3g / A4 |
| **Dual-class shares** | Class A (public) + Class B (insider, supervoting). Use the **total** A + B count for diluted-share calculations; buybacks reduce Class A; B→A conversion is an insider-selling watch item. | A6 |
| **Discontinued operations & the continuing-ops comp rule** | Apps segment presented as discontinued ops. **For any YoY comparison against Q1 2025 or earlier, use the Advertising-segment figures (revenue and Adj EBITDA) from the prior-year press release as the comp base — never consolidated totals.** If restated continuing-ops figures are unavailable, flag the comp distortion rather than comparing consolidated vs continuing. Applies to 3a, 3c IOMA, and 3e forward IOMA alike; label the adjustment in the output. | Definitions |
| **Seasonality** | Q4 structurally strongest (holiday e-commerce + gaming UA budgets); Q1 weakest (holiday normalization, fewer days). Management guides for the Q4→Q1 step-down explicitly. | Definitions |

---

## A1. Revenue & Growth

Core 3a carries revenue and YoY. A1 adds the sequential rows, which have no core equivalent:

| Metric | This Q | Prior Q | Note |
|---|---|---|---|
| Sequential QoQ revenue growth % | | | Management frames performance QoQ alongside YoY |
| QoQ Adj EBITDA flow-through % (ΔAdj EBITDA ÷ ΔRevenue, sequential) | | | The CFO's operating-leverage metric; capture when disclosed |

**Reads:**
- YoY growth decelerating but still >40% = base effects; distinguish law-of-large-numbers deceleration from competitive pressure.
- Sequential acceleration = e-commerce ramp likely contributing (A3); bullish for diversification.
- Sequential decline beyond guided Q4→Q1 seasonality (Definitions) = yellow flag.
- QoQ flow-through >80% = structural margin profile intact; <60% = cost growth outpacing revenue sequentially — investment (A5) or structural pressure.

---

## A2. AXON AI Engine & Product Evolution

AXON is the moat. Each quarter capture:

- **Model iteration** — disclosed AXON version updates (2.0 was a step-function inflection), recommendation/bidding improvements, new signal types, latency/efficiency gains, training-data scale, architecture changes.
- **Product suite** — AppDiscovery (campaign types, targeting, creative formats); MAX (ad formats, bidding enhancements such as in-app bidding integrations, SDK features, publisher adoption); Adjust (integration partners, privacy-compliant measurement, SKAdNetwork / Privacy Sandbox adaptation); Wurl (CTV revenue commentary, advertiser/publisher integrations).
- **Network scale** — MAX SDK adoption, apps on network, publisher count, daily impressions. Density is the flywheel: more publishers → more inventory → better AXON training data → better advertiser outcomes → more spend.
- **Privacy framework adaptation** — this section owns it: Apple ATT/SKAN evolution, Google Privacy Sandbox, Safari fingerprinting mitigation (affects pixel-based web attribution), app-store policy changes touching MAX economics. Capture how AXON adapts — a competitive differentiation vector.

**Reads:** major AXON version update = historically thesis-positive, flag prominently. New ad formats = incremental monetization surface, especially if they open a vertical (e.g., video for e-commerce landing pages).

---

## A3. E-Commerce & Non-Gaming Advertising Expansion

The single most debated forward catalyst; standalone tracking every quarter. APP does not break out e-commerce revenue (Context), so this table is the evidence set.

| Item | What to look for | Why it matters |
|---|---|---|
| **Self-serve access status** | Referral-only vs general availability; timeline shifts (target in Reference Anchors) | GA turns a curated onboarding motion into a scalable one — the single most bullish operational milestone |
| **Go-live conversion rate** | % of qualified leads converting to active campaigns (baseline in Reference Anchors) | The bottleneck metric; improvement = creative/onboarding friction resolving; deterioration = product-market-fit concern |
| **Advertiser count / vertical mix** | Active e-commerce advertisers, Shopify/Amazon seller adoption, agency partnerships | Breadth leads auction density and sustainable diversification |
| **ROAS / performance benchmarks** | Disclosed comparisons to Meta, Google, TikTok | Track whether the Meta-comparable claim is maintained, upgraded, or walked back |
| **GenAI creative tools** | Page generator, video generator, automated creative iteration; adoption counts | Creative friction gates go-live conversion; tools that cut time-to-launch attack the bottleneck directly |
| **Campaign type expansion** | Prospecting, retargeting, DPA, prior-purchaser suppression | More use cases per advertiser = higher wallet share |
| **Revenue contribution** | Any qualitative or quantitative framing of e-commerce share | High-signal because nothing is disclosed in the financials; third-party estimates in Reference Anchors, labeled |
| **TAM framing** | Non-gaming vs gaming multiple, daily users, advertiser run-rate | Track whether the framing shifts quarter to quarter |

**Reads:** self-serve GA + improving go-live conversion = strongest signal (pilot → scalable). GA delayed = flag prominently. Go-live conversion declining = product-market-fit concern. ROAS claims maintained/upgraded = budget-shift case holding. No quantitative e-commerce disclosure = management managing expectations — flag the absence alongside the qualitative commentary.

---

## A4. Margin & Operating Leverage — reads on core 3b / 3g

Core 3b carries Adj EBITDA and margin, GAAP OI and margin, net income from continuing ops; core 3g carries FCF and FCF margin. A4 renders no second table; it owns the IOMA calibration and the margin reads.

**IOMA (trailing 3c and forward 3e):** Adj EBITDA numerator (Definitions — APP does not cleanly disclose Adj OI); continuing-ops comp rule per Definitions; calibration bands in Reference Anchors. If forward IOMA is materially below trailing, look for the explanation in commentary (e-commerce investment, seasonal normalization, competitive pressure).

**Reads:**
- Adj EBITDA margin expanding YoY = fixed-cost base absorbing growth; at 80%+ even stability is bullish.
- Margin compressing YoY → determine whether (a) e-commerce scaling costs with a payoff path, (b) infrastructure investment for capacity, or (c) take-rate pressure — the distinction decides the read (cost detail in A5).
- GAAP OM closing the gap to Adj EBITDA margin = SBC/amortization declining as % of revenue (A6); widening = the reverse.
- FCF margin ≥ Adj EBITDA margin = working-capital tailwind, common given low capex intensity; materially below → capex step-up, working-capital drag, or one-time cash items.

---

## A5. Cost Structure & Platform Economics

A lean cost base for its scale (headcount in Reference Anchors). Track:

- **Infrastructure and compute** — server/cloud for AXON, MAX, and real-time bidding; capex is very low relative to revenue (FCF capex = PP&E + finance leases) — a structural advantage; capture AI inference-cost commentary as e-commerce widens the model's scope.
- **R&D / personnel** — R&D as % of revenue is the primary leverage indicator; headcount growth vs revenue growth (massive scaling on a roughly flat base is the primary driver of operating leverage); hiring pace, engineering headcount, AI research investment.
- **Sales & marketing** — S&M as % of revenue; whether e-commerce requires a heavier sales motion than relationship-driven gaming; agency partnerships (A3) as distribution leverage without proportional headcount.

**Reads:** R&D % declining = engine scales without proportional headcount; rising = investment cycle (e-commerce build, GenAI tooling, privacy adaptation) — acceptable if the payoff path is clear. S&M % rising meaningfully → structural vs launch-phase. Capex step-up = rare; check whether CTV (Wurl), compute scaling, or data-center investment.

---

## A6. SBC & Dilution Watch — reads on core 3g

Core 3g renders SBC, buyback $, share count, and the forward share-count guide. For APP add rows: **SBC as % of revenue**, **shares repurchased & withheld (count)**, **remaining buyback authorization**, and **FCF per diluted share**. No second table here.

**Buyback disclosure quirk (this section owns it):** APP reports "repurchased and withheld" shares as one figure — withholdings are shares netted on equity-award vesting for taxes, and "total cost" includes repurchase cost plus tax withholding cash. This is a more aggressive anti-dilution posture than buyback-only programs: outstanding shares fall *and* the tax cost of SBC vesting is absorbed.

**Reads:** buyback $ > SBC $ = net anti-dilution — the milestone to track. Share count declining YoY = thesis-positive. Share count flat/rising despite large buyback $ = price appreciation reducing share-count effectiveness — flag the unit economics. SBC % of revenue declining = GAAP/non-GAAP gap closing (A4). New authorization = board confidence.

**Insider selling watch:** APP has shown high insider-sale volume; track disclosed transactions and any Class B→A conversions (add public float).

**FCF per diluted share** = the punchline metric (same framing as RBLX R6): `FCF ÷ total diluted shares`, YoY growth.

---

## A7. Capital Allocation — Debt, Buybacks & Deleveraging — reads on core 3f / 3g

APP carries a leveraged balance sheet from the gaming roll-up era — structurally different from the net-cash / low-debt consumer-internet modules (RDDT, RBLX, DUOL, META). Core 3f carries cash, debt, net debt; add rows **net debt ÷ TTM Adj EBITDA**, **interest expense (quarterly)**, and **interest expense as % of revenue**. Core 3g carries buybacks and debt flows. No second table here; last-print balances in Reference Anchors.

**Reads:**
- Net debt / TTM Adj EBITDA below 1.0x = effectively de-levered for this margin profile — leverage concern becomes capital-allocation optionality; >2.0x = track refinancing schedule and maturity wall.
- Interest expense declining YoY = deleveraging or cheaper refinancing; positive for GAAP earnings and FCF.
- New issuance → purpose: refinancing (neutral), funding buybacks (bullish if accretive), M&A (assess).
- Buyback spend exceeding FCF = balance-sheet or debt funded; flag sustainability and the buyback-vs-deleveraging priority.
- **Tripledot stake** (Reference Anchors) — any mark-to-market, performance update, or divestiture.

**Posture:** characterize each quarter as aggressive buybacks / deleveraging / balanced / M&A mode. The FY2025 pattern (Reference Anchors) was heavy buybacks while simultaneously building cash — the FCF engine funding both.

---

## A8. Guidance Annotations for Core 3e (no separate table)

APP guides **next quarter only** — no FY guide as standard practice, so the core FY table is n/a. Populate the 3e next-quarter table with:

| Row in 3e | APP's form | Note |
|---|---|---|
| Revenue | Absolute $ range | Headline |
| Adjusted EBITDA | Absolute $ range | Forward IOMA numerator |
| Adjusted EBITDA margin | Percentage | Explicitly guided — rare; treat as a high-conviction margin signal |

Less consistently disclosed — capture when given: sequential-growth framing (esp. Q4→Q1), e-commerce contribution commentary (A3), buyback pace/authorization (A6), SBC trajectory, capex, effective tax rate.

**No forward GAAP reconciliation** is provided (SBC uncertainty) — derive the GAAP path from trailing SBC run-rates and disclosed reconciliation items, labeled as derived.

**Forward IOMA:** quarterly, Adj EBITDA numerator, continuing-ops comp rule per Definitions, bands per A4 / Reference Anchors.

**Beat-and-raise pattern:** APP has beaten revenue guidance by meaningful margins, particularly as e-commerce ramped — **a clean in-line print without a beat reads as soft.** With no FY guide there is no "raise" mechanic: judge beat-and-raise quality by whether the next-Q guide implies acceleration or deceleration in the annual run-rate trajectory; a guide implying sequential growth below recent trend is functionally a "lower."

---

## A9. APP-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items that used to sit here and now have owners: privacy frameworks (ATT/SKAN, Privacy Sandbox, Safari, app-store policy) → A2; e-commerce pipeline and ROAS questions → A3; Tripledot stake → A7; insider selling and Class B conversions → A6; seasonality → Definitions.

- **Competitive dynamics** — Unity (incl. ironSource integration; the direct mobile-gaming competitor), Google AdMob (mediation/demand), Meta Audience Network (the e-commerce ROAS benchmark), The Trade Desk (overlap grows with web e-commerce and CTV); win/loss, churn, pricing-pressure commentary.
- **Regulatory** — EU DSA/DMA effects on targeting and data use; antitrust / DOJ / FTC scrutiny of ad-tech concentration.
- **M&A and strategic transactions** — new acquisitions, partnerships, strategic investments; goodwill impairment risk (balance in Reference Anchors) if growth slows.
- **Executive and board changes** — CEO/CFO (names in Reference Anchors) transitions, board composition.
- **Accounting and disclosure** — Adj EBITDA definition changes, revenue-recognition changes, continuing-ops restatements, **any new vertical revenue breakout (a significant positive disclosure event if e-commerce were broken out)**.
- **Macro** — ad-spend cyclicality and hedging language; FX on international publisher payouts if material.
- **Q&A disclosures and refusals** — recurring battlegrounds: e-commerce pipeline/conversion, AXON iteration, competitive positioning, capital-allocation philosophy.

If none surface, write "no APP-specific overlay items this quarter."

---

## A10. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a short close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Revenue growth durability — growth rate vs base effects; sequential momentum; flow-through | | | A1 / 3a |
| 2. AXON moat — model improvement, competitive displacement or erosion; flywheel (MAX → data → AXON → outcomes → spend) intact? | | | A2 |
| 3. E-commerce credibility — self-serve, go-live conversion, advertiser breadth, ROAS benchmarks: advancing or stalling? | | | A3 |
| 4. Margin trajectory — Adj EBITDA margin at 80%+ stable/expanding; IOMA within band; cost-structure threats? | | | A4 / A5 / 3c / 3e |
| 5. Per-share value creation — FCF per diluted share; buybacks vs SBC; deleveraging; posture | | | A6 / A7 / 3g |

**Close (2–3 sentences):** flag only what must be flagged — any tonal shift on the competitive landscape (Meta Audience Network vs APP in e-commerce, Unity's product evolution) or a privacy-framework change that could alter AXON's data advantage (A2), and the seasonal context (Q4 strength / Q1 weakness) if it bears on the read. The e-commerce verdict is the line between "very good ad-tech company" and "generational platform."
