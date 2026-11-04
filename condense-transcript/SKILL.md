---
name: condense-transcript
description: >
  Condense a company transcript into a rich, self-contained HTML document that strips all fluff
  while keeping every number, named entity, and substantive claim — condensation, not
  summarization. Use whenever the user supplies a transcript (earnings call, investor/analyst
  day, conference fireside, management interview) and wants it shorter, tighter, cleaner, more
  readable, or "de-fluffed" without losing detail. Triggers: "condense transcript", "condense
  this call", "strip the fluff from this transcript", "tighter version of this call", "clean up
  this transcript but don't lose anything". Trigger even when the phrasing is casual or the word
  "condense" is absent, as long as a transcript is supplied and the goal is a faithful shorter
  rendition rather than analysis. Do NOT use for earnings analysis, scorecards, IOMA, valuation,
  or a view on the quarter (that is `earnings-analysis`), and do NOT use for a short executive
  summary — this skill deliberately produces a long document.
---

# Condense Transcript

Turn a raw company transcript into a condensed, navigable HTML document that a reader can study
*instead of* the original without losing a single fact.

This is the standalone version of the Condensed Source Appendix inside `earnings-analysis`. That
skill produces analysis with a condensed appendix at the end; this skill produces only the
condensed transcript, with more structure, better navigation, and a verification pass.

---

## The core principle

**Condensation, not summarization.**

Compression comes *exclusively* from deleting filler. It never comes from omitting substance,
merging distinct points, or generalising specifics into a theme. Rewriting a sentence to be
tighter is condensation. Replacing three data points with "solid growth" is summarization, and
it is a failure of this skill.

The governing test, applied before every cut:

> **Would a reader of only this document lose any information because of this cut?**
> If yes, keep it. If no, cut it. When genuinely unsure, keep it.

Output length is not a goal. A long output is a correct output. Expect roughly:

| Part | Condensed vs original word count |
|---|---|
| Prepared remarks | ~40–60% |
| Q&A | ~33–50% |
| Operator / logistics / safe harbor | ~0% (deleted) |

If any part lands near a tenth of the original, it was summarized, not condensed — go back and
restore the lost detail.

---

## Step 0 — Intake

1. **Locate the source.** The user uploads a PDF, DOCX, TXT, or pastes text. If it is a PDF,
   extract text to a working `.txt` first (`pdftotext -layout input.pdf work.txt`, or `pdfplumber`
   if `pdftotext` is unavailable) so the audit script in Step 5 can read it.
2. **Identify the event.** Company name, ticker, event type (quarterly earnings call, investor
   day, conference fireside, interview), fiscal period, and call date. All of this goes into the
   document header. If any field genuinely cannot be determined from the document, write
   "not stated in source" rather than guessing.
3. **Build the speaker roster.** Every person who speaks: name, title, and role class
   (`CEO`, `CFO`, `other exec`, `analyst`, `operator`, `IR`). Titles usually appear in the
   operator's introduction or in the first Q&A attribution. If a title is never given, mark it
   "title not stated".
4. **Integrity check.** Report these to the user in one short paragraph *before* starting work:
   - Does the transcript begin at the operator's opening and end at the close? A document that
     starts mid-sentence or ends before closing remarks is truncated — say so and ask whether to
     proceed on the partial text.
   - Is the Q&A present? Some published transcripts contain prepared remarks only.
   - Is the text clean, or is it OCR-mangled (broken words, garbled numbers)? Garbled numbers are
     a serious problem for this skill — flag specific instances rather than silently guessing.
   - Is there exactly one company and one event in the file?
5. **Ask only when blocked.** If the document is truncated, garbled, or ambiguous about period,
   ask. Otherwise proceed without further questions.

---

## Step 1 — Map the structure before condensing

Read the whole transcript once and write down (for your own use) the structural map:

- Where the safe-harbor block starts and ends → to be deleted
- Each prepared-remarks block and its speaker, in speaking order
- The boundary where Q&A begins
- Each Q&A exchange: number, analyst name, analyst firm, who answered, whether there was a
  follow-up
- Closing remarks, if any

Getting the exchange count right up front matters — it is the checksum for Step 5. If the source
has 14 analyst exchanges, the output has 14 numbered exchanges.

---

## Step 2 — Condensation rules

### Cut (fluff)

- Operator remarks and call mechanics: queue instructions, "our next question comes from",
  "please stand by", replay and webcast details, dial-in numbers
