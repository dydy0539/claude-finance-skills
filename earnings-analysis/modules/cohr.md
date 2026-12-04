# Coherent Corp. (COHR) — Company-Specific Module

Read this module when analyzing Coherent Corp. earnings. It extends the core earnings-analysis skill around Yi's six stated priorities:

1. **NPO / CPO adoption** — whether optics inside the rack (co-packaged, near-packaged, chip-to-chip) is turning from engagements into revenue (CO3).
2. **Revenue and operating income growth across downstream industries** — Datacenter, Communications, Industrial and its sub-markets (CO1).
3. **Supply chain tightness** — indium phosphide (InP) output, substrates, the internal / external mix, and whether "supply-constrained" is still true (CO4).
4. **Long-term agreements (LTAs)** — what is binding, what is a forecast, and how much customers pay up front (CO5).
5. **Transceiver market growth and Coherent's position** (CO2, with peer data in CO10).
6. **Product roadmap** (CO6).

Street complements, proposed by Claude and **kept by Yi on review (Dec 2, 2026)**: funding chain (CO7), gross-margin bridge to 45% (CO8), targets ledger (CO9), cross-examination on the claim-check method (CO10).

Everything else (P&L, balance sheet, cash flow, share count) runs through the core sections. This module adds only the COHR-specific reads, ledgers and trackers.

**Organizing principles.**
- **Capacity leads revenue.** Management says InP output is the main limit on transceiver growth, and that transceiver revenue follows InP capacity with about a one-quarter lag [Call]. So the print is mostly a capacity print: read output, yield and mix (CO4) before reading demand.
- **Engagements are not revenue.** Coherent discloses CPO / NPO progress as engagement counts, content-per-chip claims and LTA headline values. Each is graded on a stage ladder, and only first revenue and disclosed run-rates count as adoption (CO3).
- **An LTA headline is not a backlog.** Every LTA figure is classified as binding minimum, forecast or capacity right, and the up-front payments are traced to contract liabilities in the 10-Q (CO5).
- **Growth is being bought with capital.** Capex ran at about a third of revenue at authoring, operating cash flow was negative and debt rose. The stock fell on a beat-and-raise quarter [3P]. Every print gets a funding-chain read (CO7).
- **Management commentary is a hypothesis.** Coherent grew slower than InnoLight and Lumentum in the September 2026 quarter while saying it is supply-constrained. CO10 tests each explanation against peers, suppliers, substitutes (copper) and customers.
- **Pro forma is the growth basis.** Reported Industrial and consolidated growth carry two divestitures (Definitions). Grade growth pro forma, show reported beside it.
- **Fiscal vs calendar.** Fiscal year ends June 30. Management mixes fiscal and calendar deadlines in the same sentence; every target is stored with its deadline converted to a fiscal quarter (CO9).

---

## Coherent Document Set (extends core Step 0a)

| Document | Status | Why |
|---|---|---|
| Press release (8-K Ex. 99.1) | **Must-have** (core rule) | Financial tables, segment revenue, guidance |
| Earnings transcript | **Must-have** (core rule) | Datacenter vs Communications growth, scale-across, InP, CPO / NPO, LTAs are disclosed only on the call |
| **Form 10-Q / 10-K** | **Required for CO1, CO5, CO7** — acquire with must-have effort (SEC EDGAR, CIK 820318) | Segment profit (Note "Segment Reporting"), contract liabilities, debt facilities, inventory split, geography, customer concentration (10-K) are not in the release |
| Investor presentation (8-K Ex. 99.2) | Optional — try once | Trend slides; nothing unique confirmed yet |
| Lumentum same-quarter release; InnoLight and Eoptolink quarterly reports | Requested by CO10a | Peer rule: absent → "stale — [period]" labels, never the stop rule |

If the 10-Q is not filed at print time, mark the segment-profit half of CO1, the balance-sheet trace in CO5 and the facility detail in CO7 **"pending 10-Q"**, and offer a refresh. The core stop rule is unchanged.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table and read is written once, in its owning section.

| Topic | Owner | Everyone else |
|---|---|---|
| Segment table: Datacenter & Communications, Industrial; Datacenter vs Communications split; scale-across; Industrial sub-market ledger; segment profit, margin and segment IOMA; geography | **CO1, rendered in the core 3d slot** (one table) | reference only |
| Transceiver speed nodes, growth-vs-capacity test, pricing wording, Coherent's own share claims | **CO2** | CO10 holds peer numbers |
| CPO / NPO / PhotonLink / chip-to-chip stage ladder, revenue milestones, content-per-chip claim, slip log | **CO3** | CO5 holds the LTA rows; CO9 holds the dated targets |
| InP output, sites, yield, internal / external mix, substrates, other bottlenecks, inventory read, tightness verdict, oversupply watch | **CO4** (core 3f keeps the inventory $ line) | — |
| LTA ledger, commitment classification, booked-out wording log, contract-liability trace, co-funding ratio | **CO5** | — |
| Product roadmap ledger (demo → volume) including OCS, multi-rail, VCSEL, Thermadite | **CO6** | CO3 owns anything CPO / NPO |
| Capex, free cash flow, debt facilities, liquidity (headline vs usable), leverage, self-funding ratio, capex intensity | **CO7** (dollar rows render in core 3f / 3g; CO7 owns the reads) | — |
| Gross-margin bridge, glide path to 45%, depreciation test, segment margin read | **CO8** (GM rows render in core 3b / 3e) | — |
| Every dated management commitment and its status | **CO9** | — |
| Peer intake, crosswalk, claim ledger, relative spreads, copper cross-read | **CO10** | — |
| Guidance rows, implied operating income, beat cadence | **core 3e**, annotated per CO11 (no second table) | — |
| Catch-all items | **core 3j**, with CO12's prompts folded in | — |
| Bottom line | **CO13 replaces core Step 4** | — |
| Last-print numbers | **Reference Anchors** below | never re-quoted inside sections |

---

## Reference Anchors — seeded Dec 2, 2026 from Q1 FY27 (quarter to Sep 30, 2026; reported Nov 4, 2026) — re-verify every print

Source tags: **[PR]** 8-K Ex. 99.1 · **[10-Q]** / **[10-K]** · **[Call]** earnings call · **[3P]** third-party, labeled. **Seeding caveat:** [PR] and [10-Q] items were read from SEC web copies. **[Call] items were read from two third-party transcript renderings that agree with each other but carry transcription errors — re-verify every [Call] item against the MarketScreener transcript on the first full run.**

