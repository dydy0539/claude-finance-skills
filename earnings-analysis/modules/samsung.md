# Samsung Electronics (005930.KS) — Company-Specific Module

Read this module when analyzing Samsung Electronics earnings. It is the **third memory-maker module** (after MU and SK hynix) and shares their supply/demand DNA and dashboard wiring — but Samsung is structurally different from both: **memory is one sub-line inside a sprawling conglomerate** (Device Solutions, alongside loss-making Foundry and System LSI; plus mobile, display, appliances, Harman). The module's defining job is to **isolate the memory read** from everything else, then run the same supply/demand & visibility framework on it — supply read, demand read, inventory/price read, and the **three flip-signals**. Like the Korea peers, Samsung reports in **KRW under K-IFRS** on **calendar quarters**, with **directional guidance** (plus a two-step preliminary "flash"), and it is the **earliest of the three to print** each cycle — the leading read into SK hynix (days later) and Micron (weeks later).

**Scope discipline (inherited from the dashboard, stated once):** track the supply/demand balance, forward visibility, and what would flip the undersupply call. Do *not* forecast a cycle top/inning or render a valuation verdict — valuation metrics are captured as data for `modules/valuation.md` and the buy/sell judgment is left to the reader. Do not restate this caveat in every section.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per SE1") instead of restating it. For Samsung the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Memory isolation bridge (consolidated → DS → Memory; foundry/LSI drag; the internal hedge) | **SE1** — renders in the **core 3d slot** in place of the core stub (it *is* Samsung's segment table) | reference only |
| Memory bits, ASP, **FX strip**, price-vs-mix attribution | **SE2** | — |
| HBM catch-up: share, revenue path, Nvidia/HBM4 qualification, LTAs, **conventional-out-earns-HBM** signal | **SE3** | — |
| Bit-supply plan, capex (memory vs foundry isolation), fabs, nodes, trade ratio, foundry context | **SE4** | — |
| Memory inventory and channel/customer DOI | **SE5** (core 3f keeps only the consolidated inventory ₩ line, unread) | — |
| ASP momentum, 2nd-derivative, quarterly-negotiated conventional pricing, consumer-vs-server divergence, spot/DXI | **SE6** | — |
| Flip-signal definitions and this quarter's armed/not-armed read; the first-mover implication for SK hynix and MU | **SE7 only** | SE3–SE6 do not carry "flip-signal source" bullets |
| CXMT and peer (SK hynix / Micron) cross-check; the "who leads HBM4" adjudication | **SE8** | — |
| Guidance (directional + flash), trailing/forward IOMA read, "beat" framing | **core 3e**, annotated per SE9 (no separate module table) | — |
| Catch-all items | **core 3j**, with SE10's Samsung-specific prompts folded into the same list | — |
| Bottom line | **SE11 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated Q1'26 (flash ~2026-04-08, full 2026-04-30) — re-verify every print

Keep every hard-coded number here and nowhere else; update this block when a new print is analyzed. Sections describe *what to look for*, not last quarter's values.

