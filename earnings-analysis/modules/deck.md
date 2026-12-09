# Deckers Brands (DECK) — Company-Specific Module

Read this module when analyzing Deckers Brands (Deckers Outdoor Corporation) earnings. It extends the core earnings-analysis skill around Yi's three stated priorities: (1) **HOKA and UGG brand growth**; (2) **HOKA and UGG operating income growth** — segment income from operations, brand by brand; (3) **the health of the Other brands** (today, mostly Teva).

**The organizing principle — grade each brand on its own P&L, and strip tariff refunds first.** Deckers reports three brand segments, each with its own net sales, gross profit, expense lines and income from operations. The consolidated margin blends a higher-growth brand that is spending ahead of sales (HOKA) with a seasonal cash engine (UGG) and a shrinking tail (Other brands), under a large block of unallocated cost. From Q2 FY27 the reported margins also carry IEEPA tariff refunds, which sit inside cost of sales and inflate gross margin, operating income and EPS. No margin, operating-income or guidance change is graded until the refund is removed (rule in the Definitions table). Every driver management cites is treated as a hypothesis and tested in DECK7 (the claim-check skill's method) before it is allowed to explain anything.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per DECK4"). For DECK:

| Topic | Owner | Everyone else |
|---|---|---|
| Fiscal calendar, segments, segment income, unallocated expenses, tariff-refund rule, DTC comparable, seasonality, guidance cadence, document set | **Definitions table** | cite the rule, never restate it |
| Brand scoreboard: net sales, gross margin, segment income, margin, segment IOMA, share of segment income | **DECK1** (renders in the core 3d slot) | DECK10 scores it |
| HOKA growth quality: channel × region, sell-in vs sell-through, price bands, franchise ledger, distribution | **DECK2** | — |
| UGG growth quality: seasonal sell-in → sell-through test, franchise breadth, scarcity, year-round | **DECK3** | — |
| Brand operating income bridge, marketing productivity, unallocated expenses, segment-to-consolidated bridge | **DECK4** (extra rows in core 3b) | DECK8 uses it for guidance |
| Other brands / Teva health ladder | **DECK5** | — |
| Inventory, tariff and refund ledger, freight, logistics disruption | **DECK6** (extra rows in core 3f) | DECK4 cites the refund amounts |
| Peer and channel-partner intake, claim ledger, relative spreads | **DECK7** | every section cites DECK7 verdicts; none re-argues them |
| Guidance path, refund-stripped guide, implied remaining-quarter math, multi-year framework tracker, buyback contribution to EPS | **DECK8** (annotates core 3e / 3g) | — |
| Catch-all / bottom line | **core 3j** with DECK9's prompts / **DECK10 replaces core Step 4** | — |
| IOMA and ROIC conventions, extra trend charts, valuation hook, durable named franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Reference Anchors — last updated Q2 FY2027 (quarter to Sep 30, 2026; reported Oct 22, 2026) and FY2026 (year to Mar 31, 2026; reported May 21, 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Source tags: **[PR]** press release; **[10-Q]** / **[10-K]**; **[Call]** earnings call — captured from a third-party transcript rendering, **RE-VERIFY against the primary transcript**; **[derived]** computed here from tagged inputs. All anchors were seeded from web copies of the documents, not from files in the company folder — re-verify on the first full run.

**Brand P&L — Q2 FY27 vs Q2 FY26** [10-Q Note 12; ratios derived]. Reported basis — **includes the tariff refund** (see below):

| | HOKA | UGG | Other brands | Unallocated | Consolidated |
|---|---|---|---|---|---|
| Net sales ($M) | 677.2 (634.1) | 786.4 (759.6) | 17.0 (37.2) | — | 1,480.6 (1,430.8) |
| Net sales growth | +6.8% | +3.5% | −54.3% | — | +3.5% (+2.8% cc) |
| Gross margin | 59.9% (57.5%) | 61.2% (55.5%) | 51.8% (47.2%) | — | 60.5% (56.2%) |
| Advertising, marketing & promotion ($M) | 90.9 (71.6) | 57.4 (55.7) | 3.8 (4.9) | — | — |
| … as % of net sales | 13.4% (11.3%) | 7.3% (7.3%) | 22.2% (13.2%) | — | — |
| Segment SG&A as % of net sales | 24.9% (22.6%) | 19.7% (19.7%) | 58.8% (39.9%) | — | — |
| Income from operations ($M) | 236.6 (221.3) | 325.8 (272.3) | −1.2 (2.7) | −171.7 (−169.8) | 389.5 (326.5) |
| Growth | +6.9% | +19.6% | n/m | +1.1% | +19.3% |
| Operating margin | 34.9% (34.9%) | 41.4% (35.8%) | −7.0% (7.3%) | 11.6% of sales (11.9%) | 26.3% (22.8%) |
| Segment IOMA | 35% | ≈200% (refund-distorted) | n/m | — | 127% reported / 34% ex-refund |

**Brand P&L — earlier quarters** [10-Q; Q1 FY27 = six months minus Q2, derived]:

| | HOKA sales growth | HOKA income ($M) / growth / margin (PY) | UGG sales growth | UGG income ($M) / growth / margin (PY) | Other sales / income ($M) |
|---|---|---|---|---|---|
| Q1 FY27 | +7.7% | 255.5 / +0.8% / 36.3% (38.8%) | +4.9% | 54.0 / +0.1% / 19.4% (20.4%) | 37.9 (−18.1%) / 6.5 |
| H1 FY27 | +7.3% | 492.0 / +3.6% / 35.6% (36.9%) | +3.9% | 379.8 / +16.4% / 35.7% (31.8%) | 54.9 (−34.2%) / 5.4 |

Q1 FY27 was refund-free, and both brands grew income more slowly than sales (HOKA segment IOMA ≈4%, UGG ≈0%; HOKA gross margin 57.2% vs 57.7%). Total segment income Q2 FY27 $561.1M (+13.1%); **≈$515M (+3.8%) ex-refund** [derived]. Unallocated Q1 FY27 $160.7M (+7.2%). FY26 full-year brand segment income — **not captured; take from 10-K Note 13 on the first run.**

**Channel and region** [10-Q MD&A unless tagged]: Q2 FY27 HOKA wholesale $443.7M (+8.5%), DTC $233.5M (+3.7%; Q1 +17.3% derived); UGG wholesale $640.8M (+6.7%), DTC $145.6M (−8.4%; Q1 +5.7% derived). Consolidated wholesale +5.5%, DTC −1.8%, DTC comparable −6.4% (Q1 +6.8%; Q4 FY26 +8.2%; FY26 +4.6%) [PR]. Domestic $835.8M (−0.4%), international $644.7M (+9.0%; 43.5% of sales). FY26: domestic +0.2%, international +26.8% (41.7% of sales) [PR]. Units sold −0.9% to 22.5M in Q2 FY27, so revenue per unit ≈ +4.4% [10-Q; derived].

**FY2026** [PR]: net sales $5.472B (+9.8%; +9.0% cc); HOKA $2.587B (+15.9%); UGG $2.739B (+8.2%); Other $146.2M (−33.9%); gross margin 57.7% (57.9%); SG&A $1.895B (34.6% of sales, derived); operating income $1.263B (23.1%, derived); diluted EPS $7.02 (+11%); diluted shares 145.8M (152.7M); buybacks $1.075B. Q4 FY26: HOKA $671.2M (+14.5%), UGG $408.6M (+9.2%). Derived prior-year bases: Q3 FY26 net sales ≈$1.958B, HOKA ≈$628.6M, UGG ≈$1,305.7M; Q3 FY26 diluted EPS ≈$3.31 (approximate — quarters do not sum exactly; RE-VERIFY).

**IEEPA tariff refunds** [10-Q Note 7 / PR / Call]: ≈$119M gross IEEPA tariffs paid; ≈$106M of claims submitted, ≈$13M under evaluation; no receivable booked for unreceived amounts. **Q2 FY27: $46.0M net refunds recorded as a reduction of cost of sales** (net of cost-sharing with manufacturers) plus $3.0M interest in other income — ≈310 bps of gross and operating margin, ≈$0.28 of EPS. Through Oct 8, 2026: $87.9M refunds + $4.7M interest cumulative, the balance landing in Q3 (≈$0.24 of Q3 EPS [Call]). FY27 effect in the guide: ≈150 bps of gross and operating margin, ≈$0.52 of EPS; the guide assumes no further collections. Q2 FY27 ex-refund [Call / derived]: gross margin ≈57.4% (+120 bps, split evenly between full-price selling and mix [Call]); operating margin 23.2% (22.8%); EPS $2.03 (+11.5%). **Segment cost of sales sums to consolidated cost of sales, so the refund sits inside the brand segments; the split by brand is not disclosed in what was read — RE-VERIFY.** UGG's gross margin rose 567 bps and HOKA's 233 bps against a 310 bps consolidated refund effect, so the split is not obviously pro rata.

**FY2027 guidance path** [PR]:

| Line | May 21 | Jul 23 | Oct 22 | Oct 22 ex-refund [derived unless tagged] |
|---|---|---|---|---|
| Net sales | $5.86–5.91B | unchanged | $5.700–5.725B (+4.2% to +4.6%) | same |
| HOKA | low-double-digit % | unchanged | high-single-digit % | same |
| UGG | mid-single-digit % | unchanged | low-single-digit % | same |
| Gross margin | ≈56.5% | slightly better than 56.5% | ≈58.5% | ≈57% [Call] |
| SG&A % of sales | ≈35% | ≈35% | ≈35.5% | same |
| Operating margin | ≈21.5% | slightly better than 21.5% | ≈23% | slightly better than 21.5% [Call] |
| Diluted EPS | $7.30–7.45 | $7.35–7.50 | $7.80–7.95 | $7.28–7.43 |
| Buybacks | ≈80% of FY27 FCF | same | $1.0B | — |

Oct 22 arithmetic [derived]: net sales midpoint cut $172.5M (−2.9%); the headline EPS "raise" is refund-driven — ex-refund the range sits $0.07 **below** July's; ex-refund operating income ≈$1.23B at a 21.5% margin vs $1.263B in FY26 (≈−3%), i.e. a **negative forward FY IOMA ex-refund** on ≈$240M of added sales. Implied H2 net sales ≈+4.4%; with Q3 guided to low-single-digit growth, **Q4 must grow ≈7–9%**. Q3 FY27 color [Call]: total revenue low-single-digit growth; HOKA low-to-mid-single-digit; UGG low-single-digit; EPS $3.52–3.60 including ≈$0.24 of refunds (≈flat ex-refund vs ≈$3.31); gross margin just above 60% vs 59.8% (≈+210 bps refund, ≈−150 bps mostly freight, some promotion). Implied HOKA Q4 ≈+13–14% at midpoints (range ≈+8% to +19%) [derived].

**Multi-year framework, FY28–FY30** (given May 21, 2026) [PR]: net sales up high-single-digit % annually; HOKA low-double-digit %; UGG mid-single-digit %; operating margin "maintained in the low 20+ percent range"; low-double-digit diluted EPS growth "when combined with a continuation of the share repurchase program". FY27 HOKA and UGG guides are now both one notch below their framework rates. Management said long-term goals "remain intact" and cautioned against extrapolating one or two quarters [Call].

**Management attributions, Q2 FY27 (seed for DECK7c)** [Call / 10-Q]: *HOKA* — US DTC pressured by a highly promotional US athletic-footwear market, with consumers finding discounted product at multi-brand retailers online; some 2026 franchise updates did not resonate (Transport, Kawana, Solimar underperformed; Speedgoat 7, Arahi 9, Stinson 8 doing well; Bondi the lead franchise); gaining share above $120, losing it below; "under-distributed" in sporting goods and athletic specialty — US wholesale expansion from spring 2027; US wholesale now expected to outgrow DTC. *UGG* — DTC softness from consumers delaying purchases ("buy now, wear now"); key styles allocated to keep scarcity; growth increasingly from sneakers, shoes, flats, clogs and apparel; lower reorder assumptions than last year's weather-helped December–January. *Company* — European 3PL transition delayed ≈$22M of shipments, some pushed out and some possibly cancelled; would not "trade brand equity for short-term revenue"; guide cut reflects the environment, not the long-term outlook.

**Product calendar (runtime detail, listed once for the first run)** [Call]: Bondi 10 (Jan 2027), Fly Pace at $115 (Jan 2027), Mach Pro (Apr 2027), Bondi Ultra X at $325 (Jun 2027), Mach 8 (early fall 2027); Bondi 9 markdowns likely from around Cyber Week. UGG: Classics and Tasman established; Lowmel, Goldenstar, Zora, Quill building.

**Capital & balance sheet** [PR / 10-Q]: cash $1.210B, no borrowings; inventories $860.8M (+3.0% YoY vs sales +3.5%); Q2 buybacks $299.3M at $93.65 (Q1 $338.2M at $103.79; H1 ≈6.5M shares, ≈5% of shares outstanding [Call]); $4.41B authorization remaining (raised by $3.5B in May 2026).

**Other brands** [10-Q / PR]: now "primarily the Teva brand". Sanuk sold Aug 15, 2024; Koolaburra and AHNU standalone operations phased out during FY26. Q2 FY27 decline attributed to the Koolaburra / AHNU phase-out **and** lower Teva domestic wholesale as Teva refocuses on outdoor and premium retailers; Q2 was described as the last quarter lapping the Koolaburra wind-down [Call] — RE-VERIFY when the comparison base becomes Teva-only.

**Leadership & dates:** Stefano Caroti (President & CEO), Steve Fasching (CFO), Erinn Kohler (VP IR). Rati Sahi Levesque joined the board (Oct 2026). Q3 FY27 report ≈ late January 2027 (RE-VERIFY).

---

## DECK Context

Deckers Brands designs and sells footwear, apparel and accessories under two large brands and a small tail: **HOKA** (premium performance running, trail and lifestyle shoes), **UGG** (sheepskin boots and slippers, extending into sneakers, clogs, sandals and apparel) and **Other brands** (mostly Teva sandals). About 60% of sales go through wholesale partners and about 40% through its own stores and websites (DTC); a little over 40% of sales are outside the US. Fiscal year ends March 31, and the December quarter is by far the largest because of UGG.

**Investment thesis — three pillars (Yi's stated priorities):** (1) **HOKA and UGG keep growing, and the growth is earned** — sell-through-led, broad across regions, at full price (DECK1–DECK3); (2) **HOKA and UGG operating income grows at least as fast as sales** — brand margins hold or expand once tariff refunds are stripped, and marketing spend buys growth (DECK4); (3) **Other brands are healthy enough not to matter** — stable or growing on a like-for-like basis, not a loss-making drag (DECK5). DECK6–DECK8 are complements proposed by Claude and kept by Yi on review, Nov 26, 2026 (marketplace and tariff inputs, cross-examination, guidance vs framework); DECK9 supplies the 3j prompts; DECK10 is the bottom line.

**The quarterly questions:** is each brand's growth earned or channel-fed; is each brand's operating income keeping pace with its sales once refunds are removed; and are the Other brands stable?

---

## DECK Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Deckers) | Owner |
|---|---|---|
| **Fiscal calendar** | Year ends March 31; FY2027 = April 2026–March 2027. Quarters end Jun 30 (Q1), Sep 30 (Q2), Dec 31 (Q3), Mar 31 (Q4). Reports late July, late October, late January / early February, and late May (initial FY guide). | 3a / DECK8 |
| **Segments** | Three brand segments — **HOKA, UGG, Other brands** — each including that brand's wholesale and DTC results worldwide. This replaced the earlier structure (brand wholesale segments plus one DTC segment) at the start of FY26 (RE-VERIFY the first period; prior periods recast). Never compare brand income across the switch without the recast figures. | 3d / DECK1 |
| **Segment income from operations** | Segment net sales − segment cost of sales − segment SG&A (lines disclosed: payroll; advertising, marketing & promotion; rent and occupancy; depreciation; other). Excludes unallocated enterprise and shared brand expenses and other income. | DECK1 / DECK4 |
| **Unallocated enterprise and shared brand expenses** | Costs managed centrally and not specific to a brand — all of it SG&A (segment gross profit sums to consolidated gross profit). It runs at roughly 12–16% of quarterly net sales, highest in the small June quarter. Brand margins of 35–41% therefore overstate what each brand earns after its share of central cost. A move of cost between segments and unallocated changes brand margins without changing the business — check for recasts. | DECK4 |
| **Tariff-refund rule** | IEEPA refunds are booked as a reduction of cost of sales when received, inside the segments; interest goes to other income. They refund costs of earlier periods, so they are **one-time gains**: strip them from gross margin, operating income, segment income, IOMA, ROIC inputs and guidance before grading, in both the current and prior-year period. Show reported and ex-refund side by side. If the split by brand is not disclosed, grade brand income on reported figures, flag the distortion, and give one labeled sensitivity (refund allocated in proportion to segment cost of sales). Never present the sensitivity as a company figure. | DECK4 / DECK6 / Appendix |
| **DTC comparable net sales** | Constant-currency sales of DTC operations (stores and e-commerce) open throughout both periods; 13-week basis. Consolidated only. | DECK2 / DECK3 |
| **Brand × channel × region** | The 10-Q MD&A gives each brand's wholesale and DTC net sales, and consolidated domestic vs international. Brand-by-region growth comes only from the call — tag it [Call]. | DECK2 / DECK3 |
| **Seasonality** | UGG earns most of its year in the December quarter; its September quarter is mostly wholesale sell-in for the holiday season. HOKA is roughly even across quarters. Quarterly brand mix therefore swings the consolidated margin; compare YoY only, and use trailing-twelve-month figures where the core skill allows. | 3a / Appendix |
| **Non-GAAP** | Constant-currency growth and free cash flow only. **There is no adjusted operating income** — IOMA runs on GAAP (Appendix). From Q2 FY27 management also quotes margins and EPS excluding tariff refunds on the call. | 3b / Appendix |
| **Guidance cadence** | Full-year: net sales, HOKA and UGG growth (in words), gross margin, SG&A %, operating margin, tax rate, diluted EPS, buyback assumption. Next-quarter color is given on the call, not in the release. Multi-year framework given in May 2026. | DECK8 / 3e |
| **Document set** | Press release (brand, channel and region net sales; consolidated statements — **no segment income**); call transcript; **10-Q / 10-K for the segment note and MD&A — required for pillar 2.** If the 10-Q is not yet filed at print time, run DECK1 and DECK4 on net sales only, mark brand income "pending 10-Q", and offer a refresh when it is filed. This does not trigger the core stop rule. | Step 0 |

---

## DECK1. Brand Scoreboard — the pillar headline

Renders in the core 3d slot (one segment table, per the single-home rule). Fill for the quarter and for the fiscal year to date.

| Metric | HOKA | UGG | Other brands | Unallocated | Consolidated |
|---|---|---|---|---|---|
| Net sales and YoY growth (reported; constant currency if given) | | | | — | |
| Gross margin and YoY change (bps) | | | | — | |
| Segment SG&A as % of net sales and YoY change | | | | — | |
| Income from operations and YoY growth | | | | | |
| Operating margin and YoY change (bps) | | | | % of sales | |
| Segment IOMA (Δ income ÷ Δ net sales) | | | | — | |
| Share of total segment income | | | | — | — |
| Ex-refund: income growth, margin, IOMA (per the tariff-refund rule; label disclosed vs sensitivity) | | | | — | |
| FY growth guide and gap to it, year to date | | | — | — | |
| Multi-year framework rate and gap (DECK8) | | | — | — | |

**The two tests scored in DECK10:**
1. **Growth test (per brand):** net sales growth at or above the FY guide's pace, and graded EARNED rather than channel-fed (DECK2 for HOKA, DECK3 for UGG).
2. **Operating-income test (per brand):** ex-refund segment income growing at least as fast as net sales over the fiscal year to date (segment IOMA at or above the brand's average margin). If it fails, DECK4 names the line that consumed the growth.

**Reads:**
- **Income growth below sales growth for two quarters running** = the brand is paying more for each dollar of growth. That is acceptable only with a named investment and a visible return (DECK4).
- **A margin jump in a refund quarter is not a margin gain** until it survives the ex-refund row.
- **Brand mix:** UGG's share of segment income swings from under a fifth of the total in the June quarter to well over half in the September quarter (and the December quarter is UGG's largest). Do not read a sequential margin change as a trend.

---

## DECK2. HOKA — is the growth earned?

| Metric | This Q | Prior-Year Q | YoY | Source |
|---|---|---|---|---|
| HOKA net sales | | | | PR / 10-Q |
| Wholesale net sales | | | | 10-Q MD&A |
| DTC net sales | | | | 10-Q MD&A |
| Wholesale-minus-DTC growth gap (pts) | | | | derived |
| DTC share of HOKA sales | | | | derived |
| US vs international growth (and by region if given) | | | | [Call] |
| Sell-through vs sell-in commentary; reorders | | | | [Call] |
| Share by price band (above / below ≈$120) | | | | [Call] / [3P] |
| Franchise ledger: each named franchise — working / not working / fix date | | | | [Call] |
| Wholesale distribution changes (channels and partners added, doors if given) | | | | [Call] |
| Promotional posture and closeout / model-transition timing | | | | [Call] |

**Growth-quality legs — all three, every quarter:**
1. **Sell-through-led.** DTC growth and the DTC comparable are not far below wholesale growth. Wholesale ahead of DTC by more than ≈5 points for two quarters = growth is being shipped in rather than pulled through; check partner inventory and sell-through evidence in DECK7 before accepting "strong sell-through".
2. **Broad.** The US is growing, not only international. International carrying all the growth while the US is flat is a dependency, not breadth.
3. **Full-price.** Ex-refund gross margin stable or up, no rise in closeouts, share holding in the price bands where HOKA competes.

**Verdict (one of):** EARNED (all three legs) · CHANNEL-LED (growth comes from wholesale sell-in or new distribution while DTC lags) · SLOWING (growth below the guide's pace with legs failing).

**Reads:**
- **New wholesale distribution adds sales once.** When management expands doors, separate growth from added distribution from growth in existing distribution. If it gives no split, say so and treat the expansion quarters as CHANNEL-LED unless DTC also accelerates.
- **A wholesale-over-DTC shift lowers price realization and control.** Management's own explanation — US consumers finding discounted HOKA at multi-brand retailers online — is a statement about price integrity in the wholesale channel. Track whether the remedy is more wholesale (more exposure to partner discounting) or tighter allocation.
- **Franchise ledger discipline:** log each franchise management names as weak with the fix date it gives, and grade the fix when that date arrives. A product miss is company-specific and cannot be explained by the market.
- **Price-band share:** losing share below ≈$120 while launching lower-priced models is a move down the price ladder — watch gross margin and average selling price (units vs sales in the 10-Q) for dilution.
- **Deceleration path:** HOKA growth has stepped down each period against a low-double-digit framework rate (Reference Anchors). Each print, state the growth rate the remaining quarters need to reach the FY guide (DECK8).

---

## DECK3. UGG — is the growth earned?

UGG's year runs on one cycle: wholesale partners are shipped in the September quarter, consumers buy in the December quarter, and reorders or clean-up follow in the March quarter. Grade it on that cycle, not quarter by quarter.

| Metric | This Q | Prior-Year Q | YoY | Source |
|---|---|---|---|---|
| UGG net sales | | | | PR / 10-Q |
| Wholesale net sales | | | | 10-Q MD&A |
| DTC net sales | | | | 10-Q MD&A |
| Wholesale-minus-DTC growth gap (pts) | | | | derived |
| US vs international growth | | | | [Call] |
| Franchise breadth: growth from established franchises vs newer ones; non-boot categories; apparel; men's | | | | [Call] |
| Allocation / scarcity actions and sell-out speed | | | | [Call] |
| Reorder assumptions and weather references | | | | [Call] |
| Seasonal cycle position | sell-in (Q2) / sell-through (Q3) / reorder and clean-up (Q4) / off-season (Q1) | | | — |

**Sell-in → sell-through test (owned here).** Each September quarter, record the wholesale-minus-DTC gap. In the December quarter, check whether DTC growth and partner sell-through closed it. A September quarter with wholesale up and DTC down, followed by a December quarter where DTC stays down, means partners were shipped more than consumers bought: expect lower reorders, markdown pressure and a weaker following sell-in. Carry the open test in the claim ledger (DECK7c) until the December and March quarters resolve it.

**Growth-quality legs:** (1) **sell-in confirmed by sell-through** (the test above); (2) **breadth** — growth beyond the established franchises and beyond the cold-weather season; (3) **full-price** — ex-refund gross margin stable or up with allocation holding.

**Verdict (one of):** EARNED · SELL-IN-LED (pending or failing the sell-through test) · SLOWING.

**Reads:**
- **"Consumers are delaying purchases" is a timing claim with a deadline.** It predicts a DTC catch-up in the following quarter. If the catch-up does not arrive, it was demand, not timing.
- **Weather cuts both ways.** If last year's reorders were weather-helped, this year's comparison is harder by the same amount — size it when management does.
- **Scarcity is a margin strategy with a volume cost.** Tight allocation that holds full-price selling while units fall is working as designed only if gross margin shows it ex-refund.
- **Growth below the framework rate** (mid-single-digit) with a low-single-digit FY guide means UGG is a cash engine this year, not a growth leg — score pillar 1 accordingly and move the weight to pillar 2.

---

## DECK4. Brand Operating Income — the margin bridge

The pillar-2 centerpiece. For each of HOKA and UGG, bridge the YoY change in operating margin (bps of net sales), quarter and year to date:

| Bridge line (bps of net sales, YoY) | HOKA | UGG | Notes |
|---|---|---|---|
| Gross margin — reported | | | |
| … of which tariff refund (disclosed / sensitivity / not available) | | | per the tariff-refund rule |
| … underlying (mix, full-price selling, freight, tariffs, promotion, FX) | | | name what management cites |
| Advertising, marketing & promotion | | | |
| Payroll and related | | | |
| Rent and occupancy | | | store growth |
| Depreciation and other | | | |
| **Operating margin change** | | | ties to DECK1 |
| Marketing productivity: Δ net sales ÷ Δ marketing $ (YoY) vs average (net sales ÷ marketing $) | | | derived |

**Segment-to-consolidated bridge (owned here; extra rows in core 3b):**

| Item | This Q | Prior-Year Q | YoY |
|---|---|---|---|
| Total segment income | | | |
| Unallocated enterprise and shared brand expenses ($ and % of net sales) | | | |
| Consolidated income from operations — reported | | | |
| Tariff refund in cost of sales | | | |
| Consolidated income from operations — ex-refund | | | |

**Reads:**
- **HOKA is the brand to watch here.** Its marketing ratio is rising while its sales growth slows (Reference Anchors). Incremental marketing productivity far below the average ratio means each added marketing dollar is buying much less than the base — say whether management frames the spend as awareness-building for international markets (a return that should show up in DTC and international growth) or as defense in a promotional US market.
- **UGG's margin is the profit engine;** its bridge is mostly gross margin. Separate refund, full-price selling, mix toward DTC or away from it (a quarter with DTC down and wholesale up should *lower* gross margin through mix — if margin still rose, find out why), and freight.
- **Unallocated cost growing faster than net sales** erodes the consolidated margin even when both brand margins hold. Technology and payroll were the named drivers in H1 FY27; track whether they keep outgrowing sales.
- **The operating-income test fails honestly or not at all:** if ex-refund brand income cannot be computed because the split is not disclosed, write "ex-refund brand income not computable — refund split not disclosed", show the consolidated ex-refund result, and score the brand test PROVISIONAL.
- **Core 3b** carries consolidated gross margin and operating margin; add the reported / ex-refund pair there and cite this section for the brand bridge.

---

## DECK5. Other Brands — health check (proportionate: ≈1–3% of sales)

Small enough that it cannot move the thesis through sales. It matters in two ways: as a drag on income if it turns loss-making, and as a signal of portfolio discipline (Deckers has sold or wound down three small brands since 2024).

| Metric | This Q | Prior-Year Q | YoY | Notes |
|---|---|---|---|---|
| Other brands net sales | | | | |
| … like-for-like (Teva only, excluding phased-out brands) | | | | from the call or 10-Q; "not disclosed" if absent |
| Wholesale / DTC net sales | | | | 10-Q MD&A |
| Gross margin | | | | |
| Income (loss) from operations and margin | | | | |
| Loss as % of total segment income | | | | materiality |
| Teva distribution and strategy commentary | | | | [Call] / 10-Q |
| Portfolio actions (sale, wind-down, launch, acquisition) | | | | |

**Health ladder (owned here):** **T0 Shrinking and loss-making** → **T1 Decline narrowing** (like-for-like decline smaller than the prior quarter's, loss not widening) → **T2 Stable** (like-for-like sales flat or better, break-even or better over the trailing four quarters) → **T3 Growing** (like-for-like growth with positive income). State the rung, the evidence, and whether it moved.

**Reads:**
- **Headline declines overstate the weakness while phased-out brands are in the comparison base,** and understate it if Teva itself is shrinking underneath. Always look for the Teva-only figure; if management does not give one, say "like-for-like not disclosed" and grade on the direction of the loss.
- **"Refocusing distribution on outdoor and premium retailers" is a managed reset only if** the decline narrows within a few quarters and gross margin improves. Sales falling with margin also falling is plain decline.
- **Seasonality:** Teva is a spring and summer brand, so its sales fall mostly in the March and June quarters (RE-VERIFY in the 10-K); a small loss in the September or December quarter is normal. Judge the ladder on trailing four quarters.
- **Portfolio watch:** a loss-making sub-scale brand at a company that has exited three others is a candidate for the same treatment. Log any change in how management describes Teva's role.

---

## DECK6. Marketplace & Cost Inputs (complement — light)

Adds rows to core 3f (inventory) and owns the tariff and refund ledger.

| Item | This Q | Prior-Year Q | YoY | Notes |
|---|---|---|---|---|
| Inventory $ and growth vs net sales growth vs next-quarter guide | | | | 3f renders the balance |
| Units sold and revenue per unit | | | | 10-Q MD&A |
| Tariff cost in the period and mitigation (pricing, cost-sharing, sourcing) | | | | [Call] / 10-Q |
| Refund ledger: paid · claimed · received to date · recognized this quarter · still outstanding · interest | | | | 10-Q note |
| Freight and logistics effects on gross margin | | | | [Call] |
| Logistics disruption: sales shifted, recovered, cancelled; chargebacks | | | | [Call] / 10-Q |

**Reads:**
- **Inventory growing faster than the next quarter's guided sales growth** ahead of a model transition or after a weak sell-through season = markdown risk; cross-check with the closeout timing in DECK2.
- **Refunds end.** Keep a running total against the amount claimed so the last refund quarter is known in advance, and flag the following year's comparison: reported margins will fall YoY in the quarters that lap refunds.
- **A "timing" shift is recovered or it is not.** Log the dollar amount management attributes to a disruption and check the next quarter for the recovery; unrecovered amounts are lost sales.

---

## DECK7. Cross-Examination — peers, channel partners, attribution test (complement)

Applies the claim-check skill's method. Management's explanations are hypotheses.

### DECK7a. Peer and partner intake (extends core Step 0)

| Source | Role | Status | Period alignment | Use |
|---|---|---|---|---|
| **DICK'S Sporting Goods** (incl. Foot Locker) — has its own module (`dks.md`) | Largest US channel partner group; demand and promotion read | Required | Quarter ends ≈1 month after Deckers' (≈Nov 1 vs Sep 30); reports ≈late Nov, Mar, May, Aug | Footwear demand, promotion, inventory, brand commentary |
| **On Holding** | Closest HOKA peer | Required | Calendar quarters; reports ≈2–3 weeks after Deckers | Growth by channel and region, gross margin, promotion stance |
| **Academy Sports + Outdoors, JD Sports (North America)** | Channel partners | Optional | Per `dks.md` DKS7a | Promotion, athletic footwear commentary, HOKA rollout |
| **Nike, adidas, ASICS, Amer Sports (Salomon)** | Athletic peers | Optional | Nike's quarter ends one month later; others calendar | Running category, US promotion, wholesale vs DTC |
| **Birkenstock** (has its own module, `birk.md`), **Crocs** | UGG-adjacent casual footwear | Optional | Birkenstock fiscal year ends Sep 30, so its quarters line up one-for-one with Deckers' (BIRK Q4 Jul–Sep = DECK FQ2); Crocs calendar | Seasonal demand timing, DTC vs wholesale, weather |
| Circana and other trackers; weather data | Category, share, price bands | Optional | Varies | **[3P] — label every use** |

Fetch each peer's own release or use what Yi supplies. At Deckers' print most same-quarter peer prints are not out: run with the latest available, label each cell **"stale — [period]"**, mark verdicts provisional, and offer a refresh once DICK'S and On report. Compare directions and changes, never levels. Missing peer documents do not trigger the core stop rule.

### DECK7b. Relative-spread table

| Metric | HOKA | On | Nike NA | DICK'S footwear read | UGG | Birkenstock | Read |
|---|---|---|---|---|---|---|---|
| Sales growth (cc where given) | | | | | | | |
| DTC vs wholesale growth | | | | | | | |
| US / Americas growth | | | | | | | |
| Gross-margin change ex one-offs (bps) | | | | | | | |
| Promotion language | | | | | | | |
| FY guide action | | | | | | | |

### DECK7c. Attribution test — the claim ledger (owned here)

For every driver Deckers cites this quarter, fill one row:

| Deckers claim | Credit / blame | If true, we should see… | Peer evidence | Channel-partner evidence | Third-party evidence [3P] | Size check | Verdict |
|---|---|---|---|---|---|---|---|

Verdicts: **INDUSTRY** (peers show the same) · **COMPANY-SPECIFIC** (peers do not) · **MIXED** · **UNTESTED** (evidence not yet available — say what would settle it and when).

**Standing claims to carry each print (seeded from Q2 FY27; all UNTESTED until run):**
1. **HOKA US DTC weakness = a promotional US athletic market.** Should see: peers' US DTC soft and gross margins down with promotion language; partners citing heavier discounting. Counter-evidence: a premium peer growing US DTC at full price in the same quarter. Management also named product misses in the same quarter — size the two causes rather than accepting the first.
2. **UGG DTC weakness = consumers delaying purchases.** Settled by the DECK3 sell-through test in the December quarter.
3. **The guide cut reflects the environment, not the brands.** Should see: peer guides cut in the same window. A peer raising while Deckers cuts = company-specific.
4. **HOKA is gaining share above ≈$120 and losing it below.** Needs tracker data [3P]; check against the lower-priced launches.
5. **HOKA is "under-distributed"; wholesale expansion is brand-accretive.** Should see: DTC growth holding as doors are added and no rise in partner discounting. DTC slowing further as wholesale expands = substitution.
6. **The European logistics disruption is timing.** Settled by next quarter's international wholesale growth and any cancellation disclosure (DECK6).
7. **Underlying outlook "maintained".** An arithmetic claim — test it in DECK8 on ex-refund figures.

---

## DECK8. Guidance vs the Multi-Year Framework (complement — annotations to core 3e / 3g)

Core 3e renders the guidance tables. Add:

**(a) Refund-stripped guide.** Add two columns to the 3e FY table for every line the refund touches (gross margin, operating margin, EPS): **refund effect** | **ex-refund guide**, and compare ex-refund to the prior guide before any raised / cut verdict. A headline raise that is smaller than the refund added is an underlying cut — say so. Forward IOMA is computed both ways (Appendix).

**(b) Remaining-quarter math.** FY guide minus year-to-date actuals gives the implied remaining growth for total net sales and, from the worded brand guides, a range for each brand. When the call gives next-quarter color, back out the implied final quarter. State the acceleration the guide needs and what management says will deliver it (launch calendar, comparisons, shipment timing).

**(c) Framework tracker:**

| Line | FY28–30 framework | Current FY guide | Year-to-date actual | Gap | Direction since last print |
|---|---|---|---|---|---|
| Net sales growth | | | | | |
| HOKA growth | | | | | |
| UGG growth | | | | | |
| Operating margin (ex-refund) | | | | | |
| Diluted EPS growth (ex-refund) | | | | | |

Each quarter: did the gap narrow, and did management re-affirm the framework in the same words? Log any hedging in the DECK10 language log.

**(d) Buyback contribution (extra row in core 3g).** Split EPS growth into operating income growth, tax and other, and share-count reduction. The framework's EPS growth is stated as conditional on continued buybacks; when the share count does most of the work, say so. Compare buyback spend with free cash flow and with the cash balance, and note the average price paid against the current price.

**Reads:**
- **Guide cuts on sales with margin held** are funded by something: name it (gross margin gain, refund, cost cuts) and check that it repeats.
- **A back-end-loaded guide** that needs the final quarter to accelerate against a decelerating trend is the highest-risk shape; carry it as an open item into the next print.
- **Worded guides hide moves.** "High-single-digit" spans about three points; record the wording each quarter and treat a one-notch change as a cut or raise of that size.

---

## DECK9. DECK-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items with owners elsewhere: tariff refunds → DECK6; logistics disruption → DECK6; portfolio actions on small brands → DECK5; buybacks → DECK8.

- **Trade policy.** New or changed tariffs on sourcing countries (Vietnam is the main one — RE-VERIFY the sourcing mix in the 10-K); further refund collections or clawback risk; pricing actions taken in response.
- **Leadership and organization.** Brand-president changes at HOKA or UGG; board changes; changes in who answers brand questions on the call.
- **Channel and partner events.** Large partner bankruptcies, consolidations or changes in allocation; changes at the DICK'S / Foot Locker group; marketplace or third-party seller clean-up.
- **Accounting and disclosure.** Segment recasts, changes to what is allocated to brands, changes in disclosed lines (e.g. dropping DTC comparable or brand-by-channel figures — a dropped metric is a signal).
- **FX.** Constant-currency vs reported growth gap as international share rises; hedging gains or losses.
- **Capital.** Changes to the repurchase authorization or pace; any acquisition (the company holds over $1B of cash and no debt).

If none surface, write "no DECK-specific overlay items this quarter."

---

## DECK10. DECK-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1a. HOKA growth — vs FY guide pace; EARNED / CHANNEL-LED / SLOWING | | | DECK1 / DECK2 |
| 1b. UGG growth — vs FY guide pace; EARNED / SELL-IN-LED / SLOWING; sell-through test status | | | DECK1 / DECK3 |
| 2a. HOKA operating income — ex-refund income growth vs sales growth; the line that moved margin | | | DECK4 |
| 2b. UGG operating income — ex-refund income growth vs sales growth; the line that moved margin | | | DECK4 |
| 3. Other brands — ladder rung and direction; drag on income | | | DECK5 |
| Complements (modifier) — refund-stripped guide verdict and remaining-quarter math; framework gap; claim-ledger verdicts that overturned a management explanation; inventory | | | DECK6 / DECK7 / DECK8 |

**The standing synthesis question (owned here):** is Deckers growing brand income, or holding EPS with refunds and buybacks while brand growth slows? A quarter where headline EPS beats on refunds and share count while HOKA's income lags its sales and the sales guide is cut is a **negative quarter regardless of the headline** — say so. The reverse (HOKA re-accelerating with income keeping pace, UGG passing its sell-through test) is the bull quarter even if EPS only meets.

**Language log (owned here):** track wording and airtime on "full-price", "promotional environment", "quality of growth" / not trading "brand equity for short-term revenue", "under-distributed", "buy now, wear now", "long-term goals remain intact", and the framework's growth rates. Flag any softening or hardening. Core 3h carries general language shifts; cite this log there rather than repeating it.

**Close (2–3 sentences):** the earned-or-channel-fed verdict for each brand, whether brand income kept pace ex-refund, and the single open test to carry into the next print.

---

## Appendix: IOMA & ROIC Conventions, Trend Charts, Valuation Hook & Durable Franchises

**IOMA conventions for DECK (owned here):**
- **Default: "IOMA (GAAP)"** — Deckers publishes no adjusted operating income. Label it GAAP in the scorecard and 3c-1.
- **While refunds flow, also compute "IOMA (ex-refund)"** = Δ(operating income − refund in cost of sales) ÷ Δ net sales, removing refunds from both periods, and **lead with it**. The reported figure is the memo. From FY28, the quarters that lap refunds need the same treatment in the prior-year period.
- **Segment IOMA** for HOKA and UGG = Δ segment income ÷ Δ segment net sales, compared with the brand's average operating margin: above average = the brand is gaining leverage; below = it is paying for growth. Ex-refund where the split is disclosed; otherwise reported, flagged.
- **Forward IOMA** from the FY guide: guided operating margin × guided net sales midpoint, less prior-year operating income, over the sales change — reported and ex-refund. There is no brand-level income guide.
- **Small denominators:** when a brand's YoY sales change is under ≈3% of its sales, mark segment IOMA n/m.

**ROIC conventions:** the business is strongly seasonal, so use **trailing-twelve-month** normalized operating income (core 3c-2), with tariff refunds removed as one-time gains. Cash is excluded from invested capital by the core formula; note that the company carries over $1B of cash and no debt, so ROIC is very high and the trend matters more than the level.

**Operating trend charts (adds to the core 2b grid, after the standard items):** HOKA net sales (YoY growth) · UGG net sales (YoY growth) · HOKA income from operations · UGG income from operations (the script computes margins on consolidated revenue, so set `secondary` to `yoy` on these two and give the brand's own margin in `notes`) · Other brands net sales (YoY growth). Five quarters each from the 10-Q / 10-K segment notes; derive Q4 as full year minus nine months and label it derived. Draw the refund as the one-time hatched band on consolidated gross profit and operating income, and on the brand income charts only if the split is disclosed. Because UGG is seasonal, the YoY row is the read, not the column heights.

**Valuation hook (for the universal valuation module):** compute P/E and EV/EBIT on ex-refund earnings alongside reported, and show net cash per share. Add one line on what the buyback is retiring per year at the current price.

**Named durable franchises (Waymo/TPU precedent — track explicitly every quarter):** HOKA (franchises Bondi, Clifton, Mach, Arahi, Speedgoat, Mafate), UGG (Classic, Tasman, and the brand's sneaker, clog and apparel categories), Teva; former brands Sanuk, Koolaburra, AHNU as dated history; peers and partners On, Nike, adidas, ASICS, New Balance, Brooks, Salomon, Birkenstock, Crocs, DICK'S Sporting Goods / Foot Locker, Academy, JD Sports. Model numbers (Bondi 10, Mach 8), newer style names, colorways, collaborations and campaign names rotate — capture those at runtime only.