**Results, Q1 FY27 (non-GAAP unless marked)**
- Revenue $2,370.3M: +15.9% QoQ, +49.9% YoY reported; +16% QoQ and +56% YoY pro forma [PR, Call].
- Datacenter & Communications $1,951.7M (+20.8% QoQ, +79.1% YoY), 82% of revenue. Industrial $418.6M (−2.8% QoQ, −14.8% YoY reported; flat QoQ and YoY pro forma) [PR, Call].
- Call split: Datacenter +17% QoQ, +85% YoY; Communications +34% QoQ, +84% YoY; scale-across above $200M, +53% QoQ, nearly 4x YoY [Call]. **Open item:** both sub-line YoY rates exceed the reported segment rate (79.1%), which is arithmetically impossible on one basis. The Q4 FY26 rates (66% and 56% [3P] vs 59%) reconcile only if Communications were the larger line. Resolve the basis from the primary transcript (CO1 reconciliation test).
- Gross margin 40.6% (+37 bps QoQ, +184 bps YoY); GAAP 39.1%. Operating expenses $412M (17.4% of revenue). Operating income $550.3M vs $308.9M; margin 23.2% vs 19.5%. EPS $2.09 vs $1.16 [PR].
- **IOMA (non-GAAP) ≈ 30.6%** (Δ$241.4M ÷ Δ$788.9M, derived).
- Segment profit [10-Q]: Datacenter & Communications $508.7M (26.1% margin) vs $269.3M (24.7%); Industrial $121.7M (29.1%) vs $116.6M (23.7%). Corporate and centralized costs $80.2M vs $77.3M. **Segment IOMA, Datacenter & Communications ≈ 27.8%** (derived). Industrial: n/m (revenue down, profit up).
- Geography by customer headquarters [10-Q]: North America $1,593.9M; China $305.1M (12.9% of revenue, +72% YoY); Europe $269.7M; Japan $88.3M; rest of world $113.4M.
- GAAP: operating margin 15.9% vs 16.4% (prior year held a $115.2M divestiture gain); income tax was a $22.8M benefit; share-based compensation $73.2M vs $44.7M [PR, 10-Q]. Non-GAAP uses a normalized 19% tax rate.

**Cash, capital and balance sheet**
- Capex $775.5M (Q4 FY26 $556M; Q1 FY26 $103.9M) = 32.7% of revenue (derived); a further $527.7M of capex sat unpaid in accounts payable [10-Q]. Capex guided up again in Q2; no full-year figure [Call].
- Operating cash flow −$92.7M. Inventory $3,341M vs $2,581M at June 30 (+29.5% QoQ vs revenue +15.9%); work in progress $2,011M [PR, 10-Q].
- Contract liabilities $333M ($172M current, $161M non-current) vs about $63M at June 30 [10-Q] — the footprint of LTA up-front payments.
- Total debt $4,001M vs $3,222M. New in the quarter: two unsecured facilities at foreign subsidiaries, not guaranteed by the parent — "2026 Credit Lines" ($205M drawn of up to $475M, mature 2029) and "August 2026 Facility" ($598M drawn of about $950M, 36 months) [10-Q].
- Headline cash "$2.34B" [Call] = cash $1,552.9M + short-term investments $200.0M + restricted cash $583.4M. **$581M of the restricted cash sits in Silicon Carbide LLC** (about 75% owned; Denso and Mitsubishi Electric about 12.5% each) [10-Q]. Usable liquidity ≈ $1,753M plus $669M undrawn revolver. Company-defined leverage 1.1x (0.7x a quarter earlier) [Call, 3P].
- Diluted shares 202.0M; 196.96M shares outstanding at Nov 2, 2026 [PR, 10-Q].

**Guidance and standing targets**
- Q2 FY27 (non-GAAP): revenue $2.55–2.75B; gross margin 40–42%; operating expenses $430–450M; tax rate 18–20%; EPS $2.28–2.48 [PR]. Implied operating income ≈ $570M–$725M, midpoint ≈ $647M (24.4% margin), derived.
- FY27 pro forma revenue growth above 60%; first $3B quarter by end of FY27; first $4B quarter in FY28; first quarter above 45% non-GAAP gross margin before the end of calendar 2028 [PR]. Prior gross-margin target: above 42%, set at the May 2025 Investor Day [Call].
- Guide history: Q1 FY27 was guided at revenue $2.2–2.4B, gross margin 39.5–41.5%, EPS $1.85–2.05 [PR, Aug 12, 2026]; actual landed near the top on revenue and above the top on EPS.

**Supply and capacity [Call]**
- Internal InP output capacity doubled YoY in Q1 FY27, one quarter ahead of plan; target is to more than double again by the end of calendar 2027; more is planned beyond.
- 6-inch InP lines in Sherman, Texas and Järfälla, Sweden make EMLs, CW lasers and photodiodes, at yields above the 3-inch lines; Zurich 6-inch starts in 1H calendar 2027. Record EML output (100G and 200G).
- Internal / external InP mix roughly unchanged for a year; shift to internal expected; most of the 6-inch margin benefit still ahead.
- More than five substrate suppliers, several under LTAs; substrates for the 2027 ramp secured. Reported out of cycle: a letter of intent for 6-inch InP substrates for 2027–2029 from a unit of Optics Technology Holding [3P].
- No significant industry oversupply of InP EMLs expected through calendar 2028 (management view).

**CPO / NPO / PhotonLink [Call]**
- PhotonLink integrated optics platform launched at ECOC, September 2026. Content claim: about $15,000 per chip for an XPU or switch with 100 Tb/s of bandwidth using the full portfolio.
- Revenue path: small in the December 2026 quarter; above $100M in the March 2027 quarter; above $250M a quarter before the end of calendar 2027 (one rendering prints "2025" — verify).
- A PhotonLink LTA of about $20B over five years with an unnamed leading AI datacenter customer, anchored by the 400mW CW laser, revenue from early calendar 2028. Separate from the NVIDIA agreement.
- Engagements: more than 10 CPO, more than 10 NPO, more than 5 chip-to-chip (a Q&A answer said "over 20" CPO — verify).
- Timing: scale-out CPO shipping now; scale-up CPO and NPO in 2H calendar 2027 or early 2028, first on InP high-power CW lasers; VCSEL-based NPO early 2028; chip-to-chip 2029–2030.
- Sizing claims: CPO + NPO + chip-to-chip about $30B by 2030; total Datacenter & Communications opportunity about $90B by 2030; OCS at least $4B by 2030.

**Other anchors**
- NVIDIA: Mar 2, 2026 — 7,788,161 shares sold to NVIDIA at $256.80 ($2B); multiyear, non-exclusive agreement with a multibillion-dollar purchase commitment and capacity rights. Lock-up was six months [10-Q; joint release].
- Visibility wording: calendar 2027 "essentially booked", customers booking calendar 2028; multiple new LTAs in the quarter; nearly every LTA carries an up-front payment [Call]. Earlier: datacenter book-to-bill above 4x (Q2 FY26 call) [3P rendering].
- Transceivers: 1.6T ramping with multiple customers; 800G still growing through calendar 2027; 3.2T pluggable demonstrated at ECOC with 400G-per-lane parts [Call].
- Scale-across expected to roughly double from the Q1 level by the end of calendar 2027; multi-rail ramps from the March 2027 quarter [Call].
- Industrial: bookings led by semiconductor capital equipment; growth to resume in Q2. Thermadite cooling prototypes shipping, revenue 2H calendar 2027 [Call].
- FY26: revenue $7.12B (+23% reported, +28% pro forma); non-GAAP gross margin 39.4%; operating margin 20.5%; EPS $5.61 [PR, Aug 12, 2026]. Reported by third parties from the FY26 10-K, **verify**: segment profit Datacenter & Communications $1,329.7M (25.2% margin) and Industrial $422.8M; largest customer 20% of revenue and a second 12%; FY26 free cash flow about −$1.0B.
- Divestitures: aerospace and defense sold Sep 2, 2025 (about $400M); Munich tools product division sold Jan 30, 2026; one entity still held for sale [10-Q].
- Regulatory: cooperating with a BIS inquiry into past sales to Huawei; shipments to Huawei stopped; no loss estimate [10-Q].
- Peers, September 2026 quarter: Lumentum revenue $1,262.6M (+137% YoY; Components $754.2M, Systems $508.4M), Q2 guide $1.575–1.625B [Lumentum PR]. InnoLight Q3 revenue RMB 27.77B (+172% YoY); Eoptolink RMB 10.94B (+80%) [3P press of the quarterly reports]. Marvell agreed on Nov 1, 2026 to acquire Lumentum (4.5 Marvell shares per Lumentum share; Lumentum holders about 33% of the combined company) [Lumentum 8-K].
- Ranking: LightCounting's May 2026 list on 2025 revenue — InnoLight, Eoptolink, Coherent, Accelink, Molex; Eoptolink passed Coherent in 2025 [3P].
- Market: shares fell about 13% after the Q1 FY27 print and were about 40% below the August 2026 high [3P].

