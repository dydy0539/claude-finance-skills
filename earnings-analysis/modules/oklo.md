# Oklo (OKLO) — Company-Specific Module

**Designation: pre-revenue mode.** Read this module when analyzing Oklo earnings, together with `modules/prerev.md` (the pre-revenue template, D-0 to D-13), which owns the report structure, the core bypass map and all generic mechanics. This module carries only Oklo's ladders, definitions, counterparties, gates, claims, peers and seeds, each mapped to the D-section it feeds. Every OK-section is written **inside** its D-section, never as a second overlay.

**Do not load `ai-buildout.md` or `cloud.md`.** Oklo plans to sell power to data centers; it does not build or rent compute. `telecom.md` does not apply either.

**Documents — read before Step 0.** Oklo's results press release is a call notice: the Q3 2026 release carried no financial tables and no business commentary. Two consequences:

- **The must-have results document is the Form 10-Q** (Form 10-K for Q4), filed the same morning as the release. It carries the financial statements, the MD&A business update, guidance and the liquidity note. Save it as `OKLO_Q<n>_<YYYY>_10Q_SEC.<ext>` from SEC EDGAR (CIK 0001849056). Run core Step 0e on the 10-Q. If the 10-Q is not filed, stop under the core stop rule; the release alone does not satisfy the must-have.
- **The transcript is the second must-have**, acquired per core Step 0a (MarketScreener first). Management gives the dated targets, project-cost comments and customer color on the call, not in the release.
- Optional: the "Company Update" deck posted with each print (Q3-26: `s203.q4cdn.com/103172959/files/content_files/Oklo-3Q26-Company-Update-Deck.pdf`; curl works). Its last pages repeat the financial statements, and its "next 12 months" slide is the source for D-3 targets. Fact sheets on the IR site are marketing documents, not results documents; read them only as dated claims.
- **Retrieval notes (first run, Nov 2026).** SEC EDGAR is reachable from the workspace with a declared User-Agent: the submissions API lists filings and XBRL companyfacts gives the quarterly series for the trend charts. Oklo furnishes no 8-K for the earnings release. MarketScreener company slug: `OKLO-INC-124598202`. The IR news pages (`investor.oklo.com`) sit behind a Cloudflare check, so read them in Chrome. Also read the 8-Ks filed between prints: the Nov 2026 Centrus take-or-pay came six weeks after a 10-Q reporting no material commitments.

**Q4 timing.** The FY2025 10-K and call came on Mar 17, 2026, later than most calendar-year filers. Expect the Q4 print in mid-to-late March.

**Thesis pillars** (proposed by Claude on installation, Nov 27, 2026 — Yi to prune; first full run on Q3-26 the same day, report in `OKLO/`):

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

## Reference Anchors — verified Nov 27, 2026 on the first full run, against the Q3 2026 10-Q (quarter to Sep 30, 2026; filed Nov 6), the verbatim call transcript, the company update deck and the 8-K of Nov 17, 2026

Source tags: **[10-Q]** Q3 2026 Form 10-Q; **[Call]** verbatim transcript (MarketScreener / S&P Capital IQ); **[Q2 Call]** Aug 7, 2026 transcript; **[Deck]** Q3 2026 company update deck; **[8-K]** Nov 17, 2026 8-K and Ex. 10.1; **[Gov]** DOE or NRC publication; **[3P]** third-party, labeled; **(derived)** computed. $M unless stated. Documents and the report are in `OKLO/` (`OKLO_Q3_2026_Earnings_Analysis.md`, `OKLO_Q3_2026_Trend_Data.json`). Refresh this block each print; it is data, not prose.

