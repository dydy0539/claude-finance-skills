# MiniMax (0100.HK) — Company-Specific Module

Read this module when analyzing results from MiniMax Group (stock short name MINIMAX-W; models: the M-series for text and coding, Hailuo for video, Speech and Music; consumer products: Talkie, Xingye, Hailuo AI), together with **`modules/model-lab.md`** (ML-0 to ML-11), which owns the generic model-lab mechanics, the loss-maker conventions for IOMA and ROIC, the burn definition and the valuation hook. This module carries only MiniMax's definitions, segment names, products, counterparties, claims, peers and seeds, each mapped to the ML-section it feeds. Every MM-section is written **inside** its ML-section — never as a second overlay.

**Mode: standard, not pre-revenue** (per `model-lab.md`). **Cadence: half-yearly** (interim to June 30, annual to December 31), with quarterly colour given on calls. The report compares a half with the same half a year earlier.

**What makes MiniMax different from Zhipu:** it began as a consumer-product company with most revenue from outside mainland China, it reports in US dollars, it sells four modalities, and its enterprise line overtook its consumer line only in the first half of 2026 — at a lower gross margin than the half before.

**Thesis pillars** (proposed by Claude on installation — Yi to prune or replace):

- **A. The open platform becomes the main engine and its run-rate converts.** Enterprise and developer revenue keeps compounding half on half, and the run-rates given on calls show up as recognized revenue (MM1, MM2).
- **B. Gross margin recovers.** The first-half 2026 dip against the second half of 2025 reverses as inference cost falls and the text share rises, as management said it would (MM3).
- **C. Consumer products hold as a second leg that pays its way.** Paying users and revenue per payer grow, the line's gross margin moves well above break-even, and marketing spend stays disciplined against much larger video competitors (MM4).
- **D. A multimodal frontier at a falling relative cost.** Text, video, speech and music releases keep their standing, and gross profit covers a rising share of R&D (MM5).
- **E. The funding chain holds.** Runway clears the 2027 convertible, proceeds go where stated, and further dilution is priced better than the last (MM7).

---

## Section Ownership Map — read first

| Topic | Owner | Everyone else |
|---|---|---|
| Documents, segment names, adjusted-loss definition, currency, calendar | **Definitions table** | cite, never restate |
| MiniMax-specific disclosure traps | **MM0** (adds rows to ML-0) | — |
| Open-platform revenue, quarterly path, run-rate log and conversion | **MM1** (inside ML-1; rows for core 3d) | — |
| Token volume, realized price, price ledger, modality mix, customer breadth | **MM2** (inside ML-2 / ML-8) | MM3 cites price |
| Gross margin by line and by half, tie-out, cost-to-serve claims | **MM3** (inside ML-3) | — |
| Consumer products: users, payers, revenue per payer, marketing efficiency, competition | **MM4** | 3j does not repeat product launches |
| Model release ledger by modality, standing, R&D and compute | **MM5** (inside ML-4 / ML-5 / ML-6) | ML-11 industry paragraph draws on it |
| Geographic mix, overseas exposure, regulation, content litigation | **MM6** (inside ML-10) | — |
| Cash use, runway, financing ledger, convertible, lock-ups, second listing | **MM7** (inside ML-7; core 3f / 3g render statements) | Dilution Notes add share math |
| Peer intake, attribution ledger, Zhipu spread | **MM8** (inside ML-9) | every section cites MM8 verdicts |
| Catch-all | **core 3j**, with MM9's prompts folded in | — |
| Bottom line | **MM10 replaces core Step 4** | — |
| Last-print numbers and dated events | **Reference Anchors** | never re-quoted inside sections |

---

## Reference Anchors — seeded Nov 20, 2026 from H1 2026 (six months to Jun 30, 2026; announced Aug 26, 2026) — RE-VERIFY every figure on the first full run

Source tags: **[Press]** press coverage of the interim results announcement — not yet checked against the HKEXnews document; **[Call-3P]** results-call content via press; **[Ann-3P]** an exchange announcement read through press coverage; **[Bg]** background from general knowledge, unverified; **(derived)** computed here. US$ millions unless stated.

**Seeding caveat.** No primary document was opened when this block was written. Treat every figure as provisional until the first "run earnings" pass reconciles it to the interim results announcement and interim report.

**Half-year arc:**

