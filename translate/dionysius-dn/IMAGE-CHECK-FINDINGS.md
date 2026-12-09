# Image-check findings: De divinis nominibus (PG 3, 2026-12-09)

English prose was NOT changed. This lists every place where the English (text or T/S note) must change, or be re-worded, because of a plate verdict. Plate = Migne's page at 600 dpi (leaf swap of DN 2 handled: pdf 320, 322, 321, 324, 323, 325). Sorted by weight, sense-changing first. "OCR table" verdict text was updated in place in dn-001 ... dn-022.en.md (rows only).

## Counts (IMAGE-CHECK.tsv, 1,581 rows, every row once)
- OCR tables (731 rows): R 579, ? 82, P 60, M 10.
- DOUBTS.tsv inside the spans (850 rows): P 673, R 172, ? 3, M 2.
- Verdicts: R = our correction right; P = plate prints what Kraken read; M = Migne misprint; ? = unreadable at this resolution. An R is a reading, not proof; where the plate form differs from our correction the row carries plate=FORM and kt-apply applied that.

## A. Sense-changing: the English must change or be re-checked
1. **p0297.10 (dn-002)**: plate prints αὐτῆς, not αὐτός. Sentence: «αὐτῆς καθόλου ἄληπτος», the Godhead/providence feminine, not "he himself". Any English that renders a masculine/emphatic "he" here must go back to "it (the Godhead) is wholly beyond grasp". Note dn-002 [^5] (Col. 1:17, "pronouns feminine") already agrees; check the main text.
2. **p0353.49 (dn-007)**: plate prints ἵνα, not ἕνα. T [^6] in dn-007 already follows Calfa's ἵνα: confirmed by the plate; reword [^6] from "Calfa reads" to "the plate prints" (the machine's ἕνα was a Kraken misread).
3. **p0355.11 (dn-008)**: plate prints ἱερωτικάς (verdict P, not a misreading). T [^5] says "the machine reads ἱερωτικάς, which is not a word; read ἐρωτικάς". The Greek is Migne's print: reword to "Migne prints ἱερωτικάς (plate), a non-word; the English follows ἐρωτικάς, 'of eros'", i.e. an editor's emendation of the PRINT, not of the OCR. Sense unchanged, status changed.
4. **p0435.27 (dn-016)**: plate prints οἴσεται (P). T [^16] already says "Our Greek prints οἴσεται ... the English reads 'will know' (εἴσεται)". Correct as stands, but the claim becomes "the plate prints οἴσεται" (Migne's), not "our Greek": the machine did not err. Keep the note, name it as Migne's misprint (listed in verify/PRINT-ERRORS only if the coordinator wants it so: it is a P here, a possible misprint, not marked M).
5. **p0365.41 (dn-011)**: plate prints ἢ with no iota subscript (P). «Οἶδεν ὁ Θεὸς τὸ κακὸν ἢ ἀγαθὸν»: "does God know evil or good"; any English built on ᾗ ("in so far as", "by which") must go back to "or". Check dn-011 English at this clause.
6. **p0476.23 (dn-020)**: plate prints οὐχ ἂν, not οὖκ/οὐκ ἂν. Same sense ("would not"), but the apparatus must name οὐχ ἂν; the Greek is corrected in checked/.
7. **p0491.42 (dn-022)**: plate prints οὐχ before the call numeral 67 (the OCR οὐκο = οὐχ + the numeral). The table row said οὐκ; the doubts row οὐχ; the plate (doubts) wins and checked/ now reads οὐχ. Sense same.
8. **p0294.06 (dn-001)**: plate prints ἀγνωσία with NO iota subscript (the ³ is a call numeral). The English or a note that assumes a dative ἀγνωσίᾳ ("in unknowing", construed with αὐτῇ) is wrong: the form is the nominative/accusative ἀγνωσία; re-parse the clause «τὸν νοῦν καὶ οὐσίαν αὐτῆς ὑπερουσιότητος ἀγνωσία, αὐτῇ ...».
9. **p0351.40 / p0352.02 (dn-007)**: the parenthesis opens at p0351.40 («(ὅθεν καὶ κάλλος λέγεται») and CLOSES at p0351.40 after λέγεται, not at p0352.02 ἑαυτοῦ (that is a call numeral ⁹). If the English parenthesis runs to ἑαυτοῦ, shorten it to "(whence it is also called κάλλος)".
10. **p0429.11 (dn-015)**: no closing parenthesis after φύσιν (call numeral ⁹⁸). The OCR table's «φύσιν)» was wrong; the English must not close a parenthesis there.
11. **p0408.11 (dn-013)**: the closing parenthesis after ἕνωσιν is present (after the call numeral): «(ὑπεραῖρον τὴν ἕνωσιν) ἀλλὰ τὴν οὐσιοποιὸν». Check the English parenthesis closes before "but".
12. **p0489.40 (dn-022)**: plate prints πρὸς (not πρό): «ἀλλὰ πρὸς παντὸς ἑνὸς καὶ πλήθους» "but is before/from every one and multitude" - keep the "from, by" reading; a "before" reading is NOT supported.
13. **p0458.40 (dn-018)**: plate prints ἐλικοειδές / ἑλικοειδές with the κ (breathing unresolved); the English "spiral/helical" is right; the Greek is ἑλικοειδὲς.

## B. Migne misprints and printed oddities the English notes should name (verify/PRINT-ERRORS.tsv, 13 rows)
p0296.10 ὑποοτάσεων for ὑποστάσεων; p0296.26 μεριοτῶν for μεριστῶν; p0320.29 οὐδεμιάς (acute, for -ᾶς); p0348.45 τἀγ‘θοῦ (α lost); p0352.16 πᾶσον for πᾶσαν; **p0429.16 ξωοῖ for ζωοῖ** (the plate prints ξ; ζῇ on the same line has the ζ; the English reads "gives life": keep; add a T note, deferred from the apparatus agent); p0437.02 ωορᾶς for φορᾶς (low confidence); **p0469.35 ἄφθαστα for ἄφθαρτα** ("imperishable": English fine, add a note); p0476.07 ἐσγάταις for ἐσχάταις; p0490.12 ἔστα. for ἔσται; p0491.04 Θὐδεμία for Οὐδεμία (low confidence); p0357.09 (the plate reads φύσικὸν/ἑνωτικήν: see the table row); p0433.14 λόγοο for λόγου (plate and Calfa agree). In every case the Greek in checked/ keeps the PRINT; the English follows the corrected word.

## C. Plate readings that confirm what the English assumes (no change)
p0351.29 διαιρετέον (P: the plate prints it, not διαιρετέον a different form); p0319.45 διαιρέσεως (ι, not ε); p0356.09 οὐκ ἔτι (two words); p0348.26 προβεβλημένας. Ἀλλὰ (call numeral then full stop); p0362.12 μεθέξει (θ, moderate confidence).

## D. Unresolved (? at this resolution): English unaffected, listed for the editor
p0298.38 ᾖ/ᾗ (eta with breathing, circumflex, subscript stem; smooth vs rough unresolved; the English follows ὁ/ᾗ as the sense requires); p0320.44 διαλρί-/διακρί-; p0323.23 φησ(ὶν); p0326.01 Ἰησοῦς / δι᾿ (εἰς/εἷς unresolved); p0340.29 ὄντι; p0355.28 ἀληθὴς/ἀληθής; p0362.08; p0409.39. 82 table rows are `?`, mostly accents, breathings and points at this resolution: checked/ keeps the OCR form in each.

## E. kt-apply audit (once; do not re-run)
377 rows in verify/APPLIED.tsv: 348 applied, 1 applied~, 1 applied±1, 3 already, 7 doubt-same, 17 NOT FOUND (all line-break sites already hand-set in ruled/ before the run). The first trial (`--out`) damaged ~6 sites (p0348.26 «Ἀλλὰ» dropped, p0490.43/44, p0469.25/26, p0447.31/32, p0476.17, p0355.28): all fixed by hand in ruled/ first, so the real run lost nothing. After the real run: word count per line, checked/ vs ruled/: 0 lines lost a word (the only difference is p0429.3 «παρ ὰ» merged). A plate sample of the 72 letter-changing rows (72 of 72 checked at 600 dpi in four contact sheets) matched. Hand repairs after the run: 8 garbled lines (p0319.44 «Ο Sι  ἴσι», p0321.24, p0325.37, p0357.18, p0357.35, p0358.8, p0360.24, p0456.32) cleaned in ruled/ and checked/; p0491.42 οὐκο -> οὐχ; p0491.04, p0437.02, p0433.14, p0320.29 set to the plate form.

## F. Lost lines restored (verify/RESTORED-LINES.tsv)
p0429.26 «σαι.» (end of DN 6, ἀνυμνή-|σαι.), p0366.16 the whole line «ἀσθένεια καὶ ἔλλειψις τοῦ ἀγαθοῦ εἶναι.» (Kraken had «ἀσθένὶ ἔλλει»); p0323.25: the plate line is Latin (Cordier), the text file's Greek is OCR garbage, left in GREEK-DROPS.

## G. Bands (GREEK-BANDS.tsv, 268 rows, 0 strip_from mismatches against checked/)
15 rows re-matched after kt-apply stripped glued glyphs (p0293.10, p0298.1, p0349.1/.11, p0351.1, p0356.1, p0357.1, p0413.1, p0457.16, p0475.1, p0485.11, p0489.14, p0491.16 re-synced; p0434.13, p0457.28 cleared where the glued letter was already gone). p0492.01 band A is covered. 56 band-letter ±1 rows: inherently between lines (47 have an interpolated fraction .35-.65); the nearest-line assignment stands. GREEK-PATCHES: 22 rows; 12 `from` strings re-synced to checked/ (0 misses); 6 patches already identical to checked/ dropped.
