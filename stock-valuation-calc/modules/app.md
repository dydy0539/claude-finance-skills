# AppLovin (APP) — Valuation Module

**Method:** Single-metric forward multiple — read `methods/single-metric.md` for the mechanics.
*(Regenerated 2026-08-08; methodology as dictated 2026-08-06.)*

AppLovin is valued on **LTM free cash flow** — a single high-margin software business where FCF is
the cleanest read on economics, and where segment decomposition (advertising vs the divested/
de-emphasized apps line) would add noise rather than information.

> **Equity value = LTM FCF × (1 + 40%) × 40**

**No net cash adjustment.** Dictated: the FCF base already includes both interest expense and
interest income, so the multiple prices the company as financed — the product of the formula is
**equity value directly** (see `single-metric.md` M-4). Adding net cash/debt on top would
double-count the financial position whose cost and yield already flow through the base.

---

## Dictated Assumptions

| Assumption | Value | Applied to | Basis |
|---|---:|---|---|
| FCF growth rate | 40% | LTM FCF → NTM | user-dictated |
| Multiple | 40.0x | NTM FCF | user-dictated |
| Net cash bridge | **None** | — | user-dictated (interest income and expense already in the base) |

Overrides in conversation govern that run only, labelled as overrides.

---

## Metric Definition and Sourcing

- Use **AppLovin's reported free cash flow** where disclosed (shareholder letter / press release
  tables), stating the company's definition in the report. If a quarter's FCF is not disclosed,
  derive as CFO − purchases of property and equipment from the cash flow statement and show the
  derivation.
- LTM = four consecutive quarters, tied to any disclosed annual figure per `single-metric.md` M-1.
- No normalization step is dictated for APP. If the CFO statement shows an obvious large one-timer,
  surface it as a note for the user — do not adjust without instruction.

## Traps

| Item | Note |
|---|---|
| Apps / divested business | If a period's FCF includes a divested line's cash flows or disposal proceeds, flag it; disposal proceeds are investing, not CFO, but check classification |
| Interest expense in CFO | APP carries meaningful debt; interest paid sits in CFO. That is *why* there is no net cash bridge — do not "fix" it |
| Buybacks | Financing activity; irrelevant to the FCF base, but note the share-count trajectory in the reality check |

---

## Share Count Convention

Current diluted shares outstanding from the latest press release, as-of date stated. No dilution
adjustment is dictated for APP.

---

## Exclusions Memo

- Net cash / net debt — deliberately not bridged, per dictation; state the balance-sheet net debt
  figure as a reference chip labelled *not used*
- Operating leases

---

## Sensitivity Grid

- **Rows:** multiple — 30x to 50x in 2.5x steps, base **40x** highlighted
- **Columns:** FCF growth — 20% to 60% in 5% steps, base **40%** highlighted
- **Cells:** value per share; breakeven cell annotated

---

## Assumption vs. Reality Check

- 40% growth vs latest reported YoY FCF growth (LTM basis)
- 40x vs the implied market multiple: market cap ÷ NTM FCF (no net-cash netting — consistent with
  the no-bridge dictation)

---

## Report Notes

- USD, $M, per share to two decimals
- File naming: `APP_FCF_Valuation_<YYYY-MM-DD>.html`
