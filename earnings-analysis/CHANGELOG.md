# Earnings Analysis Skill — Update Changelog

Most recent updates first.

## 2026-12-09 (latest) — Thesis notes module (`modules/thesis.md`, TH-1–TH-7)

Per Yi: he will start writing his own thoughts and thesis on some stocks. It is not a required section. When he asks to add his notes, they go into the quarterly earnings report, **at the top**, and every time new information comes out (an earnings release, a 10-Q / 10-K, a conference transcript) the skill checks whether what he wrote still holds.

- **Storage (TH-1).** One file per company, `<TICKER>_Thesis.md`, in the company folder next to the reports (same pattern as `<TICKER>_Incentives.md`). It holds Yi's notes verbatim, with permanent IDs (T1, T2 …), dates, edit history and a Retired list, plus a drafted **Test** per note (holds if / breaks if / evidence / horizon; Yi's own break conditions quoted verbatim). It holds no verdicts, so scheduled passes can read it without writing to it.
- **Adding notes (TH-2).** "add my notes to [company]": save the notes, draft the tests and show them to Yi, run the check, and insert `# 0. Thesis Check` at the top of the latest quarterly report (the `.md` edited, the `.html` rebuilt with the same CSS and token replacement). Nothing else in that report changes; older reports stay as written. With no report yet, a standalone check is written.
- **Tests (TH-3).** The narrowest test that fits Yi's words. Valuation notes are tested on StockAnalysis figures; notes that rest on management's explanation are tested the claim-check way (management's account is a hypothesis), using what the report and its modules already hold.
- **Verdicts (TH-4).** Confirmed / Holds / Strained / Broken / Untested, as badges. The evidence decides in both directions, Broken and Strained are stated in the first line, one quarter against a multi-year note is Strained unless the note's own break test is met, and a dated horizon that passes is Broken.
- **Placement (TH-5).** The Thesis Check opens the report, above the Step 0 document check and Company Context: status line, status table (changed verdicts first), then one block per note (Yi's words, verdict, for, against, since the last check, next test). Written last, rendered first. Added to the single-home exceptions.
- **Between prints (TH-6, TH-7).** The earnings run does the full check. The filing pass opens F-8 with a check of the notes the filing bears on, and a changed verdict also gets an F-8 row. Conference / investor-day transcripts, 8-Ks and other primary documents: "thesis check on [company]" writes `<TICKER>_<YYYY-MM-DD>_Thesis_Check.html`. The previous verdict is read back from the newest report, addendum or check file.
- **Wiring.** `SKILL.md`: description triggers ("add my notes to [company]", "thesis check on [company]"), Pre-Revenue Mode note, Step 0a item 9 and Step 0 report bullet, a "Thesis Check" section before Step 1, Output Format, an Optional modules table, a Pass modules row, routing step 7, output order, single-home exceptions, Filing Pass paragraph, Notes. `modules/filing-check.md`: ownership-map row, F-8 opening, addendum order. `modules/prerev.md` D-0: the Thesis Check opens both report orders.
- **Not changed:** the Conference transcript study guides scheduled task does not run thesis checks; conference transcripts are checked on request ("thesis check on [company]") until Yi decides otherwise.
- Files: `modules/thesis.md` (new), `SKILL.md`, `modules/filing-check.md`, `modules/prerev.md`, `CHANGELOG.md`.

## 2026-12-09 — lululemon and Birkenstock modules (`modules/lulu.md`, `modules/birk.md`)

Per Yi: create earnings-analysis modules for Lululemon and Birkenstock. No priorities were dictated for either, so the pillars below were proposed by Claude and are pending Yi's pruning review.

- **lululemon (`lulu.md`, LULU0–LULU11 + Document Set, Filing Watch, Appendix).** Built the day after the Q3 2026 print (Dec 8, 2026: revenue −9%, Americas comps −19%, footwear exit announced, the new CEO's first call).
  - Pillars: LULU1 regional scoreboard in the 3d slot (segment income and corporate expense from the 10-Q; revenue minus comp = growth bought with stores) · LULU2 Americas bottoming ladder A0–A4 (two-year stacks, markdowns, e-commerce vs stores, Canada as a control) · LULU3 the CEO's dated plan on a ladder with a slip log (footwear exit, SKU cuts spring 2027, 30-week concepts winter 2027, 70 / 60 / ≤50-week development cycle) · LULU4 China Mainland PRODUCTIVE / STORE-LED / SLOWING on constant-dollar comps · LULU5 Rest of World EARNING / EXPANDING ONLY / RETRENCHING · LULU6 cost reset (gross-margin bridge ex refunds, corporate expense, inventory units, refund ledger) · LULU7 capital and governance (buybacks vs FCF, Wilson settlement, Elliott).
  - Complements: LULU8 claim ledger vs Nike, Athleta, Amer, On, Abercrombie, Anta / Li Ning, with Alo / Vuori only as labelled third-party data; LULU9 refund-stripped guide, guide-cut decomposition and a 2027 reset tracker; LULU10 3j prompts; LULU11 replaces core Step 4.
  - Rules: IEEPA refunds (≈$220M received in Q2–Q3 2026, ≈$10M left), proxy-contest costs and footwear-exit charges are one-time and stripped before grading. "IOMA (GAAP, ex one-time)" is the default and is read as a **decremental margin** while revenue falls (Q3 2026 ≈115% ex-refund); IOMA (Adj) beside it once the company's new adjusted figures exist. ROIC on TTM with a lease-adjusted memo row. The 10-Q is required for segment income (usually filed with the release).
- **Birkenstock (`birk.md`, BIRK0–BIRK11 + Document Set, Filing Watch, Appendix).** Seeded from Q3 FY26 (to Jun 30, 2026); the first run is Q4 FY26 on Dec 10, 2026, with the FY27 guide.
  - Pillars: BIRK1 segment × channel scoreboard (segment adjusted EBITDA is annual, from the 20-F) · BIRK2 growth vs capacity — tests the "supply, not demand" claim against units vs ASP, inventory build and the plant ramp; SUPPLY-CONSTRAINED / BALANCED / DEMAND-LIMITED · BIRK3 brand heat EARNED / ALLOCATED / SOFTENING · BIRK4 DTC and owned retail · BIRK5 closed-toe and APAC broadening, distributor conversions stripped · BIRK6 margin quality — price recovery against FX and tariffs · BIRK7 leverage, buybacks from L Catterton, overhang.
  - Complements: BIRK8 claim ledger vs Deckers (`deck.md`; quarters line up one-for-one), Crocs and the channel partners (`dks.md`, Journeys, Zalando, JD); BIRK9 three-year plan tracker (FY26–FY28: 13–15% cc, 30%+ adjusted EBITDA margin, EPS ≈200 bps above revenue); BIRK10 3j prompts; BIRK11 replaces core Step 4.
  - Rules: FX and ongoing tariffs are recurring costs for a euro-cost, dollar-revenue manufacturer and are never stripped; management's "ex FX and tariffs" margins are recorded, never graded. An IEEPA refund, if booked, is one-time. IFRS 16 puts rent below EBITDA, so the default is "IOMA (Adj EBIT, derived)" = adjusted EBITDA − D&A, with IOMA (Adj EBITDA) beside it. ROIC adds a memo row ex the 2021 buyout's goodwill and brand intangible. Burry's ROIC treats IFRS 16 store leases as operating leases. No 10-Q: the annual blocks and the filing pass use the 20-F.
- **Reference Anchors** for both were seeded from web copies of the EDGAR documents plus third-party call renderings; [Call-3P] and [3P] items are marked for re-verification on the first full run.
- **Also:** `SKILL.md` — Birkenstock row (between Aurora and Broadcom) and lululemon row (between Kodiak AI and Marvell) in the company table; LULU8a and BIRK8a added to the Step 0a peer-document examples; both added to the Filing Pass list of modules with a Filing Watch block. `modules/deck.md` DECK7a — the Birkenstock row now points to `birk.md` and notes the quarter alignment.
- **Open item for Yi (pre-existing, found while registering):** the company table routes Oscar Health to `modules/oscr.md`, but that file is not in the skill folder.
- Files: `modules/lulu.md` (new), `modules/birk.md` (new), `SKILL.md`, `modules/deck.md`, `CHANGELOG.md`.

## 2026-12-08 — Tesla module (`modules/tsla.md`, TSLA0–TSLA12 + Filing Watch + Appendix)

Per Yi: write an earnings-analysis module for Tesla. No priorities were dictated, so the pillars below were proposed by Claude and are pending Yi's pruning review.

- **Organizing idea: core vs bets.** Vehicles, energy and services are graded ex one-time items; FSD, Robotaxi / Cybercab, Optimus, SI compute, AI silicon and Terafab are graded on stage ladders and dated targets; TSLA7 asks whether the core's gross profit is funding the bets from operating cash flow.
- **Eight proposed pillars.** TSLA1 vehicle engine in the core 3d slot (per-unit economics, region, own-fleet additions, HEALTHY / HOLDING / ERODING on automotive gross margin ex credits ex one-time) · TSLA2 energy storage (ex-refund margin, RPO vs capacity, Megafactory ladder, SpaceX share; EXPANDING / HOLDING / COMPRESSING) · TSLA3 FSD monetization (paid users on the CEO-award definition, deferred-revenue roll-forward, approvals ladder G0–G4) · TSLA4 Robotaxi market ladder R0–R5 and Cybercab ladder C0–C5; the Waymo comparison is cited from Yi's Robotaxi Rollout Tracker, never rebuilt · TSLA5 Optimus ladder O0–O6 · TSLA6 SI compute, AI5 / AI6 and Terafab ladder F0–F6 with semiconductor and memory cross-reads · TSLA7 funding test (operating-income bridge, core gross profit vs opex and capex, FCF quality; SELF-FUNDED / STRETCHED / BORROWING) · TSLA8 SpaceX related-party ledger, merger special committee, CEO-award operational milestone scoreboard with the 10-Q "probable" assessments.
- **Complements (pending pruning):** TSLA9 claim classification (formal guidance / dated target / aspiration), timeline slip log and claim ledger with eight standing claims seeded from Q3-26; peers BYD, Alphabet (tracker verdict), Panasonic and LGES as cell-supplier evidence; TSLA10 capex guide path and outlook wording log; TSLA11 3j prompts; TSLA12 replaces core Step 4.
- **Rules (Definitions).** Tariff-refund rule: IEEPA refunds in cost of revenue and refunds owed to energy customers are one-time items, stripped before any margin is graded (Q3-26 net ≈+$447M against $718M of operating income). Warranty rule: roll-forward "pre-existing" changes recur; called-out program adjustments with an amount are one-time. Non-GAAP excludes SBC, digital-asset and SpaceX marks but still includes the refunds. Own-fleet vehicles are not deliveries.
- **Conventions (Appendix).** "IOMA (GAAP, ex one-time)" default (no adjusted operating income) with an Adj EBITDA variant; n/m while YoY revenue change is under ≈2%, leading with the TSLA7 bridge. ROIC: refunds and quantified warranty items removed; digital assets and the SpaceX stake excluded from invested capital; "ex construction in progress" and "ex regulatory credits" rows. Burry's ROIC: marks removed from OE; cyclical adjustment computed on automotive gross margin, not consolidated operating margin; dilution pace on broad equity comp with the CEO awards as a separate 3g-3 memo line. Trend-chart additions and a KPI grid (deliveries, inventory days, GWh, FSD paid users).
- **Document set.** The Quarterly Update (8-K Ex. 99.1) satisfies the shareholder-letter rule; the EDGAR copy is text-extractable. The 10-Q is required for TSLA1–TSLA3 and TSLA8 ("pending 10-Q" otherwise; core stop rule unchanged).
- **Reference Anchors** seeded from the EDGAR copies of the Q3 2026 Update and 10-Q, plus third-party renderings of the Oct 21 call and reports of the Dec 3 annual meeting; [Call], [AGM] and [3P] items are marked for re-verification on the first full run.
- **Interpretations for Yi to confirm:** the automotive-level cyclical adjustment in Burry's ROIC; keeping the CEO awards out of the dilution pace; treating digital assets and the SpaceX stake as non-operating in 3c-2 invested capital.
- **Also:** `SKILL.md` — Tesla row in the company table (between Synopsys and TSMC); `tsla.md` TSLA9a added to the Step 0a peer-document examples; the Filing Pass list of modules with a Filing Watch block now includes `att.md` (missed in the Dec 7 rewrite) and `tsla.md`. `modules/spcx.md` SX8 — the Tesla row now refers to the special committees and cross-checks with `tsla.md` TSLA8.
- Files: `modules/tsla.md` (new), `SKILL.md`, `modules/spcx.md`, `CHANGELOG.md`.

## 2026-12-07 — AT&T module rewritten for the 2026 segment structure (`modules/att.md`)

Per Yi, after the Q3 2026 run flagged the module as stale: rewrite the AT&T module to reflect AT&T's new reporting.

- **Why.** From 1Q26 AT&T reports Advanced Connectivity (with Consumer and Business supplemental splits), Legacy (copper, direct costs only) and Latin America (Mexico, held for sale from 30 Sep 2026). Mobility / Consumer Wireline / Business Wireline are gone, and the Mobility supplemental ended with 3Q26. Four Reference Anchors were stale: the ~30M fiber passings target, the >40% Mobility EBITDA service-margin threshold, 3–4% Mobility service growth, and the Business Wireline decline.
- **New structure (A1–A11, plus Definitions, Reference Anchors, Filing Watch and Appendix):**
  - A1 AC scoreboard in the 3d slot, with the D&A share of ΔAC operating income (copper-era depreciation run-off test), AC segment IOMA and pace against the 2026 AC floors.
  - A2 wireless rows on telecom T1–T3. The EBITDA service margin switches to an AC Consumer proxy from 4Q26.
  - A3 fiber and Internet Air rows on T6–T7: locations reached split into Owned & Operated vs Fiber Ventures, a revenue-per-connection check, and a VOLUME + PRICE / VOLUME ONLY / MIX-DILUTED / SLOWING verdict (falling ARPU counts as volume only unless mix is proven).
  - A4 Business inside AC, with a derived Business Wireline continuity proxy through FY2027.
  - A5 (new) Legacy run-off: cost-out ratio, wire-center decommissioning ladder against the end-2027 target, approvals, copper monetization. Verdict AHEAD / ON PACE / LAGGING / AT RISK.
  - A6 leverage, FCF and capital returns on core 3f / 3g: subsidiary preferreds as a debt-like memo, buybacks against FCF after dividends, receivable sales, and an asset-proceeds ledger.
  - A7 (new) portfolio, spectrum and network ledger: EchoStar spectrum in-service timing, Lumen fiber and the GIP / CPP fiber JV, Mexico sale, satellite JV.
  - A8 competitive table against same-quarter Verizon and T-Mobile primary docs, with comparability rules. It replaces the old "use your knowledge" line, which conflicted with Source Discipline.
  - A9 FY and multi-year guidance annotations: implied remaining-quarter maths, "upper portion" reading rule, AC forward-IOMA proxy, raise-reason attribution check.
  - A10 AT&T prompts for the core 3j sweep.
  - A11 bottom line with five pillars and a standing synthesis question. It replaces core Step 4 and telecom T9.
- **Conventions (Appendix).**
  - IOMA (Adj OI) default, with IOMA (Adj EBITDA) always beside it; lead with EBITDA when D&A run-off exceeds ~25% of ΔAC operating income.
  - ROIC: an "ex-spectrum not yet in service" row and an "ex-employee separation" memo row (separation stays in as recurring under the core test).
  - Burry's ROIC: subsidiary preferreds in Total Capital; forensic amortization triggered by the 3–7 vs 3–5 year contract-cost period change.
  - Added trend charts; durable named franchises.
- **Reference Anchors** reseeded from the Q3 2026 primary documents (release, schedules, trending schedule, 10-Q, transcript).
- **Also:** `telecom.md` bottom-line references updated from `att.md` A8 to A11. `SKILL.md`: the AT&T routing row now describes the module, and `att.md` A8 is added to the Step 0a peer-document examples.
- **Open item for Yi:** the dilution pace of 0.5% proposed in the Q3 run is not yet installed in `dilution-register.md` (VZ 0.25% and TMUS ≈0.6% also proposed).
- Files: `modules/att.md` (rewritten), `modules/telecom.md`, `SKILL.md`, `CHANGELOG.md`.

## 2026-12-04 — Burry's ROIC (core 3c-2b)

Per Yi: add Michael Burry's "Fully Adjusted ROIC" (from his Cassandra Unchained Substack) to the ROIC calc, labelled Burry's ROIC.

- **New 3c-2b**, which runs whenever 3c-2 runs and renders directly under the 3c-2 table. Formula: (OE − Interest Income − Capital Lease Payments − Other Expense) ÷ (Total Capital − Operating Leases − Net Cash + Other Capital).
- **Numerator:** OE = (net income + stock compensation ± company-specific items) ÷ (1 + dilution pace). This is Burry's definition (net income + stock comp − cost of dilution ± distorting items) with Yi's method for the dilution cost. Buybacks play no part: they are capital allocation, not owners' earnings. Company-specific items are the 3c-2 one-time items, after tax. From OE the build deducts non-operating interest income (after tax), finance-lease principal (3g-2) and Other Expense. Other Expense is a normalized-tax adjustment (normalized rate × GAAP pre-tax income − booked tax) plus, only where triggered, forensic depreciation for useful-life extensions, forensic amortization for capitalized software and contract costs, and a cyclical adjustment to the seven-year mid-cycle operating margin, each after tax. Modules can add their own items.
- **Dilution pace:** the company's general equity-compensation dilution in % per year. It is established from guidance checked against two to three fiscal years of 10-K history: gross shares delivered under equity compensation ÷ shares at the start of the year, before tax withholding, with acquisitions, partner warrant conversions, offerings, at-the-market sales and convertible conversions excluded. The pace is set as a round figure and stored in the new `modules/dilution-register.md`. It is reviewed annually in the filing pass (F-7) instead of being recomputed from each quarter's issuance. Runs can't edit the skill, so a run that sets a pace ends the report with a register row for Yi to install.
- **Revisions the same day:** (1) after Yi supplied Burry's OE footnote, a floored "SBC true-up" proxy was replaced with a buyback-priced offset cost; (2) Yi then replaced that with the stored-pace divisor above, because buybacks are how owners spend money, not what they earn.
- **Denominator:** total capital (debt including all lease liabilities, plus equity including NCI) − operating lease liabilities − freely deployable net cash (Burry's key rule: restricted, regulated, customer, operational and crypto balances stay in capital) + other capital (purchase obligations, take-or-pay commitments and leases not yet commenced from 3f-3; customer float, settlement assets and loans held for settlement). A double-count guard means a balance is added only when Total Capital does not already carry it.
- **The read is the gap to the 3c-2 ROIC**, with one line naming the two biggest gap items. The 3c-2 interpretation bands apply.
- **Exceptions:** pre-revenue mode and the financials exception (n/a where ROE replaces ROIC; payments, brokerage and crypto platforms still run it); n/m when book equity distorts the capital base; Burry's own published figures are never inputs.
- **Interpretations, for Yi to confirm:** the pace is counted gross of tax withholding, because net settlement is an issue plus a buyback; only finance-lease principal is deducted, because the interest is already in net income; the whole operating lease liability is subtracted, not only the long-term part; restricted cash and crypto are kept out of Net Cash rather than added a second time. OE being net-income based (interest expense stays in) is confirmed by Burry's definition.
- **Also:** the 3c intro, the module-precedence line in 3c-2, the Output Format line and Notes point to 3c-2b. The scorecard is unchanged; its ROIC row stays on 3c-2.
- Files: `SKILL.md`, `modules/dilution-register.md` (new), `modules/filing-check.md` (F-7 dilution pace review), `CHANGELOG.md`.

## 2026-12-04 — Required 10-Q / 10-K disclosure blocks (in SKILL.md since 2 Dec), filing pass and proxy pass

Per Yi: bring the 10-Q / 10-K into the skill for a fuller picture than the release and the call give; make the filing-only disclosures required for every company; add a proxy watch for management incentives.

- **Ten required disclosure blocks in core Step 3**, for every company and every mode: 3a-2 revenue detail (splits, RPO with the 12-month share, RPO vs management's backlog, deferred revenue); 3b-2 taxes, investments and other income, Level 3 assets; 3d-2 customer concentration; 3d-3 segment note detail; 3f-2 inventory breakdown; 3f-3 commitments and off-balance-sheet structures; 3f-4 debt detail; 3g-2 cash flow detail (finance-lease principal, free cash flow after lease principal, lease-adjusted capital formation); 3g-3 shares, dilution and buybacks (actual share roll-forward from the equity statement checked against Yi's dilution assumption, forward stock compensation, anti-dilutive shares, monthly buyback table); 3j-2 legal, related-party and subsequent-event notes.
- **One sourcing rule** at the top of Step 3: the period's own filing if filed → the release, presentation and call → the latest filed 10-Q / 10-K, labelled with its period. Annual-only disclosures carry the 10-K figure. Existing section letters are unchanged, so module references hold.
- **Step 0a item 8:** check whether the period's filing is out and fetch it; never blocks.
- **Pre-revenue mode:** the blocks run in both modes; D-7 and D-9 remain the home for cash flow, funding, shares and dilution.
- **3j:** the customer-concentration prompt now covers customer dynamics only; the figures live in 3d-2.
- **New shared module `modules/filing-check.md`** (F-0 to F-9). Filing pass, run when the 10-Q / 10-K lands: reconciliation to the release and call, refresh of the required blocks, residual filing-only numbers, wording changes against the prior filing, insider plans and exhibits, the company Filing Watch, the annual extension, and a verdict on what changes in the earnings report. Proxy pass (F-9), run once a year: pay mix (performance vs tenure), bonus criteria, cash vs stock split, equity conditions, changes against the prior proxy, alignment facts, and a five-line incentive card. Outputs: `<TICKER>_<PERIOD>_Filing_Addendum.html`, `<TICKER>_<FY>_Proxy_Incentives.html`, `<TICKER>_Incentives.md`.
- **Filing Watch blocks** added to the first four modules: `orcl.md` (OR-FW), `amzn.md` (AMZN-FW), `afrm.md` (AFRM-FW), `cohr.md` (CO-FW). Each row maps a filing note to the module section it feeds. Filing pass only; not rendered in the earnings report.
- **`SKILL.md`:** Filing Pass and Proxy Pass section, pass-module routing table, Step 1 line quoting the incentive card, shortened description with the two new triggers ("run filing check on [company]", "run proxy check on [company]").
- **Open item (flagged to Yi):** the routing table lists `modules/oscr.md`, but that file is not in the installed skill.
- Files: `SKILL.md`, `modules/filing-check.md` (new), `modules/orcl.md`, `modules/amzn.md`, `modules/afrm.md`, `modules/cohr.md`, `CHANGELOG.md`.

## 2026-12-03 — Valuation module: ratios from StockAnalysis (S&P Global Market Intelligence)

Per Yi: the valuation section uses StockAnalysis's numbers, which are sourced from S&P, instead of calculating ratios in the run.

- **New data rule.** Every ratio and market figure in `modules/valuation.md` is copied as published on StockAnalysis.com, with its label and date; no price ÷ EPS, EV build or yield arithmetic. Statistics page for V1–V4 (US `stocks/<ticker>/statistics/`, non-US `quote/<exchange>/<code>/statistics/`), ratios page for V5 history. WebFetch first; Yi's Chrome (his StockAnalysis subscription) for gated views.
- **Freshness check.** The ratios page's "Last updated" date and "Current" period show whether S&P has absorbed the print; if not, trailing ratios are labeled "TTM through <prior quarter>", never recomputed.
- **Basis stated once:** S&P definitions — trailing PE on reported earnings, S&P EBITDA / FCF / debt; forward figures labeled [3P consensus]. Gaps shown as "n/a (StockAnalysis)", never filled by calculation.
- **Sections rebuilt on StockAnalysis labels.** V1 scorecard (PE, Forward PE, PEG, PS, Forward PS, PB, P/FCF, EV / EBITDA, EV / Sales, FCF Yield, Dividend Yield, Shareholder Yield, Net Cash Per Share; loss-makers read on PS / EV / Sales). V2 net cash and leverage from the page, with any gap to core 3f named, not reconciled by arithmetic. V3 reported-vs-adjusted note, PEG and 3-year EPS growth forecast, P/FCF beside PE in place of the computed FCF conversion. V4 dividend and buyback lines as published, cross-checked against 3g's diluted share change (3g governs). V5 own-history range from the ratios page (no averages) and a same-day StockAnalysis peer table instead of peer multiples from memory.
- **Not taken from StockAnalysis:** ROIC / ROE (ROIC stays core, primary documents only), core-section company figures, price targets and "Fair Value" fields.
- **Precedence.** Module-specific valuation lines keep their own rules: `abnb.md` ABNB2a (j), the `snps.md` and `model-lab.md` hooks, `prerev.md` D-11. Those modules are not changed here.
- **Files:** `modules/valuation.md` rewritten; `SKILL.md` — Source Discipline gains a StockAnalysis bullet, valuation routing row notes the source; `CHANGELOG.md`.

## 2026-12-02 — Coherent Corp. module (`modules/cohr.md`, CO1–CO13 + Appendix)

Per Yi: create a COHR module covering what everyone is watching plus his own list — NPO / CPO adoption; revenue and operating income growth across downstream industries; supply chain tightness; LTAs; transceiver market growth and position; product roadmap. He reviewed the proposed outline first and asked for all sections to be added.

- **Six pillars, as dictated.** CO1 end-market scoreboard in the core 3d slot (Datacenter, Communications split into scale-across and telecom, Industrial sub-market ledger, segment profit and segment IOMA from the 10-Q, with a reconciliation test on the call's sub-line growth rates); CO2 transceiver engine (speed-node table, growth-vs-InP-capacity lag test); CO3 CPO / NPO / PhotonLink stage ladder A0–A5 by lane (scale-out CPO, scale-up CPO, NPO on InP, NPO on VCSEL, chip-to-chip) with a slip log; CO4 supply tightness (InP output index, sites, internal / external mix, substrates, inventory read, four-level verdict, oversupply watch); CO5 LTA ledger (commitment classification, booked-out wording log, contract-liability trace, co-funding ratio); CO6 product roadmap ledger R0–R4.
- **Street complements proposed by Claude, kept by Yi on review:** CO7 funding chain (self-funding and co-funding ratios, subsidiary-level debt, usable liquidity vs headline cash, payback test); CO8 gross-margin bridge to the 45% target (glide path, management's four ranked drivers each with a proxy, depreciation test); CO9 targets ledger (every dated commitment converted to a fiscal quarter, required-pace arithmetic, re-basing detection); CO10 cross-examination on the claim-check method (Lumentum, InnoLight and Eoptolink required; copper, supplier, customer and Industrial lenses) with nine standing claims seeded from the Q1 FY27 call.
- **Conventions.** Growth graded pro forma (aerospace and defense, Munich tools divested). Datacenter vs Communications dollars are never back-solved from the call's growth rates. "IOMA (non-GAAP)" default; segment IOMA on 10-Q segment profit; forward IOMA on implied operating income (revenue × gross margin − operating expenses). ROIC: restructuring and integration costs treated as recurring; ex-goodwill row; ex-construction-in-progress row when disclosed. Four charts added to the 2b grid. CO13 replaces core Step 4.
- **Document note.** New "Coherent Document Set" block: the 10-Q / 10-K is required for CO1, CO5 and CO7 (segment profit, contract liabilities, debt facilities, concentration). If not filed at print time those parts are marked "pending 10-Q"; the core stop rule is unchanged.
- **Link to peer tracking.** Yi's three standing optics reads (copper vs optics in scale-up; optics growth across Coherent, Lumentum and others; Western vs Chinese transceiver sales) live in the peer-tracking dashboard's photonics group, not in this module. CO3 and CO10 cite their latest verdicts.
- **Reference Anchors** are seeded from SEC web copies of the Q1 FY27 release and 10-Q, and from two third-party renderings of the Q1 FY27 call. Every [Call] item is marked for re-verification on the first full run. Open items: the Datacenter (+85%) and Communications (+84%) YoY rates do not reconcile to the reported segment rate (+79.1%); whether the $20B PhotonLink LTA is a binding minimum or a forecast; FY26 10-K customer concentration and segment profit (third-party readings); the jurisdiction of the two new subsidiary credit facilities.
- **Files:** new `modules/cohr.md`. `SKILL.md`: Coherent row in the company table (between Chime and Deckers); `cohr.md` CO10a added to the Step 0a peer-document examples. No other module changed. Follow-up not done here: `mrvl.md` and `avgo.md` do not yet reflect Marvell's agreement to acquire Lumentum.

## 2026-12-01 — Meta module: earnings presentation required for regional revenue (M3)

Per Yi: the META module must fetch the quarterly earnings presentation, which Meta posts on its IR site as a file separate from the press release. Only the presentation carries the revenue split by region that M3 needs.

- **New "Meta Document Set" block** (before the Section Ownership Map). The presentation is **required for M3** and acquired every run with must-have effort: it is opened in Chrome from IR → Financials → Quarterly Earnings (the list renders by script, so the link is taken from the page, never constructed), saved as `META_Q<n>_<YYYY>_Presentation_IR.pdf`, and verified. Fallback: the 10-Q MD&A "Revenue by User Geography" charts, tagged [10-Q]. If neither is available, M3 is marked "pending presentation"; the core stop rule is unchanged. Basis trap: 10-Q Note 2 geography is by customer address, a different series.
- **M3 rebuilt to match what Meta discloses.** Checked against the Q3-26 press release and 10-Q. The release has no regional data. Regional ARPP and regional MAP are no longer disclosed, and ARPP is now worldwide only, on average DAP. New table: revenue ($, share, YoY) plus ad impressions and price per ad YoY by region, with a worldwide row and a one-line worldwide ARPP. New read: mix vs like-for-like on the worldwide price per ad, which feeds M2.
- **Definitions:** ARPP corrected (worldwide, DAP denominator); "revenue by user geography" added. Ownership map row and an M2 cross-reference updated.
- **`SKILL.md`:** Step 0a item 6 adds an exception for modules that require the presentation; the Inputs note points to it; the Meta routing row mentions the presentation.
- **Not changed (flagged to Yi):** M1 still asks for Family MAP and the DAP/MAP ratio, which Meta no longer reports.
- Files: `modules/meta.md`, `SKILL.md`, `CHANGELOG.md`.

## 2026-11-27 — Oklo module: Reference Anchors verified on the first full run (Q3 2026)

Per Yi, after the first Oklo run (report `OKLO/OKLO_Q3_2026_Earnings_Analysis.html`): fold the corrections found in the primary documents into the module.

- **Reference Anchors rewritten** from the Q3-26 10-Q, the verbatim transcript, the company update deck and the Nov 17 8-K. The third-party seeds are replaced with primary figures and the "re-verify" banner is removed. Also adds quarterly series, the ATM program table, 10b5-1 plans, governance changes and the market reference.
- **Corrections:**
  - The 10-Q's name for the INL unit is **Aurora-ID**.
  - DOE's five steps are NSDA, PDSA, DSA, readiness review and start-up authorization; the OTA is outside the count.
  - The right of first refusal runs from the **Feb 16, 2024** LOI, so it expires around Feb 16, 2027, not March. The holder is unnamed.
  - Ohio is at NRC "preparing pre-application".
  - Switch is confirmed **STALLED**.
  - The **Nov 11 Centrus agreement** is take-or-pay for 2029–31, with two prepayments totalling $35M.
  - Construction deposits are paid through PP&E purchases. Operating cash use is net of ≈$70M of nine-month cash interest. The land-sale gain was non-cash.
  - **Pluto** (the plutonium-fuelled RPP reactor) and Eielson are added to the stage table.
- **New OK0 traps:** commitments lag the filing (read 8-Ks between prints); non-cash gains; the expanded project-name rule.
- **OK7:** a Q3-26 verdict column for the nine standing claims, claim 3 reworded to the Aug "full power" wording, and a new claim 10 (PJM/Virginia).
- **Chart conventions:** plot operating loss ex one-time items, because hatching on a negative bar clips the label. PP&E YoY row off while the base is near zero. The "capital deployed" KPI is replaced by construction in progress and equipment deposits, which is disclosed every quarter.
- **Retrieval notes added:** EDGAR API from the workspace, no earnings 8-K, MarketScreener slug, deck URL pattern, and the Cloudflare-gated IR news pages.
- Files: `modules/oklo.md`, `CHANGELOG.md`. `SKILL.md` unchanged.

## 2026-11-27 — Oklo module (`modules/oklo.md`, OK0–OK9), pre-revenue mode

Per Yi: create a module for OKLO. No priorities were dictated, so the pillars below were proposed by Claude and are pending Yi's pruning review.

- **Pre-revenue mode.** Loads `prerev.md` (D-0 to D-13), which owns the report structure; each OK-section is written inside the D-section it feeds. Oklo passes all three legs of the D-0 test (about $3M of acquired services revenue for nine months against well over $100M of cash operating costs; operating cash flow negative; no power, fuel or isotope product in commercial use). Does not load `ai-buildout.md` or `cloud.md`.
- **Document rule.** Oklo's results press release is a call notice with no financial tables. The must-have results document is the **10-Q** (10-K for Q4), filed the same morning; core Step 0e runs on it. The transcript is the second must-have. Fact sheets are read only as dated claims.
- **Six proposed pillars.** OK1 first Aurora powerhouse at INL to startup — A0–A7 ladder, critical path (components → A3F fuel assembly → DSA → readiness → startup), window history late 2027/early 2028 → 2028 → 2028–2029 · OK2 licensing path from the DOE pilot to an NRC-licensed fleet, D-6 gate seeds including PJM / FERC · OK3 fuel ladder F0–F5 by source, Meta → Oklo → Centrus funding chain, fuel-vs-fleet test · OK4 power-customer ladder P0–P5 with a funded-reservation tier (Meta escrow, the $25M right of first refusal expiring about Mar 2027), STALLED check on the Switch master agreement, grid rows · OK5 isotopes ladder I0–I5 (Groves-1, Groves-2 Forge, Idaho Radiochemistry Laboratory) · OK6 capital program — interest-income and escrow memo rows, ramp case and **program coverage** against disclosed project costs (Aurora-INL cost undisclosed), supplier-capacity check, ATM ledger and 10b5-1 overhang.
- **Complement (pending pruning):** OK7 claim ledger with nine standing claims, counterparty checks (Centrus, Meta, DOE / INL, NRC ADAMS) and a peer stage table (X-energy, NuScale, TerraPower, Kairos, NANO Nuclear).
- **OK0 traps:** release ≠ results document; revenue is acquired services; interest income flatters net loss and operating cash use; one-time items in operating loss (Q3-26 land-sale gain); fuel prepayments and deposits; escrowed customer money never counted as liquidity; capex guide ≠ project budget; capacity words never summed; DOE authorization ≠ NRC license; criticality ≠ power ≠ commercial operation; Groves-1 ≠ Aurora; fuel "secured" by tier; reduced startup power as a scope cut. Transitional-mode IOMA variant defined on an operating-loss-ex-one-time basis (Oklo reports no Adjusted EBITDA).
- **Reference Anchors** seeded from an automated extract of the Q3 2026 10-Q (SEC), third-party call summaries (no verbatim transcript read), DOE / NRC publications and trade press. Marked for re-verification on the first full run. Open items: DOE step count (the 10-Q and trade press differ); the Aurora-INL / Aurora-ID name; Meta escrow amounts; whether any Switch PPA exists; the promised Aurora-INL cost update; the Q3 cash-flow split (Q3 ATM proceeds of about $402M against a liquidity rise of about $130M).
- **Files:** new `modules/oklo.md`. `SKILL.md`: Oklo row in the company table (between Nu Holdings and Opendoor), `oklo.md` added to the Pre-Revenue Mode list, the stage-module table and the Step 0a peer-document examples. `modules/prerev.md`: header list. No other module changed.

## 2026-11-26 — Deckers Brands module (`modules/deck.md`, DECK1–DECK10)

Per Yi: create a DECK module that mainly tracks the UGG and HOKA brands' growth and operating income growth, and the other brands' health. (The request read "UGG and DECK brands"; taken as UGG and HOKA.)

- **Three pillars, as dictated.** (1) HOKA and UGG net sales growth, each graded EARNED / CHANNEL-LED (HOKA) or SELL-IN-LED (UGG) / SLOWING — DECK1 scoreboard in the core 3d slot, DECK2 HOKA (channel × region, wholesale-minus-DTC gap, price bands, franchise ledger, distribution), DECK3 UGG (September-quarter sell-in → December-quarter sell-through test, franchise breadth, scarcity). (2) HOKA and UGG segment income from operations — DECK4 per-brand margin bridge from the 10-Q segment expense lines, marketing productivity, unallocated expenses, segment-to-consolidated bridge. (3) Other brands — DECK5 Teva like-for-like and a T0–T3 health ladder, kept proportionate (≈1–3% of sales).
- **Tariff-refund rule (Definitions).** IEEPA refunds are booked inside segment cost of sales from Q2 FY27. They are stripped as one-time gains from margins, operating income, IOMA, ROIC inputs and guidance before anything is graded; reported and ex-refund are shown side by side. The split by brand was not found — brand income is graded on reported figures with the distortion flagged and one labeled sensitivity.
- **Complements proposed by Claude, kept by Yi on review:** DECK6 marketplace and cost inputs (inventory, tariff and refund ledger, logistics disruption); DECK7 cross-examination on the claim-check method (DICK'S and On required; Academy, JD, Nike, adidas, ASICS, Amer, Birkenstock, Crocs optional) with seven standing claims seeded from the Q2 FY27 call; DECK8 guidance vs the FY28–30 framework (refund-stripped guide, remaining-quarter math, buyback contribution to EPS).
- **Conventions (Appendix).** "IOMA (GAAP)" — Deckers has no adjusted operating income — with "IOMA (ex-refund)" leading while refunds flow; segment IOMA per brand vs the brand's average margin; ROIC on trailing twelve months (holiday-quarter seasonality); five brand charts added to the 2b grid. DECK10 replaces core Step 4.
- **Document note.** The press release carries brand net sales only; segment income is in the 10-Q / 10-K. If the 10-Q is not filed at print time, pillar 2 is marked "pending 10-Q" and a refresh is offered; the core stop rule is unchanged.
- **Reference Anchors** are seeded from web copies of the primary documents (Q2 FY27 10-Q and release, Q1 FY27 and Q4 FY26 releases) and a third-party rendering of the Q2 FY27 call. Marked for re-verification on the first full run. Open items: refund split by brand; FY26 full-year brand segment income (10-K Note 13); the first period of the brand-segment structure; Teva-only growth.
- **Files:** new `modules/deck.md`. `SKILL.md`: Deckers Brands row in the company table (between Chime and DICK'S); `deck.md` DECK7a added to the Step 0a peer-document examples. No other module changed.

## 2026-11-20 (evening) — Chinese model labs listed in Hong Kong: new industry module (`modules/model-lab.md`, ML-0 to ML-11) + Zhipu (`modules/zhipu.md`, ZP0–ZP11) and MiniMax (`modules/minimax.md`, MM0–MM10)

Per Yi: create earnings-analysis modules for the Chinese model companies trading in Hong Kong. As of Nov 20, 2026 that is two companies — Zhipu (2513.HK) and MiniMax (0100.HK). Moonshot AI (confidential filing reported in September) and StepFun are not yet listed.

- **New shared industry module — `model-lab.md`.** Owns the mechanics common to independent model developers so the two company modules do not repeat them, and so a third lab can be added cheaply: disclosure traps (run-rate is not revenue; token growth is not revenue growth; statutory loss dominated by fair-value items; leased compute in financing cash flow) · ML-1 run-rate log and conversion test · ML-2 volume × price × mix with a price-action ledger (STUCK / PARTLY / REVERSED) · ML-3 gross margin by line with a three-way decomposition · ML-4 R&D, training compute and "frontier coverage" (gross profit ÷ R&D) · ML-5 compute sources, chip mix and commitments · ML-6 release ledger and a roadmap-claim ladder (C1–C5) · ML-7 total cash use, runway before and after the debt wall, financing ledger · ML-8 customer quality · ML-9 claim-check cross-examination with five standing industry claims and a peer spread table · ML-10 regulatory watch · ML-11 scoreboard rows plus an **industry-signals paragraph** (token demand, API pricing, compute tightness, domestic vs imported chip mix) written every print.
- **Standard mode, not pre-revenue.** Labs fail leg 3 of the `prerev.md` test (the product is in commercial deployment). All core sections run.
- **Loss-maker conventions (model-lab Appendix).** "IOMA (adjusted operating loss basis)" on a derived adjusted operating loss, because the labs headline adjusted net loss; a reading scale that compares IOMA with the average margin (loss shrinking / converging / diverging) in place of the core thresholds; companion rows for incremental gross margin, incremental R&D intensity and IOMA on the adjusted-net-loss basis. ROIC is n/m per the core rule, with frontier coverage and a burn multiple in its place. Cash flow leads with total cash use. Valuation hook uses EV ÷ annualized revenue and gross profit, market cap ÷ run-rate (labeled), net cash per share.
- **`zhipu.md`.** Four proposed pillars: cloud API engine (ZP1 / ZP2), price power and unit economics (ZP2 / ZP3), GLM frontier at falling relative cost (ZP4 / ZP5), funding chain (ZP7). Localized deployment tracked as a shrinking legacy line with a managed-decline-vs-lost-ground test (ZP6). Six Zhipu-specific standing claims in ZP9.
- **`minimax.md`.** Five proposed pillars: open-platform engine (MM1 / MM2), gross-margin recovery with a dated test at the FY26 print (MM3), consumer products paying their way (MM4), multimodal frontier (MM5), funding chain and the 2027 convertible (MM7). Five MiniMax-specific standing claims in MM8.
- **Half-yearly reporters.** Both modules set the must-have as the HKEXnews interim / annual results announcement plus a verbatim call transcript (Chinese accepted, quoted as translated); the core stop rule is unchanged.
- **Pillars were proposed by Claude, not dictated.** Pending Yi's pruning review.
- **Reference Anchors are seeded from press coverage only** (H1 2026 results, the July and September financings). No primary document was opened. Every figure is marked for re-verification on the first full run. Known open items: Zhipu's segment margins do not tie to consolidated gross profit as quoted; the period of Zhipu's 71.8% compute share of R&D is unclear; MiniMax's convertible is reported both as zero-coupon and as 2.75%; MiniMax's enterprise-line gross margin was not found.
- **Files:** new `modules/model-lab.md`, `modules/zhipu.md`, `modules/minimax.md`. `SKILL.md`: foundation-model-labs row in the industry table, MiniMax and Zhipu rows in the company table, routing step 4 extended to industry modules named by a company module, HKEXnews added to the Step 0a fallbacks. No other module changed.

## 2026-11-20 (later) — QuantumScape (`modules/qs.md`, QS0–QS11) and GRAIL (`modules/gral.md`, GR0–GR10) modules; transitional mode added to `prerev.md`

Per Yi: add a QuantumScape module and a GRAIL module on the pre-revenue template.

- **`qs.md` — pre-revenue mode.** The July 2026 QS module (built then, but absent from the installed skill) rebuilt on the template. Carried over unchanged in substance: Yi's five pillars (QS1 technology roadmap, QS2 volume production, QS3 cash burn and runway, QS4 competing-technology watch, QS5 partnerships with the PowerCo agreement-stack ledger), the disclosure-traps table (now QS0), and the four street complements still pending his pruning review (QS6 customer billings, QS7 three-vertical scorecard, QS8 dilution and ownership, QS9 annual-goals ledger). Generic burn, runway, dilution, scorecard and bottom-line mechanics now come from `prerev.md`; each QS section names the D-section it feeds. Still does not load `ai-buildout.md`.
- **New in `qs.md` since July:** platform-reset rule (a new platform before the current one reaches automotive production restarts the sample ladder — QSE-5 → Osprey, announced Nov 11, 2026); own-production-vs-licensing trap and a production row for the 100-MWh line with Muehlbauer; collaboration cash tracked apart from billings; guided-burn proxy from the two lines QS guides; gross vs net-of-receipts runway; Osprey / sulfide-developer adoption read in QS4. Proposed additional named franchises: Osprey, QS PowerBlock, Muehlbauer.
- **`gral.md` — transitional mode (first use).** Six proposed pillars: FDA gate and label (GR1, regulatory ladder R1–R6), reimbursement and coverage (GR2, coverage start vs cash-out), clinical evidence ledger (GR3, primary endpoint recorded first), volume × price × channel with a promotion claim test (GR4, core 3a), per-test unit economics vs the long-term gross-margin range (GR5, core 3b), burn vs ceiling and runway-wording log (GR6). GR0 traps: screening vs total revenue, "more than" volumes, gross loss vs adjusted gross profit, net loss flattered by a deferred-tax benefit, accumulated deficit and book value not meaningful, not FDA approved, trial endpoints, promotions. IOMA on Adj EBITDA with incremental adjusted gross margin beside it; ROIC suspended.
- **`prerev.md`.** New "Transitional mode — what renders" table in D-0: core 3a / 3b / 3d and the standard 2b grid restored alongside the D-sections; "IOMA (Adj EBITDA basis)" with an n/m guard when ΔRevenue is under ~5% of revenue; scored revenue and gross-margin rows in D-1; EV ÷ revenue and EV ÷ adjusted gross profit in D-11; a transitional report order. A company module may now declare transitional mode from the start. Header lists the four modules that use the template.
- **Reference Anchors** in both modules are seeded from the Q3 2026 primary documents (QS shareholder letter, Oct 21, 2026; GRAIL release, Nov 4, 2026) plus third-party call coverage and, for QS, a reprint of the Nov 11 Osprey release. Marked unverified — re-verify on the first full run. GRAIL's guidance, runway wording and Medicare-law terms came from third-party coverage only.
- **GRAIL's pillars were proposed by Claude, not dictated.** Pending Yi's pruning review, as are QS6–QS9.
- **Files:** new `modules/qs.md`, `modules/gral.md`; `modules/prerev.md` amended as above. `SKILL.md`: QuantumScape and GRAIL rows in the company table, transitional-mode bullet in the Pre-Revenue Mode section, stage-module table and routing step 6 updated. No other module changed.

## 2026-11-20 — Pre-revenue mode: new stage module (`modules/prerev.md`, D-0 to D-13) + first two company modules: Aurora Innovation (`modules/aur.md`, AU0–AU8) and Kodiak AI (`modules/kdk.md`, KD0–KD8)

Per Yi: pre-revenue start-up-type companies (med-tech, hard-tech) are valued differently, so the standard template should be adjusted and parts of it bypassed. What matters: product development, deal and sale progress with potential customers, partnerships, regulatory development, cash burn, cash runway, capex plan. First companies: Aurora and Kodiak AI.

- **New module type — stage module.** `prerev.md` is the first module allowed to suspend or replace core sections. It loads when a company module declares pre-revenue mode, or when a company with no module passes a three-leg test (TTM revenue under ~25% of cash operating costs; four straight quarters of negative operating cash flow; product not yet in repeatable commercial deployment). Leaving the mode is Yi's call; D-0 defines a transitional step (IOMA on an Adj EBITDA basis) and a return to standard.
- **Core bypass map (D-0).** Replaced: Step 2 scorecard → D-1; Step 2b chart grid → D-7 grid; Step 4 → D-13; `valuation.md` V1 / V3 / V4 → D-11. Suspended: 3c-1 IOMA, 3c-2 ROIC (one-line stub keeps the heading). Reduced or re-homed: 3a → revenue-quality block in D-4; 3b → cost-structure table in D-7; 3e split (dates and unit targets → D-3, money guidance → D-7, no forward IOMA); 3f and 3g → D-7, share count → D-9. Unchanged: Step 0 (plus the 10-Q when filed), Source Discipline, 3h, 3j, single-home rule, Step 6. Report order changes so the milestone sections lead.
- **Sections.** D-1 milestone & runway scorecard (Advanced / Held / Slipped badges) · D-2 product & technology (stage ladder L0–L6, evidence rule, proprietary-readiness-metric rule, roadmap, safety record) · D-3 timeline & commitments ledger (slips, scope cuts, fades, credibility score) · D-4 commercial traction (customer ladder C0–C6, binding vs non-binding ledger, counterparty-scale check, deployments and utilization, revenue quality, coverage test) · D-5 partnerships (critical path, exclusivity, shared-partner constraint) · D-6 regulatory & policy gates · D-7 cash burn, runway & funding (cash use, cost structure, liquidity, money guidance, runway on four burn bases with a FUNDED / RAISE AHEAD / TIGHT verdict, funding gap, financing ledger) · D-8 capex plan & scale-up (asset model, production ramp, cost-down, capacity-vs-commitments verdict) · D-9 dilution & capital structure (fully diluted bridge, overhang, illustrative dilution-to-fund) · D-10 claim ledger & cross-examination, peer stage table · D-11 valuation frame (EV, liquidity share of market cap, implied-expectations arithmetic on management targets, no verdict) · D-12 prompts for 3j · D-13 bottom line with four standing questions and "what the next two prints must show".
- **Chart grid.** Uses the existing `scripts/trend_charts.py` unchanged — tested with negative operating income, count KPIs (`fmt: "ratio"`, `suffix: ""`) and explicit `secondary` on every cost and profit item (the role defaults of % of revenue and margin are meaningless here).
- **`aur.md`.** Six pillars (capability, fleet ramp, commitment conversion, OEM / hardware industrialization, funding, regulation). Named capability ladder A1–A6 by lane and condition; fleet ramp ledger (built vs in operation vs dated targets); two commercial pools (capped TaaS fleet, DaaS MOUs — all non-binding at seeding); cash conventions for the fleet-build step-up. The must-have is the shareholder letter.
- **`kdk.md`.** Six pillars, funding leading. Capability ladder K1–K5 by domain (industrial, public-highway long-haul, defense) with a launch-scope watch; fleet and hours-per-truck tracker; order ledger that counts only binding orders with a delivery window; SPAC-legacy capital structure (warrants, redeemable convertible preferred) in the diluted bridge; net income not read.
- **Cross-read.** Each module names the other as primary peer. Shared points seeded: Roush upfits for both, International is a platform for both, Charger Logistics works with both, both run Dallas–Houston and Dallas–Laredo.
- **Reference Anchors** in both company modules are seeded from the Q3 2026 documents (Aurora shareholder letter, Oct 28, 2026; Kodiak release, Nov 5, 2026) and from third-party transcript copies. They are marked unverified — re-verify every figure against the documents in `AUR/` and `KDK/` on the first full run.
- **Thesis pillars in both company modules were proposed by Claude, not dictated.** Pending Yi's pruning review.
- **Files:** new `modules/prerev.md`, `modules/aur.md`, `modules/kdk.md`. `SKILL.md`: new "Pre-Revenue Mode" section before the Workflow, Aurora and Kodiak rows in the company table, new "Stage modules" table, routing steps 1, 5 and new step 6, pre-revenue report-order line, IOMA and ROIC notes amended. `modules/valuation.md` is untouched — its V1 / V3 / V4 replacement is declared in `prerev.md` D-11 and SKILL.md routing step 1. `scripts/trend_charts.py` and all other modules unchanged.

## 2026-11-18 — New company module: Klarna Group (`modules/klar.md`, KL1–KL13 + Appendix)

Per Yi: create a KLAR module, with pillars drawn from the existing fintech modules and Affirm as the closest competitor for reference.

- **Four pillars and where they come from:** (A) network growth and revenue per consumer — AFRM pillar A (GMV + consumer flywheel) with Chime's per-user monetization lens (ARPAM → ARPAC); (B) from BNPL to everyday finance — Chime pillar B (diversification beyond the founding revenue line) and AFRM3 (product mix, card); (C) credit quality and funding durability — AFRM pillar B, with the lender earnings-quality discipline (by-product, by-cohort, offload-adjusted); (D) unit economics and operating leverage — AFRM / Chime pillar C, on TMD instead of RLTC.
- **Sections:** KL1 volume / consumers / ARPAC (reported vs LfL, U.S. vs ex-U.S.); KL2 revenue and take rate (rows for core 3d; revenue with and without the gains line); KL3 product mix, Fair Financing, Klarna Card, memberships, S0–S4 product stage ladder; KL4 credit (growth-timing test, offload-adjusted provisions, delinquency by product, Fair Financing cohort tracker); KL5 funding, loan sales, receivable classification and fair-value switch watch, capital, U.S. bank charter stage; KL6 TMD framework (decomposition, comparability adjustments run before any TMD verdict, U.S. vs ex-U.S. margin curve on a trailing-four-quarter basis); KL7 merchants, PSP distribution, partner ledger; KL8 opex leverage, drop-through ΔAOI ÷ ΔTMD, IFRS and below-the-line leak; KL9 guidance annotations, basis-adjusted beats, credibility table, reframing log, CFO transition; KL10 claim ledger (eight standing claims, claim-check method), Affirm crosswalk and minimum cross-read; KL11 competitive and regulatory watch; KL12 prompts for the 3j catch-all, including an "anything new" prompt; KL13 bottom line (replaces core Step 4).
- **Conventions (Appendix):** IOMA on AOI with ΔTMD ÷ ΔRevenue and drop-through beside it; ROE (and ROTE) replaces ROIC per the 3c-2 financials exception; no conventional FCF; Step 2b grid puts GMV in the bookings slot and TMD in the gross-profit slot; valuation hook on price ÷ TMD, forward AOI and book.
- **Documents:** Klarna is a foreign private issuer. The must-have is the 6-K Ex. 99.2 earnings release; Ex. 99.1 is a short press release.
- **Reference Anchors seeded from the Q3-26 6-K exhibits (reported Nov 17, 2026) via web extract, before a full run** — provisional until the first run reconciles them. Two points to verify first: the August Q3 revenue guide assumed a fair-value presentation change that was then withdrawn, so most of the Q3 revenue "beat" is basis; and revenue growth excluding the gains-on-receivables line is ≈+6% if the prior-year column is blank as extracted.
- **Wiring:** routing row added to SKILL.md between Duolingo and Marvell. No other module changed. `afrm.md` still carries pre-IPO Klarna wording in its Reference Anchors and AFRM9 — left for the next AFRM edit.
- **Offered to Yi, not installed:** full Affirm side-by-side benchmark with five-quarter gap charts (ABNB2a style); module trend-chart grid for TMD legs and the U.S. margin curve; U.S. bank-charter economics sizing; AI / agent-led commerce and workforce-efficiency ledger; Germany / Europe demand dashboard; long-term target scorecard; peak-season (Q4) read.

## 2026-11-13 — NU module: Nu Holdings (new company module, `modules/nu.md`)

Per Yi: create an earnings-analysis module for Nu Holdings; research areas were proposed and approved before writing. Yi's additions: (1) how Nu is adopting AI for cost efficiency and product innovation, (2) IOMA = Δpre-tax income ÷ Δrevenue.

- **Structure (NU1–NU15 + Appendix):** NU1 reporting bridge and earnings quality (Managerial vs IFRS, tax-equivalency gross-up, effective tax rate, net-income growth decomposition into pre-tax / tax / one-time / FX); NU2 customer flywheel; NU3 revenue and gross profit by engine (credit / float / fees, core 3d slot); NU4 credit growth and mix; NU5 asset quality (seasonality → mix-adjust → formation → IFRS 9 front-loading → coverage); NU6 NIM and the non-recurring ledger; NU7 funding; NU8 operating leverage (efficiency ratio on both bases, core 3b slot); NU9 AI adoption (cost-efficiency ledger, underwriting with a seasoning clock, A0–A4 product stage ladder, disclosure log, three-track verdict); NU10 Mexico / Colombia and an F0–F4 frontier ladder for Nu US and Nu Global; NU11 capital and capital return (FCF n/m → capital generation); NU12 commitments and credibility; NU13 cross-examination with a standing attribution ledger (claim-check method; central-bank data and peers); NU14 3j prompts; NU15 bottom line (replaces core Step 4).
- **Conventions:** IOMA rendered on two bases every quarter — "IOMA (pre-tax, IFRS)" as headline and "IOMA (pre-tax, managerial)" beside it — with lender-specific thresholds; forward IOMA not computable. ROE replaces ROIC per the 3c-2 financials exception, with normalized, tax-normalized, ex-excess-capital and ROTE rows; ≈13% hurdle. NU-specific 2b chart grid.
- **Seeded on Q3-26** (reported Nov 12, 2026) from the release, interim financial statements, presentation and call: six-quarter managerial arc, IFRS bridge, IOMA seeds (Q3-26 14.2% IFRS / 26.3% managerial), staging and write-off data, non-recurring ledger seeds, AI seeds, capital and buyback.
- **Wiring:** SKILL.md routing row added between Nokia and Opendoor. Does not load `telecom.md`, `cloud.md` or `ai-buildout.md`.

## 2026-11-09 — ABNB module: peer benchmark vs Booking Holdings and Expedia (ABNB2a, right after ABNB2 Take Rate)

Per Yi: compare ABNB with Booking Holdings and Expedia on operating metrics where available — booking growth, ADR per night, booked nights, revenue, gross profit, operating profit margin, GMV and take rate — in a section placed after ABNB2. From the proposed analyst-tracked additions he took all eight: marketing efficiency, next-quarter guide gap, IOMA + FCF margin for peers, relative valuation, a growth-gap trend chart, regional growth, direct / app / loyalty mix, and AI / agentic distribution.

- **ABNB2a (new; lettered so ABNB3–ABNB13 keep their numbers and earlier reports and the tracking notes stay valid):**
  - (a) Peer intake extends core Step 0. BKNG release (nine-quarter statistical table with CC rows) required; EXPE release + presentation required; transcripts optional. Saved in the ABNB folder with the peer's ticker as prefix. Stale-label rule, never blocks.
  - (b) Definitional crosswalk and seven comparability rules: growth before levels, ADR levels never compared; one FX basis per comparison; strip ABNB's seats and RNPL pull-forward before calling share; mix and lodging-only take rate; take-rate timing (TTM for levels); one-offs per 3c-2; calendar.
  - (c) Eight-metric panel with spread columns, five reads (volume share, common-cause test, price, monetization, profitability) and a GAINING / HOLDING / LOSING volume-share verdict.
  - (d) Marketing efficiency (% of GMV, % of revenue, ΔGMV per Δmarketing; EXPE on B2C because its B2B direct S&M is mostly partner commissions), IOMA, forward IOMA, TTM FCF margin and conversion.
  - (e) Next-quarter guide gap, including each company's last beat vs guide midpoint.
  - (f) Growth-gap trend charts from a rolling `ABNB_<PERIOD>_PeerGap_Trend_Data.json`, rendered with the existing `scripts/trend_charts.py` (pct fmt, " pp" suffix, no secondary row). Seven cards: nights gap vs each peer, homes gap vs Booking.com alternative accommodations, bookings-value and revenue gaps (CC vs BKNG, reported vs EXPE). An `inputs` block holds each company's raw growth so gaps are re-derived. Implied guide gaps are plotted only on matching numeric bases.
  - (g) Regional growth table and reads.
  - (h) Direct / app / loyalty (Genius, One Key).
  - (i) AI and agentic distribution, with an Announced → Live → Metrics disclosed → Material stage per company.
  - (j) Relative valuation; V5's peer bullet cites it.
  - (k) Four-part relative-position verdict.
- **Wiring:** module intro, ownership-map row, Context cross-check line, pointers from ABNB1 (displacement), ABNB2 (compression check, RNPL timing), ABNB4 (peer loyalty), ABNB5 (regional), ABNB6 (agentic), ABNB10 (marketing, IOMA), ABNB11 (guide comparison). ABNB12 gains a 3j prompt for competitor moves in the peer prints. ABNB13 gains row 6 (relative position). SKILL.md routing row and the Step 0a peer-documents example list updated.
- **Seeded and tested on Q3-26:** Reference Anchors carry a peer seed from each company's Q3-26 primary documents. Nights gap ≈+9pp vs both peers (≈+6pp ex-RNPL). Q4-26 guides diverge: ABNB GBV "mid-teens" vs BKNG +2–4% and EXPE +3.3–5.2%. Volume-share verdict: GAINING, provisional. On the ex-RNPL basis Q2-26 was only ≈1.5pp ahead of Expedia, so Q3-26 is the first clear quarter. `ABNB_Q3_2026_PeerGap_Trend_Data.json` (Q3-25 to Q3-26) is saved in the ABNB folder. Its EXPE history was read from an unlabelled five-quarter layout and carries a `seed_status` line asking the first run to re-verify it. It renders with the existing script with no overflow at 1512px or 390px.

## 2026-11-07 (later) — Unity module: U3 (IronSource & Supersonic Legacy Wind-Down) retired

Per Yi: remove section U3 from `modules/unity.md`.

- **U3 removed.** A one-line retirement note sits in its slot. U4–U12 keep their numbers, as with core 3i, so references in earlier reports and the Unity tracking notes stay valid.
- **Cross-references updated:** the ownership-map row for IronSource sunset / Supersonic status is gone; Context and pillar 1 now cite U1/U2; U7 no longer points to U3 for the revenue-quality framing; U9's wind-down cash line no longer cites "status per U3"; the U11 owner list drops "Supersonic status → U3"; the U12 pillar-1 Ref column reads U1 / U2 / 3d.
- **Unchanged:** the IronSource and Supersonic lines in Reference Anchors (U1 and U9 still use them), IronSource rows in the Grow table (U1), the GAAP bridge amortization note (U6), the restructuring and wind-down cash items (U7, U9), and the IronSource / Supersonic prompts in U11. A Supersonic sale would now surface through the 3j M&A sweep.

## 2026-11-07 — OPEN module: per-home cost tracker (OD6a) and velocity trend grid (OD4f), charted; trend-chart script gains ratio / % KPIs

Per Yi: add the per-home cost table and the turnover / velocity metrics to the Opendoor module, presented as trend charts. His stated goal is to see whether Opendoor buys and sells homes more efficiently through the housing cycle, with per-home cost (total and when sold) falling over time, Carvana-GPU-style.

- **OD6a Per-Home Cost Tracker (new, renders after OD6):** nine charts from a rolling `OPEN_<PERIOD>_UnitCost_Trend_Data.json` ($K per home): revenue per home sold (price backdrop), operating cost per transaction, marketing per home purchased, selling / resale-cohort holding / cost when sold per home sold (rows read as % of revenue, the price-neutral view), carrying cost per home held, total cost per transaction, and adjusted GP per home as the pairing check. Six reading rules (driver-matched denominators; per-unit falls count only when dollars grow slower than units; price-scaled lines read in %; CNML / transfer-tax / title-in-house / direct-to-buyer mix effects stripped before scoring selling cost; every cost read paired with adjusted GP per home, "bought with price" tag; ramp effects). Verdict IMPROVING / FLAT / DETERIORATING; Q3-26 provisional IMPROVING, with a two-year caveat on selling cost (2.3% → 3.4% of revenue since Q3-24).
- **OD4(f) Velocity & carrying-cost grid (new, renders under the OD4a dashboard):** six charts from a rolling `OPEN_<PERIOD>_Velocity_Trend_Data.json`: turnover (homes basis), homes sold ÷ opening inventory, % listed >120 days, months of supply, financing cost ÷ inventory and holding cost ÷ inventory (both annualized), each with a YoY-change row. Ramp rule extended: credit turnover and months of supply only when purchased ≈ sold; read velocity from sold ÷ opening and aging first. V5 is rate × leverage, so name the driver before crediting it. The OD4a table drops the months-of-supply row and keeps $-basis turnover only; the clearing verdict now cites sold ÷ opening inventory.
- **Wiring:** intro (sixth priority), organizing principle, ownership map rows, OD5 cites OD6a for marketing per home, OD6 table points to OD6a, OD11 gains pillar 6 and the close names the cost verdict, Appendix 2b section lists the two module grids rendered outside 2b. Reference Anchors gain the Q3-24 to Q2-25 history (Q3-25 Ex. 99.2 five-quarter tables; >120-day % from the Q3-25 release) and the Q3-25 → Q3-26 derived seeds.
- **Seeded and tested on Q3-26:** both files built from the Q3-25 and Q3-26 Ex. 99.2 tables (roll-forward asserted for all nine quarters), each with an `inputs` block holding the nine quarters of raw $M / homes inputs so the next run re-derives rather than re-sources. Rendered at 1512px and 390px with no overflow; saved to the Opendoor folder with a preview page.
- **`scripts/trend_charts.py` (core, backward compatible):** item-level `fmt` (`money` default / `ratio` / `pct` / `days`, with `decimals`, `suffix`), `secondary` override (`yoy` / `delta` / `margin` / `pct_rev` / `none`; `delta` prints the change vs the prior-year quarter, in pts for percentages) and `row_label`; data-level `table_unit` for the data-table header (also fixes the "NONEK" header on `"currency": "NONE"` files). Existing OPEN trend files render byte-identical except that header. SKILL.md Step 2b now notes that modules may define their own grids rendered in the owning section. Also folds in the Nov 4 DUOL renderer patch (point FY guides, sub-rounding one-time items, data-table decimals), which was in the GitHub backup but missing from the installed copy.

## 2026-11-06 — New company module: Opendoor Technologies (`modules/open.md`, OD1–OD11 + Appendix)

Built around Yi's five stated priorities: **1P market development penetration, ancillary services, 3P development, house inventory clearing speed, and house purchase speed** (OD1–OD5, in his order). Organizing rules: strip coverage expansion before crediting penetration (50 markets → the whole Lower 48 during 2025); test speed with roll-forwards on both ends; pair every speed gain with contribution per home, because an iBuyer can buy faster by paying more and sell faster by cutting price; count adjacent-service and 3P claims only when dollars are disclosed; test management attributions with the claim-check method.

- **Definitions:** 1P vs 3P vs adjacent services. Cash Now, More Later is 1P (Opendoor takes title; the seller remittance sits in cost of revenue at resale, per the 10-Q) and is never counted as 3P. 3P splits into non-inventory monetization (Doma refinance closings, Mainstay institutional title, mortgages on non-Opendoor homes, agent referral) and third-party channels that only feed 1P (Zillow, Realtor.com, Redfin, RealScout agents, homebuilders). A shared P0–P4 product stage ladder with a two-print disclosure-fade rule serves OD2 and OD3.
- **OD1 1P penetration:** dashboard (coverage, signed-acquisition market share, derived national share, CNML reach, lead channels); share decomposition with a coverage-inflation check on the 0.13% → 0.56% YoY; legacy vs expansion coverage-tier ladder (G0 Covered → G4 Profitable; expansion defaults to G0 without tier data); verdict EARNED / COVERAGE-ONLY / BOUGHT / LOST.
- **OD2 ancillary services:** service ledger (title and escrow, Doma closing platform, Opendoor Home Loans, brokerage, planned insurance / warranty); scheduled ≠ funded rule with a derived dollar attach from 10-Q mortgage originations; licensing counted as capacity, not usage.
- **OD3 3P development:** non-inventory ledger (T1–T5) and a separate channel table with all-in acquisition cost (the 1–2% agent bonus sits outside "marketing per acquired home"); capital-light share marked "not disclosed" until Opendoor splits revenue.
- **OD4 inventory clearing speed:** dashboard (aging vs the buybox-filtered market, derived aged count, composition, months of supply, turnover, IVA ÷ inventory); inventory roll-forward test (tied every quarter Q4-25 to Q3-26); ramp-distortion rule for the >120-day share; cohort sell-through ledger; verdict FASTER / HOLDING / SLOWING, with "cleared at a cost" when CP per home falls. Q3-26 provisional: SLOWING.
- **OD5 house purchase speed:** velocity table (contracts, weekly run-rate from the Accountable page, backlog and $, derived net contracts, fall-out — ≈31% of Q2-26 signed contracts did not close, derived — backlog days); funnel-speed items to request; per-home-cost ramp rule; verdict ACCELERATING / STEADY / DECELERATING tagged earned or bought.
- **Complements (pending Yi's pruning review):** OD6 unit economics (CP bridge, contribution after property financing — ≈$0 in Q3-26, CNML margin effect, adjusted-vs-GAAP gross profit gap); OD7 guidance and credibility (Q3-26 missed revenue, CP and CM guides; ANI-positive-by-YE-26 goal "currently behind"; re-framing and disclosure-fade log); OD8 cross-examination vs Offerpad and housing data with six standing claims and provisional verdicts; OD9 financing, liquidity and dilution (net equity in the financed pool ≈$300M against $2.6B of inventory; $5.1B of undrawn capacity is uncommitted; converts, the Aug-26 buyback, market-condition RSUs); OD10 3j prompts; OD11 bottom line replaces core Step 4 with three standing synthesis questions.
- **Appendix:** IOMA on an Adj EBITDA basis (no adjusted OI reported) plus a contribution-basis row; forward IOMA computed at the revenue floor (Q4-26 ≈ −9% to −14% — flagged); ROIC per core with a return-on-inventory-capital row; core 2b additions — contribution profit appended to the financial grid, plus a second KPI trend file (`"currency": "NONE"`, `"unit": "K"`) for homes purchased, sold, in inventory and under contract, rendered with the existing script (tested); valuation hook; durable named franchises.
- Reference Anchors seeded from primary documents: the Q4-25, Q1-26, Q2-26 and Q3-26 releases (SEC 8-K Ex. 99.1) and the Q3-26 10-Q; company pages (Accountable, help center, blog) tagged [Co]; third-party items tagged [3P] for re-verification. No call items are seeded — the first run adds them from the primary transcript. SKILL.md routing row added between Nokia and Oracle. Does not trigger cloud.md or ai-buildout.md.

## 2026-11-04 — Core Step 2b: Operating Trend Charts (directly after the scorecard)

Per Yi: show trend charts so the operating trend is easier to gauge. One chart per item: revenue, gross profit, each cost line (S&M, G&A, R&D, etc.), operating income, and bookings where the company reports it. Each chart runs from the prior-year quarter to the current quarter, plus the guided quarter when management guides the item; without guidance it stops at the current quarter. Placed after the scorecard, per Yi.

- **New Step 2b.** Five actual quarters (Q-4 to Q0) plus a guided next-quarter column (midpoint + range whisker). Items with FY guidance get a full-year panel: prior FY actual, FY guide, and the prior quarter's FY guide midpoint as a marker. Item order: revenue → bookings-type flow metric (up to two; RPO/backlog excluded) → gross profit (derived from cost of revenue when not reported) → each recurring opex line in income-statement order → total opex (only when guided) → operating income on the guided basis, plus GAAP OI when that basis is non-GAAP → adjusted EBITDA (only when guided or headlined instead of OI). Each chart has a row underneath: YoY growth for revenue and bookings, margin for profit lines, % of revenue for cost lines. Modules may append items.
- **Rules.** One basis per chart, matching the guidance plotted on it. Derived guides are labelled: growth % or margin % guides converted to levels; the last quarter implied by FY guide − YTD when only one quarter remains; implied OI from revenue and cost guides. Long-term targets and qualitative guides are noted, not plotted. One-time items follow 3c-2 and are drawn as a hatched band, with the column showing the recurring value and the reported figure printed above it.
- **Data.** Primary documents only. Rolling `<PREFIX>_<PERIOD>_Trend_Data.json` saved next to the report, each period with its source document. Next quarter starts from it, then checks for recasts against the new release's prior-year column. Gaps are filled from multi-quarter history in the current materials, then earlier releases (new Step 0a item 7: acquire the in-between quarters' releases; never blocks). Q4 derived as FY − 9M when not reported; unsourceable quarters shown as "n/a", never estimated.
- **Renderer:** new `scripts/trend_charts.py`. JSON in; inline-SVG fragment out (scoped CSS, no scripts or external assets) inside a pandoc raw-HTML fence, so the report stays a single self-contained file and the shared build kit's checks pass unchanged. Native hover tooltips. A collapsible data table (as reported, one-time items listed under their line). Cards with an FY panel span two grid columns at laptop width. Tested on META Q3 2026: derived gross profit, Q2/Q3 legal and severance charges hatched, implied Q4 expenses and OI, and the FY26 expense guide vs the prior $165–169B; passed `build.py` VERIFY OK at 1512px and phone width.
- **Renderer patch (same day, after the first full run on DUOL Q3 2026):** a point FY guide no longer prints "n/a–n/a" in its note; a one-time item too small to change the printed figure draws no band or "rep." label (it stays in the notes and data table); data-table cells keep one decimal below 1,000.
- **Touch-ups elsewhere:** 3a's acceleration bullet now covers drivers only (the trajectory is read in 2b). Output Format order, the How-to-produce step, single-home exceptions (2b may repeat figures; its trajectory bullets are the only read it owns), the Step 0 report, Notes and the frontmatter description were all updated.

## 2026-11-03 (later) — AEHR module: consumables, concentration and capacity trackers (AE4a, AE4b, AE5a–b) + first-run anchors

Per Yi, after the first AEHR run (Q1 FY27): consumables vs equipment sales, customer diversification / concentration, and whether capacity is enough to satisfy orders must be tracked every print. All three were only partly in the module (reads, no running tables), so they are now standing trackers with seeded history.

- **AE4a consumables vs equipment tracker** (renders in core 3d): quarterly contactor $ and % vs systems + services (derived), with FY rows, the FY expectation, the implied rest-of-year and management's long-run model. The source is the CFO's call figure, checked against the 10-Q / 10-K "Contactors" category. **Verified this run:** the two are the same line — WaferPaks plus BIMs / BIBs; FY25 30.8 = 30.8, FY26 14.8 vs 14.9 — which resolves the old RE-VERIFY. Seeded Q1 FY25 – Q1 FY27 (Q1 FY27 $13.5M / 41%; FY27 expectation ~35%). Reads cover the % vs systems-$ trap (FY25 highs were a systems drought), a durability test, re-buy mechanics and a pull-through check against AE3 orders.
- **AE4b concentration & diversification tracker** (renders in core 3d): 10% customers, top-five share, end-market and SiC share, geography, ledger S4+ / S5+ counts, management's breadth claim, largest order ÷ quarter bookings. Dropped metrics are logged in 3h. Reads: diversification requires S4+ up AND top-five down; re-concentration is expected in ramp years, with a >≈50% single-customer flag.
- **AE5a capacity tracker + AE5b capacity-vs-orders test:** management statements by print, classified as footprint / contract-manufacturer / operational (a new Definitions row). The test covers backlog ÷ revenue, the needed run-rate, Sonoma rate vs CM capacity, Fremont WLBI limits, a stress case for a high-volume AI order and strain indicators, with a **SUFFICIENT / TIGHT / CONSTRAINED** verdict. Nov-26: SUFFICIENT.
- **AE10** gains pillars 6 (consumables annuity) and 7 (capacity vs orders) and synthesis questions 3–4. The ownership map and module intro list Yi's priorities 5–7.
- **First-run updates** (Q1 FY27, Nov 3, 2026):
  - Reference Anchors: [Call] items from the Q1 FY26 – Q1 FY27 transcripts; between-print order releases (Aug 4 SP1, Aug 12 AI-W1 $22M, Oct 7 Device 2 ≈$6M); insider Form 4 sales ≈$19.0M (Jul 15 – Nov 2); stock and consensus [3P]; the third-party hyperscaler shortlist logged [3P] only.
  - AE2 ledger restated, with SC3, SM1, GN2/GN3, the AI-W2 second device and AI-P1 Device 3 pool added. Fade log restated: AI-W3/W4, AI-P2, AI-P3 and OS1 FADED.
  - AE3 order rows; AE6 commitments 9–15, re-framing log and credibility (met 7 · missed 0 · slipped 3); AE7 verdicts seeded (SiC PARTLY; WLBI shift PARTLY; ASIC and SiPh SUPPORTED; memory UNVERIFIED).
  - AE9 now sweeps Form 4s every run. Document-set row notes the EDGAR shell fetch and the MarketScreener in-page fetch.
- SKILL.md routing row updated.

## 2026-11-03 — New company module: Aehr Test Systems (`modules/aehr.md`, AE1–AE10 + Appendix)

Built around Yi's four stated priorities: **progress with potential customers, backlog and revenue, new-customer orders, and wins.** The P&L, balance sheet, cash flow and share count stay in the core sections. Organizing rules: orders lead revenue but backlog is cancellable, so every print gets a roll-forward test. Customers are mostly unnamed, so they are tracked by stable descriptor codes and advance only on documented evidence. Wins are credited by tier, and only purchase orders count.

- **AE1 order book (centerpiece 1):** bookings / book-to-bill / backlog / effective-backlog table with a rolling four-quarter row. Roll-forward residual test (it has tied every quarter so far; the June 2026 transition month makes Q1 FY27 untestable until the June 26 backlog is disclosed). Conversion and coverage reads, a guide-coverage test (backlog is an upper bound because it spans 12 months), bookings quality (largest-order share; consumables as the repeat annuity) and leading indicators (inventory ÷ backlog, deposits, AR days).
- **AE2 customer pipeline (centerpiece 2):** seven-stage ladder, S0 Engaged → S6 Multi-device / multi-site. Forecasts and awards cannot move a prospect past S3. A three-print stall clock, a regression rule and a no-identity-inference rule apply. The prospect ledger is seeded with 15 codes across AI WLBI, AI Sonoma, silicon photonics, SiC, GaN, HDD, flash and the OSAT channel, each with a current stage, next gate and status. Also: a customer-breadth counter that sets management's "more than a dozen customers" claim against the ledger's S4+ count and concentration; a disclosure-fade log (two prints without specific mention → FADED); and a timing-clock table (benchmark ≈6 months vs AI-W2's ≈9–12; the AI-W2 test-cell install in early CY2027 and the high-volume decision after it; AI-P1 Device 2 ramp in CY2027; CY2026 gates due at the Q2 FY27 print).
- **AE3 orders and wins (centerpieces 3–4):** an order ledger covering every disclosed order, with out-of-cycle standalone order releases swept at Step 0. Win tiers: A award/forecast, B PO, C revenue/installed, D repeat; a bottom-line "win" needs Tier B+. Each win is classed as new customer, new device, new market or new platform. Metrics: new production customers per fiscal year, consumables pull-through, and dollar-weighted wins (undisclosed orders are never estimated).
- **Complements:** AE4 mix, concentration and consumables (Systems / Contactors / Services; contactors fell from 57% to 30% of revenue FY24 → FY26); AE5 capacity and gross-margin mix reads; AE6 guidance annotations (remaining-revenue run-rate, NI-% → $, non-GAAP pretax margin because non-GAAP NI is not tax-adjusted), commitments ledger (five of five met so far), re-framing log and credibility score; AE7 cross-examination with six standing claims (wafer-level shift, hyperscaler ASIC volumes, silicon photonics, SiC recovery, memory, the WLBI + PLBI "only supplier" claim), cross-referencing `avgo.md`, `mrvl.md`, `mu.md`, `skhynix.md` and `samsung.md`; AE8 working capital, the ATM / shelf, and DTA valuation-allowance risk; AE9 3j prompts; AE10 bottom line replaces core Step 4.
- **Appendix:** IOMA on non-GAAP operating income, labelled calendar-shifted in FY27, with a TTM row for lumpiness and a forward FY IOMA on a non-GAAP NI basis (no quarterly guide). ROIC uses the 21% statutory tax rate while the effective rate is a benefit, adds an ex-deferred-tax-assets row, and sets a ≈12% hurdle. Valuation hook (EV ÷ guided revenue, EV ÷ backlog, P/E on the NI floor); named franchises.
- **Reference Anchors** are seeded from primary documents only: the Q4 FY25 to Q1 FY27 releases (SEC 8-K Ex. 99.1, through Nov 2, 2026), the FY26 10-K and the Apr / Oct 2026 8-Ks. No call-sourced items are seeded; the first run must add [Call] items from the primary transcript. The fiscal-year-end change (to the Friday nearest June 30 from FY27; transition month May 30–Jun 26, 2026) is set out in the Definitions table. SKILL.md routing row added at the top of the company table. Does not trigger cloud.md or ai-buildout.md.

## 2026-11-01 — New company module: Synopsys (`modules/snps.md`, SN1–SN8 + Appendix)

Built around Yi's three stated priorities: **(1) how Synopsys keeps up with Cadence and Siemens EDA across segments, (2) how its weak areas — design IP above all — are performing, (3) whether it is on target against the Sep 30, 2026 Investor Day forecast.** Organizing rules: strip Ansys and the divestitures before crediting growth; share claims need evidence (relative spreads, named displacements, labeled third-party share data), not adjectives; management attributions are tested with the claim-check method; the Investor Day is the yardstick.

- **SN1 segment growth & organic bridge:** segment table with the EDA / Ansys (S&A) / Design IP product groups from the IR financial supplement, organic bridge (Ansys inorganic period — Q4 FY26 is the first clean YoY — four divestitures, FY26 channel accounting change), revenue-type mix, backlog, geography.
- **SN2 competitive cross-examination (centerpiece):** paired-quarter peer intake (Cadence and Siemens quarters end one month before Synopsys's and report first); ten-arena crosswalk (EDA total, digital, custom, verification, HAV, IP, simulation, 3DIC, AI/agentic, foundry enablement); rule that Cadence's three product groups are the only like-for-like growth series, so sub-arena verdicts rest on named wins and labeled share estimates; arena verdict scale (GAINING / HOLDING / LOSING / UNVERIFIABLE); evidence ladder; relative-spread table incl. two-year stacks and the margin gap Elliott targets; claim ledger seeded with seven standing claims and provisional verdicts from the first paired quarter (SNPS Q3 FY26 vs CDNS Q2 2026: EDA ≈−9.5 pts, IP ≈−29 pts, non-GAAP OM −3.9 pts); independent data (ESD Alliance EDMD, IPnest, share estimates).
- **SN3 weak-spot register:** W1 design IP, W2 Factory 2 royalties, W3 China, W4 Intel / foundry, W5 Ansys / S&A organic growth, W6 hardware dependence, W7 margin gap vs Cadence, W8 EDA share; status ladder (Weak → Stabilizing → Recovering → Resolved / Relapsing) with an easy-comp rule; IP deep-dive with two-year stack; Factory 2 customer ledger (AWS seeded); disclosure-retreat log.
- **SN4 Investor Day scorecard:** FY27 guide and FY26–30 targets with required-path math; Ansys synergy ledger ($400M cost by FY27, ~$400M revenue by FY29) with a cost-synergy P&L test; commitments ledger; re-framing log (seeded with the FY27 product-group change — Ansys Semiconductor BU into EDA); "temporary" clocks; credibility score.
- **Complements:** SN5 guidance annotations (guide path, vs-Investor-Day column, Q4-implied math, hardware-dependence flag, export-control assumption); SN6 margins, earnings quality and capital (street complement — pending Yi's pruning review); SN7 3j prompts; SN8 bottom line replaces core Step 4 with three standing synthesis questions.
- **Appendix:** IOMA on non-GAAP OI, acquisition-distorted until Q4 FY26 (lead with Design IP segment IOMA meanwhile), segment and divestiture-adjusted variants, forward IOMA from the FY27 guide (≈61%); ROIC with mandatory ex-goodwill & intangibles row, divestiture gains removed; valuation hook vs Cadence; durable named franchises for all three vendors.
- Reference Anchors seeded from the FY25 10-K, Q1–Q3 FY26 releases, supplements and prepared remarks, the Investor Day release and deck, Cadence Q2 / Q3 2026 8-Ks and CFO commentary, Siemens Q2 / Q3 FY26 releases, and labeled third-party data; call-derived figures tagged [Call] / [3P] for re-verification. SKILL.md routing row added between Spotify and TSMC. Does not trigger cloud.md or ai-buildout.md.

## 2026-10-30 — New company module: Rocket Companies (`modules/rkt.md`, RK1–RK10 + Appendix)

Built around Yi's five stated priorities: **revenue growth, market share gain or loss, profitability growth, integration progress and revenue- and cost-side synergies from the Redfin (closed Jul 1, 2025) and Mr. Cooper (closed Oct 1, 2025) acquisitions, and operational metrics.** Three organizing rules: strip the market (industry origination volume) and the deals (pro forma base) before crediting Rocket with growth, share or margin; treat run-rate synergy claims as unverified until the P&L shows them; test management attributions with the claim-check method.

- **RK1 revenue engine:** extra 3a rows splitting gain on sale into cash vs originated-MSR capitalization, servicing fee income vs MSR decay, segment revenue (Mortgage / All Other); organic proxy order (10-Q ASC 805 pro forma → management standalone → derived); recurring-share claim recomputed from release lines.
- **RK2 market share:** purchase and refi graded separately; volume-growth decomposition against industry volume, using Rocket + Mr. Cooper combined prior-year originations until Q4-26; owned **share-quality verdict** (EARNED / MIXED / BOUGHT / LOST) by source — recapture, DTC, Redfin/Compass, Rocket Pro pricing credits, correspondent.
- **RK3 profitability:** Adj EBITDA margin decomposition (mix, synergies, volume, non-cash GOS), expenses ex-items vs the call's expense guide, per-share accretion test against the ≈35% share-count increase, GAAP-to-adjusted gap, MSR-mark stripping.
- **RK4 integration & synergy tracker (centerpiece):** synergy ledger (Redfin $140M cost / >$60M revenue; Mr. Cooper $400M cost + $100M added for H1-27 / $100M revenue) with status scale; cost-synergy P&L test separating synergy from volume-driven cost falls; revenue-synergy KPI ladder (Redfin attach → 50%, legacy Cooper recapture 60% → 65% by end-2027, servicing-client share of refi, title/closing attach); milestone ledger; integration-cost ledger with a Q2-27 sunset rule; disclosure-retreat log (attach rate and servicing-client share withheld in Q3-26, Redfin P&L absorbed into All Other, channel margins lost at the Q2-26 segment consolidation); four-stage integration ladder per deal with a two-quarter rule.
- **RK5 operations:** origination, GOS mix decomposition (channel pricing vs mix), capacity and productivity, AI claims logged as evidenced or not, servicing (owned vs subserviced, fee yield, decay, delinquency, MSR sales), real-estate and other KPIs.
- **Complements:** RK6 guidance annotations (expense guide split, guide-position record), non-synergy commitments ledger, re-framing log, temporary clocks, credibility score; RK7 cross-examination (MBA / GSE industry volume, UWM, PennyMac, loanDepot, Zillow Home Loans, ICE; crosswalk; six standing claims with Q3-26 provisional verdicts; relative spreads; stale-data rule); RK8 capital, MSR and funding (3f rows for an originator's balance sheet; FCF marked n/m with a cash-earnings proxy; MSR economics; Class A / L shares); RK9 3j prompts; RK10 bottom line replaces core Step 4 with two standing synthesis questions.
- **Appendix:** IOMA on an Adj EBITDA basis (no adjusted OI reported), acquisition-distorted until Q4-26, decremental read when revenue falls, forward IOMA from a derived EBITDA calibrated on the last quarter; **ROE replaces ROIC** (3c-2 financials exception) with RKT normalization (MSR valuation marks net of hedges and bounded integration costs removed; SBC, acquired-intangible amortization and MSR decay kept), ROTCE row, ≈11% cost-of-equity hurdle; SOTP valuation hook; durable named franchises.
- Reference Anchors seeded from the Q3-26, Q2-26, Q1-26 and Q4-25 releases (SEC 8-K Ex. 99.1), the Redfin and Mr. Cooper deal announcements, the FY2025 10-K, and Q3-25 / Q1-26 / Q3-26 call content; call-derived figures tagged [Call] for re-verification against the primary transcript. SKILL.md routing row added between Reddit and Samsung. Does not trigger cloud.md or ai-buildout.md.

## 2026-10-24 — Step 0a: locate → acquire via Chrome → or stop

Per Yi: when he says "run earnings on [company]", check whether the required files are available; if not, fetch them with his Chrome (Claude in Chrome — MarketScreener member access for transcripts); if they still cannot be obtained, stop and tell him which docs are missing — never proceed before the materials are in place.

- **Step 0 renamed "Document Acquisition & Integrity Check".** New Step 0a replaces the old "required documents present — stop and ask" check with a six-step protocol: (1) pin company / ticker / period (default = latest reported quarter); (2) look in attachments → company subfolder in the earnings workspace (loose folder-name matching) → Google Drive copy only if the local folder is unreachable; (3) acquire missing must-haves through Claude in Chrome — IR site / newsroom / EDGAR for the release or interim report, MarketScreener → company → Transcripts first for the transcript (Seeking Alpha backup, company IR third); verbatim third-party transcripts qualify, summaries never do; never type credentials; (4) save into `<TICKER>/` with `<TICKER>_Q<n>_<YYYY>_<DocType>_<Source>` naming — public PDFs fetched straight into the folder by the device shell and verified (`%PDF`, size, page count), gated transcripts saved via in-page Blob download after a completeness check; Chrome downloads land in `~/Downloads` and are moved when Downloads is accessible, otherwise the doc is read from the open tab and Yi is told where the copy is; (5) hard stop rule before Step 0b — report missing docs, what was tried (source → outcome), and the drop folder, then wait; (6) optional presentation tried once, never blocks. Peer documents requested by modules may be acquired the same way but follow the module's own absence rule.
- Inputs paragraph, Step 0 report (now lists each document's provenance and save location), Notes line and frontmatter description (new "run earnings on [company]" trigger; description tightened to 981 chars) updated.
- Tested on Nokia Q3 2026: the MarketScreener transcript (S&P Capital IQ, ~52k characters, complete through the operator close) was readable in Yi's Chrome; MarketScreener blocks direct shell downloads (403), confirming the Chrome route for transcripts; Nokia IR PDFs download directly via the device shell.

## 2026-10-24 (later) — Nokia module: Huawei-replacement / trusted-vendor tracker added (NK8); NK8–NK10 renumbered NK9–NK11

At Yi's request, the geopolitics option offered with the original module is now a full section, replacing the single 3j prompt.

- **NK8a policy tracker:** EU CSA2 (Commission proposal 20 Jan 2026; mobile phase-out ≤36 months from high-risk-list publication; fixed and satellite covered; earliest adoption 2027), Germany (core by end-2026; access/transport management systems by end-2029), UK (end-2027), other EU members, US FCC rip-and-replace, India trusted-source rules, and China's reverse restrictions. Only binding steps count as status changes; rhetoric is logged separately.
- **NK8b swap ledger:** named contracts only, plus a contested-markets sub-ledger of Nokia wins and losses against Huawei where no ban applies; share-of-swap count versus Ericsson and Samsung over a rolling eight quarters.
- **NK8c swap-pool sizing frame:** third-party estimates (GSMA, European Commission, Strand Consult) compared with Nokia's MI scale; operator-sourced figures discounted; natural refresh cycle netted out.
- **NK8d evidence in Nokia's numbers:** MI EMEA spread versus Ericsson; named awards; verbatim swap commentary (silence logged); capacity claims; China sales; sovereign wins. Credit for swaps only when an award or Nokia's own commentary ties growth to a swap.
- **NK8e swap-thesis ladder:** Proposed → Enacted → Tendering → Revenue, with demotion triggers and a downside watch (China retaliation, licensing disputes with Chinese licensees, capex crowd-out, Huawei pricing). Q3 2026 = Stage 0 (Proposed).
- **Integration:** ownership-map row; Reference Anchors trusted-vendor block; NK1a H5 now evidenced in NK8; NK4b EMEA read cites NK8; NK10's geopolitics prompt replaced by a tariffs/trade prompt; NK11 bottom line gained pillar 6. Guidance annotations, 3j prompts and bottom line renumbered NK9, NK10 and NK11. SKILL.md routing row updated.

## 2026-10-24 — New company module: Nokia (`modules/nokia.md`, NK1–NK10 + Appendix)

Built around Yi's three stated lenses: **(1) the NVIDIA angle** — why NVIDIA invested USD 1.0B (2.90% stake, Oct 2025) and what tangible results the partnership produces; **(2) growth engines** — screen every growth candidate and track the ones capable of sizable growth; **(3) the mature core** — health of the bread-and-butter Mobile Infrastructure business and telecom-operator base. Everything else runs through the core skill; catch-all prompts fold into core 3j. Two organizing rules: keep today's engine (AI & Cloud optical + IP) separate from tomorrow's option (AI-RAN), and treat every management attribution as a hypothesis (claim-check method).

- **NK1 NVIDIA partnership tracker:** NK1a thesis map — five NVIDIA hypotheses (H1 RAN baseband onto CUDA; H2 cell sites as edge-AI grid; H3 6G as software-on-CUDA; H4 Nokia networking inside NVIDIA AI factories — SR Linux on Spectrum-X, optical "explore"; H5 trusted US-anchored telecom stack) each with confirming evidence and disclosure location; NK1b operator commercialization funnel (Announced → Lab → Live trial → Pilot → First paid contract → Scaled); NK1c milestone ledger seeded with the Oct 2025 / Jul 2026 / Oct 2026 commitments (pilots end-2026, GA 2027, spectral-efficiency 50% 2027 / >100% 2028, operator trials 2027, subscription model) + re-framing log; NK1d value-capture test (hardware path, who books GPU/server revenue, Nokia's software take, TCO, share effect); NK1e DC-networking leg; NK1f stake and exclusivity health; NK1g four-stage ladder (Narrative / Validating / Commercializing / Scaling, two-consecutive-quarter gate) — **Q3 2026 = Stage 1 Validating**.
- **NK2 AI & Cloud engine (Optical + IP):** customer-type and BU rows on core 3d; orders/backlog/conversion (rolling-4Q order rule, supply-driven pull-in check, conversion test); design-win ramp ledger; capacity (InP Fab 2, Chandler, supply constraints); NI margin path with a three-quarter "temporary dilution" clock.
- **NK3 growth-candidate screen** with promotion rule (≥15% cc two quarters at ≥~5% of sales, or ≥~EUR 250M attributable order, or a quantified management target) and demotion rule; Q3 2026 screen: AI & Cloud promoted, AI-RAN routed to NK1, Defense / telco optical / InP monetization on watch, Technology Standards and Core Software mature.
- **NK4 mature core:** MI rows on core 3d incl. MI ex-Technology Standards growth; Radio market-vs-share-vs-timing split with Q3→Q4 pull-forward tracker and regional read; Technology Standards run-rate ex-catch-up and licensing ledger; Core Software pruning-vs-supply split; Fixed Networks pruning test; cost engine (2023–26 program, China/NSB, Europe, Infinera synergies, Group Common).
- **NK5 cross-examination** (claim-check method): peer intake (Ericsson required for RAN, Ciena required for optical, Cisco/Arista/HPE for IP, operator and hyperscaler capex, AI-RAN skeptic panel), crosswalk, peer panels, claim ledger seeded with seven standing claims, recurring-excuse rule, relative-spread table.
- **Street complements installed pending Yi's pruning review:** NK6 2028-target / strategic-KPI scoreboard (CMD Nov 2025); NK7 cash, earnings quality and capital allocation (FCF conversion vs guide, working-capital-to-secure-supply, recurring restructuring kept in ROIC, venture-fund gains in comparable EPS, divestiture ledger). Offered but not installed: geopolitics / trusted-vendor dashboard (kept as NK9 prompts), SOTP valuation hook.
- **NK8** guidance annotations (assumption-table path, Q4-implied math, forward IOMA, 2027 assumption → guidance watch); **NK9** 3j prompts; **NK10** bottom line replaces core Step 4 (NVIDIA scored on two clocks: NVIDIA's thesis vs Nokia's economics).
- Appendix: IOMA on comparable OP plus NI / MI segment IOMA, MI ex-Technology Standards, constant-currency, restructuring-burdened and forward variants; ROIC notes; durable named franchises.
- Reference Anchors seeded from the Q1–Q3 2026 interim reports, CMD 2025 release, NVIDIA investment release (28 Oct 2025), Nokia AI-RAN releases (Jul / Oct 2026), Ciena FQ3 2026 8-K; Ericsson Q3 2026 and Dell'Oro figures tagged [3P] for re-verification.
- Routing: SKILL.md company row added between Netflix and Oracle. Telecom industry row and `telecom.md` header now state the module is for service providers only, so equipment vendors (Nokia, Ericsson) never load it on "5G/spectrum" keywords. Does not trigger `cloud.md` or `ai-buildout.md`.

## 2026-10-21 (later) — ROIC normalization: one-time effects discarded from every input

Per Yi: ROIC must exclude one-time effects. 3c-2 previously only added back disclosed one-time charges to operating income. Now:
- **Symmetric removal** across charges *and* gains (asset-sale gains, insurance recoveries, reserve releases), plus revenue/margin one-offs (cumulative catch-ups, one-time licence revenue, estimate-change catch-ups).
- **Both periods normalized** — prior-year quarter gets the same treatment so YoY isn't manufactured.
- **Tax rate normalized:** effective-ex-discrete → reported effective (if no discrete items and 10–35%) → statutory, applied to normalized OI.
- **Invested capital normalized:** impairments/write-offs between the two dates added back; material one-time balances (held-for-sale assets, one-time tax receivables, one-time accruals) excluded when disclosed.
- **Guardrails:** recurring "non-recurring" charges (3 of last 4 quarters or 3 straight years) stay in; unquantified items flagged, never estimated; SBC never added back; start from GAAP OI, not company-adjusted OI.
- **Output:** normalization reconciliation table above the ROIC table; headline and scorecard row relabelled "ROIC (normalized)"; memo row shows unadjusted ROIC for audit only. ROE substitute for financials follows the same rules plus below-the-line one-offs.

## 2026-10-21 — ROIC added as a standing core metric (3c-2), paired with IOMA

Audit finding: the core workflow had no return-on-capital metric. ROIC appeared only as passing mentions in `msft.md` (MS6b "slow arbiters") and `amzn.md` (capex-return proxies), so ~30 other modules never produced it.

- **3c renamed "Key Return Metrics — IOMA & ROIC".** IOMA text unchanged, now 3c-1; existing module references to "3c" for IOMA still resolve.
- **New 3c-2 ROIC:** NOPAT = GAAP OI + listed one-time add-backs (SBC *not* added back) × (1 − effective tax rate, statutory fallback when distorted), annualized (TTM for seasonal businesses). Invested capital = operating approach, period-end: total assets − cash & marketable securities − non-interest-bearing current liabilities; goodwill included, with an ex-goodwill line after material M&A. Computed for this quarter and the prior-year quarter; table includes NOPAT margin × capital turnover decomposition and incremental ROIC (ΔNOPAT ÷ ΔIC YoY, n/m guards). Interpretation bands vs ~8–10% cost-of-capital proxy; trend-over-level read for capex cycles. Financials (insurers, lenders) substitute ROE. Company-module ROIC variants render as extra rows in the 3c-2 table.
- **Scorecard (Step 2):** ROIC row added directly under IOMA; Key Driver rule exception — driver = the decomposition leg that moved ROIC.
- **Step 0e:** total current liabilities added to the minimum balance-sheet check. **Notes / Output Format / frontmatter description** updated.
- `msft.md` and `amzn.md` ROIC mentions now point to core 3c-2 (single-home rule).

## 2026-10-12 (later) — New company module: DICK'S Sporting Goods (`modules/dks.md`, DKS1–DKS11 + Appendix)

Built around Yi's stated thesis: make sure the **core DICK'S Business model stays intact** and track the **inflection point for the Foot Locker Business** (acquired Sept 8, 2025). The two segments are graded separately, and management attributions are tested against peers and brand partners using the claim-check method.

- **Pillar 1 — core intact (DKS1–DKS4):** DKS1 demand & share (comp, ticket vs transactions, stacks, and an owned **space-adjustment method** because DKS keeps relocated stores in comps since FY2022 — House of Sport / Field House relocations count as comp growth); DKS2 merchandise margin & pricing power (DICK'S GM vs peers' promotions; tariff refunds booked in corporate & other never credited to the segment); DKS3 operating-cost bridge (implied cost Δ = op-margin Δ − GM Δ, HoS/FH program ledger, segment IOMA vs the ≈11% post-COVID margin plateau); DKS4 ecosystem (ScoreCard, GameChanger, media network).
- **Pillar 2 — Foot Locker inflection (DKS5–DKS6):** DKS5 dashboard plus a **four-stage inflection ladder** (0 Deteriorating → 1 Stabilizing → 2 Inflecting → 3 Proven) with explicit gates, a two-consecutive-quarter rule (Q1 FY26 false start as template), closure-transfer and comp-base-switch (Q4 FY26) rules; DKS6 commitments ledger for both businesses (seeded; two Foot Locker waypoints already missed), "temporary" roll-off clocks (3-quarter reclassification rule), re-framing log, credibility score.
- **Complements:** DKS7 cross-examination (peer / partner intake with a stale-data rule since Academy and Nike report after DKS; definitional crosswalk; peer panel; claim ledger seeded with six standing claims and provisional verdicts; relative-spread table incl. Foot Locker vs JD North America LFL); DKS8 Nike & brand watch (NA wholesale share, classics reset, vendor concentration ≈31%, challenger-brand DTC tilt); DKS9 segment-to-consolidated bridge, guidance tracker by segment, guide-change decomposition (Aug 2026: ≈73% of the OI cut was Foot Locker), capital-allocation doctrine; DKS10 3j prompts; DKS11 bottom line replaces core Step 4 with two standing synthesis questions (core lead earned or bought; Foot Locker a carryable drag or damaging the core).
- Appendix: consolidated IOMA flagged acquisition-distorted until Q4 FY26; DICK'S segment IOMA (Q2 FY26 ≈5%) and forward segment IOMA from the FY guide (Aug 2026 guide ≈0%); SOTP valuation hook (residual value implied for Foot Locker); durable named franchises.
- Reference Anchors seeded from the Q2 FY26 and FY2025 releases, the FY2025 10-K, the DKS comp-revision note, and same-quarter Academy / JD / Genesco / Caleres / Nike prints; call-derived figures tagged [Call] for re-verification against the primary transcript, third-party data tagged [3P]. SKILL.md routing row added between Chime Financial and Duolingo. Does not trigger cloud.md or ai-buildout.md.

## 2026-10-12 — New company module: Otis Worldwide (`modules/otis.md`, OT1–OT9 + Appendix)

Built around Yi's stated focus: Otis's 2026 **turnaround and operational-improvement effort**, graded on **organic revenue, gross margin, and operating margin**, with an explicit rule that **management attributions are hypotheses to be tested against the industry**, not findings.

- **OT1 Organic revenue quality** (renders in 3a/3d): sub-line table (maintenance / repair / mod / NE by region, orders and backlog cc) plus the owned **maintenance-growth residual** = maintenance organic − (portfolio growth + price), the core internal-consistency test (Q2 2026 residual ≈ −4 pts).
- **OT2 Gross margin** (3b slot): consolidated GM from the combined cost-of-sales line; product/service split only if the 10-Q presents it; explicit rule not to compare GM levels with peers (they report costs by nature).
- **OT3 Operating margin & bridge**: adj / Service / NE / GAAP margins, GAAP-vs-adjusted gap (UpLift-era recurring restructuring), mix-is-structural read, savings-vs-margin reconciliation.
- **OT4 Turnaround tracker (centerpiece)**: commitments ledger seeded with the Q3/Q4 2026 waypoints, the "temporary" $30M ramp cost, retention, repair micro-pricing, FY26 guide, the Feb 2024 medium-term targets, UpLift savings; "temporary" roll-off clocks (3-quarter reclassification rule); re-framing log; credibility score.
- **OT5 Portfolio health**: retention / conversion / net churn / price ex-vs-net-of-mix-and-churn gap; disclosure-retreat log (global retention not disclosed since 2024's 92.4%).
- **OT6 Industry cross-examination**: same-quarter peer intake (KONE, Schindler required when supplied; TKE / Japanese OEMs optional) extending Step 0; definitional crosswalk; peer panel; **attribution test / excuse ledger** with verdict scale INDUSTRY / ABSORBABLE→EXECUTION GAP / OTIS-SPECIFIC / UNVERIFIABLE and a recurring-excuse rule; relative-spread table; labeled third-party data checks.
- **OT7** guidance annotations (guide-path column, H2-implied math, waypoint-dependence flag, FX vs operational split); **OT8** 3j prompts (CEO succession, KONE–TKE, buybacks vs FCF, advances); **OT9** bottom line replaces core Step 4 with a six-pillar verdict table and the standing synthesis question.
- Appendix: Service- and NE-segment IOMA, constant-currency and restructuring-burdened variants; durable named franchises (Otis ONE, Gen platforms, UpLift, AI micro-pricing; KONE 24/7 / DX, Schindler Ahead, TKE MAX).
- Reference Anchors seeded from the Q2 2026 print, FY2025 10-K, 2024 Investor Day, and KONE / Schindler H1 2026 primary documents. SKILL.md routing row added between Oracle and Philip Morris. Does not trigger cloud.md or ai-buildout.md.

## 2026-09-30 (later) — Skill-wide de-duplication: all 31 remaining modules restructured to the single-home rule

Following the MU audit below, every other module was audited for the same two defects (module re-rendering tables the core already renders; the same concept re-explained across sections) and rewritten to the `mu.md` template. **Total module text 145k → 121k words (−17%) with no section IDs removed, no cross-module reference broken, no HTML tables or mojibake remaining.** Verified programmatically: heading IDs old vs new per file, own-prefix and C-/B- references resolve, U+FFFD and CJK scan (the one CJK hit is the intentional 영업이익 term in `skhynix.md`).

**Applied to every company module (unless noted):**
- **Section Ownership Map** near the top; **Reference Anchors** block (dated, "re-verify every print") holding every hard-coded last-print figure — sections now describe what to look for, not last quarter's values.
- Segment/BU tables → rendered once in core 3d (module specifies extra rows and supplies reads, or its richer table takes the 3d slot); guidance tables → 3e row annotations; balance-sheet / capex / buyback / share-count / FCF tables → extra rows + reads on core 3f/3g; second catch-all → prompts folded into 3j; second bottom line → verdict table (Pillar | Verdict | Evidence | Ref) that **replaces core Step 4**.
- Definitions tables keep definitions only (Owner column added); context "pillars"/"traps" lists became one-liners pointing to owners; inline-styled HTML tables converted to pipe tables.

**Per-module highlights (old → new words):**
- Memory & semis — `skhynix` 4.9k→4.1k, `samsung` 4.6k→4.0k, `sndk` 4.7k→4.1k: flip-signals defined only in the synthesis section (S7/SE7/SN8) with an "Evidence lives in" column; FX-strip, trade-ratio, 2nd-derivative and HBM-adjudication reads single-homed. `avgo` 5.5k→4.8k (B3 customer tracker now a changes-vs-prior column; ladder rungs in anchors; B8↔`mrvl` V8 reciprocal refs kept). `mrvl` 6.3k→4.9k ("beat is the floor / FY segment guide is the signal" now once in V9; custom-mix GM dilution once in V4). `tsmc` 4.2k→4.4k (+5%: already pipe-tabled; Standing Baseline folded into anchors; memory-demand flip-signal feed described once in TS6 naming M7/S7/SE7; DISC/BRKR/EST/N-D legend now module-wide).
- Hyperscalers & AI — `googl` 7.3k→5.5k (capex-trajectory read once in A7.1; capacity-vs-demand tracker once in A7.3 with C-4 owning mechanics; useful-life once in `cloud.md` C-2; naming carve-out once in intro; A7.2 B-subset mapping kept verbatim). `msft` 7.3k→5.6k (MS4 backlog table now renders in C-3's slot; OpenAI terms in anchors; GAAP-IOMA rule once in MS11). `amzn` 4.9k→4.9k and `amzn-analyst-trackers` 2.9k→3.0k (T5/T6 tables now render inside AMZN7/AMZN8/3g; explicit integration map so no table renders twice; no anchors — module carries no last-print numbers). `meta` 4.2k→3.0k. `orcl` 1.5k→1.7k and `spcx` 3.4k→3.2k (state-of-play figures moved to anchors; SX0 pillars only). Shared: `cloud.md` 2.3k→2.1k (C-1/C-2/C-5 tables → core 3d/3g rows; C-7 supplies rows to the company verdict table; C-4 delegates company reinterpretations), `ai-buildout.md` 2.8k→2.7k (B-8 supplies rows to the company verdict table, industry-signals paragraph kept; B-5 useful-life → pointer to C-2; B-6 circularity check stated once for hyperscaler-investee cases; B-7 also routes to `avgo.md`).
- Consumer internet — `abnb` 6.4k→4.4k, `app` 5.2k→3.2k, `duol` 5.1k→3.3k, `unity` 6.3k→4.3k, `spot` 5.1k→4.1k, `rddt` 3.5k→2.7k, `rblx` 2.5k→2.2k, `nflx` 6.4k→6.0k (recently written, mostly unique; ~60 embedded figures moved to one anchors block). KPI-decomposition tables (GBV = nights × ADR × take rate; bookings-vs-revenue deferral; rails; Vector/Strategic Grow) kept once in the module. `rddt` sections are title-keyed; stale "R7/R8" pointers replaced with title references.
- Fintech / healthcare / telecom / valuation — `afrm` 6.0k→5.2k, `chime` 6.9k→5.3k, `cvna` 5.4k→4.7k (Thesis Tracker scorecards merged into the bottom-line verdict table; rubric kept), `moh` 5.2k→5.1k (already single-homed; plan-anchor tables kept in owning trackers by design), `pm` 6.5k→6.0k (~60 Q2-26/FY25 figures moved to anchors with RE-VERIFY markers; "IOMA (organic)" variant and named franchises kept verbatim). `att` 1.2k→1.4k and `telecom` 0.6k→0.8k: telecom.md now explicitly owns generic KPI definitions for company modules layered on it; att keeps AT&T-specific rows; A8 replaces both Step 4 and T9; T9 replaces Step 4 only when no company module defines a bottom line. `valuation` 0.75k→0.9k: V2/V4 compute from core 3f/3g figures instead of re-tabulating; stays universal, no company content.

**Modules that grew slightly** (`att`, `telecom`, `valuation`, `orcl`, `tsmc`, `amzn-analyst-trackers`) had little internal duplication; the growth is the ownership map / anchors scaffolding and explicit de-dup pointers, which pay for themselves at render time by preventing duplicate tables.

## 2026-09-30 — MU module de-duplication audit + core single-home rule

**Why:** the rendered MU quarterly report was bloated — the same information appeared in multiple places. An audit of `modules/mu.md` against the core SKILL.md and against itself found two causes: (1) the module re-rendered tables the core already renders (BU table vs 3d, guidance table + forward IOMA vs 3e, inventory/capex lines vs 3f/3g, a second catch-all vs 3j, a second bottom line vs Step 4); (2) the module re-explained the same concepts across sections — flip-signal definitions appeared ~8 times (a "flip-signal source" bullet closing each of M3–M6, then M7, then M11), the HBM trade ratio 5×, price-vs-mix 5×, the 2nd-derivative ASP read 4×, underutilization/LCM charges 4×, LTA coverage 7×, the "don't call a top" caveat 4×, plus FQ2'26 reference numbers hard-coded across six sections. Also fixed a stray CJK string ("deficit持续") in the M4 table.

**`SKILL.md` — new "Single-home rule" under Step 5** (applies to every core section and every module): each fact, table, number, and interpretive point appears exactly once, in its owning section; other sections cite it by ID. Tables render once (core section renders, module contributes reads); module catch-all overlays fold into 3j; the bottom line gives verdicts with evidence pointers rather than re-narrating; module reference anchors live in one dated block. Scorecard and the Step 6 appendix are the only sanctioned repetition. **Output-order exception added:** a company module that defines its own Bottom Line now *replaces* core Step 4 (written once, in Step 4's slot) — a report never carries two bottom lines. Step 4 text updated to say so.

**`modules/mu.md` — restructured (same M1–M11 numbering, ~40% shorter):**
- New **Section Ownership Map** at the top assigning every topic one home, and a **Reference Anchors** block (dated FQ2'26, re-verify each print) that now holds every hard-coded number — sections describe what to look for, not last quarter's values.
- Context: five pillars now each point to their owning section; the four analytical traps are one-liners pointing to where each is handled (M1, valuation V5, M5, M4) instead of mini-explanations.
- Definitions table: notes column replaced by an "Owner" column; interpretive content moved to owners (trade ratio and nodes → M4; price-vs-mix → M1).
- M2 no longer renders a BU table — it supplies the MU reads on the core 3d table (which gains the CMBU+CDBU engine row).
- M3–M6 lose their trailing "flip-signal source" bullets; M7 is the single home for flip-signal definitions and scoring, with an "Evidence lives in" column pointing back.
- M1 keeps price-vs-mix; M6 keeps the 2nd-derivative; M4 keeps trade ratio, capex split, fab timing, nodes/yields and underutilization/LCM (previously spread across Context, Definitions, M4, M9, M10).
- M5 owns DIO / pre-build / channel DOI; core 3f keeps only the inventory $ line.
- M9 is now "Guidance Annotations for Core 3e" — rows and derivations to add to the 3e table plus the MU forward-IOMA and beat-and-raise reads; no second guidance table.
- M10 shrinks to four MU-specific 3j prompts (China exposure/export controls, Crucial exit perimeter, CHIPS Act/subsidy milestones, Q&A disclosures and refusals); the other six former items already had owners.
- M11 is a five-row verdict table (verdict / one-line evidence / section ref) plus a two-sentence close, and replaces core Step 4.

**Not changed:** the other company modules still carry their own bottom-line sections and per-section reads; the new core rule now governs their rendering, but their text has not been restructured. Candidates for the same treatment next: `skhynix.md`, `samsung.md`, `sndk.md` (same dashboard DNA as MU).

## Suggested commit message

```
MU module de-dup audit + core single-home output rule

- SKILL.md: Step 5 "Single-home rule" (each fact/table/read appears once;
  cite by section ID; tables render in core; catch-alls merge into 3j;
  bottom line = verdicts + pointers); module bottom line replaces Step 4
- modules/mu.md: ownership map + dated reference-anchor block; flip-signals
  defined only in M7; M2 = reads on 3d table; M9 = 3e annotations; M10 =
  four 3j prompts; M11 = verdict table replacing Step 4; fixed stray CJK
```

## 2026-09-01 — Added Philip Morris International (PM) company-specific module

Added `modules/pm.md` — a full company module built around the user's two stated pillars: **(1) smoke-free growth health** — are the non-combustible businesses (IQOS, ZYN, VEEV) growing healthily: volume-led, share-holding, margin-accretive, and on the mix-shift path toward two-thirds of revenue by 2030 — and **(2) the combustible cash cow** — is pricing more than offsetting managed volume decline, with gross profit still growing and cash conversion funding the transition, the dividend, and deleveraging. Street-tracked complements were derived from what analysts and the market actually traded on across 2025–2026 prints (US ZYN offtake/share first, HTU adjusted IMS second) and installed per the user's selection: guidance-vs-algorithm, regulatory/excise watch, and competitive & category watch; a standalone FX & EM dashboard was offered and **declined** (FX handling lives in PM8's FX-vs-operational guidance decomposition and the IOMA appendix instead).

Structure: PM Context (2026 three-segment restructure — International Smoke-Free / International Combustibles / United States — mapping one-to-one onto the pillars; organic-vs-reported, shipments-vs-adjusted-IMS, and oral unit-basis disciplines; guidance cadence incl. the "for currency only" revision pattern; 2026–28 algorithm; capital-allocation doctrine; CFO transition to Andolina; a 2025–26 stock-reaction ledger). Pillar 1: PM1 transition scoreboard (four-leg "growing healthily" test: volume-led, share-holding, margin-accretive, mix-advancing at ~2.5pp/yr toward two-thirds by 2030), PM2 IQOS/HTU engine (adjusted-IMS-first discipline, exclusion-list watch, new-market cohorts, category-share moat), PM3 ZYN US battleground (offtake-vs-shipments pairing rule, category-growth × share × promo decomposition, 2026 response ladder incl. ULTRA and the first-and-only pouch MRTP, tracker-labeling discipline), PM4 international oral + VEEV (ex-Nordics compounding, legacy-snus stripping, multi-category evidence), PM5 US segment & IQOS ILUMA launch tracker (five-rung milestone ladder gated on the pending ILUMA PMTA; no US HTU credited before authorization). Pillar 2: PM6 combustible cash-cow operations (pricing > volume-decline equation, exceptional-vs-run-rate pricing separation, elasticity and over-milking watch, cushion-vs-mask debate routed to PM12), PM7 cash engine / dividend / deleveraging (September dividend raise as the annual confidence signal, ~2x leverage milestone → buyback optionality, OCF-conversion proof). Complements: PM8 guidance vs the 2026–28 algorithm (FX-vs-operational decomposition of every revision; convergence tracker), PM9 regulatory/excise/litigation watch (five lanes: FDA, EU excise/TPD, EM excise shocks, RBH Canada/litigation, MRTP-as-asset), PM10 competitive & category watch (VELO/on!/Rogue/FRE, Ploom/glo/lil, category-growth-vs-share two-layer rule, BAT/JT cross-reads). PM11 catch-all, PM12 bottom line with the standing synthesis question (combustible cushion funding a healthy transition vs masking a weakening growth franchise). Appendix: IOMA on adjusted OI plus a PM-specific **"IOMA (organic)"** variant (Δorganic adj OI ÷ Δorganic revenue — FX swings distort reported-basis IOMA; lead with organic when they diverge), forward IOMA from organic guidance, segment IOMA (International Smoke-Free incremental margin as the purest pillar-1 test), volume-metric discipline, named durable franchises per the Waymo/TPU precedent (IQOS/ILUMA/TEREA/HEETS, ZYN incl. ULTRA, VEEV, Marlboro; competitor franchises VELO, on!, Ploom, glo, lil).

Context vintage: Q2 2026 report (July 2026) and the February 2026 FY2025 report; RE-VERIFY markers on the multi-year algorithm and the ILUMA ladder rung. Registered Philip Morris International → `modules/pm.md` in the routing table (between Oracle and Roblox). Does not trigger `cloud.md` or `ai-buildout.md`.

## Unchanged

- All other company modules, `modules/valuation.md`, `modules/telecom.md`, `modules/cloud.md`, `modules/ai-buildout.md` — no changes

## Suggested commit message

```
Add Philip Morris International (PM) company-specific module

- modules/pm.md: two stated pillars — smoke-free growth health (PM1–PM5:
  transition scoreboard w/ four-leg health test, IQOS/HTU adjusted-IMS
  engine, ZYN US battleground w/ offtake-vs-shipments and category×share
  decomposition, international oral + VEEV, US segment & ILUMA launch
  ladder) and combustible cash cow (PM6–PM7: pricing>decline equation,
  cash engine / dividend / deleveraging doctrine)
- Street complements per user selection: PM8 guidance vs 2026–28
  algorithm (FX-vs-operational revision decomposition), PM9 regulatory/
  excise/litigation watch (five lanes), PM10 competitive & category
  watch; FX dashboard offered and declined
- Appendix: IOMA on adjusted OI + PM-specific "IOMA (organic)" variant;
  segment IOMA; oral unit-basis and IMS-vs-shipment disciplines; named
  durable franchises (IQOS/ILUMA, ZYN/ULTRA, VEEV, Marlboro + rivals)
- SKILL.md: routing row Philip Morris International | PM | modules/pm.md
```

## 2026-07-22 — GOOGL AI deep-dive block (A7–A12) + new core Source Discipline rule

**New `SKILL.md` section: "Source Discipline"** (inserted after Inputs, before Workflow — applies to every analysis and every module, not just GOOGL). Codifies, at the user's direction, a rule that surfaced during dry-run testing: numbers, guidance figures, and management language must come only from official primary documents (press release/shareholder letter, transcript, presentation, 10-Q/10-K); secondary sources (press, sell-side, newsletters, trackers) are permitted only for labeled third-party estimates, out-of-cycle developments between prints, and industry cross-reads, and must never be blended with primary-sourced facts. If a primary document is unavailable for something material, the report says "requires primary docs" rather than substituting coverage.

**`modules/googl.md` — new AI deep-dive block, A7–A12**, consolidating two earlier parallel drafts (never installed) into one structure per the user's restated priorities: AI/datacenter capex & buildout, AI adoption, TPU system roadmap, Gemini development progress, return on AI investment, supply/demand balance, 1P/3P compute balance.

- **A7. AI / Data-Center Capex and Buildout** — A7.1 core capex table (adds capex composition: servers/networking vs data-center shells/land, since the mix controls how fast capex flows to D&A); A7.2 triggers `modules/ai-buildout.md` for the **first time by a hyperscaler module** — a partial overlay (B-1 capacity delivered, B-2 site dashboard, B-6 funding chain/self-funding ratio, B-7 supply-chain cross-reads only; B-3/B-4/B-5 explicitly skipped — Alphabet doesn't disclose neocloud-style dedicated-capacity contracts), **equity-relevant designation** (unlike ORCL's context-only), with an explicit de-dup mapping against `cloud.md` (C-3/C-4 stay under A5; C-5 and the visible-returns cross-check are subsumed here); A7.3 is a new company-wide compute supply/demand language tracker (rolls up the Cloud-segment C-4 read plus internal-workload gating) — **now flagged to run from the primary transcript only**, after dry-run testing showed secondary coverage garbling Alphabet's constraint language.
- **A8. TPU Program — Silicon Roadmap and Commercialization** — roadmap cadence, deployment scale, external commercialization (deal structure discipline: on-GCP consumption vs off-GCP hardware delivery determines revenue treatment), cross-reads to `avgo.md` and the memory modules. Silicon row extended post-dry-run to **TPU + Axion + merchant GPU** (previously would have only anticipated GPUs).
- **A9. Gemini and Frontier-Model Development** — release cadence, capability positioning (with a "state of the art" vs "competitive with" wording distinction), efficiency curve (the direct feed into the A12 cost-to-serve channel), distribution breadth, DeepMind pipeline.
- **A10. AI Adoption Dashboard** — cohort table (consumer/Search/developer/enterprise/internal) with definition-discipline rules: flag definition changes before reading momentum, don't drop a metric that stops being refreshed (log "not refreshed — last given [period]: [value]" instead). Post-dry-run addition: an **out-of-cycle disclosure rule** — annotate milestones landing at product events between prints (I/O, Cloud Next) distinctly from print-disclosed values, never as the quarterly refresh.
- **A11. First-Party vs Third-Party Compute Balance** — read on **two distinct axes**: silicon mix (1P TPU vs 3P merchant GPU) and workload allocation (1P internal vs 3P customer), with a consistency check against the A5/C-4 capacity-vs-demand framing.
- **A12. Return on AI Investment — ROI Scorecard** — six return channels (Cloud AI revenue/backlog, AI subscriptions, Search/ads monetization defense, cost-to-serve efficiency, external TPU monetization, internal productivity) scored against the D&A ramp and FCF compression, closing on a four-rung verdict ladder. Post-dry-run addition: an explicit rule to **exclude below-the-line equity marks** (e.g., unrealized gains on non-marketable securities) from every channel read, with a pointer to apply the `ai-buildout.md` B-6 circularity check to Alphabet itself whenever the equity investee behind a large mark is also a TPU/compute customer.

**Naming discipline carve-out.** The module-wide anti-hardcoding rule is amended: **TPU** and **Gemini** are now durable named franchises tracked explicitly every quarter (same treatment as Waymo in A6, Trainium in `amzn.md`); individual generations/versions still rotate and are captured at runtime only.

**Renumbering and cross-reference updates.** Old A8–A11 (Capital Structure, Guidance Specifics, Catch-All Overlay, Bottom Line) renumbered **A13–A16**. Pillar 4 of the Alphabet thesis rewritten as "full-stack AI position and capex ROI." A16 Bottom Line checklist and closing paragraph updated to reference the new A7–A12 sections. A2 and A5 each gained a cross-reference note pointing to the new AI-block sections rather than re-deriving TPU/Gemini/adoption material locally. Registered in `SKILL.md`'s AI Infrastructure Buildout Tracker segment-module row and in `ai-buildout.md`'s referenced-by header: `googl.md` is now the third module to trigger `ai-buildout.md` and the first hyperscaler to do so.

**Validation.** Before installing the post-dry-run amendments, the new A7–A12 block was pressure-tested against Alphabet's actual Q1 2026 print (public reporting only, ahead of the Q2 2026 report the same day this entry was written). Findings: A8 had no home in the pre-expansion module for what was arguably the quarter's defining event (the TPU external-commercialization announcement and Anthropic/Meta deals); A10's definition-discipline rules and A11's consistency check both fired on genuine cases; and secondary-source unreliability on exact constraint language and guidance-update timing directly motivated the new core Source Discipline rule.

## Unchanged

- All other company modules, `modules/valuation.md`, `modules/telecom.md`, `modules/cloud.md` — no changes
- `modules/ai-buildout.md` body sections B-1 through B-8 — unchanged; only the referenced-by header updated

## Suggested commit message

```
Add GOOGL AI deep-dive block (A7–A12); new core Source Discipline rule

- SKILL.md: new "Source Discipline" section — primary-documents-only for
  figures/guidance/management language; secondary sources labeled and
  restricted to estimates, out-of-cycle items, and cross-reads
- googl.md: new A7 AI/DC capex & buildout (triggers ai-buildout.md subset,
  first hyperscaler application, equity-relevant), A8 TPU program, A9
  Gemini/frontier models, A10 AI adoption dashboard, A11 1P/3P compute
  balance (two axes), A12 AI ROI scorecard (six channels)
- Anti-hardcoding rule amended: TPU and Gemini are durable named
  franchises (Waymo/Trainium precedent); generations/versions still
  runtime-only
- Old A8–A11 renumbered A13–A16; pillar 4 rewritten as "full-stack AI
  position and capex ROI"; A2/A5/A16 cross-references updated
- Post-dry-run refinements: A8 silicon row adds Axion; A10 adds an
  out-of-cycle-disclosure annotation rule; A12 adds an equity-marks
  exclusion + ai-buildout B-6 circularity pointer; A7.3 flagged
  primary-transcript-only
- SKILL.md and ai-buildout.md referenced-by header updated: googl.md is
  the third ai-buildout.md trigger and first hyperscaler application
```

## 2026-07-19 — Added SpaceX (SPCX) company-specific module

Added `modules/spcx.md` — a **full company module** (per user decision, unlike the ORCL buildout-tracker designation) for SpaceX's first earnings as a public company (Q2 2026, expected early August; IPO June 12, 2026). Built around seven pillars: the user's three stated priorities — (1) Starship progress / launch cadence / roadmap-vs-plan, (2) AI infrastructure buildout, (3) Starlink business development — plus the user's pillar-2 addition of **Grok / Cursor / Composer development tracking** (SX4), and the user-selected street complements: segment P&L discipline + definitions traps (folded into SX0b/SX1), consolidated cash engine (SX1), Starshield & government (SX6), Musk communication discipline (SX7), and the related-party & governance ledger (SX8). The lockup/market-structure item offered was declined and is excluded.

Structure: SX0 context + rotating July-2026 state-of-play snapshot (RE-VERIFY); SX0b Critical Definitions (S-1 segment taxonomy with first-print verification duty, internal-launch elimination, xAI-segment decomposition into Grok/X/compute-rental, compute-contract headline-vs-committed discipline, nameplate-vs-utilization, ARPU mix decomposition, four-way capex taxonomy, cross-segment government revenue, Musk statements ≠ guidance classification, unaudited pre-IPO comparatives); SX1 consolidated scorecard with the profitable-core-vs-burn aggregate test and equity-funded cash-engine read; SX2 Starship & Launch with a milestone ladder + slippage ledger treating Starship as the multi-thesis gate (V3, orbital compute, launch costs, Artemis); SX3 applies `ai-buildout.md` B-1–B-8 — **the buildout module's first neocloud-style application** — with overlays for contract termination-optionality (SpaceX off-ramps, "bridge capacity" framings, notice periods), first-party-vs-tenant compute allocation as revealed strategy, equity-funded B-6 variant, and an orbital-compute milestone ladder with explicit skepticism discipline; SX4 Grok/Cursor/Composer (release cadence, benchmark position, usage, $60B conditional Cursor takeover with $10B break fee, Composer model-stack convergence question, ecosystem-coherence test); SX5 Starlink (ARPU-pivot debate, D2C ladder, capacity physics, V3-gated-on-Starship); SX6 Starshield; SX7 first-print guidance-regime documentation + claims ledger; SX8 related-party ledger; SX9 3j overlay (FAA/FCC/environmental/anomalies/spectrum/international); SX10 bottom line with three synthesis questions. Registered SpaceX → `modules/spcx.md` (between SK hynix and Spotify); added `spcx.md` to the ai-buildout trigger cell in SKILL.md and to `ai-buildout.md`'s referenced-by header. `cloud.md` deliberately not triggered (no cloud-services segment).

## Unchanged

- All other company modules, `modules/valuation.md`, `modules/telecom.md`, `modules/cloud.md` — no changes
- `modules/ai-buildout.md` body sections B-1 through B-8 — unchanged; only the referenced-by header updated

## 2026-07-19 — Added Oracle (ORCL) buildout-tracker module + new shared `ai-buildout.md` segment module

Two new files. **`modules/ai-buildout.md`** is a new shared segment module — the skill's second (after `cloud.md`) — for reading AI infrastructure buildouts as physical-and-financial systems rather than P&Ls, designed per the user's direction to be reusable for neocloud modules (CoreWeave, Nebius) later. Sections B-1–B-8: capacity delivered & utilization (with a timeline-slippage ledger), rotating site/project dashboard with a stage ladder, contracted demand & backlog quality (12-month conversion share as the key metric; concentration trajectory; counterparty-health tracking), contract & capital structure (consumption / take-or-pay / prepay / BYOH / colocation mix as a signal), **AI capex economics — margin trajectory** (user's stated priority: GM%/OM% direction as buildout scales, with a mandatory three-way decomposition of mix vs like-for-like vs contract-vintage, depreciation-queue watch, contracted-vs-realized margin convergence test), **funding chain** (user's stated priority: FCF/debt/equity raised, self-funding ratio = OCF ÷ capex with mandatory capex-definition reconciliation, credit-market read treated as a forward indicator for capex, duration-mismatch and circularity checks), supply-chain cross-reads (routes memory/component findings to `mu.md` / `skhynix.md` / `samsung.md` / `sndk.md`), and a buildout scoreboard bottom line ending in an industry-signals paragraph usable without any equity interest.

**`modules/orcl.md`** is the second context-only-style company module (after `tsmc.md`), designated **buildout tracker** — output = AI buildout status + industry supply/demand signals, no equity verdict, per the user's stated purpose. Triggers both `ai-buildout.md` (primary) and `cloud.md` (OCI segment read), with an explicit de-duplication mapping: cloud C-1/C-2/C-6 render in OR2; C-3/C-4/C-5 are subsumed by the buildout module's deeper B-3, B-1/B-2, B-5/B-6. Oracle overlays include: the GW-delivered disclosure and GPU-utilization watch (with disclosure-drop discipline), Stargate site dashboard seeds, RPO 12-month-conversion-share tracking, OpenAI ≈ half-of-RPO concentration (always source-labeled) with counterparty-health inputs, diversification evidence (customers >$8B), the contracted-vs-realized margin debate (management's "maintaining and improving" claim vs mid-teens third-party GPU-rental figures), BYOH margin mechanics (GP$ vs GM%), the mandatory three-layer capex reconciliation (net cash outlay vs reported vs rating-agency gross), self-funding-ratio tracking, S&P BBB− credit trajectory as a buildout gate, duration mismatch (~19-yr leases vs ~5-yr contracts), and MultiCloud database as the non-AI demand base. A dated state-of-play snapshot (July 2026, FY26 Q4 figures) is marked RE-VERIFY-at-runtime. FY2030 long-term targets are explicitly out of scope by user preference.

Registered Oracle → `modules/orcl.md` in the routing table (between Netflix and Roblox) with its designation noted; added the AI Infrastructure Buildout Tracker row to the segment-modules table; moved `orcl.md` to "current" in the cloud trigger cell; updated `cloud.md`'s referenced-by header with the C-section routing note.

## Unchanged

- All other company modules, `modules/valuation.md`, `modules/telecom.md` — no changes
- `modules/cloud.md` body sections C-1 through C-7 — unchanged; only the referenced-by header updated

## 2026-07-19 — Added Amazon (AMZN) company-specific module + analyst-trackers reference

Installed two user-supplied files verbatim: `modules/amzn.md` (15 sections, AMZN1–AMZN15) and its required companion `modules/amzn-analyst-trackers.md` (seven trackers T1–T7 plus a consolidated tracker scorecard rendered once before AMZN15). Amazon is now the **third company module to trigger the shared `modules/cloud.md` segment module** (after `googl.md` and `msft.md`); C-1 through C-7 integrate inside AMZN1–AMZN4 rather than rendering separately. Registered Amazon → `modules/amzn.md` in the SKILL.md routing table (between Alphabet and AppLovin), with a note that the trackers file loads alongside it; moved `amzn.md` from "future" to "current" in the cloud trigger cell in both SKILL.md and `modules/cloud.md`.

Structure of the module: three-system thesis frame (AWS/AI infrastructure, commerce/logistics, high-margin options) with two explicit conversion chains; Critical Definitions and Disclosure Traps table (segment vs revenue-category distinction, consolidated-vs-retail gross margin trap, subscription-revenue ≠ Prime-membership trap, capex/finance-lease/FCF definitional reconciliation, custom-silicon and Bedrock evidence separation); AWS growth/demand quality with AWS IOMA on GAAP segment inputs (AMZN1); custom silicon and the layered AI stack with a five-rung Bedrock evidence ladder (AMZN2); OpenAI/Anthropic partnership ledger (AMZN3); capex, buildout stages, supply-demand map, and staged return bridge (AMZN4); segment, margin, commerce, delivery-network, advertising, and Prime/Video sections (AMZN5–AMZN10); AI impact ledger across commerce/ads/operations (AMZN11); other-initiatives gate (AMZN12); guidance and market debate (AMZN13); catch-all unified with core 3j via cross-reference (AMZN14); eight-judgment bottom line with bull/base/bear (AMZN15). Trackers cover: AWS backlog conversion/concentration, agentic-commerce disintermediation, Trainium rack commercialization, infrastructure and commerce input-cost sensitivity (includes memory/storage — cross-read to memory-cycle modules), marketplace/grocery/delivery-density/automation, lease-adjusted capex-return bridge, and antitrust remedy scenarios, each with a fixed mapping into AMZN sections.

Convention notes: this module was authored externally and installed without edits. Its closing line references "Valuation, Sources and Calculation Notes, and the Detailed Source Record … in the order required by SKILL.md" — interpret these as the existing SKILL.md equivalents: `modules/valuation.md` (always loaded) and the Step 6 Condensed Source Appendix. The module's de-duplication rules (core 3j ↔ AMZN14 as one catch-all; core Bottom Line concise with the eight judgments only in AMZN15) are module-local instructions and govern Amazon reports only.

## Unchanged

- All other company modules, `modules/valuation.md`, `modules/telecom.md` — no changes
- `modules/cloud.md` body sections C-1 through C-7 — unchanged; only the referenced-by header updated

## 2026-07-18 — Added Microsoft (MSFT) company-specific module

Added `modules/msft.md` — the skill's first **hyperscaler company module to trigger the shared `modules/cloud.md` segment module** (previously only `googl.md`). Built around **seven thesis pillars: the user's seven stated priorities plus the structurally unavoidable OpenAI relationship** — (1) Azure/cloud growth durability, (2) AI demand reality and breadth, (3) AI monetization of the installed software base vs the per-seat disruption risk, (4) capex and return on capex, (5) margin resilience, (6) FCF trajectory, (7) the OpenAI relationship. Street-tracked complements folded in from sellside/buyside research: commercial bookings + RPO evidence stack with ex-mega-deal splits and concentration tracking (MS4), Microsoft Cloud gross margin as the most-watched margin line (MS3), the CFO's per-segment $-range guidance practice making forward IOMA formally computable (MS11), MPC as the cyclical swing factor (MS10), and FCF/capital-return mechanics (MS8). Registered Microsoft → `modules/msft.md` in the SKILL.md routing table (between Meta and Micron); moved `msft.md` from "future" to "current" in the cloud segment-module trigger cell in both SKILL.md and `modules/cloud.md`.

### Structural adaptations that define the module

- **Three-cloud taxonomy up front.** Microsoft Cloud (cross-segment aggregate) ≠ Intelligent Cloud (segment) ≠ Azure (growth-rate-only disclosure inside a segment sub-line) — a Critical Definitions table disambiguates, including the June-30 fiscal year (Step 0c trap: "Q2 FY26" = Dec-2025 quarter), the FY25 segment recast (EMS/Power BI per-user out of Azure; Windows Commercial into PBP), and the capex-including-finance-leases convention.
- **The "allocated capacity guide" reinterpretation (MS2).** During capacity-constrained periods, management frames the Azure guide as a supply-delivery statement, so beats/misses read as capacity execution, not demand — demand must then be read from bookings/RPO (MS4). Plus the first-party GPU allocation wedge: reported Azure understates total AI demand when Copilot usage is absorbing capacity.
- **IOMA override.** Microsoft's only non-GAAP adjustment (impact from OpenAI investments, an FY26-introduced convention) sits below operating income, so trailing and forward IOMA run on **GAAP operating income, labeled "IOMA (GAAP)"** — and forward IOMA IS formally computable, unusually, from the guided segment revenue ranges minus guided COGS/opex (implied OI midpoint), with a CC-vs-reported FX caveat.
- **Return-on-capex evidence stack (MS6b).** No single disclosed return metric exists, so the module assembles six: incremental Microsoft Cloud revenue per capex dollar, RPO-coverage of capacity, disclosed efficiency claims verbatim, D&A-vs-cloud-revenue absorption, FCF/ROIC as slow arbiters, and first-party returns via Copilot. Capex decomposition follows management's own framework: short-lived (GPU/CPU, revenue-correlated) vs long-lived (15+ yr DC/land) vs finance leases, with component-cost inflation isolated as capex-without-capacity (also flagged as a cross-read for memory-cycle tracking).
- **OpenAI as a dedicated section (MS9)** with a dated, explicitly-rotating terms snapshot (terms amended twice in six months as of writing: Oct 2025 restructuring, Apr 2026 non-exclusivity amendment), the accounting-volatility rule (never let OI&E swings contaminate the operating read), concentration-of-RPO tracking, and the circularity critique framed as inputs-to-track rather than a verdict.
- **The per-seat debate table (MS5).** Bull (Copilot ARPU accretion + agent consumption additive) vs bear (agents erode seat counts; low penetration = unproven willingness-to-pay) kept side-by-side, with seats × ARPU decomposition of M365 Commercial cloud growth as the quarterly scoreboard.

## Unchanged

- `modules/valuation.md`, `modules/telecom.md`, and all other company modules — no changes
- `modules/cloud.md` body sections C-1 through C-7 — unchanged; only the referenced-by header updated

## 2026-07-18 — Added Netflix (NFLX) company-specific module

Added `modules/nflx.md` — the skill's first **streaming/media** module. Built around **six user-stated priorities as the thesis pillars (NFLX1–NFLX6)**: growth curve, engagement, profitability, price elasticity, content-type expansion (gaming, live events, and the standing "will they add more live sports?" question), and AI impact — plus **five street-tracked complements chosen from a suggested list (NFLX7–NFLX11)**: advertising build-out, content slate & spend efficiency, FCF & capital allocation, competitive & consolidation watch, and a subscriber-proxy dashboard. (A sixth suggestion — a long-term targets scorecard — was offered and not included.) Registered Netflix → `modules/nflx.md` in the SKILL.md routing table (slotted between Molina Healthcare and Roblox).

### The five structural adaptations that define the module

- **Post-subscriber-disclosure regime.** Quarterly membership and ARM disclosure ended after the Q4 2024 report (final print 301.6M) — regional revenue (UCAN/EMEA/LATAM/APAC) is the primary growth decomposition, member/price/ads attribution is qualitative, and NFLX11 rebuilds the volume picture from clearly-labeled external panel data plus company breadcrumbs (milestones, sign-up-spike anecdotes) with a hard never-blend-estimates-with-company-data rule.
- **GAAP-only reporter → IOMA override.** Netflix publishes no adjusted OI/EBITDA/EPS; the module overrides the core skill's non-GAAP default: **IOMA runs on GAAP operating income, trailing and forward, labeled "IOMA (GAAP)"** (forward derivable from guided revenue × guided OM).
- **Engagement disclosure as signal.** The "What We Watched" report moves from semi-annual to **annual (published Q1) starting 2027** — NFLX2 centers the flat-hours-vs-teens-revenue debate (view hours +2% H1'26 vs revenue +13%), tests management's "all hours are not created equal" quality-of-hours framework rather than repeating it, benchmarks vs YouTube via Nielsen Gauge, and treats every expansion/reduction in engagement disclosure as its own signal.
- **Earnings-format plumbing.** Shareholder letter (satisfies the press-release requirement) + separate financial-statements doc + **moderator-run video Q&A** instead of an operator call — with an explicit note wiring the format into the core Step 6 Condensed Source Appendix (minimal prepared remarks; Q&A carries the bulk; attribute to moderator and originating analyst where named).
- **Split + FCF quirks.** 10-for-1 split effective Nov 17, 2025 (split-adjust all prior per-share figures); content spend flows through **operating** activities (capitalized content assets amortized through COGS), so FCF ≈ OCF − modest PP&E capex and the cash-spend-vs-amort gap — not capex — drives OCF-vs-NI divergence.

### `modules/nflx.md` — structure (NFLX-prefixed, 13 sections + appendix)

Netflix Context (reporting characteristics + six-pillar thesis + section map) → **NFLX1** growth curve (regional revenue, reported vs FX-neutral, member/price/ads decomposition, 2-yr stacks, deceleration reads) → **NFLX2** engagement (the central battleground; quality-of-hours framework; disclosure-cadence watch) → **NFLX3** profitability (FY OM guide as anchor; IOMA (GAAP); one-timer isolation: Brazil tax charge Q3'25, $2.8B WBD break fee Q1'26, break-fee cash taxes Q2'26) → **NFLX4** price elasticity (price-action tracker + four-part evidence chain: revenue response, mgmt churn language, third-party churn proxies, ad-tier spin-down capture; free-trial/free-tier frontier) → **NFLX5** content-type expansion (5a live & sports with rights-portfolio tracker + doctrine-drift watch on the "no full-season rights" stance; 5b cloud-first TV gaming; 5c video podcasts; 5d TF1 aggregation; 5e Netflix House/experiences; 5f theatrical windows; four-axis grading per initiative) → **NFLX6** AI impact (production ~300 titles in 2026, InterPositive/Eyeline stack; product/discovery; full-lifecycle ads AI; ops; risk ledger incl. AI-content commoditization) → **NFLX7** advertising build-out ($1.5B→$3B→~$5.3B'27→~$9B 2030 path; MAV, advertiser count, upfronts, programmatic mix, formats, country expansion) → **NFLX8** content slate & spend efficiency (spend/amort, spend-vs-revenue spread, tentpole pipeline, hit concentration, cancellation discipline) → **NFLX9** FCF & capital allocation (ex-one-timer FCF series, buyback pace vs $55B authorization, post-WBD organic-growth doctrine, net-debt watch) → **NFLX10** competitive & consolidation watch (YouTube via Nielsen; Paramount Skydance × WBD incl. licensing-pull risk; sports-rights market structure) → **NFLX11** subscriber-proxy dashboard → **NFLX12** catch-all overlay (leadership incl. Hastings' June 2026 exit, regulatory, partnerships, split mechanics, Q&A sweep) → **NFLX13** bottom line (six-pillar assessment + NFLX7–11 complement check + standing-doctrine watch: no full-season sports / no near-term free tier / organic over large M&A) → Appendix (IOMA & financial context).

### Seeded baseline (as of the Q2 2026 print, 2026-07-16; runtime supersede mandatory)

Q2'26 revenue $12.56B +13.4% / EPS $0.80; Q3'26 guide $12.86B (+11.7%) & OM 33.2%; FY26 revenue narrowed $51.0–51.4B, OM guide 31.5%, FCF ~$12.5B, cash content spend ~$20B; ads ~$3B on track, MAV 250M+; live ≈5% of content spend / ≈1% of view hours / 6 of top-10 sign-up days; gen-AI in ~300 titles; buybacks $4.7B in Q2, ~$27.1B authorization remaining. A context-vintage note at the top of the module instructs treating embedded figures as calibration anchors, not current data.

### `SKILL.md` — routing table

```
| Netflix | NFLX | `modules/nflx.md` |
```

### What did not change

- Core SKILL.md workflow and section structure are unchanged by this addition (the Step 6 appendix was a separate same-day change — see next entry).
- All other modules (`modules/*.md`) are unchanged.

---

## 2026-07-18 — Added Step 6 — Condensed Source Appendix (core skill)

Added **Step 6 — Condensed Source Appendix (Press Release & Transcript)** to `SKILL.md` as the **permanent final section of every report** — after the Bottom Line, after all industry/company module output, and after the valuation module. Wired into four places so it cannot be dropped: the frontmatter description, the Output Format structure list, Step 5's output-order chain (`… → Valuation module → Condensed Source Appendix (Step 6, always last)`), and the Notes.

### Purpose and core rule

The robust catch-all behind the analytical sections: a **condensed rendition of the full press release and full transcript** that preserves every detail and fine point while stripping fluff. **Condensation, not summarization** — compression comes exclusively from deleting filler, never from omitting substance; when in doubt, keep it; the appendix is expected to be the longest section of the report by design.

### What gets cut / what must survive

Cut: operator remarks and call mechanics, pleasantries/congratulations, greetings/sign-offs/hand-off transitions, safe-harbor and non-GAAP boilerplate, "About the company"/IR logistics, verbal filler and within-exchange repetition, and — **for now — the financial statement tables** (narrative content only; may be revisited later). Survive: every number with qualifiers intact ("approximately", "at least", …), every named entity, every substantive claim, load-bearing exact wording (kept verbatim where phrasing is the information), and **non-answers** (declines/deflections recorded explicitly — a dodge is a detail, not fluff).

### Structure and style rules

Three parts, each with a TOC-visible level-2 heading prefixed "Appendix:" so they group at the bottom of the sticky TOC: **Part 1** press release (mirrors its own structure; tables excluded), **Part 2** prepared remarks (per speaker, in order), **Part 3** Q&A (**every exchange, in original call order, numbered** — questions and answers rewritten for concision with analyst/firm attribution, responder labeling, multi-part questions preserved, unanswered parts flagged, follow-ups grouped). Confirmed style rules: **zero analysis** (no interpretation, badges, or editorial framing — the analytical read lives in 3a–3j and the modules) and **no deduplication across parts** (each part is a faithful mirror of its own source; with tables excluded from Part 1, the CFO's recitation is often where the figures get captured). Original ordering preserved within each part.

### Calibration

The keep/cut test — *would a reader of only this appendix lose information through this cut?* — plus compression anchors: condensed Q&A ≈ one-third to one-half of original word count, prepared remarks ≈ half; a part shrunk to a tenth has been summarized, not condensed. Completeness always beats hitting a ratio.

### What did not change

- Steps 0–5, sections 3a–3j, and the module system are unchanged; the appendix appends after everything and replaces nothing.
- All modules (`modules/*.md`) are unchanged by this entry.

---

## 2026-07-16 — Added TSMC (2330.TT / TSM) company-specific module

Added `modules/tsmc.md` — the skill's first **context-only** module, with an explicit **purpose inversion**: TSMC is Taiwan-listed and excluded from the investable universe, so the module's deliverable is **the industry supply/demand signal set**, not a TSMC verdict. Built for the requested focus: (1) the **current supply/demand balance** (TS1 scorecard: sold-out horizon, utilization, pricing posture, CoWoS gap, customer-prepayment balance-sheet telemetry, inventory), and (2) the **guidance revision ladder** (TS2) — every forward number graded three ways: **vs. the prior quarter's guide, vs. the initial January guide, and vs. the prior-year actual** (FY capex ladder, FY USD revenue-growth ladder, next-Q guide vs. seasonal norm, long-term frames incl. the GM floor and AI-accelerator CAGR). Registered in the SKILL.md routing table (slotted between Spotify and Unity), with the routing row itself flagged context-only.

### Structure (TS-prefixed)

Reporting-structure definitions (NTD/TIFRS vs. USD guidance, monthly-revenue pre-disclosure, node/platform splits, wafer shipments & capacity, capex split, temporary-receipts line) → **TS1** supply/demand balance scorecard (incl. binding-constraint migration check) → **TS2** guidance revision ladder [the core deliverable] → **TS3** GM bridge (extract utilization/pricing from margin; 0.4pp-per-1%-NTD rule; N2/overseas dilution path) → **TS4** demand census (HPC %, AI-accelerator framing w/ definition-drift check, memory-inflation end-demand caveat) → **TS5** supply census (capex split/skew, N5→N3 conversions, N2/A16, CoWoS/SoIC, Arizona cadence) → **TS6** industry read-through matrix mapped to the investable coverage (WFE, packaging materials incl. Nittobo/ABF/glass-bifurcation check, PCB/CCL, optics/CPO via COUPE, power, raw wafer, HBM4 base die → memory modules) → **TS7** language-delta tracker → **TS8** guidance specifics (forward IOMA **derivable** from rev × OpM guide; constant-FX restatement; Q2 retained-earnings-tax quirk) → **TS9** overlay catch-all (FX regime, US expansion politics, force majeure, foundry competition, export controls) → **TS10** signal-synthesis bottom line with mandatory context-only scope line.

### Eight recurring analytical traps encoded

Monthly-revenue pre-disclosure (revenue "beat" is not news — GM/capex/guidance are); NTD-vs-USD and the FX-assumption restatement; GM-bridge conflation; customer-HQ ≠ end-demand geography; "AI accelerator" definition drift; cash-basis capex lumpiness (judge vs. annual budget + H2 skew); systematic guidance conservatism (the revision cadence is the signal, not the initial level); long-term statements as floors/frames to language-diff, not forecasts.

### Cross-module touchpoints

TSMC prints **first** each season — the module frames the cross-feed sequence (TSMC → ASML → Samsung/SK hynix → hyperscalers → Nvidia) and feeds: the **memory-inflation end-demand caveat** into the demand flip-signals of `mu.md`/`skhynix.md`/`samsung.md`; **HBM4 base-die** commentary into `skhynix.md`; ASIC customer-breadth reads into `avgo.md`/`mrvl.md`.

### Seeded baseline (as of 2026-07-16, pre-2Q26 print; runtime verification mandatory)

FY26 capex $52–56B (Jan) → "towards the high end" (Apr); FY26 USD growth "close to 30%" (Jan) → "above 30%" (Apr); Q2'26 guide $39.0–40.2B / GM 65.5–67.5% / OpM 56.5–58.5% @ 31.7 NTD; 1Q26 actuals ($35.9B, GM 66.2%, HPC 61%); Q2'25 comps for forward IOMA; unverified items explicitly flagged (FY25 capex exact actual, Jan'26 AI-CAGR update, GM-floor verbatim, press-sourced wafer-price hikes).

### `SKILL.md` — routing table

```
| TSMC (context-only — TW exclusion; output = industry supply/demand signals) | 2330.TT / TSM | `modules/tsmc.md` |
```



## 2026-06-24 — Added SanDisk (SNDK) company-specific module

Added `modules/sndk.md` — the skill's first **pure-play NAND** maker module, explicitly built on the **MU and SK hynix module templates** (per request) with the same supply/demand DNA, dashboard wiring (per-panel reads → **three flip-signals**), and scope discipline (no cycle-top call, no valuation verdict). SanDisk feeds the **NAND dimension** of the supply/demand dashboard, complementing the three DRAM-led makers (MU, SK hynix, Samsung) and cross-checking the NAND read. Registered SanDisk → `modules/sndk.md` in the SKILL.md routing table (slotted between Samsung and SK hynix). Built in **USD / US GAAP with quantitative guidance**, so on reporting basis it follows the **MU module** rather than the directional Korea names.

### The three structural features that distinguish SanDisk

- **Pure-play NAND (no DRAM, no HBM).** The cleanest large-cap read on the NAND cycle (deeper-cyclical, lower-margin than DRAM, recovering on AI-inference storage). The flip side is undiversified NAND-cycle risk — and the AI angle runs through **enterprise SSD (now) + HBF (later)**, not HBM.
- **Doesn't wholly own its fabs — the Kioxia "Flash Ventures" JV.** The defining structural section (**SN1**, the SanDisk analog to Samsung's "isolate the memory read"): bits, most capex, and a large share of cost run through the JV at Yokkaichi/Kitakami (extended through 2034 in Jan 2026). Supply is JV-gated (a discipline factor), capex per bit looks structurally lower (shared/financed at the JV), JV economics/yen costs flow into GM, and **Kioxia — which reports separately on the same fabs — is the most direct supply/cost cross-read**.
- **Repriced via the NBM backlog (the visibility engine).** Five multiyear "New Business Model" supply agreements: **~$42B minimum contractual revenue, >$11B financial guarantees, >1/3 of FY27 bits** (FQ3'26). The LTA analog for a NAND maker, and the structural-lower-cyclicality claim — with the **fixed-vs-variable pricing split** as both the downside protection and the bear case (variable/renewal portions reset if NAND spot falls).

### `modules/sndk.md` — structure (mirrors MU/SK hynix; SN-prefixed)

Reporting-structure definitions → **SN1** the Flash Ventures (Kioxia) JV [the defining structural section] → **SN2** NAND revenue identity (bit × ASP, NAND-only) → **SN3** end-market decomposition (Cloud/Client/Consumer) → **SN4** the AI angle & forward visibility (enterprise SSD + the $42B NBM backlog + HBF optionality) → **SN5** supply posture (capex/JV capacity/BiCS nodes) → **SN6** inventory & days → **SN7** pricing & ASP momentum (with NBM insulation) → **SN8** NAND supply/demand balance & the three flip-signals (dashboard synthesis) → **SN9** China/YMTC & peer cross-check (Kioxia/Micron/SK hynix-Solidigm/Samsung NAND) → **SN10** quantitative guidance specifics (MU-style) → **SN11** scored bottom line. Reference anchors as of FQ3'26 (revenue $5.95B / +251% YoY, non-GAAP GM 78.4%, non-GAAP EPS $23.41, datacenter +233% QoQ to $1.47B; FQ4'26 guide $7.75–8.25B / GM 79–81% / EPS $30–33).

### Cross-module touchpoints

- **HBF** ties to the SK hynix module (the two co-develop High Bandwidth Flash via OCP standardization).
- **NAND cross-check**: SanDisk is the pure-NAND complement to the NAND segments tracked in the MU module and to SK hynix's Solidigm/eSSD and Samsung's NAND — and **YMTC** is the NAND supply wildcard (the CXMT analog for NAND).

### `SKILL.md` — routing table

Added one row to the company-specific modules table:

```
| SanDisk | SNDK | `modules/sndk.md` |
```



## 2026-06-24 — Added Samsung Electronics (005930.KS) company-specific module

Added `modules/samsung.md` — the **third memory-maker module**, completing dashboard coverage of all three makers (MU, SK hynix, Samsung) at the print level. Shares the supply/demand DNA, dashboard wiring (per-panel reads → **three flip-signals**), and scope discipline (no cycle-top call, no valuation verdict) of the MU/SK hynix modules. Registered Samsung → `modules/samsung.md` in the SKILL.md company-specific routing table (slotted between Reddit and SK hynix). Built in KRW / K-IFRS / calendar quarters with directional guidance, like the SK hynix module.

### The defining adaptation — isolating memory from the conglomerate

Unlike the two pure-play memory makers, **Samsung buries memory inside a diversified conglomerate**: memory is one sub-line of the **Device Solutions (DS)** division (alongside loss-making **Foundry** and **System LSI**), and the company also spans mobile (MX), networks, TVs/appliances (VD/DA), display (SDC), and Harman. The module's central, distinctive section is **SE1 — Isolating the Memory Read**: a bridge from consolidated → DS → memory, because **DS operating profit ≠ memory operating profit** (Foundry/LSI drag) and consolidated OP includes everything. Two structural insights are built in: (a) the **internal hedge** — high memory prices lift DS but squeeze the memory-consuming divisions (MX −35% in Q1'26, DA, Harman), so the memory tailwind must be netted; and (b) **memory OP > DS OP** because Foundry loses money / runs seasonal.

### What else differs from the MU and SK hynix modules

- **Two-step reporting:** preliminary "flash" (consolidated revenue + OP only, ~8 days post-quarter) then full divisional results (~late month). SE9 notes the flash is often the larger share-price event and that it lacks the memory detail the module needs.
- **Earliest to print:** Samsung reports first of the three each quarter (days before SK hynix, weeks before Micron's offset fiscal quarter) — framed throughout as the **opening reference** for the cycle read (SE7/SE8/SE11).
- **HBM as the *catch-up* story (SE3):** the mirror image of the SK hynix franchise section — Samsung is #2/laggard (HBM ~30% of its memory revenue vs SK hynix >50%), claims first HBM4 mass-production sales for Nvidia Vera Rubin, with the **Samsung-vs-SK hynix "who leads HBM4" adjudication** as a recurring cross-check (SE8).
- **Conventional > HBM profitability:** captures Samsung's Q1'26 disclosure that **conventional DRAM currently out-earns HBM** (quarterly-negotiated commodity pricing in extreme shortage) — a notable commodity-tightness / wafer-allocation signal for the dashboard, and the reason Samsung's result is *more* commodity-DRAM-levered than SK hynix's.
- **Capex caveat:** Samsung's record ~₩110T 2026 capex (+128%) spans **memory + foundry (Taylor, TX)** — so SE4 isolates the memory slice and treats it as even more bit-neutral-near-term than peers; Samsung is also flagged as the **swing actor on supply discipline**.
- **Idiosyncratic catch-all (SE10):** the foundry/Taylor drag, the internal hedge, FX, and the **union profit-share dispute / strike risk** (NSEU demanding ~15% of chip OP).

### `modules/samsung.md` — structure (mirrors the sibling modules; SE-prefixed)

Reporting-structure definitions → **SE1** isolating the memory read (the defining bridge) → **SE2** memory revenue identity (bits × ASP × FX) → **SE3** HBM franchise (the catch-up story) → **SE4** supply posture (memory-vs-foundry capex split, nodes, trade ratio) → **SE5** inventory & days → **SE6** pricing & ASP momentum (commodity-DRAM tell) → **SE7** supply/demand balance & three flip-signals (+ first-mover note) → **SE8** China/CXMT & peer cross-check (SK hynix/Micron + the HBM adjudication) → **SE9** directional guidance + flash → **SE10** Samsung catch-all overlay → **SE11** scored bottom line. Reference anchors as of Q1'26 (consolidated revenue ₩133.9T / OP ₩57.2T / OM 43%; DS OP ₩53.7T ≈ 94% of company OP; Memory sales ₩74.8T; capex ~₩110T; "2027 gap wider than 2026").

### `SKILL.md` — routing table

Added one row to the company-specific modules table:

```
| Samsung Electronics | 005930.KS | `modules/samsung.md` |
```



## 2026-06-24 — Added SK hynix (000660.KS) company-specific module

Added `modules/skhynix.md` — the **sibling to the MU module** and the skill's second memory-maker module. Same supply/demand DNA and same dashboard integration as MU (pulls the supply / demand / inventory-price reads and the **three flip-signals** straight from the print), adapted for a Korean maker reporting in **KRW under K-IFRS** on **calendar quarters** with **directional rather than quantitative guidance**, and built around **HBM leadership** as the centerpiece. Registered SK hynix → `modules/skhynix.md` in the SKILL.md company-specific routing table (slotted between Reddit and Spotify). Same scope discipline as MU: tracks supply/demand balance, forward visibility, and the flip-signals; does **not** forecast a cycle top or render a valuation verdict.

### What differs from the MU module (the SK hynix-specific adaptations)

- **Currency & accounting:** consolidated **K-IFRS in KRW**. Added an explicit **FX (KRW/USD) layer** to the revenue identity (S1) and a dedicated FX read in the catch-all (S10) — won weakness flatters reported revenue/OP; strength is a headwind independent of price/volume. USD conversions provided on anchors for cross-reads.
- **Calendar & leading-read role:** FY = calendar; reports ~late Apr/Jul/Oct/Jan-Feb — i.e. **weeks before Micron's offset fiscal quarter**, so the module frames SK hynix as the **early/leading read into the MU print** (and notes Samsung usually prints just before SK hynix). Reflected in S7/S8/S11.
- **No business units:** reports **DRAM / NAND** only (NAND includes consolidated **Solidigm/eSSD**); the high-value mix (HBM, server DRAM, eSSD) is qualitative — S2 is a commentary-sourced mix read rather than a BU table.
- **Guidance style (the big one):** SK hynix gives **directional/annual** guidance (annual bit-growth, capex direction, qualitative pricing outlook, HBM-demand commentary) — **no** next-Q revenue/EPS range. S9 adapts core 3e accordingly and flags that a quantitative **forward IOMA usually isn't computable** (build a directional read instead); trailing IOMA remains computable and regime-dependent.
- **HBM as the centerpiece (S3):** more central than at MU — #1 share (~57–59% in 2025, >50% target 2026), anchor-Nvidia supplier, the **"HBM demand exceeds capacity for the next three years"** line as the forward-visibility anchor, HBM4 (Vera Rubin) / HBM4E (samples H2'26, MP 2027), and **Samsung HBM4 qualification into Nvidia as the central franchise risk**.
- **Company-flagged 2nd-derivative:** S6 captures SK hynix's own forward pricing language ("favorable conditions continue" but "**rate of increase may slow**") — distinguishing decelerating from declining.
- **Idiosyncratic catch-all items (S10):** FX; the **profit-sharing (PS) bonus at ~10% of operating profit** (multi-trillion-won, OP-scaling cost); **US ADR listing (2026)**; **US "AI Co." (~$10B)** and **Indiana fab (~$3.87B)**; **HBF** (Sandisk/OCP); **Solidigm** integration; net-cash swing and SK Group related-party items.

### `modules/skhynix.md` — structure (mirrors MU's M0–M11)

Reporting-structure definitions table → **S1** revenue identity (bits × ASP × FX) → **S2** product-mix decomposition (HBM/server DRAM/eSSD vs conventional) → **S3** HBM franchise & visibility (centerpiece) → **S4** supply posture (capex, 1c-nm/321L nodes, M15X/Yongin/Indiana fabs, trade ratio) → **S5** inventory & days → **S6** pricing & ASP momentum → **S7** supply/demand balance & the three flip-signals (dashboard synthesis + leading-read note) → **S8** China/CXMT & peer cross-check (Micron/Samsung) → **S9** directional guidance specifics → **S10** SK hynix catch-all overlay → **S11** scored bottom line. Reference anchors as of Q1'26 (revenue ₩52.58T/~$35.5B, 72% OM, DRAM ASP +mid-60% QoQ, net cash ₩35T).

### `SKILL.md` — routing table

Added one row to the company-specific modules table:

```
| SK hynix | 000660.KS | `modules/skhynix.md` |
```



## 2026-06-24 — Added Micron Technology (MU) company-specific module

Added `modules/mu.md` — the skill's first **memory-maker** module, and the first built to **operationalize an external monitoring framework**: it pulls the supply read, demand read, inventory/price read, and the **three flip-signals** from Yi's DRAM/NAND supercycle supply/demand dashboard directly out of Micron's quarterly disclosures, so every MU print is a primary-source refresh of that dashboard. Registered MU → `modules/mu.md` in the SKILL.md company-specific routing table (slotted alphabetically between Meta and Molina).

### Scope discipline (inherited from the dashboard)

The module deliberately tracks **supply/demand balance, forward visibility, and what would flip the undersupply call** — it does **not** forecast a cycle top/inning and does **not** render a valuation verdict (valuation metrics are captured as data for `valuation.md`; the buy/sell judgment is left to the reader). This mirrors the two explicit constraints the user placed on the dashboard.

### `modules/mu.md` — structure

Modeled on the AVGO/MRVL semiconductor pattern (HTML tables, durable framings with rotating specifics, reference anchors "as of FQ2'26"), but organized around the **memory cycle as the thesis** and four market-segment BUs (CMBU/CDBU/MCBU/AEBU, the FY26 reorg replacing CNBU/MBU/EBU/SBU).

- **Reporting-structure definitions** — fiscal calendar (FY ends ~end-Aug; FQ runs ~1 month ahead of calendar; MU prints *after* the Korea names' calendar quarter), the four BUs, DRAM/NAND, bit/ASP, HBM, nodes (1γ DRAM, G9 NAND), non-GAAP (underutilization/LCM). Four named analytical traps: blended-ASP-vs-mix, inverted-P/E, bit-shipment timing, GAAP vs non-GAAP.
- **M1 — memory revenue identity:** bits × ASP for DRAM & NAND with the `Rev(t)≈Rev(t−1)×(1+Δbits)×(1+ΔASP)` reconciliation; the price-vs-mix decomposition.
- **M2 — BU decomposition:** CMBU/CDBU/MCBU/AEBU revenue/GM/OM with CMBU+CDBU flagged as the AI/datacenter engine (anchors: CMBU $7.7B/GM74%, CDBU $5.7B/GM74%, MCBU $7.7B/GM79%, total $23.86B). Central read inverts AVGO's: datacenter mix is margin-**accretive** for MU.
- **M3 — HBM franchise & AI mix (demand-visibility panel):** HBM revenue/share, LTA forward coverage (entire CY2026 under price+volume agreements) as the headline visibility metric, HBM3E 12-hi / HBM4 (Vera Rubin) qualification, content-per-accelerator, server+HBM>50% mix shift.
- **M4 — supply posture (supply panel):** bit-supply guide vs demand, capex (~$13.5B FY26) with the bit-neutral-near-term frame, fab timing (Idaho '27 / NY '28 / Japan '28), node migration, the ~3:1 HBM wafer trade ratio, HBM stacking-yield (Rubin Ultra 12-hi-not-16-hi) tightener.
- **M5 — inventory & days (inventory panel):** Micron DIO + channel/customer DOI (lean 2–4 wks vs 13–17 a year ago), the >8–10 wk build as the inventory flip-signal.
- **M6 — pricing & ASP momentum (price panel):** the 2nd-derivative, with the consumer-led-vs-server/HBM divergence qualifier; spot/DXI/contract cross-check.
- **M7 — supply/demand balance & the three flip-signals (dashboard synthesis):** the payoff table — supply / demand / inventory-price flip-signals, each with arm-conditions and a this-quarter read, output as a plain "N of 3 armed" plus the deficit-direction line that feeds the dashboard.
- **M8 — China/CXMT & Korea cross-check:** the reframed CXMT view (pricing within 5–10% of leaders, not undercutting; ~350kwspm near-#3; govt HBM pivot capped by ~25% yields) plus the SK Hynix/Samsung leading cross-read, in the spirit of AVGO's MRVL cross-check.
- **M9 — guidance specifics:** MU guides next-Q only as ranges (rev, non-GAAP GM%, opex, EPS; periodic FY capex); anchors FQ3'26 ($33.5B±0.75, GM ~81%, EPS $19.15±0.40); forward-IOMA note flags memory IOMA as **regime-dependent, not a fixed band** (contrast AVGO's 65–75%); beat-and-raise quality keyed to the GM% guide and the "tight beyond CY2026" line, not the revenue beat.
- **M10 — catch-all overlay:** HBM LTAs/customer concentration, China/export controls, the Crucial consumer exit (Dec 2025) perimeter effect, CHIPS/fab subsidies & construction milestones, capex WFE-vs-construction split, node/yield, underutilization/LCM, capital return, the flagged FY27 R&D step-up.
- **M11 — scored bottom line:** five-pillar assessment framed as supply/demand & visibility (not cycle position), ending by stating whether the print **extended or compressed forward visibility** and **widened or narrowed the deficit**, and explicitly handing the valuation/stock call to the reader.

### `SKILL.md` — routing table

Added one row to the company-specific modules table:

```
| Micron Technology | MU | `modules/mu.md` |
```



## 2026-06-18 — Added Molina Healthcare (MOH) company-specific module

Added `modules/moh.md` — the skill's first managed-care / health-insurer module, and the first **pure-play government-sponsored MCO**. Built self-contained (no separate managed-care industry module yet) at the user's request, and organized around a single idea: **every quarter is a referendum on management's FY2029 plan** ($25 adjusted EPS base case, $30 upside at a 3% pretax margin, high-teens downside), as laid out at the **May 8, 2026 Investor Day**. Registered MOH → `modules/moh.md` in the SKILL.md company-specific routing table (slotted after Meta).

### `modules/moh.md` — structure

A rate-taker MCO whose entire thesis is the **Medicaid rate ↔ cost-trend rebalancing** carrying EPS from the 2026 trough (~$5, vs. a $22.65 2024 peak and $11.03 in 2025) back to $25 by 2029. The module pairs the metrics MCO analysts actually watch with a quarter-by-quarter re-underwrite of the FY29 bridge.

- **Segment KPIs** (MOH1–MOH3): premium/membership/PMPM by segment (Medicaid / Medicare-duals / Marketplace), **MCR by segment** vs. guide and the FY29 path (consolidated 92.6%→91.5%, Medicaid 92.9%→92.0%), and a **medical-cost-trend decomposition** (core ~5% vs. acuity; GLP-1/behavioral/up-coding watch).
- **Reserve quality & MCR integrity** (MOH4, add-on): days-in-claims-payable, **prior-period development**, IBNR — the quality-of-earnings firewall that flags whether a beat is real or reserve-borrowed (esp. Marketplace risk-adjustment true-ups).
- **Rate ↔ trend spread tracker** (MOH5): the exogenous FY29 swing variable — Medicaid rate updates vs. trend, the +90 bps cumulative the base case needs (vs. the ~300 bps the market is underfunded), and the 2-year-lagged actuarial-baseline mechanic that should strengthen 2027 rates.
- **Membership & acuity bridge** (MOH6): OBBB attrition (2–3%/yr plan vs. the Q1-26 jump to ~6% same-store in CA/IL/NY/TX) with the acuity-mix emphasis.
- **Embedded earnings roll-forward** (MOH7): the ~$9/share bucket (~$4.50 "known to harvest" in 2027 — Florida CMS drag reversal, MAPD exit, G&A leverage).
- **FY2029 Long-Term Target Tracker** (MOH8, the centerpiece): the $5→$25 EPS bridge (~64% self-help / ~36% rate-dependent), a **swing-variable R/A/G scorecard** with explicit overshoot/undershoot triggers, and a three-point **scenario band** (high-teens / $25 / $30). Includes the normalization caveat that the depressed $5 base overstates the climb (normalized power ~$9–10).
- **Pipeline & policy** (MOH9–MOH10): RFP/M&A tracker (33% modeled win rate vs. 80% history; $14B retained book reprocurement risk; $4B M&A) and the OBBB/ACA timing-collision (work requirements Jan-2027, provider-tax phasedown Oct-2027, enhanced subsidies expired end-2025).
- **Capital, corridors, peers** (MOH11–MOH13, add-ons): parent cash / RBC (311% vs. 300% policy) / buyback-as-maintenance / M&A firepower; **risk-corridor proximity** (intra-year protection vs. upside cap as MCRs recover); and a **peer read-across** (Centene, Elevance, UNH, CVS) given rates are set on the market average.
- **Guidance specifics, catch-all overlay, scored bottom line** (MOH14–MOH16): full-year-guider mechanics + beat-and-hold house style + forward-IOMA caveat (margin-driven, not revenue-leverage-driven); a slim MOH catch-all overlay (state rate actions, Florida CMS concentration, MAPD impairments, PDR/risk-adjustment true-ups, leadership, excluded-AI upside); and a seven-question bottom line that ends by rendering an explicit FY29 scenario verdict and conservatism read.
- **Dilution notes + source-attribution discipline** footer, consistent with the AFRM/CVNA modules.

### `SKILL.md` — routing table

Added one row to the company-specific modules table:

```
| Molina Healthcare | MOH | `modules/moh.md` |
```

## 2026-06-04 — Added Broadcom (AVGO) company-specific module

Added `modules/avgo.md` — company-specific module for Broadcom, the second semiconductor module in the skill (after MRVL). Registered AVGO → `modules/avgo.md` in the SKILL.md company-specific modules routing table (slotted alphabetically between AT&T and Carvana).

### `modules/avgo.md` — structure

Modeled on the MRVL semiconductor pattern (HTML tables, durable framings with rotating specifics anchored "as of Q2 FY26"). The defining structural difference from MRVL: Broadcom reports only **two formal segments** (Semiconductor Solutions, Infrastructure Software) while the market trades on a finer decomposition disclosed only in prepared remarks — so the module is built around transcript-sourced decompositions rather than reported segment tables.

- **AI vs non-AI semiconductor decomposition** (B1): the core user-requested frame. Per-quarter table splitting Semiconductor Solutions into AI semiconductor revenue (disclosed $) and non-AI (derived residual), alongside software, each with YoY/QoQ/% of total/next-Q guide. Paired margin table (segment GM/OM from call commentary) with the central read: consolidated GM down + segment margins stable/up = mix math, not margin erosion — management explicitly instructs modeling segments separately.
- **Networking vs custom XPU/ASIC inside AI** (B2): the second user-requested frame. Networking is typically disclosed as % of AI revenue with XPU as residual; module instructs deriving dollars before drawing conclusions. Anchored benchmark: networking ~40% of AI in Q2 FY26, management steady-state framing ~30%. Reads cover margin mix inside AI, the two networking demand pools (XPU-attached vs third-party GPU clusters / Ethernet-vs-InfiniBand share), product-cycle markers (Tomahawk/Jericho/CPO/SerDes), and XPU content-per-generation trajectory.
- **Custom AI customer & gigawatt commitment tracker** (B3): per-customer baseline table (Google TPU LT agreement, Meta MTIA 3GW/2028, Anthropic 1GW+5GW, OpenAI 10GW/2029, two unnamed with $6B POs) plus aggregate demand metrics (quarterly AI bookings, backlog, visibility horizon, GW-per-year plan, revenue-per-GW framing). Key reads: GW × $/GW cross-check against the FY guides; bookings >> shipments = lead-time ordering, not incremental near-term demand; a previously-cited number quietly not refreshed is itself signal.
- **AI guidance ladder** (B4): rolling table of FY-level AI revenue framings (FY26 ~$56B, FY27 >$100B, FY28 qualitative) with quarter-over-quarter diffing of exact language (raised/reiterated/softened). Reads include decomposing every FY guide into the implied unguided quarter (where expectation gaps hide), reiteration-vs-positioning dynamics, and language-gradient tracking.
- **Infrastructure Software / VMware** (B5): ARR as trend vs lumpy quarterly revenue (renewal cohorts), perpetual→subscription conversion end-game (~late 2026) and post-conversion terminal growth framing, VCF release cadence and the AI-accelerates-VMware claim to test quarterly, margin-harvest plateau watch, licensing-friction crossover from the catch-all.
- **XPU financing platform watch** (B6): new structural item from Q2 FY26 — Apollo/Blackstone-led vehicle (>20GW through 2028, $35B first tranche) financing frontier-lab compute built on Broadcom silicon. Tracks tranches, any Broadcom-side commitments/guarantees, platform-attributable revenue, and frames the bull (TAM unlock) vs bear (vendor-financing demand circularity) read; 10-Q commitments/VIE language flagged as the real disclosure venue.
- **Supply chain & capacity** (B7): inventory-days builds as deliberate pre-ramp positioning (with the build-vs-forward-ramp proportionality check), supply-security horizon tracking, wafer/HBM/packaging and foundry-diversity commentary, the power/shell-vs-silicon gating question, and a DSO companion read for hyperscaler-concentration receivables stretch.
- **MRVL cross-check** (B8): reciprocal of mrvl.md V8 (MRVL reports ~1 week before AVGO). Four contested territories (1.6T optical DSP share, custom ASIC program ownership, AI networking growth rates, coherent/DCI white space) with instructions to adjudicate the prior week's MRVL claims on AVGO's print and keep a running score of whose share narratives survive.
- **Guidance specifics** (B9): Broadcom guides point estimates only — next-Q revenue $, non-GAAP operating margin % of revenue (new in FY26; enables forward IOMA directly), adjusted EBITDA %, segment $, AI revenue $, FY tax rate, non-GAAP diluted shares. EPS/FCF/capex/FY-consolidated not guided; module shows the derived-EPS recipe. AVGO forward-IOMA healthy zone framed at 65–75% with the mix-shift caveat (forward modestly below trailing is the expected shape, <60% is the escalation threshold). Beat-and-raise quality: 1–3% revenue beats are the floor; the AI guide vs whisper and the B4 ladder are what move the stock. Dividend set annually at the Q1 (December) print.
- **AVGO-specific catch-all overlay** (B10): Apple wireless concentration and insourcing risk, China/export controls on XPU shipments, M&A appetite (serial acquirer with leverage back under 1x), VMware licensing friction/litigation, executive transitions (Spears→Tiner CFO handoff June 2026; Hock Tan succession), VMware-era debt refinancing, equity-settlement mechanics change (FY26 dropped withholding-tax repurchases), and accounting-perimeter changes (AI-revenue definition, platform-related revenue recognition).
- **Five-pillar bottom line** (B11): AI decomposition → customer/GW commitments → AI ladder → software → leverage/capital+platform, with explicit flags for AI-definition perimeter changes, single-customer narrative shifts, MRVL cross-check verdicts, and fundamentals-vs-positioning stock reactions.

### `SKILL.md` — routing table

Added one row to the company-specific modules table:

```
| Broadcom | AVGO | `modules/avgo.md` |
```

### What did not change

- Core SKILL.md workflow (Steps 1–5) and section structure (3a–3j) are unchanged.
- All other modules (`modules/*.md`) are unchanged.
- Routing logic is unchanged — AVGO slots into the existing company-specific module slot.

---

## 2026-05-27 — Added Marvell Technology (MRVL) company-specific module

Added `modules/mrvl.md` — a new company-specific module for Marvell Technology, the first semiconductor module in the skill. Registered MRVL → `modules/mrvl.md` in the SKILL.md company-specific modules routing table (slotted alphabetically between META and RBLX).

### `modules/mrvl.md` — structure

Modeled on the consumer-internet pattern established in META (HTML tables for readability, durable framings with rotating specifics, no hardcoded product names where avoidable). META is the closest structural analog because the company has a single dominant profit-pool segment (FoA for META, Data Center for MRVL) with multiple sub-engines inside that segment, plus several smaller secondary segments that materially affect consolidated optics. Key adaptations away from the META template reflect MRVL's semiconductor cyclicality and the more product-mix-driven margin debate:

- **Sub-segment decomposition inside the dominant segment** (V1, V2): rather than one ad-decomposition table, the Data Center segment is decomposed into (a) optical/interconnect franchise tracking speed nodes (800G, 1.6T, 2.4T coherent-lite, DCI) and (b) custom ASIC ramp tracking program-by-program (Trainium-class, Maia-class, third hyperscaler). Each sub-engine has its own competitive dynamics and margin profile, so they are treated as distinct franchises within the dominant segment.
- **Five end-market segment frame** (V3): MRVL formally reports five end markets (Data Center, Carrier Infrastructure, Enterprise Networking, Consumer, Auto/Industrial). The non-DC segments are cyclically depressed and in recovery; the trough-recovery shape of these segments is its own thesis input separate from the DC growth story. Includes the implied DC-ex-storage decomposition framing to surface how the legacy storage drag affects the headline DC growth read.
- **Gross-margin bridge under mix shift** (V4): the central margin debate is custom-ASIC dilution vs. optical accretion, layered over a slow secular drag from storage/consumer mix decline. Section explicitly frames flat-to-down GM as the consensus base case (so the GM print should not be misread as a negative surprise) and treats GM upside as the rarer/more positive outcome.
- **Semiconductor cyclical discipline** (V5): inventory days, book-to-bill, lead time direction, channel inventory commentary. Standard semis cyclical reads, applied with the explicit caveat that for the DC optical line the bottleneck is upstream (lasers, optical components at module partners), not Marvell-internal, so the cyclical signals behave differently for DC vs. non-DC segments.
- **R&D and operating leverage** (V6): MRVL runs high R&D intensity with tape-out-driven quarterly spikiness. IOMA framing notes that MRVL's historical IOMA is 40–60% in revenue-growth periods, and explicitly cross-references custom-ASIC mix dilution as the lever that compresses forward IOMA — preventing misreads where lower forward IOMA gets flagged as a margin issue when it's really a mix issue.
- **Capital allocation + storage decline tracking** (V7): captures buyback − SBC spread, net per-share return, share-count direction, Inphi-acquisition-related debt dynamics. Bundles in a separate "storage decline tracking" overlay flagging that storage revenue sits inside multiple reported segments and can mask DC-ex-storage growth.
- **Broadcom (AVGO) cross-check** (V8): a dedicated section setting up the post-print revalidation when AVGO reports approximately one week after MRVL. Provides a four-row table mapping MRVL claim categories (1.6T share, custom ASIC, AI networking TAM, DCI/coherent) to what AVGO would have to say to confirm vs. contradict each. Output instruction explicitly tells the analyst to flag the claims that depend on AVGO validation in the MRVL writeup.
- **Guidance specifics with the sequential-only convention** (V9): MRVL guides only the next quarter in absolute terms; the FY guidance is given as directional segment growth rates (e.g., "DC +40% YoY in FY27"). Module explicitly tells the analyst to treat changes in the FY directional segment growth guide as the cleanest "raise" signal, even when absolute $ FY guidance is absent. Beat-and-raise quality framing notes that MRVL has historically beaten by ~1% — so the beat itself is the floor, not the win.
- **MRVL-specific catch-all overlay** (V10): slim overlay sitting between Guidance (V9) and Bottom Line (V11), modeled on META's M9. Acknowledges that core 3j handles generic miscellaneous items and lists MRVL-specific topics to explicitly scan for during the transcript walk: China and tariff exposure, customer concentration disclosures, tape-out and node-transition milestones, HBM/advanced-memory interconnect roadmap, Teralynx switch silicon competitive positioning, strategic M&A and divestitures, executive transitions, and a "anything material from Q&A not already captured" bucket (Marvell uses Q&A more than most for softer / directional commentary).
- **Six-pillar bottom line** (V11): optical/DSP → custom ASIC → five-segment recovery → gross margin → capital allocation → AVGO cross-check setup. Explicit instruction to flag whether the beat source was optical (high quality) vs. custom ASIC (more episodic), and to flag tonal shifts in the FY directional segment growth guide as the highest-magnitude single signal.

### `SKILL.md` — routing table

Added one row to the company-specific modules table:

```
| Marvell Technology | MRVL | `modules/mrvl.md` |
```

### What did not change

- Core SKILL.md workflow (Steps 1–5) and section structure (3a–3j) are unchanged.
- All other modules (`modules/*.md`) are unchanged.
- Routing logic is unchanged — MRVL slots into the existing company-specific module slot.

---

## 2026-05-05 — Added Duolingo (DUOL) company-specific module

Added `modules/duol.md` — a new company-specific module for Duolingo. Registered DUOL → `modules/duol.md` in the SKILL.md company-specific modules routing table (slotted alphabetically between CVNA and META).

### `modules/duol.md` — structure

Modeled on the consumer-internet pattern established in RBLX / RDDT / META (HTML tables for readability, durable framings with rotating specifics, no hardcoded product names where avoidable). RBLX is the closest structural analog given the shared bookings-vs-revenue deferred-revenue dynamic, app-store fee mechanics, DAU as the headline engagement metric, and SBC dilution debate. Key adaptations away from the RBLX template reflect DUOL's subscription-led monetization vs RBLX's transaction-led Robux economy:

- **Subscriber-led monetization decomposition** (D2): bookings growth attributed across **Paid Subscriber growth (volume) × ARPPU growth (price/mix)**, not RBLX's ABPDAU framing. Tier-mix shift (entry premium / AI-led premium / family) is treated as the primary ARPPU swing factor with explicit guidance to refer to tiers by positioning rather than current product names.
- **Four-rail revenue split** (D4): subscription / advertising / Duolingo English Test / in-app purchases, each with its own quarterly read. RDDT's two-rail (advertising + other) split was the reference structure.
- **AI-first cost transition** (D5): unique to DUOL among current modules. Captures both sides — AI as a margin tailwind (content production cost reduction, R&D headcount discipline) and as a margin headwind (premium-tier inference costs scaling with users). Subscription gross margin direction is flagged as the cleanest aggregate read.
- **Channel-mix lever** (D5): direct-to-web vs app-store payment-channel mix is treated as a structural margin driver, given the post-regulatory-and-product changes opening up direct payment paths and the Apple Small Business / post-year-1 take-rate dynamics.
- **Marketing efficiency as a thesis pillar** (D5): DUOL's structurally low marketing-as-%-of-revenue (vs consumer-app peers) is treated as a tracked thesis pillar, with a step-up that doesn't translate to DAU/MAU acceleration explicitly flagged as a yellow flag.
- **Deferred-revenue framing tightened** (Bookings vs Revenue note): the deferral window is bounded by subscription term (≤12 months) rather than RBLX's ~25-month estimated paying-user life, so the bookings-vs-revenue gap closes within roughly a year of any growth flatten — explicitly contrasted with RBLX to prevent over-reading the gap.
- **DUOL-specific catch-all overlay** (D10): slim overlay sitting between Guidance (D9) and Bottom Line (D11), modeled on META's M9. Acknowledges that core 3j handles generic miscellaneous items and lists DUOL-specific topics to explicitly scan for during the transcript walk: app-store policy / rate / channel-mix changes, AI model pricing and sourcing inflection, DET institutional acceptance and competitor actions, general-purpose AI tutor competitive emergence, founder/CEO strategic framing shifts, and engagement-mechanic product changes. Includes an explicit instruction to walk the full transcript (prepared remarks AND Q&A) and a fallback "other transcript items" bucket so no material discussion gets dropped.
- **Five-pillar bottom line** (D11): engagement → paid penetration → ARPPU expansion → operating leverage → per-share value creation, mirroring RBLX's four-pillar structure but with the volume×price subscription decomposition split into two distinct pillars.

### `SKILL.md` — routing table

Added one row to the company-specific modules table:

```
| Duolingo | DUOL | `modules/duol.md` |
```

### What did not change

- Core SKILL.md workflow (Steps 1–5) and section structure (3a–3j) are unchanged.
- All other modules (`modules/*.md`) are unchanged.
- Routing logic is unchanged — DUOL slots into the existing company-specific module slot.

---

## 2026-05-02 — PDF deliverable saved inside per-ticker folder

Updated the **Output Format** section of `SKILL.md` so the final deliverable is a `.pdf` file saved into the **company's own subfolder** within the user's workspace (e.g. `<workspace>/GOOG/GOOG_Q1_2026_Earnings_Analysis.pdf`), not at the workspace root. The markdown intermediate also belongs in the same per-ticker folder.

### Why

User feedback: prior runs produced `.md` files at the workspace root, which (a) didn't render natively for sharing, and (b) cluttered the workspace and separated the analysis from its source documents. The new convention keeps each company's analysis next to its press release and transcript inside that company's folder.

### What changed in `SKILL.md`

- New top-line statement: **"Deliverable: PDF file, saved inside the company's own folder."**
- New step "Identify the per-ticker folder" — guides locating or creating `<workspace>/<TICKER>/` before authoring.
- Pandoc command updated to read input from and write output to `<workspace>/<TICKER>/...` paths.
- Naming convention specified: `<TICKER>_<PERIOD>_Earnings_Analysis.pdf` (e.g. `GOOG_Q1_2026_Earnings_Analysis.pdf`).
- `computer://` share link must point at the PDF inside the per-ticker folder.
- Pre-conversion emoji-stripping guidance retained (🟢🟡🔴 → `[+]` / `[~]` / `[-]` or `Beat` / `In-line` / `Miss`) since xelatex with DejaVu cannot render colored-circle emoji.

### What did not change

- All section structure (3a–3j, modules, scorecard, IOMA framing) is unchanged.
- All modules (`modules/*.md`) are unchanged.
- The intermediate markdown is still useful as a working file and lives alongside the PDF in the per-ticker folder.

---

Session date: 2026-05-02

## Latest update — Shared Cloud / Hyperscaler module + new module category

Refactored the cloud-segment analysis out of `googl.md` into a shared `modules/cloud.md` module so it can be reused for future hyperscaler modules (AWS, Azure / Microsoft Intelligent Cloud, OCI / Oracle, and others). Introduced a new module category — **business-segment modules** — to handle this pattern of cross-company shared analytical structures that aren't industry-wide and aren't universal.

### `modules/cloud.md` — NEW shared module

Covers the durable hyperscaler analytical structure with seven sections:

- **C-1. Cloud Revenue Trajectory** — absolute revenue, YoY and CC growth, sub-line decomposition (infrastructure / platform vs SaaS / productivity), peer-comparison reads, demand-environment commentary
- **C-2. Cloud Operating Margin Trajectory** — operating income / margin / IOMA, multi-year transition framing from losses to profitability, useful-life adjustment as a recurring lever to flag
- **C-3. Backlog (RPO / Equivalent)** — backlog vs revenue growth comparison, weighted-average duration, AI-era contract-lengthening caveat, mega-deal-vs-organic disambiguation
- **C-4. Capacity-vs-Demand Framing** — the critical AI-cycle interpretive lens, with a how-to-interpret table for each framing state (capacity-constrained / demand-constrained / tonal shift)
- **C-5. Capex Linkage to Cloud** — capex / cloud revenue intensity ratio, visible-cloud-returns cross-check across C-1, C-2, capex
- **C-6. AI Services Contribution Framing** — captures whatever AI-services framing is given (run-rate / contribution to growth / qualitative), training vs inference mix
- **C-7. Cloud-Segment Bottom Line** — six-pillar synthesis to feed into the company-specific overall Bottom Line

The module is **not** loaded universally — it's loaded only when a company-specific module references it. The company module is responsible for adapting the framings to its specific peer set, sub-line names, and disclosure conventions.

### `modules/googl.md` — A5 refactored

A5 ("Google Cloud — Revenue, Margin, and Backlog") was replaced with a slim GOOGL-specific overlay ("Google Cloud — Apply Shared Cloud Module") that:

1. **References `modules/cloud.md`** for the durable framework (revenue, margin, backlog, capacity-vs-demand, capex linkage, AI contribution, segment bottom line)
2. **Adds GOOGL-specific overlays** that don't generalize: peer set for revenue comparison (AWS, Azure as the two benchmarks), sub-line decomposition naming (GCP vs Workspace), the GCP-specific narrative arc (sustained losses → operating profitability transition), and the note that capacity-constrained framing has been particularly active at GCP

A5 is now ~22 lines (down from ~48 lines), with the duplicated framework content living in the shared module instead.

### `SKILL.md` — new routing category

Added a **"Business-segment modules"** section to the routing table, alongside industry / company-specific / universal modules. The current table has one row (Cloud / Hyperscaler) referenced by `googl.md`; future hyperscaler modules will trigger it as well.

Updated the routing logic to a 5-step sequence (was 4-step):
1. Always load `valuation.md`
2. Check for company-specific module
3. If no company module, check for industry module
4. **NEW:** If a loaded module references a business-segment module, load that too
5. If neither company nor industry applies, complete core analysis only

### Design principle

Business-segment modules sit between industry-wide modules (which apply to every company in an industry, e.g. all telecoms) and company-specific modules. They cover **analytical structures shared across companies that are otherwise in different industries** — Cloud is shared by Alphabet (a consumer-internet company), Amazon (an e-commerce + cloud company), Microsoft (a productivity-software + cloud company), and Oracle (an enterprise-database + cloud company). None of these companies' industry classifications would naturally trigger a shared cloud module, but they all share the same cloud-segment analytical structure.

This pattern is reusable for other future cross-industry segments — e.g., consumer-financial-services (subprime auto, BNPL), enterprise-software-recurring-revenue, or any other shared business-segment structure that emerges across companies.

---

## Prior update — Alphabet (GOOGL/GOOG) module added

Added `modules/googl.md` — a new company-specific module for Alphabet. Registered GOOGL/GOOG → `modules/googl.md` in the SKILL.md company-specific modules routing table. Now 6 company modules: Alphabet, AT&T, Carvana, Meta, Roblox, Reddit.

### Structural differences from prior consumer-internet modules

Alphabet is fundamentally a **multi-segment conglomerate** rather than a single-platform monetization-and-engagement company. The module structure reflects this — segment-level decomposition is the primary lens, not engagement metrics. Specific design differences from the META/RBLX/RDDT pattern:

- **No engagement-metrics section** at the top — Alphabet does not disclose comparable DAU/MAP-equivalent metrics for Search or YouTube. Engagement context is captured embedded within A2 (Search) and A3 (YouTube) rather than as a standalone section.
- **No volume × price ad decomposition** — Alphabet does not give the equivalent of META's impressions × price-per-ad disclosure for Search. The Search analysis (A2) is therefore necessarily more inferential, framed around growth-rate trajectory and management commentary rather than mechanical decomposition.
- **The Cloud segment gets a dedicated section (A5)** — including RPO backlog, capacity-vs-demand framing, and IOMA. This is structurally more like analyzing AWS / Azure than analyzing an ad platform; no consumer-internet module previously needed this.
- **The AI-substitution debate gets its own section (A2)** — uniquely two-sided at Alphabet: AI integration **into** Search (defensive franchise preservation) vs. LLM substitution **away from** Search (offensive risk). The framing is structural; specific products are not named.
- **Guidance practice differs materially** — Alphabet doesn't give explicit revenue / EPS ranges. A9 reflects the qualitative directional commentary practice and notes that standard forward IOMA is generally not computable from formal guidance; trailing segment-level IOMA is the more reliable forward read.

### Module structure

- **Alphabet Context** — five-pillar thesis backdrop covering Search durability through AI substitution, YouTube, Cloud, AI capex, and capital return discipline
- **Reporting Structure — Critical Definitions** — sub-line definitions (Search & other / YouTube ads / Network / Subs+Platforms+Devices), TAC, RPO, Other Bets
- **A1. Google Services — Revenue Decomposition** — four-sub-line table with reads on Search acceleration, YouTube relative growth, Network structural decline, and Subscriptions mix
- **A2. Search — The AI Substitution Debate** — the central thesis question, framed structurally without anchoring on specific AI products. Includes the Search growth-rate scoreboard reads
- **A3. YouTube — The Dual-Revenue Engine** — captures both YouTube ads (in Services) and YouTube subscriptions (in Subs+Platforms+Devices), CTV and short-form video framing without product names
- **A4. Google Services Operating Margin** — Services-only IOMA as the cleanest operating-leverage read; TAC trajectory framing
- **A5. Google Cloud — Revenue, Margin, and Backlog** — peer-comparison growth, operating margin transition, RPO dynamics, capacity-vs-demand framing
- **A6. Other Bets — Trajectory and Waymo Visibility** — Waymo as the emerging materiality watch within the segment
- **A7. Capex and AI Infrastructure Investment** — capex/revenue ratio, D&A trajectory and useful-life adjustments, visible-AI-returns cross-check across A2/A5/A4
- **A8. Capital Structure and Capital Return** — buyback-vs-SBC math, dividend trajectory, debt issuance, dual-class share structure noted for completeness
- **A9. Guidance Specifics** — reflects Alphabet's qualitative-only guidance practice; tonal-shift watch list
- **A10. Alphabet-Specific Overlay for the Catch-All** — five GOOGL-specific scan items: DOJ Search remedy and US antitrust, EU DMA, discrete one-time items (equity-investment gains/losses, useful-life adjustments, EU fines, restructuring), distribution-deal disclosures, Waymo commercialization milestones beyond A6
- **A11. Alphabet-Specific Bottom Line** — five-pillar synthesis tied to A1–A8 evidence sources

### Anti-hardcoding discipline applied

Same principle as prior modules — durable framings persist, specific products and features rotate. GOOGL module avoids naming:
- Specific AI products, model names, or chip vendors (TPU generations, Gemini, etc.)
- Specific Cloud product names or partner deals
- Specific YouTube product names beyond the disclosed reportable structure
- Specific antitrust matter case names (DOJ Search remedy is named because it's the structural framing; specific motion or appeal names are not)
- Specific Waymo metro names or fleet partners

The framings these slot into (AI integration into Search vs LLM substitution, Cloud capacity-vs-demand, Waymo commercialization milestones) are the durable structure; the analyst captures rotating specifics from each quarter's disclosures.

---

## Prior update — Meta (META) module added

Added `modules/meta.md` — a new company-specific module for Meta Platforms, applying the consumer-internet / ad-platform pattern established in the RBLX and RDDT modules. Registered META → `modules/meta.md` in the SKILL.md company-specific modules routing table.

### `modules/meta.md` — structure

Following the RBLX/RDDT pattern (durable framings with rotating specifics, no hardcoded product names, HTML tables for readability, slim catch-all overlay since core 3j now handles generics):

- **Meta Context** — five-pillar thesis backdrop spanning Family of Apps, ad decomposition, FoA margin discipline, Reality Labs, and AI capex / capital return
- **Meta Reporting Structure — Critical Definitions** — Family DAP, Family MAP, ARPP, Ad impressions delivered, Average price per ad. Notes on which metrics replaced legacy Facebook DAU/MAU disclosures
- **M1. Family of Apps — Engagement Metrics** — Family DAP/MAP, stickiness ratio, engagement intensity commentary, per-app management framing without anchoring on which app matters most
- **M2. Family of Apps — Ad Decomposition: Volume × Price** — Meta's signature impressions × price-per-ad disclosure, with the four mix-state reads (both up / volume up price down / volume flat price up / both down) and what to extract from management's driver attribution. AI-targeting maturation framed generically rather than naming specific products that rotate
- **M3. Family of Apps — Geographic Revenue Mix** — US&C, Europe, APAC, RoW; ARPP-by-region with reads on US&C as the demand-signal anchor, Europe as the regulatory-signal anchor, and APAC/RoW as the runway-vs-dilution tension
- **M4. Family of Apps — Revenue and Operating Margin** — FoA-only margin and IOMA as the cleanest core-business profitability read, stripping out RL drag
- **M5. Reality Labs — The Investment Cycle** — revenue and operating-loss trajectory, hardware vs software/services mix, hardware category framing (immersive / mixed-reality / consumer wearables / enterprise) without naming specific products, tonal shift on payoff timing, RL-loss-as-%-of-FoA-OI as the materiality check
- **M6. Capex and AI Infrastructure Investment** — capex / revenue ratio, AI vs non-AI capex mix, visible-AI-returns cross-check against M1 / M2 / M5, capex guidance change tracking, and explicit note not to anchor to specific AI products / vendors / model architectures
- **M7. Capital Structure and Capital Return** — buyback-vs-SBC math, dividend trajectory, debt issuance, diluted share-count direction
- **M8. Meta Guidance Specifics** — standard guide metrics (revenue / total expenses / capex / RL loss direction / ETR), forward IOMA framing including FoA-only forward IOMA, capex-raise-as-highest-magnitude-signal note, beat-and-raise pattern (similar to RDDT's expectations-management dynamic)
- **M9. Meta-Specific Overlay for the Catch-All** — slim CVNA-C10-style overlay with four Meta-specific items: EU gatekeeper-regime developments, mobile-platform policy changes (Apple ATT historical reference), antitrust / divestiture-risk commentary, new first-party app / product-surface progress
- **M10. Meta-Specific Bottom Line** — five-pillar synthesis tied to M1–M7 evidence sources

### Anti-hardcoding discipline applied

Same principle as the RDDT rework — durable framings persist, specific products and features rotate. Meta module avoids naming:
- Specific AI products, model architectures, or chip vendors
- Specific Reality Labs hardware products (framed by category instead)
- Specific ad-tech features (Advantage+ etc.)
- Specific consumer apps beyond the established Family of Apps (Threads etc. captured under "new first-party apps" overlay)
- Specific antitrust matter names or court venues

The framings these would slot into (AI-targeting maturation, immersive vs mixed-reality vs wearables, antitrust / divestiture risk) are the durable structure; the analyst captures the specific names and details from each quarter's disclosures.

### `SKILL.md` changes

Added Meta to the company-specific modules routing table (now 5 company modules: AT&T, Carvana, Meta, Roblox, Reddit). No changes to core sections.

---

## Prior update — General catch-all (Section 3j) added at core skill level

Refactored the catch-all from an RDDT-specific section into a generic Section 3j at the core skill level so that miscellaneous / unanticipated items are swept up for **every** company analyzed, not just RDDT. The previous RDDT-only catch-all (added earlier in this session) and the CVNA C10 pattern were the trigger for promoting this to a general framework feature.

### `SKILL.md` changes

- **NEW Section 3j — Miscellaneous & Other Watch Items (catch-all)** — placed between 3i (Stock Reaction Context) and Step 4 (Bottom Line) so it runs for every analysis regardless of which module loads. Structured as a deliberate sweep, not a checklist:
  - Framed as: walk through the press release, supplemental tables, 8-K exhibits, prepared remarks, and Q&A one more time and capture anything material to the thesis or next 1–4 quarters that's not already covered in 3a–3i.
  - Provides common-bucket prompts (M&A and divestitures, regulatory / legal / policy, restructuring and headcount, accounting changes / restatements, subsequent events, executive and board changes, currency / tax / below-the-line, macro and geographic exposure, customer concentration, supply chain / sourcing, ESG / governance / reputational, material Q&A items not captured elsewhere) — explicitly framed as prompts to scan against, not a prescription, so the section doesn't itself become a rigid checklist that ages.
  - Output guidance: terse 4-line per-item format (what / why / quantification / follow-up flag); instructs writing "Nothing material beyond what's covered in 3a–3i this quarter" when applicable rather than padding.
- **Updated Output Format** to reference 3a through 3j (was 3a–3i)
- **Updated routing logic** — "core 8-section analysis" → "core 10-section analysis (3a–3j)"

### `modules/rddt.md` changes

- **Removed the RDDT-specific "Miscellaneous — Topics Not Captured Above"** section that was added earlier in this session. The content was largely generic catch-all framing now duplicated by 3j; truly RDDT-specific items (platform policy, content moderation, founder activity, lockup expirations, DAUq methodology shifts) are still capturable under 3j's prompts. If RDDT-specific overlay framing becomes useful later, it should be added back in a much more focused form rather than as a general catch-all.

### `modules/cvna.md` changes

CVNA's `C10. Miscellaneous — Topics Not Captured Above` was **slimmed down to a CVNA-specific overlay** and renamed `C10. CVNA-Specific Overlays for the Catch-All`. Generic categories (new products, partnerships in general, marketing, workforce, capital allocation, industry/competitive, Q&A) were removed since 3j now handles them. Retained as CVNA-specific overlays on top of 3j:
1. **Manheim Used Vehicle Value Index commentary** — used-car pricing benchmark; specific to CVNA's GPU exposure
2. **ADESA site openings / conversions / closures** — one-off site-level events distinct from the cumulative integration count tracked in C3
3. **CARLI and internal tooling updates** — CVNA's proprietary AI/ML stack; qualitative commentary distinct from the unit-economics metrics in C2
4. **Fleet partners and OEM / wholesale-channel relationships** — wholesale-supply / wholesale-demand additions specific to CVNA's vertically-integrated model

Section renamed to clarify it's an overlay on 3j, not a parallel catch-all. Length: ~26 lines down to ~14 lines (excluding heading). The slim version directs the analyst to file each captured item under whichever 3j bucket fits most naturally, with the four CVNA overlays as additional CVNA-specific scan prompts.

---

## Prior update — RDDT module rework: de-hardcoding + table styling

Reworked the RDDT module based on user feedback that several sections were too hard-coded for a quickly-evolving business and that tables were small / hard to read.

### `modules/rddt.md` — content changes

- **RDDT Advertising Revenue Detail (formerly R4)** — fully reworked from a fixed-checklist of named ad-tech products (conversions API, pixel, automated bidding, dynamic product ads, named verticals like CPG/retail/gaming/financial-services) to a framework-driven section. The analyst is now instructed to:
  1. Walk the call/letter/Q&A and capture what management actually surfaced this quarter — without pre-filtering by category;
  2. Track recurring themes / language as a qualitative narrative;
  3. Capture quantified disclosures verbatim in Reddit's own framing rather than forcing into a static template;
  4. Flag disappeared disclosures as a soft signal.
  Durable framings (performance vs. brand mix, advertiser breadth, auction dynamics, advertiser tooling, investment-to-revenue lag) are kept as organizing dimensions because these persist across cycles even as the specific products / features within them rotate.

- **Reddit Context (thesis backdrop)** — generalized the "ad platform maturation" pillar from "performance ad share, machine-learning targeting, conversions API / pixel adoption" to a general description with a pointer to the Advertising Revenue Detail section for how to track without anchoring on any single feature.

- **RDDT Search & Generative AI Tailwinds** — generalized references to specific product names that will date:
  - "Google's AI Overviews and Search Generative Experience" → "Google's generative search features (whatever Google's current branding — AI Overviews, Search Generative Experience, or successors)"
  - "LLM responses (ChatGPT, Gemini, Claude, Perplexity)" → "Major LLM products (the leading consumer LLMs at the time of analysis)"
  - "Reddit Answers, etc." → "whatever they currently call their on-platform AI product"

### `modules/rddt.md` — table styling changes

All five tables in the RDDT module converted from markdown to HTML with explicit inline styles for readability:

- `font-size: 16px` (up from default ~14px markdown rendering)
- `padding: 12px 14px` per cell (more breathing room than default)
- `width: 100%` (tables fill the available width rather than collapsing to content)
- Subtle borders using `rgba(128,128,128,0.25)` so they read in both light and dark mode
- Headers use `border-bottom: 2px solid` for clearer separation

Tables converted: (1) DAUq / WAUq / Logged-in / Logged-out definitions table, (2) user metrics capture table, (3) ARPU analysis table, (4) margin trajectory table, (5) RDDT guide metrics table.

Note on design tradeoff: HTML tables make the SKILL.md file more verbose to read as raw text, but produce more readable output when the skill is run. Other modules (RBLX, ATT, CVNA, telecom, valuation) retain markdown tables — let me know if you want those converted to the same style.

---

## Prior update — RBLX and RDDT modules added

Session date: 2026-05-01

Added two new company-specific modules:

- **`modules/rblx.md` (NEW)** — Roblox company-specific module covering: bookings vs. revenue accounting note (with deferred-revenue reconciliation and bookings-based IOMA variant), R1 engagement metrics (DAUs / hours engaged / ABPDAU with 17+ cohort and US-vs-international reads), R2 bookings/revenue/deferred-revenue tie-out, R3 cost structure (app-store fees, infrastructure, DevEx as variable cost), R4 developer exchange and creator economics, R5 margin and operating leverage with FCF deferred-revenue tailwind caveat, R6 SBC and dilution watch with FCF-per-diluted-share framing, R7 new monetization rails (ads, real-money commerce, subscriptions, AI tools), R8 RBLX guidance specifics with dual revenue-based and bookings-based forward IOMA, R9 RBLX-specific bottom line.

- **`modules/rddt.md` (NEW)** — Reddit company-specific module covering: DAUq / WAUq / logged-in vs logged-out user metric definitions, ARPU analysis (US vs international with Simpson's-paradox warning on consolidated mix), advertising revenue decomposition (performance vs brand mix, auction dynamics, self-serve vs managed, vertical mix), Other revenue / data licensing dynamics, margin trajectory and profitability inflection, SBC + NOL carryforwards + dilution watch (with valuation allowance release flag and cash-tax shield FCF tailwind note), search and generative AI tailwinds vs risks (two-edged dynamic), RDDT guidance specifics with elevated forward IOMA calibration, RDDT-specific bottom line.

- **`SKILL.md`** — added RBLX → `modules/rblx.md` and RDDT → `modules/rddt.md` to the company-specific modules table in Step 5.

---

## Prior update — Core skill expansion + CVNA module

Substantial expansion of the core earnings-analysis skill plus a new company-specific module for Carvana (CVNA) and a new guidance section in the AT&T module.

## SKILL.md (188 → 370 lines)

### Frontmatter
- Description trimmed to 779 chars (under the 1024-char Anthropic upload limit). Trigger phrases preserved verbatim; capability summary kept brief. The body of the skill carries the full capability detail, which doesn't count against the description limit.

### Step 3 — Detailed sections (renumbered/expanded)
- **3e. Guidance** — replaced four-bullet stub with structured analysis:
  - Next-quarter guidance table with Low/High/Midpoint/Prior-Year-Same-Q Actual/Implied YoY%
  - Forward IOMA computation (next-quarter), with pessimistic/optimistic range and interpretation vs. trailing IOMA from 3c
  - Full-year guidance table with prior-quarter's-FY-guide-midpoint column for raise/lower/narrow/maintain detection
  - Forward FY IOMA
  - Qualitative read (direction, vs. consensus with beat-and-raise quality framing, tone, scenario caveats)
- **3f. Balance Sheet (YoY)** — new detailed YoY table covering: cash, ST/LT investments, AR, inventory, PP&E, AP, ST/LT/total/net debt. Per-bucket read guidance and strengthening/stable/weakening verdict.
- **3g. Cash Flow Statement (YoY)** — new section split into:
  - OCF and major drivers (NI, D&A, SBC, working capital, other) with one-time items watch and SBC-vs-D&A composition note
  - Capex and FCF — explicitly excludes financial-instrument purchases/sales; flags acquisitions and strategic investments separately
  - Capital allocation — buybacks, dividends, gross debt issuance/repayment, net debt issuance
  - **Diluted share count (YoY)** — trailing weighted-avg diluted/basic shares, down/flat/up read, cross-check against buyback dollar spend
  - **Forward share-count guide (if disclosed)** — current vs. FY-end guide with prior-quarter's-FY-guide column; covers the explicit-guide path and the EPS-and-net-income back-into path; reads for further reduction / flat / growth
- **3h. Management Commentary & Tone** — was 3g
- **3i. Stock Reaction Context** — was 3h

### Step 5 — Routing
- Added Carvana (CVNA) → `modules/cvna.md` to the company-specific modules table.

## modules/cvna.md (NEW — 496 lines)

New company-specific module for Carvana. Initially installed from uploaded source, then iteratively refined:

- **Carvana Context** — what CVNA is, segment structure, thesis backdrop
- **CVNA Thesis Tracker** (NEW, top-of-report executive summary):
  - Three-pillar thesis statement: (A) revenue growth + operating leverage, (B) earnings quality / no over-earning via inflated Other GPU, (C) long-term durability of 3M-units / 13.5% Adj EBITDA margin plan
  - Scorecard with 🟢 / 🟡 / 🔴 signals for each pillar
  - Per-pillar scoring rubric mapped to evidence in C1–C11 plus core skill sections
  - Composite read instruction and internal-consistency check vs. C11 bottom line
  - Valuation explicitly out of scope (handled separately later)
- **CVNA Dilution & Share-Count Notes** (orientation for filling out core 3g on CVNA):
  - "No company-issued share count guide" — instruction to mark forward FY share-count guide as `n/a — not guided`
  - Trailing dilution sources: SBC, senior secured PIK notes (debt-for-equity exchange watch), other convertibles/warrants, equity issuance
  - Class A vs. Class B mechanics (Garcia super-voting structure)
  - Practical instructions including regime-change triggers (buyback authorization or debt-for-equity exchange)
- **C1. Unit Economics Scorecard** (volume, GPU bridge, SG&A per unit, profitability)
- **C2. Reconditioning & Operational Efficiency**
- **C3. ADESA Integration Progress**
- **C4. Balance Sheet Strength / Weakness**
- **C5. Consumer Health & Demand Backdrop**
- **C6. Auto-Loan Origination, Sale, and ABS Performance**
- **C7. Liquidity Pipeline & Capital Partner Access**
- **C8. Headline Risk Watch** — durable description of related-party / DriveTime watch item (no longer references Gotham City Research January 2026 short report)
- **C9. Long-Term Plan Tracker**
- **C10. Miscellaneous — Topics Not Captured Above**
- **C11. Carvana-Specific Bottom Line**
- Source-attribution discipline at the end

## modules/att.md (93 → 127 lines)

- **NEW A7. AT&T Guidance Specifics** — pre-loaded checklist for filling out core 3e on AT&T:
  - Notes that AT&T is a full-year guider (no quarterly revenue/EPS guide)
  - Standard FY guide metrics table: Mobility service revenue growth, consolidated Adj EBITDA growth, Adj EPS, capital investment, FCF, net-debt-to-EBITDA leverage
  - Explicit warning that AT&T's "capital investment" includes vendor financing payments — not just cash capex
  - Less-consistent items watch list
  - Forward IOMA notes specific to AT&T (low-growth top line produces large/negative IOMA — interpret with magnitude caveat; prefer Adj EBITDA over Adj OI; FCF-based IOMA overlay)
  - Beat-and-raise pattern note: AT&T historically maintains rather than raises FY guidance; an actual raise is unusual and thesis-positive
- **A8. AT&T-Specific Bottom Line** — was A7

## Unchanged

- `modules/telecom.md` — no changes
- `modules/valuation.md` — no changes

## Suggested commit message

```
Expand earnings-analysis skill: forward IOMA, BS/CF YoY, share count tracking, CVNA module

- Add structured guidance section (3e) with forward IOMA on next-quarter and FY guides
- Add detailed balance sheet YoY analysis (3f) covering cash, investments, AR/AP, PP&E, inventory, debt structure, net debt
- Add cash flow statement YoY analysis (3g) with OCF driver decomposition, capex (excluding financial instruments), capital allocation, and diluted share count tracking with forward FY guide
- Renumber 3g/3h to 3h/3i; update output format reference
- Add CVNA company-specific module with three-pillar thesis tracker, dilution & share-count notes, and structural sections C1–C11
- Add A7 AT&T Guidance Specifics with capital-investment-vs-capex warning and AT&T-specific forward IOMA calibration
- Trim frontmatter description to fit under 1024-char upload limit; trigger phrases preserved
```

---

# v3 (2026-05-28): Step 0 document integrity check + HTML output

## Summary

- Added **Step 0 — Document Integrity Check** as a mandatory pre-analysis pass: required-docs presence, parse/extract test, period and ticker consistency, key financial-table presence, end-of-document sanity, page-count sanity.
- Reframed the **Inputs** section as must-have (press release OR shareholder letter, transcript) vs optional (presentation), with explicit "stop and ask the user" behavior when a must-have is missing.
- **Switched output format from PDF to HTML** — single self-contained `.html` file with embedded CSS, sticky table of contents with anchor links, and color-coded signal badges in the scorecard (`badge-pos` / `badge-mid` / `badge-neg` / `badge-neu`). Replaced the pandoc/xelatex PDF build steps with a pandoc HTML pipeline.
- Updated the frontmatter description to mention the integrity check and HTML deliverable so the skill triggers and signals correctly.
- Updated the Notes section: removed the stale "if transcript is not provided, proceed" line (since transcript is now must-have); added explicit note that Step 0 is not optional.

## Files changed

- `SKILL.md` — frontmatter description, Inputs section, new Step 0 inserted before Step 1, Output Format section rewritten for HTML, Notes section updated.

## Unchanged

- All `modules/*.md` files — module bodies are output-agnostic and require no changes for the format switch.

## Suggested commit message

```
v3: Add Step 0 document integrity check; switch output from PDF to HTML

- New Step 0: required-docs presence, parse test, period/ticker consistency, key financial-table presence, end-of-doc sanity
- Inputs reframed as must-have (press release/shareholder letter + transcript) vs optional (presentation); stop-and-ask behavior when must-have missing
- Output format changed from PDF (pandoc/xelatex) to single self-contained HTML (pandoc + embedded CSS, sticky TOC, color-coded signal badges)
- Frontmatter description updated; Notes section updated to reflect new must-have semantics and mandatory Step 0
```
