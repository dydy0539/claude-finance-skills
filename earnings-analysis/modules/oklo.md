# Oklo (OKLO) — Company-Specific Module

**Designation: pre-revenue mode.** Read this module when analyzing Oklo earnings, together with `modules/prerev.md` (the pre-revenue template, D-0 to D-13), which owns the report structure, the core bypass map and all generic mechanics. This module carries only Oklo's ladders, definitions, counterparties, gates, claims, peers and seeds, each mapped to the D-section it feeds. Every OK-section is written **inside** its D-section, never as a second overlay.

**Do not load `ai-buildout.md` or `cloud.md`.** Oklo plans to sell power to data centers; it does not build or rent compute. `telecom.md` does not apply either.

**Documents — read before Step 0.** Oklo's results press release is a call notice: the Q3 2026 release carried no financial tables and no business commentary. Two consequences:

- **The must-have results document is the Form 10-Q** (Form 10-K for Q4), filed the same morning as the release. It carries the financial statements, the MD&A business update, guidance and the liquidity note. Save it as `OKLO_Q<n>_<YYYY>_10Q_SEC.<ext>` from SEC EDGAR (CIK 0001849056). Run core Step 0e on the 10-Q. If the 10-Q is not filed, stop under the core stop rule; the release alone does not satisfy the must-have.
- **The transcript is the second must-have**, acquired per core Step 0a (MarketScreener first). Management gives the dated targets, project-cost comments and customer color on the call, not in the release.
- Optional: an investor presentation, if one is posted on the IR site. Fact sheets on the IR site are marketing documents, not results documents; read them only as dated claims.

**Q4 timing.** The FY2025 10-K and call came on Mar 17, 2026, later than most calendar-year filers. Expect the Q4 print in mid-to-late March.

**Thesis pillars** (proposed by Claude on installation, Nov 27, 2026 — Yi to prune):

| Pillar | What has to go right | OK section | Feeds |
|---|---|---|---|
| 1. First powerhouse to startup | Aurora at Idaho National Laboratory passes the remaining DOE gates, is built, fuelled and started inside the stated window | OK1 | D-2, D-3, D-8 |
| 2. From a DOE pilot to an NRC-licensed fleet | A licensing path exists for commercial units (Ohio first) that does not restart from zero | OK2 | D-6 |
| 3. Fuel | Fuel for each planned unit is secured, enriched and fabricated in time — fuel is the industry's binding constraint | OK3 | D-5, D-8 |
| 4. Power customers and grid access | Reservations become binding power purchase agreements, and sites get interconnection | OK4 | D-4 |
| 5. Isotopes | The isotope business reaches first contracted deliveries — the nearest revenue | OK5 | D-4, D-2 |
| 6. Capital program and funding | Cash covers the build program; dilution is bought with verifiable progress | OK6 | D-7, D-8, D-9 |

Proposed complements, pending Yi's pruning: OK7 claim ledger and cross-examination (D-10), with a peer stage table and counterparty checks against Meta, Centrus and the DOE / NRC record.

---

## Reference Anchors — seeded Nov 27, 2026 from Q3 2026 (quarter to Sep 30, 2026; 10-Q and call Nov 6, 2026) — RE-VERIFY every figure on the first full run

Source tags: **[10-Q]** Q3 2026 Form 10-Q, read on seeding through an automated extract of the SEC filing — re-check against the filed document; **[Call-3P]** earnings call via third-party summaries (no verbatim transcript was read) — replace with the MarketScreener transcript; **[PR-3P]** an Oklo or counterparty press release read through a third-party reprint; **[Gov]** DOE or NRC publication; **[Trade-3P]** trade press (ANS Nuclear News, World Nuclear News, NEI Magazine); **(derived)** computed here. $M unless stated.

**Financials — Q3 2026** [10-Q]
- Revenue 1.861 (Q3-25: 0), "primarily from ARMEC and CEI" [Call-3P]; cost of sales 1.089. Nine months: revenue 3.071.
- R&D 41.645 (Q3-25: 14.945); G&A 41.574 (Q3-25: 21.364). Drivers given in the 10-Q: payroll and benefits, SBC, ≈155 more average R&D employees and ≈85 more G&A employees, professional services.
- **Gain on sale of land 11.430 inside operating loss.** Operating loss 71.017 (Q3-25: 36.309); ex-gain ≈82.4 (derived). Nine months: 195.183 (9M-25: 82.198).
- Interest and dividend income, net 27.885 (Q3-25: 7.118); nine months 72.4. Net loss 41.746, $(0.22) per share (Q3-25: 29.722, $(0.20)). SBC 19.819 (Q3-25: 9.120); nine months 49.124.
- Nine-month cash flow: operating (110.941); PP&E (280.874); acquisitions net of cash (25.736); marketable securities bought 1,495.0 and matured 530.0; ATM proceeds, net 2,254.3. No debt.
- Liquidity (cash + marketable debt securities) **3,130.8** = cash 1,550.1 + current securities 951.8 + noncurrent securities 629.0. Restricted cash 81.9 (excluded), of which a 58.0 letter of credit "related to a purchase of enriched uranium" was released Oct 13, 2026.
- Path: ≈1,412.5 (Dec-25: cash 788.4 + securities 624.1 [Call-3P]) → 2,536.9 (Mar-26 [10-Q Q1]) → ≈3,000 (Jun-26 [Call-3P]) → 3,130.8 (Sep-26). Q3 PP&E ≈154 (derived: nine-month 280.9 less H1 126.9 [Call-3P]). Q3 ATM proceeds of 401.8 came with a liquidity rise of only about 130 — reconcile it on the first run from the Q2 and Q3 cash-flow statements (PP&E, operating use, and any move into restricted cash such as the 58.0 letter of credit).
- Balance-sheet items to track: PP&E net 256.1; construction in progress and deposits 249.3 (construction deposits in current assets 55.4); **prepaid enriched uranium 68.7**; right-of-first-refusal liability 25.0; equity securities 15.0 (Level 1); accumulated deficit 364.1.
- **Guidance FY26** (unchanged in Q3): cash used in operations 120–150 (raised in Aug from 80–100); PP&E purchases 400–500 (raised in Aug from 350–450). Implied Q4-26 (derived): operations 9–39; PP&E 119–219.
- **Liquidity statement** [10-Q]: resources "will be sufficient to fund our operations for the one-year period following the issuance date". No going-concern language found. No runway in quarters or years was given.
- One operating and reportable segment. Management presents three business units — power, fuel, isotopes — with no P&L by unit.

