# PG 3 Pseudo-Dionysius — scope facts (measurement only)

Measured 2026-12-08 from `raw/pg-pdf/003.pdf` (596 pp.), `raw/kraken/pg-003/` (all 596 pages), and
`sources/pg/calfa/PG003/PG003_text.txt`. Facts only; no rulings. Where a fact comes from memory and not
from disk it says **[own knowledge, not verified]**.

Conventions: **pN@yy** = pdf page N, vertical position yy on a 0–66 ruler (top to bottom of page). Columns are
printed columns. Band letters in the span table are **estimated from y by quarters** (A <18, B <34, C <50, D),
not read from the gutter; treat them as ±1 band. Greek word counts are Kraken Greek-region words, with words
split by a line-end hyphen joined.

## Summary

| treatise | cols (Dionysian text through notes and paraphrase) | pdf pages | chapters | Greek words (Dionysius) | interleaved non-Dionysian spans |
|---|---|---|---|---|---|
| *Celestial Hierarchy* (CH) | 119–370A | 60–185 | 15 | **11,444** | after each chapter: Corderius's notes (Latin), then Pachymeres's paraphrase (Greek + Latin), 29,758 Greek words in all |
| *Ecclesiastical Hierarchy* (EH) | 369A–584 | 185–292 | 7 | **16,055** | the same; paraphrase 19,390 Greek words |
| *Divine Names* (DN) | 585–996 | 293–498 | 13 | **24,004** | the same; paraphrase 47,381 Greek words |
| *Mystical Theology* (MT) | 997–1064 | 499–532 | 5 | **1,406** | the same; paraphrase 5,299 Greek words; MT 1 and MT 5 notes are long (cols 1001A–1014C and 1047B–1058D) |
| *Epistles* I–X | 1065–1120A | 533–560 | 10 | **6,692** | after each letter: Corderius's notes only. **There is no paraphrase in PG 3**; each letter points to "Schol. S. Maximi et Paraphr. Pachym. … tom. II" (= PG 4) |
| **Dionysius total** | 119–1120 | 60–560 | 50 units | **59,601** | Pachymeres total **101,828** words, plus the Prooemium's 1,593 |

Also in the volume, outside the corpus proper:

| item | cols | pdf |
|---|---|---|
| Front matter: Migne's title, blank, title page, Elenchus | — | 1–4 |
| Prolegomena: Le Nourry's *Dissertatio* (p5); De Rubeis's *Dissertatio praevia* (col 57, p29); *Typographus studioso lectori* + Monitum of the Paris edition of 1644 (col 75, p38); Corderius's *Observationes generales* (col 77, p39@18); Corderius's *Isagoge ad mysticam theologiam* (col 95, p48) | 9–107B | 5–54@31 |
| Pachymeres's *Prooemium* to Cyrus of Alexandria (Greek + Latin) | 107B–115B | 54@31–58@32 |
| *Epigrammata varia* (Greek verse + Latin) | 115B–118 | 58@32–59 |
| Ep. XI "(Spuria)", Latin only, from the Venice edition of 1755, II p. 99; then **Petri Lansselii notae** | 1119C–1122 | 560@39–561 |
| *Liturgia S. Dionysii* (Latin, from Renaudot) | 1123–1132 | 562–566 |
| *Onomasticum Dionysianum* (Corderius) | 1133–1174 | 567–587 |
| *Index rerum et verborum* | 1175–1188 | 588–594 |
| *Elenchus rerum* | 1189–1192 | 595–596 |

The Elenchus on p4 gives CH 119, EH 369, DN 585, MT 997, Ep 1065, Liturgia 1123, which agrees with the plates.

## 1. Column map

