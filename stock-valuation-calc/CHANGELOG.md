# Stock Valuation Calc (SVC) — Update Changelog

Most recent updates first.

## 2026-08-08 — Airbnb (ABNB) module added; single-metric method + APP/DUOL regenerated

**New `modules/abnb.md`** — Airbnb valued on **LTM normalized free cash flow**, dictated:

> Equity value = LTM normalized FCF × (1 + 15%) ÷ (1 + 3%) × 35 + net cash

- **Normalized FCF** = GAAP CFO − after-tax interest income − extraordinary/one-time or temporary
  items that distort the long-term cash picture. Interest income stripped at a **dictated 18% tax
  rate** (explicitly not the 21% statutory rate). Capex deliberately not deducted (CFO-based
  definition); LTM capex shown as a *not used* reference. One-timers enumerated and user-confirmed
  each run rather than hard-coded.
- **Rationale for the strip** documented: interest income is a return on financial assets that the
  bridge credits separately as net cash — leaving the yield in the multiplied base double-counts.
- **Dilution** applied as a ÷1.03 haircut inside the formula per dictation; module forbids also
  rolling the share count forward (double count). Per-share uses the current diluted count.
- **35x multiple** dictated in follow-up (the original dictation omitted it; flagged and resolved).
- **Traps:** guest funds ("funds receivable/held on behalf of customers" and the matching payable)
  excluded from net cash on both sides; the seasonal CFO swing from funds payable kept in the base
  as seasonality, not a one-timer; interest income taken from the P&L line only, never from
  "other income (expense), net"; multi-class share count (A/B/H) vs Class A price.
- **Net cash definition** is a module default (cash + short-term investments − debt incl.
  converts, guest funds and restricted cash excluded) — not yet dictated; confirm on first run.
- Sensitivity: multiple 25–45x × growth 5–25%, with one-way strips on the normalized-vs-reported
  base and dilution 0/3/6%.

**New `methods/single-metric.md` (regenerated)** — shared mechanics M-1 through M-8 for the
single-metric forward multiple family added 2026-08-06: LTM base build with reconciliation, an
optional normalization step (standing adjustments applied mechanically, one-timers user-confirmed,
normalization bridge always shown), one-step growth roll, an optional dilution haircut with a rule
against double-counting it in the share count, explicit EV-vs-equity discipline before the bridge
decision, customer-funds exclusion from net cash, implied-market-multiple comparison, and a
pre-publication checklist.

**Regenerated `modules/app.md` and `modules/duol.md`** — the 2026-08-06 batch (single-metric
method, APP, DUOL) never made it into the live skill folder, so all three files are re-issued in
this update from the recorded dictations:

- **APP:** LTM FCF × (1 + 40%) × 40x = **equity value directly** — no net cash bridge, because the
  FCF base already carries interest income and expense; balance-sheet net debt shown as a
  *not used* reference chip.
- **DUOL:** LTM total bookings × (1 + 8%) × 8x, then net cash. Bookings taken from Duolingo's own
  non-GAAP disclosure (total, not subscription-only); never mixed with GAAP revenue.

**`SKILL.md`** routing tables updated: APP, DUOL, ABNB added to company modules;
`methods/single-metric.md` added to method modules.

## 2026-07-31 (b) — AMZN bridge dictated: net cash *and investments* included

The user confirmed the Amazon SOTP bridges to equity value through **net cash and investments**.
`modules/amzn.md` updated: the provisional definition is replaced by a dictated one — cash and
equivalents + marketable securities + **the investment portfolio at balance-sheet carrying value**,
less short- and long-term debt; operating and finance leases excluded and named in the exclusions
memo. The Anthropic stake is therefore credited at carrying value inside the bridge (same
convention as SpaceX in the GOOGL module) rather than carried at zero or separately marked; the
observable mark and the implied value at the user's $2.0T underwrite are shown as *not used*
reference chips each run. The 10-Q investment footnotes are required to split listed positions
(inside marketable securities) from private ones (inside other assets). Switching to a marked
non-operating block remains undictated — if ever adopted, the position must simultaneously come out
of the bridge (S-4a Rule 1).

## 2026-07-31 — Amazon (AMZN) module added

**New `modules/amzn.md`** — Amazon SOTP on the seven lines of the "net sales by groups of similar
products and services" disaggregation table, carried over from the user's prior spreadsheet model
(Q4 2024 – Q3 2025 LTM base), which this module supersedes.

**Multiples unchanged from the spreadsheet:** Online stores 2.0x, Physical stores 1.0x,
Third-party seller services 6.0x, Advertising services 10.0x, Subscription services 5.0x,
AWS 10.0x, Other 1.0x — all EV / NTM revenue.