| | H1-25 | H2-25 (derived) | FY25 | H1-26 | YoY |
|---|---|---|---|---|---|
| Revenue | 30.4 | ≈48.6 | 79.0 (+159%) | 116.6 | +283.1% |
| Open platform and other AI-based enterprise services | 9.2 (30.3%) | — | — | 73.9 (63.4%) | +703.1% |
| AI-native products | ≈21.2 (69.7%) | — | ≈53.1 (67.2%; +143.4%) | 42.6 (36.6%) | +100.9% |
| Gross profit | ≈3.7 (derived) | ≈16.4 | 20.1 (+437.2%) | 20.8 | +464.8% |
| Gross margin | 12.1% | ≈33.8% | 25.4% | 17.9% | +5.8 pts YoY; ≈ −16 pts vs H2-25 |
| Cost of revenue | ≈26.7 (derived) | — | — | ≈95.8 (derived) | +258.1% |
| R&D | ≈124.3 (derived) | — | — | 296.9 | +138.8% |
| Net loss (IFRS) | ≈402 (derived) | — | 1,872 | 358 | narrowed 11.0% |
| Adjusted net loss | ≈138.7 (derived) | — | ≈251 | 293 | widened 111.2% |

- **Quarterly path:** Q2-26 revenue +81.8% on Q1-26 [Call-3P] → Q1 ≈41.4, Q2 ≈75.2 (derived).
- **Line margins:** AI-native products gross margin 4.7% [Press; basis unverified] → implied enterprise-line margin ≈25% (derived; depends on that figure). The enterprise-line margin was not found in coverage.
- **Derived ratios (H1-26):** R&D ÷ revenue 2.55x (H1-25 ≈4.1x); gross profit ÷ R&D ≈7.0%; incremental gross margin ≈19.9%; IOMA (adjusted net loss basis) ≈ −179% against an average adjusted net margin of ≈ −251% — converging on the ML Appendix scale, but far less so than Zhipu's seeded figure. The operating-loss basis has not been built yet.
- **Other lines:** selling and distribution expenses −17.9% YoY. Training-related cloud compute ≈79% of R&D [Press]. FY25 statutory loss was dominated by fair-value changes on pre-IPO instruments.
- **FY25:** more than 70% of revenue from international markets.

**Usage and run-rate** [Call-3P]:
- **Run-rate log seeds:** ARR above US$150M in February 2026 · ARR above US$800M in August 2026 at the then-current pace, about 80% enterprise and 20% consumer (a year earlier roughly 30 / 70). Q2-26 revenue annualized is ≈US$300M (derived), so the August figure implies the second half must run at well over twice the Q2 rate — this is the ML-1 test for the FY26 print.
- July 2026 token consumption 20x January's. Enterprise customers and developers above 2 million, ten times the end-2025 count. About 236 million cumulative individual users [Press; cumulative, definition unverified].

**Management claims to carry** [Call-3P]:
- Throughput per unit of compute on text models tripled over the two-plus months before the call; the M3.1 target is inference cost at about one-third of M3's launch level.
- Cost savings are to be split between lower prices (to grow token volume) and margin.
- Multimodal and voice carry higher margins than text today; a rising text share with falling inference cost is expected to lift the overall margin, with second-half margin improving and more room in 2027.
- Pricing may move from per-token toward task outcomes.
- Text-model training resources are about four times video-model training resources.

**Models** [Press / Bg]: M2.5 (February 2026), M2.7, **M3** (flagship, June 2026), M3.1 in validation; Hailuo video models; Speech and Music models; MiniMax Agent and coding products ("Harness products" in the July placement announcement). One sell-side note said no domestic state-of-the-art text model since M2.7 [Press].

**Financing ledger seeds** [Ann-3P]:

| Date | Instrument | Terms | Proceeds |
|---|---|---|---|
| Jan 9, 2026 | IPO, ≈29.2M Class A shares | HK$165; shares roughly doubled on day one | reported between ≈HK$4.6B and ≈HK$5.5B — take from the allotment results |
| Jul 10, 2026 | Placement, 35.6M new Class A shares, on the day the lock-up expired (≈153M shares, 48.9%, released) | HK$268, a 9.9% discount | gross ≈HK$9.54B |
| Jul 10, 2026 | Guaranteed convertible bonds due 2027, HK$6.5B | conversion HK$335 (+25% to the placing price); ≈19.4M shares (derived) | ≈HK$6.5B |

