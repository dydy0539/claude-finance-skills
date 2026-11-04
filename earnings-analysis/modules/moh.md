# Molina Healthcare (MOH) — Company-Specific Module

Read this module when analyzing Molina Healthcare earnings. It is **self-contained** — Molina is a pure-play government-sponsored managed-care organization (MCO), and the skill has no separate managed-care industry module, so all the generic MCO machinery (MLR/MCR, days in claims payable, reserve development, RBC) lives here.

The organizing principle: **every quarter is a referendum on management's FY2029 plan** — $25 of adjusted EPS in 2029 at a 2.5% pretax margin (Investor Day, May 8, 2026), with a $30 upside case at 3% and a high-teens downside if cost trend re-accelerates. The module (1) captures the quarter's operating reality with the metrics MCO analysts actually watch, and (2) re-underwrites the FY29 bridge against it — marking each swing variable R/A/G and re-rating the over/undershoot odds.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per MOH5"). For MOH the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Segment premium / membership / PMPM table and decomposition | **MOH1** (renders in the core 3d slot) | — |
| MCR by segment vs guide / prior year / FY29; seasonality caveat; MCR-move decomposition | **MOH2** | MOH14, MOH16 point here |
| Cost-trend components; the ~200 bps medical-management edge | **MOH3** | MOH5, MOH13 cite it |
| DCP, PPD, IBNR, Marketplace risk-adjustment noise; reserve-quality score | **MOH4** | — |
| Rate↔trend spread, +90 bps need, 2-year-lag mechanic, market underfunding | **MOH5** | MOH8, MOH16 cite the verdict |
| Membership attrition, acuity, OBBB direct vs indirect | **MOH6** | — |
| Embedded-earnings buckets and roll-forward | **MOH7** | MOH8, MOH9, MOH14 point here |
| FY29 bridge, swing-variable scorecard, scenario band, normalization caveat, conservatism verdict | **MOH8** | MOH16 renders the verdict row only |
| RFP pipeline, win rate, reprocurement risk, M&A | **MOH9** | — |
| OBBB, ACA subsidies, actuarial soundness, Medicare policy; timing collision | **MOH10** | — |
| RBC, debt-to-cap, parent cash, buyback posture and its signal events | **MOH11** | Dilution Notes point here |
| Risk corridors / peer read-across | **MOH12 / MOH13** | — |
| FY guidance rows (+ FY29 column), forward-IOMA caveat, beat-and-hold style | **core 3e**, per MOH14 | — |
| Catch-all / bottom line | **core 3j** with MOH15's prompts / **MOH16 replaces core Step 4** | — |
| Last-print actuals and dated events | the **Reference Anchors** block | never re-quoted inside sections |

Plan anchors "(ID-2026)" live once each in their owning tracker table; the block below holds only last-print actuals and dated events.

---

## Reference Anchors — last updated Q1 2026 print (May 2026) — re-verify every print

- **EPS history:** adj EPS peaked at $22.65 in 2024 (~14% CAGR to it); 2025 $11.03; FY26 guide reset to "at least $5".
- **FY26 guide:** consolidated MCR 92.6%, Medicaid MCR 92.9%; Medicaid rate update ~4%; G&A ratio 6.4%. Front-half-loaded (~2/3 of earnings in H1). Guide **held** after the Q1 beat pending two quarters of trend confirmation.
- **Q1-26 actuals:** MCR consolidated 91.1%, Medicaid 92.0%, Medicare 89.8%, Marketplace 84.0% (incl. ~450 bps of prior-year risk-adjustment items). Inpatient flattening; pharmacy leveling. FY26 same-store Medicaid attrition assumption raised from ~2% to ~6%, concentrated in California, Illinois, New York, Texas. A few off-cycle / retro rate grants cited.
- **Trend history:** blended ~3–4% pre-pandemic; 6.5% in 2024; 7.5% in 2025; cumulative medical cost +~20–21% over three years (the catch-up rates must fund). Acuity shift ~250 bps in 2025.
- **Segment mix:** Medicaid ~80%+ of premium across ~21 states; Medicare ~15% (MAPD exit end-2026, ~$1.0–1.2B revenue); Marketplace ~5% (membership roughly halved into 2026). Duals base ~$5B.
- **Capital (ID-2026 baseline):** RBC 311%; debt-to-cap ~48%; revolver $1.25B undrawn; sub-to-parent dividends ~$1.7B/yr.
- **Policy dates:** OBBB work requirements — states implement by Jan 1, 2027 (interim final rule mid-2026); provider-tax safe-harbor phasedown from Oct 1, 2027 (ratcheting toward 3.5%); ACA enhanced subsidies expired end-2025, not extended.
- **Leadership:** CEO Joe Zubretsky, CFO Mark Keim, COO Jim Woys. **Named RFPs:** Missouri, Indiana. **New-store adds:** Georgia, Florida CMS, Texas.

