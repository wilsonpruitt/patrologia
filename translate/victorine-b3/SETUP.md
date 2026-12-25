# SETUP: Victorine tier B, third run, B12 Hugh of St Victor, De vanitate mundi (11084, PL 176 703B-740C), 2026-12-25 (Sonnet setup)

Nothing translated, committed, pushed or deployed; no API used; no sub-agents. `data/volumes.json` md5 7507b16e98475490864d7f2f2ae7e671 before and after (chunks not stamped).

## What was done
1. **Scans.** Corners read on all four copies at 703, 721, 739: b54 (1854, the control) p=(c+1)/2 = 352/361/370; u0176 (c+13)/2; u176 (c+17)/2; g05 (c+19)/2. PAGE-MAP.tsv. 300 dpi renders `raw/scans/victorine-b3/<copy>/c<odd>.png` (19 pages x 4).
2. **Pages whole width, by eye (b54, all 19 pages in half-page crops).** No foot notes, keys, asterisks, Forte conjectures or marginal variants anywhere; only Migne's inline `[ al. ...]` variants (kept in the TEI) and inline Scripture citations. FOOT-INVENTORY.tsv; `data/plate-notes/coverage.json`: 11084 "full", zero notes (no 11084.tsv needed). Work starts below the end of 11073 on col 703/704 (title block above LIBER PRIMUS missing in the TEI); it ends in col 740 right column (740C, "... non mutetur."), above a double rule and ERUDITIONIS DIDASCALICAE (another work).
3. **Letter check.** Four-copy tesseract sweep: 178 flags (FLAGS.tsv), ALL 178 crops looked at (26 contact sheets); 150 noise, 25 reprint-only printing variants (ours = b54, kept), 2 open (b54 damaged, ours construes), 1 patch. The line-by-line comparison of the whole text against b54 was done as the page-by-page read of every page together with the speaker-label check and the flag crops; I did NOT make a separate word-for-word second pass of all 19 pages. A dropped word that is in no flag could remain.
4. **Heads.** Title block restored (patch, col 0703): plain `<head>` DE VANITATE MUNDI ET RERUM TRANSEUNTIUM USU LIBRI QUATUOR, then the italic argument as a paragraph, then LIBER PRIMUS. Books II-IV as printed. TEI's `<div3><head>I.</head>` (two of them, 704 and 718) were speaker labels: repaired.
5. **Speakers.** TURNS-11084.tsv: 172 turns (every label checked on the plate image). Book I: D 48, I 48 (D opens). Book II: unlabelled opening, then D 24, I 23. Book III: A 11, R 10 (A opens). Book IV: unlabelled opening (R by the head), A 3, R 3 labelled (R 4 with the opening). The plate says: D = docens, I = interrogans (title argument); A = Anima, R = Ratio (Book III rubric, "ut ego interpretor"); the argument and the rubrics are an editor's voice (see ATTRIBUTION.md). 168 labels were set as their own paragraph by 155 layout patches (13 already opened a paragraph); text identity verified by script.
6. **Chunks.** 13 chunks (CHUNKS.tsv), 15,115 source words conserved, 49 notes, 155 col marks, not stamped. STINTS.tsv: S10 = 0000-0003 (4,823 w; Book I + first quarter of Book II), S11 = 0004-0008 (5,911 w; rest of II + III), S12 = 0009-0012 (4,571 w; Book IV). FLAGS-S10/S11/S12.tsv hold the open rows (13/16/8). Cuts fall between complete turns, except 0011|0012: the last R turn of Book IV (from 735D) runs to the end of the work and is cut between two of its paragraphs. The chunker cuts at every div, so Book I ends in an 82-word stub chunk (0002) and Book III in a 574-word chunk (0008).
7. **CENSUS.md** (+ CENSUS-SHARED.tsv): negatives per chunk, love words, Scripture vs Vulgate, shared runs, Book IV and III proper names. **ATTRIBUTION.md.**

## Patches (`data/tei-patches/11084.json`, 161 patches)
Title block; two `<div3><head>I.</head>` made turn paragraphs; 155 paragraph breaks before speaker labels; `loco rum` -> `locorum` (b54 and all reprints one word). Words lost: 0. Words added: 26 (title block, 9 + argument 17). Everything else is markup.

## RULINGs
- RULING 1 (title): the title block is one plain head with the four printed lines joined; the argument is an italic paragraph (not a head).
- RULING 2: the Book III and IV rubrics stay inside their `<head>` (as in the TEI; the plate sets them as a bold sub-line under LIBER TERTIUS./QUARTUS.).
- RULING 3: unlabelled openings of Book II and Book IV are NOT given a label; read as D and R (by sense and by the Book IV head).
- RULING 4: the double D. at 718C (D. Habitaculum ... Quid ergo parvulus facit? D. Non est sollicitus) is Migne's printing; not patched.
- RULING 5: 1854 printing followed; reprint-only variants kept out (25 rows in FLAGS.tsv).
- RULING 6: love words per the standing ruling: amor = love, dilectio = dilection, charitas = charity.

## Not done / watch
- Title argument spots: b54 prints a gap between D and I, (no copy shows what, if anything, stood there); all four copies print sianatos for signatos; typed `D I,` and `signatos` (FLAGS-S10 X01, X02). Check on a better copy if one is wanted.
- F073 and F144 are open (damaged b54, ours construes).
- `data/plate-reads.json` not updated.