- **pdf page p carries cols 2p−1 / 2p** from p5 (cols 9/10) to p596 (cols 1191/1192). This was checked against every printed running head from p6 to p596. pp1–4 are unnumbered front matter.
- **No duplicate leaves. No missing columns.**
- **One defect in scan order: two pairs of leaves are swapped**, all four pages inside DN II, Dionysius's text:
  - pdf 321 = cols 643/644 and pdf 322 = cols 641/642
  - pdf 323 = cols 647/648 and pdf 324 = cols 645/646

  The corners were confirmed by eye. Text continuity confirms it too: 320 ends "…καί φασι, τοῖς ἱεροῖς λογίοις ἐπόμενοι," and 322 opens "καὶ τῆς εἰρημένης ἑνώσεως…". **Reading order is 320, 322, 321, 324, 323, 325.** Calfa's own scan has the leaves in the right order. The archive.org `patrologia-volumes` OCR (`raw/pg-djvu/003.txt`) shows the same swap, which means it is the same scan as our PDF.
- **Greek side.** Odd pdf page: Greek on the LEFT. Even pdf page: Greek on the RIGHT. Equivalently, a column number ≡ 1 (mod 4) is Greek. This held on 464 of the 467 pages with parallel Greek regions in pp54–561. The three apparent exceptions (pp197, 207, 561) are 1:1 ties in the region count, not real flips; p561 is the Latin Ep. XI.
- ⚠ Corrected at DN Step 0 (2026-12-09, plate): p321 has Greek on the RIGHT. ~~For the swapped leaves, apply the rule to the true column: p321 (643) has Greek LEFT~~, p322 (641) has Greek LEFT, p323 (647) has Greek RIGHT, p324 (645) has Greek LEFT. This rule matched the region boxes in all four cases.
- Our PDF: grey JPEGs of about 907×1567 at 132–134 ppi, produced by PDFCreator in 2009. It has **no text layer** (pdffonts and pdftotext return nothing). Source: archive.org item `Patrologia_Graeca_vol_003` / `PG003.pdf` (`raw/kraken/pg-volumes.log`).

## 2. How each chapter is laid out (all four treatises)

1. The chapter title: Greek in its column, Latin "CAPUT n" opposite, then a Latin *Synopsis*.
2. **Dionysius's text** in parallel Greek | Latin columns, with *Variae lectiones* and scripture references at the foot.
3. **"ADNOTATIONES CORDERII"**: full-width Latin with embedded Greek quotations. The Kraken pipeline drops nearly all of this Greek, so the notes contribute about 0 to the counts.
4. **"PARAPHRASIS PACHYMERAE (n)"**: parallel Greek | Latin. Its footnote reads "Vide Scholia S. Maximi tom. II, cap. n". The scholia are in PG 4.

The Epistles have steps 1–3 only.

## 3. Span table (every chapter; D = Dionysius, N = Corderius's notes, P = Pachymeres's paraphrase, X = other, L = Latin only)

Columns: label | kind | pdf extent | printed cols (band estimated) | Greek words | Greek lines (Kraken)

