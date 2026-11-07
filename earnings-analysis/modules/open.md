# Opendoor Technologies (OPEN) — Company-Specific Module

Read this module when analyzing Opendoor earnings. It extends the core earnings-analysis skill around Yi's five stated priorities: (1) **1P market development and penetration**, (2) **ancillary services**, (3) **3P development**, (4) **house inventory clearing speed** and (5) **house purchase speed** — OD1 to OD5, in that order — plus a sixth he added in Nov 2026: **whether Opendoor buys and sells homes more efficiently through the housing cycle**, read as per-home cost (total and when sold) falling over time, Carvana-GPU-style (OD6a, with the velocity charts in OD4f).

**Organizing principles.**
- **Volume is not penetration.** Coverage went from 50 markets to the whole contiguous US during 2025, so a share or acquisition gain can come from a bigger map, from depth in existing markets, or from paying more for homes. Strip coverage first, then test whether the volume was earned or bought (OD1, OD5).
- **Speed is tested with roll-forwards, not adjectives.** Purchases tie contracts → closes → backlog; clearing ties inventory in → sold → aged. Every print gets both tests, and the aged-inventory percentage is read with its ramp distortion removed (OD4, OD5).
- **Speed and spread are one decision.** Opendoor can buy faster by offering more and sell faster by cutting price. A speed gain only counts if contribution per home holds (OD6).
- **Efficiency is cost per home, read through price, mix and the ramp.** Each cost is divided by what drives it (homes bought, homes sold, homes held, transactions); price-scaled lines are read as % of revenue or % of inventory; and every cost read is paired with adjusted gross profit per home, so a cost fall bought with price is not credited (OD6a). The trend is the evidence: charts, not single quarters.
- **Adjacent and 3P claims are claims until they show up in dollars.** Opendoor reports one segment and does not split revenue by service. Attach rates, licensing counts and "scheduled" closings are progress markers, not monetization (OD2, OD3).
- **Management attributions are hypotheses.** Market blame and product credit are tested against housing data and Offerpad with the claim-check method (OD8).

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table and interpretive point is written **once**, in its owning section; every other section cites it by ID ("per OD4").

