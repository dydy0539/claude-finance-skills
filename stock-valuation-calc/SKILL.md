---
name: stock-valuation-calc
description: >
  Use this skill whenever the user wants to calculate what a company is worth using their own
  dictated valuation methodology. Triggers include: "SVC", "run SVC on [company]", "stock
  valuation calc", "value GOOGL", "what is [company] worth", "run the SOTP on [ticker]", "sum of
  the parts for [company]", "recalculate with a 12x Cloud multiple", or any request to build a fair
  value or target price from segment revenue, multiples, growth rates, and net cash. Also trigger
  when the user attaches or references company press releases and asks what a company is worth, or
  when re-running a valuation with changed assumptions. The user supplies the press releases; each
  company has a module under modules/ holding its segments, multiples, and growth rates, with
  shared mechanics under methods/. Produces a full audit trail plus a self-contained styled HTML
  report with assumption ledger, build-up table, net cash bridge, per-share value vs market price,
  and sensitivity grid. Not for quarterly earnings analysis.
---

# Stock Valuation Calc (SVC)

A modular framework for valuing a company using a **user-dictated** methodology. Company-specific
methodologies live in `modules/`; reusable valuation mechanics live in `methods/`.

The organizing idea: **the user owns the assumptions, this skill owns the arithmetic and the
audit trail.** Multiples and growth rates are inputs handed down by the user, not judgments made
here. The skill's job is to source the right financial inputs, apply the assumptions exactly as
specified, show every step of the math, and present the result in a form that can be re-run when
assumptions change.

---

## Inputs

**The user supplies the source documents.** Expect company press releases — the official quarterly
or annual results documents — to be provided with the request. Read what has been given rather than
going out to fetch financials. This is the standing default; treat a run with no documents attached
as the exception, not the norm.

**What the press releases are expected to cover:**

- The **revenue lines** or segment table the company module calls for, for enough periods to build
  the base the methodology needs
- The **balance sheet**, for the net cash bridge
- The **share count**, usually on the cover or in the per-share tables

**What a press release will not give you, and where to get it instead:**

| Needed | Why it's missing | How to source it |
|---|---|---|
| Current market price | Not a company disclosure | Fetch it; state the ticker, price, and as-of date |
| Marketable securities split into debt vs equity | Press releases show one "marketable securities" line; the split lives in the 10-Q fair value footnote | Ask the user for the 10-Q, or ask them to confirm the split — do not guess. See the double-count warning in Step 4 |
| Valuation and ownership of non-operating stakes | Investees are separate companies | User's dictated mark where one exists; otherwise research it and label the source |
| Any figure the module needs that the company doesn't disclose | Definitional gap, not a document gap | Ask the user; never estimate silently |

**If a needed document is missing, stop and ask for it.** Say which period and which document, and
what the valuation cannot compute without it. Do not silently substitute fetched data for a
document the user intended to provide — the point of them supplying the documents is that the
numbers come from the primary source they chose. If the user would rather you fetch, they will say
so.

---

## Core Principles

**1. Dictated assumptions are authoritative.** Never silently substitute a multiple or growth
rate with one that seems more reasonable. If an assumption looks unusual against the company's
own reported trajectory, apply it as given, then flag the gap in a clearly-labelled
"Assumption vs. Reality Check" note. The user decides whether to revise; the skill does not
decide for them.

**2. Assumptions are echoed before they are used.** Always restate the full assumption set as
a table before calculating. This catches transcription errors and makes the output reproducible.

**3. Financial inputs come from primary sources.** Reported revenue, segment lines, and balance
sheet items come from the press release, 10-Q / 10-K, or supplemental tables — never from
secondary coverage. Market price and share count must carry an explicit as-of date.

**4. Show the arithmetic.** Every derived number is presented with the inputs that produced it.
A reader should be able to rebuild the entire valuation from the report without re-deriving
anything mentally.

**5. Precision about what is excluded.** Any business line, asset, or liability deliberately
left out of the valuation is named in an explicit exclusions memo — not quietly dropped. Excluded
items are the most common source of dispute in a SOTP, so they get their own visible line.

---

## Workflow

### Step 0 — Identify the company and route to its module

Match the company or ticker against the routing table below and read that module before doing
anything else. The module defines the segments, the multiples, the growth rates, the net cash
definition, and any company-specific quirks.

**If no module exists for the company:** stop and tell the user there is no methodology on file,
then ask them to dictate it — specifically: which method (SOTP, single-multiple, DCF, or other),
which business lines, what multiple applies to each, what growth rate applies to each, what to
exclude, and how net cash/debt is defined. Offer to write the answers into a new module so the
methodology persists. See "Adding a new company" below.

### Step 1 — Confirm the assumption ledger