**Growth rates refreshed at the user's instruction** (the spreadsheet's were set against a Q3
2025-era base and had gone stale), reset from the Q1 2026 print with Q4 2025 as cross-check:
Online stores 10% → 12%, Physical stores 5% (unchanged), 3P 10% → 14%, Advertising 20% → 24%,
Subscription 10% → 15%, AWS 20% → 28%. Other kept at 0% — judged deliberate conservatism rather
than staleness (line grew ~9% in FY 2025 but is ~$6B at 1.0x; immaterial).

**Flagged unresolved:** the spreadsheet *states* 2.0x for Online stores but its computed row value
implies **1.5x** (261,855 × 1.10 × 1.5 = 432,060.75) — a ~$150B gap. 2.0x carried per "multiples
stay the same"; module requires asking the user which governs and includes a one-way 1.5x/2.0x
toggle in the report until resolved.

**Also flagged open:** net cash definition not yet dictated (the spreadsheet stopped at the sum of
parts with no bridge; a provisional GOOGL-style definition is proposed for confirmation), and the
**Anthropic stake** — Q1 2026 included $16.8B of pre-tax gains on it, and the user underwrites
Anthropic at $2.0T in the GOOGL module, so a consistent AMZN treatment could be worth hundreds of
billions; carried at zero pending dictation, named in the exclusions memo.

**Documented traps:** disaggregation table vs. NA/International/AWS reportable segments (never
mix); 3P line is fee revenue, not GMV; Prime Day quarter shifts distorting single-quarter YoY;
FX inside reported line growth (~2–3pp tailwind in the quarter the rates were set — cFX shown
alongside in every reality check). Sensitivity grid: AWS multiple (rows) × 3P multiple (columns),
plus a one-way on the AWS growth rate.

`SKILL.md` routing table and `methods/sotp.md` referenced-by line updated.

## 2026-07-26 (e) — Report output is hand-authored rich HTML

**The markdown intermediate and the pandoc conversion step are removed.** The report is now written
directly as HTML with `create_file`. The prior route authored markdown and converted it, which
produced a *styled* document rather than a designed one and could not carry the components a
valuation actually needs. `SKILL.md` states the rule plainly: the deliverable is always rich,
self-contained HTML, never markdown, and length is never a reason to downgrade the format. A note
clarifies that the skill's own source files stay markdown — that is the skill format, unrelated to
the deliverable.

**New "Required components" section**, specifying real HTML/CSS components rather than tables with
text in them:

- **Headline value card** — per-share value dominant, price and as-of date beside it, upside badge
- **Bridge waterfall** — CSS-only proportional bars across operating EV, corporate cost (deducted),
  non-operating assets, and net cash, with deductions in a contrasting colour. Flagged as the single
  most useful component: it is where a reader sees how much of the answer sits outside the operating
  businesses.
- **% of total value bars** inline in the build-up table, so line dominance reads without comparing
  numbers
- **Sensitivity heatmap** with graded intensity, the base case bordered, and the breakeven cell
  annotated
- **Assumption provenance badges** — `user-dictated` / `module` / `override` / `estimated` — which
  is what keeps the report auditable months later
- **Reference-mark chips** — the mark used shown prominently, the observable mark muted and labelled
  *not used*

