# Nokia (NOK / NOKIA.HE) — Company-Specific Module

Read this module when analyzing Nokia Oyj earnings. It extends the core earnings-analysis skill around Yi's three stated lenses:

1. **The NVIDIA angle**: why NVIDIA invested USD 1.0B in Nokia, what each side's thesis is, and whether the partnership is producing tangible, checkable results (AI-RAN first, data-center networking second).
2. **Growth engines**: which Nokia businesses can deliver sizable growth. Track the ones that qualify; screen the rest with an explicit promotion rule.
3. **The mature core**: how the bread-and-butter Mobile Infrastructure business and the telecom-operator customer base are holding up.

Yi also asked for a dedicated **Huawei-replacement / trusted-vendor tracker** (NK8). Everything else is covered by the core skill (3a–3j), plus this module's catch-all prompts (NK10).

**Organizing principle 1: separate today's engine from tomorrow's option.** In 2026 the measurable growth is **AI & Cloud optical and IP networking** (NK2), which comes mostly from the Infinera franchise and hyperscaler data-center interconnect. The NVIDIA **AI-RAN** partnership (NK1) had **no disclosed revenue** as of Q3 2026, with commercial availability guided for 2027. Never credit NK2 growth to NK1 unless Nokia explicitly ties a win to NVIDIA. Grade the two on different ladders.

**Organizing principle 2: management attributions are hypotheses, not findings** (Yi's standing claim-check rule). Every causal claim, whether credit ("share gains", "commercial discipline", "operating leverage") or blame ("supply constraints", "revenue timing", "component inflation"), is logged and tested in NK5 against peers, suppliers, customers, and independent data before it explains anything.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per NK5").

| Topic | Owner | Everyone else |
|---|---|---|
| Reporting terms (comparable, constant currency & portfolio, segments, BUs, customer types, AI & Cloud orders, discontinued ops) | **Definitions table** | cite the rule, never restate it |
| NVIDIA partnership: thesis map, operator funnel, milestone ledger, value-capture economics, DC-networking leg, stake health, stage ladder | **NK1** | NK11 scores it; NK3 routes AI-RAN revenue here |
| AI & Cloud engine: customer-type and BU rows, orders/backlog/conversion, design wins, capacity (InP fabs), NI margin path | **NK2** (adds rows to core 3a / 3d) | NK5 grades tide-vs-share; NK6 scores vs 2028 KPIs |
| Screen of other growth candidates + promotion/demotion rule | **NK3** | promoted items get their own section in the next module update |
| Mature core: Mobile Infrastructure BUs (Radio, Core Software, Technology Standards), Fixed Networks, Telecom Providers base, cost engine | **NK4** (MI rows render in core 3d) | NK5 tests its attributions |
| Peer intake, definitional crosswalk, peer panels, claim ledger + verdicts, relative spreads | **NK5** | every section cites NK5 verdicts; none re-argues them |
| 2028 long-term target and strategic-KPI scoreboard | **NK6** | NK11 scores it |
| FCF conversion, working capital, restructuring cash, earnings quality (comparable vs reported, venture-fund income), capital allocation, divestiture ledger | **NK7** (extra rows on core 3b / 3f / 3g) | — |
| Trusted-vendor / Huawei-replacement: policy tracker (EU, national, UK, US, India), swap ledger, swap-pool sizing, evidence in Nokia's numbers, China retaliation risk, swap-thesis ladder | **NK8** | NK4b cites it for the EMEA read; NK1a H5 cites it; NK11 scores it |
| FY outlook, assumption table, Q4-implied math, forward IOMA | **core 3e**, annotated per **NK9** | — |
| Catch-all prompts / bottom line | **core 3j** with NK10's prompts / **NK11 replaces core Step 4** | — |
| IOMA conventions, ROIC notes, durable named franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

Does **not** load `telecom.md`. That module is built for operators (postpaid adds, churn, ARPU); Nokia is the equipment vendor *selling to* them. It also does not load `cloud.md` or `ai-buildout.md`: Nokia sells connectivity into AI data centers but does not build or rent compute. For cross-reads, use the hyperscaler modules' capex reads (`googl.md` A7, `msft.md`, `amzn.md`, `meta.md`) as NK2 demand evidence, and `mrvl.md` / `avgo.md` for optical-DSP and switching-silicon context, citing them rather than restating them.

---

## Reference Anchors — last updated Q3 2026 (reported 22 Oct 2026); Q1/Q2 2026 reports; CMD 19 Nov 2025; NVIDIA deal 28 Oct 2025 — re-verify every print

Keep every hard-coded number here and nowhere else. Tags: **[PR]** interim report, **[Call]** transcript-derived (re-verify against the primary transcript), **[3P]** third-party, **RE-VERIFY** = check at runtime.

**NVIDIA investment (inside-information release, 28 Oct 2025) [PR]:** USD 1.0B (EUR 0.86B) directed issue of 166,389,351 new shares at USD 6.01 (EUR 5.16), giving NVIDIA a **2.90%** stake. Total shares after issue 5,742,239,696, matching the 30 Sep 2026 count, so the issue completed. Shares were delivered as ADS. Stated use of proceeds: accelerate 5G/6G RAN software on NVIDIA architecture, and invest in AI & Cloud data-center-aligned networking. Collaboration scope: AI-RAN product on NVIDIA's Aerial RAN Computer (ARC-Pro at launch), RAN software ported to CUDA (partially, per Nokia's CTO [3P]), AirScale baseband evolution, Nokia SR Linux on NVIDIA Spectrum-X Ethernet, Nokia telemetry/fabric management on NVIDIA AI infrastructure, and "explore" Nokia optical in future NVIDIA architecture (exploratory, not committed). T-Mobile US trials from 2026. NVIDIA's release cites an Omdia forecast of a cumulative RAN market above USD 200B by 2030. Coverage describes the partnership as non-exclusive [3P]. Hotard said in Oct 2025 that revenue contribution starts in 2027 (5G first, 6G after 2030) [3P, RE-VERIFY].

