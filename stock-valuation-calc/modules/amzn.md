# Amazon (AMZN) — Valuation Module

**Method:** Sum of the parts — read `methods/sotp.md` for the mechanics.

Amazon is valued by decomposing net sales into the **seven product-and-service lines of the
supplemental disaggregation table** ("Net sales by groups of similar products and services" in the
press release / 10-Q), rolling each forward one year, and multiplying. The decomposition exists
because the lines have radically different economics that the consolidated multiple obscures:
Online stores is low-margin 1P gross revenue that deserves a low multiple, Third-party seller
services and Advertising are high-margin fee/take-rate revenue on the same commerce flywheel, and
AWS is a hyperscale cloud business growing at a different rate from everything else. The user's
prior spreadsheet model (Q4 2024 – Q3 2025 LTM base) is the origin of this methodology; this
module supersedes it.

**Two blocks: operating businesses and a net cash & investments bridge (dictated).** The bridge
deliberately includes Amazon's investment portfolio at balance-sheet carrying value — this is where
the Anthropic stake is credited. No corporate cost block and no separately-marked non-operating
asset block have been dictated; see the Anthropic note below before treating the latter as settled.

---

## Dictated Assumptions

Specified by the user and authoritative. Apply exactly; do not substitute.

### Operating businesses

| Business line | Growth rate (TTM → NTM) | EV / NTM revenue multiple |
|---|---:|---:|
| Online stores | 12% | 2.0x — **see unresolved flag below** |
| Physical stores | 5% | 1.0x |
| Third-party seller services | 14% | 6.0x |
| Advertising services | 24% | 10.0x |
| Subscription services | 15% | 5.0x |
| AWS | 28% | 10.0x |
| Other | 0% | 1.0x |

All multiples are applied to **NTM revenue** and are therefore enterprise-value multiples. The
block sums to an enterprise value of operations, before the balance sheet.

**Provenance of these numbers:**

- **Multiples** — user-dictated in the original spreadsheet and confirmed unchanged on 2026-07-31.
- **Growth rates** — refreshed on 2026-07-31 at the user's instruction to reflect the latest
  reported run-rates (the spreadsheet's rates were set against a Q3 2025-era base and had gone
  stale). They were set from the Q1 2026 print, cross-checked against Q4 2025, and are expected to
  be re-examined against each new print via the assumption-vs-reality check. Original spreadsheet
  rates for reference: Online stores 10%, Physical stores 5%, 3P 10%, Advertising 20%,
  Subscription 10%, AWS 20%, Other 0%.
- **Other at 0%** — retained from the spreadsheet as deliberate conservatism, not staleness: the
  line was growing mid-single digits when the user set 0%, and grew ~9% in FY 2025. It is ~$6B at
  1.0x, so the choice is immaterial to the total; note it in the exclusions/conservatism notes
  rather than silently updating it.

### ⚠ Unresolved — Online stores multiple discrepancy

The user's original spreadsheet **states 2.0x** in the multiple column for Online stores, but the
**computed value in the same row implies 1.5x** (261,855 × 1.10 × 1.5 = 432,060.75; at 2.0x the
row would be 576,081). The stated multiple has been carried into this module per the user's
"multiples stay the same" instruction, but the two readings differ by roughly **$150B of value**
(~14% of the old total). **Ask the user which governs before the first run's report is final**,
and delete this flag once resolved, logging the resolution in `CHANGELOG.md`.

---

## Amazon's Disclosed Revenue Lines — Mapping and Traps

### Trap 1 — Use the disaggregation table, not the reportable segments

Amazon's **reportable segments are North America, International, and AWS**. The methodology's
seven lines come from a *different* table: the supplemental disaggregation of net sales by groups
of similar products and services. Both appear in every press release and 10-Q. Never mix them —
North America / International cut the same revenue geographically that the seven lines cut by
product, and combining tables double-counts. AWS is the one line that appears identically in both.

| As disclosed (disaggregation table) | Treatment | Note |
|---|---|---|
| Online stores | Line 1 | 1P retail: Amazon sells owned inventory, revenue is **gross** product sales (incl. digital media content). Low-margin gross revenue — hence the low multiple. |
| Physical stores | Line 2 | Whole Foods, Amazon Fresh, Go — sales at the store only; online grocery orders sit in Online stores. |
| Third-party seller services | Line 3 | **Fee revenue, not GMV**: commissions, FBA fulfillment and shipping fees. 3P GMV is several times this line; do not "gross it up". |
| Advertising services | Line 4 | Sponsored ads, display, video (incl. Prime Video ads). Sales *to* advertisers; primarily lands in NA/International segments, not AWS. |
| Subscription services | Line 5 | Prime membership fees plus digital video, audiobook, music, e-book subscriptions. Annual fees recognized ratably. |
| AWS | Line 6 | Identical to the AWS reportable segment. Compute, storage, database, AI/ML. |
| Other | Line 7 | Various offerings, small individually — includes health care services, shipping services to non-Amazon sellers. |
| *Consolidated / Total net sales* | — | Reconciliation target. The seven lines must sum to it exactly each quarter. |

