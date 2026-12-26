# PASS-LOG C4 (11552), line-by-line by eye on s262 300 dpi, TEI text beside each half sheet
Method: for each sheet, TEI text of its two columns (tools/teisheet.py) read against the plate in two half-page views, both columns, whole width.
| sheet | cols | result |
|---|---|---|
| 683 | 683B-684D (our work from 683B; 683A/684A top and rule belong to 11551?) | text agrees; stray bare `<pb n="0683"/>` (RULING); title not in TEI (patch) |
| 685 | 685A-686D | text agrees; Book I head + Prologus (left col) / Caput I (right col) side by side; duplicate anchors 0685A, 0686A after the head are stray |
| 687 | 687A-688D | text agrees; `Palmos` at 687C (Apoc 1:9 lemma) printed with a hairline t/l: see FLAGS |
| 689 | 689A-690D | text agrees |
| 691 | 691A-692D | text agrees |
| 693 | 693A-694D | text agrees; paragraph break after "Sequitur :" (indent on plate) to be checked in indents pass |
| 695 | 695A-696D | text agrees; CAPUT II head + italic rubric as TEI |
| 697 | 697A-698D | text agrees except s262 prints `babent` (b for h) at 697D "sicut ab ipso babent originem" (enlarged 2.6x: b, no arm): Migne's type, TEI has it as printed, not patched, FLAGS |
| 699 | 699A-700D | text agrees; CAPUT III head + rubric as TEI; `infidelitalis` at 699D (TEI) vs plate worn t/l: see FLAGS (reprints decide) |
| 701 | 701A-702D | text agrees; CAPUT IV head + rubric; Apoc 1:9 lemma italic as TEI |
| 703 | 703A-704D | text agrees |
| 705 | 705A-706D | text agrees; foot of sheet: running foot 'PATROL. CXCVI.' and signature '23' only (printers' matter, not in TEI) |
| 707 | 707A-708D | text agrees |
| 709 | 709A-710D | text agrees; 709A `visilibus` (for visibilibus) printed on s262 (enlarged 2.3x): Migne's type, not patched, FLAGS |
| 711 | 711A-712D | text agrees; CAPUT V head + rubric; Apoc 2:1-3 lemma italic as TEI |
Line-by-line by eye on s262: sheets 683-711 (cols 683B-712D), both prologues included. Divergences found: none between our file and s262 except the items already listed (stray anchors, no main title). Plate faults: babent 697D, visilibus 709A. Worn t/l: Palmos 687C, infidelitalis 699D (to be settled against the three reprints).

## Addendum (flag pass, 2026-12-25)
All 140 sweep flags in cols 683-712 and the 8 supplementary nonword-vote rows were viewed on s262 crops (flag sheets 0.7x, then 1.25x for the 24 rows where all three reprints disagree with the TEI). Result: TEI = plate everywhere except three worn spots and one speck-pair, none patched (FLAGS.tsv, SETUP.md R7-R9):
- 692C `utrosque`: s262 prints `utro:que` (two specks, no letter s); reprints print `utroque`. My first line-by-line read MISSED this; the reprint flag caught it. Warning for the three agents who follow: a line-by-line read at half-page width does miss single letters; the flag sheets are not optional.
- 687C `Palmos` (Patmos x4 elsewhere): see R8.
- 697D `babent`, 699D `infidelitalis`, 709A `visilibus`: Migne's type.
The 1880 reprints are NOT a second impression of the same casting: their type is lighter and they print `habent` where s262 prints `babent`. Treat a reprint reading as a witness to the 1880 resetting, not to the plate.
