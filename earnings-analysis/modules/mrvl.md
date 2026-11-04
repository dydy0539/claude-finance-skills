# Marvell (MRVL) — Company-Specific Module

Read this module when analyzing Marvell Technology earnings. It extends the core earnings-analysis skill with Marvell's optical/DSP franchise decomposition, custom-ASIC ramp tracking, the five end-market segment frame, semiconductor cyclical discipline (inventory, bookings, lead times), the gross-margin trajectory debate under product-mix shift, capital-allocation mechanics, and a deliberate Broadcom (AVGO) cross-check.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per V4") instead of restating it. For MRVL the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| Optical/interconnect revenue and share of DC; speed-node share narrative; supply-constrained framing; Google socket; module-partner channel; coherent-lite; DCI portfolio-vs-new-product distinction | **V1** | reference only |
| Custom ASIC program tracker; NRE vs production; **beat-source attribution** (optical vs ASIC); program risk events; multi-year framings | **V2** | — |
| Five-segment table | **core 3d** (V3 supplies the MRVL reads, the DC-% trajectory, trough calls and next-Q segment commentary — no second table) | — |
| Gross-margin bridge and mix effects; "flat-to-down is the base case / upside is the surprise"; long-term GM target language | **V4** (GM rows render in core 3b / 3e; V4 owns the bridge and reads) | — |
| Inventory, bookings, lead times, channel inventory, non-cancellable commitments; DC-vs-non-DC cohort split | **V5** (core 3f keeps the inventory $ line; V5 owns the reads and adds days/bookings) | — |
| R&D intensity, tape-out cadence, opex discipline, GAAP/non-GAAP gap | **V6** (opex $ rows render in core 3b; V6 owns the reads) | — |
| Buyback − SBC spread, share-count direction, authorization runway, debt mix, capex/FCF; **storage-decline overlay** | **V7** (dollar rows render in core 3f/3g; V7 owns the reads and the storage overlay) | — |
| AVGO cross-check | **V8** | — |
| Guidance annotations, sequential-guide convention, IOMA band, beat-and-raise quality, FY directional segment guide as the raise signal | **core 3e**, annotated per V9 (no separate module table) | — |
| Catch-all items | **core 3j**, with V10's MRVL-specific prompts folded into the same list | — |
| Bottom line | **V11 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated at authoring (pre-FY27 prints; verify against the actual prior-quarter documents) — re-verify every print

Keep every hard-coded number here and nowhere else; update this block when a new print is analyzed. Sections describe *what to look for*, not last quarter's values.

- **FY directional segment guide going into the quarter:** Data Center +40% YoY in FY27; Interconnect/optical +50% YoY. The high-quality outcome is the optical guide stepping up toward +60% or beyond.
- **Beat cadence:** Marvell has historically beaten by ~1% per quarter on the sequential guide. Consensus is near-even on the print after a ~2× stock move.
- **IOMA band:** Marvell's IOMA in revenue-growth periods has historically run 40–60%.
- **1.6T supply:** industry checks suggest 1.6T optical demand is real and supply-constrained, with lasers running roughly 10–15% short.
- **2.4T coherent-lite:** unit ASPs in the $200–$250/unit range cited in sell-side models; volume potentially material in FY28/CY27 and beyond.
- **DCI:** "supplying DCI modules to all five major hyperscalers this year" refers to the existing portfolio; Electra/Libra-class coherent DSPs referenced as sampling in 2H of the current year are future revenue.
- **Custom programs:** Trainium-class (Amazon), Maia-class (Microsoft), a third/rumored hyperscaler (variously Meta, Apple, others depending on quarter).
- **Google socket:** effectively all of Google's optical DSP today; supplies Innolight (one of Google's primary optical-module partners).
- **Fabless on TSMC and Samsung**; node transitions N5 → N3 → N2 drive wafer cost; 1–2 large advanced-node tape-outs per year.
- **Corporate history:** acquisitive (Cavium, Inphi, Innovium); divested Wi-Fi connectivity to NXP; net debt from the Inphi acquisition; several material CFO / president-level transitions in recent years.

---

## Marvell Context

