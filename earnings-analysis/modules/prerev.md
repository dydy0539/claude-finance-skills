# Pre-Revenue / Development-Stage Template — Stage Module

A shared stage module for companies that are valued on what they may become, not on what they earn today: autonomy, robotics, med-tech and devices, energy and battery hard-tech, space, quantum, and similar. It is loaded in one of two ways:

1. **By a company module that declares a mode.** Pre-revenue mode: `aur.md` (Aurora Innovation), `kdk.md` (Kodiak AI), `oklo.md` (Oklo), `qs.md` (QuantumScape). Transitional mode: `gral.md` (GRAIL).
2. **By the mode test in D-0**, for a company that has no module of its own.

**Purpose.** The core template reads a P&L: growth, margin, IOMA, ROIC. None of that carries information when revenue is a few million dollars against several hundred million of spend. This module reads the company as a **funded option on a set of milestones**. It asks four questions every print:

1. Did the product get verifiably closer to commercial readiness?
2. Did customers, partners and regulators commit in ways that bind them?
3. Does the cash last until the milestones that let the company finance itself on better terms?
4. Did management keep the dates it gave last time?

**Organizing principles (stated once, here; not repeated per section).**
- **Milestones lead revenue; cash is the clock.** A quarter is good when the company bought verified progress with the cash it burned. Revenue growth off a near-zero base (e.g. "+286%" on under $1M) is noise and is never scored.
- **Evidence is credited by tier.** Announced → binding → delivered → repeated. MOUs, LOIs, "discussions", demos, awards, simulation statistics and management-defined readiness scores are recorded, but never advance a stage.
- **Dates are data.** Every dated promise goes into the D-3 ledger and stays there. Slips, scope cuts and quiet disappearances are counted.
- **Sequential comparisons matter more than YoY** for burn, cash and deployments (the business is not seasonal; it is ramping). YoY is kept for share count.
- **Net income and EPS are not read.** Warrant and derivative fair-value changes routinely swing them by more than the operating loss. Read operating loss and cash use.
- **Management attributions are hypotheses.** Reasons given for a delay, a slower ramp or a customer's commitment are tested against partners, customers, peers and regulators (D-10), per Yi's claim-check standard.
- **Anti-hardcoding.** This file holds only durable framings. Named products, partners, customers, lanes, trials and all numbers live in the company module's Reference Anchors and are re-verified every print.
- **Disclosure-drop discipline.** A metric or milestone that quietly stops being mentioned is a signal. Keep the row and write "not refreshed — last given [period]: [value]".

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies. **This module owns the generic mechanics.** The company module owns only its ladders and definitions, named franchises, counterparties, regulatory gates, claims, peer set and Reference Anchors, and points here by ID.

| Topic | Owner | Everyone else |
|---|---|---|
| Mode test, core bypass map, report order | **D-0** | — |
| Scorecard (replaces core Step 2) | **D-1** | previews only; reads live in the owning section |
| Development stage ladder, technical KPIs, roadmap, safety and reliability record | **D-2** | D-13 scores it |
| Every dated promise and unit target; credibility score (replaces the milestone part of core 3e) | **D-3** | all sections cite ledger rows, never restate dates |
| Customer ladder, commitment ledger, deployments and utilization, revenue quality, coverage test (core 3a slot) | **D-4** | D-8 uses the commitments; D-11 uses the unit counts |
| Partner ledger, dependency and exclusivity reads | **D-5** | D-8 cites manufacturing partners |
| Regulatory gate table, legislation watch, regulator-facing safety record | **D-6** | — |
| Cash use, cost structure, liquidity and balance sheet, money guidance, runway, financing ledger (core 3b / 3e / 3f / 3g slots), trend-chart grid (core 2b slot) | **D-7** | D-9 and D-11 cite the runway and funding gap |
| Capex plan, asset model, production ramp, cost-down, capacity-vs-commitments verdict | **D-8** | — |
| Share counts, fully diluted bridge, overhang, illustrative dilution-to-fund (core 3g share-count slot) | **D-9** | D-11 uses the fully diluted count |
| Claim ledger, counterparty and peer cross-examination, peer stage table | **D-10** | every section cites its verdicts |
| Valuation frame (replaces `valuation.md` V1 / V3 / V4) | **D-11** | — |
| Extra prompts for the core 3j sweep | **D-12** | — |
| Bottom line (replaces core Step 4) | **D-13**, unless the company module defines its own | — |