| label | kind | pdf | cols | words | lines |
|---|---|---|---|---|---|
| Pachym-Prooemium | X | p54@31 – p58@32 | 107B–116B | 1593 | 218 |
| Epigrammata | X | p58@32 – p59@66 | 115B–118D | 178 | 34 |
| CH 1 | D | p60@00 – p62@22 | 119A–124B | 463 | 74 |
| CH 1 | N | p62@22 – p64@37 | 123B–128C | 0 | 0 |
| CH 1 | P | p64@37 – p68@39 | 127C–136C | 1621 | 216 |
| CH 2 | D | p68@39 – p73@47 | 135C–146C | 1619 | 234 |
| CH 2 | N | p73@47 – p75@58 | 145C–150D | 0 | 0 |
| CH 2 | P | p75@58 – p82@45 | 149D–164C | 2742 | 361 |
| CH 3 | D | p82@45 – p84@21 | 163C–168B | 508 | 79 |
| CH 3 | N | p84@21 – p85@44 | 167B–170C | 0 | 0 |
| CH 3 | P | p85@44 – p89@17 | 169C–178A | 1474 | 189 |
| CH 4 | D | p89@17 – p91@66 | 177A–182D | 873 | 122 |
| CH 4 | N | p92@00 – p93@66 | 183A–186D | 0 | 0 |
| CH 4 | P | p94@00 – p98@06 | 187A–196A | 1711 | 218 |
| CH 5 | D | p98@06 – p98@56 | 195A–196D | 254 | 38 |
| CH 5 | N | p98@56 – p99@26 | 195D–198B | 1 | 1 |
| CH 5 | P | p99@26 – p100@24 | 197B–200B | 362 | 48 |
| CH 6 | D | p100@24 – p101@18 | 199B–202B | 248 | 37 |
| CH 6 | N | p101@18 – p101@45 | 201B–202C | 0 | 0 |
| CH 6 | P | p101@45 – p103@07 | 201C–206A | 558 | 75 |
| CH 7 | D | p103@07 – p106@51 | 205A–212D | 1211 | 179 |
| CH 7 | N | p106@51 – p107@50 | 211D–214D | 0 | 0 |
| CH 7 | P | p107@50 – p119@23 | 213D–238B | 4928 | 635 |
| CH 8 | D | p119@23 – p121@54 | 237B–242D | 823 | 124 |
| CH 8 | N | p121@54 – p122@30 | 241D–244B | 0 | 0 |
| CH 8 | P | p122@30 – p128@66 | 243B–256D | 2813 | 369 |
| CH 9 | D | p129@00 – p131@66 | 257A–262D | 931 | 136 |
| CH 9 | N | p132@00 – p132@48 | 263A–264C | 0 | 0 |
| CH 9 | P | p132@48 – p136@37 | 263C–272C | 1627 | 211 |
| CH 10 | D | p136@37 – p137@48 | 271C–274C | 294 | 45 |
| CH 10 | N | p137@48 – p138@63 | 273C–276D | 0 | 0 |
| CH 10 | P | p139@00 – p142@22 | 277A–284B | 1456 | 186 |
| CH 11 | D | p142@22 – p143@18 | 283B–286B | 268 | 42 |
| CH 11 | N | p143@18 – p144@41 | 285B–288C | 4 | 2 |
| CH 11 | P | p144@41 – p146@24 | 287C–292B | 723 | 94 |
| CH 12 | D | p146@24 – p147@34 | 291B–294C | 306 | 45 |
| CH 12 | N | p147@34 – p148@21 | 293C–296B | 0 | 0 |
| CH 12 | P | p148@21 – p150@08 | 295B–300A | 701 | 91 |
| CH 13 | D | p150@08 – p154@29 | 299A–308B | 1444 | 204 |
| CH 13 | N | p154@29 – p155@08 | 307B–310A | 11 | 4 |
| CH 13 | P | p155@08 – p160@66 | 309A–320D | 2537 | 323 |
| CH 14 | D | p161@00 – p161@30 | 321A–322B | 119 | 20 |
| CH 14 | N | p161@30 – p161@66 | 321B–322D | 1 | 1 |
| CH 14 | P | p162@00 – p163@46 | 323A–326C | 702 | 92 |
| CH 15 | D | p163@46 – p170@37 | 325C–340C | 2083 | 312 |
| CH 15 | N | p170@37 – p171@31 | 339C–342B | 18 | 4 |
| CH 15 | P | p171@31 – p185@12 | 341B–370A | 5803 | 765 |
| EH 1 | D | p185@12 – p189@27 | 369A–378B | 1270 | 173 |
| EH 1 | N | p189@27 – p190@66 | 377B–380D | 0 | 0 |
| EH 1 | P | p191@00 – p195@66 | 381A–390D | 2138 | 276 |
| EH 2 | D | p196@00 – p202@66 | 391A–404D | 2179 | 311 |
| EH 2 | N | p203@00 – p205@50 | 405A–410D | 0 | 0 |
| EH 2 | P | p205@50 – p212@20 | 409D–424B | 2618 | 351 |
| EH 3 | D | p212@20 – p223@47 | 423B–446C | 3726 | 531 |
| EH 3 | N | p223@47 – p225@49 | 445C–450C | 1 | 1 |
| EH 3 | P | p225@49 – p236@36 | 449C–472C | 4489 | 596 |
| EH 4 | D | p236@36 – p243@31 | 471C–486B | 2133 | 315 |
| EH 4 | N | p243@31 – p244@32 | 485B–488B | 0 | 0 |
| EH 4 | P | p244@32 – p250@33 | 487B–500B | 2470 | 326 |
| EH 5 | D | p250@33 – p258@37 | 499B–516C | 2565 | 378 |
| EH 5 | N | p258@37 – p260@06 | 515C–520A | 0 | 0 |
| EH 5 | P | p260@06 – p265@45 | 519A–530C | 2294 | 306 |
| EH 6 | D | p265@45 – p269@48 | 529C–538C | 1274 | 188 |
| EH 6 | N | p269@48 – p270@56 | 537C–540D | 0 | 0 |
| EH 6 | P | p270@56 – p276@42 | 539D–552C | 2371 | 321 |
| EH 7 | D | p276@42 – p285@10 | 551C–570A | 2908 | 402 |
| EH 7 | N | p285@10 – p285@41 | 569A–570C | 0 | 0 |
| EH 7 | P | p285@41 – p292@66 | 569C–584D | 3010 | 403 |
| DN 1 | D | p293@00 – p299@48 | 585A–598C | 2140 | 300 |
| DN 1 | N | p299@48 – p304@08 | 597C–608A | 35 | 8 |
| DN 1 | P | p304@08 – p318@22 | 607A–636B | 6105 | 772 |
| DN 2 | D | p318@22 – p326@20 | 635B–652B | 2729 | 357 |
| DN 2 | N | p326@20 – p329@09 | 651B–658A | 0 | 0 |
| DN 2 | P | p329@09 – p339@66 | 657A–678D | 4575 | 582 |
| DN 3 | D | p340@00 – p342@55 | 679A–684D | 986 | 140 |
| DN 3 | N | p342@55 – p343@66 | 683D–686D | 0 | 0 |
| DN 3 | P | p344@00 – p346@66 | 687A–692D | 1251 | 169 |
| DN 4 | D | p347@00 – p368@36 | 693A–736C | 7973 | 990 |
| DN 4 | N | p368@36 – p374@09 | 735C–748A | 3 | 3 |
| DN 4 | P | p374@09 – p407@66 | 747A–814D | 15470 | 1868 |
| DN 5 | D | p408@00 – p413@45 | 815A–826C | 2047 | 260 |
| DN 5 | N | p413@45 – p416@12 | 825C–832A | 0 | 0 |
| DN 5 | P | p416@12 – p427@66 | 831A–854D | 5293 | 626 |
| DN 6 | D | p428@00 – p429@37 | 855A–858C | 528 | 69 |
| DN 6 | N | p429@37 – p430@24 | 857C–860B | 0 | 0 |
| DN 6 | P | p430@24 – p433@10 | 859B–866A | 1237 | 151 |
| DN 7 | D | p433@10 – p437@13 | 865A–874A | 1494 | 190 |
| DN 7 | N | p437@13 – p438@66 | 873A–876D | 0 | 0 |
| DN 7 | P | p439@00 – p445@16 | 877A–890A | 2772 | 339 |
| DN 8 | D | p445@16 – p449@42 | 889A–898C | 1485 | 203 |
| DN 8 | N | p449@42 – p450@44 | 897C–900C | 0 | 0 |
| DN 8 | P | p450@44 – p455@11 | 899C–910A | 1790 | 240 |
| DN 9 | D | p455@11 – p459@22 | 909A–918B | 1309 | 181 |
| DN 9 | N | p459@22 – p461@41 | 917B–922C | 0 | 0 |
| DN 9 | P | p461@41 – p468@44 | 921C–936C | 2987 | 378 |
| DN 10 | D | p468@44 – p470@22 | 935C–940B | 540 | 75 |
| DN 10 | N | p470@22 – p472@20 | 939B–944B | 3 | 1 |
| DN 10 | P | p472@20 – p474@40 | 943B–948C | 959 | 123 |
| DN 11 | D | p474@40 – p478@39 | 947C–956C | 1323 | 183 |
| DN 11 | N | p478@39 – p480@22 | 955C–960B | 0 | 0 |
| DN 11 | P | p480@22 – p485@08 | 959B–970A | 2014 | 258 |
| DN 12 | D | p485@08 – p486@34 | 969A–972C | 389 | 59 |
| DN 12 | N | p486@34 – p487@31 | 971C–974B | 8 | 1 |
| DN 12 | P | p487@31 – p489@13 | 973B–978A | 687 | 93 |
| DN 13 | D | p489@13 – p492@18 | 977A–984B | 1061 | 136 |
| DN 13 | N | p492@18 – p493@35 | 983B–986C | 0 | 0 |
| DN 13 | P | p493@35 – p498@66 | 985C–996D | 2241 | 267 |
| MT 1 | D | p499@00 – p501@16 | 997A–1002A | 552 | 84 |
| MT 1 | N | p501@16 – p507@37 | 1001A–1014C | 8 | 2 |
| MT 1 | P | p507@37 – p512@66 | 1013C–1024D | 2212 | 289 |
| MT 2 | D | p513@00 – p513@37 | 1025A–1026C | 162 | 26 |
| MT 2 | N | p513@37 – p514@46 | 1025C–1028C | 1 | 1 |
| MT 2 | P | p514@46 – p516@51 | 1027C–1032D | 845 | 108 |
| MT 3 | D | p516@51 – p517@56 | 1031D–1034D | 369 | 51 |
| MT 3 | N | p517@56 – p518@44 | 1033D–1036C | 0 | 0 |
| MT 3 | P | p518@44 – p520@38 | 1035C–1040C | 795 | 101 |
| MT 4 | D | p520@38 – p520@66 | 1039C–1040D | 103 | 17 |
| MT 4 | N | p521@00 – p522@48 | 1041A–1044C | 1 | 1 |
| MT 4 | P | p522@48 – p523@48 | 1043C–1046C | 358 | 45 |
| MT 5 | D | p523@48 – p524@27 | 1045C–1048B | 220 | 29 |
| MT 5 | N | p524@27 – p529@55 | 1047B–1058D | 2 | 1 |
| MT 5 | P | p529@55 – p532@66 | 1057D–1064D | 1089 | 129 |
| Ep 1 | D | p533@00 – p533@53 | 1065A–1066D | 124 | 24 |
| Ep 1 | N | p533@53 – p534@47 | 1065D–1068C | 0 | 0 |
| Ep 2 | D | p534@47 – p535@12 | 1067C–1070A | 95 | 17 |
| Ep 2 | N | p535@12 – p535@40 | 1069A–1070C | 0 | 0 |
| Ep 3 | D | p535@40 – p535@66 | 1069C–1070D | 90 | 17 |
| Ep 3 | N | p536@00 – p536@26 | 1071A–1072B | 0 | 0 |
| Ep 4 | D | p536@26 – p537@05 | 1071B–1074A | 204 | 33 |
| Ep 4 | N | p537@05 – p537@36 | 1073A–1074C | 0 | 0 |
| Ep 5 | D | p537@36 – p538@09 | 1073C–1076A | 155 | 24 |
| Ep 5 | N | p538@09 – p538@66 | 1075A–1076D | 0 | 0 |
| Ep 6 | D | p539@00 – p539@27 | 1077A–1078B | 90 | 15 |
| Ep 6 | N | p539@27 – p539@35 | 1077B–1078C | 1 | 1 |
| Ep 7 | D | p539@35 – p541@52 | 1077C–1082D | 769 | 105 |
| Ep 7 | N | p541@52 – p542@39 | 1081D–1084C | 1 | 1 |
| Ep 8 | D | p542@39 – p550@56 | 1083C–1100D | 2922 | 398 |
| Ep 8 | N | p550@56 – p552@12 | 1099D–1104A | 0 | 0 |
| Ep 9 | D | p552@12 – p557@45 | 1103A–1114C | 1951 | 272 |
| Ep 9 | N | p557@45 – p559@18 | 1113C–1118B | 1 | 1 |
| Ep 10 | D | p559@18 – p560@12 | 1117B–1120A | 292 | 44 |
| Ep 10 | N | p560@12 – p560@39 | 1119A–1120C | 0 | 0 |
| Ep 11 (Latin, spurious) | L | p560@39 – p561@27 | 1119C–1122B | 3 | 2 |

