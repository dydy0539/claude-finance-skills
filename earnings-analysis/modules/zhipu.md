# Zhipu (2513.HK) — Company-Specific Module

Read this module when analyzing results from Zhipu (智谱; listed entity Knowledge Atlas Technology; international brand Z.ai; model family GLM), together with **`modules/model-lab.md`** (ML-0 to ML-11), which owns the generic model-lab mechanics, the loss-maker conventions for IOMA and ROIC, the burn definition and the valuation hook. This module carries only Zhipu's definitions, segment names, price actions, counterparties, claims, peers and seeds, each mapped to the ML-section it feeds. Every ZP-section is written **inside** its ML-section — never as a second overlay.

**Mode: standard, not pre-revenue** (per `model-lab.md`). **Cadence: half-yearly** (interim to June 30, annual to December 31). The report compares a half with the same half a year earlier.

**Thesis pillars** (proposed by Claude on installation — Yi to prune or replace):

- **A. The cloud API business is a real revenue engine.** Run-rates convert into recognized revenue, growth comes from volume and price together, and the customer base broadens beyond a few heavy callers (ZP1, ZP2).
- **B. Price power turns into unit economics.** API price increases hold, the API gross margin keeps rising, and cheaper inference on domestic chips shows up in cost to serve (ZP2, ZP3).
- **C. The frontier position is kept at a falling relative cost.** GLM releases keep their standing in coding and agents, next-generation claims move up the claim ladder, and gross profit covers a rising share of R&D (ZP4, ZP5).
- **D. The funding chain holds without punishing dilution.** Proceeds are spent at the stated pace on compute that shows up in capacity, the convertible is manageable, and the planned A-share listing progresses (ZP7).

Localized deployment (ZP6) is tracked as a shrinking legacy line, not a pillar.

---

## Section Ownership Map — read first

| Topic | Owner | Everyone else |
|---|---|---|
| Documents, segment names, adjusted-loss definition, currency, calendar | **Definitions table** | cite, never restate |
| Zhipu-specific disclosure traps | **ZP0** (adds rows to ML-0) | — |
| Cloud revenue, plan vs usage split, run-rate log and conversion | **ZP1** (inside ML-1; rows for core 3d) | — |
| Token volume, realized price, price-action ledger, customer breadth | **ZP2** (inside ML-2 / ML-8) | ZP3 cites price |
| Gross margin by line, tie-out, cost to serve, domestic-chip inference claim | **ZP3** (inside ML-3) | — |
| R&D, compute fees, compute sources and chip mix, commitments | **ZP4** (inside ML-4 / ML-5) | ML-11 industry paragraph draws on it |
| GLM release ledger, standing, open-weight strategy, next-generation claims | **ZP5** (inside ML-6) | 3j does not repeat launches |
| Localized deployment: revenue, margin, seasonality, receivables | **ZP6** | — |
| Cash use, runway, financing ledger, proceeds use, convertible, A-share listing | **ZP7** (inside ML-7; core 3f / 3g render statements) | Dilution Notes add share math |
| Overseas business, sanctions, regulation | **ZP8** (inside ML-10) | — |
| Peer intake, attribution ledger, MiniMax spread | **ZP9** (inside ML-9) | every section cites ZP9 verdicts |
| Catch-all | **core 3j**, with ZP10's prompts folded in | — |
| Bottom line | **ZP11 replaces core Step 4** | — |
| Last-print numbers and dated events | **Reference Anchors** | never re-quoted inside sections |

---

## Reference Anchors — seeded Nov 20, 2026 from H1 2026 (six months to Jun 30, 2026; announced Aug 31, 2026) — RE-VERIFY every figure on the first full run

Source tags: **[Press]** Chinese and English press coverage of the interim results announcement — not yet checked against the HKEXnews document; **[Call-3P]** results-call content via press; **[Ann-3P]** an exchange announcement read through press coverage; **[Bg]** background from general knowledge, unverified; **(derived)** computed here. RMB millions unless stated.

**Seeding caveat.** No primary document was opened when this block was written. Treat every figure as provisional until the first "run earnings" pass reconciles it to the interim results announcement and interim report.

**Half-year arc:**

