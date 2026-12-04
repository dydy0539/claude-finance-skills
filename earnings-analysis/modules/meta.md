# Meta (META) — Company-Specific Module

Read this module when analyzing Meta Platforms earnings. It extends the core earnings-analysis skill with Family-of-Apps engagement and ad-decomposition framings, the Reality Labs investment cycle, the AI-capex debate, and Meta's specific capital-return mechanics.

**Naming discipline (stated once):** specific product names, hardware devices, AI products, model names, compute partners, chip vendors, and organizational initiatives rotate — capture at runtime in management's words. The durable framings are the ones each section names.

---

## Meta Document Set — read at Step 0

| Document | Status for META | What only it carries |
|---|---|---|
| Press release (8-K Ex. 99.1) | Core must-have #1 | Financial tables, segment results, worldwide DAP, worldwide impressions and price per ad, CFO outlook |
| Transcript | Core must-have #2 | Prepared remarks, Q&A |
| **Earnings presentation (slides)** | **Required for M3** — acquire every run | **Revenue by user geography in $ for the four regions, ad impressions and average price per ad YoY by region**, five-quarter worldwide series, worldwide ARPP. The press release carries none of the regional data. |

**Acquiring the presentation (core Step 0a, with must-have effort — not the core "try once"):**

- Meta posts the slides as a **separate PDF** on its IR site (investor.atmeta.com → Financials → Quarterly Earnings, listed beside the press release for the quarter). The press release page does not link to it.
- The Quarterly Earnings list renders by script, so a plain page fetch sees it empty. Open it in Yi's Chrome, take the presentation link from the page, and do not construct the URL.
- Save it in the META folder as `META_Q<n>_<YYYY>_Presentation_IR.pdf` (fetch the PDF with the device shell, or download through Chrome, per core step 4). Verify the `%PDF` header, the page count (the Q3-26 deck was 18 pages) and that the period matches the release.
- Up to 2–3 attempts, as for a must-have.

**If the presentation cannot be obtained:**

1. Fall back to the **10-Q** MD&A, "Trends in Our Revenue by User Geography" (filed shortly after the print). Its prose gives regional revenue growth only; the dollar values and the regional impression / price charts are images, so read them from the rendered pages and tag them [10-Q].
2. If neither is in hand, mark M3 "pending presentation" and offer a refresh when it is obtained. Name the missing document in the Step 0 report. This does **not** trigger the core stop rule — the rest of the report runs.

**Basis trap:** the 10-Q's Note 2 "revenue by geography" is allocated by **customer address**, not user location. It is a different series. Never mix it into M3.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID.

| Topic | Owner | Everyone else |
|---|---|---|
| Family DAP / MAP / stickiness table and engagement reads | **M1** | M6, M10 point here |
| Ad decomposition (impressions × price) table and reads | **M2** | M6 (visible AI returns) points here |
| Regional revenue / impressions / price-per-ad table (from the earnings presentation) | **M3** | M2 points here for the geographic-mix read |
| FoA revenue / OI / margin / IOMA rows | **core 3d** rows (M4 specifies; reads in M4) | — |
| Opex-discipline read (opex growth vs revenue growth) | **M4** | M8 headcount framing points here |
| RL revenue / loss / efficiency rows; RL loss as % of FoA OI | **core 3d** rows (M5 specifies; reads in M5) | M8 RL guide points here |
| Capex $, capex / revenue, FCF margin | **core 3g** (M6 adds capex / revenue and AI-vs-non-AI split rows; reads in M6) | — |
| FY capex guide and its trajectory read | **core 3e** row; read owned by **M6** | M8, M10 point here |
| Visible-AI-returns cross-check | **M6** | — |
| SBC, buyback, dividend, share count, net cash, debt | **core 3f / 3g** lines; Meta reads in **M7** | — |
| Guidance conventions and forward-IOMA method | **core 3e**, annotated per **M8** | — |
| Catch-all items | **core 3j**, with M9's prompts folded into the same list | — |
| Bottom line | **M10 replaces core Step 4** | — |
| Reference anchors | the block below | never re-quoted inside sections |

