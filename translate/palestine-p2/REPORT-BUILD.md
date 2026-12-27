# REPORT-BUILD (Pandect, local build, 2026-12-27)

Built locally, nothing committed, pushed or deployed. Page: site/pg/89/pandectes/index.html (2,129,738 bytes, 215 column blocks, one page, same as the other long PG works; the largest existing page, quaestiones-ad-thalassium, is 2.53 MB and is also undivided). Not rendered in a browser: I did not look at phone or desktop width.

Chain run, all clean: kt-to-site (45 chunks, 3,131 cruces), mark-sentences (694 paras, 4,380 sentences), align-sentences --write (694/694 sentence-level), verify-english-pg OK, plate-gate OK (215 reads, 0 markers), build-work-page-pg, index-work-pg (215 columns, 3,131 cruces), scan-raw-markers clean.

## Greek (counts)
- Chunk-range lines 11,201: kept 10,719, dropped 275 (each listed with its text in translate/palestine-p2/verify/GREEK-DROPS.tsv), blank trailing lines 207, neither 0, both 0. The 5 shared boundary lines (754:9, 763:35, 819:39, 834:37, 884:7) are each kept once or dropped once.
- Site Greek (78,760 tokens) equals the token sequence the tables intend, exactly. Checked/ vs site: 125 insert, 89 delete, 150 replace blocks, in verify/GREEK-CHECK-DIFF.tsv. Deletes are only band letters, note letters and junk (e.g. "ἐν- or", "ο, x", "P."). Inserts are the 131 heading numerals and two moved doxologies (Ἀμήν at 819/884).
- 130 homily headings + Prologue + Exomologesis, each its own paragraph with number (123 keeps ΡΚΒʹ as printed). Greek paragraphs 694 = English paragraphs 694.
- Bands: 844 placed, equal to English per column and letter. 172 sit on a letter read from the OCR; 624 are ESTIMATES from the English (by sentence alignment), 8 clamped to the English page. The 844 includes one band repeated at a chunk boundary (1577 A). Paragraph breaks inside Greek lines (348, 21 of them inside a Greek sentence) are likewise an estimate, not Migne's.
- Latin letters in Greek: 25 fixes, none remain (Αμήv, ὑπόκεινταν, καγὰραφρονῶν, αi̓ῶναs, λήψεταt, Mακάριοι etc.; list in ap-tables.py FIXES). Where the plate was viewed: 777, 782, 812(not the line), 832, 848, 858, 859, 866, 909, 923, 928; the rest by context only.
- 22 run-together words split by lexicon + 12 by hand.

## Notes
- 3,131 of 3,131 cruces entries in src/english/antiochus-pandectes/cruces.md (S, T, "Migne:" 71 counted). 148 print-error (M) rows in the table (written by kt-apply; untouched). 25 `[UNCERTAIN` rows: appended by new scripts/ap-cruces-extra.py (run after kt-to-site, before the build; it is idempotent).

## Registry / scripts
- scripts/ap-tables.py (new), scripts/ap-cruces-extra.py (new). Shared: scripts/kt-to-site.py gained one additive CONF entry `antiochus-pandectes`; nothing else changed. data/pg-works.json (entry added, no englishState), data/work-about.json (pg:antiochus-pandectes from ABOUT-RAW.md), data/plate-reads.json (215 pages 720-934). Backups in the scratchpad p2-build/.
- Regression after the shared change: letter .txt identical to the baseline; letter .json differs only in "generated" date; letter, Dionysius de divinis nominibus and Sophronius orationes .html differ from their old builds only by two template lines (nav "Schools" became "Authors", plus the shelves.js script), because build-work-page-pg.mjs and chrome were edited at 10:17 today by another session. Not caused by this work; I could not rebuild with the old template to prove it.

## Not done / not checked
- The lexicon scan was weak (raw/greek-lexicon.tsv lacks many forms: 1,530 unseen). I read the top 300 only against context, not against crops. 7 run-together tokens named in ap-tables.py MANUAL were not found; "Ἐξ ήκοντά" (720:25-26) is probably Ἑξήκοντα, unfixed.
- 812:24 ("ἐν- or ἀν-" reduced to "ἀν-") and 928:53 (Πνεύματι) were set from context, the crop was clipped.
- Numeral 90 prints Ϟ in my headings; Ϙ vs Ϟ not looked at on the plate.
- cruces.md and the "Readings checked" paragraph carry fixed wording of the shared script (dates 2026-10-27 / 2026-11-06, Combefis-style narrative): check it before shipping.
- Palestine page and schools map: not touched. They need a link to /pg/89/pandectes/ and the "New" badge entry.
- build-cruces (the cruces page itself) was not run (outside the chain).
