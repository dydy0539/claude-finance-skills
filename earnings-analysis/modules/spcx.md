# SpaceX (SPCX) — Company-Specific Module

**Designation: full company module** (equity-relevant). Read this module when analyzing SpaceX earnings. Also read `modules/ai-buildout.md` and integrate its B-1–B-8 framework inside SX3; do not render it as a separate overlay. `cloud.md` does not apply — SpaceX rents raw compute capacity; it does not operate a cloud-services segment.

**First-print caution.** SpaceX's first report as a public company is Q2 2026. Reporting conventions — segment definitions, KPI disclosures, guidance practice — are being established for the first time. Where this module assumes S-1 conventions, verify against what the company actually reports and update this module's assumptions afterward. Pre-IPO comparatives derive from the S-1 and remain unaudited until the first audited annual report (~early 2027 for FY2026) — note this on any YoY table using 2025 comparatives.

**Naming discipline (stated once):** contract terms, model generations, GPU generations, flight counts, subscriber figures, and every Reference Anchor rotate — capture at runtime in management's words; third-party figures (utilization, usage) are labeled as such per `ai-buildout.md`.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID.

| Topic | Owner | Everyone else |
|---|---|---|
| Segment P&L table; cash-engine lines | **core 3d / 3g** (SX1 specifies rows and supplies reads) | — |
| Profitable-core vs burn aggregate | **SX1** | SX10 points here |
| Launch cadence; Starship milestone ladder and slippage | **SX2** | SX3, SX5, SX7 point here |
| Colossus capacity, sites, contracts and optionality, rental margin, funding variant, cross-reads, orbital roadmap | **SX3** (mechanics per B-1…B-7) | SX4 points to SX3 B-4 for Grok allocation |
| Grok / Cursor / Composer; ecosystem coherence | **SX4** | SX8 owns the Cursor deal as a related-party item |
| Starlink KPIs, ARPU pivot, D2C, mix, capacity physics, competition | **SX5** | — |
| Starshield and total-government view | **SX6** | — |
| Guidance regime; claims-ledger routing | **SX7** (classification rule in the Definitions table) | — |
| Related-party ledger | **SX8** | — |
| Catch-all items | **core 3j**, with SX9's prompts folded in | — |
| Bottom line | **SX10 replaces core Step 4** (B-8 industry-signals paragraph closes it) | — |
| Reference anchors | the block below | never re-quoted inside sections |

---

## Reference Anchors — last updated July 2026 (pre-first-print) — RE-VERIFY; this snapshot rotates

- IPO June 12, 2026 (Nasdaq: SPCX) at $135, raised $75B — largest in history; stock back near the IPO price after a ~33% drawdown from the post-IPO high; market cap ~$2T.
- FY2025: revenue $18B (+33%), net loss $4.9B, EBITDA $6.58B; Q1 2026: revenue +15% YoY, net loss $4.28B; accumulated deficit ~$41B; consolidated losses ~$5B/yr.
- Segments (S-1 basis): Connectivity/Starlink $11.4B FY25 (+50%, 61% of sales, $4.4B operating profit — the only profitable segment); Launch ~$4.2B external (~90% commercial share; 165 Falcon launches in 2025); Starshield ~$1.8B (+~80%); Starship (pre-revenue, >$15B cumulative spend, ~$3B+/yr); xAI (merged Feb 2026; FY25 loss $6.36B).
- Colossus 1 (Memphis): ~300MW / 220K+ GPUs — fully leased to Anthropic at $1.25B/mo through 2029; Google $920M/mo ("bridge capacity" for Gemini Enterprise); Reflection AI $150M/mo from Jul 2026; Colossus 2: ~550K GB200/GB300, gigawatt-scale, reserved for xAI (Grok 5 training); Colossus I+II ≈ 1GW nameplate; AI capex $7.7B in Q1 2026. Third-party reporting has put xAI training-flops utilization far below peer levels.
- Cursor: $60B conditional takeover agreed, $10B break fee payable by SpaceX if not completed; Cursor already a Colossus compute customer.
- Starship: 11 full-stack test flights; Block 3 first flight targeted Q2 2026; S-1 target: first orbital payload delivery H2 2026; Starlink V3 (1 Tbps/sat) deploys only via Starship; FAA Starbase license authorized up to 25 launches/yr.
- Starlink: 10.3M subs (Q1 2026); ARPU ~$81/mo after an ~18% decline 2023→2025 as subs quadrupled; May 2026 price increases up to +$10/mo. D2C Gen2 5G targeted 2027.
- Orbital AI: FCC filing (Jan 2026) for a million-satellite orbital compute constellation; first deployments targeted 2028.
- Musk public claim (aspirational, not guidance): "~$1 trillion revenue possible in 2030."

