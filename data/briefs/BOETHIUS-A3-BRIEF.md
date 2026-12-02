# Brief: Boethius A3 *De unitate et uno* (text 7749, work 2756), PL 63.1075A–1078D, one stint, start to finish

You are an Opus agent. This is the first single-stint run of the Boethius queue: notes, re-chunk, sentence anchors,
translation, inline plate read, verify, all in ONE pass (the runbook measured splitting at +57%). 1,748 Latin words, 1 chunk.
Read, in this order: `CLAUDE.md` (sections: Migne's conjecture notes, the asterisk/letter layer, "A volume has more than one
scan", "bias to exhaustiveness"), `translation-runbook.md` (agent prompt template, steps 1a, 1a′, 2, 3, 4, 4a, 4a″, 4b),
`translation-style.md` (frozen; follow exactly), the anchor pair `src/latin/9741/0000.md` + `src/english/9741/0000.md`, and
for a finished precedent of THIS pipeline on PL 64: `data/plate-notes/7792.tsv`, `src/latin/7792/0000.md` (injected
`[cn: a | …]`), `src/english/7792/0000.md` (the matching `[nt: …]` for every `[cn:]`, including bare codex readings: the
verifier demands one per letter-keyed note), and `src/english/7792/cruces.md` (its glossary and crux style).

## The work
*De unitate et uno*, Migne prints it among the works of Boethius (PL 63, among the arithmetical/quadrivium pieces). ⚠ The
attribution is doubtful (probably Dominicus Gundissalinus): that is NOT yours to settle and nothing you write may name an
author but Migne's heading. If the plate shows an editor's note on authorship, recover it as a note like any other.
Chunk `src/latin/7749/0000.md` is already chunked (validation OK, 16 column marks, 0 notes), with no notes injected and no
sentence anchors yet.

## The scan
`raw/scans/pl063/pl063.pdf` (archive.org `patrologiaecurs12goog`, 741 pp, Harvard copy; the SAME series and setting as the PL 64
copy used for A1/A2). **Calibrated 2026-12-02 against the printed corners: PDF page = (column + 7) / 2** (p543 = cols 1079/1080
`De arithmetica` title page). Your pages: **541 (1075/1076) and 542 (1077/1078)**; verify the corners of BOTH first, and look
at 540/543 only to confirm where the work begins and ends. Render with `pdftoppm -f P -l P -r 300 -png raw/scans/pl063/pl063.pdf
<scratch>/pNNN`; use your own scratch dir `/private/tmp/claude-501/-Users-wilsonpruitt/5ad90f6e-53cf-4e38-8366-18cbe6a459ff/scratchpad/a3-agent/`.
⚠ Our copies of PL 64 clipped a page's left edge; if either page here is clipped or damaged, a second witness exists for the
volume in `data/volumes.json` (PL 063: archive `patrologiaecurs47unkngoog` is Augustine, `…204unkngoog` and `…208unkngoog`
are other PL volumes; check titles before trusting any; Google Books ids `ovsQAAAAYAAJ`, `qCUwXSKkKeQC`). Do not spend more than
modest effort: if no clean second witness is reachable say so, never guess a clipped letter.

## Do, in order
1. **Read both pages in full at the plate** (corner numbers FIRST; columns in strips, then the full-width foot). Recover EVERY
   foot-of-page note (letters, numbers or marks) to `data/plate-notes/7749.tsv` in the format of `7792.tsv`. A checked zero is a
   real result: then set coverage and say so. Test with `node scripts/inject-plate-notes.mjs 7749 --dry-run`; every row must be
   placed, none skipped.
2. **Re-chunk**: `node scripts/chunk-work.mjs 7749` (it injects the notes last), then `node scripts/mark-sentences.mjs 7749`
   (run it ONCE, after the last re-chunk, before translating). You are authorised to run these two for this work only.
   Set/confirm the coverage entry in `data/plate-notes/coverage.json` as the 7790/7792 entries are (tier 3 / "full" with
   `notes_recovered` / `notes_placed` counts; "none recovered" entries if zero).
3. **Translate** to `src/english/7749/0000.md` (frontmatter verbatim; every `⟦p⟧`; an `⟦s⟧` per English sentence, merged or
   repeated ids as needed; negation fidelity 7a; one English rendering per technical term, set in a glossary at the head of the
   cruces; em-dashes rare; a `[nt: …]` opposite every `[cn:]`).
4. **Collate while you translate** (4a″): our Latin against the plate, word by word, both pages. Fire `[sic:]`/`[var:]`/`[d:]`
   only on a column you read in this stint; a printing defect of OUR copy that the TEI does not share is neither (A1/A2's
   1224B `a iis` is the example); a TEI digitization fault is listed in your report as a proposed patch for
   `data/tei-patches/7749.json` (shape: read `scripts/chunk-work.mjs`), which you MAY write and then re-chunk and re-stamp
   BEFORE translating (never after: re-chunking erases the markers and the injected notes' placement).
5. **Cruces** to `src/english/7749/cruces.md`, including your own polarity read of your chunk (name the negations checked).
6. **Plate reads**: write your entry for work key `7749` to the stint file `data/briefs/7749-PLATE-READS.json` in the shape of
   `data/briefs/7790-7792-PLATE-READS-tr.json` (top-level key = idno; fields `series`, `volume`, `scan`, `page_map`, `reads[]`
   with page, from, to, depth, date, corners_checked, found). NOT `data/plate-reads.json` itself.
7. `node scripts/verify-english.mjs 7749` must pass.

## Do NOT
Edit anything outside the files named above; build the site; set `englishState`; touch the author bio (the `Boetius` entry
exists); deploy or push; delegate. Never write a reading, a note or a key you did not see. One page through the image reader at
a time; stop at the first failed read and say so.

## Report (exact, short)
Per page: corners read; notes found by layer; the injector dry-run result; chunk/anchor commands run and their output; verify
result; every marker fired with the column and plate read behind it; proposed TEI patches; cruces count; what you could NOT
read; tokens used if visible. If the work has any attribution note on the plate, quote it exactly.