- Consolidated revenue ₩133.9T (≈ $90–100B depending on FX), OP ₩57.2T (OM 43%). DS revenue ₩81.7T, DS OP ₩53.7T (~94% of company OP, ~49× YoY). Memory sales ₩74.8T (+101% QoQ, +292% YoY). Implied System LSI + Foundry ≈ ₩6.9T revenue, with Foundry a loss/seasonality drag on DS OP.
- Non-DS: MX + Networks OP ₩2.8T (−35% on component costs); SDC OP ₩0.4T; VD + DA OP ₩0.2T; Harman down.
- Samsung reclaimed #1 DRAM revenue from SK hynix in Q4'25.
- HBM: #2 to SK hynix (SK ~57% share in Q4'25); HBM ~30% of Samsung memory revenue (vs SK hynix >50%); guided to **more than triple HBM revenue in 2026**; claims first HBM4 mass-production sales for Nvidia Vera Rubin (Feb'26) + SOCAMM2; HBM4E samples from Q2'26. Multi-year binding contracts signed; customer prepayments replacing spot.
- Management framing: shortage is structural; **"2027 supply gap wider than 2026"**; "best year for Samsung yet"; **conventional DRAM currently more profitable than HBM** (quarterly-negotiated commodity pricing in extreme shortage); "limited supply availability"; "strong server demand into H2".
- Capex: 2026 ~**₩110T (~$73B, +128%, record)** spanning memory (P4 Pyeongtaek: 3D DRAM, HBM, V-NAND) *and* foundry (Taylor, TX: Fab 1 ops 2026, MP 2027).
- Nodes: DRAM 1a/1b/1c nm (+ 3D DRAM roadmap); V-NAND V8/V9; foundry 2nm ramp, 1.4nm on track, HBM4 base-die in-house; PCIe Gen6 SSD ramp.
- Customer/channel inventory: ~2–4 weeks industry (vs 13–17 a year earlier).
- CXMT: priced within ~5–10% of leaders in 1Q26 (not undercutting); ~350 kwspm by end-'26 (near #3); govt HBM pivot capped by ~25% yields.
- Labor: NSEU and other unions demanding ~15% of chip operating profit as profit-share (plus bonus-cap removal and pay rises); 30,000+ workers rallied.

---

## Samsung Context

Samsung Electronics is the world's largest memory maker by revenue — but memory sits inside the **Device Solutions (DS)** division alongside System LSI and Foundry, and separate divisions (mobile/Galaxy, networks, TVs, appliances, displays, Harman) make up the rest. In an AI-memory up-cycle the chip division dwarfs everything else; on the way down, or in a normal year, the conglomerate mix muddies the read. For the dashboard we care about the **memory business specifically**, extracted from the consolidated numbers (SE1).

**Divisional tree:** **DX** (MX Mobile eXperience/Galaxy + Networks; VD Visual Display + DA Digital Appliances); **DS** (Memory + System LSI (Exynos, sensors, DDI) + Foundry (competes with TSMC)); **SDC** (OLED/display panels, major Apple supplier); **Harman** (automotive electronics + audio).

**Five thesis pillars** (each owned by one section): (1) the memory business inside DS — the dashboard-relevant engine (SE1); (2) memory supply/demand balance — the cycle is the thesis (SE7); (3) HBM catch-up vs SK hynix (SE3/SE8); (4) the conglomerate hedge & drags — high memory prices help DS but hurt the memory-consuming divisions, a partial internal hedge; Foundry is a loss/seasonality drag (SE1); (5) capacity & capital — record capex with the value-up / shareholder-return overlay (SE4 / core 3g).

**Six recurring analytical traps** — pre-empt every quarter; each is handled in the section named, not here:

1. DS operating profit ≠ memory operating profit — the central Samsung trap → isolate in **SE1**.
2. Consolidated ≠ chips — the chip story can be masked (downturn) or mask weakness elsewhere (up-cycle) → **SE1**.
3. The internal hedge — memory price spikes lift DS and squeeze MX/DA/Harman simultaneously; don't double-count → net in **SE1**.
4. KRW/FX distortion → strip in **SE2**.
5. Conventional DRAM can out-earn HBM — don't assume HBM is Samsung's highest-margin line → **SE3**.
6. No quantitative guidance (directional/annual + the prelim flash) → adapt core 3e per **SE9**.

---

