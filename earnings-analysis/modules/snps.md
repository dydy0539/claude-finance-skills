# Synopsys (SNPS) — Company-Specific Module

Read this module when analyzing Synopsys earnings. It extends the core earnings-analysis skill around Yi's three stated priorities:

1. **Competitive position against the other two major EDA vendors — Cadence and Siemens EDA — segment by segment** (EDA software, hardware-assisted verification, design IP, simulation & analysis).
2. **The weak spots** — how the businesses and exposures that have underperformed (design IP above all) are doing, and whether each is recovering, stuck, or relapsing.
3. **Delivery against the September 30, 2026 Investor Day** — the FY27 guide and the FY26E–FY30E long-term targets.

**Organizing principles.**
- **Strip the deal and the divestitures before crediting growth.** Ansys (closed July 17, 2025) and four divestitures (Optical Solutions, PowerArtist, Processor IP, Software Integrity) move every YoY comparison through Q3 FY26. No segment growth is credited to Synopsys until the inorganic and divestiture effects are removed (SN1).
- **Share claims need evidence, not adjectives.** "Leadership", "win rate" and "record" are management's words. Competitive verdicts are earned from same-period relative growth spreads, named competitive displacements, foundry certifications and labeled third-party share data (SN2).
- **Management attributions are hypotheses.** Explanations for weakness ("China restrictions", "a major foundry customer", "transitional year") and for strength ("AI-driven complexity", "Multiphysics Fusion") are tested against Cadence, Siemens and independent data with the claim-check method (SN2f).
- **The Investor Day is the yardstick.** Each print is scored against the FY27 guide and the FY30 targets, and every re-framing of a target is logged (SN4).

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table and interpretive point is written **once**, in its owning section; every other section cites it by ID ("per SN2").