**Equity** [10-Q]
- Class A shares 195,161,750 at Sep 30, 2026; 195,289,593 at Nov 4, 2026. Options 5.46M; unvested RSUs 3.70M; unvested restricted stock from the business combination 0.32M. No warrants or convertibles found.
- ATM in 2026: H1 23,088,406 shares for 1,851.9 (≈$80.2 average, derived); Q3 9,519,950 shares for 401.8 (≈$42.2 average, derived). Remaining ATM capacity: not stated.
- Rule 10b5-1 plans: trusts of CEO Jacob DeWitte and COO Caroline DeWitte to sell up to 2.5M shares (1.25M each), from Jan 12, 2027 through Dec 31, 2027; CFO Craig Bealmear, option exercise and sell-to-cover of 233,714 shares from Feb 1, 2027.
- Emerging-growth-company status ends Dec 31, 2026.

**Aurora powerhouse at INL (named "Aurora-INL" through Q2 2026; "Aurora-ID" in Q3 2026 call coverage — confirm the name in the 10-Q and keep one ledger row)**
- 75 MWe, liquid-metal-cooled, metal-fuelled fast reactor; design range 15–75 MWe [10-Q / Trade-3P]. Kiewit is lead constructor; Siemens Energy holds a binding contract for the power conversion system [PR-3P, 2025].
- DOE Reactor Pilot Program steps [10-Q]: selected Aug 2025 · non-nuclear construction approval Sep 2025 · Other Transaction Agreement Feb 2026 · Nuclear Safety Design Agreement (NSDA) Feb 2026 · Preliminary Documented Safety Analysis (PDSA) Jun 2026. Remaining: Documented Safety Analysis (DSA), readiness review, startup authorization. The 10-Q calls NSDA and PDSA "two of five steps"; trade press calls PDSA "the third of five" — fix the count on the first run.
- Construction [Call-3P / Trade-3P]: reactor-area excavation complete; safety-related rebar under way; structural concrete and steel in place (Nov 11, 2026). Next 12 months: install major reactor components.
- **Schedule — the stated target has moved twice:** "late 2027 or early 2028" for commercial operations (Jul 2025, at the Kiewit selection [Trade-3P]) → "2028" (Q4-25 through Q2-26 [Call-3P]) → "**deploy its first powerhouse in 2028–2029**" (Q3-26 [10-Q]). Attribution: time for equipment calibration, testing, integration and commissioning, informed by Groves-1 [Call-3P]. DSA expected "closer to construction completion", likely 2028 [Call-3P].
- Project cost: not disclosed. In August the CFO said full project-cost guidance was not yet given while estimates were narrowed with Kiewit [Call-3P]; a third-party translation of the Q2 Q&A reports an update promised by year-end 2026 — verify the wording.
- Revenue route [Call-3P]: power sales, irradiation services and isotope production; some power sales can occur under DOE authorization, with the national laboratories as the first power customer; a later transition to an NRC permit is intended, with no timeline.
- NRC [10-Q / Gov]: principal design criteria topical report approved Apr 2026; NRC staff observed the DOE PDSA review; NRC final rule on using information from DOE-authorized reactors published Oct 26, 2026, effective Nov 25, 2026. 10-Q: it is uncertain "when, if at all" NRC approvals will be obtained.
- History: a 1.5 MWe Aurora combined license application (submitted 2020) was denied without prejudice by the NRC in Jan 2022. In 2025 management planned a new NRC application for Q4 2025 [Trade-3P]; the INL unit then moved to the DOE pathway.

**Ohio Clean Energy Campus (Pike County)**
- Prepayment Agreement with Meta, Jan 5, 2026 [10-Q]: framework for Meta to prepay for power and fund deployment of a campus of up to 1.2 GW. Funds held in escrow; on Nov 2, 2026 an initial amount was released and **paid directly to Centrus** as a credit toward fuel orders [10-Q]. Amount not disclosed in the extract read.
- Binding status [Call-3P]: CEO — the agreement is "not binding to build the reactor"; CFO — it has binding elements, including capital Meta provided to reserve capacity.
- First phase "as early as 2030" [PR-3P]; initial phase ≈150 MW around 2030 [Call-3P, Q4-25]; full 1.2 GW by 2034 [Trade-3P]. Over 200 acres bought. PJM interconnection under way, about 24 months [Call-3P]. **NRC application for Ohio: none found** — verify.
- PJM withdrew a separate early-stage Virginia interconnection request; FERC dismissed Oklo's complaint. Management: no effect on Ohio [10-Q / Call-3P].

