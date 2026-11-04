# Reddit (RDDT) — Company-Specific Module

Read this module when analyzing Reddit earnings. It extends the core earnings-analysis skill with Reddit-specific user metrics, the ARPU expansion thesis, the data-licensing line, and post-IPO dilution watch items.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by name instead of restating it. RDDT sections carry titles rather than numeric IDs — reference them by title. Ownership:

| Topic | Owner | Everyone else |
|---|---|---|
| DAUq / WAUq / logged-in / logged-out definitions and the "use Reddit's terms exactly" rule | **User Metrics — Definitions** (definitions table) | — |
| User-metrics capture table, logged-in/logged-out reads, translation rollout | **User Metrics** (capture table and reads) | Search & GenAI section points here for logged-out traffic risk |
| ARPU table (total / US / international / ratio), Simpson's-paradox note, peer benchmarking framing | **ARPU Analysis** | — |
| Ad-product capture rules (no fixed checklist, verbatim framing, disappeared disclosures), durable framings, seasonality/mismatch checks | **Advertising Revenue Detail** | — |
| Other revenue (data licensing): margin, contract structure, recognition lumpiness, deceleration expectation | **Other Revenue** | Search & GenAI section points here for AI-customer wins |
| Margin lines (Adj EBITDA, GAAP OI, NI, FCF) | **core 3b / 3g** (Margin Trajectory supplies the RDDT reads — no second table) | — |
| SBC, share count, buyback, NOLs / valuation allowance / cash-tax shield, Class A/B mechanics, forward dilution guide | **SBC, NOLs, and Dilution Watch** on core 3g (no second table) | Guidance section points here for ETR noise |
| Google / LLM traffic two-edged dynamic, on-platform search | **Search & GenAI Tailwinds** | — |
| Guidance forms, forward IOMA calibration, beat-and-raise | **core 3e**, annotated per **Guidance Specifics** (no separate table) | — |
| Catch-all items | **core 3j** (no RDDT overlay by design — see changelog; the Bottom Line names the two RDDT prompts) | — |
| Bottom line | **RDDT-Specific Bottom Line replaces core Step 4** — one bottom line | — |
| Reference anchors | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — calibration figures — re-verify every print

- Revenue split: advertising ~85–90%; Other (data licensing, plus small subscription / commerce / developer revenue) the remainder. Data-licensing customers named to date: Google, OpenAI, others.
- IPO March 2024; multi-class structure with founder Class B shares.
- Calibration bands: US ARPU growth >20% YoY = maturing, >30% exceptional; Adj EBITDA margin expansion >500 bps YoY = leverage clearly visible; forward IOMA 50%+ normal in healthy quarters, sub-30% = yellow flag; Other revenue historically 100%+ YoY while contracts layered in.
- Capex: low intensity, hosted on AWS — no major own-infrastructure build.

---

## Reddit Context

Reddit is a network of communities (subreddits) where users post, comment, and vote — a persistent, topic-organized, anonymous-leaning social platform. Monetization is **predominantly advertising**, with a smaller, high-margin **data licensing** line (split in Reference Anchors). Single segment, two revenue lines (Advertising; Other).

**Investment thesis — five pillars** (each owned by one section; verdicts in the Bottom Line): (1) **logged-in user growth**, especially international via machine translation (User Metrics); (2) **ARPU expansion** from a base well below META, SNAP, PINS (ARPU Analysis); (3) **ad-platform maturation** — performance capability, ML targeting, measurement, self-serve — tracked without anchoring on any single feature (Advertising Revenue Detail); (4) **data licensing** as a high-margin recurring line (Other Revenue); (5) **search and AI tailwinds** — Reddit content cited in LLM answers and Google AI summaries, plus the rebuilt on-platform search (Search & GenAI). The persistent debates — post-IPO SBC/dilution, and whether user growth is durable or pulling forward Google-driven traffic — live in the Dilution Watch and Search & GenAI sections.

---

## RDDT User Metrics — Definitions Matter

Reddit's user metrics use specific definitions that differ from peers and from intuitive reading. **Always use Reddit's stated terms exactly.** Definitions only; reads follow the capture table.