| | H1-25 | FY25 | H1-26 | YoY |
|---|---|---|---|---|
| Revenue | ≈191 (derived) | 724 (+131.9%) | 954 | +399.7% |
| Open platform and API (cloud) | ≈29 (derived) | ≈190 (26.3% of revenue) | 825 (86.5%) | +2,735.7% |
| Localized deployment | ≈162 (derived) | ≈534 (73.7%; +102.3%) | 129 (13.5%) | −20.5% |
| Gross profit | ≈96 (derived) | — | 252 | +163.7% |
| Gross margin | 50.0% | ≈41% | 26.4% | −23.6 pts |
| — cloud API | −0.4% | 18.9% | 24.6% | +25.0 pts |
| — localized deployment | — | 48.8% | 59.1% | |
| R&D | ≈1,595 (derived) | — | 2,131 | +33.6% |
| Net loss (IFRS) | ≈2,357 (derived) | ≈2,470 [Press; verify] | 2,072 | narrowed 12.1% |
| Adjusted net loss | ≈1,752 (derived) | — | 1,964 | widened 12.1% |

- **Tie-out warning:** 825 × 24.6% + 129 × 59.1% ≈ 279, against reported gross profit of 252. The segment margins as quoted do not tie; find the unallocated cost or the correct margin basis on the first run (ML-0).
- **Derived ratios (H1-26):** R&D ÷ revenue 2.23x (H1-25 ≈8.4x); gross profit ÷ R&D ≈11.8%; incremental gross margin ≈20.5%; IOMA (adjusted net loss basis) ≈ −28% against an average adjusted net margin of ≈ −206% — converging on the ML Appendix scale. The operating-loss basis has not been built yet.
- **Compute:** compute service fees ≈1,100, quoted as 71.8% of R&D [Press]. One report attaches the 71.8% to H1-25 and says only that the H1-26 share "stayed high" — resolve which period it belongs to. Does not tie exactly either way (1,100 ÷ 2,131 ≈ 52%).
- **A second product cut appeared in one report:** "enterprise general-purpose LLM" revenue 67 (7% of revenue; 148, 77.3%, a year earlier) [Press]. Unexplained — check whether the announcement gives a by-product split alongside the cloud / localized split.
- **Adjusted net loss** excludes share-based compensation and fair-value changes on financial instruments [Press].

**Usage, price and run-rate** [Call-3P unless tagged]:
- Average API price +101% (basis unstated). MaaS token calls up more than 40x since the start of the year; Coding Plan calls up 23x; daily calls of the top ten customers by revenue up 98x; MaaS platform users above 7.4M at end-August.
- **Run-rate log seeds:** MaaS ARR ≈RMB 1.7B, given at the FY25 results briefing for Q1-26 · ARR ≈US$1.6B as of end-August 2026, annualized from monthly revenue. H1-26 cloud revenue annualized is ≈RMB 1.65B (derived), so the August figure implies a several-fold step in the second half — this is the ML-1 test for the FY26 print. Note the currency change between the two disclosures.
- **Price actions:** an increase of about 30% reported for February 2026 [Bg; verify] · API prices raised by at least 30% on June 17, 2026, the day GLM-5.2 was open-sourced · Q1-26 API prices +83% and call volume +400% YoY, per management at the FY25 briefing [Press].

**Compute and models** [Call-3P / Press]:
- Compute comes from owned clusters, leasing and purchased services. Inference running on domestic chips at a scale described as 100,000 cards, with a proprietary inference engine. Management frames capacity as "effective compute" rather than card count.
- GLM-5 (early 2026; reported as trained on domestic chips [Bg]); GLM-5.2 open-sourced Jun 17, 2026; GLM-5.3 referenced in third-party lists; next generation GLM-6.0 aimed at self-evolution, named "Fully Self Training" in the September placement announcement. Product narrative: coding → agent → co-work; GLM Coding Plan subscriptions.

**Financing ledger seeds** [Ann-3P]:

| Date | Instrument | Terms | Proceeds |
|---|---|---|---|
| Jan 8, 2026 | IPO, H shares | HK$116.20 | ≈HK$4.35B |
| Jul 9, 2026 | Placement, 19.78M new H shares (the day after a lock-up expiry covering 25.68M shares, 5.76%) | HK$1,588 | net ≈HK$31.4B; 34.92% used by end-August |
| Sep 12–13, 2026 | Placement, 21.965M new H shares (≈4.50% of the enlarged count) | HK$714, a 9.96% discount to HK$793 | gross ≈HK$15.68B |
| Sep 12–13, 2026 | Zero-coupon convertible bonds, RMB 20.14B, US-dollar settled, due 2027 | conversion HK$892.50 (+12.55%); ≈26.4M shares, ≈5.36% | net ≈US$3.01B (≈HK$23.6B) |

