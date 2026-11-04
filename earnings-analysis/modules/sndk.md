# SanDisk (SNDK) — Company-Specific Module

Read this module when analyzing SanDisk earnings. It is built on the **MU and SK hynix module templates** (same supply/demand DNA, same dashboard wiring, same scope discipline), adapted for a maker that is different in three structural ways: it is a **pure-play NAND** company (no DRAM, no HBM), it **does not wholly own its fabs** (the Kioxia "Flash Ventures" joint venture supplies its bits), and it has repriced via a **multiyear contractual backlog ("New Business Model" / NBM)** that is its forward-visibility engine. SanDisk reports in **USD under US GAAP** with **quantitative guidance** — so on reporting basis it is closest to the **MU module**, not the Korea names. It feeds the **NAND dimension** of Yi's DRAM/NAND supercycle dashboard — supply read, demand read, inventory/price read, and the **three NAND flip-signals** — complementing the DRAM-led makers (MU, SK hynix, Samsung) and cross-checking the NAND read.

**Scope discipline (inherited from the dashboard, stated once):** track the NAND supply/demand balance, forward visibility, and what would flip the call. Do *not* forecast a cycle top/inning or render a valuation verdict — valuation metrics are captured as data for `modules/valuation.md` and the buy/sell judgment is left to the reader (pure-NAND concentration and the "peak GM vs new normal" debate are valuation questions for the reader, not calls this module makes). Do not restate this caveat in every section.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per SN1") instead of restating it. For SanDisk the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Flash Ventures JV: scope/term, output share, shared capex, cost flow (yen, utilization), Kioxia reliance | **SN1** | reference only |
| NAND bits × ASP identity; price-vs-mix attribution | **SN2** | — |
| End-market table (Cloud / Client / Consumer) | **core 3d** (SN3 supplies the SanDisk reads on that table — no second table) | — |
| Enterprise SSD, **NBM backlog** (coverage, fixed/variable), HBF, customer set | **SN4** | — |
| Bit-supply plan, SanDisk capex + JV commitments, nodes, NAND industry discipline, utilization charges | **SN5** | — |
| Company DIO and channel/customer inventory | **SN6** (core 3f keeps only the inventory $ line, unread) | — |
| ASP momentum, 2nd-derivative, NBM insulation of ASP, datacenter-vs-client divergence, NAND spot | **SN7** | — |
| Flip-signal definitions and this quarter's armed/not-armed read; NAND-vs-DRAM divergence | **SN8 only** | SN4–SN7 do not carry "flip-signal source" bullets |
| Kioxia / YMTC / DRAM-makers' NAND cross-check | **SN9** | — |
| Guidance table, forward IOMA, GM-guide read, beat-and-raise quality | **core 3e**, annotated per SN10 (no separate module table) | — |
| Catch-all items | **core 3j**, with the SanDisk-specific prompts listed in SN11's preamble folded into the same list (the module has never had a separate catch-all section ID) | — |
| Bottom line | **SN11 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated FQ3'26 (calendar Q1'26, reported 2026-04-30) — re-verify every print

Keep every hard-coded number here and nowhere else; update this block when a new print is analyzed. Sections describe *what to look for*, not last quarter's values.

