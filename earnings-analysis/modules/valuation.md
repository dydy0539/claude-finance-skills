# Valuation Module

A universal module loaded for every earnings analysis (per SKILL.md Step 5 routing), and also invocable on its own when the user asks for a valuation snapshot, "what's the stock worth", "how is it priced", or mentions P/E, P/FCF, EV/EBITDA, dividend yield, or net cash.

This module is additive — it does not replace any core earnings section. Append it after the core Bottom Line (and after any industry/company module), before the Condensed Source Appendix. It carries no company-specific content; company modules may point valuation *data* here (e.g. "inverted P/E — note in V5, no verdict") but never add rows to it.

**Single-home rule:** balance-sheet inputs (cash, debt, net debt) are core 3f's numbers and capital-return inputs (buybacks, dividends paid, share-count change) are core 3g's, both from primary documents. This module does not re-tabulate them. It reports StockAnalysis's figures and, where S&P's figure differs materially from the 3f / 3g figure, names the gap (V2, V4).

---

## Data Source: StockAnalysis (S&P Global Market Intelligence)

**Every ratio and market figure in this module is taken as published on StockAnalysis.com, whose financial statistics come from S&P Global Market Intelligence. Do not compute ratios yourself:** no price ÷ EPS, no enterprise-value build, no yield or payout arithmetic. Copy the value, its StockAnalysis label and its date.

**Pages**
- **Statistics page** (V1–V4). US: `stockanalysis.com/stocks/<ticker>/statistics/`. Non-US: `stockanalysis.com/quote/<exchange>/<code>/statistics/`, e.g. `quote/tyo/7203/` (Toyota), `quote/hkg/0700/` (Tencent). If the exchange code is uncertain, find the company with the site's search; never guess a URL.
- **Ratios page** (V5 history). Same path with `financials/ratios/` in place of `statistics/`. Annual columns (five fiscal years on the free view) plus a "Current" column; Quarterly and TTM views sit behind the page's selector.

**Fetching.** WebFetch first; the statistics page and the annual ratios are public. If a view shows a sign-in or Pro wall, or WebFetch fails, open it in Yi's Chrome, where he is signed in to his StockAnalysis subscription (Claude in Chrome per Step 0a item 3: new tab, closed when done). If a sign-in wall still appears, ask Yi to sign in; never type credentials.

**Record on every run** — one line directly above the V1 table:
- the last close and its date as the page shows them, and the trading currency ("Currency is JPY");
- the financial data's "Last updated" date on the ratios page;
- the source: "StockAnalysis.com (S&P Global Market Intelligence), retrieved <date>".

**Freshness check: does S&P's trailing data include this print?** The statistics page refreshes daily, so its date does not answer this. Use the ratios page instead: its "Last updated" date moves after each earnings release, and the "Current" column's period ending shows the latest quarter absorbed. If either predates the release being analysed, label every trailing ratio "TTM through <prior quarter> — StockAnalysis not yet updated for this print". Do not recompute to bring it current. Forward ratios and market cap are unaffected. If the run falls within a day of the release, reload once before labelling.

**Gaps.** Where StockAnalysis shows "n/a" (typically negative earnings or FCF), write "n/a (StockAnalysis)" and the reason when the page makes it evident. If the company has no StockAnalysis page, or a field is missing, write "n/a — not on StockAnalysis" and tell Yi. Never fill a gap by calculating it.

**Basis — state once under V1.** These are S&P's definitions, not the company's adjusted figures:
- trailing PE is on reported (GAAP / IFRS) earnings, not the company's non-GAAP EPS;
- EBITDA, free cash flow, total debt and net cash are as S&P computes them;
- Forward PE, Forward PS and the Analyst Forecast block use analyst estimates — label those values **[3P consensus]**.

**Not taken from StockAnalysis.** ROIC, ROE and the other return metrics (ROIC stays core, from primary documents only); any company-reported metric, guidance, cash, debt or share count used in the core sections (Source Discipline); analyst price targets and the "Fair Value" fields.

**Company-module precedence.** Where a company or industry module dictates its own valuation lines — e.g. `abnb.md` ABNB2a (j) relative valuation, the valuation hooks in `snps.md` and `model-lab.md`, `prerev.md` D-11 — those lines follow the module. Every other line in this module comes from StockAnalysis.

---

## V1. Valuation Scorecard

Line above the table: *Last close <price> on <date> (<currency>) · Market Cap <value> · Enterprise Value <value> · StockAnalysis.com (S&P Global Market Intelligence), financial data last updated <date>.*

