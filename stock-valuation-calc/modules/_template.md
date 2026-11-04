# [Company] ([TICKER]) — Valuation Module

**Method:** [SOTP / single-multiple / DCF / other] — read `methods/[file].md` for the mechanics.

[One paragraph: what the decomposition is and why this company is valued this way rather than on a
consolidated multiple. The reasoning matters — it's what lets a future run tell whether the
methodology still fits.]

---

## Dictated Assumptions

Specified by the user and authoritative. Apply exactly; do not substitute.

| Business line | Growth rate | Multiple | Applied to |
|---|---:|---:|---|
| | | | |

State what each multiple is a multiple *of* (NTM revenue, EBITDA, earnings) — this determines
whether the sum is an enterprise value or an equity value, and therefore whether the balance sheet
bridge applies.

User overrides in conversation govern that run and are labelled as overrides; they are not written
back here unless the user says the change is permanent.

---

## Disclosed Lines — Mapping and Traps

| As disclosed by [Company] | Treatment | Note |
|---|---|---|
| | | |

Document every place where the dictated methodology's line names don't match what the company
actually discloses. These mismatches are where valuations quietly go wrong. For each one, give a
default treatment and a rule for what to flag in the report.

Also note any subtotals that must not be used as lines (double-counting risk) and any history of
segment restatement.

---

## Revenue / Metric Reconciliation (required)

State the identity that must tie for each period — the named lines plus the excluded lines equal
the reported total. If it doesn't tie, a line is missing or a subtotal has been used.

---

## Net Cash Definition

| Item | Treatment |
|---|---|
| Cash and cash equivalents | Include |
| Marketable securities | Include / Exclude |
| Short-term debt | Deduct |
| Long-term debt | Deduct |
| [Company-specific items] | |

Name the items deliberately excluded so they can be picked up in the exclusions memo.

---

## Share Count Convention

[Which count, from which document, as of when — and why. State the cross-check and the tolerance
at which both get reported.]

---

## Exclusions Memo

Everything carried at zero, and what it might be worth if credited:

-

---

## Sensitivity Grid

- **Rows:** [assumption driving the largest line by value]
- **Columns:** [assumption driving the fastest-growing / most contested line]
- **Cells:** value per share; base case highlighted
- **Increments:** [steps]

---

## Assumption vs. Reality Check

[Which lines to compare against reported run-rate, and which divergences deserve explicit
quantification in the report. Factual comparison only — no adjustment.]

---

## Report Notes

- Units and rounding conventions
- Required labels for any line whose name differs from the company's own disclosure
- Ticker/share-class notes affecting which price the upside is computed against