---

## D-0. Mode Test, Core Bypass Map, Report Order

### Mode test

Pre-revenue mode applies when the company module declares it. For a company with **no module**, it applies when all three hold:

1. Trailing-twelve-month revenue is below ~25% of trailing-twelve-month cash operating costs (cost of revenue + operating expenses, excluding SBC and D&A).
2. Operating cash flow was negative in each of the last four quarters.
3. By management's own description, the core product is not yet in repeatable commercial deployment (still in pilots, trials, validation, or a first limited launch).

If a module-less company passes, run in pre-revenue mode, say so in the Step 0 report ("running in pre-revenue mode — D-0 test passed: [three facts]"), and note at the end that a company module would sharpen the ladders and definitions. If it fails any leg, run the standard template.

### Graduation

Report the test result every print in the D-1 scorecard footer. **Changing mode is Yi's call — flag it, never switch silently.**

- **Transitional mode** — recurring product revenue has covered at least ~25% of cash operating costs for two consecutive quarters. A company module may also declare transitional mode from the start, when the company already sells a product but is still valued on gates it has not passed (currently `gral.md`). What changes is set out under "Transitional mode" below.
- **Standard mode** — normalized operating income is positive in the current and prior-year quarter. Retire this module for that company; the company module keeps its trackers.

### Transitional mode — what renders

Everything in the bypass map below applies, with these overrides:

| Section | Transitional-mode treatment |
|---|---|
| D-1 scorecard | Add scored rows for revenue (with its volume and price split, where disclosed) and gross margin, above the context-only revenue row, which is dropped. |
| Step 2b trend charts | The standard core grid (revenue, gross profit, cost lines, operating income or Adjusted EBITDA) **followed by** D-7 grid items 1–4, 8 and 9 (cash use, liquidity, deployment KPIs, shares). |
| 3a, 3b, 3d | Run as in the core template, directly after the trend charts (see the report order below). D-4's revenue-quality block still adds the per-unit read. |
| 3c-1 IOMA | Run **"IOMA (Adj EBITDA basis)"** = ΔAdj EBITDA ÷ ΔRevenue, YoY (or on non-GAAP operating loss if that is what the company reports), labelled as a loss-conversion read, for the quarter and year to date. **Guard: write n/m when ΔRevenue is under ~5% of revenue** — the ratio is noise on a small denominator. Add any incremental-margin variant the company module names. |
| 3c-2 ROIC | Still suspended. |
| 3e guidance | The core tables for whatever revenue and profit lines are guided, without forward IOMA unless both revenue and the profit line are guided. Dates stay in D-3; cash guides stay in D-7d. |
| D-11 valuation | Add EV ÷ trailing and guided revenue, and EV ÷ adjusted gross profit, to the frame. Earnings multiples stay n/m. |

### Core bypass map (pre-revenue mode; transitional-mode overrides are in the table above)

| Core section | Treatment in pre-revenue mode | What renders |
|---|---|---|
| Step 0 (documents, integrity) | **Runs unchanged**, plus one addition | Also fetch the **10-Q** if it is filed (liquidity and going-concern note, warrants, share counts on the cover, commitments). Never blocks. 0e still requires the three financial statements. |
| Step 1 Company context | **Adapted** | Add three lines: stage on the D-2 ladder, the gating milestone and its date, and the funding position (liquidity, runway verdict). |
| Step 2 Scorecard | **Replaced** | D-1 |
| Step 2b Trend charts | **Grid replaced** | The D-7 grid, rendered with the same script and file naming |
| 3a Revenue & growth | **Reduced** | One short block inside D-4: what the revenue is, and revenue per deployed unit. No growth verdicts. |
| 3b Profitability | **Replaced** | Cost-structure table inside D-7. No margin reads. |
| 3c-1 IOMA | **Suspended** (transitional mode: see above) | One line under a "3c" heading: "IOMA suspended — pre-revenue mode (D-0)". Do not compute it; ΔRevenue is too small to carry a ratio. |
| 3c-2 ROIC | **Suspended** | Same line: "ROIC suspended — operating loss; capital efficiency is read in D-7 and D-8". |
| 3d Segments | **Skipped** unless the company reports segments or business lines | If it does, one table of revenue and operating loss by line inside D-4 |
| 3e Guidance | **Split** | Dates and unit targets → D-3. Money guidance (cash use, capex, opex, revenue) → D-7. No forward IOMA. |
| 3f Balance sheet | **Adapted**, rendered inside D-7 | Sequential and YoY columns; rows changed per D-7 |
| 3g Cash flow | **Adapted**, rendered inside D-7; share count inside D-9 | Buyback and dividend rows dropped; financing ledger added |
| 3h Language shifts | **Runs unchanged** | Give extra weight to timeline and readiness wording ("on track" → "targeting", "launch" → "initial launch") |
| 3j Catch-all | **Runs**, with the D-12 prompts added | — |
| Step 4 Bottom line | **Replaced** | D-13, or the company module's bottom line |
| `valuation.md` | **V1, V3, V4 replaced** by D-11; V2 and V5 run | Earnings multiples are listed once as "n/m — pre-revenue mode" |
| Step 6 Condensed Source Appendix | **Runs unchanged** | — |

