# CENSUS: C1 = 11527 Benjamin major (final chunk numbers 0000-0054; target 1220)
Made 2026-12-25 by `sweep/census11527.py` from `src/latin/11527/*.md` after patching and chunking. Files: `CENSUS-NOTES.tsv` (every note), `CENSUS-TERMS.tsv` (term, column with band letter, count: the term table by column, complete), `CENSUS-FORMULAS.tsv`, `CENSUS-SHARED.tsv`.
Honest limits: counts are mechanical (regex over case-folded forms, no lemmatiser); the six-formula table finds the printed wordings of formulas 1-5 and some of 6 (formula 6 is often written "Sextum supra rationem, et videtur esse ..." and is caught only where it reads "supra rationem et praeter rationem"); it is a finding aid, not a reading. Scripture collation is by the words before the locator against the cited chapter only (locators carry no verse numbers).

## Notes sorted
213 `<note>` tags (215 by a raw line count: 2 tags wrapped over a line end are counted twice there; the chunker validates 213). **All 213 are inline Scripture locators** (`(Psal. CXXXI)`, 10 of them `(ibid.)`, one double `(Isa. LXIV; I Cor. II.)`). The plate prints each of them in the running text in italic or roman brackets, so they are not foot notes. There is no foot note, marginal note, asterisk or letter key, *al.* variant or figure anywhere in the 70 sheets seen (FOOT-INVENTORY.tsv); `data/plate-notes/11527.tsv` and `data/plate-figures/11527.tsv` are therefore not created. `(Philipo. II)` etc. in the TEI are Migne's own forms (patched nowhere).

## Shared runs of 8+ words (CENSUS-SHARED.tsv)
278 runs, 2,800 words, against Victorine TEI 11052-11093 and 11526-11556. **Every one of the long runs is Scripture** (Wisdom 7:17-20, Eccle 9:12, Cant 3:6, 1 Cor 12:8-10, 2 Cor 3:18, Ps 41:4, Apc 3:20, Rom 5:5, Is 40:17, Jo 3:8, 2 Tim 4:8, Ps 49:23, Cant 8:5 ...); the longest are 22 words (Wis 7:17-20 and Eccle 9:12, both also in 11535 *De eruditione hominis interioris*). **No run of Richard's own prose is shared with 11528, 11541, 11544, 11526, 11072, 11073 or 11530** at 8 words or more (the run against 11528 at 0089D/0004D is Rom 1:20, "invisibilia Dei a creatura mundi ...", 13 words; 11530 shares Rom 1:20 and Rom 5:5). Live in English (`src/english/<idno>` exists) for 11528, 11541, 11544, 11530, 11073 and many others: see column 7 of the table; every shared run is a Vulgate verse, so the translator takes the Vulgate wording from the repo's own Scripture handling, not from those translations (and never opens them).

## Term table (regex counts over `src/latin/11527/*.md`; case-folded; no lemmatiser; markers and notes stripped)

Alphabetic words counted: 54,128. T = title block, I-V = Books I-V, N = Nonnullae allegoriae. A hit is an occurrence of a form, not proof of a sense. Columns are printed column numbers with band letters dropped; the per-column and per-band counts for every term are in `CENSUS-TERMS.tsv`.