---

## COHR Context

Coherent is a vertically integrated photonics company: it makes compound-semiconductor lasers and detectors (InP, GaAs), optical components, and the finished transceivers and subsystems built from them, plus industrial lasers, optics and engineered materials. It reports two segments. **Datacenter & Communications** (about four-fifths of revenue) sells transceivers and components into AI datacenters, and coherent modules, line cards, amplifiers and optical circuit switches into datacenter interconnect ("scale-across") and telecom. **Industrial** sells lasers, optics and materials into semiconductor capital equipment, display, precision manufacturing, instrumentation and newer areas (AI-server board drilling, fusion, quantum, thermal management).

The thesis in one line: AI datacenters are moving from copper to optics, first between racks and then inside them, and Coherent owns the scarce input (InP lasers) plus the manufacturing scale to turn it into modules. The counter-thesis: module assembly is a lower-margin, crowded business led by Chinese vendors; the buildout is consuming cash; and in-rack optics revenue is still mostly 2027–2028.

**Thesis pillars → owners:** (1) in-rack optics adoption → CO3; (2) end-market growth and profit → CO1; (3) supply → CO4; (4) LTAs → CO5; (5) transceiver growth and position → CO2 / CO10; (6) roadmap → CO6; funding → CO7; margin → CO8; delivery against commitments → CO9.

---

## COHR Reporting Structure — Definitions

Definitions only. Reads live in the owning section.

| Term | Definition (Coherent) | Owner |
|---|---|---|
| **Fiscal calendar** | FY ends June 30. Q1 = Sep quarter, Q2 = Dec, Q3 = Mar, Q4 = Jun. Reports early Nov / early Feb / early May / mid-Aug. Lumentum's quarters end within days of Coherent's. | CO9 / CO10 |
| **Two markets = two segments** | Since July 1, 2025: Datacenter & Communications and Industrial. Prior periods recast. From FY27 some activity moved from Industrial to Datacenter & Communications ($141.4M of goodwill reassigned [10-Q]) — check whether prior-year comparatives were recast before computing any segment growth. | CO1 |
| **Datacenter vs Communications** | A split given only on the call, as growth rates, not dollars. Never back-solve dollars from the two growth rates; the system is ill-conditioned and the rates have not reconciled to the segment total (Reference Anchors). | CO1 |
| **Scale-across** | Datacenter-to-datacenter links. Sits inside **Communications**, so Communications growth is mostly AI-driven, not telecom. Products: pump lasers, ZR / ZR+ modules, line cards, amplifiers, ROADMs, multi-rail systems. | CO1 |
| **Scale-out / scale-up / scale-in** | Scale-out: between racks (pluggable transceivers today, CPO switches next). Scale-up: inside a rack or pod, accelerator to accelerator (copper today). Scale-in: chip to chip. | CO3 |
| **CPO / NPO** | Co-packaged optics: the optical engine sits on the switch or accelerator package. Near-packaged optics: the engine sits on the board next to it, serviceable and multi-sourced. Coherent sells the light source and passives into both, not the packaged engine as a whole unless stated. | CO3 |
| **PhotonLink** | Coherent's name for its integrated-optics product set for CPO, NPO and chip-to-chip: high-power CW lasers, laser modules, isolators, coolers, fiber assemblies, connectors, VCSELs. A **revenue category defined by management** — record what is in it each print; a category that widens flatters the ramp. | CO3 |
| **Pro forma growth** | Growth excluding the aerospace and defense business (sold Sep 2, 2025) and the Munich tools division (sold Jan 30, 2026). The release gives the rate, not the dollar base. The gap closes after the March 2027 quarter. | CO1 / Appendix |
| **Segment profit** | 10-Q measure before corporate and centralized costs, share-based compensation, restructuring, integration costs and amortization. Not comparable with non-GAAP operating income; use it for segment direction and segment IOMA only. | CO1 |
| **LTA** | Long-term agreement. Management's description: runs to about the end of the decade, with rising annual supply commitments, pricing terms, minimum demand and an up-front payment [Call]. Terms are not filed; classify each figure (CO5). | CO5 |
| **Contract liabilities** | Where up-front customer payments land (other accrued liabilities and other liabilities) [10-Q]. | CO5 |
| **Headline cash vs usable liquidity** | Management's cash figure includes restricted cash, most of it inside the 75%-owned Silicon Carbide LLC. | CO7 |
| **Leverage** | Company-defined ratio quoted on the call. Also compute net debt (ex-restricted cash) ÷ trailing-twelve-month non-GAAP operating income plus depreciation, labeled derived. | CO7 |

**Anti-hardcoding rule.** Sections describe what to look for. Speed nodes, engagement counts, customer names and dollar milestones are captured at runtime; durable named franchises are listed in the Appendix.

---

## CO1. End-Market Scoreboard (Yi pillar 2 — renders in the core 3d slot)

One table, built from three documents. Core 3d does not render a second one.

| Line | This Q $ | QoQ | YoY reported | YoY pro forma | Segment profit $ | Segment margin (Δ bps YoY) | Segment IOMA | Source |
|---|---|---|---|---|---|---|---|---|
| **Datacenter & Communications** | | | | | | | | PR / 10-Q |
| ↳ Datacenter (transceivers, components, in-rack optics) | growth only | | | | — | — | — | Call |
| ↳ Communications | growth only | | | | — | — | — | Call |
| ↳↳ of which scale-across | $ if given | | | | — | — | — | Call |
| ↳↳ of which telecom (residual wording) | wording | | | | — | — | — | Call |
| **Industrial** | | | | | | | | PR / 10-Q |
| Corporate and centralized costs | | | | | | | | 10-Q |
| **Consolidated** | | | | | non-GAAP OI | OM | IOMA (core 3c) | PR |

**Rules.**
- **Reconciliation test, every print.** Weight the Datacenter and Communications growth rates and compare with the reported segment rate. If the sub-lines cannot produce the total, say so, name the likely cause (pro forma basis, a recast, a third bucket, transcription) and do not grade the split until it reconciles.
- **Communications is two businesses.** Report scale-across separately whenever a number is given; grade "telecom" only on explicit wording. A quarter where Communications outgrows Datacenter is an AI-interconnect read, not a telecom recovery.
- **Operating income by end market exists only at segment level.** Segment profit and segment IOMA come from the 10-Q. Segment IOMA = Δsegment profit ÷ Δsegment revenue, YoY. When a segment's revenue falls, write "n/m" and show the margin change in bps instead.
- **Industrial is graded pro forma** until the divestitures anniversary (Definitions). A reported decline that is flat pro forma is not weakness.

**Industrial sub-market ledger** (no dollars are disclosed; record direction and wording, and record silence).

