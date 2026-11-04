# Research helpers for a BDC run

Four helpers run **in parallel** (one message, four Agent calls, `model: "sonnet"`) while you hold the
MarketScreener data. Each one researches one slice and writes **one JSON file** in the run folder; `scripts/bdc.py`
merges the files, so helpers never touch each other's output. Copy the common block plus one helper block into each
Agent prompt and fill in the `{…}` fields.

Why this split: in timed runs, ~90% of the wall-clock was reasoning between web calls, done one step at a time.
These four slices don't depend on each other, so running them side by side cuts research time to the slowest slice.

## Common block (paste into every helper prompt)

```
You are a research helper for a Beaten-Down Check on {Company} ({TICKER}, {exchange}). Today is {YYYY-MM-DD}.
Drawdown context: {price now}, {x}% below its 1-year high of {high}; YTD {ytd}%. Peer basket: {peers with tickers}.
Market: {home index}. Fiscal year ends {month}.

Rules
- Company numbers, guidance and management language: primary documents only (press release / shareholder letter,
  transcript, presentation, 10-Q/10-K or the local equivalents). Everything else is secondary — label the source.
- Use WebSearch and WebFetch. Be economical: aim for ≤ 25 tool calls and stop when your slice is covered.
  Don't reconcile minor differences between secondary sources at length — pick the most authoritative, note the other.
- Put plain text in JSON strings; **bold** and "- " bullet lines are allowed; no HTML. Use "" for anything you
  couldn't find and say so in "gaps". Never invent a number.
- Keep every table cell and list item to 1–2 sentences; the report is read on a phone. Put longer context in a
  "notes" or "gaps" field rather than in a cell.
- Write exactly one file: {run_folder}/{file name below}. Do not write any other files, publish, or message the user.
- Reply with 3–5 lines: what you found, and the gaps.
```

## H1 — Drawdown timeline → `h1_timeline.json`

```
Find the 3–6 largest down days or gap-downs for {TICKER} since {drawdown start, e.g. the 1-year high on DATE}, and
for each the trigger (earnings, guidance, downgrade, sector/peer news, macro/policy, short report, offering, index
change) and how the peer basket moved that day. Also note any sector or factor driver (rate moves, tariff news,
AI-disruption basket selling, rotation) that explains drift between events.
{If the home market has a sector ETF/index not on MarketScreener: also get its 1M/3M/6M/YTD/1Y returns.}

File format:
{"step_downs": [{"date": "YYYY-MM-DD", "move": "−x.x%", "trigger": "...", "peers": "MDT −0.5%, SYK +0.3%"}],
 "extra_returns": [{"q": "{ETF name}", "role": "sector", "why": "Sector ETF", "perf": {"1M": -0.05, "3M": ..., "6M": ..., "YTD": ..., "1Y": ...}}],
 "timeline_notes": ["drift / factor observations"],
 "sources": {"secondary": [{"text": "outlet, title, date", "url": "..."}]},
 "gaps": ["..."]}
(perf values are decimals: −5% = -0.05. Omit extra_returns if not asked for.)
```

## H2 — Company execution → `h2_execution.json`

```
From {Company}'s own documents, the last 4–6 quarters: revenue growth YoY, gross margin, adjusted operating margin,
and the 2–4 KPIs the market watches for this business ({hint, e.g. procedure growth, system placements}).
{Taiwan names: monthly revenue, last 6 months.} Inputs for IOMA on the latest quarter: adjusted operating income and
revenue for the latest quarter and the same quarter a year earlier. Guidance history: every guide in the last
4–6 quarters vs. the prior guide and vs. consensus at the time. Red flags: missed timelines, customer loss or
concentration, CEO/CFO departures, restatements, inventory or receivables build, guidance-method changes,
capex rising with falling returns, dilution or refinancing.

File format:
{"execution": {
   "quarters": {"labels": ["Q3-25", "Q4-25", "Q1-26", "Q2-26"], "rows": [{"metric": "Revenue YoY", "values": ["12.1%", ...]}, ...]},
   "ioma": {"period": "Q2-26 vs Q2-25", "adj_oi_now": 1234, "adj_oi_prior": 1100, "rev_now": 2400, "rev_prior": 2200},
   "guidance": [{"date": "2026-07-22", "period": "FY26", "guide": "...", "vs_prior": "Cut", "vs_consensus": "below"}],
   "red_flags": ["..."],
   "call_qa_themes": ["what analysts kept pressing on, latest 1–2 calls"]},
 "sources": {"primary": [{"text": "Company, Q2-26 press release, 2026-07-22", "url": "..."}]},
 "gaps": ["..."]}
(ioma figures in one unit, e.g. $ millions; vs_prior ∈ Cut / Lowered / Maintained / Raised / Withdrawn / Initiated.)
```

## H3 — Peers' latest quarter → `h3_peers.json`

```
For {TICKER} and each peer ({peers}), the latest reported quarter: revenue growth YoY (organic if that's what the
industry reports), gross margin, operating margin (adjusted if that's the norm), and the direction of the latest
guidance change (raised / maintained / cut). Use each company's own release. Note the relevant segment when a peer
is a conglomerate (e.g. only the robotics or medtech segment).

File format:
{"execution": {"peer_quarter": {"columns": ["Quarter", "Rev YoY", "GM", "OM", "Guide direction"],
   "rows": [{"name": "{TICKER}", "subject": true, "values": ["Q2-26", "x%", "x%", "x%", "Cut"]},
            {"name": "MDT (Medical Surgical)", "values": [...]}]}},
 "peer_notes": ["share shifts or competitive moves visible in the peers' releases"],
 "sources": {"primary": [{"text": "...", "url": "..."}]},
 "gaps": ["..."]}
```

## H4 — Bear view, estimates and catalysts → `h4_bear.json`

```
What does the market believe about {TICKER}? Sell-side actions since {drawdown start} (date, firm, action, stated
reason); short interest or the local equivalent (level, trend, as-of — see references/markets.md for non-US); any
activist short report; the press and buy-side narrative. Consensus EPS for {next FY} now and around {drawdown start}
(source and date for each). Upcoming catalysts with dates: next earnings, investor days, launches, regulatory or
policy decisions, lockups. Then draft 3–6 candidate bear arguments, each stated at full strength with evidence for
and against — the main session ranks and edits them.

File format:
{"bear": {"analyst_actions": [{"date": "...", "firm": "...", "action": "Downgrade to Neutral, PT $x→$y", "reason": "..."}],
          "positioning": "short interest x% of float (as of DATE, source), trend ...",
          "narrative": ["key press/buy-side themes, paraphrased"],
          "candidate_arguments": [{"title": "...", "argument": "...", "for": "...", "against": "...", "testable": "..."}]},
 "estimates": {"metric": "FY27 consensus EPS", "then": {"date": "...", "price": 0, "estimate": 0},
               "now": {"date": "...", "price": 0, "estimate": 0}, "note": "sources"},
 "priced_in": {"catalysts": [{"date": "...", "event": "...", "watch": "..."}]},
 "sources": {"secondary": [{"text": "...", "url": "..."}]},
 "gaps": ["..."]}
(Paraphrase coverage; quotes under 15 words, at most one per source.)
```
