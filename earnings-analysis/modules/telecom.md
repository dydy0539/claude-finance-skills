# Telecom Industry Module

Append these sections after the core earnings analysis Bottom Line when analyzing any telecom **service provider** (operators). Do not load it for network-equipment vendors (e.g. Nokia → `nokia.md`, Ericsson) — their customers are the operators these KPIs describe. This module owns the **generic telecom KPI definitions and reads**; a company module loaded on top of it (e.g. `att.md`) adds only company-specific rows, targets, and reads and refers back here by section ID.

**Single-home rule:** where a telecom metric duplicates a core table (capex, FCF, dividends in core 3g; debt in core 3f), the core section renders the table with the extra rows named below and the telecom section carries only the industry reads. If the company module defines its own bottom line (e.g. `att.md` A11), that bottom line replaces both core Step 4 and T9 — a report never carries two.

---

## T1. Subscriber Metrics

The most market-sensitive section for telecom earnings.

- **Postpaid phone net adds** — absolute number and YoY trend; is the company gaining or losing share?
- **Postpaid phone churn** — report as %; below 1% is best-in-class; rising churn is a red flag
- **Prepaid net adds / churn** — directionally important; less monetizable than postpaid
- **Total wireless net adds** — include tablets, wearables, IoT if broken out
- Compare net adds to the prior quarter and prior year quarter; note any sequential inflection

---

## T2. ARPU & Revenue Quality

- **Postpaid phone ARPU** — YoY change; is pricing power holding?
- **Service revenue** — strip out equipment revenue to isolate the recurring stream; report YoY growth
- **Equipment revenue** — note if the upgrade cycle is boosting or depressing top-line optics
- Comment on promotional intensity: is ARPU growth coming from pricing or mix, or being eroded by promos?

---

## T3. EBITDA Service Margin

- Report **EBITDA service margin** = EBITDA ÷ service revenue (not total revenue)
- This is the industry-standard profitability measure for wireless; total-revenue margin is distorted by equipment
- YoY change and trend direction
- Note any one-time items (restructuring, network costs, lease accounting) that affect comparability

---

## T4. Network Capex & Capex Intensity (reads on core 3g)

Core 3g renders total capex; add rows for **capex as % of revenue (capex intensity)** and, if disclosed, **wireless capex vs wireline / fiber capex**. Reads:

- Is capex rising (investment cycle) or declining (harvest mode)?
- Management commentary on capex guidance and trajectory — telecom capex cycles are multi-year

---

## T5. Free Cash Flow After Capex (reads on core 3g)

Core 3g renders OCF, capex, FCF, FCF margin, and dividends paid; add a row for the **FCF payout ratio = dividends ÷ FCF**. Reads:

- Is FCF covering the dividend?
- Note any working-capital swings and one-time payments (spectrum, litigation) that distort FCF
- YoY FCF trend vs management's FCF guidance (guidance table in core 3e)

---

## T6. Fixed Wireless Access (FWA)

- **FWA net adds** for the quarter and cumulative subscriber base
- Revenue contribution if disclosed
- Management's FWA subscriber target and progress vs. target
- Competitive positioning: is FWA cannibalizing cable broadband, or attracting new-to-broadband customers?
- ARPU for FWA vs. fiber (if available) — helps assess monetization quality

---

## T7. Broadband & Fiber

- **Fiber net adds** — absolute number and YoY trend
- **Total broadband net adds** (fiber + copper/DSL + cable if applicable)
- **Fiber passings** — cumulative homes/businesses passed; pace of buildout vs. target
- **Fiber penetration rate** = fiber subscribers ÷ fiber passings; rising penetration = maturing market
- **Fiber + mobile bundle attach rate** — convergence is a key strategic moat; rising attach = pricing power and churn reduction

---

## T8. 5G & Spectrum Deployment

- Coverage metrics: population coverage (C-band, mmWave, low-band) vs. prior quarter
- Network quality commentary: any third-party rankings (Opensignal, Ookla, RootMetrics) cited?
- Spectrum holdings update: any new licenses, auctions, or build-out milestones
- Standalone 5G (SA) vs. non-standalone (NSA) progress — SA enables network slicing / enterprise use cases
- Enterprise 5G pipeline: deals, private network wins if disclosed

---

## T9. Telecom Bottom Line (replaces core Step 4 when no company module defines its own)

A verdict table plus a one-sentence close naming the single biggest risk to the telecom thesis heading into next quarter. Not rendered when a company module's bottom line (e.g. `att.md` A11) is loaded.

| Question | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| Subscriber momentum accelerating or decelerating? | | | T1 |
| Share gainer or defender in wireless? | | | T1 / T2 |
| Fiber / FWA buildout on track and converting to revenue? | | | T6 / T7 |
| FCF sufficient to fund capex, dividends, and debt service simultaneously? | | | T4 / T5 / 3f |