---

## MOH Context (assume zero prior knowledge)

Molina contracts with state and federal governments to manage care for low-income and dual-eligible populations. It is a **rate-taker**: states and CMS set premiums; Molina's job is to manage medical cost below that fixed premium. Three segments: **Medicaid** (the core franchise — low-income families, ABD/LTSS, high-acuity / behavioral); **Medicare** (the "rejuvenation" line — pivoting toward integrated D-SNP / duals, exiting standalone MAPD); **Marketplace** (ACA exchange — the "rationalization" / optionality line, deliberately shrunk while the post-subsidy risk pool is unstable).

**Thesis backdrop:** Molina compounded EPS to its 2024 peak, then a 2025 rate↔trend imbalance crushed margins and reset the 2026 guide (Reference Anchors). Management's pitch: the operating machine is intact and the "fuel line" — Medicaid rates catching up to elevated cost trend — will unclog, carrying EPS from the trough back to $25. So the market watches three things, each owned by one section: (1) consolidated and segment MCR vs guide (MOH2); (2) the Medicaid rate↔trend spread (MOH5); (3) adjusted EPS vs both the 2026 reset and the 2029 target (MOH8) — with reserve quality (MOH4) as the cross-check on whether any beat is real, and the self-help legs (MOH7 embedded earnings, MOH8 G&A, MOH9 wins, MOH11 buybacks) as the execution scorecard.

---

## MOH1. Premium Revenue, Membership & PMPM by Segment (renders in the core 3d slot)

Build the segment table first — MCR, trend, and embedded earnings hang off it. This decomposition is richer than the core 3d stub and renders in its place.

| Segment | Premium Rev (Qtr) | YoY % | Members (EOP) | YoY % | PMPM | YoY % |
|---|---|---|---|---|---|---|
| Medicaid | | | | | | |
| Medicare (duals + MAPD run-off) | | | | | | |
| Marketplace | | | | | | |
| **Consolidated** | | | | | | |

**Reads:**
- **PMPM is the cleaner growth read** than premium dollars because membership is *falling* (redetermination + OBBB attrition) while rates *rise* — rising PMPM on falling membership is the expected shape; isolate it.
- **Medicaid** is the engine — plan target **12–14% organic growth** (ID-2026) net of attrition, from rate (4–5%), embedded backlog (~6%), and RFP wins. Decompose reported growth into rate vs membership vs new-contract inception.
- **Medicare** optics are distorted by the MAPD exit — strip it to see the **duals** growth rate (target 10–14%).
- **Marketplace** premium should be *shrinking by design* — a YoY decline is a feature, not a miss, until management signals re-entry.

---

## MOH2. Medical Care Ratio (MCR) by Segment — the heart of the quarter

MCR (= medical costs ÷ premium revenue) is the single most important number; a 100 bps Medicaid MCR miss swamps every other line. Present consolidated **and** each segment vs the FY guide (Reference Anchors), the prior year, and the FY29 target.