Core headings 3c, 3h and 3j keep their letters so references stay valid.

### Report order in pre-revenue mode

Company Context → **D-1 Scorecard** → **Trend charts** (D-7 grid, in the 2b slot) → **D-2 → D-10** → 3c stub → 3h → 3j → **D-13 Bottom Line** → **D-11 Valuation Frame** (with V2 / V5) → Condensed Source Appendix.

**Transitional mode:** Company Context → D-1 Scorecard → Trend charts → 3a → 3b → 3c (IOMA, Adj EBITDA basis) → 3d if segments exist → D-2 → D-10 → 3e → 3h → 3j → D-13 Bottom Line → D-11 Valuation Frame → Condensed Source Appendix.

The pillar sections lead because they are the analysis; the financial statements support them. These orders override the core "Output order" for pre-revenue and transitional reports only. In both orders, when Yi's thesis notes are on file, the Thesis Check (`thesis.md` TH-5) opens the report.

---

## D-1. Milestone & Runway Scorecard (replaces core Step 2)

| Pillar | This print | Change vs last print | Evidence (primary document) | Signal |
|---|---|---|---|---|
| Technology — stage on the ladder; gating milestone and date | | | | |
| Timeline — dated commitments due: met / pushed / dropped | x of y met | | | |
| Commercial — binding commitments (units or $); units in service | | | | |
| Partnerships — new, deepened, weakened | | | | |
| Regulatory — gates opened / pending / closed | | | | |
| Cash use (operating + capex) vs guide | | | | |
| Runway — quarters on the guided-burn basis; reaches the gating milestone with a buffer? | | | | |
| Scale-up — production rate vs target; capacity-vs-commitments verdict | | | | |
| Dilution — shares outstanding YoY; equity raised in the period | | | | |
| Revenue | | | what it consists of | context only |

**Signals.** Write the badge spans directly (the Beat / In-line / Miss wording does not fit):
- `<span class="badge-pos">Advanced</span>` — a verifiable, dated step forward in the primary documents
- `<span class="badge-mid">Held</span>` — reiterated without new evidence, or mixed
- `<span class="badge-neg">Slipped</span>` — a date pushed, scope cut, commitment lost, or runway shortened faster than guided
- `<span class="badge-neu">—</span>` — context only

**Rules.** "On track" with no new evidence is **Held**, not Advanced. A non-binding commitment never earns Advanced on the Commercial row by itself. The Runway row takes its signal from the D-7 verdict (FUNDED = Advanced, RAISE AHEAD = Held, TIGHT = Slipped). Footer: the D-0 mode-test result and the report's primary sources.

---

## D-2. Product & Technology Development

**Stage ladder.** Use the company module's named ladder. If there is none, use this one:

| Stage | Meaning | Evidence required |
|---|---|---|
| L0 | Concept or lab result | published result or disclosed test |
| L1 | Working prototype; bench validation or first-in-human | dated demonstration with disclosed conditions |
| L2 | Supervised pilot with real customers or patients (company staff in the loop) | named customer or site; paid or protocol-governed |
| L3 | Validation closed — safety case, pivotal trial, or qualification complete on the company's own stated criteria | the company's criteria, stated beforehand, shown as met |
| L4 | First unsupervised or approved commercial unit in paid customer use | regulatory clearance where needed, plus a paying customer |
| L5 | Repeatable deployment — several customers or sites, no company engineers on site, units added every quarter | unit counts rising across at least two prints |
| L6 | Scaled — production at rate, unit economics positive on disclosed figures | disclosed unit margin or contribution |

