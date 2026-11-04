# TSMC (2330.TT / TSM ADR) — Company-Specific Module

Read this module when analyzing TSMC earnings. **Purpose inversion vs. every other company module:** TSMC is Taiwan-listed and therefore **context-only under Yi's standing TW-exclusion rule — never an investable output.** The product of a TSMC print analysis is not a TSMC verdict; it is the **industry supply/demand signal set**. TSMC aggregates the ordered demand of essentially every fabless AI roadmap (Nvidia, AMD, every major ASIC program, Apple) and *is* the leading-edge logic supply curve — so its utilization, pricing, capex and guidance revisions are the closest thing that exists to a quarterly census of AI-silicon supply/demand. Every TSMC print is a primary-source refresh of the **binding-constraint map** and a set of directional read-throughs into the investable coverage (WFE, advanced packaging materials, PCB/CCL/glass cloth, optics, power, memory).

**Scope discipline (stated once):** (1) extract the supply/demand balance and its direction; (2) grade every forward number against the prior quarter's guide, the initial January guide, and the prior-year actual (the guidance revision ladder — the module's core deliverable); (3) map the deltas into the investable universe. Do **not** render a TSMC buy/sell, call a cycle top, or drift into TSMC stock commentary. `valuation.md` still runs per core routing, but label its TSMC output **"sector-multiple context only."** Do not restate this caveat in every section.

**Evidence tagging (applies to every cell in every TS table):** tag each datum **DISC** (company-disclosed), **BRKR** (press / sell-side / third-party — labeled per core Source Discipline), **EST** (derived estimate), or **N-D** (not disclosed / unverified).

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per TS3") instead of restating it. For TSMC the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Current-state balance scorecard; sold-out horizon; prepayments; constraint migration; the "balance in one line" | **TS1** | reference only |
| Guidance revision ladder (capex, FY growth, next-Q vs seasonality, long-term frames); conservatism pattern; beat-and-raise quality | **TS2** | — |
| GM bridge: **FX rule (0.4pp per 1% NTD)**, dilution path (N2 + overseas), utilization/pricing residual, blended $/wafer | **TS3** | TS2/TS8 cite the rule, never restate it |
| Demand census: HPC/platform mix, node mix, **AI-accelerator definition check**, customer breadth | **TS4** | — |
| Supply census: capex run-rate/H2 skew, capex split, conversions, N2/A16, CoWoS/SoIC, Arizona, wafer capacity | **TS5** | — |
| Industry read-through matrix — incl. the **memory demand flip-signal feed** (`mu.md` / `skhynix.md` / `samsung.md`) and the HBM4 base-die cross-feed, described here only | **TS6** | TS4/TS7 point here |
| Verbatim language-delta tracker (tension, sold-out, AI durability, end-demand caveat) | **TS7** (FY-growth / capex / GM-floor wording rungs live in TS2) | — |
| Guidance annotations for core 3e: derived forward IOMA, constant-FX restatement, trailing IOMA, tax quirks, consensus axes | **core 3e**, annotated per TS8 (no separate module table) | — |
| Catch-all items | **core 3j**, with TS9's TSMC-specific prompts folded into the same list | — |
| Bottom line (signal synthesis, not a verdict) | **TS10 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (seeded baseline, comps, unverified items) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated 2026-07-16 (seeded pre-2Q26 print; 1Q26 printed 2026-04-16) — re-verify every print

Keep every hard-coded number here and nowhere else; update this block (and the TS2 ladder rungs) after each print. The block always states its as-of date and remains subordinate to runtime verification against the actual prior-quarter and January documents — do not rely on memory or on this seed without verification.

