# Airbnb (ABNB) — Company-Specific Module

Read this module when analyzing Airbnb earnings. It extends the core earnings-analysis skill with the marketplace KPI stack (Nights & Experiences Booked, GBV, ADR, take rate), a peer benchmark against Booking Holdings and Expedia (ABNB2a), supply-side health, guest frequency and length-of-stay composition, regional development, product-roadmap tracking, host relationship economics, government and regulatory exposure, and the new-business / adjacency layer.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per ABNB2") instead of restating it. For ABNB the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Revenue = Nights × ADR × take-rate decomposition; Nights, GBV, ADR reads; FX / constant-currency discipline | **ABNB1** | reference only (3a cites it) |
| Take-rate level, fee-structure mechanics (guest / host / host-only), promo and mix effects on take rate | **ABNB2** | ABNB7 points here for host-fee changes |
| Peer benchmark vs Booking Holdings and Expedia: peer intake, definitional crosswalk, eight-metric panel, marketing efficiency / IOMA / FCF, guide gap, growth-gap charts, regional, direct / app / loyalty, AI distribution, relative valuation, relative-position verdict | **ABNB2a** | ABNB1, ABNB2, ABNB4, ABNB5, ABNB6, ABNB10, ABNB11 and V5 cite it; its ABNB column cites each value's owner |
| Active listings, supply/demand balance, host retention and acquisition | **ABNB3** | — |
| Guest frequency, loyalty, cross-border, length of stay | **ABNB4** | — |
| Regional table | **core 3d** renders it (ABNB5 specifies rows/columns and supplies the reads — no second table) | — |
| Product releases and product-category tracking (AI search, pricing tools, quality/AirCover, checkout, Icons) | **ABNB6** | ABNB9 points here for AI trip-planning product mechanics |
| Co-hosting, host payouts/economics, host tools, host community | **ABNB7** | ABNB3 and ABNB6 point here |
| Regulation (caps, registration, zoning/NYC, tax collection, fee-transparency rules) | **ABNB8** | ABNB5 regional reads point here |
| New verticals (Experiences, Services, advertising, payments) and the tangibility test | **ABNB9** | ABNB1 / ABNB2 point here for Experiences and ancillary take-rate inputs |
| Margin lines (GM, Adj EBITDA, GAAP OI) | **core 3b**; FCF, conversion, buyback, share count → **core 3g** | ABNB10 supplies the opex table and the ABNB reads only |
| Working-capital float (unearned fees, funds held) and its FCF effect | **ABNB10** | Definitions carry the balance-sheet line names only |
| Seasonality | **Definitions** (one line) | never restated |
| Guidance forms, forward IOMA bands, beat-and-raise pattern | **core 3e**, annotated per **ABNB11** (no separate table) | ABNB10 points here for IOMA bands |
| Catch-all items | **core 3j**, with ABNB12's prompts folded into the same list | — |
| Bottom line | **ABNB13 replaces core Step 4** — one bottom line, in Step 4's slot | — |
| Reference anchors (calibration figures) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last verified at module build — re-verify every print

Calibration figures live here and nowhere else; sections describe *what to look for*, not these values. Update when a new print is analyzed.

- Non-US share of revenue / GBV ~55–60%; Europe is the largest international bucket. Regional revenue mix: North America ~45–50%, EMEA ~30%.
- Take-rate regime ~13–14% of GBV. Guest service fee ~14% of booking subtotal; host service fee ~3%; host-only-fee markets charge the host ~14–16% and the guest 0%.
- Long-term stays (28+ nights) ~15–20% of total nights.
- ~90% of traffic direct or unpaid. Adj EBITDA margin ~35%+ (among the highest of internet marketplaces).
- IOMA calibration (trailing and forward, Adj EBITDA numerator): 30–50% healthy; >50% strong but question underinvestment; <20% margin pressure or reinvestment cycle; negative = flag prominently.
- Regulatory reference points: London 90-night cap for unregistered properties; Paris 120-day cap; Amsterdam 30-night cap; New York City effectively bans most non-host-present short-term rentals. China exit 2022.
- Product release cadence: two major releases per year (historically Summer Release in May, Winter Release in November).
- Share classes: A, B, H (multi-class).