Restate, as a table, every assumption that will be used:

| Business line | TTM revenue | Growth rate | NTM revenue | Multiple | Basis |
|---|---|---|---|---|---|

Leave the revenue columns blank at this stage if data hasn't been gathered yet — the point is to
surface the multiples and growth rates for confirmation first. Note explicitly which assumptions
came from the user, which came from the module (previously dictated by the user), and which are
being carried over from a prior run.

If the user has overridden an assumption in this conversation, the override wins over the module
and is labelled as an override in the ledger.

### Step 2 — Check the documents, then extract the inputs

**Step 2a — Document check.** Before extracting anything, verify what has been supplied:

- **Right company.** Every document names the same company and ticker.
- **Enough periods.** Count the periods covered against what the methodology needs. A TTM base
  needs four consecutive quarters; confirm they are consecutive, non-overlapping, and end at the
  same quarter. A press release covering a cumulative or annual period counts toward this — see
  Step 2b.
- **Right tables present.** The segment or revenue-line table the module names, and the balance
  sheet. If a press release is an abridged or teaser version missing the balance sheet, say so and
  ask for the full release or the 10-Q.
- **Same basis throughout.** If any period sits on a restated segment presentation, note it and use
  the restated basis for all periods.

Report what you found in a line or two before extracting — which documents, which periods, anything
missing — so a gap surfaces before the arithmetic rather than inside it.

**Step 2b — Derive missing quarters by subtraction where you can.** Press releases often report
cumulative or full-year figures alongside the quarter. A missing quarter can usually be backed out:
Q1 = H1 − Q2; Q3 = 9M − H1; Q4 = FY − 9M. Do this rather than asking for a document the user's set
already implies, but **show the derivation** in the report so the figure is auditable, and tie the
result back to the reported total.

**Step 2c — Extract.** Pull, from the documents:

- **Business-line revenue for each period**, labelled with its period. Sum to the base the
  methodology needs.
- **Balance sheet items** for the net cash bridge, per the module's definition, with the balance
  sheet date.
- **Share count**, with the convention and as-of date stated.

Then fetch what the documents cannot supply — market price with its as-of date, and any
non-operating stake marks not already dictated by the user — per the Inputs table above.

**Period discipline:** every revenue line in the build-up must come from the same periods. Never mix
a segment's TTM from one window with another's from a different window. If a segment was redefined
mid-window, note the restatement and use one basis throughout.

If a business line the module calls for is not separately disclosed, do not invent it. Flag the
disclosure gap, state what the closest disclosed line actually contains, and ask the user how to
proceed.

### Step 3 — Run the method

Read the relevant file in `methods/` (the company module names which one) and follow it. For
Alphabet and other sum-of-the-parts names, that is `methods/sotp.md`.

If the company module defines a **corporate cost block** — group-level costs no segment multiple
prices — capitalize and deduct it here, per `methods/sotp.md` S-3b. Give it its own line in the
bridge; never net it into a segment.

### Step 4 — Non-operating assets and the net cash bridge

**Step 4a — Non-operating assets.** If the company module names equity stakes, unconsolidated
affiliates, or other non-operating holdings, value each as *entity value x ownership percentage*
and present them in their own table, one source per line. Mark to current market rather than
balance-sheet carrying value, label estimated ownership percentages as estimates, and state whether
the block is gross or net of tax on unrealized gains. See `methods/sotp.md` S-4a.

**Step 4b — Net cash.** Per the company module's definition, and **only after** removing any
holding valued in Step 4a from the cash caption. Balance sheets frequently bundle marketable equity
stakes into "cash and marketable securities"; counting them there and again in the asset block is
the most common way a sum-of-the-parts silently overstates value. Present as a visible bridge, not
a single number:

| Item | Amount | Source |
|---|---|---|
| Cash and cash equivalents | | Balance sheet |
| Marketable securities | | Balance sheet |
| **Total cash and investments** | | |
| Short-term debt | ( ) | Balance sheet |
| Long-term debt | ( ) | Balance sheet |
| **Net cash / (net debt)** | | |

Net cash is **added** to the sum of the operating businesses; net debt is **deducted**. State the
balance sheet date used.

### Step 5 — Bridge to equity value and per-share value

| Line | Amount |
|---|---|
| Sum of business-line values (enterprise value of operations) | |
| Less: capitalized corporate cost, if the module defines one | ( ) |
| Plus: non-operating assets (stakes, affiliates) | |
| Plus: net cash / (less: net debt) | |
| **Equity value** | |
| Diluted shares outstanding | |
| **Value per share** | |
| Current market price (as of date) | |
| **Upside / (downside)** | % |

State the share-count convention explicitly (see the module). Do not switch conventions between
runs without saying so — an inconsistent denominator is the easiest way to produce a per-share
number that can't be compared to the last run.

