# Duolingo (DUOL) — Company-Specific Module

Read this module when analyzing Duolingo earnings. It extends the consumer-internet pattern established in RBLX / RDDT / META with subscription-led monetization mechanics, the four-rail revenue split, the AI-first cost transition, and the deferred-revenue dynamic specific to annual subscriptions.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per D5") instead of restating it. For DUOL the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Bookings vs revenue mechanics, deferral window (vs RBLX), bookings-based IOMA rule | **Bookings vs Revenue note** | D3, D6, D9 cite it |
| DAU, MAU, DAU/MAU, geographic mix, engagement mechanics | **D1** | D10 points here for gamification changes |
| Paid subs, paid penetration, ARPPU, volume × price attribution, tier mix, promo classification, tier-naming rule | **D2** | D4 subscription row points here |
| Bookings / revenue / deferred-revenue table and reconciliation | **D3** (deferred-revenue $ line also appears in core 3f, unread there) | — |
| Four-rail revenue mix table | **D4** renders in the core 3d slot in place of the core stub | — |
| Cost lines: app-store fees and channel mix, R&D, AI inference, marketing efficiency, DET delivery | **D5** | D6, D8, D10 point here |
| Margin lines (GM, Adj EBITDA, GAAP OI) | **core 3b**; FCF, conversion, capex → **core 3g** (D6 supplies the DUOL reads — no second table) | — |
| Subscription gross margin isolation; FCF deferred-revenue tailwind | **D6** | — |
| SBC, dilution, buyback-vs-SBC, FCF per diluted share | **D7** on core 3g (no second table) | — |
| Optionality layer: AI-first transformation, subjects, DET expansion, direct-to-web, enterprise | **D8** | D4 DET row points here for expansion items |
| Guidance forms, two forward-IOMA variants, beat-and-raise | **core 3e**, annotated per **D9** (no separate table) | — |
| Catch-all items | **core 3j**, with D10's prompts folded into the same list | — |
| Bottom line | **D11 replaces core Step 4** — one bottom line | — |
| Reference anchors | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — calibration figures — re-verify every print

- Rail shares: subscription ~80%+ of revenue; advertising low single digits to ~10%; DET mid-single digits; IAP/other low single digits.
- App-store fees ~15–30% of subscription bookings by channel and tenure; Apple Small Business Program 15% after first $1M; 15% on auto-renewals after year 1.
- Deferral window: ≤12 months (annual subs) vs RBLX ~25-month paying-user life.
- Capex typically a few percent of revenue.
- Illustrative dilution spread: FCF +40% with diluted shares +4% ≈ +35% FCF/share.

---

## Duolingo Context

Duolingo is a freemium consumer-app platform for self-directed learning — language learning dominant, with adjacent subjects (math, music, chess, etc.). Monetization runs through four rails: paid subscriptions (dominant, multiple tiers), advertising on the free base, the **Duolingo English Test (DET)** — a proctored online English-proficiency exam used as an alternative to TOEFL/IELTS — and a small in-app purchases line (gems, hearts, streak repair). Single reportable segment, revenue split by rail (D4).

**Investment thesis — six pillars** (each owned by one section; verdicts in D11): (1) **DAU growth** — global, viral/low-CAC acquisition built on brand and gamification (D1); (2) **paid-penetration expansion** — converting more MAU into paid subs as product depth grows (D2); (3) **ARPPU expansion** via tier mix (D2); (4) **operating leverage** on a largely fixed R&D + infrastructure base (D5/D6); (5) **AI-first product transformation** — generative AI scaling content production and premium-tier features while raising inference-cost and headcount questions (D5/D8); (6) **subject and product expansion optionality** (D8). The persistent debates — durability of DAU/MAU growth at scale, sustainability of the marketing-efficiency advantage, AI inference costs vs gross margin, and SBC dilution — each map to D1, D5, D5/D6, and D7.

---

## DUOL Bookings vs. Revenue — Critical Accounting Note

