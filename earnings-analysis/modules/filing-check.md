# Filing Check — Shared Module (10-Q / 10-K pass, and the annual proxy pass)

Loaded by the Filing Pass and Proxy Pass entries in core SKILL.md. Installed 2026-12-02; piloted on `orcl.md`, `amzn.md`, `afrm.md` and `cohr.md`, the first modules to carry a Filing Watch block.

A shared module for the periodic filing that follows an earnings print. The earnings report is built from the release and the call, which management curates. The 10-Q / 10-K is reviewed or audited, carries legal liability, and holds notes the release leaves out. This module reads the filing for what it **adds, changes or contradicts**, and nothing else.

**It is a second pass, not part of the earnings run.** The filing can land the same day as the release or weeks later. The earnings report never waits for it.

**It is a diff, not a summary.** Every section reports only (a) numbers the release and call did not give, (b) wording that changed against the prior filing, or (c) anything that changes a read in the earnings report. A filing that adds nothing material gets a one-line result.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies across the earnings report and the addendum: a figure the earnings report already carries is not repeated here; the addendum cites the section ("per 3g") and reports only the change.

| Topic | Owner | Everyone else |
|---|---|---|
| Which filing, equivalents for non-US issuers, comparison base | **F-0** | — |
| Differences between the filing and the release / call | **F-1** | — |
| The ten required disclosure blocks — revenue detail; taxes, investments and other income; customer concentration; segment note; inventory; commitments; debt; cash-flow detail; shares, dilution and buybacks; legal, related-party and subsequent events | **core 3a-2, 3b-2, 3d-2, 3d-3, 3f-2, 3f-3, 3f-4, 3g-2, 3g-3, 3j-2** — F-2 refreshes them | F-3 does not repeat them |
| Filing-only numbers outside those blocks (capitalized costs, useful lives, goodwill and acquisitions, anything new in the notes) | **F-3** | company Filing Watch adds rows, never a second table |
| Wording changes against the prior filing (risk factors, estimates, legal, controls, subsequent events) | **F-4** | core 3h owns call-language shifts; F-4 owns filing-language shifts |
| Insider trading plans, new exhibits | **F-5** | the buyback table is core 3g-3 |
| Company-specific watch items | **the company module's Filing Watch block**, rendered in **F-6** | — |
| Annual-only items (10-K) | **F-7** | — |
| Management incentives from the proxy statement — pay mix, bonus criteria, equity conditions | **F-9** (its own annual pass) | earnings reports quote the incentive card, never rebuild it |
| What changes in the earnings report's signals and pillar verdicts | **F-8** | — |
| Thesis check of Yi's notes (only when `<TICKER>_Thesis.md` is on file) | **`thesis.md` TH-6b**, rendered at the top of F-8 | a verdict that changes also gets an F-8 table row |

---

## F-0. Document Set, Equivalents, Comparison Base

**Documents (all primary; Source Discipline applies):**
1. The filing for the period, from SEC EDGAR or the company IR site, saved per SKILL.md Step 0a item 4 (`<TICKER>_Q<n>_<YYYY>_10Q_EDGAR.<ext>`).
2. The comparison filing: the **prior quarter's 10-Q** for wording (F-4), and the **prior-year same-quarter 10-Q** for YoY numbers. For a 10-K: the prior 10-K for both, plus the Q3 10-Q for risk-factor wording added during the year.
3. The earnings report already written for the period, with its release and transcript. If no earnings report exists, run F-1 against the release alone and say so.

**Equivalents for issuers that do not file a 10-Q / 10-K:**

| Issuer type | Interim filing | Annual filing | What to expect |
|---|---|---|---|
| US domestic | 10-Q | 10-K | No Q4 10-Q: derive Q4 as the 10-K minus the nine-month 10-Q |
| Foreign private issuer on a US exchange | 6-K carrying interim financial statements | 20-F (40-F for Canadian issuers) | Risk factors and most governance items are annual only; interim notes are thinner |
| Hong Kong | Interim report (half year); quarterly updates are voluntary | Annual report | The results announcement comes first; the full report with notes follows weeks later |
| Korea | Quarterly and half-year business reports (DART) | Annual business report | Customer and segment detail varies by company |
| Japan | Semi-annual securities report; quarterly tanshin for Q1 and Q3 | Annual securities report (yuho) | The tanshin has few notes; the yuho is the 10-K equivalent |
| Taiwan | Quarterly consolidated financial statements (MOPS) | Annual report | Notes are detailed; narrative risk disclosure is thin |