| Sub-market | Direction this Q (up / flat / down / not mentioned) | Management wording | Bookings signal | External cross-read |
|---|---|---|---|---|
| Semiconductor capital equipment (lasers, optics, materials) | | | | WFE peers' orders (CO10) |
| Display (excimer annealing) | | | | OLED capex cycle |
| Precision manufacturing / materials processing | | | | PMIs, machine-tool orders, IPG / Trumpf |
| Instrumentation and life sciences | | | | instrument makers' orders |
| AI infrastructure inside Industrial (CO₂ lasers and ZnSe optics for server-board drilling) | | | | PCB makers' capex |
| Emerging: fusion, quantum, thermal management (Thermadite) | | | | CO6 owns the stage |
| Silicon carbide (Silicon Carbide LLC) | | | | EV / power-device demand |

**Reads (this section owns end-market growth).**
- **Three consecutive mentions rule.** A sub-market that drops out of the prepared remarks for two prints is recorded as "dropped" and carried to core 3h.
- **Industrial segment margin vs Datacenter & Communications.** At authoring Industrial's segment margin was the higher of the two. Mix shift toward Datacenter & Communications therefore does not lift margin by itself; CO8 owns the consequence.
- **Datacenter & Communications incremental margin vs average.** Segment IOMA above the segment's average margin = operating leverage is real in the growth engine. Segment IOMA at or below average = growth is arriving at flat unit economics (module mix, ramp costs, depreciation).
- **Geography.** Track China (by customer headquarters) as a share of revenue and its growth; a rising China share inside a US-export-controlled product set is a 3j flag (CO12).

---

## CO2. Transceiver Engine — Growth and Position (Yi pillar 5)

| Speed node | Status this Q (ramping / growing / peaking / declining) | Customers (count or names given) | Pricing wording | What to capture |
|---|---|---|---|---|
| 800G (100G per lane) | | | | Still growing? Management's horizon for peak |
| 1.6T (200G per lane) | | | | Number of customers in volume; share of datacenter growth; yield wording |
| 3.2T (400G per lane) | | | | Demo → sampling → qualification dates (CO6 owns the stage) |
| Linear / lower-power variants and new form factors | | | | Whether Coherent leads, follows or skips |

**Growth-vs-capacity test (owned here).** Management's claim: transceiver revenue tracks InP capacity with about a one-quarter lag. Each print, set Datacenter growth (QoQ and YoY) beside the InP output index from CO4, lagged one quarter.
- Revenue growth ≈ lagged capacity growth → the constraint claim is consistent.
- Revenue growth well **below** lagged capacity growth → capacity is not the binding limit (another component, qualification, demand, or output going to merchant laser sales or inventory). Say which the documents support.
- Revenue growth **above** capacity growth → more external lasers bought in; expect gross-margin cost (CO8).

**Position.** Coherent does not disclose transceiver dollars or share. Record only what it claims (customer count at a node, "leading", design wins), then go to CO10 for the peer comparison. Annual anchor: the LightCounting vendor ranking (third-party, labeled), updated each May.

**Reads.**
- **Tide vs share.** Coherent's Datacenter growth against the growth of InnoLight, Eoptolink and Lumentum (CO10d). Growing fast but slower than the leaders is share loss at the module level unless capacity explains all of it.
- **Module vs component mix.** Coherent sells both finished transceivers and the lasers inside competitors' transceivers. If management frames laser allocation between its own modules and merchant sales, record it — it decides both share and margin.
- **Pricing.** "Pricing optimization" is management's phrase for price increases on differentiated parts. Record whether it is still cited, for which products, and whether peers report price declines at 800G (CO10).
- **Customer concentration** is in the 10-K only; update yearly and whenever the 10-Q names a 10% customer.

---

## CO3. In-Rack Optics — CPO / NPO / PhotonLink Stage Ladder (Yi pillar 1)

**Stage ladder (owned here).**

| Stage | Meaning | Evidence required |
|---|---|---|
| **A0** | Technology shown | Trade-show demo, paper, product launch |
| **A1** | Customer engagement | Named or counted engagements, sampling |
| **A2** | Commitment | Design win or LTA signed, with product scope |
| **A3** | First revenue | Management says revenue was recognized in the quarter |
| **A4** | Run-rate | A quarterly dollar figure or floor is disclosed |
| **A5** | Material | Above 10% of Datacenter & Communications revenue, or separately reported |

Credit a stage only on primary disclosure. A count of engagements never moves a lane past A1.

| Lane | Light source | Stage this Q | Stage prior Q | Management's date for the next stage | Slip vs prior date |
|---|---|---|---|---|---|
| Scale-out CPO (switches) | InP high-power CW laser | | | | |
| Scale-up CPO | InP high-power CW laser | | | | |
| Scale-up NPO | InP CW laser | | | | |
| Scale-up NPO, VCSEL-based | Multi-core VCSEL | | | | |
| Scale-in, chip-to-chip | VCSEL / other | | | | |

**Revenue milestones** (the dated ones also sit in CO9; this table holds the PhotonLink detail).

| Item | Prior statement | This Q | Read |
|---|---|---|---|
| PhotonLink revenue this quarter ($ or wording) | | | |
| Next-quarter PhotonLink floor | | | |
| Run-rate target and deadline | | | |
| What is inside "PhotonLink" this quarter (product list) | | | scope widened / unchanged |
| Engagement counts by lane | | | |
| Content-per-chip claim and how much customers actually take (all / subset) | | | |

**Reads (this section owns adoption).**
- **Adoption is A3 and above.** Summarize the quarter as: lanes at A3+, dollars disclosed, and the nearest dated step. Everything below A3 is pipeline.
- **Slip log.** Compare every date with the date given last quarter, after converting both to fiscal quarters. "Second half" becoming "late in the year or early next year" is a slip of up to two quarters; record it as one.
- **Scale-up is the thesis; scale-out is the proof of manufacturing.** Scale-out CPO revenue shows Coherent can ship the laser in volume. Whether optics replaces copper is decided in scale-up, where no revenue is expected before the dates in the ladder. Do not let scale-out dollars stand in for scale-up adoption.
- **Who gets paid.** Coherent's content is the light source and passives. The claim of content per chip assumes the full portfolio; record what management says customers take, and whether the laser is sole-sourced (management has said only one competitor exists in the highest-power CW class — a claim for CO10).
- **Adoption depends on others' roadmaps.** Cross-read, labeled third-party or peer-primary: NVIDIA and Broadcom CPO switch schedules, hyperscaler NPO programs, TSMC's optical-engine packaging timing (`tsmc.md`), Lumentum's laser and light-source-module orders. A Coherent date that moves when a customer's platform date moves is not a Coherent slip, but it is still a slip for the thesis.
- **The copper side.** The standing copper-vs-optics read lives in Yi's peer-tracking dashboard (photonics group). Cite its latest verdict here in one line; do not rebuild it.

---

## CO4. Supply Chain Tightness (Yi pillar 3)

**Capacity table.**

| Item | This Q | Prior Q | Prior-year Q | Target / deadline | Source |
|---|---|---|---|---|---|
| Internal InP output index (first disclosed base = 1.0) | | | | | Call |
| 6-inch sites in production; next site and start date | | | | | Call |
| 6-inch yield vs 3-inch (wording) | | | | | Call |
| Device records (EML, CW laser, photodiode output) | | | | | Call |
| Internal / external InP mix (wording; % if ever given) | | | | | Call |
| Substrate supply: supplier count, LTAs, coverage horizon | | | | | Call |
| Other named bottlenecks (assembly and test, ICs, passives, people, tools) | | | | | Call |
| Inventory: raw materials / work in progress / finished goods | | | | | 10-Q |
| Inventory growth QoQ vs revenue growth QoQ | | | | | derived |
| Capex unpaid in accounts payable (non-cash capex) | | | | | 10-Q |

