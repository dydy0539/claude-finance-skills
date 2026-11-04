# Microsoft (MSFT) — Company-Specific Module

Read this module when analyzing Microsoft earnings. It extends the core earnings-analysis skill with Microsoft's cross-cutting disclosure taxonomy (Microsoft Cloud vs Intelligent Cloud vs Azure), the Azure/AI growth engine, the AI-demand evidence stack (bookings / RPO / AI run-rate), AI monetization of the installed software base (Copilot and agents), the capex and return-on-capex debate, margin and FCF mechanics, the OpenAI relationship, and Microsoft's distinctive guidance practice.

**This module triggers the shared cloud module:** read `modules/cloud.md` and apply it for Azure (MS2).

**Naming discipline (stated once):** the anti-hardcoding rule in `cloud.md` "How to use" applies everywhere here — model families, GPU generations, chip vendors, named customer wins, data-center sites, gigawatt figures, product names, price points, and agent frameworks rotate and are captured at runtime as quarter-specific color. The durable framings are the ones each section names.

**Constant-currency convention (stated once):** Microsoft guides and discusses nearly everything in CC. Always capture both reported and CC growth; measure results against guide on the CC basis the guide was given in.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID.

| Topic | Owner | Everyone else |
|---|---|---|
| Segment P&L table (PBP / IC / MPC: revenue, vs guide, OI, margin, segment IOMA) | **core 3d** renders it in place of the core stub (MS1 specifies columns and reads) | — |
| Business-line growth dashboard (Layer 2) | **MS1** | — |
| Azure revenue trajectory, peer set, sub-line reads; "allocated capacity guide" reinterpretation; first-party allocation wedge | **MS2** (mechanics per `cloud.md` C-1 / C-4) | MS4, MS5, MS6, MS11, MS13 point here |
| Microsoft Cloud aggregate, Cloud GM% and its decomposition; useful-life lever pointer | **MS3** (C-2 owns the useful-life mechanics) | MS6, MS7, MS11, MS12 point here |
| Bookings / RPO / concentration / AI run-rate table and reads | **MS4** — richer than `cloud.md` C-3; renders in C-3's slot | MS9 concentration reads point here |
| Copilot / agents / per-seat debate | **MS5** | — |
| Capex measurement (headline vs cash vs lease; short/long-lived; component inflation) | **MS6a** (core 3g carries cash PP&E; MS6a supplies the extra rows) | `cloud.md` C-5 subsumed |
| Return-on-capex evidence stack; capex-guide trajectory read | **MS6b / MS6** | MS11, MS13 point here |
| Company GM, opex spread, OM, company IOMA (GAAP), headcount, SBC | **core 3b / 3c** lines; Microsoft reads in **MS7** | — |
| OCF, FCF definition and wedge, capital return, share count, net cash, debt | **core 3g / 3f** lines; Microsoft reads in **MS8** | — |
| OpenAI accounting, terms, concentration, circularity | **MS9** | MS11 OI&E caveat and MS12 point here |
| MPC reads | **MS10** | — |
| Guidance conventions, forward IOMA (GAAP) method, beat/miss convention | **core 3e**, annotated per **MS11** | — |
| Catch-all items | **core 3j**, with MS12's prompts folded into the same list | — |
| Bottom line | **MS13 replaces core Step 4** | — |
| Reference anchors | the block below | never re-quoted inside sections |

---

## Reference Anchors — last updated July 2026 (after Q3 FY26) — RE-VERIFY every print; none of these figures should be assumed current

- Central controversy: capex. CY2026 capex revised to ~$190B (incl. ~$25B attributed to component-price inflation) vs consensus ~$155B, driving a sharp selloff despite strong prints; a prior quarter's capex disclosure produced one of the largest single-day dollar losses in company history.
- Azure growth running high-30s/40% CC; commercial RPO roughly doubled YoY on OpenAI-related commitments (~45% of RPO at last disclosure); M365 Copilot seats crossed 20M.
- Capacity framed as constrained at least through calendar 2026; FY27 guided to double-digit revenue and operating income growth.
- Microsoft Cloud ≈ two-thirds of total revenue.
- Server useful life historically ~6 years.
- OpenAI line volatility: −$3.1B, +$7.6B, −$14M in three successive FY26 quarters.
- **OpenAI commercial terms (amended Oct 2025 and Apr 2026 — RE-VERIFY):** equity ≈ 27% stake in OpenAI Group PBC (Oct 2025 restructuring); IP license through 2032, made **non-exclusive** in the Apr 2026 amendment, AGI-trigger clauses removed; Microsoft **no longer pays** revenue share to OpenAI, OpenAI's revenue share to Microsoft continues, **capped**, through ~2030; OpenAI free to use other clouds, Azure remains "primary" with first-launch rights unless Microsoft declines; a very large incremental Azure commitment (announced Oct 2025) sits in bookings/RPO.
- Dividend raises historically announced ~September; new buyback authorizations irregular.