Where the interim filing has no equivalent of a section below (risk factors, insider plans), write "annual only — next in [filing]" and move on.

**Timing.** State the filing date and the gap to the earnings release. A filing that is late against the company's own pattern, or an NT 10-Q / NT 10-K notice, is itself a flag — report it first.

---

## F-1. Reconciliation to the Release and Call

Three checks, each a short table of differences only:

| Check | What to compare | Report when |
|---|---|---|
| Numbers | Income statement, balance sheet, cash flow in the filing vs the release | Any line differs (reclassification, a subsequent adjustment, rounding beyond presentation) |
| Explanations | MD&A's stated drivers of revenue, margin and cost changes vs the CFO's remarks | MD&A quantifies a driver the call left vague, names a driver the call omitted, or ranks drivers differently |
| Qualifications | Statements on the call (demand, backlog, liquidity, a contract) vs the filing's wording on the same subject | The filing adds a condition, a risk or a limit the call did not mention |

MD&A often gives the dollar effect of price, volume, mix, FX and acquisitions on each line. Where it does, add those figures to the read in the earnings report's 3a / 3b by reference; do not rebuild the tables.

---

## F-2. Refresh of the Required Disclosure Blocks

The earnings report carries ten required blocks (core 3a-2, 3b-2, 3d-2, 3d-3, 3f-2, 3f-3, 3f-4, 3g-2, 3g-3, 3j-2). When the report was written before the filing, some rows read "latest filed — [earlier period]" or "pending". This section brings them up to date.

- Re-render only the blocks with rows that were stale or pending, now from this filing. A block the earnings report already built from this filing is listed as "already on this filing" and not re-rendered.
- Under each refreshed block, one line on what moved against the prior filing and whether it changes the block's read.
- **3g-3 dilution check:** restate the quarter's net share change and gross dilution against Yi's dilution assumption, now on the filing's actual share roll-forward.
- **3g-2 lease check:** restate free cash flow after finance-lease principal on the full cash-flow statement.

If every block was already on this filing: "Required blocks already on this filing — no refresh."

---

## F-3. Other Numbers Only in the Filing

A residual sweep for what the ten required blocks do not cover. One table; a row appears only when the item exists for the company **and** moved or is new.

| Area | What to pull | Where it usually sits |
|---|---|---|
| Capitalized costs | Capitalized software, contract-acquisition costs, capitalized interest | Accounting policies / PP&E notes |
| Useful lives and other estimate changes | Old and new estimate, assets affected, dollar effect on operating income | Accounting estimates paragraph |
| Goodwill and intangibles | Impairment-test commentary; reporting units with thin headroom; acquisition price allocations | Goodwill / acquisitions notes |
| PP&E by class | Construction in progress vs assets in service | PP&E note |
| Anything else new | A note, table or line that was not in the prior filing | — |

Where a number feeds a table the earnings report already rendered, state the corrected or added value and the section it belongs to.

---

## F-4. Wording Changes Against the Prior Filing

Compare section by section with the prior filing. Only changes go in the table.

| Section | Prior wording (filing) | This filing's wording | Read |
|---|---|---|---|

**Sections to compare:**
- **Risk factors.** A 10-Q states only material changes since the 10-K, so every addition is deliberate. Capture new risks, removed risks, and reworded ones where a possibility became an occurrence ("could" → "has").
- **Critical accounting estimates and changes in estimates.** Any change with a disclosed dollar effect; any new judgment area.
- **Legal proceedings and contingencies.** New matters, changed status, new or increased accruals, a "reasonably possible loss" range appearing or widening.
- **Liquidity wording.** Sufficiency statements ("for at least the next 12 months"), going-concern language, covenant commentary.
- **Controls.** Material weaknesses, remediation status, changes in internal control.
- **Subsequent events.** Everything listed; mark which were already known from the call.
- **Known trends in MD&A.** New or dropped trend statements.

**Disclosure-drop discipline:** a number or statement the prior filing gave that this one omits is a change. Record it as "not repeated — last given [filing]: [value]".

If nothing changed materially: "No material wording changes vs [prior filing]."

---

## F-5. Insider Plans and Exhibits

