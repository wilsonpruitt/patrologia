# Brief: Boethius A5 *Ars geometriae et arithmeticae* (text 7745, work 2752), PL 63.1353A–1364D, TWO sequential stints

4,775 Latin words in 5 chunks (0000 1353A–1355A 960w; 0001 1355B–1357C 941w; 0002 1357D–1361B 1,355w; 0003 1361C–1362A
350w; 0004 1362B–1364D 1,185w). A pseudo-Boethian quadrivium primer (surveyors, rubrics, a table of abacus-counter names,
odd and even numbers). Migne prints it under Boethius's name: **do not name an author but Migne's heading**.
Pipeline = the A3/A4 pipeline: read `data/briefs/BOETHIUS-A4-BRIEF.md` (the template; its "Do, in order" steps and "Do NOT" list
apply, minus A4's specifics), `CLAUDE.md` (sections: conjecture notes, the asterisk/letter layer, second witnesses, exhaustiveness),
`translation-runbook.md` (agent template, 1a, 1a′, 2–4b), `translation-style.md` (frozen), the anchor pair
`src/latin/9741/0000.md` + `src/english/9741/0000.md`, and the PL precedents `src/english/7792/`, `src/english/7749/`,
`src/english/7779/` (glossary + cruces shape, `[nt:]` opposite every `[cn:]`).

## The scan, and the PAGE MAP (calibrated 2026-12-02; it drifts, so re-check at the corners)
`raw/scans/pl063/pl063.pdf` (archive.org `patrologiaecurs12goog`, PL 63, 741 pp). **p680 = cols 1349/1350** (the *Interpretatio
Euclidis Geometriae* lib. II, a DIFFERENT work with diagrams, 7xxx *Geometria*), so **PDF page = (column + 11)/2 here**
(A3 at cols 1075–1080 was `(col + 7)/2`: the scan carries extra leaves). Expected pages: **682 (1353/1354), 683 (1355/1356),
684 (1357/1358), 685 (1359/1360), 686 (1361/1362), 687 (1363/1364)**; the work starts at the head of col 1353 and ends in 1364D; look at
681 and 688 only to confirm bounds. Read the PRINTED corners of EVERY page first. Render `pdftoppm -f P -l P -r 300 -png
raw/scans/pl063/pl063.pdf <scratch>/pNNN`. Scratch dir under
`/private/tmp/claude-501/-Users-wilsonpruitt/5ad90f6e-53cf-4e38-8366-18cbe6a459ff/scratchpad/a5-<stint>/`. If a page is clipped or
worn, look for a clean second witness (`data/volumes.json` PL 063 links; check titles; modest effort); never guess a letter.

## ⚠ FIGURES AND TABLES (new to this queue; the TEI carries none of the drawings)
Migne prints diagrams (circles, polygons with numerals) and numeral tables in this work. Our Latin has only the running text.
Do NOT redraw or invent a figure. For EVERY figure or table the plate shows, in the cruces file: the column and position, what it
depicts (e.g. "decagon with sides marked G, 385"), any word or numeral printed inside it, and whether the TEI keeps it.
Printed words inside figures that are NOT in our Latin are recorded in the cruces and NOT added to the Latin. Numeral names
(*igin, andras, ormis…*, the abacus counters) and Roman numerals are kept exactly as the Latin prints them, with English glosses
only where the Latin itself glosses them. Report the figure inventory at the end so Wilson can decide if the page needs images.

## STINT 1 (A5a): notes, re-chunk, anchors, chunks 0000–0001
1. Read ALL SIX pages (682–687) in full at the plate: every foot note (letters, numbers, asterisks) → `data/plate-notes/7745.tsv`
   (format of `7792.tsv`; dry-run with `node scripts/inject-plate-notes.mjs 7745 --dry-run`, every row placed), and the figure
   inventory. A checked zero is a real result.
2. `node scripts/chunk-work.mjs 7745` (injects notes), then `node scripts/mark-sentences.mjs 7745` ONCE, before translating
   (you are authorised for these two on this work; do not re-run mark-sentences afterwards). Update the `7745` entry in
   `data/plate-notes/coverage.json` (tier 3 / "full", `notes_recovered`/`notes_placed`).
3. Translate chunks **0000 and 0001** to `src/english/7745/0000.md` and `0001.md`; collate cols 1353A–1357C (pages 682–684) against
   our Latin word by word while you translate; `[nt:]` opposite every `[cn:]`.
4. Write `src/english/7745/cruces.md` with: **a GLOSSARY at its head covering the whole work's vocabulary (read ahead in all five
   Latin chunks; the surveyor's terms, the abacus names, the arithmetic terms, one English word each) so stint 2 inherits it**;
   a CONVENTIONS section (figures, numerals, how bracket supplies are marked); and your chunks' cruces + polarity read.
5. Stint-scoped plate reads: `data/briefs/7745-PLATE-READS-a.json` (shape of `data/briefs/7790-7792-PLATE-READS-tr.json`, top key `7745`,
   reads for pages 682–684 depth "full"; pages 685–687 depth "read" if you only read them for notes and figures).
6. `node scripts/verify-english.mjs 7745` is expected to FAIL on missing chunks 0002–0004 until stint 2; check that chunks 0000–0001
   have no errors of their own. Report the exact output.

## STINT 2 (A5b): chunks 0002–0004 (launched after stint 1 reports)
Reads stint 1's glossary, conventions and cruces FIRST, keeps them (no new rendering of a glossed term), translates chunks 0002–0004
to `src/english/7745/0002.md`–`0004.md`, collates cols 1357D–1364D (pages 684–687) at the plate while translating, appends to
`cruces.md` under a heading "Stint 2 (chunks 0002–0004)", writes `data/briefs/7745-PLATE-READS-b.json`, and passes
`verify-english 7745` for the whole work.

## Do NOT (both stints)
Edit outside the files named; build the site; set `englishState`; touch the author bio; deploy or push; delegate. Never write a note,
reading, numeral or key you did not see; one page through the image reader at a time; stop at the first failed read and say so.

## Report (exact, short)
Corners read per page; notes by layer; dry-run result; commands run and output; figure inventory; verify result; every marker
fired with column and plate read; proposed TEI patches (write `data/tei-patches/7745.json` and re-chunk + re-stamp BEFORE
translating if you find a digitization fault; stint 1 only); cruces count; what you could NOT read; tokens if visible.