Bookings and revenue are NOT the same number. The gap is meaningful but **shallower than at RBLX** because DUOL's deferral is set by subscription term (up to 12 months for annual subs), not an estimated multi-year user life.

- **Bookings** = cash value of subscription sales + DET fees + advertising + IAP sold in the period; the leading indicator of platform health.
- **Revenue (GAAP)** = subscription bookings recognized **ratably over the subscription term** (1 month for monthly, up to 12 for annual); DET, ads, and IAP recognized largely at delivery. Annual-sub cash lands as **deferred revenue** and amortizes over the following 12 months.

**Implications (stated once):**
- Accelerating subscription bookings → bookings growth > revenue growth, deferred revenue builds — bullish. Decelerating → revenue growth > bookings growth as past strength amortizes in — can mask current weakness.
- **Lead with bookings as DUOL's headline growth metric**, especially for subscription momentum; note GAAP revenue separately and explain the gap via the deferred-revenue change (reconciliation in D3).
- Because the window is bounded (Reference Anchors), the gap **closes within roughly a year** once growth flattens — unlike RBLX's long-tailed amortization. Do not over-read the gap.

**IOMA rule for DUOL:** compute both the standard revenue-based IOMA (core 3c) and `IOMA_bookings = ΔAdj EBITDA ÷ ΔBookings (YoY)`, label both, and use the bookings version as the primary read in periods of inflection — Adj EBITDA moves with the cash-economic trajectory, not the deferral curve. The same two variants apply to forward IOMA (D9).

---

## D1. Engagement Metrics

The top of every DUOL report — the upstream driver of every rail.

| Metric | What to capture | Read |
|---|---|---|
| **DAU** | Quarterly DAU, YoY %; US vs International where disclosed | The headline engagement metric. DAU growth has historically run well ahead of MAU growth — deepening daily-habit formation, the precondition for paid conversion. DAU growth converging down toward MAU growth = yellow flag |
| **MAU** | Quarterly MAU, YoY % | Funnel-top metric and the denominator for paid penetration (D2) |
| **DAU / MAU ratio** | Derived; YoY change in bps | The single best engagement-quality metric: rising = streak-and-habit loop working, the leading indicator of paid-conversion potential; falling on growing MAU = top-of-funnel users not sticking — structural concern |
| **Geographic mix** | % of DAU US vs International; international growth | International is the structural runway; whether international ARPPU closes the gap to developed markets is read in D2 |

**Engagement-mechanics watch:** the moat is gamification — streaks, leagues, leaderboards, hearts, friends. Capture commentary on streak retention, league participation, or new social/engagement features as a qualitative overlay; **avoid reciting feature names** — record whether engagement quality is improving or deteriorating.

---

## D2. Subscriber Economics — Paid Penetration × ARPPU

The core monetization decomposition; no core equivalent — renders here once.

| Metric | This Q | Prior-Year Q | YoY Δ% |
|---|---|---|---|
| Paid Subscribers (end of period) | | | |
| Paid Subscribers (avg, if disclosed) | | | |
| Paid Penetration = Paid Subs / MAU (%) | | | |
| Subscription bookings ($) | | | |
| Implied ARPPU (Sub bookings ÷ avg Paid Subs, annualized) | | | |

**Attribution every quarter:** subscription bookings growth ≈ Paid Sub growth × (1 + ARPPU growth). Compute the volume (net-new subs) and price/mix (ARPPU) contributions and name the bigger driver. Healthy = both positive; entirely sub-count driven with flat/declining ARPPU = tier-mix yellow flag; entirely ARPPU driven with flat/declining subs = top-of-funnel yellow flag.

**Tier mix — the ARPPU swing factor (this section owns it):** multiple tiers at different price points; periodic higher-priced premium tiers (typically AI-feature-led) and a family/multi-seat tier that dilutes per-seat ARPPU. Capture disclosure on mix shift toward higher tiers (structural tailwind), family-plan adoption (per-seat dilution, typically LTV-accretive — note the trade-off), regional ARPPU (the international gap is structural and slowly closing), and promotional/discounting commentary — if heavier promos drove the beat, classify it **transient**, not structural.