---

## Microsoft Context

Microsoft reports three segments, but **the segments alone do not carry the analysis** — the most important disclosures are cross-segment aggregates (Microsoft Cloud, commercial bookings, commercial RPO, AI business run rate) and business-line growth rates disclosed inside segments (Azure, M365 Commercial cloud). Walking both layers is the central task.

- **Productivity and Business Processes (PBP)** — M365 Commercial products and cloud services (incl. M365 Copilot), M365 Consumer, LinkedIn, Dynamics 365. The profit pool and home of the AI-monetization-of-the-installed-base story.
- **Intelligent Cloud (IC)** — Server products and cloud services (Azure and other cloud services + on-prem Server products) and Enterprise & partner services. The growth engine, where AI-infrastructure scaling pressures margins.
- **More Personal Computing (MPC)** — Windows OEM & Devices, Gaming, Search & news advertising. Cyclical/consumer; smallest and slowest, but swings guide math.

**Seven thesis pillars** (each owned by one section): (1) Azure / cloud growth durability and share vs AWS and Google Cloud (MS2); (2) AI demand reality and breadth — bookings, RPO, run-rate beyond a few AI-native counterparties (MS4); (3) AI monetization of the installed base — Copilot/agents accreting ARPU vs agentic AI threatening per-seat licensing (MS5); (4) capex cycle and return on capex — the single largest driver of the stock in the current cycle (MS6); (5) margin resilience — Cloud GM under AI scaling; company OM expanding anyway (MS3 / MS7); (6) FCF trajectory at peak capex and the recovery path (MS8); (7) OpenAI relationship — concentration, accounting noise, repeatedly amended terms; risk and optionality at once (MS9).

---

## Microsoft Reporting Structure — Definitions

Three different "cloud" concepts coexist; getting these right is a precondition for the whole analysis. Definitions only; reads live in the owning section.

| Term | Definition (Microsoft) | Owner |
|---|---|---|
| **Fiscal year** | Ends June 30. FQ1 = Jul–Sep, FQ2 = Oct–Dec, FQ3 = Jan–Mar, FQ4 = Apr–Jun. Step 0c trap: "Q2 FY26" = the December 2025 quarter. Management gives calendar-year capex framings alongside fiscal ones — label every forward number FY vs CY. | 3e / MS6 |
| **Microsoft Cloud** | Cross-segment aggregate: Azure and other cloud services + M365 Commercial cloud + commercial LinkedIn + Dynamics 365 + other commercial cloud. NOT a segment — cuts across PBP and IC; disclosed with its own gross margin %. | MS3 |
| **Intelligent Cloud (IC)** | Reportable segment: Server products and cloud services (= Azure and other cloud services + on-prem Server products) + Enterprise & partner services. IC ≠ Azure and IC ≠ Microsoft Cloud; on-prem licensing (slow/declining) dilutes Azure's growth in the segment total. | MS1 |
| **Azure and other cloud services** | Cloud and AI consumption services, GitHub cloud services, Nuance Healthcare cloud, virtual desktop, other cloud services. THE metric; disclosed primarily as a growth rate (reported + CC); a $ level only irregularly (10-K) — capture any $ anchor when given. | MS2 |
| **FY25 segment recast (Aug 2024)** | EMS and Power BI per-user revenue moved OUT of Azure (IC) into M365 Commercial cloud (PBP); Windows Commercial moved from MPC into M365 Commercial (PBP). Any comparison to pre-FY25 history must use recast figures; the recast raised reported Azure growth (removed slower per-seat lines). | MS1 / MS2 |
| **M365 Commercial cloud** | Office 365 Commercial + EMS + Power BI per-user + cloud Windows Commercial + M365 Copilot. The per-seat SaaS franchise; disclosed with growth plus **paid commercial seat growth** — growth = seats × ARPU. | MS5 |
| **Commercial bookings** | New contracted value signed in the period (new contracts + renewals + true-ups). Extremely lumpy — large multi-year Azure commitments and renewal timing. | MS4 |
| **Commercial RPO** | Contracted, not-yet-recognized commercial revenue; disclosed quarterly with the % expected within 12 months, sometimes weighted-average duration. | MS4 |
| **AI business run rate** | Annualized revenue run-rate across AI products (Azure AI + Copilot family), disclosed at management's discretion. CEO-headline metric; blended, not reconciled to any P&L line. | MS4 |
| **Capex incl. finance leases** | Headline convention = cash PP&E purchases + assets acquired under finance leases (largely leased data-center capacity). | MS6 |
| **Non-GAAP (FY26 onward)** | GAAP excluding the impact from investments in OpenAI (equity-method losses and remeasurement in Other income/expense). Sits BELOW operating income — Microsoft's only non-GAAP adjustment. | MS9 / MS11 |

