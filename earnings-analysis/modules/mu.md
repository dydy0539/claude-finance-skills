# Micron Technology (MU) — Company-Specific Module

Read this module when analyzing Micron earnings. It extends the core skill with the memory revenue identity (bits × ASP), the four-business-unit read, the HBM franchise tracker, and — most importantly — it operationalizes the **supply/demand & visibility framework** from Yi's DRAM/NAND supercycle dashboard: every MU print is a primary-source refresh of the dashboard's supply read, demand read, inventory/price read, and **three flip-signals**, plus the CXMT / SK hynix / Samsung cross-reads.

**Scope discipline (inherited from the dashboard, stated once):** this module tracks the supply/demand balance, forward visibility, and what would flip the undersupply call. It does *not* forecast a cycle top, time the peak, or render a valuation verdict — valuation metrics are captured as data for `modules/valuation.md` and the buy/sell judgment is left to the reader. Do not restate this caveat in every section.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per M4") instead of restating it. For MU the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| DRAM/NAND revenue, bits, ASP; price-vs-mix attribution | **M1** | reference only |
| BU revenue/GM/OM table | **core 3d** (M2 supplies the MU reads on that table — no second table) | — |
| HBM revenue, LTA coverage, qualification, customers, content/accelerator | **M3** | — |
| Bit-supply guide, capex split, fab timelines, nodes, trade ratio, underutilization/LCM charges | **M4** | — |
| Micron DIO, strategic pre-build, channel/customer DOI | **M5** (core 3f keeps only the inventory $ line, unread) | — |
| ASP momentum, 2nd-derivative, consumer-vs-server divergence, spot/DXI | **M6** | — |
| Flip-signal definitions and this quarter's armed/not-armed read | **M7 only** | M3–M6 do not carry "flip-signal source" bullets |
| CXMT and Korea cross-read | **M8** | — |
| Guidance table, forward IOMA, GM-guide read | **core 3e**, annotated per M9 (no separate module table) | — |
| Catch-all items | **core 3j**, with M10's four MU-specific prompts folded into the same list | — |
| Bottom line | **M11 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated FQ2'26 (reported 2026-03-18) — re-verify every print

Keep every hard-coded number here and nowhere else; update this block when a new print is analyzed. Sections describe *what to look for*, not last quarter's values.

- Revenue $23.86B. BUs: CMBU $7.7B (32% of rev, +47% QoQ, GM 74%); CDBU $5.7B (24%, +139% QoQ, GM 74%); MCBU $7.7B (32%, GM 79%); AEBU $2.7B (record).
- FQ3'26 guide: revenue $33.5B ± $0.75B; non-GAAP GM ~81%; non-GAAP EPS $19.15 ± $0.40. FY26 capex ~$13.5B.
- HBM: entire CY2026 HBM supply under price-and-volume LTAs; HBM3E 12-hi shipping; HBM4 qualifying for Nvidia Vera Rubin. Industry HBM ~40%+ of DRAM revenue in 2026.
- Nodes: DRAM 1γ (EUV) ramping FY26; NAND G9 to majority of bits by mid-CY26; QLC mix at record.
- Fabs: Idaho ID1 ~2027; New York ~FY28; Hiroshima HBM/leading-edge ~H2 2028.
- Customer/channel inventory: ~2–4 weeks industry (vs 13–17 a year earlier).
- CXMT: priced within ~5–10% of leaders in 1Q26; ~350 kwspm by end-'26 (vs Micron ~385K); ~17% of global DRAM by '27; DDR5 mix >30%; HBM 1% → ~12% of global HBM wafer supply by '28 at ~25% HBM3 8-hi yields.
- Management flagged a meaningful **FY27 R&D step-up**; **Crucial consumer exit** effective Dec 2025.

---

## Micron Context

Micron is one of three scale memory makers (with SK hynix and Samsung) and the only US-based one. It designs and manufactures DRAM (~75–80% of revenue) and NAND (~20–25%) — capital-intensive, fab-owning, and historically the most violently cyclical model in semis. The market trades MU on **where memory pricing is in the supply/demand cycle**, and increasingly on the **HBM franchise** as the AI-memory bull case.