Marvell is a fabless semiconductor company. Revenue is reported across **five end markets**: Data Center, Carrier Infrastructure, Enterprise Networking, Consumer, and Automotive/Industrial. Data Center is the dominant segment and primary growth driver; the four non-DC segments are deeply cyclical and have moved through a prolonged inventory correction. Within Data Center the product mix matters more than the segment headline — the franchise breaks into (a) **optical/interconnect** (electro-optics DSPs, TIAs and drivers, PAM4 and coherent DCI modules) and (b) **custom silicon / ASIC** (hyperscaler-designed accelerators and switch silicon under multi-year programs). The standing frame: *optical pays the bills now; custom chips are the 2027+ story; demand is confirmed, supply is the limiter — the quarter won't be the story, the guide will be.*

**Six thesis pillars** (each owned by one section): (1) optical/DSP franchise share and ramp — disproportionate share at the leading speed nodes and effectively the entire Google optical-DSP socket via the Inphi legacy (V1); (2) custom ASIC ramp trajectory — the FY27+ growth lever with wider error bars than optical (V2); (3) five-segment end-market mix recovery — the non-DC segments dictate the trough-to-recovery shape (V3); (4) gross-margin trajectory under mix shift — custom ASIC is structurally lower-GM, a known headwind the market is already partly braced for (V4); (5) semiconductor cyclical discipline — inventory days, bookings, lead times, channel commentary (V5); (6) capital allocation under a growth-investment cycle — buyback vs SBC, share count, dividend, debt mix, and the storage decline that drags consolidated growth (V7).

---

## Marvell Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Marvell) | Owner |
|---|---|---|
| **Fiscal calendar** | FY ends late January/early February; FY27 ≈ calendar 2026. Always note FY vs CY when comparing to peers (AVGO, NVDA on different calendars); "this quarter" = MRVL's fiscal quarter. | V8 |
| **Sequential guidance convention** | Revenue and OI/EPS guided for the *next* quarter only, in absolute $ ranges; full-year guidance given as directional segment growth (e.g., "Data Center +40% YoY") rather than absolute totals. | V9 |
| **Optical / Interconnect** | PAM4 DSPs, coherent DSPs (incl. coherent-lite for short-reach/DCI), TIAs, drivers, active optical modules. Sometimes a sub-line of Data Center, sometimes a broader "interconnect" framing. Inphi-legacy; Marvell's highest-margin DC revenue. | V1 |
| **Custom silicon / Custom ASIC** | Hyperscaler-designed accelerators and merchant silicon co-designed and manufactured under multi-year programs (NRE → production ramp → tail). Disclosed at program level only when management chooses. Lower GM than optical or merchant silicon; very large per-program TAM in production years. | V2 |
| **DCI (Data Center Interconnect)** | Long-reach connectivity between data centers, typically coherent optics. "Coherent-lite" DSPs (Electra/Libra-class) target short-reach intra-DC or campus links at coherent rates; product cycles announced ahead of revenue. | V1 |
| **Storage (NAND controllers)** | Legacy controller business, primarily HDD and consumer SSD; historically large, declining share. Folded into Data Center (enterprise SSD), Enterprise Networking or Consumer depending on customer. | V7 |

---

## V1. Data Center — Optical / Interconnect Franchise

The highest-conviction part of the thesis and the cleanest near-term growth engine. Track magnitude, the share narrative across speed nodes, and the supply-vs-demand framing.

| Metric | This Q | Prior-Year Q | YoY Δ% |
|---|---|---|---|
| Data Center revenue (total) | | | |
| Interconnect / optical revenue (if disclosed) | | | |
| Interconnect share of Data Center (%) | | | |

**Speed-node share narrative — capture what management says about each:**

| Speed node | Marvell share narrative | What to capture this quarter |
|---|---|---|
| **800G** | Mature node; dominant DSP+TIA+driver share; tail volumes continue as 1.6T ramps | Still growing, plateauing, or rolling over as 1.6T cannibalizes? Pricing commentary as the node matures |
| **1.6T** | Ramping node; the next 4–8 quarters define share. Widely believed majority share at leading hyperscaler design-ins; Broadcom is the primary competitor and expected to focus its DSP efforts here | Volume ramp, ASP commentary, supply visibility (lasers/optical components are the typical bottleneck). Any change to share claims is cross-checked in V8 |
| **2.4T coherent-lite** | Earlier-cycle product targeting Google's scale-across / DCI-style topology; high ASPs (Reference Anchors) | Sampling status, design-win commentary, named-customer references, FY28/FY29 volume framing. Easy for sell-side to underestimate if not modeled separately |
| **DCI / coherent** (Electra, Libra, successors) | Newer coherent DSP class for short-reach DCI; aligns with Lumentum, Arista, Nokia "scale-across" narratives | Sampling status and which customer cohorts management explicitly names |

