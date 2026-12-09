# Tesla (TSLA) — Company-Specific Module

Read this module when analyzing Tesla earnings. Tesla sells cars, grid batteries and services today, and asks to be valued on businesses that barely report revenue yet: unsupervised FSD, Robotaxi and Cybercab, Optimus, and its own AI silicon and fab. The module grades the two halves separately and then asks whether the first is paying for the second.

**No priorities were dictated for this module.** The pillars below were proposed by Claude from what the market tracks, Yi's standing Robotaxi tracker, and his semiconductor and AI-infrastructure work. They are **pending Yi's pruning review** (Dec 8, 2026).

**Organizing principles.**
- **Strip the one-time items before grading anything.** From Q3 2026 Tesla's margins carry IEEPA tariff refunds: cost reductions in both segments and refunds owed to Megapack customers booked against energy revenue. In Q3 2026 the net refund was more than half of operating income (Reference Anchors). Warranty true-ups have also moved margins in 2026. No margin, operating income or IOMA is graded until these are removed (rule in the Definitions table).
- **Core business and future bets are two P&Ls inside one.** The core is vehicles, energy and services. The bets are FSD as software, Robotaxi, Optimus, SI compute, AI silicon and Terafab. Their costs sit inside R&D, SG&A, stock compensation and capex, and their revenue is mostly not separately disclosed. TSLA7 holds the funding test: is the core's gross profit, ex one-time items, still funding the bets out of operating cash flow?
- **Dates are claims.** Tesla gives no volume or financial guidance beyond capex. Most forward statements are dated targets or aspirations, from the CEO, often on X. Each one is classified and logged with its slip history (TSLA9). The result is never benchmarked against an aspiration.
- **Management's explanations are hypotheses.** The battery constraint, regional mix, FSD-led demand and the capex "efficiency" claim are each tested in TSLA9 (claim-check method) before they explain anything.
- **One home for the Waymo comparison.** Yi's Robotaxi Rollout Tracker (weekly dashboard) owns the Tesla-vs-Waymo rollout read. TSLA4 cites its latest verdict and never rebuilds it.

---

## Tesla Document Set (extends core Step 0a)

| Document | Status | Why |
|---|---|---|
| **Quarterly Update** (8-K Ex. 99.1; ir.tesla.com) | **Must-have** — satisfies the press-release / shareholder-letter rule | Financial statements, five-quarter financial and operational summaries, outlook, non-GAAP reconciliation. The EDGAR copy (`exhibit99*.htm`, CIK 1318605) is text-extractable; the IR PDF is image-heavy |
| Earnings transcript | **Must-have** (core rule) | Capex guide changes, FSD, Robotaxi, Optimus and Terafab dates are mostly given only on the call. The call opens with retail (say.com) questions, then analysts |
| **Form 10-Q / 10-K** | **Required for TSLA1, TSLA2, TSLA3, TSLA8** — acquire with must-have effort (EDGAR; usually filed the same evening or next morning) | Tariff-refund split by segment, revenue by geography, FSD deferred revenue, warranty roll-forward, SpaceX related-party figures, CEO award probability assessments |
| Production & deliveries report (≈2nd day after quarter-end) | Optional | Superseded by the Update's operational summary |
| Robotaxi / Vehicle Safety Report pages on tesla.com | Optional — company publication, out-of-cycle; tag **[Co. site]** | Autonomous and unsupervised miles by city, incident counts |
| Peer documents | Requested by TSLA9a | Absent → "stale — [period]" labels, never the stop rule |

If the 10-Q is not filed at print time, mark the refund split in TSLA1 / TSLA2, the deferred-revenue roll-forward in TSLA3 and the related-party rows in TSLA8 **"pending 10-Q"**, and offer a refresh. The core stop rule is unchanged.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per TSLA4").

