# 11514 pending TEI patches: stint S4 (chunks 0014–0017, cols 1512B–1534A)

These rows are filed under the brief's misprint rules (RUN "RULING W2 WITHDRAWN", R2/R5).
- Each row gives: where, TEI now, plate (u0/cur), s262, class, and the proposed action.
- "TEI now" is our Latin twin as prep left it (`data/tei-patches/11514.json` applied).
- s262 pages: pdf p = cur + 75 throughout (852 = 1513/14 … 862 = 1533/34). Corners were read.
- Nothing has been written to `data/tei-patches/`, `src/latin/` or any shared file.

## A. Migne's type in both printings (s262 carries it too): patch TEI → plate, English marker per R5

None new in the verse or introductions of this range. XXXVI 66 *Nestra* was already patched at prep 2 (T8 C19). The English now fires `[sic: *Nestra*]` after this stint's plate read (u0 p789).

Five markers are owed inside Clichtove's notes, where there is no TEI to patch (the `[cl:]` text is our plate transcription). They are held under N1 (see `src/english/11514/cruces-S4.md`, NOTES):
- XXXI:33 `[var: Vulg. *Patris mei*, …]` (Mt 18:10)
- XXXI:55 `[var: Vulg. *in justitia, et sanctitate veritatis*, …]` (Eph 4:24)
- XXXIII:9 `[cj: *videndi*; read *vivendi*, …]` (both printings; s262 from the OCR line, zoom before firing)
- XXXIII:46 `[sic: *Setbim*]` (both printings; s262 from the OCR line, zoom before firing)
- XXXIV:9 `[var: Vulg. *adversarius vester*, …]` (1Pt 5:8)

## B. Plate clean, construes, differs from TEI: patch TEI → plate (crux names s262)

| row | where | TEI now | plate | s262 | note |
|---|---|---|---|---|---|
| B1 | XXX 63 (col 1517A, chunk 0014 p113) | *Ut saporem fontis vivi* | *Ut saporem fontis vivi.* (u0 p781, cur p779, zoomed) | *vivi* (p854) | Punctuation only: a full stop on the plate. Missed by T7. The point falls between object and verb (*Ministrent*, next row), so the English carries none either way ("That the savour of the living fountain"). |
| B2 | XXXV 19 (col 1530B, chunk 0017 p20) | *Super sedens apparet etiam* | *Super sedens apparet etiam.* (u0 p787, cur p785) | *etiam* (p860) | Punctuation only: a full stop on the plate. Missed by T8. The point falls between verb and subject (*Globus ignis*, next row); the English carries none. The `[cl:]` lemma XXXV:19 prints the row without the point. |

## C. ⚑ REVERT recommended

None. No prep patch in this range fails the R2 class test.

## D. Prep patches in range checked against the plate (and s262 where it matters) and found sound (no action)

- Checked at the plate, Latin = plate: XXIX intro *sextum.*; XXIX 34 (no point); XXX 21 *Matthaeus*; XXX 30 *Scriptura,*; XXXI head (no stop); XXXI 20 *coelis,*; XXXI 57 *coelestium.*; XXXII 28 *spurcitia.*; XXXIII intro *prosa*; XXXIV intro *objiciens,*; XXXIV 18 *gaudium.*; XXXIV 21 *civitas,*; XXXIV 34–35; XXXV 27 *Sicque*; XXXVI 62 *sanat*; XXXVI 64 *ungentum* (class 3, T8-3); XXXVI 66 *Nestra* (both printings); XXXVI 67 *videat.*
- MISPRINTS rows classed **class 1** (s262 = TEI; TEI stands, crux only, no patch): XXX 28 *Quam*/*Quem*; XXXI 65 *Angelique*/*Angelisque*; XXXII intro *paschalti*/*paschali*; XXXIII intro *terminatique*/*terminali* (T8-3 test: *terminati* cannot agree with *desinentia*, so it does not construe); XXXIV 6 *succurat*; XXXV intro *factum*, *edisserunt* and the eye-skip (T8-1); XXXIV 44 point (T8-3).
- **New, class 1, not in MISPRINTS.tsv:** XXIX intro (col 1513A): the plate *et quam unaquaeque* omits *ad*; s262 p852 *et ad quam* = TEI. TEI stands; crux only.
- **Both printings, no patch needed (TEI = plate = s262):** XXX intro *bovem et vitulum* (Clichtove's slip); XXXIII intro *ordinant*; XXXVI 52 *cædit* (a real word that construes; *cedit* possible). All cruxed.
