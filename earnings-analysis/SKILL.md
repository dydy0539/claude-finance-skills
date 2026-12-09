---
name: "earnings-analysis"
description: "Use this skill whenever the user wants to analyze a company's earnings results. Triggers include: \"run earnings on [company]\", \"run earnings analysis\", \"analyze this earnings\", \"break down the quarter\", \"what did [company] report\", \"earnings call summary\", or uploading or referencing a press release, slides, or transcript — even simple asks like \"how was the quarter\". Locates the required documents (press release or shareholder letter + transcript), fetches missing ones through Yi's Chrome, and stops if a must-have cannot be obtained. Then produces an HTML report with trend charts, IOMA, ROIC, balance sheet and cash flow, guidance, required 10-Q / 10-K blocks, company modules, and a condensed appendix of the release and transcript. Also use for \"run filing check on [company]\" (10-Q / 10-K addendum), \"run proxy check on [company]\" (management incentives), and \"add my notes to [company]\" / \"thesis check on [company]\" (Yi's own thesis notes, checked at the top of the report)."
---

# Earnings Analysis Skill

A structured workflow for analyzing a company's quarterly or annual earnings from primary source documents.

## Inputs

Two document classes are **required**; one is optional.

**Must-have (analysis cannot run without one of each):**

1. **Press release OR shareholder letter** — the official results document containing the financial tables (income statement, balance sheet, cash flow). Either format satisfies this requirement; for some companies (e.g. Meta, Netflix, Spotify) a shareholder letter takes the place of a traditional press release.
2. **Earnings transcript** — CEO/CFO prepared remarks plus analyst Q&A. Primary source for tone, forward commentary, and qualitative color.

**Optional (use if provided):**

3. **Earnings slides / investor presentation** — supplemental visuals; check for segment detail, guidance tables, and KPIs not in the press release.