**Reads (this section owns the optical franchise):**
- **Supply vs demand framing.** 1.6T demand is real and supply-constrained (Reference Anchors). **A clean quarter mostly reflects getting more parts, not surfacing new demand.** The size of any raise depends on capacity coming online (Marvell-internal yield, partner laser supply, module-partner assembly), not on whether demand exists. Capture specific supply commentary (component availability, expedites, allocations between customers).
- **Google socket framing.** The thesis-relevant question is *whether the Google socket is widening* — across more speed nodes, more link types (scale-across, scale-up, DCI), more module partners — not whether Marvell holds it.
- **Google optical volume ≠ Google TPU volume.** Google's pods use optical-circuit-switching topologies; optical links per accelerator rise with each pod generation, so per-TPU optical content compounds even in flat-TPU-shipment years. Sizing Google off TPU units systematically understates the opportunity — watch for management framing that confirms or contests this.
- **Innolight / module-partner channel.** Marvell sells DSP and TIA into module partners, who sell modules to hyperscalers; capture module-partner share dynamics — this is the layer where laser-supply constraints bite.
- **Coherent-lite framing.** 2.4T coherent-lite is a distinct franchise from 1.6T PAM4 with less Broadcom overlap and potentially much higher unit ASPs. If management lifts the volume framing or names a customer cohort here, that is the highest-impact single comment from a thesis perspective.
- **DCI portfolio vs new product.** Be precise between *existing-portfolio* deployment (today's DCI modules) and *new-product sampling* (Electra/Libra-class, future revenue) — confusing the two overstates the current ramp.

---

## V2. Data Center — Custom Silicon / ASIC Ramp

The FY27+ growth lever and the higher-error-bar part of the thesis. Track program-level visibility, ramp timing, and the GM dilution (mechanism in V4).

| Program | Customer | Status this quarter | FY ramp framing |
|---|---|---|---|
| Hyperscaler accelerator A (Trainium-class) | Amazon | | |
| Hyperscaler accelerator B (Maia-class) | Microsoft | | |
| Hyperscaler accelerator C (third / rumored) | Unconfirmed | | |
| Any newly disclosed / new-win program | | | |

**Avoid anchoring to specific product code-names** that rotate. The durable framings are: *which hyperscaler*, *which generation* (current vs next-gen design-win in NRE), *what stage* (NRE / pre-ramp / production ramp / mature / tail), and *what magnitude* of program revenue per year management is willing to imply.

**Reads (this section owns beat-source attribution and program risk):**
- **NRE vs production revenue mix.** NRE (engineering services) carries different margin and lumpiness than production silicon; capture if management distinguishes them or if a program is transitioning from NRE-heavy to production-heavy.
- **Beat-source attribution.** When the quarter beats, the higher-quality outcome is upside from *optical* (predictable, higher-margin, supply-driven). Upside from *custom ASIC* is welcome but less repeatable — programs pull in or push out by a quarter; a beat driven by an ASIC pull-in is not the same as an optical step-up. Read carefully which lever management attributes the beat to.
- **Program risk events.** Customer cancellations, generation-skip decisions ("customer X is going internal / multi-source on next-gen"), competitor design-wins on subsequent generations, NRE write-offs — typically not in the press release; they surface in Q&A or 10-Q risk-factor language (and in the V8 cross-check).
- **Multi-year revenue framing.** Marvell has given multi-year program framings ("$X billion serviceable opportunity"). Capture any update, and especially any *removal* of a previously-cited framing — a number disappearing is itself signal.

---

## V3. Five End-Market Read (on the core 3d table)

Core 3d renders the segment table for MRVL with these columns: Segment | This Q $ | YoY Δ% | QoQ Δ% | % of total revenue, with rows Data Center, Carrier Infrastructure, Enterprise Networking, Consumer, Automotive / Industrial, plus a **DC as % of total revenue** trajectory line. V3 does **not** render a second table; it adds the MRVL-specific reads directly under 3d:

- **Data Center** — composition (optical vs custom ASIC vs storage) matters more than the segment total (V1 / V2). Storage inside DC can dilute growth optics if it declines faster than DC-ex-storage grows (V7 overlay).
- **Carrier Infrastructure** — base-station processors, optical transport, embedded compute; cyclical recovery tied to global carrier capex and 5G build-out cadence. Capture trough-recovery framing and any China-specific exposure (a meaningful portion of carrier wireless silicon historically goes to Chinese OEMs; tariff or sanction language is signal — V10 prompt).
- **Enterprise Networking** — on-prem networking and storage controllers for enterprise OEMs; cyclical with enterprise IT spend, lagging consumer/cloud by a quarter or two on both inflections. Inventory-correction recovery has been the dominant theme.
- **Consumer** — storage controllers (HDD primarily, some SSD), some networking; secularly declining as HDD content per system erodes. A deeper-than-expected QoQ step-down can mask DC strength in headline numbers.
- **Auto / Industrial** — Ethernet PHYs and embedded processors; smallest segment but secular-growth-coded; design-win commentary tracks well over multi-quarter windows.
- **DC as % of total** — the transition from "diversified semis" to "DC-led" is a structural pillar; the % share is the cleanest summary metric.
- **Non-DC trough calls** — when management says "carrier has troughed" or "enterprise networking is at the bottom," capture the framing and the proof point (bookings, lead times, customer commentary per V5). Trough calls drive a meaningful chunk of the non-DC valuation.
- **Next-quarter segment commentary** — the sequential guide typically includes directional segment commentary ("DC up double digits, carrier roughly flat, enterprise modest growth"); capture each as segment rows in 3e.

---

## V4. Gross Margin — Bridge and Mix Effects

Corporate gross margin is the single most-debated margin line on the stock. GAAP / non-GAAP GM and the QoQ bps change render in core 3b, and the next-Q GM guide in 3e; V4 owns the bridge and the reads — no second table.

**Conceptual margin bridge — capture whichever drivers management attributes the change to:**

- **Custom ASIC mix** — structurally GM-dilutive; each quarter of higher custom mix → lower corporate GM, all else equal.
- **Optical mix within DC** — GM-accretive; a quarter where optical outgrows custom can offset the custom-mix headwind.
- **Storage / consumer mix** — historically above-corporate-average margins; their secular decline is a slow GM headwind competing with the custom-mix headwind.
- **Wafer cost / node leverage** — node transitions drive wafer cost; watch commentary on supply contracts, NRE amortization, wafer-price step-changes.
- **Inventory reserves / write-downs** — episodic; capture if material.
- **Capacity utilization** — back-end (assembly/test) underutilization in low-volume periods drags GM; ramp-period absorption helps (cyclical context in V5).

**Reads (this section owns the GM debate):**
- **GM flat-to-down is the consensus base case** — most models have GM declining a few hundred bps over 12–24 months as custom mix grows. A flat-to-down print is not a negative surprise; flagging it as such is a misread.
- **GM upside is the rarer / more positive outcome** — non-GAAP GM expanding sequentially despite strong custom-ASIC growth is the real positive signal: optical mix offsetting more than expected, custom-ASIC margin structurally better than feared, or wafer pricing in Marvell's favor.
- **Long-term GM target** — capture any commentary on long-term targets and trajectory. Tonal shifts are meaningful — "we still see 60%+ long-term" vs "we're recalibrating the long-term framing" are very different signals.
- **Quantify the dilution** — watch whether management quantifies the GM dilution per dollar of custom revenue.

---

## V5. Semiconductor Cyclical Discipline — Inventory, Bookings, Lead Times

Standard semis cyclical reads. They matter most for the non-DC segments still working through inventory recoveries, but watch all for the consolidated picture. Core 3f carries the inventory $ line; V5 adds days and bookings and owns the reads.

| Metric | This Q | Prior Q | Prior-Year Q | Read |
|---|---|---|---|---|
| Inventory days (Inventory / COGS × days in Q) | | | | |
| Book-to-bill / bookings commentary (qualitative if no number) | | | | |
| Lead-time commentary | | | | |
| Channel inventory commentary | | | | |
| Non-cancellable commitments / supply agreements (YoY) | | | | |

**Reads (this section owns the cyclical reads and the two-cohort rule):**
- **Inventory build outpacing revenue growth** = customer/channel pull-in (positive — visibility into next-quarter shipments) *or* demand softness building inventory on Marvell's own balance sheet (negative). Opposite thesis implications; rely on management framing. Inventory days falling = healthy turn acceleration.
- **Book-to-bill > 1** for the non-DC segments would confirm the trough-recovery narrative (V3); watch whether management quantifies it segment-by-segment or only at corporate level.
- **Lead times** — extending = capacity-tightening / supply-constrained / pricing-power restoration; compressing = demand-softening or supply-easing. Direction matters more than level.
- **Channel inventory** — particularly relevant for Consumer and Enterprise Networking (distributor channels). "Channel inventory has normalized" is the standard trough-recovery proof point.
- **Non-cancellable commitments** — long-term wafer purchase agreements or NRE prepayments sit in "other long-term liabilities" or operating cash flow; sharp reductions can indicate forward-supply visibility softening.
- **Treat the two cohorts separately.** For DC optical the bottleneck is upstream (lasers, optical components at module partners, V1), not Marvell-internal capacity — so inventory and lead-time signals for DC behave differently than for the cyclical non-DC segments.

---

## V6. R&D, OpEx Discipline, and Operating Margin

Marvell runs high R&D intensity (deep silicon roadmap, advanced-node tape-outs, multi-program ASIC engineering); operating leverage is more constrained than for pure-software companies but still a meaningful lever as DC scales. R&D $, R&D % of revenue, SG&A, non-GAAP OI and OM render in core 3b; V6 owns the reads.

**Reads (this section owns opex discipline and the GAAP gap):**
- **R&D growth vs revenue growth** — meaningfully slower = operating leverage; in line = neutral; faster = tape-out-heavy / investment-cycle framing. Capture management's stated cause (new node tape-out, new program ramp, ASIC headcount).
- **Tape-out cadence** — 1–2 large advanced-node tape-outs per year; tape-out-quarter R&D spikes are normal and called out. Don't read a one-quarter spike as an opex discipline issue without checking for tape-out attribution.
- **Operating leverage** — apply core 3c IOMA to consolidated and, if segment OI is disclosed, to Data Center; the IOMA band and its mix-shift interpretation live in V9.
- **Non-GAAP vs GAAP gap** — large (SBC, restructuring, Inphi acquisition amortization). A widening gap from rising SBC feeds the share-count discussion in V7.

---

## V7. Capital Allocation, Share Count, and Storage Decline

Marvell runs a deliberate capital-return program (buyback + dividend) inside a growth-investment cycle. SBC, buyback $, dividends, diluted shares and net debt render in core 3f/3g; V7 adds the **buyback − SBC (net per-share return)** line and **SBC as % of revenue** to 3g and owns the reads.

**Reads (this section owns the per-share thesis and the storage overlay):**
- **Buyback − SBC spread** — positive and widening = real per-share value creation; positive but narrowing = pace decelerating relative to dilution; negative = net dilution. Pace varies quarter to quarter; the trailing-4Q spread is the cleaner read.
- **Share-count direction (YoY)** — the summary metric: down = capital-return story working; flat = treadmill; up = reduced buyback (capital reallocated to debt paydown / M&A / capex) or SBC accelerating.
- **Authorization runway** — remaining authorization and pace; project quarters of runway. New authorizations often arrive at the FY-end print.
- **Debt mix** — net debt from the Inphi acquisition; track paydown vs refinancing trades. Debt paydown competing with buybacks is a legitimate choice — capture management framing.
- **Capex / FCF** — fabless, so capex is modest (test/lab equipment, IT, software capitalization); FCF margin should be high — track FCF / revenue and capex direction.

**Storage decline overlay** — storage is in secular decline and folded into DC, Enterprise Networking and Consumer; it can mask underlying DC-ex-storage strength. Capture: explicit storage commentary in prepared remarks (typically a directional read each quarter); whether storage is declining faster than the secular HDD content-erosion rate (sharper = accelerated SSD mix-shift or share loss; slower = strength); whether enterprise SSD controller revenue is offsetting the HDD decline (the bull case — track separately when disclosed); and **implied DC-ex-storage growth** (if DC is up X% and storage within DC is down Y%, underlying optical + ASIC growth is meaningfully higher than the segment headline).

---

## V8. Broadcom (AVGO) Cross-Check

Broadcom is Marvell's primary competitor in optical DSP, custom ASIC, and merchant switching silicon, and **typically reports approximately one week after Marvell** (reciprocal: AVGO module B8). Marvell's quarter-of confidence on share, ramp and win narratives are *claims awaiting validation* until Broadcom's print can test them.

| Marvell claim category | What Broadcom would have to say to confirm | What Broadcom would have to say to contradict |
|---|---|---|
| **1.6T DSP share** (Marvell typically claims majority) | 1.6T DSP framed as "ramping" / "next-gen focus" rather than "leading share today"; networking growth from switching silicon rather than DSP | 1.6T DSP design-win wins at named hyperscalers, or a 1.6T optical DSP TAM sizing with implied share above what Marvell's numbers leave for the residual |
| **Custom ASIC ramp pace** at named hyperscalers | Broadcom keeps framing its own programs (Google TPU, Meta MTIA-class) as the dominant share; no commentary on programs implied to be Marvell's | Broadcom claiming wins on programs Marvell has implied are its own (next-gen Trainium, next-gen Maia), or sizing AI networking + custom growth at a pace that leaves no room for Marvell's claimed ramp |
| **AI networking TAM and growth rate** | Broadcom AI networking + custom growth consistent with Marvell's DC + custom growth and a plausible implied industry rate | Broadcom much stronger than expected (market growing faster than Marvell's share would suggest is healthy) or much weaker (share shift toward Marvell that Marvell didn't claim) |
| **DCI / coherent / scale-across** | Broadcom coherent commentary absent or limited to long-reach; no overlap with 2.4T coherent-lite | Broadcom announcing a competing scale-across or coherent-lite product in a similar timeframe — compresses Marvell's TAM and ASP framing |

**Output instruction:** in the Marvell-quarter analysis, explicitly flag the items that depend on Broadcom validation and note the date Broadcom is expected to report. After Broadcom's print, revisit and confirm or revise the share claims.

---

## V9. Guidance Annotations for Core 3e (no separate table)

Marvell guides **next quarter only**, in absolute $ ranges, plus **FY directional segment growth**. Populate the core 3e next-quarter table with these rows; compute the implied YoY separately (and note QoQ) because the guide is sequential; do not build a second guidance table.

| Row in 3e | Marvell's form | Note |
|---|---|---|
| Total revenue | Absolute $ range, sequential | Headline; consensus-tracked. Compute implied YoY separately |
| Non-GAAP gross margin | % range or point estimate | The most-debated guidance line — apply the V4 read before flagging direction |
| Non-GAAP operating expense | Absolute $ range (R&D + SG&A) | Tape-out timing shifts it quarter to quarter (V6) |
| Non-GAAP EPS | $ range | Derived from revenue × GM − opex; cross-check vs assumed share count (core 3g) |
| Non-GAAP tax rate | % point estimate | Modest swings; flag a one-time true-up |
| FY directional segment growth | YoY % ranges by segment ("Data Center +40%", "Interconnect +50%") | **The cleanest "raise" signal** — the FY directional guide moving up is a material shift even without absolute $ guidance |
| Next-Q segment commentary | Directional by segment (per V3) | One row per segment |

**Less consistently disclosed — watch for:** capex guide; FCF direction; buyback / dividend pace; named-customer or named-program ramp commentary; AI networking TAM update (multi-year, episodic).

**Forward IOMA (3e) for Marvell (this section owns the IOMA band):** use consolidated revenue and non-GAAP OI per core 3e. Marvell's IOMA in growth periods has historically run **40–60%** (healthy, not extraordinary). Below that = mix-shift to custom ASIC compressing leverage; above = tape-out-light quarter or unusual GM lift. If the FY DC guide is being raised but consolidated forward IOMA is compressing, that is the custom-mix-dilution dynamic (V4) showing through — consistent with the thesis, not a thesis change.

**Beat-and-raise quality (3e qualitative read) for Marvell:** the ~1% sequential beat is the floor expectation, not the win. What moves the stock is the *next sequential guide* and especially the *FY segment-growth framing*: a clean 1% beat with the FY DC guide raised from "+40%" to "+50%" is far better than a 2% beat with the guide maintained. After a large stock move a fine quarter can still sell off if the FY guide is not raised meaningfully. The cleanest single signal is whether the **interconnect/optical FY growth guide steps up** (from "+50%" toward "+60%") — a raise driven by optical (the higher-quality lever) is worth more than one relying on custom ASIC (the wider-error-bar lever), even at the same dollar magnitude.

---

## V10. MRVL-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list, each under whichever 3j bucket fits — no separate module catch-all section. Everything else that used to sit here has an owner (custom-program risk events and dropped framings → V2; storage decline → V7; tape-out cadence and node cost → V6 / V4).

- **China and tariff exposure** — historical Carrier Infrastructure exposure to Chinese OEMs (carrier wireless silicon, optical transport) and broader China end-market exposure across segments. Capture disclosed China revenue concentration, tariff-impact quantification, export-control headlines (entity-list additions affecting customers), sanctions-driven design-outs.
- **Customer concentration disclosures** — the 10-K/10-Q top-customer share; with DC growth hyperscaler-driven, capture the disclosed % and direction (rising / stable / falling).
- **Node-transition milestones and wafer/packaging supply** — leading-edge node ramps (N5 / N3 / N2), disclosed wafer commitments to suppliers or capacity pre-commits, advanced-packaging supply (CoWoS-style packaging for high-end DSPs and custom ASICs). Materially affects FY27+ product positioning.
- **HBM / advanced-memory interconnect roadmap** — HBM interconnect, chiplet interfaces, memory-fabric silicon; emerging optionality for the FY28+ thesis. Capture roadmap commentary, named partnerships, design-win disclosures.
- **Switch silicon (Teralynx) and merchant-Ethernet positioning** — competes with Broadcom Tomahawk and Jericho; small contributor but referenced in the merchant-Ethernet AI-networking debate. Watch design-wins, ramp commentary, competitive call-outs.
- **Strategic M&A and divestitures** — historically acquisitive and an occasional divestor (Reference Anchors); any new transaction, integration milestone, divestiture proceeds, or willingness-to-consider-M&A commentary.
- **Executive and key technical-leader transitions** — CEO, CFO, business-unit leadership (DC, optical, ASIC) or board changes; technical-leader transitions in optical or ASIC programs are signal even when not headline news.
- **Q&A disclosures and refusals** — management frequently uses Q&A for softer / directional commentary the prepared remarks omit (named hyperscaler hints, ramp-pace nuances, share-narrative caveats); what they decline to confirm is itself signal.

If none surface, write "no Marvell-specific overlay items this quarter."

---

## V11. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A six-row verdict table plus a two-sentence close. No re-narration: each row carries a verdict, one line of evidence, and the section where the evidence lives.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. Optical/DSP franchise — printed and guided consistent with the FY directional segment guide (stepping up = high-quality)?; supply bottleneck easing / holding / tightening; 800G / 1.6T / 2.4T / DCI share narratives consistent with prior framing? | | | V1 |
| 2. Custom ASIC ramp — named programs ramping as expected; new program disclosed or implied; NRE vs production distinguished; **beat attributed to optical (high quality) or ASIC (episodic)?** | | | V2 |
| 3. Five-segment recovery shape — non-DC segments confirm or contradict trough-recovery framing; inventory days, lead times, bookings support the read? | | | 3d / V3 / V5 |
| 4. Gross margin trajectory — printed and guided consistent with the custom-mix headwind; any upside surprise; long-term GM target framing maintained? | | | 3b / V4 |
| 5. Capital allocation & per-share value — buyback − SBC spread positive and consistent; share count down YoY; storage decline tracked separately and explained? | | | 3g / V7 |
| 6. Broadcom cross-check setup — claims (1.6T share, custom programs, AI networking sizing) flagged for re-validation; any claim notably softer than prior quarter (pre-emptive walking-back)? | | | V8 |

**Close (two sentences):** the tonal read on the FY directional segment growth guide (V9) — the highest-magnitude single signal at Marvell — and whether any raise rests on optical or on custom ASIC. Flag any material movement in the V10 items (China exposure, customer concentration, M&A) since that is where the structural risk/reward lives outside operating execution.