Notes on the table:
- When a chapter ends at the foot of a page, the next span starts at the top of the next page.
- N spans count about 0 because the pipeline excludes the Greek inside Corderius's notes. So a wrong boundary between spans barely changes the D and P totals.
- CH 1's title page and every Greek chapter title are counted inside D.
- Pages that carry Dionysian text (D): **217**. Pages that carry the paraphrase (P): **276**. Pages carrying either: **462**.

### Greek words per chapter (Kraken, words across hyphens joined)

| | Dionysius | Pachymeres |
|---|---|---|
| CH 1–15 | 463, 1619, 508, 873, 254, 248, 1211, 823, 931, 294, 268, 306, 1444, 119, 2083 = **11,444** | 1621, 2742, 1474, 1711, 362, 558, 4928, 2813, 1627, 1456, 723, 701, 2537, 702, 5803 = **29,758** |
| EH 1–7 | 1270, 2179, 3726, 2133, 2565, 1274, 2908 = **16,055** | 2138, 2618, 4489, 2470, 2294, 2371, 3010 = **19,390** |
| DN 1–13 | 2140, 2729, 986, 7973, 2047, 528, 1494, 1485, 1309, 540, 1323, 389, 1061 = **24,004** | 6105, 4575, 1251, 15470, 5293, 1237, 2772, 1790, 2987, 959, 2014, 687, 2241 = **47,381** |
| MT 1–5 | 552, 162, 369, 103, 220 = **1,406** | 2212, 845, 795, 358, 1089 = **5,299** |
| Ep I–X | 124, 95, 90, 204, 155, 90, 769, 2922, 1951, 292 = **6,692** | — (in PG 4) |
| **Total** | **59,601** (8,288 lines) | **101,828** + Prooemium 1,593 + Epigrams 178 |