- **4Q25 (printed 1/15/26):** rev $33.73B USD (+25.5% YoY, +1.9% QoQ), GM 62.3%, OpM 54.0%; N3 28 / N5 35 / N7 14, ≤7nm 77%; HPC 55% of Q4 rev; FY25 HPC 58% of rev, +48% YoY [DISC]. FY25 revenue ≈ $122.4B, ≈ +36% USD [EST, derived vs ~$90.1B]. Initial FY26 frame: capex $52–56B; growth "close to 30%" USD; long-term GM floor raised to "56% or higher" sustainable (from "53% and higher") [DISC/BRKR — verify verbatim]. FY25 initial guide had been ~mid-20s% (the conservatism pattern, TS2). N5→N3 conversions flagged since 4Q25 [DISC].
- **1Q26 (printed 4/16/26):** rev $35.9B (+40.6% YoY, +6.4% QoQ USD), beat guide; GM 66.2% (vs 63–65% guided), OpM 58.1%; capex $11.1B; HPC 61% (+20% QoQ); N5 36 / N3 25 / N7 13, ≤7nm 74%; N2 HVM since Q4'25 "with good yield". FY26 revisions: capex "towards the **high end** of $52–56B" — constraint on going higher was explicitly tool availability and pull-in speed (capex *supply-limited*); growth "**above 30%**" USD. Q2'26 guide: $39.0–40.2B (+10% QoQ, +32% YoY mid), GM 65.5–67.5%, OpM 56.5–58.5%, FX 31.7, Q2 tax ~20%, FY tax 17–18%. GM dilution guide (N2 + overseas) 2–3pp early-stage → 3–4pp later-stage. Language: "Supply is very tight. Demand continues to increase." + pulling in tools from ASML/AMAT/Lam; "very mindful of the impact of rising component prices, especially in consumer and price-sensitive end"; "broader customer base" [all DISC]. C.C. Wei "nervous about the durability of AI demand" re: $50B+ capex [1/15/26, BRKR paraphrase].
- **Comps for the 2Q26 print:** Q2'25 rev $30.07B, GM 58.6%, OpM 49.6% → OI ≈ $14.9B [DISC].
- **Seasonality anchors [EST]:** Q3 QoQ USD +12.9% ('24), +10.1% ('25) → Q3 norm ~+10–13%.
- **Capex split (disclosed annually):** ~70–80% advanced process / 10–20% specialty / ~10–20% advanced packaging, test & mask; FY26 packaging share flagged at 10–20% [BRKR].
- **Arizona cadence [DISC 4Q25]:** Fab1 HVM since Q4'24; Fab2 tool-in 2026, HVM H2'27; Fab3 construction; Fab4 permitting; AZ packaging fab; land for an independent gigafab cluster. Press talk of five additional AZ fabs under a US–Taiwan framework [BRKR].
- **Long-term frames:** AI accelerator revenue "mid-40s% CAGR 2024–2028," set Jan'25 [DISC]; Jan'26 update **not verified — check the 4Q25 transcript** [N-D until verified].
- **Force-majeure precedent:** Jan'25 quake, ~NT$5.3B net loss, guided to low end [DISC].
- **Customer concentration:** Apple historically ~25%, Nvidia rising.
- **Unverified / runtime items:** FY25 capex exact actual (≈$40–42B [EST] → FY26 guided step-up ~+30–40% YoY); 2026 wafer price hikes +5–20% (press-sourced [BRKR, Economic Daily News], never company-confirmed); exact long-term GM floor verbatim.

---

## TSMC Context

TSMC is the world's dominant foundry (~2/3 of total foundry revenue; ~90%+ of leading-edge logic at N5-and-below) and the sole manufacturer of every merchant AI accelerator that matters. It reports **first in each earnings season** (cadence in the definitions table), before ASML, the Korea memory names, the US semis, and the hyperscalers — so its print sets the tape and the reference frame every subsequent print is graded against.

Structural position in the signal chain: **demand authority** (its FY revenue-growth guide and AI-revenue framing = the aggregated order book of the fabless universe, ~2 quarters ahead of chip shipments), **supply authority** (its capex budget and capacity plan = the leading-edge supply curve; its "sold out" horizon = the allocation state of the whole AI supply chain), **pricing authority** (as the monopoly bottleneck, its pricing posture reveals where rent is accruing), and **timing authority** (first to print). The cross-feed sequence each quarter: TSMC → ASML (~1 week later; capex read confirmation) → Samsung/SK hynix (late month; memory + HBM4 base-die cross-check) → hyperscaler capex (late month; demand-side confirmation) → Nvidia (offset quarter; the final demand read).

