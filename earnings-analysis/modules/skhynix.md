# SK hynix (000660.KS) — Company-Specific Module

Read this module when analyzing SK hynix earnings. It is the **sibling to the Micron (MU) module** — same memory supply/demand DNA, same dashboard integration — adapted for a Korean maker that reports in **KRW under K-IFRS**, on **calendar quarters**, with **directional rather than quantitative guidance**, and that sits at the center of the AI thesis as the **HBM market leader**. Every SK hynix print is a primary-source refresh of Yi's DRAM/NAND supercycle dashboard's supply read, demand read, inventory/price read, and **three flip-signals** — and, because the Korea names report weeks *before* Micron's offset fiscal quarter, it is also the **leading read** into the Micron print.

**Scope discipline (inherited from the dashboard, stated once):** track the supply/demand balance, forward visibility, and what would flip the undersupply call. Do *not* forecast a cycle top/inning or render a valuation verdict — valuation metrics are captured as data for `modules/valuation.md` and the buy/sell judgment is left to the reader. Do not restate this caveat in every section.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per S4") instead of restating it. For SK hynix the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| DRAM/NAND revenue, bits, ASP; **FX strip**; price-vs-mix attribution | **S1** | reference only |
| High-value product mix (HBM / server DRAM / eSSD vs conventional) | **S2** (no core 3d equivalent — SK hynix reports no BUs; core 3d carries the DRAM/NAND technology split from S1, no second table) | — |
| HBM share, revenue, 3-year visibility, LTAs, roadmap, customers, Samsung/Micron qualification threat | **S3** | — |
| Bit-supply plan, capex direction, fabs, nodes, trade ratio, yields | **S4** | — |
| Company inventory and channel/customer DOI; inventory-with-pricing combination | **S5** (core 3f keeps only the inventory ₩ line, unread) | — |
| ASP momentum, 2nd-derivative, "rate may slow" language, consumer-vs-server divergence, spot/DXI | **S6** | — |
| Flip-signal definitions and this quarter's armed/not-armed read; the leading-read implication for MU | **S7 only** | S3–S6 do not carry "flip-signal source" bullets |
| CXMT and peer (Samsung / Micron) cross-check | **S8** | — |
| Guidance (directional), trailing/forward IOMA read, "beat" framing | **core 3e**, annotated per S9 (no separate module table) | — |
| Catch-all items | **core 3j**, with S10's SK hynix-specific prompts folded into the same list | — |
| Bottom line | **S11 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated Q1'26 (reported 2026-04-22) — re-verify every print

Keep every hard-coded number here and nowhere else; update this block when a new print is analyzed. Sections describe *what to look for*, not last quarter's values.

