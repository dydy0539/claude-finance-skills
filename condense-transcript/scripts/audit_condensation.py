#!/usr/bin/env python3
"""
audit_condensation.py — verification pass for the condense-transcript skill.

Compares a raw transcript against its condensed rendition and reports:
  1. Numeric tokens present in the source but missing from the condensed text
     (the classic condensation failure — a dropped number).
  2. Word counts and compression ratio, overall and per top-level section.
  3. Structure counts: speaker blocks and numbered Q&A exchanges.

Usage:
    python3 audit_condensation.py --source raw.txt --condensed WORK.md
    python3 audit_condensation.py --source raw.txt --condensed out.html --json

The number check is advisory, not a gate. Some source numbers legitimately do not
carry over (dial-in codes, safe-harbor dates, figures repeated inside one answer).
Review each miss and either restore it or note why it was dropped.
"""

import argparse
import json
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

# Matches $1,234.5 / 12.3% / 250bps / 2026 / 1.4x — the numeric core is captured.
NUM_RE = re.compile(
    r"""(?<![\w.])            # not mid-word
        (?:\$|US\$|€|£|¥)?    # optional currency
        (\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)   # the number itself
        \s?(%|bps|bp|x|pp)?   # optional unit
    """,
    re.VERBOSE | re.IGNORECASE,
)

TAG_RE = re.compile(r"<[^>]+>")
# Boilerplate lines whose numbers are noise (dial-ins, replay codes, page furniture).
NOISE_LINE_RE = re.compile(
    r"(dial[- ]?in|replay|conference id|passcode|webcast|toll[- ]?free|page \d+|"
    r"copyright|all rights reserved|refinitiv|bloomberg transcript|"
    r"forward[- ]looking statement|litigation reform act|risk factors|form 10-)",
    re.IGNORECASE,
)

# Spelled-out units are normalised so "up 320 basis points" and "+320bps" match.
UNIT_SPELLINGS = [
    (re.compile(r"\bbasis points?\b", re.I), "bps"),
    (re.compile(r"\bpercentage points?\b", re.I), "pp"),
    (re.compile(r"\bpercent\b", re.I), "%"),
]