- **Insider trading plans** — directors' and officers' Rule 10b5-1 plans adopted or terminated in the quarter: who, how many shares, plan end date. Sales under these plans show up later; this is the early notice.
- **New exhibits** — credit agreements, amendments, material contracts, executive agreements. One line each on what it is and the term that matters.

---

## F-6. Company Filing Watch

Render the company module's **Filing Watch** block, if it has one: one row per watch item, with this filing's value, the prior value and the read, each pointing to the module section it feeds. A company with no Filing Watch block skips F-6.

**Contract for a Filing Watch block (lives in the company module):**

| Watch item | Where it sits in the filing | Feeds | What would change the read |
|---|---|---|---|

- Three to ten rows. Each row ties to a pillar or tracker the module already has; a row that feeds nothing does not belong.
- Name the note by topic, not by number — note numbers move.
- Durable framings only. Counterparty names and amounts are captured at runtime, per the module's anti-hardcoding rule.
- A watch item whose number is already rendered by F-3 is not rendered twice: F-3 shows the number, F-6 shows the read.

---

## F-7. Annual Extension (10-K / 20-F only)

Run F-1 to F-6, then add:

- **Business description** — changes in how the company describes its products, customers, suppliers, competitors and seasonality; sole-source suppliers; headcount.
- **Full risk-factor comparison** against the prior 10-K, grouped: new, removed, materially reworded.
- **Properties** — owned vs leased footprint, new sites, capacity statements.
- **Auditor's report** — critical audit matters: any added, dropped or changed; any change of auditor.
- **Full-year notes that have no interim version** — the complete tax note, geographic revenue and long-lived assets, 10% customers, valuation-account schedule, list of subsidiaries.
- **Dilution pace review** — re-establish the company's pace from the new 10-K per SKILL.md 3c-2b (guidance checked against two to three fiscal years of gross equity-compensation issuance, one-offs excluded). Output the updated `dilution-register.md` row, and say whether the pace changed.
- **Q4 derivation** — fourth-quarter figures for any line the earnings report could not source, as the full year minus nine months, labelled derived.
- **Proxy** — not part of this pass. The proxy statement lands later and gets its own pass (F-9).

---

## F-8. What Changes

The verdict of the pass. One table, then one sentence.

**Thesis check first.** When Yi's thesis notes are on file (`<TICKER>_Thesis.md` in the company folder), F-8 opens with a thesis check per `thesis.md` TH-6b: the TH-5 layout, re-grading only the notes this filing bears on, while the others carry their previous verdict (TH-7) marked "(no new evidence)". A verdict that changes also gets a row in the table below. The pass reads the thesis file and never writes to it.

| Earnings-report signal or module pillar | Before | After the filing | Evidence (section) |
|---|---|---|---|

