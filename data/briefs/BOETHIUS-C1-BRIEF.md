# Brief: Boethius C1 *De divisione* (text 7784, work 2791), PL 64.875D–892A, TWO sequential stints

6,229 Latin words (dry chunk: ONE chunk of 6,230 words, 60 column marks, 0 notes). Boethius's treatise on division (of genus into
species, whole into parts, word into meanings, and division by accident), printed by Migne among the logical works (running head
*AN. MANL. SEV. BOETII*). Genuine Boethius by current scholarship; English exists (Magee 1998, with Latin), so the badge is "New":
do not touch the badge or any about text. Pipeline = the A7 pipeline: read `data/briefs/BOETHIUS-A7-BRIEF.md` (the template this
brief follows: its paragraph-break procedure, Greek rule, "Do NOT" list and Report format all apply, with 7784 for 7782),
`data/briefs/BOETHIUS-A6-BRIEF.md`, `CLAUDE.md` (sections: conjecture notes, the asterisk/letter layer, second witnesses,
exhaustiveness), `translation-runbook.md` (agent template, 1a, 1a′, 2–4b), `translation-style.md` (frozen; E11 as extended to
PL 63/64 on 2026-12-02), the anchor pair `src/latin/9741/0000.md` + `src/english/9741/0000.md`, and the PL precedents
`src/english/7782/` (closest: same volume, same logical register, same one-paragraph TEI problem) and `7780/`, `7786/` (Tier B
glossary for *substantia, accidens, genus, species, differentia*: inherit those renderings unless the sense here differs, and say so).

## The scan, and the PAGE MAPS (calibrated 2026-12-03 by the orchestrator at the printed corners)
`raw/scans/pl064/pl064.pdf`: **PDF page = (column + 11)/2** (same as A7). Read: p443 = cols 875/876, p451 = 891/892 (A7 *De
diffinitione* begins mid-p451 under its own heading; our work ends at 892A above it). Pages: **443 (from 875D), 444, 445, 446,
447, 448, 449, 450, 451 (to 892A)**. Read the printed corners of EVERY page first anyway.
Render `pdftoppm -f P -l P -r 300 -png raw/scans/pl064/pl064.pdf <scratch>/pNNN`; scratch under
`/private/tmp/claude-501/s/926854119007/scratchpad/c1-<stint>/`.
Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`: **page = (column − 9)/2** (p433 = cols 875/876; there the work's
heading falls at the foot of 875/876, a different setting from the first printing, where it sits higher). Calibrate its last page at
the corners before use (≈ p441/442). The two printings are DIFFERENT SETTINGS: collate a difference against both before calling it
Migne's. E11 applies exactly as in A7 (`data/tei-patches/7784.json`, `why` naming both printings and pages; no `[sic:]`/`[var:]` for
a printing difference; the crux records the other printing).

## ⚠ ONE CHUNK OF 6,230 WORDS: STINT 1 restores the plate's paragraphs first (A7 procedure, verbatim)
Record every paragraph break the plate sets (indented first line, or a new line after a short last line) with column and first words;
write each as a TEI patch (`</p>\n<p>` inserted, `why`: "paragraph break the plate sets at col. NNNx, p. PPP; the TEI runs it on").
Do not invent breaks; a single printed paragraph over 1,600 words stays whole and is reported. Then chunk.

## Greek
The TEI strips `<foreign>` tags (chunker warns; text kept). Read every Greek word at the plate; patch the TEI to what Migne prints
(accents and breathings included); the English renders Greek as the Latin uses it (A7 rule).

## STINT 1 (C1a): paragraphs, notes, Greek, chunk, glossary, first half
1. Read ALL NINE pages (443–451) in full at the plate: corners; every paragraph break; every foot note (letters, numbers, asterisks,
   marks) → `data/plate-notes/7784.tsv` (format of `7792.tsv`; dry-run `node scripts/inject-plate-notes.mjs 7784 --dry-run`, every
   row placed); every Greek word; any figure, diagram or table (division trees are possible: if one is printed, STOP and report its
   page and position; do not trace it, the orchestrator decides per the A8 figure machinery). A checked zero is a real result.
2. `data/tei-patches/7784.json`: the paragraph breaks, the Greek, and any other digitization fault on the pages you collate.
3. `node scripts/chunk-work.mjs 7784` (applies patches, injects notes), then `node scripts/mark-sentences.mjs 7784` ONCE, before
   translating (authorised for these two on this work; never re-run mark-sentences afterwards). Update `7784` in
   `data/plate-notes/coverage.json` (tier 3 / "full" with `notes_recovered`/`notes_placed`).
4. Translate the chunks covering **roughly the first half of the words** (your call, at a chunk boundary; say which) to
   `src/english/7784/NNNN.md`, collating those columns word by word at the plate as you translate; `[nt:]` opposite every `[cn:]`.
5. `src/english/7784/cruces.md`: a WHOLE-WORK GLOSSARY at its head (read ahead in all the Latin: *divisio, partitio, genus, species,
   differentia, proprium, accidens, totum, pars, vox, significatio, aequivocus, univocus, oppositio/opposita, contraria, privatio,
   habitus, affirmatio/negatio, secundum se / secundum accidens, Peripatetici*, the names of the kinds of division; one English
   rendering each), a CONVENTIONS section (Greek; the kinds of division as named; Porphyry/Andronicus/Plotinus as printed), then your
   chunks' cruces and your own polarity read.
6. Stint-scoped plate reads `data/briefs/7784-PLATE-READS-a.json` (shape of `data/briefs/7745-PLATE-READS-a.json`, top key `7784`;
   pages collated depth "full", the rest "read").
7. `verify-english 7784` is expected to FAIL only on the missing later chunks; report the exact output.

## STINT 2 (C1b) (launched after stint 1 reports)
Reads the glossary, conventions and all stint-1 cruces FIRST and keeps them; translates the remaining chunks; collates those columns
at the plate; appends to `cruces.md` under "Stint 2 (chunks …)"; writes `data/briefs/7784-PLATE-READS-b.json`. May NOT re-chunk or
re-stamp: a TEI fault found later goes in the crux and in `data/briefs/7784-PENDING-TEI-PATCHES.md`, and the English renders the
plate. Stint 2 passes `verify-english 7784` for the whole work.

## Then (orchestrator, as A7): blind polarity read (Opus, one agent), merge plate reads (splice as text, never re-serialize
`data/plate-reads.json`), DRAFT about text + RECENT line, `build-site.mjs 7784`, preflight. Nothing deployed or pushed without Wilson.

## Do NOT (all stints)
Edit outside the files named; build the site; set `englishState`; touch the author bio or `data/work-about.json`; touch
`data/plate-reads.json` or `data/pl-verse.json`; deploy or push; delegate. Never write a note, reading, break or key you did not see;
one page through the image reader at a time; stop at the first failed read and say so.

## Report (exact, short)
As A7: corners per page; paragraph breaks (count; any printed paragraph over 1,600 words); notes by layer; Greek patched; dry-run
result; commands and output; chunk table; chunks translated; verify result; every marker fired with the plate read behind it;
two-printings differences; cruces count; what you could NOT read; tokens if visible.