def read_text(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    raw = TAG_RE.sub(" ", raw)  # markdown may carry inline HTML spans/divs too
    for pat, repl in UNIT_SPELLINGS:
        raw = pat.sub(repl, raw)
    return raw


def normalise(num: str, unit: str) -> str:
    n = num.replace(",", "")
    if "." in n:
        n = n.rstrip("0").rstrip(".")
    u = (unit or "").lower()
    if u in {"bp", "bps"}:
        u = "bps"
    return f"{n}{u}"


def extract_numbers(text: str, drop_noise_lines: bool = False):
    """Return {normalised token: [context snippets]} preserving first-seen order."""
    found = OrderedDict()
    for line in text.splitlines():
        if drop_noise_lines and NOISE_LINE_RE.search(line):
            continue
        for m in NUM_RE.finditer(line):
            token = normalise(m.group(1), m.group(2))
            if token in {"", "0"}:
                continue
            snippet = line.strip()
            if len(snippet) > 140:
                start = max(0, m.start() - 60)
                snippet = ("…" if start else "") + snippet[start : m.start() + 80] + "…"
            found.setdefault(token, []).append(snippet)
    return found


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9$%][\w$%.,'-]*", text))


def split_sections(md: str):
    """Split condensed markdown on level-2 headings."""
    parts = OrderedDict()
    current = "(preamble)"
    buf = []
    for line in md.splitlines():
        m = re.match(r"^##\s+(?!#)(.*)", line)
        if m:
            parts[current] = "\n".join(buf)
            current = m.group(1).strip()
            buf = []
        else:
            buf.append(line)
    parts[current] = "\n".join(buf)
    return parts


def count_structure(source: str, condensed: str):
    src_ops = len(re.findall(r"\bnext question (?:comes|is) from\b", source, re.I))
    src_ops += len(re.findall(r"\bour first question\b", source, re.I))
    cond_ex = len(re.findall(r"^###\s+Q\d+\b", condensed, re.M))
    cond_speakers = 0
    in_prepared = False
    for line in condensed.splitlines():
        if re.match(r"^##\s+Prepared Remarks", line, re.I):
            in_prepared = True
            continue
        if in_prepared and re.match(r"^##\s+(?!#)", line):
            in_prepared = False
        if in_prepared and re.match(r"^###\s+", line):
            cond_speakers += 1
    return {
        "source_question_handoffs_detected": src_ops,
        "condensed_qa_exchanges": cond_ex,
        "condensed_prepared_remarks_speakers": cond_speakers,
    }


def overall_band(ratio: float) -> str:
    """Expected whole-document band is roughly 30-65% of the source word count."""
    if ratio < 0.20:
        return (
            f"VERDICT: {ratio:.0%} of source — WELL BELOW the 30-65% band. This was almost "
            "certainly summarized rather than condensed. Re-read the source and restore detail."
        )
    if ratio < 0.30:
        return (
            f"VERDICT: {ratio:.0%} of source — below the 30-65% band. Spot-check the longest "
            "prepared-remarks blocks and the densest Q&A answers for lost substance."
        )
    if ratio > 0.70:
        return (
            f"VERDICT: {ratio:.0%} of source — barely compressed. Check that operator lines, "
            "safe-harbor text, pleasantries and hand-offs were actually removed."
        )
    return f"VERDICT: {ratio:.0%} of source — within the expected 30-65% band."


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, type=Path, help="raw transcript (.txt/.md/.html)")
    ap.add_argument("--condensed", required=True, type=Path, help="condensed rendition (.md/.html)")
    ap.add_argument("--max-report", type=int, default=60, help="max missing numbers to print")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of a text report")
    args = ap.parse_args()

    for p in (args.source, args.condensed):
        if not p.exists():
            print(f"error: file not found: {p}", file=sys.stderr)
            return 2

    src = read_text(args.source)
    cond = read_text(args.condensed)

    src_nums = extract_numbers(src, drop_noise_lines=True)
    cond_nums = extract_numbers(cond)
    cond_bare = {re.match(r"[\d.]+", t).group(0) for t in cond_nums}
    missing, unit_diff = [], []
    for token, ctxs in src_nums.items():
        if token in cond_nums:
            continue
        bare = re.match(r"[\d.]+", token).group(0)
        (unit_diff if bare in cond_bare else missing).append((token, ctxs))

    src_wc, cond_wc = word_count(src), word_count(cond)
    ratio = cond_wc / src_wc if src_wc else 0.0

    sections = split_sections(cond)
    sec_stats = OrderedDict(
        (name, word_count(body)) for name, body in sections.items() if word_count(body) > 0
    )
    structure = count_structure(src, cond)

    if args.json:
        print(
            json.dumps(
                {
                    "source_words": src_wc,
                    "condensed_words": cond_wc,
                    "overall_ratio": round(ratio, 3),
                    "source_distinct_numbers": len(src_nums),
                    "condensed_distinct_numbers": len(cond_nums),
                    "missing_numbers": [
                        {"token": t, "occurrences": len(c), "context": c[0]} for t, c in missing
                    ],
                    "unit_mismatches": [
                        {"token": t, "context": c[0]} for t, c in unit_diff
                    ],
                    "section_word_counts": sec_stats,
                    "structure": structure,
                },
                indent=2,
            )
        )
        return 0

    print("=" * 72)
    print("CONDENSATION AUDIT")
    print("=" * 72)
    print(f"  source     : {args.source}  ({src_wc:,} words)")
    print(f"  condensed  : {args.condensed}  ({cond_wc:,} words)")
    print(f"  overall compression : {ratio:.0%} of source")
    print()

    print("-- section word counts (condensed) " + "-" * 37)
    for name, wc in sec_stats.items():
        share = wc / cond_wc if cond_wc else 0
        print(f"  {name[:40]:<40} {wc:>7,} words  ({share:.0%} of output)")
    print()
    print(f"  {overall_band(ratio)}")
    print()

    print("-- structure " + "-" * 59)
    for k, v in structure.items():
        print(f"  {k.replace('_', ' '):<45} {v}")
    print("  (question handoffs is a rough source-side heuristic — compare against")
    print("   the exchange map you built in Step 1, not blindly.)")
    print()

    print("-- numbers " + "-" * 61)
    print(f"  distinct numeric tokens in source    : {len(src_nums)}")
    print(f"  distinct numeric tokens in condensed : {len(cond_nums)}")
    print(f"  present in source, absent in condensed: {len(missing)}")
    if missing:
        print()
        print("  Review each. Restore genuine drops; note legitimate exclusions.")
        print()
        for token, ctxs in missing[: args.max_report]:
            print(f"    [{token}]  x{len(ctxs)}")
            print(f"        {ctxs[0]}")
        if len(missing) > args.max_report:
            print(f"    … and {len(missing) - args.max_report} more (raise --max-report to see all)")
    else:
        print("  No missing numeric tokens detected.")
    if unit_diff:
        print()
        print(f"  {len(unit_diff)} token(s) present as a bare figure but with a different unit —")
        print("  usually harmless, but confirm the unit was not changed:")
        for token, ctxs in unit_diff[:15]:
            print(f"    [{token}]  {ctxs[0][:110]}")
    print()
    print("=" * 72)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
