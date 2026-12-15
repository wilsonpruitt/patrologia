# 11513 Achard, *Epistolae* — pending TEI patches (stint S1)

Sites where this stint read the column at the plate (PL 196 archive `patrologiaecurs104unkngoog.pdf` p. 711, 300 dpi,
corners 1381/1382 read first; second witness Google `PcYUAAAAQAAJ` PA1381) and the TEI should move. Do not edit from here;
the orchestrator merges into `data/tei-patches/11513.json`. Find strings checked against `sources/pl/tei/11513.xml`: each
matches once.

## 1382D — `impedendatis` (TEI, = Google PA1381) → **`impendatis`** (archive p. 711)
- Two printings of Migne: Google prints `impe-|dendatis` (non-word), the archive prints `impendatis` cleanly mid-line. Per
  E11 as extended to PL 63/64 (`translation-style.md`), the TEI is patched toward the printing that construes; no
  `[sic:]` (a printing difference accuses no one).
- Proposed: `find` `solvantur impedendatis` → `solvantur impendatis`
- `why`: "Two printings: archive p. 711 (PL 196 1382D) prints impendatis; Google PA1381 and the TEI's copy-text print the
  non-word impedendatis. Patched toward the printing that construes (E11, PL 63/64 extension)."
- English (0000): "bestow both counsel and aid".
