# 7774 *Interpretatio Priorum analyticorum Aristotelis*: pending TEI patches

Faults found after chunking (later stints may not re-chunk or re-stamp). First printing = our scan `raw/scans/pl064/pl064.pdf`,
page = (col + 11)/2; second printing = `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, page = (col − 5)/2 at cols 645–652
(calibrated at the corners: w2 p320 = 645/646, p321 = 647/648, p322 = 649/650, p323 = 651/652). Not applied. The English renders
the reading that construes; no marker fired. Later stints append below.

## Stint 2 (C8b, chunks 0003–0005, cols 645C–651C), read at the plate 2026-12-04

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0646D | 0003 / p1 s40 | `animal, inani` ⏎ `matum, album` (TEI line 557–558) | first printing `inani` at line end with NO hyphen, `matum` next line; second printing `inani-` / `matum` with the hyphen. One word, *inanimatum* (as the TEI prints it five times nearby) | p328 (300 dpi); w2 p320 |
| 7774 | 0648D | 0004 / p3 s5 | `autem sit animal, in que` (TEI line 685) | first printing `in que` (the TEI follows it); second printing `in quo` (clean). *in que* does not construe; *in quo autem c homo* is the formula of 650C *in quo b animal* and 651A *in quo autem c animal* | p329 (300 dpi); w2 p321 |

Suggested patches (for `data/tei-patches/7774.json` at the next re-chunk):
- `col` = `0646D`, `find` = `animal, inani\nmatum` (spans the TEI line break), `replace` = `animal, inanimatum`, `why` = "Line-break
  word division with no hyphen in the first printing (p328 col 646D, `inani` | `matum`); the second printing p320 sets `inani-` |
  `matum` with the hyphen. One word; joined per the orchestrator's line-break ruling (2026-12-04)."
- `col` = `0648D`, `find` = `autem sit animal, in que`, `replace` = `autem sit animal, in quo`, `why` = "E11 (PL 64): our scan p329
  col 648D and the TEI read `in que`, which does not construe; the second printing p321 prints `in quo`. Patched toward the
  construing printing."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md`): 646A
first `necesse est fieri`, second `necesse et fieri`; 646D first `p omni r insit`, second `p omnis r in-|sit`; 648D first `tale esse b`,
second `tale esset b`; 650C first `privativa et non necessaria`, second `… non necessario`.

## Stint 3 (C8c, chunks 0006–0008, cols 651D–659A), read at the plate 2026-12-04

Second printing calibrated at the corners for this range: w2 p323 = (651)/652, p324 = (653)/654 (left corner clipped), p325 =
655/656, **p326 = 659/660**. ⚠ The second-printing scan has NO leaf for cols 657/658 (p325 ends at 656D, p326 begins at 659A):
from 659 on its map is page = (col − 7)/2.

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7774 | 0651D | 0006 / p2 s5 | `quare et opposito` ⏎ `his contingit esse` (TEI line 883–884) | first printing `opposit` + a worn final letter (an *a* by its shape, not clean); second printing `opposita` clean. *opposita his* "the opposites to these" construes with *eadem erunt*; *opposito* does not agree with anything. Digitization fault | p331 (300 dpi); w2 p323 |

Suggested patch (for `data/tei-patches/7774.json` at the next re-chunk):
- `col` = `0651D`, `find` = `quare et opposito` (unique in `sources/pl/tei/7774.xml`, confirmed), `replace` = `quare et opposita`,
  `why` = "Our scan p331 col 651D prints `opposita` (final letter worn); the second printing p323 prints `opposita` clean. The TEI's
  `opposito` is a digitization fault; the English renders the plate (\"the opposites to these\")."

Printing differences where the TEI follows the first printing and construes (nothing changes; recorded in `cruces.md`): 651D second
`manifestam` (first `manifestum`); 655A second `porpositiones` (first `propositiones`), second `simul esse necessario, sed etiam
necessarium possibile` (first `simul esse necessarium, sed etiam possibili possibile`).