| term | total | T | I | II | III | IV | V | N | first col | where |
|---|---|---|---|---|---|---|---|---|---|---|
| cogitatio | 36 | 0 | 12 | 11 | 9 | 2 | 2 | 0 | 0066A | 22 columns, densest 0066x4, 0067x3, 0068x5, 0080x2, 0102x2, 0110x2, 0130x2, 0132x2 (full list in CENSUS-TERMS.tsv) |
| cogitare | 11 | 0 | 1 | 2 | 2 | 3 | 3 | 0 | 0068B | 0068, 0096, 0099, 0116, 0131, 0138, 0139, 0165, 0184, 0186, 0190 |
| meditatio | 28 | 0 | 14 | 0 | 0 | 2 | 12 | 0 | 0066C | 0066x4, 0067x3, 0068x7, 0151, 0155, 0180x5, 0181x2, 0182x2, 0184, 0189, 0190 |
| meditari | 4 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0068B | 0068, 0084, 0116, 0151 |
| contemplatio | 308 | 1 | 76 | 57 | 42 | 76 | 37 | 19 | 0063B | 102 columns, densest 0065x8, 0075x7, 0077x7, 0078x9, 0099x8, 0138x7, 0164x9, 0166x7 (full list in CENSUS-TERMS.tsv) |
| contemplari | 36 | 0 | 7 | 10 | 8 | 8 | 3 | 0 | 0067B | 27 columns, densest 0067x2, 0068x1, 0069x2, 0090x2, 0095x4, 0117x2, 0123x2, 0164x2 (full list in CENSUS-TERMS.tsv) |
| speculatio | 72 | 0 | 5 | 23 | 14 | 18 | 1 | 11 | 0069D | 46 columns, densest 0071x3, 0083x3, 0091x2, 0094x3, 0095x3, 0135x4, 0163x3, 0198x5 (full list in CENSUS-TERMS.tsv) |
| speculari | 7 | 0 | 1 | 0 | 1 | 3 | 1 | 1 | 0070D | 0070, 0129, 0147, 0151, 0167, 0178, 0193 |
| consideratio | 117 | 0 | 7 | 36 | 48 | 17 | 2 | 7 | 0069B | 54 columns, densest 0079x5, 0083x4, 0084x5, 0092x4, 0123x4, 0126x4, 0127x8, 0129x4 (full list in CENSUS-TERMS.tsv) |
| considerare | 32 | 0 | 3 | 12 | 3 | 11 | 3 | 0 | 0069C | 20 columns, densest 0069x1, 0082x4, 0083x2, 0099x2, 0129x2, 0156x4, 0160x3, 0161x2 (full list in CENSUS-TERMS.tsv) |
| admiratio | 82 | 0 | 11 | 24 | 9 | 12 | 20 | 6 | 0063C | 40 columns, densest 0068x3, 0073x3, 0084x6, 0102x3, 0107x4, 0178x8, 0181x5, 0193x4 (full list in CENSUS-TERMS.tsv) |
| admirari | 6 | 0 | 0 | 3 | 3 | 0 | 0 | 0 | 0079D | 0079, 0100, 0107, 0123, 0129, 0132 |
| imaginatio | 109 | 0 | 59 | 27 | 13 | 7 | 2 | 1 | 0067A | 24 columns, densest 0070x12, 0071x11, 0073x8, 0074x14, 0077x8, 0089x13, 0099x6, 0138x6 (full list in CENSUS-TERMS.tsv) |
| imaginari | 10 | 0 | 3 | 1 | 2 | 2 | 0 | 2 | 0071B | 0071, 0077x2, 0089, 0118x2, 0138, 0162, 0193, 0195 |
| ratio | 301 | 0 | 102 | 60 | 15 | 101 | 4 | 19 | 0067A | 65 columns, densest 0070x13, 0071x14, 0072x16, 0073x22, 0074x15, 0136x18, 0137x22, 0156x12 (full list in CENSUS-TERMS.tsv) |
| rationalis | 33 | 0 | 0 | 2 | 7 | 15 | 0 | 9 | 0091A | 0091x2, 0118, 0121, 0122x2, 0127, 0129, 0131, 0142x2, 0144, 0161x3, 0162x5, 0163x3, 0167, 0191x3, 0195, 0197x5 |
| ratiocinatio | 49 | 0 | 25 | 6 | 3 | 11 | 1 | 3 | 0069B | 25 columns, densest 0070x2, 0071x7, 0073x5, 0074x7, 0089x3, 0114x2, 0135x2, 0137x3 (full list in CENSUS-TERMS.tsv) |
| intelligentia | 119 | 0 | 42 | 10 | 22 | 23 | 16 | 6 | 0065C | 53 columns, densest 0067x10, 0071x4, 0073x10, 0074x11, 0117x5, 0148x4, 0165x3, 0173x3 (full list in CENSUS-TERMS.tsv) |
| intelligere | 86 | 0 | 15 | 19 | 2 | 15 | 16 | 19 | 0065A | 43 columns, densest 0065x3, 0072x3, 0078x5, 0085x5, 0167x5, 0195x5, 0197x4, 0200x4 (full list in CENSUS-TERMS.tsv) |
| intellectus | 26 | 0 | 2 | 0 | 12 | 6 | 3 | 3 | 0071C | 18 columns, densest 0071x1, 0077x1, 0109x3, 0119x3, 0122x2, 0136x2, 0151x2, 0191x2 (full list in CENSUS-TERMS.tsv) |
| intellectibilia | 8 | 0 | 6 | 0 | 0 | 0 | 1 | 1 | 0072C | 0072x3, 0073x3, 0178, 0197 |
| sensus | 93 | 0 | 7 | 28 | 28 | 12 | 11 | 7 | 0063B | 45 columns, densest 0082x6, 0096x10, 0114x4, 0118x5, 0119x7, 0128x3, 0136x5, 0191x4 (full list in CENSUS-TERMS.tsv) |
| sensibilia | 4 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0071C | 0071, 0072x2, 0096 |
| intelligibilia | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0071C | 0071, 0072x3, 0073 |
| dilatatio | 13 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0169D | 0169x2, 0170, 0171x4, 0172x5, 0178 |
| sublevatio | 23 | 0 | 2 | 0 | 0 | 4 | 17 | 0 | 0072A | 0072x2, 0147, 0148, 0165, 0166, 0169x2, 0170, 0171x2, 0172x3, 0173x4, 0178, 0179, 0180, 0187x2 |
| alienatio | 26 | 0 | 0 | 0 | 0 | 6 | 20 | 0 | 0148B | 17 columns, densest 0148x1, 0155x2, 0164x1, 0169x2, 0170x4, 0171x2, 0186x2, 0192x3 (full list in CENSUS-TERMS.tsv) |
| excessus | 62 | 0 | 0 | 0 | 3 | 27 | 32 | 0 | 0114D | 29 columns, densest 0140x4, 0148x3, 0155x3, 0164x4, 0166x6, 0169x4, 0174x6, 0175x3 (full list in CENSUS-TERMS.tsv) |
| excedere | 46 | 0 | 5 | 2 | 1 | 14 | 22 | 2 | 0068B | 31 columns, densest 0068x2, 0100x2, 0135x3, 0138x3, 0164x3, 0171x2, 0173x2, 0175x3 (full list in CENSUS-TERMS.tsv) |
| extasis | 6 | 0 | 0 | 0 | 0 | 2 | 4 | 0 | 0148C | 0148, 0164, 0176, 0180, 0181, 0184 |
| volatus | 13 | 0 | 3 | 1 | 0 | 7 | 1 | 1 | 0066D | 0066, 0069, 0075, 0091, 0135, 0136x2, 0139, 0145, 0154, 0164, 0173, 0198 |
| volatum | 9 | 0 | 2 | 1 | 0 | 5 | 0 | 1 | 0069A | 0069, 0075, 0091, 0135, 0136x2, 0145, 0154, 0198 |
| volare | 11 | 0 | 6 | 0 | 1 | 1 | 2 | 1 | 0075C | 0075x4, 0076x2, 0117, 0145, 0171, 0173, 0198 |
| penna | 15 | 0 | 4 | 0 | 0 | 3 | 5 | 3 | 0075B | 0075, 0076x3, 0136, 0140, 0152, 0173x5, 0193x3 |
| ala | 48 | 0 | 20 | 0 | 0 | 19 | 3 | 6 | 0069A | 17 columns, densest 0075x9, 0076x10, 0144x4, 0145x6, 0150x2, 0173x3, 0193x3, 0198x2 (full list in CENSUS-TERMS.tsv) |
| industria | 58 | 0 | 4 | 9 | 8 | 4 | 30 | 3 | 0066D | 27 columns, densest 0078x2, 0083x5, 0092x3, 0127x3, 0166x2, 0170x7, 0173x9, 0194x3 (full list in CENSUS-TERMS.tsv) |
| gratia | 113 | 1 | 17 | 2 | 25 | 30 | 31 | 7 | 0063B | 48 columns, densest 0065x10, 0126x6, 0133x6, 0134x5, 0166x5, 0168x5, 0169x6, 0170x4 (full list in CENSUS-TERMS.tsv) |
| arca | 201 | 1 | 31 | 93 | 17 | 10 | 14 | 35 | 0063B | 46 columns, densest 0063x9, 0064x7, 0065x9, 0077x6, 0092x10, 0100x10, 0194x12, 0195x10 (full list in CENSUS-TERMS.tsv) |
| deauratio | 38 | 0 | 3 | 14 | 13 | 0 | 0 | 8 | 0077A | 0077x3, 0085x5, 0087x3, 0088x4, 0094, 0106, 0111x5, 0112x5, 0113x2, 0115, 0193x2, 0195x4, 0199x2 |
| deaurare | 61 | 0 | 4 | 29 | 14 | 0 | 0 | 14 | 0065C | 20 columns, densest 0077x3, 0085x7, 0087x10, 0088x6, 0111x5, 0112x5, 0195x5, 0199x4 (full list in CENSUS-TERMS.tsv) |
| corona | 58 | 0 | 3 | 32 | 8 | 1 | 0 | 14 | 0077A | 0077x3, 0090x5, 0091x8, 0092x5, 0094x8, 0095x5, 0105, 0113x2, 0114x4, 0115, 0124, 0141, 0195x5, 0199x2, 0200x6, 0202 |
| propitiatorium | 126 | 0 | 3 | 7 | 60 | 35 | 0 | 21 | 0077A | 33 columns, densest 0111x6, 0113x9, 0116x8, 0128x7, 0142x5, 0144x7, 0163x8, 0197x9 (full list in CENSUS-TERMS.tsv) |
| cherubim | 101 | 0 | 6 | 0 | 0 | 86 | 0 | 9 | 0077A | 26 columns, densest 0078x5, 0135x5, 0143x8, 0156x8, 0160x10, 0161x15, 0163x7, 0198x7 (full list in CENSUS-TERMS.tsv) |
| mentis excessus (phrase) | 44 | 0 | 0 | 0 | 3 | 20 | 21 | 0 | 0114D | 24 columns, densest 0114x2, 0148x3, 0164x5, 0166x6, 0167x2, 0169x3, 0174x3, 0175x3 (full list in CENSUS-TERMS.tsv) |
| liber volatus | 2 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0066D | 0066, 0164 |