**Financials — Q3 2026** [10-Q]
- Revenue 1.861 (Q2-26: 1.210; none before), all from ARMEC and CEI engineering services; cost of sales 1.089. R&D 41.645 (Q3-25: 14.945); G&A 41.574 (Q3-25: 21.364). Drivers: average headcount up ≈155 (R&D) and ≈85 (G&A), SBC, professional services.
- Gain on sale of land 11.430 inside operating loss — **non-cash** (the 16.575 sale is a non-cash investing item). Operating loss 71.017; ex-gain 82.4 (derived). Interest and dividend income, net 27.885. Net loss 41.746, $(0.22).
- Quarterly cash use (derived from YTD statements): operations 45.5 (Q2: 47.6); PP&E purchases 154.0 (Q2: 94.1); total 199.5 (Q2: 141.7; Q3-25: 23.1). Nine months: operations 110.9, **net of ≈70.0 of cash interest received** (MD&A: payroll 58.5 + other 126.7 gross); PP&E 280.9; acquisitions 25.7; other investments 26.5.
- **PP&E purchases include construction deposits** (Note 4). Prepaid enriched uranium 68.7 sits in current assets; its cash-flow line is not stated (MD&A calls the 280.9 "capital expenditures… including capital expenditure prepayments").
- Liquidity **3,130.8** = cash 1,550.1 + current securities 951.8 + noncurrent 629.0. Path: 1,183.6 (Sep-25) → 1,412.5 (Dec-25) → 2,536.9 (Mar-26) → 3,006.3 (Jun-26) → 3,130.8. Restricted cash 81.9 (excluded), incl. a 58.0 letter of credit for an enriched-uranium purchase, released Oct 13.
- Balance sheet: PP&E net 256.1, of which construction in progress and equipment deposits 249.3 (path 10.5 → 35.7 → 89.0 → 165.1 → 249.3); construction deposits 55.4; noncurrent prepayments 34.4; right-of-first-refusal liability 25.0; other investments 40.6 (15.0 at fair value); equity 3,648.3; APIC 4,022.1; accumulated deficit 364.1. No debt, convertibles, preferred or warrants.
- **"We did not have any material commitments or contractual obligations as of September 30, 2026"** [10-Q] — superseded by the Nov 11 Centrus take-or-pay (below).
- **Guidance FY26, unchanged in Q3:** cash used in operations 120–150 (Mar: 80–100; raised Aug for expensed first-of-a-kind Aurora costs, INL grid interconnection and early deployment costs [Q2 Call]); PP&E 400–500 (Mar: 350–450; raised Aug for accelerated Aurora procurement and construction and "an opportunistic fuel purchase… to support future isotope projects" [Q2 Call]). Implied Q4 (derived): operations 9–39 (Q3 run-rate 45.5); PP&E 119–219.
- Liquidity statement: "sufficient to fund our operations for the one-year period following the issuance date". No going-concern language. One reportable segment; the CODM uses net loss.
- Runway seeds (derived): guided 21.4 quarters (146.2/q); trailing Q3 15.7; trailing four-quarter 27.7; ramp case at the highest implied Q4 rate 12.1. Verdict FUNDED for Aurora-ID; program coverage not computable.

**Equity** [10-Q]
- Shares 195,161,750 (Sep 30) → 195,289,593 (Nov 4); +25.0% YoY. Options 5,464,630; RSUs 3,696,456; restricted stock 320,063; fully diluted ≈204.77M (derived).
- ATM programs: 2025 program ($1.5B; completed Q1-26: 12.38M shares at $96.95 average net) · 2026 ATM 1 ($1.0B, May; completed Q3: 17.97M at $55.64) · **2026 ATM 2 ($1.0B, Sep 11, ten agents; 2.26M at $39.30, 88.8 gross by Sep 30; ≈911 remaining, derived)**. Nine-month net proceeds 2,254.3.
- 10b5-1: founders' trusts up to 2.5M shares from Jan 12, 2027 to Dec 31, 2027; CFO 233,714 option shares from Feb 1, 2027. Emerging-growth status ends Dec 31, 2026.