**Tier-naming rule:** refer to tiers by positioning ("entry premium", "AI-led premium", "family / multi-seat") rather than current product names — names rotate, the structure persists.

---

## D3. Bookings, Revenue, and Deferred Revenue

| Item | This Q | Prior-Year Q | YoY Δ% |
|---|---|---|---|
| Total Bookings | | | |
| ↳ Subscription bookings | | | |
| Total Revenue (GAAP) | | | |
| Deferred revenue (balance, end of period) | | | |
| ΔDeferred revenue (YoY change in balance) | | | |

**Reconciliation check:** Bookings − Revenue ≈ ΔDeferred revenue in the period (subscription rail dominant; smaller deferral on other rails). If it doesn't tie within rounding, look for a deferral-methodology change, currency translation on the deferred balance, or one-time adjustments — and flag. The direction of the bookings-vs-revenue gap is read per the accounting note above.

---

## D4. Revenue Mix by Rail — renders in the core 3d slot

Four rails, each with its own read. Build one row per rail with **$ share of total and YoY growth** so mix shift and rail momentum read at a glance — this table replaces the core 3d stub.

| Rail | What to capture | Read |
|---|---|---|
| **Subscription** | Sub revenue, sub bookings, YoY on each (detail in D2) | The dominant rail; subscription bookings YoY is the cleanest forward signal |
| **Advertising** | Ad revenue, YoY; ad-format, ad-load, programmatic vs direct commentary | Monetizes the free base. Strong ad growth alongside paid-sub growth = healthy; ad growth lagging free-MAU growth = weaker ad market or paywall friction. Higher ad load can be a headwind to conversion — flag any disclosed shift |
| **Duolingo English Test (DET)** | DET revenue, YoY; test-taker volume, institutional acceptance count, pricing changes | An optionality rail with a meaningful TAM (international applicants to English-speaking universities). Capture **price increases** explicitly, **institutional acceptance growth**, **seasonality** (volumes peak late summer–early fall around application cycles), and AI cost/quality commentary (expansion items in D8) |
| **In-app purchases / Other** | Other revenue, YoY | Not usually thesis-moving; a step-up signals monetization experiments working on the free base |

---

## D5. Cost Structure & Platform Economics

One major variable bucket (app-store fees) that compresses gross margin, and largely fixed buckets where leverage is generated. This section owns each cost mechanism.

| Cost line | Behavior | What to watch |
|---|---|---|
| **App-store fees** (Apple / Google) | Variable (rates in Reference Anchors) | Mix shift toward **direct-to-web sign-ups** (bypassing the store take) is a structural margin tailwind, more material since regulatory and product changes opened direct payment paths; blended rate also moves with small-business and post-year-1 rates. Track disclosed channel mix |
| **R&D / personnel** | Largely fixed; SBC-heavy | Largest bucket and primary leverage driver; headcount discipline is the swing factor. The **AI-first transition** changes this line — capture engineering/content headcount reductions and substitution of contractor/content hours by AI-generated content |
| **AI inference / infrastructure** | Semi-variable; scales with premium-tier users and usage | The AI-led premium tier carries materially higher inference cost per active user than the entry tier. As it ramps, watch **subscription gross margin direction** (isolated in D6): flat-to-rising = cost-per-query falling fast enough to offset usage (unit-economics tailwind); falling = flag. Capture cost-per-inference or unit-economics commentary |
| **Marketing** | Discretionary; historically very low % of revenue | A thesis pillar: efficiency from brand/mascot virality, social presence, and gamified word-of-mouth. Track **marketing % of revenue** YoY — a step-up **without** DAU/MAU acceleration is a yellow flag (viral motion decaying or a deliberate paid push); flat-to-declining = motion still works |
| **DET delivery** | Variable with test volume | Proctoring, scoring, fraud detection; embedded in cost of revenue. Capture any DET unit-economics or AI-scoring cost commentary |

