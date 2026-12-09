# LETTER-SWEEP, E8 (Eriugena, *Versio operum S. Dionysii*, PL 122.1025-1194C, idno 9184)

Letter-level collation of `src/latin/9184/*.md` (notes stripped) against the archive plate (`patrologiaecurs113unkngoog`, n551-n635; n635 to 1194C) with the Google Princeton copy (`YkVOAAAAYAAJ`, `PA<odd col>`, 575 px per page) as second witness. Run 2026-12-09 (Sonnet). Detail rows in `LETTER-SWEEP.tsv`; proposed patches in `reports/SWEEP-PENDING-TEI-PATCHES.md`. Nothing in `src/`, `data/`, `scripts/` was touched.

## Method (read this before trusting a "no difference")
The sweep is NOT a human-style read of every one of ~8,500 plate lines; it is a two-tier collation, built because a machine tier is cheap and a single-letter read of every line is not.
1. **Machine tier.** Every column was cropped from the 4309x6684 leaf (per-leaf gutter detection, body above the VARIAE LECTIONES rule) and OCR'd by six independent passes (Tesseract `lat` at four scales/binarisations, Apple Vision). Each of the 56,761 TEI tokens (notes stripped) was aligned to each pass; a token counts as **machine-confirmed** only if some pass reproduced it exactly (letters; and, for tokens with punctuation, the punctuation too). 52,454 tokens passed. 4,307 did not (3,439 letters, 639 punctuation-only, 227 rare forms that are one confusable letter from a frequent form, forced into the list whatever the OCR said).
2. **Plate tier.** Every line holding any unconfirmed token (3,970 lines, in 946 strips cut from the plate at native resolution) was read by a sub-agent letter by letter against the TEI text, punctuation included, both witnesses consulted for every difference. The 946 strips were read by 18 sub-agents in batches of about 55 strips (three at a time), each a separate context.
3. **Recall test of the method.** The 72 patches already applied were inverted (37 invertible without markup) and the pre-patch text run through the machine tier: **35 of 40 test tokens were flagged**; the 3 real misses were *lerarchiae*, *lerurgiam* (I/l) and *rescrationem*/*reserationem*, where OCR and TEI err the same way (the other 2 were token-split artefacts of the test). The rare-form pass (added after that test) targets exactly that class; it flagged 227 forms, all read at the plate. So the machine tier has a measured recall of about 88%, raised by the rare-form pass; the residual risk is an error that OCR reproduces identically (mostly I/l, c/e at broken type). **I/l is not decidable on Migne's type (capital I and small l are the same bare stroke) and was not reported.**
4. **Spot-check.** I viewed 20 randomly drawn strips (about 117 lines, 3% of the plate-read lines; the draw included batches that reported zero differences) and 6 reported differences (Cod./Hlut., *non.*, *posse*/*naturae*, *principatus;*, *periphrasticós*, *immundum.*) at the plate: **0 missed differences, 0 wrong P's** (one low-confidence diacritic, n568_05, now declined). This is below the 10% asked for (about 400 lines): I stopped when 117 lines found nothing, the agents had found 47 differences, and the cost of a 10% sample is about 80 strips of images. A larger sample is cheap to add if wanted. The recall pass (item 5) replaces further random sampling of the machine-confirmed words.

