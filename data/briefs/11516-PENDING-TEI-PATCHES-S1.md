# 11516 Ervisius, *Epistolae* — pending TEI patches (stint S1)

Sites where this stint read the column at the plate (PL 196 archive `patrologiaecurs104unkngoog.pdf` pp. 712–713, 300/600
dpi, corners read first; single witness on these pages) and the plate is clean where our twin is defective. The English
already renders the plate. Do not edit from here; the orchestrator merges into `data/tei-patches/11516.json`. Find strings
checked against `sources/pl/tei/11516.xml`: each matches once.

## 1385C — `arbitrabibimur` in our twin, **`arbitrabimur`** on the plate
- Plate p. 713, L col, letter VII: `nobis procul du-|bio arbitrabimur impensum`.
- Proposed: `find` `arbitrabibimur` → `arbitrabimur`
- English (0000): "we shall beyond doubt reckon spent on ourselves".

## 1384A — `E. S, Victoris` in our twin, **`E. S. Victoris`** on the plate
- Plate p. 712, R col, letter IV salutation: `sibi in Domino E. S. Victoris abbati cura[e]`.
- Proposed: `find` `E. S, Victoris` → `E. S. Victoris`
- English unaffected.

## 1386C — `decanum,` + `Valete.` in our twin, **`decanum. Valete.`** on the plate
- Plate p. 713, R col, end of letter IX: `et apud ipsum decanum. Valete.`
- Proposed: `find` `apud ipsum decanum,` → `apud ipsum decanum.` (the TEI breaks the line before `Valete.`)
- English (0000): "...with the dean himself too. ⟦s8⟧ Farewell."

## Not patched (single witness, one letter, TEI construes: cruces only)
- 1383A plate `de Patris` / TEI `de Pratis`; 1384A–B plate `Wirgoniensis` ×2 / TEI `Wigorniensis`; 1387C plate `delegantur`
  / TEI `detegantur`; 1388A plate `Latorum`, `quibusbam` / TEI `Latorem`, `quibusdam`. p. 711 shows the archive copy and the
  TEI's copy-text are different printings, so these are not attributable on one copy.
