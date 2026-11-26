# Foundation-Model Lab — Industry Module

A shared industry module for **independent foundation-model developers** ("model labs"): companies whose P&L is the model business itself — API and platform revenue, model-based products, and a research bill paid mostly in compute. Loaded when a company module references it. Currently referenced by: `zhipu.md` (Zhipu, 2513.HK) and `minimax.md` (MiniMax, 0100.HK), the two listed Chinese labs. Expected future references: Moonshot AI (Kimi), StepFun and other labs once they list; a listed lab with **no company module** loads this module alone.

It does **not** apply to platform companies that own a model inside a larger business (Alibaba, Tencent, Baidu, Alphabet, Microsoft); those run through their own modules, `cloud.md` and `ai-buildout.md`. A lab that builds and rents out compute at scale may load `ai-buildout.md` as well — the company module says so.

**Purpose.** A model lab's report has to answer three questions the standard template does not ask:

1. **Is usage turning into recognized revenue at a price that holds?** (ML-1, ML-2, ML-8)
2. **Does each new unit of revenue cost less to serve, and less to stay at the frontier?** (ML-3, ML-4, ML-6)
3. **Can the funding chain carry the gap until (2) closes?** (ML-5, ML-7)

It also produces an **industry-signals paragraph** (ML-11): what the print says about token demand, pricing, compute supply and chip mix — usable for Yi's AI Demand Tape and semiconductor work whatever the view on the stock.

**Mode.** Model labs run in **standard mode, not pre-revenue mode**. They can sit close to leg 1 of the `prerev.md` D-0 test (revenue a small fraction of cash costs) and they pass leg 2 (negative operating cash flow), but they fail leg 3: the product is in repeatable commercial deployment. State the mode test result in the Step 0 report so the routing is visible. All core sections run; the Appendix here adapts IOMA, ROIC, cash flow and valuation for a company whose losses are several times its revenue.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies. **This module owns the generic mechanics.** The company module owns its disclosed metrics and exact definitions, segment names, price actions, model names, counterparties, peers and seeds, and points here by ID. Every company section is written **inside** the ML-section it feeds — never as a second overlay.

Standing disciplines, stated once:

- **Anti-hardcoding.** Durable framings live here. Model versions, chips, price points, customers and benchmark scores rotate; capture them at runtime in management's own words.
- **Third-party labeling.** Usage rankings, benchmark leaderboards, app-intelligence data, press reports of run-rates, private-round valuations and leaked contract terms are usable only when labeled **[3P]**, never blended with reported figures.
- **Disclosure-drop discipline.** A metric that quietly stops being disclosed (a run-rate, a token multiple, a segment margin, a user count) is itself a signal. Keep the row and write "not refreshed — last given [period]: [value]".
- **Half-year cadence.** Hong Kong main-board issuers must report twice a year. Anything given between prints (a run-rate on a call, a pricing notice, a placement circular) is an **out-of-cycle disclosure**: dated, logged in the section that owns the topic, never mixed into the period's reported figures.

| Topic | Owner | Everyone else |
|---|---|---|
| Disclosure traps | **ML-0** | company module adds its own rows |
| Run-rate (ARR) definitions, log, conversion to recognized revenue | **ML-1** | no other section quotes a run-rate without its date and definition |
| Token volume, realized price, price-action ledger, volume × price × mix | **ML-2** | ML-3 cites price, never recomputes it |
| Gross margin by line, cost to serve, incremental gross margin, mix vs like-for-like | **ML-3** (core 3b renders the consolidated lines) | — |
| R&D, training vs inference compute, capitalization, frontier coverage | **ML-4** | — |
| Compute sources, chip mix, commitments, supply constraint, industry read on chips | **ML-5** | ML-11 summarizes |
| Model releases, capability standing, open vs closed, roadmap claims | **ML-6** | 3j does not repeat launches |
| Cash use, runway, financing ledger, proceeds use, convertible terms, dilution | **ML-7** (core 3f / 3g render the statements) | company Dilution Notes add specifics |
| Customer counts, concentration, retention, related parties | **ML-8** | — |
| Peer and outside-data intake, attribution ledger, peer spreads | **ML-9** | every section cites ML-9 verdicts |
| Regulation, export controls, IP and content litigation | **ML-10** | — |
| Scoreboard rows, industry-signals paragraph | **ML-11** — rows go to the company bottom line; no separate bottom line here | — |
| IOMA, ROIC, cash-flow, trend-chart and valuation conventions | **Appendix** | company module adds only its exceptions |

