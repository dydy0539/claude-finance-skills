---
name: beaten-down-check
description: BDC (Beaten-Down Check) diagnoses why a stock has sold off hard over weeks or months — valuation snapshot (P/B, P/E, forward P/E, P/S vs. own historical band and vs. sector), sector-wide vs. company-specific attribution, execution check of recent results and guidance vs. peers, the consensus bear view, and what the current price already assumes — delivered as a styled self-contained HTML report. Use whenever Yi says "BDC [ticker]", "beaten-down check", or asks why a stock is down so much, why it got crushed or keeps falling, what's wrong with a company after a big drawdown, whether a selloff is sector or company-specific, what the bear case is, or whether a fallen stock is a value trap or an overshoot — for any market (US, Japan, Korea, Taiwan, China A/H, Europe). Not for 1–3 day moves (that's "news search"), a full single-quarter breakdown (earnings-analysis), or a fair-value build (stock-valuation-calc).
---

# Beaten-Down Check (BDC)

A BDC answers one question about a stock that has fallen hard: **why is it down, and what is the market now assuming?** It is a diagnostic, not a recommendation. Yi uses it to sort a beaten-down name into one of three piles — a broken business, a decent business in a bad neighborhood, or an overshoot worth deeper work — before spending time on a full deep dive.

Five questions, in this order:

1. **Valuation snapshot** — how cheap is it now on P/B, P/E, forward P/E and P/S, against its own history and against its sector?
2. **Drawdown anatomy** — how bad, since when, and on which days did it break?
3. **Attribution** — is it the sector (or a style/factor) or the company?
4. **Execution check** — has the company actually stumbled, relative to peers?
5. **Bear view and what's priced in** — what does the market believe, and what does the price already assume?

The order matters. The valuation snapshot frames everything after it: it shows how much de-rating has already happened, and whether the stock is cheap only against its own past or against its sector too. The price and attribution work then tells you where to dig. A stock down 60% with its sector down 55% needs a sector explanation first; one down 60% while peers are flat needs a company explanation. Starting from headlines instead tends to anchor on the first plausible story.

## Inputs and scope

- **Input:** one or more tickers or company names, any market Yi covers. For non-US names, read `references/markets.md` for the right benchmark indices, disclosure portals, local short-interest equivalents, and market-specific execution signals (e.g., Taiwan monthly revenue, Japan forecast revisions, China preliminary-results notices).
- **Several tickers:** one report per ticker. If they share a sector, do the sector work once and reuse it.
- **Window:** default anchor is the drawdown from the 52-week high. If Yi names a window ("since the Q2 print", "YTD", "since the April peak"), use that.
- **Not actually beaten down:** if the stock is less than ~15% off its high and roughly in line with its market, say so at the top of the report and keep it short — the framework assumes a real selloff.
- **Neighboring workflows:** 1–3 day moves are the "news search" workflow; a full quarter breakdown is earnings-analysis; a fair value is stock-valuation-calc; a first look at an unfamiliar business is quick-glance. A BDC can recommend one of these as the next step but should not try to be them.

## Source discipline

Same rule as Yi's earnings-analysis system: **company numbers, guidance and management language come from primary documents** — press release or shareholder letter, transcript, presentation, 10-Q/10-K, or the local equivalents (TDnet/EDINET, DART, MOPS, CNInfo/HKEXnews, RNS and regulator filings).

Secondary sources are allowed — and necessary — for price history and returns, consensus estimates, analyst rating and target changes, short interest, and the market narrative. Label each secondary figure with its source and as-of date. The reason for the split: during a selloff, secondary coverage tends to repeat the bear narrative with loose numbers, so the execution check has to rest on what the company actually reported.

**Price data:** current prices, 1M–1Y returns and 1-year ranges come from MarketScreener in the same pull as the valuation data (see "How a run goes"); the shell usually can't reach market-data sites. Every price-derived number carries an as-of date. If a figure can't be pinned down, give a range and say so rather than inventing precision.

## Before you start: the peer basket