- **Coupon conflict:** the company announcement is reported as zero-coupon; one market report describes a 2.75% coupon and redemption at 102.75%. Take the terms from the announcement and offering circular. An issuer call at 120% of the conversion price after 20 trading days was also reported.
- About 80% of the July proceeds are for AI infrastructure and model R&D; the rest for global commercialization of products and working capital [Press]. New shares including conversion ≈55M, ≈17.5% of the pre-raise count [Press].
- Cash ≈1,323 at Jun 30, 2026, before the July raise [Press].
- The company has said it is exploring a STAR Market listing [Press].
- Share price [Press]: high HK$1,330 on Mar 18, 2026; low HK$186.2 on Jul 27, 2026; HK$292 on Sep 10, 2026.

**Other** [Bg; verify]: Cayman-incorporated with weighted voting rights; founder and CEO Yan Junjie, who said in July 2026 he would take no salary until AGI [Press]. Investors reported to include Alibaba, miHoYo, Tencent and the Abu Dhabi Investment Authority. A U.S. copyright suit by major film studios over Hailuo was filed in September 2025. Third-party estimates put ByteDance's Seedance above 80% and Kuaishou's Kling near 14% of the video-generation market [Press; basis unstated].

**Not found on seeding (log each as a disclosure gap until located):** enterprise-line gross margin; monthly actives and paying users by product; revenue by geography for H1-26; operating cash flow and capex; SBC; administrative expenses; top-customer concentration; price changes; any guidance.

---

## MiniMax Context

MiniMax builds text, video, speech and music models and sells them two ways: to consumers through its own apps (an AI-companion app sold as Talkie overseas and Xingye in China, and the Hailuo AI video tool, both on subscriptions and in-app purchases), and to enterprises and developers through an open platform billed mainly by usage. It listed in Hong Kong in January 2026. Until 2025 about two-thirds of revenue came from the consumer apps and most of it from outside mainland China. In the first half of 2026 the open platform grew eightfold and became the larger line. Gross margin is in the high teens, R&D is about two and a half times revenue, and the company raised about HK$16B in July 2026.

**What the market watches:** open-platform revenue and the run-rate behind it; gross margin and whether it recovers; consumer-product momentum; R&D and compute spend; dilution.

---

## MiniMax Reporting Structure — Definitions

| Item | Rule |
|---|---|
| **Must-have documents (extends core Step 0a)** | The **interim or annual results announcement** from HKEXnews (stock code 00100) — it carries the financial statements and management discussion. The later **interim / annual report** adds notes (SBC, commitments, geography; top customers and suppliers in the annual report only): use it if published. The company IR site is the first stop; HKEXnews is the fallback and the authority. |
| **Transcript** | Try the IR-site webcast replay or official transcript, then MarketScreener. The call may be in Mandarin with interpretation; a verbatim transcript in either language satisfies the requirement — quote management in English and mark it "(translated)". If none can be obtained, the core stop rule applies — tell Yi. Press call recaps never satisfy it. |
| **Out-of-cycle primary documents** | Placement and convertible announcements, use-of-proceeds updates, model-launch and price notices, any second-listing announcement. Read before each print. |
| **Currency** | Reports in US dollars under IFRS; shares and the convertible are in HK$. State the rate used for every conversion. Much revenue is earned overseas — note FX effects if disclosed. |
| **Segments** | Two revenue lines: **AI-native products** (consumer apps) and **open platform and other AI-based enterprise services**. Use the announcement's exact names. |
| **Adjusted net loss** | Company's non-IFRS measure. Record its reconciling items each print; build the adjusted **operating** loss per the ML Appendix. |
| **Periods** | H1 = six months to Jun 30; H2 = full year less H1 (derived). Quarterly figures given on calls are logged as management colour, labeled, and used to split a half only when stated explicitly. |
| **Guidance** | No numeric guidance found on seeding; directional margin commentary only. Core 3e records it and writes "n/a — not guided" for the tables. |

---

## MM0. MiniMax-Specific Disclosure Traps (adds to ML-0)

