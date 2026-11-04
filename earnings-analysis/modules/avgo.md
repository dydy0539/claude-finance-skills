# Broadcom (AVGO) — Company-Specific Module

Read this module when analyzing Broadcom earnings. It extends the core earnings-analysis skill with the AI vs non-AI semiconductor decomposition, the networking-vs-custom-XPU split inside AI revenue, the custom-AI customer & gigawatt commitment tracker, the multi-year AI guidance ladder, the VMware/Infrastructure Software franchise, the XPU financing platform watch, supply chain & capacity reads, and a deliberate Marvell (MRVL) cross-check.

---

## Section Ownership Map — read first

The single-home rule (core SKILL.md, Step 5) applies: each fact, table, and interpretive point is written **once**, in its owning section; every other section refers to it by ID ("per B4") instead of restating it. For AVGO the ownership is:

| Topic | Owner | Everyone else |
|---|---|---|
| AI / non-AI / software decomposition; **mix-math vs margin-erosion** read; non-AI cycle and wireless seasonality | **B1** — renders in the **core 3d slot** in place of the core stub; segment margin rows go into core 3b | reference only |
| Networking vs XPU split inside AI; networking % band; product-cycle markers; XPU content trajectory | **B2** | — |
| Customer / GW commitment tracker; bookings, backlog, visibility horizon, $/GW; concentration; dropped disclosures | **B3** | — |
| FY AI guidance ladder; implied-quarter math; language gradient; **AI-revenue perimeter consistency** | **B4** | — |
| Software / VMware: ARR vs revenue, conversion end-game, VCF cadence, margin ceiling, licensing friction | **B5** (software revenue row lives in 3d; ARR / segment-margin rows added to 3d / 3b) | — |
| XPU financing platform; chip-only frame; balance-sheet exposure; use-of-cash linkage | **B6** | — |
| Supply security, wafer/HBM/packaging, customer-side constraints; inventory-build and DSO reads | **B7** (core 3f keeps the inventory, AR and purchase-commitment lines; B7 owns the reads) | — |
| MRVL cross-check | **B8** | — |
| Guidance annotations, forward IOMA band, beat-and-raise quality | **core 3e**, annotated per B9 (no separate module table) | — |
| Catch-all items | **core 3j**, with B10's AVGO-specific prompts folded into the same list | — |
| Bottom line | **B11 replaces core Step 4** — one bottom line, written in Step 4's slot | — |
| Reference anchors (last-print numbers) | the **Reference Anchors** block below | never re-quoted inside sections |

---

## Reference Anchors — last updated Q2 FY26 (reported June 2026) — re-verify every print

Keep every hard-coded number here and nowhere else; update this block when a new print is analyzed. Sections describe *what to look for*, not last quarter's values.

