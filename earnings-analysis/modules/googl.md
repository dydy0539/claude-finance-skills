# Alphabet (GOOGL / GOOG) — Company-Specific Module

Read this module when analyzing Alphabet earnings. It extends the core earnings-analysis skill with segment-level decomposition (Services / Cloud / Other Bets), the Search-vs-AI substitution debate, Cloud unit economics, a dedicated AI deep-dive block (A7–A12: capex & data-center buildout, TPU roadmap and silicon mix, Gemini development progress, AI adoption, 1P/3P compute balance, and return on AI investment), and Alphabet's specific capital-return mechanics.

**Shared modules this module loads:** `modules/cloud.md` (C-1…C-7, applied in A5) and `modules/ai-buildout.md` (partial: B-1/B-2/B-6/B-7, applied in A7.2, equity-relevant designation).

**Naming discipline (stated once for the whole module):** the anti-hardcoding rule in `cloud.md` "How to use" applies everywhere here — named GenAI services, partner deals, customer wins, advertiser verticals, YouTube product names, chip generations, and process nodes rotate and are captured at runtime in management's words. **Two standing exceptions:** **TPU** (the custom-silicon program) and **Gemini** (the frontier-model family) are durable named franchises tracked by name every quarter — the same treatment Waymo receives in A6 and Trainium receives in `amzn.md`. Individual generations and versions (TPU vN, Gemini x.y) still rotate.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID.

