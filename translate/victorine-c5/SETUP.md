# SETUP 11082 (De sacramentis), status: PARTIAL, handed back unfinished

## Done (files here)
- PAGE-MAP.tsv: b54 K=1 (corners read every ten columns 173-617: no shifted, repeated or missing sheet); u176 K=17, u0176 K=13, g05 K=19. Reprints = one impression.
- Renders: raw/scans/victorine-c5/b54 (all 223 sheets), u176 (all 223). b54 OCR complete; u176 OCR ~190/223 at last look (sweep-data/ocr).
- data/tei-patches/11082.json (82 patches, built by tools/mkpatches.py + tools/extra_patches.py): tables I and II rebuilt in plate order, CAPITULA heads moved before CAP. I of their part, book heads placed, PARS head merged with first chapter head, 4 sheet-top anchors moved before PARS heads, 4 paragraph splits at plate indents (PARSPLIT-REPORT.txt: only 4 of ~10 over-long paragraphs could be split from OCR indents; 5 still exceed 1,450 words: 404, 443, 499, 536, 564 and 401).
- Chunks: src/latin/11082, target 1300 / max 2500, 154 chunks, mean 1212, 20 under 700, max 3178 (one unsplit paragraph). CHUNKS.tsv, STINTS.tsv (PROVISIONAL, greedy: stints run 3,958-6,736 words; I.9 / II.8 whole not checked; S121 = front matter). data/volumes.json md5 verified unchanged.
- CENSUS-NEGATIVES, CENSUS-TERMS, CENSUS-AUTHORITIES, CENSUS-OPPONENTS .tsv (from the chunks; stem counts, not hand-checked).
- WERNER.tsv + WERNER-SUMMARY.txt: 1651 aligned runs of 8+ words (28k of our words); 26 spelling-only left out; 2136 differences listed, classes both-construe 1973, ours-non-word 64, his-non-word 73, both-odd 26. Unreviewed by eye; alignment is by 8-gram runs, so some rows are Werner's omissions/insertions.
- sweep-data/shared-raw.jsonl: raw 8+ word shared runs against every PL TEI (23k+ rows). NOT yet turned into CENSUS-SHARED.tsv / SHARED-ENGLISH.tsv.

## Deviations / known defects in the chunks
- Chunk 0002 opens with the tail of Table I (about 700 words) before the Prologue. Chunk 0049 holds the end of Book I and the Book II prologue + list. Both break "tables are chunks of their own" and "no stint holds both Books"; the chunker only breaks on size, a forced boundary is needed.
- Table II is its own chunk; Table I is 2,464 words in chunk 0001 plus the tail above.

## RULINGs proposed
1. Step-backs of the column marks at PARS heads are as printed (full-width head mid-sheet; read order upper-left, upper-right, head, lower-left, lower-right). Checked at 205/206, 371/372 and by head position on the OCR for all 30; four heads sit at the TOP of the sheet (217, 439, 525, 597) and are anchored before the head.
2. Duplicate band anchors at those sheets are as printed (confirmed at 205/206 only).
3. Plate non-word with a corrected TEI form is not patched (e.g. aeducit at 173); flag it.
4. "INCARTIONE" kept as printed. Table numerals as printed (Table II part 11 XIV twice, part 16 V x5).
5. Hebrew at 186A-C was dropped from our file; plate readings partially taken (see notes in the transcript), NOT patched, needs a Hebrew reader.

## NOT DONE
Step 2 line-by-line of cols 183-186 and tables vs plate beyond what is noted; Hebrew/Greek patches; stray/duplicate anchors check for all sheets; sweep diff run (sweep/run_sweep.py written, NOT run) and FLAGS.tsv, FLAGS2-A..F; LIST-VS-HEADS.tsv; NOTES-SORT.tsv and FOOT-INVENTORY.tsv (605 notes are all inline locators; foot notes not surveyed); coverage entry in data/plate-notes/coverage.json (spot check still owed); CENSUS-SCRIPTURE, CENSUS-SHARED, SHARED-ENGLISH, CENSUS-DOUBLES, quotation bounds; lost_lines.py run; ATTRIBUTION.md; PACKAGES.tsv.
