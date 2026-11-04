# AI Infrastructure Buildout Tracker — Segment Module

A shared business-segment module for tracking AI infrastructure buildouts. Loaded as an overlay when a company-specific module references it. Currently referenced by: `orcl.md` (OCI / Stargate buildout), `spcx.md` (Colossus / orbital compute — the module's first neocloud-style application: SpaceX rents dedicated compute to external AI labs), and `googl.md` (Alphabet AI complex — the module's first hyperscaler application; partial overlay applying B-1/B-2/B-6/B-7 only, with an equity-relevant designation).

Future expected references: neocloud modules (CoreWeave, Nebius, and similar GPU-cloud pure-plays), and the AI-infrastructure sections of other hyperscaler modules where a deeper buildout read is wanted.

**Purpose.** This module answers a different question than `cloud.md`. `cloud.md` reads a cloud segment as a P&L. This module reads an AI infrastructure buildout as a **physical and financial system**: how much capacity is being built, whether contracted demand is real and diversified, whether the economics improve or deteriorate as the buildout scales, and whether the funding chain can sustain it. The primary output is a set of **industry supply/demand signals**, usable regardless of whether the analyst has an investment interest in the company. The company module declares the designation (equity-relevant vs context-only / industry-signals).

**Applicability.** Two company types, with the company module adapting conventions: **hyperscalers / platform companies** with an AI infrastructure arm (cloud segment inside a larger P&L; buildout partially self-funded by other businesses) and **neoclouds / GPU-cloud pure-plays** (the buildout IS the company; funding chain and contract concentration are existential rather than contextual).

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies. **This module owns the generic mechanics** of each buildout read; **the company module owns only** its disclosed metrics and exact definitions, counterparty set, contract conventions, capex definitions, peer set, site seeds, and company-specific reads — and points here by ID. Standing disciplines stated once, here, and not repeated per section:

- **Anti-hardcoding:** durable framings live here; specific chips, generations, sites, customers, and deal terms rotate and are captured in management's own words at runtime.
- **Third-party labeling:** satellite analyses, local filings, developer announcements, rating-agency estimates, and leaked per-deal economics are usable in any B-section **only when labeled as third-party / unverified**, never blended with reported figures.
- **Disclosure-drop discipline:** a previously disclosed metric (utilization, conversion share, a run-rate) that quietly stops being disclosed is itself a signal — note "not refreshed this quarter — last given [period]: [value]" rather than dropping the row.

| Topic | Owner | Everyone else |
|---|---|---|
| Capacity, utilization, revenue per unit, slippage ledger | **B-1** | B-2 and company ladders feed it |
| Site dashboard, stage ladder, ownership splits | **B-2** | — |
| Backlog table, 12-month conversion, concentration, enforceability, counterparty health | **B-3** — subsumes `cloud.md` C-3 | company module adds conventions and names |
| Contract structures and mix shift | **B-4** | B-3, B-5, B-6 point here |
| Margin table, three-way decomposition, depreciation timing, unit economics per GW | **B-5** — subsumes `cloud.md` C-5's returns cross-check | — |
| Server / GPU useful-life changes | **`cloud.md` C-2** | B-5 points there |
| Funding table, capex reconciliation, self-funding ratio, credit read, duration mismatch, circularity | **B-6** — subsumes C-5's intensity read; raw lines in core 3f/3g | company module adds capex layers and funding variant |
| Capacity-vs-demand framing mechanics | **`cloud.md` C-4** when loaded | B-1 points there |
| Supply-chain cross-reads | **B-7** | — |
| Scoreboard rows + industry-signals paragraph | **B-8** — rows go to the company bottom line; no separate buildout bottom line | — |

**De-duplication with `cloud.md`.** If a company module loads both, render each read once: cloud revenue / margin / AI-contribution framing per `cloud.md` C-1 / C-2 / C-6; backlog, capacity-vs-demand detail, and capex economics per B-3, B-1/B-2, and B-5/B-6 (which subsume C-3, C-4, C-5 at greater depth). The company module states the mapping.

---