- **Mix & margins:** AI = 49% of total revenue. Consolidated GM −230 bps YoY while semiconductor OM 62% (+460 bps) and software OM +310 bps. Semiconductor GM ~70% zone; software GM ~93%, OM high-70s%. Non-GAAP OM guided ~67% zone; adj. EBITDA printed 69% vs 68% guided. Trailing IOMA ~70%+.
- **AI line:** $10.8B shipped in the quarter; AI bookings >$30B; networking ~40% of AI revenue (management: a high-water mark — "stars aligned"; ~30% steady-state expected as XPU scales) ⇒ networking ≈ $4.3B. Q2 FY26 stock −11% AH: buy-side math wanted $60B+ FY26 where the guide implied ~$21B in Q4.
- **AI ladder:** FY25 actual ~$20B; FY26 ~$56B (+~180%; 2H ≈ 2× 1H); FY27 ">$100B" reiterated ("if anything… on track, if not stronger"); FY28 qualitative ("substantial growth from '27," "a lot more gigawatts").
- **Customer commitments (6 core customers):** Google — long-term agreement (Apr 2026 8-K), multiple TPU generations + AI networking, "very substantial" $, management concedes Google will have "some diversity of sources". Meta — multi-generation MTIA (Apr 2026), ~3 GW through end-2028, initial 1 GW order, deliveries from 2H 2027. Anthropic — >1 GW TPU-based compute in 2026; Apr 2026 agreement adds ~5 GW next-gen TPU compute from 2027. OpenAI — 10 GW by 2029 (2025 agreement); silicon delivered, production late 2026; contractual 1.3 GW in 2027. Two unnamed — shipments late 2026, accelerating 2027; POs $6B to date.
- **Aggregate demand:** backlog last hard number $73B / 18 months (Dec 2025) — not refreshed since; visibility horizon "runs to 2028" (was 2027 one quarter earlier); GW plan 10 GW in 2027 (back-half loaded), ">20 GW through 2028" via the platform; ~$15–20B revenue per GW historically cited.
- **Software:** ARR +17% YoY; reported software revenue +9% with a +31% Q3 guide (renewal-cohort lumpiness); VMware conversion substantially complete ~late 2026; software OM rising ~300 bps/yr post-integration; VCF 9.1 (GPU/CPU heterogeneous compute, AI inferencing).
- **XPU financing platform:** Apollo, Blackstone and other investors; >20 GW of compute through 2028; first tranche ~$35B (Apollo); no Broadcom commitment disclosed. Cash $19.6B (+$5.5B QoQ).
- **Supply chain:** inventory 86 days (vs 68 in Q1 — deliberate pre-ramp build); supply "secured for '26/'27, working '28/'29"; upside elasticity answer: "customers have been coming to us incrementally… by and large, yes"; DSO 44 days vs 34 a year earlier. Non-AI bookings ">$6B", "path towards full cyclical recovery".
- **Other:** non-GAAP tax ~16% FY26 (stepped up on global minimum tax); ~$65B gross debt from the VMware era, leverage <1× EBITDA; FY26 shifted away from withholding-tax share repurchases (~$1.8B/quarter in FY25); CFO handoff Kirsten Spears → Amy Tiner (June 2026); Hock Tan committed through ~2026+, bench Charlie Kawwas and Ram Velaga. Product markers: Tomahawk 102.4T shipping, 200T next.

---

## Broadcom Context

Broadcom is a fabless semiconductor and infrastructure software company reporting **two segments**: **Semiconductor Solutions** (~2/3 of revenue and rising) and **Infrastructure Software** (~1/3). The market does not trade AVGO on the two reported segments — it trades on a finer decomposition management discloses only in prepared remarks and Q&A: **AI semiconductor revenue** (custom accelerators a.k.a. XPUs + AI networking) vs **non-AI semiconductors** vs **software** (VMware, mainframe, security).

**Five thesis pillars** (each owned by one section): (1) custom XPU franchise — multi-year, multi-generation programs for a small set of hyperscaler / frontier-lab customers with gigawatt-denominated commitments (B3); (2) AI networking leadership — merchant Ethernet, PCIe, NICs, optics and CPO attaching to both XPU and GPU clusters (B2); (3) operating leverage at scale — opex grows single-digits while revenue compounds, producing IOMA at or above 70% and stable ~67% non-GAAP OM despite GM mix dilution (B1 / core 3c / B9); (4) VMware monetization — perpetual-to-subscription conversion driving durable software ARR growth at very high margins (B5); (5) capital return + balance-sheet repositioning — dividend raised annually, episodic buybacks, VMware-era debt deleveraged, balance sheet increasingly framed as a strategic asset for customer-financing structures (core 3g / B6).

**The recurring analytical trap** — mistaking **mix math for margin erosion** — is handled in **B1**, not here.

---

## Broadcom Reporting Structure — Definitions

Definitions only. Interpretive reads live in the owning section.