- Revenue ₩52.58T (~$35.5B at ~₩1,480/$; +198% YoY, ~+60% QoQ); operating margin 72% (exceeded Nvidia, TSMC, Samsung). Q4'25 + FY25 reported 2026-02-10.
- DRAM ASP +mid-60% QoQ; NAND ASP up sharply QoQ on server/eSSD; NAND bit shipments −~10% QoQ (high base + longer lead times).
- HBM: share ~57–59% in 2025, targeting >50% in 2026; HBM revenue more than doubled YoY in FY25. Management: **"HBM demand for the next three years exceeds our capacity"**; upcycle "structural, not temporary"; customers "prioritizing procurement over price". Multi-year LTAs under discussion with "various structural alternatives"; OpenAI supply LOI.
- Roadmap: HBM3E 12-hi shipping; HBM4 for Nvidia Vera Rubin (16-layer 48GB shown CES'26); HBM4E samples to Nvidia H2'26, MP 2027, core die on 1c nm.
- Nodes: DRAM 1c nm (6th-gen 10nm, EUV) MP from late 2025; NAND 238L → 321L (world-first 321L QLC, Apr 2026; >50% of domestic output targeted by year-end).
- Supply: 2026 capex "significantly increased" vs 2025 (~$20B zone); priorities M15X ramp, Yongin infra, advanced equipment (incl. ASML EUV). M15X Cheongju (₩19T, advanced DRAM + HBM) ramping; Yongin Cluster Phase 1 ready ~Feb 2027; Indiana, USA fab (~$3.87B, advanced packaging).
- Pricing language: favorable pricing continues but the **"rate of increase may slow"** after the current quarter. Q1'26 print partly sold off on spot-price and rate-deceleration questions despite the record.
- Customer/channel inventory: ~2–4 weeks industry (vs 13–17 a year earlier).
- CXMT: priced within ~5–10% of leaders in 1Q26 (not undercutting); ~350 kwspm by end-'26 (near #3); govt HBM pivot to ~12% of HBM wafer supply by '28, capped by ~25% HBM3 yields.
- Samsung reclaimed #1 DRAM revenue in Q4'25; qualifying into Nvidia HBM4 — the central share threat.
- Balance sheet / capital: net cash ₩35T at Q1'26; FY25 dividend ₩2.1T; employee profit-sharing (PS) bonus accrues at ~10% of operating profit; US ADR listing targeted 2026; US AI subsidiary ("AI Co.", ~$10B commitment, capital-call structure).

---

## SK hynix Context

SK hynix is the world's #1 **HBM** supplier and the #2 DRAM and #2 NAND maker overall — a Korean, fab-owning memory manufacturer and part of the SK Group. It is the purest large-cap expression of the AI-memory thesis: its early HBM lead and role as the anchor HBM supplier to Nvidia have made it the share and margin leader of this cycle.

Unlike Micron, SK hynix does **not** report market-segment business units — it reports **DRAM** and **NAND** (NAND includes the consolidated **Solidigm** enterprise-SSD business) and discusses the high-value product mix qualitatively. It reports in **Korean won under consolidated K-IFRS**, on **calendar quarters**, files via Korea's DART, and publishes English IR materials and an English earnings call.

**Five thesis pillars** (each owned by one section): (1) HBM leadership and forward visibility (S3); (2) memory supply/demand balance — the cycle is the thesis (S7); (3) pricing power & mix, amplified by the high-value trio (S1/S2/S6); (4) operating leverage & balance-sheet swing — OM swings from negative at trough to 70%+ at peak, and the company moved to a large net-cash position in the up-cycle (core 3c/3f); (5) supply discipline + the China watch (S4/S8).

**Six recurring analytical traps** — pre-empt every quarter; each is handled in the section named, not here:

1. KRW/FX distortion: won reporting vs USD memory pricing → strip in **S1**.
2. Blended ASP conflates price and mix → decompose in **S1** using the **S2** mix picture.
3. Inverted valuation: trailing multiples look lowest at the peak → note in **valuation.md V5**, no verdict.
4. Bit-shipment timing ≠ end demand (high-base / lead-time effects) → read with **S5**.
5. No quantitative guidance (directional and annual only) → adapt core 3e per **S9**.
6. One-off cost lines: the PS bonus and incentive/special items scale with OP → quantify per **S10** prompt into core 3b.

---

## SK hynix Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (SK hynix) | Owner |
|---|---|---|
| **Reporting basis & currency** | Consolidated **K-IFRS**, reported in **Korean won (₩)**. Headline lines: revenue, operating profit (영업이익), operating margin, net profit. Convert to USD for cross-reads. | S1 (FX) |
| **Fiscal / calendar** | FY = calendar year. Q1 reports ~late April, Q2 ~late July, Q3 ~late October, Q4 + FY ~late January/early February. Korea Q-N prints weeks before Micron's offset fiscal quarter covering the same calendar months; Samsung typically reports just before SK hynix. | S8 |
| **Reporting cut (no BUs)** | Two technologies — **DRAM** and **NAND** — with revenue, bit-shipment growth (QoQ) and ASP change (QoQ) disclosed for each, plus a revenue-by-product view. High-value mix is discussed qualitatively in remarks/Q&A — the primary source for S2/S3. | S1 / S2 |
| **Solidigm (within NAND)** | The enterprise-SSD business (acquired from Intel), consolidated inside NAND. | S2 |
| **HBM** | Stacked DRAM (HBM3E 8-hi/12-hi; HBM4; HBM4E). Lives inside DRAM. | S3 |
| **Trade ratio** | Wafer area consumed per HBM bit vs commodity DRAM (~3:1). | S4 |
| **Process nodes** | DRAM 1a / 1b / 1c nm; NAND 238-layer → 321-layer, QLC mix. | S4 |
| **Guidance style** | Directional & annual: annual bit-growth outlook (DRAM/NAND), capex direction, pricing outlook (qualitative), HBM-demand commentary. **No** next-quarter revenue/EPS range. | S9 |

---

## S1. The Memory Revenue Identity — Bit Growth × ASP (DRAM & NAND), with FX

Revenue ≈ **bits × ASP**, per technology — but reported in won, so a third factor (KRW/USD) sits between USD pricing and reported revenue. Rebuild and sanity-check every quarter.

| Technology | Revenue (₩) | Bit shipments QoQ | ASP QoQ | Bit shipments YoY | % of total rev |
|---|---|---|---|---|---|
| DRAM (incl. HBM) | | | | | |
| NAND (incl. Solidigm/eSSD) | | | | | |
| Total | | | | | 100% |

**Cross-check:** `Rev(t) ≈ Rev(t−1) × (1 + Δbits) × (1 + ΔASP_USD) × (1 + ΔFX)` per technology. If reported won revenue doesn't reconcile to the disclosed USD-based bit/ASP deltas, the residual is FX (or a mix shift) — quantify it.

**Reads (this section owns the FX strip and price-vs-mix attribution):**
- **Strip FX first.** Decompose reported won growth into volume, USD-price, and FX. A won-tailwind quarter flatters the optics; a won-headwind quarter can mask genuine pricing strength. State the FX contribution to revenue, OP and margin explicitly before judging the underlying, and translate to USD when cross-reading Micron and the dashboard.
- **Separate price from mix.** A big DRAM ASP number is partly genuine price and partly the HBM / server-DRAM / high-cap-module shift. Size the mix component from the S2 picture and S3; attribute explicitly so mix never masquerades as pricing or vice versa.
- **Bits vs demand.** Bit growth below the maker's capacity in a shortage is deliberate allocation/discipline; a NAND bit decline on a high base with longer lead times is timing, not weakness — confirm against S5.

(ASP momentum and the rate-of-change read are S6's, not restated here.)

---

## S2. Product-Mix Decomposition (HBM / Server DRAM / eSSD vs Conventional)

SK hynix publishes no BU table, so build the qualitative mix picture from remarks/Q&A each quarter. This is the table S1 uses to size the mix component of ASP; it has no core equivalent and renders once, here.

| Mix bucket | This quarter (direction / commentary) | Read |
|---|---|---|
| **HBM** (in DRAM) | | The highest-value, highest-visibility bucket — detail in S3 |
| **High-capacity server DRAM modules** (RDIMM / MRDIMM / SOCAMM2) | | The second AI-datacenter pillar; very strong pricing in this cycle |
| **Enterprise SSD (eSSD / Solidigm)** | | The high-value NAND driver on AI-inference storage demand. Previously a drag, now contributing in the up-cycle — watch eSSD mix, Solidigm profitability turn, and any restructuring/integration items |
| **Conventional (mobile / PC / graphics / consumer)** | | The non-AI demand tell |

**Reads:**
- **The high-value trio (HBM + server DRAM + eSSD) is the engine** — it overrides seasonality and drives the 70%+ margin. Track whether each is strengthening; the shift toward it is structurally margin-accretive (as at Micron, and unlike fabless names where AI mix dilutes GM).
- **Conventional is the conventional read.** Mobile/PC/graphics demand softening on high memory prices is the key non-AI risk (management has flagged it); soft units offset by content growth per device is the pattern to verify.

---

## S3. HBM Franchise & the AI Mix (the centerpiece + demand-visibility panel)

| Item | This quarter | What to watch |
|---|---|---|
| HBM market share | | The leadership metric (targets in Reference Anchors) — watch for Samsung/Micron encroachment |
| HBM revenue (and growth) | | Trajectory + HBM as % of DRAM revenue (rising) |
| **Forward visibility (the key line)** | | The 3-year "demand exceeds capacity" framing: intact / extending / softening? Is 2027 HBM pricing up? |
| LTA structure | | Multi-year LTAs and their "structural alternatives"; OpenAI LOI. Visibility-positive — track terms |
| Product roadmap / qualification | | HBM3E 12-hi volume; HBM4 ramp for Vera Rubin; HBM4E sampling on schedule; the 1c-nm core die ties HBM execution to the DRAM node ramp (S4). Slips/yield issues are supply-negative |
| Customer set & concentration | | Anchor Nvidia supplier (historically near-exclusive on leading HBM) + hyperscaler/ASIC + OpenAI. Concentration is high — a program shift, a new/lost program, or a Samsung qualification into Nvidia HBM4 is the central franchise risk |

**Read:** the "3-year demand > capacity" line is the visibility metric the dashboard cares about most — extraordinary forward visibility for a memory maker, and customers "prioritizing procurement over price" is itself the tightness signal. The forward question each quarter: is the 3-year framing intact/extending, and is 2027 HBM pricing up? SK hynix's edge is being first and being Nvidia's anchor — competitor qualification news (Samsung into Nvidia HBM4, Micron gaining) is the leading threat to the share line; HBM4 → HBM4E timeliness is the next inflection.

---

## S4. Supply Posture — Capex, Nodes, Wafer Capacity, Fabs (the supply panel)

The frame: capex is surging but going to node migration, HBM, and infrastructure/construction — not near-term commodity wafer starts.

| Supply lever | This quarter / status | Read |
|---|---|---|
| Annual bit-supply growth plan (DRAM & NAND) | | Compare against industry bit-demand growth (~+20–35% DRAM); supply < demand = deficit persists |
| Capex direction and priorities | | Mostly node + HBM + construction (M15X, Yongin, EUV) — bit-neutral near-term unless the share going to new wafer starts rises; confirm management's framing that it does not flood commodity wafers before 2027–28 |
| Fab timing | | M15X, Yongin Phase 1, Indiana (dates in Reference Anchors). None floods commodity bits this cycle — confirm timelines each quarter |
| Node migration | | 1c nm DRAM (EUV) ramp; 321L QLC NAND mix. Raises bits/wafer (cost down) but is bit-neutral to *new* capacity — not greenfield |
| **HBM trade ratio** | | ~3:1 wafer conversion; HBM ~70% of incremental DRAM output industry-wide. As wafers shift to HBM, commodity DRAM supply falls by a multiple of the HBM bits added — the deficit can widen even as total wafers grow. The squeeze engine |
| Yield / execution | | HBM3E 12-hi / HBM4 stacking yield, 1c-nm DRAM yield, 321L NAND ramp. Industry-wide 12-hi+ stacking yield loss tightens effective supply further; slips are supply- and margin-negative |

---

## S5. Inventory & Days (the inventory panel)

Core 3f carries the inventory ₩ balance without a read; S5 owns the interpretation.

| Inventory metric | This Q | Prior Q / YoY | Read |
|---|---|---|---|
| SK hynix inventory (₩ and days) | | | Lean = tight, shipping to demand. Building = HBM pre-build (benign) *or* demand softening (flag) — never read without the S6 pricing line: rising inventory + softening price is the bad combination |
| **Channel / customer inventory** (commentary) | | | The mechanical cycle-ender: every memory downturn starts when customers stop reordering because they hold buffer. Lean = tight; "prioritizing procurement over price" is the current tightness signal |

---

## S6. Pricing & ASP Momentum (the price panel)

| Pricing read | This quarter | Read |
|---|---|---|
| DRAM ASP direction & magnitude (QoQ) | | Level, and — critically — the **rate of change vs last quarter** |
| NAND ASP direction (QoQ) | | On its own clock |
| Management's forward pricing language | | **Capture verbatim.** SK hynix has flagged that the *rate of increase may slow* — a 2nd-derivative signal from the company itself; distinguish decelerating from declining |
| Consumer vs server/HBM divergence + external (spot / DXI / contract) | | Consumer (PC/mobile) decelerating first while server/HBM stays firm is benign mix, not a top; a broad or server-led deceleration is the real signal. SK hynix sells mostly on contract; spot/DXI lead — a spot rollover while contract still rises is an early warning |

**Read (this section owns the 2nd-derivative):** rising ASP with a *decelerating* rate of increase is the first thing to bend before a pricing top. State whether any deceleration is consumer-led or broad, and whether the company's own "rate may slow" language means decelerating or declining.

---

## S7. Supply/Demand Balance Read & the Three Flip-Signals (dashboard synthesis)

The payoff section and the **only** place flip-signals are defined or scored. Translate the quarter into the dashboard's two questions — how big is the deficit and where is it heading; what would flip it. Because SK hynix prints early, this read frames expectations for the later Micron print.

| Flip-signal | What would arm it | Evidence lives in | This quarter (armed? / evidence) |
|---|---|---|---|
| **Supply** | Annual bit-growth plan steps up; a fab pulls forward; capex mix shifts toward new wafer starts; China scales fast; HBM trade ratio improves enough to release commodity bits | S4, S8 | |
| **Demand** | The "3-year demand > capacity" framing softens; HBM 2027 pricing weakens; a hyperscaler cuts capex; a Nvidia program pushes out | S3 | |
| **Inventory / price** | Customer inventory builds toward >8–10 weeks; sequential contract pricing turns negative in server DRAM & HBM, not just consumer (note any "rate may slow" guidance and whether it means decelerating vs declining) | S5, S6 | |

**Output:**
1. State the count plainly — "**N of 3 flip-signals armed**" — and the single data point that most moved (or failed to move) the balance.
2. **The balance in one line:** is the bit deficit widening, holding, or narrowing, and how far ahead can SK hynix see? Capture verbatim the "structural, not temporary" upcycle call and the "demand exceeds capacity for three years" framing — this line is the dashboard refresh.
3. **The leading-read implication:** what this print implies for the upcoming MU print (pricing direction, HBM demand, the "rate may slow" nuance).

---

## S8. China / CXMT & Peer Cross-Check (Samsung / Micron)

SK hynix is one of the first of the three to print each cycle — set the reference, then reconcile against Samsung (≈same window, usually just before) and Micron (later). Current CXMT and Samsung data in Reference Anchors.

| Dimension | What to watch in SK hynix's print |
|---|---|
| CXMT pricing | Any commentary on Chinese pricing pressure in commodity/legacy DRAM. Current read: CXMT is *not* undercutting this cycle |
| CXMT capacity | Whether SK hynix flags accelerating Chinese supply as a headwind to its conventional bits (feeds the S7 supply signal) |
| CXMT HBM pivot | Low near-term threat; track as a 2027+ risk |
| Samsung (DRAM & HBM) | Reconcile pricing and HBM framing with Samsung's just-prior print; any Samsung HBM-share encroachment is the S3 franchise risk |
| Micron (prints later) | Whether SK hynix's pricing / HBM / "rate may slow" framing is later corroborated or contradicted by Micron |

**Output:** a short "China / peer cross-check" note with a corroborates / conflicts verdict; flag any inconsistency in the three-maker narrative, especially Samsung HBM encroachment.

---

## S9. Guidance Annotations for Core 3e (directional — no separate table)

SK hynix does **not** issue a quantitative next-quarter revenue/EPS range. Populate core 3e with the directional/annual items below in place of the quantitative rows; do not build a second guidance table in the module output.

| Row in 3e | SK hynix's form | Note |
|---|---|---|
| Annual bit-growth outlook (DRAM & NAND) | Directional / % range for the full year (own shipment growth) | The supply-discipline read belongs to S4 |
| Pricing outlook | Qualitative ("favorable conditions continue"; "rate of increase may slow") | Capture verbatim; the read belongs to S6 |
| Capex direction | Directional ("significantly increase vs prior year") + priorities | A guide-up toward new wafers is an S7 supply watch item |
| HBM demand commentary | "Demand exceeds capacity for next three years"; HBM revenue growth direction | The visibility anchor belongs to S3 |
| Shareholder return | Dividend policy; potential buybacks; US ADR plan | Capital-return read in core 3g; ADR per S10 |

**Forward IOMA (3e) for SK hynix:** a quantitative forward IOMA usually isn't computable (no next-Q OI/revenue guide). Build a *directional* forward read instead: rising price + flat cost + disciplined bit growth implies continued strong incremental margins; a "rate may slow" pricing signal implies decelerating (not negative) incremental margins. State it qualitatively rather than fabricating a number. **Trailing IOMA is computable and very informative** — run it on the reported quarter (YoY ΔOP ÷ YoY Δrevenue, FX-adjusted per S1). Memory IOMA is **regime-dependent, not a stable band**: very high when price is flowing through, deeply negative at trough — interpret level as "pricing flow-through," never as a durable margin step.

**"Beat" framing (3e qualitative read) for SK hynix:** with no guided range, the print is judged vs consensus (LSEG/FnGuide) and vs the read set by Samsung's just-prior print. The stock trades on the **HBM/pricing narrative and forward visibility** — a record print with a "rate may slow" comment can still sell off.

---

## S10. SK hynix-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Everything else that used to sit here has an owner (FX → S1; HBM customer concentration and Samsung HBM catch-up → S3/S8; Solidigm/eSSD integration → S2; node/yield execution → S4; net-cash swing, dividend vs capex call on cash, buybacks → core 3f/3g; Indiana timeline → S4).

- **Performance-share (PS) bonus & incentives** — the employee profit-sharing accrual runs at ~10% of operating profit (a multi-trillion-won pool in a peak year), plus special/incentive items. A real, OP-scaling cost — quantify its margin effect into core 3b.
- **US ADR listing** — index inclusion / liquidity / disclosure implications; track timing and structure.
- **US AI subsidiary ("AI Co.") and the Indiana fab** — capital deployment, capital-call terms, CHIPS/subsidy terms, advanced-packaging capacity.
- **HBF (High Bandwidth Flash)** — the SanDisk JV / OCP standardization for a memory layer between HBM and SSD; longer-dated NAND/AI-inference optionality — track milestones.
- **SK Group related-party items.**
- **China / export controls** — China revenue exposure and any export-rule changes touching shipments or Chinese-fab operations; quantify.
- **Q&A disclosures and refusals** — SK hynix's most market-moving framings (3-year visibility, "rate may slow," HBM4 qualification timing, LTA structure) often surface in Q&A; log both the disclosure and the dodge.

If none surface, write "no SK hynix-specific overlay items this quarter."

---

## S11. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a two-sentence close. No re-narration: each row carries a verdict, one line of evidence, and the section where the evidence lives. Framed as supply/demand & visibility, not a cycle-position call.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. HBM franchise & visibility — share held (~50%+)? 3-year "demand > capacity" intact/extending; 2027 HBM pricing up? HBM4/HBM4E on schedule? Samsung qualification threat? | | | S3 |
| 2. Supply/demand balance — deficit widening / holding / narrowing; N of 3 flip-signals armed; "structural, not temporary" reiterated?; leading-read implication for MU | | | S7 |
| 3. Pricing, mix & FX — FX contribution to the won headline; ASP move price or mix; high-value trio still driving; deceleration consumer-led or broad; "rate may slow" flagged? | | | S1 / S2 / S6 |
| 4. Supply posture — capex still bit-neutral near-term; M15X/Yongin/Indiana timelines intact; 1c-nm / 321L execution on track; trade ratio still tightening? | | | S4 |
| 5. Margins, IOMA & capital — OM and trailing IOMA (FX-adjusted, regime-dependent); PS-bonus drag; net-cash / capital-return posture; ADR / AI Co. / Indiana capital deployment | | | 3b / 3c / 3g / S10 |

**Close (two sentences):** whether this print *extended or compressed* forward visibility and *widened or narrowed* the deficit — the two lines that feed the dashboard — plus the China/peer cross-check verdict (S8) and what the early SK hynix read implies for Micron's later print. Flag any HBM share/program shift (especially Samsung → Nvidia), the FX contribution, and the company's own "rate may slow" language if present.