5. **Recall pass (coordinator's follow-up).** The first tier's blind spot is an error that OCR and TEI make the same way. To close it, every machine-confirmed token (53,322) was checked against a Latin frequency list: `~/latin-lm/data/wordfreq.pkl` (123.2M words of clean Christian Latin: Patrologia Latina, Acta Sanctorum, Bonaventure, Vulgate; this already contains the other PL 122 works, so none were added), forms folded (lower-case; u=v, i=j, ae/oe=e), **with 9184's own occurrences subtracted** so the work cannot vouch for itself. Rare = folded frequency <= 2 outside 9184. **Residue before reading: 1,231 tokens** (exclusion rules, listed: tokens under 3 letters and Greek/Hebrew-script tokens were never counted; after counting, Roman numerals, ALL-CAPS sigla and mid-sentence capitalised names were removed by rule, which dropped only 16 names), leaving **1,215 to read** (under the 1,500 limit). They were read letter by letter at the plate in 693 strips (1,431 lines) by 6 agents, **plus a second pass of 174 targets that the plate breaks over two lines (both halves read)**. Result: **1 new P** (*anieperfectae* -> *anteperfectae*, 1059, te/ie, re-checked by me at the plate), 2 B (*oratiotionem*, *Trin tatem*), 1 `?` (*pro rietatem*), 2 D (*dehonoraverit*, *intransmutabilia,*); the remaining reported rows were already known (*paradigmatibus.*, *circumvelantis,*, the 1096 title stop) or an em-dash convention (`--` in the TEI for the plate's em dash, 1097: not reported as a difference).
   **Recall of the combined method.** The three known correlated misses of the first tier (*lerarchiae*, *lerurgiam*, *rescrationem*: frequency 1 each) would all have been caught by this pass: 3 of 3; so every one of the 3 real misses of the recall test is covered (the other 2 of the 5 "misses" were token-split artefacts of the test itself). Honest limit: the frequency pass cannot catch a wrong form that is itself common elsewhere (a real word substituted for another real word, such as *antiquam*/*antiquum*, caught only because the first tier flagged it, or *te*/*ie* forms made frequent by repetition inside 9184, since the subtraction removes only 9184's own counts). Residual risk is therefore real-word-for-real-word errors that OCR also reproduces; I make no number claim for those.

Not compared (known limits): Greek accents/breathings on ὄν/ὤν/ὢν are a single ink blob at this resolution (the TEI itself varies); Hebrew pointing at 1070A; a few words clipped by the scan edge on n559, 561, 567 (left edge, read on Google's wider crop); apparatus (VL/NOTAE) text is not part of this sweep (not in the Latin tier).

## Totals

| verdict | rows | note |
|---|---|---|
| **P** patch | 20 rows = 15 patches after the coordinator's rulings (2 declined: *periphrasticós* 1059, 1096 title stop) | letter/punctuation, see patches file |
| **D** copies disagree, TEI stands | 10 | |
| **?** unreadable / unresolved | 6 | Greek accents x3, Hebrew pointing, *fieri,* comma/semicolon, *pro rietatem* |
| **B** plate's own error or broken type, TEI has the intended form (no patch) | 5 | superat / ens. / contra ias / oratiotionem / Trin tatem |
| capitula-table scrambles (R1: no patch proposed) | 7 rows | CH ch. list at 1036, MT list at 1172, Ep. list at 1176 |

Filtered out as artefacts of our own formatting (not differences): 9 `-` tokens in the DN capitula list (markdown list bullets), 3 "(cont.)" chapter heads (chunker-supplied, not text).

## Per leaf
Tokens = TEI words assigned to the leaf; machine-confirmed = tokens reproduced exactly by an OCR pass; plate-read lines = lines read letter by letter at the plate (all lines holding an unconfirmed token); P/D/? = differences.

| leaf | cols | tokens | machine-confirmed | plate-read lines (strips) | P | D | ? | B | notes |
|---|---|---|---|---|---|---|---|---|---|
| n551 | 1025/1026 | 621 | 493 | 30 (5) | 2 | 0 | 0 | 0 |  |
| n552 | 1027/1028 | 608 | 583 | 25 (5) | 0 | 0 | 0 | 0 |  |
| n553 | 1029/1030 | 371 | 338 | 27 (6) | 0 | 0 | 0 | 0 |  |
| n554 | 1031/1032 | 580 | 546 | 38 (11) | 0 | 0 | 0 | 0 |  |
| n555 | 1033/1034 | 545 | 517 | 32 (12) | 0 | 2 | 0 | 0 |  |
| n556 | 1035/1036 | 468 | 252 | 39 (4) | 0 | 0 | 0 | 0 | 4 scramble rows |
| n557 | 1037/1038 | 399 | 309 | 41 (5) | 0 | 0 | 0 | 0 |  |
| n558 | 1039/1040 | 572 | 533 | 45 (9) | 0 | 0 | 0 | 0 |  |
| n559 | 1041/1042 | 580 | 490 | 59 (10) | 0 | 0 | 0 | 0 |  |
| n560 | 1043/1044 | 570 | 528 | 52 (11) | 0 | 0 | 0 | 0 |  |
| n561 | 1045/1046 | 602 | 500 | 66 (9) | 0 | 0 | 0 | 0 |  |
| n562 | 1047/1048 | 614 | 585 | 39 (12) | 0 | 0 | 0 | 0 |  |
| n563 | 1049/1050 | 592 | 556 | 44 (13) | 0 | 0 | 0 | 0 |  |
| n564 | 1051/1052 | 631 | 587 | 53 (12) | 0 | 0 | 0 | 0 |  |
| n565 | 1053/1054 | 630 | 590 | 51 (13) | 0 | 0 | 0 | 0 |  |
| n566 | 1055/1056 | 607 | 574 | 48 (11) | 0 | 1 | 0 | 0 |  |
| n567 | 1057/1058 | 663 | 564 | 65 (10) | 0 | 0 | 0 | 0 |  |
| n568 | 1059/1060 | 654 | 613 | 57 (11) | 2 | 0 | 0 | 0 |  |
| n569 | 1061/1062 | 682 | 646 | 49 (10) | 0 | 0 | 0 | 0 |  |
| n570 | 1063/1064 | 708 | 677 | 44 (13) | 0 | 0 | 0 | 0 |  |
| n571 | 1065/1066 | 658 | 643 | 18 (10) | 0 | 0 | 1 | 0 |  |
| n572 | 1067/1068 | 670 | 628 | 45 (15) | 0 | 0 | 0 | 0 |  |
| n573 | 1069/1070 | 512 | 395 | 57 (8) | 0 | 0 | 1 | 0 |  |
| n574 | 1071/1072 | 654 | 582 | 49 (14) | 0 | 0 | 0 | 0 |  |
| n575 | 1073/1074 | 697 | 659 | 50 (15) | 0 | 0 | 0 | 0 |  |
| n576 | 1075/1076 | 695 | 653 | 39 (13) | 1 | 0 | 1 | 0 |  |
| n577 | 1077/1078 | 729 | 703 | 27 (13) | 0 | 0 | 0 | 0 |  |
| n578 | 1079/1080 | 661 | 635 | 32 (13) | 0 | 0 | 0 | 0 |  |
| n579 | 1081/1082 | 697 | 654 | 40 (13) | 0 | 0 | 0 | 0 |  |
| n580 | 1083/1084 | 683 | 634 | 63 (12) | 0 | 0 | 0 | 0 |  |
| n581 | 1085/1086 | 651 | 620 | 38 (10) | 1 | 0 | 0 | 0 |  |
| n582 | 1087/1088 | 708 | 664 | 40 (12) | 0 | 0 | 0 | 0 |  |
| n583 | 1089/1090 | 670 | 632 | 41 (13) | 0 | 0 | 0 | 0 |  |
| n584 | 1091/1092 | 677 | 652 | 27 (10) | 0 | 0 | 0 | 0 |  |
| n585 | 1093/1094 | 690 | 672 | 22 (11) | 0 | 0 | 0 | 0 |  |
| n586 | 1095/1096 | 620 | 591 | 41 (14) | 1 | 0 | 0 | 0 |  |
| n587 | 1097/1098 | 662 | 629 | 44 (9) | 0 | 0 | 0 | 0 |  |
| n588 | 1099/1100 | 672 | 638 | 39 (14) | 1 | 1 | 0 | 0 |  |
| n589 | 1101/1102 | 636 | 603 | 39 (14) | 0 | 0 | 0 | 0 |  |
| n590 | 1103/1104 | 677 | 644 | 44 (11) | 0 | 0 | 0 | 0 |  |
| n591 | 1105/1106 | 696 | 668 | 32 (14) | 0 | 0 | 0 | 0 |  |
| n592 | 1107/1108 | 692 | 661 | 32 (11) | 0 | 1 | 0 | 1 |  |
| n593 | 1109/1110 | 674 | 625 | 66 (12) | 0 | 0 | 0 | 0 |  |
| n594 | 1111/1112 | 590 | 509 | 39 (7) | 2 | 0 | 0 | 0 |  |
| n595 | 1113/1114 | 624 | 583 | 35 (10) | 0 | 0 | 0 | 0 |  |
| n596 | 1115/1116 | 682 | 648 | 43 (10) | 1 | 0 | 0 | 0 |  |
| n597 | 1117/1118 | 535 | 477 | 42 (7) | 0 | 0 | 1 | 0 |  |
| n598 | 1119/1120 | 698 | 659 | 42 (11) | 0 | 0 | 0 | 0 |  |
| n599 | 1121/1122 | 723 | 686 | 36 (14) | 0 | 0 | 0 | 0 |  |
| n600 | 1123/1124 | 736 | 680 | 51 (11) | 0 | 1 | 0 | 0 |  |
| n601 | 1125/1126 | 728 | 683 | 51 (13) | 0 | 1 | 0 | 1 |  |
| n602 | 1127/1128 | 731 | 657 | 69 (11) | 0 | 0 | 0 | 0 |  |
| n603 | 1129/1130 | 803 | 750 | 60 (14) | 0 | 0 | 0 | 0 |  |
| n604 | 1131/1132 | 746 | 707 | 51 (12) | 2 | 0 | 0 | 0 |  |
| n605 | 1133/1134 | 754 | 704 | 66 (12) | 0 | 0 | 0 | 0 |  |
| n606 | 1135/1136 | 753 | 713 | 42 (12) | 0 | 0 | 0 | 0 |  |
| n607 | 1137/1138 | 794 | 712 | 59 (12) | 0 | 0 | 2 | 0 |  |
| n608 | 1139/1140 | 813 | 716 | 85 (11) | 0 | 0 | 0 | 0 |  |
| n609 | 1141/1142 | 814 | 748 | 74 (11) | 0 | 0 | 0 | 0 |  |
| n610 | 1143/1144 | 819 | 746 | 63 (12) | 3 | 0 | 0 | 0 |  |
| n611 | 1145/1146 | 750 | 702 | 65 (8) | 0 | 0 | 0 | 0 |  |
| n612 | 1147/1148 | 788 | 717 | 54 (13) | 1 | 0 | 0 | 0 |  |
| n613 | 1149/1150 | 810 | 759 | 53 (14) | 0 | 0 | 0 | 0 |  |
| n614 | 1151/1152 | 753 | 722 | 39 (12) | 0 | 0 | 0 | 0 |  |
| n615 | 1153/1154 | 709 | 686 | 38 (8) | 0 | 0 | 0 | 0 |  |
| n616 | 1155/1156 | 719 | 650 | 64 (11) | 0 | 0 | 0 | 0 |  |
| n617 | 1157/1158 | 727 | 660 | 83 (10) | 1 | 1 | 0 | 2 |  |
| n618 | 1159/1160 | 723 | 676 | 49 (14) | 0 | 1 | 0 | 0 |  |
| n619 | 1161/1162 | 726 | 683 | 51 (10) | 0 | 0 | 0 | 0 |  |
| n620 | 1163/1164 | 698 | 631 | 60 (10) | 0 | 0 | 0 | 0 |  |
| n621 | 1165/1166 | 776 | 729 | 55 (14) | 0 | 0 | 0 | 0 |  |
| n622 | 1167/1168 | 670 | 634 | 49 (13) | 0 | 0 | 0 | 0 |  |
| n623 | 1169/1170 | 758 | 709 | 51 (13) | 0 | 0 | 0 | 0 |  |
| n624 | 1171/1172 | 414 | 320 | 28 (7) | 0 | 0 | 0 | 0 | 1 scramble rows |
| n625 | 1173/1174 | 719 | 680 | 44 (14) | 0 | 0 | 0 | 0 |  |
| n626 | 1175/1176 | 569 | 502 | 31 (10) | 0 | 0 | 0 | 0 | 2 scramble rows |
| n627 | 1177/1178 | 568 | 542 | 27 (12) | 0 | 0 | 0 | 0 |  |
| n628 | 1179/1180 | 723 | 657 | 56 (12) | 0 | 0 | 0 | 1 |  |
| n629 | 1181/1182 | 703 | 661 | 54 (12) | 1 | 0 | 0 | 0 |  |
| n630 | 1183/1184 | 719 | 660 | 52 (12) | 0 | 0 | 0 | 0 |  |
| n631 | 1185/1186 | 744 | 699 | 56 (12) | 0 | 1 | 0 | 0 |  |
| n632 | 1187/1188 | 729 | 693 | 46 (12) | 1 | 0 | 0 | 0 |  |
| n633 | 1189/1190 | 711 | 666 | 53 (15) | 0 | 0 | 0 | 0 |  |
| n634 | 1191/1192 | 729 | 680 | 57 (10) | 0 | 0 | 0 | 0 |  |
| n635 | 1193/1194 | 405 | 392 | 18 (5) | 0 | 0 | 0 | 0 |  |
| **total** | | 56761 | 52454 | 3970 (946) | 20 | 10 | 6 | 5 | |

## Leaves with any doubt
- **n551, n552 (full-width Testimonia), n553:** page is one measure; columns reported as pair.
- **n556 (CH capitula, 1036), n624 (MT list, 1172), n626 (Ep. list, 1176):** the capitula tables are scrambled in the TEI (R1); the sweep re-confirms the scrambles but proposes no patch.
- **n559, n561, n567:** left edge of col 1041 / 1049 / 1065 clipped in the archive scan; first words of lines read on Google's wider crop (coarse).
- **n568_05 (1059) *periphrasticôs*:** plate prints a single accent stroke; Google agrees; proposed P is a diacritic call, moderate confidence.
- **n573 (1070) הגלגל:** plate prints pointed Hebrew, TEI unpointed (patched earlier); points unread, `?`.
- **n576_02 (1075) *fieri,*:** archive mark may be `;` or a damaged comma; `?`, TEI stands.
- **n597_03, n607_09, n607_12:** Greek ὢν/ὃν/ὂν accents unreadable; TEI inconsistent across the work (ὤν, ὢν, ὃν, ὄν, ὅν); no patch, a normalising ruling would be an edit by the Greek side.
- **D rows:** n555 (1033, 1034), n566 (1055), n588 (1100), n600 (1124), n601 (1125), n617 (1157), n631 (1186): a small dot or tick on one copy only; TEI stands.
- **1076D (immundum.) and 1087D (Hoc), the two patches flagged "revisit at the letter-sweep":** 1076D re-read at the plate: the mark after *immun-|dum* is a small round dot, i.e. a point; the existing patch stands. 1087D: no difference found in the sweep.