### Cross-check against Calfa

- **Page offset.** Calfa page = pdf page + 7 throughout. 455 pages align at that offset. The only exceptions are:
  - the four swapped leaves: Calfa 328→pdf 322, 329→321, 330→324, 331→323;
  - one empty Calfa page, 277.
- **What Calfa covers.** pdf 64–561, Greek only. It is missing:
  - CH 1's Dionysian text, pdf 60–62 ("Πᾶσα δόσις" is not in Calfa);
  - the Prooemium and the Epigrams;
  - 37 pages of notes only. These are the same pages on which Kraken has about 0 Greek, and they hold no D or P text.
- **Whole run, pdf 64–561.** Kraken 161,373 words, Calfa 160,081 (−0.8%).
- **EH, treatise-level check (pdf 185–292).** Calfa tokens are attributed to spans by alignment. Both columns below are compared without joining hyphenated words:

  | EH | Kraken | Calfa |
  |---|---|---|
  | Dionysius (D) | 16,769 | 15,970 |
  | Pachymeres (P) | 20,139 | 19,468 |

  With hyphens joined, Kraken's EH D figure is 16,055.
- **DN IV, pages of Dionysius only (pdf 348–367).** Kraken 7,549 against Calfa 7,477, with **94.0% of tokens agreeing** in sequence.
- **Pages that differ.** Only one page differs by more than 60 words: pdf 322, a swapped leaf (Kraken 382, Calfa 314).
- **Is Calfa independent?** Calfa is OCR of the **same edition from a different scan**: it has 7 more front pages and the leaves in the right order. Whether that scan is a different *physical copy* is **unknown** (rule 4b turns on this).