**Eight recurring analytical traps** — pre-empt every quarter; each is handled in the section named, not here:

1. Monthly revenue pre-disclosure makes the revenue "beat" old news → weight GM/OpM, capex, guidance and commentary instead (**TS8**).
2. NTD reporting vs. USD guidance at a stated FX assumption → decompose FX before reading utilization/pricing (**TS3**).
3. GM bridge conflation (FX, utilization, cost, N2/N3 ramp dilution, overseas-fab dilution, pricing/mix) → decompose in **TS3**; flat GM at worsening dilution is *hidden tightening*.
4. Geography split is customer-HQ, not end demand → apply the standing caveat (definitions table).
5. "AI accelerator" definition drift → confirm the perimeter before comparing framings (**TS4**).
6. Capex is cash-basis and lumpy → judge run-rate vs. annual budget, never annualize a quarter (**TS5**).
7. Guidance conservatism pattern → the revision cadence, not the initial level, is the signal (**TS2**).
8. Long-term statements are floors/frames, not forecasts → track the language delta (**TS2d** / **TS7**).

---

## TSMC Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Item | Definition / mechanics | Owner |
|---|---|---|
| **Reporting basis** | Consolidated **TIFRS in NTD**; ADR (TSM) = 5 common shares; calendar quarters. Guides in **USD** at a stated FX assumption — capture the assumption and restate vs. prior quarter. | TS3 / TS8 |
| **Print cadence** | ~2nd/3rd Thursday of Jan / Apr / Jul / Oct; the **January call sets the year** (initial FY capex budget + FY revenue-growth frame + long-term frame updates); Apr/Jul/Oct calls revise. Monthly revenue published ~10th of each month. | TS2 |
| **Revenue by node** | % of wafer revenue: N2 / N3 / N5 / N7 / 16-20 / 28 / 40+; "advanced" = ≤7nm. N2 line appears as the ramp scales. | TS4 |
| **Revenue by platform** | HPC / Smartphone / IoT / Automotive / DCE / Others. | TS4 |
| **Revenue by geography** | By **customer headquarters** (North America ~70%+), not ship-to and not end-market — better than transshipment-distorted ship-to data, but still not end demand. | (standing caveat) |
| **Wafer shipments & capacity** | Quarterly 12"-equivalent shipments and capacity, in the management report (not the press release). Rev ÷ shipments = blended $/wafer. | TS3 / TS5 |
| **Guidance set** | Next-Q: revenue (USD range), GM %, OpM %, FX assumption. FY: capex budget ($ range) + revenue growth (USD %). Long-term frames: AI CAGR, GM floor. No EPS or OI dollar guide. | TS2 / TS8 |
| **Capex split** | Disclosed annually: advanced process / specialty / advanced packaging, test & mask (shares in Reference Anchors). | TS5 |
| **AI accelerator revenue** | AI GPU + AI ASIC + HBM controller/base die; **excludes** networking and edge/on-device AI. Has been rebased before. | TS4 |
| **Customer prepayments** | "Temporary receipts from customers" (liability, quarterly financial statements) — capacity-reservation deposits. | TS1 |
| **Tax quirks** | Q2 accrues undistributed-retained-earnings tax. | TS8 |

---

## TS1. Supply/Demand Balance Scorecard — the current-state read

The first deliverable: where the leading-edge supply/demand balance sits **right now**, and which direction this print moved it. Fill from the release, management report, and transcript.