---

## ML-0. Disclosure Traps (check before quoting any number)

| Trap | What goes wrong | Rule |
|---|---|---|
| **Run-rate is not revenue** | "ARR" for a usage-billed API is one month (or one week) multiplied up. It has no contract behind it and can fall. | Never place a run-rate in a revenue table or growth rate. It lives in ML-1 with its date, basis and currency. |
| **Token growth is not revenue growth** | Volume multiples ("40x since January") are quoted off tiny bases, often include free tiers, internal use and subscription-plan tokens, and say nothing about price. | Pair every volume claim with the recognized revenue of the same line and period (ML-2). |
| **Statutory loss is dominated by fair-value items** | Pre-IPO preferred shares and post-IPO convertibles are remeasured through profit or loss. A rising share price enlarges the loss; conversion at IPO removes it. Statutory loss can narrow while the business loses more. | Read **adjusted operating loss** and **adjusted net loss** (ML Appendix). Reconcile statutory to adjusted line by line once, in core 3b. |
| **Adjusted loss excludes share-based pay** | SBC is a real cost in a business that pays researchers in equity. | Show SBC as a % of revenue and of R&D beside every adjusted figure. |
| **Leased compute hides in financing cash flow** | Under IFRS 16 leased servers become right-of-use assets; the principal paid is a financing outflow. Operating cash flow looks better than the burn. | Use **total cash use** (ML-7), not operating cash flow. |
| **Compute can be prepaid or capitalized** | Prepayments to cloud and chip vendors sit in the balance sheet; capitalized development costs skip the R&D line. | Check prepayments, intangible additions and capitalized development costs each print (ML-4, core 3f). |
| **"Users" are cumulative, registered or platform-wide** | A cumulative user count never falls. | Record the definition; prefer monthly actives and paying users. A cumulative figure is context, not a KPI. |
| **Segment margins may not tie** | Segment gross margins quoted in the announcement, on the call or in the press may exclude unallocated costs. | Rebuild gross profit by line (revenue × margin) and tie to the consolidated figure; state the gap. |
| **First half vs second half are not alike** | Project and government revenue is second-half weighted; a new model in June lifts the second half. | Compare a half with the same half a year earlier, and show the sequential half separately, labeled. |
| **Related parties on both sides** | Shareholders can be cloud suppliers, customers and distributors at once. | ML-8 lists each related party's role; a revenue line that depends on a shareholder is flagged. |

---

## ML-1. Run-Rate Bridge — from "ARR" to Recognized Revenue

**Run-rate log (owned here).** One row per disclosure, never overwritten:

| Date given | As of | Value and currency | Basis (monthly × 12, weekly × 52, contracted) | Scope (whole company, cloud only, by channel) | Source | Mix given (enterprise vs consumer) |
|---|---|---|---|---|---|---|

**Conversion test.** When a later period's revenue is reported, test each earlier run-rate:

- **Implied revenue** = the run-rate ÷ 12 × months in the period (for a run-rate given mid-period, apply it only to the months after its as-of date and add reported revenue for the months before, if known).
- **Conversion ratio** = recognized revenue for those months ÷ implied revenue. Around 1.0 or higher means the run-rate was a floor; well below 1.0 means it was a peak month, a promotional spike, or a different definition.
- **Definition drift.** If the basis or scope changed between two disclosures, say so and do not compute growth across them.

**Reads.**
- A run-rate several times the last half's annualized revenue is a claim about the *next* half. Say what the next half's revenue must be for the claim to hold, and carry that number forward as the test.
- If management stops giving a run-rate after giving one, apply the disclosure-drop rule.
- Enterprise vs consumer share of the run-rate, when given, is compared with the same split in recognized revenue.

---

## ML-2. Usage × Price — Token Economics

**Table (per revenue line that is usage-billed):**

| Line | Revenue | YoY | HoH | Token / call volume change (as disclosed) | Realized price change (derived or disclosed) | Subscription vs pay-as-you-go split | Driver — announcement | Driver — call |
|---|---|---|---|---|---|---|---|---|

**Decomposition.** Revenue growth ≈ volume growth × realized price change × mix. Companies rarely give all three. Use what is disclosed and solve for the missing term, labeled derived:

- If volume and revenue are given → implied realized price per token = revenue growth ÷ volume growth. A volume multiple far above the revenue multiple means realized price per token fell, whatever the list price did.
- If an "average price" change is given, record **which average**: list price, blended realized price, price per million output tokens, or price on a named model. A list-price increase with a falling realized price is mix (cheaper models, cached tokens, plan allowances).

**Price-action ledger (owned here).** Date · model or plan · direction and size · stated reason · what volume did in the following period · what the nearest competitors did within a month [3P]. Verdict per action: **STUCK** (volume kept growing and the gap to competitors did not close through later cuts) · **PARTLY** (held on the flagship, discounted elsewhere) · **REVERSED**.

**Reads.**
- **Value density:** revenue per token rising means customers are moving to stronger models or longer tasks; falling means commodity volume.
- **Subscription plans** (coding plans, token bundles) convert usage into recurring revenue but can be loss-leading when heavy users exceed the allowance cost. Ask for plan revenue, subscribers and whether usage is capped.
- **Capacity-capped growth:** if management says demand exceeded supply, revenue is a supply number. Cross-check with ML-5 and with any waitlists, paused sign-ups or rate limits.

---

## ML-3. Gross Margin and Cost to Serve

Core 3b renders consolidated gross profit and margin. This section adds the by-line view and the decomposition.

**Table:** each revenue line → revenue · gross profit · gross margin · YoY Δ pts · HoH Δ pts · share of revenue. Then the tie-out to consolidated gross profit (ML-0).

**Three-way decomposition of the consolidated margin change (owned here):**

1. **Mix** — the change that comes only from lines growing at different rates, holding each line's margin at the prior period.
2. **Like-for-like** — each line's own margin change at current mix.
3. **One-offs** — quantified items in cost of revenue (free-tier promotions, launch subsidies, impairment of prepaid compute), if disclosed.

State the three in points; they sum to the reported change.

**Cost to serve.** Cost of revenue for a usage-billed line is mostly inference compute. Track cost of revenue ÷ token volume where both exist, and management's efficiency claims (throughput per unit of compute, cost per token on a new model version) as **claims with a date and a target**, tested against the next period's line margin.

**Incremental gross margin** = Δgross profit ÷ Δrevenue, YoY. Shown in the Appendix IOMA block; interpreted here: incremental above average means the new revenue is better than the old; below means growth is being bought.

**Reads.**
- A falling consolidated margin with a rising margin in every line is pure mix — say so, and say when the mix effect ends (when the low-margin line approaches its steady share).
- A usage line whose margin falls while price rises means cost to serve rose faster: larger models, longer contexts, or scarce compute bought at spot rates.
- Margin "turned positive" off a negative base is a start, not a level. Compare with the level global and domestic API businesses report or are estimated at [3P].

---

## ML-4. R&D, Training Compute and the Frontier Bill

**Table:** R&D expense · of which compute and cloud service fees · of which staff costs · of which SBC · R&D ÷ revenue · gross profit ÷ R&D ("frontier coverage") · capitalized development costs · R&D headcount (if disclosed). YoY for each.

**Reads.**
- **Training vs inference.** Training compute sits in R&D; inference for customers sits in cost of revenue; inference for free consumer use may sit in either or in selling expenses. Record where the company puts each, and flag any reclassification.
- **Frontier coverage** is the cleanest single ratio for a lab: how much of the research bill customers' gross profit pays for. Track its direction, not its level.
- **R&D intensity falling because revenue grew** is not discipline. Compare absolute R&D growth with the growth of the leading private and platform competitors' stated compute budgets [3P] — a lab that grows R&D much slower than the field is saving money by falling behind (ML-6 will show it later).
- **Compute price vs quantity.** If compute fees grow slower than disclosed compute capacity, unit cost fell (domestic chips, owned clusters, better utilization). If faster, the lab is paying up.

---

## ML-5. Compute Supply, Chip Mix and Commitments

**Table:**

| Item | This period | Prior | Source |
|---|---|---|---|
| Compute sources — owned clusters / leased / purchased cloud services (share or description) | | | |
| Chip mix — domestic accelerators vs imported; split for training and for inference | | | |
| Scale statements (cards, megawatts, tokens per day capacity) | | | |
| Property, plant and equipment additions; right-of-use additions | | | core 3f / 3g |
| Lease liabilities; purchase and capital commitments (notes) | | | |
| Prepayments to compute and chip suppliers | | | |
| Supplier concentration — top suppliers' share of purchases (annual report) | | | |
| Supply-constraint language — "demand exceeded capacity", rate limits, paused sign-ups | | | |

