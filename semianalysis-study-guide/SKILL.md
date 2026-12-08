---
name: semianalysis-study-guide
description: Turn a long, technical SemiAnalysis PDF (deep dives on datacenters, AI accelerators, power, networking, robotics, etc.) into a layered, collapsible HTML study guide for an investor reading the piece for the first time. Use this skill whenever the user uploads or points at a SemiAnalysis PDF and asks for a study guide, a layered HTML version, a "first-pass then drill down" reading view, or any phrase about making a dense technical article easier to study. Also trigger when the user references an article they "read" or "have in the folder" from SemiAnalysis (Dylan Patel, Doug O'Laughlin, Nicolas Bontigui, etc.) and wants help studying it. Produces a single self-contained HTML file with three tiers per section (investor one-liner / plain-language explanation / verbatim original), sidebar nav, search, glossary tooltips, inline figures from the PDF, and mobile-friendly tap handling.
---

# SemiAnalysis Study Guide Builder

SemiAnalysis publishes long, figure-heavy investor research on the semi / AI infrastructure stack — datacenters, accelerators, power, networking, robotics, foundries. The pieces are excellent but dense: 30–80 pages, lots of jargon (SiC, HBM, NVLink, SST, BBU), and a structure that buries the investor takeaway under technical exposition.

The user is reading these from a *Stocks* folder, as an investor. They want to study at high level first and drill into specifics later. This skill builds a single HTML file that lets them do exactly that, without losing any of the original article.

## The reader and the lens — fixed, don't ask

Both are settled. Don't ask about reading level or angle, and don't stop for a review of the outline or the Tier-1 lines: go from reading the PDF straight through to the finished HTML in one run. The user reviews the finished guide.

**Reader: basic understanding of the topic.** Write for a smart, financially literate investor who knows the article's topic only at a basic level — they know what a GPU, a datacenter or a chip is, but not how this particular technology works, why it's changing, or what its jargon means. In practice:
- Explain the idea before its implication: *what it is → why it's changing → what that means for who gets paid*.
- Spell out every acronym and define every technical term in plain words the first time it appears in a section's prose — don't lean on the tooltip alone — and give it a glossary entry too.
- Put numbers in context against a familiar baseline (e.g. "a traditional server rack draws ~10 kW; these draw 130 kW+"), so the reader knows whether a figure is big or small.
- Use an everyday analogy where a mechanism is hard to picture (pipes for power, lanes for bandwidth) — one per idea, not decoration.
- Short sentences. If a sentence only makes sense to someone who already knows the field, rewrite it.

**Lens: investor.** Every section answers "so what for investors?":
- **Who** wins and who loses — name the companies (with tickers when listed) and their spot in the value chain.
- **How big** — TAM, dollar content or ASP per unit, share shifts, margin or pricing-power implications.
- **When** — timing of the transition, and how long the opportunity lasts.
- **What could change the call** — risks, open questions, signposts to watch.

Keep the article's views labelled as the article's: forecasts, TAMs and share calls are "SemiAnalysis estimates…", not facts. Don't add companies, numbers or conclusions the article doesn't support. If a section is pure background with no direct investment angle, say what it sets up later in the article rather than forcing a stock call.

## What you're building

A single self-contained `.html` file with three reading tiers per section:

- **Tier 1** — One italic sentence, always visible: the investor-lens takeaway. The user can skim every Tier 1 in 5-15 minutes and have a mental map of the whole article.
- **Tier 2** — Plain-language explanation for a reader with only basic knowledge of the topic, hidden behind one tap and ending with an investor-takeaway callout. Specialized terms get inline glossary tooltips. Real figures from the PDF appear here.
- **Tier 3** — The verbatim source text, hidden behind a second tap inside Tier 2. So nothing is lost — the original article is one click away from any section.

Plus: an **Investor Map** card at the top (thesis, companies and how the article positions them, key numbers, signposts), sidebar TOC, search box that highlights and auto-expands matches, expand-all / collapse-all, mobile-friendly tap targets, glossary tooltips that work on hover (desktop) and tap (mobile).

The file should open by double-click, work fully offline, and not depend on any external resources after the first render.

## Workflow

Do these steps **in order**, in one run — no questions or review checkpoints in between. If the user wants changes after seeing the guide, rewriting a section is cheap (see the end of this file).

### Step 1 — Locate and read the PDF

Find the SemiAnalysis PDF the user is referring to. It will usually be in a folder they've mounted; if you don't have access, request the folder via the appropriate file-access tool. If exactly one PDF fits the request, use it without confirming; ask only when several files fit and nothing in the request picks one.

Use `fitz` (PyMuPDF) to extract the text per page and inspect the structure. Note: SemiAnalysis PDFs sometimes come from print-to-PDF and lose figures. If `fitz`'s `get_pixmap()` renders blank for most pages, that's the symptom. Don't stop, and don't build substitute charts: build the guide from the text anyway, and in the hand-off tell the user the figures were missing and that a re-export from the website with figures included (usually 5-10x larger) will fix it. When the re-export arrives, keep `sections.py` and only re-run render → map → build.

### Step 2 — Outline + Tier-1 lines (no pause)

Read the PDF end-to-end. Build the section outline using the article's own headings. Then write a single Tier-1 line per section (and per significant sub-section): one sentence, lean, investor-framed, and readable by someone with only basic knowledge of the topic — at most one technical term, and only one that's in the glossary. Carry straight on to Step 3; don't show the outline for sign-off.

A good Tier-1 line is:
- One sentence
- Includes the investor-relevant *so-what* (a number, a winner/loser, a market-sizing claim, a timing call)
- Not "this section talks about X" — that's filler. Instead: "X means Y for who-pays-the-most-attention"

**Example Tier-1 (good):** "Sidecar TAM peaks at ~$11B in 2028 then declines as Phase 3 takes share — this is a tall but short revenue wave for whoever owns sidecar share."

**Example Tier-1 (bad):** "This section covers the sidecar market opportunity."

Before moving on, reread all the Tier-1 lines in order as one skim: together they should tell the article's investment story. Rewrite any line that doesn't pull its weight.

### Step 3 — Write Tier-2

Write the Tier-2 plain-language explanation for each section at the basic reading level set out above, in the order *what it is → why it's changing → what it means for investors*. End each section with one `<p class="callout"><strong>Investor takeaway:</strong> …</p>` covering who wins or loses, how big, when, and — where the article gives them — the risks. Mark specialized terms with `[[Term]]` syntax (or `[[Display|Term]]` if the display text differs from the glossary key) — the build script will wrap them as glossary tooltips.

Build a `GLOSSARY` dictionary alongside the sections. Lift terms the article uses and define each in 1-2 sentences of plain language for someone meeting it for the first time — what it is and why it matters, not the dictionary definition. For a power-electronics article, that's terms like SiC, GaN, BBU, MOSFET, SST. For a datacenter networking article, it's NVLink, RoCE, InfiniBand, Spine/Leaf, ECMP. Include the basics too (AC/DC, voltage, bandwidth, latency, yield) when the article leans on them.

Don't paste the article. The Tier-2 layer is a *translation*, not a summary. Move numbers and proper nouns into prose that a reader without the domain background can follow.

### Step 4 — Write the Investor Map

Write this last, once every section exists, and put it first in `SECTIONS` with `"id": "investor-map"`, `"title": "0. Investor Map"` and `"pages": []` (its original-text toggle stays empty — expected, it's a synthesis rather than a page of the article). Its Tier-1 is the article's whole investment thesis in one sentence. Its Tier-2 holds:
- **The thesis in 3-5 bullets** — the article's core claims, in plain language.
- **Companies table** (`<table class="phase-table">`): company · ticker · role in the value chain · how the article positions it (beneficiary / at risk / mixed) · section link (`<a href="#section-id">`). Only companies the article names.
- **Key numbers** — TAMs, content per unit, timing, each with the year it refers to.
- **Signposts and risks** — what to watch that would confirm or break the thesis.

### Step 5 — Build the HTML

Use `scripts/build_html.py` (bundled with this skill). It takes:
- A `sections.py` you populate with the SECTIONS list + GLOSSARY dict
- Pre-rendered page images (`pages/p01.jpg`, `p02.jpg`, ... — render with `scripts/render_pdf.py`)
- A `pages_text.json` mapping page number → verbatim text (also from `scripts/render_pdf.py`)
- A `section_pages.json` mapping section id → list of PDF page numbers (build with `scripts/map_sections.py`)

The build script handles: HTML scaffolding, sidebar nav, search, collapse/expand, glossary tooltip wrapping, image embedding (base64, so the HTML is truly self-contained), figure deduplication (each PDF page renders in at most one section), and mobile tap handling. See `references/build_pipeline.md` for the exact command sequence.

### Step 6 — Verify before declaring done

Render the file in headless Chrome (via Playwright) and check:
- Section count matches what you wrote
- Inline image count is roughly equal to the number of figure-bearing PDF pages
- Search finds expected terms and highlights them
- Tier-1 lines visible on first load with everything else collapsed
- Tapping a card expands it
- A mobile viewport (390×844, `is_mobile=True`, `has_touch=True`) also taps-to-expand

Then check the content:
- Every `[[Term]]` in `sections.py` has a GLOSSARY key — the build silently drops the tooltip when a key is missing, so list unmatched terms with a quick script and add them.
- Every number and company in the Tier-1 lines, Tier-2 text and Investor Map matches the PDF text.
- Spot-read three Tier-2 sections as a newcomer to the topic: fix any acronym or term used before it's explained.

Save the result to the user's folder with a clear filename (`<Article Title> — Study Guide.html`). Show them where it is via a `computer://` link. In the same message, give the article's thesis in a line or two, flag anything that needs them (e.g. missing figures), and mention that any section can be reworked on request.

## Common pitfalls

**Pitfall 1 — Building substitute charts instead of asking for a re-export.** If figures look missing, that's almost always a print-to-PDF artifact. Finish the text-only guide, then ask the user in the hand-off to re-save from the website rather than reconstructing charts from prose. The reconstruction always falls short of the original, and the file balloons.

**Pitfall 2 — Writing at the article's level instead of the reader's.** SemiAnalysis assumes deep domain knowledge, and it's easy to translate it at nearly the same level. If a Tier-2 paragraph needs its tooltips to make sense, it's pitched too high. The opposite drift matters too: don't let a section turn into an engineering explainer — each one still has to land on who gets paid.

**Pitfall 3 — Inline `onclick` handlers on `<header>` elements.** They work on desktop but fail intermittently on iOS Safari (the well-known divs-with-onclick quirk). Use event delegation at the document level. The bundled `build_html.py` already does this; don't deviate.

**Pitfall 4 — Forgetting that the page count in the PDF can shift between user re-exports.** If the user re-uploads the file, the page numbers in `section_pages.json` likely changed. Re-run `scripts/map_sections.py` rather than trusting the cached mapping. Page numbers can shift by ±5 pages between exports of the same article.

**Pitfall 5 — Treating glossary tooltips as decoration.** They're load-bearing for a reader with only basic knowledge of the topic. Be liberal about which terms get glossary entries — anyone reading a SemiAnalysis piece for the first time will hit terms they don't fully know. Err on side of more entries.

## Working with the bundled scripts

The `scripts/` directory contains everything you need to avoid reinventing the wheel:

- **`scripts/render_pdf.py`** — Takes a PDF path, writes `pages/p01.jpg` through `pages/pNN.jpg` at moderate quality plus `pages_text.json`. Tunable DPI and JPEG quality.
- **`scripts/map_sections.py`** — Takes the PDF text and a list of section markers, finds which page each section starts on, and emits `section_pages.json`. Critical when the PDF is re-exported and page numbers shift.
- **`scripts/build_html.py`** — The main assembler. Takes `sections.py`, `pages_text.json`, `section_pages.json`, and the rendered page images and produces the final HTML.

`assets/template.css` and `assets/template.js` hold the styling and behavior. `build_html.py` embeds them inline so the output HTML is truly single-file.

`references/section_structure.md` shows the exact structure of `sections.py` with an example. Read this before writing `sections.py`.

`references/build_pipeline.md` shows the exact command sequence end-to-end.

Where the references mention framing questions, a user-chosen reading level or angle, or waiting for Tier-1 sign-off (build_pipeline.md step 4, the tier1 notes in section_structure.md), they're out of date: skip the questions and the sign-off, and use the basic reading level and investor lens set out above.

## When to skip parts of this workflow

If the article is short (under 15 pages), don't ask — build a lighter guide: fewer top-level sections, no sub-sections, same reader and lens.

If the user has already run this skill on a SemiAnalysis article and now wants you to *update* one section (e.g., "rewrite Phase 4 with more focus on Eaton"), don't rebuild from scratch — edit the relevant entry in their existing `sections.py` and re-run `build_html.py`. The full re-render of pages and re-mapping of sections takes ~5 minutes and isn't needed for content tweaks.