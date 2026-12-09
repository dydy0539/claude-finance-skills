# Thesis Notes — Yi's Own Thesis, Checked Against New Information

Optional module, installed 2026-12-09 at Yi's request. It runs only for companies where Yi has written thesis notes. It never blocks a run, and a company without notes is not affected.

Yi writes his own thoughts and thesis on a company. This module keeps them in his own words. Each time new primary information comes out (an earnings release and call, a 10-Q / 10-K, a conference or investor-day transcript), it checks whether each note still holds. The check goes at the **top** of the report, above everything else, because it is the first thing Yi reads.

---

## Section Ownership Map — read first

| Topic | Owner |
|---|---|
| Where the notes live; file format | **TH-1** |
| Adding, editing and retiring notes | **TH-2** |
| The test behind each note | **TH-3** |
| Verdict scale and evidence rules | **TH-4** |
| Rendering at the top of the earnings report | **TH-5** |
| Checks between earnings prints (filing pass, conference transcripts, other primary documents) | **TH-6** |
| Finding the previous verdict | **TH-7** |

---

## TH-1. The Thesis File

- **One file per company:** `<TICKER>_Thesis.md` in the company's folder in the earnings workspace, next to its reports. Match the folder the same way as SKILL.md Step 0a item 2. This follows the pattern of the incentive card `<TICKER>_Incentives.md`.
- **The file holds Yi's notes and the test for each note. It holds no verdicts.** Verdicts live in the dated outputs (TH-7). That keeps the file in Yi's own words, and lets a scheduled pass read it without writing to it.
- **Yi may edit the file himself.** His edits win over anything drafted.

**Format:**

```markdown
# <TICKER> — Yi's thesis notes

## T1 · <short label> — added YYYY-MM-DD
<Yi's words, exactly as given>

**Test** (drafted by Claude; Yi's own conditions quoted where he gave them; edit freely)
- Holds if: …
- Breaks if: …
- Evidence: … (metric, where it is disclosed, which report section carries it)
- Horizon: … (a date Yi gave, or "open")

## T2 · <short label> — added YYYY-MM-DD
…

---

## Retired

### T0 · <short label> — added YYYY-MM-DD, retired YYYY-MM-DD
<Yi's words> · Reason: <Yi's reason, or "replaced by T3">
```

**Rules:**
- **Yi's words are never edited.** Do not reword, correct, merge or shorten them. The label is a short tag for navigation only.
- **IDs are permanent.** A retired note keeps its ID, and new notes take the next number.
- **Edits keep history.** When Yi changes a note, it keeps its ID and gets "edited YYYY-MM-DD" after "added". The prior wording goes under the new wording as "Earlier wording (YYYY-MM-DD): …".
- **A note with several claims** lists each claim in its Test (T2a, T2b), and each claim gets its own verdict.

---

## TH-2. Adding, Editing and Retiring Notes

**Triggers:** "add my notes to [company]", "add this to my [company] thesis", "thesis note on [company]: …", or Yi pasting his notes while discussing a company's results. Also "change T2", "retire T3", "drop my note on …".

**When Yi adds notes:**
1. Find or create `<TICKER>_Thesis.md` (TH-1). Append each note in Yi's words, with the next ID and today's date.
2. Draft the Test for each note (TH-3). Show the drafted tests in the reply so Yi can correct them. Do not wait for his answer before going on.
3. Run the check (TH-4) against the latest primary documents in the company folder: the latest earnings release and transcript, plus any 10-Q / 10-K, conference transcript or 8-K dated after them.
4. Put the result at the top of the **latest quarterly earnings report** (TH-5). Insert `# 0. Thesis Check` as the first section of its `.md` file, or replace the one already there. Then rebuild the `.html` from it the way the report was built (Output Format in SKILL.md): the same signal-token replacement, and the CSS taken from the existing HTML's `<style>` block, so the report looks the same. Before saving, check that the rebuilt HTML has every section heading of the old one plus the new section, and that no raw signal tokens (`[+]`, `[pos:…]`) are left. Nothing else in the report changes. Older reports stay as written, as the historical record.
5. **No earnings report yet:** save the notes and write a standalone check (TH-6c) against the primary documents in the folder. If the folder has none, save the notes only, and say that the first check runs with the next earnings report.