| MCR | This Qtr | FY Guide | Prior-Yr Qtr | Δ vs Guide (bps) | FY29 Target (ID-2026) |
|---|---|---|---|---|---|
| Consolidated | | | | | **91.5%** (range 91–92) |
| Medicaid | | | | | **92.0%** |
| Medicare | | | | | ~90.5% |
| Marketplace | | | | | mid-single-digit *margin* |

**Reads (this section owns the seasonality caveat and the MCR-move decomposition):**
- **Medicaid MCR vs the FY26 → FY29 path is the whole ballgame** — the FY29 target needs only **~90 bps** of improvement over three years. Tracking *better* than the seasonal path → green for FY29; drifting above guide → the spread is not closing (MOH5).
- **Seasonality:** FY26 is front-half-loaded, so a low-90s consolidated MCR early in the year is *expected* to rise into H2 — never extrapolate Q1/Q2 MCR to the full year without this caveat.
- **Decompose any MCR move into rate vs trend vs mix vs prior-period development** — an MCR that looks fine only because of favorable PPD (MOH4) is lower-quality than one driven by current-period rate↔trend.
- A "good vs the print but guide unchanged" quarter is the house style, not a red flag (MOH14).

---

## MOH3. Medical Cost Trend Decomposition

Management splits trend into **core** (the sustaining run-rate) and **acuity** (the redetermination mix shift). The plan assumes **core Medicaid trend stays elevated at ~5%** and does *not* revert to the 3–3.5% historical norm — the conservatism is on the cost side; the risk is trend going *higher*.

| Trend component | This Qtr read | Plan assumption (ID-2026) | Direction |
|---|---|---|---|
| Core Medicaid trend | | ~5% (vs. 3–3.5% historical) | |
| Acuity mix shift | | largely diminished | |
| Inpatient / facility | | flattening | |
| Pharmacy incl. **GLP-1 / high-cost drugs** | | leveling; structural pressure | |
| Behavioral (SUD + SMI) | | running hot (BH cohort ~16%/yr) | |
| Provider up-coding (Level 4–5 visit mix) | | emerging watch item | |