If a must-have document is not supplied, **acquire it per Step 0a** (company folder first, then Yi's Chrome). If it still cannot be obtained, **stop and tell the user which documents are missing** — never proceed with partial coverage, and never substitute secondary coverage. If the optional presentation is missing, proceed and note its absence — unless a company module requires it (Step 0a item 6).

---

## Source Discipline (applies to every analysis and every module)

All analytical work — core sections and every industry / company / segment module — must be grounded in **official primary documents**: the press release or shareholder letter, the earnings transcript, the investor presentation, and the 10-Q / 10-K or supplemental tables.

- **Numbers, guidance, and management language come only from primary documents.** Never source a disclosed metric, a guidance figure, or a management quote from secondary press coverage — secondary sources demonstrably garble carefully-chosen management language (e.g., constraint framing rendered backwards) and miss guidance updates given on the call but absent from the release.
- **Secondary sources (press, sell-side, newsletters, trackers) are permitted only for:** third-party estimates and sizing context, out-of-cycle developments between prints, and industry cross-reads — and every such use must be **explicitly labeled** as third-party / reported, never blended with primary-sourced facts.
- **Market data and valuation ratios come from StockAnalysis.com** (financial statistics from S&P Global Market Intelligence), taken as published, never self-computed, and labeled with source and date — per `modules/valuation.md`. They never replace primary-document figures in the core sections.
- If a primary document is unavailable for something material, write "requires primary docs" rather than substituting coverage.

---

## Pre-Revenue Mode (development-stage companies)

Some companies are valued on milestones, not on earnings: autonomy, robotics, med-tech, hard-tech and similar, with little or no revenue. For these the standard template misleads — growth rates off a near-zero base, IOMA, ROIC and earnings multiples carry no information. They run in **pre-revenue mode**, defined in `modules/prerev.md`.

- **When it applies.** Either the company module declares it (pre-revenue mode: `aur.md`, `kdk.md`, `oklo.md`, `qs.md`; transitional mode: `gral.md`), or a company with **no module** passes all three legs of the mode test (owned by `prerev.md` D-0; summarized here for routing): (1) trailing-twelve-month revenue below ~25% of cash operating costs; (2) negative operating cash flow in each of the last four quarters; (3) by management's own description, the core product is not yet in repeatable commercial deployment. Decide this right after Step 0 and state the mode in the Step 0 report.
- **What changes.** `prerev.md` D-0 holds the bypass map, and it **takes precedence over the core steps below wherever they conflict**. In short: the scorecard, trend-chart grid, bottom line and valuation ratios are replaced; IOMA and ROIC are suspended; revenue, profitability, guidance, balance sheet and cash flow are re-cut around product milestones, customer and partner commitments, regulatory gates, cash burn, runway, capex plan and dilution; and the milestone sections lead the report. Step 0, Source Discipline, 3h, 3j, the single-home rule and Step 6 run unchanged, and the Thesis Check (`modules/thesis.md`, when Yi's notes are on file) still opens the report. The required disclosure blocks (see Step 3) run in both modes: each follows its parent section where the parent runs, and otherwise they render together, compact, directly before the 3c stub. Where a `prerev.md` D-section already carries the same figures (cash flow and funding in D-7; shares and dilution in D-9), that section is the home and the block points to it.
- **Transitional mode.** A company that already sells a product but is still valued on gates it has not passed (an approval, reimbursement, funding) runs in transitional mode: the D-sections run **and** core 3a, 3b and the standard trend grid are restored, with "IOMA (Adj EBITDA basis)" in place of standard IOMA and ROIC still suspended. `prerev.md` D-0 holds the overrides.
- **Leaving the mode is Yi's call.** `prerev.md` D-0 defines the graduation test; report its result every print and never switch silently.
- **If `modules/prerev.md` is missing from the skill folder,** stop and tell Yi rather than falling back to the standard template.

---

## Workflow

### Step 0 — Document Acquisition & Integrity Check

Before any analytical work, make sure the required documents are **in hand, the right ones, and intact**. Locate them, acquire anything missing (0a), then run the full integrity check (0b–0g). Surface any failure to the user immediately and pause. **No analysis — not even company context — starts until both must-have documents are in place.**

**Step 0a — Required documents present: locate → acquire → or stop.**

Applies to every run, including a bare "run earnings on [company]" with nothing attached.

1. **Pin the target.** Company, ticker, and reporting period. Default to the most recently reported quarter; confirm the report date on the company's IR page or results calendar if unsure. A period Yi names overrides the default.
2. **Look in order:**
   - (a) Files attached in the conversation.
   - (b) The company's subfolder in Yi's earnings workspace (the connected "earnings downloads" folder). Folder names are inconsistent (ticker, company name, odd casing such as `MIcron`, `molina`, `Affirm`), so match loosely. Identify each document by filename, and if that is ambiguous, by first-page text (company + period).
   - (c) Yi's Google Drive copy of the workspace, only if the local folder is unreachable and the Drive connector is available.

   Must-haves: press release **OR** shareholder letter (for non-US filers, the interim report / half-year report that carries the financial tables); and the earnings transcript.
3. **Acquire what is missing, through Yi's own Chrome (Claude in Chrome).** It carries his sign-ins. Do **not** use the built-in browser for this: signing in there is impractical, and Yi asked for Chrome. Load the `chrome-browser` skill first. Open a new tab, and close it when done.
   - **Press release / shareholder letter / interim report (+ slides, optional):** the company's IR site ("Investor Relations" → quarterly results / financial reports). Fallbacks: the company newsroom, SEC EDGAR (8-K Ex. 99.1 / 6-K) for SEC filers, and HKEXnews (results announcements, interim and annual reports) for Hong Kong issuers. Official documents only.
   - **Transcript:** **MarketScreener** first (Yi is a member). Go to the company page → News → **Transcripts**; titles look like "Transcript : <Company>, Q<n> <YYYY> Earnings Call, <date>". Backup: Seeking Alpha (Yi subscribes). Third: the company's own IR transcript, if it publishes one. A verbatim third-party transcript (e.g., S&P Capital IQ via MarketScreener) satisfies the requirement; label its provenance. **Summaries, "call highlights" articles, or AI recaps never satisfy it.**
   - **Sign-in:** if a site shows a sign-in wall, stop and ask Yi to sign in in Chrome. Never type credentials.
4. **Save into the company's folder** (create `<TICKER>/` if there is none). Name files `<TICKER>_Q<n>_<YYYY>_<DocType>_<Source>.<ext>`, e.g. `NOK_Q3_2026_Transcript_MarketScreener.txt`.
   - **Public file URL (most IR PDFs):** once Chrome has located the link, fetch it straight into the folder with the device shell (`curl -L` with a browser user agent). Verify it is real: `%PDF` header, plausible size, and page count via `pdfinfo` / `pypdf`. If the shell is blocked (403 / HTML error page), download it through Chrome instead.
   - **Gated page (MarketScreener / Seeking Alpha transcript):** first check completeness in the page (prepared remarks + Q&A + operator close present; not a paywall teaser). Then save the article text as a `.txt` via an in-page Blob download, with a header line for source URL and retrieval time.
   - **Chrome downloads land in `~/Downloads`**, outside the connected folder. Move them into the company folder through the device bridge when Downloads is accessible in the session. If it is not, read the document from the open Chrome tab for this run, and tell Yi the copy is in Downloads. He can move it, or add Downloads as a connected folder so future runs file it automatically. Never re-type a document's text from tool output into a file.
   - Record each acquired document's source URL for the Step 0 report.
5. **Stop rule (hard).** Stop **before Step 0b and before any analysis** in any of these cases:
   - a must-have is still missing after each source in step 3 was tried (2–3 attempts per source on errors, per the `chrome-browser` skill);
   - Claude in Chrome is not connected;
   - a site needs a sign-in Yi has not completed;
   - an acquired document fails verification (truncated, teaser, wrong period or company).

   Tell Yi:
   - exactly which document(s) are missing;
   - what was tried (source → outcome);
   - which folder to drop them into.

   Then wait for him to supply them. Do not run with partial documents, and do not backfill from coverage.
6. **Optional presentation:** try the IR site once. If it is not found, proceed and note the absence (never blocks). **Exception — when a company module requires the presentation** (e.g., `meta.md`: revenue by region is only in the slides), acquire it with must-have effort per steps 3–4 (2–3 attempts per source, saved with the naming rule). If it still cannot be obtained, follow the module's fallback; it does not trigger the stop rule.
7. **Trend-chart history (for Step 2b, never blocks):** the releases for the three quarters between the prior-year quarter and this one, unless the company folder already has them or the prior quarter's `_Trend_Data.json` covers them. Acquire them like the release in step 3 (IR site, or SEC EDGAR 8-K Ex. 99.1) and save them with the same naming. If one cannot be found, Step 2b plots that quarter as "n/a"; it is not a reason to stop.
8. **Periodic filing (for the required disclosure blocks in Step 3 — never blocks):** check whether the 10-Q / 10-K for this period is filed (the company's SEC EDGAR filing list; for non-US issuers the 20-F / 6-K interim financial statements, the HKEXnews interim / annual report, or the home-market equivalent). If it is, save it per item 4 (`<TICKER>_Q<n>_<YYYY>_10Q_EDGAR.<ext>`) and use it. If it is not, find the most recent filed 10-Q / 10-K (company folder first) for the "latest filed" fallback. Say in the Step 0 report which filing the required blocks draw on, and whether this period's filing is still pending.
9. **Yi's thesis notes (optional — never blocks):** look for `<TICKER>_Thesis.md` in the company folder. If it is there, load `modules/thesis.md`. The Thesis Check is written at the end of the run and opens the report (TH-5).

Peer documents that a company module requests (e.g., `otis.md` OT6a, `dks.md` DKS7a, `deck.md` DECK7a, `nokia.md` NK5a, `oklo.md` OK7, `abnb.md` ABNB2a, `cohr.md` CO10a, `att.md` A8, `tsla.md` TSLA9a, `lulu.md` LULU8a, `birk.md` BIRK8a) may be acquired the same way. Their absence follows the module's own rule (usually: proceed with "stale" labels) and does not trigger the stop rule.

**Step 0b — Parse / extract test.** For each PDF, extract text from the first page, the last page, and a middle page (use `pypdf` or equivalent). Confirm:

- First page extracts cleanly — at least several hundred chars of recognizable text for the press release / shareholder letter / transcript
- Last page extracts cleanly **or** is a recognizable end-of-doc artifact (a blank back cover, a website footer captured from web-to-PDF, a "Thank you" closing slide). Treat a totally blank last page as suspect only if the doc ends mid-table or mid-sentence on the prior page
- No mid-document gap suggesting a missing page range

If a doc fails the parse test, flag it specifically — possible causes: scanned PDF needing OCR, password-protected, corrupted download, or truncated.

**Step 0c — Period / date consistency.** Confirm all uploaded docs cover the **same reporting period**. Extract the period reference from each doc (e.g. "Q1 FY27", "second quarter of 2026", quarter-end date). Common failure modes to catch:

- Press release for Q2 + transcript for Q1 (wrong quarter)
- Current-quarter press release + last-year same-quarter transcript (stale upload)
- Calendar-Q2 deck for a fiscal-year company whose fiscal Q2 lands in a different calendar quarter

If the periods don't match, flag the mismatch to the user and pause.

**Step 0d — Company / ticker match.** Confirm every doc references the same company name and ticker. A press release titled "Acme Corp Q3 results" paired with a "BetaCo Q3 earnings call" transcript is a cross-company upload mistake and must be flagged.

**Step 0e — Key financial tables present.** Open the press release / shareholder letter and confirm it contains:

- **Income statement** (revenue, gross profit, operating income, net income, EPS)
- **Balance sheet** (cash, total assets, total current liabilities, total debt, equity — at minimum; the first three plus debt are needed for ROIC in 3c-2)
- **Cash flow statement** (operating, investing, financing cash flows)

If any of these is missing, the doc may be a teaser / abridged press release — flag and ask whether a full version is available. Some shareholder letters intentionally omit balance sheet or cash flow detail and refer the reader to an accompanying 8-K; in that case, ask the user for the 8-K or supplemental tables.

**Step 0f — End-of-document sanity.** Inspect the last page of each doc:

- A blank or footer-only last page is normal for press releases captured from the web (boilerplate links and social-media icons)
- A blank last page on the presentation usually means a "Thank you" closing slide that's image-only — fine
- A transcript that ends mid-sentence, or before the operator's closing remarks, suggests truncation — flag it

**Step 0g — Page-count sanity (light).** A press release of <3 pages, a transcript of <8 pages, or a presentation of <10 pages is unusual for most large-caps. Note these as light but don't block — some smaller-cap companies do publish shorter docs.

**Reporting Step 0 results.** Before moving to Step 1, briefly tell the user what you found:

- Which docs are present and which (if any) are missing, and **where each came from** (attached / found in folder / acquired via Chrome from <source URL>) and where it was saved
- Which trend-chart quarters (Step 2b) are covered and from where (prior `_Trend_Data.json`, folder, acquired), and any that will show as "n/a"
- Page counts and any parse anomalies
- Period and ticker consistency
- Key financial tables found in the press release / shareholder letter
- Any flagged issues
- Whether Yi's thesis notes are on file (which notes, T1–Tn), in which case the Thesis Check will open the report

Proceed to Step 1 only after the user confirms (explicitly or by silence) that the doc set is acceptable to analyze. **Do not silently skip Step 0** — even when everything is fine, summarize the doc set so the user sees that the check was run.

---

### Thesis Check — Yi's Own Notes (optional; written last, rendered first)

When Yi has written thesis notes on the company (`<TICKER>_Thesis.md` in its folder, per `modules/thesis.md` TH-1), the report opens with `# 0. Thesis Check`, above the Step 0 document check and everything else. It grades each of his notes against this period's documents (Confirmed / Holds / Strained / Broken / Untested), with the evidence for and against and what changed since the previous check. It is written after the rest of the report, because it cites it. Verdicts follow the evidence, including when it goes against Yi's view. Companies without notes skip it. Adding and editing notes, and checking them between prints (10-Q / 10-K, conference transcripts, other primary documents), follow `modules/thesis.md`.

---

### Step 1 — Company Context (assume zero prior knowledge)

Before diving into numbers, briefly orient the reader:
- What does the company do? (1–2 sentences, plain English)
- What segment(s) or business lines matter most?
- What are the 2–3 key metrics the market watches for this company?
- What is management paid on? Quote the incentive card (`<TICKER>_Incentives.md` in the company folder, written by the proxy pass — `filing-check.md` F-9) in one or two lines. If there is no card yet, write "incentive card not on file — run the proxy check"; do not rebuild it here.

If the documents don't provide enough context, use your own knowledge or note the gap.

---

### Step 2 — Scorecard (brief, at the top)

Produce a concise scorecard table summarizing the quarter at a glance:

| Metric | Result | YoY Δ% | Key Driver (from docs) | Signal |
|--------|--------|---------|------------------------|--------|
| Revenue | $X | +Y% | e.g. "strength in X segment, mgmt cited Y" | 🟢 / 🟡 / 🔴 |
| Adj. Operating Income / EBITDA | $X | +Y% | e.g. "margin expansion from cost actions" | 🟢 / 🟡 / 🔴 |
| IOMA | X% | — | e.g. "operating leverage on fixed cost base" | 🟢 / 🟡 / 🔴 |
| ROIC (normalized, annualized) | X% | ±Y bps | e.g. "margin leg up; turnover diluted by capex build" (per 3c-2) | 🟢 / 🟡 / 🔴 |
| Gross Margin | X% | +Y bps | e.g. "favorable product mix" | 🟢 / 🟡 / 🔴 |
| Guidance (next Q / FY) | $X–$Y | Raised / Lowered / In-line | e.g. "raised on macro tailwinds" | 🟢 / 🟡 / 🔴 |
| Stock Reaction | +X% / -X% | — | e.g. "beat offset by soft guidance" | context only |

**Rules for the Key Driver column:**
- Pull directly from the press release, slides, or transcript — quote the reason management gave, paraphrased concisely (5–10 words)
- If no reason is stated in the documents, write "not disclosed"
- Never invent or infer a driver not mentioned in the source documents
- If multiple drivers are cited, list the primary one; add a secondary in brackets if meaningful
- **Exception — ROIC row:** ROIC is computed, not disclosed, so its driver is the leg that moved it per the 3c-2 decomposition (NOPAT margin vs capital turnover), plus management's explanation for that leg if one is given

Signal key: 🟢 Beat / positive, 🟡 In-line / mixed, 🔴 Miss / negative

---

### Step 2b — Operating Trend Charts (directly after the scorecard)

The core sections compare this quarter with the prior-year quarter. This section shows the path between them: a small chart for each line item, so the operating trend can be read at a glance. It sits directly after the scorecard, as the h1 "2b. Operating Trend Charts".

**Window.** Each chart starts at the prior-year same quarter and runs through the current quarter: five actual quarters, Q-4 to Q0. If management guides the item for the next quarter, the guided quarter is added as a sixth column. If the item has no guidance, the chart ends at the current quarter. If management gives **full-year** guidance for the item, the chart adds a full-year panel beside the quarterly one. That panel shows the prior FY actual, the FY guide, and the prior quarter's FY guide midpoint as a marker, so a raise or cut is visible. Semiannual reporters use their own reporting periods (H-2 to H0, then H+1).

**Items: one chart each, in this order, whenever the earnings materials disclose them.** The row under each chart shows the metric in brackets.

1. **Revenue** (YoY growth).
2. **Bookings**, when the company reports a bookings-type flow metric. Use the company's own name for it: bookings, net or gross bookings, gross booking value, orders / order intake, or billings. Chart up to two (YoY growth). RPO and backlog are balances, not flows. They are not charted here unless a company module asks.
3. **Gross profit** (gross margin). If the company reports cost of revenue but no gross-profit line, derive revenue minus cost of revenue and label it derived. If it reports neither (most financials), skip the chart and add a one-line note.
4. **Each recurring operating cost line**, named and ordered as the income statement presents it (% of revenue). This covers S&M, R&D and G&A, plus company-specific lines such as technology & development, fulfillment, product development, operations & support, or transaction and credit losses. Cost of revenue gets no chart of its own, because the gross-profit chart carries it. Restructuring, impairment, acquisition-related and litigation lines are one-time items, not cost components; they appear as hatching on the totals (see below).
5. **Total operating expenses / total costs & expenses**, only when management guides it. The chart then holds that guide.
6. **Operating income** (operating margin), on the basis the company guides. If OI is not guided, use the IOMA basis: adjusted by default, unless a module sets a convention (e.g. MSFT uses GAAP). When that basis is non-GAAP, add a second chart for GAAP operating income.
7. **Adjusted EBITDA**, only when the company guides or headlines it instead of operating income.

A company module may add items to the end of the grid, such as a segment or a KPI. The same rules apply. A module may also define its own chart grid in a separate `_Trend_Data.json` file that renders inside the module section that owns it (e.g. per-unit costs or velocity ratios); ratio and percentage KPIs use the item-level `fmt` and `secondary` fields documented in the script header.

**Basis rule.** Every column in a chart uses one basis: the basis of the guidance plotted on it. If the guide is non-GAAP, every actual in that chart is non-GAAP too, taken from the reconciliation tables. Never mix bases in one chart.

**Guidance on the chart.**
- **Next-quarter guide:** a tinted column at the midpoint, with a whisker for the range. A point guide gets no whisker.
- **Guided as growth or a ratio:** a growth % is converted to a level using the prior-year actual, as in 3e. A margin or %-of-revenue guide is multiplied by the revenue guide, low by low and high by high. Label the result derived.
- **Implied by the FY guide:** an item may have FY guidance but no next-quarter guide. If only one quarter of the fiscal year remains, plot that quarter as the FY guide minus the year-to-date actual, labelled "implied". With more than one quarter left, do not split the remainder; the full-year panel carries it.
- **Implied operating income:** if OI is not guided but revenue and total costs are (or revenue, gross margin and opex), plot the arithmetic result, labelled implied. The low end pairs low revenue with high costs; the high end pairs high revenue with low costs.
- **Not plotted:** long-term targets and qualitative guidance (e.g. "operating income above last year"). Note them under the chart instead.

**One-time items.** Use the 3c-2 rules: only items disclosed with an amount count, gains as well as charges, and a charge category that recurs fails the three-of-four-quarters test and stays in. When a quarter includes a quantified one-time item, the column shows the recurring value. The one-time amount is drawn as a hatched band, and the reported figure is printed above the column label. Margins and % of revenue are computed on recurring values. Non-GAAP charts usually exclude these items already, so they carry no hatching.

**Data: sources and the rolling file.** Source Discipline applies: every value comes from the company's own earnings materials.
1. **Prior trend file:** start from the prior quarter's `<PREFIX>_<PRIOR PERIOD>_Trend_Data.json` in the company folder, if one exists. Its values carry over, and each period records its source document.
2. **History in the current materials:** use any multi-quarter history the company publishes, such as trended financial supplements, investor data sheets or slide trend tables.
3. **Earlier releases:** fill remaining gaps from earlier releases in the company folder, or acquire them per Step 0a item 7. They never block the report.
4. **Recasts:** if the current release's prior-year column differs from the stored or originally reported figure (a segment recast, discontinued operations, an accounting change), use the recast figure and say so in a note. If the quarters in between exist only as originally reported, flag the basis break under the chart.
5. **Q4 reported only as a full year:** derive Q4 as the full year minus the nine-month YTD, and label it derived.
6. **Missing quarter:** a quarter that still cannot be sourced is plotted as "n/a". Never estimate it, and never fill it from data vendors or from the prose of earlier reports.
7. **YoY row:** the prior-year value for each quarter comes from the comparative column of that quarter's own release.

Save the data as `<PREFIX>_<PERIOD>_Trend_Data.json` next to the report. It is the audit trail, and next quarter's starting point.

**Render** with the bundled script; the input schema is in its header:

```bash
python3 -I <skill-dir>/scripts/trend_charts.py --data <PREFIX>_<PERIOD>_Trend_Data.json --out <part>.md --md
```

Place the output under the 2b heading. The script emits inline SVG with scoped CSS inside a pandoc raw-HTML fence, with no scripts and no external assets. The report therefore stays a single self-contained file, and the standard build (badges, TOC, table checks) is unaffected. Keep each `basis` label short, because it is a one-line subtitle; put derivations and one-time explanations in `notes`. After the build, look at the rendered section: every expected chart present, no clipped labels.

**Text.** Above the grid, write at most three bullets on the multi-quarter trajectory: what the YoY sections cannot show. Examples: growth accelerating or decelerating for consecutive quarters; a cost line outgrowing revenue for several quarters; a margin inflection; a guide that extends or breaks the trend. The causes are explained in 3a, 3b and 3e. Under the single-home rule, 2b states the pattern and those sections explain it.

---

### Step 3 — Detailed Sections

Cover each section below in order. Use headers. Be analytical, not just descriptive — explain what the numbers mean, not just what they are.

**Required disclosure blocks (every company, every report).** Ten blocks render in every report, each under its own heading directly after its parent section:

| Block | Covers |
|---|---|
| 3a-2 | Revenue detail — splits, RPO, deferred revenue |
| 3b-2 | Taxes, investments and other income; Level 3 assets |
| 3d-2 | Customer concentration |
| 3d-3 | Segment note detail — segment expenses, capex, D&A, assets |
| 3f-2 | Inventory breakdown |
| 3f-3 | Commitments and off-balance-sheet structures |
| 3f-4 | Debt detail |
| 3g-2 | Cash flow detail — the full statement's lines |
| 3g-3 | Shares, dilution and buybacks |
| 3j-2 | Legal, related-party and subsequent-event notes |

Most of this data sits in the notes of the 10-Q / 10-K, not in the release, so one sourcing rule covers all ten. Fill each row from the first source that has it:

1. **The period's own filing**, if it is filed (Step 0a item 8).
2. **The release, presentation and call**, for whatever they give.
3. **The latest filed 10-Q / 10-K**, for any row still empty. Show the value with its period and label it "latest filed — [period]". Add one line under the block: "to refresh when the [period] 10-Q / 10-K is filed" — the filing pass (`modules/filing-check.md` F-2) does that refresh.

- **Annual-only disclosures.** Many companies give 10% customers, the tax reconciliation, the debt maturity schedule or inventory reserves only in the 10-K. Carry the 10-K figure with its fiscal year; do not write "not disclosed" for something the annual report gives.
- **Every row stays.** A row the company gives in no filing reads "not disclosed". A block that does not apply keeps its heading and gets one line with the reason (e.g. "No inventory — software company", "No debt outstanding").
- **Keep them compact.** Each block is one or two tables and a few lines of reads. A row that did not move and carries no read needs no comment.
- **No estimates.** Third-party estimates (e.g. a sell-side split of a backlog by customer) go in a separate row, labelled per Source Discipline.
- **Single home.** The data renders once. Where a company module owns a richer version (e.g. `aehr.md` AE4b, `afrm.md` AFRM7b, `open.md` OD4, `amzn-analyst-trackers.md` T6), that version renders in the core slot, and the core rows it does not cover are added to it. Where a module only carries a row for the same data inside another table (e.g. the inventory split in `cohr.md` CO4), the core block renders the figures, and the module section keeps its read and points to the block.
- **Non-US issuers** use the equivalent filing: the 20-F and 6-K interim financial statements, the HKEXnews interim / annual report, or the home-market report.

#### 3a. Revenue & Growth
- Total revenue and YoY growth rate
- Organic vs. reported growth if disclosed
- Geographic or end-market breakdown if available
- Drivers of any notable acceleration or deceleration vs. recent trend (the multi-quarter path itself is shown and read in 2b)

#### 3a-2. Revenue Detail (required)

Sourced per the required-disclosure rule at the top of Step 3. One table per cut the company gives, each with this period, the prior-year period and YoY:

- **By geography** — countries or regions as disclosed.
- **By product or service line** — where the filing's revenue note is finer than the 3d segments.
- **By channel or customer type** — direct vs indirect, enterprise vs consumer, government, as disclosed.
- **By timing or nature** — recurring vs non-recurring, point-in-time vs over-time, subscription vs usage.

Then one table for contracted and deferred revenue:

| Item | This Period | Prior-Year Period | YoY Δ% | Prior Quarter | Source |
|---|---|---|---|---|---|
| Remaining performance obligations (RPO) | | | | | |
| ↳ expected within 12 months ($ and % of total) | | | | | |
| Backlog as management defines it, if different from RPO (give the definition) | | | | | |
| Deferred revenue / contract liabilities (current + non-current) | | | | | |
| Unbilled receivables / contract assets | | | | | |

**Reads:**
- **Mix shift** — which cut is carrying growth, and whether it changes the margin or durability read in 3b / 3d.
- **RPO vs revenue** — RPO growing faster than revenue means the order book is still building. Check the 12-month share: a falling share means duration stretch, not near-term demand.
- **RPO vs management's backlog** — RPO has a set accounting definition; "backlog" on a call does not. Where the two differ, say what the backlog figure adds (cancellable orders, options, unsigned awards).
- **Deferred revenue vs revenue** — deferred revenue growing slower than revenue for consecutive quarters is an early sign of slowing billings.
- **Contract assets growing faster than revenue** — revenue recognized ahead of billing; flag it.

Organic and constant-currency growth stay in 3a. If a module already tables RPO or backlog (e.g. `cloud.md` C-3, `ai-buildout.md` B-3), that table is the home and this one points to it.

#### 3b. Profitability
- Gross margin (and YoY change)
- Operating income (GAAP and/or adjusted) and margin
- Adjusted EBITDA if disclosed
- Note any one-time items, restructuring charges, or SBC that distort comparisons

#### 3b-2. Taxes, Investments & Other Income (required)

Sourced per the required-disclosure rule at the top of Step 3. Everything between operating income and net income that the release nets into one or two lines.

| Item | This Period | Prior-Year Period | Latest Fiscal Year (10-K) | Source |
|---|---|---|---|---|
| Effective tax rate, and the items that moved it from the statutory rate | | | | |
| Discrete tax items in the period (each named, $) | | | | |
| Cash taxes paid — total, and by country where the annual report gives it | | | | |
| Valuation allowance — balance and change | | | | |
| Uncertain tax positions — balance and change | | | | |
| Equity-method income / (loss), by investee where named | | | | |
| Gains / (losses) on strategic and non-marketable investments | | | | |
| Other income / (expense) — what it is made of | | | | |
| Level 3 (hard-to-value) assets and liabilities — balance, and what they are | | | | |

**Reads:**
- **Tax rate quality** — a rate held down by discrete items is not the run-rate. State the rate without them; it is the normalized rate 3c-2 uses.
- **Cash taxes vs book taxes** — a wide and persistent gap is either deferral that reverses or a structure worth understanding.
- **Equity-method losses** — the company's share of an investee's burn. Rising losses with a rising carrying value mean more capital going in.
- **Investment gains** — marks on stakes in private companies can swing pre-tax income and EPS. State EPS growth with and without them.
- **Level 3 growth** — more of the balance sheet valued by management's own models.

#### 3c. Key Return Metrics — IOMA & ROIC

The two standing return lenses, always run together and rendered side by side: **IOMA** asks how much of each new revenue dollar drops to operating profit; **ROIC** asks how much operating profit the business earns on the capital tied up to produce it. A company can post strong IOMA while ROIC erodes (margin leverage bought with a heavier capital base — typical of buildout cycles), or weak IOMA while ROIC holds (reinvestment that the existing capital base easily carries). Read the pair, not either alone. 3c-2b adds **Burry's ROIC**, a stricter build of the same ratio, read against the 3c-2 figure.

##### 3c-1. IOMA — Incremental Operating Margin Analysis
Apply Yi's IOMA framework:

**IOMA = ΔAdjusted Operating Income (YoY) ÷ ΔRevenue (YoY)**

- Use **non-GAAP / adjusted operating income** by default
- Compare **year-over-year** (same quarter, prior year) — not sequential
- Express as a percentage
- Interpret: >50% = strong operating leverage; 20–50% = healthy; <20% = limited leverage or investment mode; negative = margin contraction despite growth

If the user says "use GAAP instead", "run IOMA on guidance", or "do FY vs FY", apply that variant accordingly.

##### 3c-2. ROIC — Return on Invested Capital

**ROIC = NOPAT (annualized) ÷ Invested Capital**

Compute it for **this quarter and the prior-year same quarter** using identical definitions, so the read is a YoY change — the same comparison basis as IOMA and the 3f balance sheet. Every input comes from the press release / 10-Q tables (Source Discipline); never lift a ROIC figure from sell-side or data vendors.

**One-time effects are discarded from every ROIC input, in both periods.** ROIC is meant to show the return the business earns on a repeatable basis; a single charge or gain can swing a quarterly annualized figure by several points and make the YoY read meaningless. Normalization applies to operating income, the tax rate, and invested capital alike, and to the prior-year quarter as well as the current one — stripping only the current period would manufacture a YoY change.

**What counts as one-time** — remove each item that is disclosed with an amount in the primary documents (income statement, non-GAAP reconciliation, 10-Q notes, or the CFO's remarks):
- *Charges:* restructuring and severance, asset and goodwill impairments, litigation settlements and legal reserves, M&A deal and integration costs, inventory step-up amortization, loss on asset or business sales, one-off regulatory fines, unusual natural-disaster or facility losses
- *Gains (remove these too — normalization is symmetric):* gains on asset or business sales, insurance recoveries, reserve releases or reversals of prior charges, legal settlements received, one-time government grants or subsidies booked in operating income
- *Revenue and margin one-offs:* cumulative catch-up revenue adjustments, one-time licence or settlement revenue, pull-forward or out-of-period revenue management itself labels non-recurring, catch-up effects of accounting-estimate changes (the one-time catch-up only — the go-forward effect of a new useful life is recurring and stays)

**What does not count as one-time:**
- **SBC** — a recurring cost of running the business (see the add-back note in 3g); never added back for ROIC
- **Recurring "non-recurring" items** — if the same category of charge (e.g. restructuring) has appeared in at least three of the last four quarters, or in each of the last three fiscal years, treat it as a recurring cost and leave it in. Say so in the reconciliation; a company that restructures every year is reporting an operating cost under another name
- **Items management calls one-time but does not quantify** — leave them in, name them in the reconciliation as "flagged, not quantified", and do not estimate an amount

**NOPAT build**
- **Normalized operating income** = GAAP operating income − one-time gains + one-time charges ± one-time revenue/margin effects. Start from GAAP, not the company's adjusted OI: company adjustments usually also remove SBC and amortization of acquired intangibles, and may not remove one-time gains. If the user says "ROIC on adjusted", rerun on the company's adjusted OI and label it.
- **Normalized tax rate** — apply it to normalized OI, so the tax effect of each removed item drops out automatically. Use, in order of preference: (1) the effective rate excluding discrete items, if the company discloses it; (2) the reported effective rate, if no material discrete tax items were disclosed and it falls between ~10% and ~35%; (3) otherwise the statutory rate for the company's domicile (US 21%). Discrete tax items include one-time valuation-allowance releases, audit settlements, tax-law-change remeasurements, and IP or entity restructurings. Name the rate source.
- **Annualize** the quarter (× 4). For strongly seasonal businesses (holiday-quarter retail, travel), use trailing-twelve-month normalized OI when the four quarters are available in the documents, and label it TTM.

**Show the normalization explicitly** — render a reconciliation directly above the ROIC table, one row per item removed:

| Item | This Quarter | Prior-Year Quarter | Source |
|---|---|---|---|
| GAAP operating income | | | income statement |
| + [each one-time charge, named] | | | e.g. non-GAAP recon / 10-Q note |
| − [each one-time gain, named] | | | |
| ± [each revenue/margin one-off, named] | | | |
| **Normalized operating income** | | | |
| Flagged but not quantified / treated as recurring (listed, $ not removed) | | | |

**Invested capital — operating approach, period-end, built from the balance sheet:**

`IC = Total assets − cash, cash equivalents & marketable securities (ST + LT) − non-interest-bearing current liabilities`

where non-interest-bearing current liabilities = total current liabilities − short-term debt and current portion of LT debt − current operating-lease liabilities. Goodwill and acquired intangibles stay in: they are capital management chose to deploy.

**Normalize invested capital too:**
- **Write-downs between the two balance-sheet dates:** add back impairments and write-offs booked between the prior-year quarter-end and this quarter-end to current IC. Otherwise the write-down shrinks the denominator and shows up as a ROIC improvement that the business did not earn.
- **One-time balances:** exclude assets held for sale, one-time tax-refund receivables, and accrued liabilities for one-time items (litigation, restructuring reserves, deal consideration payable) when they are separately disclosed and material. These distort IC until settled.
- Apply the same treatment to the prior-year quarter's IC. If a balance is not separately disclosed, leave it in and note it rather than estimating. When an acquisition in the last four quarters is material, add one line showing ROIC ex-goodwill & acquired intangibles so organic returns stay visible.

The operating approach is used rather than debt + equity because it stays meaningful for buyback-heavy companies with negative equity and for cash-rich companies whose net debt is deeply negative.

**Render one ROIC table (it owns the build — 3f and 3g reference it rather than repeating it):**

| Item | This Quarter | Prior-Year Quarter | YoY Δ |
|---|---|---|---|
| Normalized operating income (from the reconciliation) | | | |
| Normalized tax rate (name the source) | | | |
| NOPAT (annualized or TTM — say which) | | | |
| Invested capital, normalized (period-end) | | | |
| **ROIC (normalized)** | X% | Y% | ±bps |
| *Memo: ROIC on reported GAAP OI and unadjusted IC* | | | ±bps |
| NOPAT margin (NOPAT ÷ annualized revenue) | | | ±bps |
| Capital turnover (annualized revenue ÷ IC) | | | ±x |
| **Incremental ROIC** (ΔNOPAT ÷ ΔIC, YoY) | — | — | X% |

ROIC = NOPAT margin × capital turnover, so the two rows below the headline show *which leg* moved ROIC — pricing/cost (margin) or asset intensity (turnover). That decomposition, plus management's explanation if one is given, is the Key Driver for the scorecard row.

The memo row is there for audit only: the gap between it and the normalized figure shows how much one-time items would have moved ROIC. Interpret and score only the normalized figure.

**Incremental ROIC** is the IOMA analogue for capital: the return earned on the capital added over the last year. Report it as "n/m" when ΔIC is under ~5% of IC or when ΔIC and ΔNOPAT have opposite signs — the ratio is noise in those cases.

**Interpretation** (use ~8–10% as a generic cost-of-capital proxy unless a company module sets one):
- **>20%** = strong franchise economics / durable advantage
- **10–20%** = creating value above cost of capital
- **<10%** = at or below cost of capital — growth may not be creating value
- **Negative** (operating loss) = report the number, mark interpretation n/m, and lean on IOMA and the cash-burn read instead
- **Trend matters more than level.** ROIC falling YoY with turnover driving the decline during a known capex cycle (data centers, fabs, new store formats) is a timing read, not a verdict — tie it to the capex discussion in 3g and the company module, and watch whether incremental ROIC recovers as capacity monetizes. ROIC falling on margin with turnover flat is the more serious signal.

**Financials exception:** for banks, insurers, and lenders whose debt is operating funding (e.g. managed-care insurers, BNPL / consumer lenders), invested capital is not meaningful. Compute **ROE = annualized normalized net income ÷ average shareholders' equity** in this slot instead — the same one-time removal rules apply, plus below-the-line one-offs such as investment gains/losses and debt-extinguishment costs, each tax-effected at the normalized rate. Label it ROE and note why ROIC was replaced.

**Module precedence:** where a company module defines its own ROIC variant (e.g. lease-adjusted capital, segment-level return on capex), render that variant as an extra row in this table, per the single-home rule — never as a second ROIC table elsewhere. The one standing second build is Burry's ROIC (3c-2b), which sits in this same slot; a module's Burry-specific items go in the 3c-2b table.

If an input is not disclosed (e.g. a shareholder letter with no balance sheet), write "ROIC not computable — [missing input]" rather than estimating.

##### 3c-2b. Burry's ROIC (fully adjusted)

A second, stricter ROIC build, run whenever 3c-2 runs and rendered directly under the 3c-2 table. It follows Michael Burry's "Fully Adjusted ROIC" (Cassandra Unchained; supplied by Yi, Dec 2026). The numerator is owner's earnings with the accounting cushions taken out. The capital base includes commitments the company has signed but not yet put on its balance sheet. Burry's stated purpose: a properly calculated ROIC is the base for estimating long-term growth.

**Burry's ROIC = (OE − Interest Income − Capital Lease Payments − Other Expense) ÷ (Total Capital − Operating Leases − Net Cash + Other Capital)**

Use the same periods (this quarter and the prior-year quarter), the same annualization (× 4, or TTM where 3c-2 used TTM) and period-end balances as 3c-2. Reuse the 3c-2 one-time reconciliation and normalized tax rate rather than rebuilding them. Every adjustment below is applied to both periods under identical rules.

**Numerator terms**
- **OE (owner's earnings)** — Burry's definition: net income + stock compensation − the cost of dilution ± company-specific items that would otherwise distort earnings up or down. Yi's method for the dilution cost: add back stock compensation and the company-specific items, then divide by one plus the company's annual dilution pace. Buybacks play no part. They are capital allocation, how owners spend or get money back, not what owners earned. So:

  **OE = (Net income + Stock compensation ± Company-specific items) ÷ (1 + dilution pace)**

  - **Net income** — GAAP net income from continuing operations, including noncontrolling interests, because Total Capital includes them.
  - **+ Stock compensation** — the GAAP stock-based compensation expense from the cash flow statement, gross (not tax-effected).
  - **± Company-specific items** — the 3c-2 one-time items plus the below-the-line one-offs listed in the 3c-2 financials exception (investment marks, debt-extinguishment gains and losses), each tax-effected at the 3c-2 normalized rate, with the same signs as the 3c-2 reconciliation.
  - **÷ (1 + dilution pace)** — the company's stored pace from `modules/dilution-register.md`, applied to the annualized or TTM figure. Both periods use the same pace, so the YoY change reflects operations rather than a pace revision; when the pace was revised at the latest annual review, say so once.
  - Because OE starts from net income, interest expense stays in.

- **Interest income** — non-operating interest and investment income on the cash and securities removed as Net Cash, after tax at the normalized rate. Interest earned on customer funds and booked in revenue is operating income and stays in.
- **Capital lease payments** — principal repayments of finance leases and other financing obligations, from 3g-2. The interest on those leases is already in net income, so only the principal is deducted. Not tax-effected.
- **Other expense** — the adjustments below. Each pre-tax amount is deducted after tax at the 3c-2 normalized rate; the tax normalization itself is already an after-tax amount. Adjustments that are not triggered collapse into one line under the table ("Not triggered: …, because …").
  - **Normalized tax** — moves OE from the booked tax charge to the 3c-2 normalized rate: (normalized rate × GAAP pre-tax income from continuing operations) − reported income tax expense. It is positive when the booked rate is below normal, which lowers the numerator, and negative when the booked rate is above normal. The tax effect of the one-time items is already inside OE, so it is not counted again.
  - **Forensic depreciation** — triggered when the company lengthened the useful life of a material asset class (servers, network equipment, fab tools, vehicles) in the last three fiscal years. Amount, in order of preference: (1) the company's disclosed effect of the change on depreciation for the period; (2) derived, when the class's gross cost and both lives are disclosed: gross cost ÷ prior life − gross cost ÷ current life; (3) the last disclosed annual effect carried forward, labelled with its year; otherwise "flagged, not quantified". The benchmark is the company's own prior life. A module may set a shorter economic life (for example for AI accelerators), with its reason. Where lives were shortened, no adjustment is needed; say so.
  - **Forensic amortization** — triggered when the company capitalizes costs most companies expense (internal-use and capitalized software, capitalized contract-acquisition costs, other capitalized development costs), or lengthened an amortization period. Amount = costs capitalized in the period − amortization of those costs in the period, from the note or the cash flow statement: the period restated as if those costs were expensed. Add any disclosed effect of a longer amortization period. Capitalization that is the industry norm (content at streamers, film costs) is excluded unless the module says otherwise.
  - **Cyclical adjustment** — triggered for cyclical businesses (memory, semiconductor equipment, commodities, autos, housing, shipping, chemicals) or when the company module flags it. Amount = (period operating margin − mid-cycle operating margin) × period revenue. Mid-cycle margin is the average of the company's own annual operating margins over the last seven fiscal years, unless the module sets the cycle window. The adjustment is positive at the top of the cycle, which lowers the numerator, and negative at the bottom, which raises it. Derived from the company's 10-Ks; label it derived.
  - **Many others** — company-specific items a module defines, each as a named row.

**Dilution pace** — the company's general rate of dilution from equity compensation, in % per year. It is set once and reviewed once a year, not rebuilt each quarter.
- **Read it from the register.** Use the value in `modules/dilution-register.md` when one is on file. Don't re-derive it from the quarter's share issuance: quarterly issuance swings with vesting seasonality, and 3g-3 already shows the quarter as context.
- **Establish it** when the company has no entry, or when a 10-K newer than the entry's review date is out:
  - Start from any dilution or share-issuance guidance the company gives.
  - Check the guidance against the last two to three fiscal years in the 10-K. Each year's rate is shares delivered under equity compensation (RSUs and PSUs vested, options exercised, ESPP shares) ÷ shares outstanding at the start of the year.
  - Count delivered shares gross, before shares withheld for taxes. Net settlement is economically an issue followed by a buyback, and buybacks stay out.
  - Use full fiscal years only.
  - Exclude one-time issuance: shares issued to acquire a company, warrant conversions by business partners, offerings and at-the-market sales, convertible conversions. Name each one excluded.
  - Set the pace as a round figure close to the recent history (e.g. "≈3%"). Without guidance, use the history. Where guidance and history differ by more than about 0.5 pt, use the history unless the company gives a reason for the change, and note it.
- **Write it back.** The skill files can't be edited during a run. Show the pace and its basis in the 3c-2b table, and end the report with a "Dilution register update" line: the full register row, for Yi to install.
- **Annual review.** The filing pass reviews the pace when the 10-K lands (`filing-check.md` F-7). Yi can also ask for a review at any time.

**Denominator terms (period-end)**
- **Total capital** = total debt (short- and long-term, including the current portion, finance lease liabilities and other financing obligations) + operating lease liabilities + total equity including noncontrolling interests. This is the data-vendor convention the formula assumes.
- **Operating leases** — subtract the whole operating lease liability. Operating leases are treated as rent, which is already in OE. The image labels this term "LT Operating Leases"; the current portion is subtracted too, because Total Capital includes it.
- **Net cash** = cash and equivalents + short-term investments + long-term marketable securities, **freely deployable only**. Burry's key rule: only cash that could go to shareholders comes off. Restricted cash, cash at regulated subsidiaries held against capital requirements, customer funds, collateral, cash management says the business needs to operate, and crypto holdings all stay in capital. Where any of these sit inside the cash and securities lines, exclude them from Net Cash. Use only disclosed amounts and never assume an operating-cash percentage. Strategic, non-marketable and equity-method stakes are not net cash.
- **Other capital** — productive capital that Total Capital does not carry, each item named:
  - Non-cancellable purchase obligations, take-or-pay and capacity commitments, and leases signed but not yet commenced, from 3f-3, at the full undiscounted amounts disclosed. Prepayments and deposits already paid are on the balance sheet and are not added again.
  - Customer float, settlement assets and loans held for settlement, when the matching customer or settlement liability is not debt (the usual case).
  - Add a balance only when Total Capital does not already carry it. Restricted cash and crypto are already funded inside Total Capital. They enter the capital base by staying out of Net Cash, not by being added a second time.
  - Where commitments are disclosed only annually, use the latest filed figure for each date, labelled with its period.

**Render one Burry's ROIC table**, directly under the 3c-2 table:

| Item | This Quarter | Prior-Year Quarter | YoY Δ | Source |
|---|---|---|---|---|
| GAAP net income (continuing operations, incl. NCI) | | | | |
| + Stock-based compensation (GAAP expense) | | | | |
| ± Company-specific items (3c-2 one-time items and below-the-line one-offs, after tax) | | | | |
| = Earnings before dilution (annualized or TTM) | | | | |
| ÷ (1 + dilution pace) — pace and its basis from the register | | | | |
| **OE (owner's earnings)** | | | | |
| − Interest income on cash & securities (after tax) | | | | |
| − Capital lease principal (3g-2) | | | | |
| − Other expense: normalized tax, then one row per triggered item after tax (forensic depreciation, forensic amortization, cyclical adjustment, module items) | | | | |
| **Burry numerator** (annualized or TTM — say which) | | | | |
| Total capital (debt incl. all lease liabilities + equity incl. NCI) | | | | |
| − Operating lease liabilities | | | | |
| − Net cash, freely deployable (gross cash & securities less amounts kept in capital, each named) | | | | |
| + Other capital: one row per item | | | | |
| **Burry capital** | | | | |
| **Burry's ROIC** | X% | Y% | ±bps | |
| Gap vs 3c-2 ROIC (normalized) | ±pts | ±pts | ±pts | |

Under the table, add one line naming the two items that account for most of the gap to the 3c-2 ROIC.

**Reading it:**
- Use the 3c-2 bands, and expect Burry's ROIC to sit lower by construction. **The gap is the read.** It shows how much of the reported return rests on useful-life and capitalization choices, SBC valued at grant date, lease structures, and commitments not yet on the balance sheet. A gap that widens while the 3c-2 ROIC holds steady means returns are increasingly flattered by these items. A gap that narrows means those cushions are unwinding.
- **OE above GAAP net income** means the stock compensation added back exceeded the dilution charge. This is common for heavy-stock-comp companies. Where GAAP net income is negative but OE is positive, flag it: the positive figure rests on the stock compensation add-back.
- In buildout cycles (data centers, fabs), finance-lease principal, purchase obligations and leases not yet commenced load Burry's capital before the capacity earns anything. Showing that is the purpose of the measure. Tie the read to 3f-3 and, where it is loaded, `ai-buildout.md`.

**Exceptions:**
- **Pre-revenue mode:** suspended along with 3c-2.
- **Financials exception:** where ROE replaces ROIC (banks, insurers, balance-sheet lenders), Burry's ROIC is not run; write one line, "n/a — financials exception". Payments, brokerage and crypto platforms that are not balance-sheet lenders do run it; the customer-float and settlement lines exist for them.
- **Distorted inputs:** for a negative numerator, report it and mark the interpretation n/m. If Burry capital is at or below zero, or under ~10% of the 3c-2 invested capital (deep negative equity from buybacks), write "n/m — capital base distorted by book equity" and rely on 3c-2.
- **Missing inputs:** write "not disclosed" in the row and say whether leaving it out flatters the result. Never estimate beyond the derived formulas above. With no balance sheet: "Burry's ROIC not computable — [missing input]".
- **Source discipline:** every input comes from primary documents. Burry's own published figures for a company are third-party estimates — a labelled cross-read at most, never an input.
- Yi may say "skip Burry's ROIC" or "Burry's ROIC only".

#### 3d. Segment Breakdown
- Revenue and growth by segment (table format if 3+ segments)
- Which segment drove the beat or miss?
- Any inflection points — a segment turning profitable, a new product line ramping, etc.

#### 3d-2. Customer Concentration (required)

Sourced per the required-disclosure rule at the top of Step 3.

| Item | This Period | Prior-Year Period | Latest Fiscal Year (10-K) | Source |
|---|---|---|---|---|
| Customers at or above 10% of revenue — count, and each one's share (named, or "Customer A / B / C" as the filing labels them) | | | | |
| Top-customer / top-five / top-ten share, if disclosed | | | | |
| Customers at or above 10% of accounts receivable | | | | |
| Share of revenue through distributors, resellers or platforms, if disclosed | | | | |
| Largest counterparty's share of RPO / backlog, if disclosed | | | | |

- **"No customer above 10%" is a disclosure.** Record it with its source; it is not "n/a".
- **Businesses without classic customers** use the nearest equivalent and say so: merchant or partner concentration for payments and lenders, platform or distribution-partner concentration for consumer apps, payer or state-contract concentration for insurers.
- **Anonymized customers.** Where the filing says "Customer A", identify the customer only from primary sources (the customer's own filings, a joint release). Otherwise give the likely name as a labelled third-party read.

**Reads:**
- **Direction** — concentration rising or falling against the prior year and the last 10-K, and whether the change comes from one customer growing or the rest shrinking.
- **Receivables vs revenue** — a customer with a larger share of receivables than of revenue points to back-loaded shipments or longer terms; cross-check the 3f receivables line.
- **Linked counterparties** — note where a large customer is also an investor, an investee or a supplier.
- **Supply-chain cross-read** — a named or identifiable 10% customer is a dependency in both directions; route it to the module or tracker that follows that customer.

Customer wins, losses and renewals stay in 3j.

#### 3d-3. Segment Note Detail (required)

Sourced per the required-disclosure rule at the top of Step 3. The filing's segment note is usually richer than the release's segment table. Add these as extra rows of the 3d table, per segment — one segment table, not two:

| Per segment | This Period | Prior-Year Period | YoY Δ% | Source |
|---|---|---|---|---|
| Significant segment expenses — each line the note gives | | | | |
| Segment profit, on the measure the note defines | | | | |
| Capital expenditure / additions to long-lived assets | | | | |
| Depreciation and amortization | | | | |
| Segment assets | | | | |
| Corporate / unallocated costs and other reconciling items | | | | |

Single-segment companies still disclose their significant expense lines; render those.

**Reads:**
- **Which expense line moved segment margin** — the note often answers what the call left vague.
- **Capex by segment against that segment's growth** — where the capital is going, and whether revenue is following.
- **Reconciling items** — costs growing outside the segments flatter segment margins.

#### 3e. Guidance

If management provides forward guidance, capture it in a structured comparison vs. the **prior-year same-period actual** (which the user will provide if not directly available in the source documents). This enables YoY growth computation on each guided line and a **forward IOMA** to surface what operating leverage management is implying.

##### Next-quarter guidance

| Metric | Guide Low | Guide High | Midpoint | Prior-Year Same-Q Actual | Implied YoY Δ% (Midpoint) |
|---|---|---|---|---|---|
| Revenue | | | | | |
| Adjusted operating income | | | | | |
| Adjusted EBITDA | | | | | |
| Adjusted EPS | | | | | |

If only a point estimate is given (no range), fill Midpoint and leave Low / High blank. If guidance is given as a YoY growth % rather than absolute dollars, derive the implied dollar level from the prior-year actual and note the derivation.

**Additional guided items to capture as extra rows whenever management discloses them:**

- Capex
- Free cash flow
- Gross margin (%)
- Operating margin (% or bps change)
- Effective tax rate
- Diluted share count (cross-reference to the forward share-count block in 3g)
- Segment-level revenue or operating income (one row per segment)
- Volume / unit metrics (subscribers, units sold, customers, etc.)
- Currency / FX assumptions if material

##### Forward IOMA (next-quarter)

Apply Yi's IOMA framework to next-quarter guidance:

**Forward IOMA = (Guided Adj OI midpoint − Prior-Year Same-Q Adj OI) ÷ (Guided Revenue midpoint − Prior-Year Same-Q Revenue)**

Use **Adj OI** by default. If only Adj EBITDA is guided (no Adj OI), use Adj EBITDA and label accordingly. If both are guided, compute both versions.

Also compute the implied **range**, since guidance is usually a range:
- **Pessimistic IOMA** = (Guide-Low Adj OI − Prior-Year Adj OI) ÷ (Guide-Low Revenue − Prior-Year Revenue)
- **Optimistic IOMA** = (Guide-High Adj OI − Prior-Year Adj OI) ÷ (Guide-High Revenue − Prior-Year Revenue)

**Interpret vs. trailing IOMA from Step 3c:**

- **Forward IOMA > Trailing IOMA** = management implying margin tailwind / operating leverage acceleration; bullish read.
- **Forward IOMA ≈ Trailing IOMA** = continuation of current margin trajectory.
- **Forward IOMA < Trailing IOMA** = implying margin pressure, an investment cycle, or reinvestment of operating upside; flag whether management explained the step-down.
- **Negative Forward IOMA** = guiding to margin contraction even with revenue growth → significant tonal shift; flag prominently.

If guidance lacks the data needed (e.g., Adj OI not guided, or revenue is the only guided line), note "forward IOMA not computable — [reason]" rather than fabricating an estimate.

##### Full-year guidance (if disclosed)

If management gives FY guidance, build a parallel table including a column for the **prior quarter's FY guide midpoint** so you can immediately see whether FY guidance was raised, lowered, narrowed, or maintained this quarter.

| Metric | FY Guide Low | FY Guide High | Midpoint | Prior FY Actual | Implied YoY Δ% (Midpoint) | Prior Quarter's FY Guide Midpoint | Δ vs. Prior Guide |
|---|---|---|---|---|---|---|---|
| Revenue | | | | | | | |
| Adjusted operating income | | | | | | | |
| Adjusted EBITDA | | | | | | | |
| Adjusted EPS | | | | | | | |
| Capex | | | | | | | |
| Free cash flow | | | | | | | |

Compute **Forward FY IOMA** = (Guided FY Adj OI midpoint − Prior FY Adj OI) ÷ (Guided FY Revenue midpoint − Prior FY Revenue), interpreted the same way as the next-quarter version.

##### Qualitative read

- **Direction:** raised, lowered, narrowed, or maintained vs. the prior quarter's guide? (Headline read; cross-reference the prior-guide column.)
- **Vs. consensus:** if consensus estimates are available or mentioned in source materials, note where guidance midpoints land vs. consensus. **Beat-and-raise quality:** if the company beats by $X but only raises FY by $Y where Y < X, that's a conservative reset; raising by ≥ the beat signals genuine acceleration; raising by less than half the beat is a yellow flag worth calling out.
- **Tone:** confident, cautious, or non-committal? Watch for hedging language ("expect to see," "anticipate," "depending on macro," "subject to," "if conditions persist") vs. confident language ("will achieve," "raising our outlook," "we are committed to," "have line of sight").
- **Scenario / sensitivity caveats:** FX assumptions, segment-specific risks, macro contingencies, regulatory dependencies, or one-time tailwinds the guide explicitly bakes in.

#### 3f. Balance Sheet (YoY)

Compare each line item to the **same quarter in the prior year** (not sequential — most balance sheet items are seasonal). Pull from the 10-Q balance sheet or earnings supplemental tables. If a line item is not disclosed or not material for the company, mark "n/a" rather than leaving blank.

| Item | This Quarter | Prior-Year Quarter | YoY Δ$ | YoY Δ% | Read |
|---|---|---|---|---|---|
| Cash & cash equivalents | | | | | |
| Short-term investments | | | | | |
| Long-term investments | | | | | |
| Accounts receivable | | | | | |
| Inventory | | | | | |
| Property, plant & equipment (net) | | | | | |
| Accounts payable | | | | | |
| Short-term debt (incl. current portion of LT debt) | | | | | |
| Long-term debt | | | | | |
| Total debt | | | | | |
| Net debt (total debt − cash − ST investments) | | | | | |

**Read guidance:**
- **Liquidity (cash + ST/LT investments):** Building YoY alongside flat/declining debt = strengthening; drawdown alongside flat debt = weakening unless explained by capex or working-capital build for growth.
- **Receivables:** Growing materially faster than revenue = collection slippage or longer-dated customer mix; flag.
- **Inventory:** Growing faster than revenue = potential demand softness or sourcing front-run; flag and look for management explanation. Growing slower than revenue = healthy turn acceleration.
- **PP&E:** Track YoY change against capex run-rate to spot capacity additions, divestitures, or impairments.
- **Payables:** Growing faster than COGS = working-capital tailwind / supplier-stretch; growing slower = drag.
- **Net debt:** The headline read for deleveraging progress. YoY decline = strengthening; rise = weakening unless tied to a refinancing that lowers cash interest cost or accretive M&A — flag the trade in either case.

In 1–2 sentences, score the balance sheet as **strengthening / stable / weakening** YoY based on the combined read.

#### 3f-2. Inventory Breakdown (required)

Sourced per the required-disclosure rule at the top of Step 3. The prior-quarter column is there because composition moves faster than the YoY view shows.

| Item | This Quarter | Prior-Year Quarter | YoY Δ% | Prior Quarter | Source |
|---|---|---|---|---|---|
| Raw materials | | | | | |
| Work in process | | | | | |
| Finished goods | | | | | |
| **Total inventory** (ties to 3f) | | | | | |
| Inventory write-downs / reserve charges in the period (and reversals, or sales of written-down stock) | | | | | |
| Days of inventory (inventory ÷ annualized cost of revenue × 365) | | | | | |

Use the company's own categories where they differ (e.g. homes in renovation / listed / under contract). Where only one total is given (most retailers), the composition rows read "not disclosed". Purchase commitments for inventory are in 3f-3.

**Reads:**
- **Finished goods growing faster than revenue** — demand softer than the build plan, or channel fill; look for management's explanation.
- **Raw materials and work in process growing ahead of finished goods** — a build ahead of a ramp, or strategic component pre-buys; tie to the guidance in 3e.
- **Write-downs** — a charge depresses gross margin now, and later sales of written-down stock lift it. Quantify both and note the effect in 3b.
- **Days of inventory** — the trend against the prior year and the prior quarter; pair it with the 3f payables read.

No inventory: keep the heading and write one line (e.g. "No inventory — software / financial company").

#### 3f-3. Commitments & Off-Balance-Sheet (required)

Sourced per the required-disclosure rule at the top of Step 3. Obligations that are signed but not yet on the balance sheet.

| Item | This Period | Prior Quarter | Prior-Year Period | Source |
|---|---|---|---|---|
| Non-cancellable purchase obligations — total, and the part due within 12 months | | | | |
| Capacity reservations, supplier prepayments and deposits paid | | | | |
| Take-or-pay and minimum-volume contracts | | | | |
| Leases signed but not yet commenced — $ and lease terms | | | | |
| Operating and finance lease liabilities on the balance sheet | | | | |
| Variable interest entities, guarantees, unconsolidated financing or project vehicles | | | | |

**Reads:**
- **Commitments due within 12 months against the capex and cost-of-revenue run-rate** — well above it means spending is about to step up, or guidance is light.
- **Leases not yet commenced** — capacity that is committed before it reaches the balance sheet. A step-up is a forward capex signal, for the company and for its suppliers.
- **Prepayments and reservations paid** — the company is securing scarce supply. It is also exposure if demand turns.
- **Off-balance-sheet vehicles** — who carries the debt, who guarantees it, and what would bring it back onto the balance sheet.

#### 3f-4. Debt Detail (required)

Sourced per the required-disclosure rule at the top of Step 3. The totals are in 3f; this is the structure behind them.

| Item | This Period | Prior Quarter | Latest Fiscal Year (10-K) | Source |
|---|---|---|---|---|
| Maturity schedule — by year for the next five years, then thereafter | | | | |
| Fixed vs floating mix; weighted-average interest rate | | | | |
| Issued and repaid in the period, and after quarter-end | | | | |
| Covenants — which ones, and the headroom where given | | | | |
| Undrawn committed facilities; commercial paper outstanding | | | | |
| Convertible debt — conversion price and shares underlying | | | | |

**Reads:**
- **Maturities in the next 24 months against liquidity plus free cash flow** — covered, or dependent on refinancing.
- **Refinancing cost** — maturing coupons against current market rates; the interest-expense step-up this implies.
- **Covenant headroom narrowing** — flag before it binds.
- **Convertibles** — carry the underlying shares into the 3g-3 dilution read.

No debt: keep the heading and write "No debt outstanding", with any undrawn facility.

#### 3g. Cash Flow Statement (YoY)

Compare same-period vs. prior year (quarter or YTD — note which). The goal is to (a) decompose the YoY change in operating cash flow, (b) isolate one-time items, (c) separate real capex from financial-instrument flows, and (d) lay out capital allocation.

##### Operating cash flow and major drivers

| Item | This Period | Prior-Year Period | YoY Δ$ |
|---|---|---|---|
| **Cash flow from operations** | | | |
| ↳ Net income | | | |
| ↳ Depreciation & amortization (add-back) | | | |
| ↳ Stock-based compensation (add-back) | | | |
| ↳ Working capital changes (net) | | | |
| ↳ Other material non-cash items | | | |

After the table, in 2–4 sentences, identify the **2–3 largest drivers** of the YoY change in operating cash flow. Common drivers: working-capital swings (inventory build/release, AR collections, AP stretch), deferred-revenue moves, tax payments/refunds, and one-time settlements.

**One-time items watch:** Flag any large discrete cash items that distort the YoY comparison — litigation settlements, restructuring cash payments, large tax payments or refunds, asset-sale gains/losses (cash portion), or insurance recoveries. Quantify if disclosed.

**Add-back composition note:** SBC and D&A both flow through OCF as add-backs but represent very different things — SBC is real economic cost being excluded from cash measurement, D&A is non-cash by nature. Track YoY direction of each:
- **SBC growing faster than revenue** = increasing dilution per dollar of growth; flag in conjunction with share-count change.
- **D&A growth** = capex catch-up or recent acquisition amortization; cross-check against PP&E and intangibles balances in 3f.

##### Capex and free cash flow

| Item | This Period | Prior-Year Period | YoY Δ$ |
|---|---|---|---|
| Capex — purchases of PP&E | | | |
| Capitalized software / capitalized R&D (if disclosed) | | | |
| **Total operating capex** | | | |
| **Free cash flow (OCF − total operating capex)** | | | |
| FCF margin (FCF / revenue) | | | |

**Important exclusions from capex:** Purchases and sales of marketable securities, short-term investments, treasury bills, and other financial instruments are NOT capex — they represent treasury management, not capacity investment. Strip them out before computing FCF even though they sit in the investing section.

Also exclude from "capex" but flag separately if material:
- **Acquisitions** (cash, net of cash acquired)
- **Strategic investments / equity stakes**

##### Capital allocation (financing activities)

| Item | This Period | Prior-Year Period | YoY Δ$ |
|---|---|---|---|
| Share repurchases | | | |
| Dividends paid | | | |
| Debt issuance (gross proceeds) | | | |
| Debt repayment / redemption | | | |
| **Net debt issuance / (repayment)** | | | |

Commentary to add:
- **Buyback program** — new authorization, pace acceleration, or pause? Compare quarterly buyback run-rate to authorization size remaining.
- **Dividend** — raise, cut, special dividend, or initiation?
- **Refinancing trades** — new issuance paired with redemption: note the rate / maturity trade.
- **Equity issuance** (ATM, follow-on, convert) — flag if any, with size and use of proceeds.

##### Diluted share count (YoY)

The net effect of buybacks vs. SBC and any other issuance shows up here. Pull weighted-average share counts from the income statement (same period vs prior-year same period).

| Item | This Period | Prior-Year Period | YoY Δ | YoY Δ% |
|---|---|---|---|---|
| Diluted weighted-avg shares outstanding | | | | |
| Basic weighted-avg shares outstanding | | | | |

**Read:**
- **Down YoY** = buybacks more than offset SBC and any other dilution → real per-share return to shareholders.
- **Flat YoY** = buybacks roughly offsetting dilution → "treadmill"; capital is being recycled to employees rather than returned to shareholders.
- **Up YoY** = net dilution; either no buyback program, or SBC plus any secondary / convert / acquisition-related issuance is overwhelming repurchases.

Cross-check against the buyback dollar spend above: if buyback $ is meaningful but share count is still flat or up, the dilution rate from SBC and other issuance is exceeding the repurchase yield — flag the gap explicitly.

##### Forward share-count guide (if disclosed)

Some companies telegraph an end-of-FY (or end-of-period) diluted share count target — either directly, or implied via EPS and net-income guidance. Capture this as a forward dilution guide; it's the cleanest signal of what management expects net buyback / SBC dynamics to look like through year-end.

| Item | Current | FY-End Guide | Implied Δ from Current | Implied Δ% | Prior Quarter's Guide for Same FY End |
|---|---|---|---|---|---|
| Diluted weighted-avg shares (FY end) | | | | | |
| Implied net dilution / (anti-dilution) rate (annualized) | — | | — | | — |

**Read:**
- **FY-end guide implies further share-count reduction** = buyback pace expected to outpace SBC through year-end; thesis-positive for per-share metrics.
- **FY-end guide implies share count roughly flat** = dilution treadmill expected to continue.
- **FY-end guide implies share count growth** = net dilution baked into the plan; check whether driven by continued SBC, a planned acquisition (stock consideration), a convertible bond dilution event, or a known secondary / ATM.

**Track changes vs. prior guide:** If the FY-end target was raised vs. last quarter's guide, dilution is running hotter than expected or buyback pace has slowed — flag. If lowered, repurchase pace is ahead of plan. Either direction is a meaningful signal even when the absolute number is small.

**If share count is not explicitly guided** but EPS and net income (or operating income with a tax-rate guide) are, back into an implied diluted share count: `implied shares ≈ guided net income / guided EPS`. Mark this as a derived figure rather than a direct disclosure, and note the assumption used.

In 1–2 sentences, characterize the period's capital allocation posture (returning cash to shareholders / reinvesting / deleveraging / refinancing / accumulating cash) — and whether the trailing YoY share count change AND the forward FY-end share-count guide are consistent with that posture.

#### 3g-2. Cash Flow Detail (required)

Sourced per the required-disclosure rule at the top of Step 3. Releases often condense the cash-flow statement or leave it out. From the full statement, add the lines the 3g tables lack:

| Item | This Period | Prior-Year Period | YoY Δ$ | Source |
|---|---|---|---|---|
| Working-capital lines — each one (receivables, inventory, payables, accrued liabilities, deferred revenue, other) | | | | |
| Principal repayments of finance leases and other financing obligations | | | | |
| Assets acquired under finance leases and other non-cash investing or financing activity | | | | |
| Capital expenditure incurred but not yet paid (in payables) | | | | |
| Cash interest paid; cash taxes paid | | | | |
| **Free cash flow after finance-lease principal** (3g free cash flow − principal repayments above) | | | | |
| **Lease-adjusted capital formation** (3g total operating capex + assets acquired under finance leases) | | | | |

A 10-Q cash-flow statement is year-to-date. Derive the quarter as this year-to-date figure minus the prior quarter's, and label it derived.

**Reads:**
- **Finance leases** — when leases fund a rising share of the asset base, free cash flow defined as operating cash flow minus capex overstates what is left. State the gap between the company's figure and the after-lease figure, and its direction.
- **Working capital** — name the line that drove the swing, and say whether it is timing or structural.
- **Unpaid capex** — a rising balance means cash capex understates the build and the cash goes out in coming quarters.

Where a module owns a fuller bridge (e.g. `amzn-analyst-trackers.md` T6), that bridge is the home.

#### 3g-3. Shares, Dilution & Buybacks (required)

Sourced per the required-disclosure rule at the top of Step 3. The 3g share-count table uses weighted averages; this block uses actual shares, from the statement of shareholders' equity.

**Share roll-forward for the quarter:**

| Item | Shares | Source |
|---|---|---|
| Shares outstanding — start of quarter | | |
| + Issued under equity compensation (vesting, exercises, employee purchase plan) | | |
| + Issued for offerings, at-the-market sales, acquisitions, conversions | | |
| − Repurchased (and shares withheld for taxes, if shown) | | |
| Shares outstanding — end of quarter | | |
| **Net change in the quarter** — shares, %, and annualized % | | |
| **Gross dilution before buybacks** — %, and annualized % | | |

**Check against Yi's dilution assumption.** Compare the annualized net change and the gross dilution rate with the dilution Yi assumes for the company — in the company module, in his valuation for it, or as he states in the conversation. Say whether the quarter ran above, at or below the assumption, and by how much. If no assumption is on file, give the actual rates and say that none is on file; never supply one.

**Stock compensation still to come:**

| Item | This Period | Prior-Year Period | Source |
|---|---|---|---|
| Unrecognized compensation cost | | | |
| Weighted-average period over which it will be recognized | | | |
| Implied forward annual stock compensation (unrecognized cost ÷ period) | | | |
| Awards outstanding and granted in the period (RSUs, PSUs, options) | | | |
| Shares excluded from diluted EPS as anti-dilutive | | | |

**Buyback table, by month:**

| Month | Shares bought | Average price paid | $ spent | Month's share-price range (market data) | Authorization remaining |
|---|---|---|---|---|---|

**Reads:**
- **Net vs gross** — how much of the buyback only offsets issuance to employees.
- **Forward stock compensation** — the implied run-rate against the current expense: rising means dilution pressure ahead even if this quarter looked clean.
- **Anti-dilutive shares** — shares that enter the diluted count once the company is profitable or the share price clears the strike. Add convertible shares from 3f-4.
- **Buyback timing** — average price paid against each month's range: buying into weakness, or buying at highs.

No buyback in the period: one line.

#### 3h. Language Shifts vs. Prior Quarters

The Condensed Source Appendix (Step 6) already carries the prepared remarks and every Q&A exchange, so this section does **not** summarize themes, remarks or analyst questions. Its only job is the comparison the appendix cannot make on its own: **how management's language changed versus prior quarters.**

**Baseline.** Compare against the prior quarter's transcript, or the prior report in the company folder (its appendix if it has one). Reach back 2–4 quarters for a framing with a longer history. If no prior-quarter material is in hand, write "Language-shift read not possible — no prior-quarter transcript or report available" and move on; never substitute a summary of this quarter's commentary.

**What counts as a shift:**
- **Tone direction** — more cautious, more confident, or unchanged. Cite the hedging language ("expect to see," "anticipate," "depending on macro," "subject to," "if conditions persist") or confident language ("will achieve," "raising our outlook," "we are committed to," "have line of sight") that moved.
- **Reworded framings** of demand, pricing, competition, margins, capacity, capital allocation or a strategic initiative — e.g., "ahead of schedule" → "on track", "capacity-constrained" → "balanced", a headwind once called "temporary" that no longer is.
- **New and dropped topics** — themes, named initiatives, products or risks that appeared for the first time, or that disappeared after featuring in prior calls.
- **New and dropped metrics** — KPIs management started citing, stopped citing, or now gives without a number ("record" with no figure). A dropped metric is a signal in itself.
- **Emphasis shifts** — a topic that moved materially up or down in management's airtime, or that a different executive now carries.

**Format:** one compact table, then a 1–2 sentence net read.

| Topic | Prior wording (quarter) | This quarter's wording | Read |
|---|---|---|---|

Quote old and new wording where the words themselves carry the signal. Only shifts go in the table — unchanged messaging, figures and Q&A content stay out (they live in the appendix and the analytical sections). If nothing moved materially, say so in one line.

**Single-home:** guidance tone for the current quarter stays in 3e's qualitative read — cite it here rather than repeating it. Where a company module keeps its own language, doctrine or re-framing log, render each shift once — in that log or here — and cross-reference the other.

*(3i, Stock Reaction Context, was retired on 2026-10-30. Section 3j keeps its letter so that module references to "core 3j" stay valid.)*

---

#### 3j. Miscellaneous & Other Watch Items (catch-all)

Companies surface material items in earnings disclosures and calls that don't fit neatly into the revenue / margin / segment / guidance / balance-sheet / cash-flow / commentary buckets above. **This section is the catch-all** — its job is to make sure nothing material slips through gaps in the structured framework.

Approach this section as a deliberate sweep, not as a checklist. Walk through the press release, the supplemental tables, the 8-K exhibits, the prepared remarks, and the analyst Q&A one more time, and pull anything that's:
- **Material** to the thesis or the next 1–4 quarters
- **Not already covered** in sections 3a–3h
- **Worth flagging** even if not yet quantifiable

The categories below are common buckets where catch-all items typically arise. Use them as prompts to scan against, not as a prescription. If management surfaces something this quarter that fits none of these categories, capture it anyway — the choice of what they highlighted is itself signal.

##### Common categories of catch-all items

- **M&A and divestitures** — announced deals, closings, integration milestones, walk-aways, divestiture proceeds, deal-related charges. If material, separately note purchase price, expected close, financing structure (cash vs. stock vs. debt), and any disclosed dilution or accretion math.
- **Regulatory, legal, and policy developments** — pending or new investigations, settlements, consent decrees, antitrust matters, tax disputes, lawsuits with material financial exposure, regulatory rule changes affecting the business, government contract awards or losses.
- **Restructuring, reorganization, and headcount actions** — layoffs (size and expected charges), facility closures, segment realignments, organizational restructurings. Note the cash vs. non-cash split of charges and the expected savings run-rate.
- **Accounting changes and restatements** — adoption of new standards, changes in revenue-recognition methodology, useful-life or estimate changes (e.g., paying-user-life assumptions, server depreciable-life changes), restatements of prior periods, auditor changes, material weaknesses or remediations.
- **Subsequent events and post-quarter disclosures** — anything material that occurred between quarter-end and the report date (typically disclosed in a separate "subsequent events" footnote in the 10-Q/10-K, or surfaced in prepared remarks). Acquisitions announced post-quarter, financing transactions, large customer wins/losses, executive departures.
- **Executive and board changes** — CEO / CFO / division-head transitions, board additions or departures, succession-plan disclosures. Even when not financially material, leadership transitions often signal strategic shifts.
- **Currency, tax, and below-the-line items** — material FX impacts on YoY comparisons (note constant-currency growth where disclosed), unusual tax items (one-time true-ups, jurisdiction shifts, deferred-tax adjustments, R&D credit items), pension or OPEB mark-to-market, gains/losses on minority equity stakes carried at fair value, mark-to-market on non-marketable strategic investments.
- **Macro and geographic exposure changes** — newly disclosed country / region risk (sanctions, regulatory changes, demand shifts), changes in geographic revenue mix, shifts in disclosed currency exposure, customer-concentration changes by geography.
- **Major customer dynamics** — gain or loss of large customers, contract renewals / non-renewals, large multi-year deal signings. The concentration figures themselves live in 3d-2.
- **Supply chain, sourcing, and procurement** — disclosed supply constraints, supplier concentration, inventory pre-builds against tariff or sourcing risk, cost-input changes (commodity, labor, freight), tariff exposure quantification.
- **ESG, governance, or reputational items** — only if material and disclosed (data breaches, safety incidents, governance disputes, activist involvement, proxy fight outcomes). Avoid commenting unless the company itself surfaced it or it's clearly material.
- **Anything material from analyst Q&A not already captured** — sometimes the most important quarter-defining exchanges happen in Q&A rather than prepared remarks. If an analyst question yielded a meaningful disclosure (or a meaningful refusal to disclose), capture it here even if the topic is awkward to fit elsewhere.

##### Output guidance

Keep this section terse. For each item, write:
- **What it is** (1 sentence)
- **Why it matters** (1 sentence on thesis impact or directional read)
- **Quantification if disclosed** (numbers, dates, expected timing)
- **Flag for follow-up** if it warrants tracking in coming quarters

If nothing material is captured this quarter, write "Nothing material beyond what's covered in 3a–3h this quarter" and move on. Do not pad this section with restated points from earlier sections — its value is precisely in catching what would otherwise be missed.

#### 3j-2. Legal, Related-Party & Subsequent-Event Notes (required)

Sourced per the required-disclosure rule at the top of Step 3. 3j keeps what surfaced in the release and on the call; the figures from the filing notes live here.

| Item | This Period | Prior Filing | Source |
|---|---|---|---|
| Litigation and contingencies — amount accrued, any "reasonably possible" loss range, new or changed matters | | | |
| Related-party transactions — counterparty, nature, amount | | | |
| Subsequent events — every item the note lists | | | |

A row with nothing to report says so with its source (e.g. "No related-party transactions disclosed — 10-Q").

**Reads:**
- **Accruals and loss ranges** — a range appearing or widening means management now sees a loss as more likely; compare with what was said on the call.
- **Related parties** — new or growing dealings with directors, officers, large holders or affiliates, and whether the terms are described.
- **Subsequent events** — mark which were already known from the call and which are new.

---

### Step 4 — Bottom Line

End with a 3–5 sentence synthesis:
- Was this a good quarter overall?
- What's the most important takeaway for the investment thesis?
- What are 1–2 things to watch in coming quarters?

If the company module loaded in Step 5 defines its own Bottom Line (e.g. `mu.md` M11), write that version here instead — one bottom line per report (see the single-home rule in Step 5).

---

## Output Format

**Deliverable: a single self-contained HTML file, saved inside the company's own folder.** The final report must be an `.html` file saved into the **per-ticker subfolder** within the user's workspace (e.g. `<workspace>/GOOG/GOOG_Q1_2026_Earnings_Analysis.html`, not at the workspace root). Markdown is the intermediate authoring format, but the user-facing deliverable is always an HTML file and it always lives next to the source documents for that company.

Structure of the report itself:

- If Yi's thesis notes are on file, open with the **Thesis Check** (`modules/thesis.md` TH-5), above the Step 0 document check and everything else
- Then **Company Context** (2–3 sentences)
- Then the **Scorecard table**
- Then the **Operating Trend Charts** (Step 2b), directly after the scorecard
- Then **Detailed Sections** (3a–3h, then 3j; 3i is retired) with clear headers — 3c renders IOMA, ROIC and Burry's ROIC (3c-2b) together as the key return metrics; the ten required disclosure blocks (3a-2, 3b-2, 3d-2, 3d-3, 3f-2, 3f-3, 3f-4, 3g-2, 3g-3, 3j-2) render in every report, each after its parent section
- Then **Bottom Line**
- Then any industry / company / valuation module sections (per Step 5)
- End with the **Condensed Source Appendix** (Step 6) — always the last section of the report
- Use tables where data is comparative (segments, guidance)
- Be concise within sections — prioritize insight over exhaustive description. The one deliberate exception is the Condensed Source Appendix, which is long by design (see Step 6)

### How to produce the HTML

1. **Identify the per-ticker folder.** The user's workspace typically already contains a subfolder named after the ticker (e.g. `GOOG/`, `META/`, `MSFT/`) holding that company's source PDFs. The output HTML and any intermediate markdown belong inside that subfolder. If a per-ticker folder does not exist for the company, create one (`mkdir -p <workspace>/<TICKER>/`) before saving.

2. Author the full report as a markdown file inside the per-ticker folder (e.g. `<workspace>/GOOG/GOOG_Q1_2026_Earnings_Analysis.md`) — this is your working draft and lets you edit iteratively. Insert the Step 2b chart block (the `--md` output of `scripts/trend_charts.py`) under the 2b heading; pandoc passes the raw-HTML fence through untouched.

3. **Replace signal tokens with HTML badge spans before conversion.** In the scorecard table (Step 2), the source markdown should use plain text tokens like `[+]` / `[~]` / `[-]`, or words like `Beat` / `In-line` / `Miss`. Before piping to pandoc, replace those tokens with inline HTML spans so they render as color-coded pill badges in the final HTML:

   - `[+]` or `Beat` → `<span class="badge-pos">Beat</span>` (green)
   - `[~]` or `In-line` → `<span class="badge-mid">In-line</span>` (amber)
   - `[-]` or `Miss` → `<span class="badge-neg">Miss</span>` (red)
   - `context only` or `n/a` → `<span class="badge-neu">—</span>` (neutral grey)

4. Convert markdown to HTML using `pandoc` with the standalone flag and an embedded CSS header, writing the HTML into the **same per-ticker folder**:

   ```bash
   pandoc <workspace>/<TICKER>/INPUT.md \
     -o <workspace>/<TICKER>/OUTPUT.html \
     --standalone \
     --toc --toc-depth=2 \
     --metadata title="<TICKER> <PERIOD> Earnings Analysis" \
     -H /tmp/earnings_style.html
   ```

   Where `/tmp/earnings_style.html` is a header-include file containing the `<style>` block from step 5 below. Alternatively pass the CSS inline via `--include-in-header=<file>` or as a heredoc.

5. **Required HTML features (bake these into the CSS / template):**

   - **Self-contained single file** — embed all CSS inline via `<style>` in the document head. **No** external stylesheets, **no** CDN dependencies. The file must open and render correctly fully offline. Pandoc's `--standalone` flag handles the wrapper; the `-H` header-include carries the CSS.
   - **Sticky table of contents with anchor links** — pandoc's `--toc --toc-depth=2` generates a navigable TOC. Style it so it sticks to the left side at desktop widths (`position: sticky; top: 1rem;` inside a left column) and collapses to a top section at narrow widths. Each TOC entry is an anchor link to the corresponding section.
   - **Color-coded signal badges** — the `.badge-pos` / `.badge-mid` / `.badge-neg` / `.badge-neu` classes render as small rounded pills with appropriate background colors. Use accessible color contrast (e.g. dark text on light-tinted backgrounds, or white text on saturated backgrounds).

6. **Standard CSS to embed** (minimum):

   - Body width capped around 1100–1200px, centered, with comfortable line-height (~1.6) and a clean sans-serif system font stack (e.g. `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`)
   - Two-column layout at viewport widths ≥ 1000px: left sticky TOC (~220px wide), right main content. Single column on narrower widths.
   - Table styling — full-width comparative tables with light row striping, subtle borders, padding ~6px 10px per cell, and aligned numeric columns (`text-align: right` for $, %, and bps columns)
   - Section headings (`h1` / `h2` / `h3`) with a clear hierarchy. Add `scroll-margin-top` so anchor-link jumps don't hide headings under the TOC bar.
   - Signal badge classes — small rounded pill, padding `2px 8px`, bold weight, with:
     - `.badge-pos` — green background (`#d4edda`) with dark green text (`#155724`)
     - `.badge-mid` — amber background (`#fff3cd`) with dark amber text (`#856404`)
     - `.badge-neg` — red background (`#f8d7da`) with dark red text (`#721c24`)
     - `.badge-neu` — light grey background (`#e9ecef`) with dark grey text (`#495057`)
   - Code blocks and inline code use a monospace stack with a subtle background tint

   A minimum working header-include can be assembled inline at conversion time; check the rendered HTML opens cleanly in a browser before sharing.

7. **Strip or replace any other emoji.** The point of HTML output is precise color control via CSS — render signals as badges (above), not as emoji 🟢🟡🔴. Replace any other emoji with text equivalents or HTML entities.

8. Save the HTML as the final deliverable inside the per-ticker folder. The intermediate markdown file may be retained alongside it for future edits, but the HTML is the file the user is shown.

9. Share with the user via `present_files` pointing at the HTML (inside the per-ticker folder), not the markdown.

**Naming convention:** `<TICKER>_<PERIOD>_Earnings_Analysis.html` (e.g. `GOOG_Q1_2026_Earnings_Analysis.html`). Both the markdown intermediate and the HTML should follow this pattern so the analysis sits next to its source documents and is easy to find.

---

## Step 5 — Industry & Company Module

After completing the core analysis, check whether a specialized module applies.

### How to identify the industry
Use the company name, ticker, or document content to classify the industry. If ambiguous, use the largest revenue segment.

### Industry modules (read the relevant file before proceeding)

| Industry | Trigger keywords / examples | Module file |
|---|---|---|
| Telecom (service providers / operators only — **not** network-equipment vendors such as Nokia or Ericsson, whose releases also mention 5G and spectrum; a vendor with a company module never loads `telecom.md`) | wireless, postpaid, ARPU, fiber, FWA, spectrum, 5G | `modules/telecom.md` |
| Foundation-model labs (independent model developers whose P&L is the model business — API / open-platform revenue, model-based products, R&D paid mostly in compute; **not** platform companies that own a model inside a larger business, which use their own modules, `cloud.md` and `ai-buildout.md`). Loaded by `zhipu.md` and `minimax.md`; a listed lab with no company module loads it alone. Standard mode, not pre-revenue — the module adapts IOMA, ROIC, cash burn and valuation for loss-makers | token, API, MaaS, open platform, large model, foundation model, ARR run-rate, inference, compute service fees | `modules/model-lab.md` |

### Company-specific modules (read if the company matches)

| Company | Ticker | Module file |
|---|---|---|
| Aehr Test Systems (order-book and customer-pipeline tracker: backlog roll-forward and guide coverage; prospect stage ladder from evaluation to repeat production orders, with stall and disclosure-fade rules; order ledger and tiered win crediting — award / PO / revenue / repeat; three standing trackers every print — consumables vs equipment sales, customer concentration and diversification, and capacity vs orders with a SUFFICIENT / TIGHT / CONSTRAINED verdict; fiscal year-end moved to late June from FY27, so YoY comparisons are calendar-shifted — see the Definitions table) | AEHR | `modules/aehr.md` |
| Airbnb (marketplace KPI stack plus a peer benchmark vs Booking Holdings and Expedia right after take rate: eight-metric panel, marketing efficiency / IOMA / FCF, guide gap, five-quarter growth-gap charts, regional, direct / app / loyalty, AI distribution, relative valuation — fetch the same-quarter BKNG and EXPE releases (plus the EXPE presentation) or ask Yi; see ABNB2a) | ABNB | `modules/abnb.md` |
| Affirm Holdings | AFRM | `modules/afrm.md` |
| Alphabet | GOOGL / GOOG | `modules/googl.md` |
| Amazon | AMZN | `modules/amzn.md` (also loads `modules/amzn-analyst-trackers.md`) |
| AppLovin | APP | `modules/app.md` |
| AT&T (rewritten Dec 2026 for the 2026 segment structure — Advanced Connectivity with Consumer / Business splits, Legacy copper run-off, Latin America held for sale; AC scoreboard with the D&A share of operating-income growth and segment IOMA; wireless and home-internet rows on telecom T1–T7 with a volume-and-price verdict; Legacy cost-out ratio and copper decommissioning ladder; leverage, FCF, buybacks-vs-FCF and an asset-proceeds ledger; portfolio and spectrum ledger (EchoStar, fiber JV, Mexico sale); IOMA (Adj OI) with IOMA (Adj EBITDA) beside it; full-year / multi-year guider; competitive table vs Verizon and T-Mobile — fetch their same-quarter releases or label stale, see A8; also loads `modules/telecom.md`; A11 replaces core Step 4 and T9) | T | `modules/att.md` |
| Aurora Innovation (**pre-revenue mode** — also loads `modules/prerev.md`; driverless-trucking tracker: capability and operating-domain ladder, fleet ramp ledger — built vs in operation vs dated targets, TaaS fleet allocation and DaaS MOU conversion, OEM / hardware partner stages, cash use against the fleet build; the must-have is the shareholder letter (8-K Ex. 99.1); cross-read vs Kodiak AI — fetch or ask Yi for the same-quarter release, see AU7) | AUR | `modules/aur.md` |
| Birkenstock Holding (six proposed pillars pending Yi's pruning review: growth vs capacity — tests management's "supply, not demand" claim against units vs ASP, inventory build and the plant ramp, SUPPLY-CONSTRAINED / BALANCED / DEMAND-LIMITED; brand heat and full price — partner sell-out, existing-door growth, EARNED / ALLOCATED / SOFTENING; DTC and owned-retail rollout; closed-toe and APAC broadening, with distributor conversions stripped from like-for-like; margin quality — price recovery against FX and tariffs, graded on adjusted figures as reported, never on management's "ex FX" margins; capital and ownership — leverage, buybacks from L Catterton, overhang; three-year plan tracker (13–15% cc, 30%+ adjusted EBITDA margin) and claim ledger vs Deckers (`deck.md`), Crocs and channel partners — see BIRK8a; foreign private issuer, IFRS, euros, fiscal year to Sep 30 — the must-have is the 6-K Ex. 99.1 press release, and the annual blocks and segment adjusted EBITDA come from the **20-F** (no 10-Q); "IOMA (Adj EBIT, derived)" = adjusted EBITDA − D&A, with IOMA (Adj EBITDA) beside it — IFRS 16 puts rent below EBITDA; ROIC with an ex-buyout-intangibles memo row) | BIRK | `modules/birk.md` |
| Broadcom | AVGO | `modules/avgo.md` |
| Carvana | CVNA | `modules/cvna.md` |
| Chime Financial | CHME | `modules/chime.md` |
| Coherent Corp. (photonics tracker on Yi's six priorities: CPO / NPO / PhotonLink adoption on an A0–A5 stage ladder with a slip log; end-market scoreboard — Datacenter, Communications (scale-across vs telecom), Industrial and its sub-markets — with segment profit and segment IOMA from the 10-Q; supply tightness — InP output index, 6-inch sites, internal / external mix, substrates, inventory read and a CONSTRAINED / TIGHT / BALANCED / EASING verdict; LTA ledger that classifies each headline as binding minimum, forecast or capacity right and traces up-front payments to contract liabilities; transceiver engine with a growth-vs-capacity lag test; product roadmap ledger; complements: funding chain (capex, self-funding and co-funding ratios, usable liquidity vs headline cash), gross-margin bridge to the 45% target, targets ledger with required-pace math, claim-check cross-examination vs Lumentum, InnoLight and Eoptolink plus the copper cross-read — fetch or ask Yi for same-quarter peer prints, see CO10a; grade growth pro forma (two divestitures); fiscal year ends June 30; **needs the 10-Q** for segment profit, contract liabilities and debt facilities — the release has none of them) | COHR | `modules/cohr.md` |
| Deckers Brands (brand-by-brand tracker on Yi's three priorities: HOKA and UGG net sales growth with a growth-quality verdict — earned / channel-led or sell-in-led / slowing — including UGG's September-quarter sell-in → December-quarter sell-through test; HOKA and UGG segment income from operations with a per-brand margin bridge, marketing productivity and segment IOMA; Other brands (Teva) health ladder on a like-for-like basis; strip IEEPA tariff refunds — booked inside segment cost of sales — before grading any margin, operating income or guidance change; IOMA on GAAP operating income (no adjusted OI) with an ex-refund variant; ROIC on trailing twelve months; needs the 10-Q / 10-K segment note — the release carries brand net sales only; cross-examines attributions vs DICK'S and On, plus Academy / JD / Nike / Birkenstock — fetch or ask Yi for same-quarter peer prints; see DECK7a) | DECK | `modules/deck.md` |
| DICK'S Sporting Goods (two-business tracker: core DICK'S intact + Foot Locker inflection stage ladder; cross-examines attributions vs Academy / JD North America / Nike — fetch or ask Yi for same-quarter peer prints; see DKS7a) | DKS | `modules/dks.md` |
| Duolingo | DUOL | `modules/duol.md` |
| GRAIL (**transitional mode** — also loads `modules/prerev.md`; multi-cancer early detection test tracker: FDA approval and label ladder, Medicare and payer coverage ladder with coverage-start vs cash-out comparison, clinical-evidence ledger that records each primary endpoint first, volume × price × channel decomposition with a promotion claim test, per-test unit economics vs the long-term gross-margin range, burn vs ceiling and runway-wording log; read loss from operations, Adjusted EBITDA and cash burn — net loss carries a deferred-tax benefit, and gross loss carries acquisition amortization; IOMA on Adj EBITDA with incremental adjusted gross margin beside it; needs the 10-Q for cash flow — the release has no cash-flow statement) | GRAL | `modules/gral.md` |
| Klarna Group (BNPL-to-everyday-finance tracker, four pillars drawn from the Affirm and Chime modules: network growth and revenue per consumer; Fair Financing / card / membership shift with a product stage ladder; credit by product and cohort with growth-timing and offload-adjusted provision tests; TMD framework with comparability adjustments, U.S. vs ex-U.S. margin curve and drop-through; funding, loan sales and a fair-value classification switch watch; guidance credibility with basis-adjusted beats and a reframing log; claim ledger and Affirm cross-read — use the same-calendar-quarter Affirm release (Klarna Q3 = Affirm fiscal Q1) or ask Yi, see KL10; foreign private issuer — the must-have is the 6-K Ex. 99.2 earnings release, not the short Ex. 99.1 press release; IOMA on AOI with ΔTMD/ΔRevenue and drop-through beside it; ROE replaces ROIC per the 3c-2 financials exception) | KLAR | `modules/klar.md` |
| Kodiak AI (**pre-revenue mode** — also loads `modules/prerev.md`; driverless-trucking tracker: capability ladder by domain — industrial, public-highway long-haul, defense — with a launch-scope watch; customer-owned fleet and hours-per-truck tracker; order ledger that counts only binding orders with a delivery window; platform and upfit capacity; funding leads the bottom line — runway, financing-stance claim, warrants and redeemable preferred in the diluted bridge; net income not read (warrant fair-value swings); cross-read vs Aurora — fetch or ask Yi for the same-quarter shareholder letter, see KD7) | KDK | `modules/kdk.md` |
| lululemon athletica (reset tracker, six proposed pillars pending Yi's pruning review: Americas bottoming ladder A0–A4 on comps, full price and two-year stacks; the CEO's dated plan — footwear exit, SKU cuts, 30-week concepts, development-cycle targets — on a plan ladder with a slip log; China Mainland growth quality (PRODUCTIVE / STORE-LED / SLOWING, constant-dollar comps vs new stores); Rest of World and new markets; cost reset — gross-margin bridge ex refunds, corporate expense, inventory units, decremental margins; capital and governance — buybacks vs FCF, founder and activist agreements; strip IEEPA tariff refunds, proxy-contest costs and footwear-exit charges before grading anything; "IOMA (GAAP, ex one-time)" read as a decremental margin while revenue falls, with IOMA (Adj) beside it once adjusted figures exist; ROIC on TTM with a lease-adjusted memo row; **needs the 10-Q** for segment income — usually filed with the release; claim ledger vs Nike, Athleta, Amer, On, Anta / Li Ning and labelled data on Alo / Vuori — see LULU8a) | LULU | `modules/lulu.md` |
| Marvell Technology | MRVL | `modules/mrvl.md` |
| Meta Platforms (also needs the quarterly **earnings presentation** — a separate PDF on the IR site — for revenue by user geography and regional impressions / price per ad in M3; see the module's Document Set) | META | `modules/meta.md` |
| Microsoft | MSFT | `modules/msft.md` |
| Micron Technology | MU | `modules/mu.md` |
| MiniMax Group (model-lab tracker — also loads `modules/model-lab.md`; five proposed pillars: open-platform engine with run-rate conversion test, gross-margin recovery test by line and by half, consumer products (Talkie / Xingye / Hailuo) as a second leg that pays its way, multimodal frontier vs R&D cost, funding chain and the 2027 convertible; half-yearly reporter in US dollars — the must-have is the HKEXnews interim / annual results announcement plus a verbatim call transcript; IOMA on a derived adjusted operating loss with the loss-maker reading scale; ROIC n/m with frontier coverage and burn multiple in its place; cross-read vs Zhipu — fetch or ask Yi for the same-half announcement, see MM8) | 0100.HK | `modules/minimax.md` |
| Molina Healthcare | MOH | `modules/moh.md` |
| Netflix | NFLX | `modules/nflx.md` |
| Nokia (three-lens tracker: NVIDIA partnership / AI-RAN stage ladder, AI & Cloud optical + IP engine, mature Mobile Infrastructure health — plus a Huawei-replacement / trusted-vendor tracker (NK8); cross-examines attributions vs Ericsson / Ciena / Cisco–Arista — fetch or ask Yi for same-quarter peer prints; see NK5a; does **not** load `telecom.md`) | NOK / NOKIA.HE | `modules/nokia.md` |
| Nu Holdings (digital-bank earnings-quality and credit tracker: Managerial vs IFRS bridge with tax-equivalency gross-up, effective-tax-rate and FX decomposition of net-income growth; asset-quality method — seasonality, mix-adjusted delinquency, formation, coverage; non-recurring ledger for risk-adjusted NIM; AI adoption ledger — cost efficiency, underwriting seasoning clock, product stage ladder; Mexico / Nu US / Nu Global stage ladder; IOMA on pre-tax income, IFRS headline with managerial beside it; ROE replaces ROIC per the 3c-2 financials exception; needs the interim financial statements and Managerial P&L Reconciliation Report 6-Ks alongside the release; cross-examines vs Banco Central do Brasil credit data and Itaú / Bradesco / Santander Brasil / Inter / Mercado Pago — fetch or ask Yi for same-quarter peer prints; see NU13) | NU | `modules/nu.md` |
| Oklo (**pre-revenue mode** — also loads `modules/prerev.md`; advanced-nuclear tracker on six proposed pillars: first Aurora powerhouse at INL to startup on an A0–A7 ladder (DOE pilot gates, construction, first core, startup window history); licensing path from the DOE pilot to an NRC-licensed fleet, with Ohio as the first commercial site; fuel ladder F0–F5 by source (EBR-II HALEU, plutonium bridge, Centrus, recycling) and a fuel-vs-fleet test; power-customer ladder P0–P5 that separates funded reservations (Meta escrow) from binding PPAs, plus grid access; isotopes ladder (Groves-1, Groves-2 Forge); capital program with program coverage against undisclosed project costs, interest-income and escrow traps, ATM dilution; the must-have results document is the **10-Q** — the press release has no financial tables; counterparty and peer checks vs Centrus, Meta, X-energy, NuScale — fetch or ask Yi, see OK7; does **not** load `ai-buildout.md`) | OKLO | `modules/oklo.md` |
| Opendoor Technologies (iBuyer velocity-and-spread tracker built on Yi's five priorities: 1P market penetration with a coverage-adjusted share test and an earned / coverage-only / bought verdict; ancillary services (title, escrow, Doma closings, Opendoor Home Loans) and 3P development, both on a P0–P4 product stage ladder that credits only primary disclosure; inventory clearing speed with an inventory roll-forward, aged-count and ramp-distortion rule and a FASTER / HOLDING / SLOWING verdict; house purchase speed with contract → close → backlog fall-out math; per-home cost tracker (Yi's sixth priority) and a velocity & carrying-cost grid, both charted as five-quarter trends with an IMPROVING / FLAT / DETERIORATING cost verdict — see OD6a / OD4f; IOMA on Adj EBITDA plus a contribution-basis row; cross-examines vs Offerpad and housing data — see OD8) | OPEN | `modules/open.md` |
| Oracle (buildout tracker — output = AI buildout status + industry signals, not an equity verdict) | ORCL | `modules/orcl.md` |
| Oscar Health (single-line ACA insurer tracker on Yi's six priorities: growth split into member months, rate, mix and risk adjustment with an intra-year attrition table; market share on national and in-footprint bases with an earned / inherited / bought verdict that stays provisional until the next June risk-adjustment settlement; underwriting rigor — items ledger for reserve development and risk-adjustment true-ups, underlying MLR and underlying earnings, rate vs trend, DISCIPLINED / ADEQUATE / STRETCHED verdict; economies of scale via fixed cost per member with rate, risk-adjustment and fee distortions stripped; ACA market-size tracker — Oscar's year-end path vs CBO vs the data, flow ledger, policy and data calendars, market-dependence grid; Lucie stage ladder and dimensioning check; complements: CHOICE (ICHRA) tracker, FY27 / FY29 target tracker with EPS grid, guide-change decomposition and commitments ledger, claim-check cross-examination vs Centene and Molina — peers report first; IOMA on GAAP earnings from operations with an underlying variant; ROE replaces ROIC per the 3c-2 financials exception; never annualize a quarter — MLR seasonality; needs the 10-Q for the claims-development roll-forward and SG&A components) | OSCR | `modules/oscr.md` |
| Otis Worldwide (turnaround tracker + industry cross-examination — ask Yi for same-quarter KONE and Schindler materials; see OT6a) | OTIS | `modules/otis.md` |
| Philip Morris International | PM | `modules/pm.md` |
| QuantumScape (**pre-revenue mode** — also loads `modules/prerev.md`; solid-state battery tracker on Yi's five pillars: technology roadmap on the automotive sample ladder with a platform-reset rule (QSE-5 → Osprey), volume production (Eagle Line four-claims table, separator hand-off, the 100-MWh line), cash burn and runway (gross vs net of collaboration receipts, runway-wording log), competing-technology watch, partnerships on a five-tier ladder with a PowerCo agreement-stack ledger; complements: customer billings — never revenue — three-vertical scorecard, dilution and ownership, annual-goals ledger; the must-have is the shareholder letter (8-K Ex. 99.1); does **not** load `ai-buildout.md`) | QS | `modules/qs.md` |
| Roblox | RBLX | `modules/rblx.md` |
| Reddit | RDDT | `modules/rddt.md` |
| Rocket Companies (acquisition-integration tracker: Redfin + Mr. Cooper synergy ledger, cost-synergy P&L test and integration stage ladder; market-share quality test — earned / acquired / bought; ROE replaces ROIC per the 3c-2 financials exception; IOMA on Adj EBITDA; cross-examines vs MBA industry volume and UWM / PennyMac / Zillow — fetch or ask Yi for same-quarter peer prints; see RK7) | RKT | `modules/rkt.md` |
| Samsung Electronics | 005930.KS | `modules/samsung.md` |
| SanDisk | SNDK | `modules/sndk.md` |
| SK hynix | 000660.KS | `modules/skhynix.md` |
| SpaceX | SPCX | `modules/spcx.md` |
| Spotify | SPOT | `modules/spot.md` |
| Synopsys (three-pillar tracker: competitive position vs Cadence and Siemens EDA arena by arena — EDA, hardware verification, IP, simulation, AI — with relative-spread table and claim ledger; weak-spot register led by design IP and Factory 2; Investor Day FY27 / FY30 scorecard with Ansys synergy ledger; fetch or ask Yi for the paired-quarter Cadence and Siemens prints — see SN2a) | SNPS | `modules/snps.md` |
| Tesla (core-vs-bets tracker, eight proposed pillars pending Yi's pruning review: vehicle engine graded on automotive gross margin ex regulatory credits ex one-time items — IEEPA tariff refunds and quantified warranty items stripped before anything is graded; energy storage on the ex-refund margin with backlog vs capacity and the SpaceX share; FSD monetization — paid users on the CEO-award definition, deferred-revenue roll-forward, regional approvals ladder; Robotaxi market ladder R0–R5 and Cybercab ladder, with the Waymo comparison cited from Yi's Robotaxi Rollout Tracker, not rebuilt; Optimus ladder O0–O6; SI compute, AI5 / AI6 silicon and Terafab ladder with semiconductor cross-reads; funding test — core gross profit ex one-time vs opex and capex, FCF quality, SELF-FUNDED / STRETCHED / BORROWING; SpaceX related-party ledger, merger special committee and CEO-award milestone scoreboard; timeline slip log for every dated target, claim ledger vs BYD, cell suppliers and registration data — see TSLA9a; no adjusted operating income, so "IOMA (GAAP, ex one-time)" with an Adj EBITDA variant, n/m while revenue is flat; no volume or margin guidance — capex only; **needs the 10-Q** for the refund split, FSD deferred revenue and SpaceX figures) | TSLA | `modules/tsla.md` |
| TSMC (context-only — TW exclusion; output = industry supply/demand signals) | 2330.TT / TSM | `modules/tsmc.md` |
| Unity Software | U | `modules/unity.md` |
| Zhipu / Knowledge Atlas (Z.ai, GLM) (model-lab tracker — also loads `modules/model-lab.md`; four proposed pillars: cloud API engine with run-rate conversion test, price power and API unit economics with a price-action ledger, GLM frontier position vs R&D cost with a next-generation claim ladder, funding chain — placements, convertible, planned A-share listing; localized deployment tracked as a shrinking legacy line; half-yearly reporter in RMB — the must-have is the HKEXnews interim / annual results announcement plus a verbatim call transcript; IOMA on a derived adjusted operating loss with the loss-maker reading scale; ROIC n/m with frontier coverage and burn multiple in its place; cross-read vs MiniMax — fetch or ask Yi for the same-half announcement, see ZP9) | 2513.HK | `modules/zhipu.md` |

### Universal modules (load for every earnings analysis)

| Module | When to load | Module file |
|---|---|---|
| Valuation (ratios as published on StockAnalysis.com — S&P Global Market Intelligence data; never self-computed) | Always — load for every earnings analysis | `modules/valuation.md` |
| Dilution register (stored equity-compensation dilution pace per company, for OE in Burry's ROIC) | Whenever 3c-2b runs — read the company's row only | `modules/dilution-register.md` |

### Business-segment modules (load when triggered by a company-specific module)

These modules cover analytical structures that are shared across multiple companies for a specific business segment. They are **not** loaded based on the company itself, but are referenced from within company-specific modules when a relevant segment exists.

| Segment module | Triggered by | Module file |
|---|---|---|
| Cloud / Hyperscaler | Currently `googl.md`, `msft.md`, `amzn.md`, `orcl.md`. Future: other hyperscaler-relevant modules | `modules/cloud.md` |
| AI Infrastructure Buildout Tracker | Currently `orcl.md`, `spcx.md`, and `googl.md` (partial — B-1/B-2/B-6/B-7 subset, equity-relevant). Future: neocloud modules (CoreWeave, Nebius, and similar GPU-cloud pure-plays), and other hyperscaler modules where a deeper buildout read is wanted | `modules/ai-buildout.md` |

### Stage modules (load when a company module declares the stage, or when the stage test passes)

A stage module changes the **shape of the core report** for companies at a particular point in their life. Unlike an industry or segment module, it may suspend or replace core sections.

| Stage module | Triggered by | Module file |
|---|---|---|
| Pre-revenue / development-stage template (D-0 to D-13) | Currently `aur.md`, `kdk.md`, `oklo.md`, `qs.md` (pre-revenue mode) and `gral.md` (transitional mode); any company with no module that passes the pre-revenue mode test. Future: other pre-revenue company modules (med-tech, hard-tech) | `modules/prerev.md` |

### Optional modules (load only when Yi's notes are on file)

| Module | When to load | Module file |
|---|---|---|
| Thesis notes (Yi's own thesis on the company, in his words, checked against each new primary document; renders first) | `<TICKER>_Thesis.md` is in the company folder, or Yi asks to add, edit or check his notes | `modules/thesis.md` |

### Pass modules (separate runs — not part of the earnings report)

| Module | Triggered by | Module file |
|---|---|---|
| Filing check (10-Q / 10-K addendum, F-0 to F-8) and proxy pass (management incentives, F-9) | "run filing check on [company]", "run proxy check on [company]", or a new filing surfaced by the filing monitor | `modules/filing-check.md` |
| Thesis notes — add or edit Yi's notes, or check them against a new document outside an earnings run (TH-2, TH-6c) | "add my notes to [company]", "thesis check on [company]", "does my [company] thesis still hold" | `modules/thesis.md` |

### Routing logic
1. **Always** load `modules/valuation.md` — it runs for every company. In pre-revenue mode, `prerev.md` D-11 replaces its V1, V3 and V4; V2 and V5 still run.
2. Check for a **company-specific module** — if one exists, read it. It may override or extend the industry module.
3. If no company-specific module exists but an **industry module** matches, read that instead.
4. **If a loaded module references a business-segment module** (e.g. `googl.md` references `cloud.md`), load that segment module as well. The same holds when a company module names an **industry module** it builds on (e.g. `zhipu.md` and `minimax.md` name `model-lab.md`): load both, and write each company section inside the industry section it feeds.
5. If neither company nor industry module applies, run the pre-revenue mode test (see "Pre-Revenue Mode" above). If it passes, load `modules/prerev.md` and run in pre-revenue mode. Otherwise complete only the core analysis (3a–3h and 3j) + valuation.
6. **If a loaded company module declares pre-revenue or transitional mode,** load `modules/prerev.md` with it. The company module supplies ladders, definitions and seeds; the stage module supplies the report structure.
7. **If `<TICKER>_Thesis.md` is in the company folder,** load `modules/thesis.md` as well. It adds the Thesis Check at the top of the report and changes nothing else.

### Output order
Thesis Check (only when Yi's notes are on file — always first) → Core sections (1–4) → Bottom Line → Industry/Company module sections → Valuation module → Condensed Source Appendix (Step 6, always last)

Pre-revenue mode uses the report order in `prerev.md` D-0 instead (thesis check if Yi's notes are on file → scorecard → trend charts → milestone, commercial, regulatory and cash sections → bottom line → valuation frame → appendix).

When a module is loaded, append its output as clearly labelled additional sections — do not replace any core sections, with one exception: **if the company module defines its own Bottom Line, that section replaces core Step 4** and is written once, in Step 4's slot. A report never carries two bottom lines.

### Single-home rule (anti-bloat — applies to every core section and every module)

Each fact, table, number, and interpretive point appears **exactly once** in the report, in the section that owns it. Every other section that needs it refers to it by section ID ("per 3d", "per M4") rather than restating it. Concretely:

- **Tables render once.** If a module's table would duplicate a core table (a segment table vs 3d, a guidance table vs 3e, an inventory or capex line vs 3f/3g), the core section renders the table — with any extra rows or columns the module asks for — and the module contributes only its reads under or after it. Conversely, if the module's decomposition is richer than the core template, render the richer version in the core slot and skip the core stub.
- **Reads live with their owner.** A recurring concept (a flip-signal, a trade ratio, a price-vs-mix decomposition, a definition) is explained in one section; other sections cite it. Module "Reads" bullets must not re-explain a point another section already made.
- **Catch-alls merge.** A module's catch-all overlay is folded into core 3j as additional prompts for the same list — never rendered as a second catch-all section. An item that already has an owning section (in core or the module) is not repeated in 3j.
- **The bottom line does not re-narrate.** Step 4 (or the module bottom line that replaces it) gives verdicts with a one-line evidence pointer per pillar, not a rerun of the analysis.
- **Reference anchors are data, not prose.** Last-print numbers a module carries for context live in one dated block at the top of the module and are not re-quoted inside sections.
- **Exceptions:** the Thesis Check (`thesis.md` TH-5) quotes the one or two figures each verdict rests on and points to the owning sections for the rest, the Scorecard (Step 2) deliberately previews headline figures, the Operating Trend Charts (Step 2b) plot figures that 3a, 3b and 3e own, and the Condensed Source Appendix (Step 6) deliberately mirrors the source documents in full. All four may repeat numbers. Nothing else may. The charts' trajectory bullets are the one read 2b owns.

Before finalising, do a pass for the same number or the same sentence appearing in two analytical sections; if found, delete the copy that is not in the owning section and replace it with a reference.

---

## Step 6 — Condensed Source Appendix (Press Release & Transcript)

**Always the final section of the report** — placed after the Bottom Line, after any industry/company module sections, and after the valuation module. Nothing comes after it.

### Purpose

Sections 3a–3j extract and analyze, and are by design selective. This appendix is the robust catch-all behind them: a **condensed rendition of the full press release and full transcript** that preserves every detail and fine point while stripping the fluff. A reader who studies only this appendix should come away knowing everything the original documents said — in materially fewer words.

**This is condensation, not summarization.** Compression comes exclusively from deleting filler, never from omitting substance. When in doubt, keep it. This will usually be the longest section of the report — that is by design and is not a problem.

### What to cut (fluff)

- Operator remarks and call mechanics (queue instructions, "please stand by", replay/webcast details)
- Pleasantries and congratulations ("thanks for taking my question", "great quarter", "congrats on the results")
- Greetings, sign-offs, and hand-off transitions ("with that, I'll turn it over to…", "hopefully that helps", "back to you, operator")
- Safe-harbor / forward-looking-statement recitations and standard non-GAAP boilerplate paragraphs
- "About [Company]" boilerplate, IR contacts, dial-in and webcast logistics
- Verbal filler, false starts, and within-exchange repetition (the same point restated twice in one answer collapses to once)
- **The financial statement tables** — income statement, balance sheet, and cash flow tables are excluded from this appendix for now (narrative content only; may be revisited later)

### What must survive (details)

- **Every number** — dollars, percentages, bps, units, counts, dates, timeframes — with qualifiers intact ("approximately", "at least", "more than", "roughly", "north of"). Qualifiers change the meaning of a number and are never fluff.
- **Every named entity** — products, customers, partners, suppliers, competitors, geographies, plants/fabs, executives, analyst names and firms.
- **Every substantive claim** — demand and pricing commentary, capacity and capex color, competitive remarks, product roadmap points, customer-behavior observations, risks management itself raised.
- **Load-bearing exact wording** — rewrite freely by default, but where the phrasing itself is the information (a carefully constructed guidance sentence; characterizations like "modest", "meaningfully", "line of sight"), keep the original words, in quotes if useful.
- **Non-answers** — where management declined, deflected, or answered a different question, record that explicitly ("declined to quantify", "reiterated prior framing; did not address the timing part of the question"). A dodge is a detail, not fluff.

### Structure

Render the appendix as three parts, in this order. Give each part its own level-2 heading prefixed "Appendix:" so all three appear grouped at the bottom of the sticky TOC (which is built at `--toc-depth=2`).

#### Appendix Part 1 — Press Release (condensed)

Mirror the press release's own structure with subheads: headline results → attributed management quotes (condensed) → business and segment highlights → operational metrics/KPIs → guidance statements → other announcements (dividend, buyback, M&A, leadership, etc.). Condense narrative paragraphs into dense bullets or tight prose. Skip the financial statement tables entirely, per the exclusion above.

#### Appendix Part 2 — Prepared Remarks (condensed)

One block per speaker, in speaking order, labelled with name and title (e.g. **CEO — Jane Smith**). Condense each speaker's remarks so that every substantive point and every number survives. Dense bullets work well for number-heavy CFO walk-throughs; tight prose works well for narrative CEO sections. Strip openings, thank-yous, and transitions. Do **not** deduplicate against Part 1 — if the CFO re-reads press-release figures, they appear here too; each part is a faithful mirror of its own source document (and with the tables excluded from Part 1, the CFO's recitation is often where those figures get captured).

#### Appendix Part 3 — Q&A (condensed and rewritten)

Reproduce **every exchange, in original call order**, numbered. Rewrite both questions and answers for concision — verbatim transcription is not the goal — but lose nothing substantive. Per exchange:

**Q[n] — [Analyst name], [Firm]**
- **Q:** condensed question. Multi-part questions keep every part.
- **A ([CEO / CFO / exec name]):** condensed answer carrying every data point, qualitative signal, hedge, and refusal. If multiple executives answer, label each portion. If a part of the question went unanswered, say so.

Keep analyst follow-ups grouped inside the same numbered exchange. Attribute answers to the correct executive — who fields a question (CEO vs CFO vs segment head) is itself information. If the call ends with CEO closing remarks, condense them as a short final block after the last exchange.

### Style rules

- **Zero analysis.** No interpretation, no "this suggests", no signal badges, no editorial framing — the analytical read lives in 3a–3j and the modules. This appendix is faithful condensation only.
- Neutral, compact register: short declarative sentences and dense bullets.
- Preserve the original ordering within each part; do not re-sort content thematically. Order is part of the record (what management led with, what analysts asked first).

### Calibration — the keep/cut test

Before cutting anything, ask: **would a reader of only this appendix lose any information through this cut?** If yes, keep it; if no, cut it. As a rough sanity check, expect the condensed Q&A to run on the order of one-third to one-half of the original word count, and prepared remarks around half — if a part has shrunk to a tenth of the original, it has been summarized, not condensed, and detail has been lost. Completeness always beats hitting a compression ratio.

---

## Filing Pass and Proxy Pass (separate runs — `modules/filing-check.md`)

The earnings report never waits for the 10-Q / 10-K. When the filing lands — or when Yi says "run filing check on [company]" — read `modules/filing-check.md` and run F-0 to F-8 (plus F-7 for an annual filing). It is a diff: what the filing adds, changes or contradicts against the release, the call and the prior filing. It refreshes the required disclosure blocks, renders the company module's **Filing Watch** block if it has one (currently `orcl.md`, `amzn.md`, `afrm.md`, `cohr.md`, `att.md`, `tsla.md`, `lulu.md`, `birk.md` — for `birk.md` the filing is the 20-F), and leads with what changes in the earnings report's signals. When Yi's thesis notes are on file (`<TICKER>_Thesis.md`), F-8 opens with a thesis check of the notes the filing bears on (`modules/thesis.md` TH-6b). Output: `<TICKER>_<PERIOD>_Filing_Addendum.html` in the company folder. The earnings report is not rewritten.

When the proxy statement lands — or when Yi says "run proxy check on [company]" — run `filing-check.md` F-9: pay mix (performance vs tenure), bonus criteria, cash vs stock split, equity conditions, and changes against the prior proxy. Output: `<TICKER>_<FY>_Proxy_Incentives.html` plus the five-line incentive card `<TICKER>_Incentives.md`.

Step 0 of the earnings workflow does not apply to these passes; `filing-check.md` F-0 sets their document rules. Source Discipline and the single-home rule apply unchanged.

---

## Notes

- The press release / shareholder letter and the transcript are **must-have** (per the Inputs section). If either is missing, stop at Step 0 and ask the user. The presentation is optional; note its absence and proceed.
- If a metric is not disclosed, say so rather than leaving a blank
- The ten required disclosure blocks (3a-2, 3b-2, 3d-2, 3d-3, 3f-2, 3f-3, 3f-4, 3g-2, 3g-3, 3j-2) render in every report, for every company and in every mode. They draw on the period's 10-Q / 10-K when it is filed, and otherwise on the latest filed one, labelled with its period
- The filing pass and the proxy pass (`modules/filing-check.md`) are separate runs with their own outputs. They never delay or rewrite an earnings report
- Yi's thesis notes (`modules/thesis.md`) are optional. When `<TICKER>_Thesis.md` is in the company folder, every earnings report opens with the Thesis Check, and the filing pass opens F-8 with it. Adding or editing notes refreshes the top section of the latest report and changes nothing else in it. Verdicts follow the evidence, including when it goes against Yi's view
- For non-US companies, note currency and any FX impact on growth rates
- IOMA is Yi's custom framework — always run it unless the user says to skip it, or the company is in pre-revenue mode (suspended per `prerev.md` D-0, with a transition variant once recurring revenue appears)
- The Operating Trend Charts (Step 2b) run for every company, right after the scorecard. They cover five actual quarters plus the guided quarter, one chart per item, with an FY panel when FY guidance exists. Missing history shows as "n/a" and never blocks the report. Save `<PREFIX>_<PERIOD>_Trend_Data.json` with the report
- ROIC (3c-2) is a standing core metric, run alongside IOMA for every company unless the user says to skip it or the company is in pre-revenue mode; financials substitute ROE per 3c-2. It is always computed on a normalized basis — one-time effects removed from operating income, the tax rate, and invested capital in both periods, with the reconciliation shown. Burry's ROIC (3c-2b) runs alongside it, with the same exceptions, and the gap between the two is the read
- Always check for an applicable module — industry or company-specific — before finalising output
- Step 0 (Document Acquisition & Integrity Check) is **not optional** — always locate/acquire the must-haves first (0a), stop if either cannot be obtained, and always summarize results to the user before starting analytical work
- The Condensed Source Appendix (Step 6) always closes the report; it currently **excludes the financial statement tables** (narrative content only — may be revisited later)