**Fuel**
- 5 metric tons of HALEU recovered from EBR-II fuel secured for the first core [10-Q]; the CFO said in August that fuel suffices for 75 MW full-power operation [Call-3P]. Aurora Fuel Fabrication Facility (A3F) at INL: equipment being installed; first full fuel assembly targeted 2027 [Call-3P].
- Plutonium: fast-spectrum criticality experiment with Los Alamos, Dec 2025; selected May 2026 for advanced negotiations under the DOE Surplus Plutonium Utilization Program [10-Q].
- Centrus: HALEU supply agreement Sep 30, 2026, "subject to certain conditions" [10-Q]; multiple definitive multi-year contracts announced Nov 12, 2026 — enough HALEU for "up to five Aurora powerhouses for multiple years", deliveries from the American Centrifuge Plant in Piketon, Ohio from 2029, with Oklo prepaying to support new enrichment capacity [PR-3P]. Prices and volumes not disclosed.
- Recycling: Advanced Fuel Center, Tennessee — roadmap of up to $1.68B and 800+ jobs [10-Q]; NRC license application in preparation [Call-3P]; recycling pilot commissioning targeted 2027; DOE selection of ≈$6.8M for recycled metal fuel work with INL [Call-3P]; non-binding MOU with Standard Nuclear for offtake of recycled fuel materials (Jun 2026); TVA explored for recycling and power sales [10-Q]. newcleo: up to $2B via an affiliated vehicle for US fuel projects, "specific projects and investment amounts" left to definitive agreements; Blykalla considering co-investment (Oct 2025 [PR-3P]).

**Isotopes**
- Atomic Alchemy acquired 2025 (purchase price 28.4 [10-Q]).
- Groves Isotope Test Reactor ("Groves-1"), Lockhart, Texas — pool-type, water-cooled, low-power: DOE startup authorization Jul 23, 2026; first criticality Aug 5, 2026 [10-Q / Gov]. The target had been criticality by Jul 4, 2026 [Trade-3P]. DOE later cleared it as an operating platform for research, testing and training [Trade-3P]. Cost ≈65 plus ≈10 of commercially sourced fuel [Call-3P].
- Groves-2 Forge: selected Oct 2026 for the DOE Nuclear Energy Launch Pad; lutetium-177 first; site being finalized; fuel secured; construction start targeted within 12 months [10-Q / Call-3P].
- Idaho Radiochemistry Laboratory holds an NRC materials license [10-Q]. Commercial isotope reactor design (VIPR): light-water, pool-type, ≈15 MWth each, commercially available LEU (IR fact sheet).
- First contracted isotope delivery targeted 2027; discussions with pharmaceutical and other customers [Call-3P]. A third-party translation of the Q2 Q&A puts first, R&D-scale isotope revenue in early 2027, likely from an Idaho laboratory — verify.

**Power customers and supply chain** [10-Q unless tagged]
- Switch: 12 GW Master Power Agreement, Dec 2024, non-binding, through 2044; individual binding PPAs "as project milestones are reached" [PR-3P]. Management then cited an order book of "approximately 14 GW" [Trade-3P, Dec 2024] — not refreshed in the Q3-26 material read.
- Non-binding LOIs: Equinix, Diamondback Energy, Prometheus Hyperscale. Eielson Air Force Base: Notice of Intent to Award for at least 5 MWe.
- Right of first refusal: 25.0 received Mar 2024 from an unnamed unrelated party for a **36-month** right of first refusal on certain powerhouse output plus a 20-year PPA framework at discounted pricing; carried as a liability. The window runs to about Mar 2027 (derived).
- U.S. Forged Rings (Oct 2026): ultra-heavy forgings, capacity for 27 Aurora module-equivalents reserved 2030–2035, initial deliveries 2030, conditional on the supplier completing and qualifying its planned facility.
- Acquisitions: ARMEC, Oak Ridge (Jun 4, 2026; 20.5 plus earnout up to 5.0); Creative Engineers Inc. (CEI) (Jun 15, 2026; 12.9).
- Earlier collaborations, not re-checked on seeding: Liberty Energy (integrated power; an early investor), Vertiv (data-center power and cooling design) [Trade-3P, Jul 2025].

**2027 targets as stated on the Q3-26 call** [Call-3P]: first full A3F fuel assembly; recycling pilot commissioning; major Aurora component installation; Groves-2 construction start; first contracted isotope delivery. "Initial services revenue" from fuel fabrication and recycling within about two years.

**People:** CEO and co-founder Jacob DeWitte; COO and co-founder Caroline DeWitte; CFO Craig Bealmear. Energy Secretary Chris Wright sat on Oklo's board before taking office [Trade-3P].

---

## OK0. Definitions and Disclosure Traps (owned here)