| Trap | Rule |
|---|---|
| **Margin up year on year, down half on half** | H1-26 gross margin rose against H1-25 and fell sharply against H2-25. Always show three columns: this half, the same half a year ago, and the half before. |
| **Run-rate stated "at the current pace"** | The August figure was one month's pace. Log the basis; test it in MM1. |
| **Consumer inference cost placement** | Free-user inference can sit in cost of revenue or in selling expenses. A reclassification moves gross margin without changing economics — check the policy note. |
| **"Users" figures** | The 236 million is cumulative. Use monthly actives and payers by product, or mark the row not disclosed. |
| **Statutory loss and pre-IPO instruments** | FY25's loss was mostly fair-value changes that ended at listing; H1-26 has a partial-period effect, and the convertible adds a new one from H2-26. Reconcile once in core 3b. |
| **Selling expenses falling while the consumer line doubles** | Either organic growth or under-investment against better-funded rivals. MM4 tests which. |
| **Quarterly numbers are not reported** | Q1 / Q2 splits derive from a growth rate said on the call. Label them derived. |

---

## MM1. Open-Platform Revenue and the Run-Rate Bridge (inside ML-1; rows for core 3d)

- **Rows supplied to core 3d (no second table):** open platform and other AI-based enterprise services; AI-native products; each with revenue, YoY, HoH (H2 derived), share of revenue, driver — announcement, driver — call.
- **Inside the open platform:** usage-billed API by modality (text, video, speech, music) vs subscriptions and coding or agent products vs other enterprise services, if split.
- **Run-rate log and conversion test:** per ML-1, from the two seeds. Split by enterprise and consumer where the run-rate was given that way, and compare with the split of recognized revenue.
- **Quarterly path:** carry the derived Q1 / Q2 figures and any later quarterly colour; a half whose growth came in its last months understates the exit rate and overstates what the average customer paid.

---

## MM2. Token Volume, Price, Modality Mix and Customer Breadth (inside ML-2 and ML-8)