**Aurora-ID — the 10-Q's name for the INL powerhouse** (the CFO still says "Aurora-INL"; one ledger row)
- 75 MWe sodium-cooled fast reactor; Aurora line 15–75 MWe, potentially 100 MWe+ [10-Q]. Kiewit lead constructor; Siemens Energy power conversion.
- **DOE's five steps** [10-Q]: NSDA (Feb 2026) · PDSA (Jun 2026) · DSA · readiness review · start-up authorization. The OTA (Feb 2026) and the Sep 2025 non-nuclear construction approval are outside the count. DSA "much closer to construction completion… until 2028" [Call].
- Construction [Call / Deck]: reactor-area excavation complete; safety-related rebar and vertical steel; structural steel by Nov 4; component RFPs released and vendors selected; INL procurement "pretty done" (CEO).
- **Schedule history:** "late 2027 or early 2028" (Jul 2025, Kiewit selection [3P]) → "2028 is still the targeted go-live" [Q2 Call] → "our ambitious target of deploying our first powerhouse in 2028-2029" [10-Q]. CEO confirmed it is a push-out, attributed to instrumentation noise, calibration and integration lessons from Groves [Call].
- **Project cost:** not disclosed. Promise: "as we narrow in on those numbers through the rest of this year… we'll do that then" [Q2 Call]. Not mentioned in Q3.
- Revenue routes [Call]: power, fast-neutron irradiation services, isotopes; power to the labs under DOE authorization; NRC transition later, no timeline.
- NRC [10-Q]: principal design criteria approved Apr 2026; Phase I readiness assessment (Jul 2025) "no significant gaps"; "evaluating the timing and form of future NRC applications", incl. finalized Part 53 and proposed Part 57; NRC rule on DOE-reactor data published Oct 26, effective Nov 25, 2026; "uncertain when, if at all".
- Other reactor projects: **Pluto** — Oklo's plutonium-fuelled reactor system in the DOE Reactor Pilot Program [10-Q]; Eielson AFB (5 MWe + 60 MWth; NRC "preparing pre-application") [Deck].

**Ohio Clean Energy Campus (Pike County)**
- Prepayment Agreement with Meta, Jan 5, 2026: framework to prepay for power and fund deployment of up to 1.2 GW [10-Q]. Sep 30: Meta-linked HALEU supply agreement with Centrus, "subject to certain conditions". Nov 2: initial Meta funding "released from escrow and paid directly to Centrus as a credit towards fuel orders" [10-Q]. Amounts undisclosed.
- Binding status [Call]: "not binding as is to build the reactor" (CEO); "some binding elements… capital that gives them reservation capacity", first milestone "the securing of fuel" (CFO).
- NRC: "preparing pre-application" [Deck]. PJM: about 24 months [Call]; "900 megawatts under active consideration in PJM's 2026 cluster study" [Call]. Virginia request withdrawn by PJM; FERC dismissed Oklo's complaint — "an adverse outcome" in risk factors [10-Q].
- First phase "as early as 2030", full 1.2 GW by 2034 [3P, Jan 2026] — **not restated** in the Q2 or Q3 calls (faded).

**Fuel**
- EBR-II: "five metric tons of HALEU… to enable our first deployment" [10-Q]. A3F: DOE approved Safety Design Strategy, Conceptual Safety Design Report, NSDA and PDSA; Fuel Line Pilot Program; equipment installation under way; first full fuel assembly 2027 [10-Q / Call].
- Q2 claim: "all the fuel we need for that plant to run at full power", citing Centrus and plutonium beyond EBR-II [Q2 Call].
- **Centrus agreements:** (1) Sep 30, Meta-linked (above). (2) **Nov 11, Oklo Power SODI LLC: take-or-pay enrichment services for deliveries 2029–2031; two prepayments totalling $35M** (one on a date, one on a Centrus commercial milestone), credited against purchases; suspension and termination rights tied to Centrus's development milestones; term to at least Dec 31, 2039; quantities redacted [8-K].
- Plutonium: Los Alamos criticality experiment Dec 2025; DOE Surplus Plutonium Utilization Program advanced negotiations since May 2026; timeline "a lot clearer in the next few months"; feedstock "basically 0" cost, fabrication paid by recipient [Call].
- Recycling: end-to-end process demonstration with Argonne and INL; Advanced Fuel Center, Oak Ridge, Tennessee — roadmap "up to $1.68 billion", 800+ jobs, NRC pre-application; pilot commissioning 2027; commercial facility "by the early 2030s"; ARPA-E FORGE award $6.8M (Oct 29); Standard Nuclear non-binding MOU; TVA exploring [10-Q].
- Fuel costs "increased significantly in recent years" [10-Q].