| Balance indicator | This quarter (evidence + tag) | Prior quarter | Tightening ↔ loosening read |
|---|---|---|---|
| **Utilization (leading edge)** | | | Extract from the GM bridge residual (TS3) + "high/full utilization" language. Rising at flat pricing = demand-led tightness |
| **"Sold out" horizon by node** | | | The single clearest allocation-state disclosure. Horizon extending = tightening; hedged/shortened = loosening |
| **Allocation / pull-in language** | | | Escalation vs. softening of the standing tension phrase (tracked verbatim in TS7) is the tension dial |
| **Pricing posture** | | | "Selling our value" language (press-reported hikes are BRKR only, per Reference Anchors); blended $/wafer (TS3) is the quantitative proxy |
| **CoWoS / SoIC / advanced packaging gap** | | | Capacity-multiple language ("doubling," "still can't meet demand"). Packaging is frequently the binding constraint even when wafers are available — flag which side binds |
| **N2 ramp status** | | | Ramp pace + customer tape-out breadth = next-leg supply and demand simultaneously |
| **Customer prepayments (temporary receipts)** | | | QoQ change in the liability line. Re-acceleration = customers paying to reserve capacity (tight); rundown = loosening |
| **Own inventory (DOI) + customer inventory commentary** | | | Fabless-customer inventory rebuild vs. drain language; own DOI direction |
| **Mature-node utilization** | | | The cycle-breadth check — leading-edge tight + mature soft = narrow AI cycle; mature recovering = broadening |

**Reads (this section owns the balance line and constraint migration):**
- **State the balance in one line** — "demand > supply at leading edge, gap [widening / holding / narrowing], binding constraint at [wafers / CoWoS / packaging substrate / …]" — the line that feeds the binding-constraint map.
- **Constraint migration check.** Did the binding constraint *move* this quarter (wafers → CoWoS → substrate/materials → …)? Durable rent accrues to the node that cannot add capacity fast — the migration, not the headline, is the edge.
- **Prepayments are the honest signal.** Language can be managed; customers wiring reservation deposits is revealed preference. Weight it accordingly.

---

## TS2. Guidance Revision Ladder — vs. prior guide, initial guide, and last year (the core deliverable)

Build the full ladder for every forward number. Three comparisons per metric, always: **(a) vs. the prior quarter's guide, (b) vs. the initial January guide, (c) vs. the prior-year actual.** Seeded rungs are in Reference Anchors; pull the prior-quarter and January documents at runtime to verify before filling.

### (a) FY capex ladder — the single most-watched WFE signal in semis

| FY capex | Initial (Jan call) | Q1 call revision | Q2 call revision | Q3 call revision | Final actual | vs. FY-1 actual |
|---|---|---|---|---|---|---|
| Current FY | | | | | | |

**Grade the delta:** raised range / pushed to high end / held / trimmed — and **why**: demand-driven vs. supply-chain-limited. A capex guide capped by tool availability and pull-in speed is itself a maximal-tightness disclosure and a direct WFE pricing-power read (routed in TS6).

### (b) FY revenue growth ladder — the demand census

| FY revenue growth (USD) | Initial (Jan) | Q1 revision | Q2 revision | Q3 revision | Final actual |
|---|---|---|---|---|---|
| Current FY | | | | | |

**Guidance conservatism pattern (this section owns it):** TSMC initial-guides conservatively and revises up through AI-cycle years (the FY25 and FY26 sequences in Reference Anchors) — the foundry analog of the Japanese guidance-sandbagging principle, milder. **Beat-and-raise quality (core 3e applied):** compare the raise magnitude to the cumulative beat vs. original guidance — a raise ≥ the beat = genuine demand acceleration; a raise < half the beat = conservative reset — but weight the sandbagging pattern before reading conservatism as demand softness.

### (c) Next-quarter guide vs. seasonality

Grade the new Q guide against the historical same-quarter QoQ norm (anchors in Reference Anchors), not just consensus. A guide **above** seasonal norm during a supply-constrained period implies capacity additions landing (supply-side news as much as demand-side); **below** norm with "sold out" language intact implies supply-gated revenue, not demand softness — say which.

### (d) Long-term frames ladder

| Frame | Prior setting (per Reference Anchors) | This print (verbatim) | Read |
|---|---|---|---|
| Long-term GM floor | | | A raised floor = structural pricing-power disclosure; the market reprices the whole foundry-exposed chain off it |
| AI accelerator revenue CAGR | | | Definition check first (TS4); watch for rebase and for horizon extension (2028 → 2029/30) |
| GM dilution from N2 + overseas | | | Widening dilution guide at flat total-GM guide = underlying utilization/pricing *improving* (mechanics in TS3) |