**Reads.**
- **Asset-light to asset-heavy.** A lab that starts buying or leasing dedicated clusters changes its cost structure: lower unit cost at high utilization, fixed cost at low. Note the direction and the financing (ML-7).
- **Domestic-chip migration.** Record which workloads moved (inference first, then training), on whose chips if named, and the cost and performance claims. This is the row most useful to Yi's China semiconductor work.
- **Commitments vs cash.** Sum lease liabilities and purchase commitments falling due within 24 months and compare with liquidity (ML-7).
- **Export controls.** Any statement on access to imported accelerators, entity-list status, or overseas compute used for overseas customers.

---

## ML-6. Model Cadence and Capability Standing

**Release ledger (owned here).** Date · model (text, coding, agent, video, speech, music) · open-weight or closed · stated advance · price at launch · third-party standing a month later [3P] · usage evidence (company and [3P]).

**Roadmap-claim ladder.** Each forward claim about a next-generation model or method is staged: **C1 stated ambition** → **C2 dated plan** → **C3 released** → **C4 independently measured** → **C5 visible in revenue or margin**. Credit only primary disclosure for C1–C3 and labeled third-party evidence for C4. A claim that stays at C1–C2 for three prints is marked stalled.

**Reads.**
- **Time since last frontier release** in each modality the company sells, against the nearest domestic and global competitors [3P].
- **Open-weight strategy:** open weights buy developer share and distribution on third-party platforms but let customers self-host. Check whether open-weight releases are followed by API volume or by third-party hosting of the same model.
- **Standing drives price.** A price increase (ML-2) is credible only while the model holds a place in its category; link each price action to the release that supported it.

---

## ML-7. Cash Use, Runway and the Funding Chain

Core 3f and 3g render the balance sheet and cash-flow statement. This section owns the burn definition, the runway and the financing ledger.

**Total cash use** (per half) = net cash used in operating activities + purchases of property, equipment and intangible assets + principal element of lease payments + net prepayments for compute classified in investing. Show each component.

**Liquidity** = cash and equivalents + term deposits + wealth-management and other liquid investments at fair value, less restricted cash. State what is counted.

**Runway.** Liquidity ÷ total cash use, at (a) the latest half's rate and (b) management's stated spending plan if one exists. Then the **debt wall**: convertible bonds and borrowings maturing inside the runway are deducted unless the conversion price is below the share price at the report date (state both prices). Report runway before and after the wall.

**Financing ledger (owned here).** One row per raise: date · instrument · shares or principal · price or conversion price · premium or discount to the prior close · gross and net proceeds · stated use of proceeds by bucket · % used at each later date · shares issued or issuable as a % of the enlarged share count.

**Reads.**
- **Raise cadence vs spend cadence.** A second raise before the first is spent is explained by management as locking in compute lead times; test it against commitments in ML-5. If commitments did not rise, the raise was opportunistic — neither good nor bad, but say which.
- **Price path of the raises.** Each placement price against the one before; a falling price with rising size is the market charging more for the same plan.
- **Convertible terms:** coupon (reports can conflict — take it from the announcement), maturity, conversion price, issuer call trigger, any adjustment carve-outs (a planned second listing, for example). Put the if-converted share count in core 3g's diluted bridge.
- **Second listing.** An A-share listing adds a funding source and a second price. Log stage (planned → filed → approved → listed) from primary filings only.
- **Burn multiple** (Appendix) links this section to growth.

---

## ML-8. Customer Quality and Concentration

**Table:** enterprise customers · developers or platform accounts · paying consumer users · top-five customers' share of revenue (annual report) · largest customer · revenue by geography · retention or net revenue retention (if disclosed) · contract liabilities and trade receivables with days outstanding · related-party revenue and purchases.

**Reads.**
- **Breadth vs depth.** Account counts growing far faster than revenue means long-tail developers; revenue concentrating in a few accounts means the line depends on customers who can switch models in a week.
- **Receivables.** Project and government revenue shows up as receivables and loss allowances; usage-billed API revenue is prepaid or billed monthly. A receivables build on the API line is a red flag.
- **Aggregator exposure.** Revenue through third-party routing platforms and cloud marketplaces is rented distribution; ask for the direct share.
- **Related parties.** For each shareholder that is also a supplier, customer or distributor: amounts both ways and whether terms are disclosed as arm's length.

---

## ML-9. Cross-Examination — Peers, Outside Data and Attribution Test