| Term | Definition (Broadcom) | Owner |
|---|---|---|
| **Fiscal calendar** | 52/53-week FY ending the Sunday closest to early November (FY26 ≈ calendar 2026, ends Nov 1, 2026). Quarters end early Feb / May / Aug / Nov; reports ~5 weeks later (Mar / Jun / Sep / Dec). AVGO's fiscal quarter is ~1 month ahead of the calendar quarter — translate explicitly vs NVDA (FY ends Jan), MRVL (FY ends Jan/Feb) and calendar-year peers. | B8 |
| **Reported segments (only two)** | Semiconductor Solutions; Infrastructure Software. Segment revenue is in the press release; segment gross/operating margins are given verbally on the call. Everything finer-grained (AI vs non-AI, networking vs XPU, software composition) comes from prepared remarks and Q&A — the transcript is the primary source for B1–B2. | B1 |
| **AI semiconductor revenue** | Custom AI accelerators (XPUs) + AI networking. Disclosed as a dollar figure with YoY growth each quarter, plus a next-quarter dollar guide. Not a formal segment — the definition is management's. | B1 (line) / B4 (perimeter consistency) |
| **XPU (custom accelerator / ASIC)** | Customer-designed accelerators Broadcom co-develops and supplies under multi-year, multi-generation programs; increasingly multi-die packages with HBM and embedded CPU cores. Structurally lower GM than networking or software but very large dollars. | B2 / B3 |
| **AI networking** | Ethernet switches (Tomahawk scale-out; Jericho fabric for scale-across), PCIe switches, NICs, retimers, optical DSPs (800G/1.6T), CW/EML lasers, co-packaged optics (CPO), SerDes/co-packaged copper for scale-up. Attaches to both Broadcom-XPU clusters and third-party GPU clusters; gross-margin-rich. | B2 |
| **Non-AI semiconductors** | Broadband, server storage connectivity, enterprise networking, wireless (Apple RF/mixed-signal content), industrial. Deeply cyclical; wireless is seasonal. | B1 |
| **Infrastructure Software / ARR** | VMware (VCF private-cloud stack) + mainframe (CA) + security (Symantec/Carbon Black). ARR growth disclosed qualitatively most quarters. | B5 |

---

## B1. AI vs Non-AI Semiconductor Decomposition (renders in the core 3d slot)

The core decomposition — the company's actual P&L shape even though only the two formal segments are in the press release. This table is richer than the core 3d stub, so it **renders in the 3d slot in place of it**; no second segment table.

| Line | This Q $ | YoY Δ% | QoQ Δ% | % of total revenue | Next-Q guide |
|---|---|---|---|---|---|
| Semiconductor Solutions (reported) | | | | | |
| — AI semiconductor revenue | | | | | |
| — Non-AI semiconductor revenue (derived: segment − AI) | | | | | |
| Infrastructure Software (reported) | | | | | |
| Total revenue | | | | 100% | |

**Margin rows for core 3b** (from call commentary — add these rows to the core profitability table rather than rendering a second margin table): semiconductor GM; semiconductor OM; software GM; software OM; consolidated non-GAAP GM / OM — each with This Q | Prior-Year Q | YoY Δ bps.

**Reads (this section owns the mix-math read and the non-AI cycle):**
- **AI as % of total revenue is the single trajectory metric.** Each ~5-point step-up mechanically drags consolidated GM ~50–100 bps; compute the mix effect before attributing any GM decline to pricing or competition.
- **Consolidated GM down + segment margins stable/up = mix, not erosion.** That pattern is the expected shape of an AI-led quarter; management explicitly instructs investors to model semiconductor and software margins separately — follow that instruction. The actual red flag would be *semiconductor segment* GM declining with mix held constant — listen for it explicitly.
- **Non-AI semis: track the cycle, not the headline.** Single-digit growth on this line is normal mid-recovery; bookings commentary leads revenue by 2–3 quarters. Wireless is effectively the Apple relationship and peaks in fiscal Q1 with iPhone builds (Q2/Q3 trough) — never read a sequential wireless decline as share loss without checking season.
- **Operating margin stability is the leverage proof.** Stable OM on rapidly mixing-down GM means opex absorbs the entire mix headwind — the IOMA band and escalation threshold are in B9.

---

## B2. Inside AI: Networking vs Custom XPU/ASIC

Management does not give a clean dollar split every quarter — typically networking is disclosed as a **% of AI revenue**, with XPU as the residual. Capture whatever form is given and derive dollars.

| Line | This Q $ (derived if needed) | % of AI revenue | YoY / QoQ direction | Driver cited |
|---|---|---|---|---|
| AI networking | | | | |
| Custom XPU / accelerators (residual) | | | | |
| Total AI semiconductor revenue | | 100% | | |