| Topic | Owner | Everyone else |
|---|---|---|
| Reporting terms: segments, product groups (EDA / Ansys / IP from the supplement), the FY27 product-group change, Ansys contribution, organic bridge items, revenue types, backlog, Factory 1 / Factory 2, non-GAAP items, fiscal calendar offset vs peers | **Definitions table** | cite the rule, never restate it |
| Segment and sub-line revenue, organic bridge, revenue-type mix, geography, backlog | **SN1** (renders in core 3a / 3d slots) | SN2 and SN3 cite it |
| Peer intake, segment-by-segment crosswalk, arena panels (one per competitive arena), evidence ladder for share claims, relative-spread table, margin spread vs Cadence, claim ledger, independent share data | **SN2** — the centerpiece | every section cites SN2 verdicts; none re-argues them |
| Weak-spot register (design IP, China, Intel / foundry, Ansys organic growth, hardware cyclicality, margin gap), IP deep-dive tables, Factory 2 customer ledger, disclosure-retreat log | **SN3** | SN4 cites IP and synergy rows; SN8 scores it |
| Investor Day scorecard (FY27 guide, FY30 targets, implied required path), Ansys synergy ledger, commitments ledger, re-framing log, "temporary" clocks, credibility score | **SN4** | SN5 annotates guidance with it; SN8 scores it |
| Guidance annotations, guide path, Q4-implied math, forward IOMA, beat-and-raise quality | **core 3e**, annotated per **SN5** | — |
| Segment margins, GAAP-to-non-GAAP gap, SBC, restructuring, deleveraging and buyback pace | **SN6** (extra rows on core 3b / 3f / 3g) | — |
| Catch-all / bottom line | **core 3j** with SN7's prompts / **SN8 replaces core Step 4** | — |
| IOMA and ROIC conventions (render in core 3c), valuation hook, durable named franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Reference Anchors — last updated after Q3 FY26 (quarter to Jul 31, 2026; reported Aug 26, 2026), the Sep 30, 2026 Investor Day, and Cadence Q3 2026 (reported Oct 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Source tags: **[PR]** Synopsys earnings release (8-K Ex. 99.1); **[Call]** earnings call — captured from third-party transcript renderings, **RE-VERIFY against the primary transcript** (MarketScreener) before relying on them; **[ID]** Investor Day release / presentation; **[10-K] / [10-Q]**; **[Peer]** peer primary document; **[3P]** third-party, labeled; **(derived)** computed here.

**FY2025 [10-K]:** revenue $7,054.2M (+15%). Design Automation $5,302.3M (+25.6%, Ansys-driven), adjusted segment margin 42% (FY24 39%). Design IP $1,751.8M (−8.1%), adjusted segment margin 24% (FY24 38%). Total adjusted segment margin 37% (FY24 39%). China $814.3M = 11.5% of revenue (FY24 $989.5M, 16.1%); call: China −18%, −22% ex-Ansys [Call]. Korea $947.0M (FY24 $773.0M). The 10-K splits geography only into US / Europe / China / Korea / Other. **No customer above 10% of revenue in FY25** (FY24: one unnamed customer "including its subsidiaries" 12.6%; FY23 13.5%). FY25 IP headwind language: "weaker than expected demand from a major foundry customer" (unnamed; "Intel" is market inference only). Backlog ~$11.4B at Oct 31, 2025 incl. $2.0B non-cancellable FSA commitments; ~45% of backlog ex-FSA recognized within 12 months. Headcount ~28,000 (Q1 FY26 ~26,750; Q3 FY26 ~25,345 [supplement]).

**FY26 quarters [PR / supplement / prepared remarks]:**

| Line | Q1 FY26 (Nov–Jan) | Q2 FY26 (Feb–Apr) | Q3 FY26 (May–Jul) |
|---|---|---|---|
| Revenue ($M) / prior-year | 2,408.8 / 1,455.3 | 2,276.0 / 1,604.3 | 2,476.8 / 1,739.7 |
| Design Automation ($M) / adj. margin | 2,001.8 / 47.3% (PY 39.7%) | 1,821.8 / 43.3% (PY 40.9%) | 2,003.0 / 45.2% (PY 44.5%) |
| Design IP ($M) / YoY / adj. margin | 407.0 / −6% / 16.2% (PY 29.1%) | 454.2 / −6% / 24.4% (PY 31.2%) | 473.8 / +11% / 26.5% (PY 20.1%) |
| Ansys contribution ($M) | 885.6 [supplement; Ansys's calendar-Q4 seasonal peak] | 652.4 (incl. 12.5 channel gross-up) | ≈711 [Call] |
| EDA product group ($M) / YoY | 1,098.8 / +12.3% (derived; prior year includes divested OSG) | 1,162.4 / +8.3% ("slightly over 8%", HAV-led) | +8.5% vs a 16% comp [Call; OSG basis — RE-VERIFY]; $ from supplement |
| Non-GAAP op margin | 42.1% | 39.5% | 41.6% |
| Non-GAAP EPS / GAAP EPS | 3.77 / 0.34 | 3.35 / 0.09 | 3.91 / 2.84 (incl. Processor IP gain) |
| FCF ($M) | ≈822 | ≈575 | 746 |
| Backlog | $11.3B | $11.0B | $10.9B (Processor IP divested) |
| China revenue ($M) / % of revenue / prior-year | 211.1 / 9% / — (ex-Ansys "declined slightly") | 240.4 / 10% / 157.5 | 255.5 / 10.3% / 247.3 |
| Recurring revenue share | 84% | 83% | RE-VERIFY |

**FY26 guide path:** Dec 2025 initial revenue $9.56–9.66B, non-GAAP EPS $14.32–14.40 [3P — RE-VERIFY against the Q4 FY25 release] → Feb (Q1) [PR]: revenue $9.56–9.66B held, non-GAAP EPS $14.38–14.46 → May (Q2): $9.63–9.71B, EPS $14.72–14.80, Ansys $2.96B → Aug (Q3): **$9.69–9.74B, non-GAAP OM ~41.5%, EPS $15.04–15.10, OCF ~$2.8B, FCF ~$2.6B, capex ~$225M, Ansys ~$2.98B** (incl. ≈$60M channel accounting change; FY26 lost revenue ≈$110M from OSG and PowerArtist, ≈$40M from Processor IP). Q4 FY26 guide: revenue $2.53–2.58B, non-GAAP expenses $1.45–1.48B, non-GAAP EPS $4.10–4.16. Q3 call commitments: double-digit organic EDA growth in Q4 and FY26; IP grows sequentially in Q4.

**Q3 FY26 call color [Call]:** record HAV quarter, 12 new and 66 repeat HAV customer wins; >95% of PCIe 7 opportunities won; 25 LPDDR6 wins YTD; die-to-die revenue on pace to double, >100 cumulative wins; USB IP $2B lifetime bookings; non-AI design starts "stabilized" in the last two quarters, AI design starts accelerating; Multiphysics Fusion launched (validated by NVIDIA, Cisco, MediaTek, Samsung Foundry), contributes to EDA growth from FY27; >30 agentic AI customer engagements; Korea ≈20% of revenue (analyst figure, not confirmed by management).

**Investor Day, Sep 30, 2026 [ID — press release + deck]:**
- **FY27 guide:** revenue $11.10–11.20B (≈+15%); non-GAAP expenses $6.215–6.275B; non-GAAP OM ~44.0%; GAAP OM ~20.7%; non-GAAP EPS $19.04–19.12; GAAP EPS $8.16–8.61; OCF ~$3.6B; capex ~$500M; FCF ~$3.1B; diluted shares 190–192M; 18% non-GAAP tax rate. Consensus before the guide: $10.81B / $17.81 [3P, LSEG].
- **FY26E–FY30E objectives:** revenue CAGR ~15%; EDA 13%+; S&A 10%+; Design IP 17%+; FY30 non-GAAP OM ~50%; non-GAAP EPS CAGR mid-20s (deck: FY30E EPS ≈$35); FCF CAGR mid-20s (deck: FY30E FCF ≈$6B); up to 50% of FCF returned via buybacks. FY26E base as of Investor Day: revenue ~$9.715B, OM ~41.5%, EPS ~$15.07, FCF ~$2.6B.
- **SBC path (deck):** 12.7% of revenue FY25 → ~9.8% FY26E → ~8.7% FY27E → 8% FY30E.
- **Ansys synergies (deck):** cost ~$400M run-rate by **FY27E** (originally FY28E); revenue ~$400M run-rate by **FY29E** across EDA and S&A (first wave >$100M run-rate exiting FY27 [3P, Futurum — RE-VERIFY]).
- **Factory 2 / AOIP (deck):** monetized as license + customization fee + royalty; AOIP ~$1B revenue by FY30E; royalty revenue targeted eventually to exceed license fees. AOIP customer count not disclosed.
- **AWS (Sep 30, 2026 release):** "multi-year, $1B+" agreement — application-optimized IP, EDA, S&A and agentic AI; license-plus-royalty as volumes grow; Synopsys adopts EC2 and Bedrock. Royalty start not in the release; event remarks: $1B+ is license fees only, ~14 months design-to-production, no royalty in FY27 [3P renderings — RE-VERIFY against the webcast].
- **OpenAI (GPT-Synopsys):** OpenAI pays a training subscription; customer-use revenue shared, linked to PPA improvement; share percentage not disclosed.
- **Agent monetization (deck):** three tiers — platform subscription, agent subscription, tool subscription / consumption; agents drive "5–10x more tool calls"; 50+ customer engagements.
- **FY27 forward IOMA (derived):** FY27 non-GAAP OI at midpoints ≈ $11,150M − $6,245M = $4,905M vs FY26E ≈ $9,715M × 41.5% ≈ $4,032M → ΔOI ≈ $873M ÷ ΔRevenue ≈ $1,435M ≈ **61%**.
- **FY27 product-group change (deck — RE-VERIFY):** Ansys's Semiconductor BU moves into EDA from FY27; S&A becomes the remaining Ansys plus Other; Design IP unchanged. Restated FY26 history needed before any EDA or S&A growth comparison in FY27.

**Capital and governance:** Nvidia $2.0B private placement at $414.79/share (Dec 2025). $4.3B of term loans repaid in Q1 FY26; total debt ≈$10.0B at Jul 31, 2026 (short-term $1,020M + long-term $9,017M); cash $3.6B. $2.0B buyback authorization replenished Feb 2026; $1B ASR with JPMorgan entered Oct 5, 2026 [8-K]. Elliott cooperation agreement; Jesse Cohn joined the board (Q2 FY26). Q4 FY26 report date not yet announced (FY25 precedent: Dec 10, announced Oct 30).

**Cadence [Peer — 8-K Ex. 99.1 and CFO commentary; growth by product group from call renderings, RE-VERIFY]:**

| Line | FY2025 | Q2 2026 (Apr–Jun; pairs with SNPS Q3 FY26) | Q3 2026 (Jul–Sep; pairs with SNPS Q4 FY26) |
|---|---|---|---|
| Revenue / YoY | $5.297B / +14% | $1,584M / +24% (Hexagon ≈4 pts) | $1,633.3M / +22% |
| Core EDA (incl. hardware) — mix / growth | — / +13% | 68% / +18% | 69% / +20% |
| Semi IP — mix / growth | — / ≈+25% | 15% / >+40% | 15% / +24% |
| System Design & Analysis — mix / growth | — / +13% | 17% / +37% (incl. Hexagon) | 16% / +30% (incl. Hexagon) |
| Non-GAAP op margin | 44.6% | 45.5% (PY 42.8%) | 44.1% (PY 47.6%) |
| Backlog | $7.8B (YE) | ≈$8.1B | $8.2B record; current RPO $4.2B |
| China % of revenue | 13% | 15% | 16% (PY 18%) |

Cadence FY26 guide (Oct 2026, third raise): revenue $6.387–6.417B (+21%), non-GAAP OM 44.2–45.2%, non-GAAP EPS $8.37–8.43; Q4 guide $1,695–1,725M (+18–20%). Cadence discloses only three product groups — no hardware, verification or custom/digital split; growth derived from the rounded mix % differs by ±1–2 pts from call figures (Q3 Core EDA ≈+19% derived vs +20% stated) — prefer the call figure, verified against the primary transcript. Q3 call: record hardware quarter, "another record year for hardware", "no capacity or supply chain constraints" (Q2: supply limited deliveries); IP strength "driven by deepening engagements with leading hyperscalers", Tensilica record quarter; "gaining share in almost all segments"; 16 new full-flow wins; Spectre FX displacement at 2nm; >100 active agentic AI engagements, no agent pricing; incremental margin ex-Hexagon ~54–55%; Intel not mentioned. Hexagon D&E (MSC Nastran / Adams) closed Feb 23, 2026, ≈€2.7B, ≈$160M 2026 revenue. 2027 outlook due February 2027.

**Siemens [Peer — quarterly release; EDA figures only from the call, 3P renderings — RE-VERIFY]:** EDA sits inside Digital Industries → Software and has no reported revenue line. Q2 FY26 (Jan–Mar): Software €1.6B, +14% comparable; "double-digit" growth across PLM, simulation and EDA. Q3 FY26 (Apr–Jun): Software €1.8B, +15% comparable; organic ARR €5.7B +11%; **EDA revenue >+30% YoY** [3P]; Q4 software orders guided down against a prior-year quarter with "exceptionally high EDA bookings". Q4 FY26 (Jul–Sep) results Nov 12, 2026. EDA deals: Altair (closed Mar 2025), Excellicon (2025), Precision Innovations (OpenROAD-based AI chip planning, announced Jul 20, 2026), Defacto Technologies (RTL / SoC assembly, announced Jul 21, 2026).

**Independent data [3P]:**
- **ESD Alliance EDMD, Q2 2026 (calendar Apr–Jun):** industry $5,710.8M, +12.2%; CAE +7.7%; IC physical design & verification +16.6%; PCB & MCM −15.4%; semiconductor IP +20.4% (includes Arm); services +25.1%; Americas +7.1%, EMEA +2.3%, Japan +9.3%, APAC +22.4%. Q1 2026 $5.75B, +12.7%.
- **IPnest:** 2024 design IP market $8.5B (+20%); Arm 44%, Synopsys 23%; licensing-only share Synopsys 32% vs Arm 30%; Synopsys interface share by protocol — USB 77%, MIPI 74%, PCIe 67%, DDR controller 58%, UCIe 44%, SerDes 42%. 2025 market $9.45B (≈+11%); 2025 vendor shares not captured — fill when available.
- **Share estimates:** TrendForce 2024 EDA share Synopsys 31%, Cadence 30%, Siemens 13%. SemiAnalysis (May 2026, CY25): emulation Palladium 55–60% vs ZeBu 35–40%; functional simulation VCS 45–50% vs Xcelium 40–45%; signoff timing PrimeTime >90%; physical verification Calibre >85%; synthesis Design Compiler 84–85%; IP revenue Synopsys ≈$1.7B vs Cadence >$0.7B; Siemens EDA ≈$2.2–2.5B.
- **China:** US EDA export suspension May 29 – Jul 3, 2025; Empyrean on the Entity List since Dec 2024; no confirmed new 2026 EDA rule as of Nov 1, 2026.

**Seed relative spreads (derived; SNPS Q3 FY26 vs CDNS Q2 2026 — first paired quarter):** organic EDA ≈ 8.5% − 18% = **≈ −9.5 pts**; Design IP ≈ 11% − >40% = **≈ −29 pts or worse**; non-GAAP OM 41.6% − 45.5% = **−3.9 pts** (FY25: ≈37% − 44.6% ≈ −7.6 pts, different non-GAAP bases — directional). Bar for SNPS Q4 FY26 from CDNS Q3 2026: Core EDA +20%, IP +24%.

---

## SNPS Context

Synopsys sells the software, hardware and pre-built circuit blocks used to design and verify chips, and since July 2025 the Ansys physics-simulation portfolio. It reports two segments: **Design Automation** (EDA software, hardware-assisted verification, and Ansys simulation & analysis) and **Design IP** (interface, foundation and security IP). Leading-edge EDA is a two-vendor market with Cadence; Siemens EDA is a credible third with strength in verification hardware, physical verification (Calibre), PCB and, since buying Altair, simulation. In simulation, the Ansys franchise competes with Siemens (Simcenter, Altair) and Dassault, and with Cadence's growing system-analysis business.

**Why this module exists:** FY25 broke Synopsys's record of steady execution. Design IP fell, China fell, a foundry customer (widely read as Intel) pulled back, and the stock fell 36% in a day. Over FY26 management repositioned IP, integrated Ansys, divested non-core lines, took an activist (Elliott) onto the board, and on September 30, 2026 set an aggressive multi-year plan. The quarterly question is: **is Synopsys holding or gaining ground against Cadence and Siemens in each arena while the weak spots heal, at the pace the Investor Day plan requires?**

---

## SNPS Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Synopsys) | Owner |
|---|---|---|
| **Fiscal calendar** | FY ends Oct 31. Q1 = Nov–Jan (reported late Feb), Q2 = Feb–Apr (late May), Q3 = May–Jul (late Aug), Q4 = Aug–Oct (early-mid Dec, with the next FY's initial guide). | — |
| **Peer calendar offset** | Cadence uses calendar quarters; its Q1/Q2/Q3/Q4 overlap Synopsys Q2/Q3/Q4/Q1 by two of three months and are reported 4–6 weeks before the Synopsys print. Siemens FY ends Sep 30 (Q4 = Jul–Sep, reported mid-Nov); its quarters pair the same way. Pair each Synopsys quarter with the peer quarter ending one month earlier and say so. Because both peers report first, the paired peer quarter is normally available at the Synopsys print. | SN2 |
| **Segments** | **Design Automation** (EDA software, hardware-assisted verification, Ansys simulation & analysis, manufacturing software) and **Design IP** (logic libraries, embedded memories, wired interface, memory interface, security IP). Revenue and adjusted segment operating margin reported quarterly. | SN1 |
| **Product groups (financial supplement)** | The quarterly financial supplement on IR gives revenue by product group — **EDA**, **Ansys** (S&A) and Design IP — plus revenue by geography including China. The release gives segments only. Pull product groups from the supplement; the call adds organic EDA growth %. Hardware is not split out in dollars — record wording ("record hardware quarter"). | SN1 |
| **"S&A" / Ansys** | Ansys contribution in dollars (supplement and call); the FY guide includes an Ansys figure. FY26 includes an accounting change (channel revenue booked gross, ≈$60M for FY26, EPS- and cash-neutral). Long-term targets use **S&A**. | SN1 |
| **FY27 product-group change** | From FY27 Ansys's Semiconductor BU moves into EDA; S&A becomes the remaining Ansys plus Other (Investor Day deck — RE-VERIFY in the Q4 FY26 materials). EDA and S&A growth in FY27 are comparable only against restated FY26 history; log the change in SN4d and never compare an FY27 EDA figure with an FY26 EDA figure on the old basis. | SN1 / SN4 |
| **Organic bridge items** | Ansys inorganic period (closed Jul 17, 2025: Q3 FY25 holds ~2 weeks, **Q4 FY26 is the first clean YoY**); divestitures — Optical Solutions Group and PowerArtist (FY25), Processor IP Solutions (closed Q3 FY26), Software Integrity (Sep 2024, discontinued ops); the FY26 Ansys accounting change. | SN1 |
| **Revenue types** | Time-based products (ratable term licenses), upfront products (hardware, perpetual/upfront licenses, much of IP), maintenance & service. Upfront is the lumpy line. | SN1 |
| **Backlog** | Contracted but unsatisfied performance obligations (RPO) — quarterly, in commentary; % recognized within 12 months in the 10-Q/10-K. | SN1 |
| **Factory 1 / Factory 2** | Factory 1 = standards-based "build once, sell many" IP licenses. Factory 2 = application-optimized IP (AOIP) for custom silicon, priced as license plus royalty, with NRE. | SN3 |
| **Non-GAAP items** | Excludes acquired-intangible amortization, SBC, restructuring, acquisition/divestiture items (incl. divestiture gains), deferred-comp plan marks, tax effects; fixed three-year normalized 18% non-GAAP tax rate from FY26. | SN6 / Appendix |
| **Document set** | Release with full tables + financial supplement + prepared remarks (posted on IR) + transcript. The financial supplement and prepared remarks are primary documents — use them. Peer documents per SN2a. | SN2 |

---

## SN1. Segment Growth & Organic Bridge (renders in the core 3a / 3d slots)

Render this table in place of the core 3d stub.

| Line | Revenue ($) | Reported YoY | Organic YoY (bridge below) | Prior-Q organic | Investor Day CAGR target (SN4) | Notes |
|---|---|---|---|---|---|---|
| **Design Automation** | | | | | — | segment |
| ↳ EDA (software + hardware, ex-Ansys) | supplement | | call figure | | 13%+ | hardware wording |
| ↳ S&A (Ansys contribution) | supplement | | n/m until Q4 FY26, then reported | | 10%+ | accounting change |
| **Design IP** | | | | | 17%+ | Factory 1 / 2 per SN3 |
| **Total** | | | | | ~15% | |
| Time-based / upfront / maintenance & service | | | | | — | upfront = lumpy |
| Backlog (RPO); % within 12 months | | | | | — | |
| Geography (supplement quarterly; 10-K: US / Europe / China / Korea / Other) | | | | | — | China per SN3 |

**Organic bridge (owned here):** reported revenue − Ansys contribution in the inorganic period − lost revenue from divested lines (company-quantified) − the FY26 accounting change = organic. Show each item with its source. When an item is not quantified, write "not quantified" and do not estimate.

**Reads:**
- **Growth quality ranking:** time-based EDA software > Ansys subscription > IP licenses > hardware and upfront. A beat carried by hardware or upfront IP is lower quality than a beat in ratable software.
- **EDA software vs hardware:** management stresses "record hardware" in strong quarters. Hardware is the most cyclical leg and tracks AI tape-out programs. When EDA growth is credited mainly to hardware, flag it in SN3 (hardware row).
- **Backlog vs revenue:** backlog growth below revenue growth for two quarters, absent a divestiture, means future growth is being drawn down. Backlog moves on divestitures (Processor IP in Q3 FY26), so adjust before reading.

---

## SN2. Competitive Cross-Examination vs Cadence and Siemens EDA — the centerpiece (Yi pillar 1)

This section owns all peer data, all share verdicts and all attribution verdicts. It applies the **claim-check skill's method** to Synopsys's competitive claims each print: turn the claim into a testable prediction, gather peer and independent evidence, size-check it, and give a verdict. For a new "why did Synopsys perform this way" question beyond the ledger, run claim-check in full.

### SN2a. Peer intake (extends core Step 0)

| Peer | Required | Optional | Pairing | Basis |
|---|---|---|---|---|
| **Cadence (CDNS)** | Earnings release + CFO commentary (SEC 8-K Ex. 99.1 / 99.2) + transcript for the calendar quarter ending one month before the Synopsys quarter | Investor presentation; 10-Q | SNPS Q1↔CDNS Q4 · Q2↔Q1 · Q3↔Q2 · Q4↔Q3 | USD; three product groups as % of revenue (Core EDA incl. hardware, Semi IP, SD&A), growth per group on the call; geography mix |
| **Siemens (SIE.DE)** | Quarterly results for the fiscal quarter ending one month before (Digital Industries — Software revenue, growth, commentary on EDA) | Analyst-call transcript | SNPS Q1↔SIE Q1 (Oct–Dec) · Q2↔Q2 · Q3↔Q3 · Q4↔Q4 (Jul–Sep) | EUR; comparable growth; EDA not split in $ — use commentary |
| **Others** | — | Arm, Alphawave, Rambus (IP); Dassault (simulation); Empyrean, Primarius (China EDA); Keysight (RF/EM simulation) | latest available | label basis |

Fetch peer releases (primary for that peer) per core Step 0a or use what Yi supplies. If a peer document for the paired quarter is missing, use the latest in Reference Anchors, label each cell **"stale — [period]"**, and mark verdicts provisional. Third-party coverage of peers is labeled per core Source Discipline.

### SN2b. Segment crosswalk (use before comparing anything)

| Arena | Synopsys | Cadence | Siemens EDA | Comparable data |
|---|---|---|---|---|
| **EDA software + hardware (total)** | EDA product group (supplement) + organic growth % (call) | Core EDA product group (incl. hardware) — % of revenue and growth on the call | inside DI Software; EDA growth only on the call | **the only like-for-like growth series** — SNPS EDA vs CDNS Core EDA |
| **Digital implementation & signoff** | Fusion Compiler, PrimeTime, StarRC, IC Validator | Innovus, Genus, Tempus, Pegasus | Aprisa; Calibre (physical verification leader) | named wins / displacements; full-flow win counts; share estimates [3P] |
| **Analog / custom** | Custom Compiler, PrimeSim | Virtuoso, Spectre | Solido, Analog FastSPICE, Tanner | named displacements; qualitative |
| **Verification software** | VCS, Verdi, VC Formal | Xcelium, JasperGold | Questa | share estimates [3P]; qualitative |
| **Hardware-assisted verification (HAV)** | ZeBu, HAPS | Palladium, Protium | Veloce | "record" wording both; new-customer counts; supply comments; share estimates [3P] |
| **Design IP** | Interface, foundation, security IP; Factory 2 AOIP | Semi IP product group (memory / HBM, UCIe, SerDes, Tensilica) | minimal | segment / group growth both; IPnest share [3P]; EDMD SIP category [3P] |
| **Simulation & analysis / multiphysics** | Ansys (HFSS, RedHawk-SC, Fluent, Mechanical, LS-DYNA), Multiphysics Fusion | SD&A product group — Clarity, Celsius, Sigrity, Allegro, Fidelity CFD, BETA CAE, Hexagon D&E (MSC) | Simcenter, Altair HyperWorks, Xpedition PCB | SNPS S&A vs CDNS SD&A growth (strip Hexagon from CDNS until Mar 2027); Siemens DI Software commentary |
| **3DIC / advanced packaging** | 3DIC Compiler | Integrity 3D-IC | Innovator3D IC | foundry / OSAT flow certifications; named product tape-outs |
| **AI / agentic** | Synopsys.ai, AgentEngineer, Autopilot; GPT-Synopsys (OpenAI) | Cerebrus, JedAI, Maestro and agents | Siemens EDA AI; Precision Innovations (OpenROAD) | engagement counts (unlike bases); disclosed pricing; named deployments |
| **Foundry enablement** | TSMC, Samsung, Intel 14A / 18A, GF certifications | same | same | certification announcements (necessary, rarely differentiating) |

**Rules:**
- Compare **directions and deltas** (growth rates, bps changes, win counts on the same basis), never levels of margins or shares across companies.
- **Cadence discloses three product groups only** (Core EDA incl. hardware, Semi IP, SD&A), as % of revenue with growth on the call. Sub-arena reads (digital, custom, verification, HAV) therefore rest on named wins, displacements and labeled third-party share estimates, never on growth spreads.
- **Strip M&A on both sides.** Cadence's SD&A includes Hexagon D&E from Feb 23, 2026 (≈4 pts of Cadence total growth in Q2 2026); Synopsys's S&A is inorganic until Q4 FY26. Compare organic where disclosed; otherwise label "M&A-inclusive".

### SN2c. Arena panels — same period

One row per arena from SN2b, rendered every print.

| Arena | SNPS evidence this Q (growth / wins / wording) | Cadence evidence (paired Q) | Siemens evidence (paired Q) | Independent data [3P] | Arena verdict |
|---|---|---|---|---|---|

**Arena verdict scale:** **GAINING** (relative growth spread positive on a like-for-like basis for two consecutive paired quarters, or named competitive displacements with no offsetting losses) · **HOLDING** · **LOSING** (spread negative for two paired quarters, or named losses) · **UNVERIFIABLE** (no comparable data — say which data would settle it). A verdict built only on Synopsys's own adjectives is UNVERIFIABLE.

### SN2d. Evidence ladder for share claims (owned here)

Weight evidence in this order; a claim supported only by the lowest rung does not move a verdict.
1. Same-period, like-for-like relative growth spread (SN2e) on organic numbers.
2. Named competitive displacement disclosed by either vendor, a customer, or a foundry (e.g., a customer's flow moving from Palladium to ZeBu, or Synopsys losing a signoff tool at a named account).
3. Independent share data: ESD Alliance EDMD category growth; IPnest IP rankings [3P].
4. Foundry and partner certifications at new nodes (necessary, rarely differentiating — both vendors usually certify).
5. Win-rate and "record" statements without denominators (log, do not credit).

### SN2e. Relative-spread table — the cleanest single read

| Spread (same basis; paired quarters) | This Q | Prior Q | 4Q trend |
|---|---|---|---|
| SNPS organic EDA growth − CDNS Core EDA growth (pts) | | | |
| Same, two-year stack (this year + prior year growth, both sides) | | | |
| SNPS Design IP growth − CDNS Semi IP growth (pts) | | | |
| SNPS Design IP growth − EDMD SIP category growth (pts) [3P; includes Arm] | | | |
| SNPS S&A growth − CDNS SD&A growth ex-Hexagon (pts) (organic from Q4 FY26) | | | |
| SNPS EDA growth − Siemens EDA growth (pts) (call-only Siemens figure; directional) | | | |
| SNPS total organic growth − CDNS organic growth (pts) | | | |
| SNPS non-GAAP OM − CDNS non-GAAP OM (pts) — Elliott's yardstick | | | |
| Change in that margin gap YoY (bps) | | | |
| SNPS backlog growth − CDNS backlog growth (pts) (adjust SNPS for divestitures) | | | |
| SNPS China revenue growth − CDNS China revenue growth (pts) | | | |

Seed values for the first paired quarter are in Reference Anchors.

**Reads:**
- **Use the two-year stack before calling share loss on one quarter.** Comps differ (Q3 FY26 lapped a strong Synopsys EDA quarter — Reference Anchors). A spread that is negative on both the one-year and the two-year basis is a real gap.
- **Spread improving because Cadence slowed** is not Synopsys improving — say so explicitly.
- **Margin gap:** Elliott's thesis is that Synopsys should earn Cadence-level margins. A narrowing gap driven by synergies and cost cuts while the growth spread holds is the good case. A narrowing gap bought with slower growth is the bad case.
- **Product-group drift at Cadence:** if Cadence's IP or SD&A share of revenue rises while Synopsys's comparable line lags, that is direct evidence of a losing arena — route it to SN2c.

### SN2f. Claim ledger — attribution test (owned here)

For every competitive or performance claim Synopsys makes this quarter, one row:

| Synopsys claim | Credit / blame | If true, we should see… | Cadence evidence | Siemens / other evidence | Size check | Verdict |
|---|---|---|---|---|---|---|

**Standing claims to carry each print (seed — provisional verdicts after the first paired quarter, SNPS Q3 FY26 vs CDNS Q2 2026, in brackets):**
1. **"EDA is accelerating" to double-digit organic growth** (credit) → organic EDA growth ≥10% in Q4 FY26 and FY27, with software and not only hardware contributing; the benchmark is Cadence Core EDA growth in the paired quarter. *[NOT CORROBORATED relative to peers — SNPS ≈8.5% vs CDNS Core EDA ≈18%, Siemens EDA >30% (3P). The absolute claim is tested at Q4 FY26 against CDNS Q3 2026 Core EDA +20%.]*
2. **"Design IP has returned to growth" and will compound 17%+** (credit) → IP growth sustained against normal comps; Cadence Semi IP growth and the EDMD SIP category as benchmarks; IPnest share. *[NOT CORROBORATED — +11% on an easy comp vs CDNS Semi IP >40% and the SIP category +20%; share loss is the default read until the spread closes.]*
3. **"AI-driven complexity lifts demand for our tools"** (credit) → applies to all three vendors; credit Synopsys only for growth above Cadence's and Siemens's. *[INDUSTRY — and peers are converting it faster, so this explains the market growing, not Synopsys's share.]*
4. **Multiphysics Fusion and the Ansys combination create revenue synergies** (~$400M run-rate by FY29) (credit) → S&A and EDA growth above Cadence SD&A ex-Hexagon and Siemens simulation; named joint-solution deals. *[UNVERIFIED — revenue starts FY27.]*
5. **China weakness reflects export restrictions** (blame) → Cadence China mix and growth move the same way in the paired quarter; local vendors gaining. *[PARTLY INDUSTRY — Cadence China fell from 18% to 16% of revenue YoY. Synopsys ex-Ansys China "declined slightly" in Q1 FY26 while Cadence total revenue grew >20%; keep testing.]*
6. **The FY25 IP miss came from a major foundry customer and roadmap missteps** (blame) → Cadence did not suffer the same foundry hit; no customer above 10% of Synopsys revenue in FY25 vs 12.6% in FY24. *[SNPS-SPECIFIC — Cadence IP grew ≈25% in FY25 while Synopsys IP fell 8%.]*
7. **Agents raise tool consumption rather than cutting seats ("5–10x more tool calls")** (credit) → disclosed agent or consumption revenue; Cadence agent monetization as a parallel. *[UNVERIFIED — neither vendor discloses agent revenue or pricing.]*

**Verdict scale — blame claims:** **INDUSTRY** (a major peer shows the same driver in the paired period at comparable size and the peer's outcome moved the same way) · **ABSORBABLE → EXECUTION GAP** (peers faced the driver and held results) · **SNPS-SPECIFIC** · **UNVERIFIABLE** (carry as untested; never default to "external"). **Credit claims:** **CORROBORATED** · **PARTLY** (true, but too small or too industry-wide to explain the outperformance) · **NOT CORROBORATED**. **Recurring-excuse rule:** the same external driver cited three or more consecutive quarters without corroboration is reclassified SNPS-SPECIFIC.

### SN2g. Independent data (third-party; label every use)

ESD Alliance / SEMI Electronic Design Market Data (quarterly industry revenue by category and region, ~1 quarter lag); IPnest design IP rankings (annual); TrendForce / sell-side share estimates; foundry ecosystem announcements (TSMC OIP, Samsung SAFE, Intel Foundry); China local-EDA vendors' reported revenue; US export-control actions on EDA. A Synopsys claim contradicted by independent data moves the verdict toward NOT CORROBORATED / SNPS-SPECIFIC.

---

## SN3. Weak-Spot Register (Yi pillar 2)

**(a) The register (owned here).** Every business or exposure that has underperformed gets a row. Rows stay until resolved; never delete a relapse. Add new weak spots as they appear.

| # | Weak spot | On the list since | Why it is weak (evidence) | Recovery test (what must be true) | Exit criterion | This Q status | Quarters on list | Ref |
|---|---|---|---|---|---|---|---|---|
| W1 | **Design IP growth and margin** | Q3 FY25 | FY25 decline and margin collapse; FY26 YTD flat; peers' IP growing far faster (Reference Anchors) | sustained growth against normal comps; IP margin back toward its FY24 level; spread to Cadence Semi IP closing | 4 consecutive quarters of double-digit growth on a positive two-year stack, on track for 17%+ | | | SN3b |
| W2 | **Factory 2 royalties** | Q3 FY26 | unproven model; no royalty in FY27 | named AOIP customers beyond AWS; first royalty revenue disclosed | royalty revenue in a reported quarter, tracking toward ~$1B AOIP by FY30 | | | SN3c |
| W3 | **China** | FY25 | FY25 decline with local share shift; ex-Ansys still down in FY26 | China growth positive ex-Ansys; spread to Cadence China ≥0 | 4 quarters of ex-Ansys growth in line with or above Cadence China | | | SN2e |
| W4 | **Intel / foundry relationship** | Q3 FY25 | foundry IP work cut back; Intel EDA spend at risk to Cadence; concentration fell below 10% in FY25 | no named tool losses; Synopsys IP and flows on Intel 14A with external 14A customers committed | 14A customer wins with Synopsys IP in use; no Intel-related guidance hits for 4 quarters | | | SN2c |
| W5 | **Ansys / S&A organic growth** | Q1 FY26 | contribution helped by an accounting change; industrial end markets soft; peers' simulation businesses growing faster | S&A organic ≥10% from Q4 FY26, the first clean YoY; spread to CDNS SD&A ex-Hexagon ≥0 | 4 quarters at or above the S&A target on the FY27 restated basis | | | SN1 |
| W6 | **Hardware dependence (HAV)** | Q2 FY26 | EDA growth credited mainly to record hardware; Cadence leads emulation share (3P) | software contributes at least half of EDA growth | EDA software growth double-digit on its own | | | SN1 |
| W7 | **Margin gap vs Cadence** | Mar 2026 (Elliott) | non-GAAP OM gap of several points (Reference Anchors) | gap narrowing per SN2e with the growth spread not worsening | gap ≤2 pts with growth spread ≥0 | | | SN2e |
| W8 | **EDA share vs Cadence and Siemens** | Q3 FY26 (first paired quarter) | EDA growth about half of Cadence Core EDA's; Siemens EDA reported faster still (3P) | EDA spread positive on the two-year stack | two consecutive paired quarters with a non-negative one-year and two-year spread | | | SN2e |

**Status ladder:** **Weak** → **Stabilizing** (decline stops) → **Recovering** (growth resumes against normal comps) → **Resolved** (exit criterion met) · **Relapsing** (any backward step after Stabilizing — flag prominently). A row Stabilizing or Recovering only because of an easy comparison stays at its prior status; say so.

**(b) Design IP deep-dive (owned here):**

| Item | This Q | Prior-Yr Q | Prior Q | Read |
|---|---|---|---|---|
| Design IP revenue / YoY / QoQ | | | | |
| Adjusted IP segment margin | | | | |
| IP growth vs comp quality (prior-year YoY) | | | | 2-year stack |
| Cadence IP growth (paired Q) | | | | spread to SN2e |
| Named IP wins (PCIe, LPDDR, HBM, UCIe/die-to-die, 224G SerDes, USB) | | | | count, not adjectives |
| Processor IP divestiture effect | | | | bridge |
| Upfront products line trend | | | | IP-heavy line |

**Read:** use the **two-year stack** (this year's growth plus last year's) to strip comp effects. Q3 FY26's +11% sits on Q3 FY25's ≈−8%, a two-year stack of ≈+3%. That is not yet recovery, especially against a design-IP market growing double digits.

**(c) Factory 2 customer ledger:**

| Customer | Announced | Scope | Deal value (as disclosed) | NRE / license / royalty | Royalty start | Status |
|---|---|---|---|---|---|---|
| AWS | Sep 30, 2026 | AOIP + EDA + S&A + agentic AI; custom silicon (Trainium / Graviton / Nitro) | "multi-year, $1B+" (license fees only, per event remarks — RE-VERIFY) | license + customization + royalty | ~14 months to production; none in FY27 (event remarks) | signed |

Add each named AOIP customer when disclosed. Track progress toward the ~$1B FY30 AOIP target (Reference Anchors). Royalty revenue is the proof point; until it appears, Factory 2 stays **W2 — Weak**.

**(d) Disclosure-retreat log (owned here).** Record any metric management stops giving: EDA growth %, Ansys contribution, hardware commentary, IP win counts, China %, backlog, customer-count statistics. A dropped metric on a weak spot is treated as a negative signal unless better disclosure replaces it.

---

## SN4. Investor Day Scorecard (Yi pillar 3)

**(a) Targets scoreboard — render once per report.**

| Target (Investor Day, Sep 30, 2026) | Target | Latest actual (label TTM / YTD / quarter) | Required path | Run-rate trajectory | Status (Ahead / On track / Behind / Not yet testable) |
|---|---|---|---|---|---|
| FY27 revenue | $11.10–11.20B (~15%) | | | | |
| FY27 non-GAAP op margin | ~44.0% | | | | |
| FY27 non-GAAP EPS | $19.04–19.12 | | | | |
| FY27 FCF / capex | ~$3.1B / ~$500M | | | | |
| FY26–30 revenue CAGR | ~15% | | | | |
| FY26–30 EDA CAGR | 13%+ | | | | |
| FY26–30 S&A CAGR | 10%+ | | | | |
| FY26–30 Design IP CAGR | 17%+ | | | | |
| FY30 non-GAAP op margin | ~50% | | ≈+200 bps / yr from FY26 | | |
| FY26–30 non-GAAP EPS CAGR | mid-20s % | | | | |
| FY26–30 FCF CAGR | mid-20s % (FY30E ≈$6B) | | | | |
| FY30E non-GAAP EPS | ≈$35 | | | | |
| SBC % of revenue | ~8.7% FY27E → 8% FY30E | | | | |
| AOIP (Factory 2) revenue | ~$1B by FY30E | | | | |
| Capital return | up to 50% of FCF via buybacks | | | | |

**Required-path math (owned here):** convert each CAGR into the implied annual level from the FY26 actual base (set at Q4 FY26), and compare the trailing four quarters with that path. Before FY27 data exists, score the first-year steps only: Q4 FY26 actual vs the FY26 guide that the Investor Day base assumed, and the FY27 initial guide reaffirmation in December 2026.

**(b) Ansys synergy ledger:**

| Synergy | Target | Original timing | Current timing | Evidence in P&L | Status |
|---|---|---|---|---|---|
| Cost synergies | $400M run-rate | year 3 (FY28) | FY27 (pulled forward at Investor Day) | non-GAAP opex growth vs revenue; DA segment margin | |
| Revenue synergies (Multiphysics Fusion, joint solutions) | ~$400M run-rate | FY29E | FY29E | S&A and EDA growth vs plan and vs peers; named joint deals; any disclosed run-rate | |

**Cost-synergy P&L test:** credit cost synergies only when non-GAAP opex grows more slowly than revenue by at least the claimed run-rate (annualized), after adjusting for divestitures. A claimed run-rate with no visible opex leverage is **claimed, not evidenced**.

**(c) Commitments ledger (non-target promises).**

| # | Commitment (verbatim where possible) | Made | Due | Measurable test | Status (Met / On track / At risk / Missed / Re-framed) | Ref |
|---|---|---|---|---|---|---|
| 1 | Double-digit organic EDA growth in Q4 FY26 and FY26 | Aug 2026 | Q4 FY26 | call figure | | SN1 |
| 2 | Design IP grows sequentially in Q4 FY26 | Aug 2026 | Q4 FY26 | QoQ | | SN3b |
| 3 | Multiphysics Fusion contributes to EDA growth in FY27 | Aug 2026 | FY27 | named revenue / commentary | | SN4b |
| 4 | AWS royalties begin ~14 months after Sep 2026 | Sep 2026 | ~Q1 FY28 | royalty revenue | | SN3c |
| 5 | ~$1B accelerated share repurchase (JPMorgan, Oct 2026) | Oct 2026 | ASR completion | final share delivery | | SN6 |
| 6 | Up to 50% of FCF returned via buybacks | Sep 2026 | ongoing | buybacks ÷ FCF, TTM | | SN6 |

Add new commitments as made (e.g., agent pricing, further Factory 2 customers, any FY27 segment color in December 2026).

**(d) Re-framing log.** Record when the yardstick moves instead of the result: segment targets restated on a new basis; "S&A" renamed or merged; EDA growth quoted including Ansys; a margin target quoted "excluding investments"; a target moved from FY30 to "long term". Each re-frame is negative unless it comes with better disclosure. **Seed:** the FY27 product-group change (Ansys Semiconductor BU into EDA) — neutral if restated FY26 history is published; negative if it is not, because it would lift reported EDA growth without any change in the business.

**(e) "Temporary" roll-off clocks.** Any headwind labeled temporary, transitional or timing-related (e.g., "IP transitional year", "China pragmatism", "upfront timing") gets a clock: first cited, expected roll-off, quarters elapsed. **Rule: still cited after three consecutive quarters → reclassified as structural in this report.**

**(f) Credibility score (owned here):** commitments and targets due this quarter met vs missed, plus the guide-position record (actual vs guide range: above high / upper half / lower half / below low), rolling four quarters.

---

## SN5. SNPS Guidance Annotations for Core 3e (no separate table)

Core 3e renders the guidance tables; add these columns and reads.

- **Guide-path column** on the FY table (Dec → Feb → May → Aug values; Reference Anchors carries FY26). Add a **"vs Investor Day"** column for FY27 lines.
- **Q4-implied math (owned here):** FY guide minus Q1–Q3 actuals = implied Q4; compare with the Q4 guide and with the prior-year Q4. Q4 is seasonally the largest quarter (hardware and upfront deliveries); a Q4 guide that needs record hardware is **hardware-dependent** — flag it in SN3 (W6).
- **Ansys line:** capture the FY Ansys contribution guide each quarter and its change; separate the accounting-change effect.
- **Divestiture and FX effects:** separate revenue lost to divestitures from operating changes before grading a revision.
- **Export-control assumption:** guidance assumes no further export-control or Entity List changes. Log any change in that wording.
- **Forward IOMA** per core 3e and the Appendix; FY27 forward IOMA from the Investor Day guide is in Reference Anchors.
- **Beat-and-raise quality:** the core rule applies. Note also whether the beat came from EDA software (high quality), hardware / upfront (lower), or below-the-line items (none).

---

## SN6. Margins, Earnings Quality & Capital (street complement — pending Yi's pruning review; extra rows on core 3b / 3f / 3g)

- **Core 3b extra rows:** adjusted segment margins (Design Automation, Design IP) with YoY bps; non-GAAP opex growth vs revenue growth (the synergy test in SN4b); SBC % of revenue; GAAP-to-non-GAAP operating margin gap split into amortization, SBC, restructuring, acquisition items.
- **Restructuring recurrence:** restructuring was charged in most FY26 quarters. Apply the core 3c-2 recurrence guardrail and show adjusted margin with restructuring included when it recurs.
- **Core 3f extra rows:** goodwill and acquired intangibles; deferred revenue (current + long-term) as a billings proxy; inventory (hardware build ahead of shipments); gross and net debt vs the deleveraging path.
- **Core 3g extra rows:** buybacks ÷ trailing FCF (vs the up-to-50% policy); ASR status; Nvidia private-placement shares (Dec 2025) in the share-count bridge; divestiture proceeds separated from operating cash flow.

---

## SN7. SNPS-Specific Prompts for the Core 3j Sweep

Fold into the single 3j list — no separate catch-all section.

- **Export controls and China** — new BIS rules on EDA or advanced-node design, Entity List additions, any China partnership (e.g., Chinese LLM labs) and its licensing status.
- **Intel** — customer-concentration disclosure (10-K), Intel 14A customer announcements, any named tool moves to Cadence.
- **Elliott / governance** — board changes, margin or capital-allocation demands, settlement terms.
- **Strategic partners** — Nvidia (equity stake, GPU acceleration), OpenAI (GPT-Synopsys revenue share), AWS (Factory 2), Microsoft / AMD (agentic flows): new terms or disclosures.
- **M&A and portfolio** — further divestitures, bolt-ons in IP, simulation or AI; Cadence and Siemens deals that change an arena (log the arena in SN2c).
- **Litigation** — the securities class action filed after the FY25 drop; any IP or trade-secret disputes.
- **Accounting** — Ansys channel gross-basis change, revenue-recognition changes for agents or consumption pricing, non-GAAP definition changes.
- **Customer concentration** — any customer above 10%; top-customer commentary.
- **Anything in Q&A** that pressed on share vs Cadence, IP recovery, China or agent pricing — record whether it was answered.

If none surface, write "no SNPS-specific overlay items this quarter."

---

## SN8. SNPS-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Competitive position — arena verdicts (EDA software, HAV, IP, S&A, AI/agentic): count of GAINING / HOLDING / LOSING / UNVERIFIABLE | | | SN2c |
| 1b. Relative spreads vs Cadence (growth and margin) | Improving / Stable / Deteriorating | | SN2e |
| 2. Weak spots — register status changes this quarter (W1–W8) | Healing / Mixed / Relapsing | | SN3 |
| 3. Investor Day delivery — targets Ahead / On track / Behind; synergy evidence; credibility score | On track / Slipping / Off track | | SN4 |
| Complements (modifier) — margins and capital, 3j items | | | SN6 / SN7 |

**The standing synthesis questions (owned here):**
1. *Is Synopsys gaining, holding or losing ground against Cadence and Siemens — and in which arenas?* Answer from SN2's arena verdicts and spreads, not from management's adjectives.
2. *Are the weak spots healing on their own merits, or only lapping easy comparisons?* Answer from SN3's two-year stacks and status changes.
3. *Is the Investor Day plan still achievable on the evidence of the latest print?* Answer from SN4's required-path math.

**Close (2–3 sentences):** the overall verdict, the single datapoint that most moved it, and the next print's key test.

---

## Appendix: IOMA & ROIC Conventions, Valuation Hook & Durable Franchises

**IOMA conventions for SNPS (owned here; render in core 3c-1 and 3e):**
- **Default:** IOMA on non-GAAP operating income, YoY, per core 3c. Synopsys reports a non-GAAP operating margin; derive non-GAAP OI as margin × revenue when the dollar line is not printed, and say so.
- **Acquisition-distorted until Q4 FY26.** Ansys was in Q3 FY25 for only ~2 weeks, so consolidated and Design Automation IOMA through Q3 FY26 mostly measure the deal, not leverage. Label it "acquisition-distorted" and lead with **Design IP segment IOMA** (ΔIP adjusted segment OI ÷ ΔIP revenue) in those quarters. **Q4 FY26 is the first clean consolidated YoY.**
- **Segment IOMA:** compute for both segments every print using adjusted segment operating income. Lead with the segment that diverges from the group.
- **Divestiture-adjusted variant:** when the company quantifies lost revenue from divestitures, show IOMA with that revenue removed from the prior-year base.
- **Forward IOMA:** from the next-quarter guide (non-GAAP expenses given, so OI = revenue − non-GAAP expenses) and from the FY27 Investor Day guide (FY27 vs FY26 actual).
- **Restructuring-burdened IOMA** when restructuring recurs (SN6).

**ROIC notes:** use core 3c-2. Goodwill and acquired intangibles are very large after Ansys, so always show the **ex-goodwill & acquired intangibles** row; the headline ROIC will be low by construction until the acquired base is earned on. Remove the Processor IP divestiture gain and other divestiture gains (one-time gains). Restructuring stays in NOPAT if it meets the recurrence guardrail. Exclude assets held for sale when disclosed. Use the effective rate ex discrete items where disclosed; the 18% non-GAAP rate is not the normalized GAAP rate.

**Valuation hook (for the universal valuation module):** P/E on non-GAAP EPS and on SBC-burdened EPS (SBC path per Reference Anchors); EV / non-GAAP EBIT; P/FCF; all vs Cadence on the same basis and the same forward year. No verdict here — V5 owns the read.

**Named durable franchises (Waymo / TPU precedent — track explicitly; capture versions at runtime):**
- Synopsys: Fusion Compiler, PrimeTime, VCS, Verdi, Custom Compiler, PrimeSim, IC Validator, ZeBu, HAPS, 3DIC Compiler, Synopsys.ai (DSO.ai, VSO.ai, Copilot), AgentEngineer, Autopilot, GPT-Synopsys, Multiphysics Fusion; Ansys HFSS, RedHawk-SC, Fluent, Mechanical, LS-DYNA, SimAI; DesignWare interface IP (PCIe, UCIe/die-to-die, LPDDR/DDR, HBM, USB, 224G SerDes), foundation IP, security IP (incl. Intrinsic ID PUF); Factory 1 / Factory 2.
- Cadence: Innovus, Genus, Tempus, Virtuoso, Spectre, Xcelium, JasperGold, Palladium, Protium, Cerebrus, JedAI, Integrity 3D-IC, Clarity, Celsius, Sigrity, Allegro, Fidelity, BETA CAE, Hexagon D&E (MSC), Tensilica, Cadence IP.
- Siemens: Calibre, Aprisa, Questa, Veloce, Solido, Analog FastSPICE, Tanner, Xpedition, Innovator3D IC, Simcenter, Altair HyperWorks; acquired Excellicon, Precision Innovations, Defacto.
- Others: Arm, Alphawave, Rambus (IP); Empyrean, Primarius (China EDA).