**Isotopes**
- Groves-1 [10-Q]: DOE OTA Jan 7, NSDA Mar 17, PDSA May 27, DSA Jun 30, start-up authorization Jul 23, first criticality **Aug 5, 2026** (fifth DOE-authorized reactor critical that summer [Gov]; first on private land). Cleared Nov 11 for unrestricted research and demonstration operations [3P headline]. Build ≈65 + ≈10 Framatome fuel; 229 days to substantial construction completion [Call].
- Groves-2 Forge: NRIC Launch Pad selection Oct 13; irradiation + hot-cell processing + finishing; lutetium-177 first; site TBD; fuel bought from Framatome; commercial scale needs NRC licenses [10-Q / Call].
- Idaho Radiochemistry Laboratory: NRC materials license. Customers: pharma conversations; "developing customer agreements… into space applications" (CFO) [Call].

**Power customers and supply chain**
- Switch 12 GW non-binding MPA (Dec 2024); non-binding LOIs with Equinix, Diamondback E&P and Prometheus Hyperscale; Eielson NOI ≥5 MWe [10-Q]. "We've had the Equinix payment" (CFO) [Q2 Call] — not tied to any payment in the 10-Q.
- Right of first refusal [10-Q Note 7]: LOI **Feb 16, 2024** with an unnamed "unrelated third party"; 20-year power framework, renewable; ROFR for **36 months → ~Feb 16, 2027**; $25.0M paid Mar 2024; discount to most-favoured-nation pricing in a future PPA.
- U.S. Forged Rings (Oct 2026): 27 module-equivalents reserved 2030–2035 (2/3/4/6/6/6 a year; ≈2.0 GWe at 75 MWe, derived); deliveries depend on the planned facility; "an initial small investment" (CFO); orders by later purchase orders [10-Q / Deck / Call].
- Acquisitions: ARMEC (Jun 4, 2026; 20.5 + earnout up to 5.0); CEI (Jun 15; 12.9); Atomic Alchemy (2025; 28.4) [10-Q].
- Newcleo/Blykalla, Liberty and Vertiv: not mentioned in Q3 materials (fade).

**2027 targets** ("next 12 months", Q3 deck): major reactor components installed at Aurora-ID; A3F installation complete and first assemblies; recycling pilot commissioning in 2027; Groves-2 construction start; first contracted isotope delivery. "Timing will depend on execution and required approvals." Plus early fuel/recycling services revenue "over the next 2 years" [Call].

**People and governance:** CEO and co-founder Jacob DeWitte; COO Caroline DeWitte; CFO R. Craig Bealmear. CTO Patrick Schweiger moved to senior technical advisor (Apr 8, 2026). Five executive officers appointed Jul 22, 2026; four independent directors added Apr 10 (board of eleven; lead independent director Michael Thompson). Related party: director Michael Klein's firm, advisory agreement ended Jun 2026 [8-Ks / 10-Q].

**Market reference** [3P]: $19.47 close Nov 25, 2026 (MarketScreener); market cap ≈$3.80B; EV ≈$0.67B after liquidity (derived); +22.7% on the Nov 6 print, with sector peers up 16–18%.

---

## OK0. Definitions and Disclosure Traps (owned here)

