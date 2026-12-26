# SETUP, idno 90031 Hugh of St Victor (?), Miscellanea I-II, PL 177.469C-634A

Done by the Sonnet setup agent. No translation, commit, push, deploy, API or sub-agent. volumes.json restored (md5 7507b16e...).

## State
- 62 chunks (src/latin/90031/0000-0061, target 1300 max 1600; 653 column marks, 443 notes validate, 68,673 words). CHUNKS.tsv, STINTS.tsv, PACKAGES.tsv.
- Stints S143-S153 (11): 5548, 6687, 6562, 6485, 6666, 6199, 5544, 6165, 6329, 6342, 6622 words (window widened to 5,300-6,700; 7 of 11 within 5,500-6,500). Book II (LIBER SECUNDUS head at 0588D) starts S151, but the chunker cannot start a chunk there: chunk 0045 carries TIT. CXCIX, TIT. CC and then the Book II head and CAP. I-IV.
- Packages: A = S143-S147 (chunks 0000-0027, 0469C-0544C, 31,948 words, 462 flags), B = S148-S153 (0028-0061, 0544D-0634A, 37,201 words, 588 flags). FLAGS2-A/B.tsv.
- Scans: raw/scans/victorine-d3/{a54,g79}/ + PAGE-MAP.tsv (a54 K=19 for 469-553, K=15 for 559-609, K=19 for 619-633; g79 K=11). a54 lacks sheets 555,557,611,613,615,617 and repeats sheets 587-593: g79 only there.
- Patches: 24 in data/tei-patches/90031.json (23 letters seen enlarged + MISCELLANEA. title line added at 469, which the print sets and our TEI lacks). Letters: vero 475D, incorporalia 483C, promissum 485C, apparentium 486C, hominis 490C, unita 493B, pusillanimes 494B, vetera 494B, delicias 514B, querela 528B, mansuetudinis 542C, diei 552B, juste 566B, invisibiliter 571C, missus 571D, inferiori 572B, rationem 582B, motus 583C, inquit 593D, animus 597C, quia 601D, enim 605A, propriam 607B.
- Lost lines: lost_lines.py on a54 (test 64 of 64) and g79 (covering the six a54-missing sheets): every non-header report examined; none is a lost printed line (all headers/signatures, the foot-note lines, or text present in our file). Ex. 0535 "Talis ac tantis" is in our file (0024.md); 0596A, 0611A, 0572A in file.
- Notes: 6 numbered foot notes (48-53), Migne's, in data/plate-notes/90031.tsv (layer cn, injected, chunks 0009,0012,0014,0018,0039,0042); no asterisk layer found. coverage.json entry written by chunker as "full"; see RULING 6.
- Greek: 0581C, three spans, print "peri agathou kai nou" in Greek, "noyn [nous accusative] inferiorem to agato [to agatho]" with Greek letters in brackets; the chunker strips `<foreign>`; the Greek in our text is kept as plain.

## Tables here
FLAGS-RAW/FLAGS (1,050; viewed 122 contact tiles + 17 negatives; rest left for readers, listed_or_view column), NAMES.tsv, NAMES-GLOSSES.tsv (23 "interpretatur/dicitur" glosses), NUMBERS.tsv (846; 6 CHECK rows are ordinals, OCR noise), NUMBERS-LISTS.tsv (203 symbolic numbers with 45 words after = members), POINTERS.tsv, CENSUS-TERMS.tsv, CENSUS-SHARED*.tsv, SHARED-ENGLISH.tsv, CENSUS-DOUBLES.tsv, FATHERS.tsv, CENSUS-SCRIPTURE(-WRONG).tsv, ATTRIBUTION.md.

## Structure
285 heads: Book I TIT. I-CC (200), Book II PROLOGUS + CAP. I-LXXXII. No list of titles (elenchus) seen at 469-472 or elsewhere.
Problems: TIT. CCXVI at 0585D (print; sequence needs CXCVI); TIT LXXXVIII printed without period (0520A); CAP. XVII at 0613A (g79-only sheet, clipped; probably XLVII; not patched); CXCVIII repeats CXLIV (De trina refectione animae); CXCII repeats XXVI in title.

## Shared text
Our words in runs of 8+ matching works live in English: about 3,150 of 67,330 (4.7%), about 2,870 in Victorine English. Biggest: 11080 De quatuor voluntatibus (0577A-0579A ~700 words), 11082 De sacramentis (0591A-0592C 570, 0489C-0490B 316), 11081 (0591-0592 ~530). 11526: only 154 words. Werner 10602: 4,899 words (second witness). Doublets in Books III-VII: 1,101 words. See SHARED-ENGLISH.tsv (136 rows) for exact live pages. No Latin patched from a witness.

## Attribution
ATTRIBUTION.md: Migne's note, three pointer titles to Hugh's letters (LXVII, LXXX, CC), no verbatim PL 122 run (8 words) near TIT. LXXXIII.

## RULINGS needed (coordinator)
1. Stints: window widened to 5,300-6,700; Book II head sits inside chunk 0045 (Book I tail CXCIX-CC in S151). Accept, or re-cut?
2. Packages A/B uneven (31.9k/37.2k words): accept?
3. TIT. CCXVI (print) vs CXCVI; TIT LXXXVIII without period; CAP. XVII at 0613A vs XLVII (needs the print on a copy we lack: a54 absent, g79 clipped).
4. Rule for g79-only sheets (555,557,611,613,615,617): ours kept where it construes (VARIANT listed). Accept?
5. Patches where ours construed but the print differs (juste for justo, delicias for deficias, 514B possible slip of Migne): confirm "Latin carries what Migne printed".
6. Notes coverage "full" (chunker default) rests on foot strips viewed for about 23 sheets plus OCR key search and continuous 48-53; record as "spot" or accept "full"?
7. Greek kappa/chi at 0581C ("kai" vs "chai" in print).
8. a54 (1854) copy defective (six sheets absent, 587-593 repeated); note for the readers.

## Not done
- Individual viewing of about 800 remaining ordinary flags (a54-differs, g79-differs, rare non-words): left to readers A/B.
- Foot strips not viewed for about 50 sheets (OCR key search only); 471/472 front pages not read line by line; no list of titles found.
- Scripture collation: census generated (CENSUS-SCRIPTURE.tsv, 48 wrong-locator rows, 60+24 unresolved), not hand-adjudicated.
- PL 122 check done at 8-word threshold only; targets of pointers 50, 52, 53 (idnos) not looked up.