## Samsung Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Samsung) | Owner |
|---|---|---|
| **Reporting basis & currency** | Consolidated **K-IFRS** in **Korean won (₩)**. Headline: consolidated revenue, OP, OM; then divisional revenue + OP. Convert to USD for cross-reads. | SE2 (FX) |
| **Two-step reporting** | Preliminary "flash" (consolidated revenue + OP only, no divisional detail) ~8 days after quarter-end; full results with divisional breakdown ~late in the month. If only the flash is in hand, note divisional/memory detail is pending. | SE9 |
| **Fiscal / calendar & order** | FY = calendar. Q1 reports late Apr, Q2 late Jul, Q3 late Oct, Q4+FY late Jan. **Prints first** of the three makers: Samsung → SK hynix (days later) → Micron (weeks later, offset fiscal). | SE8 |
| **Divisional structure** | DX (MX/Networks + VD/DA); **DS (Memory + System LSI + Foundry)**; SDC; Harman. Memory *revenue* is disclosed; memory *operating profit* is not broken out — DS OP is reported blended. | SE1 |
| **Memory disclosure** | Memory sales (₩); DRAM/NAND bit-shipment growth + ASP change (QoQ, qualitative) in remarks/Q&A; high-value mix (HBM, server DRAM, SOCAMM, eSSD) discussed qualitatively. Less granular than Micron's BU cut — the call/Q&A is the primary source. | SE2 / SE3 |
| **HBM** | Stacked DRAM; Samsung is #2 / catching up. Lives inside memory. | SE3 |
| **Trade ratio** | Wafer area consumed per HBM bit vs commodity DRAM (~3:1). | SE4 |
| **Nodes** | DRAM 1a/1b/1c nm (+ 3D DRAM); V-NAND (V8/V9). | SE4 |
| **Guidance style** | Directional/annual (bit growth, capex, pricing outlook, HBM) — no next-Q range — plus the flash. | SE9 |

---

## SE1. Isolating the Memory Read (the defining Samsung step — renders in the core 3d slot)

Separate memory from the conglomerate before anything else. This bridge is richer than the core 3d stub, so it **renders in the 3d slot in place of it** — no second segment table.

| Line | Revenue (₩) | Operating profit (₩) | QoQ / YoY | Read |
|---|---|---|---|---|
| Consolidated (total company) | | | | Headline; includes everything |
| DS division (Memory + LSI + Foundry) | | | | Chip division; OP still blended |
| — Memory (sales disclosed) | | (infer) | | The dashboard-relevant line |
| — System LSI + Foundry (derived: DS − Memory) | | (drag) | | Foundry loss/seasonality drags DS OP below memory OP |
| Non-DS (DX + SDC + Harman) | | | | The memory-consuming hedge |

**Reads (this section owns the isolation and the internal hedge):**
- **Memory OP > DS OP.** Because Foundry (and often System LSI) lose money or run sub-scale, memory is *more* profitable than the DS line suggests. Estimate memory OP as DS OP plus the foundry/LSI drag management quantifies or describes — and state it as an estimate.
- **Don't let the conglomerate mask the memory signal.** In an up-cycle DS hides a mobile profit drop; in a downturn a memory collapse can be partly cushioned by the other divisions. Always pull memory out before feeding the dashboard.
- **The internal hedge is real but partial.** Memory price spikes lift DS and squeeze MX/DA/Harman (which buy memory) simultaneously — net the two, quantifying the drag on MX, DA and Harman from component costs, but remember the memory tailwind dwarfs the consumer drag in an up-cycle.

---

## SE2. Memory Revenue Identity — Bit Growth × ASP (DRAM & NAND), with FX

Same memory model as the siblings, applied to the isolated memory line. Revenue ≈ **bits × ASP × FX**, per technology.

| Technology | Bit shipments QoQ | ASP QoQ | Bit shipments YoY | Commentary / mix |
|---|---|---|---|---|
| DRAM (incl. HBM) | | | | |
| NAND | | | | |

**Cross-check:** `MemRev(t) ≈ MemRev(t−1) × (1 + Δbits) × (1 + ΔASP_USD) × (1 + ΔFX)` per technology. Residual after volume + USD-price = FX (or mix) — quantify it.

**Reads (this section owns the FX strip and price-vs-mix attribution):**
- **Strip FX first.** Quantify the won move's contribution to memory revenue/OP and margin, then separate price from mix (HBM / server DRAM displacing consumer). Samsung's blended ASP is less granular than Micron's — lean on the call commentary and the SE3 HBM picture.
- **Bits vs demand.** Bit growth below capacity in a shortage is allocation/discipline. Watch for the "limited supply availability" framing (volume constrained, price-led); read bits against SE5.