**Reads:**
- **Direction × magnitude × reason.** For each rung: raised / held / trimmed, by how much, and management's stated driver (quote it, per core scorecard rules). "Raised because demand" ≠ "raised because tools finally arrived" — opposite supply/demand meanings.
- **The ladder is the industry's forward P&L** — routed row by row in TS6.

---

## TS3. GM Bridge — extracting utilization and pricing from the margin line

GM is the only line where supply/demand tension prints quantitatively. Decompose every quarter:

**ΔGM (QoQ) = FX + utilization + cost improvement + node-ramp dilution (N3/N2) + overseas-fab dilution + pricing/mix + one-offs**

Method (this section owns the FX rule and the dilution mechanics): (1) restate reported GM at the **guided** FX assumption — company rule-of-thumb **1% NTD appreciation ≈ −0.4pp GM** [DISC, company-stated sensitivity] — to isolate FX; the 2025 NTD surge episode is the cautionary case; (2) subtract the disclosed dilution guidance (N2 + overseas, early-stage → later-stage path per Reference Anchors); (3) attribute management-cited cost/utilization items; (4) the **residual is pricing + utilization** — the supply/demand tension metric. Cross-check with blended $/wafer (revenue ÷ 12"-equiv shipments) and shipments-vs-capacity growth from the management report.

**Reads:** GM beating the guide high-end at *worsening* dilution = utilization + pricing running hotter than modeled = tightening. GM missing on FX alone = noise; strip and say so. Rising $/wafer beyond mix explanation = pricing-power print-through (materials-chain routing in TS6).

---

## TS4. Demand Census — platform, node, AI framing

| Demand indicator | This quarter | Prior quarter (per Reference Anchors) | Read |
|---|---|---|---|
| HPC platform (% of rev, QoQ, YoY) | | | **The AI demand aggregate** — HPC % and QoQ is the census |
| AI accelerator revenue framing | | | **Definition check first** — confirm the perimeter (definitions table) is unchanged before comparing growth/CAGR framings across calls; then the growth/CAGR language delta |
| N3 / N5 / N2 mix | | | Leading-edge intensity; N3 share trajectory = accelerator + flagship-mobile pull; N3+N5 = leading-edge demand intensity |
| Smartphone platform | | | Apple seasonality — separate before reading "demand" |
| End-demand risk language | | | Component (memory) price inflation flagged as an end-demand risk in consumer / price-sensitive segments — the **memory-inflation feedback loop** (memory-module feed in TS6) |
| Customer breadth | | | "Broader customer base" language; ASIC programs ramping = census widening beyond Nvidia — corroborate against `avgo.md` / `mrvl.md` |

---

## TS5. Supply Census — capex composition, capacity, packaging, overseas

| Supply indicator | This quarter | Baseline (per Reference Anchors) | Read (coverage routing is TS6's) |
|---|---|---|---|
| Quarterly capex run-rate vs. budget | | | Cash-basis and lumpy (tool payments, shell phasing, supplier prepayments) — judge run-rate vs. the annual budget; the typical H2 skew is itself a WFE revenue-timing signal |
| Capex split (advanced / specialty / packaging) | | | Packaging share ↑ = a packaging-chain signal distinct from front-end WFE |
| N5→N3 conversions vs. greenfield | | | Conversion-heavy = litho/tool-mod intensive, shell-light — different vendor mix than greenfield |
| N2 capacity (Hsinchu/Kaohsiung) + A16 roadmap | | | EUV intensity ↑; new-node materials and step intensity |
| CoWoS / SoIC capacity adds | | | The packaging bottleneck dial (state in TS1); SoIC scaling = hybrid-bonding read |
| Arizona cadence | | | Overseas dilution path (TS3); US-buildout materials/logistics chains; geopolitical-premium narrative |
| Wafer capacity growth (12"-equiv) | | | Vs. shipment growth = utilization direction (TS3) |

---

## TS6. Industry Read-Through Matrix — the payoff

Translate the print into directional reads on the investable universe. One row per transmission channel; state the mechanism, the direction this quarter, and confidence. **TW names (UMC, ASE, Unimicron, etc.) appear only as chain context, never as outputs.** This section is the single home for every cross-module feed.

| TSMC signal | Transmission mechanism | Coverage read-through (direction this print) |
|---|---|---|
| FY capex ladder (TS2a) + H2 skew (TS5) | Tool orders ~2–3Q ahead of capex cash | **WFE:** TEL (8035.T), SCREEN (7735.T), Kokusai (6525.T), ASMI (ASMI.AS), SUSS (SMHN.DE), ACMR. TSMC naming ASML/AMAT/Lam pull-ins = order-book confirmation; a capex guide *limited by tool availability* = WFE pricing power |
| Packaging capex share + CoWoS/SoIC language (TS5) | Bonding/assembly tools + substrate materials scale with packaging capacity, not wafer capacity | **BESI (BESI.AS)** (TCB → hybrid bonding), **Ajinomoto (2802.T)** ABF, substrate-chain materials; glass-substrate roadmap check (SKC/Absolics 011790.KS, LPKF LPK.DE) vs. the glass-bifurcation thesis |
| AI accelerator unit/revenue trajectory (TS4) | Accelerator units → AI server builds → board-level BOM | **PCB/CCL/glass cloth:** Nittobo (3110.T) T-glass/low-Dk pull, Shengyi (600183.SH), WUS (002463.SZ), Victory Giant (300476.SZ); **power ladder:** VICR, MPWR, SEMCO (009150.KS); **optics attach:** Innolight (300308.SZ), Eoptolink (300502.SZ), COHR, LITE, IQE (IQE.L) |
| Silicon photonics / COUPE commentary | TSMC's CPO engine platform gates NPO→CPO timing | CPO supply-chain timing check (Rubin Ultra VR300 NPO validation watch; laser/InP chain COHR, LITE, IQE) |
| N2 ramp + node-migration pace (TS5) | New-node materials & steps intensity | ALD/epitaxy gate (ASMI, Kokusai; Piotech context), CMP slurry (FUSO 4368.T), Auros (322310.KQ) adjacencies |
| HBM4 base-die commentary | TSMC fabs the HBM4 logic base die for SK hynix | **Cross-feed to `skhynix.md`** — base-die capacity/timing corroborates the HBM4 ramp; any constraint here is an HBM supply gate |
| Component-price / end-demand caveat (TS4) | TSMC seeing memory inflation bite consumer end demand | **Memory demand flip-signal input for `mu.md` (M7) / `skhynix.md` (S7) / `samsung.md` (SE7)** — the breadth-of-cycle check. Broadening of the caveat beyond consumer = the demand flip-signal arming from the foundry side |
| Pricing residual / blended $/wafer (TS3) | Foundry pricing power funds the materials chain's price umbrella | CCL, glass cloth, substrates — confirm the umbrella is intact or compressing |
| Wafer shipments & capacity (TS5) | Raw-wafer consumption | Shin-Etsu (4063.T), SUMCO (3436.T) volume read |
| Mature-node & smartphone commentary (TS1 / TS4) | Cycle breadth beyond AI | MLCC tier (Murata 6981.T etc.) demand corroboration; China mature-fab dynamics context for AMEC/Naura (their capex driver is domestic, but breadth matters) |

**Reads:** for each row state **tightening / neutral / loosening** and whether it *confirms, upgrades, or contradicts* the standing thesis on the named coverage. Contradictions are the valuable output — flag them for follow-up rather than smoothing them over.

---

## TS7. Language-Delta Tracker

Diff the standing phrases verbatim, call over call (last settings in Reference Anchors). The delta, not the phrase, is the signal. FY-growth, capex and GM-floor wording rungs live in TS2 — not repeated here.

| Standing phrase | Last setting (date) | This print | Delta read |
|---|---|---|---|
| Supply/demand tension ("supply is very tight" + tool pull-ins) | | | Escalation/softening = the tension dial (feeds TS1) |
| "Sold out through …" horizon (per node) | | | Horizon extension = tightening (feeds TS1) |
| AI durability / bubble language | | | Caution language *coexisting with* a capex raise = credible conviction; caution language *with* a trim = the actual warning |
| End-demand / component-price caveat | | | Track the wording; the memory read-through is TS6's |

---

## TS8. Guidance Annotations for Core 3e (no separate table)

TSMC guides **revenue (USD range), GM %, OpM %, FX assumption** — no EPS, no OI dollars. Populate the core 3e table with those rows plus the FY capex budget and FY revenue-growth rows (ladder reads in TS2); do not build a second guidance table.

- **Forward IOMA is computable (derived):** guided OI = guided revenue midpoint × guided OpM midpoint; prior-year same-Q OI from the USD prints (comps in Reference Anchors). Label derived. Run pessimistic/optimistic on the range ends per core 3e.
- **Run the guide at constant FX:** if the FX assumption moved vs. prior quarter, restate the GM guide at the prior assumption (rule in TS3) before calling margin direction.
- **Trailing IOMA:** compute on USD-translated figures; in this regime TSMC's IOMA runs very high (pricing + utilization flow-through) — interpret as tension flow-through, not a durable margin claim.
- **Tax quirks (this section owns them):** Q2 accrues undistributed-retained-earnings tax (rates in Reference Anchors) — adjust net-line QoQ comparisons.
- **Consensus cross-check (this section owns the pre-disclosure rule):** monthly revenue pre-discloses the top line, so consensus is tight on revenue and the "surprise" axes are GM, capex, and the FY ladder — grade those, not the revenue delta.

---

## TS9. TSMC-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Everything else that used to sit here has an owner (FX GM effect → TS3; Arizona cadence → TS5; HBM4 base die and memory feed → TS6).

- **FX translation read-throughs** — the NTD path vs. the guided assumption as it bears on JP/KR component makers (the GM effect itself is TS3's).
- **US expansion politics** — tariffs/Section 232, the US–Taiwan trade framework, CHIPS terms, additional-Arizona-fab reports [BRKR]; any disclosed cost or dilution quantification.
- **Force majeure** — earthquakes/typhoons/power (precedent in Reference Anchors); scrapped-wafer disclosures are a *supply-tightening* event for the quarter.
- **Competitive foundry remarks** — Intel 18A / Samsung SF2 commentary; N2 pricing premium and tape-out breadth (customer count vs. N3 at the same stage).
- **Customer concentration** — top-customer share (baseline in Reference Anchors); any single-customer disclosure shifts.
- **Advanced packaging externalization** — language on outsourcing CoWoS-adjacent steps to OSATs = the constraint spilling over the fence (context-only for TW OSATs, but it times the materials chain).
- **China / export controls** — Nanjing mature-node status, China customer-HQ revenue share, entity-list developments.
- **Dividend** — "sustainable and steadily increasing" cash dividend language [DISC]; a policy change at this capex level would be a capital-intensity signal.

If none surface: "no TSMC-specific overlay items this quarter."

---

## TS10. Bottom Line — signal synthesis, not a verdict (replaces core Step 4 — written once, in Step 4's slot)

A four-row signal table plus the mandatory scope line. No re-narration.

| Signal | This print's read | Evidence (one line) | Ref |
|---|---|---|---|
| 1. The balance — demand vs. supply at the leading edge; direction of the gap; **which node of the chain binds now** (wafers / CoWoS / substrate / tools); did the constraint migrate? | | | TS1 |
| 2. The ladder — capex and FY growth: raised / held / trimmed vs. prior guide, vs. January, vs. last year; magnitude; stated reason (demand-led vs. supply-limited) | | | TS2 |
| 3. Top 3 read-throughs — the highest-conviction directional reads into the investable coverage, each with mechanism + direction + confidence tag | | | TS6 |
| 4. Language deltas — the one or two verbatim shifts worth logging | | | TS7 / TS2d |

**Scope line (mandatory, verbatim):** "TSMC is context-only under the TW-exclusion rule — no investment view on TSMC/TW names is expressed; reads route to the coverage universe above."