| Topic | Owner | Everyone else |
|---|---|---|
| 1P / 3P / adjacent definitions, CNML treatment, KPI definitions, stage ladders, guidance cadence | **Definitions table** | cite the rule, never restate it |
| Coverage, market share, product reach (Cash Offer vs CNML mix), lead channels feeding 1P, penetration-quality verdict | **OD1** | OD3 cites channel rows |
| Title / escrow, mortgage, brokerage, insurance / warranty — service ledger, attach, monetization | **OD2** | OD6 cites the per-home effect |
| Non-inventory businesses and the agent / partner channel — 3P ledger, capital-light share | **OD3** | — |
| Inventory roll-forward, aging vs market, inventory composition, months of supply, turnover, cohort sell-through, IVA as a markdown signal, clearing verdict; the **velocity & carrying-cost chart grid** (OD4f) | **OD4** (core 3f keeps the inventory $ line, unread) | OD6 cites IVA; OD6a cites the carrying-cost ratios |
| Purchases, contracts, backlog, fall-out, funnel speed, reported TTM cost per acquisition, purchase-speed verdict | **OD5** | OD1 cites volume |
| Contribution-profit bridge, CP per home, contribution after inventory financing, CNML margin effect, spreads | **OD6** (core 3b slot) | OD11 scores it |
| **Per-home cost chart grid** — operating cost per transaction, marketing per home purchased, selling / holding / cost when sold per home sold, carrying cost per home held, total cost per transaction, adjusted GP per home; cost-efficiency verdict | **OD6a** (renders after OD6) | OD5 cites marketing per home; OD11 scores it |
| Guidance annotations, commitments, re-framing log, disclosure fades, credibility | **OD7** (annotates core 3e) | — |
| Housing data, Offerpad, attribution ledger, relative spreads | **OD8** | every section cites OD8 verdicts |
| Asset-backed debt, equity in the financed pool, liquidity, converts, buyback, SBC and dilution | **OD9** (annotates core 3f / 3g) | — |
| Catch-all / bottom line | **core 3j** with OD10's prompts / **OD11 replaces core Step 4** | — |
| IOMA and ROIC conventions (render in core 3c), 2b chart additions, valuation hook, named franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Reference Anchors — last updated Q3 2026 (quarter to Sep 30, 2026; reported Nov 5, 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Source tags: **[PR]** earnings release (8-K Ex. 99.1; titled "Open House" since 2026); **[10-Q]**; **[Co]** company pages outside SEC filings — accountable.opendoor.com, the help center, the Opendoor blog (company-published but unaudited; the Accountable page itself says its figures are estimates); **[Call]** none seeded — the first run must add call items from the primary transcript (MarketScreener); **[3P]** third-party, labeled; **(derived)** computed here.

**Quarterly arc** [PR unless tagged]:

| Quarter | Revenue $M | Homes purchased | Homes sold | Inventory homes / $M (period end) | Under contract to purchase (period end) | % listed >120 days (buybox market) | Adj GM | Contribution profit $M (CM) | CP per home sold | Adj EBITDA $M |
|---|---|---|---|---|---|---|---|---|---|---|
| Q2-25 | 1,567 | 1,757 | 4,299 | 4,538 / 1,530 | 393 | 36% | 8.6% | 69 (4.4%) | $16K | 23 |
| Q3-25 | 915 | 1,169 | 2,568 | 3,139 / 1,053 | 526 | 51% | 7.0% | 20 (2.2%) | $8K | (33) |
| Q4-25 | 736 | 1,706 | 1,978 | 2,867 / 925 | 710 | 33% | 6.1% | 7 (1.0%) | $4K | (43) |
| Q1-26 | 720 | 2,474 | 1,921 | 3,420 / 1,139 | 1,939 | 10% (33%) | 9.3% | 32 (4.4%) | $17K | (31) |
| Q2-26 | 883 | 4,378 | 2,339 | 5,459 / 1,845 | 2,310 | 9% (27%) | 10.3% | 51 (5.8%) | $22K | (4) |
| Q3-26 | 1,022 | 4,865 | 2,728 | 7,596 / 2,568 | 1,780 ($620M [10-Q]) | 18% (30%) | 7.8% | 34 (3.3%) | $12K | (31) |

FY25: revenue $4,371M, homes purchased 8,241, sold 11,791, CP $150M (3.4%), Adj EBITDA $(83)M. FY24: revenue $5,153M, purchased 14,684, sold 13,593 [PR Q4-25]. Q1-25: purchased 3,609, sold 2,946, inventory 7,080 / $2,362M, under contract 1,051 [PR Q1-26]. Q4-24: purchased 2,951, sold 2,822, inventory 6,417 / $2,159M [PR Q4-25].

**Q3-26 detail** [PR / 10-Q]:
- GAAP gross profit $38M (3.7%) after a $53M current-period IVA on homes still in inventory (Q2-26 $14M; Q3-25 $15M); prior-period IVA on homes sold $(11)M. Adjusted GP $80M. Direct selling costs $35M; resale-cohort holding costs $11M ($4M current + $7M prior).
- Opex: S,M&O $80M; G&A $121M (includes $78M of market-condition RSU expense); T&D $24M. Fixed operating expense $37M (Q2-26 $35M; Q1-26 $33M; Q4-25 $35M; Q3-25 $37M). Advertising and other marketing $5M (Q2-26 $5M, for 6,908 contracts [PR Q2]). Operations $15M.
- Loss from operations $(187)M; property-financing interest $34M (Q2-26 $24M; Q3-25 $23M); net loss $(218)M; adjusted net loss $(66)M.
- SBC: market-condition RSUs $96M (Q2-26 100 · Q1-26 105 · Q4-25 89 · Q3-25 14); other SBC $12M (19 · 15 · 16 · 13). Q4-25 net loss includes a $933M loss on extinguishment of debt.
- Revenue per home sold +5% YoY; cost of revenue per home sold +5% ex-IVA on unsold homes; gross profit "partially offset by higher gross profit from adjacent services" — no dollar figure [10-Q].
- TTM marketing expense per acquired home $2.8K (from $6.5K); TTM operations expense per acquired home $4.0K (from $6.3K) [PR]. Earlier basis: operations expense per acquisition close $3.0K (Q2-26), $5.0K (Q1-26), $8.4K (Q2-25) [PR Q2].
- Inventory composition [10-Q Note 2]: work in progress $650M · listed for sale $1,527M · under contract for sale $391M (Dec-25: $249M · $484M · $192M); valuation allowance $63M (Dec-25 $20M).
- Market share: signed acquisitions ≈ **0.56%** of the addressable US market vs 0.13% in Q3-25 — release says ≈4.4×; the stated figures compute to ≈4.3× (derived). First disclosure seen: Q3-26.
- "Cash Now, More Later accounted for more Q3 purchases than all products combined in Q3-25" [PR] → CNML > 1,169 homes, i.e. >24% of Q3-26 purchases (derived lower bound). Cash Plus (CNML's earlier name) was 35% of weekly volume at the Q4-25 print [PR Q4-25].
- Mortgage originations "up more than 400% QoQ" [PR]; mortgage loans held for sale originated $24M YTD-26 [10-Q cash flow].
- Housing backdrop [10-Q MD&A]: existing-home sales ≈4M SAAR (30-year low); prices ≈flat YoY at Sep-26; 30-year mortgage rate from the mid-6% range to above 7% by end-September; delistings at the highest Q3 level in Opendoor's history; the Fed raised rates again in Sep 2026.

**Derived seeds (computed here — re-derive at runtime):**
- Inventory roll-forward (begin + purchased − sold = end) ties exactly in Q4-25, Q1-26, Q2-26 and Q3-26.
- Purchased ÷ sold: 0.46 (Q3-25) · 0.86 · 1.29 · 1.87 · 1.78 (Q3-26). Months of supply (period-end homes ÷ quarterly sales × 3): 3.7 · 4.3 · 5.3 · 7.0 · 8.4.
- Inventory cost per home: ≈$336K (Q3-25) · $323K · $333K · $338K · $338K. Average purchase price under contract ≈$348K (Q3-26). Revenue per home sold ≈$375K (Q3-26) vs $356K.
- Inventory turnover (annualized COGS ÷ average inventory): ≈1.8× Q3-26 vs ≈2.6× Q3-25.

**Prior-year history for the OD4f / OD6a charts' YoY rows** [PR Q3-25 Ex. 99.2 five-quarter tables; >120-day % from the Q3-25 release highlights table] — Q3-24 · Q4-24 · Q1-25 · Q2-25 ($M unless stated):
- Revenue 1,377 · 1,084 · 1,153 · 1,567. Adjusted GP 99 · 75 · 100 · 135. Direct selling costs 32 · 23 · 29 · 43. Resale-cohort holding costs 15 · 14 · 17 · 23. Total GAAP holding costs 20 · 21 · 21 · 16 (Q3-25 12).
- Advertising and other marketing 15 · 24 · 24 · 7. Operations 18 · 17 · 16 · 15. Fixed operating expense 52 · 43 · 39 · 31. Property-financing interest 30 · 28 · 29 · 29.
- Homes purchased 3,504 · 2,951 · 3,609 · 1,757; sold 3,615 · 2,822 · 2,946 · 4,299; in inventory at period end 6,288 · 6,417 · 7,080 · 4,538 (6,399 at the start of Q3-24); inventory $ at period end 2,145 · 2,159 · 2,362 · 1,530 (Q2-24 balance not staged).
- % of listed homes on market >120 days 23% · 46% · 27% · 36%.
- The rolling files `OPEN_Q3_2026_UnitCost_Trend_Data.json` and `OPEN_Q3_2026_Velocity_Trend_Data.json` carry all nine quarters (Q3-24 to Q3-26) in an `inputs` block — start the next run from them.

**OD6a / OD4f derived seeds, Q3-25 → Q3-26 (re-derive at runtime):**
- Operating cost per transaction $15.0K · 15.5 · 14.6 · 8.0 · **7.5**; marketing per home purchased $6.0K · 5.3 · 7.7 · 1.1 · **1.0**.
- Selling cost per home sold $10.9K · 11.6 · 12.0 · 12.4 · **12.8** (3.1% · 3.1 · 3.2 · 3.3 · **3.4%** of revenue; Q3-24 2.3%); resale-cohort holding per home sold $6.2K · 7.6 · 6.2 · 4.7 · **4.0**; cost when sold $17.1K · 19.2 · 18.2 · 17.1 · **16.9** (4.8% · 5.2 · 4.9 · 4.5 · **4.5%** of revenue).
- Carrying cost per home held per quarter $9.1K · 10.3 · 9.5 · 8.1 · **8.1**; total cost per transaction $31.8K · 30.1 · 26.6 · 17.7 · **19.1** (Q3-24 $23.5K); adjusted GP per home sold $24.9K · 22.8 · 34.9 · 38.9 · **29.3**.
- Turnover, homes basis 2.7× · 2.6 · 2.4 · 2.1 · **1.7×** (Q2-25 3.0×); homes sold ÷ opening inventory 57% · 63 · 67 · 68 · **50%**; financing cost ÷ average inventory (annualized) 7.1% · 8.5 · 7.4 · 6.4 · **6.2%** (Q4-24 5.2%); holding cost ÷ average inventory 3.7% · 4.0 · 4.3 · 3.2 · **3.4%**.
- Current-period IVA ÷ period-end inventory: 1.4% (Q3-25) · 1.0% · 0.8% · 0.8% · **2.1%** (Q3-26).
- Contract fall-out: Q2-26 6,908 signed − 4,378 closed − 371 backlog build = ≈2,159 not closed (≈31% of signed); Q1-26 ">5,000" signed − 2,474 − 1,229 = >1,297 (≈26% at 5,000). Q3-26 gross contracts not in the release; net contracts (closed + Δbacklog) ≈4,335. RE-VERIFY that "acquisition contracts" and "homes under contract to purchase" use the same unit.
- Backlog days (period-end under contract ÷ daily purchases): ≈48 (Q2-26) → ≈34 (Q3-26).
- Contribution after property financing (CP − property-financing interest): $(3)M (Q3-25) · $27M (Q2-26) · **$0M** (Q3-26).
- Annualized purchases ÷ ≈4M existing-home sales ≈0.49% national (Q3-26) — sits just under the company's 0.56% addressable share, consistent with a buybox smaller than the national market.
- Weighted shares 949.5M vs 741.9M (+28% YoY) [10-Q].

**Guidance path** [PR]:

| Quarter | Revenue guide | Actual | Contribution guide | Actual | Adj EBITDA guide | Actual |
|---|---|---|---|---|---|---|
| Q4-25 | — | 736 | — | 1.0% | loss "high $40Ms to mid $50Ms" [3P, Q3-25 call] | (43) — better |
| Q1-26 | ≈−10% QoQ (≈$662M) | 720 — above | exit Q1 at the highest CM since Q2-24 | March CM above any quarter since Q2-24 — met | loss low-to-mid $30Ms | (31) — in range |
| Q2-26 | ≈+25% QoQ (≈$900M) | 883 — slightly below | CM in the middle of the 5–7% range | 5.8% — in line | breakeven ± a few $M | (4) — in line |
| Q3-26 | ≥+20% YoY (≥$1,098M) | 1,022 (+12%) — **missed** | CP more than double YoY (>$40M); CM ≈4–4.5% | $34M; 3.3% — **missed both** | not given; SBC ≈$110M | (31); SBC $108M |
| Q4-26 | ≥+40% YoY (≥≈$1,030M) | — | CP to decline QoQ (focus on "moving homes") | — | loss $70–85M; SBC ≈$90M | — |

Acquisitions are never guided; the release points to accountable.opendoor.com. **Standing goal:** Adjusted Net Income positive by end-2026 on a twelve-month go-forward basis — first set at Q4-25; Q3-26 release says "currently behind but we intend to catch up". Q1-26 release added Adj EBITDA profitable on a twelve-month go-forward basis starting Q2-26; Q2-26 repeated it; not restated in the Q3-26 release (RE-VERIFY on the call). Contribution margin "targeted range" 5–7% [PR Q1-26].

**Coverage and products** [as tagged]: 50 markets at the start of 2025 → nationwide across the contiguous US by end-2025 "through one or more of our product offerings, including cash and Cash Now, More Later offers" [10-Q]. In some newer areas sellers self-assess with photos in the Key app because in-person walkthroughs are not yet offered; named core metros (Texas, Phoenix, Atlanta, Florida, Charlotte, Raleigh-Durham, Denver, Nashville, Minneapolis–St. Paul) plus recent areas Seattle, Baltimore, Philadelphia, Chicago [Co help center]. ≈200 MLS datasets, >100 brokerage regions integrated [3P, citing management, Mar 2026]. Over 313,000 transactions since founding [10-Q]. Products: **Cash Offer** (full price at close; close in as few as 21 days or up to 60 days out; variable service charge) and **Cash Now, More Later** (formerly Cash Plus: upfront cash at close plus a share of resale proceeds above a set threshold; service charge on the upfront amount) [Co help center].

**Channels and 3P** [as tagged]: lead partnerships with Zillow, Realtor.com and Redfin let sellers request an Opendoor offer; homebuilder and agent channels named as lead sources; re-engagement of registered sellers [10-Q]. RealScout integration (May 19, 2026) puts Opendoor cash and CNML offers inside the agent workflow; agents reportedly earn a 1–2% bonus commission at Opendoor's purchase plus a standard commission at resale, and stay listing agent of record [3P HousingWire — RE-VERIFY on Opendoor's agent pages]. Four-step plan includes "move to direct-to-consumer relationships" and "expand the product suite" [PR Q4-25].

**Adjacent services** [as tagged]: suite = title insurance, escrow, mortgage, real estate brokerage [10-Q]. **Opendoor Home Loans** launched Q1-26 [10-Q]: Colorado first, expected to finance over half of scheduled resale closes there; Texas launched ≈six weeks before Aug 4, 2026, nearly one in five scheduled resale closes; FHA, VA and ARM products shipping [PR Q2]; licensure in ≈35–40 states targeted by year-end [3P, Q2 call]. **Doma**: closing and escrow operations announced Mar 31, 2026 [Co blog]; acquired Jul 20, 2026 for $10M cash (goodwill $4M, intangibles $6M), including the right to participate in Fannie Mae's Title Acceptance Program (no lender's title policy on eligible refinances) [10-Q]. **Mainstay National Title LLC**: 25% equity-method interest (Apr 2025), title and escrow for institutional customers [10-Q]. Insurance and warranty: planned, no dates [3P, Q3-25 call].