Since FY26 Micron reports four **market-segment business units**: Cloud Memory (CMBU), Core Data Center (CDBU), Mobile and Client (MCBU), Automotive and Embedded (AEBU). CMBU + CDBU is the AI/datacenter engine (definitions in the table below).

**Five thesis pillars** (each owned by one section): (1) memory supply/demand balance — the cycle is the thesis (M7); (2) HBM franchise and forward visibility (M3); (3) pricing power & mix (M1/M6); (4) operating leverage — memory OM swings from deeply negative at trough to 60%+ at peak, so IOMA is hyper-cyclical (core 3c/3e); (5) supply discipline and the China watch (M4/M8).

**Four recurring analytical traps** — pre-empt every quarter; each is handled in the section named, not here:

1. Blended ASP conflates price and mix → decompose in **M1**.
2. Inverted P/E: trailing P/E looks cheapest at the peak and is meaningless at the trough → note in **valuation.md V5**, no verdict.
3. Bit-shipment growth ≠ end demand (pull-forward/destock) → cross-check against **M5**.
4. GAAP vs non-GAAP: use non-GAAP for IOMA and margins; underutilization / LCM write-downs and their reversals → quantified in **M4**.

---

## Micron Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Micron) | Owner |
|---|---|---|
| **Fiscal calendar** | FY ends the Thursday near end-Aug/early-Sep. FQ1 ends late Nov (reports mid-Dec), FQ2 late Feb (reports mid/late Mar), FQ3 late May (reports late Jun), FQ4 late Aug (reports late Sep). MU's fiscal quarter runs ~1 month ahead of the calendar quarter; SK hynix and Samsung report calendar quarters and print *before* MU — translate explicitly when cross-reading (MU FQ3 ≈ calendar Q2). | M8 |
| **Four business units (FY26+)** | CMBU (HBM, high-capacity cloud DIMMs); CDBU (server DRAM, data-center SSDs); MCBU (phone, PC/client); AEBU (auto, industrial, consumer). Revenue + GM + OM disclosed per BU. Replaced CNBU/MBU/EBU/SBU from FQ4'25 — prior-year BU comps may need restatement. | 3d / M2 |
| **DRAM vs NAND** | Two technologies, each disclosed as revenue + bit-shipment growth + ASP change (QoQ, sometimes YoY). The technology cut and the BU cut are orthogonal — bit/ASP deltas come on the technology cut, mix comes through the BU cut. | M1 |
| **Bits & ASP** | Bits = memory volume shipped; ASP = average price per bit; revenue ≈ bits × ASP, per technology. | M1 |
| **HBM** | Stacked DRAM (HBM3E 8-hi/12-hi, HBM4) sold to AI accelerator makers; lives in CMBU. Micron discloses HBM revenue trajectory and LTA coverage. | M3 |
| **Trade ratio** | Wafer area consumed per HBM bit vs commodity DRAM (~3:1). | M4 |
| **Process nodes** | DRAM 1α / 1β / 1γ; NAND G8 / G9, QLC mix. | M4 |
| **Non-GAAP** | Strips SBC, acquisition/restructuring items, and certain inventory/charge items. Use non-GAAP for IOMA and margins. | 3b / M4 |

---

## M1. The Memory Revenue Identity — Bits × ASP (DRAM & NAND)

Revenue ≈ bits shipped × ASP per bit, run separately for DRAM and NAND. Micron discloses the sequential deltas directly — rebuild and sanity-check revenue every quarter.

| Technology | Revenue $ | Bits QoQ | ASP QoQ | Bits YoY | ASP YoY (if given) | % of total rev |
|---|---|---|---|---|---|---|
| DRAM | | | | | | |
| NAND | | | | | | |
| Total | | | | | | 100% |

**Cross-check:** `Rev(t) ≈ Rev(t−1) × (1 + Δbits) × (1 + ΔASP)` per technology. If the disclosed deltas don't reconcile to reported revenue, a mix or perimeter change is hiding in the blend — find it (Crucial exit, per 3j, is the standing candidate).

