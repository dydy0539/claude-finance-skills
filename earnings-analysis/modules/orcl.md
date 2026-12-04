# Oracle (ORCL) — Company-Specific Module

**Designation: buildout tracker.** Analogous to `tsmc.md`'s context-only designation — the analyst tracks Oracle to read the AI/cloud buildout, not as an equity holding. Output = AI buildout status + industry supply/demand signals. Do not produce buy/sell framing, price-target discussion, or an equity-thesis verdict. The valuation module still runs per SKILL.md routing but is kept compact and clearly contextual.

Read this module when analyzing Oracle earnings. Also read `modules/ai-buildout.md` (primary framework) and `modules/cloud.md` (OCI segment read). Integrate both into the OR-sections below; do not render either as a separate overlay. The shared modules own the generic mechanics and tables; each OR-section carries only Oracle's conventions, seeds, and reads. Revalidate all rotating specifics at runtime — contract terms, customer names, site status, ratings, and every figure in the Reference Anchors block.

**De-duplication mapping (required — state in output):**
- `cloud.md` C-1, C-2, C-6 → render inside OR2 (OCI segment read)
- `cloud.md` C-3 → subsumed by `ai-buildout.md` B-3 inside OR4; do not render twice
- `cloud.md` C-4 → subsumed by B-1/B-2 inside OR3
- `cloud.md` C-5 → subsumed by B-5/B-6 inside OR5/OR6
- `cloud.md` C-7 → folded into OR8 (bottom line)

---

## Section Ownership Map — read first

The de-duplication mapping above assigns each shared-module read to one OR-section; within the module: GM%/OM% are captured in OR2 and read once in OR5; prepayments are captured in OR4 (bookings structure) and read as funding in OR6; the scoreboard and industry-signals paragraph live only in **OR8, which replaces core Step 4**; last-print numbers live only in the Reference Anchors block below and are never re-quoted inside sections.

---

## Reference Anchors — last updated July 2026 (Q4 FY26, FY ended May 2026) — RE-VERIFY every figure at runtime; this snapshot rotates

- FY26: RPO $638B (+363% YoY, +$85B in Q4); ~12% (~$77B) expected to convert to revenue within 12 months.
- Q4 FY26: OCI revenue $5.8B (+93%); total revenue $19.2B (+21%); GPU utilization disclosed at 97.5%.
- Capacity: +1.2GW delivered in FY26; Q1 FY27 delivery guided to approach ~1GW (near the prior four quarters combined).
- Funding: FY26 FCF −$23.7B (OCF $32B, capex $55.7B → self-funding ratio ~0.6x); $43B debt + $5B equity raised in FY26; FY27 plan ~$40B debt+equity incl. $20B ATM equity program; net leverage ~2.7x trending toward ~3x.
- Capex guide FY27: ~$70B *net cash outlay*; reported capex higher by ~$20–25B (customer prepayments/timing); rating-agency gross estimates ~$90–95B.
- Concentration: OpenAI ≈ half of RPO (S&P / sellside estimates — Oracle does not disclose the split); Q4 diversification evidence — four customers >$8B each, $67B AI contracts signed in-quarter.
- Contract innovation: majority of recent RPO adds via bring-your-own-hardware or customer-prepay structures (~$75B total across large AI contracts).
- Credit: S&P downgraded to BBB− (July 2026), one notch above speculative grade, citing OpenAI concentration; Moody's outlook negative; equity ~60% below Sept-2025 high.
- Stargate: seven US sites, >9GW planned; Abilene operational (~0.3GW, full ~1.2GW targeted Q4 2026); Oracle owns hardware at most sites, SoftBank at Milam/Ohio. Datacenter leases reported up to ~19 years on some sites vs ~5-year compute contracts.
- Third-party reporting has put GPU-rental gross margins in the mid-teens (unverified); management asserts contractual margins on new AI deals are "maintaining and improving."
- Stargate's next tranches publicly tied to next-gen NVIDIA architecture; on-site gas generation at multiple sites; grid-approval friction at state utility commissions.
- Leadership: co-CEOs Clay Magouyrk & Mike Sicilia; CFO Hilary Maxson; Safra Catz executive vice chair.
- Long-term targets (FY2030: +31% revenue CAGR, +28% EPS CAGR) — **out of scope by analyst preference**; note only if management materially revises them.

---

## OR1. Context

**Why Oracle matters to the buildout read:** Oracle is the most extreme public expression of the AI infrastructure buildout — the largest disclosed backlog relative to revenue of any provider, the highest single-counterparty concentration, the most funding-dependent capex program among large caps, and (uniquely useful) the most explicit physical-capacity disclosure. It is simultaneously the best public window into gigawatt-scale AI datacenter delivery and the sector's live experiment in whether credit markets will fund a buildout that operating cash flow cannot.

---

## OR2. OCI Segment Read (applies `cloud.md` C-1, C-2, C-6)

