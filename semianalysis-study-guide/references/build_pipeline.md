# Build Pipeline — End to End

Read this before running the pipeline for the first time. It shows the exact command sequence and where things can go wrong.

## Setup

The pipeline lives in three places:
- `scripts/render_pdf.py` — PDF → images + text
- `scripts/map_sections.py` — text + markers → section page mapping
- `scripts/build_html.py` — everything → final HTML

You work in a per-article workspace. Create one for each new article rather than reusing — keeps the cache fresh and avoids stale section mappings.

```
~/SemiAnalysis/             ← the user's mounted folder
├── 800VDC Revolution.pdf   ← input
└── 800vdc-workspace/       ← create this
    ├── sections.py         ← you write this
    ├── pages/              ← render_pdf.py writes this
    ├── pages_text.json     ← render_pdf.py writes this
    ├── section_pages.json  ← map_sections.py writes this
    └── study_guide.html    ← build_html.py writes this
```

## Step-by-step

### 1. Create workspace and render the PDF

```bash
WS=~/SemiAnalysis/800vdc-workspace
mkdir -p $WS
python scripts/render_pdf.py "~/SemiAnalysis/800VDC Revolution.pdf" $WS
```

This produces `$WS/pages/p01.jpg` through `pNN.jpg` and `$WS/pages_text.json`.

**If the script warns that most pages rendered near-empty**, stop. The PDF was print-to-PDF'd from a browser and lost the figure layers. Ask the user to re-export from the SemiAnalysis website. The fresh file will be 5-10x larger and figures will render fine.

### 2. Read the article and design sections

Read every page of the PDF (use the text from `pages_text.json` and the rendered images). Note the article's headings and decide on the section breakdown for the study guide. Most SemiAnalysis pieces have a natural structure: introduction, background/basics, several main sections, conclusion, supplier impact section. Use the article's own headings as your section titles when possible.

For each section, identify two or three candidate heading strings from the article text — these go into `map_sections.py`'s MARKERS list. List 2-3 variants per section because PDF text extraction can mangle characters (ligatures, weird spaces, etc.).

### 3. Run section mapping

Edit `scripts/map_sections.py` and update the MARKERS list with your sections, then:

```bash
python scripts/map_sections.py $WS/pages_text.json $WS/section_pages.json
```

This produces `section_pages.json` like:
```json
{
  "intro": [1, 2, 3],
  "basics": [4, 5],
  "phase1": [9, 10, 11, ...],
  ...
}
```

If any sections show "NOT FOUND", add additional candidate strings to MARKERS and re-run. Sub-sections without a unique heading can simply share their parent section's pages.

### 4. Ask the user the framing questions, draft Tier-1, get sign-off

This step is described in SKILL.md (Step 2 and Step 3). Don't skip it. Show the user the section outline with one Tier-1 line per section and wait for confirmation before writing Tier-2.

### 5. Write sections.py

Use `assets/sections_template.py` as the starting structure. Populate SECTIONS with id / title / tier1 / tier2 / pages / subs, and GLOSSARY with the terms your Tier-2 prose references.

Save to `$WS/sections.py`.

### 6. Build the HTML

```bash
python scripts/build_html.py $WS \
    --title "Inside the 800VDC Revolution — Part 1" \
    --subtitle "SemiAnalysis · Nicolas Bontigui · Investor study guide" \
    --pdf-for-figs "~/SemiAnalysis/800VDC Revolution.pdf" \
    --out "~/SemiAnalysis/800VDC Study Guide.html"
```

The `--pdf-for-figs` flag enables figure-page detection (only renders pages that actually have figures inline; pure-text pages are skipped to keep the file smaller).

### 7. Verify

Use Playwright + headless Chrome to verify:
- Inline image count is roughly equal to the number of figure-bearing pages
- Section count matches what's in sections.py
- Search finds expected terms
- On a mobile viewport (390×844, `is_mobile=True`, `has_touch=True`), tapping a card expands it

Snippet for the check:
```python
import asyncio
from playwright.async_api import async_playwright

async def check(html_path):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=["--no-sandbox"])
        ctx = await browser.new_context(viewport={"width":390,"height":844},
                                         is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        await page.goto(f"file://{html_path}")
        await page.wait_for_timeout(1500)
        info = await page.evaluate("({sections:document.querySelectorAll('section.card').length, "
                                   "images:document.querySelectorAll('img').length})")
        print(info)
        # Tap a card and check it expanded
        await page.tap('.card-tap')
        await page.wait_for_timeout(400)
        opened = await page.evaluate("!document.querySelector('.tier2').classList.contains('collapsed')")
        print("Tap-to-expand works:", opened)
        await browser.close()

asyncio.run(check("/path/to/study_guide.html"))
```

### 8. Hand off

Save the HTML to the user's SemiAnalysis folder with a clear filename, and present it via a `computer://` link so they can open it.

## Common gotchas

- **Page numbers shift between PDF exports.** If the user re-exports the article, re-run step 1 and step 3. The `section_pages.json` mapping is article-specific and PDF-export-specific.
- **JPEG quality.** `render_pdf.py` defaults to JPEG quality 62 at 82 DPI. For a 75-page article that lands around 6 MB of images. Lower quality if the final HTML is too heavy.
- **Glossary terms not appearing.** Check that `[[Term]]` in the Tier-2 prose exactly matches a key in GLOSSARY (case-insensitive fallback is built in but only for exact word match). If you use `[[Display|Key]]`, only Key needs to match GLOSSARY.
- **Sub-section page mapping.** If a sub-section has no unique heading in the PDF, it inherits its parent's page list. The render-set logic deduplicates so the same page doesn't appear in both parent and child sections.