**Reads (this section owns price-vs-mix attribution):**
- **Separate price from mix.** A large "ASP up" is part genuine price, part migration toward HBM / high-capacity DIMM / server DRAM. Quantify the mix component from the BU shift (core 3d table, read per M2) and HBM (M3); attribute explicitly so mix never masquerades as pricing or vice versa.
- **Bits vs demand.** Bit growth that outruns end-demand signals pull-forward — read against M5. Bit growth *below* Micron's own capacity growth in a shortage is deliberate allocation, not weakness.
- **DRAM vs NAND divergence.** The two cycle on different clocks; in an AI-led cycle DRAM leads and a NAND lag is not a DRAM read.

(ASP momentum and the rate-of-change read are M6's, not restated here.)

---

## M2. Business-Unit Read (on the core 3d table)

Core 3d renders the segment table for MU with these columns: BU | Revenue $ | QoQ Δ% | YoY Δ% | % of total | GM | OM, with rows CMBU, CDBU, MCBU, AEBU and a fifth row **AI/datacenter engine (CMBU + CDBU)**. M2 does **not** render a second table; it adds the MU-specific reads directly under 3d:

- **Datacenter share of revenue (CMBU + CDBU), quarter over quarter.** Rising datacenter mix is what lifts blended ASP and GM — structurally margin-accretive (the opposite of AVGO, where AI mix dilutes GM). This is the number M1 uses to size the mix component of ASP.
- **BU gross-margin convergence.** All BUs converging to datacenter-like GM is the pricing-cycle signature — in a shortage even consumer-facing MCBU prints it. In a downturn it inverts hardest in MCBU/AEBU first.
- **MCBU/AEBU as the conventional-demand tell.** Soft units offset by rising content per phone / PC / car is the normal pattern; content growth stalling is the flag.

---

## M3. HBM Franchise & Forward Visibility (the demand panel)

| Item | This quarter | What to watch |
|---|---|---|
| HBM revenue (QoQ / YoY) | | Trajectory over level; check against Micron's stated HBM TAM and share ambition (target ≈ its DRAM share) |
| HBM as % of DRAM revenue | | Track Micron's ratio rising toward the industry ratio |
| **LTA / forward coverage** | | **The visibility metric.** How far into CY2027 is coverage now, and is 2027 HBM pricing up? |
| Product / qualification status | | HBM3E 12-hi volume; HBM4 qualification and ramp for Nvidia Vera Rubin and others; slips or yield issues |
| Customer set & concentration | | Nvidia + hyperscaler ASIC programs + AMD; a single program shift is material |
| Content per accelerator | | HBM GB/accelerator rising each generation (H100 80GB → B200 ~180–192GB → GB300 288GB → Rubin 288GB) — a demand multiplier independent of unit growth |
| HBM vs core-DRAM margin framing | | HBM historically carries a premium, but in an extreme shortage commodity DDR5 can close the gap; the framing affects the wafer-allocation incentive (M4) |

**Read:** buyers locking multi-year price-and-volume is itself a tightness signal, and it gives a commodity maker unusually long revenue visibility. The forward question every quarter is the LTA row. Industry server DRAM + HBM heading past half the DRAM end-market by end-2027 is the durable demand-quality story; the company-level expression is the datacenter share in 3d/M2.

---

## M4. Supply Posture — Bits, Capex, Fabs, Nodes, Trade Ratio (the supply panel)

The frame: capex is going to node migration, HBM assembly/test, and construction — not greenfield commodity wafer starts — so usable supply can't loosen until new fabs arrive in 2027–28.

| Supply lever | This quarter / status | Read |
|---|---|---|
| FY bit-supply growth guide (DRAM & NAND) | | Compare against industry bit-demand growth (~+20–35% DRAM); supply < demand = deficit persists |
| Capex (FY guide) and its split | | WFE vs HBM assembly/test vs construction. Capex is bit-neutral near-term unless the WFE/new-wafer-start share rises — confirm management's framing each print |
| Greenfield fab timing | | Idaho, New York, Hiroshima (dates in Reference Anchors). None adds material bits this cycle; confirm timelines and any CHIPS Act / subsidy milestones |
| Node migration & yields | | 1γ DRAM ramp, G9/QLC NAND mix, HBM4 stacking yields. Raises bits/wafer (cost down) but adds no new capacity; slips are supply- and margin-negative |
| **HBM trade ratio** | | ~3:1 wafer conversion, HBM ~70% of incremental DRAM output industry-wide: every HBM ramp removes a multiple in commodity bits — the squeeze engine. Even leaders lose bits to 12-hi stacking, so effective supply is tighter than wafer counts imply |
| Underutilization / LCM charges | | Downturn: idle-capacity charges and lower-of-cost-or-market write-downs depress GM. Up-cycle: reversals are a GM tailwind. Quantify the non-cash GM effect |

---

## M5. Inventory & Days — DIO and Channel/Customer (the inventory panel)

Core 3f carries the inventory $ balance without a read; M5 owns the interpretation.

| Metric | This Q | Prior-Year Q | Read |
|---|---|---|---|
| Micron DIO (days) | | | Below target = tight, shipping to demand. Building = pre-build for the HBM ramp (benign) *or* demand softening (flag) — never read without the M6 pricing line: rising inventory + softening price is the bad combination |
| Strategic / HBM pre-build | | | Distinguish deliberate DRAM held for HBM conversion from demand-driven build |
| **Channel / customer DOI** (commentary) | | | The mechanical cycle-ender: every memory downturn starts when customers stop reordering because they hold buffer. Lean = bullish |

---

## M6. Pricing & ASP Momentum — the 2nd-Derivative (the price panel)

| Pricing read | This quarter | Read |
|---|---|---|
| DRAM ASP direction and magnitude | | Level, and — critically — the **rate of change vs last quarter** |
| NAND ASP direction | | On its own clock |
| Consumer vs server/HBM divergence | | Consumer (PC/phone) decelerating first while server/HBM stays firm is benign mix; a broad or server-led deceleration is the real signal |
| External cross-check (spot / DXI / contract) | | Micron sells mostly on contract; spot/DXI lead. A spot rollover while contract still rises is an early warning worth more than one quarter's contract print |

**Read (this section owns the 2nd-derivative):** rising ASP with a *decelerating* rate of increase is the first thing to bend before a pricing top. State whether any deceleration is consumer-led or broad.

---

## M7. Supply/Demand Balance & the Three Flip-Signals (dashboard synthesis)

The payoff section and the **only** place flip-signals are defined or scored. Translate the quarter into the dashboard's two questions — how big is the deficit and where is it heading; what would flip it.

| Flip-signal | What would arm it | Evidence lives in | This quarter (armed? / evidence) |
|---|---|---|---|
| **Supply** | Bit-supply guide steps up; a greenfield fab pulls forward; capex split shifts toward WFE/new wafer starts; China scales fast; trade ratio improves enough to release commodity bits | M4, M8 | |
| **Demand** | HBM 2027 LTA pricing/volume softens; a hyperscaler cuts capex; a Nvidia/ASIC program pushes out | M3 | |
| **Inventory / price** | Customer inventory builds toward >8–10 weeks; sequential contract pricing turns negative in server/HBM, not just consumer | M5, M6 | |

**Output:**
1. State the count plainly — "**N of 3 flip-signals armed**" — and the single data point that most moved (or failed to move) the balance.
2. **The balance in one line:** is the bit deficit widening, holding, or narrowing, and how far ahead can Micron see? Capture verbatim Micron's supply-vs-demand framing and whether it reiterated "tight supply/demand persists beyond CY2026" — this line is the dashboard refresh.

---

## M8. China / CXMT & Korea Cross-Check

Keep a running view of whether the China supply narrative and the Korea names' disclosures are consistent with Micron's (current CXMT data in Reference Anchors).

| Dimension | What to watch in Micron's print |
|---|---|
| CXMT pricing | Any commentary on Chinese pricing pressure in commodity/consumer DRAM (DDR4, mainstream DDR5). Current read: CXMT is *not* undercutting this cycle |
| CXMT capacity | Whether Micron flags accelerating Chinese supply as a commodity-bit headwind (feeds the M7 supply signal) |
| CXMT HBM pivot | Low near-term threat; track as a 2027+ risk |
| SK hynix / Samsung | Both print before MU's fiscal quarter — use their bit-growth / ASP / HBM commentary as the leading read, then reconcile: does Micron's framing corroborate or conflict? Divergences are signal |

**Output:** a short "China / Korea cross-check" note with a corroborates / conflicts verdict; flag any inconsistency in the three-maker narrative.

---

## M9. Guidance Annotations for Core 3e (no separate table)

Micron guides **next quarter only**, as ranges — no formal FY revenue guide. Populate the core 3e next-quarter table with these rows and derive the implied lines; do not build a second guidance table in the module output.

| Row in 3e | Micron's form | Derivation / note |
|---|---|---|
| Revenue | "$X ± $Y" | Headline |
| Non-GAAP gross margin | "approximately X%" | **The pricing-cycle tell.** × revenue = implied gross profit |
| Non-GAAP opex | $ range | Gross profit − opex = implied non-GAAP OI (feeds forward IOMA); watch the FY27 R&D step-up trajectory here |
| Non-GAAP EPS | "$X ± $Y" | |
| Non-GAAP tax rate | % (often qualitative) | Bridges OI → EPS |
| Capex (FY, periodic) | FY $ | Split read belongs to M4 |

**Forward IOMA (3e) for MU:** compute from the derived OI above. Memory IOMA is **regime-dependent, not a stable band**: in a rising-price quarter it can be very high (incremental price drops almost fully to OI); in a falling-price quarter it goes deeply negative. Interpret a high forward IOMA as "pricing flowing through," never as a durable margin step, and attribute price vs mix per M1.

**Beat-and-raise quality (3e qualitative read) for MU:** the stock trades on the **next-quarter GM% guide** and the supply/demand narrative, not the revenue beat. Revenue beat + GM guide-down reads bearish; in-line print + GM guide-up + extended HBM visibility reads bullish.

---

## M10. MU-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Everything else that used to sit here has an owner (LTA/customers → M3; capex split, WFE, nodes, yields, underutilization → M4; CXMT → M8; R&D step-up → 3e; capital return → core 3g).

- **China revenue exposure & export controls** — control changes touching shipments to Chinese customers, retaliatory or procurement actions; quantify exposure.
- **Crucial consumer exit (Dec 2025)** — stranded-cost, revenue-perimeter, and channel effects in MCBU/AEBU comps; a perimeter change that silently distorts YoY and the M1 reconciliation.
- **CHIPS Act / subsidies & construction** — grant disbursements, ITC benefits, construction-cost commentary at Idaho, New York, Hiroshima (timeline reads stay in M4).
- **Q&A disclosures and refusals** — Micron's most market-moving framings (visibility horizon, HBM share targets, pricing durability "beyond CY2026") often surface in Q&A; log both the disclosure and the dodge.

If none surface, write "no MU-specific overlay items this quarter."

---

## M11. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a two-sentence close. No re-narration: each row carries a verdict, one line of evidence, and the section where the evidence lives.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Supply/demand balance — deficit widening / holding / narrowing; N of 3 flip-signals armed; "tight beyond CY2026" reiterated? | | | M7 |
| 2. HBM visibility — LTA coverage extended into 2027? 2027 pricing up? HBM3E 12-hi / HBM4 on track? | | | M3 |
| 3. Pricing & mix — ASP move price or mix; datacenter share still rising; deceleration consumer-only or broad? | | | M1 / 3d / M6 |
| 4. Supply posture — capex still bit-neutral; fab timelines intact; nodes/yields on track; trade ratio still tightening? | | | M4 |
| 5. Margins & IOMA — non-GAAP GM, next-Q GM guide direction, trailing and forward IOMA with attribution | | | 3b / 3c / 3e |

**Close (two sentences):** whether this print *extended or compressed* forward visibility and *widened or narrowed* the deficit — the two lines that feed the dashboard — plus the China/Korea cross-check verdict (M8). Flag any HBM perimeter/definition change, LTA-pricing shift, or Crucial-exit distortion if one occurred.
