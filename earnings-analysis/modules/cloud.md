# Cloud / Hyperscaler Segment Module

A shared business-segment module for analyzing cloud / hyperscaler segments. Loaded as an overlay when a company-specific module references it. Currently referenced by: `googl.md` (Google Cloud), `msft.md` (Azure, within Intelligent Cloud), `amzn.md` (AWS), and `orcl.md` (OCI — which applies only C-1/C-2/C-6 here and routes C-3/C-4/C-5 into the sibling `ai-buildout.md` module per its de-duplication mapping).

Future expected references: other hyperscaler-relevant modules.

This module is **not** loaded for every company — only when a company-specific module triggers it for its cloud segment. The company module is responsible for adapting the framings to its specific peer set, mix, and disclosure conventions.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies across the core report, this module, the company module, and `ai-buildout.md` when both load. **This module owns the generic mechanics** of each cloud read (what to capture, how to interpret direction); **the company module owns only company-specific rows, sub-lines, peer sets, disclosure conventions, and reads**, and points here by ID. Where `ai-buildout.md` also loads, its B-sections subsume C-3/C-4/C-5 at greater depth and the company module states the mapping.

| Topic | Owner | Everyone else |
|---|---|---|
| Cloud revenue, sub-line, OI, margin, IOMA rows | **core 3d** (C-1 / C-2 specify rows; no second table) | reads in C-1 / C-2 |
| Revenue-growth and demand-environment reads | **C-1** | company module adds peer set and sub-line names only |
| Margin reads; server useful-life lever | **C-2** | `ai-buildout.md` B-5 and every company module point here |
| RPO / backlog table and reads | **C-3** (B-3 renders instead when `ai-buildout.md` loads) | — |
| Capacity-vs-demand mechanics | **C-4** | company modules keep only their own tracker / reinterpretation |
| Capex intensity row (on core 3g) and visible-returns cross-check | **C-5** (B-5 / B-6 subsume when `ai-buildout.md` loads) | — |
| AI-services contribution framing | **C-6** | — |
| Cloud-segment synthesis | **C-7 supplies rows to the company bottom line** — no separate cloud bottom line | — |
| Anti-hardcoding rule | **"How to use"**, stated once | no per-section restatement |

---

## How to use this module

When a company-specific module triggers this module for its cloud segment:

1. **Use the framings below to structure the cloud segment analysis** — revenue, margin, backlog, capacity-vs-demand, capex linkage, AI contribution.
2. **The company-specific module is responsible for** identifying the relevant peer set, naming the relevant sub-lines (GCP vs Workspace, AWS, Azure within Intelligent Cloud, OCI, etc.), and noting any company-specific disclosure conventions or guidance practice.
3. **Anti-hardcoding discipline (applies to every C-section — not repeated below):** durable framings persist; specific products, model families, chip generations, customer names, partner deals, and data-center sites rotate. Capture rotating specifics in management's own words at runtime; never bake them into the framework. The durable framings are: workload-migration trajectory, AI demand stage, optimization-vs-expansion phase, capex magnitude and composition, capex-to-revenue conversion timing, AI share of growth, customer-base maturity, training-vs-inference mix.

When this module is loaded, the company module's "cloud segment" section (e.g. "A5") becomes the company overlay on the structure below; the tables named here render once, in the core slots stated in the ownership map.

---

## C-1. Cloud Revenue Trajectory — reads on the core 3d cloud rows

The headline cloud disclosure for any hyperscaler. **Core 3d renders the cloud segment row** with these columns: This Q | Prior-Year Q | YoY Δ% | **CC YoY Δ%** (add the CC column if the core stub lacks it), plus one sub-line row per disclosed split (sub-line names from the company module). No separate C-1 table.

**Sub-line decomposition** (capture whichever is disclosed):
- **Infrastructure / platform vs SaaS / productivity** — the infrastructure-and-platform piece is typically higher-growth, higher-volatility, higher-AI-exposure; the productivity-SaaS piece steadier and more predictable.
- **AI-services contribution** if separately disclosed — captured per C-6, not here.

**Reads (this section owns them):**
- **Growth rate vs hyperscaler peers** — the cleanest competitive read. Above-peer growth = share gains; convergence = end of the share-gain phase; below-peer = share loss. Peer set per the company module.
- **Acceleration vs deceleration trajectory** — cloud growth is one of the most volatile lines at every hyperscaler in the AI cycle and both directions move the stock. Compare the current YoY rate to the trailing 4-quarter trajectory.
- **Sequential growth** — more revealing than YoY when YoY is distorted by lapping effects; capture where useful.
- **Constant-currency vs reported** — hyperscaler revenue is geographically broad; use CC where given.

