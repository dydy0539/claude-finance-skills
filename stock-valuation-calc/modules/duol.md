# Duolingo (DUOL) — Valuation Module

**Method:** Single-metric forward multiple — read `methods/single-metric.md` for the mechanics.
*(Regenerated 2026-08-08; methodology as dictated 2026-08-06.)*

Duolingo is valued on **LTM total bookings** — the cash-basis demand signal (subscriptions billed
plus IAP and advertising), which leads GAAP revenue because subscription bookings are deferred and
recognized over the subscription term. Bookings is the line the user underwrites.

> **Equity value = LTM bookings × (1 + 8%) × 8 + net cash**

The bookings multiple prices the operations → the product is an **enterprise-style value**, so the
net cash bridge applies (see `single-metric.md` M-4/M-5).

---

## Dictated Assumptions

| Assumption | Value | Applied to | Basis |
|---|---:|---|---|
| Bookings growth rate | 8% | LTM total bookings → NTM | user-dictated |
| Multiple | 8.0x | NTM total bookings | user-dictated |
| Net cash bridge | Applies | Added after the multiple | user-dictated |

Overrides in conversation govern that run only, labelled as overrides.

---

## Metric Definition and Sourcing

- **Total bookings** as Duolingo discloses it in the shareholder letter / press release (a non-GAAP
  measure; state the company's definition in the report). Do not substitute GAAP revenue or
  reconstruct bookings from revenue + change in deferred revenue unless a quarter's disclosure is
  missing — and if derived, show the derivation and label it derived.
- LTM = four consecutive quarters, tied to disclosed annual bookings per `single-metric.md` M-1.
- No normalization step is dictated for DUOL.

## Traps

| Item | Note |
|---|---|
| Bookings ≠ revenue | Never mix the two in the base or the reality check; growth rates differ, especially when subscription mix or duration shifts |
| Subscription bookings vs total bookings | Duolingo discloses both; the dictated base is **total** bookings |
| Deferred revenue | Already the bridge between bookings and revenue — not a one-timer, not a net-cash item |

---

## Net Cash Definition

| Item | Treatment |
|---|---|
| Cash and cash equivalents | Include |
| Short-term / long-term investments, if disclosed | Include |
| Any debt (incl. convertible notes, at principal) | Deduct |
| Operating lease liabilities | Exclude; name in exclusions memo |

---

## Share Count Convention

Current diluted shares outstanding from the latest press release, as-of date stated. Duolingo is
multi-class (A/B); use the total diluted count across classes against the Class A (DUOL) price.

---

## Exclusions Memo

- Operating lease liabilities
- Deferred revenue liability (definitionally part of the bookings construct, not netted)

---

## Sensitivity Grid

- **Rows:** multiple — 5x to 12x in 1x steps, base **8x** highlighted
- **Columns:** bookings growth — 0% to 20% in 2.5% steps, base **8%** highlighted
- **Cells:** value per share; breakeven cell annotated

---

## Assumption vs. Reality Check

- 8% growth vs latest reported YoY total-bookings growth (LTM basis) — the dictated rate is
  deliberately conservative; quantify the gap factually
- 8x vs the implied market multiple: (market cap − net cash) ÷ NTM bookings

---

## Report Notes

- USD, $M, per share to two decimals
- File naming: `DUOL_Bookings_Valuation_<YYYY-MM-DD>.html`