**Reads (this section owns the networking band and the product-cycle markers):**
- **Benchmark the split** against management's stated steady-state expectation (in Reference Anchors) and re-anchor each quarter. Mix within AI drives AI-line margin: XPU is structurally lower-GM, networking is rich. A networking-heavy quarter (≥35–40%) flatters semiconductor GM; an XPU-heavy ramp quarter compresses it — pair the split with the segment margin rows (B1 / 3b) before drawing margin conclusions.
- **Networking % falling is not weakness** if XPU dollars are ramping — the denominator is exploding. Compute YoY networking *dollars* before characterizing the franchise.
- **Networking sells into two demand pools:** Broadcom-XPU clusters (attach rises with every XPU shipped) and third-party GPU clusters (Ethernet vs InfiniBand/NVLink). Q&A commentary on "networking to non-XPU footprints" is the share-gain signal against NVIDIA's networking stack (adjudicated against MRVL in B8).
- **Product-cycle markers to log each quarter:** Tomahawk generation cadence, Jericho fabric wins (scale-across), CPO/optics adoption ("de facto standard" claims), SerDes/co-packaged copper for scale-up, PCIe switch generation. Track *which* marker management leads with — a shift in emphasis telegraphs where the next content dollar lives.
- **XPU content trajectory:** ASP per XPU rises generation-over-generation (multi-die, more HBM, embedded CPU cores). Management frames content-per-gigawatt as stable-to-rising while gigawatts grow — if either half of that framing changes, the long-run model changes (feeds the B3 $/GW math).

---

## B3. Custom AI Customer & Gigawatt Commitment Tracker

Broadcom discloses its custom-AI franchise customer-by-customer in gigawatts, agreements, and purchase orders. Maintain this table across quarters — *changes* (new customers, GW revisions, timing slips) are the highest-value signal on the stock. Prior commitments are in Reference Anchors; fill only what changed.

| Customer | This quarter: status / changes vs prior disclosure / timing |
|---|---|
| **Google** (TPU) | |
| **Meta** (MTIA) | |
| **Anthropic** | |
| **OpenAI** | |
| **Unnamed customers** | |
| **New / prospects** — log any count change in "core customers" and any prospect → customer conversion | |

**Aggregate demand metrics to capture every quarter:**

| Metric | This Q | Prior disclosure | Read |
|---|---|---|---|
| AI bookings in the quarter (vs $ shipped) | | | |
| AI backlog ($ / months) — flag if not refreshed | | | |
| Visibility horizon (year) | | | |
| GW shipment plan by year | | | |
| Revenue-per-GW framing | | | |

**Reads (this section owns bookings/backlog/visibility and customer concentration):**
- **GW × $/GW is the long-run model.** Cross-multiply the gigawatt plan against the $/GW framing and sanity-check against the FY AI guides in B4. If the implied number diverges materially from the guide, one of the two framings has moved — find which; it's usually the story of the quarter.
- **Customer concentration cuts both ways.** A handful of customers means any single program slip, generation skip, or insourcing decision is material. Google share-diversity admissions, Meta order cadence, and OpenAI build delays are each thesis-moving — capture verbatim framing changes.
- **Bookings >> shipments = lead-time ordering, not necessarily incremental demand.** Customers order years ahead to lock supply (wafers, HBM, power). A monster bookings quarter extends visibility; it does not by itself raise near-term revenue.
- **A previously-cited number disappearing is signal** (e.g., the backlog not being refreshed despite Q&A prompting). Log what management declined to update.

---

## B4. AI Guidance Ladder — Multi-Year Guide Evolution

Broadcom gives no formal FY consolidated guidance, but management maintains a rolling ladder of fiscal-year AI semiconductor revenue framings. Track the ladder quarter-by-quarter — raises, reiterations, and language softening on these lines move the stock more than the quarterly print. Prior rungs are in Reference Anchors.

| Fiscal year | Prior framing (per Reference Anchors) | This quarter's framing (exact words) | Δ vs prior quarter (raised / reiterated / softened) |
|---|---|---|---|
| FY25 (actual) | | — | — |
| FY26 | | | |
| FY27 | | | |
| FY28 | | | |

**Reads (this section owns the implied-quarter math and perimeter consistency):**
- **Implied next-quarter / next-half math.** Decompose every FY guide into its implied unguided quarter (FY guide − actuals to date − next-Q guide). The *implied* quarter is where expectation gaps hide — the Q2 FY26 sell-off (Reference Anchors) is the template.
- **Reiteration ≠ neutral.** When the stock has re-rated on a number, a bare reiteration can disappoint positioning even though nothing deteriorated. Note where buy-side whisper sits relative to the ladder (Q&A framing usually reveals it).
- **Language gradient matters:** "in excess of" → "approximately" → "towards" is a softening sequence; "at least" / "or better" is a hardening one. Quote the exact phrase and diff against the prior quarter's phrase.
- **Perimeter consistency:** confirm the ladder still refers to the same AI-revenue definition (B1). Watch for perimeter changes whenever growth rates look discontinuous — a definition change mid-ladder invalidates the comparison and every trend table silently; flag loudly.