- Pleasantries: "thanks for taking my question", "congrats on the quarter", "good afternoon
  everyone", "hope you're well"
- Hand-offs and transitions: "with that, I'll turn it over to…", "back to you, operator",
  "hopefully that helps", "does that answer your question?"
- Safe-harbor / forward-looking-statement recitations, non-GAAP reconciliation boilerplate,
  "About [Company]", IR contact details
- Verbal filler, false starts, self-corrections that reach the same answer, and *within-answer*
  repetition — the same point restated twice in one answer collapses to once
- Rhetorical scaffolding: "as I said earlier", "let me take that in two parts", "that's a great
  question"

### Keep (substance)

- **Every number.** Dollars, percentages, basis points, units, headcount, dates, timeframes,
  ranges, multiples — with their qualifiers intact ("approximately", "at least", "north of",
  "roughly", "more than", "up to"). A qualifier changes the meaning of a number and is never fluff.
- **Every named entity.** Products, SKUs, customers, partners, suppliers, competitors,
  geographies, fabs/plants/data centers, acquisitions, executives, analyst names and their firms.
- **Every substantive claim.** Demand and pricing commentary, capacity and capex color, mix
  shifts, cost detail, competitive remarks, product roadmap and timing, customer-behavior
  observations, regulatory items, and any risk management itself raised.
- **Load-bearing exact wording.** Rewrite freely by default, but when the phrasing *is* the
  information — a carefully worded guidance sentence, characterizations like "modest",
  "meaningfully", "line of sight", "at this time" — keep the original words in quotes.
- **Non-answers.** Where management declined, deflected, or answered a different question, record
  it explicitly: "declined to quantify", "did not address the timing part of the question",
  "reiterated prior framing". A dodge is a detail, not fluff.
- **Repetition across parts.** If the CFO restates figures already given by the CEO, both stay.
  Each block is a faithful mirror of its own portion of the call. Only *within-block* repetition
  collapses.
- **Order.** Never re-sort content thematically. What management led with, and what analysts
  asked first, is part of the record.

### Zero analysis

No interpretation, no "this suggests", no implications, no read-through, no verdict, no
editorializing adjectives of your own. The only permitted non-source text is neutral structural
labeling: speaker names, topic tags, and factual flags like "non-answer" or "guidance".

### Work in passes, not in one shot

Condense **one speaker block or one exchange at a time**, writing each to the working markdown
file as you go. Attempting the whole transcript in a single pass is the single most reliable way
to drift into summarization — detail loss accelerates as the output gets long. For transcripts
over ~15,000 words, do the prepared remarks first, save, then Q&A in batches of ~5 exchanges.

---

## Step 3 — Document structure

Author as markdown first (this is your editable draft), then convert. Use exactly this structure;
heading levels matter because the TOC and the HTML filter both key off them.

```markdown
<!-- No H1 here: the document title comes from pandoc --metadata title,
     which renders its own title block. A markdown H1 would duplicate it. -->

<meta strip: see below>

## Speakers

| Name | Title | Role |
|---|---|---|

## Prepared Remarks

### <Name> — <Title>
...condensed remarks...

### <Name> — <Title>
...

## Q&A

### Q1 — <Analyst name>, <Firm>
**Q:** ...
**A (<exec name>, <title>):** ...
**Follow-up:** ...
**A (<exec name>):** ...

### Q2 — <Analyst name>, <Firm>
...

## Closing Remarks
...
```

Rules for each part:

- **Meta strip** — a short block directly under the title carrying: company, ticker, event and
  fiscal period, call date, source filename, number of speakers, number of Q&A exchanges, and the
  compression figures from Step 5 (original words → condensed words, ratio). Render as the
  `.meta-strip` card row in HTML.
- **Prepared Remarks** — one `###` block per speaker in speaking order. Dense bullets suit
  number-heavy CFO walk-throughs; tight prose suits narrative CEO sections. Use whichever loses
  less. Strip the opening/closing courtesies entirely.
- **Q&A** — every exchange, numbered, in original call order. Multi-part questions keep every
  part (number them a/b/c inside the **Q:** line). Attribute every answer to the executive who
  gave it — who fields a question is itself information. Keep follow-ups inside the same numbered
  exchange rather than promoting them to a new one.
- **Topic tags** — optionally add 1–3 short factual tags to each exchange heading as inline
  HTML: `<span class="tag">Gross margin</span>`. Tags are navigational labels drawn from what was
  discussed, not commentary. Skip them entirely rather than inventing a characterization.