---

## MS1. Segment P&L Walk and KPI Dashboard (reads on the core 3d table)

**Layer 1 — Segment P&L:** core 3d renders the segment table **in place of the core stub** with rows PBP | IC | MPC | **Total Microsoft** and columns Revenue ($ / YoY / CC) | **vs Guide Range** | Op Income ($ / YoY) | Op Margin (Δ YoY) | Segment IOMA. Microsoft is one of the few large-caps that guides **each segment's revenue as a $ range** — always fill "vs Guide Range" (above high / within / below low); which segment beat its own guide is the cleanest surprise decomposition available.

**Layer 2 — Disclosed business-line growth dashboard** (This Q YoY / CC, vs prior-quarter trajectory; this section owns it):
- PBP: M365 Commercial cloud (+ paid seat growth), M365 Commercial products, M365 Consumer cloud (+ subscribers), LinkedIn, Dynamics 365
- IC: Server products and cloud services, **Azure and other cloud services** (the headline — reads in MS2)
- MPC: Windows OEM & Devices, Xbox content & services, Search & news advertising ex-TAC (reads in MS10)
- Cross-segment: Microsoft Cloud revenue and gross margin % (reads in MS3)

**Reads:**
- **IC is the growth engine with margin pressure; PBP the profit pool with the AI-ARPU story; MPC the cyclical swing factor.** The standing test: does PBP + opex discipline absorb IC's AI-infrastructure margin drag at the company OM line? (Owned by MS7.)
- **Segment mix shift toward IC** mechanically dilutes company GM (consumption infrastructure carries structurally lower GM than per-seat SaaS) — the mix-vs-execution split is MS3's for Cloud GM and MS7's for company OM.
- **Commercial vs consumer split in the guide narrative** — management frequently frames quarters as "commercial strength, consumer softness" or the reverse; capture which side drove any total-company surprise.

---

## MS2. Azure — Apply Shared Cloud Module

**Read `modules/cloud.md` and apply C-1 through C-7 for Azure.** Tables render once, in the slots cloud.md's ownership map states; MS4's richer backlog table takes C-3's slot. MSFT-specific overlays only:

**Peer set (C-1):** **AWS** (scale leader; Azure growing materially above AWS = share-gain phase intact) and **Google Cloud** (smaller, typically fastest-growing; the growth-rate bracket). Secondary: specialist AI clouds and OCI compete for marginal AI training/inference workloads — capture competitive commentary, but the durable share question is vs AWS and Google Cloud.

**Disclosure conventions (C-1):** Azure is a growth rate, not a dollar line — IC segment $ is the only hard P&L number; consensus "Azure $" figures are analyst estimates. Management periodically frames **AI services' contribution to Azure growth** (historically in points; more recently folded into the blended run-rate) — capture verbatim (C-6). The **non-AI / core Azure trajectory** is a standing street debate — bears watch for core-Azure deceleration hidden under AI contribution; extract or derive whatever the disclosure permits and say explicitly when it isn't derivable.

**The "allocated capacity guide" reinterpretation (MSFT-specific; this section owns it — C-4 supplies the generic mechanics):** management has explicitly framed the Azure guide, during capacity-constrained periods, as **a statement of how much capacity Microsoft can deliver**, not a demand forecast. When that framing is active: an Azure **beat vs guide** primarily means supply arrived earlier than planned; a **miss** can mean delivery slippage rather than demand weakness — check management's attribution; **demand strength must then be read from MS4, not from the Azure print**. When the constraint framing lapses ("supply and demand more in balance"), the Azure print reverts to a demand signal — that transition is itself a major tonal event.