### Step 6 — Sensitivity

Default to a two-way sensitivity grid on the two assumptions that move the answer most — usually
the multiple on the largest business line and the multiple on the fastest-growing one. The module
names which two. Present per-share value at each intersection, with the base case highlighted.

Add a one-way growth sensitivity if growth assumptions are the point of contention rather than
multiples. If the user asks for a specific sensitivity, run that one instead.

### Step 7 — Assumption vs. reality check

A short, clearly-labelled section comparing each dictated growth rate against the company's own
most recent reported growth for that line:

| Business line | Dictated growth | Latest reported YoY growth | Gap | Note |
|---|---|---|---|---|

This is a factual comparison, not a recommendation. It exists so the user can see at a glance
where the model is leaning aggressive or conservative relative to the run-rate. Do not adjust
anything based on it.

### Step 8 — Exclusions memo

List everything deliberately left out and what it might be worth if included. Excluded items are
carried at zero in the headline number — say so explicitly. Typical entries: unconsolidated
business lines, non-marketable equity stakes, operating lease liabilities, pension obligations,
minority interests, tax assets/liabilities on repatriation.

---

## Output Format

**The deliverable is a single rich, self-contained HTML file — always. Never markdown.** Write the
HTML directly with `create_file`; there is no markdown intermediate and no pandoc conversion step.
Markdown loses the visual hierarchy, the bridge and heatmap components, and the badge system that
make a valuation legible at a glance, and a pandoc-converted document is a styled document rather
than a designed one.

Save to the per-ticker subfolder of the user's workspace
(e.g. `<workspace>/GOOG/GOOG_SOTP_Valuation_2026-07-26.html`), creating the folder if needed.
Share via `present_files` pointing at the `.html`. **Never present a `.md` file as the report**, and
never fall back to a markdown deliverable because the HTML is long — length is not a reason to
downgrade the format.

*(The skill's own source files — `SKILL.md`, `methods/`, `modules/` — remain markdown. That is the
skill format and is unrelated to the report deliverable.)*

**Report structure, in order:**

1. **Header block** — company, ticker, method, valuation date, price used and its as-of date
2. **Headline result card** — value per share, current price, upside/downside
3. **Assumption ledger** (Step 1)
4. **Revenue build-up table** — TTM by line, growth applied, NTM, multiple, implied value, % of total
5. **Capitalized corporate cost**, if the module defines one — its own deducted block
6. **Non-operating asset table** and the **net cash bridge** (Step 4), as separate blocks
7. **Equity value and per-share bridge** (Step 5), with the waterfall
8. **Sensitivity grid** (Step 6)
9. **Assumption vs. reality check** (Step 7)
10. **Exclusions memo** (Step 8)
11. **Source appendix** — every input with its source document, date, and table reference

### Required components

Build these as real HTML/CSS components, not as plain tables with text in them:

**Headline value card** — the first thing visible. Value per share large and dominant, current price
and as-of date beside it, upside/downside as a coloured badge. A reader should get the answer
without scrolling.

**Bridge waterfall** — a CSS-only horizontal bar sequence showing operating EV, minus capitalized
corporate cost, plus non-operating assets, plus net cash, arriving at equity value. Deductions in a
contrasting colour. Use proportional widths (`width: calc(var(--pct) * 1%)` or inline percentage
widths) so relative magnitudes are visible. This is the single most useful component in the report —
it is where a reader sees how much of the answer sits outside the operating businesses.

**% of total value bars** — an inline bar behind or beside the percentage cell in the build-up
table, so line dominance reads instantly rather than requiring comparison of numbers.

**Sensitivity heatmap** — the grid rendered with graded background intensity across the value range,
base case marked with a distinct border, and the breakeven cell (SOTP value = market price)
annotated. Not a plain table of numbers.

**Assumption provenance badges** — every assumption tagged with its origin: `user-dictated`,
`module`, `override`, or `estimated`. Distinct colours. This is what makes the report auditable
months later.

**Reference-mark chips** — where a dictated mark diverges from an observable one, show both inline:
the mark used prominently, the observable mark as a muted chip labelled *not used*.

### Required styling

- **Self-contained** — all CSS inline in a `<style>` block in the head. No external stylesheets,
  no CDN, no web fonts. Must render correctly fully offline.
- **Sticky table of contents** with anchor links — left column at widths ≥ 1000px
  (`position: sticky; top: 1rem;`), collapsing to a top section on narrow viewports.
- **Numeric alignment** — all currency, multiple, and percentage columns right-aligned, tabular
  figures (`font-variant-numeric: tabular-nums`) so digits line up across rows.
