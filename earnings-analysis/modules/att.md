# AT&T Inc. (T) — Company-Specific Module

Read this module when analyzing AT&T earnings. It builds on `modules/telecom.md`, which owns the generic telecom KPI definitions and reads (T1–T8). This module adds AT&T's segment structure, rows, targets and thesis hooks only. It refers to the telecom sections by ID and does not restate them.

**Rewritten 7 Dec 2026 for the structure AT&T has reported since 1Q26.** The old segments were Mobility, Consumer Wireline and Business Wireline. They are replaced by:
- **Advanced Connectivity** — 5G wireless, fiber and fixed-wireless home internet, and business fiber and advanced services, with Consumer and Business supplemental splits.
- **Legacy** — copper-based services; operating expenses are direct costs only.
- **Latin America** — Mexico wireless, held for sale from 30 Sep 2026.
- **Corporate & Other.**

Mobility supplemental results ended with 3Q26. Pre-2026 Mobility / Consumer Wireline / Business Wireline history is a different basis.

**The organizing principle: three businesses, three questions, one balance sheet.**
- **Advanced Connectivity is the growth engine.** Grade it on converged volume and on price together, and on whether its operating leverage is operational or comes from depreciation running off on fully depreciated copper-era assets.
- **Legacy is a managed run-off.** Grade it on whether direct costs come out as fast as revenue falls, and on the copper decommissioning schedule.
- **Latin America is an exit.** Track it to close, then drop it.
- **The balance sheet sits over all three.** Leverage rose with the EchoStar spectrum purchase, AT&T runs a multi-year capital-return plan, and the deleveraging path depends on asset proceeds.

Every driver management cites is a hypothesis. Test it in place under an **"Attribution check"** line (claim-check method). Management may well be right.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies. Each fact, table and read is written **once**, in its owning section. Every other section cites it by ID ("per A3").

| Topic | Owner | Everyone else |
|---|---|---|
| Segments, supplemental splits, continuing vs discontinued basis, KPI definitions, capital investment / FCF / leverage definitions, guidance cadence, document set | **Definitions table** | cite the rule, never restate it |
| Segment table — AC (Consumer / Business), Legacy, Latin America, Corporate & Other — with segment IOMA and the D&A share of operating-income growth | **A1** (renders in the core 3d slot; carries the 3d-3 rows) | A11 scores it |
| Wireless KPIs | **A2**, with AT&T rows on telecom T1–T3 | A8 compares them |
| Advanced home internet: fiber and Internet Air, locations, penetration, ARPU, convergence | **A3**, with AT&T rows on telecom T6–T7 | A8 compares them |
| Business inside AC, and the old Business Wireline continuity proxy | **A4** | — |
| Legacy run-off: cost-out ratio, copper decommissioning ladder, approvals, copper monetization | **A5** | A9 cites the Legacy guide |
| Net debt, leverage, interest, subsidiary preferreds | **core 3f**, with A6's extra rows and reads | — |
| Capital investment vs capex, FCF, dividend coverage, buybacks vs FCF, receivable sales, asset-proceeds ledger | **core 3g**, with A6's extra rows and reads | — |
| Portfolio, spectrum and network events (EchoStar, Lumen fiber and the fiber JV, Mexico sale, satellite JV) | **A7** | A6 cites proceeds status; 3j cites A7 |
| Competitive context against same-quarter peer prints | **A8** | — |
| Guidance table, implied remaining-quarter maths, forward IOMA proxy, beat-and-raise pattern | **core 3e**, annotated per A9 | — |
| Catch-all | **core 3j**, with A10's prompts | — |
| Bottom line | **A11 replaces core Step 4 and telecom T9.** One bottom line per report. | — |
| IOMA / ROIC conventions, extra trend charts, valuation hook, durable named franchises | **Appendix** | — |
| Filing-note mapping for the filing pass | **Filing Watch** (filing pass only) | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Definitions — AT&T Reporting Structure (2026 basis)

