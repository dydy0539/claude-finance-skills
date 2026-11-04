# Roblox (RBLX) — Company-Specific Module

Read this module when analyzing Roblox earnings. It extends the core earnings-analysis skill with platform-specific engagement metrics, the bookings-vs-revenue gap, the developer economy, and dilution watch items unique to RBLX.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per R3") instead of restating it. For RBLX the ownership is:

| Topic | Owner |
|---|---|
| Bookings vs revenue mechanics, paying-user-life flag, bookings-based IOMA rule | **Bookings vs Revenue note** (R2, R5, R8 cite it) |
| DAUs, hours, ABPDAU, demographic and regional mix | **R1** |
| Bookings / revenue / deferred-revenue table and reconciliation | **R2** (deferred-revenue $ also in core 3f, unread there) |
| Cost lines incl. app-store channel mix and DevEx as a cost | **R3** |
| DevEx payouts, creator economics and tooling, marketplace | **R4** |
| Margin lines → **core 3b**; FCF, capex, SBC, share count → **core 3g** | R5 / R6 supply reads — no second tables |
| FCF deferred-revenue tailwind; capex intensity | **R5** |
| SBC per unit, buyback-vs-SBC, FCF per diluted share, forward dilution guide | **R6** |
| Optionality rails | **R7** |
| Guidance forms, two forward-IOMA variants, beat-and-raise | **core 3e**, annotated per **R8** |
| Catch-all items | **core 3j** — no RBLX overlay; R9 names the three RBLX prompts |
| Bottom line | **R9 replaces core Step 4** |
| Reference anchors | the block below; never re-quoted inside sections |

---

## Reference Anchors — calibration figures — re-verify every print

- Estimated average paying-user life ~25–28 months (periodically restated).
- App-store / payment-processing fees ~25–30% of bookings on mobile; lower on web/console.
- US/Canada DAUs are a minority of total (~25%) but generate ~40%+ of bookings.
- SBC historically mid-teens to >20% of bookings.
- Illustrative dilution spread: FCF +30% with diluted shares +5% ≈ +24% FCF/share.

---

## Roblox Context

Roblox is a global online platform where users create, share, and play 3D experiences built by a third-party developer community. Monetization runs through **Robux**: users buy Robux for real money, spend it inside experiences, and Roblox shares proceeds with developers via the Developer Exchange (DevEx). Single segment; the disclosures the market cares about are engagement (DAUs, hours — R1), monetization (bookings, ABPDAU — R1/R2), GAAP revenue (lags bookings — R2), developer payouts (R4), and FCF (R5).

**Investment thesis — four pillars** (each owned by one section; verdicts in R9): (1) DAU growth, especially international and 17+ (R1); (2) ABPDAU expansion via content and monetization tools (R1, R4); (3) operating leverage on a largely fixed base — infrastructure, trust & safety, R&D (R3, R5); (4) optionality from new rails — advertising, real-money commerce, immersive shopping (R7). The persistent debate — whether SBC dilution offsets FCF growth — is R6.

---

## RBLX Bookings vs. Revenue — Critical Accounting Note

Bookings and revenue are NOT the same number, and the gap matters every quarter.

- **Bookings** = cash value of Robux purchased plus subscription receipts in the period; the leading indicator of platform health.
- **Revenue (GAAP)** = bookings recognized over the **estimated average lifetime of a paying user** (Reference Anchors). Robux cash lands as **deferred revenue** and amortizes over many quarters.

**Implications (stated once):**
- Accelerating bookings → bookings growth > revenue growth, deferred revenue builds — bullish. Decelerating → revenue growth > bookings growth as past strength unwinds — can mask current weakness.
- **Always lead with bookings as RBLX's headline growth metric, not GAAP revenue.** Note revenue separately and explain the gap via the deferred-revenue change (reconciliation in R2).
- **Any change in the estimated paying-user life** is a non-cash revision that materially shifts recognition curves — flag prominently if disclosed.

**IOMA rule for RBLX:** compute both the standard revenue-based IOMA (core 3c) and `IOMA_bookings = ΔAdj EBITDA ÷ ΔBookings (YoY)`, label both, and use the bookings version as the primary read — Adj EBITDA moves with the cash economics, not the deferral curve. The same two variants apply to forward IOMA (R8).

---

## R1. Engagement Metrics

The top of every RBLX report; these drive everything downstream. No core equivalent — renders here once.

