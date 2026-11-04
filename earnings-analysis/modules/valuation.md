# Valuation Module

A universal module loaded for every earnings analysis (per SKILL.md Step 5 routing), and also invocable on its own when the user asks for a valuation snapshot, "what's the stock worth", "how is it priced", or mentions P/E, P/FCF, EV/EBITDA, dividend yield, or net cash.

This module is additive — it does not replace any core earnings section. Append it after the core Bottom Line (and after any industry/company module), before the Condensed Source Appendix. It carries no company-specific content; company modules may point valuation *data* here (e.g. "inverted P/E — note in V5, no verdict") but never add rows to it.

**Single-home rule:** balance-sheet inputs (cash, debt, net debt) are core 3f's numbers and capital-return inputs (buybacks, dividends paid, share-count change) are core 3g's — V2 and V4 compute ratios from those figures and refer to them by section, rather than re-tabulating them.

---

## Data Sourcing

Valuation ratios require market data (price, market cap, shares outstanding) that may not be in the earnings documents. Priority order:

1. **From the earnings documents** — per-share data, EPS, FCF per share, book value, or dividend disclosures in the press release or slides
2. **From your own knowledge** — current price and market cap if known and recent
3. **Flag gaps** — if a ratio cannot be calculated from available data, say so explicitly rather than omitting it silently

Always state the **price and date used** for market-dependent ratios (e.g. "Based on closing price of $X on [date]").

---

## V1. Valuation Scorecard

| Ratio | Value | Formula Used | Context / Interpretation |
|-------|-------|--------------|--------------------------|
| P/E (trailing) | Xx | Price ÷ TTM EPS (adj.) | |
| P/E (forward) | Xx | Price ÷ NTM EPS est. | |
| EV / EBITDA | Xx | EV ÷ TTM adj. EBITDA | |
| P / FCF | Xx | Market cap ÷ TTM FCF | |
| FCF Yield | X% | TTM FCF ÷ Market cap | Higher = more attractive |
| Price / Sales | Xx | Market cap ÷ TTM revenue | |
| Price / Book | Xx | Market cap ÷ Book value | |
| Dividend Yield | X% | Annual DPS ÷ Price | |
| Net Cash per Share | $X | (Cash − Debt) ÷ diluted shares | Negative = net debt; inputs per V2 |

For any ratio that cannot be calculated, write "n/a — [reason]" in the Value column.

---

## V2. Net Cash / Net Debt Position (from core 3f)

Gross cash & equivalents, total debt, and net cash / (net debt) are core 3f's lines — cite them, do not re-tabulate. Add here:

- **Net cash per share** = net cash ÷ diluted shares outstanding (share count per core 3g)
- Is enterprise value materially different from market cap because of net cash or net debt?
- For capital-intensive or highly leveraged companies (telecom, industrials), net debt is often 2–5x EBITDA — flag if leverage looks elevated vs. sector norms

---

## V3. Earnings Power & Quality

- **TTM EPS (adjusted / non-GAAP)** vs. **GAAP EPS** — large divergence signals heavy non-cash charges or SBC
- **EPS growth rate** YoY — is the multiple justified by the growth rate? (PEG ratio = P/E ÷ EPS growth %; <1 = potentially undervalued)
- **FCF conversion** = FCF ÷ Net income; >100% = high-quality earnings; <70% = investigate working-capital or capex drag (FCF per core 3g)

---

## V4. Dividend & Capital Return (if applicable — inputs from core 3g)

Dividends paid, share repurchases, and the YoY diluted share-count change are core 3g's figures. Compute here:

- **Annual dividend per share** and **dividend yield**
- **Dividend payout ratio** = DPS ÷ EPS (adj.); >75% may be unsustainable
- **FCF payout ratio** = total dividends paid ÷ FCF; the more conservative and reliable coverage test
- **Buyback yield** from the net share-count change YoY (is the company reducing share count?)
- **Total shareholder yield** = dividend yield + buyback yield

---

## V5. Valuation Context

Brief qualitative framing — do not just report numbers in isolation:

- Is the stock cheap or expensive vs. its own historical range? (e.g. "trades at a discount to its 5-year avg P/E of Xx")
- How does it compare to sector peers on EV/EBITDA or P/FCF? (use your knowledge; note if data is approximate)
- Does the current valuation make sense given the growth trajectory and IOMA from the core analysis (3c / 3e)?
- Any valuation catalyst or risk: upcoming index inclusion, re-rating event, leverage-reduction milestone, etc.
- Where a company module flags a valuation trap for its sector (e.g. cyclical earnings that make trailing P/E look cheapest at the peak), note the caveat here as data — this module renders no buy/sell verdict

---

## Notes

- Prefer **adjusted / non-GAAP EPS** and **adjusted EBITDA** for P/E and EV/EBITDA calculations — GAAP figures may be distorted by amortization, SBC, or one-time items
- For EV calculation: EV = Market cap + Net debt + Minority interest − Associates
- Always flag if the company has a large off-balance-sheet liability (operating leases, pension) that affects true leverage
- For companies with negative earnings, substitute EV/Revenue or EV/Gross Profit and note the substitution