- List only signals, pillar verdicts, watch items or valuation inputs that the filing **moves**. An unchanged signal is not listed.
- If nothing moves: "Filing consistent with the earnings report — no signal changes." That sentence, the F-2 refresh, any F-6 rows and the thesis check (when Yi's notes are on file) are the whole addendum.
- Do not re-score the quarter. The earnings report's bottom line stands unless a row here changes it, in which case say which sentence of the bottom line no longer holds.

---

## F-9. Proxy Pass — Management Incentives (annual)

A separate pass, run once a year when the proxy statement is filed (usually three to four months after fiscal year-end), and again whenever an 8-K reports a new pay arrangement or a special award. The question it answers: **what is management paid to do, and is that pay earned by performance or by staying?**

**Documents.** The definitive proxy statement (DEF 14A) and the prior year's, for the comparison. Some companies put the same content in an amended 10-K (Part III). Non-US issuers:

| Issuer type | Where pay disclosure sits | What to expect |
|---|---|---|
| Foreign private issuer on a US exchange | 20-F, directors and senior management section | Often aggregate pay only; plan terms in exhibits |
| UK / Europe | Remuneration report in the annual report | Detailed: metrics, weights, targets, outcomes |
| Hong Kong | Annual report — directors' emoluments, share scheme disclosures | Pay by director; scheme terms, few targets |
| Japan | Annual securities report (yuho) — officer remuneration policy | Policy and totals; individuals only above the disclosure threshold |
| Korea | Annual business report — executive remuneration | Individuals above the disclosure threshold |

Where the filing gives less than a table asks for, the row reads "not disclosed" — that gap is itself part of the read.

### F-9a. Pay mix — performance or tenure

For the CEO, and for the other named executives as a group, at **target** value:

| Component | $ | % of target total | Earned by |
|---|---|---|---|
| Base salary | | | tenure |
| Annual bonus (target) | | | performance |
| Time-vested equity (RSUs, time-vested options) | | | tenure |
| Performance-vested equity (PSUs, performance options) | | | performance |
| Other (perquisites, retirement, one-off cash) | | | — |
| **Cash vs stock split** | | | |
| **Performance-conditioned share of target pay** | | | |

Classification rule: an award that vests simply by staying employed is **tenure**, even though its value moves with the share price. Only awards with a stated performance condition count as **performance**. State the two shares side by side.

### F-9b. Annual bonus — the criteria

| Metric | Weight | Threshold / Target / Maximum | Actual | Payout % | How the metric is defined (what is excluded) |
|---|---|---|---|---|---|

- Capture every metric, including individual or strategic objectives, and any discretionary modifier.
- Record the **definition**: "adjusted" metrics exclude items (stock compensation, acquisitions, restructuring, currency). The exclusions are where the incentive bends.
- Record any adjustment the compensation committee made to the formula result, with its stated reason.

### F-9c. Equity awards — the conditions

| Award | Share of grant value | Vesting schedule | Performance condition | Performance period | Payout range | On departure / change of control |
|---|---|---|---|---|---|---|

- For performance awards: the metric (relative shareholder return against a named peer group or index, absolute share-price hurdles, operating metrics), the target level if disclosed, and whether it is measured once at the end or year by year.
- Special, retention, sign-on and "mega" grants get their own rows: size, why, and the conditions.
- Note holding requirements after vesting, and clawback terms.

### F-9d. What changed against the prior proxy

| Item | Prior year | This year | Read |
|---|---|---|---|

Metric added, dropped or re-weighted; target set below the prior year's actual; a shift between tenure and performance equity; a new special award; a peer-group change; discretion used to lift a payout.

### F-9e. Alignment facts

| Item | Value | Source |
|---|---|---|
| CEO and insider ownership (shares and % of the company) | | |
| Ownership guideline, and whether it is met | | |
| Shares pledged or hedged by insiders; the policy | | |
| "Most important measures" the company lists in its pay-versus-performance disclosure | | |
| Compensation actually paid vs shareholder return, last three years | | |
| Say-on-pay vote result at the last meeting | | |

### F-9f. Reads

- **Performance or tenure** — the performance-conditioned share from F-9a, and its direction against last year.
- **What the metrics reward** — growth, margin, cash, returns or share price. Revenue-only bonuses reward growth at any cost; per-share metrics reward buybacks; metrics that exclude stock compensation reward paying in stock. Say which behavior this plan pays for.
- **How hard the targets are** — targets against the prior year's actual and against guidance; a run of payouts above target points to soft targets.
- **Discretion** — formula results overridden upward are a flag; downward overrides are a credit.
- **Link to the quarter** — the metrics management is paid on are the ones most likely to be managed. Name them, so the earnings report watches their definitions and adjustments (core 3b, 3e, 3g-3).

### F-9g. Output

- **Deliverable:** `<TICKER>_<FY>_Proxy_Incentives.html` in the company folder, built like the earnings report. Order: F-9f reads → F-9a → F-9b → F-9c → F-9d → F-9e.
- **Incentive card:** a five-line summary saved as `<TICKER>_Incentives.md` in the company folder — performance-conditioned share, cash vs stock split, bonus metrics with weights, equity conditions, and the one change that matters. Earnings reports quote this card; they do not rebuild it.
- A company with no proxy yet (recent listing): use the pay section of the registration statement, labelled.

---

## Output

- **Deliverable:** a short self-contained HTML addendum in the company folder, built the same way as the earnings report: `<TICKER>_<PERIOD>_Filing_Addendum.html`. Order: timing line → F-8 (opening with the thesis check when Yi's notes are on file) → F-1 → F-2 → F-6 → F-3 → F-4 → F-5 → (F-7 for annual filings). The verdict leads.
- **The earnings report is not rewritten.** The addendum is a separate file that cites the report's section IDs.
- **Nothing material:** still write the addendum, but it is the one-line F-8 result plus the F-2 refresh.
- **Length:** proportional to what changed. No section is padded to look complete.
