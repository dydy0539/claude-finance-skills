# Alphabet (GOOGL / GOOG) — Valuation Module

**Method:** Sum of the parts — read `methods/sotp.md` for the mechanics.

Alphabet is valued in four blocks: (1) the operating businesses, decomposed into Alphabet's
disclosed revenue lines, rolled forward one year and multiplied; (2) a **capitalized corporate cost
block**, deducted, covering Alphabet-level activities that no segment carries; (3) a **non-operating
asset block** holding Waymo, Anthropic, and other private stakes; and (4) a **net cash bridge** that
now deliberately includes the marketable equity securities sitting in the cash caption.

The four-block structure exists because Alphabet's unallocated costs and its stake portfolio are
both too large to leave in a footnote. Alphabet-level activities ran a $5.4B operating loss in
Q1 2026 and roughly $5.8B in Q2 2026 — a cost pool no segment multiple prices — while the private
stakes and Waymo carry hundreds of billions of value that no revenue line captures.

---

## Dictated Assumptions

Specified by the user and authoritative. Apply exactly; do not substitute.

### Operating businesses

| Business line | Growth rate (TTM → NTM) | EV / NTM revenue multiple |
|---|---:|---:|
| Google Search & other | 15% | 10.0x |
| YouTube ads | 10% | 10.0x |
| Google Network | 0% | 1.0x |
| Google subscriptions, platforms, and devices | 12% | 10.0x |
| Google Cloud | 60% | 12.0x |

All multiples are applied to **NTM revenue** and are therefore enterprise-value multiples. This
block sums to an enterprise value of operations, before the balance sheet and the stake portfolio.

### Corporate cost (deducted)

| Item | Growth (TTM → NTM) | Multiple | Treatment |
|---|---:|---:|---|
| Alphabet-level activities operating cost | **×1.2 (+20%)** | **20.0x** | **Deducted** from the total |

Capitalized corporate cost = TTM Alphabet-level activities cost × 1.2 × 20. Subtract it from the
sum. This is the operating cost pool that no segment multiple prices, so leaving it out would
credit Alphabet with revenue whose supporting costs are invisible.

### Non-operating assets

