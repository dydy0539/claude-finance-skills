# Amazon — Selected Analyst Trackers

Load this reference for every Amazon earnings analysis. Integrate each tracker into its mapped AMZN section; never render this file as a separate appendix or duplicate the main module's tables. Evidence discipline, disclosure traps, and `n/a — reason` conventions are stated once in `amzn.md` (intro and Definitions table) and apply here without restatement; where a tracker needs a metric that is unavailable, name the next disclosure that would resolve the gap.

## Contents

1. [T1. AWS Backlog Conversion and Concentration](#t1-aws-backlog-conversion-and-concentration)
2. [T2. Agentic Commerce and Advertising Disintermediation](#t2-agentic-commerce-and-advertising-disintermediation)
3. [T3. Trainium Rack Commercialization](#t3-trainium-rack-commercialization)
4. [T4. Infrastructure and Commerce Input-Cost Sensitivity](#t4-infrastructure-and-commerce-input-cost-sensitivity)
5. [T5. Marketplace, Grocery, Delivery Density, and Fulfillment Automation](#t5-marketplace-grocery-delivery-density-and-fulfillment-automation)
6. [T6. Lease-Adjusted Capex-Return Bridge](#t6-lease-adjusted-capex-return-bridge)
7. [T7. Antitrust and Remedy Scenarios](#t7-antitrust-and-remedy-scenarios)
8. [Consolidated Tracker Scorecard](#consolidated-tracker-scorecard)

## Integration Map — where each tracker renders (single home)

| Tracker | Renders inside | What it owns there | Points elsewhere for |
|---|---|---|---|
| T1 | AMZN1 (dashboard, in `cloud.md` C-3's slot) and AMZN3 (cohort map) | backlog dashboard, cohort map, quality grade | partner-level terms → AMZN3 ledger |
| T2 | AMZN11 (funnel) and AMZN9 (verdict) | agentic funnel, four pathways, classification | ad trend table → AMZN9 |
| T3 | AMZN2 (route ledger) and AMZN4 (capacity allocation) | external rack route-to-market and cases | chip status ladder → AMZN2 |
| T4 | AMZN4 (input table) and AMZN13 (sensitivities) | input price / pass-through table, AWS and commerce tests | constraint status → AMZN4 map; expense bridge → AMZN6 |
| T5 | AMZN7 (marketplace rows), AMZN8 (density/automation table), plus the grocery table here | grocery table, marketplace quality test, leverage verdict | marketplace rows → AMZN7 table; automation rows → AMZN8 table |
| T6 | core 3g slot (bridge), AMZN4 (return ladder), AMZN6 (useful-life protocol) | capital and cash-flow bridge, proxies, working-capital bridge, useful-life protocol, return ladder | staged return bridge → AMZN4 |
| T7 | core 3j (pointer) and AMZN15 (flag if moved) | scenario table and remedy mapping | — |
| Scorecard | once, as the final module section after AMZN13 | forward-looking signal per tracker | — |

---

## T1. AWS Backlog Conversion and Concentration

Determine whether backlog provides diversified, financeable revenue visibility or masks long-duration, concentrated, conditional commitments. Generic RPO mechanics per `cloud.md` C-3; this dashboard is the richer version and renders once, in AMZN1.

### Backlog dashboard

| Metric | Current Q | Prior Q | Prior-year Q | Change | Evidence and caveat |
|---|---:|---:|---:|---:|---|
| Total AWS backlog / commitments | | | | | |
| YoY backlog growth | | | | | |
| Weighted-average duration | | | | | |
| Portion expected within 12 months | | | | | |
| Backlog / annualized AWS revenue | | | | | |
| Largest disclosed customer or deal share | | | | | |
| Capacity not yet available to serve backlog | | | | | |

If only large contracts are public, present them as named exposures and use scenario ranges rather than a false point estimate (concentration rule per the Definitions table).

### Demand-cohort map (renders in AMZN3)

| Cohort | Contracted demand | Recognized usage | Duration | Capacity dependency | Credit / funding risk | Quality read |
|---|---|---|---|---|---|---|
| Frontier AI labs and model providers | | | | | | |
| Large enterprises | | | | | | |
| Core cloud migrations and data services | | | | | | |
| Public sector and regulated industries | | | | | | |
| Digital-native and consumer applications | | | | | | |

**Answer:** (1) is backlog growth broad across cohorts or driven by one or two unusually large AI agreements? (2) is the agreement take-or-pay, minimum-spend, cancellable, conditional on capacity, or funded partly by Amazon's own investment? (3) does Amazon possess the power, datacenter, networking, memory, and accelerator capacity to recognize the commitment on schedule (status per AMZN4's map)? (4) is duration lengthening faster than near-term conversion, making headline backlog less informative for the next four quarters? (5) are customer credit quality and funding sources strong enough to support the full commitment? (6) does backlog convert into high-value managed services and core AWS attach, or mainly lower-level compute?

Build an opening-to-closing backlog waterfall only if additions, revenue recognized, cancellations, FX, and scope changes are available; otherwise state why new bookings cannot be derived.

**Grade backlog quality** as **high**, **mixed**, or **low** across breadth, enforceability, duration, funding, capacity coverage, and service mix. Do not let a high headline backlog override weak conversion evidence.

---

## T2. Agentic Commerce and Advertising Disintermediation

Determine whether Amazon's shopping agents strengthen its customer interface or whether third-party agents weaken traffic, sponsored placements, data ownership, and marketplace economics.

### Agentic-commerce funnel (renders in AMZN11)

| Funnel stage | Amazon first-party agent | Third-party agent referrals | Traditional search / browse | Economic read |
|---|---|---|---|---|
| Reach or active users | | | | |
| Engagement and repeat use | | | | |
| Product-detail or search interactions | | | | |
| Conversion rate | | | | |
| Basket size and purchase frequency | | | | |
| Sponsored impressions and clicks | | | | |
| Advertising price / ROAS | | | | |
| Cost per interaction and inference burden | | | | |

Track announced capability, active use, conversion lift, repeat use, and recognized economics separately; preserve experiment design and cohort definitions when Amazon provides quantified lift.

**Four pathways:** (1) **first-party win** — Amazon's agent raises conversion, frequency, basket size, and loyalty while preserving or improving ad returns; (2) **new ad surface** — sponsored prompts and recommendations create incremental inventory without degrading trust or organic relevance; (3) **interface disintermediation** — third-party agents reduce direct visits, product-page exposure, sponsored impressions, affiliate economics, and customer-data ownership; (4) **channel partnership** — Amazon supplies catalog, price, availability, personalization, checkout, or fulfillment to outside agents and captures referral or transaction economics.

Examine whether agents change seller ranking, brand discovery, price comparison, returns, counterfeit exposure, and the paid/organic balance. Distinguish management's strategic confidence from observed traffic and monetization.

**Conclude (in AMZN9):** agentic commerce is currently **incremental**, **cannibalizing but manageable**, or **strategically disintermediating**, and name the next KPI that would change the classification.

---

## T3. Trainium Rack Commercialization

Separate AWS consumption of custom silicon from a potential external rack or hardware business. Chip status, internal-vs-external, and commitment-vs-consumption distinctions are AMZN2's ladder; T3 applies them to the external route only.

### Route-to-market ledger (renders in AMZN2)

| Route | Customer | Revenue model | Margin structure | Capacity use | AWS attach or cannibalization | Evidence stage |
|---|---|---|---|---|---|---|
| AWS managed or on-demand service | | | | | | |
| AWS reserved or committed capacity | | | | | | |
| Dedicated cluster hosted by AWS | | | | | | |
| Rack sale to customer-owned site | | | | | | |
| Partner or colocation deployment | | | | | | |

**For external rack sales, track:** announcement → design win → order → shipment → acceptance → recognized revenue; rack price, silicon content, networking, cooling, software, support, and maintenance when disclosed; gross-margin and working-capital differences from AWS consumption; allocation between scarce hosted capacity and merchant hardware (AMZN4); whether a rack sale creates future AWS software, data, networking, or Bedrock attach; channel conflict with third-party accelerator partners and AWS's own hosted services; customer installation readiness, power, integration, warranty, and support obligations; product-cycle, inventory, receivables, and obsolescence risk.

Do not equate a chip run rate, commitment, reserved capacity, or potential rack opportunity with recognized merchant-hardware revenue. Do not assume rack sales are lower or higher margin without evidence.

**Cases:** **Bull** — external racks expand the addressable market, improve volume economics, and create durable AWS service attach without starving hosted demand. **Base** — rack sales remain selective capacity-allocation tools with modest direct profit and mixed attach. **Bear** — low-margin hardware absorbs working capital, increases support and obsolescence risk, and cannibalizes more valuable AWS consumption.

---

## T4. Infrastructure and Commerce Input-Cost Sensitivity

Track price, availability, pass-through, and timing for inputs that affect AWS buildout and commerce margins. Constraint *status* (energized sites, construction progress, utilization) is AMZN4's map; this table owns input *price* and pass-through.

| Input | Price / supply signal | Business exposed | Current P&L or capex line | Pass-through ability | Lead time | Scenario sensitivity |
|---|---|---|---|---|---|---|
| Memory and storage | | | | | | |
| Accelerators, CPUs, and custom silicon | | | | | | |
| Networking and optical components | | | | | | |
| Power, generation, and grid interconnection | | | | | | |
| Datacenter construction and cooling | | | | | | |
| Fuel and transportation | | | | | | |
| Labor, wages, and contractors | | | | | | |
| Tariffs, duties, and trade restrictions | | | | | | |

Decompose changes into unit volume, price, and mix only when evidence supports the split. Distinguish spot price, contracted price, cash paid, capitalized cost, depreciation, and future replacement cost.

**For AWS, test whether input inflation:** raises capex for a fixed amount of capacity; delays capacity delivery and backlog conversion (T1); raises depreciation or cost of service after installation; accelerates migration from on-premises to AWS; is offset by custom silicon, utilization, software efficiency, pricing, or partner terms.

**For commerce, test whether** fuel, labor, tariffs, and product costs are offset by price, seller fees, delivery fees, route density, inventory placement, automation, and mix; separate a temporary surcharge from structural unit-cost improvement.

**Sensitivities (render in AMZN13):** only from disclosed exposure or clearly stated assumptions; show the formula, avoid false precision, and reconcile with formal revenue, operating-income, and capex guidance.

---

## T5. Marketplace, Grocery, Delivery Density, and Fulfillment Automation

Determine whether Amazon is improving commerce economics through a higher-value seller mix, more frequent grocery demand, denser delivery routes, and productive automation.

### Third-party marketplace and FBA (rows render in AMZN7's dashboard)

The marketplace rows — 3P share of paid units, 3P seller-services revenue, FBA adoption or fulfilled-unit mix, active sellers / additions / retention, fee / surcharge / incentive changes, seller advertising adoption, returns / claims / bad debt / fraud, selection / price / delivery quality — sit in AMZN7's table with a **Disclosure limit** note per row. Decompose fees, fulfillment usage, units, advertising, and mix only when disclosed (GMV / take-rate rule per the Definitions table).

**Quality test (this section owns it):** does rising 3P mix improve capital intensity and margin, or reflect lower-quality selection, fee pressure, seller churn, counterfeit risk, or a shift of inventory and returns burden to sellers?

### Grocery and everyday essentials (renders here, once)

| Driver | KPI or evidence | Frequency effect | Margin / capital effect | Delivery-density effect | Read |
|---|---|---|---|---|---|
| Grocery and essentials mix | | | | | |
| Fresh and perishable penetration | | | | | |
| Purchase frequency and cross-shopping | | | | | |
| Average order value and basket composition | | | | | |
| Same-day / rapid-delivery coverage | | | | | |
| Waste, shrink, substitutions, and cold chain | | | | | |
| Membership or delivery fees | | | | | |

Distinguish gross merchandise sales from net revenue. Test whether more frequent, lower-ticket orders improve lifetime value and route density enough to cover picking, cold-chain, shrink, and last-mile cost.

### Delivery density and fulfillment automation (table renders in AMZN8)

AMZN8 carries the operating-lever table (regionalization, rapid-delivery sites, packages per stop, units per box, distance and touches, robotics and automated storage, sortation / picking / packing / loading automation, forecasting and placement AI) with Deployment signal | Productivity KPI | Unit-cost effect | Service-quality effect | Payback evidence columns. Track capex, depreciation, maintenance, uptime, labor hours per unit, throughput, safety, error rates, and customer speed when disclosed.

**Conclude (this section owns the verdict):** marketplace mix, grocery frequency, delivery density, and automation produce **structural leverage**, **mix-assisted but unproven leverage**, or **growth that still requires disproportionate capital and operating cost**.

---

## T6. Lease-Adjusted Capex-Return Bridge

Measure capital formation, current cash servicing, accounting flow-through, and eventual return without treating Amazon's headline FCF as the full economic burden.

### Capital and cash-flow bridge (renders once, in the core 3g slot in place of the core capex / FCF stub; AMZN4 adds commitments and intensity rows)

| Metric | Current Q | Prior-year Q | TTM | YoY change | Definition / caveat |
|---|---:|---:|---:|---:|---|
| Operating cash flow | | | | | |
| Purchases of property and equipment | | | | | |
| Property-and-equipment proceeds and incentives | | | | | |
| Amazon-defined free cash flow (every disclosed variant, exactly) | | | | | |
| Equipment acquired under finance leases | | | | | |
| Equipment acquired under other financing obligations | | | | | |
| Principal repayments of finance leases | | | | | |
| Principal repayments of financing obligations | | | | | |
| Lease-adjusted capital formation proxy | | | | | |
| Post-financing-obligation cash proxy | | | | | |
| Depreciation and amortization | | | | | |
| Net property and equipment | | | | | |
| Interest and capitalized interest | | | | | |

Do not mix asset additions with principal repayments or subtract the same obligation twice.

**Proxies (only when inputs are comparable):**
- `Net cash PP&E purchases = purchases of PP&E − proceeds and incentives`
- `Lease-adjusted capital formation = net cash PP&E purchases + equipment acquired under finance leases + equipment acquired under other financing obligations`
- `Lease-adjusted FCF proxy = operating cash flow − lease-adjusted capital formation`
- `Post-financing-obligation cash proxy = Amazon-defined FCF − finance-lease principal repayments − financing-obligation principal repayments`

Label lease-adjusted capital formation and FCF as economic-investment proxies, not GAAP cash-flow measures; explain why noncash asset acquisition and current-period principal servicing answer different questions.

### Depreciation and useful lives (this section owns the protocol)

Track server, networking, datacenter, fulfillment, transportation, robotics, and other asset lives when disclosed. For every useful-life change: (1) old and new estimate, effective date, assets affected, rationale; (2) disclosed depreciation and operating-income effect; (3) accounting benefit separated from physical productivity and cash return; (4) useful life vs technology obsolescence, contract duration, replacement cycle; (5) whether lower near-term depreciation creates a later replacement or impairment risk.

### Working-capital bridge

| Driver | Current-period cash effect | Prior-year effect | Structural or timing | Link to business growth |
|---|---:|---:|---|---|
| Inventory | | | | |
| Accounts receivable | | | | |
| Accounts payable | | | | |
| Accrued expenses | | | | |
| Unearned revenue | | | | |
| Other operating assets and liabilities | | | | |

Separate sustainable negative working capital from quarter-end timing, inventory builds, supplier-term changes, large customer receivables, and partner prepayments.

### Return ladder (feeds AMZN4's staged return bridge — no second bridge)

For each major capex cohort: `committed -> acquired or constructed -> installed -> energized -> revenue-ready -> utilized -> revenue -> operating profit -> cash return`. Use a range of lags supported by management commentary; compare later AWS and commerce revenue, IOMA, depreciation, working capital, lease servicing, and per-share FCF with the relevant cohort. Do not call the comparison project-level ROIC. Conclude with the strongest and weakest link and the next quarter when cash evidence should become visible.

---

## T7. Antitrust and Remedy Scenarios

Track antitrust and platform regulation as financial scenarios rather than legal headlines. Core 3j logs that a matter moved and points here; AMZN15 flags it only if it moved.

| Matter / jurisdiction | Conduct at issue | Stage and timing | Base remedy | Severe remedy | Revenue / cost lines exposed | Evidence quality |
|---|---|---|---|---|---|---|

**Remedies to consider:** Prime enrollment, cancellation, bundling, and benefit design; marketplace ranking, Buy Box, price parity, and seller access; FBA choice, fulfillment tying, seller fees, and logistics interoperability; advertising placement, auction design, attribution, and use of marketplace data; 1P vs 3P seller treatment; data portability, interoperability, privacy, and agent access; acquisitions, structural separation, fines, damages, and compliance cost.

**For each matter:** (1) cite the complaint, order, filing, or regulator statement before commentary; (2) distinguish allegation, procedural ruling, liability finding, remedy, appeal, and implementation; (3) map the remedy to units, seller-services revenue, advertising, subscriptions, fulfillment utilization, delivery density, customer conversion, and margin; (4) use probability-weighted scenarios only when assumptions are explicit; (5) identify mitigation through pricing, optional fulfillment, product redesign, regional changes, or appeals; (6) state the next legal or regulatory milestone.

Keep labor, product liability, tax, tariffs, privacy, and marketplace-safety matters separate unless part of the antitrust theory. Do not predict legal outcomes from political commentary or market price action.

---

## Consolidated Tracker Scorecard

Render once, as the final company-module section (after AMZN13; AMZN15 sits in core Step 4's slot and points here):

| Tracker | Current signal | Change from prior quarter | Financial consequence | Confidence | Next falsifying indicator |
|---|---|---|---|---|---|
| AWS backlog conversion and concentration | | | | | |
| Agentic commerce and advertising disintermediation | | | | | |
| Trainium rack commercialization | | | | | |
| Infrastructure and commerce input costs | | | | | |
| Marketplace, grocery, delivery density, and automation | | | | | |
| Lease-adjusted capex return | | | | | |
| Antitrust and remedy risk | | | | | |

Use `positive`, `mixed`, `negative`, or `n/a` for the current signal, followed by a one-sentence explanation. Keep the table forward-looking: identify what would falsify the current read rather than restating the quarter.
