# Airbnb (ABNB) — Valuation Module

**Method:** Single-metric forward multiple — read `methods/single-metric.md` for the mechanics.

Airbnb is valued on **LTM normalized free cash flow**. One business line, one metric: the company's
cash generation is the story, but its *reported* operating cash flow is distorted by two things the
methodology deliberately strips — a large interest-income stream earned on cash balances (a
financial return, not a marketplace return, and one that would double-count against the net cash
credited separately in the bridge) and episodic one-time items. The dictated formula converts the
cleaned LTM figure into equity value in one line:

> **Equity value = LTM normalized FCF × (1 + 15%) ÷ (1 + 3%) × 35 + net cash**

Dictated 2026-08-08.

---

## Dictated Assumptions

Specified by the user and authoritative. Apply exactly; do not substitute.

| Assumption | Value | Applied to | Basis |
|---|---:|---|---|
| FCF growth rate | 15% | LTM normalized FCF → NTM | user-dictated |
| Stock dilution rate | 3% | Divides the grown FCF (haircut, not share-count growth) | user-dictated |
| Multiple | 35.0x | Grown, dilution-adjusted normalized FCF | user-dictated |
| Tax rate on interest-income strip | 18% | After-tax interest income deduction | user-dictated (explicitly **not** 21% statutory) |
| Net cash | Added after the multiple | Bridge per definition below | module default — confirm on first run |

Order of operations, exactly as dictated:

1. **NTM normalized FCF** = LTM normalized FCF × 1.15
2. **Dilution-adjusted** = ÷ 1.03 — dilution is applied *inside the value* as a haircut. The share
   count in the per-share step stays the **current** reported diluted count; do not also roll it
   forward 3% (double count — see `single-metric.md` M-3).
3. **Operations value** = × 35.0
4. **Equity value** = + net cash
5. **Per share** = ÷ current diluted shares outstanding

User overrides in conversation govern that run and are labelled as overrides; they are not written
back here unless the user says the change is permanent.

---

## Normalized FCF Definition (dictated)

**Normalized FCF = LTM cash flow from operations − after-tax interest income − extraordinary /
big one-time or temporary items that distort the long-term cash flow picture.**

| Component | Treatment | Mechanics |
|---|---|---|
| Cash flow from operations (GAAP CFO) | Base | Sum of four consecutive quarters from the cash flow statements supplied |
| Interest income | **Deduct, after tax** | LTM interest income (P&L line) × (1 − **18%**). Show the pre-tax figure, the tax, and the net deduction as three lines |
| One-time / temporary items | **Deduct (or add back) case by case** | Enumerate candidates each run per `single-metric.md` M-2 and confirm with the user before adjusting. No hard-coded list |
| Capital expenditure | **Not deducted** | Deliberate: the dictated definition is CFO-based. ABNB capex is small; note its LTM amount in the report so the reader sees what a capex-inclusive figure would look like, labelled *not used* |

**Why the interest-income strip exists:** Airbnb earns substantial interest on both its corporate
cash and the guest funds it holds between booking and check-in. That income sits inside CFO but is
a return on financial assets, not on the marketplace. The methodology credits shareholder cash
separately in the net cash bridge — leaving the yield in the multiplied base would count the same
asset twice. The 18% tax rate is dictated; badge it `user-dictated` in every ledger.

**One-timer discipline:** candidates to look for in the CFO statement and footnotes include tax
settlements, lodging-tax and legal reserves/settlements, restructuring, and any working-capital
swing that is genuinely non-recurring rather than seasonal. Present the candidate table; the user
decides. Items considered and kept in the base are listed as such.

---

## Disclosed Lines — Mapping and Traps

