"""
Example sections.py — the data structure build_html.py consumes.

Copy this to your workspace and replace the content with your article's
section structure. The two top-level exports MUST be named SECTIONS and GLOSSARY.

Schema:
  SECTIONS = [section, section, ...]
  section = {
    "id":       "kebab-case-id",          # unique
    "title":    "Display title with section number, e.g. '1. Introduction'",
    "tier1":    "One italic sentence — the investor takeaway.",
    "tier2":    \"\"\"Plain-language explanation as HTML.
                  Wrap specialized terms with [[Term]] or [[Display|Term]] —
                  build_html.py will look up [[Term]] in GLOSSARY and render
                  a tooltip. Use <p>, <ul>, <ol>, <strong>, <em>, <h3>, <code>,
                  <p class="callout"> for highlight boxes, and <table class="phase-table">
                  for comparison tables.\"\"\",
    "pages":    [PDF page numbers this section spans],   # optional if section_pages.json provides it
    "subs":     [...nested sections...]                  # optional
  }

  GLOSSARY = {
    "Term": "Plain-language definition. Keep to 1-2 sentences. Use accessible
             language, not the dictionary definition. The reader will see this
             on hover (desktop) or tap (mobile)."
  }
"""

GLOSSARY = {
    "TLA":     "Three-letter acronym. Define it here in plain language.",
    "Example": "Sentence-long definition. Use analogies if helpful.",
}

SECTIONS = [
    {
        "id": "intro",
        "title": "1. Introduction — The Hook",
        "tier1": "One investor-lens sentence that names the dollar figure or "
                 "winner/loser at stake. This is the only line the user sees "
                 "before clicking — make it dense and useful.",
        "tier2": """
            <p>
            Plain-language explanation. The article opens by framing why the topic
            matters: dollar figure, supply chain bottleneck, or technology forcing
            function. Translate the article's claim into terms a reader with basic
            domain literacy can follow.
            </p>
            <p>
            Use [[TLA]] for inline glossary tooltips. Use <strong>bold</strong> for
            numbers and proper nouns the reader should anchor on.
            </p>
            <p class="callout">
            <strong>Investor takeaway:</strong> Use callouts to highlight a single
            actionable insight per section. Don't overuse — one per section max.
            </p>
        """,
        "pages": [1, 2, 3],
    },
    {
        "id": "main-section",
        "title": "2. A Main Section With Subsections",
        "tier1": "Investor takeaway for this whole section.",
        "tier2": """
            <p>Parent section prose. Subsections drill into specifics below.</p>
        """,
        "pages": [4, 5],
        "subs": [
            {
                "id": "subsection-a",
                "title": "2a. A Specific Sub-Topic",
                "tier1": "One-liner specific to this sub-topic.",
                "tier2": "<p>Plain-language paragraph for the sub-topic.</p>",
                "pages": [4],
            },
            {
                "id": "subsection-b",
                "title": "2b. Another Sub-Topic",
                "tier1": "Another one-liner.",
                "tier2": "<p>Another sub-topic paragraph.</p>",
                "pages": [5],
            },
        ],
    },
]
