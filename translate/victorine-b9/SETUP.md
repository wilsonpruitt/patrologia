# SETUP: B18 = 11087 Hugh of St Victor, Eruditionis didascalicae libri septem (Didascalicon), PL 176 cols 740D-838D, setup 2026-12-25

Nothing translated, stamped, committed, pushed or deployed. No API call. Control = b54 (the 1854 printing), reprints u0176, u176, g05 vote only.

## What exists
`src/latin/11087/0000.md-0034.md` (35 chunks, `--target 1290`, 39,149 words, 392 column marks, 90 notes, 1 recovered foot note). `data/tei-patches/11087.json` (42 patches), `data/plate-notes/11087.tsv` (1 row), `coverage.json` entry (full). `data/volumes.json` restored to md5 7507b16e98475490864d7f2f2ae7e671 after every chunker run. Tables in this folder: PAGE-MAP, FOOT-INVENTORY, PASS-LOG (all 50 pages + the sweep), FLAGS (576) and FLAGS-S34..S40 (open rows = cruxes), CHUNKS, STINTS (S34-S40), CENSUS.md (a-p) + CENSUS-SHARED.tsv (402 runs), ATTRIBUTION.md, ISSUES.tsv, `sweep/` scripts (mkpatch, mktables, census, census2, endcheck, flagsheets*). **No `data/plate-figures/11087.tsv`: no diagram, bracket table or figure stands on any page.**

## Chunking
`--target 1290` (the default 1200 leaves a chunk ending on a capitula list or bare head; scan of 1000-1400: only 1290 gives zero; checked by `sweep/endcheck.py`). Stints S34-S40 (STINTS.tsv): 5,901 / 6,162 / 5,960 / 5,783 / **4,729** / 5,432 / 5,333 words, every cut between chunks and at a chapter head; S38 is 271 words under the 5,000 floor (the other cut would push a neighbour over 6,500).

## Patches (42; each `find` occurs once in the TEI, tested)
1 title block into one plain head `ERUDITIONIS DIDASCALICAE LIBRI SEPTEM` plus `<pb 0740D/>` before LIBER PRIMUS; 26 Hebrew restorations (32 strings, 43 words); letter fixes latore->latere 761B, bu t yrum->butyrum 762B, oberans->oberrans 793D, affiictionem->afflictionem 795D, incipientum->incipientium 796B, `sed cum sensu`->`sed cum in sensu` 808C, Zoroastros->Zoroastres 810C, posibilia->possibilia 818D; Book VII: drop the invented head `[CAPITULA]` and the stray bare `<pb n="0811"/>`; six column-start pb/head swaps (0768A, 0782A, 0797A, 0799A, 0833A, 0835A). Words: +5 (title), +43 (Hebrew), -1 ([CAPITULA]); letters changed in 8 places.

## RULINGs (marked, for the coordinator to veto)
- RULING title: the plate's three-line title block is ONE head, a plain `<head>`, not a `book-title` (which would print above the head).
- RULING Book VII: heads it `LIBER SEPTIMUS.` only; no "De tribus diebus" title (the plate has none; Cap. XXVI is titled so). The editor's sentence *Hunc in Didascalico non comperi ...* stays as text.
- RULING crux rule: where b54 itself prints the fault it is NOT patched: sensnum 744D, claruissset 748B, numurus 756B, oncupiscentia 756D, arithemeticam 755C, Qnae 762C, Qnam 772C, scructator 774C, simitudinem 784A, laborinutilis 794A, requaeritur 790A, per mortalitatis gratiam 801C (pen stroke), divinum lectorum 804C, honoruscopa 813B-C, tracones 816A, Scripturarum 822D, doubled sentence 823D, Pater quod 826C, oportet confiteamur 831C/832A, veli retribui 838A, voleat 838C, Chal 766B (reader ink "daei"), octo libros babet 779A, canon V "Marcus, Lucas" 784D. All in FLAGS-S3x as open rows.
- RULING heads at a B or C band pb (0751B, 0765B, 0777C, 0784C, 0788C, 0789B, 0790C, 0791B, 0811C) were NOT moved: the band letter sits within a line of the head; only column-start (A) heads were patched.
- RULING `Chal` at 766B: TEI wraps 766B-C in CC's `<LACUNA>` tag, the text matches the plate; the chunker strips the tag and keeps the text. Not patched.
- Hebrew: restored from the plate as read at 4x; doubtful: five letter forms 780C, ידידה, נבלא, `cyno:h`.

## Not done (plainly)
- Heads before a B or C band pb were not checked head by head, only by the pass line by line (R1).
- The 56-px strip is the view for the 361 equal-to-b54 flags; they were looked at, but not enlarged. The 215 with a b54 disagreement were looked at beside the reprint readings; nothing was enlarged beyond that unless noted in PASS-LOG.
- Reprints were consulted only where b54 and ours differ or b54 prints a fault; no full reprint read.
- Hebrew letter forms are visual reads, not checked by a Hebraist. Accents of the Greek `αγρυπνία` (777A) undecidable.
- Greek count: 35 words found against the brief's "about 42"; none missing from the TEI as far as the pass showed, but I did not find 7 more.
- Names table (CENSUS (k)) is by eye from the chunks and not exhaustive for passing mentions; the canon and Fathers counts are mine, recounted once.
- Direction of borrowing against 11061, 11068 and Isidore is not decided.
- No `data/plate-figures/11087.tsv` (none to size). Nothing about 11073 or 11084 beyond "no shared 8-word run".
- No English translation opened; "live in English" = a directory `src/english/<idno>` exists (not whether complete).
- The sweep could not find two cruxes (X30, X31), which the census counting found: more such cruxes may stand where TEI = plate; the stint reading must construe.
