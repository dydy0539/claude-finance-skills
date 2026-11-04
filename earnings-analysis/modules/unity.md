# Unity Software (U) — Company-Specific Module

Read this module when analyzing Unity earnings. It extends the core earnings-analysis skill with two-segment decomposition (Create + Grow), the Vector vs. IronSource transition within Grow, the path-to-GAAP-profitability framing, the portfolio-reset comp distortion, SBC normalization tracking, the runtime-data integration catalyst, and the Create-side engine-adoption and China-growth dynamics.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per U2") instead of restating it. For Unity the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Segment definitions, Strategic Grow, non-strategic revenue, Adj EBITDA / Adj EPS / FCF definitions | **Definitions** | — |
| Portfolio-reset comp rule (Wētā FX, non-strategic exits; present reported and ex-adjustment) | **Definitions** (one statement) | U4, U6, U10 cite it, never restate |
| The Create↔Grow flywheel and the "not e-commerce" distinction vs APP | **Context** (one statement each) | U2, U5, U11 cite |
| Grow segment table with Vector / IronSource / Strategic Grow rows | **core 3d** renders it in place of the core stub (U1 specifies rows and supplies reads) | — |
| Vector growth cadence, run-rate target, technology evolution, post-integration performance reads | **U2** | U5 owns the integration mechanics; U10 the guide |
| IronSource sunset and Supersonic divestiture status | **U3** | U9 points here for cash effects |
| Create segment rows (reported, ex-non-strategic, non-strategic $, subscription growth) | **core 3d** (U4 specifies rows and supplies reads: Unity 6, pricing, China, Industry, new products) | — |
| Runtime data integration mechanics (Developer Data Framework opt-in, timeline, measurement framework), Unity IAP, Audience Hub | **U5** | U2 points here |
| Margin lines (Adj EBITDA, GAAP NI, Adj EPS, GAAP EPS, FCF) | **core 3b / 3g** (U6 supplies the GAAP-to-non-GAAP bridge and reads — no second table) | — |
| IOMA calibration (stage-appropriate; base-effect flag) | **U6** | U10 points here |
| Cost buckets, restructuring, revenue-quality shift in cost of revenue | **U7** | — |
| SBC normalization, dilution mechanics, no-buyback asymmetry vs APP | **U8** on core 3g (no second table) | U6 points here |
| Convertible notes, cash trajectory, wind-down cash effects | **U9** on core 3f (no second table) | — |
| Guidance forms, forward IOMA, beat-and-raise | **core 3e**, annotated per **U10** (no separate table) | — |
| Catch-all items | **core 3j**, with U11's prompts folded into the same list | — |
| Bottom line | **U12 replaces core Step 4** — one bottom line | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated preliminary Q1 2026 — re-verify every print

Keep every hard-coded number here and nowhere else; update when a new print is analyzed.