## B-1. Capacity Delivered & Utilization

The physical scoreboard. Capture whatever capacity-delivery disclosure exists — gigawatts energized/delivered, MW added, GPU/accelerator counts, data-center square footage, region counts — in the company's own units.

| Metric | This period | Prior period | Trailing-year total | Guided next period |
|---|---|---|---|---|
| Capacity delivered / energized (GW, MW, or company unit) | | | | |
| Cumulative live capacity / footprint | | | | |
| Utilization (GPU utilization, capacity sold-out framing) | | | | |

**Reads:**
- **Delivery accelerating with utilization holding near-full** = demand absorbing capacity as fast as it is energized; the buildout is demand-validated so far — the strongest single industry signal this module produces.
- **Delivery accelerating with utilization slipping** = supply beginning to catch demand — the inflection every AI-capex bear is looking for. Flag prominently; cross-reference the C-4 capacity-vs-demand language and B-3 backlog conversion.
- **Delivery slowing vs guidance** = an execution constraint (power, construction, chips). Identify which input gated delivery, in management's words — the binding constraint is itself a sector supply-chain signal (route to B-7).
- **Revenue per unit of live capacity** (where derivable) — the conversion bridge from physical to financial. Track the trend, not the level; definitional consistency period-over-period matters more than cross-company comparability.