---

## Reference Anchors — last updated at module writing — re-verify every print

- FoA ≈ 97–98% of total Meta revenue and the entire profit pool; RL operating losses historically $15–20B annually.
- Family DAP replaced separate Facebook DAU disclosure starting in 2023; Meta's DAP/MAP ratio is structurally very high vs other ad-supported platforms; mature platforms typically grow DAP at low single digits — mid-single-digit growth is exceptional.
- The 2023 "year of efficiency" produced a step-change in FoA margin via headcount and cost discipline.
- Apple's 2021 ATT change is the historical reference point for mobile-platform policy impact.
- Meta has issued investment-grade debt at scale to fund capex while keeping cash intact; new buyback authorizations typically arrive on Q4 prints.

---

## Meta Context

Meta operates two reportable segments: **Family of Apps (FoA)** — Facebook, Instagram, WhatsApp, Messenger, Threads, and newer first-party apps; almost all revenue is advertising, with a small "Other" line (hardware-adjacent and payment fees) — and **Reality Labs (RL)** — VR/AR hardware (headset and wearables), software, and metaverse-platform investments; small lumpy revenue, large persistent operating losses run as a deliberate multi-year investment cycle.

**Five thesis pillars** (each owned by one section): (1) **FoA engagement durability** — DAP/MAP, time spent, video share (M1); (2) **ad decomposition balance** — Meta uniquely discloses YoY change in ad impressions and average price per ad, and the mix reveals what drives revenue growth (M2); (3) **FoA operating margin discipline** — the post-2022 efficiency shift produced a structurally higher-margin core (M4); (4) **Reality Labs loss trajectory and payoff path** (M5); (5) **AI-infrastructure capex and capital return** — whether capex compounds into visible competitive advantage or runs ahead of returns, against aggressive buybacks and a dividend (M6 / M7).

---

## Meta Reporting Structure — Definitions

Definitions only; reads live in the owning section.

| Term | Definition (Meta) | Owner |
|---|---|---|
| **Family DAP** | Family Daily Active People — unique people who used at least one FoA service on a given day, deduplicated across apps. Unit is **people, not accounts**. | M1 |
| **Family MAP** | Family Monthly Active People — same basis, monthly. | M1 |
| **ARPP** | Average Revenue Per Person = FoA revenue ÷ the average of Family DAP at the beginning and end of the quarter (10-Q definition). **Worldwide only** — Meta no longer discloses ARPP by region. | M3 |
| **Revenue by user geography** | Revenue apportioned to the region where Meta estimates the ad impression was delivered, the digital good bought, or the hardware shipped. Source: the earnings presentation (10-Q MD&A as fallback). Not the same series as the 10-Q Note 2 split by customer address. | M3 |
| **Ad impressions delivered** | YoY % change in total ad impressions served across FoA — the **volume** half of the decomposition. | M2 |
| **Average price per ad** | YoY % change in average price realized per impression — the **price** half. Conceptually comparable to CPM but includes auction dynamics, mix, and format effects. | M2 |

---

## M1. Family of Apps — Engagement Metrics

Family DAP and MAP are the headline engagement disclosures, consolidated only (per-app DAP/MAP is not broken out — dedup is the point). No core equivalent; renders here once.

| Metric | This Q | Prior-Year Q | YoY Δ% |
|---|---|---|---|
| Family DAP | | | |
| Family MAP | | | |
| Family DAP / MAP ratio (stickiness) | | | |

**Reads:**
- **DAP growth accelerating** at Meta's scale is rare and meaningful — flag any material step-up (scale context per Reference Anchors).
- **MAP growing faster than DAP** = top-of-funnel widening but intensity slipping — yellow flag.
- **DAP/MAP rising** = intensity deepening; very bullish, usually what time-spent commentary reflects. **Falling** = casual users growing faster than dailies — flag and look for the regional driver (often RoW).
- **Engagement-intensity commentary:** time-spent direction, video share, recommendation-driven discovery, format mix — captured in management's words. Language that was once specific ("video time spent up X%") shifting to qualitative ("strong engagement") can itself signal deceleration they choose not to quantify.
- **Per-app commentary:** whichever app management spent airtime on is itself signal; capture in their framing without pre-judging which app matters.