**Reads:**
- **The acuity-shift fade is a key support** — the bolus of low-acuity members has already left (Molina's low-acuity mix is at its lowest ever), so further membership loss should cost volume but **not** much additional margin. Verify management reaffirms this each quarter; a *re-acceleration* of acuity is a serious negative.
- **GLP-1s, behavioral, and up-coding** are the three things most likely to push core trend above 5% — any inflecting is an early warning for the FY29 margin bridge.
- **Net vs gross trend (owned here):** Molina claims ~**200 bps** of structural medical-management outperformance vs peers (and ~400 bps better total margin) — the source of its margin premium. Watch for any commentary that this edge is narrowing.

---

## MOH4. Reserve Quality & MCR Integrity (DCP · Prior-Period Development · IBNR)

The quality-of-earnings firewall: is an EPS/MCR beat **real** or **borrowed from reserves**? Pull from the balance sheet, the MCR roll-forward, and the 10-Q claims-payable footnote.

| Metric | This Qtr | Prior-Yr Qtr | Read |
|---|---|---|---|
| Days in Claims Payable (DCP) | | | |
| Medical claims & benefits payable ($) | | | |
| Prior-period development (favorable / (adverse)) | | | |
| IBNR as % of reserves (if disclosed) | | | |

**Reads:**
- **DCP** is the reserve-conservatism gauge: **falling DCP** that flatters the current MCR = reserves released, not earned (yellow flag); **stable-to-rising DCP** with a good MCR = high quality. Normalize for pharmacy-rebate timing, capitation mix, and new-contract ramp (e.g. Florida CMS).
- **PPD:** favorable PPD boosts current MCR optics; adverse PPD says prior reserves were light. In a rate↔trend inflection (exactly Molina's 2025–26 setup) reserve estimation is hardest and swings largest — weight heavily. A beat that is mostly favorable PPD does **not** de-risk the FY29 bridge.
- **Marketplace risk-adjustment accruals** are the most volatile reserve line (Q1-26 example in Reference Anchors) — treat large true-ups as below-the-line noise, not run-rate.
- Score reserve quality **conservative / neutral / stretched**; MOH16 carries it as the trust modifier on headline EPS.

---

## MOH5. Rate ↔ Trend Spread Tracker (the FY29 swing variable)

The variable **not in Molina's control**, driving the largest single slice of the FY29 bridge (MOH8a). Track it explicitly every quarter.

| Item | This Qtr | Plan need (ID-2026) |
|---|---|---|
| Medicaid weighted rate update (%) | | **4–5%/yr** |
| Off-cycle / retroactive rate actions ($ or bps) | | episodic — a positive when they occur |
| Core medical cost trend (%) | | ~5% (MOH3) |
| **Rate − trend spread (bps, this period)** | | **≈ +90 bps cumulative over 3 yrs** |
| Cumulative spread captured vs. plan | | ~30 bps/yr ratably — won't be ratable; track the actual |

**The mechanic that makes management optimistic on timing (owned here):** Medicaid rates are set on a ~2-year-lagged, fully-developed cost baseline. FY26 rates were built on 2024 data (which straddled lower-trend 2023); FY27 rates will be built on the 2025 high-inflection baseline — so the catch-up should mechanically strengthen in 2027. The market is underfunded by ~**300 bps** (actuarial target ~1.5% pretax vs a market running ~1.5% pretax *loss*); Molina needs only 90 bps because it already runs the MOH3 edge over the market.

**Reads:**
- **+90 bps cumulative by 2029 = base case. More, faster = $30. Less = high-teens.** This tracker is the best leading indicator of where in the MOH8c band the stock is heading.
- Watch for **actuarial-soundness** language from states, off-cycle / retro grants, and any state explicitly funding **forward** 5% trend into rates (vs only catching up the historical baseline) — states *funding forward trend* is the bullish tell; states *dragging their feet* the bearish one.
- The rate environment collides with OBBB state-budget pressure in 2027–2029 — the timing-collision read is MOH10's.

---

## MOH6. Membership & Acuity Bridge (redetermination / OBBB attrition)

| Item | This Qtr | Plan assumption (ID-2026) |
|---|---|---|
| Medicaid membership Δ (same-store) | | **−2% to −3%/yr** |
| New-store / contract-inception adds | | named adds in Reference Anchors |
| Acuity / low-acuity user mix | | stable at lowest-ever |
| Redetermination + OBBB attrition driver | | work requirements, semiannual re-verify, program integrity |

**Reads:**
- **The Q1-26 yellow flag to carry forward:** the FY26 same-store attrition assumption was raised to roughly double the plan band (Reference Anchors) — one-time reset or worsening trajectory? It is the clearest early sign that OBBB attrition could run hotter than the plan assumes.
- **Acuity is what matters, not headcount.** Losing low-acuity members with a **benign** shift is in-plan; an **adverse** shift (healthy leave, sick stay) breaks the Medicaid MCR math — demand the acuity read alongside the membership number.
- Distinguish **direct** OBBB impacts (work requirements, reverification) from **indirect** ones (provider / MCO-tax-driven state budget cuts → benefit or rate pressure) — calendar per MOH10.

---

## MOH7. Embedded Earnings Roll-Forward

"Embedded earnings" = backlogged revenue already won / contracted whose earnings have not yet hit the P&L. Management rebased the total to **~$9/share** at the new 2.5% target margin (down from a higher figure at the old 4.5–5% margins). Roll it forward each quarter.

| Bucket | EPS (ID-2026) | What's in it | Harvest timing | This Qtr status |
|---|---|---|---|---|
| Current revenue, earnings not yet there | ~$2.75 | Duals wins (breakeven), ConnectiCare Marketplace (breakeven), **Florida CMS −$1.50 drag** | as contracts season to target margin | |
| Future revenue (~$6B) not yet in P&L | ~$4.25 | Florida CMS, Georgia, Texas; **net of MAPD −$1.2B exit** | 2027–2029 as revenue incepts | |
| G&A leverage on ~14% growth | ~$2.00 | fixed-cost leverage | 2027 | |
| **Total embedded earnings** | **~$9.00** | | **~$4.50 "known to harvest" in 2027** | |

**Reads:**
- The **~$4.50 is the most bankable part of the FY29 bridge** — mechanical: the Florida CMS implementation drag (−$1.50) reverses, the MAPD loss (−$1.00/share) exits with the product, and ~$2.00 of G&A leverage drops out of growth. Track each leg: Florida CMS to **breakeven in full-year 1, target margin in year 2**; MAPD fully exited end-2026.
- **Florida CMS ("Florida Kids")** is a ~$6B single-contract concentration — model its margin ramp explicitly; any implementation slippage is a direct hit to the 2027 step-up, and it is the template management sells on the rest of the pipeline (MOH9).
- Embedded earnings *shrinking* without revenue inception (contract loss, target-margin markdown) = negative re-rate of the bridge; *growing* (new wins, M&A) = upside not yet in estimates.

---

## MOH8. FY2029 Long-Term Target Tracker — the centerpiece

Score the quarter against the 3-year plan. **This section is the reason the module exists** and the only place the FY29 verdict and conservatism read are written.

### MOH8a. The $5 → $25 EPS bridge — what to check each quarter

| Bridge bucket | EPS | % of $20 build | In whose control? | Quarterly check | Evidence lives in |
|---|---|---|---|---|---|
| Operating discipline ($5 G&A leverage + $1 buyback) | ~$6.00 | ~30% | **Molina** | G&A ratio tracking 6.4% → <6% (50 bps = $5)? buyback at least maintenance? | 3b / MOH11 |
| Future revenue growth (embedded + RFP wins + M&A) | ~$6.75 | ~34% | **Mostly Molina** (½ "in the bank") | embedded harvesting? wins landing? | MOH7 / MOH9 |
| Rate-driven margin recovery | ~$7.25 | ~36% | **States / actuaries** | spread closing toward +90 bps? | MOH5 |
| **Total** | **+$20** | 100% | ~64% self-help / ~36% exogenous | | |

> **Normalization caveat (keep stating):** the $5 base is artificially depressed by ~$2.50+ of transitional drags (MOH7), so normalized 2026 power is ~$9–10 and the "real" climb is ~35% CAGR, not the headline ~70%. The target is more achievable than "$5 → $25" makes it look — *and* the headline framing is somewhat promotional. Hold both ideas.

### MOH8b. Swing-variable scorecard (mark each R / A / G every quarter)

Base-case assumptions live in the owning sections (Evidence column); this table carries only the triggers.

| Variable | Overshoot trigger (→$30) | Undershoot trigger (→high-teens) | Evidence lives in | This Qtr R/A/G |
|---|---|---|---|---|
| Medicaid rate↔trend spread | trend ≤4%, rates fund forward → full 300 bps in sight | states slow-walk; spread flat / negative | MOH5 | |
| Core cost trend | moderates to 3.5–4% | re-accelerates >5% (GLP-1 / BH / up-coding) | MOH3 | |
| OBBB membership / acuity | attrition mild, acuity benign | attrition >3%/yr and/or adverse acuity | MOH6 | |
| Embedded earnings harvest | additional wins convert early | Florida CMS slips; MAPD drag lingers | MOH7 | |
| RFP win rate | reverts toward 80% | net reprocurement losses in the retained book | MOH9 | |
| M&A | >$4B at accretive multiples | capital can't be deployed / overpays | MOH9 | |
| G&A leverage (6.4% → <6%) | AI adds 100–150 bps (explicitly excluded from plan) | fixed costs creep with growth | 3b / MOH8a | |
| Capital / buyback ("maintenance") | buybacks above maintenance | parent cash / RBC constrains deployment | MOH11 | |
| Marketplace ($0 growth, optionality) | risk pool stabilizes → re-entry | even the small book bleeds | MOH1 | |

### MOH8c. Scenario band

| Scenario | FY29 Adj EPS | Pretax margin | Path |
|---|---|---|---|
| **Undershoot** | high-teens / low-$20s | <2.5% | the MOH8b undershoot triggers — led by rates lagging under OBBB budget stress |
| **Base** | **$25** | 2.5% | +90 bps Medicaid MCR + 50 bps G&A; the MOH8b base-case column holds |
| **Overshoot** | **$30+** | 3.0% | the MOH8b overshoot triggers — led by trend moderating so rates catch up faster / fuller |

**The conservatism verdict (owned here; rendered as one row in MOH16):** after filling MOH8b, state which scenario the quarter pushed toward and **why**. The center of gravity is the rate↔trend row — green means $25 looks conservative and $30 is live; red means execution elsewhere cannot fully rescue the number. Standing view to update: **$25 is conservatively *constructed* on what Molina controls (~64% self-help; win rate 33% vs 80%; target margin 2.5% vs 4.5–5% historical; AI excluded), but it is *not* lowball on the ~36% that rides on Medicaid rate normalization — whose timing collides with OBBB state-budget stress (MOH10). The asymmetry is real: $30 if trend behaves, sub-$20 if it doesn't.**

---

## MOH9. RFP / Contract Pipeline & M&A Tracker

Half of the FY29 revenue build ($42B → $64B, 15% CAGR) is "in the bank" (backlog + rates); the other half needs wins and deals.

| Lever | Plan (ID-2026) | This Qtr update |
|---|---|---|
| Retained / re-procured revenue | ~$14B existing up for rebid; ~90% historical retention | |
| New RFP wins | **$6B** modeled = **33% win rate** on ~$18B addressable (of ~$90B gross pipeline) vs **80% historical** | |
| Duals market-share gain | +1 pt (6% → 7%) of a 10–16% opportunity ≈ $1B | |
| M&A | **$4B** revenue (vs ~$10B done historically) at ~book value–20% of revenue | |

**Reads:**
- **Win rate is the most conservative assumption in the whole plan.** Wins *above* plan are direct FY29 upside; the bigger risk is **reprocurement losses in the retained $14B book** — a lost incumbent contract removes "in the bank" revenue the bridge assumes is safe. Track named RFPs (Reference Anchors) win / loss and implementation timing.
- **M&A:** many *distressed* (not *broken*) Medicaid assets are on the market post-margin-compression; valuations have reset toward book. Watch deal pace, multiple paid, and whether targets carry long-dated revenue streams — M&A converts into embedded earnings (MOH7), then into run-rate.

---

## MOH10. Regulatory & Policy Environment

Molina's revenue base and FY29 path are exposed to a uniquely dense policy calendar (dates in Reference Anchors). Track each item's status every quarter.

- **One Big Beautiful Bill (OBBB / "OB3"):** the central overhang — work requirements, semiannual reverification, and program integrity drive the attrition (MOH6); the provider-tax safe-harbor phasedown and MCO-tax limits squeeze **state budgets in 2027–2029**, exactly when Molina needs states to fund rate catch-up. Management's named "big watch-out": how states react when the FMAP / indirect-tax hit lands.
- **ACA enhanced premium subsidies:** expired and not extended — the reason Marketplace was halved; any re-extension re-opens Marketplace as a growth line (MOH8b Marketplace row).
- **Actuarial soundness / rate adequacy:** the legal backbone of the rate-recovery thesis (MOH5); the "practical reality" argument is that too many plans (for- and non-profit) are losing money for states to keep underfunding. Track CMS rule-making and state rate filings.
- **Medicare:** V28 risk-adjustment phase-in, Stars trajectory (duals ramp depends on it), D-SNP integration rules favoring integrated Medicaid+Medicare players.

**Read (this section owns the timing collision):** the bear case is fundamentally a **timing collision** — the deepest OBBB Medicaid financing pressure lands in 2027–2029, the same window the rate catch-up is supposed to arrive. Weight any datapoint that speaks to *which force wins* in a given state.

---

## MOH11. Parent Capital, RBC & Capital Deployment

The FY29 plan is only credible if the parent can fund organic growth + M&A + buybacks (baselines in Reference Anchors).

| Item | Plan (ID-2026) | This Qtr |
|---|---|---|
| RBC ratio | policy ≥300% (state min 200%) | |
| Debt-to-cap | target mid-40s | |
| Subsidiary → parent dividends | ≈ prior-year sub net income | |
| 3-yr sources / uses | ~$3B need: ~$1.5B organic + $0.8–1.2B M&A + ~$0.5B buyback; funded ~$1.7B internal + ~$1.3B borrow | |
| ROE pecking order | organic ~60%, accretive M&A ~25%, then buyback | |

**Reads (this section owns the buyback-posture read):**
- **The binding constraint is parent cash, not consolidated net income.** Subsidiary earnings must clear state-regulated dividend approval — a one-period lag; subs earning well while dividends-to-parent lag is a *timing* cash constraint worth noting.
- Management holds RBC at ~300% and won't lever the regulated subs, so buyback / M&A firepower is genuinely finite; the buyback is explicitly **"maintenance"** (keep share count from rising), not a thesis driver.
- **Drawing the revolver, pushing debt-to-cap toward 50%, or cutting the buyback** = the internal capital engine is tighter than planned (capital-strain tell); **raising the buyback above maintenance** = an FY29 overshoot tell.

---

## MOH12. Risk-Corridor Proximity

Medicaid risk corridors (still in place from the pandemic era) share gains / losses with states beyond set MCR attachment points — an idiosyncratic MOH watch item analysts ask about.

**Reads:**
- **Where are MCRs vs corridor attachment points?** Molina used to run ~89% MLR and is now ~92% — currently far from the floors that would force pay-ins, with "plenty of room" (in a corridor in only a couple of places).
- **As rates recover and MCRs improve, Molina moves back *toward* the corridors** — double-edged: intra-year downside protection if trend spikes, but a cap on upside where Molina outperforms, so a too-fast margin recovery can be partially clawed back. Factor this into how much of an MCR beat flows to EPS.
- Flag any new state corridor reinstatement, attachment-point change, or "paying into" corridors commentary (which paradoxically signals outperformance vs the market).

---

## MOH13. Peer / Industry Read-Across

Molina's rate thesis is a **market** thesis — rates are set on the market average, so peer results are leading indicators.

- **Centene (CNC)** — closest Medicaid / Marketplace comp; its MLR ("HBR"), Medicaid rate commentary, and Marketplace risk-adjustment marks read across directly.
- **Elevance (ELV) / UnitedHealth (UNH, incl. Optum) / CVS (Aetna)** — diversified, but their Medicaid MLR trend and rate-adequacy commentary corroborate or contradict Molina's market-underfunding claim (MOH5).
- **Read-across logic:** peers reporting *worsening* Medicaid losses **strengthens** the rate-catch-up case (states must fund soundness) and creates share-gain optionality as weak players exit; peers recovering faster than Molina = question the MOH3 edge.
- Calendar: read whichever MCOs reported **before** Molina in the cycle and adjudicate their rate / trend claims against Molina's print.

---

## MOH14. MOH Guidance Annotations for Core 3e (no separate table)

- **Molina is a full-year guider** — no quarterly revenue / EPS guide, so the core 3e next-quarter table will be largely empty. Focus on the **FY** table and add a parallel **FY29-target** column so each quarter is also marked against the plan (the MOH twist on 3e).
- **Standard FY rows:** adjusted EPS (vs the ≥$5 FY26 / $25 FY29 anchors), consolidated and segment MCR (MOH2), adjusted G&A ratio (MOH8a), premium revenue by segment, effective tax rate, embedded earnings (MOH7). Don't annualize an early-quarter run-rate (seasonality per MOH2).
- **Beat-and-hold is the house style (owned here).** A maintained guide after a beat is **not** a yellow flag here (Q1-26 precedent in Reference Anchors); an *un-raised* guide late in the year after repeated beats would be. A **guide raise** is the high-signal event — flag prominently.
- **Forward-IOMA caveat:** Molina's EPS recovery is **pretax-margin-driven (rate↔trend), not revenue-operating-leverage-driven**, so standard forward IOMA reads very high / noisy — interpret with that caveat and lean on the MCR walk (MOH2) and the FY29 bridge (MOH8) as the real forward read.

---

## MOH15. MOH-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Former overlay items with owners: state rate actions → MOH5 (off-cycle / retro row); Florida CMS milestones → MOH7; AI cost-reduction claims → MOH8b (G&A row); risk-adjustment true-ups → MOH4.

- **Goodwill / intangible impairments** — e.g. MAPD-related charges tied to the Medicare exit; separate GAAP noise from adjusted run-rate (core 3b).
- **Premium deficiency reserves (PDR)** — accounting items that distort a segment's MCR; flag as below-the-line.
- **Litigation / DOJ / state audits** — managed-care-specific exposure (claims practices, risk adjustment, provider disputes).
- **Leadership** — any transition among the named executives (Reference Anchors) is thesis-relevant given the "proven team" pitch; watch the M&A head and segment leaders too.

If none surface, write "no MOH-specific overlay items this quarter."

---

## MOH16. MOH-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration: each row carries an R/A/G verdict, one line of evidence, and the section where the evidence lives.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Rate↔trend spread — tracking to +90 bps? | | | MOH5 |
| 2. MCR vs the seasonal path to the FY26 guide and FY29 target | | | MOH2 |
| 3. Earnings quality — current-period, or PPD / DCP-flattered? (reserve score) | | | MOH4 |
| 4. Self-help — embedded harvest, G&A ratio, wins | | | MOH7 / MOH9 / 3b |
| 5. Membership / acuity — in the plan band, or the Q1-26 drift worsening? | | | MOH6 |
| 6. Capital — parent cash / RBC / debt-to-cap funding the plan without strain? | | | MOH11 |
| 7. Policy — any change to the timing collision or ACA backdrop? | | | MOH10 |
| **FY29 verdict** — scenario pushed toward and the conservatism read | | | MOH8c |

**Close (2–3 sentences):** the single datapoint that most moved the FY29 odds, any 3j item material enough to shift the read, and any change to consensus model drivers (Medicaid MCR, rate / trend assumptions, membership, embedded-earnings harvest schedule, FY29 EPS) implied by the results.

---

## MOH Dilution & Share-Count Notes

Calibration for core 3g when analyzing Molina.

- **Buyback is "maintenance," not a thesis driver** (posture, ~$0.5B over three years, and constraints per MOH11) — enough to keep share count from *rising*, not to shrink it; it is the residual after organic growth and accretive M&A.
- **Practical 3g instruction:** trailing diluted share count should be roughly **flat** YoY; FY-end share count is not separately guided — back into it from EPS and net-income guidance and mark it derived. The signal events (overshoot tell / capital-strain tell) are MOH11's reads.

---

## Source-Attribution Discipline

Across every table in this module:

- **Driver — Press Release:** pull only from the official earnings release, supplemental tables, and the investor-day materials (for plan anchors). Quote management's stated reason, paraphrased to 5–10 words.
- **Driver — Earnings Call:** pull only from prepared remarks and Q&A. Same length discipline.
- If a source does not state a driver: write **"not disclosed."** Do not guess, and do not pull a rate / trend number from a prior quarter and present it as current.
- Keep the **IBNR / PPD / DCP** reserve reads sourced to the 10-Q / press-release tables, not inferred.
- Distinguish **adjusted** from **GAAP** EPS explicitly every quarter — Molina's GAAP line is periodically distorted by impairments (e.g. MAPD) and risk-adjustment true-ups.