---

## B5. Infrastructure Software / VMware

Software revenue renders in the 3d table (B1); add **ARR growth** as a row there and the software GM/OM rows to 3b (per B1). B5 adds a bookings / renewal-commentary line and the reads — no second table.

**Reads (this section owns the software franchise):**
- **ARR is the trend; quarterly revenue is the noise.** Renewal-cohort timing makes reported software growth lumpy; quarterly acceleration driven by a fat renewal cohort is not the same as ARR inflection — separate the two explicitly.
- **Perpetual→subscription conversion end-game.** As the VMware conversion laps, software growth reverts toward ARR growth plus pricing. Watch for management framing of "post-conversion" growth — that number sets the segment's terminal model.
- **VCF release cadence and AI adjacency.** VCF point releases (GPU/CPU heterogeneous compute, AI inferencing on private cloud) are the qualitative driver to log. Management argues agentic AI does not threaten hypervisor-level software and that AI server demand *accelerates* VMware ("high volume of core count… driving accelerated growth") — test this claim each quarter against the ARR number.
- **Margin ceiling check.** Software OM has been rising post-integration; flag when it plateaus — that marks the end of the VMware-synergy harvest as an EPS driver.
- **Licensing friction** — customer lawsuits, EU/regulatory complaints about subscription bundling and price increases, large-account walk-aways surface here as renewal-rate / ARR commentary; capture any churn or "ELA walk-away" disclosure. Material to the terminal-growth assumption.

---

## B6. XPU Financing Platform & Customer-Financing Watch

Structural item since Q2 FY26: the **AI XPU platform** with Apollo, Blackstone and other investors — a financing vehicle that lets frontier-lab customers access Broadcom-silicon compute without hyperscaler balance sheets (terms in Reference Anchors).

| Item | This quarter's disclosure |
|---|---|
| Tranches launched / closed ($ size, lead investor) | |
| Broadcom's own commitment (equity, guarantees, buyback obligations) | |
| Revenue attributable to platform-funded deployments (directly or via customer POs) | |
| GW deployed through the platform vs the multi-year target | |

**Reads (this section owns the chip-only frame and the balance-sheet-exposure question):**
- **This is vendor-adjacent financing of demand.** Bulls: it unlocks a customer class that couldn't otherwise fund gigawatt-scale buildouts, converting TAM into bookings. Bears: chips funded by vehicles the chipmaker helps organize is demand circularity — the AI-cycle version of 1990s telecom vendor financing. What decides it is **whether Broadcom carries balance-sheet exposure** (equity in the vehicle, residual-value guarantees, take-back obligations) and whether platform-funded bookings are firm or conditional.
- **Watch the 10-Q, not just the call** — commitments, guarantees, VIE consolidation language, and related-party disclosures are where the actual structure will surface.
- **Management's stated frame:** Broadcom stays chip-only ("We own chips" — it has repeatedly disclaimed rack/system ambitions); partners "with the strongest balance sheets" fund deployment. Any drift (direct stakes, revenue recognized on shipment to an unconsolidated affiliate) is a material accounting-quality flag — route to core 3j and B11.
- **Cross-check against cash (core 3g):** a rising cash pile alongside platform launches suggests powder for tranches; capture any explicit use-of-cash linkage (platform tranches vs M&A vs buybacks).

---

## B7. Supply Chain & Capacity

Inventory $/days, AR/DSO and purchase commitments render in core 3f; B7 owns the reads and adds the qualitative supply lines.

| Metric / topic | This Q | Prior Q | Read |
|---|---|---|---|
| Supply-security horizon (years covered / being worked) | | | |
| Wafer / HBM / advanced-packaging commentary; foundry diversity (TSMC-anchored) | | | |
| Customer-side constraints (power, shells, datacenter interconnect) cited as gating | | | |
| Upside-elasticity answer (can Broadcom get incremental wafers/HBM when customers ask?) | | | |

