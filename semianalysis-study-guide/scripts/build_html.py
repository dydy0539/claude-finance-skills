"""
Build the single-file HTML study guide.

Inputs (paths configurable via CLI args, all relative to a workspace dir):
  - sections.py        — module exporting SECTIONS list + GLOSSARY dict
  - pages_text.json    — {"1": "page 1 text", "2": "...", ...}
  - section_pages.json — {"section-id": [1, 2, 3], ...}
  - pages/p01.jpg, p02.jpg, ... — pre-rendered page images
  - title              — string for the doc header

Usage:
  python build_html.py <workspace-dir> [--title "Article Title"] [--out OUT.html]

The workspace must contain sections.py at its root. See references/section_structure.md
for the schema of SECTIONS and GLOSSARY.

The output is a single self-contained HTML file (CSS + JS + base64 images inline).
"""
import argparse, base64, importlib.util, json, os, sys, re, html

# CSS and JS are loaded from sibling assets/ directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(os.path.dirname(SCRIPT_DIR), "assets")

def load_text(name):
    return open(os.path.join(ASSETS_DIR, name)).read()

def load_sections_module(workspace):
    spec = importlib.util.spec_from_file_location("sections", os.path.join(workspace, "sections.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SECTIONS, mod.GLOSSARY

def page_img_b64(pages_dir, pi):
    for candidate in (f"p{pi:02d}.jpg", f"page_{pi:02d}.jpg"):
        fn = os.path.join(pages_dir, candidate)
        if os.path.exists(fn):
            return base64.b64encode(open(fn, "rb").read()).decode()
    return None

# Wrap [[term]] and [[display|term]] markup with glossary tooltips
TERM_RX = re.compile(r"\[\[([^\]]+)\]\]")
def wrap_glossary(text, glossary):
    def sub(m):
        inner = m.group(1)
        if "|" in inner:
            display, key = inner.split("|", 1)
        else:
            display = key = inner
        defn = glossary.get(key)
        if defn is None:
            # Case-insensitive fallback
            for k, v in glossary.items():
                if k.lower() == key.lower():
                    defn = v; break
        if defn is None:
            return display
        return f'<span class="gloss" data-def="{html.escape(defn)}">{display}</span>'
    return TERM_RX.sub(sub, text)

def detect_figure_pages(pdf_path):
    """Pages that have raster images, multiple drawings, or are mostly figures."""
    import fitz
    doc = fitz.open(pdf_path)
    fig_pages = set()
    for pi in range(len(doc)):
        p = doc[pi]
        imgs = p.get_images(full=True)
        drawings = p.get_drawings()
        text_blocks = p.get_text("dict")["blocks"]
        text_chars = sum(len(b.get("lines", [])) for b in text_blocks if b.get("type") == 0)
        if len(imgs) > 0 or len(drawings) > 5 or text_chars < 20:
            fig_pages.add(pi + 1)
    doc.close()
    return fig_pages

def build_render_set(sections, section_pages_v2):
    """For dedup: each page renders only in its deepest (most specific) section."""
    page_to_paths = {}
    def walk(section, path):
        path = path + [section["id"]]
        sid = section["id"]
        pages = section_pages_v2.get(sid, section.get("pages", []))
        for p in pages:
            page_to_paths.setdefault(p, []).append(path)
        for sub in section.get("subs", []):
            walk(sub, path)
    for s in sections:
        walk(s, [])
    render_set = set()
    for page, paths in page_to_paths.items():
        paths.sort(key=lambda p: (len(p), p))
        deepest_section = paths[-1][-1]
        render_set.add((deepest_section, page))
    return render_set

def render_section(sec, glossary, pages_text, section_pages_v2, pages_dir,
                   figure_pages, render_set, level=0):
    sid    = sec["id"]
    title  = html.escape(sec["title"])
    tier1  = wrap_glossary(sec["tier1"], glossary)
    tier2  = wrap_glossary(sec["tier2"], glossary)
    pages  = section_pages_v2.get(sid, sec.get("pages", []))

    # Inline figures: real PDF page images in Tier 2
    fig_parts = []
    for pi in pages:
        if pi not in figure_pages:
            continue
        if (sid, pi) not in render_set:
            continue
        img = page_img_b64(pages_dir, pi)
        if not img:
            continue
        fig_parts.append(f"""
<figure class="data-fig real-img-fig">
  <div class="data-fig-svg"><img src="data:image/jpeg;base64,{img}" alt="PDF page {pi}" loading="lazy" style="max-width: 100%; height: auto; border-radius: 4px;"></div>
  <figcaption class="data-fig-cap"><strong>From the PDF, page {pi}.</strong></figcaption>
</figure>""")
    figs_html = ('<div class="figure-gallery">' + "\n".join(fig_parts) + "</div>") if fig_parts else ""

    # Tier 3: verbatim text
    t3_parts = []
    for pi in pages:
        if (sid, pi) not in render_set:
            continue
        txt = pages_text.get(str(pi), "").strip()
        if not txt:
            continue
        esc = html.escape(txt)
        paras = [p for p in esc.split("\n\n") if p.strip()] or [esc]
        body = "\n".join(f"<p>{p}</p>" for p in paras)
        t3_parts.append(f'<div class="page-block"><div class="page-meta">PDF page {pi}</div><div class="page-text">{body}</div></div>')
    tier3_html = "\n".join(t3_parts)

    # Sub-sections
    sub_html = ""
    if sec.get("subs"):
        sub_html = '<div class="subs">' + "".join(
            render_section(s, glossary, pages_text, section_pages_v2, pages_dir,
                           figure_pages, render_set, level+1)
            for s in sec["subs"]
        ) + '</div>'

    klass = f"card lvl-{level}"
    return f"""
    <section id="{sid}" class="{klass}" data-search-target>
      <div class="card-tap" role="button" tabindex="0" data-toggle="{sid}-t2">
        <header class="card-header">
          <span class="caret"></span>
          <h{2+level} class="card-title">{title}</h{2+level}>
        </header>
        <div class="tier1">{tier1}</div>
      </div>
      <div id="{sid}-t2" class="tier2 collapsed">
        <div class="tier2-content">{tier2}</div>
        {figs_html}
        <div class="tier3-toggle">
          <button class="tier3-btn" type="button" data-tier3="{sid}-t3">
            <span class="t3-caret">▸</span>
            <span>Show original SemiAnalysis text</span>
          </button>
        </div>
        <div id="{sid}-t3" class="tier3 collapsed">{tier3_html}</div>
        {sub_html}
      </div>
    </section>
    """

def build_sidebar(sections, level=0):
    items = []
    for s in sections:
        sid = s["id"]
        title = html.escape(s["title"])
        items.append(f'<a class="nav-item lvl-{level}" href="#{sid}">{title}</a>')
        if s.get("subs"):
            items.append('<div class="nav-subs">' + build_sidebar(s["subs"], level+1) + '</div>')
    return "\n".join(items)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workspace", help="Directory containing sections.py, pages_text.json, section_pages.json, and pages/")
    ap.add_argument("--title", default="SemiAnalysis Study Guide", help="Document title")
    ap.add_argument("--subtitle", default="", help="Subtitle (author, date, etc.)")
    ap.add_argument("--pdf-for-figs", default=None, help="Path to source PDF for figure-page detection (optional)")
    ap.add_argument("--out", default=None, help="Output HTML path (default: workspace/study_guide.html)")
    args = ap.parse_args()

    workspace = args.workspace
    sections, glossary = load_sections_module(workspace)
    pages_text = json.load(open(os.path.join(workspace, "pages_text.json")))
    try:
        section_pages_v2 = json.load(open(os.path.join(workspace, "section_pages.json")))
    except FileNotFoundError:
        section_pages_v2 = {}
    pages_dir = os.path.join(workspace, "pages")
    figure_pages = detect_figure_pages(args.pdf_for_figs) if args.pdf_for_figs else set(int(k) for k in pages_text.keys())
    render_set = build_render_set(sections, section_pages_v2)

    sections_html = "\n".join(
        render_section(s, glossary, pages_text, section_pages_v2, pages_dir, figure_pages, render_set, 0)
        for s in sections
    )
    sidebar_html = build_sidebar(sections)
    css = load_text("template.css")
    js  = load_text("template.js")

    html_out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(args.title)}</title>
<style>{css}</style>
</head>
<body>
<div class="layout">
  <aside class="sidebar">
    <h2>Study Guide</h2>
    <div class="controls">
      <input type="text" class="search-input" placeholder="Search…" oninput="doSearch(event)">
      <div class="btn-group">
        <button onclick="expandAll()">Expand all</button>
        <button onclick="collapseAll()">Collapse all</button>
      </div>
    </div>
    {sidebar_html}
  </aside>
  <main class="main">
    <header class="doc-header">
      <h1>{html.escape(args.title)}</h1>
      <div class="subtitle">{html.escape(args.subtitle)}</div>
      <div class="help">
        <strong>How to read this:</strong>
        <ul>
          <li>The <strong>italic blue-bar line</strong> under each heading is the takeaway. Skim those first for a quick pass.</li>
          <li>Tap (or click) a heading to expand the plain-language layer. Specialized terms have <span class="gloss" data-def="Hover on desktop, tap on mobile to see a definition.">dotted underlines</span>.</li>
          <li>Inside the plain-language layer, tap <em>"Show original SemiAnalysis text"</em> to reveal the verbatim source text.</li>
          <li>Use the <strong>search box</strong> to find any term — it auto-expands matching sections.</li>
          <li><strong>On iPhone:</strong> if tapping does nothing, you've opened it in the Files preview. Long-press the file → Share → Open in Safari.</li>
        </ul>
      </div>
    </header>
    {sections_html}
    <div class="footer">For personal study only — do not redistribute.</div>
  </main>
</div>
<script>{js}</script>
</body>
</html>
"""
    out_path = args.out or os.path.join(workspace, "study_guide.html")
    with open(out_path, "w") as f:
        f.write(html_out)
    print(f"Wrote {out_path}")
    print(f"Size: {os.path.getsize(out_path)/1024/1024:.2f} MB")

if __name__ == "__main__":
    main()