| As disclosed by Airbnb | Treatment | Note |
|---|---|---|
| "Funds receivable and amounts held on behalf of customers" (asset) / "Funds payable and amounts payable to customers" (liability) | **Exclude both from net cash** | Guest money in transit, not shareholder cash. The two largely mirror each other; crediting the asset without the liability (or vice versa) silently mis-states net cash by billions |
| CFO swings from funds payable | Keep in CFO base | Highly seasonal (builds into peak-booking quarters, unwinds after). Over a proper four-quarter LTM it substantially nets out — verify the LTM contribution and flag if it is material, but it is seasonality, not a one-timer |
| "Unearned fees" | Keep in CFO base | Deferred service fees; normal seasonal working capital, not a one-timer |
| "Interest income" (P&L) | The strip line | Use this reported line only — do not reconstruct interest income from "other income (expense), net", which carries FX and other items |
| Restricted cash | Exclude from net cash | Not freely available; name in the exclusions memo |

**Share classes:** Airbnb has multi-class stock (A / B / H); only Class A trades as ABNB. Use the
**total diluted share count across classes** from the press release per-share tables, and compare
against the Class A market price. Note the convention in the report.

---

## Metric Reconciliation (required)

The four quarterly CFO figures must sum to the LTM base, and must tie to any disclosed
annual/cumulative CFO for overlapping periods (FY figure minus stub quarters, shown). The
normalization bridge (reported LTM CFO → strips → normalized FCF) must foot exactly.

---

## Net Cash Definition

**Module default — dictated by no one yet; confirm with the user on the first run, then mark
confirmed here.**

| Item | Treatment |
|---|---|
| Cash and cash equivalents | Include |
| Short-term investments / marketable securities | Include |
| Funds held on behalf of customers (and matching liability) | **Exclude both** |
| Restricted cash | Exclude |
| Current + long-term debt, incl. convertible notes at principal | Deduct |
| Operating lease liabilities | Exclude; name in exclusions memo |

---

## Share Count Convention

Current diluted shares outstanding from the latest press release per-share tables (all classes),
as-of date stated. **Do not grow the count by 3%** — dilution is already applied as the ÷1.03
haircut in the formula. Cross-check against the cover-page outstanding count; report both if they
diverge by more than ~1%.

---

## Exclusions Memo

Carried at zero / left out of the headline number:

- Restricted cash and funds held on behalf of customers (with matching liability)
- Operating lease liabilities
- Capex (definitionally excluded from the FCF base — LTM amount shown as reference, *not used*)
- Any equity investments on the balance sheet, unless the user dictates a mark

---

## Sensitivity Grid

- **Rows:** multiple — 25x to 45x in 2.5x steps, base **35x** highlighted
- **Columns:** FCF growth — 5% to 25% in 2.5% steps, base **15%** highlighted
- **Cells:** value per share; breakeven cell (value = market price) annotated
- **One-way add-on:** reported-CFO base vs normalized base, if normalization moved the base > 5%
  (per `single-metric.md` M-7); and dilution at 0% / 3% / 6% as a small one-way strip

---

## Assumption vs. Reality Check

Compare, factually and without adjusting:

- **15% growth** vs Airbnb's latest reported YoY growth in CFO / company-reported FCF (LTM basis)
- **3% dilution** vs the actual YoY change in diluted share count — Airbnb repurchases stock, so
  reported net dilution may be below 3% or negative; state the reported figure and the gap
- **35x** vs the implied market multiple at the current price: (market cap − net cash) ÷ NTM
  normalized FCF (per `single-metric.md` M-6)

---

## Report Notes

- Currency USD; FCF and cash items in $M, per share to two decimals, multiple to one decimal
- The report's normalization bridge is the centerpiece — reported CFO to normalized FCF, every
  strip a signed line with provenance badge (the 18% tax rate badged `user-dictated`)
- File naming: `ABNB_NFCF_Valuation_<YYYY-MM-DD>.html`
- Label the headline metric "normalized FCF (user-defined)" so a future reader does not mistake it
  for Airbnb's own reported FCF, which is defined differently (CFO − capex, interest income kept)