| Term or trap | Required treatment |
|---|---|
| **The release is not the results document** | Financials, guidance and the business update are in the 10-Q and on the call. Cite the 10-Q for every number. |
| **Revenue is acquired services revenue** | Revenue comes from ARMEC and CEI engineering and manufacturing work. It is not power, fuel or isotope revenue and is never evidence of commercialization. Show it in the D-4 revenue-quality block as "acquired services"; compute no growth. |
| **Interest income flatters both net loss and operating cash use** | Interest and dividend income (≈28 a quarter) offsets over a third of the operating loss, and the interest received sits inside "cash used in operations". It falls as cash is spent on capex. Show operating cash use before and after interest (D-7a memo) and never read net loss. |
| **One-time items inside operating loss** | Strip quantified one-time items before reading the operating-loss trend — Q3-26 includes an 11.4 gain on a land sale. |
| **Fuel prepayments and construction deposits** | Prepaid enriched uranium and construction deposits sit in current assets, outside PP&E. Their cash-flow classification (operating vs investing) must be confirmed each print; Oklo has quoted an "adjusted" operating cash figure that removes prepaid capital-project items. Report the reported figure, the company-adjusted figure and the definition, and compare each guide only with the figure on its own basis. |
| **Customer money that never reaches Oklo's balance sheet** | Meta's prepayment is held in escrow and was released directly to Centrus. Never add escrowed or pass-through customer funds to liquidity. Record amounts released, amounts remaining (if disclosed) and the accounting once any of it reaches Oklo. |
| **Capex guide ≠ project budget** | The PP&E guide is one year's spend across all projects. The Aurora-INL cost is undisclosed. Never infer a project cost from the capex run-rate. |
| **Capacity words** | "Up to 1.2 GW", "12 GW", "order book of about 14 GW", "enough HALEU for up to five powerhouses", "27 module-equivalents" are management or counterparty framings. Split binding from non-binding; never add them up. MWe (electric output) is not MWth (thermal — isotope reactors); a "module-equivalent" of forgings is not a reactor order. |
| **DOE authorization ≠ NRC license** | DOE authorization covers building and operating a pilot unit on a DOE site. Commercial units elsewhere (Ohio) need NRC licensing. Track the two tracks in separate D-6 rows; progress on one never advances the other. |
| **Criticality ≠ power ≠ commercial operation** | First criticality is a low-power physics milestone. Power operation, power sales under DOE authorization and NRC-licensed commercial operation are separate later stages. Record which noun management used ("deploy", "startup", "first power", "commercial operations"), and log any change of noun in core 3h. |
| **Groves-1 is not Aurora** | Groves-1 is a low-power, water-cooled isotope test reactor. Its criticality advances the isotope ladder (OK5) and builds operating experience; it does not move the Aurora ladder (OK1). |
| **"Fuel secured" has tiers** | Allocated government material, a conditional supply contract, enriched material delivered, fabricated assemblies and a loaded core are different stages (OK3 ladder). Record the tier, not the adjective. |
| **One segment, three business units** | No segment P&L is reported. Any power / fuel / isotope split of spend is management narrative; label it so. |
| **Power at startup vs nameplate** | If the first unit starts at reduced power or with a narrower operating scope than 75 MWe commercial output, that is a scope cut, logged as a slip in D-3 even if the date holds. |
| **Project names** | Aurora-INL / Aurora-ID refer to the same unit — one ledger row. |

**Reporting conventions.** Oklo guides two full-year cash lines: cash used in operations and PP&E purchases. The D-7e guided burn is their sum ÷ 4, labelled derived; show the implied Q4 for each line in D-7d. Oklo does not report Adjusted EBITDA or non-GAAP operating income. If the company ever reaches transitional mode (D-0), use **"IOMA (operating-loss basis, ex one-time)"** = Δ(operating loss excluding quantified one-time items) ÷ ΔRevenue, YoY, with the D-0 n/m guard.

---

## OK1. First Powerhouse — Aurora at INL to Startup (pillar 1; feeds D-2, D-3, D-8)

**Aurora ladder** — use in place of the generic L0–L6, one row per unit (Aurora-INL now; Ohio Phase 1 when it starts):

| Stage | Meaning for Oklo | Evidence required |
|---|---|---|
| A0 | Design and pre-application — topical reports, design criteria | regulator approval letter |
| A1 | Authorization framework in place — DOE OTA and NSDA, or an NRC application docketed | DOE / NRC document |
| A2 | Preliminary safety basis approved — safety-related construction and procurement under way | PDSA approval (DOE) or construction permit (NRC) |
| A3 | Major reactor components installed and first core fabricated | Oklo and DOE / supplier confirmation; fuel assemblies counted |
| A4 | Final safety basis approved, readiness review passed, startup authorized, first criticality | DSA approval, startup authorization, DOE announcement |
| A5 | Power operation under DOE authorization, including power sales to the laboratories | power delivered; a named buyer |
| A6 | NRC-licensed commercial operation — at INL after transition, or at a new site | NRC license; paid commercial output |
| A7 | Repeat deployment — a second site under construction or operating, units added each year | dated construction and unit counts across two prints |

**Seeded position:** Aurora-INL at **A2** (PDSA approved Jun 2026; safety-related construction under way). Ohio Phase 1 at **A0** (site bought, interconnection under way, no application found).

**Critical path to startup, one D-3 row each:** major component deliveries and installation (reactor vessel, sodium systems, Siemens Energy power conversion) → A3F equipment installed → first full fuel assembly (2027) → first core fabricated → DSA approval (likely 2028) → readiness review → startup authorization → first criticality → power operation. State which item management names as the binding constraint each print, and whether it is the fuel or the plant.