| Metric | Definition (Reddit) | Notes |
|---|---|---|
| **DAUq** | Daily Active Uniques (q = "qualified") — unique users active on a given day, with bot/spam filtering | NOT the same as DAU at META or SNAP; track the **trend**, not absolute peer comparisons |
| **WAUq** | Weekly Active Uniques (qualified) | Disclosed less frequently; DAUq / WAUq = engagement intensity |
| **Logged-in DAUq** | Subset of DAUq logged into an account | The **monetizable cohort** — targeting and personalization work materially better; logged-in % of DAUq is the key engagement-quality indicator |
| **Logged-out DAUq** | Visits without an account (e.g., arriving from Google search) | Lower monetization but ad-supported; **volatile with Google ranking changes and AI-overview behavior** (dynamic owned by Search & GenAI) |

**What to capture each quarter:**

| Metric | This Q | Prior-Year Q | YoY Δ% |
|---|---|---|---|
| Total DAUq | | | |
| ↳ Logged-in DAUq | | | |
| ↳ Logged-out DAUq | | | |
| Logged-in % of total DAUq | | | |
| WAUq (if disclosed) | | | |
| US DAUq | | | |
| International DAUq | | | |

**Reads:**
- Logged-in accelerating, logged-out flat/declining = highest-quality mix shift — monetizable base growing while Google-traffic exposure shrinks. Strongly bullish.
- Logged-out growing fast on Google traffic = top-line tailwind but fragile; flag, and check whether logged-in conversion is rising alongside (the funnel test).
- Total DAUq decelerating with logged-in still growing = quality-over-quantity; not a red flag.
- Total AND logged-in decelerating = the core engine slowing — the most important red flag.

**Translation rollout watch:** capture disclosed market rollouts (new languages, countries) and commentary on incremental DAUq from translated markets. International DAUq outpacing US is the structural runway — translation is the lever.

---

## RDDT ARPU Analysis

ARPU expansion is half the growth equation (the other half is users). Reddit's ARPU is materially below mature ad-supported peers — the framing for the bull case.

