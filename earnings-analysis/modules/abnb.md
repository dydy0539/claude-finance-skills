# Airbnb (ABNB) — Company-Specific Module

Read this module when analyzing Airbnb earnings. It extends the core earnings-analysis skill with the marketplace KPI stack (Nights & Experiences Booked, GBV, ADR, take rate), supply-side health, guest frequency and length-of-stay composition, regional development, product-roadmap tracking, host relationship economics, government and regulatory exposure, and the new-business / adjacency layer.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per ABNB2") instead of restating it. For ABNB the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Revenue = Nights × ADR × take-rate decomposition; Nights, GBV, ADR reads; FX / constant-currency discipline | **ABNB1** | reference only (3a cites it) |
| Take-rate level, fee-structure mechanics (guest / host / host-only), promo and mix effects on take rate | **ABNB2** | ABNB7 points here for host-fee changes |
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
- Sequential deceleration (YoY basis) → separate supply constraint (ABNB3), macro, competitive displacement (hotels, Booking.com, Vrbo), and regional weakness (ABNB5).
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
- Compressing >20 bps YoY = flag; competitive (Booking.com fee undercutting), regulatory (fee-disclosure rules), promotional, or mix — determine structural vs transient.
- Vertical-level take rates (Experiences, services) captured here when disclosed; verticals may carry structurally different rates.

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

**Loyalty program watch:** Airbnb has historically eschewed points-based loyalty. Any disclosed loyalty tests, guest tiers, or repeat-booking incentives would be a significant strategic shift and a potential frequency inflection.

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

**Reads:** all four regions growing = broad-based health. North America decelerating while international accelerates = diversification — check total Nights held. APAC inflecting = structural positive. EMEA weakness → macro, regulation (ABNB8), or Booking.com displacement. LatAm growing 20%+ = emerging-market thesis intact; watch blended ADR dilution (ABNB1).

---

## ABNB6. Product Development & Roadmap

Two major releases a year (cadence in Reference Anchors) plus incremental updates; each is a potential catalyst or disappointment.

| Release | Date | Key features | Impact assessment |
|---|---|---|---|
| Most recent release | | | |
| Prior release | | | |

For each release capture headline features (1–2 sentences each), the thesis pillar served, and any disclosed adoption or conversion metric.

**Product categories (this section owns product mechanics):**
1. **Search & matching / AI** — AI search, personalization, trip-planning assistant, conversational search; drive conversion. Capture disclosed conversion lift, AI feature usage, search KPIs. (Vertical status of AI trip planning is tracked in ABNB9.)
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

**Cost dynamics:** cost of revenue = payment processing (scales with GBV), third-party data-center, and customer-service costs (the latter two have leverage). Product development is the largest and SBC-heaviest line — where leverage is most visible. S&M has been cut sharply since IPO on brand strength and direct traffic (share in Reference Anchors); a step-up warrants investigation (competitive pressure? new-market push?). Operations & support = customer service, trust & safety, host support — the AI-automation leverage lever; capture disclosed automated-resolution rates, cost per booking, support headcount.

**FCF float mechanics (this section owns them):** two structural tailwinds — (1) **unearned fees** collected at booking, recognized at check-in; (2) **funds held on behalf of guests/hosts** from booking until post-check-in remittance. Growing bookings = growing float = OCF tailwind; the effect reverses on deceleration or in seasonal troughs. Separate the operating-earnings component (Adj EBITDA growth) from the working-capital/timing component every quarter — sustainable FCF growth tracks Adj EBITDA growth.

**Reads:** Adj EBITDA margin expanding = leverage continuing; flat/contracting → investment cycle, competitive marketing, or structural cost pressure (at Airbnb's margin level flat may be acceptable if reinvestment accelerates growth). Product development declining as % of revenue = R&D leverage. S&M rising as % of revenue = notable model shift. FCF meaningfully above Adj EBITDA = float tailwind (note the inflation); lagging = float headwind (note the drag).

**IOMA:** Adj EBITDA numerator (Definitions); bands per ABNB11.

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

**Qualitative forward commentary to capture:** Nights trajectory for the rest of the year; ADR direction; product/vertical launch timelines (ABNB6/ABNB9); regulatory developments affecting forward supply (ABNB8); AI investment timeline; competitive commentary (hotels, Booking.com).

---

## ABNB12. ABNB-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items that used to sit here and now have owners: AirCover product changes → ABNB6 (cost-of-claims trends stay here as a prompt); customer-service AI automation → ABNB10; SBC/dilution → core 3g; M&A → core 3j generic bucket; competitive commentary and Chesky framing → ABNB13 close.

- **AirCover and host insurance/liability** — claim volumes, cost-of-claims trends, new coverage types, third-party insurance partnerships; affects cost structure and host willingness to list.
- **Trust and safety incidents** — major safety events, party-house enforcement, PR crises — only if management addresses them; reputational and regulatory-posture relevance.
- **Macro travel-demand read-through** — consumer confidence, booking lead times, cancellation rates as forward demand signals.
- **Q&A disclosures and refusals** — log both a meaningful disclosure and a meaningful dodge.

If none surface, write "no ABNB-specific overlay items this quarter."

---

## ABNB13. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a short close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Core marketplace growth — Nights at/above the online-travel market; constant-currency ADR stable or modestly positive; GBV compounding from both; regional divergence? | | | ABNB1 / 3d |
| 2. Take rate — holding at the regime level; ancillaries emerging; compression risk from competition/regulation? | | | ABNB2 / ABNB9 |
| 3. Supply flywheel — listings keeping pace with demand; co-hosting and host tools unlocking supply; host retention; regulatory constraints in material markets? | | | ABNB3 / ABNB7 / ABNB8 |
| 4. Product & platform — latest release moved conversion/engagement; AI from aspirational to tangible; Experiences and other verticals showing tangible metrics? | | | ABNB6 / ABNB9 |
| 5. Operating leverage & capital return — Adj EBITDA margin holding/expanding; product-dev leverage; buybacks reducing share count (not just offsetting SBC); FCF per diluted share growing? | | | ABNB10 / 3b / 3g |

**Close (2–3 sentences):** flag only what must be flagged — any shift in Chesky's strategic emphasis (new categories, "travel platform" vs "accommodation marketplace" framing, AI vision, international ambitions — the multiple-expansion case depends on the market accepting a multi-vertical platform); any competitive acknowledgment (Booking.com, hotel-chain responses, new entrants); and any host-fee, regulatory, or vertical-launch event that changes the forward read.