| Term | Rule |
|---|---|
| **Segments** (effective with 1Q26 reporting) | Advanced Connectivity (AC); Legacy; Latin America; Corporate & Other. The 10-Q segment note and the trending schedule recast prior-year quarters to this structure; always use the recast series. **Never splice** pre-2026 Mobility / Consumer Wireline / Business Wireline figures onto the new series. Where a pre-2026 comparison is unavoidable, label it "old basis". |
| **AC service lines** | Wireless service; Advanced home internet (consumer AT&T Fiber + AT&T Internet Air); Business fiber and advanced connectivity; Business transitional and other; Other service. Equipment is separate. |
| **AC Consumer / AC Business** | Supplemental splits of AC: revenue, operations and support, D&A, operating income, EBITDA. Found in the schedules' "Supplemental Information – Advanced Connectivity" and the 10-Q MD&A. |
| **Legacy** | Copper-based consumer and business services. **Operating expenses are direct costs only.** Shared network costs and copper-era D&A sit in AC, so Legacy operating income = Legacy EBITDA. Legacy margin is not an economic margin: never compare it with AC's. Decommissioning savings in shared costs show up in **AC** operations and support and AC D&A, not in Legacy. |
| **Latin America** | Mexico wireless, the whole segment. Held for sale in continuing operations from 30 Sep 2026; the impairment is booked in Corporate & Other, not in the segment. Under held-for-sale accounting depreciation stops, which flatters operating income and EPS against the prior year until close. The 2027–28 outlook excludes it. After close, drop the segment and re-base consolidated growth (state the re-base). |
| **Discontinued operations** | Forged Fiber 37: the fiber network assets acquired from Lumen (closed 2 Feb 2026), held for sale and moving into the fiber JV (A7). The acquired **customer relationships stay in AC.** Every core section runs on **continuing operations**. |
| **Mobility supplemental** | Provided only through 3Q26. From 4Q26 telecom T3 (EBITDA service margin) uses **AC Consumer EBITDA ÷ AC Consumer service revenue**, labelled "AC Consumer EBITDA service margin (proxy — includes home internet)". If the Consumer service-revenue split is not disclosed, use AC EBITDA ÷ AC service revenue, labelled. Never compare the proxy with the old Mobility series. |
| **Locations reached with fiber** | Owned & Operated (passed by AT&T's network) + **Fiber Ventures** (the acquired Lumen business, Gigapower and other open-access providers). It replaces the old "passings" metric. Always show the split, because Fiber Ventures locations carry different economics and penetration. |
| **Consumer fiber penetration** | As AT&T defines it, on consumer locations served. Acquired and Ventures locations dilute it, so a falling rate after footprint additions is not by itself a demand signal. |
| **Converged customers / convergence rate** | AT&T Fiber + Internet Air connections whose primary account holder also has consumer postpaid phone. Rate = converged ÷ advanced home internet connections. AT&T also gives an AT&T Fiber-only rate, and labels the metric "subject to revision". |
| **Capital investment** | Capex **plus** cash paid for vendor financing. It is the guided figure, not cash capex. |
| **Free cash flow** | Cash from operations (continuing) − capex − vendor-financing payments. It excludes discontinued operations; historic DIRECTV distributions were excluded too. |
| **Net debt / adjusted EBITDA** | AT&T's own ratio. It excludes the **subsidiary preferred interests** (Tower Holdings, Telco LLC), which sit in noncontrolling interest and are debt-like, and operating leases. Show both as memo rows (A6). |
| **Adjusted EPS** | Excludes dispositions, merger and integration costs, actuarial gains and losses, significant impairments and abandonments, employee separation, other material gains and losses, and amortization of certain acquired intangibles. It **keeps** the pension prior-service-credit amortization, which is running off through 2028 and is a structural headwind to adjusted EPS growth. |
| **Guidance cadence** | Full year plus a multi-year outlook (currently 2026–28), set on the Q4 call and updated each print. No quarterly revenue or EPS guide. The CFO sometimes gives a point figure for the remaining quarter (e.g. Q4 FCF). |
| **Document set** | Earnings release (8-K Ex. 99.1); Financial and Operational Schedules and Non-GAAP Reconciliations (statements, segments, KPIs); **Trending Schedule** (PDF and xlsx, about 13 quarters on the current basis — the best Step 2b source); slides; the LSEG verbatim transcript posted on AT&T IR, which satisfies the must-have; 10-Q / 10-K. All are on `investors.att.com/financial-reports/quarterly-earnings/<YYYY>`. IR PDFs download with a plain curl. |

---

## Reference Anchors — last updated Q3 2026 (quarter to 30 Sep 2026; reported 21 Oct 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Source tags:
- **[PR]** — earnings release
- **[Sched]** — financial and operational schedules / trending schedule
- **[10-Q]** / **[10-K]**
- **[Call]** — AT&T-posted verbatim transcript
- **[derived]** — computed from tagged inputs

All anchors were taken from the primary documents in the T folder during the Q3 2026 run.

**Segment P&L, 3Q26 vs 3Q25 ($M; recast basis)** [PR; 10-Q segment note; Sched]

| | 3Q26 | 3Q25 | YoY |
|---|---|---|---|
| AC revenue | 29,481 | 27,503 | +7.2% |
| ↳ AC service revenue | 23,902 | 22,529 | +6.1% |
| ↳ Wireless service | 17,764 | 16,926 | +5.0% |
| ↳ Advanced home internet | 2,975 | 2,411 | +23.4% |
| ↳ Business fiber and advanced connectivity | 1,992 | 1,832 | +8.7% |
| ↳ Business transitional and other | 1,023 | 1,198 | −14.6% |
| ↳ Equipment | 5,579 | 4,974 | +12.2% |
| AC D&A | 4,702 | 5,076 | −7.4% |
| AC operating income (margin) | 7,628 (25.9%) | 6,417 (23.3%) | +18.9% |
| AC EBITDA (margin) | 12,330 (41.8%) | 11,493 (41.8%) | +7.3% |
| AC Consumer EBITDA (margin) | 10,313 (44.7%) | 9,701 (45.6%) | +6.3% |
| AC Business EBITDA (margin) / operating income | 2,017 (31.4%) / 288 | 1,792 (28.8%) / (215) | +12.6% / swing to profit |
| Legacy revenue / direct costs | 1,519 / 1,021 | 2,013 / 1,334 | −24.5% / −23.5% |
| Legacy EBITDA (margin) | 498 (32.8%) | 679 (33.7%) | −26.7% |
| Latin America revenue / EBITDA | 1,240 / 236 | 1,095 / 199 | +13.2% / +18.6% |
| Mobility supplemental EBITDA service margin (last print of the series) | 58.6% | 57.3% | +130 bps |

**Consolidated, 3Q26** [PR]
- Revenue $32.3B, +5.3%. Adjusted EBITDA $12.5B, +5.4%. Adjusted EPS $0.65 vs $0.54.
- FCF $5.0B vs $4.9B. Capital investment $5.6B; capex $5.1B; vendor-financing payments $0.5B.
- Total debt $159.6B; net debt $149.8B. Net debt / adjusted EBITDA 3.13x, against 2.68x in 2Q26 [Call].
- Subsidiary preferred interests in NCI ≈ $15–16B [10-Q / 10-K; RE-VERIFY].

**KPIs, 3Q26** [PR; Sched]
- **Wireless:** postpaid phone net adds 379K (3Q25: 405K); postpaid phone churn 0.92% (flat); postpaid phone ARPU $58.90 (+4.0%); consumer postpaid ARPA $163.07 (+4.9%); upgrade rate 3.7% (3Q25: 4.1%); FirstNet connections 8.7M.
- **Home internet:**
  - Fiber net adds 442K (AT&T Fiber 416K + business fiber 26K).
  - Internet Air net adds 280K, plus business fixed wireless 47K.
  - Total AC internet net adds 769K (record).
  - Connections: AT&T Fiber 12.56M; Internet Air 2.23M.
- **Locations:** 39.7M reached (34.7M Owned & Operated + 5.0M Fiber Ventures). Consumer fiber penetration 38% (3Q25: 40%).
- **ARPU:** AT&T Fiber $70.35 (−4.3%); Internet Air $57.97 (−6.9%).
- **Convergence:** converged customers 6.34M; convergence rate 42.8% (AT&T Fiber-only 40.8%).
- **Legacy:** DSL connections 2.07M.
- **Copper retirement:** more than 100 wire centers have no customers on legacy services [Call].

**Outlook as of 21 Oct 2026** (continuing operations; 2027–28 exclude Mexico) [PR]

| Item | Outlook |
|---|---|
| Service revenue | Low-single-digit growth a year, 2026–28 |
| AC service revenue | Mid-single-digit growth a year; 5%+ in 2026 |
| Legacy service revenue | Down 20%+ in 2026; immaterial by end-2029 |
| Adjusted EBITDA | Upper portion of the 3–4% range in 2026; 5%+ by 2028 |
| AC EBITDA | Mid-to-high single digits a year; 6%+ in 2026 |
| Legacy EBITDA | Negative after 2027, until direct copper costs are substantially eliminated |
| Adjusted EPS | "$2.40 range" in 2026 (raised from $2.25–2.35); double-digit 3-year CAGR through 2028 |
| Capital investment | $23–24B in 2026; $22–23B a year in 2027–28 (cut by $1B) |
| FCF | $18B+ (2026), $19B+ (2027), $21B+ (2028) |
| Capital returns | $45B+ over 2026–28: dividend $1.11 a share annualized; buybacks $24B+, including ~$10B in 2026 |
| Leverage | Net debt / adjusted EBITDA back to the 2.5x range during 2029 |

**Network targets** [PR; Call]
- Fiber locations: 40M+ by end-2026; 60M+ by end-2030.
- Copper-based services discontinued in **50% of wire centers outside California by end-2027**, and substantially all by end-2029. The release footnote says approvals could delay this beyond 2029.

**Dated events** [PR; 10-Q]
- **Lumen mass-markets fiber** acquisition closed 2 Feb 2026.
- **EchoStar spectrum** (600 MHz and 3.45 GHz licences, ~$23B) closed at the end of July 2026. Interest is capitalized until the licences are ready for use.
- **Fiber JV** agreed 6 Oct 2026, with GIP (BlackRock) and CPP Investments. It includes Gigapower and the acquired Lumen fiber assets; AT&T sells a controlling interest. Close expected 1H27.
- **Mexico wireless sale** to Grupo Televisa and Fintech Holdings agreed 13 Oct 2026, for about $2.0B cash at closing plus contingent benefits. Close expected 1Q27. A $2.6B impairment was booked in 3Q26.

**Accounting watch** [10-Q vs 10-K]
- The contract-cost amortization period is described as 3–7 years in the 3Q26 10-Q, against 3–5 years in the FY2025 10-K. No effect is disclosed.

**Dilution pace (proposed in the Q3 2026 run):** 0.5% a year (FY23 0.45%, FY24 0.53%, FY25 0.42%). Pending installation in `dilution-register.md`.

---

## A1. Advanced Connectivity Scoreboard (renders in the core 3d slot)

One segment table carries every segment plus the 3d-3 segment-note rows. Rows:
- **AC:** revenue, service revenue, equipment, operations and support, D&A, operating income and margin, EBITDA and margin.
- **AC Consumer and AC Business:** revenue, O&S, D&A, operating income, EBITDA and margin.
- **Legacy:** revenue, direct costs, EBITDA and margin.
- **Latin America:** revenue, EBITDA; until close.
- **Corporate & Other:** O&S, impairments and restructuring, transaction and legal items, adjusted EBITDA.

**Standard computations every print:**
- **D&A share of ΔAC operating income** = −ΔAC D&A ÷ ΔAC operating income. Above ~25%, a material part of the operating leverage is copper-era depreciation running off, not operations. Say so, and grade on EBITDA.
- **AC segment IOMA (EBITDA basis)** = ΔAC EBITDA ÷ ΔAC service revenue. This is the guide-consistent basis; compare it with the forward proxy in A9.
- **AC Consumer vs Business EBITDA margin direction.** Note the sign of Business operating income: it turned positive in 2026 after losses through 2024–25.
- **Pace against the 2026 AC floors** (Reference Anchors): YTD AC service-revenue and AC EBITDA growth, and the growth the remaining quarters must deliver.

**Reads:**
- Which segment carried consolidated EBITDA growth, and how much Legacy and Corporate took away.
- Whether AC O&S grows slower than AC revenue. Copper decommissioning savings in shared network costs land here (Definitions: Legacy).
- **Attribution check** on management's cost explanations (equipment costs, advertising, bad debt, acquired-fiber customer costs). Test each against the cash-flow provision for bad debt, equipment cost growth and the segment note.

---

## A2. Wireless (AT&T rows and reads on telecom T1–T3)

Definitions and generic reads per T1 (net adds, churn), T2 (ARPU, service revenue) and T3 (EBITDA service margin).

| AT&T row | Note |
|---|---|
| Postpaid phone net adds; prepaid phone net adds; other net adds | T1. Compare with Verizon in A8; T-Mobile no longer discloses phone adds |
| Postpaid phone churn; prepaid phone churn | T1. AT&T's historic weakness among the Big 3. Improvement is thesis-positive; parity with Verizon removes its edge |
| Postpaid phone ARPU; consumer postpaid ARPA | T2. Is pricing holding against promotions? The 10-Q wording on "pricing actions partially offset by promotional discounts" is the test |
| Consumer postpaid accounts, change in quarter | Not a reported net-add metric. Derive it from period-end balances, label it "balance-derived", and watch for migrations or base adjustments |
| Wireless service revenue growth | Against the AC 5%+ floor, and against Verizon's and T-Mobile's comparable lines (A8) |
| Postpaid upgrade rate; equipment revenue growth | A device-subsidy and working-capital read. Upgrades and equipment revenue running above peers mean more device financing (A6) |
| FirstNet connections | Public-safety franchise; milestones as disclosed |
| EBITDA service margin (T3) | Mobility series through 3Q26; from 4Q26 the AC Consumer proxy (Definitions). Never compare across the two |

**Reads:** share against peers (cite A8, don't re-argue); churn direction; whether ARPU growth comes from price, mix or convergence discounts; device intensity against Verizon's subsidy-cutting stance (A8).

---

## A3. Advanced Home Internet — Fiber and Internet Air (AT&T rows and reads on telecom T6–T7)

| AT&T row | Note |
|---|---|
| Fiber net adds: AT&T Fiber (consumer) + business fiber | T7. The most consensus-sensitive wireline metric |
| Internet Air net adds (consumer) + business fixed-wireless net adds | T6 |
| Total AC internet net adds | Headline volume |
| Connections: AT&T Fiber, Internet Air, business fiber, business fixed wireless | Base growth |
| Locations reached with fiber: Owned & Operated vs Fiber Ventures | Against the 40M+ end-2026 and 60M+ end-2030 targets (Reference Anchors). Show the split every print |
| Consumer locations served; consumer fiber penetration | T7. Expect dilution from acquired and Ventures locations (Definitions) |
| AT&T Fiber ARPU; Internet Air ARPU; ex-Lumen fiber ARPU when given | Price |
| **Revenue-per-connection check** | Advanced home internet revenue growth against average connection growth. If revenue grows slower than connections, revenue per connection is falling; this ties the ARPU read to revenue [derived] |
| Converged customers; convergence rate (total and AT&T Fiber-only) | T7 bundle attach |
| Legacy DSL connections | Migration source (A5) |

**Verdict ladder:**
- **VOLUME + PRICE:** adds strong and ARPU stable or rising.
- **VOLUME ONLY:** adds strong, ARPU falling on price.
- **MIX-DILUTED:** adds strong, ARPU falling on acquired or low-tier mix that is shown, not asserted.
- **SLOWING:** adds decelerating.

**Rule:** a record-adds quarter with falling ARPU is **VOLUME ONLY** unless the mix explanation is proven. Proof means ex-Lumen ARPU, a disclosed mix split, or revenue-per-connection arithmetic that isolates the acquired base. When AT&T stops giving a figure that would settle the question (e.g. ex-Lumen ARPU), record the dropped metric in 3h and keep the stricter verdict.

**Further reads:**
- **Internet Air** is framed by management as transitional: it peaks, then declines as fiber reaches its footprint. Track net adds, the ARPU gap to fiber, and any disclosure on how many adds are copper migrations.
- **Fiber Ventures economics.** Wholesale or open-access cost per Ventures customer is not disclosed. Say "not disclosed" and note that Ventures adds may carry lower margin than Owned & Operated adds.
- **Against cable.** Use cable releases if fetched (A8); otherwise label the read third-party.

---

## A4. Business (inside Advanced Connectivity)

| Row | Note |
|---|---|
| Business fiber and advanced connectivity revenue | The growth lines |
| Business transitional and other revenue | Structural decline (VPN, wholesale). Is the pace stable? |
| AC Business service revenue growth; AC Business EBITDA and margin; operating income sign | From A1's supplemental rows; cite, don't re-table |
| Business fiber connections; business fixed-wireless connections | Volume behind the growth lines |
| **Continuity proxy for the old Business Wireline** [derived] | AC business fiber and advanced connectivity + business transitional and other + Legacy business revenue, YoY. Keep it through FY2027 so the secular-decline read has history, then retire it |

**Reads:**
- Are fiber and fixed wireless "consistently offsetting" transitional decline (management's framing)? Test it on the line items.
- **Enterprise and hyperscaler fiber deals:** name them only from primary documents; if unquantified, write "not sized".
- **Multi-year business statements** (e.g. a business AC service-revenue CAGR given on an earlier call). Note when one is not repeated (3h).

---

## A5. Legacy Run-off and Copper Decommissioning

AT&T plans to retire most of its copper network by the end of 2029. Legacy revenue falls by design; what matters is whether costs come out as fast, and whether the regulatory schedule holds.

| Row | Rule / note |
|---|---|
| Legacy revenue YoY; Legacy service revenue against the 2026 guide (Reference Anchors) | Pace |
| Legacy direct costs YoY | — |
| **Cost-out ratio** = Δ direct costs ÷ Δ revenue [derived] | ≥ 1.0 = costs keeping pace or ahead; < 0.8 for two quarters = falling behind |
| Legacy EBITDA and margin | Against "negative after 2027" |
| Legacy consumer DSL / legacy voice connections | Customers still to migrate |
| Wire centers with no customers on legacy services | Against the 50%-outside-California-by-end-2027 target. Convert the target to a count when AT&T discloses the denominator; otherwise "pace not computable — denominator not disclosed" |
| Regulatory approvals | FCC discontinuance filings and grants; state actions (California is excluded from the 2027 target). Any approval delay is a schedule risk (release footnote) |
| Copper monetization | Salvage or sale proceeds ("meaningful medium-term opportunity", not yet sized). Record each sizing as it appears |
| Vendor settlements and one-offs in Legacy costs | Strip them when judging the cost-out trend |

**Verdict ladder:**
- **AHEAD:** cost-out ratio ≥ 1.0 and the wire-center count accelerating.
- **ON PACE.**
- **LAGGING:** cost-out < 0.8, or wire-center progress stalls.
- **AT RISK:** an approval delay is disclosed, or the targets are re-dated.

**Read:** some of the payoff shows up in AC, not Legacy: lower shared network O&S and lower D&A (A1). A Legacy segment that looks fine while AC O&S grows faster than AC revenue means the shared-cost savings are not arriving.

---

## A6. Leverage, Free Cash Flow and Capital Returns (extra rows and reads on core 3f / 3g)

**Core 3f extra rows:**
- Net debt / adjusted EBITDA against the 2.5x-during-2029 target, with the path implied by EBITDA growth plus asset proceeds.
- Interest expense, and capitalized interest on spectrum (A7).
- Memo: subsidiary preferred interests (Tower Holdings, Telco LLC) in noncontrolling interest. They are debt-like and outside AT&T's ratio; show the ratio with them as an alternative, labelled derived.
- Memo: operating-lease liabilities.

**Core 3g extra rows:**
- Capital investment against capex + vendor-financing payments (Definitions), and against the FY guide.
- FCF against the FY guide and the multi-year targets.
- **FCF dividend coverage** = FCF ÷ dividends paid. Comfortably > 1.5x is healthy.
- **Buybacks against FCF after dividends.** When buybacks exceed FCF after dividends YTD, they are partly debt-funded. Flag it while leverage is above target.
- Capital-returns tracker against the multi-year plan (Reference Anchors), cumulative from 1 Jan 2026.
- Device-installment and revolving receivables sold, and supplier / vendor financing balances. These are the working-capital levers that move OCF.
- Cash taxes against the guide.

**Asset-proceeds ledger:** one row per item. Status AGREED → CLOSED → CASH RECEIVED, with the amount disclosed and the expected timing. The items are the Mexico sale, the fiber JV (controlling interest in Forged Fiber 37 / Gigapower), copper monetization, and any spectrum or tower sales. The leverage path depends on this ledger; a slip in timing or amount moves the 2029 target.

**Reads:**
- Is the leverage path on track? It needs EBITDA growth, the proceeds, and buybacks inside FCF.
- When capital investment is cut but the FCF guide is held, what absorbs the savings? The usual candidates are device working capital, interest, cash taxes, and lost Mexico or pension contributions. **Attribution check** each item management names.

---

## A7. Portfolio, Spectrum and Network Ledger

One row per item: status, what changed this quarter, what it changes in the model.

| Item | What to track |
|---|---|
| **EchoStar spectrum** (600 MHz, 3.45 GHz) | Deployment and in-service timing. Capitalized interest marks it as not yet ready for use. Until it is in service, it drags ROIC turnover (Appendix). Track the capitalized-interest amount and the deployment commentary |
| **Lumen mass-markets fiber** (customers in AC; network in Forged Fiber 37) | Brand migration; penetration and convergence in the acquired territory against the deal case; ex-Lumen metrics when given (A3) |
| **Fiber JV** (GIP / CPP; Gigapower plus the acquired Lumen network) | Close; equity-accounting treatment afterwards; any wholesale terms that affect Fiber Ventures economics (A3); proceeds (A6) |
| **Mexico sale** | Close, proceeds, final loss or gain; then drop Latin America and re-base (Definitions) |
| **Satellite JV** (with Verizon and T-Mobile; coverage gaps) | Milestones only, unless it is sized |
| **Spectrum strategy changes** | Abandonment or impairment charges, auction participation, licence sales |
| **Network rankings and 5G standalone / slicing progress** (T8) | Only what AT&T itself cites; otherwise "not cited this quarter" |

---

## A8. Competitive Context (same-quarter primary peer documents)

**Peer intake (extends core Step 0a's peer-document rule):** fetch the same-quarter releases and supplementals for **Verizon** and **T-Mobile**, plus **Comcast** and **Charter** where practical. A missing peer document does not stop the run: label the cell "stale — [quarter]" or "third-party". **Never fill a peer figure from memory.**

Standard table:

| Row | AT&T | Verizon | T-Mobile |
|---|---|---|---|
| Postpaid phone net adds | | | |
| Postpaid phone churn | | | |
| Postpaid account adds | | | |
| ARPA (with definition) | | | |
| Service revenue growth (comparable line) | | | |
| Broadband net adds (fiber / FWA) | | | |
| Upgrade rate | | | |
| Adjusted EBITDA growth | | | |
| FCF (company definitions) | | | |
| FY guide move | | | |

Add a cable row (Comcast / Charter broadband and wireless line adds) when fetched.

**Comparability rules (state them under the table every print):**
- T-Mobile reports postpaid accounts and ARPA, and no longer discloses phone net adds or phone churn.
- Verizon's fiber base includes Frontier from 1Q26.
- AT&T includes Lumen customers from 1Q26.
- ARPA definitions differ: AT&T's is consumer-only; T-Mobile's is account-based and includes broadband.
- Flag inorganic growth in any peer's YoY.

**Reads:**
- **Wireless share:** who took phone volume, and at what price and promotion cost.
- **Device subsidy intensity:** upgrade rates and equipment revenue.
- **Broadband share:** against cable and against Verizon's fiber and FWA.
- **Growth-to-profit conversion:** EBITDA growth and FCF growth against service-revenue growth.

---

## A9. AT&T Guidance Annotations for Core 3e (no separate table)

AT&T guides full years and a multi-year outlook only, so the core 3e next-quarter table is mostly "not guided". The FY table carries these rows; values are in the Reference Anchors:
- service revenue, and AC service revenue
- Legacy service revenue
- adjusted EBITDA, and AC EBITDA
- Legacy EBITDA direction
- adjusted EPS
- capital investment
- FCF
- cash taxes
- buybacks and dividend
- leverage

The multi-year outlook renders as a second table: current against prior print, with the change.

**Rules:**
- **One quarter left:** the implied Q4 = FY guide − 9M actual, labelled "implied", including implied EBITDA growth and implied capital investment. Use any point figure the CFO gives (e.g. Q4 FCF).
- **Wording:** "upper portion of the 3–4% range" is read as 3.5–4.0%; say so. Floors ("5%+", "$18B+") are lows with no high.
- **Basis changes:** the 2027–28 outlook excludes Mexico and the discontinued fiber assets. Re-base any comparison with 2026 and state it.

**Forward IOMA.** Consolidated revenue is not guided, so the core forward IOMA is "not computable". Render the **AC proxy** instead: ΔAC EBITDA ÷ ΔAC service revenue on the guide floors, against the YTD and current-quarter AC segment IOMA (A1). The FCF-growth IOMA overlay uses the same AC proxy denominator, labelled derived.

**A mature top line.** On a low-growth base, small EBITDA changes produce large or negative IOMA values. 100%+ on a modest revenue change is normal and does not carry the meaning it would at a high-growth company.

**Beat-and-raise pattern.**
- AT&T guides conservatively and usually **maintains** FY guidance after beats. A maintained guide is the norm, not a yellow flag.
- A mid-year **raise** to adjusted EPS or FCF is unusual. Highlight it, then **Attribution check** the stated reason against the arithmetic. Example: a raise credited to held-for-sale depreciation stopping must be sized against that depreciation.
- A cut to capital investment with FCF held is a signal about the offsets (A6).

---

## A10. AT&T-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list; there is no separate module catch-all section. Items with owners elsewhere:
- portfolio and spectrum events → A7
- copper retirement, approvals, copper monetization → A5
- receivable sales and asset proceeds → A6
- peer moves → A8

Prompts:
- **Regulation and policy.** FCC actions on copper retirement, Universal Service Fund reform, spectrum pipeline and auctions, BEAD awards, state carrier-of-last-resort rules (California).
- **Labor and headcount.** Union contracts; employee separation charges. Test their recurrence per core 3c-2 and keep a running count of quarters with a charge.
- **Pension and OPEB.** Mark-to-market (significant in Q4), voluntary contributions, the prior-service-credit run-off inside adjusted EPS (Definitions).
- **Accounting and disclosure.**
  - Changes in amortization periods (e.g. contract costs).
  - Useful-life changes, which trigger 3c-2b forensic depreciation.
  - Segment recasts.
  - **Dropped or renamed metrics**, e.g. ex-Lumen ARPU or the Mobility supplemental. A dropped metric is a signal.
- **Litigation and environmental.** Legal settlements and reserves; lead-sheathed cable; data-breach settlements.
- **Network incidents and cybersecurity.** Outages, customer credits, breaches.
- **Leadership and board changes.**
- **Tax.** Cash-tax guide changes; bonus depreciation; one-time tax items.
- **Capital.** Buyback pace against authorization; dividend policy; rating-agency actions.

If none surface, write "no AT&T-specific overlay items this quarter."

---

## A11. AT&T-Specific Bottom Line (replaces core Step 4 and telecom T9 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Converged growth engine: AC service revenue and EBITDA against the 2026 floors; is AC profit growth operational or D&A run-off? | | | A1 / A9 |
| 2. Home internet: volume and price verdict; locations against target; convergence rising? | | | A3 |
| 3. Wireless: postpaid share, churn and ARPU against Verizon and T-Mobile | | | A2 / A8 |
| 4. Legacy run-off: cost-out ratio; decommissioning verdict against the end-2027 target | | | A5 |
| 5. Balance sheet and capital returns: leverage path to 2.5x in 2029; FCF guide; buybacks inside FCF; asset-proceeds status | | | A6 / A7 / 3e |

**The standing synthesis question (owned here):** is AT&T compounding converged EBITDA, or is reported growth carried by depreciation run-off, volume bought with price, and debt-funded buybacks? A quarter with record internet adds, falling ARPU, D&A-driven operating-income growth and rising leverage is **mixed regardless of the EPS beat**. Say so. The bull quarter is AC EBITDA growth at or above the floor, with ARPU stabilizing, Legacy costs out on pace, and leverage falling.

**Close (2–3 sentences):** the single biggest risk heading into next quarter, and the change to consensus or price-target drivers the print implies.

---

## Filing Watch (filing pass only — `filing-check.md`; not rendered in the earnings report)

| Filing note | Feeds |
|---|---|
| Segment information (recast quarters, Consumer / Business supplemental, Corporate & Other items) | A1, A4, A5 |
| Revenue: disaggregation, contract assets and liabilities, **contract-cost amortization periods** (3–7 vs 3–5 years flagged in Q3 2026) | 3a-2, A10; 3c-2b forensic amortization |
| Sales of receivables (device-installment and revolving), supplier financing | A6 |
| Debt; preferred interests in subsidiaries; vendor financing | 3f-4, A6 |
| Spectrum licences, capitalized interest | A7; ROIC conventions (Appendix) |
| Held for sale and discontinued operations (Mexico, Forged Fiber 37) | A7, Definitions |
| Pension and postretirement | A10, 3b-2 |
| Commitments (purchase obligations, network and spectrum commitments) | 3f-3; 3c-2b other capital |
| Subsequent events | A7 |

---

## Appendix: IOMA & ROIC Conventions, Trend Charts, Valuation Hook & Durable Franchises

**IOMA conventions for T (owned here):**
- **Default: "IOMA (Adj OI)"** = Δadjusted operating income ÷ Δrevenue, YoY.
- **Always render "IOMA (Adj EBITDA)" beside it.** AT&T guides EBITDA, not operating income. Lower D&A on fully depreciated copper-era assets inflates operating-income leverage. **Lead the read with the EBITDA version** whenever A1's D&A share of ΔAC operating income is above ~25%.
- **Segment IOMA** for AC per A1. **Forward IOMA** per A9's AC proxy.
- Small denominators: when YoY revenue change is under ~1% of revenue, mark IOMA n/m.

**ROIC conventions (core 3c-2 rules apply; AT&T specifics):**
- **One-time items** (quantified in the reconciliation tables) include the Mexico held-for-sale impairment, gains or losses on dispositions (e.g. the year-ago DIRECTV sale gain), and significant abandonments.
- **Employee separation, and transaction / legal costs, recur.** They pass the core three-of-four-quarters test, so leave them in. Add one memo row "ROIC ex-employee separation", because AT&T flags them and the swing is material.
- **Add the row "ROIC ex-spectrum not yet in service"** while the EchoStar licences carry capitalized interest. Remove the licences and their capitalized interest from invested capital. This shows the turnover drag and when it ends.
- Mexico held-for-sale balances: exclude them from invested capital in both periods once separately disclosed (core rule).

**Burry's ROIC (3c-2b) specifics:**
- Subsidiary preferred interests count in Total Capital through noncontrolling interest.
- Vendor-financing obligations are debt-like. Include them where they are carried in other liabilities, and name them.
- **Forensic amortization is triggered** while the contract-cost amortization period is longer than in the prior 10-K (3–7 vs 3–5 years). Quantify only from disclosure; otherwise "flagged, not quantified".
- Check composite-group useful lives for changes, which would trigger forensic depreciation.

**Operating trend charts (added to the end of the core 2b grid):**
- AC service revenue (YoY growth)
- AC EBITDA (margin on AC revenue; set `secondary` to `yoy` and give the margin in `notes`)
- Legacy revenue (YoY) and Legacy EBITDA
- Fiber net adds and Internet Air net adds (`fmt` thousands; `secondary` `yoy`)
- AT&T Fiber ARPU (`fmt` $)
- Postpaid phone net adds, and postpaid phone churn (`fmt` %)
- Capital investment and FCF, with FY guide panels
- Net debt / adjusted EBITDA (`fmt` x)

Source: the **Trending Schedule xlsx**, about 13 quarters on the 2026 basis. Five actual quarters plus the guided or implied quarter, per core 2b. The Mobility EBITDA service margin chart ends at 3Q26; switch to the AC Consumer proxy with a basis-break note (Definitions).

**Valuation hook (for the universal valuation module):**
- Note under V2 that S&P's debt figure and AT&T's net debt both exclude the ~$15B of subsidiary preferred interests.
- Note under V3 that AT&T's FCF (after vendor financing) differs from S&P's FCF definition.
- No other module-specific valuation lines.

**Named durable franchises (Waymo/TPU precedent — track explicitly every quarter):**
- **Own franchises:** AT&T Fiber, AT&T Internet Air, FirstNet, AT&T Fiber Ventures, Gigapower, Forged Fiber 37, the EchoStar spectrum (600 MHz, 3.45 GHz), AT&T Mexico (until close).
- **Former businesses, as dated history:** DIRECTV, WarnerMedia.
- **Peers:** Verizon (with Frontier), T-Mobile, Comcast / Xfinity Mobile, Charter / Spectrum Mobile.
- **Runtime only:** plan names, guarantee and promotion programs, and campaign names rotate; capture them at runtime only.