(ASP momentum and the rate-of-change read are SE6's, not restated here.)

---

## SE3. HBM Franchise & the AI Mix (the catch-up story + demand-visibility panel)

The competitive mirror of the SK hynix franchise section. Samsung is #2/catching up — track whether the gap is closing.

| Item | This quarter | What to watch |
|---|---|---|
| HBM share & position | | The catch-up gauge — gaining share or holding? |
| HBM revenue trajectory | | Progress on the "more than triple in 2026" path; HBM as % of memory revenue |
| Nvidia qualification / HBM4 | | HBM4 mass-production for Vera Rubin, SOCAMM2, HBM4E sampling. **Reconcile against SK hynix's leadership claim** — both can't be "first/leading" (adjudication in SE8) |
| **HBM vs conventional profitability** | | Re-confirm or refute each quarter whether conventional DRAM still out-earns HBM |
| LTA / forward coverage | | Multi-year binding contracts; customer prepayments replacing spot. The visibility line — track depth into 2027 |

**Reads:**
- **The catch-up is the franchise question.** Samsung's bull case is closing the HBM gap (SemiAnalysis: "gap narrower vs previous generations," but SK hynix still leads). Treat Samsung's "first HBM4 mass production" claims as claims until the SE8 cross-check adjudicates them.
- **Conventional > HBM is a dashboard signal.** That commodity DRAM out-earns HBM is direct evidence of how extreme the commodity shortage is — and it lowers the wafer-allocation incentive toward HBM at the margin (SE4).
- **Mix is more conventional-weighted than peers.** Samsung's lower HBM share means its memory result is *more* levered to commodity DRAM pricing than SK hynix's — a different sensitivity, and the reason Samsung is the commodity-DRAM tell (SE6).

---

## SE4. Supply Posture — Capex, Nodes, Fabs (the supply panel)

Samsung's headline capex spans memory **and** foundry, so the memory-relevant slice is a subset.

| Supply lever | This quarter / status | Read |
|---|---|---|
| Annual memory bit-supply growth (DRAM & NAND) | | Compare against industry bit-demand growth (~+20–35% DRAM); supply < demand = deficit persists. Samsung is historically the most likely of the three to add commodity capacity for share — the **swing actor on discipline** — so its bit-growth plan is the highest-signal supply lever among the makers |
| Total capex (memory + foundry) | | Isolate the memory portion; foundry capex (Taylor) is irrelevant to memory supply. Headline capex overstates the memory build — even more bit-neutral near-term for *memory* than the peers' capex |
| Memory fab / node | | P4 Pyeongtaek ramp; 1c nm DRAM, 3D DRAM roadmap, V-NAND. Node migration raises bits/wafer (cost down) but is bit-neutral to new capacity |
| **HBM trade ratio** | | ~3:1 wafer conversion; HBM ~70% of incremental DRAM output industry-wide — the squeeze engine. Samsung's lower HBM mix means it cannibalizes less of its own commodity supply than SK hynix does |
| Foundry (context, not memory) | | Loss/seasonality; 2nm ramp, 1.4nm, HBM4 base-die supply, Taylor TX cadence and CHIPS terms, customer wins. Drags DS OP (SE1) but is not a memory-supply factor |

---

## SE5. Inventory & Days (the inventory panel)

Core 3f carries the consolidated inventory ₩ balance without a read; SE5 owns the interpretation — and consolidated inventory blends phones, panels and appliances, so use the **memory commentary**, not the consolidated line.

| Inventory metric | This Q | Prior Q / YoY | Read |
|---|---|---|---|
| Memory inventory (commentary / days) | | | Lean = tight ("limited supply availability"). Building = HBM pre-build (benign) *or* demand softening (flag) — never read without the SE6 pricing line: rising inventory + softening price is the bad combination |
| **Channel / customer inventory** (commentary) | | | The mechanical cycle-ender: every memory downturn starts when customers stop reordering because they hold buffer. Lean = tight; customers "prioritizing procurement" is the current tightness signal |

---

## SE6. Pricing & ASP Momentum (the price panel)

| Pricing read | This quarter | Read |
|---|---|---|
| DRAM ASP direction & magnitude | | Level, and — critically — the **rate of change vs last quarter** |
| NAND ASP direction | | On its own clock; server/eSSD-led, PCIe Gen6 SSD ramp |
| Conventional pricing mechanism | | Conventional DRAM is **negotiated quarterly**, so commodity price moves flow through fast — Samsung's quarterly-negotiated book will show a contract turn before the others |
| Consumer vs server/HBM divergence + external (spot/DXI) | | Consumer (PC/mobile) decelerating first while server/HBM stays firm is benign mix, not a top; a broad or server-led deceleration is the real signal. Cross-check vs spot/DXI |

**Read (this section owns the 2nd-derivative):** rising ASP with a *decelerating* rate of increase is the first thing to bend before a pricing top. With a lower HBM mix and quarterly-negotiated conventional pricing, **Samsung is the commodity-DRAM tell** — a cleaner read on the conventional cycle than the HBM-heavy SK hynix. State whether any deceleration is consumer-led or broad.

---

## SE7. Supply/Demand Balance Read & the Three Flip-Signals (dashboard synthesis)

The payoff section and the **only** place flip-signals are defined or scored. Translate the isolated memory read into the dashboard's two questions — how big is the deficit and where is it heading; what would flip it. Because Samsung prints **first**, this sets the opening reference for the cycle read.

| Flip-signal | What would arm it | Evidence lives in | This quarter (armed? / evidence) |
|---|---|---|---|
| **Supply** | Samsung's annual bit-growth plan steps up (the key discipline tell); a fab pulls forward; China scales fast; HBM trade ratio improves enough to release commodity bits | SE4, SE8 | |
| **Demand** | The "2027 gap wider than 2026" framing softens; HBM 2027 pricing weakens; a hyperscaler cuts capex; a Nvidia program pushes out | SE3 | |
| **Inventory / price** | Customer inventory builds toward >8–10 weeks; sequential contract pricing turns negative in server/HBM, not just consumer | SE5, SE6 | |

**Output:**
1. State the count plainly — "**N of 3 flip-signals armed**" — and the single data point that most moved (or failed to move) the balance.
2. **The balance in one line:** is the bit deficit widening, holding, or narrowing, and how far ahead can Samsung see? Capture verbatim the memory chief's "2027 supply gap wider than 2026" (a direct corroboration of the widening-deficit thesis), "best year yet," and the conventional-out-earns-HBM remark — this line is the dashboard refresh.
3. **The first-mover implication:** what this print implies for the SK hynix (days later) and Micron (weeks later) prints.

---

## SE8. China / CXMT & Peer Cross-Check (SK hynix / Micron)

Samsung prints first, so it sets the reference the other two are read against. Current CXMT data in Reference Anchors.

| Dimension | What to watch in Samsung's print |
|---|---|
| CXMT pricing | Any commentary on Chinese pricing pressure in legacy/commodity DRAM. Samsung is the most exposed of the three (largest conventional-DRAM mix). Current read: CXMT is *not* undercutting this cycle |
| CXMT capacity | Whether Samsung flags accelerating Chinese supply as a commodity-bit headwind (feeds the SE7 supply signal) |
| CXMT HBM pivot | Low near-term threat; track as a 2027+ risk |
| SK hynix (HBM rival, prints days later) | Reconcile Samsung's "first HBM4 mass production / catching up" claims against SK hynix's leadership claim — **the central HBM adjudication**: whose narrative do the disclosures support? |
| Micron (prints weeks later) | Whether Samsung's pricing / HBM framing is later corroborated or contradicted |

**Output:** a short "China / peer cross-check" note with a corroborates / conflicts verdict; flag inconsistencies in the three-maker narrative, especially the Samsung-vs-SK hynix "who leads HBM4" question.

---

## SE9. Guidance Annotations for Core 3e (directional + flash — no separate table)

Samsung gives **directional/annual** guidance — **not** a next-quarter revenue/EPS range — plus the preliminary **flash**. Populate core 3e with the items below in place of the quantitative rows; do not build a second guidance table in the module output.

| Row in 3e | Samsung's form | Note |
|---|---|---|
| Preliminary flash (consolidated) | Consolidated revenue + OP only, ~8 days post-quarter | Moves the stock on the headline; no memory detail — note the full report is pending |
| Annual bit-growth & HBM outlook | Directional (annual shipment growth; "triple HBM revenue in 2026") | The supply-discipline read belongs to SE4; the HBM path to SE3 |
| Pricing & demand outlook | Qualitative ("strong server demand into H2," "2027 gap wider than 2026," "best year yet") | Capture verbatim; the reads belong to SE6/SE7 |
| Capex direction | Directional (record total) + memory-vs-foundry split commentary | Isolate the memory portion per SE4; a memory bit-growth guide-up is an SE7 supply watch item |
| Foundry & non-DS outlook | Directional by division (foundry utilization, mobile, display) | Context for SE1 — not a memory-supply factor |

**Forward IOMA (3e) for Samsung:** a clean forward IOMA isn't computable (no next-Q guide; DS OP isn't memory OP). Build a *directional* read on the isolated memory line instead. Trailing IOMA at the consolidated or DS level is **distorted by the non-memory divisions** — if computing it, do so on the isolated memory estimate (SE1), FX-adjusted per SE2, and label it estimated. Memory IOMA is regime-dependent — interpret level as "pricing flow-through," never as a durable margin step.