### Trap 2 — Revenue quality differs by an order of magnitude across lines

The multiple spread (1x–10x) is the methodology's core judgment: a dollar of Online stores revenue
is gross merchandise cost passed through at thin margin, while a dollar of Advertising or 3P fee
revenue is high-margin take-rate revenue. Keep the lines as disclosed; never reallocate revenue
between 1P and 3P even though the businesses share the same flywheel, and never convert the 3P fee
line into GMV terms.

### Trap 3 — Prime Day quarter shifts

Prime Day's timing has moved between Q2 and Q3 in some years (management flagged the Q2 2026
guidance as assuming Prime Day falls in Q2). This shifts Online stores, 3P, and Advertising
revenue between quarters without changing the TTM — but it distorts single-quarter YoY comparisons
used in the assumption-vs-reality check. Note it when the comparison quarter is affected.

### Trap 4 — FX runs through reported line growth

Amazon discloses cFX growth at the segment level and sometimes by line. In Q1 2026 FX was a ~2pp
tailwind to consolidated growth (17% reported vs 15% cFX), and larger on some lines (Online stores
+12% reported vs +9% cFX). The dictated growth rates were set from **reported** YoY; when the
reality check shows a large reported-vs-cFX gap, present both so the user can judge whether the
roll-forward is leaning on a currency tailwind.

---

## Revenue Reconciliation (required)

For each of the four trailing quarters: Online stores + Physical stores + Third-party seller
services + Advertising services + Subscription services + AWS + Other = **Total net sales** as
reported. There are no excluded revenue lines in this methodology — the seven lines are exhaustive
— so the tie-out must be exact. If it isn't, the table has been misread or a restatement has
landed; resolve before proceeding.

---

## Net Cash & Investments Definition (dictated 2026-07-31)

**The user has confirmed the SOTP bridges to equity value through net cash *and investments*.**
The original spreadsheet stopped at the sum of the parts; that total is operating EV only and is
superseded by this bridge. Since the multiples are EV multiples, the bridge is required for a
per-share value.

| Item | Treatment |
|---|---|
| Cash and cash equivalents | Include |
| Marketable securities | Include |
| Investments (equity and other, at balance-sheet carrying value) | **Include** — this is where the Anthropic stake and any other holdings (e.g. Rivian) are credited |
| Short-term debt (current portion) | Deduct |
| Long-term debt | Deduct |
| Operating lease liabilities | Exclude — name in exclusions memo (large for Amazon: fulfillment network + AWS data centers) |
| Financing lease obligations | Exclude — name in exclusions memo alongside operating leases; do not fold in silently |

**Where the investments live on the balance sheet:** Amazon does not present a single "investments"
caption. Listed equity positions have historically sat inside marketable securities; private
positions (including the Anthropic stake, carried at fair value with gains through non-operating
income — $16.8B pre-tax in Q1 2026 alone) sit in other assets. The press-release balance sheet does
not break these out — **the 10-Q investment/fair-value footnotes do**. Ask for the 10-Q rather than
guessing the split, and show each component of the bridge with its source line.

**Convention in force (state it in every report):** the investment portfolio flows through the
bridge at **balance-sheet carrying value**. There is no separately-marked non-operating asset block
— so the same position must never appear in both places (S-4a Rule 1 in `methods/sotp.md`). This is
the same convention the user adopted for SpaceX in the GOOGL module.

---

## The Anthropic Stake — Convention and Remaining Question

**Resolved (2026-07-31):** the stake is credited **inside the net cash & investments bridge at
balance-sheet carrying value**, per the user's dictation. It is not carried at zero and it is not
separately marked.