**AI-RAN milestones to date:** Q1 2026: 10 customers publicly committed (Orange added) [PR]. **Jul 2026: "industry's first commercial AI-RAN platform"** launched. It runs anyRAN software on NVIDIA Aerial, on three hardware paths (AirScale capacity plug-in card, standalone AI-RAN node, Cloud RAN), and is sold on a new **software subscription model**. Pilot deployments are due at **end-2026**, with **commercial availability in 2027**. Spectral-efficiency claims: >20% shown, 50% by 2027, >100% by 2028 [Nokia release]. **Oct 2026:** first AI-RAN call on a live operator network (T-Mobile, Bellevue) and 19 customers engaged [PR/Call]. Elisa ran AI + RAN workloads together on 5G, with commercial services expected 2027. Deutsche Telekom lab results show AI channel estimation adding +10–15% uplink throughput, with field trials in 2027. BT plans a Birmingham live trial in 2027. Orange is lab/live testing. SoftBank will run a commercial-traffic field trial in Japan in 2027 (AITRAS + ARC with Grace CPU and RTX PRO 4500). A sovereign agentic-AI platform (Nemotron in Nokia's autonomous-networks suite) is in progress with etisalat, MEO and Airtel, integration timelines TBD [Nokia/NVIDIA releases, 21 Oct 2026]. **No AI-RAN revenue, pricing, or subscription economics disclosed** [Call].

**CMD 2028 targets (19 Nov 2025) [PR]:**
- Comparable OP **EUR 2.7–3.2B by 2028**, up from EUR 2.0B LTM Q4'24–Q3'25.
- NI net sales CAGR **6–8%** (2025–28), including Optical + IP **10–12%**.
- NI operating margin **13–17%** by 2028.
- MI gross margin **48–50%** by 2028; MI OP to "grow from a base of EUR 1.5B".
- Group Common & Other opex **EUR 150M**, from a EUR 350M run-rate, by 2028.
- FCF conversion **65–75%** of comparable OP.

Provisional LTM perimeter: NI EUR 7.8B sales / 43% GM / 0.8B OP / 10% OM; MI 11.6B / 48% / 1.5B / 13%; Portfolio 0.9B / 22% / −0.1B; Group Common −0.2B; total 20.3B / 45% / 2.0B / 10%.

Updates since the CMD: Q1'26 raised the AI & Cloud addressable-market CAGR to **27%** (2025–28) from 16%. The 2026 Optical + IP assumption went to 18–20% (Q1), then "somewhat above 18–20%" (Q3). **2027 Optical + IP growth of 25–30%** was introduced in Q3, built only on the current portfolio and orders [PR/Call].

**FY2026 outlook (Q3) [PR]:** comparable OP EUR **2.1–2.6B** (technical revision from 2.0–2.5B in Q2 for discontinued ops), tracking above the midpoint. Q4 net sales +20–24% QoQ. NI growth 12–14% (constant currency & portfolio). Comparable financial income +EUR 300–400M (venture funds; was 150–250M). Comparable tax ~26%; cash taxes EUR 500M. Capex EUR 750–850M (was 800–900M; part of the optical-fab cash moves to 2027). **FCF conversion 35–55%** (was 55–75%), including **+EUR 400M** of extra working capital to secure supply. Restructuring charges **EUR 1.1B** (was 800M); restructuring cash EUR 800–900M (was 700–800M).

**Q3 2026 (comparable unless stated) [PR]:**
- Group: sales EUR 5,154M, +10% reported / **+9% cc**. GM 44.6% (−20 bps); OP 605M (+35%); **OM 11.7% (+220 bps)**; EPS 0.09.
- Group reported: OP 196M (3.8%), with restructuring 357M, PPA 46M, Infinera integration 8M.
- Network Infrastructure: 2,158M (+15% cc). **Optical 933M (+18% cc), IP 839M (+43% cc), Fixed 386M (−22% cc)**. GM 41.2% (−150 bps, new IP products for AI & Cloud ramping); OP 216M; OM 10.0% (+230 bps). Regions: Americas +23%, APAC +3%, EMEA +11% cc.
- Mobile Infrastructure: 2,902M (+5% cc). **Core Software 519M (−13%), Radio 1,958M (+10%, partly pulled from Q4), Technology Standards 425M (+8%, includes catch-up)**. GM 47.5% (+20 bps); OP 420M; OM 14.5% (+160 bps). Regions: Americas −13%, APAC +10% (Japan, India), EMEA +12% cc.
- Portfolio Businesses: 96M sales, OP 3M. Group Common: −34M.
- Customer types: Telecom Providers 3,640M (0% cc); **AI & Cloud 631M (+123% cc, 12% of group)**; MCE&D 459M (+7%); Technology Licensees 425M (+8%).
- **AI & Cloud order intake EUR 1.5B (+118%)** [PR]; Q2 2.8B (about half converting within 12 months) and Q1 1.0B. YTD orders ≈ 5.3B against YTD AI & Cloud sales 1,425M, an implied book-to-bill of ≈3.7x (derived). Most orders convert within 12 months and largely within 2027; **supply, not demand, is the constraint** [Call].
- Two more IP hyperscaler design wins, including a next-gen DC gateway, and a significant optical win at a large hyperscaler. 800G coherent pluggable shipments more than doubled QoQ; ZR/ZR+ design wins with 29 customers; multi-rail has 3 design wins [Call].
- 6-inch InP Fab 2 (San Jose): 90% of process development done, 24/7 operations from Oct 2026, production entry by YE2026, volume/yield in 2027. Fab 1 runs 3-inch. Chandler (former NXP facility) on a ~2029 timeframe [Call].
- New optical DSPs (OFC Mar 2026: 4 DSPs / 13 solutions) sample mid-2027, with volume in H2 2027 [Q1 PR].
- Fixed: OLT stable at ~45% port share ex-China [Call].
- Cash: FCF −99M (9M −205M); NWC outflow 563M (9M 1,315M); restructuring cash ~290M; capex ~190M; net cash 2,584M; total cash 5,023M.
- IOMA (derived): group 35%; NI 24%; MI 44%.

**Q1/Q2 2026 path [PR] (MI and NI quarterly; Q1 recast for discontinued ops where available):**

| | Q1'26 | Q2'26 | Q3'26 |
|---|---|---|---|
| Group sales cc YoY | +4% | +9% | +9% |
| Group comparable OM | 6.2% | 9.0% | 11.7% |
| NI sales / OM | 1,829M / 6.6% | 2,037M / 8.1% | 2,158M / 10.0% |
| NI GM | 43.3% | 42.7% | 41.2% |
| Optical / IP cc YoY | +20% / +3% | +20% / +16% | +18% / +43% |
| MI sales / OM | 2,503M / 8.9% | 2,680M / 11.6% | 2,902M / 14.5% |
| MI GM | 48.5% | 49.3% | 47.5% |
| Radio / Core SW / Tech Std cc YoY | 0% / +5% / +10% | +7% / +1% / +15% | +10% / −13% / +8% |
| AI & Cloud sales / orders | 350M / 1.0B | 446M / 2.8B | 631M / 1.5B |

**Restructuring & integration [PR]:** the 2023–26 program targets EUR 0.8–1.2B gross savings by end-2026 and is tracking the high end. China: full ownership of Nokia Shanghai Bell, with integration accelerated to 12–24 months and ~90% complete by YE2026 [Call]. Additional Europe programs carry ~EUR 200M of charges in 2026. Infinera (closed end-Feb 2025): **EUR 200M net synergies by end-2026, one year early**.

**Portfolio reshaping [PR]:** FWA CPE sold to Inseego, completed 1 Oct 2026; Nokia holds ~11% of Inseego plus warrants and invested USD 10M. Enterprise Campus Edge sale to AURELIUS signed 13 Oct 2026, close expected H1 2027; both are now discontinued ops. Still in Portfolio Businesses: Site Implementation & Outside Plant, and Microwave Radio.

**Capital & shares [PR]:** FY2025 distribution authorization EUR 0.14/share in installments; EUR 0.03 remains after the Q3 installment. A buyback program offsets Infinera dilution. A EUR 500M 3.625% bond due 2032 refinanced the 2028s. 5,742,239,696 shares, 83,304,077 in treasury (30 Sep 2026).

**Peer anchors (same calendar quarter where available):**
- **Ericsson Q3 2026** (15 Oct 2026) [3P via Investing.com, an AI-generated article with internal inconsistencies; RE-VERIFY against Ericsson's primary report]: sales SEK 59.5B, +7% organic. Networks +9% organic, adj GM 50.3% (stable). Group adj GM 47.7% (down) on component costs. Regional organic: Americas −1%, EMEA +4%, SE Asia/Oceania/India +25%, NE Asia +22%. Q4 Networks GM guided 49–51%. IPR ARR ~SEK 13.5B.
- **Ciena FQ3 2026** (quarter ended 1 Aug 2026; 8-K) [peer primary]: revenue USD 1.67B, **+37%**; adj GM 46.4%; FY26 revenue guide USD 6.42B (+35%); two customers ≥10% each, 41.7% combined.
- **Dell'Oro 2Q26 RAN** [3P]: modest YoY growth, the third straight growth quarter. 2026 is projected broadly flat. 1H26 rank: Huawei, Ericsson, Nokia, ZTE, Samsung (top 5 = 96%).

**AI-RAN skeptic file [3P]:** Ericsson says no core RAN feature *requires* GPUs and backs custom silicon plus CPU, with NVIDIA GPUs used for FEC only. Samsung says GPUs are too costly and power-hungry outside hotspots. Analysts want field data before accepting the 2× claims and expect selective deployment in dense cells only. No operator had announced a scaled commercial AI-RAN rollout as of Oct 2026.

**Trusted-vendor / Huawei anchors (as of Oct 2026) — RE-VERIFY each print:**
- **EU Cybersecurity Act 2 (CSA2):** Commission proposal of 20 Jan 2026. The Commission would designate high-risk third countries or suppliers; entities they control are automatically high-risk. Measures include phase-out obligations and exclusion from EU funding, procurement, certification and standard-setting. **Mobile networks: phase-out ≤36 months from publication of the high-risk-supplier list**, with component-specific periods set by the Commission. Fixed and satellite networks are also covered; optical/transport is not stated explicitly. Earliest adoption 2027 (12–24-month process) [law-firm summaries, 3P]. Council progress report 22 May 2026; member states question EU competence and the designation method. A Council political agreement is possible before YE2026 under the Irish Presidency. ITRE draft report 18 Sep 2026, committee vote tentatively Feb 2027 [3P].
- **Opposition:** Germany and Spain want national control, citing retaliation risk, cost, and Nokia/Ericsson "operating at capacity". 17 operator CEOs (Connect Europe letter, Sep 2026; incl. Orange, DT, Telefónica) cite up to EUR 40B replacement cost. Telefónica has a Huawei core contract to 2030; the Commission flagged Spain's 2025 Huawei fibre deal. 13 of 27 member states had concrete 5G measures as of Jan 2026, up from 11 in early 2024 [3P].
- **National programs:** Germany (Jul 2024 deal) requires Huawei/ZTE out of the **5G core by end-2026** and out of access/transport **network-management systems by end-2029**; RAN hardware is not mandated [3P, RE-VERIFY]. UK: out of 5G by end-2027. Sweden: ban upheld. France: phase-out via licence non-renewal. Portugal: toolbox implemented (Huawei appeal failed). US: FCC rip-and-replace program fully funded (~USD 5B need); 53 of 126 projects (42%) complete as of Jun 2026; most deadlines extended 3–6 months from May 2026 [3P]. India: trusted-source regime (context).
- **Swap-pool sizing [3P]:**
  - GSMA (Jul 2026): full Huawei removal in Europe ~EUR 35B including fixed and transport; mobile-only midpoint ~EUR 19B.
  - European Commission: EUR 3–4B per year over three years.
  - Strand Consult: Germany ~58% Huawei 5G footprint, ~46,000 sites, ~EUR 50k/site, under EUR 2.5B total. Germany + Italy + Spain ≈ 55% of what needs removing.
  - BT's UK swap: ~GBP 500M over several years.
  - RAN refresh cycle is 7–10 years, and early-5G gear is ~7 years old, so some replacement happens regardless.
- **Swap ledger seed:** Deutsche Telekom Germany, ~3,000 sites (Neubrandenburg area) replacing Huawei, announced MWC 2024, finalized Nov 2024, value undisclosed [3P]. Historical precedents: BT/EE (UK), MEO (Portugal), Finland shared networks, US rip-and-replace carriers (e.g., Union Wireless). Add dates and scope on first use.
- **China (reverse direction) [3P]:** "black-box" Cyberspace Administration security reviews of Nokia/Ericsson contracts (FT, Oct 2025). Nokia + Ericsson China share ~4% in 2024, down from 12% in 2020 (Dell'Oro via FT). Hotard put Nokia's China share at ~3% (Sep 2025). Nokia China revenue ~USD 1.3B in 2024, down from >2.5B in 2018 (Light Reading). Nokia's CFO, Q3 2026: "quite limited what you can capture" in China [Call]. **The Q3 2026 call did not mention Huawei or high-risk vendors.**

**Dated events:**
- CEO Justin Hotard; CFO Marco Wirén [Call].
- Presidents: NI David Heard; **MI Emma Falck (from 17 Aug 2026)**; Technology Standards Patrik Hammarén.
- CTO & AI Officer Pallavi Mahajan. Chair Timo Ihamuotila (Apr 2026).
- **Q4/FY2026 report: 28 Jan 2027** (FY2027 outlook and an InP fab update expected).

---

## NOK Context

Nokia is one of the three non-Chinese, full-portfolio telecom-network vendors, alongside Ericsson and Samsung. Since 1 Jan 2026 it reports two primary segments:
- **Network Infrastructure (NI):** Optical Networks, much enlarged by Infinera; IP Networks (routing and data-center switching); and Fixed Networks (fiber access).
- **Mobile Infrastructure (MI):** Radio Networks (RAN), Core Software (cloud-native core, operations and security software), and Technology Standards (the patent-licensing business, formerly Nokia Technologies).

Non-core units sit in Portfolio Businesses pending disposal. Sales are also disclosed by **customer type**: Telecommunication Providers (~70%, flat), AI & Cloud (fastest growing), Mission Critical Enterprise & Defense, and Technology Licensees.

**Why this module exists:** Nokia's equity story changed in 12 months. Three things happened: the Infinera acquisition, the CMD reset (two segments, new 2028 targets), and the NVIDIA investment. Before, Nokia was an ex-growth RAN vendor with a royalty stream. The story now is an AI-connectivity company with a mature cash-generating base. The quarterly questions are:

1. **Is the NVIDIA partnership turning into commercial reality?** That means paid deployments, a disclosed revenue line, and value captured by Nokia rather than only by NVIDIA's GPUs.
2. **Is the AI & Cloud engine converting its order book into revenue *and* margin?** It has to do this against a capacity constraint and without destroying NI gross margin.
3. **Is the mature core stable enough to fund the pivot?** That means MI profit growing from its EUR 1.5B base, while the RAN market stays flat and component costs rise.

---

## NOK Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Nokia) | Owner |
|---|---|---|
| **Reporting basis** | EUR, IFRS, calendar FY. Interim reports late Jan / Apr / Jul / Oct (PDF with full tables + presentation + call). Nokia's own document is the "Interim Report"; it carries the financial tables (satisfies core Step 0 must-have #1). | — |
| **Comparable** | Nokia's non-IFRS basis: excludes restructuring and associated charges, PPA amortization/depreciation, transaction and integration costs, impairments, fair-value releases, certain provisions. **Comparable OP is the guided metric, the IOMA numerator, and drives management remuneration.** | 3b / Appendix |
| **Constant currency and portfolio** | Growth ex-FX and ex-acquisitions/divestitures (Infinera inorganic contribution through Feb 2026 removed). Grade growth on this basis; Q3 2026 onward it equals constant currency. | 3a |
| **Segments / BUs** | NI = Optical Networks, IP Networks, Fixed Networks. MI = Core Software, Radio Networks, Technology Standards. Portfolio Businesses; Group Common & Other (not a reportable segment). Quarterly: segment sales, gross profit, OP; BU sales only. | NK2 / NK4 |
| **Customer types** | Telecommunication Providers; **AI & Cloud** (hyperscalers, neoclouds, AI/cloud builders — spans Optical, IP and other BUs); Mission Critical Enterprise & Defense (MCE&D); Technology Licensees (= Technology Standards sales). Quarterly sales, cc growth. | NK2 / NK3 / NK4 |
| **AI & Cloud order intake** | Gross orders from AI & Cloud customers, disclosed in the CEO letter / call (not in the tables). No total backlog figure. Book-to-bill is derived (orders ÷ AI & Cloud sales) — label it derived. | NK2 |
| **Discontinued operations** | From Q2 2026: FWA CPE (sold) and Enterprise Campus Edge (held for sale). Comparatives are recast — check that prior-year figures in any table are the recast ones. | NK7 |
| **Technology Standards "catch-up"** | Revenue recognized for past periods when a new license is signed. Inflates the quarter it lands in; Nokia flags it qualitatively. | NK4c |
| **Q4 seasonality** | Q4 is structurally the largest quarter (operator budget flush, licensing). Nokia gives a QoQ sales assumption for the next quarter in the outlook table. | NK9 |
| **Document set** | Interim report + presentation + transcript (CEO + CFO). NVIDIA-side evidence: NVIDIA releases, GTC keynotes, NVIDIA 10-Q/13F for the stake. Peer documents per NK5a. | NK1 / NK5 |

---

## NK1. The NVIDIA Partnership — Investment Thesis and Tangible-Results Tracker (Yi pillar 1)

This section answers two questions every quarter: **what did NVIDIA buy, and is it working?** It also asks what Nokia got, and whether Nokia, not only NVIDIA, captures the value.

### NK1a. Thesis map: NVIDIA's hypotheses, and what would prove each

The deal bundles five distinct bets. Score each one separately, every quarter.

| # | NVIDIA's hypothesis (why invest) | What Nokia gets | Tangible evidence that would confirm it | Where it shows up in Nokia's disclosure | Status (Narrative / Validating / Evidenced / Contradicted) |
|---|---|---|---|---|---|
| H1 | **RAN baseband becomes accelerated computing on CUDA.** This opens a new silicon market in the last big compute domain run on custom ASICs and x86. A top-3 RAN vendor porting to CUDA is the anchor tenant. | Cheaper R&D path (merchant silicon roadmap) + differentiation vs Ericsson/Samsung | First paid commercial AI-RAN contracts; sites/units shipped; AI-RAN share of Radio sales; competitors adopting GPU baseband | Radio Networks commentary; customer announcements; any AI-RAN KPI | |
| H2 | **Cell sites become a distributed edge-AI grid.** Idle RAN compute runs inference, physical-AI and sensing (ISAC) workloads; operators monetize land, power and connectivity | New software/service revenue beyond connectivity (dApps, sensing, localized inference) | Operators charging for edge-AI services on AI-RAN sites; dApp partner revenue; utilization data | Elisa / DT / Orange / SoftBank service launches; Core Software or Radio commentary | |
| H3 | **6G gets defined as software on CUDA.** An upgrade path by software locks NVIDIA into the ~2030 6G cycle | 6G leadership position; installed-base upgrade revenue | 3GPP / AI-RAN Alliance specs reflecting the architecture; operator 6G RFPs specifying accelerated compute | Commentary only (long-dated) — check annually | |
| H4 | **Nokia networking inside NVIDIA's AI factories.** SR Linux on Spectrum-X, telemetry/fabric management, optical "explored" | Access to NVIDIA's AI-infrastructure channel; DC switching credibility | Named deployments of SR Linux on Spectrum-X; Nokia optical in an NVIDIA reference architecture; NVIDIA-attributed AI & Cloud wins | NK1e; IP Networks DC-switching commentary | |
| H5 | **A trusted, US-anchored telecom stack** ("bring telecommunication technology back to America") versus Huawei | Policy tailwinds; US share in sovereign/defense networks | US operator / government awards citing the partnership; high-risk-vendor swap wins | NK8 (swap ledger, policy ladder); MI Americas trend (NK4b); MCE&D / defense (NK3) | |

**Financial logic on NVIDIA's side (owned here):** USD 1.0B is small relative to NVIDIA's balance sheet. It works as a funded porting program plus a strategic signal plus an equity option. Mark the stake each quarter (NK1f). Never treat NVIDIA's mark-to-market gain as evidence the partnership works. It is evidence that Nokia's *other* businesses re-rated.

### NK1b. Operator commercialization funnel (count per stage, every quarter)

| Stage | Definition (gate) | Operators at this stage (name them) | Count this Q | Prior Q |
|---|---|---|---|---|
| 0. Announced | Public collaboration / MoU | | | |
| 1. Lab-validated | Lab results published (e.g., throughput, spectral-efficiency gain) | | | |
| 2. Live-network trial | Calls / workloads on a live operator network | | | |
| 3. Pilot deployment | Multiple sites carrying commercial traffic, end-2026 per Nokia | | | |
| 4. First paid commercial contract | Disclosed purchase / subscription contract (scope, sites, or value) | | | |
| 5. Scaled rollout | Multi-market or ≥ hundreds of sites; revenue disclosed or quantifiable | | | |

**Rule:** "customers engaged" (19 as of Q3 2026) is a stage-0+ count and is not demand. Only stages 4–5 count as commercial evidence. Log any drop in the headline engaged count, and any operator that moves backward (e.g., trial cancelled, vendor switched), as a re-framing event (NK1c).

### NK1c. Milestone & commitments ledger

Carry this ledger forward print to print. Never delete a missed item: mark it missed and keep it visible.

| # | Commitment (verbatim where possible) | Made | Due | Measurable test | Status (Met / On track / At risk / Missed / Re-framed) | Evidence |
|---|---|---|---|---|---|---|
| 1 | T-Mobile AI-RAN trials begin in 2026 | Oct 2025 | 2026 | live-network trial | Met (first live AI-RAN call, Oct 2026) | Ref. Anchors |
| 2 | AI-RAN pilot deployments "at the end of this year" | Jul 2026 | YE2026 | commercial-traffic pilot sites named | | |
| 3 | AI-RAN commercially available in 2027 | Jul 2026 | 2027 | GA announcement + first paid contract | | |
| 4 | Spectral-efficiency gain 50% by 2027 / >100% by 2028 (from >20% today) | Jul 2026 | 2027 / 2028 | **field** data on live networks (not lab) | | |
| 5 | AI-RAN revenue contribution from 2027 | Oct 2025 [3P] | FY27 | any disclosed AI-RAN revenue / KPI | | |
| 6 | Operator field trials: SoftBank, DT, BT (2027); Elisa commercial services (2027) | Oct 2026 | 2027 | each trial live / service launched | | |
| 7 | Software subscription model for AI-RAN features | Jul 2026 | 2027 | subscription terms / recurring revenue disclosed | | |
| 8 | SR Linux on Spectrum-X; optical in NVIDIA architecture ("explore") | Oct 2025 | open | named deployment / reference design | | NK1e |

Add new commitments as they are made (e.g., an AI-RAN revenue or attach target at the Jan 2027 report, or a 6G timeline).

**Re-framing log (owned here):** record when the yardstick moves instead of the result. Examples: "customers engaged" replacing "commercial contracts"; lab gains quoted where field gains were promised; "AI-native" relabeling of standard features; target dates sliding from "2027" to "as 6G approaches". Each re-frame counts as a negative unless it comes with better disclosure.

### NK1d. Economics & value-capture test (who gets paid?)

AI-RAN can succeed for NVIDIA (GPU and ARC sales through Dell, Quanta and Supermicro) while doing little for Nokia's P&L. Each quarter, answer these from primary documents. Write "not disclosed" where silent, and never estimate:
- **Hardware path mix:** AirScale capacity card versus standalone AI-RAN node versus Cloud RAN on ARC servers. Who books the server and GPU revenue: Nokia or the server OEM?
- **Nokia's take:** software subscription pricing, attach rate, and whether AI-RAN carries a higher or lower gross margin than ReefShark-based AirScale. Watch MI gross margin (NK4a) for dilution from merchant-silicon pass-through.
- **Operator TCO:** power per site, cost per bit, and selective deployment (dense urban cells) versus every site. The skeptic case (Reference Anchors) is that operators want lower costs, not data-center economics in the RAN. The Nokia claims must be met with field data.
- **Share effect:** has AI-RAN won or defended any RAN contract against Ericsson, Samsung or Huawei? A swap win citing AI-RAN is the strongest single proof point. Otherwise the platform is a feature in a flat market (NK4b).

### NK1e. Data-center networking leg (H4)

| Item | This Q | Prior Q | Notes |
|---|---|---|---|
| SR Linux on Spectrum-X: named deployments / customers | | | NVIDIA-channel evidence |
| Nokia optical in an NVIDIA reference architecture (scale-across / DCI) | | | was "explore" at signing |
| AI & Cloud wins Nokia explicitly attributes to the NVIDIA relationship | | | default = none; do not infer |
| NVIDIA-side mentions of Nokia (GTC keynotes, NVIDIA releases) | | | out-of-cycle — annotate date |

### NK1f. Relationship & stake health

- **Stake:** NVIDIA's position (166.4M shares, 2.90% at issue). Is it still held, per NVIDIA 10-Q / 13F (marketable equity), and has it been increased or sold? A sale is a first-order negative signal for H1–H5 regardless of Nokia's commentary.
- **Exclusivity:** coverage describes the deal as non-exclusive. Log NVIDIA AI-RAN work with Ericsson, Samsung or others, and Nokia work with other silicon (Intel, Arm, its own ReefShark). Hedging on either side dilutes the thesis.
- **Scope changes:** expansions (e.g., the Oct 2026 sovereign agentic-AI platform with Nemotron) versus quiet de-emphasis (NVIDIA dropping Nokia from telecom keynotes).

### NK1g. Partnership stage ladder (the NK1 verdict — owned here)

| Stage | Gate | 
|---|---|
| **0. Narrative** | Announcements, MoUs, lab demos only |
| **1. Validating** | Live-network trials with named operators; first field performance data |
| **2. Commercializing** | ≥1 disclosed paid contract (stage 4 in NK1b), GA product, pilot sites on commercial traffic |
| **3. Scaling** | Multiple paid operators/markets **and** a disclosed or quantifiable revenue contribution with margin read |

**Rules:** advancing a stage needs the gate met in primary documents **for two consecutive quarters**. A one-off announcement is not enough. Falling back (cancelled trials, slipped GA, NVIDIA stake sale) demotes immediately. **As of Q3 2026: Stage 1 (Validating).** The live T-Mobile call and Elisa workloads count, but there is no paid contract and no revenue.

**Reads:**
- **Do not let AI-RAN headlines stand in for growth.** Through 2026, the incremental profit is in NK2. If a print's tone leans on AI-RAN while NK2 orders soften, flag the substitution.
- **Two clocks:** NVIDIA's thesis can be "on track" (ecosystem, trials) while Nokia's economic thesis lags (no revenue, margin unknown). Score both in NK11.

---

## NK2. AI & Cloud Engine — Optical + IP Networking (Yi pillar 2: the qualified growth engine)

As of Q3 2026 this is the business that passes NK3's "sizable growth" test. It is tracked in full here.

### NK2a. Segment and customer-type rows (add to the core 3d table; core renders once)

Add these rows to core 3d: NI total; Optical, IP and Fixed (sales, reported and cc YoY, prior-Q cc, FY assumption); NI GM / OP / OM; NI by region; and the customer-type table (Telecom Providers / AI & Cloud / MCE&D / Technology Licensees, with cc YoY and % of group). Add a derived line for **Optical + IP combined growth**, compared with the FY2026 assumption and the 2027 25–30% assumption.

### NK2b. Orders, backlog & conversion (owned here)

| Item | This Q | Prior Q | YTD | Notes |
|---|---|---|---|---|
| AI & Cloud order intake (EUR) | | | | from CEO letter / call |
| AI & Cloud net sales (EUR) / cc YoY | | | | customer-type table |
| Book-to-bill (derived) | | | | label derived |
| Conversion guidance (share of orders → revenue within 12 months) | | | | Q2'26: "around half" |
| Order duration / long-term orders commentary | | | | supply-driven long orders inflate intake |
| Customer concentration (top hyperscaler share, # of AI & Cloud customers) | | | | Nokia discloses little — log any number |

**Reads:**
- **Lumpiness is expected; drift is not.** Q2 2026 intake (2.8B) was a step-function, and management warned orders would be lumpy. Judge on the rolling-4Q order sum, not one quarter. A rolling-4Q decline while sales still grow means the backlog is being drawn down: flag it.
- **Supply-driven pull-ins:** customers placing 12–18-month orders because of supply constraints pull forward intake and can overstate demand durability. Cross-check against hyperscaler capex guidance in the hyperscaler modules. Cite them; do not restate.
- **Conversion test:** next-4-quarter AI & Cloud sales should approach the stated conversion share of trailing orders. A persistent shortfall means the orders are longer-dated than implied, or the capacity ramp is late (NK2d).

### NK2c. Design-win & product ledger

Log each disclosed win once, then track it: IP hyperscaler design wins (count, function such as DC gateway, front-end or scale-across), optical hyperscaler wins, 800G ZR/ZR+ pluggable customers and shipment growth, multi-rail wins, line-system penetration (historically underpenetrated, per management), the new-DSP sampling and volume dates, and the 1.6T roadmap. Hotard's framing is that each IP win functions as its own revenue stream, so **log each win's ramp status** (sampled → shipping → volume) rather than only counting wins.

### NK2d. Capacity & supply

| Item | Status this Q | Commitment | Notes |
|---|---|---|---|
| InP Fab 2 (San Jose, 6-inch): production entry | | by YE2026 | volume / yield 2027 |
| Chandler fab | | ~2029 | flexibility for future demand |
| Capex vs guide (optical manufacturing) | | FY guide | timing shifts to 2027 logged in NK7 |
| Supply constraints cited (lasers, InP, memory, PCB, leading-edge silicon) | | — | test in NK5 vs supplier commentary |
| Working-capital investment "to secure supply" | | +EUR 400M in 2026 | NK7 owns the cash read |

**Read:** "Not demand constrained, would ship more if we could" is credible only if three things are true: lead times and backlog keep extending, inventory builds toward specific orders, and peers (Ciena, Coherent, Lumentum) report the same constraint. If peers ship +35–40% while Nokia Optical grows mid-to-high teens, the constraint is Nokia's capacity or share, not the industry's. That verdict belongs in NK5.

### NK2e. Margin path

| Item | This Q | Prior-Yr Q | Δ | 2028 KPI (NK6) |
|---|---|---|---|---|
| NI gross margin | | | | — |
| NI operating margin | | | | 13–17% |
| NI segment IOMA (Appendix) | | | | — |
| Opex investment commentary (IP/Optical growth spend) | | | | — |

**Reads:**
- **The dilution clock:** Q3 2026 NI GM fell 150 bps on "ramp-up of new products for AI & Cloud" in IP, with recovery promised in Q4. Treat it as a "temporary" item: start a clock. **If it is still cited after three consecutive quarters, reclassify it as structural** (hyperscaler pricing power), regardless of how management labels it.
- **Mix inside NI:** Fixed Networks pruning (CPE exit) lifts margin mechanically while it shrinks sales. Separate the pruning effect from genuine AI & Cloud operating leverage before crediting the OM gain.

---

## NK3. Growth-Candidate Screen — Other Growth Areas (Yi pillar 2: "if promising, track it")

Run this screen every quarter. It decides which businesses deserve dedicated tracking.

| Candidate | Disclosure line | Latest growth / size | Evidence of sizable growth? | Screen status |
|---|---|---|---|---|
| **AI & Cloud optical + IP** | customer type + BUs | +123% / 12% of group (Q3'26) | Yes — orders ≈3.7x sales YTD, 2027 guide 25–30% | **Promoted → NK2** |
| **AI-RAN** | none yet | no revenue | Pre-revenue; option value | **Routed → NK1** (revenue, once disclosed, scored there) |
| **Defense / Mission Critical Enterprise** (Nokia Defense incubation unit, Nokia Federal Solutions, ICEYE sovereign LEO satcom) | MCE&D customer type | +7% cc Q3; +6% 9M | Not yet — mid-single-digit growth; contract wins (e.g., MDA SHIELD IDIQ) are vehicles, not revenue | **Watch** |
| **Telecom-operator optical / subsea / east-west transport** (AI-driven telco upgrades) | inside Optical (no split) | Optical grew "also with Telecommunication Providers" | Partly — only qualitative | **Watch** — ask for split |
| **InP / photonics monetization beyond own products** (Hotard: "multiple avenues") | none | — | Unknown | **Watch** |
| **Technology Standards new verticals** (consumer electronics, multimedia/video, automotive, IoT) | Technology Licensees | +8% Q3 (with catch-up) | No — steady, high-margin; mature (NK4c) | **Mature** |
| **Autonomous networks / agentic AI (Core Software, with NVIDIA Nemotron)** | Core Software | −13% Q3 | No — declining | **Mature (NK4d)**; revisit if Core Software returns to growth |

**Promotion rule (owned here):** a candidate is promoted to its own tracked section, flagged to Yi for the next module update, when **any one** of these holds in primary documents:
1. Its disclosed line grows **≥15% cc for two consecutive quarters** at **≥ ~5% of group sales**.
2. A disclosed order or contract of **≥ ~EUR 250M** is attributable to it.
3. Management sets a **quantified target** for it.

**Demotion:** two consecutive quarters below 5% growth, or a disclosure line withdrawn.

---

## NK4. The Mature Core — Mobile Infrastructure and the Telecom-Operator Base (Yi pillar 3)

The test is whether this base is **stable, cash-generative, and slowly expanding margin**, which is what it must be to fund NK1–NK2. The 2028 KPIs (NK6) are the yardstick: MI GM 48–50%, and MI OP growing from EUR 1.5B.

### NK4a. MI rows (add to core 3d)

Add these rows to core 3d: MI total; Radio, Core Software, Technology Standards (sales, reported and cc YoY, prior-Q cc); MI GM / OP / OM; MI by region (Americas / APAC / EMEA cc). Also add **MI ex-Technology Standards sales growth** (derived), which strips the high-margin royalty line to show the hardware/software core.

### NK4b. Radio Networks — market vs share vs timing

- **Market:** compare Nokia's Radio cc growth with Dell'Oro's RAN market direction and Ericsson's Networks organic growth (NK5c). In a market Dell'Oro sees as broadly flat for 2026, Radio growth above the market must come from **share**, **timing** or **regional mix**. Name which one.
- **Linearity / pull-forward tracker:** Q3 2026 Radio included revenue accelerated from Q4 into Q3 (management: faster project execution, "not prebuying"). Carry the quarter-shift forward. **Q4 2026 Radio must be read net of the pulled-in amount.** Read H2 as one period if Nokia does not quantify it.
- **Regional read:** MI Americas fell 13% cc in Q3 2026 while EMEA rose 12% and APAC 10% (Japan, India). The Americas weakness is consistent with the AT&T RAN transition to Ericsson (context, RE-VERIFY against Nokia's own commentary). Peer Americas was about flat. Is Nokia's EMEA strength share gain (e.g., high-risk-vendor swaps, logged in NK8) or market? The test is in NK5.
- **Price vs cost:** management expects a flat market with pricing rising on cost inflation (memory, PCBs, leading-edge nodes; customers asking for 12–18-month visibility). Track whether MI GM holds as multi-year contracts reprice slowly. Ericsson flagged the same pressure.

### NK4c. Technology Standards (patent licensing)

| Item | This Q | Prior-Yr Q | Notes |
|---|---|---|---|
| Net sales / cc YoY | | | |
| Catch-up included? (Y/N, qualitative size) | | | strip for run-rate |
| Run-rate estimate (trailing 4Q ex-catch-up) | | | label derived |
| New license signings / renewals / litigation (named counterparties, vertical) | | | ledger |
| Next-quarter commentary (Q4'26: slower deal activity, lower revenue guided) | | | |

**Reads:** smartphone licensing is largely renewed and acts as an annuity. Growth comes from new verticals and from litigation outcomes. A quarter "beating" on catch-up is not a run-rate change. Technology Standards is a large share of MI profit, so **always show MI OP margin with and without the Technology Standards contribution** when Nokia's commentary credits it (as in Q3 2026).

### NK4d. Core Software

Core Software fell 13% in Q3 2026. Management cited two causes: de-emphasized applications (a strategic pruning choice) and server-infrastructure supply constraints (an external factor). **Split the two**: pruning is permanent, supply is timing. Ask whether the agentic/autonomous-networks platform (NVIDIA Nemotron, NK1f) is reversing the trend, and whether cloud-native core wins continue.

### NK4e. Fixed Networks (telecom-operator side of NI)

The CPE exit is deliberate, low-margin pruning under long contracts that runs through 2026. OLT (operator equipment) is stable at ~45% port share ex-China, and per management the BU is dilutive but not loss-making. Track OLT stability, order intake (strong in Q3 2026), and when the pruning laps. Do not score Fixed's decline as a failure while it matches the stated pruning plan. Do score it if OLT itself starts declining.

### NK4f. The cost engine (restructuring → operating leverage)

| Item | This Q | Commitment | Notes |
|---|---|---|---|
| 2023–26 program gross savings | | EUR 0.8–1.2B by end-2026 (tracking high end) | stated achieved? |
| China / Nokia Shanghai Bell integration | | 12–24 months, ~90% by YE2026 | |
| Europe programs | | ~EUR 200M charges 2026 | savings not quantified — log if given |
| Infinera net synergies | | EUR 200M by end-2026 | |
| Group Common & Other cost | | EUR 150M opex by 2028 (from 350M run-rate) | check definition: opex vs segment OP loss |
| SG&A and R&D trend (comparable) | | — | savings visible or reinvested? |

**Read:** management says operating leverage is "visible but masked by portfolio moves and cleanup" [Call]. Test it with MI IOMA and NI IOMA (Appendix). In a flat RAN market, **MI OP growth should come mostly from cost** (SG&A down, R&D refocus). If MI OP grows only through Technology Standards catch-ups or Radio timing, the cost engine is not yet delivering.

---

## NK5. Cross-Examination — Peer Intake, Claim Ledger, Relative Spreads (claim-check method)

This section exists because management commentary is not evidence. It owns all peer data and all attribution verdicts, and applies Yi's claim-check method.

### NK5a. Peer document intake (extends core Step 0)

| Peer set | Peers | Required | Calendar alignment | Basis |
|---|---|---|---|---|
| **RAN / mobile** | **Ericsson** (required), Samsung Networks (Samsung Electronics' Networks line), Huawei / ZTE via Dell'Oro | Ericsson quarterly report + call | Ericsson reports ~1 week before Nokia, same calendar quarter | SEK, organic |
| **Optical** | **Ciena** (required), Cisco (Acacia), Huawei optical via Dell'Oro / Cignal AI; components: Coherent, Lumentum; DSP: Marvell (`mrvl.md`) | Ciena release | Ciena fiscal quarters end early Feb / May / Aug / Nov — label the ~1-month offset | USD, reported |
| **IP / DC switching** | Cisco, Arista, HPE (Juniper) | releases | off-calendar for Cisco — label | USD |
| **Operator capex (customers)** | AT&T, Verizon, T-Mobile US, Deutsche Telekom, Vodafone, Orange, Indian operators; hyperscalers via their modules | capex guidance | latest available | — |
| **AI-RAN** | NVIDIA (telecom commentary), Ericsson / Samsung AI-RAN positions, AI-RAN Alliance | releases / keynotes | out-of-cycle — date-stamp | — |

Peer primary documents are primary sources *for the peer*; third-party coverage is labeled per core Source Discipline. If a same-quarter peer document is missing, use the latest from Reference Anchors and label every cell **"stale — [period]"**.

### NK5b. Definitional crosswalk (use before comparing anything)

| Concept | Nokia | Ericsson | Ciena |
|---|---|---|---|
| Growth basis | constant currency & portfolio | organic (ex-FX, ex-M&A) | reported USD |
| RAN line | Radio Networks (BU sales) | Networks segment (RAN + transport + services) | — |
| Licensing | Technology Standards (BU) | IPR licensing inside segments (ARR quoted) | — |
| Optical | Optical Networks (BU) | not a focus | total company |
| Margin | comparable segment GM / OP | adj GM / adj EBITA by segment | adj GM / adj OM |
| Hyperscaler exposure | AI & Cloud customer type + orders | not separated | concentration disclosure (≥10% customers) |

**Rule:** compare **directions and deltas** (growth rates, bps changes), never margin **levels**, across companies.

### NK5c. Peer panels — same quarter

**RAN panel:** Radio growth vs Ericsson Networks organic vs Dell'Oro market direction; regional growth (Americas / EMEA / APAC) side by side; GM direction; pricing and component-cost language; Q4 guide shape.

**Optical / IP panel:** Nokia Optical and IP cc growth vs Ciena revenue growth vs Cisco/Arista DC switching growth; GM direction; capacity/supply language; hyperscaler concentration.

### NK5d. Claim ledger (owned here)

For each causal claim this quarter (credit or blame), fill one row.

| Claim (who said it) | Type (credit / blame) | Metric & size | Testable prediction ("if true, we should also see…") | Evidence by lens (macro / peers / substitutes / suppliers / customers) | Size check (arithmetic) | Verdict |
|---|---|---|---|---|---|---|

**Verdict scale** (claim-check skill): **Corroborated** / **Partly corroborated** / **Unverified** / **Contradicted**.

**Standing claims to re-test every print (seeded Q3 2026):**
1. "AI & Cloud growth reflects our differentiated portfolio." Test tide vs share: Nokia Optical +18% cc against Ciena +37% suggests **tide, not share**, so far. Nokia's AI & Cloud +123% comes off a small base.
2. "Not demand constrained; supply is the constraint." Test against supplier and peer constraint language and inventory build (NK2d).
3. "Radio growth partly from Q4→Q3 timing, not prebuying." Test against the Q4 Radio print and Ericsson's Q4 Networks.
4. "MI margin from product mix, commercial discipline, cost reduction." Test against MI GM (stable), opex trend, Technology Standards share of the uplift, and Ericsson's margin direction.
5. "Core Software decline = de-emphasis + server supply." Test the split (NK4d) and peer server/memory constraints.
6. "NI GM dilution from IP product ramp is temporary." Test with the dilution clock (NK2e).
7. "AI-RAN platform is uniquely differentiated (spectral efficiency)." Test against field data versus the skeptic file and Ericsson/Samsung claims.

**Recurring-excuse rule:** the same external driver cited for three or more consecutive quarters without peer corroboration is reclassified as **company-specific**.

### NK5e. Relative-spread table

| Spread (Nokia minus peer, same basis) | This Q | Prior Q | 4Q trend |
|---|---|---|---|
| Radio cc growth − Ericsson Networks organic (pts) | | | |
| MI Americas − Ericsson Americas (pts) | | | |
| Optical cc growth − Ciena revenue growth (pts) | | | |
| IP cc growth − DC-switching peer growth (pts) | | | |
| GM change spread (bps YoY) — MI vs Ericsson Networks; NI vs Ciena | | | |

**Read:** a narrowing optical spread (Nokia catching Ciena) once InP Fab 2 ramps would be the cleanest proof that NK2's constraint was capacity, not competitiveness.

---

## NK6. 2028 Targets & Strategic-KPI Scoreboard (street complement — pending Yi's pruning review)

Analysts benchmark every print against the CMD framework. Render this once per report.

| KPI (CMD Nov 2025) | 2028 target | Latest (TTM or YTD, label) | Run-rate trajectory | Status (Ahead / On track / Behind) |
|---|---|---|---|---|
| Comparable OP | EUR 2.7–3.2B | | FY26 guide 2.1–2.6B | |
| NI net sales CAGR 2025–28 | 6–8% | | 2026 assumption 12–14% | |
| Optical + IP CAGR 2025–28 | 10–12% | | 2026 > 18–20%; 2027 25–30% | |
| NI operating margin | 13–17% | | | |
| MI gross margin | 48–50% | | | |
| MI operating profit | grow from EUR 1.5B | | | |
| Group Common & Other opex | EUR 150M | | | |
| FCF conversion | 65–75% | | FY26 35–55% | |

**Read:** Optical + IP is running far ahead of its CMD CAGR while FCF conversion runs behind. Watch whether the Jan 2027 report **raises the 2028 OP target**, a positive re-frame backed by better numbers, or quietly keeps it while growth assumptions rise. The latter would imply the incremental growth is being reinvested or carries lower margins.

---

## NK7. Cash, Earnings Quality & Capital Allocation (street complement — pending Yi's pruning review; extra rows on core 3b / 3f / 3g)

Coverage of the Q3 2026 share drop centered on cash, not earnings [3P], so this section carries real weight.

- **Extra rows on core 3g:** FCF and FCF conversion (YTD) against the FY guide; NWC change split into receivables / inventory / liabilities, plus receivable sales (factoring) where disclosed; the "secure supply" working-capital investment against the EUR 400M plan; restructuring cash against the FY guide; capex against the guide, with the timing shifted into 2027.
- **Comparable vs reported gap (extra row on core 3b):** restructuring charges recur every year of the 2023–26 program and have stepped up in 2026. Show the multi-year average restructuring charge, and comparable OM with it included. Per core 3c-2's guardrail, **recurring restructuring stays in ROIC NOPAT**.
- **Below-the-line quality:** comparable EPS includes **venture-fund revaluation gains** (comparable financial income guided +EUR 300–400M for 2026). Show comparable EPS with and without the venture-fund contribution when disclosed. Do not credit an EPS beat to operations if it came from fund marks.
- **Capital allocation:** dividend installments and remaining authorization; buyback progress; net cash trend (falling through 2026); new debt.
- **Divestiture ledger:** each Portfolio Business, with buyer, close date and consideration (cash vs equity stakes, e.g., the Inseego shares and warrants). Log the remaining units' outcome against the "conclude during 2026" commitment.

---

## NK8. Trusted-Vendor & Huawei-Replacement Tracker (Yi addition)

Huawei is the world's #1 RAN vendor and is also large in optical, IP and fixed access. Many European and emerging-market networks run on its equipment. **Policy, not technology, decides whether a swap market opens** for Nokia, Ericsson and Samsung. The effect cuts both ways: forced swaps are share gains in a flat RAN market, while retaliation by China, Huawei's pricing in contested markets, and operator pushback are the costs. Hard numbers live in Reference Anchors.

### NK8a. Policy tracker (one row per jurisdiction; update every print)

| Jurisdiction | Instrument | Scope (core / RAN / transport / fixed / optical) | Deadline | Status this Q | Δ vs prior Q | Read for Nokia |
|---|---|---|---|---|---|---|
| EU | CSA2 (binding high-risk-supplier phase-out) | mobile ≤36 months from list; fixed and satellite covered | from list publication | | | |
| Germany | Jul 2024 operator agreement | core; access/transport management systems | end-2026 / end-2029 | | | |
| UK | Telecoms Security Act designations | all 5G | end-2027 | | | |
| Other EU (Spain, Italy, France, Portugal, Sweden, Poland, others) | national toolbox measures | varies | varies | | | |
| US | FCC rip-and-replace; covered list | all | project deadlines | | | |
| India / other trusted-source regimes | trusted-source rules | 5G | — | | | |
| China (reverse) | CAC security reviews of foreign vendors | all | — | | | |

**Rules:** log only binding steps (adoption, designation lists, national deadlines with penalties, funded programs) as **status changes**. Speeches, letters and recommendations go in the Δ column as "rhetoric" and never move the NK8e ladder.

### NK8b. Swap ledger (named contracts only)

| Operator | Country | Domain (RAN / core / transport / optical / fixed) | Replaced vendor | Winner (Nokia / Ericsson / Samsung / split) | Scope (sites / value) | Announced | Delivery window | Source |
|---|---|---|---|---|---|---|---|---|

Also keep a **contested-markets** sub-ledger: named wins or losses against Huawei/ZTE in markets with no ban (Middle East, Africa, Latin America, Southeast Asia). That is the clean read on whether Nokia competes on product and price where policy doesn't help.

**Share-of-swap read:** count Nokia versus Ericsson versus Samsung awards in the ledger, rolling eight quarters. A swap market that Ericsson wins disproportionately is a negative read on Nokia's RAN competitiveness, even if it is a positive for the sector.

### NK8c. Swap-pool sizing (frame, not forecast)

Compare third-party pool estimates (Reference Anchors) with Nokia's MI scale: the mobile-only European pool, spread over a ~3-year phase-out, against Nokia's ~EUR 11–12B annual MI sales. Then split by plausible winner share. **State every assumption, and label the result derived.** Discount operator-sourced cost figures: operators lobbying against a ban have an incentive to overstate them, as Light Reading noted of the GSMA estimate. Also net out the natural refresh cycle: equipment due for replacement anyway is not incremental demand, only a vendor-choice event.

### NK8d. Evidence in Nokia's numbers

| Signal | This Q | Prior Q | Read |
|---|---|---|---|
| MI EMEA cc growth vs Ericsson EMEA organic (spread, per NK5e) | | | swaps should show up as a positive spread |
| Named European RAN / core awards (from NK8b) | | | |
| Nokia commentary on high-risk-vendor swaps (verbatim; log silence) | | | Q3 2026: no mention |
| Capacity claims vs swap demand (Germany/Spain argue Nokia/Ericsson are at capacity) | | | test against Nokia's own supply commentary (NK2d, NK4b) |
| China-related sales trend (annual country data in the 20-F; quarterly only if disclosed) | | | |
| Sovereign / defense wins framed as "trusted" (cross-ref NK3 Defense row) | | | |

**Rule:** Nokia gets credit for swap-driven growth only when a named award (NK8b) or Nokia's own primary-document commentary ties the growth to a swap. Otherwise, EMEA strength is graded in NK5 as market, timing or share, without the swap label.

### NK8e. Swap-thesis ladder (owned here)

| Stage | Gate |
|---|---|
| **0. Proposed** | Binding EU law in the legislative process; national programs patchy; scattered swap wins |
| **1. Enacted** | CSA2 adopted **or** ≥2 of Germany / Italy / Spain set RAN-hardware deadlines with penalties |
| **2. Tendering** | First high-risk-supplier list published (EU clock starts) and operators issue swap RFPs; named awards accumulate in NK8b |
| **3. Revenue** | Nokia attributes orders or sales growth to swaps in primary documents, and the NK5e EMEA spread is positive for two consecutive quarters |

**As of Q3 2026: Stage 0 (Proposed).** Demote on a dilution of CSA2 (e.g., the phase-out made optional or national) or on an EU–China deal that shelves designations.

**Downside watch (scored alongside the ladder):** Chinese retaliation against Nokia (tender exclusion, CAC rejections, actions against Nokia Shanghai Bell, trade measures). Disputes with Chinese licensees that touch Technology Standards. Operators deferring growth capex to fund compliance (neutral for vendors in total, negative for NK2-adjacent telco optical spend). Huawei price aggression in contested markets.

**Reads:**
- **Policy optionality is not revenue.** Through 2026 the tracker is a watch item. It becomes a pillar only at Stage 2. Do not let "trusted Western vendor" rhetoric in a print stand in for named awards.
- **Ericsson is the benchmark.** The swap market is shared, so Nokia's thesis is about its share of the swaps, not the swaps' existence.
- **H5 linkage:** NVIDIA's "trusted US-anchored stack" bet (NK1a H5) is evidenced here, not in NK1. Cite NK8 there.

---

## NK9. NOK Guidance Annotations for Core 3e (no separate table)

- **Assumption-table path:** Nokia's outlook table carries assumptions for QoQ seasonality, NI growth, financial income, tax, capex, FCF conversion and restructuring. Add a **"path" column** (Jan → Apr → Jul → Oct) for every row, using Reference Anchors as the history. Classify each revision as operational (NI growth, Q4 shape) or financial/technical (venture funds, discontinued ops, tax).
- **Q4-implied math (owned here):** implied Q4 comparable OP = FY guide − 9M actual. Q3 2026 template: 9M was EUR 1,340M against a 2.1–2.6B guide, so Q4 is EUR 760M–1,260M, and "above midpoint" requires Q4 > ~1,010M. Implied Q4 sales come from the stated QoQ assumption (+20–24%, about EUR 6.18–6.39B). Compare implied Q4 OM with the prior-year Q4, and net Radio's Q3 pull-in out of the Q4 base (NK4b).
- **Forward IOMA:** compute it from the implied Q4 and from any FY2027 guide (Jan 2027) per the Appendix.
- **2027 framing:** the Q3 2026 Optical + IP 25–30% figure is an "assumption", not formal outlook. Track whether it becomes formal guidance in Jan 2027, and whether it is raised, held or cut.

---

## NK10. NOK-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list. Do not create a separate catch-all section.

- **Tariffs and trade:** US/EU tariff changes on network equipment and components (Huawei / high-risk-vendor policy and China retaliation are owned by NK8, not repeated here).
- **Operator capex signals:** major operator capex guides and RAN/transport tenders won or lost (named), and any AT&T-style share shifts.
- **Leadership:** MI President Emma Falck's first priorities (from Aug 2026), CTO/AI organization, and board changes.
- **M&A:** bolt-ons in optical/IP/photonics, the remaining Portfolio Business exits, and any interest in or from strategic partners.
- **Technology Standards litigation:** new suits, injunctions or settlements, and regulatory or court-driven changes to SEP licensing and FRAND rate-setting.
- **Venture-fund / equity stakes:** fund marks, the Inseego stake, and the treatment of other holdings.
- **Supply chain:** memory, PCB and leading-edge component cost inflation, and the cost pass-through mechanism in contracts.
- **IFRS 18** adoption from 1 Jan 2027 (presentation changes to operating profit subtotals). Check comparability of the Jan 2027 report.
- **Anything in Q&A** that pressed on order-book size, AI-RAN economics, 2027 margins or FCF. Record the question and whether it was answered (e.g., Q3 2026: no order-book total, no AI-RAN revenue or pricing).

If none surface, write "no NOK-specific overlay items this quarter."

---

## NK11. NOK Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1a. NVIDIA partnership: NVIDIA's thesis (ecosystem, trials, stake held) | Stage 0–3 + direction | | NK1a / NK1f / NK1g |
| 1b. NVIDIA partnership: Nokia's economics (paid contracts, revenue, margin capture) | Not started / Emerging / Contributing | | NK1b / NK1d |
| 2. AI & Cloud engine: orders, conversion, capacity, NI margin | Accelerating / Steady / Slowing | | NK2 |
| 3. Growth screen: any promotion or demotion this quarter | — | | NK3 |
| 4. Mature core: MI profit vs EUR 1.5B base, GM vs 48–50%, Radio market/share/timing split | Improving / Stable / Deteriorating | | NK4 |
| 5. Attribution balance: claims corroborated vs contradicted | counts | | NK5 |
| 6. Trusted-vendor swap thesis: policy stage + swap wins in the numbers, net of China retaliation | Stage 0–3 + direction | | NK8 |
| Complements (modifier): 2028 scoreboard; cash & earnings quality | Ahead / On track / Behind | | NK6 / NK7 |

**Standing synthesis question (owned here):** *is Nokia becoming an AI-connectivity growth company, with the mature core funding the pivot, or is it a flat-market RAN vendor whose AI story rests on one optical acquisition plus an NVIDIA option?* Answer from NK2's conversion evidence, NK4's MI profit trend, and NK1's stage. Do not answer from tone.

**Close (2–3 sentences):** which engine moved the quarter, the NVIDIA stage and the single data point that would advance it, and the mature core's verdict.

---

## Appendix: IOMA Conventions, ROIC Notes & Durable Franchises

**IOMA conventions for NOK (owned here):**
- **Default:** IOMA on **comparable operating profit**, YoY, per core 3c. Comparable is Nokia's guided, remuneration-linked metric.
- **Segment IOMA:** NI IOMA = ΔNI OP ÷ ΔNI sales; MI IOMA = ΔMI OP ÷ ΔMI sales. Lead with the segment that diverges from the group. Q3 2026 template: group 35%, NI 24%, MI 44% (derived; all are in Reference Anchors).
- **MI ex-Technology Standards IOMA** when Technology Standards moves materially. Nokia does not disclose its BU profit; if no BU OP is given, show the sensitivity under stated assumptions, labeled as such, or write "not computable".
- **Constant-currency variant** when FX moves sales materially (USD exposure in NI Americas).
- **Restructuring-burdened IOMA:** recompute including restructuring charges while the 2026 step-up persists (NK7).
- **Forward IOMA** from the Q4-implied math (NK9) and from FY guidance when given.

**ROIC notes:** use core 3c-2. Goodwill is material after Infinera, so show the ex-goodwill line. Restructuring recurs every year, so it stays in NOPAT per the guardrail. Exclude venture-fund gains (they are below OP anyway). Assets/liabilities held for sale (ECE) are excluded from invested capital when disclosed.

**Named durable franchises (track explicitly; capture versions and generations at runtime):**
- Nokia: anyRAN, AirScale, ReefShark, MantaRay, Nokia Bell Labs, SR Linux, Deepfield, Network as Code, Infinera-heritage ICE coherent optics, 800G ZR/ZR+ pluggables, multi-rail, InP fabs (San Jose, Chandler), Nokia Federal Solutions / Nokia Defense.
- NVIDIA: Aerial / ARC (ARC-Pro), CUDA, Spectrum-X, Nemotron.
- Competitors: Ericsson (custom silicon RAN, Cloud RAN), Samsung vRAN, Huawei, Ciena WaveLogic, Cisco Acacia, Arista.
- Operator AI-RAN programs: SoftBank AITRAS, T-Mobile AI-RAN Innovation Center.