**The first-party allocation wedge (MSFT-specific; this section owns it):** Microsoft allocates GPU capacity between first-party usage (M365 Copilot, GitHub Copilot, its own model training/inference) and third-party Azure customers, and has stated it solves for first-party growth first. Reported Azure growth therefore **understates total AI compute demand** when first-party usage is scaling. Capture any quantification (e.g. what Azure growth "would have been"), and treat rising first-party allocation as simultaneously (a) a drag on reported Azure and (b) evidence for MS5 monetization — returns on that capacity are counted in MS6b item 6.

---

## MS3. Microsoft Cloud Aggregate and Cloud Gross Margin

The Microsoft Cloud aggregate is the best single measure of the commercial-cloud franchise, and **Microsoft Cloud gross margin %** is the most-watched margin line in the current cycle — where AI-infrastructure scaling shows up first. No core equivalent; renders here once.

| Metric | This Q | Prior-Year Q | YoY Δ | vs Guide |
|---|---|---|---|---|
| Microsoft Cloud revenue ($ / YoY / CC) | | | | |
| Microsoft Cloud as % of total revenue | | | | |
| **Microsoft Cloud gross margin %** | | | | |

**The standing decomposition (this section owns it):** management's recurring bridge has two counteracting drivers — capture both verbatim each quarter. **Down-driver:** "the impact of scaling our AI infrastructure" — capex-cycle depreciation plus AI-consumption mix (structurally lower-GM than per-seat SaaS). **Up-driver:** "efficiency gains" in Azure and/or M365 Commercial cloud — hardware/software optimization, fleet utilization, inference cost-performance.

**Reads:**
- **Pace of decline vs guide is the signal, not the level.** A print at or above guide with capex accelerating = efficiency gains outrunning plan; below guide = flag prominently and demand the driver.
- **Mix vs execution:** GM% declining because AI/consumption mix is rising is more benign than declining unit economics. Use whatever decomposition management offers; where none, note the ambiguity rather than resolving it by assumption.
- **Trajectory memory:** Cloud GM% has been in a multi-year step-down through the buildout. Track the multi-quarter path and any stated "line of sight" to a trough / stabilization — a high-magnitude forward signal.
- **Accounting levers:** server useful-life or depreciation-methodology changes move this line mechanically — per `cloud.md` C-2; flag here that one occurred and separate it from operational drivers.

---

## MS4. AI Demand Evidence — Bookings, RPO, Run-Rate

The demand side of the capex debate. Because the Azure print is supply-gated during constrained periods (MS2), **this section carries the burden of proof on whether AI demand is real, broad, and durable.** This table is richer than `cloud.md` C-3 and renders in its slot — no second backlog table.

| Metric | This Q | Prior-Year Q | YoY Δ% (rep / CC) |
|---|---|---|---|
| Commercial bookings growth | | | |
| Bookings ex-mega-deal / ex-OpenAI (when disclosed) | | | |
| Commercial RPO ($ / growth) | | | |
| % of RPO recognized ≤12 months, and growth of that portion | | | |
| Weighted-average RPO duration (if disclosed) | | | |
| Counterparty concentration of RPO (e.g. % from OpenAI, when disclosed) | | | |
| Commercial annuity mix | | | |
| AI business run rate (annualized, YoY) | | | |

**Reads (generic RPO mechanics per C-3 — not restated):**
- **The ex-mega-deal split is mandatory context.** Headline bookings and RPO have been dominated by a few enormous AI commitments; management now gives an "excluding OpenAI" rate. Ex-mega-deal = the read on **broad enterprise demand**; headline = the read on **AI-native commitment scale**. Report both, never blend.
- **≤12-month RPO growth is the nearest-term demand signal.** A falling ≤12-month share with a surging total = backlog getting longer-dated, not nearer-term stronger.
- **Booked ≠ ramped ≠ collectible.** Long-dated AI commitments carry counterparty execution and funding risk (AI-native customers pre-committing capacity they must grow into). Concentration % of RPO is the quantified version — track whether rising or diluting (MS9 reads the OpenAI leg).
- **Breadth evidence:** counts/commentary on large contracts ($10M+/$100M+ Azure and M365 cohorts), industry and sovereign/government demand, renewal-motion health ("core annuity sales motions"). Breadth rising while mega-deal share falls = the highest-quality mix shift.
- **Cross-check demand vs supply:** RPO building + capacity-constrained framing (MS2) + capex accelerating (MS6) is an internally consistent bull structure; RPO decelerating ex-mega-deals while capex accelerates is the inconsistency to flag hardest.
- **AI run-rate:** level, YoY growth, and whether management keeps disclosing it — metrics tend to be retired when they stop flattering.

