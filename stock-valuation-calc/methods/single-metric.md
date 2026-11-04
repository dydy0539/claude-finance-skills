# Single-Metric Forward Multiple — Method Module

Shared mechanics for companies valued on **one metric** rather than a sum of the parts: take the
LTM figure of the dictated metric (revenue, operating income, a cash flow measure, or bookings),
roll it forward one year at the dictated growth rate, apply the dictated multiple, then bridge to
equity value. Used when a company's economics are well captured by a single line and a SOTP would
add decomposition without adding information.

The company module names the metric, the growth rate, the multiple, any normalization or
adjustment steps, and how (or whether) the net cash bridge applies. This file governs the
mechanics; the company module wins on any conflict.

---

## M-1 — Establish the LTM metric base

- Build the LTM figure from **four consecutive, non-overlapping quarters ending at the most recent
  reported quarter**, from the press releases supplied. Derive missing quarters by subtraction
  (Q1 = H1 − Q2, etc.) per SKILL.md Step 2b, showing the derivation.
- If the metric is a **company-defined non-GAAP figure** (free cash flow, bookings), take it from
  the company's own disclosure where one exists, and state the company's definition in the report.
  If the company does not disclose it, derive it per the company module's stated formula and show
  the derivation line by line.
- **Reconciliation:** tie the LTM base back to reported figures — the four quarterly values must
  sum to any disclosed annual/cumulative total for overlapping periods. Report the tie-out.

## M-2 — Normalization (only if the company module defines it)

Some modules dictate a *normalized* metric — the reported figure less items that distort the
long-term picture. Where defined:

1. Apply the module's **standing adjustments** (items stripped every run, e.g. after-tax interest
   income) mechanically, showing the arithmetic and the tax rate used.
2. **Enumerate candidate one-time items** from the source statements — tax settlements, legal
   reserves, restructuring, unusual working-capital swings — and present them as a table with
   amounts and direction **for the user's confirmation before deducting**. Do not hard-code a
   one-timer list in the module and do not deduct silently. Items the user waves off stay in the
   base and are noted as considered-and-kept.
3. Present a **normalization bridge**: reported metric → each adjustment as its own signed line →
   normalized metric. This bridge appears in the report even when no one-timers are found (showing
   only the standing adjustments), so every run documents that the search happened.

## M-3 — Roll forward and adjust

- **NTM metric = LTM (normalized) metric × (1 + dictated growth rate).** One step, one year; no
  compounding of multiple years unless dictated.
- If the module dictates a **dilution adjustment**, apply it exactly as the module states —
  typically dividing the grown metric by (1 + dilution rate) — and do **not** also grow the share
  count. The dilution haircut and a rolled-forward share count are the same adjustment in two
  places; applying both double-counts it. The share count used in M-6 stays the current reported
  diluted count.

## M-4 — Apply the multiple, and know what it produces

**Value = NTM (adjusted) metric × dictated multiple.**

State explicitly whether the product is an **enterprise value** or an **equity value** — this
determines whether M-5 applies:

- A multiple on revenue, bookings, or operating income prices the operations → **enterprise
  value** → net cash bridge applies.
- A multiple on a cash flow figure that already reflects the company's financial position (interest
  income and expense inside the metric, per the company module) may be dictated as producing
  **equity value directly** → no bridge. The company module says which; do not infer.
- Where a module strips interest income from the metric *and* credits net cash separately, that is
  deliberate — the strip exists precisely so the cash is not counted twice (once as yield inside
  the multiple, once in the bridge). Note this in the report when it applies.

## M-5 — Net cash bridge (if the module applies one)

Per the company module's definition and the SKILL.md Step 4b bridge table. The single-metric method
adds one discipline: **only include cash and investments that belong to shareholders.** Client or
customer funds held in trust (and their matching liabilities) are excluded from both sides — see
the company module's traps for where these hide.

## M-6 — Per-share value and market comparison

| Line | Amount |
|---|---|
| NTM (adjusted) metric × multiple | |
| Plus: net cash / (less: net debt) — if M-5 applies | |
| **Equity value** | |
| Diluted shares outstanding (current, per M-3) | |
| **Value per share** | |
| Current market price (as-of date) | |
| **Upside / (downside)** | % |

Also report the **implied multiple at the current price** — market cap (less net cash where the
bridge applies) ÷ NTM metric — so the dictated multiple can be read against what the market is
paying today.

## M-7 — Sensitivity

Two-way grid on **growth rate × multiple** by default (the company module may substitute), base
case highlighted, breakeven cell (value = price) annotated. Where a module has a normalization
step, add a one-way sensitivity on the normalized base (e.g. reported vs normalized metric) if the
adjustments moved the base by more than ~5%.

## M-8 — Pre-publication checklist

1. Four quarters consecutive, non-overlapping, tied to reported totals?
2. Company-defined metric taken from the company's own disclosure, definition stated?
3. Normalization bridge shown, one-timers confirmed by the user rather than assumed?
4. Dilution applied once — haircut **or** share-count growth, never both?
5. EV vs equity value stated before the bridge decision, per the module?
6. Customer/client funds excluded from net cash on both sides?
7. Implied market multiple reported next to the dictated multiple?
8. Every assumption badged with provenance (`user-dictated` / `module` / `override` / `estimated`)?