## 4. Kraken spot check (3 pages, top ~20 lines of the Greek column each, read against the plate)

| page | content | ~words | errors found |
|---|---|---|---|
| p70, col 139 (CH II, D) | Dionysius | ~150 | ζήτησς for ζήτησις (dropped ι); ἱερωτάτηνσο- (space lost); ἒν for ἐν (breathing and accent); οἷμαι for οἶμαι (accent) — **4, ≈2.7%** |
| p381, col 761 (DN IV, P) | Pachymeres | ~140 | "ἀντιλαμβάνεται·)" lost its "·)"; "§ VII." came out as "vii."; band letters glued as Greek capitals (συνά-Α, Εἶτα,B) — **0 letter errors** |
| p545, col 1089 (Ep VIII, D) | Dionysius | ~140 | "πλησιάζον Α" (hyphen lost, band letter read as alpha); παρεστηκότεςο (callout 76 read as ο and glued on) — **≈1 real error** |

The body text is clean: roughly **1–3% word error**, nearly all in accents, breathings and single letters. The systematic artifacts are:
- **band letters glued to the line end as Greek Α/Β**, which matters for `[b:]` capture;
- the occasional footnote callout read as ο;
- section marks (§) mangled.

Other callouts are dropped cleanly.

**Pages where Kraken found little or no Greek:**
- Inside pdf 60–561, pages with under 60 words: 63:0, 74:0, 75:16, 92:0, 93:0, 107:55, 138:14, 190:0, 203:0, 204:0, 224:0, 259:0, 270:15, 300:1, 301:0, 302:0, 327:0, 328:0, 343:0, 369:1, 370–373:0, 414:0, 415:0, 438:0, 460:0, 471:4, 479:0, 502–506:0, 521:1, 525:2, 526–528:0, 529:34, 534:42, 538:44, 542:55, 551:0, 558:0, 561:26. Every one is notes-only, or notes with a short D or P tail. **None is a missing Dionysian page.**
- In the Prolegomena, pp2, 31, 43 and 52 give 0 words.

