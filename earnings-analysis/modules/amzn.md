# Amazon (AMZN) — Company-Specific Module

Read this module when analyzing Amazon earnings. Also read `cloud.md` and `amzn-analyst-trackers.md`. Integrate the cloud framework and all seven selected analyst trackers into the designated Amazon sections below; never render either reference as a separate overlay. Use this module to extend, not replace, the core workflow.

Treat every numbered section as required. If Amazon no longer discloses a metric or the source set cannot support a calculation, retain the section and write `n/a — reason`. Where the primary documents do not support an eight-quarter history, prior guidance, consensus, peer comparison, stock reaction, or another requested field, use the available period and write `n/a — source set does not support a like-for-like value`; do not delay the integrity-passed analysis or fill gaps from memory. Revalidate product names, chip generations, partner terms, reporting definitions, consensus, and market data at runtime.

**Evidence discipline (stated once for the module and the trackers):** reported figures first, clearly labeled calculations second, sourced third-party estimates only when primary sources do not disclose the metric — never relabel an estimate as company-reported. Separate a directional signal from proof of revenue, profit, cash return, or competitive advantage. Use Amazon's quarter and year labels exactly; reconcile trailing-twelve-month cash metrics to the cited cash-flow periods.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies across the core report, this module, `cloud.md`, and the trackers: each table, calculation, and interpretive point renders **once**, in its owner; everyone else points by ID.