| Metric | What to capture | Read |
|---|---|---|
| **DAUs** | Total, YoY %; by region (US/Canada vs International) and by age (≤12 vs 13+ or ≤12 / 13–16 / 17+ where disclosed) | Total YoY is the headline; **17+ cohort growth is the most thesis-positive sub-metric** — highest ABPDAU, least mature |
| **Hours engaged** | Total quarterly hours, YoY %; hours per DAU (derived) | Hours growing **faster than DAUs** = deepening engagement → monetization runway. Hours per DAU declining alongside DAU growth = casual top-of-funnel users diluting intensity — flag |
| **ABPDAU** | Bookings ÷ DAUs ÷ days in period; consolidated, sometimes by region | Rising on a constant/growing DAU base = monetization surface improving; rising on a declining base = mix shift to power users (lower quality) — flag |

**Demographic mix watch:** RBLX historically over-indexed on under-13s. Check the 13+ and 17+ shares each quarter — **17+ rising as a share of DAUs is structurally bullish**: higher disposable income, fewer parental-gating concerns, higher-ceiling content categories (social hangouts, dating-adjacent, music venues, immersive shopping).

**International vs US/Canada:** the bookings-vs-DAU skew (Reference Anchors) makes international DAU growth the future runway — watch whether **international ABPDAU is closing the gap** to US/Canada.

---

## R2. Bookings, Revenue, and Deferred Revenue

| Item | This Q | Prior-Year Q | YoY Δ% |
|---|---|---|---|
| Bookings | | | |
| Revenue (GAAP) | | | |
| Deferred revenue (balance, end of period) | | | |
| ΔDeferred revenue (YoY change in balance) | | | |

**Reconciliation check:** Bookings − Revenue ≈ ΔDeferred revenue in the period. If it doesn't tie within rounding, look for a paying-user-life change or a one-time deferred-revenue adjustment, and flag. The direction of the gap is read per the accounting note; a GAAP revenue "miss" against consensus with bookings well ahead may be a head-fake — the cash economics are stronger.

---

## R3. Cost Structure & Platform Economics

Three large fixed-ish buckets and one variable bucket; the variable bucket compresses gross margin. This section owns each cost mechanism.

| Cost line | Behavior | What to watch |
|---|---|---|
| **App-store / payment-processing fees** (Apple, Google, etc.) | Variable (rates in Reference Anchors) | Mix shift to **direct web payments and console** (lower take) is a structural margin tailwind; track disclosed payment-channel mix |
| **Infrastructure & trust and safety** | Largely fixed at scale; grows slower than DAUs/hours | YoY growth **below hours-engaged growth** = real leverage; track infrastructure cost per hour engaged if disclosed |
| **Personnel & R&D** | Largely fixed; SBC-heavy | Headcount discipline is the swing factor for Adj EBITDA expansion |
| **Developer Exchange (DevEx)** | Variable with bookings | DevEx % of bookings has been rising over time as a strategic investment — a near-term margin headwind, a long-term content-supply tailwind (economics in R4) |

---

## R4. Developer Exchange (DevEx) and Creator Economics

The developer economy is core to the flywheel. Watch: total DevEx payouts ($, YoY); DevEx % of bookings — stepped up this quarter? (Roblox has guided creators to expect rising payouts); top-developer disclosures (developers earning >$1M, >$10M annualized); creator tooling (Studio, Creator Hub, Roblox Cloud / AI content tools — reduce friction for new and incumbent creators); marketplace economics (UGC item sales, regional-pricing experiments, new creator rails — immersive ad inventory shared with creators, real-money commerce attribution).

**Read:** payouts growing in line with or slightly ahead of bookings = the supply side is being adequately fed.

---

## R5. Margin & Operating Leverage — reads on core 3b / 3g

Core 3b carries Adj EBITDA and GAAP operating income/(loss); core 3g carries FCF and capex. For RBLX express **Adj EBITDA margin and FCF margin as % of bookings** and add an **FCF ÷ Adj EBITDA conversion** row in 3g. No second table here. Expect GAAP to remain in operating loss on SBC — the meaningful read is Adj EBITDA + FCF.

**Why FCF is the punchline (this section owns the read):** OCF benefits from deferred revenue building — real cash that **flatters FCF when bookings accelerate and reverses on deceleration**. FCF growth materially above bookings growth is partly the deferred-revenue tailwind, not pure operating leverage — say so.

**Capex** is meaningful — Roblox owns server infrastructure rather than running fully on third-party cloud. Track capex ÷ bookings; rising intensity in a build-out year compresses FCF margin temporarily.

