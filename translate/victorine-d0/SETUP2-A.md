# SETUP2-A: plate reader A, Excerptiones allegoricae part one (11101), pass 2

Control: a54 (Migne 1854), read by eye at native size, enlarged where a letter was doubtful. g79 was a witness only, never a patch source and not read systematically. Files: tools/pass2-A.json (13 patch rows), tools/notes-fix-A.json (5 rows), FLAGS2-A.tsv, PASS-LOG-A.md.

## Sheets read
All 47 sheets: 191, 193, 195 ... 283 (odd numbers), every line of both columns, plus the foot of 285 (the parenthesis that is our [0285] note). The "-dup" copies (195, 197, 279, 281 later copies) were NOT compared. No sheet is unread.

## Patches (pass2-A.json): column, chunk, letters seen
1. 0201B chunk 2: "per os,\nper annum" > "per anum" (a-n-u-m, x2).
2. 0205A chunk 3: "CAP III." > "CAP. III." (stop printed).
3. 0205C chunk 3: "CAP IV." > "CAP. IV." (stop printed). Chunk front matter `heads:` still holds the old strings: regenerate.
4. 0213A chunk 6: "Alani, Gepidae" > "Alani. Gepidae" (round baseline dot, x2).
5. 0214B chunk 6: "Brittania" > "Britannia" (x3).
6. 0217C chunk 7: "Ahraham" > "Abraham" (x3).
7. 0226A chunk 11: "Deside" > "Doside" (round o, x3).
8. 0236C chunk 14: "Numidiae, sunt" > "Numidiae. sunt" (x3).
9. 0242A chunk 16: "decoliari" > "decollari" (x8, two tall strokes, no dot on the second).
10. 0253D chunk 21: "assitentes" > "assistentes" (x4; g79 agrees).
11. 0256A chunk 21: "filit sui" > "filii sui" (x6; g79 agrees).
12. 0257A chunk 22: "Peridem" > "Per idem" (x5, 40 px gap against 10-15 inside words).
13. 0259A chunk 22: "cum mittere" > "eum mittere" (x5, closed bowl with bar).

## Note fixes (notes-fix-A.json)
Note 5 (0194A) "comparata; de qua" > "comparata de qua"; note 25 (0204B) "patebit" > "patefiet" and "succurrit" > "sucurrit"; note 35 (0227D) "Chaldæorum" > "Chaldeorum"; note 37 (0231D) "Lucido, libro" > "Lucido. libro". All 48 notes in data/plate-notes/11101.tsv were read letter by letter (note 47* at 269C agrees). Numbers: 0223C septuaginta, 0247A septuagesimo, 0250D ducentesimus (also 0274B), 0261C quadragesimo all agree. Greek: 0253C "to tau" and 0263A Theotokos agree letter by letter; 0267B letters agree, diacritics NOT decidable on a54 (see CHECK).

## Where the print itself errs or is damaged (PLATE, ours kept, not patched)
0284C "Roiloni" for Rolloni (dotted i for l, x14, a clear misprint); 0248C "cometra"; 0207D "Terra die" (Tertia meant); 0198C "opera-/ionibus"; 0211A "lignun"; 0212C "nemen", "Nadal"; 0219C "Phinces"; 0223B "robis", "convoca o"; 0237B "S.lvius"; 0247C "Trajan usigitur" (misplaced space, ours reproduces); 0265D "audie-/erat"; 0266B "imporavit"; 0272A "patriacha" (ours reproduces); 0273A "interfece-/r?nt" (vowel broken, undecidable); 0277A "uixisset"; 0277B "virtu e"; 0278A "Sucssione" (Suessionis prints e); 0281A "fil ium" (print gap, ours reproduces); 0281C "r:versus"; 0284A "Franeo-/rum". Typographic only: print small-capital numerals (xxiv etc.) against our capitals.

## CHECK and STRUCT for the coordinator
- 0252C: a54 prints C twice (the second beside the CAP. XXIII head should be D; g79 prints D). TEI has [0252C] twice and no 0252D. Not patched; decide on 0252D.
- Gutter letter one line off (tolerance, CHECK only): 0250C, 0258C (right C stands beside "ejus Gratiano superstite"), 0265C (left C beside "archi-/episcopus"), 0274C/D, 0275C/D, 0276C/D, 0271D, 0279D, 0281D, 0283C, 0284C, 0278D.
- STRUCT (letter beside a chapter head, TEI puts pb after the head): 0197A, 0275A, 0283A.
- 0267B Greek diacritics: ours has upsilon with rough breathing and eta with grave in the first word, and alpha with SMOOTH breathing in the second; a54 marks are blobs, g79 shows a grave on upsilon and an acute on eta in the first word; the smooth breathing on alpha is supported by neither print.
- 0235A note 40 "anno 52/32" CHECK.
- Mid-sheet heads (RULING 4): 203, 209, 215, 225, 239, 247 (two), 253, 263, 275 all read; the repeated TEI anchors 0263D/0264D and 0275C/0276C after the head are unprinted repeats and were kept.
- find.tsv rows carry some approximate chunk labels; trust the column ids.

## Not done
No translation, chunker or commit. Not compared: the "-dup" copies; g79 beyond flag-table checks and spot comparisons.