Applies the **claim-check skill's method** every print: turn each management explanation into a testable prediction, gather peer and outside evidence, size-check it, give a verdict. This section owns all peer data and verdicts. For a new "why did the company perform this way" question beyond the ledger, run claim-check in full.

**(a) Intake (extends core Step 0; never blocks the report):**

| Source | Role | Status |
|---|---|---|
| The other listed lab(s), same half | Closest read on pricing, margin and burn | Required — use the announcement in Yi's folder or fetch it from HKEXnews |
| Platform peers with a model API and cloud: Alibaba (Cloud Intelligence), Baidu (AI Cloud), Tencent | Whether demand and pricing moves are market-wide | Required when a market-wide claim is made |
| Private labs — Moonshot, DeepSeek, StepFun; ByteDance (Doubao / Volcano Engine) | Pricing actions, releases, reported run-rates | Optional [3P] |
| Global labs' price lists and release dates | Whether a price move followed the global direction | Optional [3P] |
| Third-party usage and capability data — model-routing platforms' token share, independent benchmark indices, app-intelligence estimates | Tests usage and standing claims | Required when the claim is about share or standing [3P] |
| Chip and compute suppliers' prints and commentary | Tests supply-constraint and cost claims | Optional |

Label any peer cell from a different period "stale — [period]".

**(b) Crosswalk first.** Reporting currency, segment definitions (cloud vs on-premise; enterprise vs consumer), what sits in cost of revenue vs R&D, and adjusted-loss definitions differ between labs. **Compare growth rates and point changes, not levels,** except for gross margin by comparable line.

**(c) Attribution ledger (owned here).** One row per driver management cites: claim · credit or blame · if true, we should see… · outside evidence · peer evidence · size check · verdict.

**Standing industry claims to carry each print** (the company module adds its own):
1. **"Price increases held because of model capability"** (credit) → volume kept rising after the increase; competitors did not undercut and take share [3P]; realized price rose, not only list price.
2. **"The margin fell because of mix, not economics"** (blame on mix) → ML-3 decomposition shows like-for-like margin flat or up.
3. **"Growth was limited by compute, not demand"** (blame) → visible rationing; peers and suppliers describing the same shortage; commitments rising in ML-5.
4. **"Inference cost is falling fast"** (credit) → line gross margin rising at stable price, or price cut with stable margin.
5. **"Losses widened because of investment in the next model"** (blame on timing) → R&D compute up, with a dated release on the ML-6 ladder.

**Verdict scale — blame claims:** **MARKET** (a peer or outside data shows the same driver, same period, comparable size) · **ABSORBABLE → EXECUTION GAP** (peers faced it and held results) · **COMPANY-SPECIFIC** · **UNVERIFIABLE** (carry as untested; never default to "external"). **Credit claims:** **CORROBORATED** · **PARTLY** · **NOT CORROBORATED**. **Recurring-excuse rule:** the same external driver cited three consecutive prints without corroboration becomes COMPANY-SPECIFIC.

**(d) Peer spread table — minimum rows** (same half; growth and change only):

| Spread (company − listed peer) | This half | Prior half |
|---|---|---|
| Usage-billed (API / platform) revenue growth YoY (pts) | | |
| Usage-billed line gross margin Δ (pts YoY) | | |
| R&D growth YoY (pts) | | |
| Adjusted operating loss ÷ revenue Δ (pts YoY) | | |
| Total cash use growth YoY (pts) | | |

A spread that improves because the peer deteriorated is not improvement — say so.

---

## ML-10. Regulatory, Geopolitical and Legal Watch

- **China:** generative-AI service and algorithm filings, content and data rules, regulator inquiries into a lab or its peers, state procurement preferences, compute subsidies and vouchers (record subsidies as other income, not revenue).
- **Export controls and sanctions:** entity-list or similar designations, chip access, restrictions on overseas investors or customers, rules on model exports and distillation.
- **Overseas markets:** app-store, privacy and child-safety actions on consumer apps; data-localization; market access for a Chinese-developed model.
- **IP and content litigation:** copyright suits over training data or generated output, with stage and exposure if disclosed.
- **Listing rules:** weighted-voting-rights conditions, specialist-technology (Chapter 18C) commercialization milestones if the company listed under that chapter, lock-up expiries.

Only items with a **direct read-through** to revenue, cost, compute access or funding get more than a line.

---

## ML-11. Scoreboard Rows and Industry-Signals Paragraph

