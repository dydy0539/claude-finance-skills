---
name: valuation-update
description: VU (Valuation Update): rewrite a company's row in Yi's Equity Tracker - Live Model Google Sheet through Chrome, from the valuation guidelines Yi gives in the message (metric, growth, multiple, net cash), keeping the row's units and formula style, then verify the new upside. Use when Yi says 'VU [ticker]', 'valuation update', or asks to update, re-mark, raise or cut his valuation for a company in the equity tracker. Not for a full fair-value report (stock-valuation-calc).
---

# Valuation Update (VU)

Writes a new valuation into one company's row of Yi's equity tracker, following the methodology Yi dictates in the request. Yi's guideline is the source of truth for method and assumptions. VU's job is to apply it exactly, keep the row's existing conventions, and leave an audit trail in the formula, the Notes cell and the reply.

If Yi names a company but gives no guideline, show the row's current valuation (value and formula), upside, update date and notes, and ask what the new guideline is.

If Yi asks to push an SVC result into the tracker ("VU GOOGL from SVC"), run the stock-valuation-calc skill first and use its equity value or per-share value as the guideline.

## The tracker

- File: "Equity Tracker - Live Model", ID `12XmWo6rtrToCLjAEfmHQt78q8GwHxWctf9JcPTumKJs`
- Editor URL: `https://docs.google.com/spreadsheets/d/12XmWo6rtrToCLjAEfmHQt78q8GwHxWctf9JcPTumKJs/edit#gid=106469102`
- Tab: `Equity Tracker - Live Model` (gid `106469102`) only. Header in row 1, one company per row (about 66 rows as of Nov 2026).
- The `Sheet1` tab is an older copy with stale numbers. Never read valuations from it and never write to it.
- Column map as of Nov 2026. Always confirm against row 1; if columns have moved, map by header name.

| Col | Header | Typical content | Role in VU |
|---|---|---|---|
| A | LEAP | Y / N / blank | Never touch |
| B | Upside | `=L{r}` | Never touch |
| C | Model update date | text, e.g. `Q3 26` | Write |
| D | Company | text | Secondary lookup key |
| E | Ticker | `EXCHANGE:TICKER` | Primary lookup key |
| F | Price | `=IFERROR(GOOGLEFINANCE(E{r},"price"),"")` | Never touch |
| G | Share count | number or blank | Change only if Yi gives a new count or says to update it |
| H | Market Cap | `=IFERROR(GOOGLEFINANCE(E{r},"marketcap"),"")` on most rows | Never touch |
| I | Market cap ($mm) | `=H{r}/1000000` on most rows; `=G{r}*F{r}` on some (AFRM) | Never touch |
| J | Net Debt ($mm) | number or formula; negative = net cash | Write when the method uses a net-cash bridge |
| K | Valuation | see next section | Write |
| L | Upside | `=K/I-1`, `=(K-I)/I`, `=K/F-1`, `=(K-F)/F` or `=K/H-1` | Never touch |
| M | Notes | Yi's shorthand basis | Write |
| N | P (rev $mm) | input on revenue x multiple rows | Write only on those rows |
| O | Q (multiple) | input on revenue x multiple rows | Write only on those rows |

## How Yi writes the Valuation cell (K)

Yi's K cells show the calculation in the formula bar. Match that:

- **Usually an arithmetic formula with Yi's inputs as literals**, net debt subtracted by referencing J:
  - `=5400*40` (NU: FY27 NI x 40)
  - `=200*10` (MU: FY27 EPS x 10, per share)
  - `=(2700*1.5*0.35*40-J6)` (RDDT: LTM rev x growth x net margin x multiple, less net debt)
  - `=6999/(1+0.048)*45` (APP: FCF / dilution x multiple)
  - `=65250*0.0849*8` (AFRM: FY27 GMV guide x revenue/GMV x multiple)
- **A typed number** when the value came from a bigger model (AMZN 480, GOOG 5300, ABNB 270, from SVC).
- **`=N{r}*O{r}-J{r}`** on simple revenue x multiple rows (ADBE, S, TTAN, MDB).
- J can itself be a number or a formula (GRAB `=-(5600+4000*0.5)`).

So VU writes K as:

- a literal-input formula built from the guideline's own numbers, in the order of the calculation, with `-J{r}` when the method uses a net-cash bridge (and J updated if Yi gives or VU sources a new figure);
- a typed number only for an SVC output or a final value Yi states;
- updated N, O and J, formula untouched, on `=N*O-J` rows when the method still fits revenue x multiple. If it doesn't fit, ask before replacing that formula.

## Chrome only