**Tightness verdict (owned here) — one of four, with the evidence.**
- **CONSTRAINED** — management says it would ship more with more supply; output targets are being pulled in; customers pay up front for capacity; peers and suppliers say the same.
- **TIGHT** — supply language persists but output is on plan and no new bottleneck is named.
- **BALANCED** — supply language fades; lead times stable; inventory grows in finished goods.
- **EASING** — pricing wording softens, finished-goods inventory outgrows revenue, peers report laser availability, LTA prepayments stop growing.

**Tests for "we are supply-constrained".** The claim holds only if (1) Datacenter growth tracks lagged InP capacity (CO2); (2) booked-out wording extends, not shortens (CO5); (3) suppliers and peers report the same constraint (CO10 — Lumentum laser tightness, Chinese module makers locking in materials, substrate makers' lead times); (4) pricing wording stays firm (CO2). Two or more failing → downgrade the verdict and say which.

**Reads.**
- **The inventory question.** A constrained supplier should not be building inventory faster than revenue. Explain every print which bucket grew: work in progress (wafers started ahead of a ramp — consistent with constraint), raw materials (buying ahead of shortage or tariff), or finished goods (shipment timing or demand). Unexplained builds two quarters running → flag.
- **Internal mix is the hinge.** More internal lasers = more supply and lower cost. The mix has been flat while capacity doubled, which means external purchases doubled too. Track the first quarter the mix moves; CO8 links it to margin.
- **Substrates and raw materials.** InP substrate supply is concentrated in a few vendors, and indium and gallium are subject to Chinese export licensing. Record any change in supplier count, new LTAs, substrate size (3-inch vs 6-inch availability) and any export-control mention.
- **Oversupply watch.** Sum the announced InP capacity additions (Coherent's doubling, Lumentum's new fab, Chinese entrants, foundry capacity) against the demand claims. Management's stated horizon for "no oversupply" is an anchor; a shortening horizon is the signal.

---

## CO5. Long-Term Agreements and Visibility (Yi pillar 4)

**LTA ledger (owned here) — one row per agreement, kept across quarters.**

| Counterparty (named / described) | Signed / disclosed | Product scope | Headline value | Term | Commitment type | Up-front payment (prepayment / NRE; $ if given) | Revenue start | Source |
|---|---|---|---|---|---|---|---|---|
| NVIDIA | Mar 2, 2026 | multiple product families incl. CPO lasers | "multibillion" purchase commitment + capacity rights | to about 2030 | purchase commitment (binding size undisclosed) | $2B equity at $256.80 (not a prepayment) | shipping | joint release / 10-Q |
| Unnamed leading AI datacenter customer | Q1 FY27 call | PhotonLink, anchored by the 400mW CW laser | about $20B | 5 years | **unclassified — find out** | | early calendar 2028 | Call |
| Others ("multiple" each quarter) | | | | | | | | Call |

**Commitment types — classify every headline figure.** (a) **Binding minimum** / take-or-pay; (b) **forecast** attached to an agreement; (c) **capacity right** (Coherent must hold supply; customer may or may not buy); (d) **undisclosed**. Only (a) is backlog. If management does not say, write (d) and ask the question in the 3j list.

**Booked-out wording log** (append one line per print; quote the phrase).

| Print | Wording on bookings and horizon | Number given? (book-to-bill, backlog $, RPO) |
|---|---|---|
| Q2 FY26 | datacenter book-to-bill above 4x | yes |
| Q3 FY26 | orders reaching into calendar 2028; LTAs to the end of the decade | no |
| Q4 FY26 | FY27 essentially booked; purchase orders through calendar 2027 | no |
| Q1 FY27 | calendar 2027 essentially booked; customers booking calendar 2028 | no |

**Balance-sheet trace (10-Q).**

| Item | This Q | Prior Q | Change | Read |
|---|---|---|---|---|
| Contract liabilities, current + non-current | | | | |
| Revenue recognized from opening contract liabilities | | | | |
| **Co-funding ratio** = Δcontract liabilities ÷ capex | | | | derived |
| Remaining performance obligations (if disclosed) | | | | |

**Reads (this section owns visibility).**
- **Test "nearly every LTA has an up-front payment".** If true, contract liabilities should rise each quarter that new LTAs are announced. New LTAs with flat contract liabilities → the payments are small, deferred, or NRE recognized quickly. Say which.
- **Size sanity.** Convert every headline to dollars per quarter and set it against current revenue. A single agreement that averages a large fraction of today's company revenue per quarter, starting more than a year out, is either back-end loaded or a forecast. Do not add LTA headlines together.
- **A number that stopped being given is a signal.** Book-to-bill was quantified once and not since. Record each print whether any backlog figure is offered.
- **Price terms cut both ways.** LTAs fix pricing. That protects against price war and also caps "pricing optimization". Record any wording on price-down schedules.
- **Counterparty quality.** For each named or described customer, note whether its own spending is funded from cash flow or from external financing. An LTA is as good as the buyer's funding (cross-read: `ai-buildout.md` reads in the hyperscaler and neocloud modules).
- **Concentration.** LTAs raise concentration by design. Tie to the 10-K customer disclosure (CO12).

---

## CO6. Product Roadmap Ledger (Yi pillar 6)

**Stages:** R0 announced / demonstrated → R1 sampling → R2 qualified or designed in → R3 first revenue → R4 volume. One row per product; keep rows across quarters; add a row when a product is first named.

| Product | Segment | Stage this Q | Stage prior Q | Management's next date | Evidence | Slip? |
|---|---|---|---|---|---|---|
| 1.6T transceivers | D&C | | | | | |
| 3.2T transceivers; 400G-per-lane EMLs and photodiodes | D&C | | | | | |
| New pluggable form factors and linear-drive variants | D&C | | | | | |
| 6-inch InP device families (EML, CW laser, photodiode) | D&C | | | | | |
| High-power CW lasers for CPO / NPO | D&C | | | | CO3 owns the read | |
| Multi-core VCSELs | D&C | | | | CO3 owns the read | |
| Optical circuit switch (liquid-crystal; port-count generations) | D&C | | | | | |
| Multi-rail and other scale-across systems; ZR / ZR+ | D&C | | | | | |
| Thermadite thermal products; thermoelectric generators | Industrial | | | | | |
| Other newly named products | | | | | | |

**Rules.**
- **Event disclosures are out-of-cycle.** OFC (March), ECOC (September) and OCP announcements are recorded with their date and marked as event disclosures; they move a product to R0 or R1 only. Revenue stages need the print.
- **A demo is not a design win; a design win is not revenue.** Grade on the evidence column.
- **Slip log** as in CO3: convert dates to fiscal quarters and compare with the prior print.

**Reads.**
- **OCS.** Record shipments wording, sites in production, port count, the applications named (scale-across, scale-out, scale-up) and any dollar figure. Lumentum sells a competing switch and discloses OCS revenue milestones; compare in CO10.
- **Roadmap vs capacity.** Each new product draws on the same InP and GaAs lines. When management adds a ramp, ask what it displaces; fungibility between lines is limited by management's own account.
- **Industrial optionality.** Thermadite and similar items are options until R3. Keep them proportionate — one line each until revenue is disclosed.

---

## CO7. Funding Chain — Capex, Cash and Leverage (street complement, kept by Yi)

Dollar rows render in core 3f / 3g. CO7 adds these derived rows and owns the reads.

| Item | This Q | Prior Q | Prior-year Q | Read |
|---|---|---|---|---|
| Capex (cash) and capex ÷ revenue | | | | |
| Capex accrued but unpaid (accounts payable) | | | | |
| Operating cash flow; free cash flow | | | | |
| **Self-funding ratio** = operating cash flow ÷ capex | | | | |
| **Co-funding ratio** (from CO5) | | | | |
| Net new debt; which facilities; cost and maturity | | | | |
| Equity raised (incl. strategic investors) | | | | |
| Usable liquidity = cash + short-term investments − restricted cash + undrawn revolver | | | | |
| Leverage: company-defined; and derived (Definitions) | | | | |
| Capex guide (next quarter / year) | | | | |

**Reads (this section owns the funding chain).**
- **Who is paying for the capacity.** Split each quarter's capex into operating cash flow, customer prepayments, debt and equity. The healthy direction is a rising share from the first two.
- **Headline cash overstates what the parent can spend.** Strip restricted cash, name where it sits, and track cash held outside the US.
- **Subsidiary-level debt.** Facilities borrowed by foreign subsidiaries without a parent guarantee are cheap, but they tie the capacity they fund to that jurisdiction. Record the jurisdiction, currency and collateral whenever disclosed.
- **Payback test.** Trailing-four-quarter revenue added ÷ trailing-four-quarter capex. A falling ratio during a ramp is timing; a falling ratio after capacity is in service is over-build. Tie to incremental ROIC (core 3c-2), which is the verdict row for this section: turnover-led ROIC decline in a build year is expected; watch for the quarter it turns.
- **Accrued capex is next quarter's cash.** A large unpaid balance means cash capex will stay high even if orders slow.
- **Dilution and compensation.** Share-based compensation growth vs revenue growth; cash paid for employee withholding taxes; any equity issuance.

---

## CO8. Gross-Margin Bridge to 45% (street complement, kept by Yi)

Gross-margin rows render in core 3b / 3e. CO8 owns the bridge and the glide path.

**Glide path.** Required pace = (target − current non-GAAP gross margin) ÷ quarters remaining to the deadline. Compare with the trailing four-quarter average change and with the guide midpoint. State: ahead of / on / behind the required pace.

**Driver table — management's ranked list, each tested.**

| Driver (management's order) | Claim | Measurable proxy | Evidence this Q | Verdict (visible / claimed only / reversing) |
|---|---|---|---|---|
| 1. New product ramps | Higher-margin in-rack optics, OCS, scale-across | Revenue of each (CO3, CO6, CO1) as a share of D&C | | |
| 2. Full leverage of 6-inch InP | Lower cost per chip; more internal supply | Internal / external mix moving (CO4) | | |
| 3. Pricing optimization | Price to value on differentiated parts | Wording kept; peers' 800G pricing (CO10) | | |
| 4. Cost reductions | Input costs, yield, footprint | Restructuring actions, site consolidation | | |

**Headwinds to test every print.**
- **Depreciation.** Capex at a third of revenue becomes depreciation in cost of sales as lines enter service. Track depreciation ÷ revenue and construction-in-progress wording. If depreciation is rising faster than revenue, gross margin needs the other drivers to more than offset it.
- **Mix toward modules.** Finished transceivers carry lower margin than lasers sold alone. Faster transceiver growth than component growth is a mix headwind.
- **Ramp costs at a new speed node** and at each new fab start-up.
- **Price-downs** written into LTAs or forced by Chinese competition.
- **Segment margin structure** (from CO1): if the Industrial segment margin stays above Datacenter & Communications, consolidated gains must come from inside the growth segment.

**Reads.**
- **Do not compare margin levels with Lumentum** (component-heavy mix). Compare direction and bps change only (CO10b).
- **A raised target is not evidence.** Score the bridge on the proxies, not on the target.
- **Operating margin.** The May 2025 Investor Day model had an operating-margin goal as well; record whether management updates it, and read operating leverage through IOMA (Appendix).

---

## CO9. Targets Ledger (street complement, kept by Yi)

Every dated or quantified commitment, kept until it is met, missed or dropped. Status: **AHEAD / ON TRACK / AT RISK / MET / MISSED / QUIETLY DROPPED / RE-BASED**.

| Commitment | First given | Deadline as stated | Deadline as fiscal quarter | Latest evidence | Required pace from here (derived) | Status |
|---|---|---|---|---|---|---|
| First $3B revenue quarter | Q4 FY26 | by end of FY27 | Q4 FY27 (Jun 2027) | | | |
| FY27 pro forma revenue growth above 60% | Q1 FY27 | FY27 | — | | | |
| First $4B revenue quarter | Q1 FY27 | in FY28 | by Q4 FY28 (Jun 2028) | | | |
| First quarter above 45% non-GAAP gross margin | Q1 FY27 | before end of calendar 2028 | by Q2 FY29 (Dec 2028) | | | CO8 |
| Internal InP output more than doubles again | Q3 FY26 | end of calendar 2027 | Q2 FY28 | | | CO4 |
| Zurich 6-inch production start | Q4 FY26 | 1H calendar 2027 | Q3–Q4 FY27 | | | CO4 |
| PhotonLink above $100M in a quarter | Q1 FY27 | March 2027 quarter | Q3 FY27 | | | CO3 |
| PhotonLink above $250M a quarter | Q1 FY27 | before end of calendar 2027 | by Q2 FY28 | | | CO3 |
| Scale-across about double the Q1 FY27 level | Q1 FY27 | end of calendar 2027 | Q2 FY28 | | | CO1 |
| Scale-up CPO / NPO shipments | Q3 FY26 | 2H calendar 2027 (later: or early 2028) | Q1–Q3 FY28 | | | CO3 |
| Large PhotonLink LTA revenue start | Q1 FY27 | early calendar 2028 | Q3 FY28 | | | CO5 |
| Industrial returns to growth | Q1 FY27 | Q2 FY27 | Q2 FY27 | | | CO1 |
| Thermadite revenue ramp | FY26 | 2H calendar 2027 | Q1–Q2 FY28 | | | CO6 |

**Rules.**
- **Required-pace arithmetic** on every revenue target: the compound quarterly growth needed from the latest actual, and from the next-quarter guide midpoint.
- **Re-basing detection.** Watch for a deadline moving between "fiscal" and "calendar", "by" becoming "in", a pro forma definition changing, or a floor ("above") becoming a point. Any of these → status RE-BASED, with both wordings quoted.
- **Superseded targets stay in the table** (for example the earlier gross-margin goal), marked with what replaced them.
- **Market-size claims are not commitments.** Keep them in Reference Anchors and record changes in core 3h.

---

## CO10. Cross-Examination — Peers, Substitutes, Suppliers, Customers (claim-check method)

This section exists because management commentary is not evidence. It owns all peer data and all attribution verdicts.

### CO10a. Peer document intake (extends core Step 0)

| Lens | Who | Required | Calendar alignment | Basis |
|---|---|---|---|---|
| **Vertically integrated optics** | **Lumentum** (required while it reports separately; after the Marvell deal closes, Marvell's optical disclosure via `mrvl.md`) | release | quarters end within days of Coherent's | USD; Components vs Systems |
| **Chinese module makers** | **InnoLight (300308.SZ)** and **Eoptolink (300502.SZ)** (required); TFC, Accelink optional | quarterly reports (late Oct / late Apr / late Aug) | calendar quarters | RMB; whole company |
| **Other Western optics** | Applied Optoelectronics, Fabrinet (contract manufacturer — a volume read, not a competitor), Ciena and Nokia optical for scale-across | releases | label offsets | USD |
| **Substitute: copper** | Credo (active electrical cables only), Astera Labs (copper signal conditioning only), Amphenol (datacom line) | latest read from Yi's peer-tracking dashboard | — | see dashboard caveats |
| **Suppliers** | DSP vendors Marvell and Broadcom (`mrvl.md`, `avgo.md`); InP substrate makers | releases | label | — |
| **Customers** | Hyperscaler capex and NVIDIA networking via their modules | latest | — | — |
| **Industrial** | WFE makers' orders; laser peers (IPG, MKS, Trumpf, nLIGHT) | latest | — | — |

Peer primary documents are primary sources for the peer. A missing same-quarter document → use the latest in Reference Anchors and label every cell **"stale — [period]"**.

### CO10b. Definitional crosswalk

| Concept | Coherent | Lumentum | InnoLight / Eoptolink |
|---|---|---|---|
| Comparable revenue line | Datacenter (growth only) and D&C segment ($) | total; Components vs Systems | total company (almost all modules) |
| Currency | USD | USD | RMB — compare growth rates; convert only for share-of-sum, at the quarter-average rate, labeled |
| Margin | non-GAAP gross margin; segment profit | non-GAAP gross and operating margin | statutory gross margin |
| Product mix | modules + components + systems | components-heavy; modules in Systems | modules |

**Rule:** compare **growth rates and bps changes**, never margin levels.

### CO10c. Claim ledger (owned here)

| Claim (who said it) | Type (credit / blame) | Metric and size | Testable prediction ("if true, we should also see…") | Evidence by lens (peers / substitutes / suppliers / customers / macro) | Size check | Verdict |
|---|---|---|---|---|---|---|

**Verdict scale:** Corroborated / Partly corroborated / Unverified / Contradicted.

**Standing claims to re-test every print (seeded Q1 FY27):**
1. **"InP is our main constraint, and transceiver growth follows InP capacity."** Test with CO2's lag test and with peers' constraint language.
2. **"Calendar 2027 is essentially booked."** Test against contract liabilities (CO5), peers' booking horizons, and customers' capex guides.
3. **"Copper-to-optical conversion is a technology trend independent of datacenter demand."** Test against the copper names. Seed: copper suppliers were still growing at triple-digit rates in the same period, so through 2026 both were rising together — conversion in scale-up is **not yet visible in revenue**.
4. **"Margin expansion comes from pricing and cost improvements."** Test tide vs company-specific: are InnoLight, Eoptolink and Lumentum margins moving the same way?
5. **"No significant InP EML oversupply through calendar 2028."** Test against the capacity sum in CO4 and peers' pricing.
6. **"The Marvell–Lumentum combination strengthens our position as an independent supplier."** Test against customer behaviour: new LTAs, second-sourcing statements, and whether DSP supply from Marvell or Broadcom changes.
7. **"Only one competitor exists in the highest-power CW lasers."** Test against Lumentum's and Chinese laser makers' product announcements.
8. **"Industrial returns to growth, led by semiconductor equipment."** Test against WFE makers' order commentary and laser peers.
9. **Position (analyst's standing test).** Seed: in the September 2026 quarter Coherent's Datacenter line grew about 85% YoY against about 172% at InnoLight, 137% at Lumentum and 80% at Eoptolink. Fast, but not the fastest — **tide, not share**, unless capacity explains the gap.

**Recurring-excuse rule:** the same external driver cited for three or more consecutive quarters without peer or supplier corroboration is reclassified as company-specific.

### CO10d. Relative-spread table

| Spread (Coherent minus peer, YoY growth, pts) | This Q | Prior Q | 4Q trend |
|---|---|---|---|
| Datacenter growth − InnoLight revenue growth | | | |
| Datacenter growth − Eoptolink revenue growth | | | |
| D&C segment growth − Lumentum revenue growth | | | |
| Communications growth − Lumentum Systems growth (label the mismatch) | | | |
| Non-GAAP gross-margin change, bps YoY: Coherent vs each peer | | | |

**Read:** a narrowing gap to InnoLight as InP capacity doubles would be the cleanest proof that the constraint was capacity and not competitiveness. A gap that stays wide after capacity arrives is a share problem.

**Relationship to Yi's standing optics reads.** Three reads are maintained outside this module, in the peer-tracking dashboard's photonics group: copper vs optics in scale-up; optics growth across Coherent, Lumentum and others; Western vs Chinese transceiver sales. CO10 cites their latest verdicts and feeds them Coherent's new quarter; it does not duplicate their charts.

---

## CO11. Guidance Annotations for Core 3e (no separate table)

Coherent guides **next quarter only**, non-GAAP: revenue range, gross-margin range, total operating-expense range, tax-rate range, EPS range. It gives no full-year dollar guide — only a full-year pro forma growth floor and milestone quarters (CO9).

| Row in 3e | Form | Note |
|---|---|---|
| Revenue | $ range | Compute implied QoQ and YoY; add the pro forma YoY when the prior year held divested revenue |
| Non-GAAP gross margin | % range | Apply the CO8 glide path before grading |
| Non-GAAP operating expenses | $ range | |
| **Implied non-GAAP operating income** | derived: revenue × gross margin − operating expenses | Low pairs low revenue, low margin, high expenses; high pairs the reverse. Label "implied" |
| Tax rate | % range | Non-GAAP normalized rate; GAAP rate has been a benefit — never mix |
| Non-GAAP EPS | $ range | Check against the implied operating income and share count |
| FY pro forma growth floor; milestone quarters | qualitative | Not plotted (core 2b rule); tracked in CO9 |

- **Forward IOMA** uses the implied operating income, labeled "forward IOMA (implied, non-GAAP)". Compare with trailing IOMA and with the Datacenter & Communications segment IOMA.
- **Beat cadence.** Record where actuals land in the guided range on revenue, gross margin and EPS. At authoring the pattern was revenue near the top and EPS above the top. A print inside the range on revenue while the stock is priced for the top is a miss in effect — say so without importing consensus numbers unless the documents give them.
- **Guide quality.** A revenue raise with a flat gross-margin range means volume without mix; a raise in both is the high-quality version.

---

## CO12. COHR-Specific Prompts for the Core 3j Sweep

Fold into the single 3j list. Items with an owner above are not repeated here.

- **Customer concentration** — 10-K disclosure of 10%+ customers; any 10-Q update; direction year on year.
- **NVIDIA** — shareholder, LTA customer and platform-setter at once. Capture stake changes after the lock-up, new product scope, and any circularity (a customer funding the supplier that sells to it).
- **Marvell–Lumentum** — deal timeline and regulatory steps; what Coherent says about DSP supply (module makers buy DSPs from merchant vendors, chiefly Marvell and Broadcom, and Marvell would own Coherent's closest laser competitor); customer reactions.
- **China** — revenue by customer headquarters; manufacturing footprint; the BIS inquiry into past Huawei sales; export-control changes on optical parts or on indium / gallium materials; tariff refunds.
- **Silicon Carbide LLC** — noncontrolling interest, the restricted cash held there, losses attributable to partners, and any strategic change.
- **Portfolio actions** — remaining held-for-sale entity, new divestitures or site closures, restructuring plan charges and savings.
- **Customers' funding and build constraints** — datacenter financing, power and permitting delays cited by management or analysts.
- **Tax** — GAAP tax benefit drivers and the normalized non-GAAP rate; changes in reinvestment assertions.
- **Leadership and board** — CEO, CFO, segment heads, technology leaders.
- **Q&A disclosures and refusals** — the unnamed LTA customer, the internal / external mix, backlog numbers: record what was asked and declined.

If none surface, write "no Coherent-specific overlay items this quarter."

---

## CO13. COHR Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table and a two-sentence close. Each row: verdict, one line of evidence, the section that holds it.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. In-rack optics adoption — lanes at first revenue or beyond; dollars disclosed; any date slipped? | | | CO3 |
| 2. End-market growth and profit — Datacenter, Communications (scale-across vs telecom), Industrial pro forma; segment margins and segment IOMA | | | CO1 |
| 3. Supply tightness — verdict (CONSTRAINED / TIGHT / BALANCED / EASING); InP output vs plan; inventory explained? | | | CO4 |
| 4. LTAs and visibility — new agreements classified; contract liabilities up or flat; booked-out wording longer or shorter | | | CO5 |
| 5. Transceiver growth and position — growth vs lagged capacity; spread to InnoLight, Eoptolink, Lumentum: tide or share | | | CO2 / CO10 |
| 6. Roadmap — products that advanced a stage; slips | | | CO6 |
| 7. Funding chain — self-funding and co-funding ratios; leverage; usable liquidity | | | CO7 |
| 8. Gross-margin glide path — ahead / on / behind; which drivers are visible | | | CO8 |
| 9. Commitments — count by status; anything re-based or dropped | | | CO9 |
| 10. Claims — which management explanations were corroborated, which contradicted | | | CO10 |

**Close (two sentences):** first, whether the quarter moved the thesis that optics is replacing copper inside the rack, or only confirmed that between-rack demand outruns supply. Second, the single item most likely to change the read next quarter, and the date it is due.

---

## Appendix: IOMA & ROIC Conventions, Trend Charts, Valuation Hook & Durable Franchises

**IOMA conventions for COHR (owned here; render in core 3c-1 and 3e):**
- **Default:** non-GAAP operating income ÷ revenue, YoY, reported basis. Label "IOMA (non-GAAP)".
- **Pro forma note.** While a divestiture sits in the prior-year quarter, reported ΔRevenue understates underlying growth and IOMA is overstated. The release gives no pro forma operating income, so state the direction of the bias; do not estimate a pro forma IOMA.
- **Segment IOMA** on 10-Q segment profit (CO1). Lead with Datacenter & Communications. Segment profit excludes corporate costs and share-based compensation, so segment IOMA is not comparable with consolidated IOMA; compare each with its own average margin.
- **GAAP variant on request.** The prior-year GAAP quarter can hold divestiture gains or impairments; remove them (core 3c-2 one-time rules) before computing "IOMA (GAAP, normalized)".
- **Forward IOMA** on implied operating income (CO11).

**ROIC notes (core 3c-2; module rows):**
- **One-time items:** remove gains and losses on business sales and impairments of held-for-sale assets. **Restructuring and "integration, site consolidation and other" have appeared every quarter** → recurring under the core guardrail; leave them in and say so.
- **Tax:** the GAAP rate has been a benefit, outside the core's 10–35% band → use the company's 19% normalized rate if still disclosed, otherwise the 21% US statutory rate. Name the source.
- **Invested capital:** restricted cash is cash — exclude it with the rest. Goodwill and acquired intangibles are large → add the **ex-goodwill and acquired intangibles** row. Add back held-for-sale impairments booked between the two balance-sheet dates.
- **Build-year reading.** Capital in construction earns nothing yet. Add a row **"ROIC ex-construction in progress"** when the 10-K / 10-Q gives the balance; otherwise note it. Incremental ROIC is the row CO7 scores.
- **Noncontrolling interest:** NOPAT is before the partners' share of Silicon Carbide LLC; note the loss attributable to them.

**Operating trend charts (adds to the core 2b grid, after the standard items):** Datacenter & Communications revenue (YoY growth) · Industrial revenue (YoY growth) · capex (% of revenue; set `secondary` accordingly) · contract liabilities (level). Five quarters each, from the releases and 10-Qs. The standard grid runs on the non-GAAP basis, which is the basis Coherent guides.

**Valuation hook (for the universal valuation module):** enterprise value = market cap + total debt + noncontrolling interest − usable cash (exclude restricted cash). Track P/E on non-GAAP EPS and on EPS after share-based compensation, EV ÷ annualized revenue of the guided quarter, and the price implied by the $3B and $4B quarter targets at the current margin and at the 45% gross-margin target. Reverse framing: what in-rack optics revenue the price requires by FY29, set against the CO3 ladder.

**Named durable franchises (track explicitly; capture generations and counts at runtime):**
- Coherent: 6-inch InP platform (Sherman, Järfälla, Zurich), EML / CW laser / photodiode families, VCSEL arrays, PhotonLink, optical circuit switch, multi-rail, ZR / ZR+ modules, Thermadite, excimer annealing, Silicon Carbide LLC.
- Counterparties: NVIDIA (investor and LTA customer), Denso and Mitsubishi Electric (SiC partners).
- Competitors and cross-reads: Lumentum (and Marvell, its agreed acquirer), InnoLight, Eoptolink, TFC, Accelink, Applied Optoelectronics, Fabrinet, Broadcom, Credo, Astera Labs, Amphenol.
- Events: OFC (March), ECOC (September), OCP Global Summit (October).

---

## CO-FW. Coherent Filing Watch (applies `filing-check.md` F-6)

**Filing pass only.** This block is not rendered in the earnings report. `filing-check.md` F-6 renders it when the 10-Q / 10-K is read; each row names the section whose read it updates.

The Coherent module already requires the 10-Q for CO1, CO5 and CO7 and marks them "pending 10-Q" when it is not out. The filing pass is that refresh; these rows say what to bring back.

| Watch item | Where it sits in the filing | Feeds | What would change the read |
|---|---|---|---|
| Segment profit by segment, and corporate and centralized costs | Segment reporting note | CO1 segment profit and segment IOMA | Completes the pending half of CO1. Segment margin moving against the direction the call described |
| Contract liabilities (current and non-current); remaining performance obligations if disclosed | Balance-sheet detail; revenue note | CO5 balance-sheet trace | Up-front payments growing with new LTAs = agreements backed by cash. New LTAs announced with flat contract liabilities = headline without funding |
| Inventory split — raw materials, work in progress, finished goods | Inventories note | CO4 tightness verdict; core 3f-2 | Work in progress leading is consistent with a constrained supplier. Finished goods outgrowing revenue points toward easing |
| Capex unpaid in accounts payable; purchase commitments | Supplemental cash-flow information; commitments note | CO7 capex and self-funding ratio | Unpaid capex rising: cash capex understates the build and the next quarters' cash outflow |
| Debt facilities — new borrowings, subsidiary-level facilities, guarantees, maturities, covenants | Debt note; subsequent events | CO7 leverage | More borrowing outside the parent guarantee; covenant changes |
| Restricted cash and the entity holding it | Cash / liquidity disclosure | CO7 headline vs usable liquidity | Usable cash falling while the headline figure holds |
| Geography by customer headquarters; 10% customers (10-K, or any 10-Q mention) | Segment / geography note; concentration disclosure | CO1 geography; CO12; core 3d-2 | A 10% customer named in a 10-Q; a shift in the China share |
| Customer agreements with equity, purchase commitments or capacity rights — the terms as filed | Equity note; exhibits | CO5 LTA ledger and commitment classification | Filed terms that move an LTA between binding minimum, forecast and capacity right |
| Export-control and other regulatory matters — status and any loss estimate | Contingencies note; risk-factor changes | CO12 (core 3j) | A loss estimate appearing; wording moving from inquiry to proceeding |