| Metric (StockAnalysis label) | Value | Context / Interpretation |
|-------|-------|--------------------------|
| PE Ratio (trailing) | Xx | reported earnings basis |
| Forward PE | Xx | [3P consensus] |
| PEG Ratio | X | |
| PS Ratio | Xx | |
| Forward PS | Xx | [3P consensus] |
| PB Ratio | Xx | |
| P/FCF Ratio | Xx | |
| EV / EBITDA | Xx | S&P EBITDA, not company-adjusted |
| EV / Sales | Xx | |
| FCF Yield | X% | higher = more free cash per unit of price |
| Dividend Yield | X% | |
| Shareholder Yield | X% | dividend + buyback yield; detail in V4 |
| Net Cash Per Share | X | negative = net debt; see V2 |

Copy values at StockAnalysis's precision, adding only the "x" or "%" suffix. For a field shown as n/a, follow **Gaps** above.

**Loss-makers.** When PE Ratio, EV / EBITDA and P/FCF Ratio are n/a, PS Ratio, Forward PS and EV / Sales carry the read; say so in the Context column.

---

## V2. Net Cash / Net Debt (StockAnalysis, checked against core 3f)

From the statistics page's Balance Sheet and Financial Position blocks: **Net Cash** (or net debt), **Net Cash Per Share** and **Debt / EBITDA**; add **Net Debt / EBITDA Ratio** from the ratios page where shown.

- **Reconcile by naming, not by recomputing.** If S&P's net cash differs materially from core 3f's, show both in one line with the likely cause where evident (e.g. whether lease liabilities are counted as debt, treatment of long-term investments or restricted cash, a different balance-sheet date); otherwise write "definition gap, cause not determined". Core 3f's figure remains the primary-document number.
- Is Enterprise Value materially different from Market Cap because of net cash or net debt? Read the two published figures side by side.
- For capital-intensive or highly leveraged companies (telecom, industrials), net debt is often 2–5x EBITDA. Flag if the published Debt / EBITDA or Net Debt / EBITDA looks elevated vs sector norms.

---

## V3. Earnings Power & Quality

- **Reported vs adjusted.** StockAnalysis's PE Ratio is on reported earnings. If the company's non-GAAP EPS (core 3b) runs well above GAAP (SBC, amortization, one-time items), say so in one line: the street's adjusted P/E sits below the StockAnalysis figure, and why. No adjusted P/E is computed here.
- **Growth vs multiple.** Use the published **PEG Ratio** (below 1 is often read as cheap relative to growth) and the Analyst Forecast block's **EPS Growth Forecast (3Y)** [3P consensus]. Does the multiple look justified by the growth trajectory and the IOMA in core 3c / 3e?
- **Cash backing of earnings.** Set the published **P/FCF Ratio** beside the **PE Ratio**. P/FCF well above PE means earnings are not turning into free cash (capex or working-capital drag); below means cash-rich earnings. This is a read only — the FCF drivers live in core 3g.

---

## V4. Dividend & Capital Return (if applicable)

From the statistics page's Dividends & Yields block, as published: **Dividend Per Share, Dividend Yield, Dividend Growth (YoY), Years of Dividend Growth, Payout Ratio, FCF Payout Ratio, Buyback Yield, Shareholder Yield**; and from Share Statistics, **Shares Change (YoY)**.

- Payout Ratio above ~75% may be unsustainable; FCF Payout Ratio is the more conservative coverage test.
- A negative Buyback Yield means net dilution.
- **Cross-check with core 3g.** StockAnalysis's share change is on shares outstanding; 3g's is on diluted shares, from primary documents. If the two disagree in direction, show both. 3g's figure governs the dilution check against Yi's assumption.

---

## V5. Valuation Context

Brief qualitative framing — do not just report numbers in isolation:

- **Own history.** From the ratios page, set the "Current" column against the annual columns for **PE Ratio, PS Ratio, P/FCF Ratio and EV/EBITDA Ratio** (add **PB Ratio** for financials and asset-heavy cyclicals). Describe where the current value sits in the range shown — e.g. "PE 16.2 vs 25–60 at fiscal year-ends FY22–FY26, below every year shown" — and name the years covered. No averages computed.
- **Peers.** Pull the same statistics-page fields (PE Ratio, Forward PE, EV / EBITDA, P/FCF Ratio, PS Ratio) for 2–4 peers on the same day, using the company module's named peers where it has them, in a small table under StockAnalysis labels. Never quote peer multiples from memory.
- Does the current valuation make sense given the growth trajectory and IOMA from the core analysis (3c / 3e)?
- Any valuation catalyst or risk: upcoming index inclusion, re-rating event, leverage-reduction milestone, etc.
- Where a company module flags a valuation trap for its sector (e.g. cyclical earnings that make trailing P/E look cheapest at the peak), note the caveat here as data — this module renders no buy/sell verdict.

---

## Notes

- Ratios are currency-neutral. Per-share values are in the currency the page states; if it notes financials in a different currency from the share price (ADRs, some Hong Kong and China listings), say so.
- Always flag a large off-balance-sheet liability (operating leases, pensions) that affects true leverage, even when S&P's debt figure omits it.
- Pre-revenue mode: `prerev.md` D-11 replaces V1, V3 and V4; V2 and V5 still run.