Oracle conventions on the shared mechanics:

- **Revenue taxonomy:** "Cloud services and license support" is the mega-line; cloud revenue splits into SaaS (applications) and IaaS/OCI (infrastructure). OCI is the AI-exposed growth engine; SaaS the steadier piece. Track both — don't let OCI growth stand in for total-company health.
- **Peer set (C-1):** Azure, AWS, Google Cloud on the closest available definition, plus neocloud growth rates as the aggressive-comparable bracket. OCI grows off a much smaller base — always note scale alongside rate.
- **MultiCloud database** (Oracle Database@AWS/@Azure/@Google Cloud) — the non-AI-infra demand base and the diversification story inside the cloud line; capture its disclosed growth verbatim. The closest thing Oracle has to a "steady non-AI cloud" read.
- **C-2 margin:** capture segment / company GM% and OM% here; the trajectory analysis runs once, in OR5.

---

## OR3. Physical Buildout (applies `ai-buildout.md` B-1, B-2)

- **GW-delivered disclosure** — Oracle discloses capacity delivered in gigawatts (rare and valuable); track delivered-vs-guided every quarter in the B-1 slippage ledger. The Q-over-Q delivery ramp is the cleanest public datapoint on gigawatt-scale AI datacenter execution anywhere in the market.
- **Utilization** — Oracle has disclosed GPU utilization (value in Reference Anchors); watch whether the metric keeps being disclosed (disclosure-drop discipline per ai-buildout.md).
- **Site dashboard seeds (rotate at runtime):** Stargate sites — Abilene TX (flagship), Shackelford TX, Milam TX, Doña Ana NM, Lordstown OH, Saline MI, Wisconsin — plus non-Stargate OCI regions and international builds. Track ownership splits (Oracle hardware vs SoftBank hardware vs developer-owned shells), on-site generation, grid approvals, and community/regulatory friction per site.
- **Third-party site tracking** (satellite analyses, developer filings) is unusually rich for Stargate — usable, labeled per the shared discipline.

---

## OR4. Demand & Backlog Quality (applies `ai-buildout.md` B-3)

- **RPO conventions:** Oracle reports total-company RPO (cloud and non-cloud); the disclosed **% expected within 12 months** is the key conversion metric — track its trajectory, not just headline RPO. Duration stretch has been the dominant driver of headline RPO at Oracle.
- **Concentration:** OpenAI's share is a rating-agency / sellside estimate (Oracle does not disclose the split — always label the source). OpenAI's funding capacity, spend pace, IPO timeline, and any reported shortfalls or renegotiations are standing inputs — route to/from the analyst's AI-demand tracking.
- **Diversification evidence:** count of customers above disclosed deal thresholds, named non-OpenAI anchors, and the share of new bookings from non-OpenAI counterparties. The single most-watched forward item on Oracle.
- **Bookings structure:** Oracle discloses in-quarter AI contract signings ($ value) and their structure mix (types per B-4) — capture both verbatim.

---

## OR5. AI Capex Economics — Margin Trajectory (applies `ai-buildout.md` B-5)

The analyst's priority section.

- **Blended vs like-for-like:** Oracle's blended GM% is structurally declining as low-margin AI infrastructure grows against ~70%-style software margins — run the B-5 three-way decomposition before reading any margin print as deterioration or improvement.
- **Contracted-vs-realized watch — THE margin debate on Oracle:** management's contractual-margin claim vs third-party GPU-rental margin reporting (both in Reference Anchors). Capture the management claim verbatim each quarter and test realized OCI / cloud margin convergence toward it as vintages ramp.
- **BYOH margin mechanics:** BYOH deals produce lower revenue but much lower cost per GW — margin *percentage* may rise while gross-profit dollars per GW fall (or vice versa). Track GP$ alongside GM% as BYOH mix grows.
- **Depreciation queue:** Oracle's capex acceleration implies a multi-year depreciation wave — flag the D&A-vs-trailing-capex gap explicitly each quarter.
- **Segment IOMA** on the cloud / OCI line per the house convention, GAAP segment inputs where available.

---

## OR6. Funding Chain (applies `ai-buildout.md` B-6)