**Accountable page** [Co, as of Oct 31, 2026]: weekly acquisition contracts +13% WoW (no series in page text); relative clearance 8% better than MLS for the week ending Oct 24; resale closes of escrow QTD chart; Oct–Nov 2026 product updates are AI tooling and buyer / seller experience features. Contracts ran >500 a week with ≈700 in the peak week before the Q2-26 print [3P, Q2 call].

**Capital and shares** [10-Q unless tagged]: cash $910M + restricted $98M; asset-backed debt $2,016M current + $348M non-current (non-recourse to the company beyond limited guarantees); total ABS capacity $7.45B, of which $5.1B undrawn **and uncommitted**; committed capacity $1.6B ($572M senior revolving, $725M senior term, $350M mezzanine — RE-VERIFY how this maps to drawn balances); mezzanine at ≈12.1–12.5%. Restricted cash fell $241M YTD as "improved inventory health" let homes be financed closer to maximum advance rates. Converts: 2030-A $62M, 7.00%, conversion $1.57, convertible through Dec 31, 2026; 2030-B $650M, 0.00%, conversion $4.71, issued Aug 2026 with capped calls ($52M; cap $6.98; ≈138M shares); 2026 Notes repaid $135M on Aug 15, 2026. Buyback: board authorization Aug 2026 (size not stated); 45.27M shares at $3.49 ($158M + $3M costs) in privately negotiated trades through an intermediary. Shares outstanding 929.2M (Sep 30) / 930.2M (Oct 29); equity $592M (Dec-25 $1,005M). CEO make-whole: $15M cash + $15M RSUs, vested nine months after the Sep 2025 start. India subsidiary closed Q2-26 (≈150 employees) [10-Q].

**People**: Kaz Nejatian, CEO since Sep 2025 ("Opendoor 2.0"); Christy Schwartz, CFO; Vu Tran, first chief AI officer (Q2-26) [3P]. RE-VERIFY board chair at runtime.

**Calendar**: Q4-26 print ≈ late Feb 2027 (RE-VERIFY) — the ANI-positive-run-rate deadline falls in it, and it is the first YoY against an Opendoor 2.0 quarter. 2030-A conversion window open through YE-26.

---

## OPEN Context

Opendoor is an iBuyer: it makes cash offers on homes, takes them into inventory (1P), renovates and resells them on the open market, and earns the spread plus a service charge. Since September 2025 ("Opendoor 2.0") the strategy is volume first: coverage across the Lower 48, cheaper customer acquisition through software and AI, a capital-light 1P product (Cash Now, More Later) that shares resale upside with the seller, an agent channel, and adjacent services (title, escrow, mortgage) attached to each transaction.

**Why this module exists:** the business is a spread-and-velocity machine financed with non-recourse inventory debt. Revenue lags purchases by one to two quarters, aged inventory turns into markdowns, and every acquisition surge either proves the pricing engine or loads the balance sheet with homes bought too dear. The quarterly questions: **is Opendoor buying faster and deeper on terms the resale market will clear at a profit, and are services and 3P turning a spread business into a transaction platform?**

---

## OPEN Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (OPEN) | Owner |
|---|---|---|
| **Fiscal calendar / segments** | Calendar year; reports ≈ late Feb, early May, early Aug, early Nov. **One operating and reportable segment**; segment measure = consolidated net loss; the 10-Q segment table splits expenses (direct selling, holding, marketing, operations, fixed opex, SBC). Core 3d renders one line — "single reportable segment; activity split per OD2 / OD3". | — |
| **1P** | Opendoor takes title to the home and carries it in real estate inventory. **Both Cash Offer and CNML are 1P.** | OD1 |
| **Cash Now, More Later (CNML)** | 1P purchase with part of the price deferred: upfront cash at close, plus a share of resale proceeds above a threshold. The remittance to the original seller is booked in **cost of revenue at resale**, net of the service fee and recoverable costs [10-Q]. "Capital-light" here means less cash at risk per home, **not** off-balance-sheet — never count CNML as 3P. | OD1 / OD6 |
| **3P** | Activity where Opendoor does **not** own the home: (i) monetization without inventory — agent referral or brokerage on non-Opendoor homes, third-party title / escrow (Doma refinance closings, Mainstay institutional), mortgages on non-Opendoor homes or refinances; (ii) third-party **channels** that feed 1P — portals (Zillow, Realtor.com, Redfin), agents (RealScout), homebuilders. Channel rows measure lead flow; only (i) is 3P revenue. | OD3 |
| **Adjacent services** | Title insurance, escrow, mortgage, real estate brokerage (company term). Revenue recognized outside home sales; the cost of delivering them sits in cost of revenue. No dollar split in the release — RE-VERIFY whether the 10-Q revenue note disaggregates. On Opendoor's own homes these are OD2; on third-party transactions OD3. | OD2 / OD3 |
| **Homes purchased / sold** | Acquisition closings / resale closings in the period. Home-sale revenue is recognized at close of escrow. | OD5 / OD4 |
| **Acquisition contracts** | Purchase contracts signed in the period (release counts: Q1-26 >5,000; Q2-26 6,908). Not a standing KPI — given when management chooses. | OD5 |
| **Homes under contract to purchase** | Period-end backlog of signed, not-yet-closed purchases; the 10-Q gives the aggregate price ("purchase commitments"). | OD5 |
| **% "on the market" >120 days** | Share of **listed** homes on market more than 120 days from initial listing, at period end. Comparator: the broader MLS market filtered to Opendoor's **buybox** (market, price range, home type, location, year built, lot size). | OD4 |
| **Relative clearance vs MLS** | Weekly figure on the Accountable page [Co]; definition not published — RE-VERIFY before quoting. | OD4 |
| **Signed-acquisition market share** | Signed acquisitions ÷ home-selling activity in the **addressable** US market (company estimate; first seen Q3-26). The denominator moves with coverage and the buybox. | OD1 |
| **Spread** | Total discount to Opendoor's home valuation at offer, less the Opendoor service fee [10-Q]. Not disclosed numerically; "tailored spreads" = tighter on fast-reselling homes, wider on slow ones. | OD6 |
| **Adjusted gross profit** | GAAP gross profit + current-period IVA (homes still held) − prior-period IVA (booked earlier on homes sold now). It assigns markdowns to the quarter the home sells. | OD6 |
| **Contribution profit (CP) / margin** | Adjusted GP − direct selling costs (commissions, external title and escrow, transfer taxes) − resale-cohort holding costs (current and prior periods). Per home sold = CP ÷ homes sold. Excludes all interest. | OD6 |
| **IVA** | Inventory valuation adjustment to net realizable value; never reversed. Current-period = on homes still in inventory; prior-period = released when those homes sell. | OD4 / OD6 |
| **Fixed opex / operations / marketing** | Fixed operating expense: costs not tied to volume (leadership, finance, tech, HR, legal, rent, software). Operations: variable workforce costs. Marketing per acquired home: **TTM** basis since Q3-26 (Q2-26 used per acquisition close, quarterly). | OD5 / OD7 |
| **Inventory composition** | 10-Q Note 2: work in progress (pre-listing renovation), listed for sale, under contract for sale. | OD4 |
| **Coverage tiers** | **Legacy**: the 50 markets live at the start of 2025, with local in-person operations. **Expansion**: Lower-48 coverage added in late 2025; may rely on self-assessment through the Key app. Opendoor reports neither tier separately — ask, and log the gap. | OD1 |
| **Product stage ladder** (OD2 / OD3) | **P0 Announced** → **P1 Live** (launched; licensed in ≥1 state) → **P2 Attaching** (usage or attach metric disclosed and rising in two consecutive prints) → **P3 Monetizing** (revenue, gross profit or per-home contribution disclosed) → **P4 Material** (≥10% of gross profit, or a disclosed per-home lift ≥$2K, at national scale). Credit only on primary disclosure. A metric missing for two prints = **FADED** (logged in OD7c) and the item drops back one stage. | OD2 / OD3 |
| **Guidance cadence** | Release: next-quarter revenue (growth % or QoQ), contribution profit or margin (often directional), Adj EBITDA range, SBC; standing ANI goal. No acquisition, EPS, opex or share-count guide. | OD7 / core 3e |
| **Document set** | 8-K Ex. 99.1 "Open House" release (carries the KPI tables and reconciliations — the release is the shareholder-letter equivalent); 10-Q (inventory composition, purchase commitments, debt capacity, segment table, adjacent-services and coverage language, acquisitions); transcript; accountable.opendoor.com snapshot taken on the print date [Co]. | — |