**Rows for the company bottom line** (the company module's thesis tracker scores them; no separate bottom line here):

| Row | Evidence | Ref |
|---|---|---|
| Run-rate conversion | Conversion ratio on the last run-rate given | ML-1 |
| Price and volume | Realized price direction; price actions STUCK / PARTLY / REVERSED | ML-2 |
| Unit economics | Usage-line gross margin; like-for-like change | ML-3 |
| Frontier cost | Frontier coverage direction; R&D growth vs field | ML-4 |
| Standing | Time since last frontier release; third-party standing | ML-6 |
| Funding | Runway before and after the debt wall; raise price path | ML-7 |

**Industry-signals paragraph (always written, 4–6 sentences, labeled as industry read-through):** token demand direction and where it concentrates (coding, agents, video); API price direction in China and the reason; inference cost trend; compute tightness; domestic vs imported chip mix and which workloads moved; the size and cadence of lab financing as a forward indicator of compute orders. Separate what the company reported from what is third-party.

---

## Appendix: IOMA, ROIC, Cash-Flow, Trend-Chart and Valuation Conventions (owned here)

**IOMA (render in core 3c-1).**
- **Basis: "IOMA (adjusted operating loss basis)"** = Δadjusted operating result ÷ Δrevenue, year over year, same half. Model labs headline an adjusted **net** loss, not adjusted operating income, so build it: IFRS operating loss + share-based compensation + any other operating item the company removes in its own adjusted-loss reconciliation. Fair-value changes on financial instruments, finance income and cost, and tax are below the line and excluded. If the income statement has no operating-loss subtotal, derive it (gross profit − selling − administrative − R&D ± other operating income and gains) and label it derived.
- **Reading scale for a loss-maker** (replaces the core thresholds): compare IOMA with the **average** adjusted operating margin of the period. **IOMA > 0** → the absolute loss shrank. **Average margin < IOMA < 0** → the loss grew, but more slowly than revenue: converging. **IOMA < average margin** → each new unit of revenue lost more than the old ones: diverging.
- **Companion rows, always shown:** incremental gross margin (Δgross profit ÷ Δrevenue); incremental R&D intensity (ΔR&D ÷ Δrevenue); **IOMA (adjusted net loss basis)** on the company's own headline measure.
- **n/m guard:** if Δrevenue is under 5% of revenue, mark IOMA n/m.
- **Forward IOMA:** labs rarely guide. Write "n/a — not guided". Never compute a forward IOMA from a run-rate.

**ROIC (core 3c-2).** Operating loss → per the core rule, report the figure and mark the interpretation n/m. Add three memo rows in its place: **frontier coverage** (gross profit ÷ R&D, ML-4); **burn multiple, recognized basis** = total cash use in the half ÷ [2 × (revenue this half − revenue of the half before)] — cash spent per unit of annualized revenue added; lower is better, n/m if revenue fell; and **burn multiple, run-rate basis** only when two run-rates on the same definition bracket the period, labeled as run-rate.

**Cash flow (instruction for core 3g).** Do not present a conventional FCF as the headline. Lead with total cash use (ML-7) and its components; render the statement lines below it.

**Trend charts (core Step 2b).** Half-year periods (H-2 to H0; a second-half figure is the full year less the first half, labeled derived). The standard grid applies: revenue, gross profit, each operating cost line, operating loss on the IOMA basis with a second chart for IFRS operating loss. Additions for every lab: one chart per revenue line (role `revenue`), and **adjusted net loss** (role `profit`, margin on revenue). A module KPI grid (separate `_Trend_Data.json`, rendered in ML-3) once three periods exist: gross margin by line (`fmt: pct`), R&D ÷ revenue (`fmt: ratio`), compute fees as a % of R&D (`fmt: pct`). No guided columns unless the company guides.

**Valuation hook (for the universal valuation module).** Earnings multiples do not apply. Use: EV ÷ annualized recognized revenue (latest half × 2) and ÷ trailing-twelve-month revenue; EV ÷ annualized gross profit; market cap ÷ the latest disclosed run-rate, **labeled as run-rate with its date**; net cash per share and as a % of market cap; market cap ÷ cumulative capital raised. Convert the reporting currency to the trading currency at the period-end rate and name the rate. Cross-read against the other listed lab on the same ratios, and against private-round marks for unlisted labs [3P]. Note any second listing's price gap once it exists. No verdict is rendered here.