| Topic | Owner | Everyone else |
|---|---|---|
| Services sub-line revenue table (Search & other, YouTube ads, Network, Subs/Platforms/Devices) | **core 3d** renders it in place of the core stub (A1 specifies rows and supplies reads) | — |
| Search line read and the AI-substitution debate | **A2** | A9/A10 supply model and adoption evidence; A12 channel 3 scores it |
| YouTube ads + subscriptions | **A3** | — |
| Services OI / margin / IOMA rows; TAC ratio | **core 3d** rows (A4 specifies; reads in A4) | — |
| Google Cloud — revenue, margin, RPO, AI contribution | **A5 via `cloud.md` C-1/C-2/C-3/C-6** (tables per cloud.md's ownership map) | A12 channel 1 points to C-6/C-3 |
| Capacity-vs-demand — mechanics | **`cloud.md` C-4** | — |
| Capacity-vs-demand — Alphabet's company-wide language tracker and reads | **A7.3** | A5, A11, A14 point here |
| Other Bets rows; Waymo extraction | **core 3d** rows (A6 specifies); Waymo reads in **A6** | A15 does not repeat Waymo items |
| Capex $, FCF margin, D&A | **core 3g** (A7.1 adds composition and D&A rows; reads in A7.1) | `cloud.md` C-5 subsumed into A7.1 |
| FY capex guide and its trajectory read | **core 3e** row; read owned by **A7.1** | A14, A12, A16 point here |
| Server useful-life adjustments | **`cloud.md` C-2** | A7.1, A12, A15 point there |
| Buildout physical reads, self-funding ratio, supply-chain cross-reads | **A7.2 via `ai-buildout.md` B-1/B-2/B-6/B-7** | A13 points to B-6 for debt/self-funding |
| TPU program | **A8** | A11 Axis 1 and A12 channel 5 point here |
| Gemini cadence, capability, efficiency curve | **A9** | A2, A12 channel 4 point here |
| AI adoption dashboard | **A10** | — |
| 1P/3P compute balance (silicon mix; workload allocation) | **A11** | — |
| ROI scorecard and the cost side; below-the-line equity-mark exclusion | **A12** | A15 points here for equity marks |
| SBC, buyback, dividend, share count, net cash | **core 3f/3g** lines; Alphabet reads in **A13** | — |
| Guidance conventions and forward-IOMA method | **core 3e**, annotated per **A14** | — |
| Catch-all items | **core 3j**, with A15's prompts folded into the same list | — |
| Bottom line | **A16 replaces core Step 4** | — |
| Reference anchors | the block below | never re-quoted inside sections |

---

## Reference Anchors — last updated at module writing (2026) — re-verify every print

- Revenue mix: Google Services ≈ 85–88% of total revenue and the vast majority of operating income; Google Cloud ≈ 12–14% and growing fastest; Other Bets small.
- Cloud reached operating profitability after years of losses; the trajectory direction is the Cloud narrative.
- Dividend initiated relatively recently (initial-cycle raises are the confidence signal); Alphabet has begun issuing investment-grade debt at scale in this cycle.
- Class-share structure: Class A (1 vote), Class B (10 votes, founder-held, not traded), Class C (no votes).

---

## Alphabet Context

Alphabet reports three segments — **Google Services** (Search advertising, YouTube advertising, Google Network advertising, plus Subscriptions, Platforms, and Devices), **Google Cloud** (GCP infrastructure & platform services plus Workspace productivity SaaS), and **Other Bets** (Waymo, Verily, and other early-stage businesses, run as a multi-decade venture-style portfolio). **Unlike single-platform companies, Alphabet's analysis is fundamentally a segment-level analysis** — each segment has its own KPIs, margin profile, and thesis pillar; walking the segment table well is the central task.

**Five thesis pillars** (each owned by one section): (1) **Search durability through AI substitution** (A2); (2) **YouTube** as the second growth pillar across ads and subscriptions, CTV as the format tailwind (A3); (3) **Google Cloud trajectory** — growth durability and margin expansion against capex intensity (A5); (4) **Full-stack AI position and capex ROI** — whether TPU silicon, data-center buildout, Gemini models, and distribution surfaces compound into measurable returns (A7–A12); (5) **Capital return discipline** — buybacks plus dividend against AI capex and Other Bets burn (A13).

---

## Alphabet Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Alphabet) | Owner |
|---|---|---|
| **Google Search & other** | Search ad revenue plus other Google-property ads (Maps, Shopping, etc.) — one line. Overwhelmingly Search. | A2 |
| **YouTube ads** | YouTube advertising revenue (in-stream, short-form, etc.), a separate line within Services. Does NOT include YouTube subscription revenue, which sits in Subscriptions/Platforms/Devices. | A3 |
| **Google Network** | Ad revenue from third-party properties (AdSense, AdMob, Google Ad Manager) net of TAC. | A1 |
| **Subscriptions, Platforms, & Devices** | YouTube Premium / Music / TV subs, Google One, Play store fees, Pixel hardware. Disclosure is consolidated, not by sub-line. | A1 / A3 |
| **TAC (Traffic Acquisition Costs)** | Payments to distribution partners and Network publishers for traffic and ad placements; reported as a cost line, watched as a ratio. | A4 |
| **RPO (Remaining Performance Obligations)** | Backlog of contracted but unrecognized Cloud revenue, disclosed in 10-Q/10-K. | A5 / C-3 |
| **Other Bets** | Reportable segment containing Waymo, Verily, and other early-stage businesses. | A6 |

---

## A1. Google Services — Revenue Decomposition (reads on the core 3d table)

Core 3d renders the Services table **in place of the core stub** with rows Google Search & other | YouTube ads | Google Network | Subscriptions, Platforms, & Devices | **Total Google Services**, and columns This Q ($) | Prior-Year Q ($) | YoY Δ% | CC YoY Δ% (use Alphabet's disclosed CC growth; otherwise note FX separately). A1 adds the reads:

- **Search & other accelerating** = the single highest-magnitude bullish signal at Alphabet; the substitution-debate read of this line is A2's.
- **YouTube ads accelerating relative to Search** = secondary-engine validation, especially when CTV spend rotation is a tailwind; YouTube ads decelerating below Search is a yellow flag for the YouTube pillar (A3).
- **Network softness** is structural and expected — a multi-quarter drag. Watch whether the YoY decline rate is moderating, stable, or worsening; meaningful worsening is a cyclical advertiser-pullback indicator (Network skews to long-tail open-web display, the most macro-sensitive bucket).
- **Subscriptions, Platforms, & Devices** growth is dominated by recurring subscription revenue; strong growth is a high-quality recurring-revenue mix tailwind to Services margin and durability. Hardware launch quarters introduce lumpiness — call them out separately.

---

## A2. Search — The AI Substitution Debate

The central Alphabet thesis question: whether AI integration **into** Google Search preserves the franchise (defensive) or LLM substitution **away from** Google compresses it (structural risk).

**What to extract each quarter:**
1. Reported Search & other YoY growth and the trailing-4Q trajectory — the running scoreboard on the debate.
2. Constant-currency growth — Search is the geographically broadest line.
3. Management commentary on AI integration into Search — rolled-out AI-search features and any disclosed quantitative metrics (queries with AI features, monetization parity vs classic search, satisfaction, advertiser performance on AI surfaces). The durable read is whether AI-augmented search monetizes comparably to classic search and whether query volume is healthy.
4. Vertical and category commentary — breadth matters more than which verticals are named: are multiple verticals contributing, or is growth concentrated?
5. Geography commentary — regions called out as drivers or drags.
6. Substitution-risk evidence (or absence) — disclosed query-volume, time-on-site, or market-share metrics. Alphabet rarely quantifies these; absence of disclosure is itself signal.

**Reads (this section owns the Search tonal read):**
- **Search growth above ~10% YoY (CC)** at Alphabet's scale = strong franchise health; substitution thesis under pressure.
- **Mid-to-high single digits** = healthy but watch the trajectory — deceleration from there is what would validate substitution.
- **Material QoQ deceleration** without a macro / FX / lapping explanation = substitution gaining empirical support; flag prominently.
- **Airtime shifting from click-volume / advertiser-demand metrics toward AI-search rollout narrative** = a framing shift away from quantitative reassurance; track tonally across quarters.

Gemini model progress (A9) and AI-in-Search adoption metrics (A10) are pulled from the AI block, not re-derived here.

---

## A3. YouTube — The Dual-Revenue Engine

YouTube revenue spans two lines — YouTube ads (Services-ads) and YouTube subscriptions (inside Subscriptions, Platforms, & Devices); assess together.

**YouTube ads — extract:** YoY growth reported and CC; connected-TV framing (the structural mix shift — capture any CTV viewership-share metric or direction); short-form video monetization progress relative to classic in-stream (the durable framing is monetization parity, whatever the product is called); creator-economics commentary (revenue share, program updates, supply-side health); advertiser-vertical and format mix.

**YouTube subscriptions — extract:** disclosed subscriber counts (Music + Premium combined, YouTube TV) whenever refreshed — disclosure is irregular; pricing actions on Premium or YouTube TV (flow to revenue with a lag); ARPU framing if given; YouTube TV commentary on sports rights, content costs, subscriber economics.

**Reads:**
- YouTube ads growing faster than Search & other (CC) = secondary-engine validation; bullish for diversification.
- YouTube ads growing meaningfully faster than the CTV ad market = share gains within CTV; very bullish.
- Subscription revenue growth materially above ad-revenue growth = recurring-revenue mix shift improving Services quality; a quietly important durability signal.

---

## A4. Google Services — Operating Margin (reads on the core 3d rows)

Services is the entire Alphabet profit pool. Core 3d carries **Services revenue | Services operating income | Services operating margin | Services IOMA (ΔOp Income ÷ ΔRevenue YoY)** rows; A4 adds the reads:

- Services margin holding or expanding = the post-2023 cost-discipline shift is durable (opex growth meaningfully below revenue growth).
- Compression without a macro / lapping explanation = headcount / opex re-accelerating, content-cost pressure (YouTube TV sports rights), or Network mix dilution; flag and look for management's explanation.
- Services IOMA above 50% = strong incremental leverage; below 30% = investment-cycle step-up, content costs, or one-time items — cross-reference commentary.

**TAC trajectory (this section owns it):** TAC $ and the TAC / (Search & other + Network) ratio. Rising ratio = distribution-cost pressure (mobile-search distribution deals or Network publisher mix), compressing Services margin if sustained; falling = distribution-cost leverage. Distribution-deal status disclosures (A15 prompt) land here for the ratio read.

---

## A5. Google Cloud — Apply Shared Cloud Module

**Read `modules/cloud.md` and apply C-1 through C-7 for Google Cloud.** Tables render once, in the slots cloud.md's ownership map states (3d rows for C-1/C-2, C-3's table for RPO, 3g rows for C-5). GOOGL-specific overlays only:

- **Peer set (C-1):** AWS (scale leader; growth-rate convergence is the meaningful read) and Azure (Microsoft discloses Azure growth separately within Intelligent Cloud — the most directly comparable growth-rate disclosure for GCP). Above both = share-gain phase; convergence = share-gain phase ending.
- **Sub-lines (C-1):** **GCP** (infrastructure/platform — higher-growth, higher-AI-exposure, higher-volatility) and **Workspace** (productivity SaaS — steadier). Alphabet does not always disclose the split; capture whatever framing is given.
- **Narrative arc (C-2):** the transition from sustained losses to durable profitability (per Reference Anchors); margin expansion sustained vs capex-driven compression is the central Cloud narrative for Alphabet specifically.
- **Backlog (C-3):** RPO is Alphabet's backlog disclosure and stays under A5 per C-3 (B-3 is not applied).
- **Capacity-vs-demand (C-4):** management has frequently used "capacity-constrained" framing on AI demand at GCP — one of the most-watched tonal shifts at Alphabet. Capture the Cloud-segment language here per C-4; the company-wide language tracker and reads are **A7.3's** (render once, there).
- **Capex linkage (C-5):** subsumed into A7.1 — do not render twice.
- **AI contribution (C-6):** Cloud-relevant TPU capacity and Gemini API demand cross-reference A8 / A9 rather than being re-derived here.

---

## A6. Other Bets — Trajectory and Waymo Visibility (reads on the core 3d rows)

Core 3d carries **Other Bets revenue | Other Bets operating loss | Other Bets loss as % of Services operating income** rows. A6 owns the Waymo extraction and the reads.

**Extract on Waymo:** disclosed weekly paid-trip counts (or whatever volume unit is given); city rollouts, expansions, partnerships (rideshare integrations, OEM, fleet operators); fleet-size / deployment commentary; any unit-economics framing (rarely given quarterly); regulatory approvals for new territories; safety or incident disclosures; fleet-economics commentary.

**Extract on the rest:** Verily and others are thin in disclosure — capture whatever is surfaced; any discrete impairment, write-down, gain on equity stake, or one-time item affecting the segment loss line (common given the venture-portfolio nature).

**Reads:**
- Other Bets loss as % of Services OI shrinking = Services leverage absorbing the venture drag; bullish for consolidated margin. Expanding faster than Services OI = the investment cycle accelerating relative to the funding base; track the trend.
- Tonal shift toward concrete near-term Waymo milestones (city counts, ride-volume targets, monetization framing) = the segment moving from venture-stage toward early commercialization; a meaningful narrative shift.

---

## A7. AI / Data-Center Capex and Buildout

Alphabet's capex stepped up materially in the AI/data-center buildout cycle. A7 reads the buildout as a **physical and financial system**; A8–A12 read the silicon, the models, adoption, compute allocation, and returns. **A7–A12 form the AI deep-dive block** — the central analytical complex at Alphabet in the current cycle. (TPU/Gemini naming carve-out per the module intro.)

### A7.1 Capex — reads on the core 3g / 3e rows

Core 3g carries total capex, D&A, and FCF margin; A7.1 asks 3g to add **Capex / revenue** and **Capex composition (servers & networking vs data-center shells / land), as disclosed**, and core 3e carries the **FY capex guide (current framing vs prior quarter's framing)** row. `cloud.md` C-5 (intensity ratio, visible-returns cross-check) is subsumed here; the returns read itself renders once, in A12.

**Reads (this section owns the capex-guide trajectory read):**
- **Capex / revenue direction** — rising = capex outgrowing revenue and compressing FCF margin; flat = scaling proportionally; falling = buildout maturing.
- **Composition mix** — servers and networking are short-lived and flow to D&A within a few years; shells and land are long-lived. A shift toward servers pulls the D&A drag forward; a shift toward shells extends the lag and implies a longer buildout runway.
- **D&A trajectory** — capex flows to depreciation with a lag. Useful-life adjustments: per `cloud.md` C-2 — flag as accounting, not operations.
- **Capex guidance trajectory** — track every change in the FY capex guide and any adjective shift ("elevated" ↔ "moderating"). Raises here are the highest-magnitude single-line guidance signal at Alphabet in the current cycle (as at META).

### A7.2 Buildout tracker — apply `modules/ai-buildout.md` (subset)

**Read `modules/ai-buildout.md` and apply the subset below** with an **equity-relevant designation** (unlike `orcl.md`'s context-only designation — the buildout read feeds the GOOGL equity verdict as well as industry signals). The module's first hyperscaler application.

- **B-1 Capacity delivered & utilization** — Alphabet's disclosure is thinner than a neocloud's; capture whatever is given (MW/GW commentary, campus/region counts, "capacity coming online" framing) plus labeled third-party reporting where useful.
- **B-2 Site / project dashboard** — light version: major announced campuses, power deals, international buildouts; apply the stage ladder and slippage ledger where trackable.
- **B-6 Funding chain** — compute the **self-funding ratio (OCF ÷ capex)** every quarter. Alphabet has historically been comfortably self-funding but now issues investment-grade debt at scale: track the ratio trajectory, issuance and rates, and the capital-return interplay (A13). The B-6 circularity check applies to Alphabet when an equity investee is also a TPU / compute customer (A12).
- **B-7 Supply-chain & input cross-reads** — accelerators, memory (HBM), power, construction. Route findings to `avgo.md` (TPU design-partner exposure), the memory-semis modules, and standing AI-demand tracking.

**De-duplication mapping (state in output):** Cloud backlog stays under A5 per `cloud.md` C-3 (RPO is Alphabet's backlog disclosure). Capacity-vs-demand framing is captured under A5 per C-4 and **synthesized company-wide in A7.3** — render the detail once, in A7.3. Capex linkage per C-5 is subsumed into A7.1 (do not render twice). **B-3 / B-4 / B-5 are skipped** — Alphabet does not disclose neocloud-style dedicated-capacity contracts or contract-vintage economics.

### A7.3 Compute supply/demand balance (owner of Alphabet's capacity-language tracker)

The consolidated supply/demand read for the whole company — not just Cloud. Mechanics per `cloud.md` C-4; this section owns the Alphabet-specific tracker and reads:

- **Capacity-vs-demand language tracker** — log management's exact framing this quarter against prior quarters ("capacity-constrained," "tight through [period]," "supply and demand more in balance"). The quarter-over-quarter drift is one of the highest-magnitude tonal signals at Alphabet. Run it from the primary transcript only — secondary coverage has demonstrably garbled Alphabet's constraint language.
- **Demand left unserved** — commentary that Cloud revenue or consumer AI rollouts were gated by compute availability.
- **Catch-up timeline** — any disclosed expectation for when supply meets demand.
- Cross-reference A11 for how scarce compute is allocated between internal and external uses.

**Reads:**
- Constrained framing persisting alongside accelerating capex = demand-validated buildout.
- Framing softening toward "balance" while capex still accelerates = watch for overbuild; demand the visible-returns evidence in A12.
- Framing softening **and** capex guide trimmed = cycle-cresting signal — a sector-wide read; route to standing AI-demand tracking, not just the GOOGL thesis.

---

## A8. TPU Program — Silicon Roadmap and Commercialization

TPU is Alphabet's structural cost and supply advantage: vertical integration lowers cost-per-token vs merchant-GPU-dependent peers, insulates the buildout from GPU supply and pricing cycles, and has opened an external monetization lane. Track by name every quarter; generations at runtime.

| Item | This quarter's disclosure (runtime — management's words) |
|---|---|
| Flagship TPU generation in volume deployment | |
| Next generation — status (announced / sampling / ramping) and stated timeline | |
| Performance / efficiency claims (perf-per-watt, perf-per-TCO vs prior gen or merchant alternative) | |
| Deployment scale (chips, pods, GW of TPU capacity — whatever unit is disclosed) | |
| External commercialization — TPU capacity supplied to external customers (counterparty, scale, structure: hosted on GCP vs deployed in customer / partner data centers) | |
| Merchant and adjacent silicon — GPU generations offered on GCP and purchase-commitment framing; Axion (custom Arm CPU) deployment. Management frames the portfolio as TPU + Axion + merchant GPU — capture all three | |

**Reads:**
- **Roadmap cadence** — a roughly annual generation cadence keeps pace with merchant roadmaps; slippage vs stated timelines is a competitive signal, and the stated reason (packaging, HBM, design) is a sector supply-chain read (route per A7.2 B-7).
- **External TPU demand** — external parties committing at scale is third-party validation and a new monetization lane. Capture deal structure: capacity consumed on GCP lands in Cloud revenue; hardware-style or off-GCP deployments may be treated differently — structure determines where revenue shows up and how durable it is.
- **Cost-per-token / TCO claims** — capture, but treat as marketing until corroborated by margin evidence (A12 channel 4).
- **Internal-mix commentary** — how much internal training / serving runs on TPU vs GPU (full treatment in A11 Axis 1).
- **Supply-chain cross-reads** — TPU volume growth implies design-partner revenue (`avgo.md`) and HBM demand (memory modules).

Durable framings: **cadence vs plan, deployment-scale trend, external-commercialization trajectory, claimed-vs-evidenced efficiency advantage.**

---

## A9. Gemini and Frontier-Model Development

Gemini is the model layer the entire AI thesis runs through — Search AI integration (A2), Cloud AI demand (A5), consumer subscriptions, and the DeepMind pipeline depend on it staying at or near the frontier. Track the family by name; versions at runtime.

**Extract each quarter:**
1. **Release cadence** — flagship releases or refreshes; time since last flagship; announced next milestones. Cadence relative to frontier peers is the durable read.
2. **Capability positioning** — leaderboard / benchmark / usage-ranking claims in management's words, with independent corroboration where cited. Distinguish "state of the art" from "competitive with" — the wording is deliberate.
3. **Modality and agentic surface** — multimodal, long-context, reasoning, agentic capabilities; which management connects to revenue-bearing products vs research demos.
4. **Efficiency curve** — disclosed cost-to-serve reductions, smaller-model quality claims, serving-cost trends. The most thesis-relevant extract here: it is A12 channel 4's evidence and the economics of AI-integrated Search.
5. **Distribution** — surfaces upgraded this quarter (Search, Workspace, Android / devices, Cloud / API, standalone app). Breadth is Alphabet's structural advantage over model-only peers.
6. **DeepMind pipeline** — research-to-product transfers management highlights (irregular).

**Reads:**
- Cadence sustained **and** adoption (A10) accelerating = model competitiveness converting to demand; the healthy state.
- Capability claims accelerating while adoption stalls or quietly leaves the disclosure set = claims outrunning traction; flag.
- Efficiency-curve disclosures improving = the cost side of the AI P&L bending favorably; absence of efficiency commentary for multiple quarters while capex accelerates is itself worth noting.
- Distribution breadth expanding = the moat in action; a flagship confined to the standalone app is the weak version of the story.

---

## A10. AI Adoption Dashboard

The scoreboard for whether the AI complex is actually used. Alphabet's adoption disclosure is irregular and definitionally slippery — **a metric appearing, changing definition, or quietly disappearing is itself signal.**

| Cohort | Metric (as disclosed — runtime) | This Q | Most recent prior disclosure | Definition notes |
|---|---|---|---|---|
| Consumer — Gemini app | MAU / DAU / whatever unit is given | | | |
| Consumer — AI in Search | AI-feature user counts, query share, engagement claims | | | |
| Developer | Tokens processed, API developer counts | | | |
| Enterprise — Cloud AI | Share of Cloud customers using AI products, named-customer counts | | | |
| Internal | Employee / engineering adoption (e.g. share of new code AI-assisted) | | | |

**Dashboard rules:** record the exact definition every time it is given and flag definition changes before reading momentum; write "not refreshed this quarter — last given [period]: [value]" rather than dropping a row; never mix units across quarters without management's bridge; carry out-of-cycle disclosures (I/O, Cloud Next) as "latest out-of-cycle: [value, venue, date]" — visually distinct from print-disclosed values, never treated as the quarterly refresh.

**Reads:**
- **Token / query volume growth is the cleanest compute-demand proxy** — cross-read to A7.3 and the accelerator / memory complex.
- User-count milestones without engagement depth (no DAU/MAU ratio, no frequency) = breadth without demonstrated depth; note what is missing.
- Enterprise framings shifting between counts and percentages = re-basing; normalize before reading momentum.
- Adoption accelerating while monetization (A12) lags = normal early-cycle sequencing; a problem if it persists across many quarters.

---

## A11. First-Party vs Third-Party Compute Balance

"1P / 3P" runs on **two distinct axes** at Alphabet. Read both every quarter and label which axis any management comment addresses.

**Axis 1 — Silicon mix: 1P TPU vs 3P merchant GPU.** Fleet-mix commentary (share of AI compute on TPU vs GPU — rarely quantified); customer-facing mix on GCP (TPU vs GPU capacity offered; which is described as supply-constrained); capex implications (TPU-heavy = lower unit cost but in-house design / supply-chain execution risk; GPU-heavy = deployment flexibility at higher cost and vendor dependence). **Read:** mix shifting toward TPU **while** external TPU demand grows (A8) = the vertical-integration advantage compounding — the strongest version of the silicon story. Forced reliance on merchant GPUs for frontier internal workloads would be a negative signal for the TPU thesis; capture verbatim.

**Axis 2 — Workload allocation: 1P internal vs 3P customer.** How scarce compute is allocated between internal uses (Gemini training / serving, Search / YouTube inference, DeepMind research) and external Cloud customers; any acknowledgment that Cloud revenue was gated by internal reservation, or that internal roadmaps were slowed to serve customers. **Reads:** internal allocation is invisible in revenue but should show up in product velocity (A9), adoption (A10), and Services (A2); external allocation shows up in Cloud (A5). A persistent internal tilt **with** strong product / adoption results = defensible; an internal tilt **without** visible payoff = the worst allocation read. **Consistency check:** Cloud growth described as capacity-gated (A7.3) must reconcile with the allocation framing here; simultaneous claims of ample customer capacity and internal-prioritization constraints (or vice versa) are themselves a flag.

---

## A12. Return on AI Investment — ROI Scorecard

Force the whole AI block into one verdict. Score six return channels **improving / stable / deteriorating** with one line of evidence each, then set them against the cost side. This section owns the visible-AI-returns read (subsuming `cloud.md` C-5's cross-check) — rendered once, here.

| Return channel | Evidence lives in | This-Q read |
|---|---|---|
| 1. Cloud AI revenue & backlog | AI contribution to Cloud growth (C-6); RPO trajectory (C-3) | |
| 2. AI subscription revenue | Consumer AI tiers and Workspace AI uplift inside Subs/Platforms/Devices (A1) | |
| 3. Search & ads monetization defense / uplift | AI-surface monetization at or above parity (A2); ad-performance gains from AI targeting / creative tools | |
| 4. Cost-to-serve efficiency | Serving-cost reductions and model-efficiency gains (A9); infrastructure-utilization commentary | |
| 5. External TPU monetization | External TPU deals and their revenue treatment (A8) | |
| 6. Internal productivity | Engineering / operations productivity claims (A10 internal row) | |

**The cost side:** capex trajectory and FY-guide direction (A7.1); **D&A ramp** — quantify the YoY D&A step-up as % of revenue, the measurable P&L drag the channels must outrun; FCF-margin compression trend (3g); useful-life adjustments (per C-2, accounting not operations).

**Exclude below-the-line equity marks from every channel read (this section owns the rule):** unrealized gains/losses on non-marketable equity securities flow through net income but say nothing about AI returns — strip them before any ROI conclusion (headline distortion is flagged in 3j per A15). When the investee behind a large mark is also a TPU / compute customer, apply the B-6 circularity check to Alphabet itself: the equity investment, the supply deal, and the mark-to-market gain form a loop that must be mapped before treating any leg as independent.

**Verdict ladder:** multiple channels improving + margins holding = capex demonstrably earning returns. Channels improving + margins compressing from D&A = investment-cycle-normal; say which channel is closest to proving out. Channels flat while capex accelerates = returns not yet visible; demand more evidence next quarter. Channels deteriorating or disclosure retreating while capex accelerates = the unfavorable read; flag prominently.

---

## A13. Capital Structure and Capital Return (reads on the core 3f / 3g lines)

Core 3g carries SBC, buyback $, dividends paid, and diluted weighted-avg shares; core 3f carries net cash (cash & equivalents & marketable securities − total debt). A13 asks 3g to add **SBC / revenue** and owns the Alphabet reads:

- **Buyback vs SBC spread (buyback $ − SBC $)** — Alphabet has consistently run buybacks above SBC, producing real share-count reduction. Narrowing spread = capital return becoming capex-constrained; a closing spread is a meaningful negative shift.
- **Authorization** — remaining authorization and pace; project quarters of runway. New authorizations typically come on Q4 prints.
- **Dividend trajectory** — initial-cycle raises signal confidence; a missed expected raise signals capex / cash-flow pressure.
- **Debt issuance** — note new issuance, maturity profile, rate; cross-reference the self-funding ratio in A7.2 (B-6) and the capex guide (A7.1).
- **Share-count direction** — declining YoY = real per-share return net of SBC; flat = treadmill; rising = unusual, warrants explanation.
- **Class-share structure** (per Reference Anchors) — buybacks are typically split across A and C; affects voting concentration over time, not economic dilution. Note for completeness only.

---

## A14. Alphabet Guidance Annotations for Core 3e (no separate table)

Alphabet's guidance practice is **less formal than peers** — no explicit revenue / EPS ranges; capex guidance plus qualitative directional commentary. Populate core 3e with these rows; do not build a second guidance table:

| Row in 3e | How Alphabet frames it | Note |
|---|---|---|
| Capex (FY) | Approximate FY framing; sometimes a $ floor or "meaningfully higher / similar" | The most-watched forward disclosure; trajectory read per A7.1 |
| FX impact | Directional next-quarter headwind / tailwind by region | Revenue is geographically diverse; FX commentary shapes consensus modeling |
| Segment trajectory | Qualitative commentary on Search, YouTube, Cloud dynamics | Tonal shifts ("moderating headwind" vs "still difficult comparison") matter more than pinning |
| Headcount and opex direction | Qualitative | Sets the cost-discipline narrative quarter to quarter (A4) |
| D&A trajectory | Sometimes given when capex steps up | Capex flows through D&A with a multi-year lag (A7.1) |

**Forward IOMA (3e) for Alphabet:** standard forward IOMA is generally **not computable from formal guidance**. Instead: (1) use consensus revenue and operating income as the forward proxy if available; or (2) compute implied IOMA scenarios from capex and segment-trajectory commentary (e.g. Cloud growth holds at recent rate, Services margin flat → consolidated IOMA). **Segment-level trailing IOMA (Services per A4, Cloud per C-2) is the more reliable forward read** — apply forward growth assumptions to those rates.

**Tonal shifts (3e qualitative read):** capex framing (A7.1), Cloud capacity-vs-demand framing (A7.3), Search resilience commentary (A2) — each owned there; 3e records only that a shift occurred and points.

---

## A15. Alphabet-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items that already have an owner are not repeated here: Waymo milestones, approvals, safety disclosures, and fleet economics → A6; useful-life adjustments → C-2 / A7.1; equity-investment marks → A12 (3j flags only the headline-EPS distortion); distribution-deal TAC read → A4.

- **DOJ Search antitrust remedy and related US antitrust matters** — remedy proceedings, appeals, and consequences (distribution-deal restrictions, divestiture proposals, default-search-engine implications, ad-tech case). Structurally outcome-determinative; capture without speculating beyond management framing.
- **EU Digital Markets Act (DMA) and related EU regimes** — gatekeeper compliance milestones, fines, remediation orders, and any quantified revenue or product impact.
- **Discrete one-time items affecting reported results** — impairments, EU fines, severance and restructuring charges, and the headline-EPS distortion from equity-investment marks; flag and adjust the underlying read.
- **Distribution-deal disclosures** — status, renegotiation, or termination of mobile-platform distribution arrangements material to Search query volume and TAC; capture whatever is given (typically little).

If none surface, write "no Alphabet-specific overlay items this quarter."

---

## A16. Alphabet-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a two-sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Search durability — Search & other CC growth holding or accelerating; AI-integration framing constructive without quantitative deterioration; vertical breadth; no negative tonal shift on click volume / advertiser demand | | | A2 |
| 2. YouTube — ads growth healthy and ideally above Search; subscription mix shift continuing; CTV and short-form monetization on track | | | A3 |
| 3. Google Cloud — growth durable and ideally above peers; margin expanding; RPO building faster than recognition; capacity framing constructive | | | A5 / C-7 rows |
| 4. Full-stack AI and capex ROI — buildout demand-validated (A7.3); TPU on cadence with external commercialization (A8); Gemini cadence and efficiency competitive (A9); adoption on consistent definitions (A10); allocation internally consistent (A11); ROI channels improving with FCF margin not unreasonably compressed (A12) | | | A7–A12 |
| 5. Capital return — buybacks above SBC; dividend intact; share count down YoY; net cash healthy; debt at reasonable rates if used | | | A13 |

**Close (two sentences):** flag only what moved among the highest-magnitude signals — Search / AI-substitution tone (A2), company-wide capacity framing (A7.3), capex guide (A7.1), TPU roadmap / external commercialization (A8), Gemini cadence and adoption disclosure (A9 / A10) — and any material movement in the A15 prompts (DOJ remedy, EU DMA, discrete items, distribution deals), where structural risk/reward lives outside operating execution.
