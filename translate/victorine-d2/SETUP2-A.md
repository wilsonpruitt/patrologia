# SETUP2-A (reader A, 90021, package A: S130-S133, chunks 0000-0021, cols 0633-0698A)

Done: every sheet 633..697 (33 sheets) read line by line, both columns, against src/latin/90021 and g135. Sheets 633-663 at native or near-native size (two half-crops per column); 665-679 as half-column crops at native size; 681-697 as two full-width half-sheet images at about 0.7 scale, with native-size zooms (box crops) wherever a letter was in doubt (0682B x2, 0682D, 0683B, 0684C, 0679D, 0697D, 0657B, 0651A, 0649B). g37 images were not viewed; its OCR column in the flag lists was used as the second witness. No tesseract run, no API, no agents, nothing shared edited.

Files (all in translate/victorine-d2/):
- tools/pass2-A.json: 14 patch rows, each tei_find and chunk_find tested to occur exactly once in raw/scans/victorine-d2/sweep-data/patched.xml (built by tools/mkslice.mjs after the present patches) and once in its chunk (script run 2026-12-26: all 14 give 1/1). Finds are multi-line where the TEI breaks the line (\n).
- FLAGS2-A.tsv: all 471 original rows have a verdict in an 8th column; 13 reader-added rows (type reader-added) record patches and variants the OCR never flagged.
- VARIANTS2-A.tsv: my share of VARIANTS.tsv (57 rows, cols 633-698) with verdicts. (The brief said 135; 57 rows fall in my columns.)
- PASS-LOG-A.md: per-sheet log.

Not done or weak (say so): (1) the 471 flag rows were not each zoomed; rows I did not name were judged on the half-scale line reading and carry "OK (read by eye)"; the OCR-agree non-word rows rest on that reading. (2) 0657B "Sphaerula" (print) vs ours Sphaerulae not confirmed enlarged. (3) 635 and 637 left crops clipped the first letters of some lines; the flag lists covered those lines. (4) Sheet 695/696 print is blurred; two or three words there rest on context. (5) Italic/quotation bounds were checked only where a difference showed; no separate pass. (6) Paragraph indents matched except where noted; none split. (7) The 1879 reprint has no 1854 witness here; every "print reads" is the reprint.