**Timeline-slippage ledger (this section owns it; B-2 sites and the company module's milestone ladders feed it):** maintain announced-vs-actual energization dates for major capacity tranches. Slippage direction and magnitude across quarters is a cleaner execution read than any single delivery number. Capture the stated reason for each slip verbatim (grid interconnection, construction, chip delivery, cooling, permitting).

---

## B-2. Site / Project Dashboard

A rotating inventory of major sites and projects — expected to be materially different every quarter; rebuild from current disclosure at runtime rather than carrying stale entries forward.

| Site / project | Planned capacity | Stage | Power strategy | Ownership / financing structure | Friction / risk items |
|---|---|---|---|---|---|
| (one row per major site) | | | | | |

**Stage ladder** (use consistently): announced → permitted → under construction → partially energized → fully energized → ramped. A site moving backward, stalling for multiple quarters, or quietly dropping from disclosure is a material signal.

**Capture per site where available:** who owns the land/shell vs the hardware; on-site generation vs grid; cooling approach; developer/colocation partner; regulatory or community friction. Ownership splits matter for mapping capex to balance sheets across the ecosystem — the same gigawatt can appear on different companies' books depending on structure (B-4 structures, B-6 leases).

---

## B-3. Contracted Demand & Backlog Quality

The demand side of the buildout. Headline backlog at AI-cycle scale is dominated by contract duration and mega-deals, so quality decomposition matters more than the level. This table subsumes `cloud.md` C-3 — render once.

| Metric | This period | Prior period | YoY Δ |
|---|---|---|---|
| Backlog / RPO / contracted commitments | | | |
| Portion converting to revenue within 12 months (% and $) | | | |
| In-period bookings / new contracts signed | | | |
| Largest-counterparty share of backlog (disclosed, or well-sourced estimate labeled) | | | |

**Reads:**
- **12-month conversion share** is the single most informative backlog metric in the AI cycle — headline backlog can grow while near-term conversion stalls, purely from duration stretch. Track the conversion percentage's own trajectory quarter-over-quarter.
- **Concentration trajectory** — the diversification evidence: number of counterparties above a disclosed size threshold, new anchor customers signed, and the largest counterparty's share direction. Rising diversification is the strongest rebuttal to the concentration critique; capture quantitatively when disclosed.
- **Counterparty health** — for concentrated backlogs, the anchor customer's funding capacity, spend pace, and any reported shortfalls or renegotiations ARE the demand signal. Track anchor-counterparty news flow as a standing input, not an exception.
- **Bookings vs recognition** — in-period signings vs revenue recognized shows whether the order book is still outgrowing delivery capability.
- **Enforceability tier** — separate take-or-pay / non-cancellable commitments from cancellable, conditional, or capacity-contingent ones (structures per B-4). Backlog quality ranges widely under one headline number.

---

## B-4. Contract & Capital Structure

AI-cycle contracts are financial-engineering innovations as much as sales. Structure determines who funds the hardware, who bears obsolescence risk, and what the margin profile can be. **Mix shift over time is the signal.**

- **Standard consumption / on-demand** — provider funds everything; highest margin potential, highest capital intensity and risk.
- **Take-or-pay / minimum-commit reserved capacity** — provider funds, customer guarantees; the classic AI-era anchor deal.
- **Customer prepay** — customer funds hardware upfront; reduces the provider's external funding need, shows up in deferred revenue / customer-deposit lines, and typically trades margin for de-risking.
- **Bring-your-own-hardware (BYOH)** — customer supplies the accelerators; provider sells power, shell, networking, and operations. Structurally lower revenue per GW but far lower capex per GW — margin percentage and capex intensity both transform, so flag mix shift before reading margin trends (B-5).
- **Colocation / leased shell** — provider rents rather than owns; capex becomes lease obligations (B-6 duration mismatch).

**What to capture:** the disclosed dollar split across structures, which structures dominated new bookings, and management's framing of why. A shift toward prepay/BYOH is simultaneously (a) a funding relief valve (B-6), (b) a margin-mix distortion (B-5), and (c) evidence that customers are competing to secure capacity — disentangle all three.

---

## B-5. AI Capex Economics — Margin Trajectory

The central economic question: **is each incremental wave of capacity accretive or dilutive to margins, and is the trajectory improving or deteriorating as scale grows?**

| Metric | This period | Prior-year period | Trend (4+ periods) |
|---|---|---|---|
| Gross margin — company level | | | |
| Gross margin — AI-infra / cloud line (or closest disclosed proxy) | | | |
| Operating margin — segment and company | | | |
| Segment IOMA (ΔOp Income ÷ ΔRevenue YoY) | | | |
| D&A as % of revenue (depreciation flow-through) | | | |

**Three-way decomposition before any conclusion:**
1. **Mix effect** — AI-infra revenue (structurally lower-margin than software/SaaS) growing as a share of the blend drags blended GM% even if every business's own margin is stable. A blended decline *fully explained by mix* is a different signal than like-for-like deterioration; show the arithmetic where segment disclosure permits.
2. **Like-for-like trajectory** — within the AI-infra line: improving with scale (utilization, densification, power-cost management, custom-silicon savings) or deteriorating (pricing pressure, input-cost inflation, depreciation catching up with revenue)?
3. **Contract-vintage economics** — management claims about *contracted* margins on new deals vs *realized* margins in the P&L. Capture the claim verbatim, then track whether realized margins converge toward it as vintages ramp. Persistent divergence is a top-tier red flag.

**Standing watch items:**
- **Depreciation timing** — margin can look fine while capex hasn't yet flowed into D&A. Compare D&A growth vs revenue growth and vs trailing capex growth; D&A growth well below trailing capex growth means a compression wave is queued, not avoided.
- **Useful-life changes** — per `cloud.md` C-2 (owner); flag here only that one occurred and re-read the trend without it.
- **Revenue per GW vs cost per GW** — where both are derivable, the cleanest unit-economics trend for the buildout as a whole. Under BYOH mix (B-4), track gross-profit dollars per GW alongside GM%.

---

## B-6. Funding Chain — FCF, Debt, and the Self-Funding Test

Whether the buildout *can continue* is a financing question. Core 3f/3g carry the raw OCF, capex, debt, and equity-issuance lines; this table adds the buildout-specific view (trailing-year and guided columns, leverage, prepayments) and owns the reads.

| Metric | This period | Prior-year period | Trailing year | Guided / planned |
|---|---|---|---|---|
| Operating cash flow | | | | |
| Capex — every disclosed definition, reconciled (see below) | | | | |
| Free cash flow (company definition + comparable view) | | | | |
| Debt raised in period / total debt / net debt | | | | |
| Equity issued (dilution) / planned issuance | | | | |
| Leverage (net debt / EBITDA or company convention) | | | | |
| Customer prepayments / deposits received (funding offset) | | | | |

**Capex definitional discipline (mandatory; this section owns it):** AI-cycle companies present multiple capex measures — net-of-prepayments cash outlay, reported/gross capex, finance-lease additions, and third-party gross estimates — that can differ by tens of billions for the same company-year. Build the reconciliation explicitly every quarter and state which definition every ratio uses. Never compare one company's net figure to another's gross figure. The company module names its layers; the mechanics live here.

**Self-funding test (compute every period):** `Self-funding ratio = operating cash flow ÷ capex (state definition)`. Ratio ≥ 1 = self-funded; external raises opportunistic. Ratio well below 1 and falling = dependent on continuous external funding; the credit market becomes a gating input to the physical buildout. The direction of dependence matters more than the level. Equity-funded variants (IPO war chest, no debt) track runway and burn acceleration instead of credit markets until debt appears.

**Credit-market read:** ratings actions, outlooks, new-issue spreads and reception, CDS direction where observable. In a funding-dependent buildout, treat ratings/spread deterioration as a *forward indicator for capex*, not just a shareholder concern — and as a sector cross-read: one issuer's repricing tightens the funding window for the whole complex.

**Duration-mismatch watch:** long-dated obligations (data-center leases and PPAs can run 15–20 years) against shorter customer contracts (typically ~5 years in AI deals). Capture disclosed lease terms and contract durations; the gap is the structural risk that survives a benign demand scenario.

**Circularity check:** where the provider, its anchor customer, and its suppliers are linked by equity stakes, vendor financing, or prepayments, map the flows before treating demand as independent. Customer-funded hardware (B-4) partially collapses the distinction between bookings and financing — note it. Applies equally when a hyperscaler's equity investee is also its compute customer.

---

## B-7. Supply-Chain & Input Cross-Reads

The buildout's input side, read for sector signals as much as for the company.

- **Accelerators** — vendor and generation mix in current deployments and forward commitments; custom-silicon plans and their capex/margin implications.
- **Memory & components** — where capex guidance moves because of component-cost inflation (HBM, DRAM, storage), isolate the disclosed amount: it is capex-without-capacity and a direct cross-read into memory-cycle supply/demand tracking.
- **Power** — grid interconnection queues, on-site generation, PPAs, energization as the binding constraint; power-related slippage (B-1 ledger) is a sector-wide signal.
- **Construction & cooling** — shell delivery timelines, liquid-cooling transitions, developer-partner capacity.

Route findings to the sibling memory-semis modules (`mu.md`, `skhynix.md`, `samsung.md`, `sndk.md`), to `avgo.md` where custom silicon is involved, and to any standing AI-demand tracking. This is a two-way junction: buildout disclosures inform component-demand models, and component-price moves inform capex interpretation here.

---

## B-8. Buildout Scoreboard — inputs to the company bottom line, plus the industry-signals paragraph

The report carries one bottom line (the company module's, in Step 4's slot). B-8 supplies these rows — scored improving / stable / deteriorating with one line of evidence each — for that verdict table; it does not render a separate buildout bottom line:

| Pillar | Verdict | Evidence lives in |
|---|---|---|
| Capacity conversion — delivery vs plan, utilization, slippage direction | | B-1, B-2 |
| Demand reality — 12-month conversion, bookings breadth, concentration trajectory, counterparty health | | B-3 |
| Structure & risk transfer — contract-mix shift; bargaining power and funding relief | | B-4 |
| Margin trajectory — like-for-like after mix; contracted-vs-realized convergence | | B-5 |
| Funding sustainability — self-funding ratio trajectory, credit temperature, duration mismatch | | B-6 |
| Input constraints — which input binds next and the sector implication | | B-7 |

**Industry-signals paragraph (the module's unique output — always written, once):** what this company's quarter implies for AI compute supply/demand balance, for the funding environment of the buildout complex, and for the component supply chain — written to be usable by a reader with no position in the company. For a context-only designation, this paragraph (not an equity verdict) is the module's final output and closes the company bottom line.