- **Vector:** mid-teens sequential growth through H2 2025 (three consecutive quarters); guided 10% sequential for Q1 2026 (seasonal step-down); 56% of Grow revenue at Q4 2025; January 2026 +72% YoY, an all-time monthly record; target $1B+ annual run-rate by end of 2026.
- **Strategic Grow:** +48% in preliminary Q1 2026. Management guided flat total Grow sequentially in Q1 2026 despite 10% Vector growth — the gap was IronSource drag.
- **IronSource Ad Network:** sunset **April 30, 2026** (direct demand ceased; iAds dashboard reporting-only; IronSource Exchange programmatic continues); ~19% of Grow early 2025 → 11% Q4 2025 → <6% of total revenue guided Q1 2026. Acquired 2022 for $4.4B; goodwill ~$1.5B+.
- **Supersonic:** financial advisor engaged for divestiture as of Q1 2026 (SEC filing).
- **Runtime data:** Developer Data Framework opt-in >90% of new Unity 6.2 projects (Q4 2025); integration into Vector expected Q2 2026 — **the Q2 2026 call is the key event.**
- **Create:** subscription growth double-digit through 2025 (15% Q4 2024, accelerating); guided double-digit YoY ex-non-strategic for Q1 2026 with "similar cadence through 2026, excluding ~$40M of non-strategic revenue and one-time items"; non-strategic residual ~$10M/Q. Unity 6 downloads 6.6M (Q2 2025); ~90% of active creators can use it free. Pro/Enterprise prices +5% January 2026. China Create growth ~50% FY2025 (WeChat interoperability; Tencent and Scopely multiyear partnerships). Industry strategic revenue +50% (Q4 2024). New products: Unity Studio (no-code 3D editor, beta), browser-based authoring, AI game-generation tools (beta at GDC 2026).
- **Portfolio reset:** Wētā FX termination ~$99M impact concentrated in the Q4 2023 comp; 2024 restructuring cut ~25% of workforce.
- **Unity IAP:** early access late 2025; GA planned Q2 2026. Bromberg: Unity "participates in the economics of e-commerce transactions at a high margin but modestly."
- **Audience Hub:** launched June 2025; partners Roku (CTV), Experian (demographics), Index Exchange (extending gaming data to web/CTV, April 2026); beta: 103.6% engagement lift, 102.6% CTR increase; SVP Programmatic Chris Feo hired October 2025; US and Canada, global expansion planned.
- **Margins / cash:** Adj EBITDA margin expansion guided +300 bps YoY for Q1 2026, improving through the year; FCF >$400M FY2025 (+41%), 99% of Adj EBITDA; cash $1.53B → $2.06B in FY2025 (+$536M); $690M convertible notes refinanced 2025, maturities extended to 2030. Adj EBITDA margin ~25% vs APP ~80%+.
- **SBC:** 33% of revenue FY2024 → 21% FY2025 (absolute $ −19%).
- **Guidance beat pattern:** preliminary Q1 2026 revenue $505–508M vs $480–490M guided.
- **Competitive / leadership:** 2026 GDC survey showed rising preference for Godot and Unreal, catching up to Unity for the first time; management dismissed Meta Audience Network pressure on iOS inventory (Q4 2025). CEO Matt Bromberg (since mid-2024); CFO Jarrod Yahes; Bernard Kim (ex-Zynga) joining board May 2026; founder David Helgason departed around the Q4 2025 report.

---

## Unity Context

Unity is the world's leading game engine and an emerging AI-powered advertising platform, in **two reportable segments**: **Create Solutions** (engine subscriptions and tools; Unity 6 the current release; China and Unity Industries as growth drivers — U4) and **Grow Solutions** (mobile-game advertising and monetization, undergoing a **critical platform transition** from the legacy IronSource Ad Network — sunset — to **Unity Vector**, the AI ad platform, with Supersonic publishing being divested — U1–U3). Management discloses **"Strategic Grow"** (Definitions) as the thesis-relevant growth metric.

**The Create↔Grow flywheel (stated once):** developers build on Unity (Create) → Unity gains runtime behavioral data → runtime data enhances Vector's targeting (Grow) → better advertiser outcomes → more ad revenue → developers earn more → more developers choose Unity. Runtime data integration into Vector (mechanics in U5) is **the single most important unpriced catalyst**; Unity is a two-sided platform, not a pure-play ad platform.

**What Unity is NOT doing vs APP (stated once):** Unity is **not building an e-commerce advertising platform**. APP takes AXON to DTC merchants and Shopify/Amazon sellers as a new advertiser category; Unity's ad business stays **gaming-focused** — Vector is a mobile-gaming UA platform, and non-gaming expansion means **monetizing gaming audiences for brand/programmatic advertisers** via the Audience Hub (U5) across mobile, web, CTV. Unity sells access to gamers to brands; APP sells ad performance to e-commerce merchants. Keep the distinction in every competitive read.