**Peer seed for ABNB2a — Q3-26** (each company's own release / presentation, read Nov 9, 2026; ≈ = derived; prior-year value in brackets):
- **ABNB baseline:** Nights & Seats +16.0% (≈13% ex-RNPL per the CFO); GBV +21% (+21% ex-FX); revenue +19% (+16% FX-neutral); take rate 17.6% (17.9%), TTM ≈13.3%; S&M ≈2.75% of GBV (≈2.79%); IOMA 59.2%.
- **BKNG:** room nights 345M, +6.7%; Booking.com alternative-accommodation room nights +7%; accommodation ADR ≈+3% CC (no level given); gross bookings $54.5B, +9.6% (+11% CC).
- **BKNG revenue and take rate:** total revenues $8,893M, −1.3%, after a $900M FTC-matter revenue reduction (plus a $100M loss accrual). Adjusted Revenue $9.8B, +8.7% (+10% CC). Take rate (Adjusted Revenue ÷ gross bookings) ≈18.0% (≈18.1%); TTM ≈14.3%.
- **BKNG margins and efficiency:** GP proxy ≈88.8% (≈88.7%); GAAP OI margin ≈38.4% (≈38.7%); Adj EBITDA margin 47.0% (47.0%); marketing 4.8% of gross bookings (4.7%); IOMA ≈48% on Adjusted Revenue.
- **BKNG Q4-26 outlook:** room nights +1–3%, gross bookings +2–4%, Adjusted Revenue +0–2%, Adj EBITDA about flat.
- **EXPE:** booked room nights 115.7M, +7%; ADR $215.0, +2%; gross bookings $34.0B, +11% (lodging $24.9B, +10%; B2C +7%, B2B +19%); revenue $4,938M, +12%; no constant-currency disclosure.
- **EXPE take rate and margins:** revenue margin 14.5% (14.4%); lodging take rate ≈16.0% (≈15.9%); TTM revenue margin ≈12.4%. GP ≈91.5% (≈91.5%); GAAP OI margin ≈26.9% (≈23.5%); Adj EBITDA margin 34.2% (32.9%); IOMA ≈46%.
- **EXPE efficiency and regions:** direct S&M 6.4% of gross bookings; B2C direct marketing 4.5% of B2C gross bookings (−34bps). Regional room nights: US mid-single digits, EMEA low-single digits, Rest of World mid-teens.
- **EXPE Q4-26 guide:** gross bookings $27.9–28.4B (+3.3–5.2%), revenue $3.69–3.75B (+4.0–5.7%), Adj EBITDA $830–880M. FY raised: gross bookings +10%, revenue +11–12%.
- **Q3-26 gaps and verdict:** nights +9.3pp vs BKNG and +9.1pp vs EXPE (≈+6pp ex-RNPL); GMV +10pp vs both; revenue +6pp vs BKNG (CC) and +7pp vs EXPE. Volume share: **GAINING, provisional.** Reported gaps were ≥2pp vs both peers in Q2-26 and Q3-26. On the ex-RNPL basis, however, Q2-26 was only ≈1.5pp ahead of EXPE (Q2 ex-RNPL growth ≈8–9% per the Q3 call), so Q3-26 is the first clear quarter. Five-quarter history is in `ABNB_Q3_2026_PeerGap_Trend_Data.json`.

---

## Airbnb Context

Airbnb is a global online marketplace for short-term and long-term lodging, experiences, and — increasingly — adjacent travel and services categories. It connects **hosts** (supply) with **guests** (demand), earning revenue almost entirely through **service fees** charged to one or both sides, recognized at check-in. Airbnb reports a **single operating segment** with geographic revenue breakdowns. The three-layer decomposition — volume × price × monetization rate — is the analytical frame for every quarter (ABNB1).

**Structural characteristics:** asset-light (hosts bear the capital cost — high incremental margins, but supply growth and quality sit outside direct control, per ABNB3); USD reporting with a majority non-US revenue base (FX discipline per ABNB1); a guest-payment float that inflates operating cash flow (mechanics per ABNB10); next-quarter-only guidance (forms per ABNB11).

**Investment thesis — five pillars** (each owned by one section; verdicts in ABNB13):

1. **Core marketplace growth** — Nights, ADR (constant currency), GBV compounding (ABNB1).
2. **Take-rate stability / expansion** — monetization rate held or expanded via ancillaries, or compressed by competition/regulation (ABNB2, inputs from ABNB9).
3. **Supply flywheel health** — listings growth, host value proposition, supply quality (ABNB3, ABNB7).
4. **Product & platform evolution** — releases driving conversion/frequency/ADR; new verticals moving from aspirational to tangible (ABNB6, ABNB9).
5. **Operating leverage & capital return** — margin expansion on a fixed cost base; buybacks reducing share count (ABNB10, core 3g).

**Cross-check:** each pillar is also read against Booking Holdings and Expedia (ABNB2a); the relative-position verdict is row 6 of ABNB13.

---

## Airbnb Reporting Structure — Definitions

Definitions only; interpretive reads live in the owning section.

| Term | Definition (Airbnb) | Owner |
|---|---|---|
| **Nights & Experiences Booked** | Total nights and experiences booked in the period (volume). | ABNB1 |
| **GBV** | Gross Booking Value — dollar value of bookings, net of cancellations; ≈ Nights × ADR. | ABNB1 |
| **ADR** | Average Daily Rate = GBV ÷ Nights; disclosed reported and constant currency. | ABNB1 |
| **Take rate** | Revenue ÷ GBV. Composed of guest service fee, host service fee (or host-only fee), ancillary revenue, less promotional spend. | ABNB2 |
| **Adjusted EBITDA** | Primary non-GAAP profitability metric; excludes SBC, D&A, interest, taxes, certain one-time items. **The IOMA numerator (3c / 3e).** | 3b / ABNB11 |
| **Unearned fees** | Deferred service-fee revenue from bookings not yet checked in. | ABNB10 |
| **Funds receivable / amounts held on behalf of customers** | The guest-payment float (collected at booking, remitted to hosts after check-in). Large, seasonal, not debt. | ABNB10 |
| **Fiscal calendar / currency** | Calendar year (Q1 = Jan–Mar); USD. | — |
| **Seasonality** | Q3 > Q2 > Q4 > Q1 for revenue and Adj EBITDA; Q3 Adj EBITDA margin is structurally the highest. Compare YoY, never sequential margins across quarters; the Q2 guide given in Q1 carries early summer booking trends and is the most forward-looking seasonal signal. | — |

---

## ABNB1. Core Marketplace Metrics — Nights Booked, GBV, ADR

The three-layer revenue decomposition; the top of every ABNB report. No core equivalent — renders here once.

| Metric | This Q | Prior-Year Q | YoY Change |
|---|---|---|---|
| Nights & Experiences Booked (total) | | | |
| Gross Booking Value (GBV, $) | | | |
| GBV (constant currency) | | | |
| Average Daily Rate (ADR, $) | | | |
| ADR (constant currency) | | | |
| ADR YoY (reported) | | | |
| ADR YoY (constant currency) | | | |

**Decomposition check every quarter:** Revenue growth ≈ Nights growth + ADR growth + take-rate change. Compute each contribution and name the dominant driver. Healthy = Nights as the primary driver with constant-currency ADR flat to modestly positive.

**FX discipline (stated once for the module):** with a majority non-US base, always run constant currency alongside reported for GBV, ADR, and revenue; capture the disclosed FX impact on revenue; lead with constant-currency GBV growth when FX impact exceeds 100 bps. A strong USD compresses reported ADR materially — always separate the FX effect.

**Nights reads:**
- Double-digit growth = volume flywheel working.
- Sequential deceleration (YoY basis) → separate supply constraint (ABNB3), macro, competitive displacement (hotels, Booking.com, Vrbo — peer growth per ABNB2a), and regional weakness (ABNB5).
- Acceleration → identify the driver: product (ABNB6), new markets, new use cases (long-term stays, ABNB4), or easy comps.
- Experiences Booked, if disclosed separately, is a leading indicator for the Experiences vertical — read in ABNB9.

**ADR reads (constant currency):**
- Flat to +low single digits = price stability; hosts not cutting to fill.
- Declining → separate mix (emerging-market bookings, long-term stays with monthly discounts) from same-market price pressure or host discounting.
- Rising mid-single digits or more = pricing power or mix toward higher-ADR markets/property types; if it coincides with Nights deceleration, flag affordability.

**GBV reads:**
- GBV growing faster than revenue = take-rate compression; revenue faster than GBV = expansion. Diagnose in ABNB2.

---

## ABNB2. Take Rate & Revenue Decomposition

Take rate bridges GBV to revenue — the single most important unit-economics metric.

| Metric | This Q | Prior-Year Q | YoY Change |
|---|---|---|---|
| Revenue ($) | | | |
| GBV ($) | | | |
| Take Rate (Revenue / GBV, %) | | | |
| Take Rate YoY change (bps) | | | |

**What drives it (this section owns fee-structure mechanics):**
1. **Guest service fee** — the larger of the two-sided components.
2. **Host service fee** — smaller; some markets use a host-only structure (fee levels in Reference Anchors). Shifts between shared-fee and host-only structures move disclosed line items but should be roughly neutral to blended take rate — track announced shifts by market.
3. **Ancillary revenue** — advertising, payments/FX spread, insurance, host services (vertical tracking in ABNB9); additive to take rate when disclosed.
4. **Promotional activity / coupons** — new-guest or reactivation spend compresses effective take rate.
5. **Mix** — long-term stays carry lower ADR on the same per-night fee structure (neutral to slightly dilutive); geographic mix toward lower-ADR markets similar.

**Reads:**
- Stable at the regime level (Reference Anchors) = healthy.
- Expanding >20 bps YoY = investigate the driver: ancillaries, lower promo spend, or fee-structure optimization.
- Compressing >20 bps YoY = flag; competitive (Booking.com fee undercutting), regulatory (fee-disclosure rules), promotional, mix, or booking-window timing (RNPL) — determine structural vs transient. Check first whether the peers' take rates moved the same way (ABNB2a).
- Vertical-level take rates (Experiences, services) captured here when disclosed; verticals may carry structurally different rates.

---

## ABNB2a. Peer Benchmark — Airbnb vs Booking Holdings vs Expedia

Airbnb read against the two listed online-travel peers, every print. Panel (c) holds Yi's eight comparison metrics: booked nights, ADR per night, GMV, booking growth, revenue, gross profit, operating profit margin and take rate. Around it: efficiency and returns (d), the next-quarter guide gap (e), five-quarter growth-gap charts (f), regional growth (g), direct / app / loyalty mix (h), AI and agentic distribution (i), relative valuation (j) and one relative-position verdict (k).

This section owns all peer data, the definitional crosswalk, the spreads and the verdict. **The ABNB column in every table is the comparison baseline:** values only, cited from their owners (ABNB1, ABNB2, 3b, 3c, 3e, 3g, V1). ABNB-only reads stay with those owners. This follows the DKS7c peer-panel precedent.

### (a) Peer intake (extends core Step 0)

| Peer | Documents | Status | Timing |
|---|---|---|---|
| **Booking Holdings (BKNG)** | Earnings release (8-K Ex. 99.1): nine-quarter statistical table (room nights, gross bookings, revenue, Adjusted Revenue, with constant-currency rows), income statement, outlook. Transcript / prepared remarks: alternative-accommodation room nights, accommodation ADR, regional, direct mix, Genius and AI colour. | Release required for the panel; transcript optional, but (g)–(i) need it | Q2-26: Aug 4 (ABNB Aug 6) — normally the same week as ABNB |
| **Expedia Group (EXPE)** | Earnings release (8-K Ex. 99.1): booked room nights, ADR, gross bookings by segment and by product (lodging), revenue by segment and service type, revenue margin, cost of revenue. Earnings presentation (8-K exhibit): five-quarter KPI history, regional room nights, B2C direct marketing as % of B2C gross bookings. Transcript: Vrbo, One Key, app and AI colour. | Release + presentation required; transcript optional | Q2-26: Aug 5 — normally the same week as ABNB |

Acquire through the core Step 0a routes (IR site or SEC EDGAR for releases and presentations; MarketScreener for transcripts). Save in the ABNB company folder with the peer's ticker as prefix, e.g. `BKNG_Q3_2026_PressRelease_SEC-Ex99-1.htm`, `EXPE_Q3_2026_Presentation_SEC.htm`, `EXPE_Q3_2026_Transcript_MarketScreener.txt`.

Peer documents never trigger the stop rule. If a peer's same-quarter print is not out, use its latest print, label every cell **"stale — [period]"**, mark spreads and verdicts provisional, and offer an ABNB2a refresh once it reports. Peer figures come only from the peer's own primary documents (Source Discipline); market prices and consensus are labelled [3P].

### (b) Definitional crosswalk and comparability rules

| Concept | ABNB | BKNG | EXPE |
|---|---|---|---|
| Booked nights | Nights & Seats Booked: stay nights plus Services / Experiences seats (seats included since Q2-26); counted at booking, so the RNPL rollout pulls nights forward | Room nights: all accommodation incl. alternative accommodations. Booking.com alternative-accommodation room nights given as growth % only | Booked room nights: hotel room nights + property (Vrbo-type) nights, B2C + B2B |
| ADR per night | GBV ÷ Nights & Seats; per listing-night, often a whole home; reported + ex-FX | Accommodation ADR growth, constant currency only; no level | Lodging gross bookings ÷ booked room nights; per room night; reported only |
| GMV | GBV: stays + experiences + services, incl. host earnings, fees, cleaning fees and taxes, net of cancellations | Gross bookings: merchant + agency; includes flights, rental cars and other low-take-rate travel | Gross bookings: B2C + B2B; lodging + non-lodging (air etc.) |
| Revenue | Service fees, recognized at check-in | Merchant + agency + advertising & other. **Adjusted Revenue** strips one-time contra-revenue (Q3-26: $900M FTC matter) | B2C + B2B + trivago; lodging revenue disclosed |
| Take rate | Revenue ÷ GBV (derived; the letter's "implied take rate") | Revenue ÷ gross bookings (derived; not disclosed) | "Revenue margin" = revenue ÷ gross bookings (disclosed) |
| Gross profit | Revenue − cost of revenue (derived; no GP line) | **Not reported** — no cost-of-revenue line. Proxy = revenue − "Sales and other expenses", labelled [proxy] | Revenue − cost of revenue (excl. D&A) (derived) |
| Operating margin | GAAP income from operations; Adj EBITDA | GAAP operating income; Adj EBITDA | GAAP operating income; Adj EBITDA (no adjusted OI) |
| FX | ex-FX for GBV, ADR, revenue | Constant currency for gross bookings, revenue, ADR | None — reported only |

**Comparability rules (stated once; every subsection applies them):**

1. **Growth rates and YoY deltas first, levels second.** Compare levels only where definitions match: take rate on a TTM basis, and margins with their proxy labels. Never compare ADR levels (ABNB's is per listing-night for a whole home, EXPE's per hotel room night) — compare ADR growth only.
2. **One FX basis per comparison.** ABNB ex-FX vs BKNG constant currency; ABNB reported vs EXPE reported, since EXPE gives no constant currency. Label the basis on every row.
3. **Strip volume distortions before calling share.** ABNB's metric includes seats and, while RNPL is ramping, a booking-time pull-forward (Q3-26: ≈3pp per the CFO). Use ex-RNPL / nights-only growth when management discloses it, and show both. When it is not disclosed, tag the gap "RNPL-inflated". The homes-vs-homes read is ABNB nights vs Booking.com alternative-accommodation room nights.
4. **Mix.** BKNG and EXPE gross bookings include flights and cars (low take rate), and EXPE's include B2B (lower take rate). Add EXPE's lodging-only take rate (lodging revenue ÷ lodging gross bookings); BKNG gives no lodging split.
5. **Take-rate timing.** All three record GMV at booking and recognize most revenue at the stay. The quarterly take rate therefore swings with seasonality and booking-window shifts (RNPL lowers ABNB's during the rollout). Compare same-quarter YoY bps, and compare levels on a TTM basis.
6. **One-time items** follow core 3c-2. Strip each company's one-offs for the normalized margin row and list what was stripped: BKNG's FTC-matter contra-revenue and loss accrual, impairments and transformation costs; EXPE's legal reserves / occupancy tax and restructuring; ABNB's lodging / withholding tax items.
7. **Calendar.** All three report calendar quarters; there is no offset.

### (c) Peer panel — Yi's eight metrics, same quarter

| Metric | ABNB | BKNG | EXPE | ABNB − BKNG | ABNB − EXPE | Basis note |
|---|---|---|---|---|---|---|
| **Booked nights** — level and YoY | | | | pp | pp | |
| Booked nights YoY ex-RNPL / nights only (if disclosed) | | — | — | pp | pp | rule 3 |
| Homes vs homes — ABNB nights vs Booking.com alt-accommodation room nights YoY | | | Vrbo n/d unless given | pp | | |
| **ADR per night** — level ($) | | n/d | | not compared | not compared | rule 1 |
| ADR YoY — reported / constant currency | | — / CC | reported / — | pp | pp | rule 2 |
| **GMV** — level ($B) | | | | | | |
| **Booking growth** — GMV YoY reported | | | | pp | pp | |
| GMV YoY constant currency | | | n/d | pp | — | |
| Lodging GMV YoY | (= GBV) | n/d | | — | pp | |
| **Revenue** — level and YoY reported | | | | pp | pp | BKNG on Adjusted Revenue |
| Revenue YoY constant currency | | | n/d | pp | — | |
| **Take rate** — this quarter (%) and YoY Δ (bps) | | | | bps | bps | rule 5 |
| Take rate — TTM (%) | | | | | | |
| Lodging take rate — this quarter and YoY Δ | | n/d | | — | bps | rule 4 |
| **Gross profit** — level, GM % and YoY Δ (bps) | | [proxy] | | bps | bps | |
| **Operating profit margin** — GAAP OI ÷ revenue and YoY Δ | | | | bps | bps | |
| Operating margin, normalized, and YoY Δ | | | | bps | bps | rule 6 |
| Adj EBITDA margin and YoY Δ (each company's definition) | | | | bps | bps | |

**Reads:**
- **Volume share.** ABNB booked-nights growth above both peers' room nights (on the rule 3 basis) = share gain in lodging. Growth above Booking.com alternative accommodations = winning the homes category itself, the most direct read. Convergence for two quarters = the share-gain phase is ending; below both = displacement (diagnose in ABNB1).
- **Common-cause test.** When ABNB credits an acceleration or deceleration to its own product (ABNB6) or to demand, check the peers. The same move, of similar size, at both peers = industry-wide (macro, FX, calendar, travel corridors), not company-specific. A move only at ABNB = company-specific, and the attribution stands. Run the claim-check method on anything material.
- **Price.** ABNB ADR growth (CC) above the peers' with nights also ahead = pricing power with demand. ADR ahead but nights behind = mix or affordability (ABNB1). ADR behind with nights ahead = volume bought with price, or mix toward cheaper markets.
- **Monetization.** ABNB take rate falling while the peers' rise = flag (competition, incentives or fee changes — ABNB2 diagnoses). All three moving together = industry or timing (rule 5).
- **Profitability.** Read ABNB's margin Δ against the peers' Δ; that is the leverage comparison. Level gaps are structural (BKNG's merchant and payments scale, EXPE's B2B mix) and matter only when they move.

**Verdict — volume share (feeds (k)):**
- **GAINING** = ABNB nights growth (rule 3 basis) ≥2pp above both peers for two straight quarters.
- **HOLDING** = within ±2pp of the peer average.
- **LOSING** = ≥2pp below both.
- A single quarter's reading is provisional.

### (d) Efficiency and returns — marketing, IOMA, FCF

| Metric | ABNB | BKNG | EXPE | Basis note |
|---|---|---|---|---|
| Marketing spend ($) and YoY | | | | ABNB: S&M, which includes personnel and so overstates vs peers (use brand + performance marketing if the 10-Q splits it out). BKNG: "Marketing expenses". EXPE: "Selling and marketing – direct" |
| Marketing % of GMV and YoY Δ (bps) | | (disclosed) | B2C direct marketing % of B2C gross bookings (presentation) | EXPE's B2B direct S&M is mostly partner commissions, so use B2C |
| Marketing % of revenue | | | | |
| Incremental GMV per incremental marketing $ (ΔGMV ÷ Δmarketing, YoY) | | | | "Marketing ROI"; n/m when Δmarketing ≤ 0 |
| IOMA — ΔAdj EBITDA ÷ ΔRevenue, YoY quarter | (per 3c) | on Adjusted Revenue | | Each company's own Adj EBITDA |
| Forward IOMA — from the next-quarter guide | (per 3e) | | | n/a where a guide gives growth only |
| TTM FCF margin (FCF ÷ revenue) | | | | TTM only — float seasonality distorts single quarters |
| TTM FCF ÷ TTM Adj EBITDA | | | | |

**Reads:**
- **Marketing gap.** ABNB's marketing intensity is structurally the lowest of the three, because of direct and unpaid traffic. A widening gap = the moat compounding. A narrowing gap = either ABNB buying growth (say what it is spent on, e.g. hotel performance marketing or new markets) or the peers gaining efficiency.
- **Diminishing returns.** Marketing growing faster than GMV while ΔGMV per marketing $ falls.
- **IOMA.** The highest IOMA alongside the highest growth is the best combination. A peer IOMA spike on flat growth is cost-cutting, not leverage.
- **FCF.** Conversion gaps mostly reflect float mechanics (ABNB10) and merchant mix. Compare direction over TTM, not single quarters.

### (e) Next-quarter guide gap

| Guided item (next quarter) | ABNB | BKNG | EXPE | ABNB − BKNG | ABNB − EXPE |
|---|---|---|---|---|---|
| Booked nights growth | | | not guided | | |
| GMV growth | | | | | |
| Revenue growth (state the basis) | | | | | |
| Adj EBITDA (growth, $ or margin) | | | | | |
| FX assumption | | | | | |
| FY guide action this print (raised / held / cut) | | | | | |
| Last quarter: actual vs guide midpoint (revenue) | | | | | |

ABNB's own guide is owned by 3e and cited here. Gaps use midpoints of numeric ranges only. ABNB's qualitative bands ("low double-digit", "mid-teens") are shown as words and never converted to numbers (core 2b rule).

**Reads:**
- **Guided vs realized gap.** A guided gap wider than this quarter's realized gap = management expects the share gain to continue. Weight it by each company's beat pattern (last row); ABNB guides conservatively (ABNB11).
- **Common cause.** Both peers guiding a similar deceleration = look for a shared cause (macro, FX, calendar such as Easter timing, regulation) before reading ABNB's steadier guide as share gain.

### (f) Growth-gap trend charts (five quarters)

A rolling `ABNB_<PERIOD>_PeerGap_Trend_Data.json`, saved with the report and rendered with `scripts/trend_charts.py` inside this section, not in core 2b. Settings: `"currency": "NONE"`, `table_unit` "pp", items `fmt: "pct"`, suffix " pp", `secondary: "none"`. Each item = ABNB growth minus one peer's growth, in pp. An `inputs` block holds each company's raw YoY growth per quarter, so gaps are re-derived from it and never typed.

| Item | Basis |
|---|---|
| Booked-nights gap vs BKNG / vs EXPE | ABNB Nights & Seats YoY − peer room nights YoY; ex-RNPL gap in the card note when disclosed |
| Homes gap vs BKNG alternative accommodations | ABNB nights YoY − Booking.com alt-accommodation room nights YoY |
| Bookings-value gap vs BKNG (CC) / vs EXPE (reported) | rule 2 |
| Revenue gap vs BKNG (CC, Adjusted Revenue) / vs EXPE (reported) | rule 2 |

- **Guide column.** Plot only where both companies give numeric ranges on the same basis: gap low = ABNB low − peer high, gap high = ABNB high − peer low, `kind: "implied"`. Otherwise list the two guides in the card note.
- **History.** One document per company covers it: the BKNG release's nine-quarter statistical table, the EXPE presentation's five-quarter table, and ABNB's quarterly summary. A quarter that cannot be sourced is n/a.
- **Seed.** `ABNB_Q3_2026_PeerGap_Trend_Data.json` (Q3-25 to Q3-26) is in the ABNB folder. On the first run, re-verify its EXPE cells against the presentation, then delete its `seed_status` line.

**Read (one line per metric):** widening / stable / narrowing over the five quarters, and whether the latest move is explained by a named distortion (RNPL, seats, one-offs, FX).

### (g) Regional growth vs peers

| Region | ABNB nights (per 3d) | BKNG room nights | EXPE room nights | Read |
|---|---|---|---|---|
| North America / US | | | | |
| Europe / EMEA | | | | |
| Latin America | | | in Rest of World | |
| Asia Pacific | | | in Rest of World | |
| Rest of World | — | | | |

Record values as disclosed (often bands such as "mid-single digits"), with each company's regional basis as stated (listing location, guest origin or point of sale). Compare direction only.

**Reads:**
- **US:** BKNG's expansion battleground and Vrbo's home market.
- **Europe:** BKNG's home turf, where alternative-accommodation competition is fiercest.
- **Asia Pacific:** BKNG's strength (Agoda) against ABNB's under-penetration (ABNB5).
- **Latin America:** tests ABNB's expansion-market thesis.
- ABNB outgrowing a peer in that peer's home region = the strongest regional share signal.

### (h) Direct, app and loyalty mix

| Item | ABNB | BKNG | EXPE |
|---|---|---|---|
| Direct / unpaid traffic, or direct booking share | | direct mix | |
| App share of nights or bookings | (per ABNB4) | | |
| Loyalty program — status, tiers, share of bookings from members | (status per ABNB4) | Genius | One Key |
| Multi-vertical cross-sell (connected trip, bundles) | | | |

Record only what each company discloses; "not disclosed" is a valid cell.

**Reads:**
- **Direct-traffic edge.** It is the moat behind the marketing gap in (d). Track whether the peers' direct and app shares are closing it.
- **Loyalty.** A rising peer member share = their retention flywheel strengthening. An ABNB loyalty launch would close the one structural gap management itself has named; ABNB4 owns the program details.

### (i) AI and agentic distribution

| Item | ABNB | BKNG | EXPE |
|---|---|---|---|
| Third-party AI-assistant integrations (live / announced) | | | |
| Own AI agent or trip planner — status and metrics | (per ABNB6 / ABNB9) | | |
| Disclosed AI-channel traffic or booking share | | | |
| AI in operations — customer-service automation, cost per booking | (per ABNB10) | | |
| Stated view on disintermediation | | | |

Stage each company's agentic distribution as **Announced → Live → Metrics disclosed → Material** (booking share disclosed and rising), and apply the ABNB9 tangibility test to all three. ABNB's own language shifts on agents stay in 3h.

**Reads:**
- **ABNB.** If AI agents intermediate travel search, a high direct / unpaid share protects ABNB's acquisition cost. But agent-originated bookings bypass the app.
- **BKNG and EXPE.** They rely more on paid search, so they face a channel-cost shift. It is favourable if agent fees undercut search ads, unfavourable if agents commoditize the OTA.
- **Benchmark.** The first company to disclose a material agent-originated booking share sets it.

### (j) Relative valuation

| Metric | ABNB | BKNG | EXPE |
|---|---|---|---|
| Price and date | (per V1) | | |
| Market cap | | | |
| Enterprise value (market cap + debt at principal − cash and investments) | | | |
| EV / TTM Adj EBITDA | | | |
| EV / NTM Adj EBITDA [3P consensus] | | | |
| P / TTM FCF and TTM FCF yield | | | |
| Net cash (debt) | | | |
| Shareholder yield = buyback (diluted share count YoY) + dividend yield | | | |

**Inputs:**
- Prices with their date (market data, labelled).
- Balance sheets and TTM figures from each company's primary documents (ABNB per 3f / 3g / V1).
- Consensus only as [3P].
- **Cash definition.** Exclude ABNB's funds held on behalf of customers, which it reports separately. BKNG and EXPE do not separate their merchant float from cash: note it rather than adjust it.

V5's peer-comparison bullet cites this table instead of figures from memory.

**Read:** set the multiple gap against the growth gap ((c), (f)) and the margin gap. A premium smaller than the growth gap = relatively cheap. A premium while growth converges = de-rating risk. No buy / sell verdict (valuation.md).

### (k) Relative-position verdict (feeds ABNB13 row 6)

| Component | Verdict | Evidence (one line) |
|---|---|---|
| Volume share | GAINING / HOLDING / LOSING (per (c)) | |
| Monetization and profitability vs peers | AHEAD / IN LINE / BEHIND — take-rate, margin and IOMA direction vs the peers' | |
| Efficiency and distribution | AHEAD / IN LINE / BEHIND — marketing intensity, direct / app mix, agentic stage | |
| Valuation vs growth | DISCOUNT / IN LINE / PREMIUM — growth-adjusted | |

---

## ABNB3. Supply Health — Active Listings & Host Dynamics

Supply is the constraint side; Airbnb owns no inventory, so supply growth depends entirely on the host value proposition (economics and tools in ABNB7).

| Metric | This Q | Prior-Year Q | YoY Change |
|---|---|---|---|
| Total Active Listings | | | |
| Active Listings YoY growth (%) | | | |
| New listings added (if disclosed) | | | |
| Supply growth by region (if disclosed) | | | |

**Supply-demand balance:** compute **Nights ÷ Active Listings** as a booking-density proxy. Rising = demand outpacing supply (upward ADR pressure, good for host economics, potential affordability issue); falling = supply ahead of demand (better guest value, potential host-income pressure).

**Host dynamics to track:** host retention/churn if disclosed (a step-up in churn is a supply-side alarm); new-host acquisition commentary and onboarding-friction features; co-hosting and professional-host share (read in ABNB7).

**Reads:**
- Listings growing double digits = flywheel healthy.
- Listings decelerating while Nights accelerate = supply constraint emerging; watch ADR (ABNB1) and guest-experience degradation.
- Listings outpacing Nights = supply ahead of demand; watch booking density and host income per listing (ABNB7).

---

## ABNB4. Guest Demand — Frequency, Loyalty, & Length of Stay

Whether Airbnb is becoming a habitual travel choice or remains a one-off hotel alternative.

### Guest Frequency & Loyalty

| Metric | This Q | Prior-Year Q | YoY Change |
|---|---|---|---|
| Active Bookers (if disclosed) | | | |
| Nights per Booker (if derivable) | | | |
| Cross-border nights as % of total (if disclosed) | | | |
| Repeat guest rate (if disclosed) | | | |

**Reads:** Nights per Booker rising = the strongest demand-quality signal; flat with booker growth driving Nights = top-of-funnel expansion without deepened frequency. Repeat rate rising = loyalty building without a points program; declining → investigate friction, pricing, quality. Cross-border share rising = international recovery/expansion, typically higher ADR and stronger seasonality.

**Loyalty program watch:** Airbnb has historically eschewed points-based loyalty. Any disclosed loyalty tests, guest tiers, or repeat-booking incentives would be a significant strategic shift and a potential frequency inflection. Peer programs (Genius, One Key) are compared in ABNB2a(h).

### Length of Stay

| Metric | This Q | Prior-Year Q | YoY Change |
|---|---|---|---|
| Long-term stays (28+ nights) as % of total nights | | | |
| Average length of stay (if disclosed or derivable) | | | |
| Short-term (<7 nights) share (if disclosed) | | | |

**Reads:** long-term share holding at the regime level (Reference Anchors) = the post-COVID remote-work diversification has stabilized — a distinct use case (monthly housing, digital nomad, relocation). Share growing = ADR dilution but higher booking value per transaction and lower host turnover cost; judge additive vs cannibalizing. Share declining = short-term vacation demand strengthening; ADR-positive. Average length shortening alongside Nights growth = more transactions — operationally healthy (more fees, reviews, host engagement).

---

## ABNB5. Geographic & Regional Development — reads on the core 3d table

Core 3d renders the regional table for ABNB in place of the core stub, with columns Region | Nights Booked | YoY Δ% | GBV | ADR (implied) | Revenue Contribution and rows North America, EMEA, Latin America, Asia Pacific. ABNB5 adds only the reads; FX treatment is per ABNB1.

**Regional dynamics:**
- **North America** — largest contributor, highest ADR, most mature; the bellwether for domestic demand and share vs hotels/Vrbo. Deceleration = mature-market signal.
- **EMEA** — second-largest; strong Q3 seasonality; EUR/GBP exposure. The most active short-term-rental regulatory environment (city actions per ABNB8).
- **Latin America** — fast-growing, lower ADR; Brazil and Mexico key; BRL/MXN volatility distorts reported figures.
- **Asia Pacific** — historically under-penetrated vs Booking.com and local OTAs; Japan, Australia, South Korea, Southeast Asia are the key sub-markets; track inbound-tourism-driven re-acceleration in Japan and Korea.

**Reads:** all four regions growing = broad-based health. North America decelerating while international accelerates = diversification — check total Nights held. APAC inflecting = structural positive. EMEA weakness → macro, regulation (ABNB8), or Booking.com displacement. LatAm growing 20%+ = emerging-market thesis intact; watch blended ADR dilution (ABNB1). Region-by-region growth vs Booking and Expedia: ABNB2a(g).

---

## ABNB6. Product Development & Roadmap

Two major releases a year (cadence in Reference Anchors) plus incremental updates; each is a potential catalyst or disappointment.

| Release | Date | Key features | Impact assessment |
|---|---|---|---|
| Most recent release | | | |
| Prior release | | | |

For each release capture headline features (1–2 sentences each), the thesis pillar served, and any disclosed adoption or conversion metric.

**Product categories (this section owns product mechanics):**
1. **Search & matching / AI** — AI search, personalization, trip-planning assistant, conversational search; drive conversion. Capture disclosed conversion lift, AI feature usage, search KPIs. (Vertical status of AI trip planning is tracked in ABNB9; the cross-company agentic-distribution comparison is in ABNB2a(i).)
2. **Pricing & affordability tools** — total-price display, price comparison, flexible dates, weekly/monthly discounts; capture conversion or ADR impact.
3. **Quality & trust** — reviews, verification, listing accuracy, AirCover, quality scoring; drive repeat rate (ABNB4) and reduce customer-service cost (ABNB10).
4. **Host tools** — pricing algorithms, AI listing creation, photography, analytics, co-hosting marketplace; adoption reads in ABNB7.
5. **Checkout & payments** — installments / Pay Less Upfront, multi-currency, wallet/credits; reduce friction and may add take rate (ABNB2 / ABNB9).
6. **Icons / premium tier** — brand and ADR-uplift play.

**Reads:** release with disclosed conversion/engagement metrics = the most durable growth source at Airbnb's scale; release with no adoption data = early or underwhelming, follow up next quarter. AI showcased = watch for measurable conversion uplift vs aspiration (multi-year bet; early engagement metrics matter more than revenue). Pricing transparency = structurally positive for conversion and regulatory standing, with possible near-term ADR-perception headwind.

---

## ABNB7. Host Relationship & Economics

The supply-side foundation; this section owns host economics, co-hosting, host tools adoption, and host community.

| Metric | This Q / Period | Prior Period | Change |
|---|---|---|---|
| Total host earnings / payouts (if disclosed) | | | |
| Average host income per listing (if derivable) | | | |
| Host service fee rate | | | |
| Co-hosted listings (if disclosed) | | | |

**Dimensions:**
1. **Host earnings trajectory** — total or period payouts; payouts per listing (payouts ÷ active listings) declining = host-economics pressure preceding attrition.
2. **Fee changes and host perception** — any host-fee change is a supply-side margin event (improves take rate per ABNB2, risks defection to competing platforms or direct booking); model both effects.
3. **Co-hosting platform** — owners delegating to experienced hosts for an income share; track co-hosted listing count, growth, economics, performance vs solo-hosted. The strategic lever for unlocking supply from owners unwilling to self-manage; growing professional/co-host share = higher-quality, more reliable supply but more fee-sensitive hosts.
4. **Host tools and AI** — launches and adoption (mechanics in ABNB6).
5. **Host community and advocacy** — Host Advisory Board, host events, policy feedback; soft signals that matter for retention and grassroots regulatory advocacy (ABNB8).

**Reads:** payouts growing in line with or ahead of Nights = healthy; slower than Nights = ADR or fee-structure pressure on host income, watch churn (ABNB3). Co-hosting growing rapidly = structural supply unlock. Any host NPS/satisfaction disclosure = rare and highly informative; compare to prior disclosures.

---

## ABNB8. Government & Regulatory Relationship

Short-term-rental regulation is set at city, state/province, and national level — a patchwork that directly affects supply availability.

| Jurisdiction | Recent action | Impact on supply | Airbnb's response |
|---|---|---|---|
| (Capture major city/country actions disclosed this quarter) | | | |

**Dimensions:**
1. **Registration and licensing** — Airbnb increasingly cooperates (data sharing, registration display); new mandates or enforcement can cut active listings in major markets.
2. **Night caps and usage restrictions** — annual rental caps constrain supply in high-demand cities (reference caps in Reference Anchors); track new or changed caps.
3. **Zoning and outright bans** — track major new bans; NYC is the US urban bellwether — always capture updates.
4. **Tax collection and remittance** — Airbnb positions as a collection partner; expanding jurisdiction count is a compliance positive and goodwill builder.
5. **Fee transparency / consumer protection** — upfront total-price rules (EU and spreading); broadly positive since the platform has already adapted (ABNB6).
6. **Housing-affordability narrative** — the political driver of restriction; capture management commentary on housing-impact advocacy and affordable-housing partnerships.

**Reads:** new restriction in a top-20 market = flag with estimated supply impact — precedent matters even when near-term impact is small. Tax-partnership expansion = proactive posture. Management tone turning defensive = headwinds intensifying beyond expectations. Court/legislative relaxation = supply-unlock event; estimate listing opportunity.

---

## ABNB9. New Businesses & Adjacent Verticals

Track each new line for concrete progress, not aspiration.

| Vertical | Status | Key metrics to track | This Q update |
|---|---|---|---|
| **Experiences** | Relaunched / scaling | Experiences booked and YoY, cities available, revenue contribution, avg Experiences vs Stays booking value, host-led vs curated, product changes, integration with stays (bundling, in-trip discovery) | |
| **Services** | Early / announced | Disclosed products (transfers, reservations, cleaning, etc.), partner count, pilot markets | |
| **AI trip planning** | Product feature (mechanics in ABNB6) | Usage, conversion to booking, engagement | |
| **Advertising** | Early / building | Sponsored listings / promoted placements, advertiser count, ad revenue % of total | |
| **Payments / fintech** | Embedded | FX spread capture, Pay Less Upfront adoption, processing economics | |

**Tangibility test (apply to every vertical):** *tangible* = disclosed revenue contribution, user metrics, partner counts, pilot results, launch dates; *aspirational* = "excited about the opportunity", "meaningful over time", "early days but encouraging" without quantification. Flag which each vertical is this quarter — the market assigns minimal value to aspiration.

**Reads:** Experiences booked outgrowing Nights = second vertical gaining traction; flat/declining = no product-market fit at scale. New vertical with concrete metrics = most bullish; announced without metrics = optionality, no thesis weight. Advertising gaining traction = high-margin take-rate expansion (ABNB2) without host burden — structurally very positive if it scales.

---

## ABNB10. Margin & Operating Leverage — reads on core 3b / 3g

Core 3b carries gross profit/margin, Adjusted EBITDA and margin, and GAAP operating income/margin; core 3g carries FCF and FCF margin — add an **FCF ÷ Adj EBITDA conversion** row there. ABNB10 renders no second margin table; it owns the opex decomposition and the float mechanics.

**Operating expense structure (no core equivalent — renders here):**

| Line Item | This Q | % of Rev | Prior-Year Q | % of Rev | YoY Change |
|---|---|---|---|---|---|
| Cost of revenue | | | | | |
| Operations & support | | | | | |
| Product development | | | | | |
| Sales & marketing | | | | | |
| G&A | | | | | |
| **Total Opex** | | | | | |

**Cost dynamics:** cost of revenue = payment processing (scales with GBV), third-party data-center, and customer-service costs (the latter two have leverage). Product development is the largest and SBC-heaviest line — where leverage is most visible. S&M has been cut sharply since IPO on brand strength and direct traffic (share in Reference Anchors); a step-up warrants investigation (competitive pressure? new-market push?). Marketing intensity vs Booking and Expedia is compared in ABNB2a(d). Operations & support = customer service, trust & safety, host support — the AI-automation leverage lever; capture disclosed automated-resolution rates, cost per booking, support headcount.

**FCF float mechanics (this section owns them):** two structural tailwinds — (1) **unearned fees** collected at booking, recognized at check-in; (2) **funds held on behalf of guests/hosts** from booking until post-check-in remittance. Growing bookings = growing float = OCF tailwind; the effect reverses on deceleration or in seasonal troughs. Separate the operating-earnings component (Adj EBITDA growth) from the working-capital/timing component every quarter — sustainable FCF growth tracks Adj EBITDA growth.

**Reads:** Adj EBITDA margin expanding = leverage continuing; flat/contracting → investment cycle, competitive marketing, or structural cost pressure (at Airbnb's margin level flat may be acceptable if reinvestment accelerates growth). Product development declining as % of revenue = R&D leverage. S&M rising as % of revenue = notable model shift. FCF meaningfully above Adj EBITDA = float tailwind (note the inflation); lagging = float headwind (note the drag).

**IOMA:** Adj EBITDA numerator (Definitions); bands per ABNB11; peer IOMA and FCF margins in ABNB2a(d).

---

## ABNB11. Guidance Annotations for Core 3e (no separate table)

Populate the core 3e next-quarter table with these rows; Airbnb gives no standard full-year quantitative guide, so the FY table is usually n/a with qualitative FY commentary captured in the qualitative read.

| Row in 3e | Airbnb's form | Note |
|---|---|---|
| Revenue | Absolute $ range, next Q | Headline |
| Adjusted EBITDA | Absolute $ or margin range, next Q | If only margin is guided, derive implied $ = guided revenue × margin midpoint and label as derived |
| Nights Booked growth | Directional or YoY % | Often qualitative ("expect modest acceleration") |
| GBV growth | Sometimes explicit, sometimes embedded in revenue + take-rate commentary | |

Less consistently disclosed — capture as extra rows or qualitative items when given: ADR direction (constant currency), take-rate trajectory, active-listings direction, regional differences, FX $ impact, SBC trajectory, capex (modest; asset-light), effective tax rate, share count / buyback pace (cross-reference core 3g).

**Forward IOMA for ABNB:** `(Guided Adj EBITDA − Prior-Year Same-Q Adj EBITDA) ÷ (Guided Revenue − Prior-Year Same-Q Revenue)`; bands in Reference Anchors apply to trailing and forward alike. Negative forward IOMA → cross-reference management's explanation (new verticals, international expansion, competitive response).

**Beat-and-raise pattern:** Airbnb guides conservatively; a revenue beat plus a strong next-Q guide is the cleanest positive. With no FY numeric guide, the "raise" is qualitative — watch for upgrades in full-year language (e.g., "modest acceleration" → "strong acceleration").

**Qualitative forward commentary to capture:** Nights trajectory for the rest of the year; ADR direction; product/vertical launch timelines (ABNB6/ABNB9); regulatory developments affecting forward supply (ABNB8); AI investment timeline; competitive commentary (hotels, Booking.com). The side-by-side with Booking's and Expedia's next-quarter guides is ABNB2a(e).

---

## ABNB12. ABNB-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items that used to sit here and now have owners: AirCover product changes → ABNB6 (cost-of-claims trends stay here as a prompt); customer-service AI automation → ABNB10; SBC/dilution → core 3g; M&A → core 3j generic bucket; competitive commentary and Chesky framing → ABNB13 close.

- **AirCover and host insurance/liability** — claim volumes, cost-of-claims trends, new coverage types, third-party insurance partnerships; affects cost structure and host willingness to list.
- **Trust and safety incidents** — major safety events, party-house enforcement, PR crises — only if management addresses them; reputational and regulatory-posture relevance.
- **Macro travel-demand read-through** — consumer confidence, booking lead times, cancellation rates as forward demand signals.
- **Q&A disclosures and refusals** — log both a meaningful disclosure and a meaningful dodge.
- **Competitor moves in the peer prints** — anything in Booking's or Expedia's materials that touches ABNB's arenas and is not already a row in ABNB2a: homes / alternative-accommodation pushes, hotel-commission or fee changes, regulatory actions against a peer that could extend to ABNB (e.g., Booking's FTC matter), and peer M&A (e.g., Expedia's CarTrawler deal).

If none surface, write "no ABNB-specific overlay items this quarter."

---

## ABNB13. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A six-row verdict table (five thesis pillars plus the peer cross-check) and a short close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Core marketplace growth — Nights at/above the online-travel market; constant-currency ADR stable or modestly positive; GBV compounding from both; regional divergence? | | | ABNB1 / 3d |
| 2. Take rate — holding at the regime level; ancillaries emerging; compression risk from competition/regulation? | | | ABNB2 / ABNB9 |
| 3. Supply flywheel — listings keeping pace with demand; co-hosting and host tools unlocking supply; host retention; regulatory constraints in material markets? | | | ABNB3 / ABNB7 / ABNB8 |
| 4. Product & platform — latest release moved conversion/engagement; AI from aspirational to tangible; Experiences and other verticals showing tangible metrics? | | | ABNB6 / ABNB9 |
| 5. Operating leverage & capital return — Adj EBITDA margin holding/expanding; product-dev leverage; buybacks reducing share count (not just offsetting SBC); FCF per diluted share growing? | | | ABNB10 / 3b / 3g |
| 6. Relative position vs Booking & Expedia — volume share; monetization and profitability direction; efficiency and distribution; valuation vs growth (four ABNB2a(k) components in one line) | | | ABNB2a |

**Close (2–3 sentences):** flag only what must be flagged — any shift in Chesky's strategic emphasis (new categories, "travel platform" vs "accommodation marketplace" framing, AI vision, international ambitions — the multiple-expansion case depends on the market accepting a multi-vertical platform); any competitive acknowledgment (Booking.com, hotel-chain responses, new entrants); and any host-fee, regulatory, or vertical-launch event that changes the forward read.