**Technical and construction KPIs (D-2 table 2), as disclosed:** construction status by area · components delivered vs installed · A3F equipment installed and fuel assemblies made · DOE step count (of five) · startup power level vs 75 MWe nameplate · construction headcount, if given.

**Reads.**
- **Window discipline.** The target has moved from "late 2027 or early 2028" to "2028" to "2028–2029". The D-3 credibility score counts each move. A window that widens without a later start date is still a slip.
- **Is the slip explained by the critical path?** Management attributes the widening to commissioning lessons from Groves-1. Test it in OK7: did any DOE gate, fuel step or component date move at the same time?
- **Fuel or plant — which gates startup?** If the first full fuel assembly slips past 2027, startup in 2028 is at risk however fast construction runs.
- **Groves as a reference.** Groves-1 went from groundbreaking to criticality in under a year for about $75M including fuel — a water-cooled, low-power test reactor. Aurora is a 75 MWe sodium-cooled fast reactor. Record the Groves comparison management makes; never use Groves' pace or cost to forecast Aurora.

---

## OK2. Licensing Path — DOE Pilot to NRC Fleet (pillar 2; feeds D-6)

**Gate table seeds for D-6:**

| Regulator | Gate | Unlocks | Status at seeding |
|---|---|---|---|
| DOE (Reactor Pilot Program) | Aurora-INL: OTA, NSDA, PDSA | safety-related construction | OPEN |
| DOE | Aurora-INL: DSA → readiness review → startup authorization | fuel load, criticality, operation | PENDING–dated (DSA likely 2028) |
| NRC | Aurora-INL transition to an NRC license | commercial status at INL | PENDING–undated |
| NRC | Ohio Phase 1 application and license | the first commercial fleet site | PENDING–undated; no application found |
| NRC | Topical reports (design criteria approved Apr 2026; licensed operator report under review) | reusable inputs for later applications | partly OPEN |
| NRC | Final rule on using information from DOE-authorized reactors (effective Nov 25, 2026) | potentially shorter reviews | in force; effect untested |
| DOE (Fuel Line Pilot) | A3F authorization | first-core fabrication | NSDA approved; later steps pending |
| NRC | Advanced Fuel Center, Tennessee — license application | recycling at scale | PENDING–undated (in preparation) |
| NRC | Idaho Radiochemistry Laboratory materials license | isotope handling and distribution | OPEN |
| DOE | Groves-1 startup and operating-platform transition | isotope test operations | OPEN |
| DOE (NE Launch Pad) | Groves-2 Forge | first commercial isotope facility | selected Oct 2026; authorization steps pending |
| DOE | Surplus Plutonium Utilization Program | plutonium bridge fuel | advanced negotiations (May 2026) |
| PJM / FERC | Ohio interconnection (≈24 months) | grid delivery for the campus | PENDING; Virginia request withdrawn, FERC complaint dismissed |

**Reads.**
- **The bridge question, asked each print:** what, specifically, from the DOE-authorized INL unit carries into an NRC application for Ohio — topical reports, operating data, the Oct 2026 rule — and has the NRC said so in its own documents? The 10-Q's "when, if at all" language is the baseline; log any change.
- **First NRC application date.** When Oklo names a filing date for Ohio (or any commercial site), it enters D-3. Its absence while the Ohio first-phase date stays at "as early as 2030" is a gap: work back from 2030 through the NRC review time a labeled third party cites for recent permits.
- **NRC dockets outrank company summaries.** Check ADAMS for audit reports, requests for additional information and review schedules; quote the docket, labelled as a regulator source.
- **Who else benefits.** The Oct 2026 rule and the DOE pilot pathway are open to every pilot participant. Record whether Oklo is ahead of or behind peers on them (OK7 peer table).
- **Grid access is a gate.** Treat PJM interconnection like a licensing step: date, queue status, and any further withdrawal.

---

## OK3. Fuel Supply (pillar 3; feeds D-5 and D-8)

**Fuel ladder — one row per source:**

| Tier | Meaning |
|---|---|
| F0 | Identified — MOU, partnership, "exploring" |
| F1 | In negotiation — government program selection, LOI |
| F2 | Contracted, conditional — definitive agreement with conditions, or allocation of material still to be processed |
| F3 | Material delivered or in Oklo's custody |
| F4 | Fabricated into fuel assemblies |
| F5 | Loaded in a core |

