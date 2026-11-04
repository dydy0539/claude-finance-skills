---
name: "claim-check"
description: "Use for ANY question about why a company performed a certain way or why its results, margins, KPIs or guidance changed, even casual one-liners: test the explanation against macro, peers, substitutes, suppliers, customers."
---

# Claim Check: verify the explanation behind company performance

## Stance
Management has incentives to take credit when results are good and to blame external factors when results are bad, because their jobs depend on shareholder confidence. So every causal explanation management gives is a **hypothesis to test, not a conclusion**. The same applies to the street narrative and media explanations.

Skepticism is not the same as disbelief. Management is often telling the truth, and "corroborated" is a perfectly good outcome. The job is to verify, not to assume spin.

## When to use
Use this skill whenever Yi asks why a company performed the way it did, in any wording, with or without another skill running. Examples:
- "Why did X do so well this quarter?" / "Why did X miss?"
- "What's behind X's margin drop?" / "Why did X's revenue suddenly accelerate?"
- "Is management's explanation credible?" / "claim check X"
- Any sudden inflection in revenue, margins, orders, KPIs or guidance that needs explaining
- Called from earnings-analysis, beaten-down-check, quick-glance or deep-research when they reach a "why did this happen" question

It does not apply to pure price moves with no operating question behind them (that is "news search"), or to valuation questions.

## Step 1: Find and extract the claims
If Yi did not supply documents, first find the explanation being tested: the latest press release, slides and transcript (Quartr if available, otherwise IR site and web), plus the main street or media narrative.

List each causal claim:
- What moved (metric, direction, size)
- The cause cited, and who cited it (management, sell-side, media)
- Type: **credit** (internal achievement) or **blame** (external factor)
- Any quantification given

Also note what is missing: analyst questions that were deflected, metrics previously disclosed that have been dropped, and KPI definitions that changed.

## Step 2: Turn each claim into a testable prediction
Work from first principles: "If this claim is true, we should also see ___." For example:
- "Weak end demand" → peers should be weak too, customers should report lower purchases or inventory cuts, suppliers should see fewer orders.
- "Share gains from our superior product" → peers should be growing slower or shrinking, and customers should be shifting volume.
- "FX headwind of X%" → currency moves times revenue mix should produce roughly X%.

These predictions decide what evidence to gather.

## Step 3: Gather evidence through each lens
Gather in parallel where possible. Align fiscal periods first, because peers' quarters may not match.

1. **Macro**: the relevant series (end-demand indicators, trade data, FX, rates, input commodity prices). Do timing and magnitude match the claim?
2. **Peers**: same-period results and commentary from direct competitors.
   - Same direction and similar size → industry-wide.
   - Divergence → company-specific.
   - Red flags: blaming macro while peers grew; claiming share gains while peers grew just as fast (that is the tide, not share).
3. **Substitutes**: is demand moving to an alternative product or technology? A decline framed as cyclical may be structural substitution.
4. **Suppliers**: supplier commentary, order trends, lead times, capacity plans and pricing. Does upstream activity corroborate the claimed volume or demand?
5. **Customers**: customer capex, inventory levels, sell-through, and what customers say about this vendor or category. A customer inventory build can make a demand beat look stronger than it is (pull-forward).
6. **Five forces**: did a change in buyer power, supplier power, rivalry, new entrants or substitutes actually cause the move? Classify the driver as **structural**, **cyclical** or **execution**.
7. **Management track record**: past guidance vs. actuals, earlier explanations that later proved wrong, and history of changing KPI definitions.

## Step 4: Size check
Test whether the cited driver can account for the size of the move. Run the arithmetic in code (FX translation, price × volume split, peer growth differential). An explanation that is true but too small to explain the move is only partly corroborated.

## Step 5: Verdict
Give each claim one verdict:
- **Corroborated**: independent evidence supports both direction and size
- **Partly corroborated**: the cause is real but explains only part of the move, or the evidence is mixed
- **Unverified**: not enough independent evidence either way. Use this instead of guessing.
- **Contradicted**: independent evidence points the other way

Then give:
- **What actually drove it**: a best reconstruction split into industry/macro vs. company-specific, with rough proportions if the data allows
- **What to watch**: the next data points (a peer's report, a supplier's monthly sales, a macro release) that would confirm or overturn the verdict

## Rules
- Cite every external data point. Keep facts separate from inference.
- Say plainly when management's explanation checks out. Do not lean toward skepticism to look rigorous.
- Do not let one lens decide the verdict when the others disagree. Explain the conflict.
- Prefer primary sources: filings, transcripts, official statistics.

## Sources
- If the Quartr connector is available, use it for transcripts and financials of the company, peers, suppliers and customers (related companies, transcripts, financials).
- Use web search for macro data, trade statistics and news.
- Use company filings and IR pages for disclosures.

## Output
- **Quick conversational question** (e.g. a one-line "why did X do this?"): answer in the reply with the verdict per claim, the reconstruction and the key evidence, then offer the full HTML report.
- **Standalone report request**: a self-contained styled HTML report in Yi's research-report standard. Put the claims-and-verdicts table at the top, followed by evidence by lens, the reconstruction, the watch list, and sources.
- **Called from another skill**: a "Management claim check" section inside the parent report, with the same verdict table, reconstruction and watch list.