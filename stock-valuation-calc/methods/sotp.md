# Sum of the Parts (SOTP) — Method Module

**Referenced by:** `modules/googl.md`, `modules/amzn.md`

Shared mechanics for any company valued by decomposing it into business lines, valuing each line
separately, and reassembling into an equity value. The company module supplies the lines, the
multiples, the growth rates, and the exclusions; this file governs how they are combined.

The premise of a SOTP is that a conglomerate's segments deserve different multiples because they
have different growth, margin, and durability profiles — and that the consolidated multiple
obscures this. The method's value comes entirely from the discipline of the decomposition, which
is why the mechanics below are strict about period consistency, double-counting, and exclusions.

---

## S-1. Build the revenue base

For each business line the company module names:

1. **Pull the trailing four quarters of reported revenue.** Show each quarter with its period
   label. TTM is their sum. Where a quarter isn't reported standalone, back it out from the
   cumulative figures the documents do carry (Q1 = H1 - Q2; Q3 = 9M - H1; Q4 = FY - 9M) and show
   the subtraction rather than the bare result.
2. **Verify the lines reconcile.** The named lines plus the excluded lines must sum to reported
   total revenue for each quarter. If they don't, a line is missing or double-counted — resolve
   before proceeding. Show the reconciliation.
3. **Use as-reported figures.** Do not adjust for FX, divestitures, or accounting changes unless
   the company module says to. If a restatement makes the four quarters inconsistent, use the
   restated basis for all four and note it.

Present as:

| Business line | Q-3 | Q-2 | Q-1 | Q (latest) | TTM |
|---|---:|---:|---:|---:|---:|

---

## S-2. Apply growth to reach forward revenue

For each line: **NTM revenue = TTM revenue × (1 + growth rate)**.

The growth rate comes from the company module or a user override, and is applied to the full TTM
base for that line. This is a simple one-step forward roll, not a quarterly build — the
methodology's simplicity is deliberate and should not be quietly upgraded into a quarterly
model.

Notes on discipline:

- A 0% growth rate means NTM equals TTM. Carry the line through the table anyway rather than
  dropping it — a flat line still contributes value.
- A negative growth rate contracts the base. Apply it as given.
- Do not compound partial-year effects or apply a growth rate to a period other than the full
  TTM base. The output is a next-twelve-months revenue figure, not a fiscal-year estimate, and
  the two should not be conflated in the report's labels.

---

## S-3. Apply multiples to reach business-line values

For each line: **implied value = NTM revenue × multiple**.

State what the multiple is a multiple *of* — for revenue-based SOTP, these are EV/NTM-revenue
multiples, so the sum of the parts is an **enterprise value of the operating businesses**, before
any cash or debt. Getting this wrong (treating them as equity multiples and then also adding net
cash) double-counts the balance sheet.

Present the full build in one table:

| Business line | TTM revenue | Growth | NTM revenue | Multiple | Implied value | % of total |
|---|---:|---:|---:|---:|---:|---:|

The **% of total** column matters more than it looks: it shows immediately which line the
valuation actually depends on, and therefore which assumption deserves scrutiny. Include it
always.

---

## S-3b. Unallocated corporate costs

A revenue-multiple SOTP implicitly assumes each line's multiple already reflects that line's cost
structure. Costs the company holds *above* the segments — unallocated corporate overhead, shared
R&D, group-level legal and settlement charges — are priced by nothing in the build. Left alone they
simply vanish, and the valuation credits revenue whose supporting costs are invisible.

Where the company module defines a corporate cost block, capitalize it and **deduct** it:

**Capitalized corporate cost = TTM unallocated cost × growth factor × multiple**

Present it as its own line in the bridge and its own row in the percentage-of-value table — never
netted into a segment. Four things to check before publishing:

- **Source it from the segment reconciliation**, not from a residual you computed. Most companies
  disclose the unallocated line explicitly; a derived figure invites tie-out errors.
- **Inspect the TTM window for one-off items.** Fines, settlements, severance, and impairments
  routinely land in unallocated cost. A capitalization multiple applies to them just as it does to
  recurring cost, so a single large charge can move the deduction by a multiple of itself. Name any
  you find with their size; normalize only if the user instructs it.
- **Check the growth assumption against the line's own run-rate**, and state which way the gap
  cuts. On a deducted cost the polarity inverts: understating growth understates the deduction and
  *flatters* the valuation, the opposite of its effect on a revenue line.
- **Note any multiple asymmetry.** If the cost is capitalized at a higher multiple than the revenue
  it supports is credited at, the model is deliberately conservative — say so once, plainly, rather
  than leaving the reader to infer it.

---

## S-4. Sum, then bridge to equity value

The bridge has three blocks, kept visibly separate:

1. **Sum of parts** = total of the implied values = enterprise value of operations
2. **Less: capitalized corporate cost** (S-3b above), if the company module defines one
3. **Plus: non-operating assets** (S-4a below), if the company module defines any
4. **Plus: net cash** (or less net debt), per the company module's definition
5. **Equity value** = the sum of the four

Never collapse blocks 3 and 4 into a single line. Presenting stakes and cash together is what
allows the same asset to be counted twice without anyone noticing.