**"Beat" framing (3e qualitative read) for Samsung:** judged vs consensus — the flash vs estimates, then the full report. The stock trades on the **memory/HBM narrative and DS profit**, not a guided range, and the flash-vs-consensus gap is often the larger share-price event than the full report.

---

## SE10. Samsung-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Everything else that used to sit here has an owner (foundry/LSI drag, Taylor cadence, 2nm/1.4nm, HBM4 base die → SE1/SE4; the internal hedge and MX/DA/Harman drag → SE1; FX → SE2; HBM catch-up vs SK hynix → SE3/SE8; conventional-out-earns-HBM → SE3; capital return / value-up / cash vs the capex call → core 3g).

- **Labor / union profit-share dispute** — the NSEU and other unions' demand for a share of chip operating profit, bonus-cap removal and pay rises; a strike or a richer profit-share deal is a real cost/operational risk in a record-profit year. Quantify any settlement into core 3b.
- **SDC / display** — Apple OLED exposure and panel demand (a separate cycle from memory).
- **Macro / supply chain** — Middle East gas/material supply monitoring; tariffs on the consumer divisions.
- **Q&A disclosures and refusals** — Samsung's most market-moving framings (2027 gap, HBM4 status, conventional-vs-HBM margin, capex split) often come in Q&A; log both the disclosure and the dodge.

