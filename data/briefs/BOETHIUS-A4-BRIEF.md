# Brief: Boethius A4 *Confessio fidei* (text 7779, work 2786), PL 64.1333A–1338C, one stint, start to finish

You are an Opus agent. This is the second single-stint run of the Boethius queue (A3's brief, `data/briefs/BOETHIUS-A3-BRIEF.md`, is the template and A3 `7749` (src/english/7749/, data/tei-patches/7749.json) the finished precedent): notes, re-chunk, sentence anchors,
translation, inline plate read, verify, all in ONE pass (the runbook measured splitting at +57%). 1,922 Latin words, 1 chunk (already chunked once: re-chunk after the notes).
Read, in this order: `CLAUDE.md` (sections: Migne's conjecture notes, the asterisk/letter layer, "A volume has more than one
scan", "bias to exhaustiveness"), `translation-runbook.md` (agent prompt template, steps 1a, 1a′, 2, 3, 4, 4a, 4a″, 4b),
`translation-style.md` (frozen; follow exactly), the anchor pair `src/latin/9741/0000.md` + `src/english/9741/0000.md`, and
for a finished precedent of THIS pipeline on PL 64: `data/plate-notes/7792.tsv`, `src/latin/7792/0000.md` (injected
`[cn: a | …]`), `src/english/7792/0000.md` (the matching `[nt: …]` for every `[cn:]`, including bare codex readings: the
verifier demands one per letter-keyed note), and `src/english/7792/cruces.md` (its glossary and crux style).

## The work
Our TEI title is *Confessio fidei*, but the plate's own head (seen at p684) reads **"AN. MANL. SEV. BOETII / *BREVIS FIDEI
CHRISTIANAE COMPLEXIO*"** with an ASTERISK footnote at the foot of p684 beginning "Opusculum hoc, quod nunc primum publici juris
facimus, Boetii esse…" (Migne's argument that it is Boethius's). This is the tractate known as *Opuscula sacra* VI. Recover that
note in full (letter/asterisk layer, `[cn: * | …]` with an English `[nt:]`), and **report both titles**: the head as printed
and our TEI's; do NOT retitle anything (the work title on the site comes from our records; Wilson decides). Anything the plate
says about authorship, quote exactly. Chunk `src/latin/7779/0000.md` exists (22 column marks, 0 notes, no anchors).
Also read the header of the work on p684 closely: it begins mid-page under the tail of the previous work (cols 1333A–B), so the
division falls mid-page where Migne sets notes mid-page.

## The scan
`raw/scans/pl064/pl064.pdf` (archive.org `patrologiaecurs16goog`, PL 64). ⚠ **THE PAGE MAP DRIFTS in this copy** (A1/A2 at cols
1217–1224 used `(col + 15)/2`; at col 1313 it is already `(col + 35)/2`: the scan carries extra leaves between). **Calibrated
2026-12-02 against the printed corners: p674 = cols 1313/1314; p684 = cols 1333/1334 (so `(col + 35)/2` here).** Your pages:
**684 (1333/1334), 685 (1335/1336), 686 (1337/1338)**; verify the printed corners of EVERY page first, and look at 687 to confirm
the work ends in 1338C and what follows. Render with `pdftoppm -f P -l P -r 300 -png raw/scans/pl064/pl064.pdf <scratch>/pNNN`;
scratch dir `/private/tmp/claude-501/-Users-wilsonpruitt/5ad90f6e-53cf-4e38-8366-18cbe6a459ff/scratchpad/a4-agent/`.
⚠ This copy clipped p618's left edge in A1/A2 (a second printing, `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, page =
(col − 13)/2, calibrated there for cols 1217–1224; RE-CALIBRATE at the corners for these columns before use) is available if
any of your pages is clipped. Never guess a clipped letter.

## Do, in order
1. **Read both pages in full at the plate** (corner numbers FIRST; columns in strips, then the full-width foot). Recover EVERY
   foot-of-page note (letters, numbers or marks) to `data/plate-notes/7779.tsv` in the format of `7792.tsv`. A checked zero is a
   real result: then set coverage and say so. Test with `node scripts/inject-plate-notes.mjs 7779 --dry-run`; every row must be
   placed, none skipped.
2. **Re-chunk**: `node scripts/chunk-work.mjs 7779` (it injects the notes last), then `node scripts/mark-sentences.mjs 7779`
   (run it ONCE, after the last re-chunk, before translating). You are authorised to run these two for this work only.
   Set/confirm the coverage entry in `data/plate-notes/coverage.json` as the 7790/7792 entries are (tier 3 / "full" with
   `notes_recovered` / `notes_placed` counts; "none recovered" entries if zero).
3. **Translate** to `src/english/7779/0000.md` (frontmatter verbatim; every `⟦p⟧`; an `⟦s⟧` per English sentence, merged or
   repeated ids as needed; negation fidelity 7a; one English rendering per technical term, set in a glossary at the head of the
   cruces; em-dashes rare; a `[nt: …]` opposite every `[cn:]`).
4. **Collate while you translate** (4a″): our Latin against the plate, word by word, both pages. Fire `[sic:]`/`[var:]`/`[d:]`
   only on a column you read in this stint; a printing defect of OUR copy that the TEI does not share is neither (A1/A2's
   1224B `a iis` is the example); a TEI digitization fault is listed in your report as a proposed patch for
   `data/tei-patches/7779.json` (shape: read `scripts/chunk-work.mjs`), which you MAY write and then re-chunk and re-stamp
   BEFORE translating (never after: re-chunking erases the markers and the injected notes' placement).
5. **Cruces** to `src/english/7779/cruces.md`, including your own polarity read of your chunk (name the negations checked).
6. **Plate reads**: write your entry for work key `7779` to the stint file `data/briefs/7779-PLATE-READS.json` in the shape of
   `data/briefs/7790-7792-PLATE-READS-tr.json` (top-level key = idno; fields `series`, `volume`, `scan`, `page_map`, `reads[]`
   with page, from, to, depth, date, corners_checked, found). NOT `data/plate-reads.json` itself.
7. `node scripts/verify-english.mjs 7779` must pass.

## Do NOT
Edit anything outside the files named above; build the site; set `englishState`; touch the author bio (the `Boetius` entry
exists); deploy or push; delegate. Never write a reading, a note or a key you did not see. One page through the image reader at
a time; stop at the first failed read and say so.

## Report (exact, short)
Per page: corners read; notes found by layer; the injector dry-run result; chunk/anchor commands run and their output; verify
result; every marker fired with the column and plate read behind it; proposed TEI patches; cruces count; what you could NOT
read; tokens used if visible. If the work has any attribution note on the plate, quote it exactly.
