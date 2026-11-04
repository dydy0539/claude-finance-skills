"""
Render every page of a SemiAnalysis PDF to a JPEG and extract its text.

Usage:
    python render_pdf.py <pdf-path> <output-dir>

Produces:
    <output-dir>/pages/p01.jpg, p02.jpg, ...
    <output-dir>/pages_text.json   { "1": "...text...", "2": "...", ... }

Tunable knobs at the top of the file: DPI and JPEG_QUALITY. Defaults are tuned
for a ~75-page article landing under 8 MB of embedded base64 in the HTML.

If figures are blank in the output, the PDF was likely print-to-PDF'd from a
browser and lost the figure layers. Ask the user to re-export from the website
instead of trying to render harder.
"""
import sys, os, json
import fitz  # PyMuPDF

DPI = 82          # 72 = native; 95-110 = sharper but larger
JPEG_QUALITY = 62 # 60-75 is the useful range

def render_pdf(pdf_path, out_dir):
    os.makedirs(os.path.join(out_dir, "pages"), exist_ok=True)
    doc = fitz.open(pdf_path)
    print(f"Rendering {len(doc)} pages from {pdf_path}")
    mat = fitz.Matrix(DPI/72, DPI/72)
    total_size = 0
    pages_text = {}
    for pi in range(len(doc)):
        page = doc[pi]
        # Render image
        pix = page.get_pixmap(matrix=mat)
        fn = os.path.join(out_dir, "pages", f"p{pi+1:02d}.jpg")
        pix.save(fn, jpg_quality=JPEG_QUALITY)
        total_size += os.path.getsize(fn)
        # Extract text
        pages_text[str(pi+1)] = page.get_text("text")
    # Save text mapping
    with open(os.path.join(out_dir, "pages_text.json"), "w") as f:
        json.dump(pages_text, f)
    avg_kb = total_size / len(doc) / 1024
    print(f"Wrote {len(doc)} pages ({total_size/1024/1024:.1f} MB total, ~{avg_kb:.0f} KB/page)")
    print(f"Wrote pages_text.json with {len(pages_text)} entries")
    # Sanity check: if every page is < 5KB, figures probably didn't render
    blank_pages = sum(1 for pi in range(len(doc))
                      if os.path.getsize(os.path.join(out_dir, "pages", f"p{pi+1:02d}.jpg")) < 5000)
    if blank_pages > len(doc) // 2:
        print(f"\nWARNING: {blank_pages}/{len(doc)} pages rendered near-empty.")
        print(f"This usually means the PDF was print-to-PDF'd from a browser and lost figures.")
        print(f"Ask the user to re-export the article from the SemiAnalysis website.")
    return len(doc)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python render_pdf.py <pdf-path> <output-dir>")
        sys.exit(1)
    render_pdf(sys.argv[1], sys.argv[2])
