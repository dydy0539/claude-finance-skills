# Nu Holdings (NU) — Company-Specific Module

Read this module when analyzing Nu Holdings (Nubank) earnings. It extends the core earnings-analysis skill around the research areas Yi approved (Nov 2026): the reporting bridge and earnings quality, the customer flywheel, the three profit engines (credit, float, fees), credit growth and asset quality, margins and funding, operating leverage, **how Nu is adopting AI for cost efficiency and product innovation** (Yi's added pillar), the geographic build (Mexico, Colombia, the US and Nu Global), capital, guidance credibility, and a macro / regulatory / peer cross-examination.

**Organizing principles.**
- **Two P&Ls, one net income.** Nu headlines a Managerial P&L that grosses up revenue and pre-tax income for tax-advantaged items; IFRS does not. Net income is identical, everything above it is not. Every growth, margin, efficiency and IOMA figure states its basis, and the gap between the two is tracked as an earnings-quality item in its own right (NU1).
- **Growth in a lender is not self-evidently good.** Portfolio growth raises revenue now and losses later, and IFRS 9 front-loads provisions. Credit growth is credited only after mix, seasoning and loss formation are read together (NU4, NU5).
- **AI claims are graded on the P&L.** An AI productivity or underwriting claim is counted only when a cost line, a per-customer cost, or a seasoned credit outcome moves with it (NU9).
- **Management attributions are hypotheses.** "Seasonality", "intentional risk expansion", "non-recurring" and "customer primacy" are tested with the claim-check method against central-bank data and peers (NU13).

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table and interpretive point is written **once**, in its owning section; every other section cites it by ID ("per NU5").

| Topic | Owner | Everyone else |
|---|---|---|
| Managerial vs IFRS definitions, metric definitions, FX-neutral convention, guidance cadence, document set | **Definitions table** | cite the rule, never restate it |
| Managerial-to-IFRS bridge, tax-equivalency gross-up, effective tax rate, tax contribution to net income growth, FX effect on USD growth | **NU1** | every section states its basis and cites NU1 |
| Customers, activity, ARPAC, cost to serve, cohort monetization | **NU2** (core 3a extra rows) | — |
| Revenue and gross profit by engine — credit, float, fees | **NU3** (core 3d slot; Nu reports one segment) | — |
| Credit portfolio growth, product and country mix, interest-earning share, originations | **NU4** | — |
| Delinquency, staging, allowance, coverage, write-offs, cost of risk, risk-expansion attribution | **NU5** | NU13 supplies cross-checks |
| NII, NIM, risk-adjusted NIM, the non-recurring ledger | **NU6** | — |
| Deposits, cost of funding, loan-to-deposit, rate sensitivity | **NU7** | — |
| Operating expenses, efficiency ratio (both bases), cost per customer, pre-tax margin | **NU8** (core 3b slot) | NU15 scores it |
| AI adoption — cost-efficiency ledger, underwriting, product stage ladder, AI cost side, disclosure log | **NU9** | NU5 owns the credit outcome; NU8 owns the cost lines |
| Mexico, Colombia, Nu US, Nu Global, Tyme — stage ladder and investment envelope | **NU10** | — |
| Capital ratios, excess capital, buybacks, shares, cash-flow treatment | **NU11** (annotates core 3f / 3g) | — |
| Guidance annotations, soft commitments, "expected and did not happen" log, credibility score | **NU12** (annotates core 3e) | — |
| Macro, regulatory and peer intake; attribution ledger | **NU13** | every section cites NU13 verdicts |
| Catch-all / bottom line | **core 3j** with NU14's prompts / **NU15 replaces core Step 4** | — |
| IOMA and ROE conventions (render in core 3c), chart grid, valuation hook, durable named franchises | **Appendix** | — |
| Last-print numbers and dated events | the **Reference Anchors** block | never re-quoted inside sections |

---

## Reference Anchors — last updated Q3 2026 (quarter to Sep 30, 2026; reported Nov 12, 2026) — re-verify every print

Keep every hard-coded number here and nowhere else. Source tags: **[PR]** earnings release (6-K); **[FS]** interim IFRS financial statements (6-K); **[Pres]** earnings presentation; **[Call]** earnings call — captured from third-party transcript renderings, **RE-VERIFY against the primary transcript** (MarketScreener) before relying on them; **[3P]** third-party, labeled; **(derived)** computed here. US$ millions unless stated; growth rates are FX-neutral (FXN) only where marked.

**Quarterly arc — Managerial P&L** [PR]:

| Quarter | Revenue | Credit / float / fee income | Funding cost | Cost of credit | Gross profit | Opex | EBT | Income tax | Net income | Efficiency ratio | Risk-adj NIM | ROE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q2-25 | 3,772.3 | 2,239.8 / 990.9 / 541.6 | 1,007.3 | 1,051.1 | 1,519.3 | 548.1 | 970.2 | 333.2 | 637.0 | 21.3% | 9.9% | 28% |
| Q3-25 | 4,317.2 | 2,489.2 / 1,225.3 / 602.8 | 1,237.2 | 1,035.8 | 1,811.2 | 577.2 | 1,232.8 | 450.1 | 782.7 | 20.3% | 10.8% | 31% |
| Q4-25 | 4,857.3 | 2,778 / 1,409 / 670 [Pres] | 1,350 [Pres] | 1,313 [Pres] | 1,961.1 | 653 [Pres] | 1,308 [Pres] | 413 [Pres] | 894.8 | 19.9% | 10.5% | 33% |
| Q1-26 | 5,315.5 | 3,173.3 / 1,383.0 / 759.1 | 1,305.0 | 1,794.2 | 1,877.7 | 647.6 | 1,229.1 | 357.6 | 871.4 | 17.6% | 9.5% | 29% |
| Q2-26 | 5,875.7 | 3,604.8 / 1,454.4 / 816.4 | 1,372.1 | 1,690.8 | 2,441.1 | 806.2 | 1,630.3 | 569.2 | 1,061.1 | 19.5% | 12.4% | 33% |
| Q3-26 | 6,258.5 | 3,795.1 / 1,550.4 / 913.0 | 1,473.8 | 1,788.7 | 2,597.6 | 845.8 | 1,743.4 | 651.9 | 1,091.6 | 19.3% | 12.1% | 32% |

Q3-26 other managerial lines [PR]: transaction cost 151.4 (Q3-25 108.2); revenue-based taxes 247.2 (124.8); customer support and operations 223.3 (174.8); G&A 488.3 (339.3); marketing 115.7 (56.8); other operating 18.6 (6.2); share of associates −8.3 (−1.2). FXN YoY, Q3-26: revenue +37%, gross profit +35%, net income +31%; the same lines in USD: +45%, +43%, +39.5% (derived) — the FX tailwind is ≈6 points.

**IFRS vs managerial bridge** [PR; ratios derived]:

| Quarter | IFRS revenue | IFRS gross profit | IFRS pre-tax income | IFRS income tax (ETR) | Managerial EBT − IFRS pre-tax = tax-equivalency gross-up | Managerial ETR |
|---|---|---|---|---|---|---|
| Q1-25 | 3,247.7 | 1,319.5 | 795.1 | 237.9 (29.9%) | 72.1 | 35.7% |
| Q2-25 | 3,668.5 | 1,548.0 | 879.4 | 242.4 (27.6%) | 90.8 | 34.3% |
| Q3-25 | 4,172.7 | 1,814.5 | 1,116.3 | 333.6 (29.9%) | 116.5 | 36.5% |
| Q4-25 | ≈4,686 [3P] | — | ≈1,078 [3P] | — | ≈230 [3P] | ≈31.6% |
| Q1-26 | 4,968.0 | 1,864.9 | 954.3 | 82.9 (8.7%) | 274.8 | 29.1% |
| Q2-26 | 5,513.2 | 2,346.5 | 1,236.3 | 175.2 (14.2%) | 393.9 | 34.9% |
| Q3-26 | 5,820.4 | 2,436.9 | 1,350.3 | 258.7 (19.2%) | 393.1 | 37.4% |

- Q3-26 YoY in USD (derived): IFRS pre-tax income +21.0%, managerial EBT +41.4%, net income +39.5%. Q1-26: +20.0% / +41.7% / +56.4%. Q2-26: +40.6% / +68.0% / +66.6%.
- 9M-26 tax [FS]: pre-tax income 3,540.9; tax 516.8 (**14.6%**; 9M-25 29.2%); combined Brazilian statutory rate 42.5% (40% in 9M-25); reconciling items — different subsidiary / parent rates 423.1, interest on capital 156.2, change in tax rate 61.4, other 344.8. Deferred tax benefit in the cash-flow statement 701.0; income tax paid 2,057.2; deferred tax assets 3,345.5 (Dec-25 2,511.0).
- CSLL schedule (Complementary Law 224/2025) [FS]: payment institutions 9% through 2025 → 12% for 2026–27 → 15% from 2028; credit, financing and investment companies 17.5% for 2026–27 → 20% from 2028. Banks pay 20% [3P] — relevant once the bank licence is added. Management expects the effective tax rate to settle in the low-to-mid 20s in 2027 [Call].
- Q3-26 bridge by line (accounting → managerial) [PR]: revenue +438.2 (credit +118.6, float +223.6, fee +96.0); funding cost +97.8; cost of credit −120.2; transaction cost −8.0; revenue-based taxes −247.2; gross profit +160.7; G&A +102.4; marketing +10.4; other operating +119.6; EBT +393.1; income taxes −393.2.

**IOMA seeds** (derived; conventions in the Appendix):

| Quarter | IOMA (pre-tax, IFRS) | IOMA (pre-tax, managerial) |
|---|---|---|
| Q1-26 | 9.3% | 18.6% |
| Q2-26 | 19.3% | 31.4% |
| Q3-26 | 14.2% (≈21.0% excluding the 112.0 other-receivables charge) | 26.3% (≈32.1%) |

Pre-tax margin Q3-26 vs Q3-25: IFRS 23.2% vs 26.8%; managerial 27.9% vs 28.6% (derived).

**Customers and monetization** [PR]:

| Quarter | Customers (M) | Activity rate | Purchase volume ($B) | Monthly ARPAC ($) | Cost to serve per active customer ($) | Credit portfolio ($B) | Deposits ($B) |
|---|---|---|---|---|---|---|---|
| Q3-25 | 127.0 | 83.4% | 36.5 | 13.8 | 0.9 | 30.4 | 38.8 |
| Q4-25 | 131.0 | 83.4% | 41.6 | 15.0 | 0.8 | 32.7 | 41.9 |
| Q1-26 | 135.2 | 83.4% | 39.5 | 15.9 | 1.0 | 37.2 | 42.4 |
| Q2-26 | 138.9 | 83.5% | 43.4 | 17.1 | 1.0 | 39.4 | 45.3 |
| Q3-26 | 142.6 | 83.6% | 44.2 | 17.7 | 1.1 | 41.6 | 47.5 |

- Q3-26 FXN YoY: customers +12%, purchase volume +14%, ARPAC +21%, cost to serve +10%, credit portfolio +33%, deposits +19%.
- By country, Q3-26 [PR]: Brazil ≈120M customers (65% of adults; activity 86.3%, seventh straight rise; 86M monthly active users [Call, citing Sensor Tower]); Mexico 16.6M (+27% YoY; 17% of adults; +870K in the quarter); Colombia 6.1M (+62%; 15% of adults; ≈3M cardholders, #1 by cardholder count).
- Cohort datapoint [PR Q2-26]: Mexico ARPAC at the same cohort stage $12.3 vs $5.6 in Brazil. Primary-bank share ≈60% of customers [Call Q3-26]; primary-bank customers show roughly half the portfolio-average delinquency [PR Q2-26].
- Gross profit mix [PR Q2-26]: credit 41% / float 34% / fees 25%; Q1-26 float 41% (credit share depressed by provisions).

**Credit and asset quality** [PR unless tagged]:

| Quarter | NPL 15–90 | NPL 90+ | Cost of credit ÷ average portfolio, annualized (derived) |
|---|---|---|---|
| Q3-25 | 4.3% | 6.7% | ≈14.4% |
| Q4-25 | 4.1% | 6.6% | — |
| Q1-26 | 5.0% | 6.5% | ≈20.5% |
| Q2-26 | 4.8% | 6.9% | ≈17.7% |
| Q3-26 | 4.9% | 7.3% | ≈17.7% |

- Portfolio Q3-26: cards $27.2B (+32% FXN YoY; 65% of total), unsecured lending $11.0B (+39%; +7.5% QoQ), secured lending $3.4B (+23%). Q2-26: $26.0B / $10.3B / $3.1B. Brazil unsecured personal-loan originations R$22.1B (+28% YoY), a record.
- Interest-earning balances 61% of the portfolio (59% in Q2-26; 44% three years earlier) [Call]. On interest-earning balances: 15–90 delinquency 8.0% (Q2 8.2%); 90+ 12.1% (11.6%).
- Allowance $6.6B → $7.1B QoQ; portfolio growth contributed $332M and "intentional risk expansion" $135M [Call]. Coverage of 90+ NPLs 234% (Q2 244% [Call]). Within the 15–90 ratio QoQ: seasonality −9 bps, intentional risk expansion +13 bps [Call].
- Q1 seasonality [PR Q1-26]: 15–90 ratio +89 bps QoQ, "vast majority" seasonal; credit loss allowance expense +33% QoQ. Q4 benefits from Brazil's 13th salary. 90+ peak 7.0% in Q3-24; **Q3-26's 7.3% is a new high.**
- IFRS 9 staging [FS], Sep-26 vs Dec-25 (share of gross, derived): cards — Stage 2 10.8% vs 10.0%, Stage 3 9.7% vs 9.1%, total coverage 18.0% vs 16.2%; loans — Stage 2 13.5% vs 14.0%, Stage 3 8.4% vs 6.2%, coverage 15.3% vs 13.7%. Gross cards 27,176.5; gross loans 14,411.8 (individuals 13,429.5; companies 982.4; secured 3,372.0). Total allowance ÷ gross 17.0% vs 15.4%.
- 9M-26 write-offs [FS]: cards 1,913.2; loans 1,720.2; recoveries 365.1 and 322.7. Annualized gross write-offs ÷ average gross balance (derived): cards ≈10.4%, loans ≈18.1%, total ≈13.0%. Model changes added 38.4 to card ECL.

**Margins and funding** [PR / Call]:
- NII $3.25B (Q1-26) → $3.7B (Q2) → $3.87B (Q3); NIM 21.1% → 22.9% → 22.5%. Average interest-earning assets ≈$68.8B in Q3-26 (derived from NII and NIM).
- Non-recurring ledger seeds: Q4-25 one-off contribution to a sector deposit-protection fund ("Prosofipo" as printed — RE-VERIFY the name) [PR]; Q2-26 Desenrola debt-renegotiation program **+55 bps** to risk-adjusted NIM [Call]; Q3-26 charge on card receivables bought from payment institutions later put into extrajudicial liquidation **−63 bps** [Call] — 112.0 in the "other" expected-credit-loss line, allowance 132.8, purchases stopped in Aug 2026 [FS]; one-time items cut Q3 net income by ≈$53M [Call]. Recurring risk-adjusted NIM: 11.9% (Q2) → 12.7% (Q3) [PR].
- Cost of deposits as % of the interbank rate: 89% (Q3-25) → 87% (Q4-25) → 88% (Q1, Q2-26) → 87% (Q3-26). Colombia 76% of its benchmark. Deposits by country Q3-26: Brazil $38.6B, Mexico $5.3B (Q2 $5.7B — deliberate repricing), Colombia $3.5B. Mexico loan-to-deposit 35% (Q2-26).
- Consolidated loan-to-deposit: 46% (Q3-25, as first reported [3P]), 49.1% (Q4-25) and 58.3% (Q1-26) [PR Q1-26]; not found in the Q2 or Q3-26 releases — RE-VERIFY the definition (Q4-25 pairs a "net credit portfolio" of $19.0B with $38.8B of available funding).
- Funding detail [FS Sep-26]: deposits 47,486.8 (RDB 37,563.6; NuAccount and Cajitas 9,054.0; CDB 822.8); borrowings 4,980.1; fixed-term RDB at 103% of CDI; Mexico Cajitas 6.5–13.0%; Colombia 9.3–9.8%.

**Operating leverage** (derived unless tagged):
- Net revenue (gross profit + cost of credit) 4,386.3 in Q3-26; 9M-26 efficiency ratio 18.9%. FY26 guide **19–19.5%** (was "around 20%") [PR] → implied Q4-26 ≈19.4–21.2% at $4.5–4.7B of net revenue.
- Efficiency ratio excluding the tax-equivalency gross-up (upper bound — assumes the whole gross-up sits in net revenue; take the allocation from the Managerial P&L Reconciliation Report): Q3-25 ≈21.1% → Q3-26 ≈21.2%; Q2-25 ≈22.1% → Q2-26 ≈21.6%.
- 9M-26 expense detail [FS]: G&A 1,682.5 — salaries 423.9, share-based compensation 314.0, infrastructure and data processing 300.8, specialized services 88.4, D&A 75.6; customer support and operations 654.4 — infrastructure 248.4, credit analysis and collection 114.1, customer services 88.9, salaries 80.4. Total SBC 330.9 (9M-25 253.1). Intangibles 812.1 (Dec-25 601.7).
- Headcount ≈10,000 [PR Q1-26] / 10,400 [Call Q2-26], roughly flat after return-to-office attrition was rehired. Q3-26 opex came in below plan on hiring discipline and AI-related capacity; technology costs were higher; the flagged Q3 efficiency step-up did not happen and is now guided for Q4 [Call].

**AI seeds** (NU9 owns the ledger):
- Three-phase framing [PR Q1-26]: AI Assistance ("largely complete"), Workflow Reinvention (AI-native customer experiences "during 2026"), AI-Native.
- Cost side: engineering throughput +50% YoY, weekly token consumption ≈10× since the start of the year, testing cycles 90% faster [PR Q1-26]; AI agents handle >60% of customer-support conversations in Brazil at or above human-parity ratings [PR / Call Q2-26].
- Underwriting: nuFormer (foundation model for financial behavior) in production for Brazil cards (Q4-25, credited with the largest quarterly card-share gain in ten quarters), Mexico cards and Brazil unsecured lending (Q1-26), SME cards and Colombia cards in testing (Q2-26), third version (Q3-26 [Call]); latest generation quadrupled context length, training speed and inference speed [PR Q2-26]; every personal-loan request priced on predicted NPV in under a second [PR Q1-26].
- Product: AI Private Banker features >15M monthly active users [PR Q1-26]; PIX with AI >10M [PR Q4-25].
- **The Q3-26 release carried no AI metrics** — first entry for the disclosure log.

**Geographic build and frontiers:**
- Mexico: break-even in Q1-26 [PR]; full bank from Aug 6, 2026; deposit insurance ≈16× to ≈$195K per customer; payroll accounts enabled [PR Q3-26]; capital ratio 16.4% vs 10.5% minimum [FS]; management base case = Mexico at ≈70% of Brazil's size [Call].
- Brazil licence: agreement (Jul 20, 2026) to buy Banco Porto Real to add a bank licence under Joint Resolution 17 (brand-name rule); pending central-bank approval; no added capital or liquidity requirement per the company [FS].
- Nu US: launched Sep 10, 2026 on a partner-bank model with Lead Bank (3.50% APY account, fee-free transfers to Brazil, Mexico and Colombia, 1.5% cashback card); all 50 states within weeks. OCC preliminary conditional approval for Nubank, N.A. on Jan 29, 2026; FDIC and Federal Reserve approvals pending [FS / PR].
- Nu Global: stablecoin-based multi-currency account (USDC / EURC), live Oct 15, 2026; customers in 37 countries [PR].
- Investment envelope: Nu US + Nu Global ≤100 bps of efficiency ratio in each of 2026 and 2027 [PR]. Tyme (≈18% associate): share of loss −8.3 in Q3-26, −14.0 in 9M [FS].

**Capital and shares** [FS Sep-26 vs Dec-25]:
- Total equity 14,344.9 (11,321.6); goodwill 409.4; intangibles 812.1; total assets 87,428.6.
- Brazil prudential conglomerate: CET1 12.1% (13.0%); Tier 1 13.5% (14.4%); total 15.7% (16.6%); excess over minimum 1,881.8. Colombia 17.3%. Dec-25 holding view [PR Q4-25]: total capital $8.9B, of which $2.2B excess in operating entities and $3.0B cash at Nu Holdings.
- Buyback: up to $1.0B, Jun 4, 2026 – Jun 3, 2027; 40.66M Class A shares bought for 500.4 (≈$12.31 average); 499.6 remaining. Shares issued 4,838.5M (Class A 3,815.9M; Class B 1,022.6M). Q3-26 diluted EPS $0.2235 on 4,881.1M weighted diluted shares.

**People and calendar:** CEO David Vélez; CFO Rob Livingston (succeeded Guilherme Lago, announced early June 2026); Nu US led by co-founder Cristina Junqueira. Investor Day Dec 8, 2026 [Call]. Stock context at the Q3-26 print: ≈29% down year to date; mid-year downgrades cited credit quality and the CFO change [3P].

---

## NU Context

Nu Holdings is the largest digital bank in Latin America: ≈143M customers, of which ≈120M in Brazil (about two-thirds of adults), plus Mexico and Colombia, and since September 2026 a first product set in the US and a stablecoin-based global account. It has no branches. Customers arrive through a free account or a no-fee credit card; Nu then earns from three engines — **credit** (card revolving and installment balances, unsecured personal loans, secured payroll and other loans), **float** (the spread between what it earns on customer deposits and what it pays for them) and **fees** (interchange, late fees, insurance, marketplace and other).

**Why this module exists.** Headline numbers are strong — net income above $1B a quarter, ROE above 30%, efficiency ratio below 20% — yet the stock fell through 2026 on three doubts this module tests every quarter:
1. **Credit.** Balances are growing about twice as fast as card spending, the interest-earning share keeps rising, and the 90+ ratio reached a new high in Q3-26 while management attributes the drift to mix and "intentional risk expansion".
2. **Earnings quality.** In 2026 net income grew far faster than IFRS pre-tax income because the effective tax rate fell from ≈30% to the teens, and the Managerial P&L converts that tax advantage into pre-tax revenue.
3. **Reinvestment.** New markets (US, Nu Global) and AI infrastructure are being funded inside an efficiency-ratio envelope; whether AI is lowering cost or only shifting it from people to compute is not yet visible.

The quarterly question: **is Nu compounding earnings on underwriting and cost advantages that will survive a normal tax rate and a full credit cycle — or on tax, FX and balance growth that has not yet seasoned?**

---

## NU Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (NU) | Owner |
|---|---|---|
| **Fiscal calendar** | Calendar year. Reports ≈ late Feb (Q4), mid-May, mid-Aug, mid-Nov. Foreign private issuer: results arrive as 6-Ks; annual report on Form 20-F. Presentation currency US$; one operating segment. | — |
| **Document set** | Four primary items each quarter: (1) earnings release 6-K; (2) interim IFRS financial statements 6-K (staging, ECL roll-forward, tax reconciliation, regulatory capital, expense detail, buybacks); (3) earnings presentation plus the **Managerial P&L Reconciliation Report** 6-K (the only source for how the gross-up is allocated by line); (4) transcript. Items 2 and 3 are required for NU1, NU5 and NU11 — fetch them from EDGAR or investors.nu if not supplied. | — |
| **Managerial P&L** | Introduced Q4-25. A reorganization of IFRS lines plus **tax-equivalency adjustments**; net income, cash flow and capital unchanged; reconciled to IFRS each quarter. All company headline metrics (revenue, gross profit, efficiency ratio) use it. | NU1 |
| **Tax-equivalency gross-up** | Pre-tax amounts added so tax-advantaged items compare on a pre-tax basis, with the same amount added to income taxes. Its total = managerial EBT − IFRS pre-tax income. | NU1 |
| **Revenue** | "Gross revenue" = managerial (credit + float + fee income). IFRS total revenue is lower. Wire headlines often compare consensus with the IFRS figure — check which. | NU1 / NU3 |
| **Revenue-based taxes** | Taxes levied on revenue; a direct cost in the Managerial P&L, shown in "other expenses" (taxes on financial income) under IFRS. | NU3 |
| **Gross profit** | Revenue − funding cost − cost of credit − transaction cost − revenue-based taxes (managerial). | NU3 |
| **Net revenue** | Gross profit + cost of credit (revenue less funding cost, transaction cost and revenue-based taxes). The efficiency-ratio denominator. | NU8 |
| **Efficiency ratio** | Operating expenses ÷ net revenue, managerial basis (check: Q3-26 845.8 ÷ 4,386.3 = 19.3%). Methodology changed with the Managerial P&L in Q4-25 — do not compare with ratios printed before then unless recast. | NU8 |
| **Cost of credit** | Managerial credit loss expense; differs from the IFRS expected-credit-loss line by reclassifications. | NU5 |
| **NIM / risk-adjusted NIM** | Annualized NII ÷ average interest-earning assets; risk-adjusted NIM deducts cost of credit from NII. "Recurring" risk-adjusted NIM excludes items management labels non-recurring. | NU6 |
| **NPL 15–90 / 90+** | Balances 15–90 days and more than 90 days past due ÷ total credit portfolio. The denominator includes interest-free card balances, so the ratios move with mix; management also gives both on interest-earning balances. Write-off policy affects the 90+ ratio — RE-VERIFY in the 20-F. | NU5 |
| **Interest-earning portfolio (IEP)** | Balances that accrue interest: card revolving and interest-bearing installments, plus loans. | NU4 |
| **Customers / activity rate** | Activity rate = monthly active customers ÷ total customers. RE-VERIFY the "active" definition in the 20-F. | NU2 |
| **ARPAC** | Monthly average revenue per active customer, managerial revenue (check: Q3-26 ≈ $17.7). | NU2 |
| **Cost to serve** | Monthly (customer support and operations + transaction cost) ÷ average active customers (derived match: Q3-26 ≈ $1.05 vs $1.1 printed). | NU2 / NU9 |
| **Cost of deposits** | Interest paid on deposits as % of the local interbank rate (CDI in Brazil), blended. | NU7 |
| **FX-neutral (FXN)** | Prior periods restated at current exchange rates. Company growth rates are FXN unless noted; the dollar figures in the tables are not. | NU1 |
| **ROE** | Company figure: annualized net income ÷ average equity. | Appendix |
| **Adjusted net income** | Historical non-IFRS measure (adds back share-based compensation, tax-effected). Not found in the Q3-26 release — RE-VERIFY whether it is still reported. | NU8 |
| **Guidance cadence** | No revenue, net income or loan-growth guide. Standing items: FY efficiency-ratio range; the ≤100 bps Nu US + Nu Global envelope; tax-rate direction; qualitative NIM and cost-of-risk color; Investor Day targets when given. | NU12 / core 3e |

---

## NU1. Reporting Bridge & Earnings Quality — tax, gross-up and FX

Read this first; it sets the basis for every other section.

| Line | This Q | Prior-Year Q | YoY (USD) | YoY (FXN) | Notes |
|---|---|---|---|---|---|
| Revenue — managerial / IFRS | | | | | |
| Gross profit — managerial / IFRS | | | | | |
| Pre-tax income — managerial EBT / IFRS | | | | | |
| Tax-equivalency gross-up (EBT difference) and its allocation by line | | | | | Reconciliation Report |
| Income tax — IFRS (ETR) / managerial (ETR) | | | | | |
| Net income | | | | | |
| One-time items, pre-tax and after-tax | | | | | NU6 ledger |

**Net-income growth decomposition (owned here).** Split YoY net-income growth into four parts, in dollars and points: (1) IFRS pre-tax income growth at the prior-year tax rate; (2) the change in the IFRS effective tax rate; (3) quantified one-time items; (4) FX — the gap between USD and FXN growth. State the share of growth that came from tax and FX rather than operations.

**Tax bridge.** From the tax reconciliation note: statutory rate, each reconciling item, and which are structural (subsidiary rate differences, interest on capital, tax-advantaged securities) vs one-off (deferred-tax remeasurement when a rate changes). Then compute **tax-normalized net income** = IFRS pre-tax income × (1 − management's guided steady-state rate; use the midpoint of the guided range and name it). Track cash taxes paid vs the tax expense.

**Reads:**
- **Net income outgrowing IFRS pre-tax income for several quarters is a tax story until proven otherwise.** Report both growth rates side by side every quarter. The gap closes when the effective rate stops falling — management's own steady-state rate implies it rises from here.
- **A growing gross-up flatters every managerial ratio above the tax line** — revenue growth, gross margin, efficiency ratio, pre-tax margin and managerial IOMA. It is a legitimate presentation (banks commonly report tax-equivalent income), but when the gross-up grows faster than revenue, managerial growth overstates what IFRS shows.
- **Neither basis is the whole truth.** IFRS pre-tax understates economics when income is deliberately shifted into tax-advantaged form; managerial overstates durability if the advantage narrows (CSLL step-ups, the bank licence, the 2027 financial-services consumption-tax regime). Say which risk is live this quarter.
- **A deferred-tax gain from a rate increase is one-time.** Higher future rates raise the value of deferred tax assets today and raise the tax rate later — strip it and note the direction of the future effect.
- **USD growth above FXN growth is currency, not business.** Use FXN for growth claims; use USD for per-share and valuation.

---

## NU2. Customer Flywheel & Monetization

Extra rows for core 3a.

| Metric | This Q | Prior Q | Prior-Year Q | YoY (FXN) | Notes |
|---|---|---|---|---|---|
| Customers — total / Brazil / Mexico / Colombia / US and global if given | | | | | net adds |
| Activity rate — total / Brazil | | | | | |
| Monthly active customers (derived) | | | | | |
| Monthly ARPAC | | | | | by cohort age if given |
| Cost to serve per active customer | | | | | NU9 cites |
| Purchase volume | | | | | vs credit growth (NU4) |
| Primary-bank share; products per customer | | | | | when disclosed |

**Growth decomposition (owned here):** revenue growth ≈ active-customer growth + ARPAC growth. State the split. Then ARPAC growth by engine using NU3's lines (credit, float, fee income per active customer).

**Reads:**
- **Brazil is near saturation on customers, so growth is monetization.** Net adds slow as penetration passes two-thirds of adults; the thesis runs through ARPAC of mature cohorts and through Mexico. A quarter where ARPAC growth comes almost entirely from credit income per customer is a credit quarter, not an engagement quarter.
- **Purchase volume is the cleanest engagement measure** — it cannot be grown by lending more. Spend growing far slower than balances means customers are revolving more, not using Nu more.
- **Cost to serve should fall if AI and scale work.** It is rising in dollars; test FXN growth vs ARPAC growth and pass the cost split to NU9.
- **Cohort disclosures are selective.** Record which cohort charts appear and which disappear (NU12 log).

---

## NU3. Revenue & Gross Profit by Engine — Credit, Float, Fees

Renders in the core 3d slot (Nu has one reportable segment; the engines are the economic segments).

| Line | This Q | Prior-Year Q | YoY | % of revenue | Notes |
|---|---|---|---|---|---|
| Credit income | | | | | yield on IEP (derived) |
| Float income | | | | | vs funding cost |
| Fee income | | | | | vs purchase volume |
| Funding cost | | | | | NU7 |
| Cost of credit | | | | | NU5 |
| Transaction cost | | | | | |
| Revenue-based taxes | | | | | % of revenue |
| Gross profit — and mix by engine when given | | | | | |

**Derived tests:** credit income ÷ average interest-earning portfolio (yield); float income − funding cost, and funding cost ÷ float income; fee income ÷ purchase volume (take rate); revenue-based taxes ÷ revenue.

**Reads:**
- **Each engine has its own cycle.** Credit earns on balances and bleeds in a downturn; float earns on deposits and compresses when policy rates fall; fees follow spending and regulation (interchange caps). Name the engine that drove the quarter.
- **Float income is the most exposed to the gross-up** (tax-advantaged securities). Read float growth on the IFRS line as well (NU1).
- **A rising credit share of gross profit after a weak-provision quarter is seasonality** (Q2 follows the Q1 delinquency peak), not a mix shift.
- **Revenue-based taxes rising as % of revenue** is a structural cost (tax regime), not an operating failure — but it is a real drag on gross margin and should be said.

---

## NU4. Credit Growth & Mix

| Metric | This Q | Prior Q | Prior-Year Q | YoY (FXN) | Notes |
|---|---|---|---|---|---|
| Total credit portfolio | | | | | |
| Credit cards — total / interest-earning / interest-free | | | | | |
| Unsecured lending | | | | | originations |
| Secured lending — public payroll / private payroll / FGTS-backed / other | | | | | as disclosed |
| SME (loans to companies, from the financial statements) | | | | | |
| Interest-earning share of the portfolio | | | | | |
| Portfolio by country | | | | | when given |
| Unused card limits (financial statements) | | | | | off-balance exposure |
| Credit growth minus purchase-volume growth; minus deposit growth | | | | | derived spreads |

**Reads:**
- **Balance growth far above spend growth = leverage per customer rising.** Management calls it limit expansion to proven customers; the alternative reading is adverse selection of revolvers. NU5's vintage and staging data decide.
- **A rising interest-earning share lifts yield and loss ratios together.** It mechanically raises NIM, NPL ratios and cost of risk; none of those moves alone is good or bad news. Always pair them.
- **Secured lending is the claimed quality hedge.** Check that it is growing as a share, and which product is doing it — FGTS-backed loans face regulatory limits, private payroll is new and unseasoned.
- **Unsecured personal loans carry the highest write-off rate** — record originations and say how much of the quarter's growth they supplied.
- **Unused limits are the next cycle's exposure.** Limit growth outpacing balance growth is risk taken that has not shown up yet.

---

## NU5. Asset Quality — the centerpiece

| Metric | This Q | Prior Q | Prior-Year Q | Notes |
|---|---|---|---|---|
| NPL 15–90 — total portfolio / interest-earning balances | | | | compare YoY, not QoQ (seasonal) |
| NPL 90+ — total / interest-earning | | | | vs prior peak |
| Stage 2 and Stage 3 share of gross — cards / loans | | | | financial statements |
| Coverage — allowance ÷ gross; ÷ 90+; Stage 3 coverage | | | | |
| Cost of credit; ÷ average portfolio, annualized | | | | |
| Gross write-offs and recoveries; annualized write-off rate — cards / loans | | | | YTD roll-forward |
| New-NPL formation (Δ90+ balance + write-offs) ÷ prior portfolio | | | | derived |
| Renegotiated balances | | | | 20-F / statements |
| Management's attribution of the change: seasonality / mix / intentional risk expansion / other, in bps and $ | | | | [Call] |

**Method (owned here):**
1. **Seasonality first.** Early delinquency peaks in Q1 and improves in Q2 and Q4 (13th salary). Judge the 15–90 ratio YoY and against the same-quarter move in prior years; the 90+ ratio follows the 15–90 ratio by about a quarter.
2. **Mix-adjust.** Recompute both ratios on interest-earning balances and, where product data allow, hold the prior-year product mix constant. What remains is like-for-like change.
3. **Formation over ratios.** Ratios fall when the denominator grows fast or write-offs accelerate. New-NPL formation and the write-off rate cannot be flattered that way.
4. **IFRS 9 front-loading.** Growth raises the allowance before interest income is earned. Split the allowance build into growth, risk expansion and deterioration using management's figures, then check the split against Stage 2 and Stage 3 migration in the statements.
5. **Coverage direction.** Coverage of 90+ falling while 90+ rises means provisions are lagging formation.

**Reads:**
- **"Intentional risk expansion" is a choice that needs a return.** Each quarter record its stated contribution to delinquency and to the allowance, and ask what yield it earns. It is credited only if risk-adjusted NIM on a recurring basis (NU6) rises alongside it; otherwise it is deterioration with a label.
- **A new high in the 90+ ratio during a mix shift is ambiguous; a new high on interest-earning balances is not.** Say which occurred.
- **Stage 2 is the forward indicator.** Stage 2 share rising with stable coverage is the earliest sign in the statements.
- **Write-offs running near the allowance build** = losses are being realized, not just provided for. Loans' write-off rate is the number to watch.
- **Brazil's renegotiation programs (Desenrola) cure delinquency by decree.** Quantify the benefit and exclude it from the trend.
- **"Customer primacy" (primary-bank customers default less) is a selection claim.** It supports limit expansion to primary customers only; check whether growth is going to them.

---

## NU6. NIM, Risk-Adjusted NIM & the Non-Recurring Ledger

| Metric | This Q | Prior Q | Prior-Year Q | Notes |
|---|---|---|---|---|
| Net interest income | | | | |
| NIM | | | | |
| Risk-adjusted NIM — reported / recurring (management) | | | | |
| Yield on interest-earning portfolio (NU3) | | | | |
| Policy rates — Selic / Banxico / Colombia | | | | NU13 |

**Non-recurring ledger (owned here; rolling eight quarters):** item, quarter, sign, size in $ and bps, line affected, management's label, and a classification — *truly one-off* / *recurring category* / *business-model cost*. Apply the core 3c-2 test: a category that appears in three of four quarters is recurring whatever its label. Compute your own recurring risk-adjusted NIM from the ledger and show it beside management's.

**Reads:**
- **One-offs in consecutive quarters with opposite signs** (a +55 bps program benefit, then a −63 bps charge) make "recurring" a management judgment. Hold the definition constant and show both series.
- **Losses on purchased receivables are credit losses.** Buying receivables from other payment institutions was a yield decision; its losses are a cost of that decision even if the activity has stopped. Keep it in a "discontinued activity" row rather than deleting it.
- **NIM and cost of risk rising together is mix** (NU4). The margin that matters is risk-adjusted, recurring, and compared YoY.
- **Falling policy rates cut float before they help credit losses.** Record the direction of each market's rate and management's stated sensitivity.

---

## NU7. Funding Franchise

| Metric | This Q | Prior Q | Prior-Year Q | Notes |
|---|---|---|---|---|
| Deposits — total / Brazil / Mexico / Colombia | | | | FXN growth |
| Cost of deposits, % of interbank — blended / by country | | | | |
| Loan-to-deposit — consolidated / by country | | | | definition per table |
| Deposit growth minus credit growth | | | | NU4 spread |
| Borrowings and wholesale funding | | | | statements |
| Deposit mix — on-demand vs fixed-term | | | | statements |

**Reads:**
- **Deposits growing slower than loans is fine while loan-to-deposit is low — and a constraint later.** Track the ratio's slope; say when wholesale funding starts to rise.
- **Repricing deposits lower is a margin gain bought with balances.** Mexico shows it: cost of funding down, deposits down. It works only while liquidity is ample; a bank licence (payroll accounts, higher insurance) should bring cheaper core deposits — look for that in the next prints.
- **Cost of deposits near 87–88% of the interbank rate has little room left in Brazil.** Further float gains need mix (on-demand balances), not rate.
- **The Brazil bank licence may change funding instruments and the tax rate together** (NU1). Note any stated effect.

---

## NU8. Operating Leverage & Cost Base

Renders in the core 3b slot.

| Line | This Q | Prior-Year Q | YoY | % of net revenue | Notes |
|---|---|---|---|---|---|
| Net revenue | | | | — | |
| Customer support and operations | | | | | |
| G&A — personnel (salaries + SBC) / infrastructure and data processing / other | | | | | statements |
| Marketing | | | | | new-market launches |
| Operating expenses | | | | | |
| Efficiency ratio — managerial / excluding the gross-up | | | | — | vs FY guide (NU12) |
| Pre-tax margin — IFRS / managerial | | | | — | |
| Share-based compensation | | | | | |
| Nu US + Nu Global cost, bps of efficiency ratio | | | | — | vs ≤100 bps |

**Reads:**
- **Report the efficiency ratio on both bases.** If the ratio excluding the gross-up is flat while the managerial ratio improves, the "operating leverage" is the gross-up growing in the denominator. Say so plainly.
- **Opex growing faster than IFRS gross profit is negative leverage** whatever the efficiency ratio says.
- **Timing games.** Management has twice moved spending between quarters (Q1 → Q2, Q3 → Q4). Judge the ratio year to date and against the full-year guide, not quarter by quarter.
- **The cost of credit sits outside the efficiency ratio.** A lender can post a record efficiency ratio in a quarter where provisions consume the gain — pre-tax margin is the check.
- **Core vs frontier.** Separate the efficiency of Brazil / Mexico / Colombia from the new-market envelope when management gives the bps.

---

## NU9. AI Adoption — Cost Efficiency & Product Innovation (Yi's pillar)

Management's claim: Nu is "rebuilding banking around AI" — one platform (nuFormer and the agents built on it) powering underwriting, support, growth and product. This section tests the claim on four tracks. It owns the AI ledger; cost lines come from NU8 and credit outcomes from NU5.

**(a) Cost-efficiency ledger — does AI show up in cost?**

| Test | Metric | This Q | Prior-Year Q | Direction needed |
|---|---|---|---|---|
| Support automation | Share of support conversations handled by AI agents (by country) [claimed] | | | up |
| | Customer support and operations ÷ average active customers; customer-services and collection lines (statements) | | | **down**, FXN |
| | Cost to serve per active customer, FXN | | | down, or growing slower than ARPAC |
| Workforce | Headcount; net revenue per employee; personnel cost (salaries + SBC) ÷ net revenue | | | revenue per head up; personnel % down |
| Engineering | Throughput, cycle-time and token-usage claims [claimed] | | | recorded, not scored |
| Compute cost | Infrastructure and data processing ÷ net revenue; capitalized software and intangibles growth; D&A | | | should grow slower than the savings |
| **Net effect** | (Personnel + support savings vs prior-year ratio) − (increase in infrastructure cost vs prior-year ratio), in $ and bps of efficiency ratio | | | positive |

**(b) Underwriting — does AI improve credit, or just grow it?**
- Deployment map: which portfolios run on nuFormer (country × product), since when, and the model generation.
- Claimed uplift vs evidence: record each claim (share gains, limit increases "with resilience", approval rates). The evidence that counts: vintage or cohort delinquency of AI-driven originations and limit increases at 6, 12 and 18 months; Stage 2 formation in the portfolios where the model went live; risk-adjusted yield on the expanded limits.
- **Seasoning clock.** For each deployment, the first quarter in which a 12-month-seasoned read is possible (Brazil cards: Q4-26; Mexico cards and Brazil unsecured: Q1-27). Before that date the verdict is *unproven*, never *confirmed*.
- Cross-link: NU5's "intentional risk expansion" is the same decision seen from the loss side. If management credits AI for the growth, AI owns the losses that follow.

**(c) Product innovation — stage ladder.** One row per AI-native product or feature (AI Private Banker functions, AI-assisted payments, AI-native app journeys from "Workflow Reinvention", agentic features, AI-priced lending, anything new):

| Stage | Meaning | Evidence required |
|---|---|---|
| A0 | Announced | stated intent, no launch |
| A1 | Live | available to customers; scope stated |
| A2 | Usage disclosed | users or volumes given, with a definition |
| A3 | Economics disclosed | conversion, cross-sell, retention or revenue effect quantified |
| A4 | Visible in the P&L | an NU2 / NU3 line moves and management ties it to the product |

Credit only primary disclosure. A product that stays at A2 for four quarters is engagement, not monetization. Record whether a usage metric keeps the same definition quarter to quarter.

**(d) Disclosure log and commitments.** Rolling table of every AI metric by quarter (value or "not given"). A metric that stops being reported is logged as a **disclosure fade** and flagged in NU12. Track the dated promises: AI-native experiences reaching customers "during 2026"; the "2–5× more productive" workforce framing [Call Q2-26]; any Investor Day AI targets.

**Verdict (owned here), one line per track:**
- Cost efficiency: **VISIBLE** (per-customer cost or personnel ratio falling net of compute) / **OFFSET** (savings matched by technology cost) / **NOT VISIBLE** / **CLAIMED ONLY**.
- Underwriting: **CONFIRMED** (seasoned vintages at or below prior loss rates with higher limits) / **UNPROVEN** (inside the seasoning clock) / **CONTRADICTED** (losses rising in AI-expanded portfolios beyond mix).
- Product innovation: highest stage reached and the number of products at A3 or above.

**Reads:**
- **Activity metrics are not savings.** "60% of conversations" and "throughput +50%" matter only when customer-support cost per customer or personnel cost as a share of net revenue falls. If cost to serve keeps rising, say that the claimed automation is not yet in the numbers and name what is absorbing it (volume, transaction costs, new markets).
- **Flat headcount with fast revenue growth is the strongest evidence available** — net revenue per employee is the cleanest AI-leverage measure Nu's disclosure allows. Compute it every quarter.
- **AI shifts cost from people to compute.** Lower personnel cost with higher technology cost is progress only if the sum falls as a share of net revenue.
- **Capitalized software can hide the cost.** Intangibles growing much faster than opex means spending is going to the balance sheet; add capitalized development to the cost view.
- **Underwriting AI is the highest-stakes use and the slowest to verify.** A model that grows limits faster looks identical to looser underwriting until vintages season.
- **Management crediting AI for lower personnel cost in a quarter that also beat its efficiency plan** is a testable claim next quarter: the saving should persist when the deferred spending lands.

---

## NU10. Geographic Build & New Frontiers

**Core markets beyond Brazil:**

| Metric | Mexico | Colombia | Notes |
|---|---|---|---|
| Customers; share of adults; net adds | | | |
| Deposits; cost of funding vs benchmark; loan-to-deposit | | | NU7 |
| Credit portfolio growth; card position | | | |
| ARPAC vs Brazil at the same cohort age | | | when given |
| Profitability status | | | break-even → contribution |
| Licence-enabled products (payroll accounts, insured deposits) — uptake | | | |
| Regulatory items (payments law, usury cap) | | | NU13 |

**Frontier stage ladder** — Nu US, Nu Global, and any new market:

| Stage | Meaning |
|---|---|
| F0 | Announced / licence applied |
| F1 | Live on a partner or limited model |
| F2 | Customers or balances disclosed |
| F3 | Own licence operating; credit product live |
| F4 | Unit economics disclosed; scale-up authorized |

Record for each: stage, the datapoint that moved it, spend against the ≤100 bps envelope, and the gate management named for further investment (product-market fit, unit economics, regulatory checkpoints).

**Reads:**
- **Mexico is the only second engine that matters to the thesis today.** The test is whether the bank licence shows up in payroll accounts and lower-cost deposits, and whether profit follows break-even. Customer adds alone are not the read.
- **"Customers in N countries / all 50 states" is reach, not scale.** Frontier credit goes to F2 only with customer or balance numbers.
- **The US launched on a partner bank, not the charter.** Track the charter separately (OCC conditions, FDIC, Federal Reserve) and what capital it will need (NU11).
- **The envelope is a ceiling on the efficiency ratio, not on capital or management attention.** Note equity injected into new entities and associate losses (Tyme) outside the ratio.

---

## NU11. Capital, Liquidity & Capital Return (annotations to core 3f / 3g)

**(a) Core 3f extra rows** (mark the core's inventory row n/a): cash and securities; credit card receivables and loans, net; deposits; borrowings; total equity; tangible equity (derived); regulatory capital ratios by entity vs minimum; excess capital in operating entities and cash at Nu Holdings when disclosed; deferred tax assets.

**(b) Core 3g treatment (owned here).** A bank's operating cash flow moves with deposits taken and loans made, so it is not a free-cash-flow measure. Write core FCF as **"n/m for a bank — see NU11"** and use **capital generation** instead: net income − growth in required capital (ΔRWA × minimum ratio) = capital freed for buybacks or new markets. Capital allocation: buybacks (amount, shares, average price vs current price, remaining authorization), equity injected into Mexico, Colombia, the US bank and Nu Global, investments in associates. No dividend to date.

**(c) Shares.** Class A and Class B (founder control via Class B); share-based compensation; diluted share count; buyback vs SBC issuance — is the count actually falling?

**Reads:**
- **CET1 falling while ROE is 30%+ means growth is consuming capital faster than earnings add it** — check RWA growth against net income before calling the franchise self-funding.
- **Excess capital flatters or depresses ROE depending on the direction of the cycle.** NU's reported ROE carries several billion of idle capital; show ROE both ways (Appendix).
- **Buybacks funded while launching new banks** is a statement that management sees excess capital. Test it against the capital ratio trend and the US charter's needs.
- **A rising deferred tax asset** is partly excluded from regulatory capital — connect it to the tax story in NU1.

---

## NU12. Guidance, Commitments & Credibility (annotates core 3e)

Nu gives almost no numeric guidance, so the core 3e table is short. Render what exists and add:

| Commitment | First stated | Current wording | Status this quarter |
|---|---|---|---|
| FY efficiency ratio range | | | on track / beat / revised |
| Nu US + Nu Global ≤100 bps of efficiency ratio per year (2026, 2027) | | | within / at risk |
| Effective tax rate direction (steady state) | | | |
| Risk-adjusted NIM and cost-of-risk color for next quarter | | | |
| AI timeline (AI-native experiences in 2026; model deployments) | | | NU9 |
| Licences — Brazil bank, US charter | | | NU10 |
| Investor Day targets (when published) | | | score from the next print |

**Logs (owned here):**
- **"Expected and did not happen."** Items management flagged that failed to appear (e.g. a guided efficiency step-up), with the reason given and the new date.
- **Re-framing log.** New metrics that arrive when old ones weaken ("recurring" risk-adjusted NIM, delinquency on interest-earning balances, managerial ratios), and metrics that stop appearing (adjusted net income, loan-to-deposit, AI statistics, cohort charts).
- **Forward IOMA:** not computable — no revenue or pre-tax guide. Write "not computable" in core 3e; do not derive one from the efficiency guide alone.

**Credibility score:** count commitments met, moved and dropped over the trailing four quarters. A guide beaten because spending moved to the next quarter is "moved", not "met".

---

## NU13. Cross-Examination — Macro, Regulators, Peers & Attribution Test

This section applies the **claim-check skill's method** to Nu's standing explanations every print: turn each into a testable prediction, gather outside evidence, size-check it, give a verdict. For a new "why did Nu perform this way" question beyond the ledger, run claim-check in full. This section owns all outside data and all attribution verdicts.

**Intake (extends core Step 0; never blocks the report — label anything stale):**
- **Brazil system data** (Banco Central do Brasil credit statistics): household delinquency over 90 days for credit cards (revolving and installment) and non-payroll personal loans; household debt-service ratio; credit growth; Selic.
- **Peers, same quarter:** Itaú Unibanco, Bradesco, Santander Brasil (card and personal-loan delinquency, cost of risk, tax rate); digital peers Inter&Co, Mercado Pago's credit book (MercadoLibre), PicPay and PagBank where public. Mexico: BBVA México, Banorte, and CNBV system data. Fetch the releases or ask Yi.
- **Policy rates and FX:** Selic, Banxico, Colombia's rate; BRL, MXN, COP vs USD, quarter average and end.
- **Regulation:** over-indebtedness and macroprudential measures, renegotiation programs, payroll-loan and FGTS rules, interchange and interest caps, brand-name and licence rules, CSLL and the consumption-tax reform; Mexico payments law; Colombia usury cap.

**Standing attribution ledger:**

| Management claim | Prediction if true | Evidence to pull | Verdict |
|---|---|---|---|
| The rise in early delinquency is seasonal | Same-quarter moves in prior years are similar; system data show the same pattern; it reverses next quarter | Nu's own history; central-bank series | |
| The rise in 90+ is mix and intentional risk expansion, not deterioration | Ratio on interest-earning balances and at constant mix is stable; recurring risk-adjusted NIM rises | NU5 mix-adjusted ratios; NU6 | |
| Nu's card delinquency holds while the industry deteriorates | Peer and system card delinquency rising faster than Nu's on a comparable basis | Peer releases; central-bank data | |
| Nu accelerated safely while the market slowed | Peers cut origination; Nu's new vintages perform at or better than older ones | Peer loan growth; vintage data | |
| AI lets Nu grow limits with resilience | NU9 seasoning evidence | NU9 | |
| Operating leverage drove efficiency | Ratio excluding the gross-up also improves | NU8 | |
| One-time items explain the margin move | Item is quantified, unrelated to customer credit, and its category does not recur | NU6 ledger | |
| Deposit repricing lowers funding cost without hurting the franchise | Deposits and primary-bank share hold | NU7; NU2 | |

Verdicts: **SUPPORTED / PARTLY SUPPORTED / NOT SUPPORTED / UNTESTABLE this quarter** — with the size of the effect. Management may well be right; say so when the evidence agrees.

**Reads:**
- **A lender growing 30%+ while peers retrench is either better at underwriting or later to the losses.** Both look the same for about four quarters. The relative delinquency trend is the earliest outside evidence.
- **Peer tax rates are a check on NU1.** If large Brazilian banks show no comparable drop in effective rate, Nu's is structure-specific.

---

## NU14. NU-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate catch-all. Items with an owner elsewhere are not repeated.

- **Regulation and tax.** New central-bank rules on household indebtedness; interest or interchange caps; betting-related restrictions; consumption-tax reform regime for financial services; any change to interest-on-capital deductibility.
- **Licences and approvals.** Banco Porto Real closing; OCC, FDIC and Federal Reserve steps; new country licences.
- **Legal.** Class actions and tax assessments in Brazil, Mexico and Colombia (a Colombian class action over the financial-transactions tax has been reported in secondary coverage — check the 20-F and the contingencies note).
- **Counterparty events.** Further exposure to payment institutions or partners in liquidation; partner-bank dependence in the US.
- **Corporate actions.** M&A (management calls the bar "very, very high"), stakes in other digital banks, changes to the Tyme holding.
- **Crypto and stablecoin.** Volumes, custody or regulatory items tied to Nu Global.
- **Leadership.** CFO transition follow-through, country-head changes, founder share sales or pledges.
- **Operational events.** Outages, fraud or security incidents, data-privacy matters.

If none surface, write "no NU-specific overlay items this quarter."

---

## NU15. NU-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A verdict table plus a 2–3 sentence close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Earnings quality — pre-tax vs net income growth, tax and FX contribution, gross-up trend | | | NU1 |
| 2. Flywheel — customers, activity, ARPAC, spend | | | NU2 / NU3 |
| 3. Credit growth — pace, mix, leverage per customer | | | NU4 |
| 4. Asset quality — mix-adjusted delinquency, formation, coverage, risk-expansion return | | | NU5 / NU13 |
| 5. Margins and funding — recurring risk-adjusted NIM, cost of deposits | | | NU6 / NU7 |
| 6. Operating leverage — efficiency on both bases, IOMA on both bases, ROE normalized | | | NU8 / core 3c |
| 7. AI adoption — cost efficiency / underwriting / product stage | | | NU9 |
| 8. Geographic build — Mexico progress; frontier stages and envelope | | | NU10 |
| Modifiers — capital and buybacks; commitment credibility; attribution verdicts. Any one can overturn a pillar read; say so when it does | | | NU11 / NU12 / NU13 |

**Standing synthesis questions (owned here):**
1. **Would this quarter's net income growth survive a steady-state tax rate and constant FX?** Give the number.
2. **Is credit growth being paid for?** Recurring risk-adjusted NIM up with delinquency explained by mix = yes; 90+ and Stage 2 rising on interest-earning balances with coverage falling = no.
3. **Is AI lowering the cost of running the bank, net of compute — and is there any seasoned evidence on AI-driven underwriting yet?**

A quarter with record net income but IFRS pre-tax growth below revenue growth, a falling tax rate, rising mix-adjusted delinquency and falling coverage is a **negative quarter regardless of ROE** — say so. A quarter with IFRS pre-tax income growing at least as fast as revenue, stable mix-adjusted delinquency and falling per-customer cost is the bull quarter even if the headline misses.

**Doctrine-language log (owned here):** track wording and airtime on "recurring", "intentional risk expansion", "seasonality", "customer primacy", "optionality" (capital), "AI-first / rebuilding banking around AI", "not a run-rate", and the Mexico-as-Brazil framing.

**Close (2–3 sentences):** the earnings-quality verdict with the tax-and-FX share of growth, the asset-quality verdict with the single datapoint that moved it, and any AI claim or commitment that was confirmed, missed, withheld or re-framed.

---

## Appendix: IOMA & ROE Conventions, Chart Grid, Valuation Hook & Durable Franchises

**IOMA conventions for NU (owned here; render in core 3c-1).** Set by Yi (Nov 2026): **IOMA = ΔPre-tax income ÷ ΔRevenue, YoY.** Nu reports no operating-income line; pre-tax income is the nearest equivalent and it sits above the tax effects NU1 isolates.
- **Render two rows every quarter, side by side:**
  - **"IOMA (pre-tax, IFRS)"** = ΔIFRS profit before income taxes ÷ ΔIFRS total revenue. **Headline.** Audited statements, no gross-up.
  - **"IOMA (pre-tax, managerial)"** = Δmanagerial EBT ÷ Δmanagerial revenue. The company's own framework; includes the tax-equivalency gross-up in both numerator and denominator.
  - Explain the gap in one line using NU1 (the gross-up's YoY change ÷ the revenue delta).
- **One-time items:** apply the core 3c-2 rules — only items disclosed with an amount, gains as well as charges, both periods. Show the row as reported and excluding them.
- **FX:** the default uses reported USD figures in both periods. If the company gives FXN pre-tax growth, add an FXN row; otherwise note that FX scales numerator and denominator alike and mainly affects the size of the deltas, not the ratio.
- **Interpretation for a lender:** revenue here is gross of funding cost and credit losses, so the thresholds in core 3c-1 run lower. Use: >30% strong; 20–30% healthy; 10–20% weak leverage; <10% growth without profit. A low IOMA with a rising cost of credit is provisioning, not opex — say which cost line absorbed the revenue (funding, credit, taxes on revenue, opex).
- **Seasonality:** Q1 carries the delinquency peak, so Q1 IOMA is structurally the weakest of the year; compare Q1 with prior Q1s.
- **Forward IOMA:** not computable (NU12).
- **Variants on request:** "do FY vs FY", "IOMA on gross profit" (ΔPre-tax income ÷ Δgross profit), or net-revenue basis.

**ROE conventions (core 3c-2 financials exception — owned here):**
- **ROE replaces ROIC.** Deposits and borrowings are operating funding, so invested capital is not meaningful. Label ROE and say why.
- **Rows in the 3c-2 table:**
  1. **Reported ROE** (company).
  2. **Normalized ROE** (headline) = annualized normalized net income ÷ average total equity. Normalized net income = net income ± quantified one-time items after tax (NU6 ledger) − deferred-tax remeasurement gains (NU1). Same treatment in the prior-year quarter.
  3. **Tax-normalized ROE** = IFRS pre-tax income (excluding one-time items) × (1 − guided steady-state tax rate) annualized ÷ average equity. This is the return the business earns once the tax rate stops falling.
  4. **ROE excluding excess capital** — equity less cash held at Nu Holdings and regulatory excess in operating entities, when disclosed; memo row.
  5. **ROTE** on tangible equity (equity − goodwill − intangibles); memo row.
- **Hurdle:** ≈13% cost of equity for a US$-reporting Latin American consumer lender (module setting; replaces the core's generic proxy in this slot).
- Read ROE with CET1 (NU11): a high ROE with a falling capital ratio is leverage, not only profitability.

**Operating Trend Charts (core Step 2b) — NU grid.** Basis: Managerial P&L for items 1–4 (the basis of the only guided ratio), labeled. Core items: revenue (managerial gross revenue); gross profit (managerial); cost lines as % of net revenue — customer support and operations, G&A, marketing; pre-tax income in place of operating income, **two charts** (IFRS and managerial). Module additions at the end of the grid: cost of credit (% of revenue); efficiency ratio with the FY-guide panel (`fmt` pct); risk-adjusted NIM, reported and recurring; NPL 15–90 and 90+; IFRS effective tax rate; cost to serve per active customer.

**Valuation hook (for the universal valuation module):** P/E on trailing and forward earnings, shown on reported and on **tax-normalized** EPS; P/TBV against normalized ROE; a growth-adjusted read (P/E ÷ FXN net-income growth, and ÷ IFRS pre-tax growth); market value per active customer against annualized ARPAC and gross profit per customer. Track how much of consensus EPS growth depends on the tax rate staying low.

**Named durable franchises (Waymo / TPU precedent — track explicitly every quarter):** Nubank; NuAccount / Nu Account; Cajitas (Mexico); Ultravioleta; NuCel; NuPay; Nu Marketplace; NuScore; NuCoin; Croma (launched Jul 2026 for "Super Core" customers — RE-VERIFY what it is); nuFormer; AI Private Banker; Nu US (with partner Lead Bank; charter entity Nubank, N.A.); Nu Global; associate Tyme. Programs and rails: PIX, Desenrola, FGTS, SPEI / CLABE, Bre-B. Peer franchises: Itaú, Bradesco, Santander Brasil, Inter, PicPay, Mercado Pago, PagBank; BBVA México, Banorte. Model versions, agent names and feature names rotate — capture those at runtime only.