---

## OD1. 1P Market Development & Penetration (Yi's priority 1)

**(a) Penetration dashboard (owned here):**

| Metric | This Q | Prior Q | Prior-Year Q | Notes |
|---|---|---|---|---|
| Coverage — markets / states / Lower-48 share; buybox changes | | | | 10-Q "Geographic Footprint" |
| Signed-acquisition market share (company) | | | | denominator rule below |
| Homes purchased, annualized ÷ US existing-home sales (derived) | | | | cross-check on the company share |
| Acquisition mix by coverage tier (legacy / expansion) | | | | not disclosed so far — ask |
| Product reach — CNML share of purchases; Cash Offer share | | | | any disclosed form |
| Lead channels — direct / re-engaged sellers / portals / agents / homebuilders (share of contracts) | | | | channel rows per OD3b |
| In-person vs self-assessed acquisitions | | | | not disclosed — ask |
| Resale presence — homes listed or sold in expansion areas | | | | proves a market, not just coverage |

**(b) Share decomposition (owned here).** Share = depth × reach. Coverage changes move the denominator: Q3-25's 0.13% may have been measured on a smaller addressable market than Q3-26's 0.56% — **RE-VERIFY whether the prior-year figure is restated on the current national buybox**. If not, the YoY multiple overstates depth: label it "coverage-inflated". From Q4-26 the comparison is coverage-stable (national in both periods). Always show the derived national share next to the company share; if the two diverge sharply, ask management for the addressable-market definition.

**(c) Coverage-tier ladder.** For each tier, credit one stage on disclosed evidence: **G0 Covered** (offers available) → **G1 Acquiring** (purchases disclosed or described with numbers) → **G2 Reselling** (resale closes, clearing at or better than the buybox market per OD4) → **G3 Operated** (in-person assessments, renovation network, adjacent services licensed) → **G4 Profitable** (CP per home in line with legacy). Legacy markets start at G4-history; expansion defaults to **G0** until management gives tier-level numbers. A tier with acquisitions but no resale evidence is **inventory risk, not penetration**.

**(d) Penetration-quality verdict (one per quarter):**
- **EARNED** — share up; CP per home of recent cohorts flat or up (OD6); marketing per acquired home falling; IVA on recent cohorts not rising (OD4).
- **COVERAGE-ONLY** — share up mainly through new geography or a wider buybox, with no depth evidence in legacy markets.
- **BOUGHT** — share up with CP per home down, current-period IVA rising, or higher agent bonuses or price concessions cited — Opendoor offered more to win the seller.
- **LOST** — share down.

**Reads:**
- **CNML mix is the product-reach lever.** A rising CNML share widens the funnel (sellers who want more than a cash offer) but caps per-home upside and defers part of the price into COGS (OD6). Log every CNML datapoint here; its margin effect is OD6's.
- **A wider buybox is a risk choice.** Older homes, larger lots or new price bands raise renovation and resale risk; a buybox change recorded here is a watch item for OD4's aging and OD6's IVA.
- **Penetration in a shrinking market** (existing-home sales at a 30-year low) is easier to win and harder to resell — weight G2 evidence above share.

---

## OD2. Ancillary Services (Yi's priority 2)

**(a) Service ledger (owned here — one row per service, scored every print, never deleted):**

| # | Service | Launched / acquired | Licensing / footprint | Attach or usage metric — latest · prior | Target | $ disclosure | Stage (P0–P4) |
|---|---|---|---|---|---|---|---|
| S1 | Title insurance & escrow on Opendoor transactions | long-standing | | | | none — "adjacent services" GP qualitatively | |
| S2 | Closing & escrow from Doma (refinance closings; Fannie Mae Title Acceptance Program) | announced Mar 31, 2026; closed Jul 20, 2026 | | | | — | |
| S3 | Opendoor Home Loans — mortgage for Opendoor resale buyers | Q1-26 (Colorado), Texas mid-2026; FHA / VA / ARM | ≈35–40 states targeted by YE-26 [3P] | share of **funded** resale closes | CO >50% of scheduled | HFS originations $ (10-Q cash flow) | |
| S4 | Real estate brokerage | | | | | | |
| S5 | Insurance, warranty (planned) | — | | | | | P0 |