**Investment thesis — five pillars** (each owned by one section; verdicts in U12): (1) **Vector momentum & Grow transformation** (U1/U2/U3); (2) **Create stabilization & growth** — subscription recovery, Unity 6, China (U4); (3) **path to GAAP profitability** — closing the Adj EBITDA-to-GAAP gap via SBC normalization and cost discipline (U6/U7/U8); (4) **runtime data integration & platform convergence** (U5); (5) **competitive positioning** — engine (Unreal/Godot) and ads (APP/Meta) (U11 prompts, U12).

---

## U Reporting Structure — Definitions

Definitions only; interpretive reads live in the owning section.

| Term | Definition (Unity) | Owner |
|---|---|---|
| **Create Solutions revenue** | Engine subscriptions (Pro, Enterprise, Industry), professional services, consumption-based services, China licensing. Often presented "excluding non-strategic revenue". | U4 |
| **Grow Solutions revenue** | Vector (AI UA), IronSource Ad Network (legacy, sunset), Supersonic (publishing, divesting), IronSource Exchange (programmatic, continuing), other Grow products incl. Audience Hub. **The reported number masks Vector because IronSource decline offsets Vector growth — always decompose.** | U1 |
| **Strategic Grow** | Grow excluding IronSource Ad Network and Supersonic = Vector + other core Grow. The metric management steers investors toward; track whether it becomes the primary Grow disclosure as legacy headwinds fade. | U1 |
| **Non-strategic revenue** | Residual revenue from products/contracts exited in the 2024 portfolio reset (primarily Create), declining toward zero (run-rate in Reference Anchors). Once it reaches zero the adjustment becomes unnecessary. | U4 |
| **Portfolio-reset comp rule** | 2024 results were depressed by the Wētā FX termination, non-strategic exits, and product rationalization, flattering 2025 YoY comps — particularly in Create. Management discloses growth both with and "excluding non-strategic revenue" / "excluding the Wētā FX termination": **always present both and note the adjustment.** Applies to 3a/3d growth rates, 3c trailing IOMA, and 3e forward IOMA; flag through the Q4 2025 comps at minimum — from 2026 the base is cleaner. | Definitions |
| **Adjusted EBITDA** | Excludes SBC, D&A, restructuring, transaction costs, certain other items. Primary non-GAAP metric, guided metric, **IOMA numerator**. No forward GAAP reconciliation (SBC uncertainty). At Unity's stage Adj EBITDA is positive while GAAP NI is negative — the gap is primarily SBC (bridge in U6). | 3b / U6 |
| **Adjusted EPS** | Non-GAAP EPS adjusted for SBC and non-core items; disclosed alongside Adj EBITDA — use for per-share profitability tracking. | 3b / U8 |
| **Free cash flow** | OCF less capex. Track the FCF ÷ Adj EBITDA conversion ratio as a quality check (FY2025 level in Reference Anchors). | 3g / U6 |
| **Seasonality** | Q4 typically strongest (holiday gaming UA budgets); Q1 weakest (fewer days, post-holiday normalization). | Definitions |

---

## U1. Grow Solutions — Total Segment Revenue — reads on the core 3d table

Core 3d renders the Unity segment table in place of the core stub, with Grow rows: Grow Solutions revenue (total) | Sequential QoQ % | **Strategic Grow revenue** | Vector revenue (if disclosed) | Vector % of Grow | IronSource Ad Network revenue (if disclosed) | IronSource % of Grow — columns This Q | Prior-Year Q | YoY Δ%. Create rows per U4. U1 adds only the reads (last-print values in Reference Anchors).

**Reads:**
- Strategic Grow growing >30% YoY = Vector carrying the segment; the transition thesis intact (benchmark in Reference Anchors).
- Total Grow growing slower than Strategic Grow = expected during the wind-down; the gap quantifies the legacy drag — track it narrowing.
- Total Grow flat/declining sequentially = check whether IronSource decline exceeded Vector growth that quarter (seasonality per Definitions).
- **Post-IronSource sunset:** total Grow should begin to cleanly reflect Vector. Flag the first clean quarter with no IronSource distortion — the true run-rate growth baseline.