- **Volume × price:** run the ML-2 decomposition on the open-platform line. Seeded token growth far exceeds revenue growth — realized price per token fell. Attribute it: price cuts passed through from efficiency gains (management's stated policy), a shift toward cheaper text tokens, or promotional pricing.
- **Modality mix:** text vs video vs speech vs music share of open-platform revenue. Management says the non-text modalities carry higher margin today; the mix therefore drives MM3.
- **Price ledger:** every MiniMax price change by model, with the efficiency claim behind it and competitors' moves within a month [3P]. Note any step toward outcome-based pricing, with the unit charged.
- **Breadth:** enterprise customers and developers, top-customer share, direct vs routing-platform and cloud-marketplace volume, domestic vs overseas developers. Two million accounts against the line's revenue is a small average ticket — ask what share of revenue the top accounts carry.
- **Distribution partners:** named integrations (voice infrastructure, device makers, coding tools) and whether any is a shareholder (ML-8).

---

## MM3. Gross Margin by Line and by Half (inside ML-3)

- **By-line table and tie-out** per ML-3, in three period columns (MM0). Obtain the enterprise-line margin from the announcement; do not rely on the derived figure in the anchors.
- **Three-way decomposition** twice: against the same half a year earlier and against the half before. For the sequential comparison, separate mix (enterprise overtaking consumer; text overtaking other modalities) from like-for-like line margins.
- **Recovery test (pillar B).** Management said second-half margin would improve. At the FY26 print: derived H2-26 gross margin against H1-26 and against H2-25; verdict **RECOVERED** (above H2-25) · **IMPROVING** (above H1-26, below H2-25) · **NOT RECOVERED**.
- **Efficiency claims as dated targets:** the throughput gain and the M3.1 cost target each predict a text-line margin gain or a price cut of matching size. Record which appeared.
- **Policy read:** management splits savings between price and margin. Track the split actually observed — if all of it goes to price, margin recovery depends on mix alone.

---

## MM4. Consumer Products — Does the Second Leg Pay Its Way?

| Metric | H0 | H-2 | YoY | Driver — announcement | Driver — call |
|---|---|---|---|---|---|
| AI-native products revenue | | | | | |
| — companion apps (Talkie / Xingye), if split | | | | | |
| — Hailuo AI and other tools, if split | | | | | |
| Monthly active users; paying users; payer conversion | | | | | |
| Revenue per paying user | | | | | |
| Line gross margin | | | | | |
| Selling and distribution expenses; % of line revenue | | | | | |

- **Unit economics:** line gross profit less selling and distribution expenses is the line's contribution — state it. A low-single-digit gross margin means consumer inference cost nearly equals revenue; the path up is cheaper inference (MM3) or higher revenue per payer.
- **Marketing efficiency test:** selling expenses per net new paying user, and line revenue growth against selling-expense growth. Falling spend with rising payers → organic; falling spend with stalling actives [3P app-intelligence] → harvesting.
- **Competition [3P]:** in video, the scale of ByteDance's and Kuaishou's tools; in companion apps, larger platforms' entries. Record MiniMax's rank and any share data with its basis.
- **Platform dependence:** app-store fees and policy actions, age-rating and safety rules for companion apps (also MM6).
- **Cross-subsidy read:** consumer apps supply usage data and a showcase for the models; if the line's contribution stays negative, say what it buys.

---

## MM5. Models, R&D and Compute (inside ML-4, ML-5 and ML-6)

- **Release ledger by modality** per ML-6: text and coding (M-series), video (Hailuo models), speech, music, agent products. Record standing a month after each release [3P] and time since the last category-leading release in each modality. Carry the sell-side observation about text standing as a claim to test, not a fact.
- **Breadth vs depth:** four modalities on one R&D budget. Compare R&D growth with the text-first labs'; note management's statement on how training resources divide between text and video.
- **R&D table** per ML-4: compute share of R&D, staff, SBC, frontier coverage, capitalization.
- **Compute sources and chip mix** per ML-5: owned vs leased vs purchased; where overseas inference runs; domestic-accelerator use and any export-control statement; commitments and prepayments. The July raise earmarks most proceeds for infrastructure — check for a move from purchased cloud toward dedicated clusters.
- **Roadmap claims on the ML-6 ladder:** next text flagship, next video model, outcome-priced agent products.

---

## MM6. Geography, Regulation and Litigation (inside ML-10)

- **Revenue by geography** (mainland China vs overseas, by line if given) and its direction; the open platform's growth may be shifting the mix toward China or toward overseas developers — find out which.
- **Overseas consumer exposure:** privacy, child-safety and app-store actions on companion apps; any market exit or age-gating.
- **Content and copyright litigation:** stage, jurisdictions, any reserve or disclosed exposure, and product changes made in response.
- **Export controls and model-access rules** affecting overseas compute or overseas customers; China filings for domestic products.
- **Listing structure:** weighted-voting-rights conditions; lock-up schedule.

---

## MM7. Funding Chain, Convertible and Dilution (inside ML-7)

- **Total cash use, liquidity and runway** per ML-7, before and after the debt wall. The convertible falls due in 2027: state the conversion price against the share price at the report date; treat it as debt unless in the money; note the issuer call terms.
- **Financing ledger:** extend the anchors' table; resolve the coupon conflict from the announcement; add use-of-proceeds progress.
- **Raise timing:** the placement was launched on the lock-up expiry date at a discount, after a steep fall from the March high. Record management's stated reason and the share-price path since.
- **Second listing:** stage of any STAR Market plan from primary filings only.
- **Cash-interest and FX:** interest income on the cash pile and FX on HK$ proceeds held by a US-dollar reporter.

---

## MM8. Cross-Examination — Peers, Outside Data and Attribution Test (inside ML-9)

**Intake:** Zhipu's same-half announcement (required; `zhipu.md`); Alibaba, Baidu and Tencent AI and cloud commentary; ByteDance and Kuaishou video-generation disclosures and estimates [3P]; Moonshot, DeepSeek and StepFun pricing and releases [3P]; routing-platform token share, independent benchmark indices and app-intelligence data for Talkie, Xingye and Hailuo [3P].

**MiniMax-specific standing claims** (added to the five in ML-9):
1. **"The margin dip is text mix and will reverse in the second half"** (blame on mix, with a dated promise) → MM3 decomposition and the recovery test.
2. **"Inference cost is falling by multiples"** (credit) → text-line margin or price moves of matching size; Zhipu and platform peers reporting similar gains (MARKET) or not.
3. **"Enterprise demand is the new driver"** (credit) → run-rate conversion (MM1); top accounts' revenue, not only account counts; peers' API growth in the same months.
4. **"Consumer growth is organic"** (credit) → MM4 marketing-efficiency test and third-party actives.
5. **"Adjusted loss doubled because of investment in models"** (blame on timing) → R&D compute growth with releases on the MM5 ledger; compare with Zhipu's R&D growth in the same half.

**Zhipu spread:** the ML-9 table, plus enterprise-line gross margin against Zhipu's cloud API margin, R&D ÷ revenue, and the ratio of the latest run-rate to the last half's annualized revenue for each (labeled run-rate).

---

## MM9. MiniMax-Specific Prompts for the Core 3j Sweep

Fold into the single 3j list. Items with an owner above are not repeated.

- **Founder and governance:** the CEO's pay pledge and any related equity grants; executive and research-lead changes; voting-control changes.
- **Other income:** grants, compute credits from cloud partners (and whether the partner is a shareholder), interest income.
- **Fair-value lines:** investments held, the convertible's embedded option, any remaining pre-IPO instruments.
- **Investor marks:** listed holders that mark their MiniMax stake through earnings — context only.
- **M&A and strategic investments.**
- **Tax.**
- **Subsequent events** between period-end and the report date.
- **Anything new** that none of MM1–MM8 covers; if it recurs, propose a section.

If none surface, write "no MiniMax-specific overlay items this half."

---

## MM10. MiniMax-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

**Scoring rubric:**

| Pillar | [+] | [~] | [-] |
|---|---|---|---|
| A. Open-platform engine | Last run-rate converted at ≈1.0 or better; strong half-on-half growth; breadth widening | Growth strong but conversion well below 1.0, or concentrated | Line flat or down half on half; run-rate no longer disclosed |
| B. Margin recovery | Recovery test RECOVERED; like-for-like line margins up | IMPROVING, or up on mix only | NOT RECOVERED; enterprise-line margin falling |
| C. Consumer leg | Payers and revenue per payer up; line contribution improving | Revenue up but contribution flat; actives soft [3P] | Revenue or payers down; contribution worsening |
| D. Frontier at falling relative cost | A category-leading release in at least one modality in the half; frontier coverage rising | On-time releases with slipping standing | No frontier release in two halves in the main revenue modality |
| E. Funding | Runway clears the convertible; no discounted raise | Runway depends on conversion or a second listing | A further discounted raise; conversion out of reach near maturity |

**Verdict table:** one row per pillar — verdict, one line of evidence, section reference — followed by modifier rows for attribution (MM8) and regulation and litigation (MM6), and the ML-11 scoreboard rows.

**Composite rule:** all [+] → thesis intact and strengthening; one [~] → intact with a named watch item; two or more [~] → unproven, name what the next half must show; any [-] → challenged on that dimension, and the close is reframed around it.

**Close (2–3 sentences):** the composite outcome; the single number that most tests the thesis next half (normally: second-half gross margin, then the revenue the latest run-rate requires); the ML-11 industry-signals paragraph follows the close.

---

## MiniMax Dilution & Share-Count Notes

- **Sources:** placement shares, shares issuable on the convertible, employee equity. Diluted equals basic in loss periods, so add an **if-converted, fully-diluted memo count** to core 3g's bridge.
- **Share classes:** economic share count covers all classes; voting control is a separate line.
- **SBC** as a % of revenue and of R&D each half.
- **Lock-up history and large-holder sales:** dates and sizes only.
- **Verdict framing:** revenue and gross profit per fully-diluted share, half on half.

---

## Appendix: Conventions, Chart Additions, Valuation Hook & Durable Franchises

- **IOMA, ROIC, cash flow, valuation:** per `model-lab.md` Appendix, with no MiniMax exception. Half-year periods, US dollars.
- **Trend-chart additions (core Step 2b):** the two revenue lines and adjusted net loss per the ML Appendix; KPI grid of gross margin by line, R&D ÷ revenue and compute as a % of R&D once three halves are in hand; add paying users and revenue per payer if disclosed for three periods. History comes from the prospectus track record and the FY25 annual results announcement.
- **Valuation hook:** per the ML Appendix; compare with Zhipu on the same ratios.
- **Named durable franchises (track explicitly every print):** the M-series text and coding models, Hailuo (model and app), MiniMax Speech, MiniMax Music, Talkie, Xingye, MiniMax Agent, the open platform. Version numbers, plan names and benchmark names rotate — capture at runtime.

---

## Source-Attribution Discipline

Core Source Discipline applies. Numbers and management language come from the HKEXnews announcements, the interim / annual report and a verbatim transcript; the two driver columns are filled only from those, 5–10 words each, or "not disclosed". Press coverage — the source of today's anchors — is permitted only as labeled third-party context and must be replaced by primary figures on the first run. Peer and outside data appear only in MM8, MM4's competition row and MM6, tagged with source and period.