A company can sit at different stages for different products, markets or operating conditions. Give each its own row.

**Evidence rule.** Advance a stage only on a dated event in a primary document that an outsider could check: a regulatory clearance, paid operation without supervision, a customer-confirmed delivery, an audited or third-party result. Never advance on a management-defined readiness score, a demo, simulation mileage, "on track" language or an industry award.

**Proprietary readiness metrics** (a "% complete" or readiness measure the company invents):
- Record the definition verbatim each print. If it is not defined, write "undefined in primary documents".
- Flag any change in definition, denominator or scope.
- State what management says remains, and whether the remaining items are the hard ones (final verification and risk assessment usually are).
- Treat the number as a claim until the milestone it measures actually occurs. Chart it; do not score it.

**Tables to render.**
1. **Stage table** — product / market / condition → stage last print → stage now → evidence → what gates the next stage.
2. **Technical KPIs** (the company module lists them) — value, prior print, definition as stated, "definition changed?".
3. **Roadmap** — generation or platform → status → target date (cite the D-3 row) → what it unlocks (cost, capability, capacity) → dependency (partner, per D-5).
4. **Safety, reliability and quality record** — incidents, recalls, adverse events, field failures, with count and severity as disclosed. Third-party reports are labeled.

**Reads (2–4 bullets).** What advanced a stage. What is gating now. The biggest technical risk management itself named. Any KPI that was dropped or redefined.

---

## D-3. Timeline & Commitments Ledger (owns every date and unit target)

