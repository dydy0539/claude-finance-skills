# Aehr Test Systems (AEHR) — Company-Specific Module

Read this module when analyzing Aehr Test Systems earnings. It extends the core earnings-analysis skill around Yi's stated priorities:

1. **Progress with potential customers:** where each evaluation, benchmark and qualification stands on the road to production.
2. **Backlog and revenue:** whether the order book converts into revenue on schedule and covers the guide.
3. **New-customer orders.**
4. **Wins:** device, program and production wins, graded by how far they have turned into purchase orders and revenue.

Three more priorities were added Nov 3, 2026, and each runs as a **standing tracker on every print**:

5. **Consumables vs equipment sales** (AE4a).
6. **Customer diversification and concentration** (AE4b).
7. **Whether capacity is enough to satisfy orders** (AE5a–b).

Everything else (P&L, margins, balance sheet, cash flow, share count) runs through the core sections. This module adds only the AEHR-specific reads, ledgers and trackers.

**Organizing principles.**
- **Orders lead revenue; backlog is cancellable.** Aehr sells a small number of high-value systems plus consumables, so a quarter's revenue is mostly last quarter's bookings shipping. The order book is the near-term truth, but most purchase orders can be cancelled or rescheduled with limited penalties [10-K]. Every print gets a backlog roll-forward test (AE1).
- **Customers are mostly unnamed — track them by stable descriptor codes.** Aehr describes customers ("lead hyperscale customer", "major supplier of AI accelerators, CPUs, and network processors") rather than naming them. AE2 gives each one a code and moves it up a stage ladder only on documented evidence. Engagement language ("interest", "discussions", "visits") never advances a stage.
- **A win is credited by tier: award → PO → revenue → repeat.** A customer forecast or "production win" without a purchase order is a Tier A claim; only booked orders count toward the bottom line (AE3).
- **Management attributions are hypotheses.** Claims that AI processor makers are moving burn-in to wafer level, that SiC demand is recovering, or that silicon photonics is ramping are tested against customer and peer evidence (AE7).

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table and interpretive point is written **once**, in its owning section; every other section cites it by ID ("per AE1").