---

## D6. Margin & Operating Leverage — reads on core 3b / 3g

Core 3b carries gross profit/margin, Adj EBITDA and margin, GAAP OI; core 3g carries FCF. Add rows: **Adj EBITDA margin as % of bookings (derived)** in 3b and **FCF ÷ Adj EBITDA conversion** in 3g. No second table here.

**FCF vs Adj EBITDA (this section owns the read):** OCF benefits from deferred revenue building (annual cash upfront, revenue monthly) — real cash that **flatters FCF when subscription bookings accelerate and reverses on deceleration**. Separate the operating-leverage component (Adj EBITDA growth) from the working-capital tailwind; sustainable run-rate FCF growth sits closer to Adj EBITDA growth when bookings are accelerating.

**Capex** is small (third-party cloud; level in Reference Anchors) — watch for a step-up tied to AI infrastructure.

**Subscription gross margin (this section owns the isolation):** where disclosed or derivable, isolate subscription GM direction from blended. It is driven by (1) channel mix (web vs store), (2) blended store-rate evolution, (3) AI inference cost on premium-tier subs — all per D5. Rising subscription GM while premium-tier mix rises = a strong unit-economics signal.

---

## D7. Stock-Based Compensation & Dilution Watch — reads on core 3g

Core 3g renders SBC, share count, buybacks, and the forward share-count guide. For DUOL add: **SBC % of revenue (or bookings)** — a step-down is the cleanest sign leverage is reaching the SBC line; **SBC per Paid Subscriber and per DAU** as per-unit framings; and **FCF per diluted share** — the cleanest thesis-check metric (illustrative spread in Reference Anchors; call out the spread).

**Buyback vs SBC:** if a buyback is active, buyback $ < SBC $ = net dilution continues; the "buyback covers SBC" milestone is thesis-positive when first achieved.

**Forward dilution guide:** DUOL does not always give an FY-end share-count target — if absent, mark `n/a — not guided` in core 3g and capture qualitative SBC-trajectory or buyback-pace commentary.

---

## D8. Strategic Optionality — AI, Subjects, and Adjacency

Net-new surfaces beyond core language subscriptions; none typically bookings-material yet, but the long-term story needs at least one to scale. Track without anchoring on product names:

- **AI-first product transformation** — generative AI to (a) scale course production and launch velocity, (b) underpin premium-tier features driving ARPPU (D2), (c) reduce content-delivery cost (D5). Capture course-launch velocity, AI-feature usage, unit cost per user. **Two-sided read:** bullish on margin and content scale; bearish if inference cost outruns premium-tier ARPPU uplift.
- **Subject expansion beyond languages** — launches, cross-subject DAU contribution, monetization trajectory (non-language subjects lag on paid penetration early).
- **DET expansion** — institutional acceptance growth, pricing actions, AI scoring/proctoring improvements; the cleanest near-term scaling story among the optionality rails (rail read in D4).
- **Direct-to-web channel mix** — the material upside lever for subscription GM (mechanics in D5).
- **Enterprise / institutional channels** — Duolingo for Schools / Business, any B2B or B2B2C motion; optionality today, track for inflection.

Frame in aggregate as **separable optionality** — the AI-first transformation and channel-mix lever already move margin today; the rest are not yet bookings-material.

---

## D9. Guidance Annotations for Core 3e (no separate table)

DUOL guides **both next-quarter and full-year**, **bookings-first** with revenue derived. Populate both core 3e tables with:

| Row in 3e | DUOL's form | Note |
|---|---|---|
| Bookings | Absolute $ range, Q and FY | The headline forward metric — lead with it |
| Revenue (GAAP) | Absolute $ range, Q and FY | Tracks bookings with the deferral lag; usually a lower growth % when accelerating |
| Adjusted EBITDA | Absolute $ range, Q and FY | Primary forward profitability anchor |
| Adjusted EBITDA margin | % of revenue, Q and FY | YoY margin direction = cleanest read on operating-leverage delivery |
| Free cash flow | Absolute $ range, FY (typically) | Valuation-anchor metric; track FCF-margin direction |

