# SETUP, C3 = 11526 Richard of St Victor, Adnotationes mysticae in Psalmos, PL 196 265D-404D

Status 2026-12-25. First pass finished except what is listed under NOT DONE. No translation, stamping, commit, push, deploy or paid API; no sub-agents. No English translation or modern edition opened.

## What stands where
- Latin chunks: src/latin/11526/0000-0048.md (49 chunks, target 1220, 56,521 words conserved, 595 column marks, 271 notes). Validation OK.
- data/tei-patches/11526.json (26 patches, built by tools/build_patch11526.py), words 56,569 -> 56,573 (+4: the title).
- Not stamped. data/volumes.json restored from the backup after the chunker run (md5 7507b16e...).
- data/plate-notes/coverage.json: 11526 entry "spot" (no foot notes seen; 0 notes recovered). No data/plate-notes/11526.tsv, no data/plate-figures/11526.tsv (none exist).
- CHUNKS.tsv, STINTS.tsv (S67-S75), FLAGS.tsv (all rows), FLAGS-S67..S75.tsv (open, V and crux rows by stint), CENSUS*.tsv/.md, ATTRIBUTION.md, PAGE-MAP.tsv, FOOT-INVENTORY.tsv, PASS-LOG.md.

## Structure
Main title (new patch): MYSTICAE ADNOTATIONES IN PSALMOS. (plate, 265D, bold). No prologue, no list of chapters, no small heads or numbers anywhere. 26 pieces + EXPOSITIO CANTICI HABACUC, each under a centred head "ADNOTATIO IN PSALMUM X." The plate keeps the TEI order: II, XXX, XXV, XXVIII, XL, XLIV, LXXIV, LXXX, LXXX, LXXXIV, XCVIII, CIV, CXIII, CXVII, CXVIII x3, CXXI, CXXXIV x2, CXXXVIII, CXXXVI, CXXXIX, CXLIII, LXXI, XC, Habacuc. Pieces begin mid-column under a full-width head, so anchors step back and repeat after a head. Lemma set in italic, locator in italic parentheses.

## RULINGs
1. Title is a plain `<head>` in a section of its own, with anchor 0265D (as C1).
2. The 22 bare page anchors <pb n="NNNN"/> between head and text were removed; the lettered anchor beside the text stays. 0343 and 0379 corrected to 0343A, 0379C (CXVII, CXLIII start in those bands).
3. The head "XXX" over the piece on Ps IV is Migne's own misprint (lemma Ps 4:9; closing locator "(Psal. IV)"). Kept as printed; chunk head says XXX. The translator should note it in the heading, not change it.
4. Fifteen locators that do not fit their verse (CENSUS.md) are Migne's: no patch, no [sic:] without a plate read.
5. "requiescum" in the lemma of Ps XXX is printed on the plate (read at 300 dpi): leave, mark as Migne's if the translator uses [sic:] after the plate gate.
6. "nonnisi" (13 times) stands as one word; at 0345D it is split by the column break (non-|nisi) and the TEI is right.
7. The closing bracket "intelligentiam.]" at 274A prints on s262 with no opening bracket anywhere: left as is, listed here as a crux.
8. Reprint-only variants (9 V rows) are not patched. F192 0303A "cuncutitur" is a crux (s262 not clearly concutitur): TEI stands.
9. One letter patch: 0377B meus -> mens (s262 enlarged shows "natione mens in turpem").
10. Stints cross annotations where an annotation is longer than a stint (Ps XXVIII is 14,800 words, S68-S70); the stint file names each cut.

## NOT DONE (plainly)
- The line-by-line pass by eye of cols 265-305 was NOT completed: 267 compared against printed TEI lines; 269, 271, 275 viewed whole but not compared; the rest of 265-305 only by machine comparison. Cols 306-404 not read by eye line by line either (the brief left them to a second agent).
- 281 of 668 sweep flags were not viewed (s262 OCR = TEI, two reprints differ). They are listed OPEN in FLAGS-S67..S75.
- Foot notes: foot strips only at low resolution; a mid-page note could be missed (coverage "spot", not "full").
- Scripture: the plate print of the 15 misfitting locators confirmed by OCR only (except Ps XX); lemma-verse census matches whole lemmas, not Richard's wording variants beyond the lemma.
- Stints run to about 7,100 words in S72-S75 (the chunks are large near the head boundaries); S67 is 4,205.
- Authorship of the pieces separately (see ATTRIBUTION.md) not tested.
