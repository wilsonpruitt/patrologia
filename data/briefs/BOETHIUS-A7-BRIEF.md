# Brief: Boethius A7 *De diffinitione* (text 7782, work 2789), PL 64.891B–910C, THREE sequential stints

8,104 Latin words (dry chunk). A treatise on definition and its fifteen kinds, printed by Migne among the logical works of Boethius
(running head *AN. MANL. SEV. BOETII*); modern scholarship gives it to Marius Victorinus. **Do not name an author but Migne's heading**
(the cruces may say "attributed by modern scholars to Marius Victorinus" once, in CONVENTIONS, with no claim beyond that).
Pipeline = the A5/A6 pipeline: read `data/briefs/BOETHIUS-A6-BRIEF.md` (the most recent multi-stint template; its "Do NOT" list and
Report format apply), `data/briefs/BOETHIUS-A5-BRIEF.md`, `CLAUDE.md` (sections: conjecture notes, the asterisk/letter layer, second
witnesses, exhaustiveness), `translation-runbook.md` (agent template, 1a, 1a′, 2–4b), `translation-style.md` (frozen; read E11 as
extended to PL 63/64 on 2026-12-02), the anchor pair `src/latin/9741/0000.md` + `src/english/9741/0000.md`, and the PL precedents
`src/english/7792/`, `7749/`, `7745/`, `7783/` (glossary + cruces shape; `[nt:]` opposite every `[cn:]`).

## The scan, and the PAGE MAP (calibrated 2026-12-02 by the orchestrator at the printed corners)
`raw/scans/pl064/pl064.pdf`. **PDF page = (column + 11)/2 for this work** (NOT the (col + 15)/2 of A6 at cols 1223–1238: the map
drifts). Read: p451 = cols 891/892, p453 = 895/896, p460 = 909/910 (running head there already *TOPICORUM ARISTOTELIS INTERPRETATIO*,
the next work, which begins in col. 910C or 909). Pages: **451 (from 891B), 452, 453, 454, 455, 456, 457, 458, 459, 460 (to 910C)**.
Read the PRINTED corners of EVERY page first anyway. Render `pdftoppm -f P -l P -r 300 -png raw/scans/pl064/pl064.pdf <scratch>/pNNN`;
scratch under `/private/tmp/claude-501/-Users-wilsonpruitt/5ad90f6e-53cf-4e38-8366-18cbe6a459ff/scratchpad/a7-<stint>/`.
Second printing of PL 64: `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`; at cols 1223–1238 it was page = (col − 13)/2, which
will NOT hold here: calibrate at its corners before use. A6 found the two printings to be DIFFERENT SETTINGS: collate a difference
against both before calling it Migne's. **E11 (extended to PL 64):** where the TEI's reading does not construe and one printing prints
a reading that does, the English follows the construing printing and the TEI is patched toward it (`data/tei-patches/7782.json`, `why`
naming both printings and pages); no `[sic:]`/`[var:]` for a printing difference; the crux records the other printing.

## ⚠⚠ THE TEI HAS FOUR PARAGRAPHS FOR 8,100 WORDS (new to this queue; STINT 1 fixes it before anything else)
`node scripts/chunk-work.mjs 7782 --out <scratch>/dry` gives ONE chunk of 8,104 words (the chunker splits a long unit only at
paragraph breaks). Migne's plate surely sets many more paragraphs (indented first lines). Stint 1:
1. Reads all ten pages and records EVERY paragraph break the plate sets (an indented first line, or a new line after a short last
   line), with column and the first words of the new paragraph.