Less consistently disclosed — capture when given: DAU/MAU direction (qualitative), ARPPU or paid-penetration direction, channel-mix (web vs store) commentary, marketing-spend trajectory, AI inference-cost commentary, effective tax rate.

**Forward IOMA:** run both variants per the accounting note — standard `(Guided Adj EBITDA − Prior Adj EBITDA) ÷ (Guided Revenue − Prior Revenue)` and bookings-based with ΔBookings in the denominator — Adj EBITDA numerator for both (DUOL guides Adj EBITDA, not Adj OI). Negative forward IOMA = an investment year (marketing step-up, AI infrastructure, major launch) — check whether management explained it. Forward IOMA at or above trailing, with a maintained or raised FY guide, is the cleanest signal of structural leverage.

**Beat-and-raise pattern:** DUOL has historically raised FY guidance when bookings or paid-sub trends accelerate, by roughly the magnitude of the beat or more. A **maintained FY guide after a clean bookings beat is a yellow flag** — management hedging the back half (marketing ramp, AI investment, seasonality). Call out raises and maintains explicitly and do the implied 2H math: a fully banked Q2 beat with an unchanged FY implies 2H deceleration — say so in a sentence.

---

## D10. DUOL-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Walk the full transcript (prepared remarks AND Q&A) — most DUOL-specific items surface in Q&A. Items that used to sit here and now have owners: channel-mix and app-store rate mechanics → D5; AI inference unit economics → D5/D8; DET acceptance and pricing → D4/D8; engagement-mechanic changes → D1.

- **App-store policy and platform-rule changes** — Apple/Google take-rate updates, EU Digital Markets Act implementation, alternative-payment-routing court rulings (US and international), any platform-policy change affecting direct-to-web sign-ups; capture quantified impact on take rate, channel mix, or GM trajectory.
- **AI model pricing, capability, and sourcing inflection** — external foundation-model API pricing changes, model release cycles shifting cost-per-query, any shift between proprietary and external models; capture quantified cost-per-user or cost-per-feature data.
- **DET competitive actions** — pricing, format, or distribution responses from incumbents (TOEFL / IELTS / Cambridge / Pearson) and new-jurisdiction regulatory recognition.
- **General-purpose AI tutor competition** — consumer LLM assistants positioning into education/language, tutoring launches from large platforms, school-district distribution deals, adjacent ed-tech pricing; a structural risk specific to DUOL — capture management's framing without speculating beyond it.
- **Founder/CEO strategic framing shifts** — tonal or directional changes in remarks, blog posts, or letters on AI strategy, headcount, marketing posture, subject priority, roadmap — historically presaging next-quarter actions; capture the change directly without inference beyond what is said.
- **Q&A disclosures and refusals** — log both.

If none surface, write "no DUOL-specific overlay items this quarter."

---

## D11. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a short close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Engagement engine — DAU and MAU growing; DAU/MAU holding or rising; international meaningful? | | | D1 |
| 2. Paid penetration — Paid Subs / MAU rising YoY, or a temporary mix/pricing dynamic? | | | D2 |
| 3. ARPPU expansion — attribution balanced between subs and ARPPU; tier mix shifting up; family-plan dilution offset? | | | D2 |
| 4. Operating leverage — Adj EBITDA margin expanding net of one-timers; FCF in line with bookings net of the deferred-revenue tailwind; bookings-based IOMA? | | | D5 / D6 / 3c / 3e |
| 5. Per-share value creation — FCF per diluted share growing; SBC discipline visible in share-count direction? | | | D7 / 3g |

**Close (2–3 sentences):** flag only what must be flagged — any tonal shift on the optionality layer (AI-first features and unit economics, subject traction, DET acceptance, direct-to-web progression — where the next leg of the bull case is built, D8), and any structural item that changes the read: app-store policy/rate changes, AI-cost or model-pricing inflection, or new entrants in language learning / AI tutoring (D10).