---

## MS5. AI × the Installed Software Base — Copilot, Agents, and the Per-Seat Question

Microsoft's unique position: the world's largest per-seat software franchise (M365) is both the **biggest AI monetization surface** and the **biggest perceived AI disruption target** (if agents do the work, do you need the seats?). Track both halves every quarter.

**The monetization stack — extract:**
1. **M365 Copilot adoption** — paid seats (when disclosed), seat-add growth, large-deployment evidence (customer counts at big seat thresholds), penetration = Copilot seats ÷ total M365 Commercial paid seats; pricing/packaging changes (list price, bundling into E-tiers, consumption add-ons).
2. **M365 Commercial cloud growth decomposition** — seat growth (disclosed %) plus ARPU. **ARPU expansion is where E5 momentum and Copilot attach materialize** — capture the disclosed attribution each quarter and watch whether ARPU's share of growth is rising.
3. **Seat growth composition** — frontline/SMB seats are lower-ARPU, enterprise higher; a seat slowdown offset by ARPU is a mix story, not necessarily a health story — decompose.
4. **GitHub Copilot** — org/subscriber counts and growth; the developer wedge and most competitively contested Copilot (competitive commentary qualitatively).
5. **Agentic monetization** — consumption-based agent platforms (agent-building tools, foundry-style services, agent runtimes) monetize per-usage rather than per-seat: customer counts, consumption metrics (tokens), any revenue framing. The structural answer to the per-seat bear case — is it scaling fast enough to matter?
6. **Consumer-surface AI** — Windows/browser/search AI integration; secondary, relevant to MPC (MS10) and the first-party wedge (MS2).

**The central debate — keep both columns honest:**

| Bull: AI accretes the franchise | Bear: AI disrupts the franchise |
|---|---|
| Copilot attach lifts ARPU on a massive base; agents add a consumption layer on top of (not instead of) seats; distribution, data-graph, and security/compliance advantages compound; first-party usage growth (MS2 wedge) is itself evidence of monetized engagement | Copilot penetration remains low — willingness-to-pay unproven at scale; agentic AI erodes the seat count that per-seat pricing depends on; AI-native competitors unbundle workflows; discounting/bundling conceals weak standalone demand |

**Reads:** seats × ARPU both rising = accretion executing; ARPU rising on flat/slowing seats = monetization outrunning the base — durable only if agent/consumption revenue scales; seat growth decelerating without ARPU offset = the bear case gaining support — flag prominently. **Penetration trajectory beats level** — compute it. Shifts from per-seat toward consumption/outcome pricing are strategically defensive and revenue-model-changing; capture verbatim. Durable framings: attach × ARPU math, per-seat vs consumption mix, seat-base integrity.

---

## MS6. Capex, AI Infrastructure, and Return on Capex

The stock's central controversy. Two jobs: (a) measure and decompose the spend using Microsoft's conventions; (b) assemble the return-on-capex evidence, since no single return metric is disclosed. `cloud.md` C-5 (intensity ratio, visible-returns cross-check) is subsumed here.

**6a. Measuring the spend (rows for core 3g — this section owns the reads):** core 3g carries cash PP&E purchases; add **Capex incl. finance leases (headline)**, **Finance-lease additions (implied wedge)**, **Short-lived share (servers: GPU/CPU) as disclosed**, **Long-lived share (land / data-center shells, ~15+ yr) as disclosed**, **Capex / total revenue and capex / Microsoft Cloud revenue**, and **D&A ($, YoY)**, each with This Q | Prior Q | Prior-Year Q | YoY Δ.

- **Short-lived vs long-lived is management's own return framework** — servers are bought against a demand signal and are the revenue-correlated spend; land and shells monetize over 15+ years and are option value. Capture the split each quarter and watch its stability; a rising long-lived share = more decade-scale optionality, less near-term revenue capacity.
- **Finance leases ≈ leased data-center capacity** — a growing wedge inflates headline capex without touching FCF in-period (cost arrives later through the P&L and financing outflows). Track it explicitly; the FCF consequence is MS8's.
- **Component-cost inflation pass-through** — when management quantifies component pricing (memory, GPUs) in capex guidance, capture it separately: capex growth **without capacity growth**, and a demand datapoint for the upstream supply chain (route to memory-cycle tracking).
- **Sequential cadence** — quarterly capex is lumpy on delivery / finance-lease timing ("normal variability"); read multi-quarter and against the FY/CY framing, not print-to-print.

