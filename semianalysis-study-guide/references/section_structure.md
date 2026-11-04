# Section Structure — The sections.py Schema

The build script imports `SECTIONS` (a list) and `GLOSSARY` (a dict) from a `sections.py` file in the workspace. This doc describes exactly what those need to look like.

## SECTIONS schema

```python
SECTIONS = [
    {
        "id":    "kebab-case-id",        # required, unique across all sections + sub-sections
        "title": "1. Display Title",     # required — what shows in the sidebar and section header
        "tier1": "One italic sentence.", # required
        "tier2": "HTML paragraph(s).",   # required
        "pages": [1, 2, 3],              # optional if section_pages.json provides this
        "subs":  [...],                  # optional — list of sub-sections with same schema
    },
    ...
]
```

### id
A short kebab-case identifier — `intro`, `phase1`, `supplier-delta`. Must be unique across the whole tree. Used for HTML anchors, sidebar links, and the render-set dedup logic. If you change an id, the section's URL fragment changes — keep ids stable across rebuilds.

### title
Include the section number from the article when the article uses numbered headings — `"4. Phase 1 (2026/2027) — The White-Space Retrofit"`. The number gives the reader a fast way to map back to the source. Sub-sections can use letters: `"4a. Power Flow Overview"`.

### tier1
**One sentence.** This is the only line the user sees when collapsed. Lean and dense. Should include:
- The *so-what* — a number, a winner/loser, a market-sizing claim, or a timing call
- Concrete enough that someone could quote it back to a stocks chat group
- Investor-framed if the user chose investor lens

Good: *"Sidecar TAM peaks at ~$11B in 2028 then declines as Phase 3 takes share — a tall but short revenue wave for whoever owns sidecar share."*

Bad: *"This section covers the sidecar market opportunity."* (filler — what about the sidecar market opportunity?)

### tier2
HTML, not Markdown. The build script does NOT process Markdown. Use these tags freely:
- `<p>` for paragraphs
- `<ul>` / `<ol>` / `<li>` for lists
- `<strong>` for numbers and proper nouns the reader should anchor on
- `<em>` for emphasis or scare quotes
- `<h3>` for sub-headings within a Tier-2
- `<code>` for inline equations or formulas like `<code>P = V × I</code>`
- `<p class="callout">` for highlight boxes — use one per section max
- `<table class="phase-table">` with `<thead>`, `<tbody>`, `<tr>`, `<th>`, `<td>` for comparison tables

Mark specialized terms with `[[Term]]` syntax. If the display text differs from the glossary key, use `[[Display|Key]]`. The build script wraps these with glossary tooltips automatically.

Example:
```python
"tier2": """
    <p>
    At its simplest, [[800VDC]] in this context means distributing power at
    around 800 volts [[DC]] through the data hall.
    </p>
    <p>
    Today's architecture uses three-phase [[AC]] at 415V or 480V, with
    [[PSU]]s inside the rack converting to 48-54V DC.
    </p>
    <p class="callout">
    <strong>Investor takeaway:</strong> The shift breaks at 600kW+ racks.
    Vendors who own the <strong>800VDC sidecar</strong> capture a 10x ASP uplift.
    </p>
"""
```

### pages
List of PDF page numbers the section covers. Used to attach inline figures and verbatim text. Optional if `section_pages.json` is present — the build script will use that mapping instead.

### subs
List of sub-sections. Same schema. Sub-sections render with indentation and slightly smaller titles. Use sub-sections for major sub-topics inside large sections (e.g., Phase 1's sub-sections: Power Flow Overview, Power Rack Nutshell, OCP HPR Lineage, Cost and TAM).

Don't nest more than 2 levels deep — readability suffers.

## GLOSSARY schema

```python
GLOSSARY = {
    "TermKey": "Plain-language definition. 1-2 sentences.",
    ...
}
```

Keys are case-sensitive but there's a case-insensitive fallback if a `[[term]]` doesn't match exactly. Use the casing the article uses (`SiC`, not `Sic`).

Definitions should be **accessible**, not dictionary-accurate. The reader is encountering this term for the first time — give them a hook, not a textbook entry.

Good: *"SiC: Silicon Carbide — a wide-bandgap semiconductor. SiC power transistors switch faster, run hotter, and handle higher voltages than traditional silicon, enabling SSTs and 800VDC."*

Bad: *"SiC: Silicon carbide, a compound semiconductor with chemical formula SiC, used in power electronics due to its wide bandgap of 3.26 eV at 4H polytype."* (the user doesn't need the eV figure to read the article)

## Size guidance

For a 50-80 page SemiAnalysis article, expect roughly:
- 10-15 top-level sections
- 30-50 total sub-sections
- 50-80 GLOSSARY entries
- HTML output around 6-9 MB (mostly embedded base64 page images)

## What NOT to include

- Don't paste the original article into Tier-2. Tier-2 is a *translation*, not a summary. The verbatim source lives in Tier-3 and is auto-extracted.
- Don't write Tier-2 in Markdown. The build script doesn't render Markdown.
- Don't use `<script>` tags in Tier-2. They won't execute, and they break the static HTML model.
- Don't reference external resources (CDN images, web fonts). The output should work offline.