### The six contemplation formulas (every place; `CENSUS-FORMULAS.tsv`)

- **F1 in imaginatione secundum imaginationem**: 2: 0085A, 0089A
- **F2 in imaginatione secundum rationem**: 5: 0070B, 0070D, 0070D, 0089A, 0095D
- **F3 in ratione secundum imaginationem**: 7: 0070B, 0071A, 0071B, 0077C, 0099A, 0099B, 0099C
- **F4 in ratione secundum rationem**: 3: 0070B, 0071B, 0077D
- **F5 supra rationem, non praeter rationem (sed non / non tamen / nec tamen)**: 10: 0070B, 0072A, 0072B, 0074B, 0078C, 0137A, 0137D, 0142D, 0156A, 0198A
- **F6 supra rationem et praeter rationem (also sed etiam)**: 3: 0137A, 0138A, 0148B

## Negatives per chunk (non, nec/neque, nisi, nihil/nullus/nemo/nusquam...)

| chunk | cols | words | non | nec/neque | nisi | nihil/nullus.. | all | per 1000 |
|---|---|---|---|---|---|---|---|---|
| 0000 | 0063B-0066C | 1198 | 10 | 2 | 4 | 8 | 24 | 20.0 |
| 0001 | 0066D-0068C | 777 | 3 | 0 | 0 | 4 | 7 | 9.0 |
| 0002 | 0068D-0070B | 691 | 2 | 1 | 0 | 2 | 5 | 7.2 |
| 0003 | 0070C-0072C | 829 | 7 | 1 | 1 | 5 | 14 | 16.9 |
| 0004 | 0072D-0075A | 1016 | 8 | 1 | 1 | 3 | 13 | 12.8 |
| 0005 | 0075B-0077D | 1119 | 7 | 1 | 3 | 8 | 19 | 17.0 |
| 0006 | 0078A-0080B | 831 | 7 | 3 | 1 | 2 | 13 | 15.6 |
| 0007 | 0080C-0083A | 1115 | 9 | 5 | 3 | 7 | 24 | 21.5 |
| 0008 | 0083B-0085D | 1085 | 6 | 4 | 0 | 0 | 10 | 9.2 |
| 0009 | 0086A-0089A | 1198 | 15 | 9 | 0 | 5 | 29 | 24.2 |
| 0010 | 0089B-0091C | 1036 | 9 | 5 | 0 | 1 | 15 | 14.5 |
| 0011 | 0091D-0094B | 1039 | 6 | 2 | 1 | 4 | 13 | 12.5 |
| 0012 | 0094C-0095D | 546 | 7 | 2 | 1 | 2 | 12 | 22.0 |
| 0013 | 0096A-0099A | 1302 | 19 | 2 | 4 | 4 | 29 | 22.3 |
| 0014 | 0099B-0101D | 1101 | 4 | 2 | 1 | 8 | 15 | 13.6 |
| 0015 | 0102A-0104C | 1104 | 12 | 1 | 0 | 9 | 22 | 19.9 |
| 0016 | 0104D-0107C | 1251 | 9 | 3 | 1 | 11 | 24 | 19.2 |
| 0017 | 0107D-0110C | 1065 | 11 | 6 | 0 | 8 | 25 | 23.5 |
| 0018 | 0110D-0111D | 494 | 0 | 0 | 2 | 2 | 4 | 8.1 |
| 0019 | 0112A-0113D | 795 | 14 | 0 | 1 | 3 | 18 | 22.6 |
| 0020 | 0114A-0115A | 509 | 8 | 5 | 0 | 3 | 16 | 31.4 |
| 0021 | 0115B-0117C | 1040 | 12 | 1 | 1 | 6 | 20 | 19.2 |
| 0022 | 0117D-0119D | 882 | 6 | 2 | 2 | 3 | 13 | 14.7 |
| 0023 | 0120A-0122B | 1045 | 6 | 5 | 1 | 4 | 16 | 15.3 |
| 0024 | 0122C-0125A | 1085 | 16 | 2 | 0 | 2 | 20 | 18.4 |
| 0025 | 0125B-0128A | 1131 | 12 | 3 | 4 | 6 | 25 | 22.1 |
| 0026 | 0128B-0131A | 1192 | 6 | 4 | 0 | 12 | 22 | 18.5 |
| 0027 | 0131B-0133B | 927 | 2 | 3 | 0 | 2 | 7 | 7.6 |
| 0028 | 0133C-0136D | 1219 | 6 | 7 | 1 | 2 | 16 | 13.1 |
| 0029 | 0137A-0139C | 1097 | 16 | 3 | 3 | 13 | 35 | 31.9 |
| 0030 | 0139D-0141D | 836 | 6 | 3 | 4 | 7 | 20 | 23.9 |
| 0031 | 0142A-0144D | 1193 | 11 | 2 | 2 | 4 | 19 | 15.9 |
| 0032 | 0145A-0148A | 1190 | 6 | 3 | 3 | 0 | 12 | 10.1 |
| 0033 | 0148B-0150D | 1089 | 14 | 1 | 0 | 1 | 16 | 14.7 |
| 0034 | 0151A-0152C | 700 | 5 | 1 | 1 | 5 | 12 | 17.1 |
| 0035 | 0152D-0154A | 590 | 7 | 2 | 1 | 1 | 11 | 18.6 |
| 0036 | 0154B-0156A | 761 | 9 | 0 | 3 | 1 | 13 | 17.1 |
| 0037 | 0156B-0158A | 848 | 10 | 3 | 0 | 22 | 35 | 41.3 |
| 0038 | 0158B-0160B | 916 | 23 | 3 | 1 | 3 | 30 | 32.8 |
| 0039 | 0160C-0163A | 1173 | 13 | 4 | 0 | 0 | 17 | 14.5 |
| 0040 | 0163B-0164C | 509 | 4 | 1 | 0 | 0 | 5 | 9.8 |
| 0041 | 0164D-0166C | 832 | 5 | 2 | 2 | 0 | 9 | 10.8 |
| 0042 | 0166D-0169D | 1235 | 14 | 5 | 2 | 4 | 25 | 20.2 |
| 0043 | 0170A-0172D | 1135 | 4 | 3 | 6 | 2 | 15 | 13.2 |
| 0044 | 0173A-0175D | 1172 | 10 | 2 | 6 | 3 | 21 | 17.9 |
| 0045 | 0176A-0178A | 863 | 6 | 0 | 5 | 0 | 11 | 12.7 |
| 0046 | 0178B-0180D | 1052 | 11 | 1 | 5 | 4 | 21 | 20.0 |
| 0047 | 0181A-0182C | 777 | 10 | 1 | 7 | 0 | 18 | 23.2 |
| 0048 | 0182D-0184D | 843 | 14 | 4 | 2 | 0 | 20 | 23.7 |
| 0049 | 0185A-0187C | 1053 | 12 | 2 | 5 | 2 | 21 | 19.9 |
| 0050 | 0187D-0190B | 1179 | 12 | 6 | 7 | 14 | 39 | 33.1 |
| 0051 | 0190C-0192C | 708 | 2 | 0 | 2 | 1 | 5 | 7.1 |
| 0052 | 0191C-0195B | 1148 | 7 | 0 | 4 | 4 | 15 | 13.1 |
| 0053 | 0195C-0198D | 1496 | 9 | 11 | 2 | 7 | 29 | 19.4 |
| 0054 | 0199A-0202B | 1111 | 9 | 3 | 5 | 1 | 18 | 16.2 |
| all | | 54128 | 488 | 148 | 111 | 235 | 982 | 18.1 |