**6b. Return-on-capex evidence stack (assemble all):**
1. **Incremental-revenue conversion:** Δ Microsoft Cloud revenue (annualized) ÷ capex over trailing periods, acknowledging deployment lag — direction over precision.
2. **Contracted coverage:** RPO growth vs capex growth (MS4 vs 6a); capacity built against contracted demand is a categorically better risk profile — capture any framing on how much capacity is pre-contracted.
3. **Disclosed efficiency gains:** cost-performance claims (inference cost per token, fleet utilization, hardware-generation productivity), verbatim with units — must eventually show up in Cloud GM% (MS3).
4. **D&A flow-through:** capex converts to depreciation on roughly the server useful life (per Reference Anchors; useful-life changes per C-2). D&A persistently outgrowing Microsoft Cloud revenue = returns lagging spend.
5. **The slow arbiters:** FCF trajectory (MS8) and ROIC trend (computed in core 3c-2; cite it, do not recompute) — settle over years, not quarters.
6. **First-party returns:** capacity allocated to first-party AI (MS2 wedge) returns through Copilot/agent monetization (MS5), not Azure revenue — count both channels.

**Capex guidance trajectory (this section owns the read):** every change in the FY (or CY — label carefully) capex framing is the highest-magnitude single disclosure at Microsoft in the current cycle; sharp guide-ups have driven the stock's largest drawdowns. Capture the number, the attribution (capacity vs component cost vs timing), the short/long-lived mix commentary, the demand justification, and compare against the prior quarter's framing verbatim. Durable framings: headline-vs-cash-vs-lease decomposition, short/long-lived split, component pass-through, conversion and coverage ratios, D&A absorption.

---

## MS7. Company Margins and Opex Discipline (reads on the core 3b / 3c lines)

The standing structure: **Cloud GM compresses under AI scaling (MS3) while company operating margin holds or expands anyway** — carried by opex discipline, PBP profitability, and mix. Core 3b/3c carry company GM, opex, OI, OM, and company IOMA; add **opex growth % vs revenue growth %**, **headcount (level / YoY, as disclosed)**, and **SBC ($ and % of revenue)** rows. MS7 owns the reads:

- **The opex spread (revenue growth − opex growth)** is the discipline metric — wide positive spreads have funded capex-driven COGS pressure from the opex line. A narrowing spread = discipline eroding or an engineering/sales step-up; demand the attribution.
- **Company OM expanding while Cloud GM% compresses = the structure holding.** OM compressing alongside Cloud GM = the drag has outrun the offsets — a regime change; flag prominently and cross-reference the FY OM framing (MS11).
- **Segment-mix arithmetic (this section owns it for OM):** PBP margin runs far above IC and MPC — PBP outgrowing the company is a mix tailwind; IC outgrowing is a headwind even with perfect execution. Attribute OM moves between mix and execution.
- **Headcount and AI-driven productivity:** disclosed headcount direction and standing commitments (multi-year flat/down framings) are management's own claim that AI leverage shows in the cost base; verify in the opex spread.
- **One-timers:** severance/restructuring, impairments, legal accruals — isolate; note IOMA with and without when material.
- **IOMA note:** company IOMA runs on **GAAP operating income** (the only non-GAAP item sits below OI — MS11); segment IOMA in 3d uses segment OI as reported.

---

## MS8. Free Cash Flow and Capital Return (reads on the core 3g / 3f lines)

Where the capex debate becomes cash-mechanical. Core 3g carries OCF, FCF, buybacks, dividends, and share count; core 3f carries net cash / (net debt) and issuance. Add **FCF ÷ net income** and show **headline capex (incl. leases) next to the FCF bridge**. MS8 owns the definitions and reads:

- **FCF = OCF − cash purchases of PP&E.** Finance-lease additions do NOT reduce reported FCF in-period — reported FCF looks better than the all-in capacity commitment implies (wedge per MS6a). **The FCF-vs-net-income gap** is the single number the market is wrestling with; compute conversion explicitly.
- **OCF health vs FCF compression:** OCF growing with income while FCF compresses = a pure capex story (recoverable if MS6 returns materialize); OCF itself deteriorating (working capital, collections, deferred-revenue softness) = a different and worse problem — decompose first.
- **Seasonality:** billings and OCF skew to fiscal Q2 and Q4 (annual contract cycles; tax-payment timing distorts quarters) — read YoY, not sequential.
- **Capital-return posture under capex pressure:** buyback pace vs prior quarters and vs SBC (materially above SBC = real net return; converging = capex crowding out return); dividend-raise cadence (per Reference Anchors) as a confidence signal; share count flat-to-slightly-down is the norm — a rising count warrants explanation.
- **Balance-sheet financing of the buildout:** new debt issuance (scale, rate) and finance-lease obligation growth — the funding mix (FCF vs leases vs debt) is part of the return-on-capex story (MS6b item 5).

---

## MS9. The OpenAI Relationship — Accounting, Commitments, Concentration

Microsoft's single most idiosyncratic exposure — touching the income statement (below the line), the demand stack, Azure revenue, capex justification, and strategy — with repeatedly renegotiated terms. **Treat every term as rotating; extract the current state from each quarter's documents.** Current snapshot in Reference Anchors.

**9a. Accounting mechanics (durable; this section owns them):** Microsoft's **share of OpenAI's losses and remeasurement gains/losses flow through Other income (expense), net** — below operating income. Since FY26, non-GAAP = GAAP excluding the OpenAI impact, with the net-income and EPS impact disclosed explicitly. The line is **violently volatile** (per Reference Anchors). **Never let it contaminate the operating read:** IOMA and margins run on operating income (unaffected); EPS is reported GAAP and ex-OpenAI side by side, ex-OpenAI as the operational headline. Capture each quarter: the $ and EPS impact, the driver (equity-method losses vs remeasurement events), cumulative funded investment if updated, any change in accounting treatment.

**9b. Commercial terms:** per Reference Anchors — re-verify every quarter; log any amendment (also an MS12 prompt).

**9c. What to extract and how to read it:**
- **Concentration:** OpenAI's share of commercial RPO (table in MS4) — rising = deepening dependence; diluting with total RPO still growing = the healthiest mix shift.
- **Ramp-vs-booked:** commitments convert to Azure revenue only as OpenAI consumes; capture color on consumption pace vs commitment schedule.
- **Circularity critique (the standing bear frame):** Microsoft records losses on an investee whose purchase commitments justify Microsoft's capex. Don't adjudicate — track the observable inputs (OpenAI funding events, the loss line, concentration %, capacity commitments) and let the reader weigh it.
- **Strategic hedging:** first-party model development and multi-model support on Azure reduce single-vendor dependence — capture as strategy color.
- **Adjacent market-movers:** OpenAI corporate events (funding rounds, IPO steps, governance) move MSFT between prints; note any management addresses on the call.

---

## MS10. More Personal Computing — The Cyclical Swing Factor

MPC rarely drives the thesis but regularly drives guide variance.

- **Windows OEM & Devices** — tied to the PC cycle; watch lapping around OS end-of-support refresh pull-forwards, AI-PC commentary (qualitative), inventory timing. Low-single-digit swings are noise.
- **Gaming** — **Xbox content & services** is the line that matters (Game Pass, first-party content, mobile); hardware declines are structural and margin-accretive to ignore. Watch content & services direction, Game Pass milestones, platform-strategy shifts (multi-platform publishing economics; Game Pass pricing/tiering with margin implications).
- **Search & news advertising ex-TAC** — the quiet share-gain vector; growth above the search-ad market implies share/monetization gains (AI-integration linked). Compare to Alphabet's Search line when both are in hand.

**Read:** MPC softness that is macro/consumer-cyclical is a pass-through note; softness management attributes to structural change is thesis-relevant — distinguish explicitly.

---

## MS11. Microsoft Guidance Annotations for Core 3e (no separate table)

Microsoft's guidance is **unusually granular for the next quarter and deliberately vague beyond it** — delivered verbally by the CFO on the call, not in the press release. Populate core 3e with these rows; do not build a second guidance table:

| Row in 3e | Microsoft's form | Note |
|---|---|---|
| Segment revenue (PBP / IC / MPC) | $ ranges, in CC | Low/high/midpoint per segment; next quarter's 3d "vs Guide Range" column measures against these |
| Business-line growth guides | **Azure CC growth is THE number** — the single most market-moving guided line; also M365 Commercial cloud (CC), M365 Consumer cloud, LinkedIn, Dynamics 365, MPC line commentary | Beat/miss convention below |
| COGS and opex | $ ranges (CC) | With segment ranges these make implied OI derivable |
| Microsoft Cloud gross margin % | Approximate next-Q level | Actual vs guide read in MS3 |
| Other income/expense and tax rate | OI&E guide includes equity-method losses but cannot anticipate remeasurement events (MS9); ETR guided ± a point | Note the caveat |
| Adjusted-basis normalizations | Sometimes a line "on an adjusted basis" normalizing a prior-year one-timer (e.g. in-period revenue-recognition benefits) | Capture BOTH adjusted and reported-basis guides, labeled |
| FY-level and multi-year framing | FY OM direction ("up/down ~X point"), FY/CY capex framing (read per MS6), headcount direction, FX walk, next-FY commitments | Track as a standing scoreboard across quarters |

**Forward IOMA (3e) for Microsoft:** no adjusted OI exists — run trailing and forward IOMA on **GAAP operating income, labeled "IOMA (GAAP)"**. Forward IOMA IS computable from formal guidance, unusually: implied guided OI midpoint = Σ segment revenue midpoints − COGS midpoint − opex midpoint; forward IOMA and the pessimistic/optimistic range per the core 3e method. Note the CC-vs-reported mismatch (guides CC; prior-year actuals reported) — flag FX as a wedge when material. A forward-IOMA step-down at Microsoft is usually a COGS/depreciation story (capex flow-through), not opex — attribute it.

**Beat/miss convention (3e qualitative read):** the verdict is **Azure actual vs the Azure CC guide**, then segment actuals vs $ ranges. A revenue/EPS beat with Azure merely in-line has repeatedly failed to satisfy the market. Tonal items to capture verbatim: capacity-constrained timeline language (MS2), capex adjectives (MS6), first-party-allocation framing (MS2), Cloud GM stabilization language (MS3), and any previously-quantified metric going qualitative — each owned there; 3e records that a shift occurred and points.

---

## MS12. Microsoft-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items that already have an owner are not repeated here: useful-life changes → C-2 / MS3; restructuring / severance / impairments → MS7 one-timers; gaming platform / Game Pass shifts → MS10; OpenAI term amendments and corporate events → MS9 (3j logs only that one occurred).

- **Regulatory / antitrust** — EU (DMA obligations, cloud-licensing complaints and settlements, Teams unbundling remedies); UK/US competition interest in the Microsoft–OpenAI relationship and AI partnerships generally.
- **Security posture** — Microsoft is both the largest security vendor and a top-tier attack target; material incident disclosures, government findings, Secure Future Initiative updates.
- **Tax matters** — the long-running IRS transfer-pricing dispute (multi-tens-of-billions notices of proposed adjustment) and international tax changes.
- **Energy and site strategy** — power procurement (nuclear/PPA deals), data-center siting, sovereign-cloud / geopolitical items (EU data boundary, China exposure) when material to capex or demand.

If none surface, write "no Microsoft-specific overlay items this quarter."

---

## MS13. Microsoft-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A seven-row verdict table plus a two-sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Azure / cloud growth — Azure CC vs guide and trailing trajectory; share vs AWS / Google Cloud; capacity framing and any transition | | | MS2 / C-7 rows |
| 2. AI demand reality — bookings and RPO with the ex-mega-deal split; ≤12-month portion; breadth; concentration direction | | | MS4 |
| 3. AI on the installed base — seats × ARPU advancing; M365 Commercial cloud growth quality; agent/consumption scaling; no support added to the seat-disruption bear case | | | MS5 |
| 4. Capex and return — guide vs prior framing; short/long-lived mix; conversion and coverage ratios; component inflation isolated | | | MS6 |
| 5. Margins — Cloud GM% vs guide and stabilization path; company OM structure holding; no unexplained accounting levers | | | MS3 / MS7 |
| 6. FCF — compression fully explained by capex (OCF healthy); capital return maintained; funding mix not deteriorating | | | MS8 |
| 7. OpenAI — impact isolated below the line, reported both ways; term changes captured; concentration and circularity inputs tracked | | | MS9 |

**Close (two sentences):** flag only changes in **capex guidance** (MS6), the **Azure guide** (MS11), the **capacity-constrained framing** (MS2), **Cloud GM% trajectory** (MS3), or **OpenAI terms/concentration** (MS9) — the highest-magnitude signals at Microsoft in the current cycle; the first three have each independently produced double-digit stock reactions within recent memory.