---

## U2. Unity Vector — AI Ad Platform

**The thesis-critical metric within Grow** — Unity's answer to AppLovin's AXON. Cadence, share, records, and the run-rate target are in Reference Anchors; each quarter track:

- **Growth cadence** — sequential QoQ revenue growth (does mid-teens resume after seasonal Q1?); Vector as % of Grow trending toward dominance; YoY cadence; progress toward the annual run-rate target.
- **Technology and product** — model iteration to targeting algorithms; new ad formats and creative optimization; advertiser conversion (qualified leads → active campaigns); SDK adoption and publisher-network scale.
- **Post-integration performance reads** (mechanics and timeline in U5): does sequential growth accelerate beyond the pre-integration trend? does advertiser ROAS improve?

**Reads:**
- Vector sequential growth sustaining mid-teens or accelerating = scaling on its own merits before runtime data.
- Decelerating to single digits (ex seasonal Q1) = flag — possible low-hanging-fruit exhaustion (the Morgan Stanley question on the Q4 call: "where are we in the process of harvesting the low-hanging fruit?").
- Runtime data showing measurable ROAS improvement = the most bullish signal — validates the flywheel that differentiates Unity from standalone networks.
- Integration delayed or underwhelming = convergence thesis weakens; Unity becomes more comparable to a standalone ad network (less differentiated vs APP).

---

## U3. IronSource & Supersonic Legacy Wind-Down

Track the declining legacy businesses that mask Vector; this section should shrink to a footnote once transitions complete (dates, trajectory, and status in Reference Anchors).

- **IronSource Ad Network** — sequential $ decline per quarter: accelerating, stable, or slowing toward zero; confirm only the direct network shut and the Exchange continues.
- **Supersonic** — status each quarter: pending sale, completed, retained, or written down; revenue contribution if disclosed.
- **Management framing** — Bromberg: "displacing commoditized lower-margin ad network revenue for deeply differentiated AI platform revenue" — a revenue-quality and margin-quality improvement; whether the mix shift is visible in cost of revenue is read in U7.

**Reads:** IronSource immaterial = legacy drag complete, model simplifies (U1). Supersonic sale completed = pure engine + ad-platform company (analogous to APP post-Tripledot, engine retained). Sale delayed or written down = minor negative (limited buyer interest or impairment). After both complete, reduce this section to a single comp-distortion note for historical YoY.

---

## U4. Create Solutions — Engine & Subscription Business — reads on the core 3d table

Core 3d carries the Create rows: Create revenue (reported) | Create ex-non-strategic | Non-strategic revenue ($) | Subscription revenue growth % (if disclosed). Comp rule per Definitions. U4 adds the drivers and reads (last-print values in Reference Anchors).

