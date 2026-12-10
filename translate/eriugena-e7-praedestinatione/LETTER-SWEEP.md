# LETTER-SWEEP, E7 (Eriugena, *De divina praedestinatione*, PL 122.347-440A, idno 9179)

Letter-level collation of `src/latin/9179/0000-0030.md` (31,995 tokens; no notes were injected; the chunker's `(cont.)` Monitum head dropped) against the archive plate (`patrologiaecurs113unkngoog`, leaf n = (odd col + 73)/2, n210-n256; upper half of n210 = 9176 and the lines of n256 after the VL rule = 9177 excluded) with the Google Princeton copy (`YkVOAAAAYAAJ`, `PA<odd col>`, 575 px) as second witness. Run 2026-12-09 (Sonnet). Detail rows in `LETTER-SWEEP.tsv`; proposed patches in `reports/SWEEP-PENDING-TEI-PATCHES.md`. Nothing in `src/`, `data/`, `scripts/` was touched; `data/tei-patches/9179.json` does not exist, so the patches are the first for this text. Floss's apparatus (VL, NOTAE, the Monitum notes (a)-(g)) was not collated and not transcribed: the crops stop at the VARIAE LECTIONES rule (n213: at the notes (a)-(g)).

## Method (read this before trusting a "no difference")
Same two-tier design as E8 (`../eriugena-versio-dionysii/LETTER-SWEEP.md`), with three E7 changes. Not a human-style read of every one of ~4,000 plate lines.
1. **Machine tier.** Each column (or the full-width Monitum page: n210 lower half, n211-n213, the top of n214) was cropped from the 4309x6684 leaf (body only, above the VL rule; n214 has a full-width Monitum block, a banner, then two columns; n256 only the first lines; gutters found per leaf, n256 set by hand) and OCR'd by six independent archive passes (Tesseract `lat` at native, 1.5x sharpened, binarised, 0.5x, 0.7x, plus Apple Vision) **and two passes on the Google copy** (Tesseract and Vision on the 4x-enlarged Google columns). **Added for E7: the Google passes.** The archive scan clips the right edge on most leaves, so the last word of nearly every right-column line is cut and no archive pass can reproduce it; without the Google passes about 1,750 clipped-edge tokens would have gone to the plate tier as unreadable. A token counts as **machine-confirmed** only if some pass reproduced it exactly (letters, and for tokens with punctuation, the punctuation signature too). Of 31,995 tokens: 28,760 (89.9%) were reproduced by an archive pass, 30,514 (95.4%) by any pass (1,754 only by Google). Not confirmed: 1,481 tokens (letters), 676 (letters confirmed, punctuation not), plus 115 rare forms one confusable letter from a frequent form (130 such forms, forced into the list whatever the OCR said; 15 were already unconfirmed): **2,272 flagged tokens on 2,363 plate lines in 474 strips**.
2. **Plate tier.** Every line holding a flagged token (and the next line when the flagged word is hyphen-broken) was read at the plate, native resolution, letter by letter against the TEI, punctuation included, with the Google copy consulted for every difference and every clipped line end. 474 strips read by 8 sub-agents (P1-P8, about 55-75 strips each, three at a time, separate contexts); the full-width Monitum strips came in two overlapping halves.
3. **Recall pass** (required, done). Every machine-confirmed token not already in a plate strip (29,723) was checked against `~/latin-lm/data/wordfreq.pkl` (123M words of clean Christian Latin; it contains 9179 itself, checked), forms folded (lower-case; u=v, i=j, ae/oe=e) **with 9179's own occurrences subtracted** so the work cannot vouch for itself. Rare = folded frequency <= 2. Rule exclusions: tokens under 3 letters never counted (3,819), Greek/Hebrew-script tokens (0 here: the Greek words are transliterated or were already flagged), then Roman numerals (0), ALL-CAPS sigla (0) and mid-sentence capitalised names (10) by rule. **Residue before reading: 114 tokens; 104 read** (far under the 1,500 limit). All 104 were read letter by letter at the plate in 73 strips (106 lines) by one agent (R1), the 2 words clipped or displaced read on Google as well. **Result: 0 differences** (0 P, 0 D, 0 ?; 3 blurred-type targets counted as broken). The small residue (E8's was 1,231 for twice the text) reflects that this is conventional Eriugenian Latin, with few coinages, and that the Google-confirmed tokens were already well attested.
4. **Spot-check by the coordinator-agent (me).** I viewed 14 strips chosen at random from those reported without any difference (about 48 lines, 2% of the plate-read lines, across leaves n217-n254) and read them against the TEI: **0 missed differences**. I also re-read at the plate the four most surprising reported rows (n212_04 *humillimaque eruditione*, n212_05 *de cetero meditaturum, nunquam*, n250_01 *liis*, and the *miseriamque* pair): the first two are real P, the *miseriamque* pair and three more are artefacts (below), *liis* stays `?`. This is a small sample; the cost of a larger one is a few dozen strips of images. The recall pass replaces further random sampling of the machine-confirmed words.
5. **Coordinator rulings 2 and 7 (read by me).** *Ruling 2:* the n210 title block (black-letter JOANNIS SCOTI / *de praedestinatione* / LIBER, then *Ad fidem codicis ms. S. Germani 1314 (olim 634) membran. saec. x, 4o, bibliothecae Regiae Parisiensis recognitus.*) is missing from the TEI; archive clips *Regiae*, Google PA347 reads it: **P** (banner patch; markup proposed). The TEI table line *Mauguini editio princeps . . . . . | M.* reads as the plate (damaged type on the archive, Google reads *Mauguini*; five dots then M.). *Ruling 7:* Cap. II head, the plate (archive clipped at *praedes*, Google *praedes:inatio-/nes*) has *praedestinationes*; the TEI has *praedestionationes*: **P**, not the plate's own error.