**Reads (this section owns the inventory-build and DSO reads on 3f):**
- **Inventory build at AVGO is usually deliberate** — pre-positioning for guided AI ramps, and management says so when true. The check: does the build ratio (inventory growth vs next-2-quarter guided revenue growth) stay proportional? A build *without* a corresponding forward ramp is the warning shape.
- **Upside elasticity** underwrites the ladder in B4 — track whether management's confidence that incremental wafers/HBM are obtainable persists.
- **Power/shell as the real bottleneck:** management frames customer-side power and datacenter readiness, not silicon, as the gating factor — which is why bookings run years ahead (B3). If the gating factor shifts back to silicon (wafer/HBM allocation), near-term upside narrows; capture which constraint management names.
- **AR companion read:** hyperscaler concentration + back-loaded shipments stretch receivables. Persistent DSO creep beyond ramp mechanics is a collection-terms flag on the 3f AR line.

---

## B8. Marvell (MRVL) Cross-Check

Reciprocal of the MRVL module's V8. Marvell typically reports **about one week before Broadcom** (both ~5 weeks after their offset fiscal quarter-ends). When analyzing AVGO's print, pull up the MRVL claims flagged the prior week and adjudicate them; when MRVL hasn't reported yet, flag AVGO claims for forward validation.

| Contested territory | AVGO's typical claim | What in AVGO's print adjudicates the MRVL claim |
|---|---|---|
| **Optical DSP / 1.6T** | "De facto standard" in 1.6T DSPs, CW/EML lasers, CPO; networking leadership framing | MRVL claims majority 1.6T DSP share. If AVGO names 1.6T DSP design wins at hyperscalers or sizes optical revenue aggressively, the two claims can't both hold — flag the conflict and the residual math |
| **Custom ASIC program ownership** | Named/implied custom-AI customers (B3) | MRVL implies Trainium-class / Maia-class ownership. Watch whether AVGO's unnamed-customer descriptions or GW totals encroach on programs MRVL has claimed — overlapping claims on the same hyperscaler generation are a red flag for one side's narrative |
| **AI networking growth rate** | Networking a rich share of a rapidly growing AI line (B2); Ethernet displacing proprietary fabrics | Combined AVGO + MRVL AI-networking growth implies the industry rate; if both claim share gains while the implied industry rate exceeds plausible cluster buildout, someone's framing is inflated |
| **Coherent / DCI / scale-across** | Jericho fabric "enabling the world's largest deployments" across data centers | MRVL's 2.4T coherent-lite franchise claims less AVGO overlap; any AVGO product announcement in coherent-lite/scale-across compresses MRVL's claimed white space — note it in both companies' files |

**Output instruction:** in the AVGO writeup, include a short "MRVL cross-check" note — either adjudicating the prior week's MRVL claims or listing AVGO claims awaiting MRVL's next print. Keep a running score of whose share narratives have survived contact with the other's disclosures.

---

## B9. Guidance Annotations for Core 3e (no separate table)

Broadcom's standard guide metrics are **all point estimates — no ranges** (fill Midpoint only). Populate the core 3e next-quarter table with these rows; do not build a second guidance table in the module output.

| Row in 3e | Broadcom's form | Derivation / note |
|---|---|---|
| Total revenue | Absolute $, "approximately" | Headline; typically beaten by ~1–3% |
| Non-GAAP operating margin | % of projected revenue (disclosure added FY26) | × revenue = guided $ OI — enables forward IOMA directly |
| Adjusted EBITDA | % of projected revenue (long-standing) | Compare guided % vs printed % |
| Segment revenue | Semis $ and software $, with YoY % — given on the call, not in the press release | Feeds the B1 next-Q column |
| AI semiconductor revenue | Absolute $ with YoY % | The number the stock trades on; feeds B4 ladder math |
| Gross margin direction | Verbal, directional with mix attribution | Always mix-framed — apply the B1 read before flagging |
| Non-GAAP tax rate (FY) | % point estimate | |
| Non-GAAP diluted shares | Absolute, "excluding potential buybacks" | Feeds the core 3g forward share-count block |

**Not guided:** EPS, FCF, capex (immaterial — ~1% of revenue), FY consolidated revenue. Derive next-Q EPS from the OI guide (OI − non-GAAP interest + other income, taxed at the guided rate, over guided shares) and label it derived.