---

## M2. Family of Apps — Ad Decomposition: Volume × Price

The signature Meta disclosure: YoY % change in **ad impressions delivered** and **average price per ad**, whose product ≈ FoA ad-revenue growth (small differences from FX, mix, timing). No core equivalent; renders here once.

| Metric | YoY Δ% | Trailing 4Q trend |
|---|---|---|
| Ad impressions delivered (volume) | | |
| Average price per ad (price) | | |
| FoA ad-revenue growth (≈ volume × price) | | |

**Reads on the mix:**
- **Both growing** = ideal; demand strong AND inventory expanding without cannibalization.
- **Volume up, price down** = mix shift to lower-monetizing inventory (newer formats ramping ahead of monetization, geographic tilt to lower-priced regions — regional split in M3, ad-load increases). Often a healthy "volume engine" phase, but the price drag flags whether the shift is structural or transitional.
- **Volume flat/down, price up** = strong demand on roughly fixed inventory (targeting/measurement gains, advertiser-tier mix toward higher bidders, brand-spend acceleration). Constructive, but price growth on flat volume eventually compresses.
- **Both falling** = demand weakening AND mix compressing — macro pullback or a platform-policy measurement disruption (M9 prompt).

**From management commentary:** the driver mix ascribed to volume (newer surfaces, ad-load, regional user growth, format additions) and to price (ML/AI targeting and measurement improvements, advertiser mix, recovery from policy disruptions, brand posture); forward commentary on either lever.

**Decomposition pitfall:** if volume × price doesn't approximately equal ad-revenue growth, FX is usually the explainer — note disclosed FX impact and the CC growth read.

---

## M3. Family of Apps — Geographic Revenue Mix

**Source: the earnings presentation** (per the Document Set; 10-Q MD&A as fallback). Meta splits revenue by user geography across four regions and breaks the ad decomposition (M2) down by the same regions. Geographic mix explains much of the worldwide price-per-ad move, because regions monetize at very different rates. No core equivalent; renders here once. Regional ARPP and regional user counts are no longer disclosed, so do not estimate them.

| Region | Revenue ($, this Q) | Share of total | Revenue YoY Δ% | Ad impressions YoY Δ% | Avg price per ad YoY Δ% |
|---|---|---|---|---|---|
| US & Canada | | | | | |
| Europe | | | | | |
| Asia-Pacific | | | | | |
| Rest of World | | | | | |
| Worldwide | | 100% | | (M2) | (M2) |

Worldwide ARPP (this Q vs prior-year Q) sits under the table as one line.

**Reads:**
- **US & Canada price per ad is the cleanest demand signal** — largest advertiser base, deepest measurement, least currency noise. US&C revenue growth running ahead of international growth = strong domestic demand.
- **Europe is signal-rich** — the region most exposed to regulatory shifts. Sudden price or revenue softness without a macro explanation usually traces to regulatory or compliance-driven targeting constraints (M9 prompt).
- **APAC and RoW** carry most of the impression growth at the lowest prices. The question is whether their price per ad is rising over time (closing the gap) or their volume is low-monetizing inventory diluting the worldwide price.
- **Mix vs like-for-like (feeds M2):** if every region's price per ad grew faster than the worldwide figure, the worldwide price was held down by mix (impressions shifting toward lower-priced regions), not by weaker pricing. Say which one drove it.
- **FX:** use constant-currency growth where provided; otherwise note FX as a separate factor. Europe and RoW carry the most currency noise.

---

## M4. Family of Apps — Revenue and Operating Margin (reads on the core 3d rows)

FoA is the entire profit pool. Core 3d carries **FoA revenue | FoA operating income | FoA operating margin | FoA IOMA (ΔFoA OI ÷ ΔFoA Revenue, YoY)** rows; M4 owns the reads:

- **Why FoA margin is the cleanest profitability read:** consolidated OM is depressed by RL losses (deliberately reinvested capital); FoA margin strips that drag. FoA IOMA is more thesis-relevant than consolidated IOMA for the same reason.
- **Trajectory over level** — sequential and YoY direction matter more than any specific number; the question each quarter is whether the efficiency-era discipline (per Reference Anchors) is durable or eroding.
- **Opex-discipline read (this section owns it):** opex growth meaningfully below revenue growth = operating leverage; in line or faster = margin neutral or compressing. Capture headcount / cost commentary without anchoring to organizational labels.

---

## M5. Reality Labs — The Investment Cycle (reads on the core 3d rows)

Core 3d carries **RL revenue | RL operating loss | RL revenue ÷ RL operating loss (efficiency ratio) | RL operating loss as % of FoA operating income** rows. The right framing is **trajectory and tonal shift**, not absolute level. M5 owns the reads:

- **Revenue trajectory** — growing meaningfully YoY or stuck in a band? Launch-quarter lumpiness is normal; the trailing-4Q trajectory matters.
- **Operating-loss trajectory** — accelerating, decelerating, flat, or moderating vs the prior-year framing management gave for the year ("increase meaningfully" / "roughly stable") — the guide itself is captured in 3e per M8; the comparison is read here.
- **Hardware vs software/services mix** — hardware is lower-margin and lumpier; software/services gaining share is a structural positive at the same revenue level.
- **Hardware category commentary** — durable framings: *immersive* (headset / VR), *passthrough or mixed reality*, *consumer wearables* (glasses-style devices), *enterprise / productivity*.
- **Tonal shift on payoff timing** — RL has been framed as a multi-year-to-decade bet; movement toward concrete near-term milestones, or toward more cautious / longer-dated framing, is meaningful.
- **Investment-grade question:** is RL loss large enough relative to FoA cash flow to be material to capital allocation? Historically no — FoA generation dwarfs RL burn — but this shifts if FoA margins compress, capex grows further, or burn accelerates; the % row tracks it.

---

## M6. Capex and AI Infrastructure Investment (reads on the core 3g / 3e rows)