| Commitment (management's words) | First stated | Original date | Date at last print | Date now | Slips (count / months) | Status | Source |
|---|---|---|---|---|---|---|---|

**Status vocabulary.** MET · ON TRACK (reiterated with new evidence) · REITERATED (no new evidence) · PUSHED · NARROWED (date kept, scope cut) · FADED (not mentioned for two prints) · DROPPED (withdrawn).

**Rules.**
- Record the commitment in management's exact words, including the unit count and the conditions.
- **A scope cut that keeps the date is a slip.** Examples: a "launch" redefined from a fleet to a handful of units, a commercial launch that keeps a safety operator, an approval narrowed to a smaller indication.
- Rows are never deleted. Met and dropped commitments stay as the track record.
- **Credibility score** (owned here): commitments met on their original date ÷ commitments that came due, trailing eight quarters; plus the average slip in months. Then apply it as a read: "dated targets have slipped by an average of N months — on that record, [open milestone] lands around [date]". This is a haircut for the reader, not a forecast.
- **Financial guidance is not kept here.** Cash use, capex, opex and revenue guides live in D-7.

---

## D-4. Commercial Traction — Customers, Commitments, Deployments (core 3a slot)

**Customer ladder.** Use the company module's version if it has one.

| Stage | Meaning |
|---|---|
| C0 | Named interest — "discussions", summit attendance, pipeline talk |
| C1 | Non-binding — MOU, LOI, or a reservation with no penalty |
| C2 | Paid pilot or evaluation |
| C3 | Binding definitive agreement — units, fee basis, delivery window |
| C4 | Delivered, in service and paying |
| C5 | Repeat or expansion order from a C4 customer |
| C6 | At-scale recurring revenue |

**Commitment ledger.**

| Counterparty | Stage | Units / $ | Binding? | Deposit or penalty terms disclosed? | Delivery window | Delivered to date | Months since first announced | Source |
|---|---|---|---|---|---|---|---|---|

Rules:
- **Headline totals are split binding vs non-binding.** Never add them together.
- "Potential revenue" figures attached to an MOU are management's claim. Record them; do not sum them or use them in D-11.
- An MOU that has not converted after four prints is flagged **STALLED**.
- **Counterparty confirmation.** Check the counterparty's own disclosures (its press release, filings, earnings call). A customer that never mentions the order is a yellow flag. Label third-party sources.
- **Order-to-counterparty-scale check.** Compare the units ordered with the counterparty's existing fleet, installed base or balance sheet (third-party, labeled). An order that is several times the customer's current scale raises a financing question: who pays for the units?
- **Exclusivity.** Note when the same counterparty has also signed with a competitor.

**Deployment and utilization table.** Units in service at period end, split by who owns them (company-owned vs customer-owned); units added in the quarter; the utilization KPI the company discloses (hours, miles, procedures, cycles) in total and per unit (derived); customers live; sites, lanes or indications live. Show five quarters where available — unit adds per quarter are the cleanest read on whether the ramp is accelerating.

**Revenue quality (the reduced 3a).** One table: revenue split into (a) recurring product or service revenue, (b) pilot, NRE or development-contract revenue, (c) government and grants, (d) one-time items. Then:
- **Revenue per deployed unit** = recurring revenue × 4 ÷ average units in service (derived). Compare it with the unit economics implied by management's own targets (target run-rate ÷ target units).
- If the split is not disclosed, write "not disclosed" and compute nothing.

**Coverage test.** Binding commitments (C3 and above) ÷ management's unit target for the next year-end (D-3). State what share of the target rests on non-binding commitments or on units the company must fund itself.

---

## D-5. Partnerships & Ecosystem

| Partner | Role | What each side has committed (capital, capacity, engineering, exclusivity) | Next milestone and date (D-3 row) | Also works with competitors? | Change this print |
|---|---|---|---|---|---|

Roles: OEM or platform partner · manufacturing or upfit partner · Tier-1 or component supplier · distribution or channel · strategic investor · government or defense.

**Reads.**
- **Critical-path dependency.** Which single partner, if it slipped, would move the gating milestone?
- **Partner's own words.** Cross-check against the partner's earnings call, filings and capex. A partner that describes a multi-supplier strategy is not an exclusive partner, whatever the press release said.
- **Shared-partner constraint.** When the same manufacturing or supply partner serves a direct competitor, its capacity is a shared resource. Say so, and carry it into the D-8 capacity test.
- **Economics.** Who pays for hardware, who owns the units, any revenue share or minimums — if disclosed.

---

## D-6. Regulatory & Policy Gates

| Jurisdiction / regulator | Gate | What it unlocks (units, geography, reimbursement) | Status | Next dated event | Binary? | Source |
|---|---|---|---|---|---|---|

**Status vocabulary.** OPEN · PENDING–dated · PENDING–undated · AT RISK · CLOSED.

The company module supplies the gate list. Typical shapes:
- **Autonomy and robotics:** federal vehicle-safety rules and exemptions, state deployment law and permits, safety-case or incident reporting, federal framework legislation.
- **Med-tech:** FDA pathway (510(k), De Novo, PMA, IDE), trial enrollment and readout dates, CMS and payer reimbursement codes, CE mark.
- **Energy, space, other hard-tech:** certification, licensing, export controls, grants and loan programs, defense awards.

**Standing sub-blocks.**
- **Legislation and rulemaking watch** — bill or rule, stage, management's stated odds vs a labeled third-party read, election and calendar dependencies.
- **Regulator-facing safety record** — investigations, recalls, warning letters, reportable incidents.
- **Policy dependency** — subsidies, tariffs or government contracts the plan relies on.
- **Who else benefits.** An industry-wide rule that opens the market also opens it for competitors. Say whether the company gains more or less than peers.

---

## D-7. Cash Burn, Runway & Funding (core 3b / 3e / 3f / 3g slots)

### D-7a. Cash use

| Item | This quarter | Prior quarter | QoQ Δ | Prior-year quarter | YoY Δ |
|---|---|---|---|---|---|
| Cash used in operations | | | | | |
| Capex (purchases of PP&E) | | | | | |
| Capitalized software / other investing outflows that are operating in nature | | | | | |
| **Total cash use** | | | | | |
| *Memo: SBC* | | | | | |
| *Memo: working-capital swing* | | | | | |
| *Memo: one-time cash items (bonus timing, RSU tax settlement, deal costs)* | | | | | |
| *Memo: interest income* | | | | | |

Purchases and sales of marketable securities are treasury management and are excluded, as in core 3g. State whether the company's own "cash use" or "free cash flow" figure includes capex, and use its definition for comparisons with its guide.

### D-7b. Cost structure (the replaced 3b)

One table, as the income statement presents it: revenue, cost of revenue (or the company's operations line), R&D, S&M, G&A, operating loss, SBC — each in dollars with QoQ and YoY change, on the basis the company reports (state GAAP or ex-SBC; do not mix). Add headcount if disclosed. No margins. Two reads only: which line is driving the change in burn, and whether cost of revenue is rising faster or slower than units in service (D-4).

### D-7c. Liquidity and balance sheet (the adapted 3f)

| Item | This quarter | Prior quarter | Prior-year quarter | Read |
|---|---|---|---|---|
| Cash & equivalents | | | | |
| Short-term investments | | | | |
| Long-term investments | | | | |
| Restricted cash (excluded from liquidity) | | | | |
| **Liquidity** | | | | |
| Committed undrawn facilities (listed, not added) | | | | |
| Total debt (with maturities) | | | | |
| Convertible notes | | | | |
| Redeemable / convertible preferred | | | | |
| Warrant and derivative liabilities | | | | |
| Inventory and PP&E (only once the company is building units) | | | | |

- **Going-concern check.** Search the 10-Q liquidity note for "substantial doubt" or going-concern language and quote it if present. Its absence is also stated.
- Note minimum-liquidity covenants and any debt or preferred redemption that falls inside the runway window.

### D-7d. Money guidance (the financial half of core 3e)

| Metric | Guide (low / high / mid) | Prior guide | Δ vs prior | Trailing actual | Read |
|---|---|---|---|---|---|

Rows as given: cash use or free cash flow (next quarter, full year), capex, operating expenses, revenue, and any stated breakeven date. No forward IOMA. Dates and unit targets are D-3's.

### D-7e. Runway (owned here)

**Liquidity for runway** = cash + equivalents + marketable securities (short and long term), minus restricted cash and minimum-liquidity covenants, minus debt maturing inside the window. Committed undrawn facilities are shown as a separate "with facilities" line. **Unused ATM or shelf capacity is never counted** — it is permission to sell stock, not cash.

**Quarterly burn, on four bases:**

| Basis | Quarterly burn | Runway (quarters) | Cash-out date |
|---|---|---|---|
| Trailing — last quarter's total cash use | | | |
| Trailing four-quarter average | | | |
| **Guided** — management's next-quarter or full-year cash-use guide (headline) | | | |
| Ramp case — the highest guided or signalled quarterly burn, held flat | | | |

- Runway = liquidity ÷ quarterly burn. The **guided basis is the headline**; if there is no guide, use trailing.
- Use the ramp case whenever management signals rising burn (fleet build, pivotal trial, factory).
- Record management's own runway statement verbatim next to the math, and log any change in its wording in core 3h.

**Runway vs milestones.** List the next three gating milestones from D-3 with their dates beside the guided-basis cash-out date. Then one verdict:

- **FUNDED** — liquidity covers guided burn through the next financing-relevant milestone with at least four quarters to spare.
- **RAISE AHEAD** — runway of four to eight quarters, or the milestone arrives with under four quarters of buffer. Expect a raise within two to three quarters; the open question is the terms.
- **TIGHT** — under four quarters on the guided basis. Financing is the near-term thesis. Check D-7c going-concern language.

Companies usually raise with at least twelve months of cash in hand, so the practical deadline is about four quarters before the cash-out date, not the cash-out date itself.

**Funding gap to self-funding.** When management states a breakeven date:
- If it has guided the burn path to that date, gap = cumulative guided burn − liquidity.
- If it has not, write "burn path beyond [period] not guided" and give one bracket, labelled **illustrative, flat-burn**: guided quarterly burn × quarters to the stated breakeven − liquidity. Say plainly whether burn is more likely to rise or fall from there, and why.

### D-7f. Financing ledger

| Date | Instrument | Gross $ | Price / terms | Use of proceeds | Remaining capacity |
|---|---|---|---|---|---|

Instruments: ATM · follow-on · PIPE · convertible notes · preferred · warrant exercises · debt · equipment or asset financing · customer or strategic prepayment · grants. Reads: is each raise priced above or below the last one; is the mix shifting toward more expensive capital; and **management's stated financing intent, recorded as a claim** and set beside the D-7e math (a statement that now is not the time to raise, made with under four quarters of runway, goes to D-10).

### Trend-chart grid (replaces the core 2b item list)

Same window, script, basis rule and `<PREFIX>_<PERIOD>_Trend_Data.json` file as core Step 2b. Items, in this order, one chart each:

1. **Total cash use** (operating + capex, shown positive), with the guided quarter when cash use or FCF is guided — `role: "cost"`, `secondary: "yoy"`
2. **Cash used in operations** — `role: "cost"`, `secondary: "yoy"`
3. **Capex** — `role: "cost"`, `secondary: "yoy"`
4. **Liquidity at period end** — `role: "cost"`, `secondary: "none"`
5. **Each operating cost line**, as presented (R&D, SG&A, operations) — `role: "cost"`, `secondary: "yoy"`
6. **Operating income (loss)** — `role: "profit"`, `secondary: "none"`
7. **Revenue**, only if non-zero — `role: "revenue"`; note the small base under the chart
8. **Up to three deployment KPIs** named by the company module (units in service, utilization) — `role: "bookings"`, `secondary: "none"`, `fmt: "ratio"`, `decimals: 0`, `suffix: ""`
9. **Shares outstanding** (basic, period end, in millions) — `role: "cost"`, `secondary: "delta"`, `fmt: "ratio"`, `decimals: 1`, `suffix: "M"`

**Always set `secondary` explicitly on cost and profit items.** The role defaults are "% of revenue" and "margin", which are meaningless here. The three trajectory bullets above the grid cover: burn rising or falling against the guide, unit adds accelerating or decelerating, and liquidity against the burn.

---

## D-8. Capex Plan & Scale-Up Readiness

- **Capex plan vs actual.** Guide, actual, and what the money buys: units or fleet, factory, tooling, sites. Success-based (spent only when an order exists) or speculative?
- **Asset model.** Who owns the units: the company, the customer, or a financing partner. Derive capital per unit deployed (capex ÷ units added) when both are disclosed. An asset-light plan that depends on customers buying the units moves the funding question to the customer (D-4 scale check).
- **Production ramp.** Rate now (units per week or month) vs the D-3 target; the bottleneck management named; yield, quality or end-of-line test issues; single-sourced components.
- **Cost-down roadmap.** Unit hardware or bill-of-materials cost by generation — target vs achieved — and the date the next generation starts production.
- **Capacity vs commitments test.** Can stated production capacity (including any partner capacity shared with competitors, D-5) deliver the binding commitments in D-4 on the D-3 dates? Verdict: **SUFFICIENT / TIGHT / CONSTRAINED**, with the binding constraint named.
- **Scale-up funding cross-check.** Planned capex against the D-7e runway. A unit target that the cash cannot fund is a D-3 slip waiting to be announced — say so.

---

## D-9. Dilution & Capital Structure (core 3g share-count slot)

| Item | This quarter | Prior quarter | Prior-year quarter | YoY Δ% |
|---|---|---|---|---|
| Basic shares outstanding (period end; 10-Q cover) | | | | |
| Weighted-average basic shares | | | | |

**Fully diluted bridge:** basic shares + RSUs and options + warrants (count, strike, in or out of the money) + convertible preferred and notes (at conversion price) + earnout and sponsor shares (with vesting triggers) = fully diluted shares. Fully diluted market cap goes to D-11.

**Reads.**
- **Dilution rate:** YoY share growth; equity raised over the trailing twelve months as a percentage of market cap; SBC as a percentage of cash operating costs.
- **Overhang calendar:** lockup expiries, resale registrations, warrant expiry or redemption triggers, preferred redemption rights.
- **Illustrative dilution-to-fund:** D-7e funding gap ÷ share price = new shares, as a percentage of the current count — shown at the current price and at 30% below it. Label it illustrative; debt, asset financing and customer prepayments would reduce it.

---

## D-10. Claim Ledger & Cross-Examination

The company module lists the standing claims. Each print, test them and any new attribution (why a ramp slipped, why a customer signed, why burn rose) against:

1. **Counterparties' own disclosures** — customers' and partners' filings, calls and press releases.
2. **The closest public peer's same-quarter print** — fetch it or ask Yi, as peer documents are handled in Step 0a. Its absence never blocks; mark the row "stale".
3. **Suppliers and manufacturing partners.**
4. **Regulator dockets and public records.**
5. **Independent data**, labeled third-party.

| Claim (management's words) | Tested against | Evidence | Verdict |
|---|---|---|---|

Verdicts: **SUPPORTED / UNVERIFIED / CONTRADICTED.** Management may well be right; the point is to say which claims rest on evidence. Use the claim-check skill's method for any "why did this happen" question.

**Peer stage table.** The company and its peers side by side: ladder stage (D-2), units in service, binding commitments, liquidity, guided-basis runway, enterprise value. Private peers get labeled third-party figures or "n/a".

---

## D-11. Valuation Frame (replaces `valuation.md` V1 / V3 / V4)

State the price and date used. Render:

| Item | Value | How computed |
|---|---|---|
| Market cap — basic / fully diluted (D-9) | | |
| Enterprise value | | market cap + debt + preferred (at redemption or liquidation value) − liquidity |
| Liquidity as % of market cap | | |
| Runway and verdict | | per D-7e |
| Price / book | | context only |
| P/E, EV/EBITDA, P/FCF, FCF yield, P/S on trailing revenue | n/m | pre-revenue mode |

**Implied-expectations reads** — arithmetic on management's targets, labeled as such, never a forecast:
- **EV ÷ management's out-year run-rate target**, with the target year.
- **EV per unit in service** and **EV per binding-committed unit** (D-4).
- **What must be true.** Units × revenue per unit × a mature-peer margin × a mature-peer multiple = value at maturity. Discount it back at a stated venture-style hurdle (show 15% and 20%) and divide by a share count that includes the D-9 illustrative issuance. Solve for the unit count that justifies today's EV, then set it beside (a) management's target and (b) binding commitments.
- **Capital consumed vs EV:** accumulated deficit, or cumulative cash burned since inception, against EV.
- **Peer cross-read:** the same lines for the D-10 peers, when available.

V2 (net cash) and V5 (context) from `valuation.md` still run, citing D-7c rather than core 3f. No buy / sell verdict.

---

## D-12. Extra Prompts for the Core 3j Sweep

Fold into core 3j; do not render a second catch-all. Going-concern or liquidity-risk language added or removed · material weakness, auditor change, restatement · insider sales, 10b5-1 plans, lockup expiries · departures of the CTO, chief safety or medical officer, head of regulatory, CFO · IP litigation · safety incident, recall or adverse event · customer or partner distress · related-party dealings and SPAC-legacy items (earnouts, sponsor shares, warrant redemption) · reverse split or listing-compliance notices · short reports (labeled third-party) · **anything new** management raised that fits nowhere above.

---

## D-13. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a short close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| Technology — stage and gating milestone | ADVANCED / HELD / SLIPPED | | D-2 |
| Timeline credibility — commitments met vs pushed; credibility score | | | D-3 |
| Commercial — commitments moving up the ladder; units in service | | | D-4 |
| Partnerships | | | D-5 |
| Regulatory | | | D-6 |
| Funding — runway verdict and distance to the next raise | FUNDED / RAISE AHEAD / TIGHT | | D-7 |
| Scale-up — capacity vs commitments | SUFFICIENT / TIGHT / CONSTRAINED | | D-8 |
| Dilution | | | D-9 |
| Modifiers — claim verdicts; language shifts. Either can overturn a pillar; say so when it does | | | D-10 / 3h |

**Standing synthesis questions (owned here):**
1. **Did the company get verifiably closer to its gating milestone** — a stage advanced on real evidence — or was progress reported only through readiness scores and reiterated dates?
2. **Did commitments move up the ladder** (non-binding → binding → delivered → repeat), and do binding commitments cover next year's unit target?
3. **Does the cash reach the milestone**, and from what position will the next raise come — strength (milestone met first) or need?
4. **Did any date slip or any scope shrink quietly?**

**Cash-for-progress line.** One sentence: total cash used this quarter, and the list of verifiable advances it bought.

**Close (2–3 sentences),** ending with **what the next two prints must show** for the thesis to stay intact — two or three checkable items with dates.

A quarter with a revenue "beat" but a pushed milestone and a shorter runway is a **bad quarter**. A quarter with no revenue, a stage advanced on hard evidence and funding secured through the next milestone is a **good one**. Say so in those terms.