**Recall of the method.** The E8 recall test (inverting applied patches) could not be repeated: there is no patch file for 9179. What can be said: the machine tier flagged 46 P-class differences of every kind (21 letter or word level, 3 case, 22 punctuation); the recall pass, aimed at the error that OCR and TEI make identically, found none among 104 rare forms; the spot-check found none. Honest limit, as in E8: a real word substituted for another real word that OCR also reproduces (*nec/non*, *cum/eum* type, found here only because the first tier flagged them) is invisible to both the first tier and the frequency pass; I make no number claim for that risk. **I/l is not decidable on Migne's type and was not reported.** The Monitum (n210-n214, in the TEI as a `<note>`) is the roughest part of the TEI: 23 of the 46 patches (22 of the 44 plate-tier ones) fall in its leaves n210-n214.

## Totals

| verdict | rows | note |
|---|---|---|
| **P** patch | 46 (44 from the plate tier + 2 coordinator-ruling rows: banner, Cap. II head) | letter/punctuation; 21 letter or word level, 3 case, 22 punctuation; see patches file |
| **D** copies disagree, TEI stands | 5 | *labi*, *Cujus/Cojus*, *Audite/Audito*, *inordinati,/;*, *corruptiones.* |
| **?** unreadable or undecidable | 12 | see below |
| **B** plate's own misprint or broken type, TEI has the intended form (no patch) | 6 | *totem*, *indicandum*, *viraciter*, *quadririo*, *contrintent*, stray comma before *praecipitia* |
| artefacts of the strip text (not differences) | 5 rows | see "Artefacts" |
| recall pass | 0 | 104 targets |

