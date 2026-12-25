# SETUP: B17 = 11529, Richard of St Victor, De Emmanuele libri duo, PL 196 cols 601-666A (2026-12-25)

Control: s262 (1855), PDF page = (odd col + 103)/2; reprints u0196 (+45), g104 (+41), cur (+41) only vote. See PAGE-MAP.tsv.

## Built
- 28 chunks in src/latin/11529/ (0000-0027, default target 1200/max 1600, 26,171 words, 260 column marks, validation OK, not stamped). CHUNKS.tsv.
- 5 stints, numbered S29-S33 (STINTS.tsv): S29 0000-0005 (5,193 w), S30 0006-0010 (5,002), S31 0011-0016 (5,732), S32 0017-0022 (5,209), S33 0023-0027 (5,109).
- data/tei-patches/11529.json: 163 patches (15 letter/Hebrew/title, 148 speech-paragraph splits). Net words +6 (4 title + 5 Hebrew added, 1 `ut` lost at 630B).
- data/plate-notes/11529.tsv: 2 notes, layer cn: (2) at 603, (3*) at 659/660B. coverage.json entry: `full`, sequence gap [1]. No figures (no plate-figures file).
- Files here: PASS-LOG.md (every page 601-666A), TURNS-11529.tsv (173 turns, all labels verified), FLAGS.tsv (437), FLAGS-S29..S33.tsv (open rows only), CENSUS.md, CENSUS-SHARED.tsv, PAGE-MAP.tsv, FOOT-INVENTORY.tsv, ATTRIBUTION.md.

## RULINGs
1. RULING: s262 decides; where s262 itself prints a fault, it is NOT patched (crux for the stint). Reprint-only readings are listed, never patched.
2. RULING: `dues` -> `ducs` at 0602B (Migne's own `ducs qui-|bus` per plate letters), kept as crux. Patched letters: proevaricatione, eit, catenus x2, an->ad, iteruri, a vellere; `ut ut` doubled.
3. RULING: Hebrew sorts restored as the plate prints them, including Migne's corrupt bethula and pe-for-mem at 605B; no correction to dictionary Hebrew.
4. RULING: title block DE EMMANUELE / LIBRI DUO. added and `<pb n="0601"/>` moved to page top.
5. RULING: every speech its own paragraph (148 splits); `Hugo.` normalised to `HUGO.` at 638B; chapter openings without label (II XXII, XXVII-XXXI) stay unlabelled.
6. RULING: notes use layer `cn` (Latin-only); note sequence starts at (2) because no (1) exists on the plate.
7. RULING: Book II head sits between 633/634; TEI band label 0634B precedes the head and prologue 633B-D as the plate layout (full-width rule).
8. RULING: end of work at 666A; the next work (EXPLICATIO ALIQUORUM PASSUUM...) is excluded.
9. RULING: wrong printed locators are kept as printed (CENSUS section 3).

## Open cruxes (stint decides, see FLAGS-S*.tsv)
F011 `ducs`; F303 `detestarisa` fused (646C); F377 `perigrinatione` (657C); X01 s262 `Chistianus` (641B); X02 `ver malitiam` (656C, all four copies); X03 `fagitatione` (656D, all four copies).

## NOT done
- Reprint (u0196, g104, cur) images were not inspected for most flags: 62 four-copy sheets built, only 9 viewed in full; all 432 s262 strips were viewed.
- 665R1 and the next work not collated. No other work's files touched.
- Nothing translated, committed, stamped or deployed; no paid API; no sub-agents.