2. Writes each break as a TEI patch in `data/tei-patches/7782.json` (`find` = a unique string spanning the break, `replace` = the same
   with `</p>\n<p>` inserted; narrow `find` if it would cross a `<pb/>` or a line break awkwardly; `why`: "paragraph break the plate
   sets at col. NNNx, p. PPP; the TEI runs it on"). This is a digitization fault (the TEI lost Migne's layout), so it is patched.
   Do NOT invent breaks the plate does not set; if the plate itself runs on for pages, say so and let the chunk sizes fall where
   they fall (the chunker's `--max` default is 1,600 words; a single printed paragraph larger than that stays whole, and you report it).
3. Only then chunks (below) and reports the chunk table (number, words, columns).

## Greek
The TEI carries Greek words in `<foreign xml:lang="greek">` (e.g. *οὐσιώδης*, *ἐννοηματικὴ*, *ποιότης*, *ἐτυμολογίαν*), some with
broken accents (*ούσιῶδης*, *έτυμολογίαν*). Read every Greek word at the plate; patch the TEI to what Migne prints where the TEI
differs (a digitization fault; accent and breathing included); the English renders the Greek as the Latin uses it (a gloss of a term:
keep the Greek in italics with the English the Latin itself gives; do not translate a Greek word the Latin does not).

## STINT 1 (A7a): paragraphs, notes, Greek, chunk, glossary, first third
1. Read ALL TEN pages (451–460) in full at the plate: corners; every paragraph break (above); every foot note (letters, numbers,
   asterisks, marks) → `data/plate-notes/7782.tsv` (format of `7792.tsv`; dry-run `node scripts/inject-plate-notes.mjs 7782 --dry-run`,
   every row placed); every Greek word; any figure or table (expect none; the fifteen kinds may be printed as a list). A checked zero
   is a real result.
2. `data/tei-patches/7782.json`: the paragraph breaks, the Greek, and any other digitization fault you found on the pages you collate.
3. `node scripts/chunk-work.mjs 7782` (applies the patches, injects the notes), then `node scripts/mark-sentences.mjs 7782` ONCE, before
   translating (you are authorised for these two on this work; never re-run mark-sentences afterwards). Update the `7782` entry in
   `data/plate-notes/coverage.json` (tier 3 / "full" with `notes_recovered`/`notes_placed`).
4. Translate the chunks that cover **roughly the first third of the words** (your call on the boundary, at a chunk boundary; say which)
   to `src/english/7782/NNNN.md`, collating those columns word by word at the plate while you translate; `[nt:]` opposite every `[cn:]`.
5. `src/english/7782/cruces.md`: a WHOLE-WORK GLOSSARY at its head (read ahead in all the Latin: *definitio/diffinitio, genus,
   species, differentia, proprium, accidens, substantia, substantialis, nota, notio, imaginaria, descriptio*, the fifteen kinds'
   names, one English rendering each, so stints 2–3 inherit it), a CONVENTIONS section (attribution sentence; how the fifteen kinds
   are named; Greek; the *diffinitio*/*definitio* spellings as printed), then your chunks' cruces and your own polarity read.
6. Stint-scoped plate reads `data/briefs/7782-PLATE-READS-a.json` (shape of `data/briefs/7745-PLATE-READS-a.json`, top key `7782`;
   the pages you collated depth "full", the rest depth "read").
7. `verify-english 7782` is expected to FAIL only on the missing later chunks; report the exact output.

## STINT 2 (A7b) and STINT 3 (A7c) (launched one after another, after stint 1 reports)
Each reads the glossary, conventions and all earlier cruces FIRST and keeps them; translates the chunks the orchestrator assigns;
collates those columns at the plate (pages per the map above); appends to `cruces.md` under "Stint 2 (chunks …)" / "Stint 3 (chunks …)";
writes `data/briefs/7782-PLATE-READS-b.json` / `-c.json`. Stints 2–3 may NOT re-chunk or re-stamp: a TEI fault found later goes in the
crux and in `data/briefs/7782-PENDING-TEI-PATCHES.md`, and the English renders the plate. Stint 3 passes `verify-english 7782` for the
whole work.

## Do NOT (all stints)
Edit outside the files named; build the site; set `englishState`; touch the author bio or `data/work-about.json`; touch
`data/plate-reads.json` (never re-serialize it) or `data/pl-verse.json`; deploy or push; delegate. Never write a note, reading, break or
key you did not see; one page through the image reader at a time; stop at the first failed read and say so.

## Report (exact, short)
Corners read per page; paragraph breaks found (count, and any printed paragraph over 1,600 words); notes by layer; Greek patched; dry-run
result; commands run and output; the chunk table; which chunks you translated; verify result; every marker fired with the plate read
behind it; any two-printings differences; cruces count; what you could NOT read; tokens if visible.