The central capital-allocation debate. Core 3g carries total capex and FCF margin; M6 asks 3g to add **Capex / revenue** and **AI-related vs core-infrastructure capex split, as disclosed**, and core 3e carries the **FY capex guide (vs prior quarter's guide)** row. M6 owns the reads:

- **Capex / revenue direction** — rising = capex outgrowing revenue and compressing FCF margin; flat = scaling proportionally; falling = moderation / buildout maturing.
- **AI vs non-AI framing** — the durable read is what share of capex is new AI-driven capacity vs ongoing FoA platform infrastructure.
- **Visible AI returns (this section owns the cross-check):** the bull case is capex compounding into (a) targeting and measurement → price per ad (M2), (b) consumer product features → DAP and time spent (M1), (c) RL economics (M5). Are those trajectories consistent with capex being well-spent, or is capex growing without corresponding output movement?
- **Capex guidance trajectory (this section owns the read):** raises are the highest-magnitude single-line guidance signal at Meta in recent cycles — flag any change with direction and absolute $ vs prior guide. A raised capex guide without a raised revenue guide is a yellow flag for FCF margin; raised alongside a raised revenue guide is a positive read on demand visibility.
- **Buildout-cycle commentary** — when management expects capex / revenue to peak and roll off; tonal shifts on the horizon matter even when current numbers don't move.

---

## M7. Capital Structure and Capital Return (reads on the core 3f / 3g lines)

Core 3g carries SBC, buyback $, dividends paid, and diluted weighted-avg shares; core 3f carries net cash (cash & equivalents & marketable securities − total debt). M7 asks 3g to add **SBC / revenue** and owns the Meta reads:

- **Buyback vs SBC spread (buyback $ − SBC $)** — Meta has run buybacks comfortably above SBC for an extended stretch, producing real share-count reduction. Narrowing = yellow flag; closing (SBC catching buybacks) = a meaningful negative shift.
- **Authorization remaining and pace** — project quarters of runway (authorization timing per Reference Anchors).
- **Dividend trajectory** — initiation, raises, specials; a raise signals confidence in cash-flow durability through the capex cycle.
- **Debt issuance** — note new issuance, rate, maturity; cross-reference the capex guide (M6).
- **Share-count direction** — the cleanest summary: down YoY = real per-share return net of SBC; flat = treadmill; up = net dilution (very unusual at Meta in the current cycle).

---

## M8. Meta Guidance Annotations for Core 3e (no separate table)

Populate core 3e with these rows; do not build a second guidance table:

| Row in 3e | How Meta frames it | Note |
|---|---|---|
| Total revenue | Absolute $ range, next quarter | Headline; consensus-tracked |
| Total expenses | Absolute $ range, full-year, refined each quarter | The cleanest opex-discipline read (M4) |
| Capex | Absolute $ range, full-year | The most-watched line; trajectory read per M6 |
| RL operating loss direction | Qualitative / directional, full-year | Rarely a hard $; comparison read per M5 |
| Effective tax rate | % range, full-year | Sensitive to international mix and credit timing |
| Less consistent — FX impact on next-Q revenue; AI-related capex as % of total; headcount direction; FoA margin trajectory commentary | Capture when given | Reads per M3 / M6 / M4 |

**Forward IOMA (3e) for Meta:** use consolidated revenue and OI for the standard computation; also compute **FoA-only forward IOMA** if FoA guidance is given or can be backed out: `(Implied FoA OI − Prior-Year FoA OI) ÷ (Implied FoA Revenue − Prior-Year FoA Revenue)`. **Negative consolidated forward IOMA** at Meta usually signals capex flowing to depreciation faster than revenue scales, not core-ad weakness — cross-reference FoA-only before flagging margin pressure.

**Beat-and-raise pattern (3e qualitative read):** Meta is disciplined about expense and capex guidance and raises when warranted; capex raises move the stock materially (read per M6). Revenue guidance has historically been somewhat conservative — an in-line revenue print without a beat reads as a soft quarter (the RDDT pattern).

---

## M9. Meta-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Regional ARPP effects of regulation are read in M3 and measurement-disruption effects in M2; 3j logs the development and points there.

- **EU regulatory developments specific to Meta's gatekeeper status** — competition, data-protection, or platform-rules compliance milestones, fines, remediation orders, court rulings, and any quantified revenue or targeting impact.
- **Mobile-platform policy changes affecting ad measurement or targeting** — iOS or Android changes affecting Meta's ability to target, measure, or attribute (reference point per Reference Anchors); quantified impact, recovery progress, new announcements.
- **Antitrust and divestiture-risk commentary** — litigation status (US FTC, EU, UK), settlements, divestiture demands, or remediation orders targeting acquired properties; capture without speculating beyond management framing.
- **New first-party app and product-surface progress** — apps and surfaces beyond the established revenue contributors (newer social apps, business platforms, creator tools, hardware-adjacent products) that don't yet fit M1 or M2; capture metrics, milestones, or direction for the optionality layer.

If none surface, write "no Meta-specific overlay items this quarter."

---

## M10. Meta-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a two-sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. FoA engagement durability — DAP and stickiness holding or improving; intensity commentary consistent with management framing | | | M1 |
| 2. Ad decomposition balance — volume × price in a healthy mix; driver mix consistent with the thesis stage (AI targeting → price; new surfaces → volume) | | | M2 / M3 |
| 3. FoA margin discipline — FoA margin holding or expanding; opex growth meaningfully below revenue; efficiency durable | | | M4 |
| 4. Reality Labs trajectory — loss trajectory consistent with framing; revenue and category mix trending toward defensible economics; no negative payoff-timing shift | | | M5 |
| 5. Capex-to-capital-return balance — capex compounding into visible advantage in M1 / M2 / M5; buyback / dividend pace maintained; share count down YoY | | | M6 / M7 |

**Close (two sentences):** flag only a tonal shift on the AI-infrastructure cycle or a change in capex guidance trajectory (M6) — the highest-magnitude signals at Meta in the current cycle — and any material movement in the M9 prompts (EU regulatory, platform policy, antitrust, new surfaces), where structural risk/reward lives outside operating execution.