## 5. The Latin facing column

- **Whose it is.** Facing Dionysius's text is **Balthasar Corderius's (Cordier's) Latin version**. The title page (p3) reads: "Interprete Balthasare Corderio, S.J."; edition of Cordier, "Tomus prior: universus Sancti textus, Georgii Pachymerae Paraphrasis Graece et Latine, cum Adnotationibus Balthasaris Corderii in singula capita"; Migne 1857.
- Pachymeres's paraphrase has its own facing Latin, and Corderius's notes are in Latin.
- Lansselius's version does **not** appear in PG 3; only his notes on Ep. XI do.
- **Twin sources on disk.**
  - Our PDF has no text layer.
  - `raw/pg-djvu/003.txt` (archive.org `patrologia-volumes` 003_djvu.txt) has 508,601 words of whole-page OCR, Greek and Latin mixed. It has **no page breaks and no coordinates**, and it is the same scan as ours.
  - **There is no `003_djvu.xml` on disk** (`raw/pg-djvu-xml/` has only 002, 017, 019). `data/volumes.json` lists `patrologia-volumes/003_text.pdf` as a text-layer variant that has not been downloaded.
  - So no x-range twin can be cut today without a download or a Latin OCR pass.
- **What a twin would cost.**
  - Dionysius only: **217 pages** (pdf 60–560).
  - Dionysius and the paraphrase: **462 pages**.
- **A second, independent Latin is on disk:** Eriugena's *Versio operum S. Dionysii*, PL 122.1025–1194C, TEI `sources/pl/tei/9184.xml`, 55,995 words. Its heads cover the whole corpus: CH 1–15, EH 1–7, DN 1–13, MT 1–5 and Ep I–X, after a *Testimonia* section. It is a different translation of a 9th-century Greek exemplar, not a twin of Cordier's column. It is queued as E8 in `translate/ERIUGENA-QUEUE.md`.

## 6. Apparatus at the foot

- **Variae lectiones** stand under Dionysius's text on most D pages. The sigla are listed on p60: B, Ch, D, M, P, S, Sar, Sc, V, Ver.
- There are also scripture references and short footnotes under Pachymeres's paraphrase, including the "Vide Scholia S. Maximi tom. II" pointer.
- Kraken excludes the footnotes, so it recognised the heading on only 42 pages; that figure is an undercount.
- In `raw/pg-djvu/003.txt`, "LECTIONES" occurs **201 times** over the whole volume. That is an upper bound, since it includes running text and index mentions. There is no page-level count yet.

## 7. Witnesses

| witness | what it is | on disk | independent copy? |
|---|---|---|---|
| `raw/pg-pdf/003.pdf` | archive.org `Patrologia_Graeca_vol_003` scan (2009, PDFCreator) | yes, plus Kraken for all 596 pages | — base |
| `raw/pg-djvu/003.txt` | archive.org `patrologia-volumes` OCR | yes | **no**: same scan, same leaf swap |
| Calfa PG003 | Greek-only OCR of the same edition, different scan | yes | unknown (different scan; physical copy not established) |
| Google Books PwQRAAAAYAAJ, ALfUAAAAMAAJ, 6foUAAAAQAAJ, Ig9KAAAAcAAJ | listed in `data/volumes.json` | **no** | candidates for a second physical copy |
| Eriugena *Versio* (PL 122) | Latin translation, a different text | yes (TEI) | independent, but a different text |
| myriobiblos | `raw/mirrors/myriobiblos-maximos` holds Maximus only | no Dionysius | — |

## 8. PG 4 (the companion volume), sampled

- `raw/pg-pdf/004.pdf`, 564 pp. This is archive.org `patrologiaecursu04mignuoft` (Toronto), a different source type. Kraken `raw/kraken/pg-004/` has all 564 pages.
- The PG 4 Elenchus (pdf 10) lists **Scholia sancti Maximi in opera beati Dionysii, col 13** and **Scriptores varii Vitae S. Dionysii Areopagitae, col 577**, followed by Mai's note on the scholia of Germanus and Maximus.
- Running heads, sampled:

  | pdf | running head |
  |---|---|
  | 15 | "S. MAXIMI PROLOGUS IN OPERA S. DIONYSII" |
  | 20–250 | "APPENDIX AD OPERA S. DIONYSII AREOPAGITAE" |
  | 300–400 | "S. DIONYSII AREOPAGITAE" |
  | 450 | "DE S. DIONYSII AREOPAGITAE VITA ET SCRIPTIS" |
  | 500 | "DE S. DIONYSIO EIUSQUE SCRIPTIS" |
  | 530 | "R. P. B. M. DE RUBEIS" |
  | 550 | "S. DIONYSIUS AREOPAGITA" |

- **Where Pachymeres's paraphrase of the Epistles sits in PG 4 was not located.** Neither was the column map of the scholia. PG 4 was not calibrated.

## 9. English translations **[own knowledge, not verified; no web search]**

- **John Parker**, *The Works of Dionysius the Areopagite*, 2 vols., 1897–99. Complete: DN, MT, Ep, CH, EH, and the Liturgy. Public domain.
- **C. E. Rolt**, *Dionysius the Areopagite on the Divine Names and the Mystical Theology*, 1920. Public domain in the US.
- The Shrine of Wisdom editions of MT and CH, 1920s–40s. Rights unclear.
- **Thomas L. Campbell**, *The Ecclesiastical Hierarchy*, 1955 dissertation and 1981 UPA. In copyright.
- **John D. Jones**, *The Divine Names and Mystical Theology*, Marquette 1980. In copyright.
- **Colm Luibheid and Paul Rorem**, *Pseudo-Dionysius: The Complete Works*, Paulist 1987. In copyright; the standard one.
- Middle English *Deonise Hid Divinite*, the Cloud author's version of MT.
- **Pachymeres's paraphrase: no English translation known to me.**
- Scholia: Rorem and Lamoreaux, *John of Scythopolis and the Dionysian Corpus* (1998), has partial English. `MAXIMUS-QUEUE.md` notes "Harrington partial".
- The modern critical edition is the Göttingen *Corpus Dionysiacum*: Suchla, DN, 1990; Heil and Ritter, CH, EH, MT and Ep, 1991. It is relevant to the critical-edition ruling in `MAXIMUS-PRINT-PLAN.md`.