**Forward IOMA (3e) for AVGO (this section owns the IOMA band):** forward IOMA = (guided rev × guided OM − prior-year Q non-GAAP OI) ÷ (guided rev − prior-year rev). AVGO's healthy zone is **65–75%** trailing and forward; the EBITDA variant runs ~1 point higher. Forward IOMA modestly below trailing is the *expected* shape during XPU mix-shift quarters (GM dilution absorbed by opex discipline). Forward IOMA below ~60%, or a falling OM guide, is the actual signal worth escalating. Dividend is set once per year at the Q1 print (December) — at Q1, also run the dividend-raise math (raise %, FCF payout) in 3e/3g.

**Beat-and-raise quality (3e qualitative read) for AVGO:** revenue beats of 1–3% with the EBITDA % a point above guide are the normal cadence — the floor, not the win. What moves the stock is the **AI guide for next quarter** vs whisper and the **B4 ladder** (raise/reiterate/soften). A clean consolidated beat with an in-line AI guide reads as a miss in a hot tape; an in-line quarter with an AI ladder raise reads as a win.

---

## B10. AVGO-Specific Prompts for the Core 3j Sweep

Fold these into the single 3j list — no separate module catch-all section. Everything else that used to sit here has an owner (AI customer concentration → B3; VMware licensing friction → B5; AI-revenue perimeter changes → B4; XPU-platform accounting → B6; cash accumulation and its purpose → B6 / core 3g).

- **Apple wireless dynamics** — wireless is effectively the Apple relationship (multi-year RF/components agreements); top-customer concentration is high and rising (10-K discloses top-5 share). Scan for renewal terms, content-per-device changes, or Apple insourcing headlines (RF, WiFi/BT combos). An Apple design-out would be a multi-billion non-AI hit that AI growth would mask in headlines.
- **China / export controls** — China-linked revenue, AI diffusion/export rules touching XPU shipments to non-US customers, entity-list changes affecting OEM customers, tariff commentary on the non-AI businesses. Quantify any exposure.
- **M&A appetite** — serial acquirer (CA, Symantec, VMware); leverage back below 1× EBITDA and cash building historically precede deals. Capture any "evaluating candidates" language, banker speculation addressed on the call, or denials. A large software acquisition would reset the whole margin/deleveraging model.
- **Executive transitions** — the CFO handoff and the standing Hock Tan succession overhang (bench in Reference Anchors). Any succession-plan disclosure is high-signal.
- **Debt / refinancing** — VMware-era gross debt; refinancing trades (rate/maturity), commercial paper usage.
- **Equity-settlement mechanics** — the FY26 shift away from withholding-tax share repurchases affects financing-section optics and the buyback-vs-dilution read in core 3g.
- **Q&A disclosures and refusals** — Hock Tan gives his most market-moving framings in Q&A (TAM per gigawatt, customer counts, visibility horizons), and his refusals are equally informative ("not trying to guide you every quarter"). Log both.

If none surface, write "no AVGO-specific overlay items this quarter."

---

## B11. Bottom Line (replaces core Step 4 — written once, in Step 4's slot)

A five-row verdict table plus a two-sentence close. No re-narration: each row carries a verdict, one line of evidence, and the section where the evidence lives.

| Pillar | Verdict | Evidence (one line) | Ref |
|---|---|---|---|
| 1. AI decomposition — AI beat its guide?; XPU-led or networking-led; networking share within band; consolidated GM decline fully explained by mix with segment margins stable-to-up? | | | B1 / B2 |
| 2. Customer & GW commitments — new customers, GW revisions, timing slips; bookings/backlog/visibility extended or stalled; previously-cited numbers refreshed or dropped? | | | B3 |
| 3. AI ladder — raised / reiterated / softened, in exact words; implied unguided quarter vs buy-side math (the highest-magnitude single signal at AVGO) | | | B4 |
| 4. Software — ARR vs reported-revenue divergence explained; post-conversion growth framing intact; margin harvest continuing? | | | B5 |
| 5. Leverage & capital — IOMA in the 65–75% band trailing and forward; capital allocation consistent (dividend-led return, episodic buybacks, cash purpose explained); any new Broadcom-side exposure in the XPU platform? | | | 3c / 3e / 3g / B6 |

**Close (two sentences):** the MRVL cross-check verdict (B8), and whether the stock reaction was a fundamentals event or a positioning event — at AVGO's expectations altitude, the gap between "extraordinary" and "expected" is itself the trade. Flag any AI-definition perimeter change and any single-customer narrative shift (especially Google share or Apple wireless) if one occurred.