**Editing and retiring:** change the file per the TH-1 rules: prior wording kept, retired notes moved under Retired with the date and Yi's reason. Then refresh the top section of the latest report, as in step 4. Delete a note outright only when Yi says to delete it.

**Who writes the file.** Only an interactive run that Yi started writes to the thesis file. Scheduled passes read it and never change it.

---

## TH-3. The Test Behind Each Note

A note in Yi's words may be a view rather than a test. The Test turns it into something the documents can confirm or contradict, so that the verdict is the same whoever runs the check.

- **Yi's own conditions come first.** If the note says what would prove it wrong (for example "if gross margin falls below 40%, I'm out"), quote that condition verbatim as the Breaks-if.
- **Otherwise, draft the narrowest test that fits his words.** Name the metric and the threshold, where it is disclosed (release, 10-Q note, call), and the report section that carries it ("per 3a-2", "per CO4"). Do not widen the note: "UGG is still growing" is tested on UGG's growth, not on Deckers as a whole.
- **Horizon.** A note with a date ("margins above 30% by FY28") carries that date. A note without one is open-ended.
- **Valuation notes** ("cheap at 15x forward earnings") are tested on the valuation module's StockAnalysis figures, with their date, and on the growth or margin assumption that the multiple rests on.
- **Notes the documents cannot test** (a competitor's private plans, a macro view) name the evidence that would test them. Their verdict stays Untested until that evidence appears.
- **Notes that rest on management's explanation** (for example "the slowdown is supply, not demand") are tested the way Yi's claim-check is. Management's account is a hypothesis. Check it against the data in the report, the company module's cross-reads (peers, suppliers, customers, substitutes) and macro data, and label third-party evidence per Source Discipline. Do not run the full claim-check skill inside the report; use what the report and its modules already hold, and say when a full claim-check is warranted.

---

## TH-4. The Check — Verdicts and Evidence

One verdict per note, or per claim when a note has several:

| Verdict | Badge | Meaning |
|---|---|---|
| Confirmed | `badge-pos` | The event or milestone the note expects has happened, shown in a primary document. The note stays on file until Yi retires it. |
| Holds | `badge-pos` | This period's evidence is consistent with the note, and the break test is not met. |
| Strained | `badge-mid` | The evidence is mixed, or a data point goes against the note without meeting the break test. |
| Broken | `badge-neg` | The break test is met, a dated horizon passed without the outcome, or primary evidence contradicts the core claim. |
| Untested | `badge-neu` | Nothing in the documents checked bears on the note. The previous verdict carries forward, marked "(no new evidence)". |

**Rules:**
- **Evidence decides, in both directions.** List the evidence for and against before grading. A verdict never follows Yi's conviction, the tone of the call, or management's framing.
- **Say it plainly.** A Broken or Strained note says so in the first line of its block, with the figure that broke or strained it. No softening, and no "but over the long term …" unless the note itself is long-term and the evidence supports that.
- **One quarter against a multi-year note is Strained, not Broken,** unless the note's own break test is met or the note named that quarter. If a note is Strained for a second check running on the same kind of evidence, say so.
- **Dated notes.** A horizon that passes without the outcome is Broken ("date passed"). A horizon that management has pushed out is at most Strained, with the old and new dates.
- **Source Discipline applies.** Evidence comes from primary documents. Third-party evidence is used only as the core rules allow, and labelled. Every figure carries its source document or the report section it comes from.
- **Changed verdicts lead.** What moved since the previous check (TH-7) is shown first.

---

## TH-5. Rendering at the Top of the Earnings Report

When `<TICKER>_Thesis.md` exists, the earnings report opens with `# 0. Thesis Check`, before the Document Check (Step 0) and before Company Context. It is written **last**, after the analysis and the modules, because it cites them, and rendered **first**.

**Layout:**

1. **Status line:** "Yi's notes: N active (T1–Tn), file last changed YYYY-MM-DD. Checked against: [documents, with dates]. Previous check: [file, date]."
2. **Status table:** every active note, with changed verdicts first.

   | Note | Verdict | Previous verdict (source, date) | Why, in one line | Evidence |
   |---|---|---|---|---|
   | T1 · label | badge | Holds (Q3 FY26 report, 2026-11-05) | | per 3a, CO4 |

3. **One block per note**, under an `## T1 · <label>` heading so that each note appears in the table of contents:
   - Yi's note, verbatim, as a blockquote, with its date.
   - The verdict badge and a one-line reason that names the figure behind it.
   - **For:** evidence bullets, with figures and section pointers.
   - **Against:** the same.
   - **Since the last check:** what changed (new data, a reworded management claim, a date that passed). "Nothing new" is a valid entry.
   - **Next test:** the next document or date that could move the verdict.

   An Untested note gets no block; it is one line under the table.
4. Retired notes are not rendered.

**Badges:** write the spans directly, as `prerev.md` D-1 does: `<span class="badge-pos">Holds</span>`, `<span class="badge-mid">Strained</span>`, `<span class="badge-neg">Broken</span>`, `<span class="badge-neu">Untested</span>`.

**Single-home.** This section may quote the one or two figures each verdict rests on, and points to the owning section for everything else (listed among the core single-home exceptions). The bottom line (Step 4, or a module's bottom line) may cite a verdict change by note number ("T2 now Strained — per 0") but does not re-argue it.

**Length.** Short. A note that held with nothing new is one table row and a few lines.

---

## TH-6. Checks Between Earnings Prints

New information between prints is checked the same way. Only the notes it bears on are re-graded; every other note carries its previous verdict, marked "(no new evidence)".

**a. Earnings run.** The full check (TH-5) against the period's release, transcript, presentation and filing. It also takes in anything in the company folder dated between the previous check and this run, such as conference transcripts and 8-Ks.

**b. Filing pass (10-Q / 10-K).** `filing-check.md` F-8 opens with the thesis check, in the TH-5 layout but only for the notes the filing bears on (risk-factor changes, segment detail, concentration and commitments are typical). A verdict that changes also gets a row in the F-8 table ("Thesis T2: Holds → Strained"). The earnings report is not rewritten.

**c. Any other primary document:** a conference or fireside transcript, an investor or analyst day, an 8-K, an out-of-cycle press release.
- **Triggers:** "thesis check on [company]" (with or without a document), "does my [company] thesis still hold", or Yi supplying such a document for a company that has notes.
- **Output:** `<TICKER>_<YYYY-MM-DD>_Thesis_Check.md` and `.html` in the company folder, built the same way as the earnings report, in the TH-5 layout.
- **Conference transcripts:** management's statements are management's, and the host analyst's estimates are the analyst's. Only management statements and disclosed figures count as primary evidence.
- **No new document named:** run against the newest documents in the company folder, and say which ones.

---

## TH-7. Finding the Previous Verdict

Verdicts are read back from the outputs; they are not stored in the thesis file.
- In the company folder, find the newest file, by the date or period in its name, that carries a thesis check: `*_Earnings_Analysis.md` (section `# 0. Thesis Check`), `*_Filing_Addendum.md` (the thesis block at the top of F-8) or `*_Thesis_Check.md`. Read only its status table.
- A note added after that file has no previous verdict: write "new".
- Search with code (grep for the heading and the table). Never read reports end to end to find a verdict.

---

## Exceptions

- **Pre-revenue and transitional mode:** the Thesis Check still renders first, in both report orders (`prerev.md` D-0).
- **Proxy pass (F-9):** no thesis check, unless a note is about management pay.
- **Non-US issuers:** the same, with the equivalent filings (`filing-check.md` F-0).
- Yi may say "skip the thesis check" for a run.