---

## R6. Stock-Based Compensation & Dilution Watch — reads on core 3g

THE persistent debate: the FCF case is strong, but SBC and dilution have historically eaten a large fraction of per-share value creation. Core 3g renders SBC, share count, buybacks, and the forward share-count guide; for RBLX add **SBC % of bookings** (history in Reference Anchors), **SBC per DAU and per hour engaged** (is scale absorbing SBC?), and **FCF per diluted share** — the cleanest thesis check (illustrative spread in Reference Anchors; flag the spread).

**Buyback vs SBC:** buybacks are authorized; buyback $ < SBC $ = net dilution continues regardless of program existence. The "buyback covers SBC" milestone is thesis-positive when first achieved.

**Forward dilution guide:** Roblox does not always give an FY-end share-count target — if absent, mark `n/a — not guided` in core 3g and capture qualitative SBC-trajectory or buyback-pace commentary.

---

## R7. New Monetization Rails (Optionality Layer)

Track each quarterly even though small relative to bookings:

- **Advertising / immersive ads** — display, video, immersive units; advertiser counts, ad bookings, ramp commentary, self-serve ad-manager milestones.
- **Real-money commerce / physical commerce in immersive worlds** — brand partnerships enabling physical-good purchases in experiences; pilot partners, GMV, take-rate disclosures.
- **Subscriptions** (Premium / future tiers) — subscriber count if disclosed.
- **AI / generative content tools for creators** — Roblox Cloud, Code Assist, Avatar Auto Setup, texture/asset generation; no direct monetization but lower content-supply cost and time-to-publish (creator economics in R4) — flag adoption metrics.

Frame in aggregate as the optionality layer: not yet bookings-material, but the long-term margin / TAM story needs at least one to scale.

---

## R8. Guidance Annotations for Core 3e (no separate table)

Roblox guides **both next-quarter and full-year**, **bookings-first** with revenue derived. Populate both core 3e tables with:

| Row in 3e | RBLX's form | Note |
|---|---|---|
| Bookings | Absolute $ range, Q and FY | The headline forward metric — lead with it |
| Revenue (GAAP) | Absolute $ range, Q and FY | Tracks bookings with the deferral lag; usually lower growth % when accelerating |
| Adjusted EBITDA | Absolute $ range, Q and FY | Primary forward profitability anchor |
| GAAP operating income / (loss) | Absolute $ range; usually negative | Track the trajectory toward GAAP profitability |
| Free cash flow | Absolute $ range, FY | The valuation-anchor metric; typically the most-tracked line |
| Capex | Absolute $ range, FY | Server-infrastructure intensity vs prior FY actual (R5) |

Less consistently disclosed — capture when given: DAU/engagement direction (qualitative), ABPDAU direction, DevEx / payout commitments (target $ for the year), SBC trajectory, effective tax rate.

**Forward IOMA:** run both variants per the accounting note — standard `(Guided Adj EBITDA − Prior Adj EBITDA) ÷ (Guided Revenue − Prior Revenue)` and bookings-based with ΔBookings in the denominator — Adj EBITDA numerator for both (Adj OI is not cleanly guided given infrastructure/SBC noise). Negative forward IOMA often signals an investment year (capex acceleration, AI tooling, international expansion) — check whether management explained it.

**Beat-and-raise pattern:** Roblox has historically raised FY guidance when bookings accelerate, by roughly the magnitude of the beat or more. A **maintained FY guide after a clean bookings beat is a yellow flag** — management hedging the back half. Call out raises and maintains explicitly.

---

## R9. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A four-row verdict table plus a short close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Engagement engine — DAU and hours growing; 17+ and international leading; hours per DAU not deteriorating? | | | R1 |
| 2. Monetization expansion — ABPDAU rising; payment-channel mix shifting to web/console? | | | R1 / R3 |
| 3. Operating leverage to FCF — bookings outgrowing infrastructure/personnel; FCF margin expanding net of the deferred-revenue tailwind; bookings-based IOMA? | | | R3 / R5 / 3c / 3e |
| 4. Per-share value creation — FCF per diluted share growing; buyback pace at least matching SBC dilution? | | | R6 / 3g |

**Close (2–3 sentences):** flag only what must be flagged — any tonal shift on the optionality layer (R7), and the three RBLX-specific 3j prompts if they surfaced: youth-platform regulation, app-store policy changes (hit the take-rate math in R3), new entrants in social/UGC gaming. If none surfaced, say so.