If none surface, write "no Samsung-specific overlay items this quarter."

---

## SE11. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a two-sentence close. No re-narration: each row carries a verdict, one line of evidence, and the section where the evidence lives. Framed as supply/demand & visibility, not a cycle-position call.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Isolated memory read — what *memory* did (revenue; OP estimated net of the foundry/LSI drag); internal hedge netted | | | SE1 |
| 2. Supply/demand balance — deficit widening / holding / narrowing; N of 3 flip-signals armed; "2027 gap wider than 2026" reiterated?; first-mover implication for SK hynix and MU | | | SE7 |
| 3. HBM catch-up — closing the gap (share, HBM4/HBM4E qualification, "triple HBM revenue" path)?; Samsung-vs-SK hynix adjudication; conventional still out-earning HBM? | | | SE3 / SE8 |
| 4. Pricing, mix & FX — FX contribution; price vs mix; what the result says about the *conventional* DRAM cycle specifically | | | SE2 / SE6 |
| 5. Supply posture & the conglomerate — memory-relevant capex isolated from foundry; bit-growth discipline intact (the swing actor); union/profit-share risk | | | SE4 / SE10 |

**Close (two sentences):** whether this print *extended or compressed* forward visibility and *widened or narrowed* the deficit — the two lines that feed the dashboard — plus the China/peer cross-check verdict (SE8) and what the first-of-three read implies for the SK hynix and Micron prints. Flag the memory-vs-DS-vs-consolidated distinction so the reader isn't misled by conglomerate optics, and the conventional-out-earns-HBM signal if reiterated.