**Demand-environment commentary to capture:** new customer signings or workload migrations (qualitative or quantified); vertical or geographic strength/weakness; AI-workload demand framing (training vs inference, adoption stage); customer-spend optimization commentary — optimization periods compress growth even with steady customer counts.

---

## C-2. Cloud Operating Margin Trajectory — reads on the core 3d cloud rows

Core 3d carries **cloud operating income / (loss)**, **cloud operating margin**, and a **cloud IOMA (ΔOp Income ÷ ΔRevenue, YoY)** row for the cloud segment. Many hyperscaler cloud segments are on a multi-year transition from sustained losses toward durable profitability; the trajectory direction matters more than any specific number.

**Reads:**
- **Margin expansion alongside revenue growth** = operating leverage as scale absorbs the largely-fixed cost base; the bull case in execution.
- **Margin compression alongside revenue acceleration** = AI-capex flow-through to depreciation running ahead of revenue scaling. Not necessarily bearish — typical at the bottom of a capex cycle — but flag the trajectory and watch for the inflection.
- **Margin expansion with revenue deceleration** = cost discipline carrying the line while the demand engine slows; a strong margin print can mask demand softness.
- **Cloud IOMA above 30%** = strong incremental operating leverage. **Below 15%** = an investment-cycle step-up or unusual cost pressure — cross-reference capex commentary (C-5) and headcount framing.

**Useful-life adjustments to server hardware (this section owns the lever for every module):** a critical, recurring lever at every hyperscaler. Watch for any disclosure that the depreciable life of server / network hardware has been extended (the common direction) or shortened (rare, significant). An extension reduces D&A and mechanically expands operating margin with no operational change. Flag prominently as an accounting change, not an operational one, and re-read the underlying margin trend without it. For GPU fleets, compare assumed lives against chip-generation cadence and contract lengths.

**Cost-base commentary:** capture whatever is given on infrastructure depreciation, headcount and personnel, sales and marketing intensity, third-party content / partner costs.

---

## C-3. Backlog (RPO / Equivalent)

Most hyperscalers disclose **Remaining Performance Obligations (RPO)** — contracted but unrecognized revenue — in the 10-Q / 10-K. Naming and cadence vary ("RPO," "commitments," annual-only, qualitative-only); capture whatever is given. **This table renders once**: here, or — when the company module's backlog decomposition is richer (e.g. bookings, ex-mega-deal, concentration rows) or `ai-buildout.md` B-3 is loaded — in that richer slot, with C-3 supplying nothing further.

| Metric | This Q | Prior-Year Q | YoY Δ% |
|---|---|---|---|
| RPO / commitments backlog | | | |
| Portion expected to be recognized within 12 months (% and $), if disclosed | | | |
| Weighted-average RPO duration, if disclosed | | | |

**Reads:**
- **RPO growth above cloud revenue growth** = backlog building faster than recognition; bullish forward indicator — but AI-era contract durations have lengthened, mechanically inflating RPO, so rising backlog can reflect longer terms as much as better demand.
- **RPO growth materially below revenue growth** = recognizing past bookings while new bookings soften; forward yellow flag, worse if the gap widens.
- **≤12-month portion** is the more sensitive forward read than total RPO — capture when given.
- **Rising weighted-average duration** = longer commitments; high-conviction signal, especially in AI deals. **Falling** = shorter / more flexible commitments; customer caution or pricing pressure.
- **Mega-deals** produce step-changes that overstate underlying booking trends; flag disclosed mega-deals or partnership-driven bookings. In annual-only disclosers, capture interim directional commentary on bookings.

---

## C-4. Capacity-vs-Demand Framing

The critical AI-cycle framing at every hyperscaler. **Capacity-constrained** = revenue gated by available compute (servers / data centers / power), not by customer demand. **Demand-constrained** = available capacity exceeds demand; growth gated by adoption. The framing changes the interpretation of every other line:

| If management frames as… | Then interpret revenue / capex / margin as… |
|---|---|
| **Capacity-constrained** | Revenue deceleration may reflect supply not demand; capex acceleration is the unlock; margin compression from capex flow-through is investment-cycle expected. The bull case requires capacity additions converting to revenue with reasonable lag. |
| **Demand-constrained** | Revenue deceleration directly reflects demand softness; capex acceleration without demand pull is unfavorable; margin compression is more concerning. |
| **Tonal shift in the framing** | A meaningful signal in either direction — "capacity-constrained through next year" loosening to "supply / demand more in balance" is itself a forward demand-environment statement. |

**What to capture:** the specific language used; any disclosed timeline for capacity catch-up ("constrained through [period]"); disclosed data-center, power, or compute capacity additions; whether the framing differs by sub-line (infrastructure constrained, productivity SaaS not).

**Don't speculate beyond management's framing.** This is high-stakes language chosen carefully — capture verbatim from the primary transcript (per the core Source Discipline rule) and read tone shifts; don't overlay interpretation. Company modules that maintain a quarter-over-quarter language tracker or a company-specific reinterpretation of the constraint (e.g. a guide read as allocated capacity) own that tracker and point here for the mechanics.

---

## C-5. Capex Linkage to Cloud — reads on the core 3g capex table

Cloud capex is typically a large fraction of total hyperscaler capex, and capex-to-cloud-revenue intensity is a central AI-cycle debate. **Core 3g renders total capex**; C-5 asks 3g to add two rows — **Capex / cloud revenue (intensity ratio)** and **Cloud-attributable capex if disclosed (else "not separately disclosed")** — and owns the reads. No separate C-5 table. (When `ai-buildout.md` loads, B-5/B-6 subsume this section.)

**Reads:**
- **Intensity ratio rising** = capex outgrowing cloud revenue; compresses near-term FCF margin; the bull case requires conversion to future revenue via the C-4 capacity-constrained framing. **Flat** = steady-state buildout. **Falling** = buildout maturing OR demand softening — disambiguate with C-4.
- Most hyperscalers don't separately disclose cloud-attributable capex — total capex includes other infrastructure (consumer-product data centers, retail logistics); note the caveat when reading the ratio.

**Visible-cloud-returns cross-check** (capex direction against C-1 revenue and C-2 margin):
- Capex up + revenue up + margin up = ideal; capex earning its return.
- Capex up + revenue up + margin compressing = investment-cycle expected; watch for inflection.
- Capex up + revenue flat or down = unfavorable; capex running ahead of returns.
- Capex flat + revenue up = capacity-efficient growth, possibly nearing a capacity ceiling (C-4).

Durable capex framings: magnitude, composition (data-center buildout vs server / networking vs real estate), and capex-to-revenue conversion timing.

---

## C-6. AI Services Contribution Framing

Disclosure conventions differ widely: a $ run-rate; a contribution to growth ("AI added X points"); qualitative-only; or explicit AI vs non-AI sub-lines.

**What to capture:** the AI-services framing in management's exact words; AI-related customer-signing commentary; inference vs training mix if given (inference is generally the higher-margin / steadier piece; training lumpier); any forward expectation on AI contribution.

**Reads:**
- AI contribution accelerating = the demand-pull thesis playing out; supports the capex justification.
- AI contribution flat or decelerating relative to non-AI cloud = AI normalizing as it scales, or non-AI strength dominating — both constructive, but the read differs.
- A tonal shift toward less-quantified AI framing = potential softening management is choosing not to quantify; flag.

---

## C-7. Cloud-Segment Inputs to the Company Bottom Line — no separate bottom line

The report carries one bottom line (the company module's, in Step 4's slot). C-7 does not render its own; it supplies the cloud-segment rows for that verdict table, each with a one-line evidence pointer:

| Pillar | Verdict | Evidence lives in |
|---|---|---|
| Revenue growth health — vs peers, trajectory, sub-line balance, demand environment | | C-1 / 3d |
| Margin trajectory — direction, IOMA quality, useful-life adjustment flagged separately | | C-2 / 3d |
| Backlog quality — RPO vs revenue growth, duration, mega-deal reliance | | C-3 (or B-3) |
| Capacity-vs-demand framing — current state and tonal shifts | | C-4 (or the company tracker) |
| Capex efficiency — intensity, visible-returns cross-check, capex-guide trajectory | | C-5 / 3g / 3e |
| AI contribution durability — disclosed mix, trajectory, training-vs-inference | | C-6 |

The company module may collapse these into one "Cloud" pillar row where its thesis treats the segment as a single pillar.