## Notes and Scripture collation

213 `<note>` tags (213 by the chunker's count, 215 by a raw line grep: the 2 extra are tags wrapped over a line end). ALL are inline Scripture locators of the form `(Psal. CXXXI)`, 10 are `(ibid.)`; no foot note, marginal note or *al.* in the TEI. Full table: `CENSUS-NOTES.tsv`. Collation is mechanical: the words before the locator (the italic span if there is one) are compared with every verse and every verse pair of the CITED chapter in `sources/vulgate/clementine-flat.txt` (folded u/v, i/j, ae/e); run = longest common run of words. Locators give book and chapter only (no verse numbers), so that is all that can be checked.

Verdict counts: ok 164, no-match 23, NO-MATCH 14, weak 12

### Locators whose quotation does NOT match the cited chapter (candidates for wrong locator, or a paraphrase)

| # | chunk | col | locator | verdict | words before the locator |
|---|---|---|---|---|---|
| 4 | 0000 | 0064B | (Sap. VII) | no-match (paraphrase or short) Sap 7 | autem non dubito quin ipsa sit que uincit malitiam |
| 7 | 0000 | 0064D | (Luc. X) | no-match (paraphrase or short) Lc 10 | sed que est ista pars optima quam maria elegit |
| 11 | 0000 | 0066B | (Thren. I) | no-match (paraphrase or short) Lam 1 | et hinc est quod hostes derident sabbata eorum |
| 12 | 0000 | 0066B | (Joan. XII) | no-match (paraphrase or short) Jo 12 | glorificauit apud semetipsum claritate quam habuit ante mundi constitutionem |
| 14 | 0000 | 0066B | (Psal. L) | NO-MATCH in Ps 50; best elsewhere Lc 24 run6 | candorem glorie et esset uere decandidatus super niuem dealbatus |
| 15 | 0000 | 0066B | (I Petr. I) | no-match (paraphrase or short) 1Ptr 1 | spiritibus angelorum et talis in quem desiderent angeli prospicere |
| 20 | 0002 | 0070A | (Isa. LIX) | NO-MATCH in Is 59; best elsewhere Is 49 run7 | leua in circuitu oculos tuos et uide |
| 21 | 0005 | 0075B | (Psal. XLV.) | NO-MATCH in Ps 45; best elsewhere Ps 54 run7 | mihi dabit pennas sicut columbe et uolabo et requiescam |
| 32 | 0006 | 0079D | (Psal. CXVIII) | NO-MATCH in Ps 118; best elsewhere Ps 112 run9 | a solis ortu usque ad occasum laudabile nomen domini |
| 34 | 0007 | 0080C | (Eccle. VII) | no-match (paraphrase or short) Ecl 7 | se questionibus infinitis et tradidit deus mundum disputationi eorum |
| 45 | 0009 | 0086A | (Psal. LV) | no-match (paraphrase or short) Ps 55 | tua abyssus multa |
| 64 | 0013 | 0098A | (Psal. XLVIII) | no-match (paraphrase or short) Ps 48 | pacis mee in quo sperabam qui edebat panes meos |
| 65 | 0013 | 0098A | (ibid.) | NO-MATCH in Ps 48; best elsewhere Ps 54 run7 | dulces capiebat cibos in domo dei ambulauimus cum consensu |
| 70 | 0019 | 0112A | (I Cor. I) | no-match (paraphrase or short) 1Cor 1 | gloriari oportet non in te sed in domino gloriare |
| 91 | 0023 | 0120B | (Cant. V) | NO-MATCH in Ct 5; best elsewhere Ct 1 run12 | diligit anima mea ubi pascas ubi cubes in meridie |
| 95 | 0024 | 0122D | (Job VI) | no-match (paraphrase or short) Job 6 | si quid ignoraui ignorantia mea mecum est |
| 96 | 0024 | 0123A | (Psal. LXXVIII.) | NO-MATCH in Ps 78; best elsewhere Ps 72 run11 | in celo et a te quid uolui super terram |
| 99 | 0024 | 0124D | (I Cor. XV.) | no-match (paraphrase or short) 1Cor 15 | comedamus et bibamus eras enim moriemur |
| 129 | 0031 | 0144B | (II Cor. XVIII) | NO-MATCH in 2Cor 18; best elsewhere 2Cor 12 run9 | siue in corpore siue extra corpus nescio deus scit |
| 131 | 0032 | 0145D | (III Reg. XIX) | no-match (paraphrase or short) 3Rg 19 | hinc est quod elias in spelunce sue ostio stabat |
| 134 | 0032 | 0148A | (I Cor. III) | NO-MATCH in 1Cor 3; best elsewhere 2Cor 3 run14 | transformamur a claritate in claritatem tanquam a domini spiritu |
| 148 | 0037 | 0157A | (Jac. V) | NO-MATCH in Jac 5; best elsewhere Jac 1 run6 | non est transmutatio nec uicissitudinis obumbratio |
| 149 | 0038 | 0158C | (Jac. V) | NO-MATCH in Jac 5; best elsewhere Jac 1 run8 | apud quem non est transmutatio nec uicissitudinis obumbratio |
| 156 | 0042 | 0169C | (Dan. VIII) | no-match (paraphrase or short) Dan 8 | a somno uisum somnium ad memoriam reuocare non potuit |
| 157 | 0042 | 0169C | (Gen. XLIII) | no-match (paraphrase or short) Gn 43 | hinc est quod rex pharao somnium uidit uisumque retinuit |
| 168 | 0044 | 0173B | (Deut. XXXI) | NO-MATCH in Dt 31; best elsewhere Dt 32 run5 | suas et assumpsit eas atque portauit in humeris suis |
| 182 | 0047 | 0180D | (III Reg. X) | no-match (paraphrase or short) 3Rg 10 | propositis enigmatibus uniuersa ab eo didicit que illi proponebat |
| 183 | 0047 | 0181A | (Act. XII) | no-match (paraphrase or short) Act 12 | angelus cum luce uisitans a torporis sui somno excutit |
| 188 | 0048 | 0183A | (Act. XII) | no-match (paraphrase or short) Act 12 | mirabiliter eripitur quam crudeliter prius a crudelitatis ministris cruciabatur |
| 189 | 0048 | 0183C | (Joan. II) | no-match (paraphrase or short) Jo 2 | eius docebit uos de omnibus |
| 190 | 0048 | 0183D | (Psal. XLVI) | NO-MATCH in Ps 46; best elsewhere Ps 56 run6 | misit de celo et liberauit me |
| 191 | 0048 | 0183D | (ibid.) | NO-MATCH in Ps 46; best elsewhere Ps 56 run5 | misericordiam suam et ueritatem suam et eripuit animam meam |
| 194 | 0049 | 0185B | (Job XXX.) | no-match (paraphrase or short) Job 30 | sub sentibus esse delicias computant |
| 195 | 0049 | 0185B | (Isai. XLVIII) | no-match (paraphrase or short) Is 48 | non est impiis gaudere dicit dominus |
| 202 | 0049 | 0187B | (I Cor. XIII) | no-match (paraphrase or short) 1Cor 13 | arcana saltem per speculum et in enigmate uidere ualeant |
| 205 | 0050 | 0188D | (Psal. LXVII) | no-match (paraphrase or short) Ps 67 | renuit consolari anima mea |
| 208 | 0050 | 0189D | (IV Reg. III) | no-match (paraphrase or short) 4Rg 3 | hausit osque suum e uicino in uerba prophetie relaxauit |

### Exodus 25 wherever quoted (locator `Exod. XXV`) with the Vulgate wording alongside

- chunk 0028 col 0135B `(Exod. XXV)`: ...propitiatorii tegant expandentes alas et operientes oraculum respiciantque se mutuo uersis uultibus in propitiatorium  -> ok Ex 25:19 run25
- chunk 0031 col 0142A `(Exod. XXV)`: ...cherubin unus sit in latere uno et alter in altero  -> ok Ex 25:18 run9
- chunk 0031 col 0143D `(Exod. XXV)`: ...utrumque latus propitiatorii tegant expandentes alas et operientes oraculum  -> ok Ex 25:19 run9
- chunk 0037 col 0156A `(Exod. XXV)`: ...mutuo uersis uultibus in propitiatorium  -> ok Ex 25:19 run5
- chunk 0040 col 0163B `(Exod. XXV)`: ...et de medio duorum cherubin  -> ok Ex 25:21 run3
- chunk 0041 col 0166A `(Exod. XXV)`: ...uide ut omnia facias sicut tibi in monte monstrata sunt  -> weak Ex 25:39 run3

## Isaiah 7:9 and Exodus 25
- **Isa. 7:9** at 88D (note `(Isa. VII)`): the plate prints the Old Latin form "Si non credideritis non intelligetis" (Vulgate: "si non credideritis non permanebitis"). s262 prints it so; it is Richard's/Migne's wording, not a TEI fault; kept (FLAGS-S49).
- **Exodus 25** is cited with the locator `(Exod. XXV)` six times (above); the quoted wording is Vulgate Ex 25:18-19, 25:21 and 25:39-40 (the "monstrata sunt" clause is 25:40 in the Vulgate, flagged weak by the script because the quotation is partial). Exodus 25 is also discussed without a locator throughout Books II-IV (arca, propitiatorium, cherubim, circuli, vectes); the term table gives every column.

## Wrong or doubtful locators (mechanical)
The table under "does NOT match" above lists every note whose words are not found in the cited chapter. The clear wrong locators (words found elsewhere, run of 5 to 14 words) are: (Psal. XLV.) at 75B, quotation is Ps 54:7; (Psal. CXVIII) at 79D, Ps 112:3; (Isa. LIX) at 70A, Is 49:18; (Cant. V) at 120B, Ct 1:6 (run of 12); (Psal. LXXVIII.) at 123A, Ps 72:25; (II Cor. XVIII) at 144B, 2 Cor 12:2-3; (I Cor. III) at 148A, 2 Cor 3:18 (run of 14); (Jac. V) at 157A, 158C, Jac 1:17; (Deut. XXXI) at 173B, Dt 32:11; (Psal. XLVI) at 183D, Ps 56:4; (Psal. XLVIII) at 98A with its `(ibid.)`, words found in Ps 54. All of these are on the plate as printed (the plate prints the numbers; they were not patched). The 23 "no-match (paraphrase or short)" rows are Richard's paraphrase or too short to decide.
