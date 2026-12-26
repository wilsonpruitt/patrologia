# SETUP2-D (reader D) - De sacramentis, b54 (1854), cols 363-372 and 399-466

Read: sheets c0363, 365, 367, 369, 371 (Book II prologue to start of Part One) and c0399 through c0465 (odd sheets), both columns of each, first line to last, against src/latin/11082. Details per sheet in PASS-LOG-D.md. Patches in tools/pass2-D.json (13 rows, each tested: TEI find once in the patched TEI, chunk find once). Verdicts for all 659 rows of FLAGS2-D.tsv are filled (rows for cols 363-372 live in FLAGS.tsv, not mine; they are not edited).

## Patches (letters seen on b54)
- 0363A (0073) peccalo -> peccato (sheet 363).
- 0366C (0075) tlara -> tiara; baculo for bacuio (head at 438B prints baculo).
- 0399C (0087) "ut quid" is one word, utquid.
- 0412A (0090) egnit -> eguit (open-topped u).
- 0422C (0095) Nazaraos -> Nazaraeos (worn ae ligature; moderate).
- 0430B (0098) officio -> officia.
- 0432B (0099) head CAP. XXI Quo -> Qua aetate. The chunk-0099 front-matter heads: list and manifest.json still carry Quo (coordinator).
- 0434D (0100) intratum -> intraturi.
- 0440B (0102) italic Psal. LXIX "intende, Domine" -> "intende. Domine".
- 0441B (0103) domni -> domui (moderate).
- 0452C (0108) no comma after "aquam".
- 0454D (0109) tantem -> tamen (worn m; moderate).

## Faults of b54 itself (ours matches; flagged PLATE, not patched)
0371A crucia bit (no hyphen at line break); 0371B/D head CAP. XI "dia olus", "INCARTIONE"; 0369/370 damaged text at CAP. XXII/XXIII; 0401C "in tote est"; 0403A "divi-|dia"; 0404D "voraciter" (clogged letter fits o, OCRs read veraciter; translator decides); 0409B "componuntnr"; 0412B "non" last letter worn; 0421C summum/summium (tentative); 0423C cousuevit; 0438C Archiespiscopi; 0438D head CAP. XVII no final stop; 0443 "ubemur", "quaudo"; 0451D no stop after percipitur (ours has a full stop); 0457B "In nomive" (print) against ours "nomine"; 0458D "sed ve" (l absent, ours vel); 0458A "glorificen" with a wedge mark; 0466A "mortus" (Rom. IV). Signature marks "PATROL. CLXXVI." and 14/15 at foot of 425/457 are print, not in ours.
Not print: pencil underlines at 450A, 454, 442D, 455A (regula fidei Christianae).

## Placement notes (not patched)
A head at a column top sits before the anchor on b54; ours differs (e.g. 436A). The note mark (4) on sheet 431 stands before "De aetate vero"; ours puts [cn: 4] after "De". "(cont.)" heads are the chunker's. Table-numbering repeats are the plate's.

## Not done
Cols 363-372 FLAGS.tsv verdicts not edited. Noise rows got the default verdict "plate agrees with ours" after the sheet was read; no row was checked beyond that sheet read unless listed above. 0421C summium and 0404D left to the translator.