| Topic | Owner | Everyone else |
|---|---|---|
| Segment table — AWS, NA, International (revenue, OI, margin, IOMA, vs guide, consensus) | **core 3d**, in place of the core stub | AMZN1 / AMZN5 supply reads only |
| AWS backlog dashboard and quality grade | **T1** (in `cloud.md` C-3's slot) | AMZN1, AMZN3, AMZN4 point to T1 |
| Custom-silicon and Bedrock evidence ladders | **AMZN2** | T3 owns only the external rack route |
| Partner ledger | **AMZN3** | T1 cohort map is cohort-level only |
| Capital and cash-flow bridge; working-capital bridge; useful-life protocol | **T6**, bridge rendered in the **core 3g** slot | AMZN4 adds commitment / intensity rows and reads |
| Capex decomposition; supply-demand constraint map; staged return bridge | **AMZN4** (C-4 / C-5 mechanics per `cloud.md`) | T4 owns input price / pass-through |
| Functional expense bridge | **AMZN6** | margins themselves in core 3b / 3d |
| Commerce dashboard (incl. T5 marketplace rows) | **AMZN7** | T5 owns the 3P quality test |
| Delivery-density / automation table and grocery table | **T5**, rendered in AMZN8's slot | AMZN8 supplies reads |
| Agentic funnel and disintermediation verdict | **T2**, rendered in AMZN11 / AMZN9 | — |
| Guidance rows and expectation columns | **core 3e**, annotated per **AMZN13** | — |
| Catch-all items | **core 3j**, with AMZN14's prompts folded in | T7 referenced from 3j |
| Tracker scorecard | **`amzn-analyst-trackers.md`**, once, as the final module section | — |
| Bottom line | **AMZN15 replaces core Step 4** | — |
| Disclosure traps | the **Definitions** table (Owner column) | never restated in sections |

No hard-coded last-print figures exist in this module — no Reference Anchors block.

---

## Amazon Context and Thesis Frame

Frame Amazon as three linked economic systems:

1. **AWS and AI infrastructure** — cloud consumption, custom silicon, model access, and partner demand must convert capacity into durable revenue, operating profit, and cash return (AMZN1–4).
2. **Commerce and logistics** — selection, price, convenience, third-party sellers, Prime, fulfillment density, and delivery speed drive volume; regional and international scale determine incremental margins (AMZN5–8).
3. **High-margin and long-duration options** — advertising and subscriptions can raise the economics of commerce; video and other initiatives can deepen the ecosystem or consume capital without adequate return (AMZN9–12).

Center the analysis on two conversion chains:

`AWS/AI demand -> commitments and usage -> capacity delivered -> revenue -> operating profit -> free cash flow -> return on capital`

`Selection and Prime value -> traffic and units -> fulfillment density -> retail margin -> ads/subscription monetization -> cash flow`

Do not declare the investment cycle successful because demand, backlog, or capex is high. Identify the evidence available at each link, the lag to the next link, and the weakest unresolved link (AMZN4 owns the AWS chain's bridge; AMZN15 names the weakest link).

---

## Critical Definitions and Disclosure Traps

Each trap is stated here once; the owning section applies it without restating.

| Term | Required treatment | Owner |
|---|---|---|
| North America, International, AWS | Amazon's reportable segments. Do not call product revenue categories segments. | 3d |
| Gross margin | Calculate consolidated gross margin only from reported consolidated figures — Amazon does not disclose retail-only gross profit, and mix shifts among AWS, advertising, third-party services, and retail move consolidated GM without changing retail unit economics. Use segment operating margin and cost lines for the primary retail read. | AMZN6 |
| Operating-expense lines | Cost of sales, fulfillment, technology and infrastructure, sales and marketing, and G&A are consolidated functional expenses. Do not assign them wholly to retail; technology and infrastructure includes AWS infrastructure. | AMZN6 |
| Advertising services | A revenue category, not a segment. Do not claim an advertising operating margin or profit contribution unless Amazon quantifies it; a segment-mix or third-party proxy must be labeled with method, source, and uncertainty. | AMZN9 |
| Subscription services and Prime | Subscription-services revenue ≠ Prime membership revenue. Do not infer member count, churn, ARPU, membership growth, video viewers, or profit from subscription revenue unless disclosed. | AMZN10 |
| Prime Video | Do not infer standalone revenue, operating profit, content return, or subscriber economics from total subscriptions or advertising. Preserve qualitative profitability statements as qualitative. | AMZN10 |
| AWS backlog | Distinguish RPO / commitments from recognized revenue, near-term consumption, and available capacity. Record duration and large-deal concentration when disclosed; do not calculate concentration without a disclosed numerator and denominator. | T1 |
| Capital expenditures | Preserve Amazon's definitions. Reconcile cash capex, equipment acquired under finance leases, other financing arrangements, construction obligations, and PP&E purchases; never treat them as interchangeable. Do not estimate AWS-only or AI-only capex from the consolidated total unless management provides the allocation. | T6 / AMZN4 |
| Free cash flow | Reproduce Amazon's definition exactly and calculate a comparable view when needed; show finance-lease principal and equipment financing separately instead of treating headline FCF as the complete capital burden. | T6 |
| Custom-silicon metrics | Keep chip commitments, deployments, units, utilization, customer counts, and annualized or hypothetical run rates separate. None alone proves recognized AWS revenue or attractive silicon returns. | AMZN2 |
| Bedrock adoption | Keep model availability, customer organizations, active production workloads, tokens, agents, and Bedrock revenue distinct. Counts and usage do not prove retention or profit. | AMZN2 |
| OpenAI and Anthropic | Separate equity investments and valuation changes from AWS customer contracts, compute commitments, Bedrock distribution, custom-silicon usage, and any IP or commercial rights. Never one unlabeled contribution. | AMZN3 |
| Constant currency | Show reported and Amazon's constant-currency growth separately when material, especially for International and product categories. | 3a / AMZN5 |
| GMV, take rate, seller economics | Do not calculate GMV, take rate, retail gross margin, FBA share, seller retention, or marketplace profit from net revenue or third-party services revenue unless the gross transaction values and definitions are disclosed. | AMZN7 |

---

## AMZN1. AWS Growth, Demand Quality, and Operating Income (reads on the core 3d AWS rows)

Apply `cloud.md` C-1, C-2, and C-6 here; C-3 renders as T1's backlog dashboard; C-4 and C-5 render inside AMZN4. Core 3d carries the AWS rows — **AWS revenue | AWS operating income | AWS operating margin | AWS IOMA** — with columns Current Q | Prior-year Q | YoY / CC change | Sequential trend | Prior guide | Consensus | Result vs expectations, and at least an eight-quarter trend when primary-source history is available. Backlog and near-term conversion rows live in T1.

Answer these questions:

1. Did AWS revenue accelerate or decelerate on reported and CC bases, and how did it compare with Azure, Google Cloud, and relevant specialist providers on the closest available definition (peer set for C-1)?
2. Was growth broad across core cloud migration, data services, generative AI, training, inference, customer sizes, and industries, or concentrated in a small number of AI labs or contracts (T1 cohort map)?
3. Did operating income and margin improve because of revenue scale, efficiency, mix, pricing, or useful-life accounting (T6), or weaken because of depreciation, energy, chips, partner economics, and capacity ahead of revenue?
4. Was AWS constrained by demand, power, datacenter delivery, chips, networking, memory, storage, or another input? Preserve management's timing language (verbatim, per C-4) and identify which constraint actually gated recognized revenue — the constraint map is AMZN4's.
5. Did backlog grow faster than revenue because bookings strengthened, duration lengthened, or a few large deals entered the base? Read from T1.
6. How much demand is production usage vs pilot activity or reserved capacity, and how quickly is new capacity expected to convert to revenue? Read from T1 and AMZN4.

**AWS IOMA (this section owns the formula):** `AWS IOMA = YoY change in AWS operating income / YoY change in AWS revenue`, from comparable GAAP segment inputs. Explain unusual IOMA caused by depreciation estimates, allocated stock compensation, impairments, partner charges, or another discrete item. Do not treat AWS segment operating income as the economics of the custom-silicon business or any individual AI partnership.

---

## AMZN2. Custom Silicon and the AWS AI Stack

Analyze AWS as a layered AI platform:

| Layer | Evidence to capture | Adoption / demand | Economics and constraints | Competitive read |
|---|---|---|---|---|
| Third-party accelerators and infrastructure | Capacity, instances, networking, storage, availability, customer mix | | | |
| AWS custom training silicon | Current generation, deployments, customers, commitments, price-performance claims | | | |
| AWS custom inference silicon | Current generation, production workloads, utilization, price-performance claims | | | |
| General-purpose server silicon | Current generation, workload breadth, cost and power efficiency | | | |
| Bedrock model and agent platform | Models, production customers, usage intensity, agents, governance and tools | | | |
| First-party models and applications | Model adoption, Alexa or commerce use, developer traction, external monetization | | | |

**For each custom chip, distinguish (this section owns the ladder; T3 applies it to external racks):** announced / sampled / generally available / deployed / scaled production; internal AWS use vs external adoption; commitments vs recognized consumption revenue; quoted price-performance vs independently observed customer economics; units or installed capacity vs utilization; theoretical or annualized standalone revenue vs reported AWS revenue; capex savings or procurement leverage vs gross-profit improvement; merchant sale of hardware or racks vs cloud-service consumption (T3).

Test whether custom silicon expands supply, lowers cost per unit of compute, improves power efficiency, strengthens lock-in, or merely shifts development and obsolescence risk onto Amazon. Compare with NVIDIA-based AWS offerings and rival hyperscaler silicon without assuming one architecture must displace the other.

**Bedrock evidence ladder:** (1) availability — models, tools, regions, features; (2) trial — experimentation, proofs of concept, evaluations; (3) production adoption — active production workloads and recurring use; (4) intensity and retention — tokens, agents, workloads, expansion, repeat usage; (5) Amazon monetization — recognized revenue, gross profit, attach to compute/data services, cash return. State the highest supported rung.

---

## AMZN3. OpenAI, Anthropic, and AI Partnership Economics

Build a separate partnership ledger for OpenAI, Anthropic, and any new material model or infrastructure partner:

| Partner | Equity exposure | AWS customer / compute commitment | Bedrock distribution | Custom-silicon use | Exclusivity or strategic rights | Revenue and concentration read |
|---|---|---|---|---|---|---|
| OpenAI | | | | | | |
| Anthropic | | | | | | |
| Other material partner | | | | | | |

For each partner: (1) agreement date, term, committed amount or capacity, conditions, and current status from primary sources; (2) separate the equity investment and mark-to-market or other non-operating effects from AWS revenue and operating income; (3) separate Bedrock model availability from exclusive-cloud, preferred-cloud, training, or inference arrangements; (4) whether partner demand uses custom silicon, third-party accelerators, or both, and whether the allocation crowds out diversified customers; (5) contracted value vs revenue recognized in the quarter and the expected conversion period; (6) counterparty concentration, funding circularity, credit risk, minimum commitments, pricing concessions, and technology dependence (cohort-level view in T1); (7) whether partnerships improve Bedrock selection and enterprise adoption or weaken first-party model differentiation.

Do not net equity gains against infrastructure investment or present partner commitments as proof of profitable utilization.

---

## AMZN4. Capex, Datacenter Buildout, Supply-Demand Balance, and Return

**The capital and cash-flow numbers render once — T6's bridge in the core 3g slot** (cash capex, finance leases, other financing, D&A, net PP&E, OCF, Amazon-defined FCF, lease-adjusted proxies). Add to that bridge **construction and purchase commitments** and **capex / revenue** rows with a guidance / prior-guidance column. AMZN4 owns the decomposition rules, the constraint map, and the return bridge.

**Decompose capex and buildout when evidence permits:** AWS vs stores, fulfillment, transportation, devices, LEO, offices, other; land, buildings, power, cooling, networking, storage, accelerators, CPUs, other equipment; owned assets vs leases vs third-party capacity; growth vs replacement vs maintenance vs efficiency; price, unit volume, and mix effects (input prices per T4); committed → under construction → energized → installed → revenue-ready → utilized stages.

**Supply-demand map (capacity-vs-demand mechanics per `cloud.md` C-4; this table is Amazon's constraint-status view — T4 owns input price and pass-through):**

| Constraint or signal | Current state | Change from prior quarter | Revenue effect | Expected relief | Evidence quality |
|---|---|---|---|---|---|
| Power / energized sites | | | | | |
| Datacenter construction | | | | | |
| Accelerators / custom silicon | | | | | |
| Memory, storage, and networking | | | | | |
| Customer demand and commitments | | | | | |
| Utilization and available capacity | | | | | |

**Staged return bridge (the single return table; T6's cohort-lag method feeds it):**

| Return stage | Evidence | Current conclusion | Confidence | Next confirming indicator |
|---|---|---|---|---|
| Demand coverage | Customer breadth, commitment duration, backlog (T1), capacity constraints | | | |
| Capacity conversion | Build-to-energization and revenue-ready timing | | | |
| Revenue conversion | AWS growth, AI consumption, Bedrock and silicon monetization | | | |
| Profit conversion | AWS operating profit, IOMA (AMZN1), depreciation and efficiency | | | |
| Cash conversion | OCF, cash capex, leases, FCF (T6 bridge) | | | |
| Full return | Company ROIC and per-share FCF after the investment cycle | | | |

**Supportable proxies only, inputs shown (`cloud.md` C-5 intensity read applies):** `Cash-capex intensity = cash capital expenditures / revenue`; `FCF margin = company-defined FCF / revenue`; `FCF conversion = company-defined FCF / operating cash flow`; `Company ROIC` — computed once in core 3c-2 (add a lease-adjusted variant there as an extra row if finance-lease capital is material); cite it here rather than recomputing. AWS operating margin and IOMA per AMZN1. Compare capex cohorts with later AWS revenue, operating profit, and cash flow using a lag range supported by management's buildout commentary — a conversion proxy, not project-level return.

---

## AMZN5. North America and International Growth and Profit (reads on the core 3d segment rows)

Core 3d carries the North America and International rows — sales, operating income, operating margin, segment IOMA — with columns Current Q | Prior-year Q | YoY / CC change | Sequential trend | IOMA / margin change | Main drivers, eight-quarter trend where supported. Segment IOMA from comparable GAAP inputs.

Explain growth and profit through units, price or mix, 1P vs 3P, advertising and subscription contribution, delivery cost, wage and fuel, inventory placement, regionalization, marketing, content, and discrete charges. Keep disclosed drivers separate from inference.

**International:** separate mature and newer countries only when Amazon provides enough evidence; identify whether profitability is broad or dependent on a few markets; track expansion investment, selection, Prime benefit density, delivery speed, and local advertising scale; flag FX, tariffs, duties, consumption taxes, regulation, geopolitical risk, and country exits or launches. Do not infer country profit from segment totals.

---

## AMZN6. Gross Margin, Operating Margin, and Expense Breakdown

Consolidated gross profit, gross margin, operating income, and operating margin live in core 3b; segment margins in 3d. AMZN6 owns the **functional expense bridge** (no core equivalent):

| Consolidated line | Current Q | Prior-year Q | YoY growth | % of revenue | YoY bps change | Disclosed drivers |
|---|---|---|---|---|---|---|
| Cost of sales | | | | | | |
| Fulfillment | | | | | | |
| Technology and infrastructure | | | | | | |
| Sales and marketing | | | | | | |
| General and administrative | | | | | | |
| Other operating expense | | | | | | |
| Stock-based compensation | | | | | | |
| Depreciation and amortization | | | | | | |

**Reads:** state prominently in 3b that `consolidated gross margin = (revenue − cost of sales) / revenue` is not an e-commerce gross margin; reconcile GM changes to mix among AWS, advertising, third-party services, subscriptions, and 1P product sales before attributing movement to retail purchasing economics. Use NA / International operating margins, unit and mix disclosures, and this bridge for the retail profitability read. Separate structural trends from one-time items, asset sales, impairments, severance, legal charges, and accounting reclassifications; useful-life changes per T6's protocol. Explain when margin improves while cash conversion deteriorates because capex has not yet flowed through depreciation.

---

## AMZN7. E-commerce Growth, Mix, and Unit Economics

The commerce revenue and activity dashboard — T5's marketplace rows render here, once:

| Metric | Current Q | Prior-year Q | YoY / CC change | Sequential trend | Quality read |
|---|---|---|---|---|---|
| Online stores | | | | | |
| Physical stores | | | | | |
| Third-party seller services | | | | | |
| Paid units and unit growth | | | | | |
| Third-party unit share | | | | | |
| Average selling price / mix commentary | | | | | |
| Subscription services | | | | | |
| Other retail-related revenue | | | | | |
| FBA adoption or fulfilled-unit mix (T5) | | | | | |
| Active sellers, additions, or retention (T5) | | | | | |
| Fee, surcharge, or incentive changes (T5) | | | | | |
| Seller advertising adoption (T5) | | | | | |
| Returns, claims, bad debt, or fraud (T5) | | | | | |
| Selection, price, and delivery quality (T5) | | | | | |

Explain the quarter through unit volume, price and category mix, 1P vs 3P, seller services, inventory availability, delivery speed, traffic, conversion, and regional demand. Test whether faster growth generates attractive incremental NA and International operating profit after fulfillment, delivery, technology, marketing, content, and expansion costs; distinguish favorable mix shift from like-for-like improvement in retail unit economics. The 3P-mix quality test (capital intensity and margin vs lower-quality selection, fee pressure, seller churn, counterfeit risk, burden shift to sellers) is T5's read.

---

## AMZN8. Delivery Network, Fulfillment, and Prime Value

Analyze the delivery network as an operating system, not only a cost line. **T5's delivery-density and automation table renders here, once** (rows: inventory regionalization; same-day and rapid-delivery sites; packages per stop / route density; units per box and consolidation; travel distance and handling touches; robotics and automated storage; sortation / picking / packing / loading automation; forecasting and inventory-placement AI — columns Deployment signal | Productivity KPI | Unit-cost effect | Service-quality effect | Payback evidence). Add rows for **middle-mile and last-mile density**, **rural and international expansion**, and **grocery and perishable fulfillment** (grocery detail in T5's grocery table).

Compare fulfillment and shipping-cost growth with units and sales. Capture cost per unit, delivery speed, inventory turns, in-stock rates, network utilization, and route density only when disclosed or labeled as estimates. Test whether speed raises purchase frequency, Prime retention, seller selection, and advertising inventory enough to cover the capital and operating cost; distinguish temporary utilization gains from repeatable productivity. Separate robots announced, installed, and productively deployed; do not infer labor savings from robot counts. The structural-leverage verdict is T5's.

---

## AMZN9. Advertising Growth and Economics

| Metric | Current Q | Prior-year Q | YoY / CC change | Sequential trend | Consensus | Read |
|---|---|---|---|---|---|---|
| Advertising-services revenue | | | | | | |
| Sponsored commerce signals | | | | | | |
| Display, video, DSP, or external-inventory signals | | | | | | |
| Prime Video advertising signals | | | | | | |

Eight-quarter trend where supported. Decompose growth when evidence permits into traffic, ad load, impressions, pricing, advertiser count, campaign mix, conversion, measurement, and new inventory. Track AI tools for campaign creation, targeting, bidding, recommendations, and measurement; require evidence of advertiser adoption and incremental spend (ledger row in AMZN11).

Assess the flywheel: commerce intent and transaction data improve ad performance; ads fund lower prices, selection, delivery, and content; excessive ad load weakens customer experience. Look for conversion, return on ad spend, retention, and external-publisher adoption. Agent-driven disintermediation of sponsored placements is T2's read.

---

## AMZN10. Membership, Subscriptions, and Prime Video

| Area | Disclosed KPI | Current trend | Monetization | Cost / investment | Strategic read |
|---|---|---|---|---|---|
| Prime membership | | | | | |
| Subscription-services revenue | | | | | |
| Shopping frequency and engagement | | | | | |
| Shipping and grocery benefits | | | | | |
| Prime Video and sports | | | | | |
| Video advertising | | | | | |
| Other digital subscriptions | | | | | |

**Prime membership:** capture paid members, growth, acquisition, renewal, churn, geography, price, engagement, and benefit usage only when disclosed. If Amazon withholds count or growth, say so and use subscription revenue or qualitative engagement only as imperfect signals.

**Prime Video:** separate membership-retention value from standalone subscription, rental, advertising, and licensing economics; track content and sports rights, ad-tier or ad-load changes, engagement, reach, and pricing when disclosed; test whether video attracts and retains high-value households, creates advertising inventory, or functions mainly as a costly bundle benefit; keep management's qualitative profit statements separate from externally estimated standalone economics.

---

## AMZN11. AI Impact on Commerce, Advertising, and Operations

| Area | Product or workflow | Adoption / usage evidence | Revenue or cost mechanism | Cannibalization / execution risk | Net read |
|---|---|---|---|---|---|
| Shopping discovery and assistants (funnel per T2) | | | Conversion, frequency, basket size | External agents, reduced browsing, poor recommendations | |
| Seller tools and listings | | | Selection, seller productivity, service revenue | Low-quality content, seller dependence | |
| Advertising (AI ad tools per AMZN9; disintermediation per T2) | | | Campaign creation, targeting, pricing, spend | Disintermediation, ad-load pressure | |
| Fulfillment and forecasting | | | Inventory, labor, route and capital efficiency | Reliability, upfront investment | |
| Customer service | | | Contact rate and cost reduction | Customer experience | |
| Internal software development | | | Productivity and speed | Quality, security, workforce transition | |
| Alexa, devices, and media | | | Subscription, commerce, ads, engagement | Model cost and weak monetization | |

Distinguish launches and demonstrations from active users, repeat use, conversion lift, cost savings, and recognized revenue; capture randomized tests or quantified outcomes when available. Assess whether AI strengthens selection, convenience, personalization, fulfillment productivity, and ad returns — or raises inference cost, erodes browsing and sponsored placements, commoditizes the marketplace interface, or shifts value to model providers. Amazon's own agent strategy vs third-party agents is T2's.

---

## AMZN12. Other Initiatives Highlights

Review material initiatives outside AWS, commerce, ads, membership, and Prime Video. Include only items with a current earnings impact, a material capital commitment, a commercialization milestone, or a meaningful change in strategic probability. Candidates (without assuming continued materiality): satellite and connectivity; autonomous mobility and robotics; healthcare and pharmacy; Alexa, devices, and ambient computing; grocery and physical-store formats not already covered; studios, sports, gaming, and other media; business commerce, payments, logistics, and enterprise services; acquisitions, closures, restructurings, and discontinued experiments.

| Initiative | Quarter development | Revenue / users / milestone | Current investment or loss | Strategic fit | Next proof point | Capital-at-risk read |
|---|---|---|---|---|---|---|

Do not turn announcements into a catalog. State why each highlighted initiative matters now, what is disclosed, what remains unknown, and the next falsifiable milestone.

---

## AMZN13. Guidance Annotations for Core 3e and the Market Debate (no separate table)

Preserve the scope of formal guidance: where Amazon provides only **consolidated revenue and operating-income ranges** for the next quarter, populate core 3e with those rows and add, as extra rows labeled *consensus, not company guidance*: AWS revenue growth, AWS operating margin, NA / International growth and margin, advertising growth, capital expenditures, free cash flow. Add two columns to 3e — **Prior guidance (for the reported quarter)** and **Prior next-quarter consensus** — so the "implied change" reads off one table.

**Reads:** explain guidance changes through AWS capacity, capex and depreciation, fuel and energy, wages, tariffs and trade, FX, Prime-event timing, content and sports, stock compensation, LEO or other initiative spending, and discrete items — quantify only when sources support it (input sensitivities per T4). Separate the quarter's reported performance from pre-earnings expectations and the post-earnings reaction (core 3i); identify which thesis variable — not merely EPS — drove estimate revisions and stock movement.

---

## AMZN14. Amazon-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items with an owner are not repeated here: datacenter, power, chip, memory, storage, and networking constraints → AMZN4 / T4; customer and partner concentration → T1 / AMZN3; useful-life changes → T6; antitrust and platform-regulation matters → T7 (3j logs that a matter moved and points to T7's scenario table); seller health and marketplace quality → AMZN7 / T5.

- New KPIs, segment definitions, accounting estimates, or disclosure omissions.
- Outage or cybersecurity developments.
- Consumer behavior, inventory, and working-capital anomalies beyond T6's bridge.
- Labor, safety, unionization, privacy, tax, tariffs, trade, and litigation outside the antitrust theory.
- Acquisitions, divestitures, restructuring, impairments, asset sales, and capital-allocation changes.
- A new product, country, distribution channel, pricing model, or competitive response.
- A material analyst question or management answer not captured above.

For every item, state the evidence, why it matters, the financial line affected, time horizon, and next indicator. If none surface, write `No additional material issue identified`.

---

## AMZN15. Amazon Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

An eight-row verdict table plus a three-sentence close. No re-narration; the tracker scorecard (rendered once, as the final module section) is an input.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. AWS growth and profit — accelerating or decelerating, broad or concentrated, gaining or losing momentum | | | AMZN1 / T1 |
| 2. AI platform — custom silicon, Bedrock, and partner models moving from availability to production monetization | | | AMZN2 / T3 |
| 3. Partnership quality — OpenAI, Anthropic, and others improving diversified AWS economics or creating concentration and funding risk | | | AMZN3 / T1 |
| 4. Capex and return — where the buildout sits between committed capital, revenue-ready capacity, profit conversion, FCF recovery, and full return | | | AMZN4 / T6 |
| 5. Commerce profitability — NA and International growth producing durable incremental operating profit | | | AMZN5 |
| 6. Cost structure and delivery — expense trends and network productivity showing structural leverage after mix and one-offs | | | AMZN6 / AMZN8 / T5 |
| 7. Ads, Prime, Video, and retail AI — ecosystem monetization improving without damaging customer, seller, or advertiser value | | | AMZN9–11 / T2 |
| 8. Other initiatives and expectations — which option matters, what the market prices in, the single next indicator most likely to change the thesis | | | AMZN12–13 / scorecard |

**Close (three sentences):** bull, base, and bear interpretation in one line each; then name the strongest evidence, the weakest link in the two conversion chains, and next quarter's three highest-value confirming or falsifying metrics (drawn from the scorecard's falsifying-indicator column). Antitrust remedy exposure (T7) is flagged here only if a matter moved this quarter.

---

## Required Report Order for Amazon

Core sections 1–3 → **AMZN15 in Step 4's slot** → AMZN1 through AMZN13 in order (AMZN14 folded into core 3j) → **Consolidated Tracker Scorecard** (once, from `amzn-analyst-trackers.md`) → Valuation module → Condensed Source Appendix (Step 6). Use one consolidated source list and one calculation-note section; do not duplicate them inside the company module.

---

## AMZN-FW. Amazon Filing Watch (applies `filing-check.md` F-6)

**Filing pass only.** This block is not rendered in the earnings report. `filing-check.md` F-6 renders it when the 10-Q / 10-K is read; each row names the section whose read it updates.

Most rows complete tables the module already asks for and the release cannot fill.

| Watch item | Where it sits in the filing | Feeds | What would change the read |
|---|---|---|---|
| Equipment acquired under finance leases and other financing; principal repayments of each | Cash flow statement; supplemental cash-flow information | T6 capital and cash-flow bridge | Lease-adjusted capital formation diverging from cash capex: headline FCF overstates or understates the burden |
| Lease liabilities and leases signed but not yet commenced | Leases note | T6 bridge; AMZN4 commitment rows | A step-up in not-yet-commenced leases ahead of AWS backlog growth |
| Purchase, construction and energy commitments by year | Commitments and contingencies note | AMZN4 commitment / intensity rows | Near-term commitments above the capex run-rate; long-dated power commitments growing |
| AWS contracted backlog — commitments not yet recognized, and the weighted-average remaining life | Unearned revenue / performance obligations paragraph | T1 backlog dashboard | Backlog up with remaining life lengthening = duration, not near-term demand. A figure that differs from the one given on the call |
| Useful-life changes and accelerated depreciation or retirements, with the operating-income effect | Accounting estimates paragraph | T6 depreciation protocol; `cloud.md` C-2 | Any change: re-read AWS margin and IOMA without it |
| Partner investments — carrying value, classification, gains or losses in non-operating income, and commercial arrangements with the investee | Fair value / investments notes; other income | AMZN3 partnership ledger | Marks large enough to distort pre-tax income; an investee that is also an AWS customer growing as a share of backlog |
| Segment note — operating expense detail by segment; property additions and D&A by segment (richer in the 10-K) | Segment information note | AMZN1, AMZN5; AMZN4 capex decomposition | Primary data for the AWS vs stores capex split, which the module forbids estimating |
| Inventory, payables and unearned revenue movements | Balance sheet; liquidity section | T6 working-capital bridge; core 3f-2 | Structural vs timing: a payables stretch or inventory build that MD&A explains differently from the call |
| Legal and tax contingencies — antitrust matters, tax disputes, new accruals or loss ranges | Commitments and contingencies note; income taxes note | T7 antitrust scenarios; core 3j | A new matter, a status change, or a loss range appearing |
| Debt — new issuance, commercial paper, credit facilities | Debt note; subsequent events | AMZN4 cash conversion; core 3g | Borrowing to fund the build while FCF is thin |