- **Capex three-layer reconciliation (mandatory each quarter):** (1) net cash outlay for capex (Oracle's preferred measure, per the press-release table), (2) reported capex (higher by customer prepayments/timing), (3) rating-agency gross estimates. State which layer every ratio uses.
- **Self-funding test:** Oracle is the clearest large-cap case of a credit-market-gated buildout (ratio in Reference Anchors). Track the ratio's trajectory and the FY27 raise execution (debt reception, ATM equity pace and dilution).
- **Credit as forward capex indicator:** ratings path, new-issue spreads, any covenant discussion. A slide to junk would repress the buildout itself.
- **Prepayments as funding:** customer prepays (incl. BYOH) sit between bookings and financing — map them in the B-6 circularity check.
- **Duration mismatch:** long datacenter leases vs ~5-year compute contracts — capture disclosed terms when given.

---

## OR7. Supply-Chain Cross-Reads (applies `ai-buildout.md` B-7)

- Accelerator mix and generations in management's words (Stargate tranche architecture — verify at runtime); any custom-silicon developments.
- Component / memory cost inflation inside capex guidance — isolate and route to the memory-cycle modules.
- Power: on-site generation and grid-approval friction at Stargate sites — sector-wide energization signals.

---

## OR8. Oracle Bottom Line — buildout scoreboard (replaces core Step 4 — written once, in Step 4's slot)

Render the B-8 scoreboard as the verdict table — one row per pillar, improving / stable / deteriorating, one line of evidence, ref — then the industry-signals paragraph. No equity verdict; no re-narration.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Capacity conversion — GW delivered vs guide, utilization, slippage direction | | | OR3 |
| 2. Demand reality — 12-month conversion share, bookings breadth, non-OpenAI diversification, anchor-counterparty health | | | OR4 |
| 3. Structure & risk transfer — BYOH / prepay mix shift and what it says about bargaining power and funding relief | | | OR4 / OR6 |
| 4. Margin trajectory — like-for-like after mix; contracted-vs-realized convergence; GP$/GW | | | OR5 |
| 5. Funding sustainability — self-funding ratio trajectory, raise execution, ratings / spreads, duration mismatch | | | OR6 |
| 6. Input constraints — which input binds next (power, accelerators, memory) | | | OR7 |

**Industry-signals paragraph (the module's final output):** what this quarter's Oracle print says about (1) AI compute supply/demand balance — delivery pace, utilization, conversion share; (2) the funding environment for the buildout complex — credit reception, raise execution, self-funding trajectory; (3) component supply chains — capex composition, cost-inflation pass-through; (4) the demand ecosystem's health — OpenAI / anchor-counterparty signals, diversification pace. Preserve the buildout-tracker framing throughout.

---

## OR-FW. Oracle Filing Watch (applies `filing-check.md` F-6)

**Filing pass only.** This block is not rendered in the earnings report. `filing-check.md` F-6 renders it when the 10-Q / 10-K is read; each row names the section whose read it updates.

Oracle is tracked as a buildout, so the filing is read for the funding chain and for the obligations that build up ahead of revenue.

| Watch item | Where it sits in the filing | Feeds | What would change the read |
|---|---|---|---|
| Leases signed but not yet commenced — total $ and the range of lease terms | Leases note | OR6 duration mismatch (B-6) | A step-up larger than the growth in 12-month RPO conversion: capacity is being committed faster than demand converts. Lease terms far longer than contract terms widen the mismatch |
| Operating and finance lease liabilities on the balance sheet, and finance-lease additions | Leases note; supplemental cash-flow information | OR6 capex three-layer reconciliation | Finance-lease additions rising as a share of capital formation: reported capex understates the build |
| Non-cancellable purchase obligations (hardware, data-center construction, power) | Commitments note | OR3 delivery ramp; OR6 | Obligations due within 12 months above the guided capex run-rate: the guide is light, or timing has slipped |
| Borrowings — issuance in the quarter and after quarter-end, maturity ladder, commercial paper, term loans, covenants, undrawn facilities | Borrowings note; liquidity section; subsequent events | OR6 self-funding test and credit read | Shorter maturities, secured or project-level structures, or a new covenant: funding is getting harder before ratings move |
| Equity raised — shares sold, proceeds, programme remaining | Equity note; Part II unregistered sales / repurchases | OR6 raise execution | Pace against the stated plan; issuance at falling prices |
| RPO wording — total, 12-month share, and any language on cancellation, conditions or customer-supplied hardware | Revenue note (remaining performance obligations) | OR4 conversion and enforceability (B-3) | New conditional or cancellable language; the 12-month share stated differently from the call |
| Deferred revenue and customer deposits / prepayments — amount and classification | Balance sheet; revenue note | OR4 bookings structure → OR6 prepayments as funding | Prepayments growing faster than OCI revenue: customers are funding the build (relief), and bookings overlap with financing (B-6 circularity) |
| Concentration — any customer at or above 10% of revenue or receivables; risk-factor wording on reliance on a few AI customers | Concentration disclosure; risk factors | OR4 concentration; core 3d-2 | A primary disclosure replaces the rating-agency estimate. New wording naming dependence on one counterparty is a change even without a number |
| PP&E by class — construction in progress vs in service; any useful-life change | PP&E note; accounting estimates | OR5 depreciation queue; `cloud.md` C-2 | Construction in progress rising faster than assets in service: the depreciation wave is further out but larger |
| Investments in customers or suppliers, and gains or losses on them | Investments / fair value notes; non-operating income | OR6 circularity check (B-6) | A new stake in a counterparty that is also a large customer |
