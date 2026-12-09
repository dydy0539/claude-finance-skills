# Birkenstock Holding plc (BIRK) — Company-Specific Module

Read this module when analyzing Birkenstock earnings. Birkenstock makes its own product — footbed sandals, clogs and shoes — in its own factories, mostly in Germany, sells about 60% through wholesale partners (B2B) and 40% direct (DTC), and earns about half its revenue in the Americas. It reports under IFRS in euros, as a foreign private issuer on Form 6-K, with a fiscal year ending September 30. Management's story is that demand exceeds supply: growth is "capacity constrained by design", full-price sell-through runs above 90%, and the three-year plan (FY26–FY28) is 13–15% constant-currency growth at a 30%+ adjusted EBITDA margin.

**No priorities were dictated for this module.** The pillars below were proposed by Claude from what the market tracks, the FY26 prints, and the cross-reads already built in `deck.md` and `dks.md`. They are **pending Yi's pruning review** (Dec 9, 2026). **The first run is Q4 FY26 (reported Dec 10, 2026),** which also brings the FY27 guide.

**Organizing principles.**
- **The capacity claim is a hypothesis, not a fact.** "Supply, not demand, limits growth" is management's explanation for every growth rate. It predicts specific things — inventory turning fast, units growing with capacity, partners short of product, growth reaccelerating as plants ramp. BIRK2 tests those every quarter. Growth that slows while capacity and inventory build is demand, whatever the call says.
- **Currency and tariffs are real costs here, not noise.** Birkenstock's costs are mostly in euros and about half its revenue is in dollars, so a weaker dollar takes margin directly — it is not only translation. Management quotes margins "excluding FX and tariffs"; the module shows those figures but grades on the adjusted figures as reported, and tracks whether price increases are recovering the gap (BIRK6). An IEEPA tariff refund, if one is booked, is a one-time gain and is stripped (Definitions).
- **EBITDA flatters this business twice.** Under IFRS 16, store and office rent sits below EBITDA (as depreciation and interest), and the factory build adds depreciation that EBITDA also leaves out. Both grow with the plan. IOMA leads on a derived adjusted EBIT, with the guided adjusted EBITDA beside it (Appendix).
- **Partner sell-through figures are company-supplied.** "Top-10 partner sell-out up 20%+" and ">90% full-price sell-through" are checked against the partners' and peers' own prints in BIRK8 before they support any verdict.

---

## Birkenstock Document Set (extends core Step 0a)

| Document | Status | Where | Notes |
|---|---|---|---|
| Press release (6-K Ex. 99.1) | **Must-have** | IR site (birkenstock-holding.com); SEC EDGAR | Carries IFRS statements of profit, financial position and cash flows; revenue by segment and by channel (separate tables, not crossed); reconciliations to constant-currency revenue, adjusted gross profit, adjusted net profit, EBITDA / adjusted EBITDA, and net debt / net leverage. **No segment profit in the quarterly release.** |
| Earnings call transcript | **Must-have** | MarketScreener → Seeking Alpha | Source for closed-toe share, sell-through, ASP vs units, capacity, store openings, market color (China, India, Japan), and the FX / tariff bps split. |
| Earnings presentation | Optional (try once) | IR site | Often carries channel × segment detail and the bps bridges. |
| Form 20-F (annual) | **Required for the annual blocks and BIRK1's segment rows** | SEC EDGAR, usually filed shortly after the Q4 release (FY25: December 2025 — RE-VERIFY the FY26 date) | Segment adjusted EBITDA (Americas, EMEA, APAC, Corporate / Other), inventory by stage, leases, related parties, major shareholders, share-based compensation, risk factors. There is **no 10-Q**: the core required disclosure blocks use the latest 20-F, labelled "latest filed — FY[xx]", plus whatever the release gives. |

If the 20-F for the reported year is not out at the Q4 print, run BIRK1 on revenue only, mark segment adjusted EBITDA "pending 20-F", and offer the filing pass when it lands. This does not trigger the core stop rule.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies. For BIRK:

| Topic | Owner | Everyone else |
|---|---|---|
| Fiscal calendar, reporting currency, IFRS, segments, channels, constant currency, adjusted measures, tariff and FX rules, IFRS 16, seasonality, guidance cadence | **Definitions table** | cite the rule, never restate it |
| Segment × channel scoreboard; segment adjusted EBITDA (annual) | **BIRK1** (renders in the core 3d slot) | BIRK11 scores it |
| Capacity constraint test: units vs ASP, inventory, capex, plant ramp | **BIRK2** | BIRK9 cites it for guidance |
| Brand heat and full-price: sell-through, order book, door growth, dupes | **BIRK3** | — |
| DTC and owned retail: stores, same-store sales, e-commerce, DTC share | **BIRK4** | — |
| Category and region: closed-toe, sandals, shoes, premium; APAC markets; distributor conversions | **BIRK5** | — |
| Margin quality: adjusted gross margin bridge, FX and tariffs, price recovery, opex leverage, EBITDA vs EBIT | **BIRK6** (extra rows in core 3b) | BIRK9 uses it |
| Capital, leverage and ownership: net leverage, notes, buybacks, L Catterton sell-downs, FCF after leases | **BIRK7** (extra rows in core 3f / 3g) | — |
| Peer and partner intake, claim ledger, relative spreads | **BIRK8** | every section cites BIRK8 verdicts |
| Guidance path, implied remaining-quarter math, three-year plan tracker | **BIRK9** (annotates core 3e) | — |
| Catch-all / bottom line | **core 3j** with BIRK10's prompts / **BIRK11 replaces core Step 4** | — |
| Filing-pass watch items (20-F) | **Filing Watch** | — |
| IOMA and ROIC conventions, trend charts, valuation hook, durable named franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Reference Anchors — seeded Dec 9, 2026 from Q3 FY26 (quarter to Jun 30, 2026; reported Aug 13, 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Source tags: **[PR]** press release (6-K Ex. 99.1); **[20-F]**; **[Call-3P]** call content from third-party renderings — **RE-VERIFY against the primary transcript**; **[3P]** third-party, labeled; **[derived]** computed here. Seeded from web copies of the EDGAR documents, not from the company folder; treat every figure as provisional until the first full run (Q4 FY26) reconciles it. All amounts in EUR.

**Q3 FY26 vs Q3 FY25** [PR; ratios derived] (€M):

| | Q3 FY26 | Q3 FY25 | YoY |
|---|---|---|---|
| Revenue | 719.5 | 635.0 | +13% (+15% cc) |
| Americas / EMEA / APAC | 347.4 / 297.2 / 74.7 | 312.3 / 258.6 / 63.2 | +11% (+14% cc) / +15% (+15%) / +18% (+23%) |
| B2B / DTC | 441.7 / 277.7 | 390.2 / 243.9 | +13% (+15% cc) / +14% (+16% cc) |
| DTC share | 38.6% | 38.4% | +20 bps |
| Gross margin / adjusted gross margin | 59.1% / 59.2% | 60.5% / 60.5% | −140 / −130 bps |
| … adjusted GM drivers | FX −60 bps; incremental US tariffs −70 bps; Australia distributor mark-up −20 bps; mix (closed-toe complexity) −; capacity absorption + | | [PR / Call-3P] |
| Selling & distribution / % of revenue | 186.0 / 25.9% | 162.8 / 25.6% | +30 bps [derived] |
| G&A | 32.5 | 33.0 | — |
| Profit from operations / margin | 203.1 / 28.2% | 198.0 / 31.2% | +3% [derived margin] |
| D&A | 34.6 | 28.3 | +22% |
| Adjusted EBITDA / margin | 242.5 / 33.7% | 218.3 / 34.4% | +11% / −70 bps (FX −60, tariffs −70, absorption +; ex FX and tariffs +60 bps [Call-3P]) |
| Adjusted EBIT (adj EBITDA − D&A) / margin | ≈207.9 / ≈28.9% | ≈190.0 / ≈29.9% | ≈+9% [derived] |
| IOMA — adj EBIT basis / adj EBITDA basis | ≈21% / ≈29% | — | [derived] |
| Net profit / EPS | 109.6 / €0.60 | 129.2 / €0.69 | −15% |
| Adjusted net profit / adjusted EPS | 133.6 / €0.74 | 116.0 / €0.62 | +15% / +19% (consensus ≈€0.76 [3P]) |

Adjustment items, Q3 FY26 [PR]: distributor mark-up reversal 1.3; realized / unrealized FX loss 3.5 (Q3 FY25: 9.5 gain); fair-value loss on the ASR 10.6; loss on derecognition of the original senior notes 11.7; tax effect (3.1). Q3 FY25 also had secondary-offering costs 1.5. **Share-based compensation is not adjusted out.** Finance cost, net 43.0 (18.3).

**Nine months FY26 vs FY25** [PR]: revenue 1,739.8 vs 1,571.1 (+11%; +15% cc); Americas 893.6 (+7%; +14% cc); EMEA 651.6 (+13%; +14% cc); APAC 193.6 (+22%; +29% cc); B2B 1,128.5 (+12%; +17% cc); DTC 610.3 (+8%; +14% cc), DTC share 35.1% (35.8%); adjusted GM 57.2% (59.4%); adjusted EBITDA 547.2 (520.4), 31.5% (33.1%); net profit 242.0 (254.5); EPS €1.32 (€1.36); adjusted EPS €1.50 (€1.34); operating cash flow 246.8 (230.7); capex (PP&E) 84.7 (54.1).

**Earlier FY26 quarters** [PR / Call-3P]: Q2 (to Mar 31): revenue €618M (+8%; +14% cc; FX ≈−640 bps); adjusted GM 54.6% (−310 bps: FX −230, tariffs −90; ex both +10 bps); adjusted EBITDA €198M (−1%), 32.1% (−270 bps: FX −240, tariffs −90); net profit €82M (−22%); EPS €0.45 (€0.56); adjusted EPS €0.50 (€0.55); 111 stores; net leverage 1.7x; US tariff rate "just over 20%" including the temporary Section 122 tariff after the IEEPA ruling; costs tied to acquiring the Australian distributor. Q1 (to Dec 31): revenue €402M (+11%; +18% cc; FX ≈−670 bps); adjusted GM 57.4% (−290 bps); adjusted EBITDA €106M (+4%), 26.5% (−170 bps; ex FX and tariffs +190 bps); closed-toe close to 60% of the quarter's revenue; full-price sell-through above 90% across channels.

**FY2025 (year to Sep 30, 2025)** [PR / 20-F]: revenue €2,097.4M (+16%; +18% cc); segment revenue Americas ≈€1,085.7M (+15%) [derived], EMEA €785.2M (+14%), APAC €221.8M (+31%); adjusted EBITDA €667.0M (+20%), margin 31.8% (+100 bps); reportable-segment adjusted EBITDA €701.5M (33.5%), Corporate / Other −€34.5M; EMEA segment margin 34.8% (33.6%) and APAC €69.6M (31.4%) [20-F — table alignment not verified]; Americas ≈€358.6M (≈33.0%) [derived — RE-VERIFY]. Closed-toe ≈38% of revenue (+500 bps) [Call]. 97 owned stores (+30). Q4 FY25: revenue €526M (+15%; +20% cc); adjusted EBITDA €147M (+17%), 27.8%; net profit €94M; adjusted EPS €0.51.

**FY2026 guidance path** [PR; color Call]:

| Line | Dec 18, 2025 | Feb 12 / May 13, 2026 | Aug 13, 2026 |
|---|---|---|---|
| Revenue growth, cc | 13–15% | reaffirmed | 15% |
| Reported revenue | €2.30–2.35B (+10–12%; FX ≈−300–350 bps) | reaffirmed | high end of €2.30–2.35B |
| Adjusted gross margin | 57.0–57.5% (incl. ≈100 bps FX + ≈100 bps tariffs) | reaffirmed | unchanged |
| Adjusted EBITDA | ≥€700M; 30.0–30.5% | reaffirmed | ≥€710M; 30.2–30.5% |
| Tax rate | 26–28% | — | 30–31% |
| Adjusted EPS | €1.90–2.05 | reaffirmed | unchanged |
| Capex | €110–130M | — | unchanged |
| Net leverage at Sep 30 | 1.3–1.4x (ex buybacks) | — | 1.6–1.7x |
| Stores | ≈40 openings | ≈140 by FY-end [Call] | — |

**Implied Q4 FY26** [derived]: at the top of the range, revenue ≈€610M (vs €526M; ≈+16%); adjusted EBITDA ≥€162.8M (vs €147M; ≥+11%), margin ≈26.7% at €610M (vs 27.8%).

**Three-year plan, FY26–FY28** (Capital Markets Day, Jan 28, 2026) [PR / 3P]: 13–15% constant-currency revenue growth a year; adjusted EBITDA margin 30%+; adjusted EPS growth ≈200 bps above revenue growth; ≈€1B of incremental revenue over the plan [3P — RE-VERIFY against the CMD deck]. Long-term growth mix ≈one-third ASP, two-thirds units [Call-3P, Q3 FY26].

**Management attributions, Q3 FY26 (seed for BIRK8)** [Call-3P]: youth retailers and sporting-goods stores lead B2B growth, with sell-out at key partners in those channels up more than 20%; about half of the top-20 silhouettes are closed-toe (three launched in the last three years); non-Boston closed-toe up more than 50%; Utti (lace-up moc-toe) units more than doubled; sandals growing mid-to-high single digits cc; closed-toe takes more labor and time, a modest margin drag; product mix more than half of the ASP increase; China grew more than 50% and became the largest APAC market, with the highest ASP; Middle East conflict impact smaller than expected; EUR/USD average 1.16 (1.13). Earlier [Call]: within B2B, over 90% of growth from existing doors; top-10 partner retail sales +25% US / +20% EMEA (Q3 FY25); ≈19,000 global customer touchpoints (CMD).

**Capacity** [PR / Call]: vertically integrated manufacturing, mostly in Germany, with a new plant ramping (Pasewalk) and other sites (list and capacities — RE-VERIFY in the 20-F); FY26 capex €110–130M for manufacturing expansion and retail; Q4 FY25: supply, not demand, limits growth; the closed-toe mix lowers output per hour.

**Balance sheet, capital, ownership — Jun 30, 2026** [PR / FWP / 3P]: inventories €843.3M (Sep 30, 2025: €704.4M; YoY not in what was read); cash €693.6M (329.1); net debt €1,227.0M (997.0); net leverage 1.8x (1.5x), ≈1.4x excluding the ASR outflow [3P]. €900M 4.50% senior notes issued Jun 16, 2026; €428.5M of 5.25% notes repaid. **ASR of €230M completed Jun 30, 2026 (≈6M shares).** **Aug 13–17, 2026: L Catterton's MidCo sold 25.5M shares at $39.35 (plus a 2.6M-share option exercised); Birkenstock redeemed 12.76M of them at $39.18 (≈$500M), cancelled** [FWP / 3P]. L Catterton reported below 50% after the sale [3P — RE-VERIFY in the 20-F major-shareholders table]; Financière Agache (Arnault family) ≈5.6% [3P].

**Stores — Jun 30, 2026** [PR]: 124 owned stores (13 opened in Q3): Americas 21, EMEA 50, APAC 53.

**Leadership & dates:** Oliver Reichert (CEO, board member); Ivica Krolo (CFO); David Kahan (President, Americas); Nico Bouyakhf (President, EMEA); Klaus Baumann (Chief Sales Officer) [Call]. Q4 FY26 and FY26 results Dec 10, 2026, before the US open, with the FY27 guide; 20-F to follow.

---

## BIRK0. Context & Thesis Pillars

Birkenstock sells footbed footwear — sandals (Arizona, Madrid, Gizeh, Mayari), clogs (Boston and newer clogs) and shoes (Utti, Naples, Lutry and others) — plus a small premium line (Birkenstock 1774), a professional line, kids, and skin care. It controls production in its own plants, so capacity and the product mix it chooses to make set how much it can sell. Segments are Americas (≈half of revenue), EMEA (≈37%) and APAC (≈11%, fastest-growing).

**Proposed pillars (pending Yi's pruning review):**
1. **Growth at plan, and the constraint is really supply** — constant-currency growth within or above 13–15%, with the capacity-constraint evidence holding (BIRK2).
2. **Brand heat holds at full price** — sell-through, order book and full-price share stay strong as distribution and the product range widen (BIRK3).
3. **DTC and owned retail scale profitably** — store rollout on plan, positive same-store sales, DTC share rising (BIRK4).
4. **Closed-toe and APAC broaden the business** — less seasonal, less sandal-dependent, less US-dependent (BIRK5).
5. **Margins recover through price, not through excluding FX** — adjusted gross and EBITDA margins hold the plan's 30%+ floor on reported figures (BIRK6).
6. **Capital and ownership** — leverage within target while buying back shares from L Catterton; the overhang shrinks (BIRK7).

BIRK8 (cross-examination) and BIRK9 (guidance vs the three-year plan) are complements; BIRK10 supplies the 3j prompts; BIRK11 is the bottom line.

**The quarterly questions:** did constant-currency growth land in 13–15% with full-price selling intact; is the capacity story still consistent with inventory and units; and did price increases recover FX and tariffs?

---

## BIRK Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Birkenstock) | Owner |
|---|---|---|
| **Fiscal calendar** | Year ends September 30. Q1 = Oct–Dec (smallest; closed-toe heavy), Q2 = Jan–Mar (spring B2B sell-in), Q3 = Apr–Jun (largest; peak sandal), Q4 = Jul–Sep. Reports ≈mid-February, mid-May, mid-August and December (with the next fiscal year's guide). B2B shipment timing shifts between Q2 and Q3, so read six- and nine-month figures beside the quarter. | 3a / BIRK9 |
| **Currency and accounts** | Euros, IFRS, foreign private issuer (Jersey-incorporated, London head office; NYSE). EPS is in euros and the share trades in dollars — convert at the period's rate for any per-share comparison. | 3a / Appendix |
| **Segments** | **Americas, EMEA, APAC** from FY25 (previously Americas, Europe, APMA; Middle East and Africa moved into EMEA and prior years restated). The CODM's segment measure is **adjusted EBITDA**, disclosed in the 20-F, not in the quarterly release. Corporate / Other carries a small revenue line and central costs. | 3d / BIRK1 |
| **Channels** | **B2B** (wholesale partners and distributors) and **DTC** (own e-commerce and owned retail stores). Disclosed by segment and by channel in separate tables; the crossed split comes from the call or presentation. | BIRK1 / BIRK4 |
| **Constant currency** | Current-period revenue at prior-period rates. The gap to reported growth was large in Q1–Q2 FY26 (Reference Anchors). | 3a |
| **Adjusted measures** | Adjusted gross profit, adjusted EBITDA, adjusted net profit and adjusted EPS exclude realized / unrealized FX gains and losses, secondary-offering costs, transaction costs, acquisition items (distributor mark-up reversal, bargain-purchase gain), and below-the-line items (notes derecognition, ASR fair-value changes), tax-effected. **Share-based compensation is not excluded.** The company publishes no adjusted EBIT; the module derives it as adjusted EBITDA − D&A. | Appendix |
| **FX rule** | FX moves margins directly because costs are mostly in euros and about half of revenue is in dollars. Management quotes margins "ex FX and tariffs" — record those, but grade on adjusted figures as reported. FX is a recurring cost of the business model, not a one-time item; it is never stripped from IOMA or ROIC. The realized / unrealized FX gain or loss line that adjusted EBITDA excludes is balance-sheet revaluation and is a different thing. | BIRK6 / Appendix |
| **Tariff rule** | Ongoing US tariffs (incl. Section 122 and any successor) are recurring costs. **An IEEPA tariff refund, if booked, is a one-time gain**: strip it from gross margin, adjusted EBITDA, IOMA, ROIC and guidance in both periods, as in `deck.md`, `lulu.md` and `tsla.md`. | BIRK6 / Appendix |
| **IFRS 16** | All leases are on the balance sheet. Store and office rent appears as right-of-use depreciation (in D&A) and lease interest (in finance cost), so **EBITDA excludes rent** and profit from operations excludes lease interest. Lease principal is in financing cash flow. US-GAAP peers (Deckers, Crocs) carry rent in operating costs: compare on EBIT or after-rent figures. | BIRK4 / BIRK6 / Appendix |
| **Distributor conversions** | Taking over a distributor (Australia, FY26) moves sales from a distributor price to retail and wholesale prices in that market and adds a one-time inventory mark-up reversal. Growth from a conversion is not like-for-like for its first four quarters; ask for its size. | BIRK5 |
| **Seasonality** | Q3 is the largest quarter and Q1 the smallest; the closed-toe share is highest in Q1. Compare YoY only and use trailing twelve months for ROIC. | Appendix |
| **Guidance cadence** | Fiscal-year guide in December: revenue growth (cc and reported range), adjusted gross margin, adjusted EBITDA (amount and margin), tax rate, adjusted EPS, capex, net leverage, store openings, buybacks. Updated quarterly; no quarterly guide, though Q4 color is given in August. | BIRK9 / 3e |

---

## BIRK1. Segment × Channel Scoreboard — the pillar headline

Renders in the core 3d slot (one segment table). Fill for the quarter and the fiscal year to date.

| Metric | Americas | EMEA | APAC | Corporate / Other | Total |
|---|---|---|---|---|---|
| Revenue; growth reported and cc | | | | | |
| FX gap (reported − cc, pts) | | | | — | |
| B2B growth (cc) / DTC growth (cc), where the call gives the cross | | | | — | |
| Owned stores; opened in the quarter | | | | — | |
| Segment adjusted EBITDA and margin (20-F, annual; "latest filed — FY[xx]" otherwise) | | | | | |
| Share of revenue / of segment adjusted EBITDA | | | | — | — |

| Channel | B2B | DTC | Total |
|---|---|---|---|
| Revenue; growth reported and cc | | | |
| Share of revenue and YoY change | | | |

**Reads:**
- **Read growth in constant currency, margins as reported.** The two are owned by different sections: growth quality by BIRK2–BIRK5, the FX cost by BIRK6.
- **Segment margins are annual.** The quarterly release has no segment profit; do not derive one. At the Q4 print, use the 20-F if filed; otherwise the latest filed year, labelled.

---

## BIRK2. Growth vs Capacity — is the constraint real?

| Metric | This Q | Prior-Year Q | YTD | Source |
|---|---|---|---|---|
| Revenue growth, cc, vs 13–15% plan | | | | PR |
| Units (pairs) growth vs ASP growth; ASP split into price vs mix | | | | [Call] |
| Inventory € and YoY growth; inventory days (derived) | | | | PR |
| Inventory composition: raw materials / WIP / finished goods (20-F, annual) | | | | 20-F |
| Capex; PP&E additions; plants ramping and their stated capacity | | | | PR / [Call] / 20-F |
| Production headcount or output figures, if given | | | | [Call] / 20-F |
| Statements on allocation, partner fill rates, order book | | | | [Call] |

**Constraint verdict (owned here, one of):** **SUPPLY-CONSTRAINED** (units growing with added capacity, finished-goods inventory lean, partners short of product, order book ahead of shipments) · **BALANCED** (growth at plan, inventory growing in line with revenue) · **DEMAND-LIMITED** (growth slowing while capacity is added and finished goods build faster than revenue; or ASP doing all the work while units stall).

**Reads:**
- **Inventory is the cross-check.** A manufacturer short of capacity does not build finished goods. Inventory grew faster than revenue over the nine months to Jun 30, 2026 (Reference Anchors); that can be raw materials for new plants, seasonal build for the sandal season, or unsold product — the 20-F stage split settles it. Ask for it on the call if the 20-F is not out.
- **Growth should reaccelerate as plants ramp.** If capex keeps rising and the cc growth rate does not move above the plan's range, the binding constraint was not capacity.
- **Units vs ASP.** The stated long-term mix is one-third ASP, two-thirds units. A quarter where ASP (price plus closed-toe mix) carries most of the growth is consistent with a capacity limit only if units are flat because the plants are full — say which.
- **Closed-toe lowers output per hour.** Management has used this both to explain slower unit growth and to explain margin pressure. If closed-toe share keeps rising, expect both; if units slow without a mix shift, the explanation does not apply.

---

## BIRK3. Brand Heat & Full Price

| Metric | This Q | Prior-Year Q | Source |
|---|---|---|---|
| Full-price sell-through (%) | | | [Call] |
| Sell-out at key partners / top-10 partners, by region and channel | | | [Call] |
| Share of B2B growth from existing doors vs new doors | | | [Call] |
| Order book commentary for the next season | | | [Call] |
| Partner channels leading growth (youth, sporting goods, department, independent) | | | [Call] |
| Price actions taken (timing, size, regions) | | | [Call] / PR |
| Dupes, IP enforcement, gray-market and marketplace clean-up | | | [Call] / [3P] |

**Verdict (one of):** **EARNED** (partner sell-out at or above shipments, full-price above 90%, growth from existing doors) · **ALLOCATED** (growth managed by scarcity — healthy, but proves supply, not demand, so cross-read BIRK2) · **SOFTENING** (sell-out slower than shipments, promotions, new doors carrying growth).

**Reads:**
- **The partners report too.** DICK'S / Foot Locker (`dks.md`), Journeys (Genesco), Zalando and JD Sports publish their own figures. When Birkenstock cites a channel as leading growth, check that channel's partner prints in BIRK8 for footwear demand and inventory.
- **Youth and sporting-goods channels are where trends turn first.** Growth led by them is strong but fashion-exposed; record the share of B2B growth they carry.
- **A price increase that lands with no slowdown in sell-out** is the best evidence of brand heat. One that coincides with slower sell-out tests the full-price claim.
- **The German Federal Court of Justice ruled in 2025 that the sandals are not protected as works of applied art** [3P — RE-VERIFY]. Copies are a standing risk to the scarcity model; log enforcement news in 3j.

---

## BIRK4. DTC & Owned Retail

| Metric | This Q | Prior-Year Q | YTD | Source |
|---|---|---|---|---|
| DTC revenue growth (reported, cc); DTC share | | | | PR |
| E-commerce vs owned-retail growth | | | | [Call] |
| Owned stores: count, openings, closures, by segment; vs ≈140 FY26 target | | | | PR / [Call] |
| Same-store sales growth | | | | [Call] |
| Owned-retail revenue growth (cc) | | | | [Call] |
| Lease liabilities and right-of-use depreciation growth | | | | PR / 20-F |

**Reads:**
- **DTC share is a plan lever.** It slipped over the nine months to Jun 30, 2026 because B2B grew faster; Q3 turned it up (Reference Anchors). Management argues B2B is the cheaper way to reach new consumers; DTC share is not a goal in itself, but owned retail is the fastest-growing channel and the capital is going there.
- **Store economics on an after-rent basis.** Under IFRS 16 a store's rent never touches EBITDA. Track lease liabilities and right-of-use depreciation against owned-retail revenue growth, so rent growth is visible.
- **New stores in new markets (China, India)** are both demand creation and capital; record openings by market when the call gives them.

---

## BIRK5. Category & Region — broadening the base

| Metric | This Q | Prior-Year Q | Source |
|---|---|---|---|
| Closed-toe share of revenue; non-Boston closed-toe growth; Boston growth | | | [Call] |
| Sandal growth (cc) | | | [Call] |
| Shoes (Utti and others), premium (1774), professional, kids | | | [Call] |
| APAC by market: China, Japan, Korea, India, Australia (conversion) | | | [Call] |
| Americas: US vs Canada vs Latin America; store openings | | | [Call] |
| EMEA: Germany vs rest of Europe; Middle East | | | [Call] |
| Distributor conversions: market, timing, revenue added, mark-up reversal | | | PR / [Call] |

**Reads:**
- **Closed-toe is both the growth story and the cost.** It reduces seasonality and sandal dependence, carries a higher ASP, and takes more labor per pair. Read it with BIRK2 (output) and BIRK6 (gross-margin mix line).
- **The core sandal still matters.** Sandals growing well below the total (Reference Anchors) means newer categories carry the plan. A sandal decline would be the first sign of fashion-cycle exposure.
- **APAC growth includes a distributor conversion in FY26.** Strip Australia's step-up from like-for-like APAC growth for four quarters when management sizes it.
- **China:** high ASP and >50% growth from a small base; count stores and partners, and watch for discounting on marketplaces.

---

## BIRK6. Margin Quality (extra rows in core 3b)

**Adjusted gross margin bridge (bps YoY):**

| Bridge line | This Q | YTD | Source |
|---|---|---|---|
| Adjusted gross margin — reported | | | PR |
| … FX | | | PR / [Call] |
| … incremental US tariffs | | | PR / [Call] |
| … IEEPA refund, if any (one-time) | | | PR |
| … price adjustments (net of input costs) | | | PR / [Call] |
| … product mix (closed-toe) | | | [Call] |
| … capacity absorption | | | PR / [Call] |
| … distributor conversion / mark-up items | | | PR |
| Management's "ex FX and tariffs" margin (record, do not grade) | | | [Call] |

**Below gross profit:**

| Item | This Q | Prior-Year Q | YoY | Notes |
|---|---|---|---|---|
| Selling & distribution, % of revenue | | | | DTC and store rollout |
| G&A, % of revenue | | | | |
| D&A, € and % of revenue | | | | plants + right-of-use |
| Adjusted EBITDA margin | | | | guided basis |
| Adjusted EBIT (derived) margin | | | | Appendix |
| FX gain / loss excluded from adjusted EBITDA | | | | revaluation |
| Finance cost, net (incl. lease interest, notes, derivatives) | | | | |
| Tax rate vs guide | | | | |

**Reads:**
- **Price is the recovery mechanism.** FX and tariffs took a large share of adjusted gross margin in every FY26 quarter (Reference Anchors). The plan's 30%+ EBITDA margin depends on price increases closing that gap. Each quarter, state the bps from price and the remaining gap on reported adjusted figures.
- **"Ex FX" margins rising is not margin expansion.** The dollar's level is a condition of the business. If the dollar recovers, reported margins rise without any change in the business — say so then too.
- **D&A growing faster than revenue** (Reference Anchors) is the capacity and store build. It is why the adjusted EBIT IOMA runs below the EBITDA one; both are shown (Appendix).
- **Tax rate:** the FY26 tax guide was raised in August (Reference Anchors); check the reason (non-deductible items, mix, notes refinancing) before reading EPS.

---

## BIRK7. Capital, Leverage & Ownership (extra rows in core 3f / 3g)

| Item | This Q | YTD | Prior YTD | Notes |
|---|---|---|---|---|
| Operating cash flow; capex; lease principal; FCF after leases | | | | IFRS 16: lease principal is financing |
| Net debt; net leverage (company definition) vs FY target | | | | PR reconciliation |
| Buybacks (ASR, concurrent repurchases, open market) € and shares | | | | |
| Shares outstanding YoY | | | | 3g-3 |
| Notes: coupons, maturities, refinancing gains / losses | | | | 3f-4 |
| L Catterton stake and remaining overhang; lock-ups; other major holders | | | | 20-F / FWP / 6-K |
| Dividend policy (none to date — RE-VERIFY) | | | | |

**Reads:**
- **Buybacks from the selling shareholder** take shares out of the overhang but raise leverage. In FY26 the company bought shares from the selling shareholder twice while net leverage rose toward a raised target (Reference Anchors). State whether the year-end leverage includes the August repurchase.
- **FCF after leases** is the comparable figure to US-GAAP peers' free cash flow; use it for buyback coverage.
- **Each L Catterton sale** is a supply event for the stock and a governance event (board seats, control). Log the stake after each sale.

---

## BIRK8. Cross-Examination — peers, partners, attribution test (complement)

Applies the claim-check skill's method. Management's explanations are hypotheses.

### BIRK8a. Peer and partner intake (extends core Step 0)

| Source | Role | Status | Period alignment | Use |
|---|---|---|---|---|
| **Deckers Brands** (`deck.md`) — UGG, HOKA | Closest premium-footwear peer: UGG competes in clogs and closed-toe; DTC vs wholesale; tariff refunds | Required | Birkenstock's quarters line up with Deckers' fiscal quarters one-for-one (BIRK Q4 Jul–Sep = DECK FQ2), so the same-quarter print is out | Wholesale vs DTC growth, full-price, closed-toe and clog demand, tariff handling |
| **Crocs** (Crocs, HEYDUDE) | Clog and casual-footwear peer | Required | Calendar quarters; reports ≈late Oct / Feb / Apr / Jul | Clog demand, promotion, wholesale orders |
| **DICK'S / Foot Locker** (`dks.md`), **Genesco (Journeys)**, **JD Sports**, **Zalando** | Channel partners in the youth and sporting-goods channels Birkenstock cites | Optional | DICK'S and Genesco quarters end ≈1 month after Birkenstock's; Zalando calendar; JD half-yearly | Footwear sell-through, inventory, brand callouts |
| **On**, **Dr. Martens**, **Nike** | Premium / heritage footwear reads | Optional | Varies | Premium demand, wholesale caution, US promotion |
| Circana, web-traffic and resale-price data | Category and brand heat | Optional | Varies | **[3P] — label every use** |

Fetch each peer's own release or use what Yi supplies. Label any cell not from the same period **"stale — [period]"** and mark verdicts provisional. Compare directions and changes, never levels. Missing peer documents do not trigger the core stop rule.

### BIRK8b. Relative-spread table

| Metric | Birkenstock | UGG | HOKA | Crocs brand | Partner footwear read | Read |
|---|---|---|---|---|---|---|
| Sales growth (cc) | | | | | | |
| DTC vs wholesale growth | | | | | | |
| Americas / US growth | | | | | | |
| Gross-margin change ex one-offs (bps) | | | | | | |
| Tariff and FX handling (pricing, sourcing) | | | | | | |
| Guide action | | | | | | |

### BIRK8c. Attribution test — the claim ledger (owned here)

For every driver Birkenstock cites this quarter, fill one row:

| Birkenstock claim | Credit / blame | If true, we should see… | Peer evidence | Partner evidence | Third-party evidence [3P] | Size check | Verdict |
|---|---|---|---|---|---|---|---|

Verdicts: **INDUSTRY** · **COMPANY-SPECIFIC** · **MIXED** · **UNTESTED** (say what would settle it and when).

**Standing claims to carry each print (seeded from FY26; all UNTESTED until run):**
1. **Growth is limited by supply, not demand.** Settled by BIRK2 (inventory stages, units vs capacity, growth as plants ramp).
2. **Youth and sporting-goods partners are selling out 20%+.** Should see: the partners' footwear sales and inventory healthy, Birkenstock named as a winner. Partners cutting footwear inventory = sell-in risk.
3. **Margin pressure is FX and tariffs only.** Size check: does the bridge leave a residual after FX, tariffs and the named items? A residual is mix, cost or promotion.
4. **Closed-toe demand is broad-based.** Compare with UGG's and Crocs' clog and closed-toe commentary in the same quarter; a peer weakening while Birkenstock grows = share gain; both weakening = category turn.
5. **Full-price sell-through above 90%.** Check for Birkenstock in partner promotions and resale-price data [3P].
6. **China is a high-ASP growth market.** Compare with Deckers' and On's China commentary and with marketplace pricing [3P].

---

## BIRK9. Guidance vs the Three-Year Plan (complement — annotations to core 3e)

Core 3e renders the guidance tables. Add:

**(a) Implied remaining-quarter math.** FY guide minus year-to-date actuals gives the implied final quarter(s) for revenue and adjusted EBITDA; compare with the same quarter last year and state the margin the guide implies.

**(b) Reported vs constant currency.** For every guide line, record the FX assumption (bps and the rate if given). A raise in cc with an unchanged reported range means FX absorbed it.

**(c) Plan tracker:**

| Line | FY26–FY28 plan (Reference Anchors) | Current FY guide | YTD actual | Gap | Direction since last print |
|---|---|---|---|---|---|
| Revenue growth, cc | | | | | |
| Adjusted EBITDA margin | | | | | |
| Adjusted EPS growth vs revenue growth | | | | | |
| Capex | — | | | | |
| Owned stores | — | | | | |
| Net leverage | — | | | | |

**Reads:**
- **A guide at the plan's floor, reported margins inside the 30%+ floor only through "ex FX" framing,** is a miss on the plan — say so.
- **Adjusted EPS growth ≈200 bps above revenue growth** relies on buybacks as well as margins; split EPS growth into operating profit, finance cost, tax and share count (core 3g).
- **The FY27 guide (Dec 10, 2026)** is the first full-year test of the plan after the capacity additions; record the cc growth, the margin and the FX assumption against the plan.

---

## BIRK10. BIRK-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list. Items with owners elsewhere: FX and tariffs → BIRK6; buybacks and L Catterton → BIRK7; distributor conversions → BIRK5.

- **Trade policy.** US tariffs on EU goods (rate and legal basis after the IEEPA ruling); any refund claim; Section 122 expiry or replacement.
- **Capacity events.** Plant openings, delays, labor availability and wage settlements in Germany; energy costs.
- **IP and copies.** Court rulings, enforcement actions, marketplace clean-up.
- **Distribution.** New or exited partners, marketplace policy (Birkenstock left Amazon in 2017 [3P]), distributor takeovers.
- **Governance.** Board changes as L Catterton's stake falls; related-party dealings with L Catterton or LVMH-affiliated entities.
- **Disclosure changes.** New or dropped metrics (closed-toe share, sell-through, same-store sales), segment changes.

If none surface, write "no BIRK-specific overlay items this quarter."

---

## BIRK11. BIRK-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Growth vs capacity — cc growth vs plan; SUPPLY-CONSTRAINED / BALANCED / DEMAND-LIMITED | | | BIRK1 / BIRK2 |
| 2. Brand heat — EARNED / ALLOCATED / SOFTENING | | | BIRK3 |
| 3. DTC and owned retail — stores vs plan; same-store sales | | | BIRK4 |
| 4. Category and region broadening — closed-toe share; APAC like-for-like | | | BIRK5 |
| 5. Margin quality — price recovery vs FX and tariffs; reported adjusted margins vs the 30%+ floor | | | BIRK6 |
| 6. Capital and ownership — leverage vs target; buybacks; overhang | | | BIRK7 |
| Complements (modifier) — guide vs plan; claim-ledger verdicts that overturned a management explanation | | | BIRK8 / BIRK9 |

**The standing synthesis question (owned here):** is Birkenstock still a demand-exceeds-supply brand whose margins are temporarily taxed by the dollar, or a brand whose growth is settling toward its capacity additions while FX becomes a permanent margin reset? A quarter with cc growth in range, lean finished goods, partners selling through and price recovering the FX gap supports the first. Growth at the floor with inventory building and margins defended only on an "ex FX" basis supports the second, regardless of the headline beat.

**Language log (owned here):** track wording and airtime on "capacity constrained by design", "supply, not demand", "full-price sell-through", "brand heat", "white space", "steady margins", "ex FX and tariffs", and the plan's 13–15% / 30%+. Flag softening or hardening. Core 3h cites this log.

**Close (2–3 sentences):** the constraint verdict, the price-vs-FX margin read, and the single open test to carry into the next print.

---

## Filing Watch (filing pass only — `filing-check.md` F-6; not rendered in the earnings report)

Birkenstock files no 10-Q. The filing pass runs on the **20-F** (annual) and on any 6-K that carries interim financial statements.

| Watch item | Where it sits in the filing | Feeds | What would change the read |
|---|---|---|---|
| Segment adjusted EBITDA by segment; Corporate / Other | Segment note | BIRK1 | A segment margin falling while its revenue grows |
| Inventory by stage (raw materials, WIP, finished goods); write-downs | Inventory note | BIRK2; 3f-2 | Finished goods growing faster than revenue = the constraint story weakens |
| PP&E additions by class; plants; useful lives | PP&E note | BIRK2; 3c-2b forensic depreciation | A useful-life extension; capex shifting from plants to stores |
| Leases: liabilities, right-of-use depreciation, interest, leases not yet commenced | Leases note | BIRK4; 3f-3; 3c-2b | Lease liabilities outgrowing owned-retail revenue |
| Goodwill and brand intangible; impairment test headroom | Intangibles note | Appendix ROIC memo | Reduced headroom |
| Major shareholders; related-party transactions (L Catterton, LVMH-affiliated) | Item 7 | BIRK7 | Board or control changes as the stake falls |
| Share-based compensation; share count; buybacks and cancellations | Equity note | BIRK7; 3g-3 | New equity plans that change the dilution pace |
| Debt, notes terms, covenants, embedded derivatives | Financial liabilities note | BIRK7; 3f-4 | Refinancing costs; covenant tightness |
| Risk factors vs the prior 20-F | Item 3D | F-3 | New language on capacity, IP, tariffs, concentration |

---

## Appendix: IOMA & ROIC Conventions, Trend Charts, Valuation Hook & Durable Franchises

**IOMA conventions for BIRK (owned here):**
- **Default: "IOMA (Adj EBIT, derived)"** = Δ(adjusted EBITDA − D&A) ÷ Δ revenue, YoY, on reported euros. Label it in the scorecard and 3c-1. Reason: the company publishes no adjusted EBIT, and both the factory build and the store rollout (rent under IFRS 16) sit in D&A, which EBITDA leaves out.
- **Beside it, "IOMA (Adj EBITDA)"** — the guided basis — so the two can be compared with the company's own framing. Show the GAAP-equivalent (profit from operations) as the memo.
- **Strip an IEEPA tariff refund** from both periods if one is booked (Definitions). **Never strip FX or ongoing tariffs.** Management's ex-FX and ex-tariff IOMA may be recorded as context, labelled, and never scored.
- **Reading:** compare with the prior-year adjusted EBIT margin; below it = growth is diluting the margin (FY26: FX and tariffs); above it = leverage. Use the core 3c-1 bands only once FX is stable YoY.
- **Forward IOMA** from the guide: guided adjusted EBITDA less prior-year, over guided revenue less prior-year (reported); add the EBIT version when management gives a D&A or capex-driven depreciation steer.
- **n/m** when the YoY revenue change is under ≈3% of revenue (Q1 is the small quarter — check).

**ROIC conventions:** **trailing twelve months** (seasonal). Under the core operating approach, the 2021 buyout's purchase accounting (goodwill and the Birkenstock brand intangible) dominates invested capital and holds ROIC low by construction. Add one memo row, **"ROIC ex buyout goodwill and brand intangible"**, so the return on the operating business is visible; score the headline, read the memo for the trend. Lease liabilities are interest-bearing under IFRS 16 and stay out of non-interest-bearing current liabilities per the core build. FX is not a one-time item.

**Burry's ROIC (IFRS adjustments):** treat IFRS 16 lease liabilities for stores, offices and warehouses as the "operating leases" term (subtract them from Total Capital) and do **not** deduct their principal in the numerator — right-of-use depreciation and lease interest already sit in net income, which plays the role of rent. Deduct principal only for leases that are economically financing of owned assets (e.g. plant equipment), if separately disclosed. Interest income is small; the notes and the embedded-derivative and ASR marks are below-the-line one-offs per the core list. Dilution pace: share-based compensation is small; establish it on the first run if the register has no BIRK row (gross of withholding; L Catterton sales are not issuance and the company redemptions are buybacks, so neither enters the pace).

**Operating trend charts (adds to the core 2b grid, after the standard items):** revenue in constant currency (`notes`: FX gap) · Americas / EMEA / APAC revenue (YoY, cc in `notes`) · B2B and DTC revenue (YoY) · adjusted EBITDA (margin; the guided basis) and derived adjusted EBIT (margin) · inventory (`secondary` `yoy`) · owned stores (`fmt` `ratio`, `table_unit` "stores"). Five quarters each from the releases; derive Q4 from the full year minus nine months and label it derived. The trend file is in euros (`currency` `EUR`).

**Valuation hook (for the universal valuation module):** StockAnalysis ratios are taken as published; note that EPS is in euros and the share in dollars. Add net debt / adjusted EBITDA (company definition) and FCF-after-leases yield, labelled derived. When L Catterton sells, note the offering price against the then-current multiple.

**Named durable franchises (Waymo/TPU precedent — track explicitly every quarter):** Arizona, Boston, Madrid, Gizeh, Mayari, Milano; closed-toe lines (Boston and non-Boston clogs, Naples, Utti, Lutry); Birkenstock 1774; Birkenstock Professional; owned retail; partners DICK'S Sporting Goods / Foot Locker, Journeys (Genesco), Zalando, JD Sports, Nordstrom; peers Deckers (UGG, HOKA), Crocs (Crocs, HEYDUDE), On, Dr. Martens, Nike; owners L Catterton and Financière Agache. New silhouettes, collaborations, colorways and individual store openings rotate — capture those at runtime only.