**What remains undictated:** whether to *ever* underwrite it at a mark instead. The user carries
Anthropic at a **$2.0T entity value** in the GOOGL module, and carrying value here is whatever
Amazon's fair-value accounting has caught up to — the two can diverge by hundreds of billions.
Show the gap as reference chips in every report (carrying value used prominently; the observable
mark and the implied value at the user's $2.0T underwrite as muted *not used* chips), so the
choice stays visible and revisitable. Do not switch to a marked block without the user saying so
— and if they ever do, the position must simultaneously come *out* of the bridge (S-4a Rule 1).

---

## Documents Required

The user supplies Amazon's quarterly earnings press releases — four covering the trailing four
quarters, or a set from which all four derive by subtraction (the Q4 release carries full-year
figures, so FY + the year-to-date quarters usually suffices; show the derivation).

**What the press release covers:** the disaggregation table (all seven lines), the reportable
segment results, the consolidated balance sheet, share counts, and cFX growth rates in the
narrative and supplemental tables.

**What it does not cover:** the current AMZN price (fetch, with as-of date); the balance-sheet
split of the investment portfolio — listed positions inside marketable securities vs. private
positions (Anthropic) inside other assets — which lives in the **10-Q investment and fair-value
footnotes** and is required for an auditable bridge; the observable Anthropic mark for the
reference chips (third-party sources — label per S-4a Rule 3).

---

## Share Count Convention

Use **common shares outstanding at the most recent balance sheet date**, stated with that date
(single share class; the count appears on the balance sheet and 10-Q cover). Cross-check against
diluted weighted-average shares from the EPS table; report both if they differ by more than
roughly 1%. Amazon's heavy stock-based compensation makes the denominator a rising one — note it,
don't adjust for it.

---

## Exclusions Memo (Amazon-specific)

Carried at **zero** in the headline number:

- **The mark-to-underwrite delta on investments.** The Anthropic stake (and any other holding) is
  credited at balance-sheet carrying value inside the bridge; any value above carrying — the
  observable mark, or the user's $2.0T Anthropic underwrite applied to Amazon's ownership — is
  excluded. Quote the size of that delta so the exclusion is a visible choice.
- **Operating and finance lease liabilities** — excluded from net debt per the dictated
  definition. Amazon's lease book is among the largest of any company; state its size so the
  exclusion is a visible choice.
- **3P GMV beyond the fee line** — not an exclusion in the accounting sense, but state once that
  the 3P line is fee revenue, so the multiple is on fees, not merchandise volume.

---

## Sensitivity Grid

- **Rows:** AWS multiple (base 10.0x) — the largest line by value (~36% of the old total)
- **Columns:** Third-party seller services multiple (base 6.0x) — the second-largest line and the
  most contested judgment (fee revenue on the commerce flywheel: is it worth software-like or
  retail-like multiples?)
- **Cells:** value per share; base case highlighted
- **Increments:** AWS 6x / 8x / **10x** / 12x / 14x; 3P 2x / 4x / **6x** / 8x / 10x

**Add a one-way sensitivity on the AWS growth rate** (20% / 24% / **28%** / 32%): the rate was
refreshed to a re-accelerating run-rate, and it compounds with the largest multiple in the build —
the single assumption doing the most work in the valuation.

**Add a one-way toggle on the Online stores multiple** (1.5x vs **2.0x**) until the discrepancy
flag above is resolved — it is worth ~$150B and the report should show both readings.

---

## Assumption vs. Reality Check

Compare each dictated growth rate against the most recent reported YoY growth for that line,
recomputed from the actual print each run. As set on 2026-07-31 against the Q1 2026 print
(Q1 2026 vs Q1 2025), every rate matches the then-latest reported run-rate by construction:

| Line | Reported YoY (Q1 2026) | cFX | Dictated | Set from |
|---|---:|---:|---:|---|
| Online stores | +12% | +9% | 12% | Q1 2026 print (Q4 2025: +10%) |
| Physical stores | +5% | +4% | 5% | unchanged from spreadsheet |
| Third-party seller services | +14% | +12% | 14% | Q1 2026 print (Q4 2025: +11%) |
| Advertising services | +24% | +22% | 24% | Q1 2026 print (Q4 2025: +22%) |
| Subscription services | +15% | +12% | 15% | Q1 2026 print (Q4 2025: +14%) |
| AWS | +28% | +28% | 28% | Q1 2026 print (Q4 2025: +24%) |
| Other | ~+9% (FY 2025) | — | 0% | deliberate conservatism, retained |

Standing points to restate in the check, updated each run:

- **FX direction.** Reported rates carried a ~2–3pp FX tailwind in the quarter the rates were set.
  If the dollar strengthens, the dictated rates embed a tailwind that has reversed — show the
  cFX comparison every run.
- **AWS is the swing.** The 28% rate was set at the fastest print in 15 quarters, on an
  accelerating trend (24% → 28%) with management pointing to AI demand and a large backlog.
  Acceleration cuts the risk both ways: the rate is at run-rate today but a deceleration would
  make it aggressive quickly. This line deserves the sentence of scrutiny each run.
- **Prime Day distortion.** When the comparison quarter's Prime Day timing shifted (Trap 3),
  single-quarter YoY is distorted for Online stores, 3P, and Advertising — note it rather than
  reading the distortion as trend.

Report the comparison. Do not adjust anything on the basis of it.

---

## Report Notes

- Revenue in **$ millions**, values in **$ billions**, per share to two decimals, multiples to one
  decimal.
- Label the source table explicitly: "net sales by groups of similar products and services" — so a
  reader knows these are not the reportable segments.
- Label the 3P line "Third-party seller services (fee revenue, not GMV)".
- Include the **% of total value** column; AWS + 3P + Advertising should visibly dominate, and the
  contrast with Online stores' revenue share (largest by revenue, modest by value) is the picture
  the methodology exists to draw — call it out.
- Single ticker: AMZN (NASDAQ). State the price and as-of date the upside is computed against.
- **HTML specifics for this module.** Give the Online stores 1.5x/2.0x discrepancy its own callout
  block with both totals shown until resolved. Give the bridge a dedicated callout naming the
  convention in force — investments credited at balance-sheet carrying value inside the bridge, no
  separately-marked block — with the Anthropic carrying value shown prominently and the observable
  mark plus the $2.0T-underwrite implied value as muted *not used* reference chips.