| Topic | Owner | Everyone else |
|---|---|---|
| Fiscal calendar and the FY27 year-end change, bookings / backlog / effective-backlog definitions, product categories, non-GAAP basis, guidance cadence | **Definitions table** | cite the rule, never restate it |
| Order-book table (bookings, book-to-bill, backlog, effective backlog), roll-forward integrity test, conversion, guide coverage, bookings quality, leading indicators | **AE1** (core 3a slot carries revenue only) | AE6 and AE10 cite it |
| Prospect stage ladder, prospect ledger, customer-breadth counter, disclosure-fade log, timing clocks | **AE2** | AE3 credits orders, AE10 scores |
| Order ledger (every disclosed order), win tiers, new-customer vs new-device vs new-market wins, out-of-cycle order releases | **AE3** | AE1 sums them into bookings |
| **Consumables vs equipment tracker** (quarterly contactor $ and % vs systems + services, FY rows, FY expectation, implied rest-of-year) | **AE4a** (table renders in core 3d; reads in AE4) | AE10 pillar 6 cites it |
| **Concentration & diversification tracker** (10% customers, top-five share, end-market and geography mix, ledger S4+/S5+ counts, breadth claim, largest-order share) | **AE4b** (table renders in core 3d; reads in AE4) | AE2c supplies the ledger counts; AE10 pillar 5 cites it |
| Other mix cuts (platform, market, product category) | **AE4c** (rows in core 3d) | — |
| **Capacity tracker** (management statements by print) and **capacity-vs-orders test** (backlog vs demonstrated and stated throughput, run-rate needed, stress case, strain indicators, verdict) | **AE5a–b** | AE1c and AE6 cite the verdict; AE10 pillar 7 |
| Gross-margin mix reads, opex leverage | **AE5c** (numbers render in core 3b) | — |
| Guidance annotations, commitments ledger, re-framing log, credibility score | **AE6** (annotates core 3e) | — |
| Customer, peer and competitor cross-reads; attribution verdicts | **AE7** | every section cites AE7 verdicts |
| Working capital, deposits, deferred taxes, equity raises, dilution | **AE8** (annotates core 3f / 3g) | — |
| Catch-all / bottom line | **core 3j** with AE9's prompts / **AE10 replaces core Step 4** | — |
| IOMA and ROIC conventions (render in core 3c), valuation hook, named franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Reference Anchors — last updated Q1 FY27 (quarter to Sep 25, 2026; reported Nov 2, 2026; first full run Nov 3, 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Source tags: **[PR]** earnings release (8-K Ex. 99.1); **[PR-order]** standalone order announcement between prints; **[10-K]** / **[10-Q]**; **[8-K]** other current reports; **[Call]** earnings call (MarketScreener verbatim transcripts Q1 FY26 – Q1 FY27 are saved in `AEHR/`); **[3P]** third-party, labeled; **(derived)** computed here. $M unless stated.

**Consumables vs equipment history (AE4a seed)** [Call; FY sums tie to 10-K "Contactors"]. "Contactor revenue" = WaferPaks + BIMs + BIBs. Format: contactors $ / % of revenue; systems + services (derived).
- Q1 FY25 12.1 / 92% (≈1.0) · Q2 FY25 8.6 / 64% (≈4.9) · Q3 FY25 5.9 / 32% (≈12.4) · Q4 FY25 ≈4.2 / 30% (≈9.9; derived from "30% in the prior year period").
- Q1 FY26 2.6 / 24% (8.4) · Q2 FY26 3.4 / 35% (6.5) · Q3 FY26 3.0 / 29% (7.3) · Q4 FY26 5.8 / 31% (13.0).
- **Q1 FY27 13.5 / 41% (19.5)**.
- FY25 30.8 / 52%; FY26 14.8 / 30% (CFO: "29%"); FY27 expectation "about 35%" ≈ 52.5 (derived), implying ≈33% for Q2–Q4.
- Management model: "around the 30%" (CFO, Nov-26); "consistently be at 30% or more" (Apr-26); "could be 50%… even in a good year" (CEO, Nov-26).
- Heuristic (CEO, Nov-26): "about 1/3 of every sale is WaferPaks, 2/3 is systems". Installed base re-buys WaferPaks every 1–3 years: ≈1,000 wafers of capacity (≈100 nine-blade systems) → ≈300 WaferPaks a year.

**Capacity statements (AE5a seed)** [Call]:
- Oct-25: Fremont renovation, capacity "by at least 5x".
- Jan-26: "capacities exceeding 20 systems a month at either package or wafer level".
- Apr-26: Southeast Asia CM adds ">20 additional Sonoma systems per month".
- Jul-26: Fremont ≈20 systems a month **combined** package or wafer (not 20 each), one shift, "we don't have the people to ship tenfold"; CM ≈20 Sonoma a month; "not capacity limited even at the $150 million revenue levels"; power-supply vendors raised prices "40%"; "almost everything in my backlog, we could ship before the customer has requested it".
- Nov-26: CM shipping Sonoma direct to the Taiwan OSAT, "ramp proceeded smoothly"; >12 Sonoma a month shipping and installing; infrastructure "to be able to do above $150 million"; WLBI in-house final-assembly hours to ≈1/3 "by the end of the year" (≈3× WLBI capacity); "currently not… supply limited"; customers pulled Q2 shipments into Q1; Hsinchu lease.
- ASPs [Call]: production Sonoma incl. consumables "$600,000, $700,000 apiece" (Jul-26); WLBI system incl. WaferPaks "closer… $5 million" (Jul-26) to "$6 million, $7-plus million" (Nov-26).
- Sizing (CEO, Nov-26): 5–10 nine-wafer systems per 1M units a year → $35–70M per 1M units; 2027 accelerators "around 25 million units", CPUs "double that".

**Concentration & diversification (AE4b seed):**
- 10% customers: FY24 two (67%, 17%); FY25 two (39%, 15%); FY26 three (26%, 14%, 11%) [10-K]. Q4 FY26: three >10% (two AI, one data-center optical transceiver) [Call Jul-26].
- Top-five share: 93% / 77% / 70% [10-K].
- Market mix: FY24 SiC-for-EV >95%. FY26 AI ~71%, optical ~20%, non-EV-SiC ~95% of revenue. FY27 plan AI "70-ish", SiPh 15–20%, power/other the rest, no memory [Call Jul-26]. SiC "less than 10%" of FY26 [Call Nov-26]. **Market mix and the 10% count were not given on the Nov-26 call (dropped metrics).**
- Largest single order ÷ quarter bookings: $41M hyperscaler PO (Apr-26) ≈68% of Q4 FY26; $22M AI-W1 ≈47% of Q1 FY27 (derived).
- Ledger counts at Nov-26 (AE2c): S4+ 10 (13 incl. stalled/faded); S5+ 4.

**Quarterly arc** [PR]:

| Quarter (period end) | Revenue | YoY | Non-GAAP GM (derived) | Non-GAAP op inc | GAAP NI | Non-GAAP NI / EPS | Bookings | Book-to-bill (derived) | Backlog | Effective backlog (as of) |
|---|---|---|---|---|---|---|---|---|---|---|
| Q4 FY25 (May 30, 2025) | 14.09 | −15% | 34.7% | (0.55) | (2.90) | (0.25) / (0.01) | 11.1 | 0.79 | 15.2 | 16.3 (Jul 8, 2025) |
| Q1 FY26 (Aug 29, 2025) | 10.97 | −16% | 37.5% | (1.83) | (2.08) | 0.17 / 0.01 | 11.4 | 1.04 | 15.5 | 17.5 (Oct 6, 2025) |
| Q2 FY26 (Nov 28, 2025) | 9.88 | −27% | 29.8% | (2.72) | (3.2) | (1.3) / (0.04) | 6.2 | 0.63 | 11.8 | 18.3 (Jan 8, 2026) |
| Q3 FY26 (Feb 27, 2026) | 10.31 | −44% | 36.5% | (2.55) | (3.20) | (1.52) / (0.05) | 37.2 | 3.61 | 38.7 | 50.9 (Apr 7, 2026) |
| Q4 FY26 (May 29, 2026) | 18.84 | +34% | 44.7% | 0.96 | 1.39 | 3.55 / 0.11 | 60.7 (record) | 3.22 | 80.6 | 100.6 (Jul 14, 2026) |
| Transition month (May 30–Jun 26, 2026) | 0.64 | — | n/m | (3.45) | (2.74) | (2.20) / (0.07) | not disclosed (≈7.2 derived) | — | ≈87.2 at Jun 26 (derived) | — |
| Q1 FY27 (Sep 25, 2026) | 33.01 | +201% (vs Q1 FY26) | 48.5% | 8.22 | 7.18 | 9.36 / 0.28 | 46.7 | 1.41 | 100.9 | 109.3 (Nov 1, 2026) |

- FY26 (to May 29, 2026): revenue $50.0M (FY25 $59.0M, FY24 $66.2M); GAAP GM 35.3% (40.6%, 49.1%) [10-K]; non-GAAP op income $(6.15)M; non-GAAP NI $0.91M / $0.03; GAAP NI $(7.13)M; OCF $(3.3)M. FY26 bookings ≈$115.5M (sum of quarters, derived) → FY book-to-bill ≈2.3 (derived). H2 FY26 bookings $97.9M (derived).
- Q1 FY27 detail: GAAP GM 47.5%; non-GAAP opex $7.80M (R&D $4.14M, SG&A $5.47M GAAP); pretax non-GAAP $9.10M; income tax **benefit** $(0.25)M on GAAP pretax $6.93M; diluted shares 33.52M (Q1 FY26 29.92M; +12%). Revenue +75% QoQ.
- Comparatives: the company compares Q1 FY27 (Jun 27–Sep 25, 2026) with Q1 FY26 (May 31–Aug 29, 2025) and does not present the three months to Sep 26, 2025 [PR] — every FY27 YoY is calendar-shifted by ≈4 weeks (Definitions).
- Q1 FY27 YoY IOMA (non-GAAP OI basis) = (8.22 − (−1.83)) ÷ (33.01 − 10.97) ≈ **45.6%** (derived); TTM IOMA (Q2 FY26–Q1 FY27 vs Q2 FY25–Q1 FY26, stub month excluded) ≈ 30% (derived). Indicative normalized ROIC Q1 FY27 ≈ **15%**, ≈19% ex-deferred-tax assets (derived; build per Appendix); prior-year operating loss → n/m.

**Backlog roll-forward check** (derived; opening + bookings − revenue − ending): Q1 FY26 +0.1 · Q2 FY26 0.0 · Q3 FY26 0.0 · Q4 FY26 0.0 — ties within rounding every quarter so far. Q1 FY27 cannot be tested until the June 26, 2026 backlog is disclosed (10-Q or call); the transition-month figures above assume a zero residual. That is consistent with the Jul-26 call: "$20 million in bookings during the 4-week transition period in the first 2 weeks of fiscal 2027", i.e. ≈7.2 in the transition month + ≈12.8 in Q1's first two weeks (derived). Post-quarter bookings per week: ≈3.1 after Q4 FY26 (20.0 over ≈6.5 weeks) vs ≈1.7 after Q1 FY27 (8.4 over ≈5 weeks, ≈6 of it likely the Oct 7 Device 2 order) (derived). Revenue ÷ opening backlog: 72% · 64% · 87% · 49% · ≈38% (Q1 FY26 → Q1 FY27, derived). Post-quarter bookings inside effective backlog: 1.1 · 2.0 · 6.5 · 12.2 · 20.0 · 8.4 (Q4 FY25 → Q1 FY27, derived).

**Guidance path** [PR]:

| Given | Period | Revenue | Profit | Bookings | Outcome |
|---|---|---|---|---|---|
| Jul 8, 2025 / Oct 6, 2025 | FY26 | no formal guide (tariff uncertainty) | — | "order growth" in nearly all markets in FY26, SiC the possible exception; SiC growth "into fiscal 2027" | qualitative |
| Jan 8, 2026 | H2 FY26 | $25–30M | non-GAAP EPS $(0.09)–$(0.05) | H2 bookings $60–80M | revenue $29.1M (upper half); EPS ≈+$0.06 (above high end, derived sum of quarters); bookings $97.9M (above high end) |
| Apr 7, 2026 | H2 / FY26 | reiterated; FY26 "high side of $45–50M" | reiterated | "high end of $60–80M" | FY26 $50.0M (top) |
| Jul 14, 2026 | FY27 | $130–150M (2.6–3.0× FY26) | non-GAAP NI 18–22% of revenue | — | — |
| Nov 2, 2026 | FY27 | **$150M** (prior range top; 3.0× FY26) | non-GAAP NI **≥20%** of revenue (≥$30M, derived) | — | remaining Q2–Q4 needs $117.0M ≈ $39M a quarter (derived) |

Coverage at Nov 2, 2026 (derived): backlog $100.9M = 86% of the remaining $117.0M; effective backlog $109.3M = 93%. Backlog includes shipments scheduled within 12 months, so part may fall after FY27 ends — coverage is an upper bound.

**Mix and concentration** [10-K, FY24 / FY25 / FY26]:
- Product category: Systems 24.2 / 22.0 / 28.7 · Contactors 37.6 / 30.8 / 14.9 · Services 4.5 / 6.1 / 6.4. Contactors ÷ revenue 57% / 52% / 30% (derived). FY26 MD&A: wafer-level contactor revenue −$19.9M (EV softness); WLBI systems revenue +$10.4M, mainly silicon photonics; package-level burn-in products and service "relatively flat". The Contactors category fell only $16.0M, so ≈$3.9M of non-wafer-level consumables rose. **Verified Nov 3, 2026:** Contactors = WaferPaks + BIMs/BIBs (ties to the CFO's quarterly contactor revenue; AE4a), so the ≈$3.9M residual is PLBI BIM/BIB growth.
- Geography (ship-to): Asia 87.7% / 62.9% / 45.6%; US 5.3% / 30.0% / 41.3%; Europe & Middle East 7.0% / 7.1% / 13.1%. FY26 US growth attributed to silicon photonics.
- Customers ≥10%: FY24 two (67%, 17%); FY25 two (39%, 15%); FY26 three (26%, 14%, 11%). Top-five share 93% / 77% / 70%.
- One reportable segment [10-K].

**Balance sheet and capital** [PR unless tagged]:

| Item | May 30, 2025 | Nov 28, 2025 | Feb 27, 2026 | May 29, 2026 | Jun 26, 2026 | Sep 25, 2026 |
|---|---|---|---|---|---|---|
| Cash, equivalents & restricted cash | 26.5 | 31.0 | 37.1 | 116.5 | 112.5 | 105.1 |
| Accounts receivable | 14.2 | 10.3 | 11.8 | 17.5 | 15.9 | 26.6 |
| Inventories | 42.0 | 42.7 | 41.2 | 41.4 | 44.4 | 53.1 |
| Deferred revenue, short-term | 2.0 | 0.4 | 1.9 | 5.2 | 6.7 | 7.9 |
| Accounts payable | 6.7 | — | — | 6.8 | 6.4 | 12.5 |
| Deferred tax assets, net | 19.1 | 21.1 | 21.9 | 23.8 | 24.8 | 25.1 |

- No debt. Goodwill $10.7M + intangibles $9.2M (Incal, acquired Jul 2024 for ≈$11.1M cash in FY25, $1.8M escrow release in FY26) [10-K]. Total equity $222.1M; shares outstanding 32.66M (Sep 25, 2026) vs 29.88M (May 30, 2025).
- Equity: FY26 net ATM proceeds $97.4M [10-K]; $60M equity distribution agreement (William Blair, Craig-Hallum) Apr 8, 2026, fully used by Apr 17, 2026 [8-K]; S-3ASR filed Jul 27, 2026 (size RE-VERIFY) [EDGAR]. No buyback program; no dividend [10-K].
- Q1 FY27 cash flow: OCF $(3.05)M despite GAAP NI $7.18M (AR −$10.7M, inventory −$9.0M, AP +$6.2M, deferred revenue +$1.3M); capex $0.05M; RSU tax-withholding repurchases $4.47M. Transition month OCF $(3.81)M.
- FY26 10-K: no valuation allowance against US DTAs, resting on expected profitability in FY27 and "substantial backlog".

**Customer and program evidence trail** (AE2's ledger owns the stage scoring; quotes abbreviated):
- **AI-W1 — lead AI processor WLBI production customer** (systems installed at "one of the premier global OSATs"): world's first production WLBI systems for AI processors delivered in FY25 [PR Jul-25, Oct-25]; requested additional capacity, adding systems and moving to the automatic WaferPak aligner; next-generation device in development [PR Jan-26]; production order for multiple fully automated FOX-XP systems [PR Apr-26]; "significantly ramping capacity", shifting burn-in "from system-level to all wafer-level" for AI accelerators [PR Jul-26]; **$22M follow-on order (announced Aug 2026)**; "continues to expand capacity" [PR Nov-26].
- **AI-W2 — "major supplier of AI accelerators, CPUs, and network processors"** (= the "top-tier AI processor supplier"): asked to evaluate WLBI on a current high-volume processor [PR Jul-25]; paid benchmark launched, with custom high-power WaferPak and production test program [PR Oct-25]; custom fine-pitch WaferPak in test, data collection expected that quarter [PR Jan-26]; benchmark completed, "exceeded their expectations", interest in pilot production validation, second device requested in parallel [PR Jul-26]; **decided to buy a fully configured FOX-XP WLBI test cell for a key OSAT partner in Taiwan**, same device as the benchmark; installation early CY2027; high-volume decision "within several months" after installation and validation; "one of the largest potential burn-in system opportunities Aehr has ever pursued" [PR Nov-26]. Whether the test cell is in Q1 FY27 bookings or effective backlog: RE-VERIFY.
- **AI-W3, AI-W4 — "two other AI companies"** requested WLBI benchmarks; benchmarks "typically take approximately six months" [PR Jan-26]. No individual update in the Apr-26, Jul-26 or Nov-26 releases.
- **AI-P1 — lead hyperscale customer (Sonoma PLBI; custom AI ASICs; tested at "one of the world's leading test houses")**: first production AI customer for package-level burn-in [PR Jul-25]; multiple follow-on volume orders, asked for shorter lead times [PR Oct-25]; capacity forecast with shipments requested from Q1 FY27, PO not yet received [PR Jan-26]; **production win for its next-generation, higher-power accelerator (Device 2)**, large follow-on order expected for FY27 shipment [PR Apr-26]; record follow-on production orders; Device 2 has twice the power per package [PR Jul-26]; **shipping and installing more than a dozen systems a month** for Device 1; Device 2 completed Sonoma qualification, follow-on orders received for initial production sampling, ramp expected CY2027, customer forecasts Device 2 volumes above Device 1 [PR Nov-26].
- **AI-P2 — "premier global Silicon Valley lab"**: initial orders for the next-generation fully automated Sonoma, within >$5.5M of Sonoma orders from multiple customers in Q3 FY26 to Jan 8 [PR Jan-26].
- **AI-P3 — Sonoma HTOL qualification device wins**: "at least one customer planning to transition to production later this calendar year" (CY2026) [PR Jan-26].
- **SP1 — lead silicon photonics customer** ("the largest supplier of silicon photonics integrated circuits" [PR Jul-25]): production ramp firmed, starting early FY27 [PR Jan-26]; follow-on order for a new high-power FOX-XP plus an upgrade [PR Apr-26]; ramping, with more follow-on orders already in FY27 [PR Jul-26].
- **SP2 — "global leader in networking products and solutions"**: forecast finalized with "another large customer" for data-center silicon photonics [PR Jan-26] (likely the same customer — RE-VERIFY); "major new customer win", initial order for multiple FOX systems for qualification and production [PR Apr-26]; forecast for additional systems "this calendar year" [PR Jul-26].
- **SC1 — lead SiC customer** (the FY24 67% customer is likely the same; historically identified publicly as onsemi [3P — RE-VERIFY]): expanded production WaferPak orders, part of ≈$8M SiC WaferPak orders received in the month to Jul 14, 2026 [PR Jul-26].
- **SC2 — "one of the largest automotive companies in the world"**: direct order for multiple WaferPaks to qualify suppliers' SiC devices for its next-generation EVs on Aehr FOX systems [PR Jul-26]. SC pool: "several of the world's largest automotive manufacturers and several of their SiC suppliers" [PR Jul-26]. First 18-wafer high-voltage FOX-XP shipped [PR Jul-25].
- **GN1 — "leading automotive semiconductor supplier"**: first production order for a high-voltage FOX-XP for GaN volume production [PR Jul-25]; "multiple new engagements" [PR Oct-25]; "renewed demand for both SiC and GaN" expected in FY27 [PR Jul-26]. No follow-on order disclosed.
- **HD1 — "one of the top suppliers of data storage devices"** (hard disk drives, FOX-CP): first production order in 2019; multiple follow-on FOX-CP orders in FY25 [PR Jul-25]; "planning additional purchases" [PR Oct-25]; not mentioned in the Apr-26, Jul-26 or Nov-26 releases.
- **MF1 — "global leader in flash memory"**: WLBI demonstration [PR Jul-25]; benchmark completed, wafers taken back to confirm correlation [PR Jan-26]; no specific update since. Memory pool: High Bandwidth Flash (HBF) solution proposed [PR Jan-26]; HBM framed as a significant long-term WLBI opportunity [10-K FY26]; "multiple memory suppliers" [PR Jul-26].
- **OS1 — OSAT channel**: strategic partnership with "the world's leading OSAT", joint WLBI solution in operation [PR Oct-25]; partnership with **ISE Labs** for wafer-level test and burn-in services for HPC and AI [PR Jan-26].
- **Pools (S0):** 10 companies visited to review Sonoma [PR Oct-25]; hyperscalers, AI accelerator, CPU and edge-AI suppliers, foundries and test houses for Sonoma [PR Apr-26]; edge AI for automotive and robotics [PR Jul-26]; "advancing evaluations with additional AI processor suppliers and hyperscale customers" [PR Nov-26].
- **Aehr's own breadth claim:** "Historically, we had only a handful of customers with the potential to generate significant production orders. Today, we see that potential across more than a dozen customers" [PR Nov-26].
- **Added at the Nov 3, 2026 run (from calls and between-print releases):**
  - AI-W1: Aug 12, 2026 $22M order, multiple automated FOX-XP (9 × 300mm) + WaferPaks + Auto Aligners, ship over 6 months to a Taiwan HVM partner; "current production plans contemplate capacity beyond this order" [PR-order]. TSMC wafers; TSMC "involved in the qualification" [Call Nov-26].
  - AI-W2: statement of work almost final (units per hour, uptime); die-level temperature control ("die TC") WaferPak in the production cell; data "around January, February, March"; installation "within maybe 30 days" of the original plan [Call Nov-26]. Its second device was not mentioned in Nov-26.
  - AI-P1: Device 2 ≈$6M follow-on orders (Sonoma + BIMs + sockets + software, Taiwan OSAT, deliveries over 6 months; multi-zone thermal) [PR-order Oct 7, 2026]. Jul-26 call: Device 2 "a little bit delayed… still expected to… start to ramp during our fiscal year" → Nov-26 "calendar 2027". Third device "considering wafer-level burn-in" (Jul-26) and "detailed discussions… both Sonoma and FOX-XP" (Oct-26). Never did production burn-in before Sonoma [Call Jul-26]. FY27 Sonoma revenue "probably $50 million", bulk in Q2 FY27 [Call Jul-26]. Record $41M PO in April 2026 [Call Jul-26].
  - SP1: Aug 4, 2026 follow-on, automated FOX-XP (9 blades × 3,500W) + Auto Aligner + robotic handling, ship 1H CY2027 [PR-order]. SiPh "additional production orders from multiple customers" in Q1 FY27 [Call Nov-26].
  - SP2: first engaged Nov-25; ordered 2 nine-wafer FOX test cells + 2 FOX-NPs [Call Jul-26].
  - SC3: first SiC customer in Taiwan, won against SEMI / NEXUSTEST [Call Jul-26]. Patent suit vs SEMI in China; two Chinese patents upheld [Call Jul-26]; not mentioned Nov-26.
  - SM1: first FOX system for a silicon-MOSFET WLBI application [Call Jul-26].
  - GaN: >12 GaN WaferPak designs sampled; first 300mm GaN WLBI solution [Call Jul-26]; "added 2 additional production customers in the last 6 months" (GN2, GN3) [Call Nov-26].
  - Memory: Jul-26 "could drive orders in fiscal 2027 with ramps in fiscal 2028"; 2–3 flash and 2 DRAM suppliers in talks → Nov-26 "NAND flash opportunities are progressing more slowly than expected"; HBM base-die burn-in opportunity "from several different flavors of suppliers".
  - Competition: Teradyne launched burn-in capabilities on Titan HP (Q3-26 prepared remarks); CEO: "the real competition to package level is the FOX system from us" [Call Nov-26].
- **Third-party identifications (logged per the no-inference rule; never used in analysis):** the AI-P1 hyperscaler is speculated as Google TPU, AWS Trainium or Microsoft Maia (Macroplane; independent Substack, 2026) [3P]. Not confirmed by Aehr.

**Capacity** [PR]: contract-manufacturing facility "with global capacity for more than 20 additional systems per month", Sonoma shipments from it expected in Q4 FY26 [Apr-26]; direct Sonoma shipments from the subcontractor qualified in Q4 FY26 [10-K]; >12 Sonoma systems a month shipping and installing [Nov-26].

**People and governance**:
- Gayn Erickson (President & CEO); Chris Siu (EVP Finance & CFO); COO Adil Engineer; CTO Donald Richmond II.
- Vijay (Narsing Krishna Vijayrao) Rao, Meta VP of Infrastructure (13+ years; earlier AMD), appointed director effective Oct 28, 2026; board expanded to seven [8-K Oct-26].
- 125 active patents, expiries 2028–2045 [10-K].
- **Insider open-market sales Jul 15 – Nov 2, 2026 ≈$19.0M across nine insiders**, mostly Aug 12–17 at $128–144 [EDGAR Form 4, parsed]. Includes the CEO's 40,000 shares ≈$5.2M on Aug 12, the day of the $22M order release. 10b5-1 status not checked.

**Stock** [3P]:
- Nov 2, 2026 close ≈$51.47 (−6.2% pre-release); after hours +15.3%.
- 52-week range $18.70–$147.40 (high mid-Aug 2026); 50-day average $83.67 at Nov 2.
- Q1 FY27 consensus ≈$26.8–27.5M revenue, $0.10–0.11 EPS; average price target $132.50.

**Calendar**: Q2 FY27 = Sep 26–Dec 25, 2026; print ≈ early Feb 2027 (derived from the ≈5.5-week lag; RE-VERIFY).
- Gates due at that print: AI-P3 production transition (CY2026); SP2 additional systems (CY2026); the June 26, 2026 backlog for the roll-forward test; AI-W2 test-cell PO status and installation schedule; Q2 revenue > Q1 [Call Nov-26]; Q2 GM below Q1 on Sonoma mix [Call Nov-26].
- Q1 FY27 10-Q (pending at Nov 3, 2026): product category, 10% customers, geography.
- NYC CEO Summit Dec 15, 2026. FY27 ends Jun 25, 2027.

---

## AEHR Context

Aehr Test Systems (Fremont, CA) makes test and burn-in equipment that screens semiconductors for early-life failures by running them hot and powered for hours. Two platforms: **wafer-level burn-in (WLBI)** — the FOX-XP / FOX-NP / FOX-CP systems with proprietary **WaferPak** full-wafer contactors (a consumable redesigned for each new device) — and, since buying Incal Technology in July 2024, **package-level burn-in (PLBI)** — the **Sonoma** ultra-high-power systems (to ≈2,000W per device) plus Tahoe and Echo. Markets: AI processors (both platforms), silicon photonics (WLBI), SiC and GaN power semiconductors (WLBI, historically the core), hard-disk-drive devices (FOX-CP), and memory (prospective).

**Why this module exists:** Aehr went from one dominant SiC customer (67% of FY24 revenue) through a two-year EV-driven slump to an AI-led order surge — record bookings, backlog up ≈6.5× in a year, and an FY27 guide of 3× FY26. The equity case now rests on whether a handful of named-by-description customers move from evaluation to repeat production orders. The quarterly questions: **is the order book converting into revenue as scheduled, and is the customer base genuinely widening — new production customers with purchase orders, not just engagements?**

---

## AEHR Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (AEHR) | Owner |
|---|---|---|
| **Fiscal calendar — changed in FY27** | Through FY26: 52/53 weeks to the Friday nearest May 31 (FY26 ended May 29, 2026). **From FY27: the Friday nearest June 30** (FY27 = Jun 27, 2026–Jun 25, 2027). The **transition month** (May 30–Jun 26, 2026) belongs to neither year; the Q1 FY27 release shows it as a separate column. **YoY pairs as presented by the company** — Q1 FY27 vs Q1 FY26 (to Aug 29, 2025) and, presumably, Q2 FY27 (to ≈Dec 25, 2026) vs Q2 FY26 (to Nov 28, 2025) — are calendar-shifted by ≈4 weeks. Label every FY27 YoY "calendar-shifted"; RE-VERIFY the pairing in each 10-Q. FY27 vs FY26 full-year comparisons carry the same shift. | AE1 / Appendix |
| **Bookings** | Orders received in the quarter. Not audited; no definition beyond the release. Product orders only, or including service contracts: RE-VERIFY. | AE1 |
| **Backlog** | "Product orders for which confirmed purchase orders have been received and which are scheduled for shipment within 12 months" [10-K]. Orders are mostly cancellable or reschedulable "with limited penalties". | AE1 |
| **Effective backlog** | Backlog plus bookings received after quarter end, up to a date near the release (the date moves each print). | AE1 |
| **Book-to-bill** | Bookings ÷ revenue for the quarter (derived when not stated). | AE1 |
| **WLBI / PLBI** | Wafer-level burn-in (FOX family + WaferPak, also DiePak for singulated die and modules) / package-level burn-in (Sonoma, Tahoe, Echo; from Incal). Earlier releases say "PPBI" (packaged-part) for the same thing. | AE4 |
| **Product categories** | 10-K / 10-Q revenue disaggregation: **Systems**, **Contactors**, **Services**. **Verified Nov 3, 2026:** "Contactors" = the CFO's quarterly "contactor revenue" = WaferPaks (WLBI) + burn-in modules and boards (BIMs / BIBs, PLBI). FY sums tie: FY25 30.8 = 30.8; FY26 14.8 vs 14.9. The FY26 MD&A's "wafer-level contactor revenue" (−$19.9M) is the WaferPak subset, so PLBI BIM/BIB revenue rose ≈$3.9M in FY26 (derived). | AE4 |
| **Consumables (AEHR usage)** | Same as Contactors. The **CFO discloses contactor $ and % of revenue on every call** in the financial walk-through. That figure is the quarterly source for AE4a; the 10-Q category is the check. "Equipment" = Systems + Services (derived as revenue − contactors). | AE4a |
| **Capacity (AEHR usage)** | Three distinct limits that management mixes: **footprint** (Fremont power and cooling drops; ≈20 systems a month combined), **contract-manufacturer capacity** (Southeast Asia CM, >20 Sonoma a month) and **operational capacity** (people and shifts, component supply). Record each separately in AE5a. A "capacity" claim without saying which limit is logged as stated, not credited. | AE5 |
| **Revenue recognition** | Point in time for products (on transfer of control); services and extended warranties over time [10-K]. Acceptance terms on new systems can delay recognition — RE-VERIFY for first-of-a-kind installations. | AE1 |
| **Non-GAAP** | Excludes SBC, acquisition-related adjustments (amortization of acquired intangibles, escrow accretion), restructuring and, in FY25, officer severance and acquisition costs. **No tax adjustment**: non-GAAP NI carries the GAAP tax line, which has been a benefit (deferred-tax asset build). | AE6 / Appendix |
| **Guidance cadence** | Irregular. No guide Jul-25 to Oct-25; half-year revenue, EPS and bookings ranges Jan-26; full-year revenue plus non-GAAP NI as a % of revenue from Jul-26. No quarterly guide, no gross-margin or opex guide. Bookings ranges appear occasionally. | AE6 / core 3e |
| **Customer naming** | Customers are described, rarely named. Codes in AE2 map to the descriptors in Reference Anchors. **Never infer a customer's identity from board appointments, job postings or sell-side speculation in the analysis; at most log third-party identifications as [3P].** | AE2 |
| **Segments** | One reportable segment; geography by ship-to location (Asia, United States, Europe & Middle East). | AE4 |
| **Document set** | 8-K Ex. 99.1 release (aehr.com IR / EDGAR; EDGAR is fetchable from Yi's device shell); earnings call transcript (MarketScreener: an in-page `fetch()` from any MarketScreener tab returns the full article without navigating); 10-Q / 10-K (revenue disaggregation, 10% customers, geography, backlog sentence in the 10-K, RPO if given, subsequent events); **standalone order press releases between prints** (aehr.com newsroom `/press-release`; not always filed as 8-Ks); **Form 4s since the last print** (EDGAR submissions JSON → `primary_01.xml`; sum code-S sales). The prior-year quarter's balance sheet comes from the prior-year Q1 release, because the current release compares only with the fiscal year-end and the transition month. | — |

---

## AE1. Bookings, Backlog & Revenue Conversion — centerpiece 1

**(a) Order-book table (owned here; render once, directly after core 3a):**

| Quarter | Bookings | Revenue | Book-to-bill | Opening backlog | Ending backlog | Roll-forward residual | Effective backlog (date) | Post-quarter bookings | Revenue ÷ opening backlog |
|---|---|---|---|---|---|---|---|---|---|

Show the current quarter and at least the four before it (seed in Reference Anchors), plus a **rolling four-quarter** row: bookings, revenue, book-to-bill. Bookings are lumpy (single orders can exceed $20M), so read direction on the rolling sums, not on one quarter.

**(b) Roll-forward integrity test (owned here).** Residual = opening backlog + bookings − revenue − ending backlog.
- Within ≈±$0.3M (rounding on figures given to $0.1M) = clean. It has tied every quarter so far (Reference Anchors).
- A larger negative residual = cancellations, de-bookings, reschedules beyond the 12-month window, or re-scoping. **Flag it, ask on the call, and score AE10 pillar 1 no better than mixed** until it is explained.
- A larger positive residual = definition change or revenue not from backlog (e.g., service revenue outside backlog). RE-VERIFY the definition.
- **Fiscal-year change:** the June 2026 transition month sits between Q4 FY26 and Q1 FY27. Test Q1 FY27 with the June 26, 2026 backlog if the 10-Q or call gives it; otherwise mark the Q1 FY27 residual "not testable" and carry the derived transition-month bookings as derived.

**(c) Conversion reads.**
- **Revenue ÷ opening backlog** (burn rate). Falling while backlog rises = longer-dated orders (ramp schedules) or capacity limits; check AE5 shipment capacity before reading it as demand.
- **Backlog quarters of coverage** = ending backlog ÷ current-quarter revenue. Above ≈3 quarters, the guide is mostly a shipment-execution question, not a demand question.
- **Effective backlog date drift.** Post-quarter bookings depend on how many weeks the window covers; compare them per week when the window length changes.

**(d) Guide coverage (owned here; AE6 cites it).** Remaining FY revenue to hit the guide (guide − fiscal-year-to-date revenue) vs ending backlog and effective backlog. Report:
- Coverage % = backlog ÷ remaining revenue (an upper bound, because backlog includes shipments scheduled up to 12 months out, possibly beyond the fiscal year). Ask how much of backlog ships within the fiscal year.
- Required turns = remaining revenue − backlog scheduled within the fiscal year (if disclosed) — orders that must be booked and shipped in the year. If not disclosed, use remaining revenue − effective backlog as a floor, labeled derived.
- Coverage below ≈80% with two quarters left = guide at risk unless bookings run ahead; above 100% = guide is a delivery question.

**(e) Bookings quality.** For each quarter's bookings, record what management attributes them to (AE3 ledger): which customer codes, first-time vs follow-on, systems vs consumables vs upgrades, WLBI vs PLBI, market. Compute the share of bookings from the single largest disclosed order (Q1 FY27: the $22M AI-W1 order, dated Aug 12 inside Q1, ≈47% of $46.7M, derived). **Consumables bookings (WaferPaks, burn-in boards) are the repeat annuity** — rising consumables orders on a flat installed base = utilization up; a WaferPak order for a new device = a new device win (AE3).

**(f) Leading indicators (cross-reference core 3f; reads owned here).**
- Inventory ÷ backlog and inventory build vs revenue guide: building ahead of a stated ramp is expected; inventory rising while bookings fall is a cancellation or forecast-cut warning.
- Deferred revenue (customer deposits) rising with bookings = customers paying ahead, a firmness signal; deposits falling while backlog rises = softer terms.
- AR days (derived, quarter-end AR ÷ revenue × days in quarter): a jump with a revenue spike can mean end-of-quarter shipments or acceptance timing; two quarters running = collection slippage.
- Shipment capacity statements (AE5) bound how fast backlog can convert.

**Reads:**
- **A record backlog is not revenue.** Most orders are cancellable with limited penalties [10-K]; customer forecasts are "non-binding" [PR safe harbor]. Treat any reschedule language on the call as a negative first, a timing issue only once the shipment lands.
- **Bookings ranges given in advance are credibility tests** (H2 FY26 $60–80M → $97.9M). Score them in AE6.
- **Revenue without bookings support** — a quarter where revenue beats but rolling bookings fall — is backlog depletion; say so even if the quarter looks strong.

---

## AE2. Customer Pipeline & Stage Ladder — centerpiece 2 (potential customers)

**(a) Stage ladder (owned here). One stage per prospect; advance only on a documented event in a primary document.**

| Stage | Gate (evidence required) |
|---|---|
| **S0 — Engaged** | Visits, roadmap sharing, feasibility discussions, "interest". Pools only; never scored individually. |
| **S1 — Evaluating** | Benchmark or evaluation requested or under way (paid or unpaid); custom WaferPak or burn-in board in development. |
| **S2 — Benchmark / qualification passed** | Results reported as completed (and met or beat expectations); for PLBI, device qualification on Sonoma completed. |
| **S3 — Pilot / production validation** | Customer buys or installs a system to validate in a production environment, or a qualification win with a stated production transition. |
| **S4 — First production order** | A purchase order for production use (Tier B in AE3). For labs and test houses: first commercial order. |
| **S5 — Ramping / repeat** | Follow-on production orders or consumables re-orders; capacity additions; systems shipping in volume. |
| **S6 — Multi-device / multi-site / multi-generation** | A second device, second factory or OSAT, or next generation committed with orders. |

**Rules:**
- **Forecasts and awards do not advance a stage past S3.** "Production win", "provided us a forecast", "expect a significant order" are logged in AE3 as Tier A; S4 needs a PO.
- **Stall clock:** a prospect with no new primary-document evidence for **three consecutive prints** is marked **STALLED** (stage retained, not credited in breadth counts).
- **Management-stated durations** (benchmarks "≈6 months"; decisions "within several months") start a clock in AE2(e); overruns are logged as slips.
- **Regression** (a program cancelled, a device moved to another method or vendor, a customer reducing forecasts) is logged with the date and the source, and the prospect drops a stage.
- **Identity:** keep the code even if the customer is later named; add the name with its source.

**(b) Prospect ledger (owned here — one row per code; never delete rows; state as of the Nov-26 print):**

| Code | Descriptor (Aehr's words) | Market / platform | Stage now | Last stage change | Next gate (management timing) | Clock | Status |
|---|---|---|---|---|---|---|---|
| AI-W1 | Lead AI processor WLBI production customer ("leading provider of advanced AI training and inference processors"; TSMC wafers) | AI / WLBI | S5 | $22M follow-on Aug 12, 2026 (automated FOX-XP + WaferPaks + aligners, Taiwan HVM partner) | Next-generation device committed with orders (S6) | — | WON (repeat production POs FY25–FY27) |
| AI-W2 | Major supplier of AI accelerators, CPUs and network processors | AI / WLBI | S3 (decided to buy a pilot FOX-XP test cell; PO status n/d) | Nov-26 | Installation early CY2027 → data Jan–Mar 2027 → high-volume decision "within several months" (≈mid-CY2027, derived) | benchmark ≈9–12 months vs "≈6 months" typical; install "within maybe 30 days" of original plan | ADVANCING |
| AI-W2 (2nd device) | Second device requested for parallel evaluation (Jul-26) | AI / WLBI | S1 | Jul-26 | — | 1 print without mention (Nov-26) | WATCH (fade clock running) |
| AI-W3 / AI-W4 | Two other AI companies requesting benchmarks | AI / WLBI | S1 | Jan-26 | Benchmark results (≈6 months → due ≈Jul-26) | overdue; 4 prints without specific update | FADED |
| AI-P1 (Device 1) | Lead hyperscale customer — first custom AI processor | AI / Sonoma | S5 | Oct-25; record $41M PO Apr-26; >12 systems/month Nov-26 | Sustained shipment rate; consumables | — | WON |
| AI-P1 (Device 2) | Same customer — next-generation, ≈2× power per package, multi-zone thermal | AI / Sonoma | S4 (qualified; ≈$6M production orders) | Oct 7, 2026 order release | Production ramp orders for CY2027 (customer-level S6) | Jul-26 "start to ramp during our fiscal year" → Nov-26 "calendar 2027" (re-framed) | ADVANCING |
| AI-P1 (Device 3+) | Future generations — "both Sonoma and FOX-XP" discussed | AI / WLBI or PLBI | S0 (pool) | Oct-26 release | Evaluation request (first Sonoma → FOX cross-sell) | — | pool |
| AI-P2 | Premier global Silicon Valley lab | AI / Sonoma (automated) | S4 (lab) | Jan-26 | Repeat orders | 4 prints without specific update | FADED |
| AI-P3 | Sonoma HTOL qualification device wins | AI / Sonoma | S3 | Jan-26 | ≥1 customer in production by end-CY2026 | due at Q2 FY27 print; not restated Apr/Jul/Nov-26 | FADED (gate at risk) |
| SP1 | Lead silicon photonics customer (largest SiPh IC supplier) | SiPh / WLBI | S5 | Aug 4, 2026 follow-on (automated FOX-XP, 9 × 3,500W blades; ship 1H CY2027) | Ramp sustaining | — | WON |
| SP2 | Global leader in networking products — new SiPh customer | SiPh / WLBI | S4 | Apr-26 (2 nine-wafer FOX test cells + 2 FOX-NPs) | Additional systems ordered in CY2026 (S5) | due at Q2 FY27 print; Nov-26 only "multiple customers" | WATCH |
| SC1 | Lead SiC customer | SiC / WLBI | S5 (consumables) | Jul-26 expanded WaferPak orders; Nov-26 "additional WaferPak orders" | New system orders = recovery beyond consumables | — | RECOVERING (claim partly corroborated — AE7) |
| SC2 | One of the largest automotive companies | SiC / WaferPak (direct) | S4 | Jul-26 | Supplier orders pulled by the automaker's qualification | — | WATCH |
| SC3 | First SiC customer in Taiwan; chose Aehr over SEMI / NEXUSTEST | SiC / WLBI | S4 | Jul-26 (call) | Production capacity | 1 print without mention | WATCH |
| SM1 | First silicon-MOSFET FOX customer | Si power / WLBI | S4 | Jul-26 (call) | Production burn-in capacity | 1 print without mention | WATCH |
| GN1 | Leading automotive semiconductor supplier | GaN / WLBI | S4 | Jul-25 | Follow-on production order | Jul-26 call: "going through a major qualification" | STALLED |
| GN2 / GN3 | "2 additional production customers in the last 6 months" | GaN / WLBI | S4 | Nov-26 (call) | Follow-on orders | — | NEW |
| HD1 | Top data-storage device supplier | HDD / FOX-CP | S5 | FY25 follow-ons; Oct-25 "planning additional purchases" | Further systems | absent since Oct-25 | FADED |
| MF1 | Global leader in flash memory | NAND / WLBI | S2 | Jan-26 (benchmark done; correlation pending) | Development agreement (12–18-month memory-blade program) | Nov-26: "progressing more slowly than expected" | STALLED (slip logged) |
| OS1 | World's leading OSAT / ISE Labs partnership | Channel (AI, HPC) | partner | Jan-26 | Named end customers or services revenue via the partner | not mentioned Jul-26 or Nov-26 ("captive" FOX systems in Taiwan cited instead) | FADED |

Pools at S0 (not scored): AI-WX (AI accelerator, edge-AI and CPU roadmaps; "additional semiconductor companies and hyperscalers following positive wafer-level benchmark results" Aug-26), AI-PX (hyperscalers, AI and edge-AI chip designers, foundries, test houses, automotive and robotics edge AI; Sonoma bring-ups at Aehr and customer sites in the US and Asia, Nov-26), SC-X (automakers and their SiC suppliers), GaN-X, MEM-X (HBM incl. base-die burn-in "from several different flavors of suppliers", High Bandwidth Flash; 2–3 flash and 2 DRAM suppliers, Jul-26).

Status scale: **ADVANCING** (stage moved up within the last two prints) · **ON TRACK** (on the management-stated timeline) · **WATCH** (gate due within a print) · **STALLED** (rule above) · **FADED** (AE2d) · **REGRESSED** · **WON** (S5+ with repeat orders across two fiscal years).

**(c) Customer-breadth counter (owned here).** Every print, compare **Aehr's own breadth claim** (Nov-26: "more than a dozen customers" with significant production potential, up from "a handful") with the ledger count:
- Prospects at **S4+** (production POs), at **S5+** (repeat), and at **S1–S3** (in evaluation), excluding STALLED and FADED rows.
- 10% customers and top-five share from the 10-Q / 10-K (seed in Reference Anchors).
- **Read:** management's count above the ledger's S3+ count = the claim leans on S0–S2 engagements. Diversification is real only when S4+ rises **and** top-five share falls.

**(d) Disclosure-fade log (owned here).** A prospect, device or market that management cited specifically and then stopped mentioning. State at the Nov-26 print (releases and calls checked): **FADED** — AI-W3/AI-W4 (since Jan-26), AI-P2 (since Jan-26), AI-P3 production transition (since Jan-26), OS1 / ISE Labs (since Jan-26), HD1 (since Oct-25). **Fade clock running (first miss Nov-26)** — AI-W2 second device, SP2-specific forecast, SC3, SM1, GN1 follow-on, SEMI / NEXUSTEST litigation (topic). **Downgraded, not faded** — MF1 / NAND ("more slowly than expected"); High Bandwidth Flash (now cited as a timing drag). **Rule: two consecutive prints without a specific mention (release or call) → FADED; ask on the call; a faded prospect is excluded from AE2c counts until it reappears with evidence.**

**(e) Timing clocks (owned here).**

| Item | Stated timing (when) | Due | Status |
|---|---|---|---|
| WLBI benchmark length | "≈6 months" (Jan-26) | per prospect | AI-W2 took ≈9–12 months (derived); AI-W3/W4 overdue |
| AI-W2 test-cell installation | early CY2027 (Nov-26); "within maybe 30 days" of the original plan | Q3 FY27 print | open — minor slip acknowledged |
| AI-W2 high-volume decision | "several months" after installation (Nov-26) | ≈mid-CY2027 (derived) | open |
| AI-P1 Device 2 production ramp | "start to ramp during our fiscal year" (Jul-26) → CY2027 (Nov-26) | FY27–FY28 | open — re-framed |
| AI-P3 production transition | later CY2026 (Jan-26) | Q2 FY27 print | open |
| SP2 additional systems | this calendar year (Jul-26) | Q2 FY27 print | open |
| SiC recovery | growth "into fiscal 2027" (Oct-25); "renewed demand ... this year" (Jul-26); "going to grow this year" (Nov-26) | FY27 | open — orders yes, peer data partly (AE7) |
| Memory orders | "could drive orders in fiscal 2027 with ramps in fiscal 2028" (Jul-26) | FY27 | slipped — "more slowly than expected" (Nov-26) |

Every slip goes into AE6's credibility score.

**Reads:**
- **The stage, not the adjective.** "One of the largest opportunities we have ever pursued" (AI-W2) is S3 until a high-volume PO lands. Write the stage first, the adjective never.
- **Pilot purchases are real orders but small relative to the claim.** Credit the PO at S3/S4 dollars; the high-volume opportunity stays unscored until the decision.
- **OSAT placement matters.** WLBI cells at OSATs (Taiwan, AI-W1's OSAT, ISE Labs) are visible to other chipmakers — log whether a new prospect cites the installed OSAT base as the reason it engaged.

---

## AE3. New-Customer Orders & Wins Ledger — centerpieces 3 and 4

**(a) Order ledger (owned here — every disclosed order: release, call or standalone order release; never delete rows):**

| Date | Code | Market | Product (system / upgrade / WaferPak / burn-in boards / service) | New customer · new device · follow-on | $ (if disclosed) | Source | Booked in (quarter or effective backlog) | Ship / revenue timing (expected → actual) |
|---|---|---|---|---|---|---|---|---|
| Q3 FY26 to Jan 8, 2026 | AI-P2 + others | AI / Sonoma | systems (incl. first automated Sonoma) | new customer (AI-P2) + follow-on | >5.5 (multiple customers) | PR Jan-26 | Q3 FY26 | — |
| Q3 FY26 | AI-W1 | AI / WLBI | multiple automated FOX-XP | follow-on (production) | n/d | PR Apr-26 | Q3 FY26 | FY27 |
| Q3 FY26 | SP2 | SiPh / WLBI | multiple FOX systems (qualification + production) | **new customer** | n/d | PR Apr-26 | Q3 FY26 | — |
| Q3 FY26 | SP1 | SiPh / WLBI | high-power FOX-XP + upgrade | follow-on | n/d | PR Apr-26 | Q3 FY26 | — |
| Q4 FY26 | AI-P1 | AI / Sonoma | systems (record) | follow-on (Device 1) | n/d (Q4 bookings $60.7M record) | PR Jul-26 | Q4 FY26 | FY27 shipments |
| Jun–Jul 14, 2026 | SC1, SC2 | SiC / WaferPak | WaferPaks | follow-on (SC1) · **new customer type** (SC2, automaker direct) | ≈8 (combined) | PR Jul-26 | transition month / Q1 FY27 | — |
| Aug 12, 2026 | AI-W1 | AI / WLBI | multiple automated FOX-XP (9 × 300mm) + WaferPaks + Auto Aligners | follow-on | 22 | PR-order | Q1 FY27 (order date inside Q1; ≈47% of Q1 bookings, derived) | ship over 6 months to Taiwan HVM partner |
| Aug 4, 2026 | SP1 | SiPh / WLBI | automated FOX-XP (9 × 3,500W blades) + Auto Aligner + robotic handling | follow-on | n/d | PR-order | Q1 FY27 | ship 1H CY2027 |
| Q1 FY27 | SiPh (multiple) | SiPh / WLBI | automated FOX-XP | follow-on / new (n/d) | n/d | Call Nov-26 | Q1 FY27 | — |
| Q1 FY27 | SC pool | SiC | WaferPaks | follow-on | n/d | Call Nov-26 | Q1 FY27 | — |
| ≈May–Oct 2026 | GN2, GN3 | GaN / WLBI | n/d | **new production customers** | n/d | Call Nov-26 | n/d | FOX-NP shipments to power-semi customers in Q1 FY27 revenue |
| ≈Jun–Jul 2026 | SC3, SM1 | SiC (Taiwan) / Si-MOSFET | FOX systems | **new customers** | n/d | Call Jul-26 | Q4 FY26 / transition (n/d) | — |
| Oct 7, 2026 | AI-P1 (Device 2) | AI / Sonoma | Sonoma systems + BIMs + sockets + software (production sampling) | **new device** | ≈6 | PR-order | post-quarter, inside the Nov 1 effective backlog (derived) | deliveries over 6 months, Taiwan OSAT; ramp CY2027 |
| Nov 2, 2026 | AI-W2 | AI / WLBI | fully configured FOX-XP test cell with die-TC WaferPaks (pilot) | **new customer** (pilot) | n/d | PR / Call Nov-26 | PO status not disclosed (post-quarter intake ≈2.4 ex-Device 2 is too small for a full cell, so either in Q1 bookings or not yet a PO — ask) | install early CY2027 |

Add rows as orders are disclosed. **Out-of-cycle intake:** Aehr announces many orders in standalone releases between prints — sweep the company newsroom from the last print to the current one at Step 0 and tag them [PR-order].

**(b) Win tiers (owned here).**

| Tier | What it is | Examples so far |
|---|---|---|
| **A — Award / forecast** | "Production win", "awarded", a customer forecast, "expect a significant order" — no PO | AI-P1 Device 2 volumes "higher than its first" (forecast, Nov-26); AI-W1 "forecast for additional capacity in both the short and long term" (Nov-26); AI-W2 high-volume decision (pending); SP2 forecast for more systems in CY2026 (Jul-26, due) |
| **B — PO booked** | Purchase order received (in bookings or effective backlog) | AI-W1 $22M; SP1 Aug-26 system; AI-P1 Device 2 ≈$6M; SiPh multiple; SC1/SC2 WaferPaks; GN2/GN3; AI-W2 test cell (if booked) |
| **C — Revenue / installed** | Shipped and recognized, or installed and running production | AI-P1 Device 1 (>12 systems/month); AI-W1 production systems at the OSAT |
| **D — Repeat** | A second production PO from the same customer for the same or next device | AI-W1; AI-P1; SP1; SC1 |

**Rules:**
- **A "win" in the bottom line requires Tier B or higher.** Tier A items are listed as pipeline, with the date the PO is expected.
- **Tier A that is not followed by a PO within two prints** is logged in AE2(d) and scored as a slip in AE6.
- **Classify each win:** new customer (first PO ever), new device at an existing customer, new market for Aehr (e.g., first automaker-direct order, first memory production order), or new platform at an existing customer (e.g., an AI-P1 WLBI order would be the first Sonoma → FOX cross-sell).

**(c) Win metrics (owned here; derived where not disclosed).**
- **New production customers per fiscal year** (first Tier B production PO): count from the ledger. Seed FY25: AI-P1, GN1, AI-W1; FY26: SP2, AI-P2 (lab), SC3 and SM1 (around FY26/FY27 boundary, dates n/d); FY27 to date (incl. the transition month): SC2 (automaker, consumables), GN2, GN3, AI-W2 (pilot cell, if booked). **No new AI production customer with a confirmed PO at the Nov-26 print.**
- **Share of bookings from customers whose first production PO was in the last four quarters** — ask; usually not disclosed.
- **Consumables pull-through:** WaferPak / burn-in-board orders following system installations (system win → consumables within 2–4 quarters is the healthy pattern).
- **Dollar-weighted wins:** disclosed $ by tier; undisclosed orders noted as "n/d" — never estimated.

---

## AE4. Consumables vs Equipment, Concentration & Mix — standing trackers (Yi's priorities 5–6)

Both trackers are **required every print** and render in **core 3d** (single segment, so 3d becomes the mix-and-tracker slot). Reads live here. Seed history is in Reference Anchors.

**(a) Consumables vs equipment tracker (owned here; table renders in core 3d).**

| Quarter | Revenue | Contactors (consumables) | % of revenue | Systems + services (derived) | % of revenue | Consumables YoY |
|---|---|---|---|---|---|---|

Rules:
- **Rows:** at least the last eight quarters plus the current one; fiscal-year rows; the **FY expectation** if management gives one (FY27: ~35%); the **implied rest-of-year** row (expectation $ − YTD $, ÷ remaining guided revenue); and a **management long-run model** row quoting the latest wording.
- **Source:** the CFO's call figure ("contactor revenues, which include WaferPaks… and BIMs and BIBs") is the quarterly number. The 10-Q/10-K "Contactors" category is the check (they tie: Definitions). If the call omits it, use the 10-Q category and say so. Never estimate a missing quarter except by a stated derivation (e.g., Q4 FY25 from "30% in the prior year period").
- **Extra columns when disclosed:** WLBI WaferPak vs PLBI BIM/BIB split; consumables bookings (not just revenue); consumables gross margin vs systems.
- **Consumables pull-through check:** for each system order in AE3, note whether consumables were bundled (full WaferPak or BIM sets) and whether re-buys followed 2–4 quarters later.

Reads:
- **Context the % needs.** A high % with falling systems revenue is a systems drought (FY25 pattern: SiC re-buys on a mature fleet, 64–92%). A high % with rising systems revenue is genuine pull-through (Q1 FY27: 41% alongside a record ≈$19.5M of systems). Always read the % against the systems-dollar column.
- **Durability test:** consumables dollars should not fall back below the prior four-quarter average while the installed base grows. Two quarters of falling consumables dollars on a rising installed base = utilization or device-transition slowdown. Flag it, and check SiC and AI WaferPak commentary.
- **Re-buy mechanics (CEO, Nov-26):** WaferPaks are re-bought every 1–3 years as new devices launch; "about 1/3 of every sale is WaferPaks, 2/3 is systems". Use these to sanity-check management's % targets against installed-base growth.
- **Margin link:** consumables have historically carried higher margins (CFO). A consumables-% move is the first place to look when explaining a gross-margin move (AE5c).

**(b) Concentration & diversification tracker (owned here; table renders in core 3d).**

| Measure | FY-2 | FY-1 | Last FY | Last quarter | This quarter | Source |
|---|---|---|---|---|---|---|

Required rows:
1. Customers ≥10% of revenue (count and each %).
2. Top-five customer share.
3. Largest end market and its share (AI / SiPh / SiC / GaN / HDD / memory).
4. SiC share of revenue (the legacy concentration).
5. Geography (Asia / US / Europe & ME).
6. **Ledger: customers at S4+** (production PO) excluding STALLED / FADED (AE2c).
7. **Ledger: customers at S5+** (repeat production).
8. Management's breadth claim (quoted).
9. **Single largest disclosed order ÷ that quarter's bookings** (derived).

Fill each row from the 10-Q/10-K and the call. Mark "requires 10-Q" when the filing is not yet out, and **log a dropped metric in core 3h** when a previously given figure (market mix, 10% count) is omitted from the call.

Reads:
- **Diversification is real only when S4+ rises AND top-five share falls.** One without the other is breadth without dollars (S4+ up, concentration flat) or a mix shift (concentration down because a large customer paused).
- **Expect re-concentration in ramp years.** FY24 → FY26 de-concentrated (top customer 67% → 26%; top five 93% → 70%), but FY27 rests on AI-P1 Sonoma and AI-W1 FOX-XP. The top customer rising above the prior year is not a red flag by itself. It becomes one if S4+ stalls or a single customer exceeds ≈50% of revenue.
- **Breadth claim vs ledger.** Management's "more than a dozen" matched the ledger only when stalled and small power-semi names were included (Nov-26: S4+ 10; 13 with stalled/faded). Re-run every print, and state which names make up the gap.
- **Geography as a customer tell (no identity inference).** Use geography only to confirm which programs shipped, never to name a customer.
- **End-market concentration.** It moved from EV-SiC (>95%, FY24) to AI (~70%, FY26–FY27 plan). Tie AI-dependence to the AE7 hyperscaler-capex cross-read.

**(c) Other mix cuts (rows in core 3d):** platform (WLBI vs PLBI; ask), market (call), product category (10-Q/10-K: Systems · Contactors · Services). Concentration rules live in (b).

---

## AE5. Capacity vs Orders, Execution & Margin (Yi's priority 7)

**(a) Capacity tracker (owned here; required every print).** One row per print, with the current print added and earlier rows kept.

| Print | Stated capacity (which limit: footprint / CM / operational) | Demonstrated revenue (quarter) and stated shipment rate | Binding constraint named | Customer-schedule evidence (pull-ins, push-outs, lead-time requests) |
|---|---|---|---|---|

Seed rows Oct-25 → Nov-26 are in Reference Anchors. Record management's exact words, and classify each statement by the three limits in Definitions. A footprint claim ("20 systems a month") is not an operational claim.

**(b) Capacity-vs-orders test (owned here; required every print; verdict cited by AE1c, AE6 and AE10 pillar 7).**

| Test | Value | Read |
|---|---|---|
| Backlog ÷ current-quarter revenue | quarters of shipments | above ≈3 = execution question |
| Run-rate needed for the guide | remaining guided revenue ÷ remaining quarters, vs current quarter | % step-up required |
| Sonoma: current shipment rate vs stated CM capacity | systems a month × Sonoma ASP ($0.6–0.7M incl. consumables, Jul-26) | utilization of CM capacity |
| WLBI: Fremont footprint vs operational limits | systems a month; final-assembly hours; shifts | headroom and the gate |
| Stress case: largest pending high-volume decision | management sizing (5–10 systems per 1M units a year; ASP $6–7M) × plausible units (label illustrative) | can it be met within 2–4 quarters? |
| Strain indicators | inventory and AP build; lead-time language; shipment slips; component price or allocation comments | build-ahead vs bottleneck |

**Verdict scale:**
- **SUFFICIENT:** guide and backlog are demand-limited. Pull-ins are absorbed, and there are no slips or lead-time extensions.
- **TIGHT:** needed run-rate is within ≈15% of the stated operational limit, OR component or staffing constraints are named as active.
- **CONSTRAINED:** shipments slipped for supply reasons, lead times were extended, or revenue is guided below orders because of capacity.

Nov-26 verdict: **SUFFICIENT** (pull-ins absorbed; "not supply limited"; CM at ≈60% of stated Sonoma rate). Watch power-supply components, staffing, and the Fremont concentration of WLBI final assembly.

Rules:
- **Capacity claims are not credited without a shipment-rate datapoint.** Log the stated monthly shipment rate each print (Nov-26: >12 Sonoma a month).
- **A guide that implies shipments above the stated operational limit is a delivery risk.** Flag it in AE6.
- **Capex stays low by design** (asset-light: CM plus subcons). A sudden capex step-up means the model has changed. Cross-check against core 3g.
- **Lead times and acceptance:** log any shipment pushed by customer site readiness, acceptance or component supply. The 10-K names environmental chambers, power supplies, sockets and contactor substrates as purchased components.

**(c) Gross margin** (numbers render in core 3b; reads owned here). Split each move into three legs:
- **Volume leverage:** fixed manufacturing overhead on a growing revenue base.
- **Mix:** consumables % (AE4a); Sonoma vs FOX systems; pass-through content such as third-party probers. Q1 FY26 carried low-margin probers and an aligner upgrade.
- **Cost items:** assembly and warranty, freight, tariffs on imported parts, component price increases (power supplies +40%, Jul-26).

Also: CM-built vs Fremont-built Sonoma margins (ask). Q2 FY27 is guided below Q1 on Sonoma mix (CFO, Nov-26).

**(d) Opex leverage:** non-GAAP opex +31% YoY against revenue +201% in Q1 FY27 (release basis; the CFO's call basis said ~36%). R&D was 25% of FY26 revenue [10-K]. Planned investment in engineering, customer support and sales "beyond fiscal 2027" (Nov-26). Watch R&D for high-power WaferPaks, die-TC, automation and memory programs.

---

## AE6. Guidance, Commitments & Credibility (annotates core 3e)

**(a) Guidance annotations — extra rows in core 3e.** Aehr guides the fiscal year only:
- FY revenue guide; fiscal-year-to-date revenue; **remaining revenue and average quarterly run-rate needed** (derived); backlog coverage (per AE1d).
- **Non-GAAP NI as % of revenue → implied $** (≥20% of $150M = ≥$30M, derived) and the remaining-quarters margin needed (Q1 FY27 delivered $9.36M, so ≥$20.6M on $117.0M ≈ ≥17.6%, derived).
- **Tax caveat:** non-GAAP NI is not tax-adjusted (Definitions). Also report **non-GAAP pretax margin** so a tax benefit does not flatter the guide comparison.
- **Beat-and-raise quality:** a move to the top of the prior range ($130–150M → $150M) is a raise of the midpoint ($140M → $150M), not a raise above the old range. Compare the raise with the Q1 beat vs any internal Q1 expectation management gave (none given; say so).
- Forward IOMA per the Appendix.

**(b) Commitments ledger (owned here; prospect-specific timing lives in AE2e):**

| # | Commitment (verbatim where possible) | Made | Due | Test | Status |
|---|---|---|---|---|---|
| 1 | H2 FY26 revenue $25–30M; non-GAAP EPS $(0.09)–$(0.05); H2 bookings $60–80M | Jan-26 | Q4 FY26 | Reference Anchors guidance path | Met / beat on all three |
| 2 | FY26 revenue "high side of $45–50M" | Apr-26 | Q4 FY26 | $50.0M | Met |
| 3 | "Significant near-term follow-on production order" from AI-P1 | Apr-26 | Q4 FY26 | record follow-on orders | Met (Jul-26) |
| 4 | SiPh lead customer production beginning early FY27 | Jan-26 | Q1 FY27 | SP1 ramping | Met (Jul-26) |
| 5 | Sonoma shipments from contract manufacturer from Q4 FY26 | Apr-26 | Q4 FY26 | qualified in Q4 [10-K] | Met |
| 6 | FY27 revenue $130–150M, non-GAAP NI 18–22% ("pretax" on the Jul call) → raised Nov-26 to $150M, NI ≥20% | Jul-26 / Nov-26 | FY27 | AE1d coverage; actual | open: on track (Q1 = 22% of guide) |
| 7 | "Renewed demand" for SiC and GaN in FY27 | Jul-26 | FY27 | SC / GN orders in AE3 | on track (SiC WaferPak orders; 2 GaN production customers, Nov-26) |
| 8 | "Nearly all served markets" grow orders in FY26 (SiC the exception) | Jul-25 | FY26 | by-market bookings — not disclosed | unverifiable — ask |
| 9 | Q1 FY27 "pretty good"; Q2 "bigger" | Jul-26 | Q1 FY27 | $33.0M record, above consensus [3P] | Met |
| 10 | Hyperscaler Device 2 "start to ramp during our fiscal year" | Jul-26 | FY27 | ramp orders | re-framed to "calendar 2027" (Nov-26) |
| 11 | Memory "could drive orders in fiscal 2027" | Jul-26 | FY27 | memory PO | slipping ("more slowly than expected", Nov-26) |
| 12 | AI-W2 pilot production validation | Jul-26 | — | test cell decided | Met / advanced (install early CY2027, ≈30 days later than first thought) |
| 13 | Q2 FY27 revenue above Q1; Q3 above Q2; Q4 "maybe the highest" | Nov-26 | FY27 | quarterly revenue | open |
| 14 | FY27 consumables ~35% of revenue | Nov-26 | FY27 | AE4a | open (Q1 41%) |
| 15 | "Not supply limited"; infrastructure for "above $150 million" | Jul-26 / Nov-26 | FY27 | AE5b verdict | open (SUFFICIENT at Nov-26) |

**(c) Re-framing log.** Logged Nov-26: Device 2 timing from fiscal to calendar 2027; profit-guide basis "pretax" (Jul call) → NI; market mix and 10% count dropped from the call; new "more than a dozen customers" metric; FY27 phasing from front-loaded (H1 ≥ H2) to rising each quarter. Record when the yardstick moves: fiscal-year-end change (FY27); the moving "effective backlog" date; guidance format changes (no guide → half-year ranges → full-year revenue plus NI-%); "triple fiscal 2026 revenue" framing (FY26 was the trough year — say so when using growth multiples); a shift from naming device counts or customer counts to qualitative language. Each re-frame is neutral at best unless it comes with better disclosure.

**(d) Credibility score (owned here):** commitments and AE2e clocks due this print — met vs missed vs slipped — rolling four prints. State at Nov-26: met 7 (rows 1–5, 9, 12) · missed 0 · slipped or re-framed 3 (row 10 Device 2 timing, row 11 memory, AI-W2 install ≈30 days); open slip: AI-W2 benchmark length vs the "≈6 months" norm. Hard numeric commitments have all been met; slips cluster in long-dated program timing.

---

## AE7. Cross-Examination — Customers, Peers & Attribution Test

Apply the **claim-check skill's method** to Aehr's standing claims each print: restate the claim as a testable prediction, gather evidence from customers, peers and industry data, size-check it, give a verdict (SUPPORTED / PARTLY SUPPORTED / UNSUPPORTED / CONTRADICTED). Peer documents are optional: if unavailable, write "no peer read this quarter" — never block the report. All third-party material is labeled [3P].

**Standing claims (owned here):**

| # | Claim | Testable prediction | Evidence to gather | Verdict |
|---|---|---|---|---|
| 1 | AI processor makers are moving burn-in from system level / package level to wafer level (AI-W1 "all wafer-level") | More WLBI benchmarks convert to POs; system-level-test vendors do not report share gains at the same customers | AE2 conversions; Advantest and Teradyne commentary on AI system-level test [3P]; OSAT commentary (ASE / ISE Labs) | Nov-26: PARTLY SUPPORTED. One production adopter + AI-W2 pilot; Teradyne launched Titan HP burn-in and says customers are "increasingly turning to system level test and burn-in"; AI-W3/W4 faded |
| 2 | Hyperscaler custom-ASIC volumes support the Sonoma ramp and a larger Device 2 | Custom-ASIC partners report rising volumes for the same period | `avgo.md` / `mrvl.md` custom-silicon reads; hyperscaler capex prints [3P] | Nov-26: SUPPORTED (direction). Teradyne compute ≈+50% YoY; Advantest record SoC quarter; Alphabet Q3-26 capex $51.4B [3P] |
| 3 | Silicon photonics production burn-in is a multi-year driver | Optical-component and co-packaged-optics suppliers report volume ramps | optics peer prints (e.g., Coherent, Lumentum) and CPO roadmaps [3P] | Nov-26: SUPPORTED. Coherent datacenter +66% YoY, CPO revenue from the Dec-26 quarter [3P] |
| 4 | SiC is recovering ("renewed demand", automaker-direct orders) | SiC device makers report rising utilization and revenue; WaferPak orders broaden beyond SC1 | SiC suppliers' prints (onsemi, Wolfspeed, STMicro, Infineon) [3P]; AE3 SiC rows | Nov-26: PARTLY SUPPORTED. Aehr WaferPak orders real but small-base; onsemi Q3-26 auto −1% YoY, Q4 auto guided down, utilization 83% flat (vs CEO "about full") [3P] |
| 5 | Memory (NAND, HBM, HBF) is a real WLBI opportunity | A memory maker moves past benchmark (MF1 to S3+) | `mu.md` / `skhynix.md` / `samsung.md` test-and-burn-in commentary [3P]; AE2 MF1 | Nov-26: UNVERIFIED. Aehr: NAND "more slowly than expected"; HBM base-die at S0 |
| 6 | Aehr is the only supplier offering both WLBI and PLBI for AI processors | No competitor announces a comparable combined offering | competitor announcements [3P] (record names as they appear in Aehr's 10-K, calls or peer materials) | Nov-26: holds for WLBI. In PLBI, SLT vendors (Teradyne Titan HP; "Han, Precision" as transcribed, Chroma, AEM per CEO) and customer self-built systems now compete for the burn-in insertion |

**Rules:**
- **Recurring-excuse rule:** a shortfall attributed to the same external cause (tariffs, EV softness, customer timing) in three consecutive prints is reclassified as company-specific unless peers show the same effect.
- **Stale-data rule:** a peer read older than one quarter is labeled stale and cannot change a verdict.

---

## AE8. Working Capital, Cash & Dilution (annotations to core 3f / 3g)

**(a) Core 3f extra rows:** deferred revenue (short- and long-term) as customer deposits; deferred tax assets; restricted cash; inventory ÷ backlog (derived); AR days (derived). Prior-year balance-sheet date for FY27 YoY = Aug 29, 2025 (calendar-shifted; take it from the Q1 FY26 release or 10-Q — the Q1 FY27 release compares only with Jun 26 and May 29, 2026).

**(b) Core 3g reads:**
- **OCF negative while profitable is expected in a ramp** (inventory and receivables build). It becomes a flag when it persists after revenue has plateaued, or when receivables grow faster than revenue for two quarters.
- **Cash runway and the equity tap:** FY26's ≈$97M of ATM proceeds funded the ramp; an S-3ASR shelf is on file (Reference Anchors). **Any new ATM or offering in a quarter with record backlog** = management choosing dilution over working-capital financing — log size, price and stated use.
- **RSU tax-withholding repurchases** ($4.47M in Q1 FY27) are SBC settlement, not a buyback; say so in core 3g's capital-allocation table.
- **Share count:** diluted shares +12% YoY in Q1 FY27, mostly the FY26 equity raises. Per-share growth runs well below revenue growth while the raises are in the comparison.

**(c) Deferred taxes:** no US valuation allowance as of FY26, supported by expected FY27 profitability [10-K]. A forecast cut that reopens the valuation-allowance question would hit GAAP NI and equity; flag any change in that language.

---

## AE9. AEHR-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate catch-all. Items with an owner elsewhere are not repeated.

- **Trade and geopolitics:** tariffs on imported parts (an FY26 gross-margin driver), export controls on AI-related equipment, Taiwan and Southeast Asia exposure (AI-W2's pilot, OSAT installations) — the Q1 FY27 safe harbor names Taiwan and Southeast Asia specifically.
- **Customer insourcing or method change:** a customer building its own burn-in or moving back to system-level test.
- **Intellectual property:** patent assertions in either direction; WaferPak design protection.
- **Fiscal-year transition filings:** transition-period reporting (10-Q vs 10-KT), restated comparatives, audit-committee comments.
- **Governance:** board additions with customer-industry backgrounds (Oct-26 appointee from Meta infrastructure) — log the fact, never infer a customer identity from it; executive changes; **insider selling — sweep Form 4s since the last print every run** (sum code-S sales by insider, note dates vs order releases and price; Jul 15 – Nov 2, 2026 seed ≈$19.0M, Reference Anchors); 10b5-1 plan status when sizeable.
- **Incal:** any remaining escrow, earn-out or integration items; Tahoe and Echo product-line decisions.
- **M&A:** further acquisitions (Incal precedent), especially in test-handling automation or memory.

If none surface, write "no AEHR-specific overlay items this quarter."

---

## AE10. AEHR-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Backlog and revenue conversion — roll-forward clean, conversion rate, guide coverage | | | AE1 |
| 2. Potential customers — prospects advanced, stalled, faded; breadth counter vs management's claim | | | AE2 |
| 3. New-customer orders — first production POs this print (Tier B+), by market | | | AE3 |
| 4. Wins — new devices, new markets, repeat orders; Tier A items awaiting POs | | | AE3 |
| 5. Diversification — S4+ count and concentration trend (AE4b tracker) | | | AE2c / AE4b |
| 6. Consumables annuity — consumables $ and % vs systems $, vs FY expectation and long-run model (AE4a tracker) | | | AE4a |
| 7. Capacity vs orders — AE5b verdict (SUFFICIENT / TIGHT / CONSTRAINED) and the binding constraint | | | AE5 |
| Modifiers — guidance credibility; margin and capacity execution; cash and dilution; attribution verdicts. Any one can overturn a pillar read; say so when it does | | | AE6 / AE5 / AE8 / AE7 |

**Standing synthesis questions (owned here):**
1. **Is the order book converting on schedule, and does backlog plus the pipeline cover the guide** — without cancellations, slipped shipments or a growing dependence on orders not yet booked?
2. **Is the customer base genuinely widening** — more prospects reaching S4 with purchase orders, top-customer share falling — or is the ramp still two or three customers deep?
3. **Is the consumables annuity building on the new installed base** — consumables dollars rising with systems (not only as a share when systems fall), tracking the FY expectation (AE4a)?
4. **Can Aehr ship what customers have ordered** — is the AE5b verdict SUFFICIENT, and what is the binding constraint if a high-volume AI order (AI-W2-type) lands?

A quarter with record revenue but rolling bookings down, no new S4 customers and a faded prospect list is a **mixed quarter regardless of EPS** — say so. A quarter where AI-W2 or another AI processor supplier places a high-volume WLBI order is a thesis-level event even if revenue is flat.

**Doctrine-language log (owned here):** track wording and airtime on "largest opportunity we have ever pursued", "only company offering both WLBI and PLBI", "shifting to all wafer-level", "more than a dozen customers", customer-forecast language ("forecasting", "expects", "awarded"), and SiC recovery framing. Language shifts not owned here go to core 3h.

**Close (2–3 sentences):** whether backlog converted cleanly and covers the guide; the single most important prospect stage change (up or down); and any Tier A claim that missed its PO or any prospect that faded.

---

## Appendix: IOMA & ROIC Conventions, Valuation Hook & Durable Franchises

**IOMA conventions for AEHR (owned here; render in core 3c-1 and 3e):**
- **Default basis: non-GAAP operating income** (the company reconciles it each quarter) ÷ revenue, YoY on the company's presented comparative quarter. Label FY27 IOMAs **"calendar-shifted ≈4 weeks"** (Definitions).
- **Loss-to-profit bases.** When the prior-year quarter is a loss, IOMA measures the swing and can exceed 100% on small revenue gains; read it with the absolute margin, not as a ratio alone. Q1 FY27 seed ≈45.6% (Reference Anchors).
- **Lumpiness: add a TTM IOMA row** (four reported quarters vs the four before, transition month excluded) — single system shipments move a quarter's revenue by 10–20%.
- **Forward IOMA (FY, derived):** Aehr guides revenue and non-GAAP NI, not operating income. Use **"forward IOMA (non-GAAP NI basis)"** = (guided NI floor − prior FY non-GAAP NI) ÷ (guided revenue − prior FY revenue); FY27 floor ≈ (30.0 − 0.9) ÷ (150 − 50.0) ≈ 29% (derived). Note that non-GAAP NI includes interest income on ≈$105M of cash and a near-zero tax line, both of which flatter it relative to operating income. No quarterly forward IOMA — there is no quarterly guide; write "not computable — no quarterly guide".

**ROIC conventions (core 3c-2; module rows):**
- **Tax:** the effective rate has been a benefit (deferred-tax asset build), outside the core's 10–35% band → use the **21% US statutory rate** until the effective rate normalizes; name the source.
- **Invested capital:** the core operating approach (cash excluded; no debt). **Add a row "ROIC ex-deferred-tax assets"** — net DTAs (≈$25M) are ≈20% of invested capital and are not operating capital; read both, score the core row.
- **One-time items:** acquisition-related amortization and escrow accretion stay in (recurring); restructuring (FY25–FY26) is removed when quantified; recurring-category rule per core.
- **Prior-year quarter at an operating loss → ROIC n/m;** report incremental ROIC n/m until both periods are positive. Q1 FY27 indicative seed ≈15% (≈19% ex-DTA), derived.
- **Hurdle:** ≈12% cost of capital for a small-cap, customer-concentrated, cyclical equipment supplier (module setting; replaces the core's 8–10% proxy for this slot).

**Valuation hook (for the universal valuation module):** EV = market cap − cash (no debt). Track EV ÷ guided FY revenue, EV ÷ backlog and P/E on guided non-GAAP NI (FY27 floor ≈$0.89 a share on ≈33.5M diluted shares, derived). Reverse-DCF framing: what revenue the price implies beyond FY27, compared with the S4+ customer count in AE2. A high multiple on a 3×-trough-year guide needs AI-W2-type conversions to hold.

**Named durable franchises (track explicitly every quarter):** FOX-XP (incl. high-power and 18-wafer high-voltage configurations), FOX-NP, FOX-CP, WaferPak contactor and automated WaferPak Aligner, DiePak carrier and loader, Sonoma (incl. the fully automated Sonoma with integrated device handler), Tahoe, Echo (from Incal Technology); partner ISE Labs. Device and customer codenames rotate — capture those at runtime only.