---

## SX0. Context & Thesis Pillars

Seven pillars (analyst's stated priorities 1–3, plus complements), each owned by one section: (1) **Starship progress** — cadence and roadmap vs plan (SX2); (2) **AI infrastructure buildout** — Colossus, external compute contracts, orbital compute (SX3); (3) **AI product development** — Grok, Cursor, Composer (SX4); (4) **Starlink business development** — subs, ARPU pivot, margin engine, Direct-to-Cell (SX5); (5) **Consolidated cash engine** — path from losses to self-sustaining economics (SX1); (6) **Starshield & government** (SX6); (7) **Communication & governance** — guidance discipline and related-party structure (SX7 / SX8).

---

## SX0b. Critical Definitions and Disclosure Traps

Each trap stated once, with its owner; sections apply without restating.

| Term / trap | Required treatment | Owner |
|---|---|---|
| Segment taxonomy | S-1 basis: Connectivity (Starlink), Launch, Starshield, Starship, xAI. The first public report may redefine segments — capture the actual structure verbatim and reconcile to the S-1 before computing any YoY. | 3d / SX1 |
| Internal-launch elimination | Starlink-dedicated Falcon/Starship flights are eliminated in consolidation — Launch revenue is external only. Never read total flight cadence as Launch revenue, or Launch revenue as total launch activity. | SX2 |
| xAI segment contents | Likely bundles Grok models, the X platform (incl. advertising), Colossus data centers, and third-party compute rental. Decompose before reading "xAI revenue" as AI revenue — X advertising and compute rental are economically distinct. Verify composition at runtime. | SX1 |
| Compute-contract headline values | Monthly rate × term ≠ contracted revenue. Every disclosed deal carries termination optionality (SpaceX-side off-ramps on Colossus 1; customer-side outs; "bridge capacity" framings). Track monthly run-rate recognized, remaining committed term, and cancellation terms separately. | SX3 (B-3 / B-4) |
| Nameplate GW vs utilization | Nameplate power ≠ IT load ≠ utilized compute. Treat utilization quality as an open question requiring evidence; label third-party figures. | SX3 (B-1) |
| Starlink subscriber & ARPU | Capture the company's active-subscriber definition; ARPU = connectivity revenue ÷ average subs ÷ months, blended across consumer / business / maritime / aviation / government unless split. Mix shift moves blended ARPU without price changes — decompose before reading pricing power. | SX5 |
| Capex taxonomy | Separate AI/data-center capex, satellite-constellation capex, launch-infrastructure capex, and Starship development spend (partly R&D-expensed, partly capitalized — capture the company's split). "Total capex" blends four investment theses. | 3g / SX1 |
| Government revenue spread | NASA/DoD revenue appears in Launch (missions), Starshield (constellation/services), and potentially Connectivity (gov Starlink). Aggregate a total-government view separately for concentration analysis. | SX6 |
| Musk statements ≠ guidance | Classify every forward statement as (a) formal guidance, (b) target/roadmap with date, or (c) aspirational claim. Only (a) and (b) enter the guidance-vs-actual ledger; never benchmark results against (c). | SX7 |
| Unaudited comparatives | Per the first-print caution above. | 3a–3g |

---

## SX1. Consolidated Scorecard & Cash Engine (reads on the core 3d / 3g tables)

Core 3d renders the segment table **in place of the core stub** with rows Connectivity (Starlink) | Launch (external) | Starshield | Starship | xAI (decomposed: Grok/API, X platform, compute rental) | Consolidated, and columns Revenue | YoY | Op income / loss | Margin & IOMA | Read. Core 3g carries OCF, capex (by the SX0b taxonomy — one row per bucket), FCF, cash balance, and any debt. SX1 owns the reads:

- **IOMA** per house convention on GAAP operating figures, consolidated and per segment. For loss-making segments, ΔOp loss ÷ ΔRevenue reads investment intensity — whether growth is buying operating improvement.
- **Cash engine:** IPO-proceeds deployment pace and any debt entering the structure. The buildout is currently **equity-funded** (IPO war chest + Starlink profits) — the funding-chain read is SX3's B-6 variant.
- **The structural question each quarter (this section owns it):** is the profitable core (Starlink + Launch + Starshield) growing its operating profit faster than Starship + xAI grow their losses? Compute the two aggregates explicitly — the consolidated thesis in one line.

---

## SX2. Starship & Launch (Pillar 1)

**Launch-cadence dashboard:** total orbital launches (all vehicles), Starlink-dedicated vs external mix (elimination rule per SX0b), mean days between launches, success/anomaly record, mass-to-orbit share vs the market — trend vs the prior four quarters and any company-stated cadence targets.

**Starship milestone ladder + slippage ledger (this section owns the ladder; SX7 routes dated targets here):**

| Milestone | Stated target (source, date) | Current status | Slippage vs prior statements |
|---|---|---|---|
| Current-block test flights (count, outcomes) | | | |
| First orbital payload delivery (S-1 target in Reference Anchors) | | | |
| Booster / ship reuse progression | | | |
| Starlink V3 deployment via Starship | | | |
| NASA / Artemis (HLS) milestones | | | |

**Reads:**
- **Starship is the multi-thesis gate:** it gates Starlink V3 (capacity growth and D2C Gen2 economics — SX5), launch-cost reduction, orbital AI compute deployment (SX3), and Artemis revenue. Score slippage against each dependent thesis, not just as a program delay.
- **Reuse economics:** recovery/reflight progress → implied $/kg trajectory; distinguish demonstrated from targeted reuse.
- **Regulatory throughput:** FAA license caps and approvals (per Reference Anchors), additional pads/sites, environmental reviews — cadence ceilings are regulatory as much as technical.
- **R&D burn vs milestones:** Starship spend per quarter against the ladder — rising spend with slipping milestones is the bear pattern; capture management's explanation verbatim.
- **External Starship commercialization:** payload bookings, customer commitments, pricing signals — first evidence of Starship as a revenue product.

---

## SX3. AI Infrastructure Buildout (Pillar 2a — applies `ai-buildout.md` B-1–B-8)

Integrate the full buildout framework here; the shared module owns tables and mechanics, SX3 the SpaceX overlays:

- **B-1 capacity:** Colossus I/II GW (nameplate vs IT load), expansion announcements, GPU fleet size/generations. **Utilization quality is the open question** (trap per SX0b).
- **B-2 sites:** Memphis complex status, power sourcing (on-site gas turbines, grid), environmental/permitting friction and community opposition — a live constraint on expansion; new site announcements.
- **B-3 demand:** the external-contract roster (seeds in Reference Anchors) with monthly run-rates recognized vs headline totals; concentration; pipeline of new tenants.
- **B-4 contract structure — the heavy-lifting section for SpaceX (this section owns the optionality read):** every deal's termination optionality on both sides (SpaceX's stated off-ramp on Colossus 1 and the "might need it back" framing; Google's "bridge capacity" characterization; customer notice periods). Renewals / extensions / terminations are first-order signals: a tenant converting a bridge deal to a long commitment = quality upgrade; a quiet non-renewal = the key risk event. Strategic tension: capacity leased to competitors is capacity unavailable to Grok — movement of capacity between Grok and tenants is the revealed answer to SX4's hard question.
- **B-5 margin trajectory:** compute-rental gross margin (dedicated-cluster leasing of an already-built asset vs incremental buildout economics); xAI segment loss trajectory as first-party costs net against rental revenue; GPU-fleet depreciation policy (useful-life watch per `cloud.md` C-2 via B-5).
- **B-6 funding — equity-funded variant:** IPO-cash deployment pace, AI capex run-rate and whether it accelerates now that the company is flush; self-funding ratio trajectory as Starlink profits + rental revenue grow; flag if debt financing enters.
- **B-7 cross-reads:** GPU generations and volumes (a major NVIDIA demand datapoint), memory/component content — route to memory-cycle modules and AI-demand tracking.
- **Orbital compute roadmap (SpaceX-specific B-2 extension):** million-satellite FCC filing and first-deployment target (Reference Anchors), stated partner interest in multi-GW orbital capacity. Track as a milestone ladder with explicit skepticism: regulatory approvals, demonstrated on-orbit compute, thermal/power/laser-link proof points, cost-per-FLOP-in-orbit claims vs terrestrial. All orbital-compute economics are unproven until flight-demonstrated; Starship cost/cadence (SX2) is the gating input.

---

## SX4. Grok / Cursor / Composer Development (Pillar 2b)

The AI product layer — models and applications — tracked separately from infrastructure.

| Asset | Development status | Usage / adoption evidence | Monetization | Competitive read |
|---|---|---|---|---|
| Grok (frontier models) | | | | |
| Cursor (application layer) | | | | |
| Composer (Cursor's in-house models) | | | | |

**Grok:** release cadence and training-run status (Colossus 2 allocation); benchmark position vs frontier peers in independent terms where possible; usage trajectory (MAUs, X integration depth) — third-party usage reports labeled; enterprise/API/government traction; talent retention (post-merger co-founder and researcher departures are a live quality signal). The hard question each quarter: is Grok a competitive frontier lab, or is the fleet worth more rented out than used first-party? (Revealed answer per SX3 B-4.)

**Cursor:** takeover status first — deal terms and break fee per Reference Anchors; regulatory/closing timeline; renegotiation signals (related-party ledger in SX8). Then business trajectory: disclosed ARR/growth, enterprise adoption, competitive position in AI coding (vs GitHub Copilot, Claude Code, and frontier-lab agents), Colossus compute consumption.

**Composer:** release cadence; whether it reduces Cursor's dependence on third-party frontier models (a margin and strategic-autonomy question); performance positioning; post-acquisition model strategy — converge with Grok, stay independent, or get deprecated? Model-stack consolidation choices reveal the integration thesis.

**Ecosystem coherence test (this section owns it):** the AI stack spans frontier models (Grok), an application company being acquired (Cursor + Composer), a social platform (X), rented-out infrastructure (SX3), and orbital ambitions. Each quarter, assess whether these compound into one strategy or compete for capital, compute, and attention.

---

## SX5. Starlink Business Development (Pillar 3)

| Metric | Current Q | Prior Q | YoY | Read |
|---|---|---|---|---|
| Subscribers + net adds | | | | |
| Blended ARPU (+ mix decomposition per SX0b) | | | | |
| Connectivity revenue + segment operating profit | | | | |
| Satellites in service (by generation) + capacity per sub | | | | |

- **The ARPU pivot is the current debate:** the volume-trade ARPU decline and the 2026 price increases (Reference Anchors) mark the monetization turn. Track churn response to pricing, net-adds deceleration vs ARPU gain, and whether the pivot is broad or market-specific.
- **Segment margin:** the operating-profit engine that funds the rest of the company (SX1 aggregate) — trajectory as constellation depreciation, ground infrastructure, and terminal subsidies evolve.
- **Direct-to-Cell:** satellite count, carrier partnerships, service-tier progression (text → voice/data → Gen2 5G, target in Reference Anchors), spectrum position and transactions, monetization model (carrier wholesale vs direct).
- **Mix expansion:** business/maritime/aviation/government vs consumer; country launches and regulatory wins; political/sovereignty risk on national approvals.
- **Capacity physics:** subs-per-satellite and bandwidth economics; V3 as the step-change, gated on Starship (SX2). Congestion/waitlist commentary is the demand-vs-capacity read.
- **Competition:** Kuiper's deployment pace and pricing; AST SpaceMobile on D2C; regional/sovereign constellations.

---

## SX6. Starshield & Government (street complement)

- Starshield revenue and growth, backlog/contract awards, program mix (reconnaissance constellation, comms, missile-defense architecture participation), margin profile (defense-grade vs consumer).
- Total-government exposure across segments (aggregation rule per SX0b): concentration, contract vehicles, multi-year backlog.
- Political-relationship risk in both directions — contract flow and regulatory posture are entangled with Musk's political position; track program wins/losses and contracting disputes factually.
- Cross-reads: national-security launch share, allied-government Starlink/Starshield adoption, export controls.

---

## SX7. Guidance & Communication Discipline (street complement)

First-print special task: **document the guidance regime SpaceX establishes** — what it formally guides (if anything), at what granularity, and the cadence of KPI disclosure. That template becomes the baseline for every future quarter and populates core 3e.

Claims ledger (classification rule per SX0b): **formal guidance** → core 3e guidance-vs-actual; **dated targets/roadmaps** → milestone ladders in SX2 / SX3 / SX5 with slippage tracking; **aspirational claims** → record verbatim, never benchmark, but track whether management repeats, revises, or quietly drops them — the trajectory of the claim itself is information. Track earnings-call surprise announcements (a known management pattern) separately from the prepared disclosure, and note which prior surprises materialized.

---

## SX8. Related-Party & Governance Ledger (street complement)

Standing ledger, updated every quarter:

| Item | Structure / terms | Status this quarter | Economic / governance exposure |
|---|---|---|---|
| Cursor acquisition (terms in Reference Anchors) | | | |
| Tesla relationship — special committees on a possible combination (formed Oct 2026), Megapack purchases, Terafab cost split; cross-check figures with `tsla.md` TSLA8 | | | |
| Musk-entity transactions & history (xAI/X merger terms; any new intercompany deals) | | | |
| Control structure, key-person exposure, Musk attention allocation, compensation | | | |

Rules: cite filings/disclosed terms before commentary; treat rumored transactions as scenarios, not facts; for every related-party deal, state who is on each side of the price and whether independent-committee/shareholder approval applies. Minority-shareholder alignment in a founder-controlled structure is a standing analytical question, handled factually.

---

## SX9. SpaceX-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items with an owner are not repeated: FAA license caps and cadence ceilings → SX2; Memphis power/permitting friction → SX3 B-2; orbital-compute FCC filing status → SX3; Musk-ecosystem structural moves and rumored transactions → SX8.

- FAA mishap investigations and flight anomalies with cadence impact beyond SX2's ladder.
- FCC filings (spectrum, constellation authorizations) and spectrum transactions not already in SX5.
- Environmental/permitting actions at Starbase.
- International regulatory actions on Starlink (country bans/approvals, sovereignty disputes) beyond SX5's mix read.
- Space-debris / orbital-traffic policy; ITAR / export controls; insurance and liability events; litigation.

If none surface, write "no SpaceX-specific overlay items this quarter."

---

## SX10. SpaceX Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A seven-row verdict table (improving / stable / deteriorating), then three synthesis lines and a close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Starship progress vs dated milestones | | | SX2 |
| 2. AI infrastructure buildout — capacity, contract quality, rental economics, funding | | | SX3 (B-8 rows) |
| 3. AI product development — Grok / Cursor / Composer | | | SX4 |
| 4. Starlink — subs, ARPU pivot, margin, D2C | | | SX5 |
| 5. Consolidated cash engine — core profit vs burn | | | SX1 |
| 6. Starshield & government | | | SX6 |
| 7. Communication & governance | | | SX7 / SX8 |

**Three synthesis lines:** (1) **the gate** — did Starship progress, and what does any slippage do to the dependent theses (SX2)? (2) **the engine vs the burn** — is profitable-core operating profit outgrowing the Starship + xAI loss line (SX1)? (3) **the AI reality check** — are compute contracts converting from optionality-laden headlines into durable recognized revenue (SX3), and is the Grok/Cursor/Composer stack gaining or losing ground (SX4)?

**Close:** bull/base/bear framing in one line each, the three highest-value confirming or falsifying items for next quarter, and the `ai-buildout.md` B-8 industry-signals paragraph — SpaceX is simultaneously an equity position question and an AI-buildout datapoint; render both, once, here.

---

## Required Report Order for SpaceX

Core sections 1–3 → **SX10 in Step 4's slot** → SX1 through SX8 in order (SX9 folded into core 3j) → Valuation module → Condensed Source Appendix. Integrate `ai-buildout.md` inside SX3 only; render each table once.