| Asset | Basis | Mark |
|---|---|---:|
| Anthropic | Entity value × Alphabet ownership | **$2.0T entity value (user's mark)** |
| Waymo | **Attributable directly** — no ownership multiplier | **$100B to Alphabet (user's mark)** |
| Other private stakes | Entity value × ownership, latest observable | researched per run |
| SpaceX | **Not valued here** — captured inside net cash at balance-sheet value | see below |

**Anthropic is the only holding carried at a user mark.** SpaceX's underwrite is retired: the
position now flows through net cash at its balance-sheet carrying value, so neither the $2.0T mark
nor the market capitalization is used. Every other holding is marked to latest observable.

**The block is valued gross of tax on unrealized gains** (user's decision). See the exclusions memo
for the size of what that leaves out.

**Two conventions coexist here, deliberately.** The Anthropic mark is an *entity* value and gets
multiplied by Alphabet's ownership. The Waymo mark is already *Alphabet's attributable share* and
must not be multiplied by anything. Carry a basis column in every table so the distinction survives
into the report — applying the ownership percentage to Waymo would silently cut $20B.

---

## Alphabet's Disclosed Revenue Lines — Mapping and Traps

| As disclosed by Alphabet | Treatment | Note |
|---|---|---|
| Google Search & other | Line 1 | Search plus ads on other Google properties (Maps, Gmail, Play). Overwhelmingly Search. |
| YouTube ads | Line 2 | **Advertising only.** YouTube subscription revenue is *not* here. |
| Google Network | Line 3 | Third-party properties (AdSense, AdMob, Ad Manager). The structurally declining line. |
| *Google advertising* | — | Subtotal of lines 1–3. Do not use as a line; it would double-count. |
| Google subscriptions, platforms, and devices | Line 4 | YouTube Premium/Music/TV, NFL Sunday Ticket, Google One (includes Gemini access), Play, Pixel. |
| *Google Services* | — | Subtotal of lines 1–4. Do not use as a line. |
| Google Cloud | Line 5 | See the GCP mapping note below. |
| Other Bets | Excluded from revenue build | Waymo is valued separately in the non-operating block — see the double-count note there. |
| Hedging gains (losses) | Excluded | Not an operating business; no multiple applies. Retain in the reconciliation. |
| *Total revenues* | — | Reconciliation target. |

### Trap 1 — "GCP" is not a disclosed line

The dictated methodology names **Google GCP** at 12.0x and 60% growth. Alphabet does **not**
disclose GCP separately: the reported **Google Cloud** segment bundles GCP infrastructure and
platform services with Google Workspace *and*, since 2025, **product sales of TPU systems**.

**Default treatment:** use the reported Google Cloud segment revenue, labelled throughout as
"Google Cloud (as reported; includes Workspace and TPU system sales)". Do not strip components out
with an assumed split.

**Always flag this**, in these terms: the assumption was specified for GCP but is being applied to
a broader bundle. The bundle now cuts both ways — Workspace drags the growth rate down, while TPU
hardware sales are lumpy, lower-margin product revenue that arguably does not deserve a 12x
software multiple at all. If the user wants either component isolated, they must supply the split;
it cannot be sourced from Alphabet's disclosure.

### Trap 2 — YouTube subscriptions sit outside the YouTube line

YouTube Premium, Music, TV, and NFL Sunday Ticket revenue is inside **subscriptions, platforms, and
devices**. Both lines carry 10.0x so the multiple is unaffected, but the growth rates differ
(10% vs 12%), so allocation moves the answer slightly. Use lines as disclosed and note that the
YouTube line is not "all of YouTube".

### Trap 3 — Segment redefinitions

Alphabet restates segment presentation from time to time (the Q2 2026 10-Q carries a prior-period
reclassification note). If any of the four trailing quarters sits on a different basis, use the
restated basis for all four and say so. Never blend.

---

## Documents Required

The user supplies Alphabet's quarterly earnings press releases. For a TTM base ending at the latest
reported quarter, that means **the four press releases covering the trailing four quarters**, or a
set from which all four can be derived by subtraction (Q4 press releases carry full-year figures, so
a FY release plus the year-to-date quarters is usually sufficient — show the derivation).

**What Alphabet's press release does cover:**

- The disaggregated revenue table with all five business lines, Other Bets, and hedging gains
- The consolidated balance sheet, including cash and cash equivalents, marketable securities,
  non-marketable securities, and long-term debt
- Share counts and per-share figures

**Also covered — and needed for two of the four blocks:**

- The **segment operating results table**, including the Alphabet-level activities line that feeds
  the capitalized corporate cost block
- The **balance sheet caption** "total cash, cash equivalents, and marketable securities" and the
  debt lines, which are all the simplified net cash definition requires

**What it does not cover:**

The press release balance sheet shows "marketable securities" as one line, without the debt/equity
split. Under the current simplified net cash definition **this no longer matters** — the caption is
taken whole — so press releases alone are sufficient for the net cash bridge. The 10-Q is needed
only for the optional refinement that adds the $14,126M of non-current marketable equity securities
(the restricted remainder of the SpaceX position), worth $1.15 per share. Ask for it if the user
wants that refinement; otherwise proceed on the caption and say so.

Other items the press release will not supply: the current GOOGL or GOOG price, Alphabet's
ownership percentages in Anthropic, SpaceX, and Databricks, and any stake valuation. Ownership
percentages come from third-party sources and the user's dictated marks govern the valuations — see
the non-operating asset block.

---

## Revenue Reconciliation (required)

For each of the four trailing quarters, show that:

*Search & other + YouTube ads + Google Network + Subscriptions/platforms/devices + Google Cloud +
Other Bets + Hedging gains (losses) = Total revenues*

If this doesn't tie, a line is missing or a subtotal has been used as a line.

---

## Capitalized Corporate Cost Block

Alphabet reports a segment operating income table with a fourth line — **Alphabet-level
activities** — carrying costs deliberately not allocated to Google Services, Google Cloud, or Other
Bets. The revenue build prices the three operating segments; nothing in it prices this pool. The
block corrects that by capitalizing it and deducting.

**Calculation:** TTM Alphabet-level activities operating cost × 1.2 × 20.0x, subtracted from the sum
of the parts. Take the TTM as the sum of the four quarterly operating losses on that line, stated as
a positive cost. Show all four quarters.

**Where it comes from:** the segment operating results table in the quarterly press release, so it
needs no additional document.

### What sits in this line

Per Alphabet's own definition, Alphabet-level activities primarily comprise:

- **AI-focused shared R&D** — employee compensation and technical infrastructure usage costs for
  developing the general AI models. Alphabet's own footnote calls this the primary driver.
- **Corporate shared costs** — certain finance, HR, and legal costs, **including certain fines and
  settlements**
- **Severance and office space reduction charges**
- **Hedging gains (losses) related to revenue** — the same line excluded from the revenue build,
  so there is no double count, but say so

### Traps

**Trap A — this line is growing far faster than the 20% roll.** Alphabet-level activities went from
a $3,027M loss in Q1 2025 to $5,391M in Q1 2026, roughly +78% year over year, with Q2 2026 near
$5.8B. A ×1.2 roll is well below that run-rate. Report the gap in the assumption-vs-reality check
and do not adjust — but note which direction it cuts: understating a *deducted* cost overstates the
valuation, the opposite of the conservatism the growth assumptions produce on the revenue side.

**Trap B — capitalizing lumpy items at 20x.** Fines, settlements, and severance charges land here
and are one-off by nature. A single large fine inside the TTM window gets multiplied by 24
(1.2 × 20) in the deduction. Inspect the four quarters for unusual items, name any you find with
their size, and flag them. Do not normalize unless the user instructs it — but the user cannot
instruct what they have not been shown.

**Trap C — the multiple asymmetry is real and should be stated once.** This cost pool is charged at
20.0x while the revenue lines it substantially supports are credited at 10.0–12.0x. The AI shared
R&D driving the cost is the same work behind the Cloud line's ~82% growth and Search's AI features.
The model therefore prices the cost more expensively than the revenue it generates. That is a
defensible conservative stance and it is the user's assumption — report the asymmetry as a fact and
move on.

**Trap D — magnitude.** At roughly $20B of TTM cost this block deducts on the order of $480B, which
is comparable in size to the entire non-operating asset block. It is not a rounding item; give it
its own line in the bridge and its own row in the percentage-of-value table.

---

## Non-Operating Asset Block

Valued separately from the operating businesses and **added to enterprise value alongside net
cash**. Every line is *entity value × Alphabet's ownership percentage*.

### The double-count rule — read before touching net cash

Alphabet's balance sheet mixes equity stakes into lines that look like cash. Per the Q2 2026 10-Q
(June 30, 2026):

- "Total cash, cash equivalents, and marketable securities" of **$242,474M includes $87,063M of
  marketable *equity* securities**, of which **$80.0B is SpaceX** (short-term sale restrictions).
- A further **$14,126M of marketable equity securities sits non-current** — also SpaceX, restricted
  through Q3 2027 — outside that caption.
- **Non-marketable securities of $131,461M** hold the private stakes (Anthropic, Databricks, and
  others) at measurement-alternative carrying value.

**The current convention deliberately leaves the marketable equity securities inside net cash.**
That is the simplification the user chose, and it resolves the SpaceX classification problem
cleanly. The rule that follows from it is the mirror image of the usual one:

> **Anything inside the cash caption must not also appear in the non-operating block.** SpaceX and
> the other marketable equity securities are counted in net cash, so they are excluded from the
> asset block entirely — no market mark, no dictated mark.

**Non-marketable securities are the opposite case.** They sit outside the cash caption, so Anthropic,
Waymo, and the other private holdings are valued in the asset block with no overlap. Confirm both
directions explicitly in the report; this is the single most dangerous error in the module and the
direction of the rule has changed once already.

### Holdings table (populate at runtime; figures below are the July 2026 baseline)

| Holding | Basis | Alphabet ownership | Mark used | Alphabet's share | Reference (not used) |
|---|---|---:|---:|---:|---|
| Anthropic | Entity × ownership | ~14% | **$2.0T (user)** | **$280.0B** | $965B post-money, May 2026 round |
| Waymo | **Attributable direct** | ~80% (not applied) | **$100B (user)** | **$100.0B** | $126B entity post-money, Feb 2026 — implies ~$101B attributable |
| Databricks | Entity × ownership | ~1–3% (est.) | $134B round | ~$1.3–4.0B | $165–175B round reportedly in discussion |
| Other non-marketable securities | — | various | — | **zero** | $131.5B balance-sheet line, carried at zero here |
| *SpaceX* | *in net cash* | *~4.9%* | *balance-sheet value* | *excluded here* | *~$94.1B carried at 6/30/26* |
| *Other marketable equity securities* | *in net cash* | — | — | *excluded here* | *~$7.1B* |
| **Total** | | | | **~$382.7B** | |

At 12,230M shares that block is roughly **$31.29 per share**.

**Ownership sourcing discipline.** Alphabet discloses almost none of these percentages. SpaceX
ownership has come from state regulatory filings and the 10-Q's implied fair value; the Anthropic
stake from antitrust court submissions; Waymo's ~80% and the Databricks range are third-party
estimates. Label each with its source and mark the estimates as estimates. Under the skill's source
discipline these are third-party figures and must never be presented as disclosed facts.

**Ownership drifts down.** Waymo raised $16B in February 2026 and Alphabet's cash flow statement
shows $3.8B of proceeds from sales of interests in consolidated entities in H1 2026 — each round
dilutes Alphabet. SpaceX ownership fell from ~6% to ~4.9% through the xAI merger and IPO. Re-check
ownership percentages every run rather than carrying them forward.

### Waymo — specific treatment

- **The $100B mark is Alphabet's attributable share** (user's instruction). Do **not** multiply by
  the ~80% ownership estimate. Alphabet's ownership is still worth reporting as context, but it is
  not an input.
- **Coherence check worth showing.** $100B attributable against ~80% ownership implies an entity
  value near $125B — almost exactly the $126B post-money at which Waymo raised $16B in February
  2026. The mark is effectively the last round, taken to Alphabet's share.
- **No double count with the revenue build**, because Other Bets is excluded from the operating
  block entirely. Confirm this explicitly in the report.
- **Waymo is not in non-marketable securities** — it is consolidated, so there is no overlap with
  the stake portfolio. State this, since it is the obvious place a reader will suspect a double
  count.
- **The burn is not charged anywhere.** Other Bets ran a $1.8B operating loss in Q2 2026 on $382M
  of revenue. Excluding the segment from the operating block means the valuation credits Waymo's
  asset value while ignoring the cash it consumes. Note this rather than adjusting for it.
- **Dilution runs against the attributable mark.** Because the mark is attributable rather than
  entity-based, a future Waymo round that dilutes Alphabet does not automatically reduce it — the
  user must revise the mark. Flag any new round in the report as a prompt to review.

---

## Net Cash Definition (Alphabet)

Simplified at the user's instruction: take the cash caption whole, including the marketable equity
securities and therefore the SpaceX position, and deduct all debt. This avoids having to decompose
the caption from the 10-Q footnote, and it removes SpaceX from the valuation-mark question entirely.

| Item | Treatment |
|---|---|
| Total cash, cash equivalents, and marketable securities (as captioned) | Include whole — **including** the marketable equity securities within it |
| Non-current marketable equity securities | Optional refinement — see below |
| Non-marketable securities | **Exclude** — valued in the asset block |
| Current / short-term debt | Deduct |
| Long-term debt | Deduct |
| Operating lease liabilities | **Exclude** — see memo |

**Net cash = total cash, cash equivalents, and marketable securities − (current debt + long-term
debt).**

At June 30, 2026: $242,474M − $98,165M = **$144,309M** ($11.80 per share). Alphabet showed no
separate current debt line at that date; if one appears in a later balance sheet, deduct it.

**Optional refinement.** $14,126M of SpaceX shares sit in *non-current* marketable equity securities,
outside the caption, restricted through Q3 2027. Including them lifts net cash to $158,435M
($12.95 per share). The caption-only figure is the default because it can be read straight off the
press release balance sheet; the refinement needs the 10-Q fair value footnote. State which was used
and be consistent across runs — the difference is $1.15 per share.

**Note the composition, even though it doesn't change the arithmetic.** Alphabet's cash position
roughly doubled in Q2 2026 on capital raises rather than operations — about $30.5B of common stock,
$19.1B of mandatory convertible preferred, and $56.2B of debt issuance in H1, with long-term debt
more than doubling to $98.2B and buybacks at zero. A rising cash balance funded by issuance is not
accumulated free cash flow, and the share count is rising with it. Roughly $94B of this "cash" is
also a single volatile equity position rather than a cash-like asset.

---

## Share Count Convention

Use **total Class A + Class B + Class C shares outstanding at the most recent balance sheet date**,
stated with that date. At June 30, 2026: 12,230M (5,868M A + 835M B + 5,527M C).

Cross-check against the 10-Q cover page count (as of the filing date) and against diluted
weighted-average shares. Report both if they differ by more than roughly 1%.

Two Alphabet-specific dilution flags to note in the report, without adjusting for them:

- **Mandatory convertible preferred.** 19M shares of 6.25% mandatory convertible preferred were
  issued in Q2 2026 ($18.0B carrying). These convert into common — the current share count does not
  yet reflect them.
- **Buybacks stopped, issuance started.** Repurchases went to zero in H1 2026 from $28.3B a year
  earlier, while common issuance ran $30.5B, and a $40B ATM has been registered. The denominator is
  rising, not shrinking. Management has said it does not plan to return to the equity markets
  beyond stock-compensation tax needs, but the ATM is live.

---

## Exclusions Memo (Alphabet-specific)

Carried at **zero** in the headline number:

- **Other Bets excluding Waymo** — Verily, Wing, X and the rest, plus the segment's operating
  losses. Waymo is now valued in the asset block; the remainder is not.
- **The unnamed remainder of non-marketable securities** — after Anthropic and Databricks, the
  $131.5B line holds stakes that are not individually disclosed. Carried at zero, which is
  deliberately conservative. Quote the balance-sheet carrying value for reference.
- **Operating lease liabilities** — $14,591M non-current at 6/30/26, excluded from net debt.
- **Deferred tax on unrealized stake gains** — the block is valued **gross**, per the user's
  decision. Alphabet booked a $99.0B gain on equity securities in Q2 2026 against a $21.9B tax
  provision, implying roughly 22% on realization. At the dictated marks a 22% charge on the ~$488B
  block would be about **$107B, or $8.77 per share**. Report that figure as the size of the
  excluded item; do not deduct it.
- **Hedging gains (losses)** — excluded from the revenue build-up.

State plainly that the headline value would be roughly $8.77 per share lower if the tax on
unrealized gains were charged, and higher if the unnamed private stakes were credited.

---

## Sensitivity Grid

- **Rows:** Google Search & other multiple (base 10.0x) — the largest line by value
- **Columns:** Google Cloud multiple (base 12.0x) — fastest-growing and most contested
- **Cells:** value per share; base case highlighted

Step in even increments (e.g. 6x/8x/10x/12x/14x on Search, 6x/9x/12x/15x/18x on Cloud), and
identify the breakeven combination against the current market price.

**Add a one-way sensitivity on the non-operating block:**

| Scenario | Basis |
|---|---|
| Block at zero | Operating businesses, corporate cost, and net cash only |
| Block at balance-sheet carrying value | What Alphabet actually books |
| Block at observable marks | Anthropic and Waymo at last round |
| **Block at dictated marks** | **Base case** |
| Block at dictated marks less tax | ~22% haircut; the gross/net choice made explicit |

**Add a one-way sensitivity on the corporate cost block**, which is now large enough to swing the
answer as much as any revenue line. Vary the multiple (10x / 15x / **20x** / 25x) and separately the
growth roll (1.0 / **1.2** / 1.4 / 1.8, the last approximating the reported run-rate). Show value per
share at each.

**Also run an ownership sensitivity on Anthropic.** At a $2.0T underwrite each percentage point of
ownership is worth $20B — about **$1.64 per share**. The ~14% figure is not an Alphabet disclosure,
so show a band (e.g. 12–16%, a ±$6.6 per share range) rather than presenting a point estimate as
settled.

---

## Assumption vs. Reality Check

Compare each dictated growth rate against the most recent reported YoY growth for that line. As of
the Q2 2026 print (Q2 2026 vs Q2 2025), **every dictated rate sits at or below reported run-rate**:

| Line | Reported YoY | Dictated | Gap |
|---|---:|---:|---:|
| Google Search & other | +16.8% | 15% | −1.8pp |
| YouTube ads | +12.9% | 10% | −2.9pp |
| Google Network | −0.7% | 0% | +0.7pp |
| Subscriptions, platforms, devices | +15.2% | 12% | −3.2pp |
| Google Cloud | +81.8% | 60% | −21.8pp |

Recompute these from the actual print each run — the point is the comparison, not these figures.
The Cloud gap deserves a sentence of its own: a 60% assumption is well *below* the recently
reported rate, so the Cloud line is conservative on growth even before the multiple. That
conservatism is real but should be stated alongside the offsetting facts that Cloud growth is
partly TPU hardware sales, that the comparison base is one quarter rather than a trend, and that
Cloud revenue is being converted from a $513.9B backlog whose recognition timing management
controls.

Report the comparison. Do not adjust anything on the basis of it.

### Corporate cost roll vs. reported run-rate

| Line | Reported YoY | Dictated roll | Gap |
|---|---:|---:|---:|
| Alphabet-level activities cost | ~+78% (Q1 2026 $5,391M vs Q1 2025 $3,027M) | +20% | −58pp |

State the direction plainly: on the revenue lines a below-run-rate assumption is conservative,
but on a *deducted* cost it runs the other way — a 20% roll against a cost pool growing near 80%
understates the deduction and flatters the valuation. Recompute from the actual print each run; a
single year-over-year comparison is not a trend, and the AI R&D driving the line may well decelerate.

### Stake marks vs. observable marks

| Holding | Dictated mark | Latest observable | Ratio |
|---|---:|---:|---:|
| Anthropic | $2.0T | $965B post-money (May 2026) | ~2.1x |
| Waymo (attributable) | $100B | ~$101B implied by the Feb 2026 round at ~80% | ~1.0x |

Anthropic is now the only holding carried above its observable mark, and at $280B it is the largest
line in the block — the block's value rests more on that single underwrite than on everything else
in it combined. Recompute every run; the observable marks move.

---

## Report Notes

- Revenue in **$ millions**, values in **$ billions**, per share to two decimals, multiples to one
  decimal, ownership percentages to one decimal.
- Label the Cloud line "Google Cloud (as reported; includes Workspace and TPU system sales)".
- Include the **% of total value** column across all three blocks, so the reader sees at once how
  much of the answer is operating businesses versus stakes.
- Show the **four-block bridge explicitly**: operating EV − capitalized corporate cost +
  non-operating assets + net cash = equity value. Never collapse blocks — the separate presentation
  is what makes the double-count check visible and shows how much of the answer sits outside the
  operating businesses.
- GOOGL (Class A) and GOOG (Class C) trade at slightly different prices. State which ticker's price
  the upside is computed against, with its as-of date.
- **HTML specifics for this module.** The bridge waterfall carries four bars, not three — render the
  capitalized corporate cost as a deduction in the contrasting colour, since at roughly $480B it is
  visually comparable to the entire asset block and that comparison is the point. Give the
  double-count rule its own callout block, stating which convention is in force (marketable equity
  inside net cash, private stakes in the asset block) — it has reversed direction once and a reader
  returning to an old report needs to know which version they are looking at. Show the Anthropic
  mark with its observable-mark chip attached, since it is the only holding carried above
  observable and the largest line in the block.