The valuation comparison and the attribution both lean on the peer basket, so pick it first: 3–6 closest listed peers chosen by business model and end market, not GICS label, including cross-market peers where they're the real competitors (a Japanese substrate maker vs. its Taiwanese and Korean rivals). State in one line why each peer is in. Also identify the sector or industry index/ETF for the home market (`references/markets.md`).

## How a run goes

The workflow below says *what* to work out; this section is *how* to run it fast. Timed runs spent about 90% of their wall-clock reasoning between web calls one step at a time, plus rewriting calculation code and HTML from scratch every run. This path pulls the market data in one call, runs the research slices in parallel, and hands all arithmetic and HTML to bundled scripts.

1. **Set up (1–2 min).** Pick the peer basket and home index. Make a run folder, e.g. `bdc_<TICKER>_<date>/`, and keep only this run's JSON files in it.
2. **MarketScreener pull (~1 min) — the numbers for Steps 1–2.** Open `https://www.marketscreener.com` in the built-in browser, then call `javascript_tool` with the contents of `scripts/ms_extract.js` followed by `JSON.stringify(await msExtract([...]))`, listing the subject (`role: "subject"`), the home index (`"market"`) and each peer (`"peer"`, with a one-line `why`). One call returns price, 1M–1Y returns, the 1-year range and about ten years of valuation multiples for every name. Save the result unchanged as `ms.json`: `{"ms": <result>, "meta": {"company", "ticker", "exchange", "report_date", "band_years": 5}, "attribution": {"window": "<1Y or YTD — whichever best covers the drawdown>", "benchmark": "peer_median"}}`. If an item errors or matched the wrong company, rerun just that item with `path`. Fallbacks are in Step 1.
3. **Research helpers in parallel (~10–15 min).** In one message, launch the four helpers in `references/helpers.md` with the Agent tool, `model: "sonnet"`: H1 drawdown timeline, H2 company execution, H3 peers' latest quarter, H4 bear view, estimates and catalysts. Each writes one JSON file into the run folder. They are the critical path, so launch them as soon as the MarketScreener pull is saved. Without an Agent tool, do the four slices yourself in sequence, writing the same files.
4. **Compute (seconds).** `python scripts/bdc.py calc <run folder>/*.json` prints every derived number: returns vs. peer median, the attribution split with a suggested classification, each multiple vs. its band and vs. peers, the estimate-vs-multiple split, IOMA. Use these numbers in the prose rather than recomputing by hand.
5. **Synthesize (~5 min) — your job, not a helper's.** Read the helpers' files and write `synthesis.json` with the judgment calls: `valuation_notes.summary`, `attribution.classification` and `rationale`, `execution.scorecard` and `verdict`, `bear.summary` and the ranked `bear.arguments` (edit H4's candidates against H2's and H3's evidence), `priced_in.implied`, `breakers`, `checklist` and `setup`, `bottom_line`, `open_questions`. `python scripts/bdc.py skeleton` prints every field with a description.
6. **Build (seconds).** `python scripts/bdc.py build <run folder>/*.json -o BDC_<TICKER>_<YYYY-MM-DD>.html`. Files merge in the order given (alphabetical with `*.json`, so `synthesis.json` lands last and wins). Fix every `CHECK` line it prints — leftover placeholders or missing synthesis — rebuild, then deliver.

## Workflow

### Step 1 — Valuation snapshot

Start with where the stock trades now, before any explanation of how it got there. Get the data from **MarketScreener**: one page per company carries everything this step needs, so the step should take a few page loads, not dozens of searches.

**Getting the data**

1. **Primary path:** the one-call `scripts/ms_extract.js` pull described in "How a run goes". It reads each company's valuation page, which gives per fiscal year — about ten historical years at year-end prices, the current year at today's price, and two forward years on consensus — P/E, PBR, Capitalization / Revenue (= P/S), EV/Sales, EV/EBITDA, EPS and reference price, plus a sector table of the industry's large companies with their P/E, EV/Sales, EV/EBITDA and the average.
2. **If the script fails on a page:** open `https://www.marketscreener.com/search/?q=<company name>`, take the `/quote/stock/<SLUG>/` link for the primary listing, and read `/quote/stock/<SLUG>/valuation/` with the browser's `get_page_text`.
3. **If the browser can't be reached** (the desktop app is closed or offline): WebFetch the same valuation URLs and ask for the rows verbatim. Check the column headers in what comes back, because the summarizer can mislabel columns. Enter the numbers in `ms.json` in the extractor's format.
4. **If MarketScreener can't be read at all,** report the **current multiples only** (from any quote page), skip the band and sector comparison, and say in the report that Yi can pull the history from MarketScreener himself. Don't rebuild the history from scattered sources — that was the slowest part of earlier runs.

**Metrics** — always these four, for consistency across reports:

| Metric | From the MarketScreener valuation page |
|---|---|
| P/B | PBR, current-year column |
| P/E (trailing) | today's price ÷ EPS of the last reported fiscal year |
| Forward P/E | P/E in the current-year column (current-FY consensus) and the next-year column — label each with its fiscal year |
| P/S | Capitalization / Revenue, current-year column |

MarketScreener's EPS is usually reported (GAAP/IFRS), not adjusted. For companies with large non-GAAP adjustments — amortization-heavy medtech, serial acquirers, SBC-heavy tech — reported P/E history can swing wildly. Flag it, lean on P/S and EV/EBITDA for the band, and add the adjusted forward P/E as a one-line note only if it's already at hand. Don't rebuild an adjusted EPS history.

Mark a metric **N/M** with the reason when it isn't meaningful (losses, negative or tiny book value, a one-off gain distorting TTM EPS). Two traps to call out when they apply: P/E on cyclical trough earnings looks expensive exactly when the stock is cheap (lean on P/B and P/S for semis, memory, materials, autos), and P/S only compares fairly between companies with similar margin structures (note the margin gap when citing it). Then say which metric the market actually prices this name on — P/B for banks, insurers and asset-heavy cyclicals; P/E for steady earners; P/S or EV/Sales for unprofitable or early-margin names; EV/EBITDA where leverage differs a lot from peers — and add it as a fifth row if it isn't one of the four. Keep the EPS basis consistent (adjusted vs. GAAP) between "now" and history, and flag it if a source mixes them.

**Versus its own history.** From the historical year-end columns: for each metric, the current value, the last year-end value, and the 5-year low / median / high (10 years for cyclicals, where five years covers only one cycle). Note where today sits in the band — below the prior trough, bottom quintile, around the median — and how far it has compressed from the last year-end. These are year-end points, so the true intra-year range was wider; say so once. A stock at its 5-year low P/E with stable estimates is a different situation from one at its 5-year low P/E because estimates are rising into a cyclical peak; flag that possibility for cyclicals.

**Versus its sector.** Two reads, both from MarketScreener:

- **Broad sector:** the average P/E and EV/Sales from the sector table on the stock's own valuation page. That list is the industry's largest companies by size, not by business model (Boston Scientific's included Thermo Fisher, Veeva and Illumina), so treat it as the broad-sector read.
- **Peer basket:** open each peer's valuation page (one page load per peer) for the same four metrics now and at past year-ends. Show the premium or discount to the peer median now, and the average premium or discount over the past five years computed from the same year-end series, with no extra lookups.

The relative band is often more telling than the absolute one: a stock that historically traded at a 30% premium to its peers and now sits at a discount has been re-rated by the market, not just dragged down with them.

Label the data "MarketScreener, as of <date>". `references/markets.md` lists local valuation sources for when a MarketScreener page is missing a company or a metric.

### Step 2 — Drawdown anatomy

Establish the facts before any narrative.

- Current price and as-of date; 52-week high and its date; drawdown from that high (all-time high too, if more relevant).
- Returns over 1M / 3M / 6M / YTD / 12M (or since the peak) for: the stock, its home-market index, its sector or industry index/ETF, and the peer basket.
- **Step-down events:** find the 3–6 largest down days or gap-downs within the drawdown and match each to its trigger — earnings, guidance, downgrade, sector or peer news, macro/policy, short report, equity offering, index change. Most selloffs are a few discrete events plus drift, and these events show what the market is actually reacting to. This timeline is the spine of the diagnosis.

### Step 3 — Sector vs. company attribution

Decompose the move over the drawdown window:

| Component | Calculation |
|---|---|
| Market | home index return |
| Sector / peers | sector index (or peer median) − market |
| Company-specific | stock − sector index (or peer median) |

Then classify:

- **Sector-driven** — the company residual is small relative to the total (rule of thumb: under about a third of the drawdown) and the sector story explains the timing.
- **Mixed** — the sector explains a meaningful part, but the stock lagged peers materially. Usually the company has more exposure to the sector problem, or a weaker position within it. Say which.
- **Company-specific** — peers held up and the step-down days are the company's own events.

The arithmetic is a starting point, not the verdict. Check timing too: if the stock fell on its own earnings day while peers didn't move, that portion is company-specific even if the sector also drifted lower. Also test for a **style or factor** explanation that hits a group of stocks that aren't sector peers — high-multiple de-rating, small-cap or momentum unwind, China/geopolitical discount, FX, index deletion, lockup expiry, AI-disruption basket selling.

**Estimate cuts vs. de-rating.** Using the forward P/E now and at the start of the drawdown (the last year-end value from Step 1 is a usable proxy when the peak was near a year-end), plus consensus forward EPS (or EBITDA or sales for unprofitable names) at both points, split the price move:

> Price change ≈ (1 + Δ forward estimate) × (1 + Δ forward multiple) − 1

Estimates cut → the fundamentals deteriorated or are expected to. Multiple compressed while estimates held → the market doesn't trust the estimates or the duration of growth. This is one of the most informative numbers in the report. If the data isn't available, say so and reason qualitatively rather than guessing.

### Step 4 — Execution check vs. peers

The question: did the company stumble, or is it being punished for its neighborhood?

From primary documents, the last 4–6 quarters (plus monthly revenue for Taiwan names):

- Revenue growth (YoY), gross and operating margin, and **IOMA** for the latest quarter (ΔAdjusted operating income ÷ ΔRevenue YoY, non-GAAP by default — Yi's standard margin framework). FCF where it matters to the story.
- **Guidance trajectory** — each guide vs. the prior guide and vs. consensus at the time: raised / maintained / cut / withdrawn. A pattern of cuts is the clearest execution signal there is.
- Reported results vs. consensus and vs. the company's own guidance.
- The 2–4 business-model KPIs the market actually watches for this name (bookings, backlog, utilization, ASP, subscribers, churn, same-store sales, monthly revenue, etc.).
- **Red flags:** missed product or capacity timelines, customer loss or rising concentration, CEO/CFO departures, restatements or auditor issues, inventory build, receivables stretching, changed guidance methodology, capex rising while returns fall, dilution or refinancing needs.

**Peer comparison:** the same core metrics for the latest quarter across the peer basket — growth, margins, guidance direction. Execution is judged relative to peers: worse than peers on what matters, or the same as peers but priced worse?

Summarize as a scorecard — green / yellow / red for growth, margins, guidance credibility, balance sheet, and competitive position — and a one-line verdict: **execution broken / slipping / intact**.

### Step 5 — Consensus bear view

Find what the market believes, in its own terms, before forming a view. Sources (secondary — label them):

- **Sell-side actions** during the drawdown: downgrades, target cuts, Sell initiations — date, firm, stated reason. The reasons cluster, and the cluster is the consensus.
- **Short interest / borrow:** level and trend (US: % of float and days to cover; local equivalents in `references/markets.md`). Any activist short reports.
- **Press and buy-side commentary:** Bloomberg, Reuters, FT, WSJ, Barron's, Nikkei, and local-language press for Asian names.
- **Earnings-call Q&A:** what analysts kept pressing on. Repeated questions reveal the worry even when nobody writes it down.

Synthesize into **3–5 bear arguments, ranked by how much weight the market appears to put on each.** For each: the argument at full strength, the evidence for it, the evidence against it (or what the bears may be missing), and whether it can be tested soon. State the strongest version of the bear case — a strawman is useless for judging whether it's priced in.

Keep the consensus view and your own assessment visibly separate. Paraphrase coverage; quotes stay under 15 words and at most one per source.

### Step 6 — What's priced in

Not a buy/sell call. The aim is to make explicit what the current price assumes, so Yi can judge whether that's too harsh or not harsh enough.

- **Start from the Step 1 snapshot** rather than repeating its tables: use the metric the market prices this name on, and where it sits in its own band and against the sector.
- **Implied expectations:** roughly back out what the price implies, and show the arithmetic. For example: "at 11x consensus EPS vs. a 5-year trough of 13x, the market is discounting EPS roughly 15% below consensus," or "2x EV/Sales only works if operating margin never gets above ~10% vs. the 20% long-term target."
- **Bear case vs. price:** does the price already reflect the bear case (bear-case earnings × a trough multiple ≈ current price), or does it still embed something closer to the bull case?
- **What would break the bear case:** 3–5 specific, observable signposts ("gross margin back above 45% in Q4", "monthly revenue YoY turns positive", "no further guidance cut at the November print").
- **Catalyst calendar:** next earnings date, investor days, product launches, policy or regulatory decisions, lockups — with dates.
- **Value-trap vs. overshoot checklist** — mark each signal present / absent / unclear:
  - *Trap signals:* estimates still being cut; the problem is structural, not cyclical; guidance credibility broken; balance sheet needs capital; share loss to named peers; management churn.
  - *Overshoot signals:* estimates stabilized while the price kept falling; multiple at or below its historical trough with fundamentals intact; a sector selloff dragging a relatively strong operator; capitulation signs (volume spike, short interest peaking); insider buying or buybacks; bad news no longer moving the stock.

Close with **"The setup"** — 3–4 sentences on which way the evidence leans (trap / overshoot / too early to tell) and the one or two things that would settle it. Still not a recommendation.

## Output

One self-contained HTML file per ticker, built by `scripts/bdc.py build` (it takes its styles from `assets/report-template.html`). Only if Python isn't available, copy the template and fill its sections by hand. Filename: `BDC_<TICKER>_<YYYY-MM-DD>.html`. Deliver it the way the environment allows — publish it as an artifact if that tool exists, otherwise send the file.

Section order (the builder renders each one):

1. **Header** — company, ticker, exchange, price and as-of date, chips for drawdown from 52-week high, YTD, relative to sector, and forward P/E with its position in the 5-year band, plus the attribution classification.
2. **Bottom line** — 5–7 sentences at the top: where valuation sits vs. its own band and its sector, classification (sector-driven / mixed / company-specific), execution verdict, the consensus bear thesis in one sentence, what's priced in, the setup. Yi wants the answer before the evidence.
3. **Valuation snapshot** — P/B, P/E, forward P/E, P/S: band table with a position bar per metric, then the sector comparison table.
4. **Drawdown anatomy** — performance table vs. index, sector and peers; step-down timeline.
5. **Sector vs. company** — attribution table, estimate-vs-multiple split, classification rationale.
6. **Execution check** — quarterly trend table, guidance history, peer table, scorecard.
7. **Consensus bear view** — ranked bear arguments; analyst actions table; short interest.
8. **What's priced in** — implied expectations, bear-case breakers, catalyst calendar, trap vs. overshoot checklist, the setup.
9. **Open questions** — what couldn't be verified, what to check next, and which of Yi's other skills is the logical next step.
10. **Sources** — primary documents first, then secondary, each dated.

Every number has a source; every price figure has an as-of date. In the chat reply, give 2–3 sentences: where valuation sits (own band and vs. sector), the classification, the execution verdict, and the one-line bear thesis.

## Calibration

- **Price first, narrative second.** The most common failure is adopting the first plausible headline as the cause. Let the step-down days and the attribution arithmetic tell you which story to test.
- **"The company did something wrong" vs. "the market changed its mind about the company."** Both produce drawdowns; they lead to different conclusions. Name which one it is, or what share of each.
- **Be specific.** Name the quarter, the guide, the downgrade, the peer. "Macro headwinds" or "competitive pressure" without a specific mechanism and evidence doesn't count as an explanation.
- **Thin evidence gets said out loud.** Small caps, little coverage, local-language-only disclosures — lower the confidence explicitly rather than padding the report.
