"""
Build the section_id -> [page_numbers] mapping for a SemiAnalysis PDF.

The model gives a list of (section_id, [possible heading strings]) tuples, in
the order the sections appear in the article. This script scans the page text
to find which page each heading first appears on, then computes the page range
for each section as [section_start, next_section_start - 1].

Usage:
    Update the MARKERS list below to match your article's sections, then:
    python map_sections.py <pages_text.json> <output: section_pages.json>

This is critical to re-run whenever the user re-exports the PDF — page numbers
shift between exports of the same article.

Tip: a section can have multiple possible heading strings (alternates) because
PDF text extraction sometimes mangles characters (e.g., "V oltage" with a stray
space, "Efﬁciency" with ligature). List 2-3 likely variants per section.
"""
import sys, json

# EXAMPLE — replace with your article's section markers.
# Order matters: each section spans from its first page to the next section's first page.
# Each entry: (section_id, [list of candidate heading strings to search for]).
MARKERS = [
    ("intro",                  ["Welcome to the", "Introduction:"]),
    # ... add your sections here
]

def find_section_pages(pages_text, markers):
    total_pages = max(int(k) for k in pages_text.keys())
    section_start = {}
    for sid, alts in markers:
        found = None
        for alt in alts:
            for pn in range(1, total_pages + 1):
                if alt in pages_text[str(pn)]:
                    found = pn
                    break
            if found:
                break
        section_start[sid] = found
        if found is None:
            print(f"  WARN: no marker matched for section {sid}")
    # Compute page ranges
    ordered_ids = [sid for sid, _ in markers]
    section_pages = {}
    for i, sid in enumerate(ordered_ids):
        start = section_start.get(sid)
        if start is None:
            section_pages[sid] = []
            continue
        next_start = None
        for j in range(i + 1, len(ordered_ids)):
            ns = section_start.get(ordered_ids[j])
            if ns is not None and ns >= start:
                next_start = ns
                break
        end = (next_start - 1) if next_start else total_pages
        section_pages[sid] = list(range(start, end + 1))
    return section_pages

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python map_sections.py <pages_text.json> <output.json>")
        sys.exit(1)
    pages_text = json.load(open(sys.argv[1]))
    if not MARKERS or len(MARKERS) <= 1:
        print("Edit MARKERS at the top of this file before running.")
        sys.exit(2)
    mapping = find_section_pages(pages_text, MARKERS)
    json.dump(mapping, open(sys.argv[2], "w"), indent=2)
    print(f"\nWrote {sys.argv[2]} with {len(mapping)} sections")
    for sid, pages in mapping.items():
        rng = f"{pages[0]}-{pages[-1]}" if pages else "NOT FOUND"
        print(f"  {sid:30s} pp {rng}")