**Styling requirements extended** with tabular figures for numeric alignment, callout blocks for the
double-count warnings and traps (so they don't read as ordinary prose), visually distinguished total
rows, and a `@media print` block. Self-contained, offline-rendering, and no-emoji rules retained.

**`modules/googl.md` report notes** gained module-specific HTML requirements: a four-bar waterfall
with the ~$480B corporate cost rendered as a deduction, a dedicated callout naming which
double-count convention is in force (it has reversed once, and old reports need to be
distinguishable), and the Anthropic mark shown with its observable-mark chip.

Also fixed a duplicated list number in the report structure.

## 2026-07-26 (d) — Corporate cost block added; net cash simplified; SpaceX mark retired

**New fourth block: capitalized corporate cost, deducted.** The bridge is now
*operating EV − capitalized corporate cost + non-operating assets + net cash = equity value*.
GOOGL formula, per the user: **TTM Alphabet-level activities cost × 1.2 × 20.0x**.

New `methods/sotp.md` **S-3b** carries the generic mechanic — a revenue-multiple SOTP implicitly
assumes each line's multiple reflects that line's costs, so group-level costs above the segments are
priced by nothing and silently vanish. Four standing checks: source the figure from the segment
reconciliation rather than a derived residual; inspect the TTM window for one-offs, since a
capitalization multiple applies to a fine or severance charge just as it does to recurring cost;
check the growth roll against the line's run-rate **and state which way the gap cuts**, because on a
deducted cost the polarity inverts (understating growth flatters the valuation); and name any
multiple asymmetry against the revenue lines explicitly.

**`modules/googl.md` — new "Capitalized Corporate Cost Block" section.** Documents what Alphabet
puts in the line (AI-focused shared R&D as the primary driver, corporate shared costs including
certain fines and settlements, severance and office-space charges, and the hedging gains/losses
already excluded from the revenue build — so no double count). Four traps recorded:

- **Trap A** — the line is running ~+78% YoY ($3,027M in Q1 2025 to $5,391M in Q1 2026, ~$5.8B in
  Q2 2026) against a +20% roll; understating a deducted cost flatters the valuation.
- **Trap B** — fines, settlements, and severance land here and get multiplied by 24 (1.2 × 20).
  Inspect and name them; normalize only on instruction.
- **Trap C** — the cost is charged at 20.0x while the revenue it supports is credited at 10.0–12.0x.
  Stated once as a fact.
- **Trap D** — at roughly $20B TTM the deduction is on the order of $480B, comparable to the entire
  non-operating asset block. Not a rounding item.

It comes from the press release segment table, so it needs no additional document.

**Net cash simplified, and the double-count rule inverted.** Per the user: net cash = total cash,
cash equivalents and marketable securities **taken whole, including the SpaceX position** — less
current and long-term debt. At 6/30/26: $242,474M − $98,165M = **$144,309M ($11.80/share)**, with an
optional 10-Q refinement adding $14,126M of non-current marketable equity securities (the restricted
remainder of SpaceX) to reach $158,435M ($12.95/share).

The consequence is that the double-count rule now points the other way: **anything inside the cash
caption must not appear in the asset block.** SpaceX and the ~$7.1B of other marketable equity
securities are therefore removed from the block; non-marketable securities sit outside the caption,
so Anthropic, Waymo, and Databricks are unaffected. `methods/sotp.md` S-4a Rule 1 rewritten to state
both conventions as defensible, require the report to name which is in force, and require the check
to run in both directions.

**SpaceX mark retired.** The $2.0T underwrite is no longer used; the position flows through net cash
at balance-sheet value. **Anthropic is now the only holding carried at a user mark** ($2.0T entity ×
~14% = $280.0B). Revised block: Anthropic $280.0B + Waymo $100.0B + Databricks ~$2.7B =
**~$382.7B (~$31.29/share)**, down from ~$487.7B.

**A welcome side effect:** because the cash caption is now taken whole, the marketable-securities
debt/equity split from the 10-Q footnote is no longer required. Press releases alone are sufficient
for the net cash bridge; the 10-Q is needed only for the optional $1.15/share refinement. The
"Documents Required" section was updated accordingly.

**Sensitivity extended** with a corporate-cost block: multiple at 10x/15x/**20x**/25x and growth roll
at 1.0/**1.2**/1.4/1.8 (the last approximating run-rate). Stake-block scenarios and the Anthropic
ownership band (12–16%, ±$6.6/share) retained.

## 2026-07-26 (c) — User supplies the press releases

The skill now assumes the user attaches the company press releases needed for the calculation, and
reads what it's given rather than going out to fetch financials. Fetching is the exception.

**New `SKILL.md` "Inputs" section**, ahead of the core principles. States the standing default,
lists what press releases are expected to cover (revenue/segment table, balance sheet, share
count), and — more usefully — carries a table of **what a press release will not give you and where
to get it instead**: current market price, the marketable-securities debt/equity split, stake
valuations and ownership percentages, and any figure the company simply doesn't disclose. Standing
rule added: if a needed document is missing, name the specific document and period and ask, rather
than silently substituting fetched data for the source the user intended to provide.

**`SKILL.md` Step 2 rewritten** from "gather financial inputs" to a three-part sequence:

- **2a Document check** — right company, enough consecutive non-overlapping periods, required
  tables present, consistent basis. Report findings before extracting, so a gap surfaces before the
  arithmetic rather than inside it.
- **2b Derive missing quarters by subtraction** — Q1 = H1 - Q2, Q3 = 9M - H1, Q4 = FY - 9M — rather
  than asking for a document the supplied set already implies, with the derivation shown.
- **2c Extract**, then fetch only what the documents cannot supply.

**`methods/sotp.md` S-1** gained the same subtraction rule for building a TTM base.

**`modules/googl.md` — new "Documents Required" section** naming the four press releases needed and
flagging **the one gap that actually breaks the model**: Alphabet's press release balance sheet
shows "marketable securities" as a single line, while the debt-vs-equity split that the net cash
definition depends on lives only in the 10-Q fair value footnote. Three-step fallback specified —
ask for the 10-Q, ask the user to confirm the figure, or present net cash **both ways** with the
difference labelled as the amount at risk of double counting. Never pick one silently. The figure
to strip was $87,063M at 6/30/26 and moves every quarter, so it cannot be carried forward.

**Description updated** to trigger on attached or referenced press releases.

## 2026-07-26 (b) — User-dictated stake marks; Waymo on an attributable basis; gross-of-tax

Three decisions taken by the user, installed into `modules/googl.md`:

1. **Waymo is attributable, not entity-based.** The $100B mark is Alphabet's own share and is
   *not* multiplied by the ~80% ownership estimate ($80.0B -> $100.0B). Because two conventions
   now coexist in the same table (Anthropic and SpaceX are entity marks x ownership; Waymo is
   direct), every holdings table carries a **basis column**, and the module warns that applying
   ownership to Waymo would silently cut $20B. Noted that an attributable mark does not
   self-adjust for future dilution — a new Waymo round is a prompt to revise, not an automatic
   reduction. Coherence check added: $100B at ~80% implies a ~$125B entity value, essentially the
   February 2026 round's $126B post-money.
2. **The block is valued gross of tax on unrealized gains.** The exclusions memo now quantifies
   what that leaves out rather than posing it as an open question: ~22% (implied by Q2 2026's
   $99.0B gain against a $21.9B provision) on the ~$488B block is ~$107B, or **$8.77/share**.
3. **Anthropic underwritten at $2.0T, SpaceX at $2.0T, with SpaceX's market capitalization
   explicitly not used.** The user reviews these periodically.

**New rule, generalized into `methods/sotp.md` S-4a Rule 2: a dictated mark beats every observable
mark.** The rule previously said to mark holdings to current market; it now defers to a
user-dictated mark where one exists, with market cap, last round, and carrying value demoted to
reference points that must still be **displayed alongside and flagged as not used** — the review
cadence depends on those reference points staying visible. Absent a dictated mark, mark to latest
observable as before.

**Resulting block (July 2026 baseline):** Anthropic $280.0B (14% x $2.0T), Waymo $100.0B
(attributable), SpaceX $98.0B (4.9% x $2.0T), Databricks ~$2.7B, other marketable equity ~$7.1B,
unnamed non-marketable at zero. Total **~$487.7B, ~$39.88/share** against $4.68/share of net cash —
up from ~$299B under the prior market-marked version.

**Sensitivity reworked.** The block sensitivity is now a five-scenario ladder (zero / carrying /
observable marks / **dictated marks, base** / dictated less tax). Added an **ownership sensitivity**,
which at a $2.0T underwrite is worth $20B — **$1.64/share** — per percentage point for Anthropic and
SpaceX alike; since neither percentage is an Alphabet disclosure, the module requires a band
(Anthropic 12-16%, SpaceX 4-6%) rather than a point estimate.

**New "Stake marks vs. observable marks" table** in the assumption-vs-reality section, mirroring the
growth-rate treatment: dictated vs latest observable vs ratio (Anthropic ~2.1x, SpaceX ~1.3x, Waymo
~1.0x), with two standing observations — SpaceX is the only mark set against a live public price and
so is falsifiable daily, and Anthropic is the block's largest single line at $280B.

## 2026-07-26 — Non-operating asset block; Waymo and the stake portfolio added to GOOGL

**New three-block bridge.** Equity value is now *operating EV + non-operating assets + net cash*,
with blocks 2 and 3 never collapsed into one line. Added `methods/sotp.md` **S-4a** governing the
non-operating block, with three rules: strip stakes out of the cash caption before computing net
cash; mark holdings to current market rather than balance-sheet carrying value; label the source of
every ownership percentage and re-check it each run. S-4a also requires an explicit gross-vs-net-of-
tax choice on unrealized gains. Two new entries in the S-8 failure-mode checklist (stakes hidden
inside cash; stale stake marks). `SKILL.md` Step 4 split into 4a (non-operating assets) and 4b
(net cash), with the report structure updated to match.

**`modules/googl.md` — major revision.**

- **Waymo added** at the user's dictated $100B entity mark. Default treatment is entity value x
  Alphabet's ~80% ownership = $80.0B attributable, keeping Waymo consistent with every other line
  in the block; the module flags that if the user meant $100B as Alphabet's attributable share
  instead, the difference is ~$20B (~$1.60/share). Documented that Waymo creates no double count
  (Other Bets is excluded from the revenue build) and that the segment's operating loss is not
  charged anywhere.
- **Stake portfolio added** — Anthropic (~14%, $965B post-money), SpaceX (~4.9% post-xAI-merger and
  IPO, marked to market cap rather than the $94.1B 6/30/26 carrying value), Databricks (~1-3% est.,
  $134B), other marketable equity securities (~$7.1B 10-Q residual), and the unnamed remainder of
  non-marketable securities carried at zero. Ownership-sourcing discipline documented: none of
  these percentages are Alphabet disclosures.
- **Net cash definition rewritten** to financial assets only. The Q2 2026 10-Q showed that
  "cash, cash equivalents and marketable securities" of $242,474M **includes $87,063M of marketable
  equity securities, $80.0B of it SpaceX**, with a further $14,126M of SpaceX non-current. Net cash
  is now cash and equivalents plus marketable *debt* securities less debt = $57,246M at 6/30/26,
  against $144,309M under the previous naive definition — an $87B double count avoided.
- **Assumption-vs-reality check corrected.** Against the Q2 2026 print every dictated growth rate
  sits at or below reported run-rate, Cloud most of all (+81.8% reported vs 60% dictated). This
  reverses the module's original framing, which had assumed the Cloud assumption was aggressive.
- **Trap 1 extended** — Google Cloud now also contains TPU system product sales, so the reported
  segment bundles GCP, Workspace, and hardware; the module notes hardware arguably does not merit a
  software multiple.
- **New dilution flags** in the share-count section: mandatory convertible preferred issued in
  Q2 2026, buybacks at zero against $30.5B of common issuance and a registered $40B ATM.
- **Sensitivity extended** with a one-way stake-block sensitivity (zero / carrying / market /
  market-less-tax), since SpaceX's post-IPO move made that spread live.
- **Exclusions memo** gained deferred tax on unrealized stake gains (~22% implied by Q2 2026), the
  unnamed non-marketable remainder, and Other Bets ex-Waymo.

## 2026-07-26 — Skill created

**`SKILL.md`** — core framework established. Eight-step workflow: route to company module →
confirm assumption ledger → gather primary-source financial inputs → run the method module → net
cash bridge → equity and per-share bridge → sensitivity → assumption-vs-reality check → exclusions
memo. Five core principles, the first being that **dictated assumptions are authoritative** — the
skill never substitutes a multiple or growth rate that seems more reasonable, it applies what was
given and flags divergence factually. Output is a self-contained styled HTML report saved to the
per-ticker workspace folder, following the same CSS and badge conventions as the earnings-analysis
skill so deliverables look consistent.

**`methods/sotp.md`** — shared sum-of-the-parts mechanics (S-1 through S-8): TTM revenue build from
four trailing quarters with a required reconciliation to reported total revenue, one-step growth
roll to NTM, multiple application with explicit EV-vs-equity discipline, balance sheet bridge,
per-share conventions, market comparison including the reverse-engineered implied market value of
operations, two-way sensitivity with a breakeven cell, and a pre-publication checklist of the seven
failure modes that most often survive into a finished SOTP.

**`modules/googl.md`** — Alphabet SOTP module. Five business lines with the user's dictated
multiples (Search & other 10.0x, YouTube ads 10.0x, Google Network 1.0x, Subscriptions/platforms/
devices 10.0x, Google Cloud 12.0x) and growth rates (15% / 10% / 0% / 12% / 60%); Other Bets
excluded and carried at zero. Four documented disclosure traps: (1) **GCP is not a disclosed
line** — Alphabet reports Google Cloud including Workspace, so the GCP-specified multiple and
growth are applied to the broader segment with a required flag, and a GCP/Workspace split must be
user-supplied rather than estimated; (2) YouTube subscription revenue sits in
subscriptions/platforms/devices, not the YouTube ads line; (3) hedging gains/losses excluded from
the build-up but retained in the reconciliation; (4) segment-restatement handling. Net cash defined
as cash + marketable securities less short- and long-term debt, with non-marketable securities and
operating leases explicitly excluded and named in the exclusions memo. Sensitivity grid on Search
multiple (rows) × Cloud multiple (columns).

**`modules/_template.md`** — scaffold for adding new company methodologies, structured around the
questions a complete module must answer.

## Conventions

- Company modules override method modules where they conflict — that is what they exist for.
- Permanent assumption changes are written back into the module and logged here with a date.
  One-off what-ifs stay in the conversation and are labelled as overrides in that run's ledger.