- September use of proceeds: 60% next-generation GLM, Fully Self Training and compute; 15% expansion, strategic investment and M&A; 25% capital structure and working capital. Cumulative net raised since listing ≈HK$75.5B.
- The convertible's terms refer to an expected listing on the Shanghai STAR Market (no conversion-price adjustment for it).
- Hang Seng TECH Index and Stock Connect inclusion Jun 8, 2026. Share price: intraday high HK$2,980 on Jun 22, 2026; HK$819 on Sep 10, 2026 [Press].

**Other** [Bg; verify]: added to the U.S. Entity List in January 2025. Listed as an H-share company incorporated in the PRC. Shareholders reported to include Meituan, Tencent, Ant Group, Alibaba and state-backed funds. One report names Tang Jie as speaking for management on the results call; confirm titles from the announcement.

**Not found on seeding (log each as a disclosure gap until located):** cash and liquidity at Jun 30, 2026; operating cash flow and capex; SBC amount; selling and administrative expenses; top-customer concentration; overseas revenue share; enterprise customer count; Coding Plan subscribers or revenue; any guidance.

---

## Zhipu Context

Zhipu is a Tsinghua-rooted model developer that listed in Hong Kong in January 2026. It sells its GLM models two ways: through a cloud open platform (API calls, token bundles and coding-plan subscriptions, billed by usage) and through localized deployment (models installed in a customer's own environment, mostly for government and large enterprises, billed by project). In the first half of 2026 the mix inverted: cloud went from a small minority to most of revenue, which lifted growth and cut the consolidated gross margin. The company spends more than twice its revenue on R&D, most of it compute, and has funded that with three equity-linked raises in nine months.

**What the market watches:** cloud API revenue and the run-rate behind it; API gross margin; price actions against a market that mostly cuts prices; R&D and compute spend; the size and price of each raise.

---

## Zhipu Reporting Structure — Definitions

| Item | Rule |
|---|---|
| **Must-have documents (extends core Step 0a)** | The **interim or annual results announcement** from HKEXnews (stock code 02513) — it carries the financial statements and management discussion. The later **interim / annual report** adds notes (SBC, commitments, receivables aging; top customers and suppliers in the annual report only): use it if published. The company IR site is the first stop; HKEXnews is the fallback and the authority. |
| **Transcript** | The results call is held in Mandarin, possibly with interpretation. Try the IR-site webcast replay or official transcript, then MarketScreener. A verbatim Chinese transcript satisfies the requirement; quote management in English and mark it "(translated)". If no verbatim transcript in either language can be obtained, the core stop rule applies — tell Yi. Press call recaps never satisfy it. |
| **Out-of-cycle primary documents** | Placement, convertible-bond, use-of-proceeds, price-notice and A-share listing announcements. Read them before each print; they update the ZP7 ledger and the ZP2 price ledger. |
| **Currency** | Reports in RMB under IFRS; shares trade in HK$; the convertible is RMB-denominated and US-dollar settled; one run-rate was given in US dollars. State the rate used for every conversion. |
| **Segments** | Two revenue lines by delivery: **open platform and API (cloud deployment)** and **localized deployment**. Use the announcement's exact names. If a by-product split is also given, show it once in core 3d and say how it maps. |
| **Adjusted net loss** | Company's non-IFRS measure. Record its reconciling items each print; build the adjusted **operating** loss per the ML Appendix. |
| **Periods** | H1 = six months to Jun 30; H2 = full year less H1 (derived). No quarterly reporting. |
| **Guidance** | None found on seeding. Core 3e records qualitative outlook statements and writes "n/a — not guided" for the tables. |

---

## ZP0. Zhipu-Specific Disclosure Traps (adds to ML-0)

| Trap | Rule |
|---|---|
| **The mix inversion breaks every consolidated comparison** | Revenue growth, gross margin and receivables are each a blend of a line that grew many-fold and a line that shrank. Never quote a consolidated change without the two lines beside it. |
| **"Average API price +101%"** | Establish whether it is a list price, a realized blended price or a flagship-model price before using it in ZP2. |
| **Run-rate currency and scope changed** | The Q1-26 figure was in RMB and described as MaaS; the August figure was in US dollars. Do not compute growth between them without converting and confirming scope. |
| **Localized deployment is second-half weighted** | A weak first half does not prove decline; compare H1 with H1 and check the full-year figure when it prints. |
| **Statutory loss narrowed while adjusted loss widened** | Both moved by about the same percentage in H1-26 in opposite directions. The gap is fair-value changes and SBC; reconcile once in core 3b. |
| **A convertible now sits on the balance sheet** | Its fair-value or amortized-cost accounting will enter the income statement from H2-26. Identify the line and exclude it from adjusted figures. |

---

## ZP1. Cloud Revenue and the Run-Rate Bridge (inside ML-1; rows for core 3d)

- **Rows supplied to core 3d (no second table):** open platform and API; localized deployment; each with revenue, YoY, HoH (H2 derived), share of revenue, driver — announcement, driver — call.
- **Inside cloud:** pay-as-you-go API vs subscription plans (GLM Coding Plan and any successor) vs other platform services, if split. Ask for plan subscribers, plan revenue and whether heavy users are capped.
- **Run-rate log and conversion test:** per ML-1, starting from the two seeds in the anchors. At each print, state the cloud revenue the next half needs for the latest run-rate to have been a floor.
- **Read:** how much of the half's cloud growth came in its final months (a late-period ramp flatters the run-rate and understates the half) — use any monthly or quarterly colour from the call.

---

## ZP2. Token Volume, Price and Customer Breadth (inside ML-2 and ML-8)

- **Volume × price:** run the ML-2 decomposition on the cloud line. With volume multiples in the tens and revenue growth far lower, realized price per token fell even as list prices rose — quantify it and attribute it (cheaper models in the mix, plan allowances, cached tokens, free tiers).
- **Price-action ledger:** carry every Zhipu price notice with its date, the model release that accompanied it (ZP5), and what Alibaba, ByteDance, DeepSeek, Moonshot and MiniMax did within a month [3P]. Verdict per ML-2.
- **Breadth:** MaaS platform users, enterprise customers, the top-ten customers' share of cloud revenue and of calls. A top-ten cohort growing far faster than the platform means concentration is rising — say so and ask who they are (coding-tool vendors, agent platforms, aggregators).
- **Aggregators and marketplaces:** share of calls arriving through third-party routing platforms and cloud marketplaces vs direct.
- **Overseas:** Z.ai-branded international API and plan revenue, if split (also ZP8).

---

## ZP3. Gross Margin by Line and Cost to Serve (inside ML-3)

- **By-line table and tie-out** per ML-3; resolve the anchors' tie-out gap first.
- **Three-way decomposition** of the consolidated margin change: mix (cloud replacing localized deployment) vs like-for-like vs one-offs. The mix effect fades as cloud approaches its steady share; estimate the consolidated margin at 95% cloud from the current line margins.
- **Cloud API margin path:** level, change, and the two forces behind it — realized price (ZP2) and inference cost.
- **Domestic-chip inference claim (standing claim, tested in ZP9):** management credits low-cost inference on domestic accelerators with a proprietary engine. Evidence wanted: cost of revenue growing slower than token volume; cloud margin rising in a half without a price increase; any per-token cost figure.
- **Localized deployment margin** is ZP6's.

---

## ZP4. R&D, Compute Sources and Chip Mix (inside ML-4 and ML-5)

- **R&D table** per ML-4. Settle the compute-fee share and its period (anchors). Split compute fees into training and inference-for-research if disclosed.
- **Compute sources:** owned clusters vs leased vs purchased services, with PP&E and right-of-use additions, lease liabilities, prepayments and purchase commitments from the notes. The September announcement tied the raise to compute lead times — check that commitments rose.
- **Chip mix:** which workloads run on domestic accelerators (inference stated; training status to be confirmed), suppliers if named, and any statement on imported chips given the entity-list status.
- **"Effective compute" claim:** management argues stable, schedulable capacity matters more than card count. Treat as a claim: it predicts faster release cadence (ZP5) and more billable tokens per unit of compute (ZP3).
- **Use of proceeds vs spend:** the 60% compute-and-model bucket of each raise against actual R&D compute and capex since (ledger in ZP7).

---

## ZP5. GLM Roadmap and Standing (inside ML-6)

- **Release ledger** per ML-6 for the GLM family: flagship text and coding models, lighter variants, multimodal and video models, agent products, and each open-weight release.
- **Standing:** coding and agentic benchmarks and usage share on model-routing platforms [3P], against Moonshot, DeepSeek, Alibaba, MiniMax and the global leaders. Record time since the last release that led its category.
- **Open-weight strategy:** whether open-sourcing a flagship (as on Jun 17, 2026, alongside a price increase) is followed by API volume or by third-party hosting of the same weights at lower prices.
- **Next-generation claims on the ML-6 ladder:** GLM-6.0 and "Fully Self Training" (data generated by the model, environments built by the model, infrastructure optimized by the model, per the September announcement). Stage each element C1–C5; management has also answered a "post-training only" criticism — record what pre-training evidence is offered.
- **Product layer:** Coding Plan, agent and co-work products — adoption and whether they pull API volume or cannibalize it.

---

## ZP6. Localized Deployment — Managed Decline or Lost Ground?

| Metric | H0 | H-2 | YoY | Driver — announcement | Driver — call |
|---|---|---|---|---|---|
| Revenue | | | | | |
| Gross margin | | | | | |
| Share of revenue | | | | | |
| Trade receivables and loss allowance; days outstanding | | | | | |
| Contract assets / liabilities | | | | | |

- **Management's framing** is selectivity: fewer, better projects by industry. If true, expect margin up (it rose in H1-26 on the seeded figures), receivables days down and loss allowances stable. If instead government and enterprise budgets moved to competitors or to cloud contracts with others, expect peers' on-premise wins [3P] and tender data to show it. Verdict in ZP9.
- **Seasonality:** judge the line on the full year.
- **Collection:** this line holds most of the receivables. Any jump in allowances or aging is credit risk on state and enterprise customers.

---

## ZP7. Funding Chain, Proceeds and the A-Share Listing (inside ML-7)

- **Total cash use, liquidity and runway** per ML-7, before and after the debt wall. The convertible matures in 2027: state the conversion price against the share price at the report date and treat it as debt unless in the money.
- **Financing ledger:** extend the anchors' table each print; add % of each raise used, by bucket, from the use-of-proceeds updates.
- **Raise cadence test (ML-7):** the September raise came with about two-thirds of the July proceeds unused. Management's stated reason is compute lead time. Corroborate with commitments (ZP4).
- **Price path:** IPO → July → September placement prices, with size; the September placement priced at less than half of July's.
- **A-share listing:** stage (planned → filed → approved → listed) from primary filings; expected size and its effect on the share count and on the convertible.
- **Index and flow events:** inclusions, Stock Connect holdings, lock-up expiries — dates and sizes only.

---

## ZP8. Overseas Business, Sanctions and Regulation (inside ML-10)

- **Z.ai international business:** revenue, share of cloud, regions, and where overseas inference runs.
- **Entity-list status:** any change, and its practical effects — chip access, overseas cloud, overseas investors in placements (the September raise was reported as led by overseas institutions [Press]).
- **China:** filings, state procurement, compute subsidies (as other income), regulator inquiries into peers that could extend to Zhipu.
- **Model-export and distillation rules** in either direction.

---

## ZP9. Cross-Examination — Peers, Outside Data and Attribution Test (inside ML-9)

**Intake:** MiniMax's same-half announcement (required; `minimax.md`); Alibaba, Baidu and Tencent cloud and AI commentary for the overlapping quarters; Moonshot, DeepSeek, StepFun and ByteDance pricing and releases [3P]; routing-platform token share and independent benchmark indices [3P]; domestic accelerator suppliers' prints for the chip-mix claim.

**Zhipu-specific standing claims** (added to the five in ML-9):
1. **"The revenue mix shift is the inevitable result of a leap in model capability"** (credit) → cloud growth concentrated after flagship releases; standing in ZP5 improved over the same months; peers without a release did not see the same step.
2. **"Price increases held"** (credit) → ML-9 claim 1, with the ZP2 ledger.
3. **"Domestic-chip inference lowered cost to serve"** (credit) → ZP3 evidence; suppliers' shipment commentary consistent with the stated scale.
4. **"Localized deployment fell by choice"** (credit) → ZP6 evidence.
5. **"We raised again because compute must be contracted ahead"** (credit) → commitments rose (ZP4); peers describe the same lead times.
6. **"Top customers' usage grew ~100x"** (credit) → revenue from those customers grew in proportion, not just calls; they are not on promotional pricing.

**MiniMax spread:** the ML-9 table, plus cloud API gross margin (Zhipu) against MiniMax's enterprise-line margin where MiniMax discloses one, and R&D ÷ revenue.

---

## ZP10. Zhipu-Specific Prompts for the Core 3j Sweep

Fold into the single 3j list. Items with an owner above are not repeated.

- **Management and governance:** founder and executive roles and changes, key researcher departures or hires, board changes, state-shareholder involvement.
- **Strategic investments and M&A** funded from the 15% bucket; infrastructure acquisitions mentioned on the H1-26 call — what was bought, for how much.
- **Other income and subsidies:** government grants, compute vouchers, interest on the cash pile (now large enough to matter to net loss).
- **Tax and deferred tax;** any super-deduction on R&D.
- **Legal and conduct:** IP, data, or content matters.
- **Shareholder actions:** disposals by pre-IPO holders after lock-ups, pledges.
- **Subsequent events** between period-end and the report date — for Zhipu these have been larger than the period itself.
- **Anything new** that none of ZP1–ZP9 covers; if it recurs, propose a section.

If none surface, write "no Zhipu-specific overlay items this half."

---

## ZP11. Zhipu-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

**Scoring rubric:**

| Pillar | [+] | [~] | [-] |
|---|---|---|---|
| A. Cloud engine | Last run-rate converted at ≈1.0 or better; cloud revenue up strongly half on half; breadth widening | Growth strong but conversion well below 1.0, or carried by a handful of accounts | Cloud revenue flat or down half on half; run-rate no longer disclosed |
| B. Price and unit economics | Price actions STUCK; cloud margin up like-for-like; cost to serve falling | Margin up only on price, or price held on the flagship only | Cloud margin down; price increases reversed |
| C. Frontier at falling relative cost | A category-leading release within the half; next-generation claims moved up the ladder; frontier coverage rising | Releases on time but standing slipping, or coverage rising only because R&D growth lagged the field | No frontier release in two halves; claims stalled |
| D. Funding | Runway comfortably past the debt wall; proceeds used as stated; no raise at a lower price | Runway adequate but dependent on conversion or the A-share listing | A further discounted raise with prior proceeds unspent and no commitment build; listing delayed |

**Verdict table:** one row per pillar — verdict, one line of evidence, section reference — followed by modifier rows for localized deployment (ZP6), attribution (ZP9) and regulation (ZP8), and the ML-11 scoreboard rows.

**Composite rule:** all [+] → thesis intact and strengthening; one [~] → intact with a named watch item; two or more [~] → unproven, name what the next half must show; any [-] → challenged on that dimension, and the close is reframed around it.

**Close (2–3 sentences):** the composite outcome; the single number that most tests the thesis next half (normally: the cloud revenue the latest run-rate requires); and the ML-11 industry-signals paragraph follows the close.

---

## Zhipu Dilution & Share-Count Notes

- **Three sources:** new H shares from placements, shares issuable on the convertible, and employee equity. Core 3g's diluted bridge shows each; diluted equals basic in loss periods, so add an **if-converted, fully-diluted memo count**.
- **A-share issuance** would add a fourth; show pro forma once size is filed.
- **SBC** as a % of revenue and of R&D each half.
- **No buyback or dividend** is expected; either would be a regime change.
- **Verdict framing:** revenue and gross profit per fully-diluted share, half on half — growth has to outrun the share count.

---

## Appendix: Conventions, Chart Additions, Valuation Hook & Durable Franchises

- **IOMA, ROIC, cash flow, valuation:** per `model-lab.md` Appendix, with no Zhipu exception. Half-year periods.
- **Trend-chart additions (core Step 2b):** the two revenue lines and adjusted net loss per the ML Appendix; KPI grid of gross margin by line, R&D ÷ revenue and compute fees as a % of R&D once three halves are in hand. History comes from the prospectus track record (2022–H1 2025) and the FY25 annual results announcement.
- **Valuation hook:** per the ML Appendix; compare with MiniMax on the same ratios, and note the A–H price gap once the A shares list.
- **Named durable franchises (track explicitly every print):** GLM, the open platform (BigModel / MaaS), GLM Coding Plan, Z.ai, the Zhipu Qingyan consumer assistant, AutoGLM agents. Model version numbers, plan tiers and benchmark names rotate — capture at runtime.

---

## Source-Attribution Discipline

Core Source Discipline applies. Numbers and management language come from the HKEXnews announcements, the interim / annual report and a verbatim transcript; the two driver columns are filled only from those, 5–10 words each, or "not disclosed". Press coverage — the source of today's anchors — is permitted only as labeled third-party context and must be replaced by primary figures on the first run. Peer and outside data appear only in ZP9 and ZP8, tagged with source and period.