**Standing rows:** EBR-II HALEU (first core) · plutonium bridge · Centrus HALEU (Ohio campus, from 2029) · enriched uranium bought commercially (prepaid balance; Groves fuel) · recycled fuel (Advanced Fuel Center, recycling pilot) · newcleo / Blykalla fuel projects · anything new, classified before it enters the table. Columns: tier · quantity or units covered (management's words) · conditions outstanding · delivery date (D-3 row) · who pays (Oklo, Meta via escrow, a partner) · change this print.

**Fuel-vs-fleet test (owned here; feeds the D-8 capacity verdict).** Set the fuel secured at F2 or above, by unit, against the D-3 deployment dates: Aurora-INL first core → EBR-II; Ohio Phase 1 (~2030) → Centrus deliveries from 2029 plus fabrication capacity that has not yet been identified beyond A3F. Verdict: **SUFFICIENT / TIGHT / CONSTRAINED**, naming the binding step — enrichment, conversion to metal, fabrication or transport. Seeded read: first core SUFFICIENT on allocation, pending fabrication; Ohio TIGHT — one year between first Centrus delivery and the first-phase date, with fleet-scale fabrication not identified.

**Reads.**
- **The Meta → Oklo → Centrus chain.** Meta's escrowed prepayment funds Oklo's prepayment to Centrus, which funds Centrus's new enrichment capacity. Track each link from each party's own filings: amount released, the conditions on Centrus's contract, Centrus's capacity build and its financing. If Centrus's enrichment schedule slips, the Ohio fuel row slips with it.
- **Fabrication is the under-disclosed step.** HALEU must be converted and fabricated into metallic fuel. Record where each source will be fabricated and at what capacity; write "not disclosed" when silent.
- **Plutonium bridge.** It moves from F1 only on a signed DOE allocation with quantities. Note any policy or non-proliferation pushback (third-party, labeled).
- **Recycling economics.** The $1.68B Tennessee figure is a roadmap, not a budget or an order. Its funding source (Oklo, newcleo, DOE, customers) is the question to ask each print.
- **Fuel as a business line.** The "services revenue within two years" claim goes into D-3 with its date; any third-party fabrication or recycling contract enters the D-4 ledger as a customer row.

---

## OK4. Power Customers & Grid Access (pillar 4; feeds D-4)

**Power customer ladder** — use in place of the template's C0–C6:

| Tier | Meaning |
|---|---|
| P0 | Named interest — "pipeline", discussions |
| P1 | Non-binding — LOI, master agreement, notice of intent to award |
| P2 | Funded reservation — customer cash committed (escrowed prepayment, nonrefundable option payment) without a binding obligation to build or buy |
| P3 | Binding PPA — MW, price basis, term, commercial operation date, termination terms |
| P4 | Power delivered and paid |
| P5 | Repeat or expansion |

**Standing ledger rows, seeded:** Meta — P2 (escrowed prepayment; "not binding to build") · unnamed right-of-first-refusal holder — P2 ($25M, window to about Mar 2027) · Switch — P1 (12 GW non-binding, Dec 2024) · Equinix, Diamondback Energy, Prometheus Hyperscale — P1 · Eielson AFB — P1 (≥5 MWe notice of intent) · national laboratories — the stated first power buyer for Aurora-INL, terms undisclosed · Liberty Energy, Vertiv — collaborations, not customers.

**Rules (Oklo-specific, on top of D-4).**
- **Show MW by tier, never in total.** P3 and above is the only capacity that counts toward the D-4 coverage test. Seeded: zero MW at P3.
- **STALLED clock.** The Switch agreement dates from Dec 2024, more than four prints ago, and no binding Switch PPA was found in the Q3-26 10-Q on seeding. Confirm on the first run; if none exists, flag it STALLED until a PPA is signed or the agreement is restated.
- **ROFR expiry.** The 36-month window ends about Mar 2027. Record whether it converts to a PPA, is extended or lapses, and how the $25M liability is treated.
- **Meta deep-cell (its own subsection each print):** amount prepaid and released; what it has paid for (fuel to date); Phase 1 size and date; whether any PPA price, term or take-or-pay is disclosed; Meta's own description in its filings and calls (counterparty check, labeled). "Binding elements" without a binding obligation stays P2.
- **Who funds the plants.** Under build-own-operate, Oklo owns the units. Customer prepayments reduce the funding need only when they are disclosed in amount and reach Oklo. Carry the answer to D-8.
- **Grid row per site:** interconnection status, queue date, expected study completion, and whether the site is behind the meter or grid-connected.
- **Order-book language.** If "order book" or "pipeline" GW figures return, record them verbatim with their definition; never use them in D-11.

---

## OK5. Isotopes (pillar 5; feeds D-4 and D-2)

**Isotope ladder** — one row per facility and per isotope product:

| Stage | Meaning |
|---|---|
| I0 | Facility planned; site and authorization path named |
| I1 | Test reactor critical; research-scale irradiation |
| I2 | First product made and qualified to a customer's specification |
| I3 | First contracted delivery to a paying customer |
| I4 | Commercial production facility operating (Groves-2 or a VIPR unit) |
| I5 | Repeat contracts; recurring isotope revenue |

**Seeded position:** Groves-1 at **I1**; Groves-2 Forge at **I0** (Launch Pad selection, site not final); Idaho Radiochemistry Laboratory licensed for handling and distribution.

**Reads.**
- **The nearest revenue.** Isotopes are where recurring, non-service revenue would first appear. Track the dated "first contracted isotope delivery" (2027) hardest of the near-term targets.
- **Customers by type:** pharmaceutical, research, government. Record named counterparties and any contract terms; "discussions" is C0.
- **Product and market.** Record which isotopes management names (lutetium-177 first for Groves-2) and any market-size figures, labeled as management claims; third-party pricing and supply context is labeled.
- **Groves cost and pace as a template.** Management presents Groves-1 (≈$65M + ≈$10M fuel, under a year) as a repeatable blueprint. Test it on Groves-2: cost, time to criticality, authorization path.

---

## OK6. Capital Program & Funding (pillar 6; feeds D-7, D-8, D-9)

The template's D-7, D-8 and D-9 run in full. Oklo-specific rows and reads:

**D-7a memo rows:** interest and dividend income (cash received if disclosed) · cash used in operations **before** interest (derived) · fuel prepayments and construction deposits, with their cash-flow classification · acquisitions (separately; not capex) · escrowed customer funds released to third parties (memo only).

**D-7d guide tracking:** each full-year guide against year-to-date actual, with the implied remaining-quarter figure (derived); the date and reason for each revision (Aug 2026: both lines raised, attributed to pulling forward procurement, construction and grid work).

**D-7e Oklo additions.**
- **Guided-basis runway** = liquidity ÷ (operations guide midpoint + PP&E guide midpoint) ÷ 4. Seed: 3,130.8 ÷ 146 ≈ 21 quarters (derived, on the FY26 guide).
- **Ramp case.** The FY26 guide covers one year of an expanding program. Add, as each is disclosed: the Aurora-INL total cost and remaining spend; Ohio Phase 1 capital; Advanced Fuel Center capital (Oklo's share); Groves-2. Until they are disclosed, write "ramp case not computable — project costs undisclosed" and do not invent them.
- **Program coverage (owned here):** liquidity ÷ disclosed remaining capital for the projects on the D-3 ledger. This is the Oklo-specific funding read: a long runway on one year's guide can sit beside a program several times larger than the cash. State plainly which way it points, and which funding sources management names (customer prepayments, DOE loans or grants, partner capital, project finance, more equity).
- **Interest-income decay.** As cash moves into construction, interest income falls and cash used in operations rises mechanically. Say how much of any change in operating cash use is this effect.

**D-8 Oklo rows.**
- **Asset model:** build-own-operate. Oklo owns the units, so capital per MWe deployed is Oklo's balance-sheet cost. Report it once a project cost and MWe are both disclosed; until then, n/m.
- **Supplier capacity vs schedule:** Siemens Energy (power conversion), U.S. Forged Rings (forgings from 2030, conditional on its new facility), Kiewit (construction), ARMEC (in-house machining). Set each supplier's first-delivery date beside the D-3 unit dates. Seeded flag: forging deliveries from 2030 match the Ohio first-phase date with no buffer, unless earlier units use another supplier — ask.
- **Capacity verdict** combines the fuel-vs-fleet test (OK3) with supplier capacity: SUFFICIENT / TIGHT / CONSTRAINED, naming the binding item.

**D-9 Oklo rows.**
- ATM ledger per quarter: shares, gross and net proceeds, average price (derived), and the price against the quarter's trading range. Seed: about $80 in H1-26 and about $42 in Q3-26.
- Insider sales scheduled under 10b5-1 plans from January 2027 (founders' trusts, up to 2.5M shares; CFO option sales) go to the D-9 overhang calendar.
- Fully diluted bridge seed: 195.16M Class A + 5.46M options + 3.70M RSUs + 0.32M restricted stock ≈ 204.6M (derived, before further ATM issuance).
- One synthesis line each print: how many quarters of guided burn the period's equity issuance bought, and at what dilution.

---

## OK7. Claim Ledger, Cross-Examination & Peers (proposed complement — pending pruning; rendered inside D-10)

**Standing claims, seeded Nov 27, 2026 (all UNVERIFIED at seeding):**

| # | Claim (management's words, as reported) | Test against |
|---|---|---|
| 1 | The 2028–2029 window allows for calibration, testing, integration and commissioning, informed by Groves-1 | DOE gate dates; A3F first-assembly date; component delivery dates (Siemens Energy, forgings); Kiewit statements; whether any critical-path item moved in the same quarter |
| 2 | The Meta agreement is not binding to build the reactor but has binding elements, including capital to reserve capacity | Meta's 10-Q / 10-K and calls; amounts released from escrow; Oklo's accounting for any funds received |
| 3 | Fuel is secured for the first Aurora at 75 MW full power | DOE / INL statements on EBR-II material processing; A3F progress; first full fuel assembly in 2027 |
| 4 | Capital supports parallel execution across power, fuel and isotopes, without sequencing projects | OK6 program coverage; disclosed project costs as they appear; any re-sequencing language in 3h |
| 5 | The DOE pathway leads to an efficient NRC transition | NRC dockets and letters; the Oct 2026 rule; the 10-Q's "when, if at all" wording; peers' NRC timelines |
| 6 | Groves-1 is a repeatable blueprint (under a year; ≈$65M + ≈$10M fuel) | Groves-2 cost, schedule and authorization path; DOE records |
| 7 | Ohio first phase as early as 2030 | PJM study timeline; NRC application date (none found); Centrus deliveries from 2029; forging deliveries from 2030 |
| 8 | Initial fuel-fabrication and recycling services revenue within about two years | named third-party contracts; recycling pilot commissioning in 2027 |
| 9 | Centrus HALEU deliveries begin in 2029 | Centrus's own filings and calls on capacity build, financing and its DOE HALEU work |

Verdicts per D-10: SUPPORTED / UNVERIFIED / CONTRADICTED. Use the claim-check method for any "why did this happen" question (a slip, a cost revision, a guide change).

**Counterparty checks (optional documents; never block — mark "stale" if absent):** Centrus (LEU) same-quarter release and call — Oklo contract terms, enrichment capacity schedule; Meta's same-quarter filings — nuclear agreements; DOE Office of Nuclear Energy and INL releases — authorization steps; NRC ADAMS — Oklo dockets.

**Peer stage table** (third-party figures labeled; private companies "n/a" where not disclosed): X-energy (XE) — NRC construction permit for Long Mott, Nov 9, 2026 [Gov] · NuScale (SMR) — NRC-approved design · TerraPower (private) — NRC construction permit in 2026; Kemmerer · Kairos Power (private) — Hermes, Oak Ridge · NANO Nuclear (NNE). Columns per D-10: Aurora-ladder-equivalent stage, NRC status, first-unit date and its slip history, fuel source and tier, binding offtake MW, liquidity, enterprise value. Reactor Pilot Program participants that reached criticality in 2026 (Antares, Valar Atomics, Aalo) are context for test-reactor pace, not commercial peers.

**Alternative firm power for data centers** — gas turbines, fuel cells, large-reactor restarts and other advanced reactors — is context only: note when a named Oklo customer signs elsewhere for the same load.

---

## OK8. Oklo-Specific Prompts for the Core 3j Sweep (adds to D-12)

First 10-K after emerging-growth status ends (auditor attestation on internal controls) · founders' and CFO 10b5-1 sales as they start in 2027 · ATM programs filed, completed or upsized · acquisitions and their integration (ARMEC, CEI, Atomic Alchemy), earnouts · DOE policy, budget or program changes (Reactor Pilot Program, HALEU allocations, plutonium program, Launch Pad) · NRC rulemaking and Part 53 · PJM and FERC actions on any Oklo site · events at Groves-1 or any operating facility (reportable events, stoppages) · safety or quality findings by DOE or the NRC · political and related-party optics (former board members in government; early investors as partners) · short reports (labeled third-party) · site additions or withdrawals · **anything new** management raised that fits nowhere above.

---

## OK9. Bottom Line (replaces core Step 4)

Use the template's D-13 verdict table with the six pillars as rows, then answer:

1. **Startup.** Did Aurora at INL advance on the ladder with dated evidence — a DOE step, components installed, fuel assemblies made — and did the 2028–2029 window hold, narrow or widen?
2. **Fleet path.** Is there a more concrete bridge this quarter from the DOE-authorized first unit to an NRC-licensed commercial site, or is Ohio still undated on licensing?
3. **Fuel.** Does fuel at F2 or above cover the units on the D-3 timeline, and is fabrication identified?
4. **Customers.** Did any megawatts move to a binding PPA (P3), and who pays for the plants?
5. **Cash for progress.** Total cash used this quarter, the verifiable advances it bought, and program coverage against disclosed project costs.

Close with what the next two prints must show — two or three dated, checkable items (for example: first full A3F fuel assembly; major component installation at INL; the Aurora-INL cost disclosure; a binding PPA; the first contracted isotope delivery). Add one short industry-signals paragraph: what the quarter says about the pace of US advanced-reactor deployment (DOE pilot criticalities, NRC permits), HALEU supply, and hyperscaler nuclear contracting.

---

## Appendix: Chart Grid, Valuation Hook & Durable Franchises

**Chart grid (D-7 grid, items as the template orders them).**
- Total cash use, with an FY panel built from the two FY guides (sum) and the prior quarter's guide midpoint; cash used in operations with its FY panel; PP&E purchases with its FY panel.
- Revenue — label "acquired services revenue, not product sales" in the basis line.
- Operating loss — enter quantified one-time items in `one_time` (the Q3-26 land gain as +11.43 on the profit line) so the recurring trend shows.
- Module KPIs (item 8), one chart each: **interest and dividend income** (`role: "profit"`, `secondary: "none"`) · **capital deployed** = PP&E net + construction deposits + prepaid fuel, period end (`role: "cost"`, `secondary: "none"`) · **DOE authorization steps complete for Aurora-INL, of five** (`role: "bookings"`, `secondary: "none"`, `fmt: "ratio"`, `decimals: 0`, `suffix: ""`).
- Shares outstanding, per the template.

**Valuation hook (for D-11).**
- EV against liquidity; accumulated deficit and cumulative equity raised against EV.
- EV per MWe, shown separately for P3 and above (seeded: none — n/m), P2 (Meta campus, right-of-first-refusal holder) and P1 (Switch and the LOIs). Never blend the tiers.
- "What must be true": operating MWe at a target year (management's Ohio path: up to 1.2 GW by 2034) × capacity factor × power price × a mature-generator margin × a mature-generator multiple, **minus the capital Oklo must spend to own those plants**, discounted at 15% and 20%, divided by a share count that includes the D-9 illustrative issuance. Power price and capital per MWe are undisclosed — use labeled third-party ranges and say so. Solve for the MWe that justifies today's EV and set it beside P3 MW (none) and P2 MW.
- Peer cross-read: EV per planned MWe and liquidity share of market cap for the OK7 peers (third-party, labeled).

**Durable named franchises:** Aurora; Aurora-INL / Aurora-ID; A3F; Advanced Fuel Center (Tennessee); Ohio Clean Energy Campus (Pike County); Groves-1 and Groves-2 Forge; VIPR; Atomic Alchemy; Idaho Radiochemistry Laboratory; EBR-II material; Meta; Switch; Centrus; Kiewit; Siemens Energy; U.S. Forged Rings; ARMEC; CEI. Dates, MW, step counts, balances and the Reference Anchors rotate — capture them at runtime.
