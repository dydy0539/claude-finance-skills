---
name: semianalysis-study-guide
description: Turn a long, technical SemiAnalysis PDF (deep dives on datacenters, AI accelerators, power, networking, robotics, etc.) into a layered, collapsible HTML study guide for an investor reading the piece for the first time. Use this skill whenever the user uploads or points at a SemiAnalysis PDF and asks for a study guide, a layered HTML version, a "first-pass then drill down" reading view, or any phrase about making a dense technical article easier to study. Also trigger when the user references an article they "read" or "have in the folder" from SemiAnalysis (Dylan Patel, Doug O'Laughlin, Nicolas Bontigui, etc.) and wants help studying it. Produces a single self-contained HTML file with three tiers per section (investor one-liner / plain-language explanation / verbatim original), sidebar nav, search, glossary tooltips, inline figures from the PDF, and mobile-friendly tap handling.
---

# SemiAnalysis Study Guide Builder

SemiAnalysis publishes long, figure-heavy investor research on the semi / AI infrastructure stack — datacenters, accelerators, power, networking, robotics, foundries. The pieces are excellent but dense: 30–80 pages, lots of jargon (SiC, HBM, NVLink, SST, BBU), and a structure that buries the investor takeaway under technical exposition.

The user is reading these from a *Stocks* folder. They want to study at high level first and drill into specifics later. This skill builds a single HTML file that lets them do exactly that, without losing any of the original article.

## What you're building

A single self-contained `.html` file with three reading tiers per section:

- **Tier 1** — One italic sentence, always visible: the investor-lens takeaway. The user can skim every Tier 1 in 5-15 minutes and have a mental map of the whole article.
- **Tier 2** — A paragraph or two of plain-language explanation, hidden behind one tap. Specialized terms get inline glossary tooltips. Real figures from the PDF appear here.
- **Tier 3** — The verbatim source text, hidden behind a second tap inside Tier 2. So nothing is lost — the original article is one click away from any section.

Plus: sidebar TOC, search box that highlights and auto-expands matches, expand-all / collapse-all, mobile-friendly tap targets, glossary tooltips that work on hover (desktop) and tap (mobile).

The file should open by double-click, work fully offline, and not depend on any external resources after the first render.

## Workflow

Do these steps **in order**. The order matters — early steps are cheap to redirect, late steps are not.

### Step 1 — Locate and read the PDF

Find the SemiAnalysis PDF the user is referring to. It will usually be in a folder they've mounted; if you don't have access, request the folder via the appropriate file-access tool. Confirm the file path with the user before reading 80 pages.

Use `fitz` (PyMuPDF) to extract the text per page and inspect the structure. Note: SemiAnalysis PDFs sometimes come from print-to-PDF and lose figures. If `fitz`'s `get_pixmap()` renders blank for most pages, that's the symptom — ask the user to re-export the article from the website with figures included rather than wasting time on substitute charts. The fresh export will be much larger (often 5-10x) and `fitz` will render figures fine.

### Step 2 — Ask two framing questions

Use the AskUserQuestion tool. Don't skip this step — the answers shape every Tier-1 line you'll write next, and redoing 40+ summaries because the angle was wrong is expensive.

1. **Reading level** for the Tier-2 plain-language layer. Options: "assume nothing" (define every technical term), "basic literacy in this domain" (explain specialized terms inline), "comfortable with engineering basics" (only explain genuinely specialized terms).
2. **Angle** the Tier-1 lines should lean into. Default options: "investor lens" (winners/losers, TAM, supply chain, who's exposed to what), "engineering / why this is hard", "balanced overview", "industry dynamics" (OEMs, suppliers, geography, timing). For a Stocks-folder user, default-suggest investor lens.

### Step 3 — Outline + Tier-1 lines, then PAUSE

Read the PDF end-to-end. Build the section outline using the article's own headings. Then write a single Tier-1 line per section (and per significant sub-section). One sentence, lean, investor-framed (or whatever angle the user picked).

**Then stop and show the user the full outline + Tier-1 lines for review before writing anything else.** This is the load-bearing checkpoint of the whole workflow. It's cheap to redirect the framing here; it's expensive after you've written 30 paragraphs of Tier-2.

A good Tier-1 line is:
- One sentence
- Includes the investor-relevant *so-what* (a number, a winner/loser, a market-sizing claim, a timing call)
- Not "this section talks about X" — that's filler. Instead: "X means Y for who-pays-the-most-attention"

**Example Tier-1 (good):** "Sidecar TAM peaks at ~$11B in 2028 then declines as Phase 3 takes share — this is a tall but short revenue wave for whoever owns sidecar share."

**Example Tier-1 (bad):** "This section covers the sidecar market opportunity."

### Step 4 — Write Tier-2 after sign-off

Once the user signs off on Tier-1, write the Tier-2 plain-language paragraphs. Match the reading level they chose. Mark specialized terms with `[[Term]]` syntax (or `[[Display|Term]]` if the display text differs from the glossary key) — the build script will wrap them as glossary tooltips.

Build a `GLOSSARY` dictionary alongside the sections. Lift terms the article uses repeatedly and define them in 1-2 sentences using accessible language — not the dictionary definition. For a power-electronics article, that's terms like SiC, GaN, BBU, MOSFET, SST. For a datacenter networking article, it's NVLink, RoCE, InfiniBand, Spine/Leaf, ECMP.

Don't paste the article. The Tier-2 layer is a *translation*, not a summary. Move numbers and proper nouns into prose that a reader without the domain background can follow.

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

Save the result to the user's folder with a clear filename (`<Article Title> — Study Guide.html`). Show them where it is via a `computer://` link.

## Common pitfalls

**Pitfall 1 — Building substitute charts instead of asking for a re-export.** If figures look missing, that's almost always a print-to-PDF artifact. Ask the user to re-save from the website rather than reconstructing charts from prose. The reconstruction always falls short of the original, and the file balloons.

**Pitfall 2 — Skipping the Tier-1 sign-off step.** Tempting because you have all the data and want to ship. Don't. You'll write 40 paragraphs at the wrong reading level or wrong angle and have to redo them. The 5 minutes of waiting for sign-off saves an hour.

**Pitfall 3 — Inline `onclick` handlers on `<header>` elements.** They work on desktop but fail intermittently on iOS Safari (the well-known divs-with-onclick quirk). Use event delegation at the document level. The bundled `build_html.py` already does this; don't deviate.

**Pitfall 4 — Forgetting that the page count in the PDF can shift between user re-exports.** If the user re-uploads the file, the page numbers in `section_pages.json` likely changed. Re-run `scripts/map_sections.py` rather than trusting the cached mapping. Page numbers can shift by ±5 pages between exports of the same article.

**Pitfall 5 — Treating glossary tooltips as decoration.** They're load-bearing for the "basic literacy" reading level. Be liberal about which terms get glossary entries — anyone reading a SemiAnalysis piece for the first time will hit terms they don't fully know. Err on side of more entries.

## Working with the bundled scripts

The `scripts/` directory contains everything you need to avoid reinventing the wheel:

- **`scripts/render_pdf.py`** — Takes a PDF path, writes `pages/p01.jpg` through `pages/pNN.jpg` at moderate quality plus `pages_text.json`. Tunable DPI and JPEG quality.
- **`scripts/map_sections.py`** — Takes the PDF text and a list of section markers, finds which page each section starts on, and emits `section_pages.json`. Critical when the PDF is re-exported and page numbers shift.
- **`scripts/build_html.py`** — The main assembler. Takes `sections.py`, `pages_text.json`, `section_pages.json`, and the rendered page images and produces the final HTML.

`assets/template.css` and `assets/template.js` hold the styling and behavior. `build_html.py` embeds them inline so the output HTML is truly single-file.

`references/section_structure.md` shows the exact structure of `sections.py` with an example. Read this before writing `sections.py`.

`references/build_pipeline.md` shows the exact command sequence end-to-end.

## When to skip parts of this workflow

If the article is short (under 15 pages), the three-tier structure is overkill — a simple bulleted summary might serve better. Ask the user before launching the full pipeline.

If the user has already run this skill on a SemiAnalysis article and now wants you to *update* one section (e.g., "rewrite Phase 4 with more focus on Eaton"), don't rebuild from scratch — edit the relevant entry in their existing `sections.py` and re-run `build_html.py`. The full re-render of pages and re-mapping of sections takes ~5 minutes and isn't needed for content tweaks.