- **Flags** — wrap declines in `<span class="badge-nonanswer">non-answer</span>` and explicit
  guidance statements in `<span class="badge-guidance">guidance</span>`. Verbatim load-bearing
  wording goes in `<span class="verbatim">"…"</span>`.

---

## Step 4 — Render to HTML

**Deliverable: a single self-contained HTML file.** Save it next to the source document (per-ticker
folder if one exists, consistent with the user's other research output).

```bash
pandoc WORK.md \
  -o <TICKER>_<PERIOD>_Condensed_Transcript.html \
  --standalone \
  --toc --toc-depth=3 \
  --metadata title="<Company> (<TICKER>) — <Event> — Condensed Transcript" \
  -H <skill-dir>/assets/transcript_style.html
```

`assets/transcript_style.html` is the header include: it carries all CSS plus a small vanilla-JS
block that injects a live filter box. It has no external dependencies, so the output opens and
renders correctly offline. Do not link stylesheets or CDNs, and do not use emoji — signals are
CSS badges.

The title passed via `--metadata title` becomes the rendered document title, so the markdown
body must not open with its own `#` heading — that would print the title twice.

`--toc-depth=3` is deliberate: it puts every speaker and every numbered exchange into the sticky
TOC, which is what makes a long document navigable.

After conversion, open/inspect the HTML to confirm the TOC populated, the filter box appears, and
tables render. Share it with `present_files` pointing at the HTML, not the markdown. Keep the
markdown alongside it for future edits.

**Naming:** `<TICKER>_<PERIOD>_Condensed_Transcript.html`
(e.g. `TSM_Q2_2026_Condensed_Transcript.html`). For non-earnings events use a descriptive period
slug, e.g. `NVDA_GTC_2026_Condensed_Transcript.html`.

---

## Step 5 — Self-audit before delivery

Never hand over an unaudited condensation. Run the bundled script:

```bash
python3 <skill-dir>/scripts/audit_condensation.py --source work.txt --condensed WORK.md
```

It reports:

- **Missing numbers** — every numeric token present in the source but absent from the condensed
  text. This is the highest-value check; a dropped number is the classic condensation failure.
- **Compression ratios** — overall and per section, against the expected bands above.
- **Structure counts** — speakers and Q&A exchanges detected in each file.

Then act on it:

1. Go through the missing-numbers list item by item. Most misses are genuine drops — restore them.
   A legitimate exception is a number that appeared only in deleted fluff (a dial-in number, a
   date in the safe harbor, a restated figure inside within-answer repetition). Note those and
   move on.
2. If any section compressed below its band, re-read the original for that section and restore.
3. Confirm the exchange count matches the map from Step 1.
4. Re-read your output for leaked analysis and delete any.

Report the final audit numbers to the user in two or three sentences when delivering — including
any numbers you deliberately did not carry over, and why.

---

## Edge cases

- **Prepared remarks only** (no Q&A published) — say so in the meta strip and omit the Q&A section
  rather than leaving an empty heading.
- **Q&A only** (common for conference firesides) — no Prepared Remarks section; the moderator is
  the questioner and gets an analyst-style attribution.
- **Fireside / interview format** — there are no discrete prepared remarks; treat the whole thing
  as numbered exchanges with the moderator named.
- **Translated transcripts** (Asian issuers frequently publish English translations) — condense the
  translation as given; do not "improve" awkward phrasing where it might carry meaning, and keep a
  note in the meta strip that the source is a translation.
- **Two-part calls** (e.g. results call plus a separate strategy session) — one document per event
  unless the user asks to merge them.
- **Multiple analysts on one line** or an unnamed questioner — write "unidentified analyst" rather
  than guessing a name.
- **Garbled numbers from bad OCR** — do not silently repair. Carry the number as it appears and
  flag it inline as `<span class="badge-nonanswer">source unclear</span>`.
- **Very long transcripts (>25,000 words)** — follow the pass discipline in Step 2 and audit after
  each pass, not only at the end.

---

## Notes

- The user's standing preference is rich, self-contained HTML for every research deliverable —
  never plain markdown as the final artifact.
- If the user also wants analysis of the same call, that is `earnings-analysis`, which already
  contains its own condensed appendix. Running both produces duplicate content; ask which they want
  rather than producing both.
- This skill is source-faithful by construction: it never web-searches, never adds context the
  transcript does not contain, and never fills gaps from prior knowledge of the company.