S2 and the Mainstay title JV serve third-party transactions; their monetization rows live in OD3a, and S2 is kept here only for platform milestones (licences, integration into Opendoor's own closings).

**(b) Attach rules (owned here):**
- **Scheduled ≠ funded.** Management quotes "share of scheduled closes"; credit only funded loans or closed transactions. Cross-check: mortgage HFS originated $ (10-Q cash flow) ÷ (homes sold × average resale price) = **dollar attach** (derived). Through Q3-26 originations were $24M year-to-date against ≈$2.6B of revenue.
- **Attach on a small base flatters.** A ">400% QoQ" growth rate off a launch quarter is P1 evidence, not P2. Require an attach rate on a stated denominator.
- **Per-home lift.** Credit adjacent services in OD6 only when management quantifies gross profit per home or the 10-Q gives a revenue line. The 10-Q's qualitative "higher gross profit from adjacent services" is logged each quarter as direction only.
- **Licensing is capacity, not usage.** Count states licensed (S3) against states where Opendoor resells homes; a licence without resale volume adds nothing.

**(c) Reads:**
- **Mortgage attach is a resale-velocity tool as much as a revenue line.** A captive lender can pre-approve buyers of Opendoor homes and shorten resale time — test it in OD4 (buyer financing fall-through, days to close on resale) rather than taking it as margin.
- **Mortgage adds balance-sheet and compliance risk** (loans held for sale, repurchase exposure, CFPB oversight). Track HFS balances and any repurchase reserve in OD9.
- **Doma + Title Acceptance Program** is a refinance-closing product: it monetizes third-party lenders' transactions, not Opendoor's homes. Score its revenue in OD3; here it counts only as closing infrastructure.

---

## OD3. 3P Development (Yi's priority 3)

**(a) 3P monetization ledger — no inventory (owned here):**

| # | 3P business | Since | Economics (as disclosed) | KPI — latest · prior | $ disclosure | Stage (P0–P4) |
|---|---|---|---|---|---|---|
| T1 | Third-party closing / escrow — Doma refinance closings (Title Acceptance Program) | Jul 2026 | | closings, lender clients | | |
| T2 | Institutional title & escrow — Mainstay National Title (25% equity-method JV) | Apr 2025 | equity-method income | | | |
| T3 | Mortgage on non-Opendoor homes / refinances | | | | | |
| T4 | Brokerage or agent referral on homes Opendoor does not buy (sellers who decline the offer) | | referral fee | | | |
| T5 | Other capital-light offerings (marketplace, listing, data or software sold to agents) | | | | | |

**(b) 3P channels feeding 1P (owned here — lead flow only, no revenue):**

| Channel | Since | Terms (as disclosed) | Share of contracts or leads — latest · prior | Cost per acquisition signal |
|---|---|---|---|---|
| Portals — Zillow, Realtor.com, Redfin ("request an offer") | long-standing | | | |
| Agents — RealScout integration; agent bonus 1–2% at purchase + standard commission at resale [3P] | May 2026 | | | agent bonus per home (RE-VERIFY where it is booked — likely capitalized acquisition cost, i.e. in COGS) |
| Homebuilders (trade-in) | | | | |

**(c) Capital-light share (derived, owned here).** Share of gross profit (or revenue) from T1–T5 plus OD2's adjacent services. Not computable while Opendoor discloses no split — write "not disclosed" and ask. **Rule: a quarter in which management calls the model "platform" or "capital-light" without this split is logged in OD7c.**

**Reads:**
- **The agent channel buys reach at a price.** A 1–2% bonus at purchase is a cost of acquisition that does not appear in "marketing per acquired home". Compare all-in acquisition cost (marketing + operations + agent bonus) before crediting lower marketing per home (OD5c).
- **The Q4-25 plan said "move to direct-to-consumer relationships"** while the agent channel was relaunched in May 2026. Record the stated mix strategy each print; a rising agent share is a strategy change to log in OD7c, not a contradiction to score.
- **3P is where valuation optionality sits** (Appendix): it earns fees without inventory risk. Until T1–T5 carry numbers, value Opendoor as a 1P spread business.

---

## OD4. House Inventory Clearing Speed (Yi's priority 4)

**(a) Clearing dashboard (owned here):**

| Metric | This Q | Prior Q | Prior-Year Q | Notes |
|---|---|---|---|---|
| Homes sold; revenue per home sold | | | | |
| Homes in inventory and $ (period end); cost per home (derived) | | | | |
| % listed >120 days — Opendoor vs buybox-filtered market; spread (pts) | | | | the headline aging test |
| Aged homes, count (derived: listed homes × % >120 days; listed homes ≈ listed-for-sale $ ÷ cost per home) | | | | ramp-proof aging |
| Inventory composition — WIP / listed / under contract for sale ($, % of total) | | | | |
| Inventory turnover, $ basis (annualized COGS ÷ average inventory) | | | | homes-basis turnover, sold ÷ opening inventory, months of supply and the >120-day % are charted in (f), not repeated here |
| Current-period IVA ÷ period-end inventory | | | | forward-markdown signal |
| Days in possession; relative clearance vs MLS; resale closes QTD [Co] | | | | when disclosed |

Core 3a decomposes revenue growth as homes sold × revenue per home sold, citing these rows rather than repeating them.

**(b) Roll-forward test (every print).** Beginning homes + homes purchased − homes sold = ending homes. It has tied exactly every quarter from Q4-25 to Q3-26. A residual means homes left inventory without a sale (bulk disposals, transfers, CNML structure changes) — flag it and ask.

**(c) Ramp-distortion rule (owned here).** During an acquisition ramp, newly listed homes enlarge the denominator of the >120-day percentage, so the percentage falls even if old homes are not selling. Therefore: (1) always show the aged **count**; (2) a percentage that **rises while purchases rise** is a genuine slowdown — Q3-26 went 9% → 18% while purchases rose 11% QoQ; (3) once purchases slow, expect the percentage to rise mechanically as the ramp cohort ages — compare against the buybox market before scoring.

**(d) Cohort sell-through ledger.** Management cites acquisition cohorts ("October cohort selling at twice the velocity", "over 80% of October homes sold"). Log each claim with cohort, % sold by date, margin claim, and source. **Rule: a cohort claim without a % sold or a margin number is qualitative and does not move the verdict.** A cohort cited in one print and dropped in the next is a disclosure fade (OD7c).

**(e) Clearing verdict (one per quarter):**
- **FASTER** — aged count down or flat with purchases up; Opendoor's >120-day % at least 10 pts better than the buybox market; homes sold ÷ opening inventory up YoY (turnover too, once purchases ≈ sales — see (f)); current-period IVA ÷ inventory flat or down.
- **HOLDING** — mixed signals, or speed improving only through price (see the read below).
- **SLOWING** — aged count up faster than inventory, or the gap to the market narrowing, or IVA ÷ inventory rising — Q3-26 provisional: **SLOWING** (aged share doubled; IVA ratio 0.8% → 2.1%; turnover ≈1.8× vs ≈2.6×), against a market that also slowed (mortgage rates above 7%, record Q3 delistings).

**(f) Velocity & carrying-cost trend grid (Yi's request, Nov 2026 — renders directly under the (a) dashboard).** Six charts from a rolling file `OPEN_<PERIOD>_Velocity_Trend_Data.json` (`"currency": "NONE"`, `"table_unit": "x, %, months"`), rendered with the core script (`scripts/trend_charts.py --md`). Window: the five quarters Q-4 to Q0, no guide column (Opendoor guides none of these). Every item uses `"secondary": "delta"`, so the row under each chart is the change vs the same quarter a year earlier (pts for percentages). The verdict in (e) and the reads cite these charts; the bars are not re-narrated.

| # | Chart | Formula (derived from the release tables) | `fmt` | Better when |
|---|---|---|---|---|
| V1 | Inventory turnover (homes) | homes sold × 4 ÷ average of opening and closing homes in inventory; implied days = 365 ÷ turnover (in the notes) | `ratio` | higher |
| V2 | Homes sold ÷ opening inventory | homes sold in the quarter ÷ homes in inventory at its start | `pct` | higher |
| V3 | Listed homes on market >120 days | as reported, period end; buybox-market % in the notes | `pct` | lower |
| V4 | Months of supply | period-end homes ÷ quarterly homes sold × 3 | `ratio`, suffix " mo" | lower |
| V5 | Financing cost ÷ inventory | property-financing interest × 4 ÷ average inventory $ | `pct` | lower |
| V6 | Holding cost ÷ inventory | total GAAP holding costs × 4 ÷ average inventory $ | `pct` | lower |

- **Data:** the release's five-quarter tables (inventory roll-forward, key metrics, the Adj EBITDA reconciliation for property financing, the holding-cost timing footnote for total GAAP holding costs). Carry the prior file's `inputs` block forward (nine quarters, so every column has a prior-year value), append the new quarter, drop the oldest, and check the new release's comparative columns for recasts per core 2b. Never estimate a missing quarter — chart it "n/a".
- **Ramp rule for V1 and V4 (extends (c)):** while homes purchased exceed homes sold, average inventory swells with homes still in renovation, so turnover falls and months of supply rises mechanically. Read velocity from V2 and V3 first; credit V1 / V4 only when purchased ÷ sold is near 1 or falling. List purchased ÷ sold by quarter in V1's notes.
- **V5 is rate × leverage.** It falls when the benchmark rate falls, when the mezzanine layer shrinks or when less of each home is financed (CNML). Name the driver from the 10-Q debt note before crediting it as efficiency; a fall driven only by SOFR is the market, not Opendoor.
- **V5 and V6 feed OD6a's carrying-cost read;** OD6a cites them rather than restating them.

**Reads:**
- **Speed bought with price is not speed.** "Moving homes" through price cuts shows up as lower CP per home and prior-period IVA released into the quarter (OD6). Pair every FASTER call with OD6's CP per home; FASTER with CP per home down = **cleared at a cost** — say so.
- **Current-period IVA is next quarter's contribution headwind:** it is added back to adjusted GP now and subtracted when the homes sell (Definitions). A jump in it (Q3-26 $53M) predicts weaker CP on the next resale cohorts — check the next print's prior-period IVA line.
- **Under contract for sale ÷ inventory is the near-term revenue pipeline** (Sep-26 15% vs 21% at Dec-25). Compare it with the revenue guide.
- **Seasonality:** spring and summer clear fastest; Q4 and Q1 slowest. Compare aging with the same quarter of prior years, not only QoQ.

---

## OD5. House Purchase Speed (Yi's priority 5)

**(a) Acquisition velocity table (owned here):**

| Metric | This Q | Prior Q | Prior-Year Q | Notes |
|---|---|---|---|---|
| Homes purchased; QoQ and YoY | | | | |
| Acquisition contracts signed (when disclosed) | | | | |
| Weekly contract run-rate — latest, peak, WoW [Co / Call] | | | | Accountable snapshot on the print date |
| Homes under contract to purchase (period end) and $; average price (derived) | | | | 10-Q purchase commitments |
| Net contracts = purchased + Δbacklog (derived) | | | | when gross contracts are not given |
| Contract fall-out = signed − purchased − Δbacklog (derived; % of signed) | | | | cancellations and failed inspections |
| Backlog days = period-end backlog ÷ daily purchases (derived) | | | | contract-to-close proxy |
| Purchased ÷ sold | | | | >1 = inventory building |
| TTM marketing and operations expense per acquired home | | | | |
| Agent bonus cost (OD3b) | | | | quarterly marketing ÷ homes purchased is charted in OD6a (chart C2); cite it, do not restate |

**(b) Funnel speed (owned here):** offer-request volume, time to offer, offer-to-contract conversion, contract-to-close days, and the share closing at the 21-day minimum. Most are not disclosed — record any number management gives with its definition and log the rest as asked / not given.

**(c) Rules:**
- **Contracts lead purchases by roughly one month; purchases lead sales by one to two quarters.** A falling backlog (Q3-26: 2,310 → 1,780) with rising purchases means the quarter drew down its pipeline; next quarter's purchases need a higher contract rate to hold.
- **Fall-out is a quality signal.** A rising fall-out rate means more sellers walk after inspection or repricing — either the initial offer was optimistic or the re-trade after assessment is harsh. Track it alongside OD8's customer-complaint and regulatory prompts.
- **Per-home cost falls mechanically in a ramp.** TTM marketing per acquired home divides a mostly fixed budget by a surging count; also show marketing per **signed contract** and absolute marketing dollars. Credit efficiency only if absolute spend is flat or down **and** all-in cost per home (OD3b) is down. The same test, generalized to every per-home cost, is OD6a rule 2.

**(d) Purchase-speed verdict (one per quarter):** **ACCELERATING** (net contracts and purchases up QoQ, backlog stable or up) · **STEADY** · **DECELERATING** (net contracts down, or backlog drawn down without a seasonal reason). Attach the quality tag from OD1d — **earned** or **bought** — because speed bought with tighter spreads is the classic iBuyer failure mode.

---

## OD6. Unit Economics & Spread (complement — pending Yi's pruning review; renders in the core 3b slot)

| Line | This Q | Prior Q | Prior-Year Q | Notes |
|---|---|---|---|---|
| Revenue; GAAP gross profit and margin | | | | |
| + Current-period IVA / − prior-period IVA | | | | OD4 reads the trend |
| Adjusted gross profit and margin | | | | |
| − Direct selling costs; − resale-cohort holding costs (current / prior) | | | | |
| **Contribution profit; CM; CP per home sold** | | | | vs 5–7% target range |
| Property-financing interest | | | | below CP |
| **Contribution after property financing** (derived) | | | | the levered unit economics |
| CNML share of homes sold (when disclosed); seller remittance $ (if the 10-Q gives it) | | | | |
| Adjusted EBITDA; fixed opex; operations; marketing | | | | operating leverage in $; the per-home view is OD6a |

**Reads:**
- **CP excludes interest, but the homes are 90%+ debt-financed** (OD9). Contribution after property financing is the per-period proxy for whether resale spreads cover the cost of carrying the book. It is a mismatch by design (interest is on all inventory, CP on homes sold) — read the direction across quarters, not the level.
- **CNML caps the upside and moves part of the price into COGS.** A rising CNML mix lowers gross profit per home on rising-price resales and raises it on falling ones (the seller shares the upside, Opendoor keeps the floor). Compare CNML-heavy quarters' CP per home with the price backdrop before scoring.
- **Spread is the lever behind OD1 and OD5.** Management describes it ("tailored", "comparable spreads") but never quantifies it. Record the wording verbatim each print in OD7c; infer direction only from CP per home on new cohorts and IVA.
- **Reconcile adjusted GP to GAAP every print.** A widening gap (Q3-26: $80M vs $38M) means markdowns are being parked on unsold homes; it must be released into adjusted GP when they sell.

---

## OD6a. Per-Home Cost Tracker (Yi's request, Nov 2026 — renders directly after OD6)

**Question owned here:** does Opendoor buy, hold and sell each home more cheaply over time, whatever the housing market does? Yi wants per-home cost — total, and when sold — trending down, read like Carvana's GPU. The charts carry the evidence; the trend matters more than any one quarter.

**(a) Chart grid.** Nine charts from a rolling file `OPEN_<PERIOD>_UnitCost_Trend_Data.json` (`"currency": "USD"`, `"unit": "K"` — values in $ thousands per home), rendered with the core script (`scripts/trend_charts.py --md`). Window: the five quarters Q-4 to Q0, no guide column. Each item's `secondary` field sets the row under the chart.

| # | Chart (`id`) | Formula — $M inputs from the release tables, × 1,000 | Denominator logic | Row under the chart |
|---|---|---|---|---|
| C0 | Revenue per home sold (`revenue`) | revenue ÷ homes sold | price backdrop and the denominator of the % of revenue rows; includes adjacent-service revenue | YoY growth |
| C1 | Operating cost per transaction (`opcost_tx`) | (advertising & other marketing + operations + fixed operating expense) ÷ (homes purchased + homes sold) | overhead serves both sides of the trade | YoY growth |
| C2 | Marketing per home purchased (`mkt_buy`) | advertising & other marketing ÷ homes purchased | marketing buys acquisitions | YoY growth |
| C3 | Selling cost per home sold (`sell_home`) | direct selling costs ÷ homes sold | commissions, outside title / escrow, transfer taxes scale with price | **% of revenue** (the price-neutral read) |
| C4 | Holding cost per home sold (`hold_home`) | resale-cohort holding costs ÷ homes sold | days-held proxy for the homes that sold | % of revenue |
| C5 | Cost when sold (`when_sold`) | (direct selling + resale-cohort holding) ÷ homes sold | Yi's "cost when sold" | % of revenue |
| C6 | Carrying cost per home held, per quarter (`carry_held`) | (total GAAP holding costs + property-financing interest) ÷ average homes in inventory | cost of owning a home for a quarter, sold or not; the % of inventory versions are OD4f V5 / V6 | YoY growth |
| C7 | Total cost per transaction (`total_tx`) | (direct selling + total GAAP holding + marketing + operations + fixed opex + property-financing interest) ÷ (homes purchased + homes sold) | Yi's "total cost"; excludes purchase price, renovation (inside cost of revenue, never disclosed) and SBC | YoY growth |
| C8 | Adjusted gross profit per home sold (`agp_home`) | adjusted gross profit ÷ homes sold | the check on every cost read (rule 5) | margin (= adjusted gross margin) |

Item settings: C0 `role: "revenue"`; C1, C2, C6, C7 `role: "cost"` with `"secondary": "yoy"`; C3–C5 `role: "cost"` (default % of revenue row against C0); C8 `role: "profit"`. Keep `basis` subtitles to a few words; formulas and caveats go in `notes`.

**(b) Data.** Source Discipline applies — every input comes from the release's five-quarter tables: segment information (marketing, operations, fixed opex), the contribution-profit reconciliation (selling, resale-cohort holding), the holding-cost timing footnote (total GAAP holding), the Adj EBITDA reconciliation (property financing) and the inventory roll-forward (homes purchased, sold, held). Start from the prior file's `inputs` block (nine quarters, so every column has a prior-year value), append the new quarter, drop the oldest, re-derive every chart, and check the release's comparative columns for recasts per core 2b. A missing quarter is "n/a", never estimated. Renovation cost and the purchase spread are not disclosed: say so once here, never proxy them.

**(c) Reading rules (owned here):**
1. **Match the denominator to the driver.** Marketing per home bought; overhead per transaction; selling and cohort holding per home sold; carrying cost per home held. Never divide the whole cost base by homes sold during a ramp — that is why C7 is per transaction.
2. **A per-unit fall is efficiency only when absolute dollars grow slower than the units.** Check the $M behind C1 and C2: flat or falling dollars over rising volume is efficiency; dollars rising nearly as fast as volume is not. When purchases swing hard, confirm on a trailing-four-quarter basis (TTM cost ÷ TTM transactions) before crediting a single quarter's drop.
3. **Price-scaled lines are read in % of revenue or % of inventory, not $.** C3–C5 use the % of revenue row; C6 is read with OD4f V5 / V6. A $ rise that only tracks C0 is not a cost increase.
4. **Strip the known mix effects before scoring C3 and C5.** (i) CNML resales pay an outside listing commission that the seller bears through a smaller remittance in cost of revenue — a rising CNML share lifts C3 with no efficiency loss; (ii) national expansion adds states with transfer taxes; (iii) moving title and escrow in-house (OD2) lowers the outside fees inside C3; (iv) direct-to-buyer sales and Opendoor mortgages should lower buyer-agent commissions — the efficiency claim this line can test. Name the dominant effect when management gives the mix; otherwise call the C3 move ambiguous.
5. **Pair every cost read with C8.** Costs per home down while adjusted GP per home also falls by more than the saving = **cheaper but bought with price** (the same logic as OD4's "cleared at a cost"). Holding cost per home sold falling alongside deeper price cuts is the classic case.
6. **Ramp effects:** C1, C2 and C7 fall mechanically when transactions surge on a fixed base; C4 falls when the homes sold are young. Expect partial reversal when purchases normalize — compare with the same quarter a year earlier, and with two years earlier from the `inputs` block when the prior year was itself abnormal.

**(d) Cost-efficiency verdict (one per quarter; scored in OD11):**
- **IMPROVING** — C1 down YoY and passing rule 2; C5 as % of revenue flat or down after rule 4; C6 (or OD4f V5 + V6) flat or down; C8 not down by more than the per-home saving.
- **FLAT** — mixed: one of C1, C5, C6 up, or the gains are ramp-only.
- **DETERIORATING** — two of C1, C5 and C6 up YoY.
- Tag **"bought with price"** when rule 5 trips, whatever the verdict.
- **Q3-26 provisional: IMPROVING** — C1 halved YoY ($15.0K → $7.5K) on flat dollars ($56M → $57M) while transactions doubled; C5 4.8% → 4.5% of revenue; C6 $9.1K → $8.1K; C8 $24.9K → $29.3K YoY (but $38.9K → $29.3K QoQ — watch rule 5 next print). Two-year caveat: C3 rose from 2.3% of revenue (Q3-24) to 3.4%, and V5 sits above its Q4-24 level (5.2% vs 6.2%).

**Reads:**
- **Overhead is where the AI / headcount story shows up first** (C1, C2); **the resale side (C3–C5) is where price, mix and market show up.** A durable improvement needs both, so the bottom line weighs C5 and C7 more heavily than C1 once the ramp normalizes.
- **Carrying cost (C6, V5, V6) is the bridge to OD6's contribution after financing:** faster turns cut it per home sold, cheaper or smaller financing cuts it per home held. Read which one moved.
- **Report two-year context when the prior year is abnormal.** Q3-25 was a liquidation quarter (inventory run down); Q3-24 is the more normal comparison for 2026 prints — the `inputs` block holds it.

---

## OD7. Guidance, Commitments & Credibility (annotates core 3e)

**(a) Guidance annotations — extra rows in the core 3e table:** contribution profit / margin direction (verbatim when qualitative); SBC guide split into market-condition RSUs vs other when given; a **guide-position column** (above / in / below range, or met / missed for floors and directional guides) with a rolling four-quarter record (seed in Reference Anchors: Q1-26 above, Q2-26 in line, **Q3-26 missed revenue, CP and CM**). Revenue "at least" guides are floors: plot the floor as a point and label it.

**(b) Commitments ledger:**

| # | Commitment (verbatim where possible) | Made | Due | Measurable test | Status | Ref |
|---|---|---|---|---|---|---|
| 1 | Adjusted Net Income positive by end-2026, twelve-month go-forward basis | Q4-25 | Q4-26 | Q4-26 run-rate and the forward framing given at the Q4-26 print | "currently behind" (Q3-26) | core 3b |
| 2 | Adj EBITDA profitable on a twelve-month go-forward basis, starting Q2-26 | Q1-26 | from Q2-26 | trailing and guided Adj EBITDA | Q3 −$31M, Q4 guide −$70–85M | core 3e |
| 3 | Contribution margin in the 5–7% targeted range | Q1-26 | ongoing | quarterly CM | Q2 5.8%; Q3 3.3% | OD6 |
| 4 | Mortgage licensure in ≈35–40 states by YE-26 | Q2-26 [3P] | YE-26 | state count | | OD2 |
| 5 | Insurance and warranty added to the suite | Q3-25 [3P] | open | launch | P0 | OD2 |
| 6 | "Move to direct-to-consumer relationships"; "expand the product suite" | Q4-25 | open | channel mix (OD3b); ledger stages | | OD3 |

Add new commitments as they are made.

**(c) Re-framing and disclosure-fade log.** Record when the yardstick moves instead of the result. Seed: operations cost moved from quarterly "per acquisition close" (Q2-26) to TTM "per acquired home" (Q3-26); signed-acquisition market share introduced in Q3-26; "Inventory Health" index cited in Q2-26 without a definition; Cash Plus renamed CNML and its share given as % of weekly volume once (Q4-25), then only qualitatively; acquisition-contract counts given in Q1-26 and Q2-26, absent from the Q3-26 release; acquisitions never guided (Accountable page instead); Adj EBITDA go-forward-profitability language absent from the Q3-26 release; adjacent-services gross profit described but never quantified. Each re-frame counts as negative unless it comes with better disclosure.

**(d) "Temporary" clocks.** Any headwind labeled temporary, seasonal or market-driven ("difficult market", "rates") gets a clock: first cited, expected roll-off, quarters elapsed. **Still cited after three consecutive quarters → reclassified as structural in this report.**

**(e) Credibility score:** commitments due this quarter met vs missed, plus the guide-position record, rolling four quarters.

---

## OD8. Cross-Examination — Housing Market, Peers & Attribution Test

Apply the **claim-check skill's method** to Opendoor's standing claims every print: turn each claim into a testable prediction, gather housing and peer evidence, size-check it, give a verdict. For a new "why did Opendoor perform this way" question, run claim-check in full. This section owns all peer and market data and all attribution verdicts.

**(a) Intake (extends core Step 0):**

| Source | Role | Status | Timing vs OPEN | Basis |
|---|---|---|---|---|
| Offerpad (OPAD) release and call | The only listed iBuyer peer: acquisitions, sales, inventory, aging, contribution | Required | reports around OPEN (early Nov / Feb / May / Aug) | homes; % of inventory aged; contribution margin |
| NAR existing-home sales; new listings, delistings, days on market, price cuts (Redfin, Zillow, Realtor.com data) | Market velocity and pricing | Required [3P] | monthly | units; median DOM |
| Freddie Mac PMMS / MBA rates | Rate backdrop | [3P] | weekly | |
| Case-Shiller / FHFA HPI | Price trend in Opendoor's core metros | Optional [3P] | lagged two months | |
| Zillow (Zillow Home Loans attach), Rocket (`rkt.md` — Redfin portal) | Adjacent-services and portal comparators | Optional | | attach; leads |
| Carvana (`cvna.md`) | Cross-industry analog: e-commerce resale velocity, reconditioning, ABS-funded inventory | Optional | | |

Fetch each peer's own release or use what Yi supplies; label stale cells **"stale — [period]"** and mark verdicts provisional.

**(b) Crosswalk — check before comparing.** Offerpad's aged-inventory and margin definitions differ from Opendoor's; MLS "days on market" resets on relist in some feeds; Opendoor's market comparator is buybox-filtered. **Rule: compare directions and gaps, never levels.**

**(c) Attribution ledger — one row per driver Opendoor cites:**

| Opendoor claim | Credit / blame | If true, we should see… | Market evidence | Peer evidence | Size check | Verdict |
|---|---|---|---|---|---|---|

**Standing claims (Q3-26 provisional verdicts in brackets):**
1. **Acquisition growth comes from product, software and lower friction — not from paying more** (credit) → purchases up with CP per home of new cohorts flat; Offerpad acquisitions flat. *[UNVERIFIED — CP per home fell $22K → $12K while purchases rose; separate cohort effect from market before judging.]*
2. **Opendoor resells faster than the market** (credit) → >120-day gap vs buybox market holding; aged count not rising. *[PARTLY — 18% vs 30%, but the gap narrowed from 18 pts to 12 pts and the aged share doubled.]*
3. **Q4 contribution decline is the difficult market** (blame) → rates, delistings and Offerpad margins show the same pressure. *[Carry — test when Offerpad reports.]*
4. **Operating leverage from AI** (credit) → fixed opex flat and operations dollars flat while volume rises. *[PARTLY — fixed opex $33–37M a quarter over the past year; operations $12M → $15M on 4× purchases; per-home figures inflated by the ramp, per OD5c.]*
5. **Mortgage and closing services improve unit economics** (credit) → adjacent GP disclosed, or CP per home lift. *[UNVERIFIABLE — no dollar disclosure.]*
6. **Inventory health is a leading indicator of forward margin** (credit; CFO, Q1-26 [3P]) → healthy Q2 aging → Q3 margin at guide. *[NOT CORROBORATED — Q2 aging 9% preceded a Q3 CM miss (3.3% vs 4–4.5%).]*

**Verdict scale — blame claims:** **INDUSTRY** · **ABSORBABLE → EXECUTION GAP** (Offerpad or the market faced it but held) · **OPEN-SPECIFIC** · **UNVERIFIABLE** (carry; never default to "external"). **Credit claims:** **CORROBORATED** · **PARTLY** · **NOT CORROBORATED**. **Recurring-excuse rule:** the same external driver cited in three consecutive quarters without corroboration → OPEN-SPECIFIC.

**(d) Relative-spread table:**

| Spread (same basis) | This Q | Prior Q | 4Q trend |
|---|---|---|---|
| Opendoor purchases YoY − Offerpad acquisitions YoY | | | |
| Opendoor >120-day % − buybox market % (pts) | | | |
| Opendoor aged % − Offerpad aged % (pts, direction only) | | | |
| Opendoor CM Δ − Offerpad CM Δ (bps) | | | |
| Opendoor homes sold YoY − existing-home sales YoY | | | |

**Read:** a spread that improves because the peer or the market deteriorates is not improvement — say so.

---

## OD9. Inventory Financing, Liquidity & Dilution (annotations to core 3f / 3g)

**(a) Core 3f extra rows** (core keeps the inventory $ line; OD4 reads it): restricted cash; asset-backed debt current / non-current; total ABS capacity, committed capacity, **undrawn uncommitted capacity**; mezzanine share of ABS; **net equity in the financed pool** = inventory + restricted cash − ABS debt (derived; and as % of inventory); ABS ÷ inventory (effective advance); convertible notes by series; mortgage loans held for sale; equity; tangible equity (derived).

**(b) Core 3g treatment (owned here).** Operating cash flow is dominated by inventory: it falls when Opendoor buys and rises when it sells, so core FCF is **"n/m for an inventory-funded iBuyer — see OD9"**. Report OCF, OCF excluding the change in real estate inventory (derived), net ABS draws, and use **adjusted net loss as the cash-burn proxy** (it already deducts interest). Capital allocation: buyback, convert issuance and repayment, capped calls, equity issuance (ATM).

**(c) Share count.** Weighted shares; shares outstanding; market-condition RSUs (CEO and executive awards — expensed $96–105M a quarter in 2026); conversion shares from 2030-A (≈40M at $1.57) and 2030-B (≈138M at $4.71, capped-call protected to $6.98); buyback shares retired. Net dilution read per core 3g.

**Reads:**
- **The equity layer under the inventory is thin.** Net equity in the pool was ≈$300M against $2.6B of inventory at Sep-26 (derived), and advance rates are near their maximum. A 5% markdown on the book is ≈$130M — read IVA (OD4) against this cushion, not against total equity.
- **Undrawn capacity is uncommitted.** Growth funding depends on lenders choosing to advance; record any facility added, extended, committed or cut, and any change in advance rates or mezzanine pricing. Committed capacity shrinking while inventory grows is a hard flag.
- **Buyback while inventory and losses grow** (Aug 2026: $158M at $3.49, alongside the $650M convert) is a capital-allocation choice to record verbatim with management's rationale; it reduced the cash cushion behind the inventory.
- **Market-condition RSUs** are excluded from adjusted metrics but are real dilution when they vest; track vesting triggers and shares delivered.

---

## OD10. OPEN-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate catch-all. Items with an owner elsewhere are not repeated.

- **Regulatory and legal:** FTC or state actions on offer transparency or fees (prior FTC settlement, 2022); CFPB matters at the mortgage or title units; brokerage licensing; class actions.
- **Corporate actions:** acquisitions (Doma-type tuck-ins), new financing facilities or ABS deals, converts, ATMs, further buybacks; tokenization or stablecoin partnerships mentioned on calls [3P].
- **Leadership:** executive and board changes; insider sales; activist or retail-holder dynamics.
- **Product and AI launches** from the Accountable page that management ties to acquisition or resale speed — log them; credit them only through OD4 / OD5 numbers.
- **Housing-policy events:** GSE reform, capital-gains exclusion changes for home sales, property-tax or insurance-cost shocks in core states (Texas, Florida, Arizona).

If none surface, write "no OPEN-specific overlay items this quarter."

---

## OD11. OPEN-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. 1P market development & penetration — share (coverage-adjusted), tier stages, quality verdict | EARNED / COVERAGE-ONLY / BOUGHT / LOST | | OD1 |
| 2. Ancillary services — stage per service; funded attach | P0–P4 | | OD2 |
| 3. 3P development — ledger stages; capital-light share | P0–P4 | | OD3 |
| 4. Inventory clearing speed — aging vs market, aged count, IVA, turnover | FASTER / HOLDING / SLOWING (+ "cleared at a cost") | | OD4 |
| 5. House purchase speed — net contracts, backlog, fall-out, all-in cost per home | ACCELERATING / STEADY / DECELERATING + earned / bought | | OD5 |
| 6. Per-home cost efficiency — operating cost per transaction, cost when sold (% of revenue), carrying cost per home held, paired with adjusted GP per home | IMPROVING / FLAT / DETERIORATING (+ "bought with price") | | OD6a |
| Modifiers — CP per home and contribution after financing; guidance credibility; attribution verdicts; financing cushion. Any one can overturn a pillar read; say so when it does | | | OD6–OD9 |

**Standing synthesis questions (owned here):**
1. **Is Opendoor buying faster and deeper on terms the resale market clears at a profit?** Purchases up, aging contained and CP per home held = the model works at scale. Purchases up, aging up and IVA up = inventory bought too dear.
2. **Are services and 3P changing what Opendoor is?** Only dollar disclosure (P3+) answers this; until then it is a 1P spread business.
3. **Is the balance sheet sized for the book being built?** Net equity in the pool, uncommitted capacity and the burn against the ANI goal.

A quarter with purchases surging, the aged count rising and contribution after financing at or below zero is a **negative quarter regardless of revenue growth** — say so. Aging contained with CP per home at or above $20K while purchases grow is the bull quarter even if the market shrinks.

**Doctrine-language log (owned here):** track wording and airtime on "Opendoor 2.0", "AI company", "faster", "comparable spreads", "moving homes", "inventory health", "capital-light", "platform" and the ANI goal.

**Close (2–3 sentences):** the penetration-quality verdict, the clearing, purchase-speed and per-home cost verdicts with the single datapoint that moved each, and any commitment missed, faded or re-framed.

---

## Appendix: IOMA & ROIC Conventions, Trend-Chart Additions, Valuation Hook & Durable Franchises

**IOMA conventions (owned here; render in core 3c-1 and 3e):**
- **Default basis: "IOMA (Adj EBITDA basis)"** = ΔAdj EBITDA ÷ ΔRevenue, YoY. Opendoor reports no adjusted operating income and guides Adj EBITDA. Its Adj EBITDA excludes property-financing interest, so it flatters a debt-funded book — always read it with OD6's contribution after financing. Q3-26: (−31 − (−33)) ÷ (1,022 − 915) ≈ **2%** (derived).
- **Extra row: "IOMA (contribution basis)"** = ΔCP ÷ ΔRevenue — unit-level leverage before overhead. Q3-26: 14 ÷ 107 ≈ 13% (derived).
- **Falling revenue → decremental read** (as in `rkt.md`): report Δprofit ÷ Δrevenue as a decremental margin, labelled; lower is better. Revenue fell YoY in Q4-25 to Q2-26 while purchases were rebuilt — expect sign flips around the Opendoor 2.0 transition.
- **Forward IOMA (Adj EBITDA basis) from the guide.** Revenue guides are often floors ("at least +40%"): compute at the floor and label it. Q4-26: revenue ≥≈$1,030M vs $736M; Adj EBITDA $(70)–(85)M vs $(43)M → forward IOMA ≈ **−9% to −14%** at the revenue floor (derived) — **negative: margin contraction guided despite revenue growth; flag prominently** per core 3e.
- **IOMA (GAAP)** only on request — GAAP OI is dominated by market-condition RSUs and IVA timing.

**ROIC conventions (core 3c-2, owned here):**
- Compute per core 3c-2 (operating approach; inventory sits inside invested capital). While GAAP operating income is negative, report the number, mark interpretation n/m, and lean on IOMA and the burn read.
- **Normalization specifics:** remove debt-extinguishment gains and losses (e.g. Q4-25 $933M), the CEO make-whole cash award, restructuring (fails the recurring test if it appears in three of four quarters — 2025–26 had charges in several quarters; check before removing), and acquisition costs. **Market-condition RSU expense stays in** (SBC is a recurring cost per core). **IVA stays in** on its GAAP timing — markdowns are an operating cost of the model; do not use the adjusted-GP timing for ROIC.
- **Extra row: return on inventory capital** = annualized contribution after property financing ÷ average inventory (derived). It shows whether resale spreads beat the carrying cost on the capital the model actually uses. Q3-26 ≈0% (CP $34M − interest $34M). Hurdle: ≈10% unlevered — set for an inventory-turn business with markdown risk.
- Not a financials-exception company: ABS debt funds inventory, but inventory is operating capital, so ROIC (not ROE) is the slot.

**Core 2b trend-chart additions (owned here):**
- Financial grid: core items, with **contribution profit** appended as a `profit` item (margin row = CM) and **Adj EBITDA** as core item 7 (guided). Core item 6 = GAAP loss from operations (labelled; Opendoor guides no OI). The G&A chart's note quantifies market-condition RSU expense (recurring SBC — not hatched). Q4-26 revenue guide is a floor: plot it as a point labelled "floor". Contribution guidance is directional: note it under the chart, do not plot it.
- **KPI grid:** a second file `OPEN_<PERIOD>_KPI_Trend_Data.json` with `"currency": "NONE"`, `"unit": "K"` (values in thousands of homes) and `role: "revenue"` so the secondary row shows YoY — items: homes purchased, homes sold, homes in inventory (period end), homes under contract to purchase (period end). Render it with the same script and place its fragment directly below the financial grid under the 2b heading.
- **Module grids outside 2b (Nov 2026):** two more rolling files render in their owning sections, not under 2b, so the read sits next to its chart — `OPEN_<PERIOD>_Velocity_Trend_Data.json` under OD4a (spec in OD4f, six ratio / % charts, including the >120-day %) and `OPEN_<PERIOD>_UnitCost_Trend_Data.json` directly after OD6 (spec in OD6a, nine $K-per-home charts). Both use the script's item-level `fmt` / `secondary` fields; the core 2b grid and KPI grid are unchanged. Save all four trend files in the Opendoor folder each run.

**Valuation hook (for the universal valuation module):** EV ÷ inventory and EV ÷ TTM contribution profit; P/TBV; market cap ÷ net equity in the financed pool. Track the residual the market implies for services and 3P (market cap − a multiple of through-cycle 1P contribution after financing) print to print alongside the OD2 / OD3 stages.

**Named durable franchises (Waymo / TPU precedent — track explicitly every quarter):** Opendoor Cash Offer, Cash Now, More Later (formerly Cash Plus), Opendoor Home Loans, Opendoor title and escrow (incl. the Doma closing business and the Fannie Mae Title Acceptance Program participation), Mainstay National Title, the Key app, accountable.opendoor.com; channel partners Zillow, Realtor.com, Redfin, RealScout; peer Offerpad. AI feature names on the Accountable page rotate — capture those at runtime only.