| Metric | This Q | Prior-Year Q | YoY Δ% |
|---|---|---|---|
| Total ARPU (revenue ÷ avg DAUq — match Reddit's annualized or per-quarter disclosure) | | | |
| US ARPU | | | |
| International ARPU | | | |
| US / International ARPU ratio | | | |

**Reads:**
- US ARPU growth above the calibration band (Reference Anchors) = auction density and pricing improving.
- International growing faster than US in % terms from a much lower base is the expected pattern; the **US/International ratio narrowing** is the long-term structural read — gradual, don't expect convergence soon.
- **Simpson's-paradox note (this section owns it):** if total ARPU expands while DAUq mix shifts international (lower-ARPU geo), underlying US ARPU expansion must be even stronger to hold the consolidated number — say so when commenting on consolidated ARPU.
- **Peer benchmarking (context, not a Reddit metric):** META and SNAP US ARPUs are multiples of Reddit's; the thesis assumes Reddit closes some — not all — of the gap. Frame as long-term runway, never next-quarter expectation.

---

## RDDT Advertising Revenue Detail

The ad platform is actively evolving — the products, capabilities, and metrics management highlights shift quarter to quarter. **Do NOT bring a fixed checklist of named features.** Work through the transcript, letter, and disclosed sub-metrics and capture what Reddit is actually discussing, in their own words.

**What to extract each quarter:**
1. **Ad-product launches and rollouts** — whatever formats, targeting, measurement integrations, conversion endpoints, automation, partnerships, or platform changes management surfaced; don't pre-filter — the choice of what to highlight is itself signal.
2. **Themes management uses to frame strength** — the specific language; recurring phrases across quarters become the evolution narrative, and tonal shifts often precede quantitative inflections.
3. **Quantified disclosures** — advertiser count, performance vs brand mix, vertical mix, geography, self-serve adoption, large-advertiser concentration, anything with a number. **Capture verbatim in Reddit's framing, not a normalized template** — forcing a static template loses information.
4. **Disclosures that disappeared** — a metric consistently called out and then dropped often means it stopped being a positive talking point; flag it.

**How to read what you captured** — organize across durable framings (the framings persist; the specifics rotate): **performance vs brand spend trajectory** (the secular shift the bull case rests on); **advertiser-base breadth** by count / vertical / spend tier / geography (broadening bullish; concentration a yellow flag — call it out); **auction / pricing dynamics** (CPMs, density, fill, ad load, impressions — mostly qualitative; watch for pricing power emerging on fixed inventory); **tooling for advertisers** (self-serve maturity, managed service, third-party measurement, manual → automated buying — no single feature is "the" indicator); **investment-to-revenue lag** — cross-reference this quarter's results against what was being invested in 4–8 quarters ago.

**Quarterly comparable check (this section owns ad seasonality):** ad revenue is seasonal (Q4 strong, Q1 weak) — always YoY, not sequential; compare the YoY rate to the trailing few quarters. **Mismatch checks:** acceleration with a muted ad-tech narrative = advertiser demand (macro) doing the work — flag so platform maturation isn't credited for strength it didn't earn; a loud narrative with decelerating growth = investments not yet converting — flag and note when management expects the lag to close.

---

## RDDT Other Revenue (Data Licensing & Adjacent)

Small but strategically important: **higher gross margin** than advertising (no inventory or traffic-acquisition cost), **recurring** once multi-year contracts are signed, and an emerging line the market fully credits once the run-rate is visible.

**Capture:** total Other revenue ($, YoY); customer wins or renewals in the period; contract structure (multi-year fixed minimums vs usage-based — determines how the line scales with AI-customer training-run cadence); recognition pattern (a renewal trigger or annual-minimum reset can produce a one-quarter spike — flag and adjust the underlying run-rate); API access tiers for smaller AI/data customers and developer-platform monetization.

**Read:** growth ran at the historical rate (Reference Anchors) as contracts layered in; once the base is fully layered, growth normalizes to escalators plus net new wins. **Year-three deceleration is expected**, not a thesis-breaker — say where the line sits in the cycle.

---

## RDDT Margin Trajectory & Profitability Inflection — reads on core 3b / 3g

Core 3b carries Adj EBITDA and margin, GAAP OI, GAAP NI; core 3g carries FCF — add an **Adj EBITDA-to-FCF conversion** row there. No second table here.

**Reads:**
- Adj EBITDA margin expanding beyond the calibration band (Reference Anchors) = the mechanical proof of the platform thesis — ad revenue layering on a largely fixed cost base.
- **GAAP profitability inflection** (first GAAP-profitable quarter or trailing year) is a discrete re-rating event — flag prominently when it happens.
- Cash flow vs Adj EBITDA: the major reconciling item is SBC (added back, but real dilution), with smaller working-capital and capex effects. The **conversion ratio** is the cleanest read on cash-economics quality after stripping out SBC theater (dilution detail in the Dilution Watch).

---

## RDDT Stock-Based Compensation, NOLs, and Dilution Watch — reads on core 3g

Post-IPO SBC is the primary debate: substantial RSUs issued at IPO, with SBC very large relative to revenue — diluting per-share economics even as Adj EBITDA grows. Core 3g renders SBC, share count, buybacks, and the forward share-count guide; for RDDT add **SBC % of revenue** and **SBC ÷ Adj EBITDA**.

**Reads:** SBC % of revenue should trend lower over multiple quarters as IPO-grant amortization rolls off and steady-state grants take over. SBC > Adj EBITDA = "non-GAAP profitable but cash dilutive" — the most-debated phase, until SBC normalizes below Adj EBITDA. Diluted share count creeps upward post-IPO as RSU vests settle; the first quarter where **buyback $ ≥ SBC $** is a milestone — flag it.

**Class A vs Class B (this section owns it):** economic dilution from new Class A issuance does not proportionally dilute founder voting control; voting-rights dilution is slow-moving — flag only on discrete events.

**NOL carryforwards — book-vs-cash tax read (this section owns it):**
- **GAAP ETR is volatile near the profitability inflection** from **valuation-allowance releases** — a one-time tax benefit that drops the ETR well below normal; flag if disclosed and exclude from underlying ETR commentary (also affects the 3e ETR row).
- **Cash taxes lag GAAP tax expense by years** via NOL utilization — a FCF tailwind for several years post-inflection; call out the FCF benefit over GAAP net income.
- Capture any updated NOL utilization timeline or remaining federal balance from the 10-Q / 10-K.

**Forward dilution guide:** not consistently provided — if absent, mark `n/a — not guided` in core 3g and capture qualitative SBC-trajectory or buyback-pace commentary.

---

## RDDT Search & Generative AI Tailwinds (Optionality Layer)

Reddit content is a substrate for Google search results and LLM answers — a **two-edged dynamic** tracked every quarter. This section owns it.

**Tailwind side:** Google's generative search features (whatever the current branding) cite Reddit threads as authoritative — driving logged-out traffic; leading consumer LLMs surface Reddit content — brand awareness and direct traffic; the **data-licensing line directly monetizes** the dynamic (Other Revenue); Reddit's own AI-rebuilt search keeps discovery on-platform vs defaulting to Google.

**Risk side:** generative summarization without clicks could erode logged-out DAUq; algorithmic dependency — Google ranking changes have moved logged-out traffic in both directions historically; regulatory/legal developments on AI training data could affect licensing economics.

**Capture each quarter:** Google referral-traffic commentary (rare, valuable); AI-customer wins/renewals (feed Other Revenue); on-platform search and AI feature progress (whatever the current product name); management's framing of AI as net tailwind vs headwind.

---

## RDDT Guidance Annotations for Core 3e (no separate table)

Reddit issues **next-quarter guidance**; FY practice has been inconsistent post-IPO — capture what is given. Populate the core 3e next-quarter table with:

| Row in 3e | RDDT's form | Note |
|---|---|---|
| Revenue | Absolute $ range | Headline |
| Adjusted EBITDA | Absolute $ range | Forward IOMA numerator |
| Operating expenses | Sometimes a $ range | Back into implied gross margin / margin trajectory |

Less consistently disclosed — capture when given: capex (Reference Anchors), SBC trajectory, DAUq/engagement direction (qualitative), ARPU direction, effective tax rate (noisy near the inflection — per the Dilution Watch's valuation-allowance note), Other-revenue framing (usually qualitative; flag any quantification).

**Forward IOMA:** Adj EBITDA numerator (cleanest given GAAP volatility from SBC and NOL dynamics); calibration in Reference Anchors — sub-band forward IOMA typically signals a step-up in headcount or marketing. If forward IOMA is materially below trailing (3c), look for the investment-cycle explanation.

**Beat-and-raise pattern:** Reddit has guided conservatively post-IPO and beaten by meaningful margins; **a clean in-line print without a beat reads as soft** — a beat-and-raise of typical magnitude is the baseline, not the upside scenario.

---

## RDDT-Specific Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a short close. No re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. User engine quality — total DAUq growing with logged-in leading; international expanding via translation; logged-out volatility manageable? | | | User Metrics |
| 2. ARPU expansion — US ARPU above the band; international outpacing in % terms and the ratio narrowing over many quarters? | | | ARPU Analysis |
| 3. Ad-platform maturation — performance share rising; auction-density commentary improving; advertiser breadth expanding? | | | Advertising Revenue Detail |
| 4. Data licensing — Other-revenue growth durable; new contracts or renewals? | | | Other Revenue |
| 5. Profitability and dilution — Adj EBITDA margin expansion visible; SBC normalizing as % of revenue; FCF outpacing share-count creep? | | | Margin Trajectory / Dilution Watch / 3g |

**Close (2–3 sentences):** flag only what must be flagged — any tonal shift on the AI-traffic dynamic (Search & GenAI; the structural risk/reward alongside execution), and any post-IPO insider lockup expiration or secondary offering (discrete dilution/supply events that affect the per-share read regardless of fundamentals — the RDDT prompts for the 3j sweep).