`?` rows: n211_03 *solliciteque* (gap in the type), *jusseras,* (dot or comma); n212_04 *potissimum* (worn first letter); n212_05 *oblatrantem!* (archive clipped, Google a low dot); n230_10 *est.* (clipped, Google no stop); n233_09 *ille* (last letter a/e, Google coarse; sense favours TEI); n244_09 *essentiae?* (clipped; Google a dot with a speck); n249_02 *XI* (plate lowercase xi, small capital?); n250_01 *liis,* (damaged h, sense demands *his,*; optional patch filed); n251_08 *sint,* (dot for comma); n253_07 *inveniet* (small mark before the key); n255_01 *possit,* (no comma visible, line short by a comma's width). Also noted by the n256 reader, not a row: *pertinere.* at the very end of 0440A has no period visible on either copy (the spot is the clipped right edge).

## Artefacts of the strip text (rows kept in the TSV, verdict A, not counted)
The strip texts come from a machine alignment; 13 triples of consecutive TEI tokens in the 474 strips are displaced (a word placed on a neighbouring line, mostly hyphen-merged tokens and leaf-boundary tokens). Readers reported five as differences; all are artefacts and the TEI reads as the plate: n210_03/n211_01 *miseriamque* (TEI has *mortem miseriamque suppliciorum* once, as the plate), n232_02 *III.* (the TEI has the heading `## III.` before *Restant*), n233_01 *utque qui fecit* (TEI: *non omnia fecit, qui semper...*; *utque* belongs to 0392D), n246_07 *concedere,* (TEI has it). Risk: a displaced token's true line might not sit in a strip; the other 8 displacements are in the middle of strips whose neighbouring lines were read, so I accept it.

## Per leaf
Tokens = TEI words assigned to the leaf; machine-confirmed = not flagged (reproduced by a pass, punctuation included, and not a forced rare form); plate-read lines = lines read letter by letter (strips); verdicts are the counts of rows (the 2 coordinator P rows are not in the per-leaf column).

| leaf | cols | tokens | machine-confirmed | plate-read lines (strips) | P | D | ? | B |
|---|---|---|---|---|---|---|---|---|
| n210 | 347/348 | 262 | 212 | 19 (3) | 0 | 0 | 0 | 1 |
| n211 | 349/350 | 755 | 671 | 55 (5) | 12 | 1 | 2 | 1 |
| n212 | 351/352 | 714 | 640 | 46 (6) | 7 | 0 | 2 | 1 |
| n213 | 353/354 | 726 | 665 | 44 (6) | 3 | 0 | 0 | 2 |
| n214 | 355/356 | 565 | 503 | 48 (7) | 0 | 0 | 0 | 0 |
| n215 | 357/358 | 633 | 586 | 57 (10) | 2 | 1 | 0 | 0 |
| n216 | 359/360 | 718 | 674 | 54 (10) | 2 | 0 | 0 | 1 |
| n217 | 361/362 | 659 | 626 | 50 (10) | 0 | 0 | 0 | 0 |
| n218 | 363/364 | 660 | 600 | 62 (11) | 0 | 0 | 0 | 0 |
| n219 | 365/366 | 776 | 743 | 43 (9) | 0 | 0 | 0 | 0 |
| n220 | 367/368 | 725 | 660 | 70 (11) | 1 | 0 | 0 | 0 |
| n221 | 369/370 | 694 | 655 | 52 (11) | 1 | 0 | 0 | 0 |
| n222 | 371/372 | 773 | 721 | 61 (13) | 0 | 0 | 0 | 0 |
| n223 | 373/374 | 752 | 717 | 52 (11) | 1 | 0 | 0 | 0 |
| n224 | 375/376 | 746 | 699 | 55 (14) | 0 | 0 | 0 | 0 |
| n225 | 377/378 | 749 | 716 | 40 (11) | 0 | 1 | 0 | 0 |
| n226 | 379/380 | 739 | 716 | 37 (9) | 0 | 0 | 0 | 0 |
| n227 | 381/382 | 727 | 695 | 38 (12) | 4 | 1 | 0 | 0 |
| n228 | 383/384 | 806 | 740 | 70 (11) | 0 | 0 | 0 | 0 |
| n229 | 385/386 | 753 | 718 | 43 (12) | 0 | 1 | 0 | 0 |
| n230 | 387/388 | 807 | 762 | 50 (14) | 0 | 0 | 1 | 0 |
| n231 | 389/390 | 691 | 649 | 46 (11) | 0 | 0 | 0 | 0 |
| n232 | 391/392 | 708 | 660 | 52 (9) | 0 | 0 | 0 | 0 |
| n233 | 393/394 | 700 | 673 | 50 (10) | 0 | 0 | 1 | 0 |
| n234 | 395/396 | 698 | 656 | 47 (10) | 0 | 0 | 0 | 0 |
| n235 | 397/398 | 689 | 648 | 48 (14) | 0 | 0 | 0 | 0 |
| n236 | 399/400 | 687 | 621 | 54 (9) | 1 | 0 | 0 | 0 |
| n237 | 401/402 | 736 | 678 | 65 (11) | 1 | 0 | 0 | 0 |
| n238 | 403/404 | 694 | 634 | 57 (11) | 1 | 0 | 0 | 0 |
| n239 | 405/406 | 719 | 671 | 48 (8) | 0 | 0 | 0 | 0 |
| n240 | 407/408 | 737 | 700 | 41 (13) | 1 | 0 | 0 | 0 |
| n241 | 409/410 | 764 | 718 | 50 (14) | 0 | 0 | 0 | 0 |
| n242 | 411/412 | 666 | 614 | 54 (11) | 0 | 0 | 0 | 0 |
| n243 | 413/414 | 716 | 679 | 40 (10) | 3 | 0 | 0 | 0 |
| n244 | 415/416 | 704 | 634 | 82 (9) | 0 | 0 | 1 | 0 |
| n245 | 417/418 | 657 | 619 | 39 (11) | 0 | 0 | 0 | 0 |
| n246 | 419/420 | 535 | 471 | 57 (7) | 0 | 0 | 0 | 0 |
| n247 | 421/422 | 769 | 717 | 50 (12) | 0 | 0 | 0 | 0 |
| n248 | 423/424 | 703 | 660 | 50 (11) | 0 | 0 | 0 | 0 |
| n249 | 425/426 | 667 | 638 | 34 (11) | 2 | 0 | 1 | 0 |
| n250 | 427/428 | 656 | 602 | 59 (11) | 0 | 0 | 1 | 0 |
| n251 | 429/430 | 631 | 589 | 59 (10) | 0 | 0 | 1 | 0 |
| n252 | 431/432 | 659 | 579 | 64 (11) | 0 | 0 | 0 | 0 |
| n253 | 433/434 | 736 | 701 | 42 (13) | 0 | 0 | 1 | 0 |
| n254 | 435/436 | 665 | 589 | 75 (9) | 1 | 0 | 0 | 0 |
| n255 | 437/438 | 638 | 579 | 50 (10) | 1 | 0 | 1 | 0 |
| n256 | 439/440 | 31 | 25 | 4 (2) | 0 | 0 | 0 | 0 |
| **total** | | 31995 | 29723 | 2363 (474) | 44 (+2 coordinator rows) | 5 | 12 | 6 |

## Leaves with any doubt
- **Right edge clipped in the archive scan** on most leaves (the last 1-5 letters of the last word of lines in right columns, and of the full-width Monitum lines): read on Google, which agrees with the TEI wherever not reported; Google is itself cut a few letters short in a handful of places (n232 lines 14-16: visible letters agree). Strongest: n222 and n224 (cols 372/376, ~35% of the line lost), n234 col 396, n246-n250 right columns, n252 (from strip 6), n254 strips 6-9, n255 strips 6 and 9; **left edge clipped on n235 and n255**; black blobs over line starts on n251, n253 (left columns, Google clean) and a black scan bar at the right of n226 strips 7-9 and n236 strips 7-9.
- **n210:** upper half is 9176; the title block was read by me; strip n210_01 holds only *LIBER*-level noise.
- **Greek** (ἠχώ n219; ὑπαλλαγή, καταντίφρασις n233/n240; Θῆτα n211): letters match the TEI; breathings/accents are a single ink blob at this resolution and were not compared (n215_06 worn italic Greek accents likewise).
- **Plate's own errors recorded as B**, 6 (above); **D rows**, one-copy dots or letters: see TSV.
- **Mild concerns about the readers:** the P2-P4 agents finished in about five minutes each, with about two tool calls per strip, so most strips were read once at the strip's native size and enlarged only where in doubt; my 14-strip spot-check found no miss, but the sweep's recall for fine single-letter errors in clean type is exactly as good as that and the recall pass. Agent P1 (Monitum) spent 13 minutes and enlarged heavily.
- **Brief concurrency slip:** a one-word placeholder sub-agent (used only as a wait, no work) ran for 3 seconds while three readers were running (4 at once for 3 s).