**Drivers to track:** **subscription growth** (the core recurring engine; management's double-digit framing); **Unity 6 adoption** (fastest in company history — download counts, free-to-paid conversion); **pricing** (Pro/Enterprise increases; Enterprise minimum-subscription requirements — do increases stick without churn?); **China** (WeChat interoperability, Tencent/Scopely partnerships — China as % of Create and growth durability); **Industry strategic revenue** (automotive, architecture, film, digital twins — the non-gaming diversification lead indicator); **new products** (Unity Studio, browser-based authoring extending the TAM beyond software developers, AI game-generation tools — largely pre-revenue).

**Reads:**
- Create ex-non-strategic growing double digits = recovery thesis intact; Unity 6 translating to revenue.
- Reported growth significantly below ex-non-strategic = non-strategic still declining; track the gap toward zero.
- China >30% YoY = diversification strong; decelerating sharply → regulatory, competitive, or macro.
- Pricing increases driving churn = yellow flag — developer sentiment post-runtime-fee controversy may still be fragile (U11 prompt); sticking + subscription accelerating = trust rebuilt, pricing power validates the engine's position.

---

## U5. Platform Convergence & New Revenue Rails

Unity's unique structural advantage — connecting the engine with the ad platform — and new monetization surfaces. This section owns the integration mechanics and the measurement framework; Vector performance reads live in U2.

**Runtime data integration (Create→Grow):** Unity is the only company owning both engine and ad platform, enabling ingestion of runtime behavioral data (session length, in-game behavior, device type, engagement patterns) into targeting. Track the Developer Data Framework opt-in rate and whether integration lands on the expected timeline (both in Reference Anchors). **Measurement framework post-integration:** (a) Vector sequential growth vs pre-integration trend, (b) advertiser ROAS commentary, (c) developer monetization commentary — the proof points that the flywheel exists.

**In-app purchase commerce (Unity IAP):** cross-platform tool letting developers manage global IAP catalogs from one dashboard (status in Reference Anchors). **This is NOT e-commerce advertising** — a developer-monetization tool that deepens Unity's view of player purchasing behavior, feeding Vector (data enrichment for Grow) and stickiness (Create). Track revenue contribution if disclosed.

**Audience Hub & programmatic brand advertising (nascent):** first-party gaming data combined with third-party sources to build curated audience segments for brand/programmatic advertisers (partners, beta results, leadership hire, geography in Reference Anchors). Monetizing gaming audiences for non-gaming brands — a TAM expansion from performance gaming ads to brand advertising in and around games; an optionality layer, not a near-term revenue driver.

**Reads:** integration on time + Vector acceleration = the strongest validation of convergence — the single most important catalyst. Integration delayed = without the flywheel Unity is another standalone network vs APP and Meta. IAP adoption meaningful = developer stickiness plus richer Vector data. Audience Hub generating measurable revenue = brand advertising becoming a real TAM expander; stalling = niche.

---

## U6. Margin & Path to GAAP Profitability — reads on core 3b / 3g

A trajectory-toward-profitability framework, directionally different from APP's "sustaining extraordinary margins." Core 3b carries revenue, Adj EBITDA and margin, GAAP net loss and margin, Adj EPS, GAAP EPS; core 3g carries FCF — add an **FCF ÷ Adj EBITDA conversion** row. No second table here.

**The GAAP-to-non-GAAP bridge (this section owns it) — track each quarter:** Adj EBITDA (positive, expanding) − **SBC** (largest item; U8) − **D&A / amortization** (large: IronSource acquisition intangibles) − **interest expense** (convertible notes; U9) ± **tax provision** = GAAP net income/(loss).

**IOMA (this section owns the calibration):** Adj EBITDA numerator, total-company figures (no segment-level Adj EBITDA disclosed). Unity's IOMA will look dramatically different from APP's: interpret it as a company moving from negative operating leverage (2024 reset) to positive (Vector scaling, 2025+) — rising from negative/low single digits toward 30%+ is a positive trajectory; 30–50% = strong leverage at this stage; **values above 60% likely reflect base-effect flattery from the portfolio reset** (comp rule per Definitions) — flag. Applies to trailing (3c) and forward (3e).

**Reads:**
- Adj EBITDA margin expanding on the guided trajectory (Reference Anchors) = cost discipline plus mix shift toward higher-margin Vector.
- Margin expanding but GAAP net loss widening = SBC or amortization outgrowing revenue — the GAAP path slipping (U8).
- GAAP net loss narrowing = the bridge closing; estimate quarters to GAAP breakeven at the current trajectory.
- FCF conversion >90% = healthy; declining = working-capital drag (publisher-payment timing) or capex step-up.

---

## U7. Cost Structure & Operational Efficiency

The 2024 restructuring (Reference Anchors) reset the cost base; the question is whether discipline holds while investing in Vector and AI.

**Buckets:** **cost of revenue** — publisher payouts, ad hosting/cloud, delivery; track as % of revenue — where Vector's margin superiority over IronSource should show as the mix shifts (the revenue-quality shift management emphasizes; framing in U3). **R&D** — engine, Vector AI/ML, GenAI tools; the largest opex line and primary leverage indicator. **S&M** — direct sales, developer relations, ad-platform performance marketing. **G&A** — should decline post-restructuring. **Restructuring charges** — whether fully behind, or incremental actions from the IronSource sunset / Supersonic divestiture.

**Reads:** total opex % of revenue declining = leverage intact. R&D % stable/declining = AXON-equivalent efficiency; rising = investment cycle (Vector, GenAI, engine) — acceptable with roadmap milestones. New restructuring charges → wind-down driven or deeper operational issues?

---

## U8. SBC & Dilution Watch — reads on core 3g

SBC is the **single largest item** between Adj EBITDA profitability and GAAP profitability — an order of magnitude more impactful than at APP (levels in Reference Anchors). Core 3g renders SBC, share count, and the forward share-count guide; for Unity add **SBC as % of revenue** and **Adjusted EPS** rows. No second table here.

**Normalization trajectory:** the path to GAAP profitability runs through continued SBC normalization as % of revenue (history in Reference Anchors); distinguish absolute SBC $ declining (true discipline) from merely being outgrown by revenue (leverage).

**Dilution dynamics (this section owns them):** Unity has **no active buyback** — share count is a one-way trajectory (up), unlike APP's aggressive capital return; at lower stock prices more shares are issued per dollar of comp; employee equity-plan issuance adds cash (stock-plan proceeds, U9) but increases dilution.

**Reads:** SBC below 20% of revenue = meaningful progress toward GAAP crossover; below 15% = approaching ad-tech peer norms; flat or rising = red flag — new grants, retention packages, or hiring. Diluted share count growing >3% YoY = dilution material. No buyback = expected at this stage (GAAP-unprofitable, cash conservation), but note the asymmetry vs APP.

---

## U9. Capital Structure — Convertible Notes & Liquidity — reads on core 3f

Net-cash — a structural positive — but GAAP-unprofitable, so cash trajectory matters more than at a profitable peer. Core 3f carries cash (incl. restricted), convertible notes, net cash; add an **interest expense (quarterly)** row. No second table here; balances in Reference Anchors.

**Convertible notes:** refinanced with extended maturities (Reference Anchors); conversion price vs stock price determines dilution — above conversion the notes become dilutive to share count, below they function as straight debt.

**Cash trajectory:** operating cash flow plus stock-plan proceeds drive the build; at current FCF run-rates Unity is self-funding with a substantial cushion.

**Wind-down cash effects:** Supersonic divestiture proceeds; restructuring/severance cash from the IronSource sunset; net cash impact of legacy actions (status per U3).

**Reads:** cash growing + FCF expanding = no liquidity concern. Cash declining despite positive FCF → note settlement, M&A, restructuring cash. Conversion going live = dilution risk from the notes. New capital raise = unexpected — a large M&A opportunity or FCF deterioration not visible in Adj EBITDA.

---

## U10. Guidance Annotations for Core 3e (no separate table)

Unity guides **next quarter only** — no FY quantitative guide, so the core FY table is n/a. Populate the 3e next-quarter table with:

| Row in 3e | Unity's form | Note |
|---|---|---|
| Total revenue | Absolute $ range | Headline |
| Adjusted EBITDA | Absolute $ range | Forward IOMA numerator |
| Grow segment direction | Qualitative: sequential cadence, Vector sequential %, IronSource headwind framing | Not a hard $ guide but directionally important; management has guided Vector sequential growth separately — capture any Vector-specific forward commentary |
| Create segment direction | Qualitative: YoY expectation, ex-non-strategic framing | Capture the specific framing (current version in Reference Anchors) |

Additional qualitative forward commentary to capture: Adj EBITDA margin expansion trajectory; Vector run-rate target timing; IronSource/Supersonic wind-down timeline and impact; runtime data integration timeline; non-strategic run-off $ and timing.

**Forward IOMA:** quarterly, Adj EBITDA numerator; comp rule per Definitions; calibration per U6 — prior-year quarters depressed by the reset inflate it, flag the base effect.

**Beat-and-raise pattern:** Unity has consistently beaten the high end of guidance through 2025 and into early 2026 (latest example in Reference Anchors) and has earned credibility for conservative guidance — flag if a quarter merely lands within the range, as the market may treat in-line as soft. With no FY guide, the "raise" is judged by whether the next-Q guide implies an improving or deteriorating annual run-rate.

---

## U11. U-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items that used to sit here and now have owners: Supersonic status → U3; new Strategic Grow / Vector disclosures → U1/Definitions; seasonality → Definitions; the APP e-commerce distinction → Context.

- **Engine competition** — Unreal Engine (Epic; market-share commentary, feature parity on next-gen platforms) and Godot (open source; gaining share among indies, partly a reaction to the runtime-fee controversy) — GDC survey trends (latest in Reference Anchors); **developer sentiment / trust recovery** post-2023 runtime-fee controversy (Unity 6 adoption is the quantitative proxy, U4).
- **Ad-side competition** — AppLovin/AXON (direct competitor in gaming UA; margin gap in Reference Anchors), Meta Audience Network (track whether management's dismissal of iOS pressure holds), Google AdMob (policy or feature changes affecting publisher relationships).
- **Regulatory, privacy, platform** — Apple ATT/SKAN evolution, Google Privacy Sandbox, app-store policy changes affecting mediation or developer monetization, EU DSA/DMA.
- **Leadership and governance** — CEO/CFO (names in Reference Anchors) execution credibility, board changes, founder departure follow-through.
- **M&A and strategic transactions** — new acquisitions/partnerships; IronSource goodwill impairment risk if the ad platform underperforms or legacy assets are written down.
- **Accounting and disclosure** — Adj EBITDA definition or add-back changes, segment-reporting changes, restated periods for IronSource/Supersonic presentation, **any new Vector-specific revenue disclosure (a significant transparency event)**.
- **Macro** — ad-spend cyclicality (Grow) and gaming-development investment cycles (Create).
- **Q&A disclosures and refusals** — recurring battlegrounds: Vector trajectory vs APP, IronSource wind-down impact, runtime-data timeline and impact, GAAP profitability timeline, developer trust, pricing strategy.

If none surface, write "no U-specific overlay items this quarter."

---

## U12. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a short close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Vector momentum & Grow transformation — mid-teens sequential (or better post-runtime-data); IronSource headwind fading on schedule; Strategic Grow accelerating; run-rate target on track; reported Grow cleanly reflecting Vector yet? | | | U1 / U2 / U3 / 3d |
| 2. Create stabilization & growth — subscription double digits; Unity 6 converting; China durable; pricing sticking; new products showing traction? | | | U4 / 3d |
| 3. Path to GAAP profitability — Adj EBITDA margin on trajectory; GAAP loss narrowing; SBC % declining; quarters to breakeven; FCF conversion holding? | | | U6 / U7 / U8 / 3b / 3g |
| 4. Runtime data & platform convergence — data in the model; measurable ROAS/targeting evidence; opt-in holding; IAP adding data; flywheel moving from conceptual to demonstrable? | | | U5 / U2 |
| 5. Competitive positioning — engine share vs Unreal/Godot; developer sentiment; Vector vs AXON given APP's margin and TAM advantages; Audience Hub differentiation? | | | U11 (3j) / U5 |

**Close (2–3 sentences):** flag only what must be flagged — any tonal shift on the competitive set (APP/AXON vs Vector in gaming UA, Meta on iOS, Godot's share, Unreal parity), and whether the seasonal context (Definitions) or the portfolio-reset comp distortion (Definitions) materially colors the read this quarter.