- **Colour-coded badges:**
  - `.badge-pos` — green (`#d4edda` / `#155724`) — upside, favourable
  - `.badge-mid` — amber (`#fff3cd` / `#856404`) — roughly fair, caution
  - `.badge-neg` — red (`#f8d7da` / `#721c24`) — downside, deduction
  - `.badge-neu` — grey (`#e9ecef` / `#495057`) — n/a, excluded, not used
- **Callout blocks** for the double-count warnings and traps — left border accent, tinted
  background, distinct from body prose. These are the notes that stop errors; they should not read
  as ordinary paragraphs.
- Body capped ~1100–1200px, centred, line-height ~1.6, system sans-serif stack. Tables full-width
  with light row striping and ~6px 10px cell padding. Headings with `scroll-margin-top` so anchor
  jumps clear the TOC. Totals and subtotal rows visually distinguished from detail rows.
- **Print-friendly** — a `@media print` block that unpins the TOC and avoids breaking tables across
  pages.
- **No emoji** — signals render as CSS badges, never as coloured circles.

**Naming convention:** `<TICKER>_<METHOD>_Valuation_<YYYY-MM-DD>.html`
(e.g. `GOOG_SOTP_Valuation_2026-07-26.html`). The date is the valuation date, so successive runs sit
alongside each other and diff easily.

**Chat response alongside the file:** lead with the headline per-share value, the upside/downside
versus current price, and the one or two assumptions doing the most work. A few lines — the detail
lives in the HTML.

---

## Routing

### Company modules

| Company | Ticker | Method | Module file |
|---|---|---|---|
| Alphabet | GOOGL / GOOG | Sum of the parts | `modules/googl.md` |
| Amazon | AMZN | Sum of the parts | `modules/amzn.md` |
| AppLovin | APP | Single-metric forward multiple (FCF) | `modules/app.md` |
| Duolingo | DUOL | Single-metric forward multiple (bookings) | `modules/duol.md` |
| Airbnb | ABNB | Single-metric forward multiple (normalized FCF) | `modules/abnb.md` |

### Method modules (shared mechanics, loaded by company modules)

| Method | Module file |
|---|---|
| Sum of the parts | `methods/sotp.md` |
| Single-metric forward multiple | `methods/single-metric.md` |

### Routing logic

1. Read the company module. It is authoritative for that company's segments, assumptions,
   exclusions, and net cash definition.
2. Read the method module the company module names. It governs the mechanics.
3. Where the two conflict, **the company module wins** — it exists precisely to encode
   company-specific deviations from the generic method.
4. If no company module exists, do not improvise a methodology. Ask the user to dictate one.

---

## Adding a new company

When the user dictates a new company's methodology, capture it as a module in `modules/` using
`modules/_template.md` as the starting point. A complete module answers:

- Which method applies, and which file in `methods/` governs the mechanics
- The exact business lines, named as the company itself discloses them
- The multiple for each line, and what the multiple is applied to (NTM revenue, EBITDA, etc.)
- The growth rate for each line, and what base it's applied to
- What is excluded and why
- How net cash / net debt is defined for this company
- Share-count convention
- Which two assumptions drive the sensitivity grid
- Company-specific disclosure traps — lines that don't map cleanly to the methodology

If the method is new (not already in `methods/`), write a method module too, keeping the generic
mechanics there and the company specifics in the company module. Then add both to the routing
tables above and log the addition in `CHANGELOG.md`.

**Persisting changed assumptions:** if the user permanently revises a multiple or growth rate
(as opposed to running a one-off what-if), update the module and note the change in
`CHANGELOG.md` with the date. One-off overrides stay in the conversation and are labelled as
overrides in that run's ledger — they do not get written back to the module.

---

## Notes

- This skill produces a valuation under the user's stated assumptions. It is not investment
  advice and does not issue a buy/sell recommendation. The output is arithmetic plus an audit
  trail, and the "assumption vs. reality check" is a factual comparison rather than a view.
- Round consistently and state the rounding convention. Revenue in $ millions or billions, per
  share to two decimals, multiples to one decimal, growth to whole or one decimal percent.
- Currency: state it. For non-USD reporters, state the FX rate and its as-of date, and keep the
  entire build-up in one currency rather than converting line by line.
- If a prior valuation for the same company exists in the workspace, show a short
  what-changed comparison — which inputs moved and how much of the per-share change each
  explains. Assumption drift is otherwise invisible between runs.
- The user supplies the press releases. If the set is short a period or a table, ask for the
  specific missing document rather than filling the gap from elsewhere.
- The report is always rich HTML. If a run ends without an HTML file in the outputs folder, the
  deliverable is incomplete regardless of how complete the analysis is.
- Never present a per-share value without the price and date it is being compared against. A
  fair value with no reference price is not actionable and invites stale comparisons.