- Revenue $5.95B (+97% QoQ, +251% YoY); FQ2'26 $3.03B (+31% QoQ). The bulk of the recent surge is ASP/mix, not bits.
- Non-GAAP GM went 51% → 78% in two quarters (FQ3'26 78.4% vs 65–67% guided); FQ3'26 non-GAAP EPS $23.41 vs $12–14 guide — the guide has been the lagging indicator.
- FQ4'26 guide: revenue $7.75–8.25B; non-GAAP GM 79–81%; non-GAAP EPS $30–33 on ~158M diluted shares.
- Cloud/datacenter revenue +233% QoQ to $1.47B (FQ3'26); +64% QoQ the prior quarter (FQ2'26).
- NBM: five multiyear supply agreements, **~$42B minimum contractual revenue**, **>$11B financial guarantees**, covering **>1/3 of FY27 bits**; near-term mostly fixed pricing, longer-dated more variable.
- Flash Ventures JV with Kioxia (Yokkaichi, Kitakami) **extended through 2034** (Jan 2026). Kioxia guided NAND demand sharply higher (Feb'26).
- Nodes: BiCS8 218-layer → BiCS9; rising QLC mix; penta-level R&D.
- Capital: net-cash positive ahead of plan; **$6B buyback** authorized; **$1B investment in Nanya** for DRAM supply.
- Corporate: spun off from Western Digital Feb 2025 (WD kept HDD); Milpitas CA; CEO David Goeckeler, CFO Luis Visoso; SEC CIK 0002023554.
- HBF (High Bandwidth Flash): co-developed with SK hynix via OCP standardization.

---

## SanDisk Context

SanDisk is a **pure-play NAND flash and storage** company — NAND chips and SSD/flash solutions for data centers, client devices, and consumer/retail — with a short standalone history since the WD spin and a still-maturing standalone cost structure. With **no DRAM and no HBM** it is the cleanest large-cap read on the **NAND cycle**, which historically runs deeper-cyclical and lower-margin than DRAM but is recovering hard in this cycle on **AI-inference storage demand (enterprise SSD)**.

The defining structural fact: SanDisk **does not wholly own its fabs**. Its bits come through the Flash Ventures JV with Kioxia; capacity, capex and node decisions are shared, and JV economics flow through SanDisk's cost structure — the SanDisk analog to "isolate the memory read" at Samsung, and it must be understood before reading the numbers (SN1).

**Five thesis pillars** (each owned by one section): (1) the NAND cycle — the dashboard-relevant engine (SN8); (2) AI/enterprise SSD demand plus HBF optionality — the AI angle that substitutes for not having HBM (SN4); (3) the NBM backlog & repricing — SanDisk's forward-visibility engine and its claim to structurally lower cyclicality (SN4/SN7); (4) the Kioxia JV — shared fabs, shared capex, coordinated supply (SN1); (5) balance sheet & capital return — net cash, buyback, the Nanya stake (core 3f/3g).

**Five recurring analytical traps** — pre-empt every quarter; each is handled in the section named, not here:

1. The JV is not a wholly-owned fab — capex per bit looks lower, supply is jointly gated, Kioxia's health matters → **SN1**.
2. Pure-NAND concentration — no DRAM/HBM cushion; bears frame the peak GM as a cycle top → noted in **valuation.md**, no verdict.
3. The NBM fixed/variable structure cuts both ways — minimums dampen downside, variable portions still bite if NAND falls → **SN4** (structure) and **SN7** (ASP insulation).
4. Short standalone history & separation costs — limited clean comps vs the old WD flash segment; separation-related incentive/stranded costs → **SN11** 3j prompt.
5. GAAP vs non-GAAP — use **non-GAAP** for IOMA/margins (excludes SBC and separation-related short-term incentives); JV/underutilization and inventory write-downs and their reversals → **SN5**.

---

## SanDisk Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (SanDisk) | Owner |
|---|---|---|
| **Reporting basis & currency** | US GAAP, USD; SEC filer (10-K / 10-Q / 8-K). Reports GAAP and non-GAAP. Same basis as Micron — no FX-translation layer on revenue, though JV costs carry yen exposure. | SN1 (yen) |
| **Fiscal calendar** | FY ends ~late June/early July (inherited from WD). FQ1 (Jul–Sep) reports ~early Nov; FQ2 (Oct–Dec) ~late Jan; FQ3 (Jan–Mar) ~late Apr; FQ4 (Apr–Jun) ~late Jul/early Aug. Offset fiscal quarter (like Micron, but ending June vs Micron's late-Aug) — translate when cross-reading calendar-quarter peers. | SN9 |
| **Flash Ventures JV (Kioxia)** | Long-standing manufacturing JV at Yokkaichi & Kitakami (Japan); SanDisk and Kioxia share fab output, capex and node decisions; SanDisk procures wafers from the JV. Kioxia reports separately. | SN1 |
| **End-market cut** | Revenue by end market: **Cloud** (enterprise/datacenter SSD), **Client** (PC/OEM SSD), **Consumer** (retail SanDisk-brand cards, USB, memory). | 3d / SN3 |
| **NAND only (no DRAM/HBM)** | 3D NAND (BiCS generations; rising QLC mix) and SSD/flash solutions. | SN2 / SN5 |
| **NBM ("New Business Model")** | Multiyear supply agreements with minimum contractual revenue + financial guarantees and fixed/variable pricing — the LTA analog. | SN4 |
| **Guidance style** | Quantitative next-quarter ranges: revenue, non-GAAP gross margin %, non-GAAP EPS (with diluted share count). Like Micron — the core quantitative forward-IOMA tables apply. | SN10 |

---

## SN1. The Flash Ventures JV — How SanDisk's Supply & Costs Actually Work (the defining structural section)

Understand the JV before the P&L. SanDisk's bits, a large share of its capex, and a big part of its cost structure run through the Kioxia joint venture.

| JV dimension | This quarter / status | Read |
|---|---|---|
| JV scope & term | | Yokkaichi + Kitakami through 2034 — long-term supply secured, a visibility positive on the supply side |
| Output / wafer share | | SanDisk takes a share of JV wafer output; bit-supply growth is gated by *joint* capacity decisions, not unilateral |
| JV capex / funding commitments | | Capex is shared with Kioxia (and partly financed at the JV) — track committed JV funding alongside SanDisk capex |
| Accounting & cost flow | | JV entities are equity-method; SanDisk buys wafers from the JV at cost, so JV economics (utilization, yen-denominated costs, depreciation) flow into SanDisk COGS/GM |
| Kioxia as partner & cross-read | | Reliance on Kioxia is a stated risk factor; Kioxia reports separately on the same fabs (cross-read in SN9) |

**Reads (this section owns the JV mechanics):**
- **Supply is shared, hence disciplined.** Because capacity decisions are joint, SanDisk can't unilaterally flood bits — a structural discipline feature relative to wholly-owned peers. The flip side: it can't unilaterally chase upside either.
- **Capex per bit is structurally lower** (shared/financed at the JV), which flatters SanDisk's standalone capital intensity — but JV funding commitments are a real claim on cash. Read SanDisk capex *and* JV commitments together.
- **JV economics drive GM.** Utilization, yen costs, and node mix at the JV fabs flow into gross margin — so a GM move can be JV-cost-driven, not just price. Separate them before reading GM as pricing (SN7).

---

## SN2. NAND Revenue Identity — Bit Growth × ASP

Revenue ≈ **bits shipped × ASP per bit**. SanDisk discloses bit-shipment growth and ASP change (QoQ) — rebuild and sanity-check every quarter.

| Metric | This Q | QoQ | YoY | Read |
|---|---|---|---|---|
| NAND bit shipments | | | | Volume; JV-gated (SN1) |
| NAND ASP (blended $/bit) | | | | Price + mix (Cloud/eSSD vs Consumer) |
| Total revenue | | | | Reconcile to bits × ASP |

**Cross-check:** `Rev(t) ≈ Rev(t−1) × (1 + Δbits) × (1 + ΔASP)`. If the disclosed deltas don't reconcile, a mix or perimeter change is hiding in the blend — find it.

**Reads (this section owns price-vs-mix attribution):**
- **Separate price from mix.** SanDisk's blended ASP is heavily moved by the **Cloud/eSSD mix shift** (core 3d, read per SN3), not just NAND price. Attribute explicitly so mix never masquerades as pricing or vice versa.
- **Bits are JV-gated.** Bit growth below demand in a shortage is disciplined allocation; watch for the NBM locking bit allocation (SN4). Read bits against SN6.
- **Pure-NAND clarity.** With no DRAM/HBM blend, SanDisk's ASP is the cleanest read on the NAND price cycle — the NAND tell for the dashboard.

(ASP momentum and the rate-of-change read are SN7's, not restated here.)

---

## SN3. End-Market Read (on the core 3d table)

Core 3d renders the segment table for SanDisk with these columns: End market | Revenue $ | QoQ Δ% | YoY Δ% | % of total, with rows Cloud (enterprise/datacenter SSD), Client (PC/OEM SSD), Consumer (retail brand). SN3 does **not** render a second table; it adds the SanDisk-specific reads directly under 3d:

- **Cloud is the engine and the AI read.** Datacenter/enterprise-SSD growth is the AI-inference-storage demand signal — track its share of revenue rising. The mix shift to Cloud is the primary ASP/GM driver (the NAND analog to the DRAM names' datacenter mix); this is the number SN2 uses to size the mix component of ASP.
- **Client + Consumer are the conventional tell.** PC/OEM and retail are the non-AI NAND demand; soft units on high prices is the risk (the cost-pressure dynamic flagged across memory). Consumer (the SanDisk brand) is the legacy, lower-growth piece.

---

## SN4. The AI Angle & Forward Visibility — Enterprise SSD, the NBM Backlog, and HBF (the demand-visibility panel)

SanDisk has no HBM, so its AI exposure runs through enterprise SSD (now) and HBF (later), and its forward visibility runs through the NBM backlog — the analog to the peers' HBM-franchise + LTA section.

| Item | This quarter | What to watch |
|---|---|---|
| Enterprise SSD (the near-term AI driver) | | AI-inference storage demand; PCIe Gen5/Gen6 eSSD, high-capacity QLC. The bankable AI exposure today (Cloud line in 3d) |
| **NBM backlog (the visibility engine)** | | The LTA analog — contract count, $ minimum, guarantees, % of bits covered, and how far forward. The forward question each quarter: is coverage extending? |
| NBM pricing structure (fixed vs variable) | | Near-term mostly fixed; longer-dated more variable. Fixed = downside protection; **variable = the bear case** if NAND spot falls. Quantify the split |
| HBF (High Bandwidth Flash) | | NAND-based AI memory (a layer between HBM and SSD), co-developed with SK hynix via OCP. Longer-dated optionality — track standardization & first-product milestones; don't underwrite as a near-term driver |
| Customer set | | Hyperscalers, AI-infrastructure builders, semi-custom customers. Concentration is rising with the NBMs — a program shift is material |

**Read:** ">1/3 of FY27 bits under minimum-revenue contracts with financial guarantees" is unusually hard visibility for a NAND maker — the equivalent of "HBM sold out / 3-year demand" at the DRAM names. The de-risking claim rests on the fixed portion; the variable portion is where a NAND price reversal still bites — the split is both the bull and bear case. (How the fixed book insulates *reported ASP* is SN7's read.)

---

## SN5. Supply Posture — Capex, Nodes, JV Capacity (the NAND supply panel)

Supply and most capex run through the JV (SN1).

| Supply lever | This quarter / status | Read |
|---|---|---|
| Bit-supply growth (own + JV) | | Compare to NAND industry demand. JV-gated, hence disciplined |
| SanDisk capex + JV funding commitments | | Read both together (SN1). Mostly node migration + selective capacity, not aggressive greenfield — confirm management's framing each print |
| Node migration | | BiCS8 → BiCS9; rising QLC (and penta-level R&D). Raises bits/wafer (cost down) but bit-neutral to new capacity |
| NAND industry discipline | | NAND has more players than DRAM (Samsung, SK hynix/Solidigm, Micron, Kioxia, SanDisk, YMTC) — discipline is historically weaker, so the NAND supply flip is more likely to come from *another* maker (or YMTC) than from SanDisk itself; watch for any maker breaking ranks |
| Utilization / charges | | JV utilization drives cost; downturn: underutilization / write-downs depress GM; up-cycle: reversals are a GM tailwind. Quantify the non-cash GM effect |

---

## SN6. Inventory & Days (the inventory panel)

Core 3f carries the inventory $ balance without a read; SN6 owns the interpretation.

| Inventory metric | This Q | Prior-Year Q | Read |
|---|---|---|---|
| SanDisk inventory ($ and DIO) | | | Lean = tight. Building = pre-build (benign) *or* demand softening (flag) — never read without the SN7 pricing line: rising inventory + softening price is the bad combination. NBM bit commitments can shape inventory positioning |
| **Channel / customer inventory** (commentary) | | | The mechanical cycle-ender, NAND-specific: a buffer-build at customers is what historically ends a NAND upcycle. NAND channels (client/consumer) have historically built inventory quicker than datacenter — watch the conventional channels first |

---

## SN7. Pricing & ASP Momentum (the price panel)

| Pricing read | This quarter | Read |
|---|---|---|
| NAND ASP direction & magnitude (QoQ) | | Level, and — critically — the **rate of change vs last quarter** |
| NBM-fixed vs spot/contract exposure | | The fixed NBM portion insulates ASP from spot moves; the variable + non-NBM bits ride the market. Quantify how much of the book is insulated |
| Datacenter vs client/consumer divergence + external (NAND spot / contract indices) | | Client/consumer decelerating first while datacenter stays firm is benign mix, not a top; a broad or datacenter-led deceleration is the real signal. Cross-check vs NAND spot/contract indices and Kioxia (SN9) |

**Read (this section owns the 2nd-derivative and the NBM insulation):** rising ASP with a *decelerating* rate of increase is the first thing to bend before a pricing top — state whether client/consumer-led or broad. **NBM insulation is the differentiator:** unlike the pure spot/contract exposure of the others, SanDisk's fixed NBM bits are insulated from a spot reversal, so reported ASP can hold even as NAND spot softens (until variable/renewal portions reset). This both delays and concentrates the eventual signal — read it carefully, and watch the non-fixed book and renewal pricing rather than the blended print.

---

## SN8. Supply/Demand Balance & the Three Flip-Signals — NAND Dimension (dashboard synthesis)

The payoff section and the **only** place flip-signals are defined or scored. Translate the quarter into the dashboard's two questions — how tight is NAND and where is it heading; what would flip it.

| Flip-signal | What would arm it (NAND) | Evidence lives in | This quarter (armed? / evidence) |
|---|---|---|---|
| **Supply** | SanDisk/Kioxia JV bit-growth steps up; capex guide moves toward new wafers; another NAND maker breaks discipline; YMTC scales fast | SN5, SN9 | |
| **Demand** | Enterprise-SSD/AI demand softens; an NBM customer pushes out or renewal pricing weakens; client/consumer NAND demand falls hard on price | SN4, 3d | |
| **Inventory / price** | Channel inventory builds toward elevated weeks (conventional channels first); sequential NAND pricing turns negative in the **non-fixed** book, or NBM variable/renewal pricing resets down | SN6, SN7 | |

**Output:**
1. State the count plainly — "**N of 3 NAND flip-signals armed**" — and the single data point that most moved (or failed to move) the balance.
2. **The NAND balance in one line:** is NAND tightening, holding, or loosening, and how far ahead can SanDisk see (NBM coverage)? Capture SanDisk's framing on NAND supply/demand and whether NAND remains demand-ahead-of-supply into 2026+ — this line feeds the dashboard's NAND dimension.
3. **NAND vs DRAM divergence.** NAND can lag or lead DRAM; reconcile SanDisk's pure-NAND read against the NAND commentary from the DRAM-led makers and Kioxia (SN9) — divergence between the NAND and DRAM cycles is itself signal.

---

## SN9. China / YMTC & Peer Cross-Check (Kioxia / Micron / SK hynix / Samsung NAND)

The NAND-specific cross-check. Kioxia (the JV partner) is the most direct read; YMTC is the China NAND wildcard (the NAND analog to CXMT in DRAM).

| Dimension | What to watch in SanDisk's print |
|---|---|
| Kioxia (JV partner) | Same fabs, reports separately — a near-direct read on SanDisk's supply/cost backdrop. Reconcile SanDisk's NAND pricing/demand framing with Kioxia's; divergence on a shared production base is notable |
| YMTC (China NAND) | Rising layer counts and domestic demand. Any commentary on Chinese NAND supply as a headwind in client/consumer/mainstream (feeds the SN8 supply signal) |
| MU / SK hynix (Solidigm) / Samsung NAND | Their NAND segments report on different calendars (translate per the fiscal-calendar definition). Reconcile SanDisk's pure-NAND read against them and feed the consolidated NAND view into the dashboard |

**Output:** a short "Kioxia / NAND peer cross-check" note with a corroborates / conflicts verdict; flag inconsistencies in the NAND narrative and the YMTC supply risk.

---

## SN10. Guidance Annotations for Core 3e (no separate table)

SanDisk guides **next quarter only**, quantitatively, as ranges (like Micron). Populate the core 3e next-quarter table with these rows and derive the implied lines; do not build a second guidance table in the module output.

| Row in 3e | SanDisk's form | Derivation / note |
|---|---|---|
| Revenue | "$X.X–$X.X billion" | Headline |
| Non-GAAP gross margin | % range (excludes SBC + separation incentives) | **The NAND-pricing tell.** × revenue = implied gross profit |
| Non-GAAP opex | $ or qualitative | Gross profit − opex = implied non-GAAP OI (feeds forward IOMA) |
| Non-GAAP EPS | "$X–$X" + diluted share count | Share count feeds the core 3g forward share-count block |
| Capex / JV funding (periodic) | $ figure + JV commitments | Read with SN1/SN5; a guide-up toward new wafers is an SN8 supply watch item |

**Forward IOMA (3e) for SanDisk:** compute from the derived OI above (same method as MU). NAND IOMA is **regime-dependent and even more violent than DRAM** — interpret level as "NAND pricing/mix flow-through," not a durable margin band, and attribute price vs mix per SN2. **The NBM dampens the swing:** because a large share of forward bits carries minimum-revenue/fixed pricing, forward earnings are *partly* contracted — note how much of the guide rests on fixed NBM revenue vs market pricing.

**Beat-and-raise quality (3e qualitative read) for SanDisk:** recent prints have massively exceeded guidance as NAND repriced, so the **guide itself has been the lagging indicator**. Weight the GM% guide and the NBM coverage/structure over the headline beat: revenue beat + GM guide-down (NAND pricing rolling) reads bearish; extended NBM + rising GM guide reads bullish.

---

## SN11. Bottom Line (replaces core Step 4 — written once, in Step 4's slot) — with SanDisk-specific 3j prompts

**SanDisk-specific prompts for the core 3j sweep** (fold into the single 3j list — no separate module catch-all section; everything else has an owner: JV terms → SN1; NBM → SN4; HBF → SN4; YMTC → SN9; buyback / net cash / Nanya stake → core 3g):

- **Separation-from-WD items** — separation-related incentive/stranded costs (some excluded from non-GAAP GM), comp caveats vs the old WD flash segment, any residual transition agreements.
- **Customer concentration** — the NBM counterparties; a program shift or renewal-term change.
- **Yen / JV funding** — yen moves on JV cost (quantify into core 3b) and any change in JV funding commitments or financing.
- **Q&A disclosures and refusals** — NBM structure detail, fixed/variable mix, HBF milestones, JV capacity plans often surface in Q&A; log both the disclosure and the dodge.

If none surface, write "no SanDisk-specific overlay items this quarter."

**Verdict table** — a five-row table plus a two-sentence close. No re-narration: each row carries a verdict, one line of evidence, and the section where the evidence lives. Framed as NAND supply/demand & visibility, not a cycle-position call.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. JV-grounded supply/cost read — GM move price/mix or JV cost/utilization; JV bit growth disciplined; term and funding commitments intact | | | SN1 / SN5 |
| 2. NAND supply/demand balance — tightening / holding / loosening; N of 3 NAND flip-signals armed; NAND still demand-ahead-of-supply? | | | SN8 |
| 3. AI exposure & visibility — enterprise-SSD/datacenter trajectory; NBM coverage (count, $, % of FY27 bits, duration) extending?; fixed-vs-variable mix; any HBF milestone | | | SN4 / 3d |
| 4. Pricing, mix & NBM insulation — ASP move price or Cloud-mix; how much of the book is insulated vs riding spot; deceleration client/consumer-led or broad | | | SN2 / SN3 / SN7 |
| 5. Margins, IOMA & capital — non-GAAP GM, next-Q GM guide direction, trailing and forward IOMA (regime-dependent, NBM-dampened); buyback / net-cash posture; Nanya stake | | | 3b / 3c / 3e / 3g |

**Close (two sentences):** whether this print *extended or compressed* forward visibility (NBM coverage) and *tightened or loosened* NAND — the two lines that feed the dashboard's NAND dimension — plus the Kioxia / NAND-peer cross-check verdict (SN9) including the YMTC wildcard. Flag any NBM perimeter/definition change, fixed-vs-variable shift, or JV-cost distortion of GM if one occurred, so the reader models SanDisk as a JV-supplied, partly-contracted NAND maker rather than a wholly-owned fab.