VU works through Claude in Chrome (Yi's choice). Do not use the Google Sheets connector or the built-in browser unless Yi asks.

- Read the chrome-browser skill before the first browser step.
- Load the tools in one ToolSearch call: `select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__tabs_close_mcp`
- Call `tabs_context_mcp`, open a new tab with `tabs_create_mcp` (or use the empty tab `tabs_context_mcp` creates), work there, and close it when done.
- `browser_batch` can't act on a page in the same batch that navigates to it. Call `navigate` on its own, then batch the actions on the loaded page.
- If Chrome isn't connected, or docs.google.com isn't allowed for the extension, say so and stop.

## Workflow

### 1. Parse the guideline

Pull out: company; metric (revenue, bookings, EBITDA, operating income, net income, EPS, FCF, normalized FCF, ...); period (LTM, FYxxE, NTM); figure(s); growth rate; multiple; net cash or debt treatment; dilution; any discounting; and the quarter the update reflects. Use Yi's numbers verbatim.

Several companies in one request: run steps 2 to 7 for each, then report them in one table.

### 2. Fill only the gaps Yi left

- A figure Yi says to pull rather than gives ("LTM FCF", "latest net cash", "FY27 guide"): take it from documents Yi attached first, then from the company's own latest earnings release, shareholder letter, 10-Q / 10-K / 6-K, or IR site. Record the figure and its source for the reply.
- Guidance given as a range: use the midpoint. Given as a floor ("more than"): use the floor. Given as a ratio to another guided metric (revenue as % of GMV): multiply out and show it.
- LTM = the four most recent reported quarters summed.
- Net cash bridge when Yi doesn't specify: post-interest metrics (net income, EPS, FCF) take no bridge; pre-interest metrics (revenue, bookings, EBITDA, operating income) give EV, so equity value = EV - net debt (J). Default net debt = current + long-term debt - cash, equivalents and marketable securities, from the latest balance sheet. Exception: for lenders whose debt mostly funds loans on the balance sheet (AFRM, SOFI, NU, CHYM, DAVE, KLAR), keep the row's existing treatment, since netting funding debt without the loans it finances would understate equity. State the treatment used.
- Add nothing Yi didn't ask for: no discounting, dilution, SBC haircut or tax adjustment unless dictated. If the old K had one of these and the new guideline drops it, say so in the reply.
- A needed number that is missing and can't be sourced: ask, don't guess.

### 3. Find the row (values)

Navigate the tab to the tab's HTML export, which renders every displayed value with full note text:

`https://docs.google.com/spreadsheets/d/12XmWo6rtrToCLjAEfmHQt78q8GwHxWctf9JcPTumKJs/gviz/tq?tqx=out:html&headers=1&sheet=Equity%20Tracker%20-%20Live%20Model&range=A:O`

Then run with `javascript_tool` (set `q` to the bare ticker, e.g. `APP`):

```js
const rows=[...document.querySelectorAll('table tr')].map((tr,i)=>[i+1,...[...tr.cells].map(c=>c.innerText.trim())]);
const q='APP';
JSON.stringify(rows.filter((r,i)=>i===0 || (r[5]||'').split(':').pop().toUpperCase()===q))
```

Each array starts with the sheet row number (table row 1 is the header, sheet row 1), then columns A to O, so `r[5]` is the ticker and `r[4]` the company.

- Share-class twins count as the same company (GOOGL matches NASDAQ:GOOG).
- No ticker hit: filter on the company name Yi used (`r[4].toUpperCase().includes(...)`), using a distinctive word. Still none: ask whether to add a new row, and add one only on a yes, copying the formula pattern (B, F, H, I, L) from the row above.
- Two or more hits: ask which.
- The export can show blank for a cell whose type differs from most of its column. If a cell that matters reads blank, check it in the editor in step 4.

### 4. Read the row's formulas (editor)

Navigate to `https://docs.google.com/spreadsheets/d/12XmWo6rtrToCLjAEfmHQt78q8GwHxWctf9JcPTumKJs/edit#gid=106469102&range=A1`, then read each cell's formula bar by changing the hash (set `r` to the row):

```js
await new Promise(res=>setTimeout(res,2500));
const r=5, out={};
for (const c of ['C','E','F','G','H','I','J','K','L','M','N','O']) {
  location.hash='#gid=106469102&range='+c+r;
  await new Promise(res=>setTimeout(res,900));
  const at=document.querySelector('#t-name-box').value;
  out[c]= at===c+r ? document.querySelector('#t-formula-bar-input .cell-input')?.innerText.trim() : 'NOT READ (landed on '+at+')';
}
JSON.stringify({tab: document.querySelector('.docs-sheet-active-tab .docs-sheet-tab-name')?.innerText, out})
```

The Name Box check matters: a jump that doesn't land (seen on G18) leaves the previous cell selected, and without the check its formula would be read as this cell's. A cell marked NOT READ: retry it once if VU will write it; otherwise take its value from the step 3 export.

Check that `tab` is `Equity Tracker - Live Model` and that E matches the ticker from step 3. If either is off, stop and recheck the row before going further. From the result determine:

- **Which cells hold formulas.** Those stay as they are unless VU is deliberately rewriting K.
- **Valuation basis**, from the cell L divides by. It differs row by row, so read it, never assume it:
  - L divides by F: K is a per-share target in the trading currency of F (USD, KRW for KRX, HKD for HKG, and so on).
  - L divides by I or H: K is total equity value in that cell's units. Most rows are $mm, but some are $bn or local currency; check the denominator's value against price x shares to confirm.
  - The new K must use the same basis and unit. If Yi's guideline yields the other basis, convert with the row's share count (G), or the latest diluted share count from the most recent filing if G is blank, and say so.
- **K's current form** (literal-input formula, typed number, or `=N*O-J`), which decides how the new K is written (see "How Yi writes the Valuation cell").

### 5. Compute and sanity-check

- Write the K formula and its result, e.g. `=9500*35` = 332,500 ($mm), or `=2700*1.5*0.35*40-J6` = 59,300 with J6 = -2,600.
- New upside = new K / denominator - 1, using the denominator's current value from step 3.
- Stop and confirm with Yi before writing if:
  - new K is more than 3x or less than 1/3 of the old K and the guideline doesn't obviously imply that (likely unit slip);
  - the basis or unit couldn't be pinned down;
  - the guideline conflicts with an `=N*O-J` formula in K.

### 6. Write

One cell at a time, through the Name Box. For each cell:

1. `javascript_tool`: `const nb=document.querySelector('#t-name-box'); nb.focus(); nb.select();` (use a new variable name for each cell in a batch: `nb2`, `nb3`, ...)
2. `computer` type the cell reference (e.g. `K5`), then key `Return`. Focus is now on that cell.
3. `computer` type the new content, then key `Return`.

Put all of a row's cells in one `browser_batch` call. Rules:

- Only C, G, J, K, M, N, O are ever written. Never type into B, F, H, I or L.
- Write J before K when both change, so K's `-J{r}` picks up the new figure.
- C: the quarter Yi states, otherwise the latest quarter the company has reported, labelled as the company labels it, e.g. `Q3 26`. For a non-calendar fiscal year, that is the fiscal label (AFRM's Sept 2026 quarter is `Q1 27`); say so in the reply.
- M: Yi's terse shorthand on one line (Return commits the cell), with enough detail to rebuild the number from the note alone, e.g. `FY27E FCF 9.5B, 35x FCF, no net cash adj`. The new note replaces the old one; the old one goes in the reply. If the note would start with `=`, `+`, `-` or `@`, prefix it with `'`.
- No confirmation is needed when the guideline is clear and step 5's checks pass. Yi asked for the update, the reply carries the old values, and Sheets keeps version history.
- If something lands in the wrong cell, undo with `cmd+z` immediately and re-read the row before continuing.

### 7. Verify

Re-run step 4's formula read for the row, then reload the step 3 export and re-read the row's values plus the row below (Return moves the selection down a row, so confirm nothing was typed there). Check that:

- every written cell holds exactly what was typed (Sheets can autocomplete text from the same column; if C or M doesn't match, rewrite it, and if it happens again, ask Yi to turn off Tools > Autocomplete);
- K shows the expected result, and L and B show the expected upside with no `#REF!`, `#DIV/0!`, `#VALUE!`, `#N/A` or `#ERROR!`;
- F, H and I are unchanged.

Fix anything off and re-verify before reporting. Close the tab.

## Reply

Short, in chat. This is a sheet edit, not research, so no HTML report.

- One line naming the row updated, with the sheet title linked to the editor URL.
- Before -> after table: Valuation (value and formula), Upside, Net debt (if changed), Update date, Notes. Batch runs get one row per company.
- Any figure VU sourced itself, with its source.
- Anything assumed: net cash treatment, unit conversion, quarter label, adjustments the old K had that the new one drops.

## Rules

- Yi's guideline governs. Don't substitute your own view of the right multiple, growth rate or method.
- Touch only the target row, and only the writable cells.
- Keep the row's basis, units, currency and K style unless Yi says to change them.
- Never write to `Sheet1`, and never create a copy of the tracker.

## Example

"VU APP: FY27E FCF 9.5B, 35x"

1. Export read: APP is row 5. Editor read: L5 is `=K5/I5-1`, I5 is `=H5/1000000`, so K is total equity value in $mm. K5 is currently `=6999/(1+0.048)*45` (300,530).
2. FCF is post-interest, so no net cash bridge.
3. New K5 = `=9500*35` = 332,500. Upside = 332,500 / I5 - 1.
4. Write C5 `Q3 26`, K5 `=9500*35`, M5 `FY27E FCF 9.5B, 35x FCF, no net cash adj`.
5. Re-read, close the tab, reply with old vs new valuation, formula, upside and note.