| Topic | Owner | Everyone else |
|---|---|---|
| Segments, tariff-refund rule, warranty rule, non-GAAP definitions, FSD subscription definition, own-fleet accounting, guidance regime, document set | **Definitions table** | cite the rule, never restate it |
| Vehicle volume, price, mix, region, per-unit economics, regulatory credits, backlog and constraint read | **TSLA1** (renders in the core 3d slot with TSLA2) | TSLA9 tests the claims |
| Energy deployments, ex-refund margin, backlog, capacity ladder, SpaceX share | **TSLA2** | TSLA8 owns the related-party terms |
| FSD monetization: subscriptions, attach, deferred revenue, approvals, version ladder | **TSLA3** | TSLA4 uses the version ladder for unsupervised timing |
| Robotaxi markets, fleet, miles, Cybercab ladder, revenue-timing claim | **TSLA4** | the Robotaxi Rollout Tracker owns the Waymo comparison |
| Optimus stage ladder | **TSLA5** | — |
| SI compute, AI silicon, Terafab ladder, semiconductor cross-reads | **TSLA6** | TSLA7 carries their capex |
| Operating-income bridge, opex decomposition, capex by bucket, FCF quality, funding test | **TSLA7** (extra rows in core 3b / 3g) | TSLA12 scores it |
| SpaceX relationship, merger committee, related-party ledger, CEO award milestone scoreboard | **TSLA8** | `spcx.md` SX8 holds the SpaceX side; the proxy pass (F-9) owns pay structure |
| Claim classification, timeline slip log, peer intake, claim ledger | **TSLA9** | every section cites TSLA9 verdicts; none re-argues them |
| Capex guide path, outlook wording, implied remaining-quarter math | **TSLA10** (annotates core 3e) | — |
| Catch-all / bottom line | **core 3j** with TSLA11's prompts / **TSLA12 replaces core Step 4** | — |
| IOMA, ROIC and Burry conventions, extra trend charts, valuation hook, durable franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Reference Anchors — seeded Dec 8, 2026 from Q3 2026 (quarter to Sep 30, 2026; reported Oct 21, 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Source tags: **[Update]** Q3 2026 Update (8-K Ex. 99.1, EDGAR text copy); **[10-Q]** Q3 2026 10-Q (EDGAR); **[Call]** earnings call, captured from third-party transcript renderings — **RE-VERIFY against the primary transcript**; **[AGM]** Dec 3, 2026 annual meeting, third-party reports; **[X]** CEO posts on X; **[3P]** third-party; **[derived]** computed here from tagged inputs. Seeded from web copies, not from files in the company folder — re-verify on the first full run.

**P&L, Q3 2026 vs Q3 2025** ($M) [10-Q; ratios derived]:

| Line | Q3-26 | Q3-25 | YoY | Cost of revenue Q3-26 (Q3-25) |
|---|---|---|---|---|
| Automotive sales | 20,094 | 20,359 | −1.3% | 16,570 (17,365) |
| Regulatory credits | 113 | 417 | −73% | — |
| Automotive leasing | 353 | 429 | −18% | 184 (225) |
| Energy generation & storage | 2,881 | 3,415 | −15.6% | 1,927 (2,342) |
| Services & other | 4,605 | 3,475 | +32.5% | 3,871 (3,109) |
| **Total revenue** | **28,046** | **28,095** | −0.2% | 22,552 (23,041) |
| Gross profit / margin | 5,494 / 19.6% | 5,054 / 18.0% | +8.7% | — |
| R&D | 2,761 | 1,630 | +69% | — |
| SG&A | 2,015 | 1,562 | +29% | — |
| Restructuring & other | — | 238 | — | — |
| **Operating income / margin** | **718 / 2.6%** | **1,624 / 5.8%** | −56% | — |
| Adjusted EBITDA / margin [Update] | 3,900 / 13.9% | 4,227 / 15.0% | −8% | — |
| Net income to common, GAAP / non-GAAP [Update] | 787 / 1,697 | 1,373 / 1,770 | — | — |
| Stock-based compensation (of which 2025 CEO award) | 1,165 (275) | 663 | +76% | — |

Other income: interest income 445 (439); interest expense 90 (76); other, net −117 (−28) — inside it, a −$142M SpaceX mark and a ≈+$290M bitcoin gain [10-Q / Call].

**Tariff refunds (IEEPA), Q3-26** [10-Q]: −$526M energy cost of revenue; −$260M automotive sales cost of revenue; −$339M energy **revenue** for refunds owed to energy storage customers. **Net ≈+$447M to gross profit** [derived], 62% of operating income. Taneja said the refunds are being reinvested in US production capacity [Call, paraphrase]. Q1-26 margins also carried warranty and tariff one-time benefits [3P — quantify from the Q1-26 10-Q]. Q2-26: a $240M energy warranty adjustment lowered energy margin to 20.4% [3P]. Q3-26 energy also had warranty true-downs from a vendor reimbursing cell-related costs, unquantified [Call].

**Ex-one-time view, Q3-26** [derived; tariff refunds only — the vendor warranty reimbursement is not quantified]:

| | Reported | Ex-refund | Q3-25 reported |
|---|---|---|---|
| Automotive gross margin ex regulatory credits | 18.1% | **16.8%** | 15.4% |
| Energy revenue / gross margin | 2,881 / 33.1% | **3,220 (−5.7% YoY) / 23.8%** | 3,415 / 31.4% |
| Services & other gross margin | 15.9% | 15.9% | 10.5% |
| Gross profit | 5,494 | **5,047** | 5,054 |
| Operating income / margin | 718 / 2.6% | **271 / ≈1.0%** | 1,624 / 5.8% (1,862 ex restructuring, if one-time — RE-VERIFY) |
| Adjusted EBITDA | 3,900 | **3,453** | 4,227 |

**Segment note** [10-Q]: two segments — **Automotive** (includes services & other) revenue 25,165 (24,680), gross profit 4,540 (3,981); **Energy generation & storage** revenue 2,881 (3,415), gross profit 954 (1,073). D&A in cost of revenue: automotive 978 (959), energy 113 (92). No segment opex.

**Geography** [10-Q]: US 12,495 (−14.4%), China 5,209 (−7.9%), other international 10,342 (+31.8%).

**Five-quarter summary** [Update]:

| | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-26 |
|---|---|---|---|---|---|
| Revenue ($M) | 28,095 | 24,901 | 22,387 | 28,236 | 28,046 |
| Operating income ($M) | 1,624 | 1,409 | 941 | 398 | 718 |
| Adjusted EBITDA ($M) | 4,227 | 4,154 | 3,668 | 3,273 | 3,900 |
| Automotive GAAP gross margin | 17.0% | 20.4% | 21.1% | 16.9% | 18.5% |
| Operating cash flow ($M) | 6,238 | 3,813 | 3,937 | 4,697 | 6,263 |
| Capex ($M) | 2,248 | 2,393 | 2,493 | 5,789 | 4,732 |
| Free cash flow ($M) | 3,990 | 1,420 | 1,444 | −1,092 | 1,531 |
| Deliveries (K) — Model 3/Y / other | 481.2 / 15.9 | 406.6 / 11.6 | 341.9 / 16.1 | 467.8 / 12.4 | 478.2 / 8.3 |
| Production (K) | 447.5 | 434.4 | 408.4 | 451.8 | 464.4 |
| Inventory (days of supply) | 10 | 15 | 27 | 15 | 11 |
| Active FSD subscriptions (M) | 1.04 | 1.10 | 1.28 | 1.48 | 1.74 |
| Storage deployed (GWh) | 12.5 | 14.2 | 8.8 | 13.5 | 13.7 |
| Supercharger connectors (K) | 73.8 | 77.7 | 79.9 | 82.4 | 84.5 |

TTM Adjusted EBITDA ≈$15.0B [derived]. Cumulative deliveries 10.2M. Operating-lease vehicles 133,720 (167,163). Automotive sales ÷ deliveries ≈$41.3K vs ≈$41.0K — a crude proxy that includes FSD revenue and counts leased units [derived]; the Update cites lower average selling prices as a partial offset to margin. Auto sales cost ÷ deliveries −2.5% YoY reported, −1.0% ex-refund [derived].

**Balance sheet and cash** [10-Q / Update]: cash, equivalents and short-term investments $45.4B; debt carrying amount $9.28B, mostly non-recourse (China working-capital facility, auto and energy ABS) [10-Q / 3P]; $30B of undrawn committed facilities signed Sept 2026 ($20B delayed-draw term loan to Sept 2029, $10B revolvers), no draws planned in calendar 2026 [10-Q / Call]. Inventory $14.09B (raw materials 5.41, WIP 2.01, finished goods 5.24, service parts 1.43). Warranty reserve $10.14B vs $8.61B at Dec 31, 2025 — nine-month "pre-existing" net changes of $1.51B, far above the $240M energy adjustment; find the programs behind it [10-Q]. Digital assets $962M. FSD-related deferred revenue $4.08B ($3.87B at Dec 31, 2025), ≈$1.0B expected within 12 months. Energy remaining performance obligations $10.73B ($4.80B within 12 months). Nine-month capex $13.01B (9M-25 $6.13B).

**SpaceX** [10-Q unless tagged]: $2.0B invested Mar 2026 (formerly the xAI preferred stake), <1% ownership, fair-value option; fair value $2.865B at Sep 30 (Q3 −$142M, 9M +$863M); sale restrictions expire **Dec 2026**. Q3 Megapack sales to SpaceX $221M (cost $171M) — 7.7% of energy revenue at ≈23% gross margin, below the reported segment margin and close to the ex-refund one [derived]; 9M $626M (cost $478M); receivable $729M including $588M for undelivered Megapacks; deferred revenue from SpaceX $648M. Board special committee of disinterested directors formed to explore "deepening Tesla's relationship with SpaceX", possibly a business combination, "no assurance". Committee chaired by Robyn Denholm [3P]. Joint Terafab planned; Terafab cost split not set [Call]. A combination would need a majority of all Tesla shares outstanding [3P — RE-VERIFY in the bylaws and Texas law].

**2025 CEO Performance Award** (approved Nov 6, 2025): 423,743,904 restricted shares in 12 tranches of 35,311,992; market-cap milestones $2.0T to $8.5T; operational milestones: 20M vehicles delivered, 10M active FSD subscriptions, 1M bots delivered, 1M Robotaxis in commercial operation, and trailing-four-quarter Adjusted EBITDA of $50B / $80B / $130B / $210B / $300B / $400B. None earned as of the Oct 19, 2026 proxy [3P]. Only the 20M-vehicle milestone assessed probable ($9.74B unrecognized over ≈8.9 years) [3P from 10-Q — RE-VERIFY]. 2018 award: 304.0M options exercised June 2026 at $23.34; the 96M-share interim award forfeited [3P — RE-VERIFY]. CEO ownership ≈19.8%, ≈207.5M shares pledged [3P from DEF 14A — RE-VERIFY].

**Dated targets and claims, as of Dec 8, 2026** (seed for the TSLA9 slip log; classification per Definitions):

| Item | Latest statement (source, date) | Earlier statement | Status at seeding |
|---|---|---|---|
| Robotaxi markets | Unsupervised in six metros — Austin, Dallas, Houston, Miami, Orlando, Tampa; Bay Area supervised; four "coming soon" [Co. site / 3P, Oct 2026]; San Antonio later launched as the 8th market [3P] | Dallas, Houston, Phoenix, Miami, Orlando, Tampa, Las Vegas in H1 2026 [3P, Jan 28, 2026] | Phoenix and Las Vegas missing at the H1 deadline |
| Robotaxi financial contribution | "Noticeable" ≈Q2 2027; "a big deal by Q3 or Q4" 2027 [Call, Oct 21] | — | open |
| Robotaxi cost per paid mile | $0.30 target, not yet met [Call] | below $0.20 [3P, Nov 2025] | target loosened |
| Unsupervised FSD in customer cars | ≈Q2 2027, tied to FSD v15 [Call]; v15 wide release with the holiday update [3P, Dec 2026] | — | open |
| FSD approval, EU / China | EU "within a few months", no later than Q1 2027 [Call]; hoped for EU and China in Dec 2026 [AGM] | EU as early as Feb 2026 [3P, late 2025] | slipped once; supervised FSD live in nine EU countries through national approvals [Update — RE-VERIFY] |
| Cybercab | Production began July 2026 [3P from 8-K]; rides in Austin from Sep 3 and Dallas from Nov, Miami announced for Dec 10; >300 in Austin by Oct 10 [Co. site / 3P]; personal orders at $29,990, first owner deliveries est. Dec 2026 [3P]; listed line rate >125K/yr, below actual capacity [Call] | production start April 2026 [3P] | ≈3-month production slip |
| Optimus | Early production on the Fremont high-volume line (line footprint ≈1M/yr) [Call / Update]; ≥1 year to 20K/week; AI5 in Optimus ≈April 2027; external deliveries ≈end-2027; ramp "shallow slope and somewhat bumpy"; needs ≈10–20K robots for self-play [Call] | — | open |
| AI5 chip | Taped out Apr 2026 at Samsung (Taylor, 2nm) and TSMC (Arizona) [X / 3P]; volume ≈April 2027 [Call]; memory cut 144GB → 72GB LPDDR5 to secure supply [X / 3P, Oct 1, 2026] | samples 2026, volume 2027 | on plan so far |
| Terafab | Machinery commissioning H1 2027; first test chip May–June 2027; useful volume chips ≈Q3 2028; "tens of billions" through early 2028, >$100B long term; most first-phase equipment ordered [Call] | — | open |
| 2026 capex | "approximately $20 billion", to be funded "primarily from our cash flows from operations" [Call]; "in excess of $20 billion" [10-Q] | >$25B (April and July) [3P] | cut; implied Q4 ≈$7.0B [derived] |
| Vehicle capacity | ≈5M vehicles a year by ≈2030 [Call] | — | aspiration |
| Cybertruck | production to end in 2027 [AGM, 3P] | — | — |
| Energy | Megafactory Texas (Brookshire, 50 GWh, Megapack 3) producing since Aug 2026; first Megapacks with Nevada LFP cells shipped Q3; 2027 Megapack capacity "nearly sold out" [Update / Call] | — | — |
| Semi | volume production started in Nevada, Q3 2026 [Update] | — | no volumes disclosed |

**Management attributions, Q3-26 (seed for TSLA9c)** [Update / Call]: battery availability is "the limiting factor" on vehicle volume; largest passenger-vehicle backlog in four years; demand exceeds production, with FSD the main driver; auto margin up on APAC mix, with financing programs adjusted for commodity and rate pressure; energy ASP and margins expected to improve; opex keeps rising until the new products commercialize; capex below plan from "managing our capital deployment efficiently".

**Leadership and dates:** Elon Musk (CEO), Vaibhav Taneja (CFO), Travis Axelrod (IR), Ashok Elluswamy (AI software), Lars Moravy (vehicle engineering), Robyn Denholm (chair). Q4 2026 report ≈ late January 2027 (RE-VERIFY).

---

## TSLA0. Context & Thesis Pillars

Tesla designs and builds electric vehicles (mainly Model 3 and Model Y, plus Cybertruck, the Semi and the new Cybercab), sells grid and home batteries (Megapack, Powerwall), and runs services around the fleet: Supercharging, insurance, used cars, parts and FSD software. Revenue is about $100B a year and flat; operating margin has fallen to low single digits as R&D for "Super Intelligence" (SI), Optimus and silicon climbed.

**Proposed pillars, pending Yi's pruning review:**
1. **Core vehicle engine** — volume, price, mix and per-unit margin ex one-time items (TSLA1).
2. **Energy storage** — deployments, ex-refund margin and backlog conversion (TSLA2).
3. **FSD monetization** — paid users, attach, deferred revenue, approvals (TSLA3).
4. **Robotaxi and Cybercab** — market and fleet scaling against dated targets, first revenue (TSLA4).
5. **Optimus** — stage ladder from early production to external deliveries (TSLA5).
6. **SI compute, AI silicon and Terafab** — milestones, capital, semiconductor cross-reads (TSLA6).
7. **Funding test** — core gross profit ex one-time items vs the cost of the bets, FCF quality (TSLA7).
8. **SpaceX and governance** — merger committee, related-party flows, CEO award milestones (TSLA8).

Complements: TSLA9 claim and timeline cross-examination; TSLA10 guidance annotations; TSLA11 3j prompts; TSLA12 bottom line.

**The quarterly questions:** does the core still earn more gross profit ex one-time items than a year ago; did any bet convert to disclosed revenue or hit a dated milestone; and is the gap funded from operating cash flow?

---

## TSLA Reporting Structure — Definitions and Traps

Definitions only. Interpretive reads live in the owning section.

| Term / trap | Definition (Tesla) and required treatment | Owner |
|---|---|---|
| **Segments** | Two: **Automotive** (vehicles, regulatory credits, leasing, and services & other) and **Energy generation & storage**. Segment profit is gross profit only; no segment opex. Robotaxi, FSD and Optimus are not segments. | 3d / TSLA1 / TSLA2 |
| **Revenue lines** | Automotive sales (vehicles; FSD revenue recognized as features are delivered — RE-VERIFY in the 10-K whether FSD subscription revenue sits here or in services & other); regulatory credits; automotive leasing; energy; services & other (Supercharging, insurance, used vehicles, parts, paid services; Robotaxi ride revenue likely here — RE-VERIFY). | TSLA1 / TSLA3 / TSLA4 |
| **Tariff-refund rule** | IEEPA refunds reduce cost of revenue when recognized; refunds owed to energy customers reduce energy revenue. Both refund costs of earlier periods, so they are **one-time items**: strip them from gross margin, operating income, Adjusted EBITDA, IOMA, ROIC inputs and every margin verdict, in both periods. Show reported and ex-refund side by side. Track refunds booked vs cash received in TSLA7. | TSLA1 / TSLA2 / Appendix |
| **Warranty rule** | The roll-forward's "pre-existing" changes recur every quarter → recurring. A program-specific adjustment or vendor reimbursement that management calls out **with an amount** → one-time (core 3c-2 rules). Called out without an amount → "flagged, not quantified". | TSLA1 / TSLA2 / Appendix |
| **Regulatory credits** | Recurring but running off (US penalties removed). Not a one-time item. Always show automotive gross margin both with and **ex credits**; ex credits is the graded figure. | TSLA1 |
| **Non-GAAP** | Non-GAAP net income and Adjusted EBITDA exclude stock compensation, digital-asset marks, **SpaceX unrealized marks** and certain tax items (Adjusted EBITDA also excludes interest, taxes, D&A and impairment) [Update]. **There is no adjusted operating income.** Non-GAAP figures **still include tariff refunds** — strip them. | 3b / Appendix |
| **Active FSD subscriptions** | Upfront purchases plus monthly subscriptions, excluding free trials — the definition in the 2025 CEO award [Update]. It is a paid-user count, not subscribers. "Attach rate" = share of North American deliveries with a paid FSD sign-up, although every car gets a free first month — a sign-up rate, not retention. Never compare with pre-2026 "subscription" figures without checking the definition. | TSLA3 / TSLA8 |
| **Own-fleet accounting** | Vehicles Tesla keeps for its Robotaxi fleet are not deliveries. They move from inventory to fleet assets (PP&E) and are depreciated, and the ride revenue arrives later. The Update's outlook ties deliveries to how vehicles are split between customer sales and Tesla's own fleet (quote the exact wording on the first run). Track production minus deliveries minus inventory change as the implied fleet addition, labelled derived. | TSLA1 / TSLA4 |
| **Robotaxi metrics** | "Unsupervised" = no safety monitor in the car; remote supervision may still apply. Cumulative unsupervised miles (Update) differ from total autonomous miles (safety page). Markets: count unsupervised metros separately from supervised ones (the Bay Area). Fleet size is rarely disclosed — [3P] counts are labelled. | TSLA4 |
| **Claim classification** | (a) **Formal guidance** (capex; any number in the Update's outlook); (b) **dated target** (a date from the CEO or an executive, on the call, at an event or on X); (c) **aspiration** (no date, or a long-dated scale figure: "5M by 2030", "biggest product on Earth"). Only (a) enters core 3e; (b) enters the TSLA9b slip log; (c) is recorded verbatim and never benchmarked. | TSLA9 / TSLA10 |
| **SI compute** | Tesla's name for its AI training and inference build (Cortex clusters at Giga Texas). AI compute depreciation sits in R&D [Call], so compute capex shows up in opex with a lag. | TSLA6 / TSLA7 |
| **Guidance regime** | No volume, revenue or margin guidance. Formal: annual capex guide, revised on calls. The Update's outlook is qualitative wording — log it (TSLA10). | 3e / TSLA10 |
| **Fiscal calendar** | Calendar year. Production & deliveries report ≈2 days after quarter-end; Update and call ≈3–4 weeks after; 10-Q the same evening or next morning. | Step 0 |

---

## TSLA1. Core Vehicle Engine (Pillar 1 — renders in the core 3d slot)

One segment table in the 3d slot carries both segments' revenue and gross profit plus the revenue lines; TSLA1 adds the vehicle rows and owns their reads.

| Metric | This Q | Prior-Year Q | YoY | Prior Q | Source |
|---|---|---|---|---|---|
| Deliveries — Model 3/Y; other models; total | | | | | Update |
| Production; production minus deliveries; inventory days | | | | | Update |
| Implied own-fleet additions (Definitions) | | | | | derived |
| Automotive sales ÷ deliveries (crude ASP proxy) | | | | | derived |
| Automotive sales cost ÷ deliveries — reported and ex-refund | | | | | derived |
| Automotive gross margin — reported / ex credits / **ex credits ex one-time** | | | | | Update / 10-Q / derived |
| Regulatory credits ($) | | | | | 10-Q |
| Revenue by geography — US / China / other | | | | | 10-Q |
| Operating-lease vehicles; leased share of deliveries | | | | | Update |
| Services & other revenue and gross margin (Supercharging, insurance, used cars) | | | | | 10-Q / Call |
| Backlog and constraint commentary; incentives and financing programs | | | | | Update / Call |

**Verdict (one of):** **HEALTHY** — deliveries or per-unit gross profit (ex credits, ex one-time) up, the other at least flat · **HOLDING** — both flat within ≈2% · **ERODING** — per-unit gross profit down with volume not compensating.

**Reads:**
- **Graded margin = ex credits, ex one-time.** In Q3-26 the refund accounted for about half of the YoY rise in the ex-credits margin (Reference Anchors). Say how much of the sequential and YoY change survives the strip.
- **A constrained seller does not cut price.** If the battery-constraint and backlog claims are true, inventory days fall, production trails deliveries only while stock lasts, and price and incentives hold or rise. A falling ASP proxy or richer financing offers alongside "supply-constrained" is counter-evidence — route it to TSLA9c claim 1.
- **Region carries the mix story.** "APAC mix" should show in the geography table: other international and China revenue against the US. Where the US falls while other international grows (as in Q3-26 — Reference Anchors), say whether the US decline is the tax-credit pull-forward lapping or share loss (TSLA9a registration data).
- **Other models are winding down.** Cybertruck is scheduled to end (Reference Anchors) and Model S / X inventory is clearing; the "other models" line increasingly measures the Semi and Cybercab ramps. Read it as a new-product ramp, not as demand for the old lines.
- **Services is the quiet compounder.** Services & other has been the fastest-growing revenue line at a rising margin; split out what management attributes to Supercharging, insurance and used cars, and watch where Robotaxi revenue appears.

---

## TSLA2. Energy Storage (Pillar 2)

| Metric | This Q | Prior-Year Q | YoY | Prior Q | Source |
|---|---|---|---|---|---|
| Storage deployed (GWh); trailing four quarters | | | | | Update |
| Energy revenue — reported and ex customer refunds | | | | | 10-Q / derived |
| Energy revenue ÷ GWh deployed (ASP proxy; blends Powerwall, solar and services) | | | | | derived |
| Energy gross margin — reported / **ex one-time** (refunds, warranty items) | | | | | 10-Q / derived |
| Energy remaining performance obligations; share within 12 months | | | | | 10-Q |
| Revenue from SpaceX (share of energy revenue) | | | | | 10-Q (terms in TSLA8) |
| Capacity ladder: Lathrop, Shanghai, Brookshire (Megapack 3 / Megablock), Nevada LFP cells — nameplate vs deployed | | | | | Update / Call |
| Order rate, backlog and "sold out" wording | | | | | Update / Call |

**Verdict (one of):** **EXPANDING** — deployments up and ex-one-time margin stable or up · **HOLDING** · **COMPRESSING** — ex-one-time margin down on price.

**Reads:**
- **The ex-refund margin is the read.** In Q3-26 the reported energy margin rose YoY while the ex-refund margin fell (Reference Anchors). Management's expectation that ASP and margins improve is TSLA9c claim 4; grade it on the ex-one-time figure.
- **Backlog vs capacity.** RPO due within 12 months against trailing deployments shows whether "nearly sold out" is a capacity statement or a demand statement. Deployments well below nameplate with a full order book means the bottleneck is cells or installation — say which management names.
- **In-house LFP cells** move tariff exposure and cost; track the share of Megapacks with Nevada cells and any margin effect management attributes to it.
- **Related-party share.** SpaceX (xAI's data centers) is a material energy customer (Reference Anchors). Compare its margin with the segment's **ex-one-time** margin, not the reported one. A growing related-party share is a concentration and pricing question for TSLA8.
- **Cross-read (route, don't analyze here):** data-center storage demand feeds Yi's AI-infrastructure power research; competitor storage prints (Fluence, Sungrow, CATL) sit in TSLA9a.

---

## TSLA3. FSD Monetization (Pillar 3)

| Metric | This Q | Prior-Year Q | YoY | Prior Q | Source |
|---|---|---|---|---|---|
| Active FSD subscriptions (CEO-award definition) | | | | | Update |
| Subscription vs upfront split | | | | | Call |
| North American paid sign-up rate on deliveries | | | | | Update / Call |
| FSD deferred revenue: opening, added, recognized, closing; due within 12 months | | | | | 10-Q |
| FSD revenue or ARR, if disclosed (management promised more FSD metrics) | | | | | Update / Call |
| Pricing changes (subscription, upfront, regional) | | | | | Call / [Co. site] |
| Approvals ladder by region — supervised / unsupervised | | | | | Update / Call / [3P] |
| Version ladder: current wide release; next release and its promised capabilities | | | | | Update / Call |

**Approvals ladder (per region: US, Canada, EU by country, UK, China, others):** **G0** not filed · **G1** filed / under review · **G2** supervised approved, limited · **G3** supervised broadly approved · **G4** unsupervised approved for customer cars. State the rung, date and source; regional unsupervised approval is what TSLA4 depends on.

**Reads:**
- **Paid users vs revenue.** The paid-user count mixes upfront buyers (revenue largely deferred and recognized over time) and subscribers (monthly revenue). Use the deferred-revenue roll-forward to see how much FSD money is entering and leaving the balance sheet each quarter.
- **Sign-up rate is not retention.** A high sign-up rate on deliveries with a free month attached says little about month-two retention; churn has not been disclosed. Log the first disclosure of churn or ARR as a disclosure-ladder event, and flag it if management stops citing a metric.
- **The 10M milestone counts in the CEO award** (TSLA8). Any change in the definition or pricing that moves the count without moving revenue is a governance flag.
- **Approvals are dated targets.** Every approval date goes into the TSLA9b slip log; EU approval has already slipped once.

---

## TSLA4. Robotaxi & Cybercab (Pillar 4)

**Market ladder (one row per metro; owned here):** **R0** announced · **R1** supervised service (safety driver or monitor) · **R2** unsupervised, small fleet or limited hours / area · **R3** unsupervised public service with disclosed or credibly tracked fleet scale · **R4** paid service with disclosed revenue or rides · **R5** material revenue. State each market's rung, area and hours where given, and the date it moved.

| Metric | This Q | Prior Q | Source |
|---|---|---|---|
| Markets by rung (count per rung) | | | Update / [Co. site] / [3P] |
| Cumulative unsupervised miles; quarterly unsupervised miles | | | Update |
| Total autonomous miles and incidents (safety report) | | | [Co. site] |
| Fleet: Model Y Robotaxi / Cybercab, by market if given | | | Update / Call / [3P] |
| Paid rides, revenue or cost per paid mile vs the target | | | Update / Call |
| Implied own-fleet additions (TSLA1) | | | derived |

**Cybercab ladder:** **C0** unveiled · **C1** production started · **C2** in public ride service · **C3** sold to fleet owners or individuals · **C4** disclosed production rate · **C5** disclosed volume at or near the listed line rate. Track the listed rate (Reference Anchors) against disclosed output.

**Reads:**
- **Miles are a leading indicator, revenue is the test.** Management has dated "noticeable" Robotaxi revenue (Reference Anchors). Until revenue or rides are disclosed, grade scaling on unsupervised miles per quarter, markets at R3+, and fleet size, and say plainly that no revenue is disclosed.
- **Cost per mile.** The per-mile cost target has already been loosened once (Reference Anchors). Record each restatement; a looser target is a slip even when the date holds.
- **Software vs regulation.** Management says the gate is mostly software (24/7, higher speeds, weather). Test it against approvals actually obtained and markets stalled at R1 or R2 (TSLA9c claim 6).
- **Cybercab without a steering wheel needs unsupervised approval** wherever it runs. A production ramp ahead of approvals means vehicles held in the fleet or in inventory — watch the implied own-fleet line and inventory days.
- **Waymo and the rollout comparison:** cite the latest verdict from Yi's Robotaxi Rollout Tracker in one line. Do not rebuild the comparison here.

---

## TSLA5. Optimus (Pillar 5)

**Stage ladder (owned here):** **O0** prototype · **O1** pilot line · **O2** early production on the high-volume line · **O3** internal deployment at disclosed scale (count, tasks) · **O4** external deliveries · **O5** disclosed run-rate (units per week) · **O6** disclosed revenue.

| Item | Status this Q | Target (source, date) | Slip vs prior statement |
|---|---|---|---|
| Ladder rung and evidence | | | |
| Units built / deployed internally | | | |
| Production rate vs the stated weekly goal | | | |
| Hardware gates management names (hands, actuators) | | | |
| AI5 integration | | | |
| First external customer and use case | | | |
| Unit cost vs the stated cost target | | | |
| Capacity: Fremont line, Austin Optimus factory | | | |

**Reads:**
- **Production is not deployment.** "Early production" on a line sized for a million a year says nothing about useful output. Move the rung only on disclosed counts or deliveries.
- **The data problem is the stated gate.** Management says it needs a fleet of robots doing self-play, in the tens of thousands (Reference Anchors), before Optimus is good at real tasks. That makes the internal fleet size the leading indicator; ask for it each quarter and log non-answers.
- **Demos are not milestones.** A video or event demo is logged as such; only production, deployment and delivery figures move the ladder.
- **The 1M-bots milestone is in the CEO award** (TSLA8). Track "delivered" in the award's sense once deliveries start.

---

## TSLA6. SI Compute, AI Silicon & Terafab (Pillar 6)

| Item | Status this Q | Target (source, date) | Slip vs prior statement |
|---|---|---|---|
| Training compute (Cortex clusters; stated capacity, H100-equivalents if given) | | | |
| AI5: tape-out → samples → volume; foundries (Samsung Taylor, TSMC Arizona); first products (Optimus, vehicles) | | | |
| AI6 and later generations | | | |
| Terafab ladder (below) | | | |
| SpaceX cost split for Terafab | | | (terms in TSLA8) |
| Compute and silicon spend: capex share and R&D depreciation | | | (amounts in TSLA7) |

**Terafab ladder:** **F0** announced · **F1** R&D lab / site · **F2** equipment ordered · **F3** machinery commissioning · **F4** first test chip · **F5** volume useful chips · **F6** external or SpaceX supply.

**Reads:**
- **Silicon dates gate three pillars.** AI5 volume gates Optimus capability (TSLA5) and the next vehicle computer; Terafab gates Tesla's own supply later. Score a slip against each dependent pillar, not only as a chip delay.
- **Spec changes are signals.** The AI5 memory cut (to secure supply for Optimus volume) is a supply-constraint disclosure; log similar changes.
- **Capital before revenue.** Terafab needs tens of billions before it makes a useful chip (Reference Anchors), with no Tesla revenue attached; its spend belongs in TSLA7's future-bet bucket, and each equipment-order or commitment disclosure goes into 3f-3.
- **Cross-reads (route, don't analyze here):** foundry orders (Samsung Taylor, TSMC Arizona), DRAM content (LPDDR) and fab-tool orders feed Yi's semiconductor and memory work; GPU purchases for Cortex are an AI-capex datapoint.

---

## TSLA7. Funding Test — Core Profit vs the Bets (Pillar 7; extra rows in core 3b / 3g)

**Operating-income bridge, YoY (owned here; renders under core 3b):**

| Bridge line ($M, YoY change) | This Q | Year to date | Notes |
|---|---|---|---|
| Automotive gross profit ex credits ex one-time | | | TSLA1 |
| Regulatory credits | | | run-off |
| Energy gross profit ex one-time | | | TSLA2 |
| Services & other gross profit | | | |
| One-time items in gross profit (refunds, warranty) | | | Definitions |
| R&D — and management's attribution (SI compute, Optimus, silicon, cells) | | | |
| SG&A | | | |
| Stock compensation in opex and cost of revenue; of which CEO award | | | |
| Restructuring and other | | | |
| **Change in operating income** | | | ties to 3b |

**Core vs bets (owned here):**

| Item | This Q | Prior-Year Q | TTM | Source |
|---|---|---|---|---|
| Core gross profit ex one-time (auto ex credits + energy + services) | | | | derived |
| Opex | | | | 10-Q |
| Capex — total; by bucket where given (vehicle capacity, cells, energy, SI compute, Robotaxi fleet, Optimus, Terafab, solar) | | | | Update / Call |
| Operating cash flow; free cash flow | | | | Update |
| Working-capital contribution to operating cash flow (payables, inventory, deferred revenue, refunds received) | | | | 10-Q |
| Capex unpaid in payables; construction in progress | | | | 10-Q |
| Self-funding ratio = operating cash flow ÷ capex | | | | derived |
| Usable liquidity: cash and investments + undrawn facilities; draws | | | | 10-Q |

**Verdict (one of):** **SELF-FUNDED** — FCF positive without working-capital help or one-time cash · **STRETCHED** — FCF positive only through working capital or refunds · **BORROWING** — facilities drawn or cash declining to fund the build.

**Reads:**
- **The structural question each quarter:** is core gross profit ex one-time growing faster than opex? Across the five quarters in the Reference Anchors the answer was no — opex rose every quarter while gross profit ex refunds was flat. Say whether the gap widened or narrowed.
- **FCF quality.** Positive FCF built on payables timing or refund receipts is not the same as FCF from operations; quantify both. Unpaid capex in payables rising means the cash goes out next quarter.
- **Capex below plan: efficiency or slip?** Management credits efficiency. Check construction in progress, commitments and the implied Q4 (TSLA10); a lower guide with the same program list is a timing claim (TSLA9c claim 5).
- **Capex keeps growing.** Management said capex will expand over the next few years. Record each new year's guide on the first call it is given; the undrawn facilities (Reference Anchors) exist for this.

---

## TSLA8. SpaceX, Related Parties & Governance (Pillar 8)

**Related-party ledger (owned here; `spcx.md` SX8 carries the SpaceX side — cross-check figures):**

| Item | Terms | This Q | Prior Q | Exposure / read |
|---|---|---|---|---|
| Megapack sales to SpaceX — revenue, cost, margin vs segment | | | | |
| Receivable from SpaceX; amount for undelivered goods; deferred revenue from SpaceX | | | | |
| SpaceX stake — fair value, mark in the quarter, sale restrictions and any sale | | | | |
| Terafab — cost split, ownership, supply terms | | | | |
| Other joint projects (Roadster production partnership reported [3P]; compute; Grok in vehicles or Optimus) | | | | |
| Special committee — status, advisers, any proposal or terms | | | | |
| Any other Musk-entity transactions | | | | |

Rules: cite filed terms before commentary; treat reported deal structures as scenarios until filed; for each related-party transaction, state who prices it and whether independent-committee or shareholder approval applies, including the vote a combination would need (Reference Anchors).

**CEO award milestone scoreboard (operational milestones only; owned here):**

| Milestone | Award threshold | Current | Change this Q | Assessed probable in the 10-Q? |
|---|---|---|---|---|
| Cumulative vehicles delivered | 20M | | | |
| Active FSD subscriptions | 10M | | | |
| Bots delivered | 1M | | | |
| Robotaxis in commercial operation | 1M | | | |
| Adjusted EBITDA, trailing four quarters | $50B (first of six) | | | |

**Reads:**
- **The probability assessment is management's own accounting view of its targets.** When the 10-Q moves a milestone to "probable", expense recognition starts — a stronger signal than any call statement. Log every change.
- **Definition drift.** The award's FSD and Robotaxi definitions govern the counts the Update reports. A redefinition that moves a count toward a threshold is a governance flag; quote the old and new wording.
- **Pay structure itself** (mix, conditions, voting on unearned shares) lives in the proxy pass (`filing-check.md` F-9) and the incentive card; quote the card in Step 1 rather than rebuilding it here.
- **Merger.** Track committee steps factually: advisers named, proposal made, terms, votes required. Musk said a combination is not certain; do not price it as a base case.

---

## TSLA9. Claims, Timelines & Cross-Examination (complement)

Applies the claim-check skill's method. Management's explanations are hypotheses; dated targets are tracked for slippage.

### TSLA9a. Peer and data intake (extends core Step 0)

| Source | Role | Status | Period alignment | Use |
|---|---|---|---|---|
| **BYD** (HKEX / SZSE quarterly reports; monthly sales) | Largest EV rival; China and export price war | Required | Calendar; Q3 report ≈late Oct | Volume, price, export growth, margin |
| **Alphabet** (`googl.md` A6 Waymo) and Yi's Robotaxi Rollout Tracker | Robotaxi benchmark | Required (tracker verdict) | Same week | Cite the tracker's verdict only |
| **Panasonic Energy, LG Energy Solution** | Cell suppliers | Required for the battery-constraint claim | Panasonic fiscal year ends Mar 31; LGES calendar | Utilization and shipments to Tesla, capacity comments |
| **Fluence** (fiscal year ends Sep 30); Sungrow / CATL | Storage peers | Optional | Varies | Storage pricing, margin, backlog |
| GM, Ford (Model e), Rivian, Xiaomi, Geely | EV peers | Optional | Calendar | EV volume, pricing, losses |
| CPCA China weekly insurance registrations; European national registrations; US EV sales and price trackers | Demand and price data | Optional | Weekly / monthly | **[3P] — label every use** |

Fetch each peer's own filing or use what Yi supplies. Most same-quarter peer prints land within a week or two of Tesla's; run with the latest available, label each cell **"stale — [period]"**, mark verdicts provisional, and offer a refresh. Compare directions and changes, never levels. Missing peer documents do not trigger the core stop rule.

### TSLA9b. Timeline slip log (owned here)

Every dated target (classification per Definitions) gets a row; carry the table forward every print.

| Item | First stated (date, source) | Current target | Times moved | Last move (from → to) | Status: on time / slipped / met / dropped |
|---|---|---|---|---|---|

Seed from the Reference Anchors table. A target that disappears from management's language without being met is **dropped** — say so.

### TSLA9c. Claim ledger (owned here)

| Tesla claim | If true, we should see… | Peer / supplier / data evidence | Size check | Verdict |
|---|---|---|---|---|

Verdicts: **SUPPORTED** · **CONTRADICTED** · **MIXED** · **UNTESTED** (say what would settle it and when).

**Standing claims (seeded from Q3-26; all UNTESTED until run — the Q3-26 inputs are in the Reference Anchors):**
1. **Battery availability limits vehicle volume; backlog is the largest in four years.** Should see: falling inventory days, stable or rising price and incentives, cell suppliers running full for Tesla. Counter-evidence: lower ASPs and adjusted financing programs in the same quarter — both were cited for Q3-26.
2. **Auto margin rose on APAC mix.** Should see: other international and China outgrowing the US, and the margin gain surviving the refund strip.
3. **FSD is the main demand driver.** Should see: deliveries outgrowing peers in FSD-approved regions, and sign-up rates rising together with deliveries rather than while deliveries fall.
4. **Energy ASP and margins will improve.** Settled by next quarter's ex-one-time energy margin (TSLA2).
5. **Capex is below plan because of efficiency.** Should see: commitments and construction in progress consistent with a lower total, not a shift into 2027.
6. **Robotaxi scaling is gated mostly by software, not regulation.** Should see: markets moving past R2 without new approvals. Counter-evidence: markets stalled at R1 or R2 for regulatory reasons.
7. **Demand exceeds production.** Should see: regional registration growth and low inventory; tested with 9a data.
8. **Opex grows until the new products commercialize.** An arithmetic claim — track whether any opex line falls once a product ships.

---

## TSLA10. Guidance Annotations for Core 3e (no separate table)

Core 3e renders the guidance tables; with no volume or financial guide, most rows read "not guided". Add:

- **Capex guide path** — every statement of the year's capex with date, wording and source. The call and the 10-Q have used different words for the same guide (Reference Anchors) — record both. Compute the implied remaining-quarter capex and compare it with the largest quarter so far.
- **Outlook wording log** — the Update's outlook sentences, quoted each quarter (Q3-26 themes: maximum capacity utilization, a strong balance sheet, hardware profits to be joined by SI, software and fleet-based profits — quote the exact sentences from the Update on the first run). Flag any sentence added, dropped or reworded.
- **Next-year capex** — record the first number given for the next year and its program list.
- **Forward IOMA:** not computable — no revenue or profit guidance. Write "forward IOMA not computable — Tesla guides capex only".

---

## TSLA11. TSLA-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Items with owners: tariff refunds → TSLA1 / TSLA2; SpaceX and the merger committee → TSLA8; approvals → TSLA3 / TSLA4.

- **Safety and regulatory actions on FSD / Autopilot and Robotaxi** — NHTSA investigations and recalls, state DMV actions on marketing claims, incidents involving unsupervised vehicles.
- **Litigation** — Autopilot crash verdicts and appeals (Benavides), derivative suits, award-related litigation.
- **Trade and tax policy** — tariffs on cells, components and Megapacks; further IEEPA refunds or clawbacks; US EV and storage incentives; China and EU trade actions.
- **Product line changes** — model launches or discontinuations (Cybertruck's scheduled end), price changes, Roadster timing.
- **Leadership** — departures among the executives who answer on the call (AI, vehicle, energy, finance); board changes.
- **Accounting** — useful-life changes (AI compute, fleet vehicles), changes to non-GAAP definitions or KPI definitions, dropped metrics.
- **Digital assets** — purchases or sales of bitcoin.

If none surface, write "no TSLA-specific overlay items this quarter."

---

## TSLA12. TSLA-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Core vehicle engine — HEALTHY / HOLDING / ERODING, ex credits ex one-time | | | TSLA1 |
| 2. Energy — EXPANDING / HOLDING / COMPRESSING, ex one-time | | | TSLA2 |
| 3. FSD monetization — paid users, deferred revenue, approvals rung | | | TSLA3 |
| 4. Robotaxi & Cybercab — market rungs, miles, first revenue vs the Q2 2027 claim | | | TSLA4 |
| 5. Optimus — ladder rung and slip | | | TSLA5 |
| 6. SI compute, silicon & Terafab — milestones vs dates | | | TSLA6 |
| 7. Funding test — SELF-FUNDED / STRETCHED / BORROWING | | | TSLA7 |
| 8. SpaceX & governance — committee status, related-party trend, award probability changes | | | TSLA8 |
| Complements — slip-log moves this quarter; claim verdicts that overturned a management explanation | | | TSLA9 |

**The standing synthesis question (owned here):** is the core still earning more gross profit ex one-time items, and is any bet turning into disclosed revenue on the dates given? A quarter where reported margins beat on refunds while core gross profit ex one-time is flat or down, opex keeps climbing and new-program dates slip is a **negative quarter regardless of the headline** — say so. The bull quarter is core gross profit growing ex one-time with first disclosed Robotaxi or FSD revenue figures and dated milestones met, even if EPS only meets.

**Language log (owned here):** track wording and airtime on "Super Intelligence (SI)", "Amazing Abundance", battery availability as the "limiting factor", "largest backlog", "noticeable" / "big deal" (Robotaxi revenue), "shallow slope and somewhat bumpy" (Optimus ramp), "sold out" (Megapack), capex funded "primarily from our cash flows from operations", and the outlook sentences in TSLA10. Flag softening or hardening. Core 3h carries general language shifts; cite this log there rather than repeating it.

**Close (2–3 sentences):** the core verdict ex one-time items, the funding verdict, and the single dated milestone to watch before the next print.

---

## Filing Watch (filing pass only — `filing-check.md` F-6; not rendered in the earnings report)

The module already requires the 10-Q for TSLA1–TSLA3 and TSLA8 and marks those rows "pending 10-Q" when it is not out. The filing pass is that refresh.

| Watch item | Where it sits in the filing | Feeds | What would change the read |
|---|---|---|---|
| Tariff refunds by segment; refunds owed to customers; refunds received vs receivable | Revenue / cost notes, MD&A | TSLA1, TSLA2, TSLA7; 3c-2 | A new refund category, or receivables not converting to cash |
| Warranty roll-forward; program adjustments; vendor reimbursements | Accrued liabilities note | TSLA1, TSLA2; 3c-2 | Pre-existing changes continuing at this year's pace = a product-quality cost, not a one-off |
| FSD deferred revenue roll-forward | Deferred revenue note | TSLA3 | Additions falling while paid users rise = mix moving to cheaper monthly plans |
| Segment note, D&A by segment; revenue by geography | Segment note; revenue note | 3d-3, TSLA1, TSLA2 | A new segment (energy split, AI, Robotaxi); a region turning |
| SpaceX: sales, receivables (undelivered gross-up), deferred revenue, stake fair value, restrictions; special committee | Related-party note; investments note; Item 5 | TSLA8 | New agreements; committee proposal; terms |
| 2025 CEO award: expense, milestones assessed probable, unrecognized cost | Equity incentive plans note | TSLA8; 3g-3 | A milestone moved to probable |
| PP&E: construction in progress, useful lives (AI compute, fleet vehicles), fleet assets | PP&E note; accounting policies | TSLA6, TSLA7; 3c-2b forensic depreciation | A useful-life extension |
| Commitments: equipment orders (Terafab), purchase obligations, leases not commenced | Commitments note | TSLA6, TSLA7; 3f-3; 3c-2b other capital | A step-up = capex arriving |
| Debt and facilities; draws | Debt note | TSLA7; 3f-4 | First draw on the committed facilities |

Digital assets and legal proceedings are covered by the core 3b-2 and 3j-2 blocks and F-3; no module row.

---

## Appendix: IOMA & ROIC Conventions, Trend Charts, Valuation Hook & Durable Franchises

**IOMA conventions for TSLA (owned here):**
- **Default: "IOMA (GAAP, ex one-time)"** = Δ(GAAP operating income − one-time items) ÷ Δ(revenue − one-time revenue items), YoY, with tariff refunds and quantified warranty items removed from both periods. Tesla publishes no adjusted operating income.
- **Render "IOMA (Adj EBITDA, ex one-time)" beside it.** Tesla reports Adjusted EBITDA and the CEO award is measured on it.
- **Small denominators:** when the YoY revenue change is under ≈2% of revenue (the case in Q3-26), mark IOMA **n/m** and lead with the TSLA7 operating-income bridge instead. State the absolute change in operating income ex one-time.
- **Forward IOMA:** not computable (TSLA10).

**ROIC conventions (core 3c-2 rules apply; Tesla specifics):**
- **One-time items:** IEEPA tariff refunds (cost reductions and customer refund accruals, symmetric); program-specific warranty adjustments and vendor reimbursements quantified by management; restructuring and other only if it passes the core three-of-four-quarters test (the Q3-25 line in the Reference Anchors — RE-VERIFY its nature).
- **Regulatory credits stay in** (recurring, running off); add a memo row "ROIC ex regulatory credits".
- **Invested capital:** exclude digital assets and the SpaceX stake with cash and investments (non-operating; their marks sit below operating income), in both periods. Robotaxi fleet vehicles, leased vehicles and construction in progress stay in.
- **Add the row "ROIC ex construction in progress"** while the build runs: capital not yet producing (Terafab, Optimus lines, Megafactories, compute) earns nothing yet.
- **Tax:** the effective rate swings with valuation-allowance and jurisdiction items; use the core hierarchy and name the source.

**Burry's ROIC (3c-2b) specifics:**
- **OE company-specific items:** remove SpaceX and digital-asset marks (after tax) along with the 3c-2 one-time items.
- **Interest income** is large (Reference Anchors): deduct it after tax, as the core rule requires.
- **Net cash:** digital assets stay in capital (core rule); the SpaceX stake is not net cash. Exclude restricted cash and any cash pledged against the ABS or China facilities.
- **Other capital:** Terafab and other equipment commitments, purchase obligations and leases not yet commenced, from 3f-3 (mostly annual — use the 10-K figure with its date).
- **Forensic depreciation:** check useful lives for AI compute, fleet vehicles and tooling in each 10-K; triggered only by an extension.
- **Cyclical adjustment — computed at the automotive gross-profit level, not on consolidated operating margin.** Autos trigger the core adjustment, but Tesla's consolidated margin has fallen for two reasons: vehicle price cuts, which the automotive gross margin captures, and, from 2025, a deliberate R&D build. The consolidated formula would add the build back as if it were cyclical; the gross-margin level keeps the pricing cycle and leaves the build in. Amount = (automotive gross margin ex credits − its own seven-year average) × automotive revenue, after tax. Interpretation for Yi to confirm.
- **Dilution pace:** none on file. Set it on broad equity compensation (RSUs, options, employee purchase plan), and show the CEO awards on a separate memo line in 3g-3 (the 2018 award's exercise and the 2025 award's restricted shares as tranches are earned — Reference Anchors), not inside the pace. Interpretation for Yi to confirm.

**Operating trend charts (added to the core 2b grid):**
- Automotive gross profit ex regulatory credits (margin on automotive revenue ex credits; set `secondary` to `none` and give the margin in `notes`), refund drawn as the one-time band.
- Energy revenue (YoY growth) and energy gross profit, refunds as one-time bands.
- Services & other revenue (YoY growth).
- Adjusted EBITDA (refund as one-time band).
- Capex (level, with the FY guide panel) and free cash flow.

**KPI grid** (module-defined, `TSLA_<PERIOD>_KPI_Trend_Data.json` with `table_unit` "NONE", rendered in TSLA1 per core 2b): deliveries (thousands; `fmt` `ratio`, suffix "K"), inventory days (`fmt` `days`), storage deployed (`fmt` `ratio`, suffix " GWh"), active FSD subscriptions (`fmt` `ratio`, suffix "M"). Five quarters from the Update's summary tables; `secondary` `yoy`.

**Valuation hook (for the universal valuation module):**
- Note under V1 that S&P's GAAP earnings include SpaceX and bitcoin marks and the tariff refunds, so trailing P/E moves with them.
- Note under V2 that most of Tesla's debt is non-recourse vehicle and energy ABS and a China working-capital facility.
- No module-specific ratios; "what's priced in" belongs to the BDC or SVC skills.

**Named durable franchises (Waymo/TPU precedent — track explicitly every quarter):**
- **Own franchises:** Model 3, Model Y, Cybertruck (scheduled to end), Semi, Cybercab, Roadster; FSD (Supervised / Unsupervised); Robotaxi service; Optimus; the AI chip program (AI5, AI6 — generations rotate, the program is durable); Cortex; Terafab; Megapack and Megablock; Powerwall; Supercharger network; Tesla Insurance; Gigafactories (Texas, Nevada, Fremont, Berlin, Shanghai) and Megafactories (Lathrop, Shanghai, Brookshire).
- **Counterparties:** SpaceX (including xAI and Grok), Samsung Foundry (Taylor), TSMC (Arizona), Panasonic Energy, LG Energy Solution, CATL.
- **Peers and cross-reads:** BYD, Xiaomi, Geely, GM, Ford, Rivian; Waymo, Zoox, Baidu Apollo Go; Figure, Unitree, UBTech; Fluence, Sungrow.
- **Runtime only:** FSD version numbers, Megapack generations, trim and price points, city names and campaign names rotate; capture them at runtime.