| Term or trap | Required treatment |
|---|---|
| **The release is not the results document** | Financials, guidance and the business update are in the 10-Q and on the call. Cite the 10-Q for every number. |
| **Revenue is acquired services revenue** | Revenue comes from ARMEC and CEI engineering and manufacturing work. It is not power, fuel or isotope revenue and is never evidence of commercialization. Show it in the D-4 revenue-quality block as "acquired services"; compute no growth. |
| **Interest income flatters both net loss and operating cash use** | Interest and dividend income (≈28 a quarter) offsets over a third of the operating loss, and the interest received sits inside "cash used in operations". It falls as cash is spent on capex. Show operating cash use before and after interest (D-7a memo) and never read net loss. |
| **One-time items inside operating loss** | Strip quantified one-time items before reading the operating-loss trend — Q3-26 includes an 11.4 gain on a land sale. |
| **Fuel prepayments and construction deposits** | Prepaid enriched uranium and construction deposits sit in current assets, outside PP&E. **Construction deposits are paid through PP&E purchases (investing)** per the 10-Q (Note 4). The prepaid uranium's cash-flow line is not stated; MD&A describes PP&E purchases as "including capital expenditure prepayments". Oklo has also quoted an "adjusted" operating cash figure that removes prepaid capital-project items. Report the reported figure, any company-adjusted figure and the definition, and compare each guide only with the figure on its own basis. |
| **Customer money that never reaches Oklo's balance sheet** | Meta's prepayment is held in escrow and was released directly to Centrus. Never add escrowed or pass-through customer funds to liquidity. Record amounts released, amounts remaining (if disclosed) and the accounting once any of it reaches Oklo. |
| **Capex guide ≠ project budget** | The PP&E guide is one year's spend across all projects. The Aurora-INL cost is undisclosed. Never infer a project cost from the capex run-rate. |
| **Capacity words** | "Up to 1.2 GW", "12 GW", "order book of about 14 GW", "enough HALEU for up to five powerhouses", "27 module-equivalents" are management or counterparty framings. Split binding from non-binding; never add them up. MWe (electric output) is not MWth (thermal — isotope reactors); a "module-equivalent" of forgings is not a reactor order. |
| **DOE authorization ≠ NRC license** | DOE authorization covers building and operating a pilot unit on a DOE site. Commercial units elsewhere (Ohio) need NRC licensing. Track the two tracks in separate D-6 rows; progress on one never advances the other. |
| **Criticality ≠ power ≠ commercial operation** | First criticality is a low-power physics milestone. Power operation, power sales under DOE authorization and NRC-licensed commercial operation are separate later stages. Record which noun management used ("deploy", "startup", "first power", "commercial operations"), and log any change of noun in core 3h. |
| **Groves-1 is not Aurora** | Groves-1 is a low-power, water-cooled isotope test reactor. Its criticality advances the isotope ladder (OK5) and builds operating experience; it does not move the Aurora ladder (OK1). |
| **"Fuel secured" has tiers** | Allocated government material, a conditional supply contract, enriched material delivered, fabricated assemblies and a loaded core are different stages (OK3 ladder). Record the tier, not the adjective. |
| **One segment, three business units** | No segment P&L is reported. Any power / fuel / isotope split of spend is management narrative; label it so. |
| **Power at startup vs nameplate** | If the first unit starts at reduced power or with a narrower operating scope than 75 MWe commercial output, that is a scope cut, logged as a slip in D-3 even if the date holds. |
| **Project names** | "Aurora-ID" (the 10-Q's name from Q3-26), "Aurora-Idaho" and "Aurora-INL" (earlier materials; still used by the CFO) are the same unit — one ledger row. |
| **Commitments lag the filing** | The Q3-26 10-Q reported "no material commitments or contractual obligations", and a take-or-pay fuel contract followed six weeks later (8-K). Read 8-Ks filed between prints before writing D-5 or D-7c. |
| **Non-cash gains** | The Q3-26 land-sale gain ($11.4M) was non-cash. Strip it from the operating-loss trend; it adds nothing to liquidity. |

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

**Position at Q3-26:** Aurora-ID at **A2** (PDSA approved Jun 2026; structural steel up; vendors selected; 2 of 5 DOE steps). Ohio Phase 1 at **A0** (site bought; PJM study about 24 months; NRC "preparing pre-application"). Eielson AFB at **A0** (NRC "preparing pre-application").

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
| NRC | Ohio Phase 1 application and license | the first commercial fleet site | PENDING–undated; "preparing pre-application" (Q3-26 deck) |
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

**Fuel-vs-fleet test (owned here; feeds the D-8 capacity verdict).** Set the fuel secured at F2 or above, by unit, against the D-3 deployment dates: Aurora-INL first core → EBR-II; Ohio Phase 1 (~2030) → Centrus deliveries from 2029 plus fabrication capacity that has not yet been identified beyond A3F. Verdict: **SUFFICIENT / TIGHT / CONSTRAINED**, naming the binding step — enrichment, conversion to metal, fabrication or transport. Q3-26 read (unchanged from seeding): first core SUFFICIENT on allocation, pending fabrication; Ohio TIGHT — one year between first Centrus delivery and the first-phase date, with fleet-scale fabrication not identified.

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

**Standing ledger rows (Q3-26):** Meta — P2 (escrowed prepayment; "not binding to build"; first release Nov 2 went to Centrus) · unnamed right-of-first-refusal holder — P2 ($25M; LOI Feb 16, 2024; window to about Feb 16, 2027) · Switch — P1 (12 GW non-binding, Dec 2024) · Equinix, Diamondback Energy, Prometheus Hyperscale — P1 · Eielson AFB — P1 (≥5 MWe notice of intent) · national laboratories — the stated first power buyer for Aurora-INL, terms undisclosed · Liberty Energy, Vertiv — collaborations, not customers.

**Rules (Oklo-specific, on top of D-4).**
- **Show MW by tier, never in total.** P3 and above is the only capacity that counts toward the D-4 coverage test. Seeded: zero MW at P3.
- **STALLED clock.** The Switch agreement dates from Dec 2024. Confirmed on the Q3-26 run: still a non-binding Master Power Agreement in the 10-Q, with no PPA. It is flagged **STALLED** until a PPA is signed or the agreement is restated.
- **ROFR expiry.** The 36-month window runs from the Feb 16, 2024 LOI, so it ends about Feb 16, 2027. The CFO said in Aug 2026 "we've had the Equinix payment"; the 10-Q does not name the holder, so do not assume it. Record whether it converts to a PPA, is extended or lapses, and how the $25M liability is treated.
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

**Position at Q3-26:** Groves-1 at **I1** (critical Aug 5, 2026; cleared for unrestricted research operations Nov 11); Groves-2 Forge at **I0** (Launch Pad selection, site not final); Idaho Radiochemistry Laboratory licensed for handling and distribution.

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
- ATM ledger per quarter: shares, gross and net proceeds, average price (derived), and the price against the quarter's trading range. By program: $96.95 (2025 ATM, completed Q1-26), $55.64 (2026 ATM 1), $39.30 (2026 ATM 2, from Sep 11; ≈$911M left at Sep 30).
- Insider sales scheduled under 10b5-1 plans from January 2027 (founders' trusts, up to 2.5M shares; CFO option sales) go to the D-9 overhang calendar.
- Fully diluted bridge seed: 195.16M Class A + 5.46M options + 3.70M RSUs + 0.32M restricted stock ≈ 204.8M on the Nov 4, 2026 cover count (derived, before further ATM issuance).
- One synthesis line each print: how many quarters of guided burn the period's equity issuance bought, and at what dilution.

---

## OK7. Claim Ledger, Cross-Examination & Peers (proposed complement — pending pruning; rendered inside D-10)

**Standing claims** (seeded Nov 27, 2026; verdicts at the Q3-26 run in the last column — re-test every print):

| # | Claim (management's words, as reported) | Test against | Q3-26 verdict |
|---|---|---|---|
| 1 | The 2028–2029 window allows for calibration, testing, integration and commissioning, informed by Groves-1 | DOE gate dates; A3F first-assembly date; component delivery dates (Siemens Energy, forgings); Kiewit statements; whether any critical-path item moved in the same quarter | UNVERIFIED — no critical-path date moved with it |
| 2 | The Meta agreement is not binding to build the reactor but has binding elements, including capital to reserve capacity | Meta's 10-Q / 10-K and calls; amounts released from escrow; Oklo's accounting for any funds received | SUPPORTED as a funded reservation (escrow paid Centrus); scale UNVERIFIED |
| 3 | "We have fuel secured" (Q3-26); in Aug 2026, "all the fuel we need for that plant to run at full power", citing Centrus and plutonium beyond EBR-II | DOE / INL statements on EBR-II material processing; A3F progress; first full fuel assembly in 2027; Centrus and plutonium tiers (OK3) | First core SUPPORTED (allocation); full-power reloads UNVERIFIED |
| 4 | Capital supports parallel execution across power, fuel and isotopes, without sequencing projects | OK6 program coverage; disclosed project costs as they appear; any re-sequencing language in 3h | UNVERIFIED — no project cost disclosed |
| 5 | The DOE pathway leads to an efficient NRC transition | NRC dockets and letters; the Oct 2026 rule; the 10-Q's "when, if at all" wording; peers' NRC timelines | UNVERIFIED — no Oklo NRC application pending |
| 6 | Groves-1 is a repeatable blueprint (under a year; ≈$65M + ≈$10M fuel) | Groves-2 cost, schedule and authorization path; DOE records | Groves-1 SUPPORTED (dates confirmed by DOE); blueprint UNVERIFIED |
| 7 | Ohio first phase as early as 2030 | PJM study timeline; NRC application date (none found); Centrus deliveries from 2029; forging deliveries from 2030 | UNVERIFIED — at risk; date not restated |
| 8 | Initial fuel-fabrication and recycling services revenue within about two years | named third-party contracts; recycling pilot commissioning in 2027 | UNVERIFIED — no contract named |
| 9 | Centrus HALEU deliveries begin in 2029 | Centrus's own filings and calls on capacity build, financing and its DOE HALEU work | Contract SUPPORTED (8-K, 2029–2031 take-or-pay); delivery UNVERIFIED |
| 10 | PJM rejected the Virginia request for "technical reasons" Oklo disputes; its processes could not handle "a mix of fuel sources" | FERC record; other PJM outcomes; the 10-Q risk factor | UNVERIFIED — the regulator record runs against Oklo |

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
- Operating loss — plot it **ex quantified one-time items**, with a note giving the reported figure. The script's hatching on a negative bar clips the reported-value label (seen on the Q3-26 run). The Q3-26 land gain was +11.43, so the recurring loss was 82.45.
- PP&E purchases — set `secondary: "none"` while prior-year quarters are near zero; YoY growth off $0.1–5M carries no information.
- Module KPIs (item 8), one chart each: **interest and dividend income** (`role: "profit"`, `secondary: "none"`) · **construction in progress and equipment deposits**, period end, from the PP&E note (`role: "cost"`, `secondary: "none"`; Q3-25 → Q3-26: 10.5, 35.7, 89.0, 165.1, 249.3). Construction deposits and prepaid fuel are not broken out every quarter, so they are left out of the series · **DOE authorization steps complete for Aurora-ID, of five** (Q3-25 → Q3-26: 0, 0, 1, 2, 2) (`role: "bookings"`, `secondary: "none"`, `fmt: "ratio"`, `decimals: 0`, `suffix: ""`).
- Shares outstanding, per the template.

**Valuation hook (for D-11).**
- EV against liquidity; accumulated deficit and cumulative equity raised against EV.
- EV per MWe, shown separately for P3 and above (seeded: none — n/m), P2 (Meta campus, right-of-first-refusal holder) and P1 (Switch and the LOIs). Never blend the tiers.
- "What must be true": operating MWe at a target year (management's Ohio path: up to 1.2 GW by 2034) × capacity factor × power price × a mature-generator margin × a mature-generator multiple, **minus the capital Oklo must spend to own those plants**, discounted at 15% and 20%, divided by a share count that includes the D-9 illustrative issuance. Power price and capital per MWe are undisclosed — use labeled third-party ranges and say so. Solve for the MWe that justifies today's EV and set it beside P3 MW (none) and P2 MW.
- Peer cross-read: EV per planned MWe and liquidity share of market cap for the OK7 peers (third-party, labeled).

**Durable named franchises:** Aurora; Aurora-INL / Aurora-ID; A3F; Advanced Fuel Center (Tennessee); Ohio Clean Energy Campus (Pike County); Groves-1 and Groves-2 Forge; VIPR; Atomic Alchemy; Idaho Radiochemistry Laboratory; EBR-II material; Meta; Switch; Centrus; Kiewit; Siemens Energy; U.S. Forged Rings; ARMEC; CEI. Dates, MW, step counts, balances and the Reference Anchors rotate — capture them at runtime.