Do not add excluded businesses or other assets at this step unless the company module explicitly
includes them. Anything left out belongs in the exclusions memo, carried at zero.

### S-4a. Non-operating assets

Some companies hold assets that generate no revenue in the operating build but carry real value:
equity stakes in other companies, unconsolidated affiliates, minority-owned subsidiaries, real
estate held for investment. Where the company module names such assets, value each as
**entity value × ownership percentage** and present them in their own table with a source per line.

Three rules govern this block:

**Rule 1 — A holding belongs in exactly one of the two blocks.** Balance sheets routinely bundle
marketable equity stakes into a "cash and marketable securities" caption, so the same position can
easily be valued here *and* counted inside net cash. Either decompose the caption into genuine
financial assets and equity holdings (the fair value footnote is where that lives) and value the
holdings here, or leave the holdings inside the caption and exclude them from this block entirely.
Both are defensible; mixing them is not. State which convention is in force, and check the rule in
*both* directions before publishing — the simpler convention is often the one where the error is
easier to miss.

**Rule 2 — A dictated mark beats every observable mark; otherwise mark to current market.** If the
user has underwritten a holding at a specific value, that is the input, even when a live market
price says otherwise — the same principle that governs multiples and growth rates governs stake
marks. Absent a dictated mark, use current market capitalization for listed holdings and the latest
round post-money for private ones, each with an explicit as-of date. Carrying values are as-of the
last filing and, for private holdings, reflect the last observable transaction, which may be old.

Either way, **show the observable marks alongside, flagged as not used**. Dictated marks get
revisited periodically, and the reference points are what make that review possible. Where a
holding has moved sharply since the balance sheet date, or where a dictated mark diverges from a
live price, show both — the gap is information, and belongs in the assumption-vs-reality check
rather than buried.

**Rule 3 — Label the ownership source.** Ownership percentages for private stakes are usually not
disclosed by the holder and come from court filings, state regulatory filings, or press estimates.
Mark each as disclosed or estimated, and never present a third-party estimate as a company
disclosure. Ownership also drifts as investees raise capital — re-check it each run rather than
carrying a percentage forward.

Also decide, and state, whether the block is valued **gross or net of tax on unrealized gains**.
A large stake portfolio sitting on unrealized appreciation carries a real deferred tax liability on
realization. Gross is a defensible default and is usually the simpler assumption, but it must be
disclosed as a choice, with the approximate after-tax figure noted so the reader can see the size
of what's been left out.

---

## S-5. Per-share value

**Value per share = equity value ÷ share count**, using the convention named in the company
module. Common conventions and their tradeoffs:

- **Diluted weighted-average shares (latest quarter)** — matches the EPS denominator, but is a
  period average and lags actual buybacks
- **Shares outstanding at the latest filing date** — point-in-time and current, but excludes
  in-the-money dilution from unvested equity awards
- **Diluted shares outstanding at the latest filing date** — the most complete, but not always
  cleanly disclosed

Whichever is used, use it consistently across runs and state it in the report. For companies with
heavy ongoing stock-based compensation, note that the share count is a rising denominator over
time and that a point-in-time count understates future dilution.

---

## S-6. Compare to market

| Line | Value |
|---|---:|
| Value per share (SOTP) | |
| Market price (as of date) | |
| Upside / (downside) | % |
| Implied market value of the operating businesses | |

The last line is a useful reverse-engineering step: **market cap − net cash = what the market is
paying for the operations today**. Comparing that to the sum of parts shows the gap in dollars
rather than percent, and makes it easy to ask which line's multiple would have to change to close
it.

---

## S-7. Sensitivity

Two-way grid on the two assumptions the company module nominates. Convention:

- Rows: the driver assumption for the largest line by value
- Columns: the driver assumption for the fastest-growing / most-contested line
- Cells: value per share
- Base case highlighted

Step the multiples in sensible increments (typically ±20% and ±40% around the base in even
steps). Note the breakeven cell — the combination at which the SOTP value equals the current
market price — since that frames the question as "what would have to be true" rather than
"what do I think".

---

## S-8. Common SOTP failure modes to check before publishing

Run through these; they are the errors that most often survive into a finished SOTP:

- **Double-counting the balance sheet** — applying equity multiples and then also adding net cash
- **Equity stakes hidden inside cash** — valuing a stake in the non-operating block while the same
  stake still sits inside the "cash and marketable securities" caption feeding net cash (S-4a Rule 1)
- **Stale stake marks** — carrying a holding at its last balance-sheet value after the market has
  repriced it, or at a funding round that has since been superseded
- **Missing lines** — segments that don't reconcile to total reported revenue
- **Period mixing** — TTM for one line, latest fiscal year for another
- **Silent exclusions** — a business line dropped without appearing in the exclusions memo
- **Hidden liabilities** — operating leases, pension deficits, or minority interests that belong
  in the bridge but aren't in the company module's net cash definition
- **Corporate costs unallocated** — a material group-level cost pool left out of the bridge
  entirely, or capitalized at a multiple the report never states (S-3b)
- **Stale price** — a per-share value compared against a price from a prior session

If any check fails, fix it before producing the report, and note the correction if it changed a
previously-shown number.
