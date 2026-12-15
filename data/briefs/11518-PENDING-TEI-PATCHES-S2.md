# 11518 Guarinus, *Epistolae*: pending TEI patches from stint S2 (2026-12-14)

Each is a place where the **plate is clean and our TEI differs** (CC transcription error), read on the archive copy
(`patrologiaecurs104unkngoog`, p = (col+41)/2) at 300 dpi and confirmed at 600 dpi. The English already follows the plate
("What the English translates: THE PLATE WHERE READ"). Single witness for the whole range: the integrator decides whether one copy is
enough to patch. Find strings are given as they stand in `sources/pl/tei/11518.xml` (`\n` = a newline in the XML); each was checked to
match exactly once. NOT patched (plate defective, TEI sound, English follows the TEI): *mano*, *Dominis*, *lapsas*, *vocis*, *nimimo*,
*Regi*, *sanntae*, *ineolumem*; and *debemus Sed* (plate stop not visible, unresolved). See `src/english/11518/cruces-S2.md`.

| # | col | page | plate | TEI find (exactly once) | replace |
|---|---|---|---|---|---|
| 1 | 1391B | p716 L | `et quod vestros canonicos contra institutum` | `vestros canonicas` | `vestros canonicos` |
| 2 | 1395D | p718 L | `mutaretur in melius et tolleretur e medio` (no comma) | `melius, et tolleretur` | `melius et tolleretur` |
| 3 | 1395D | p718 L | `qui posuit arenam terminum maris et dixit ei:` (no comma) | `terminum maris,\net dixit ei` | `terminum maris\net dixit ei` |
| 4 | 1396C | p718 R | `ut negotia (41). Ecclesiae vestrae, etc.` (full stop after the key) | `ut negotia Ecclesiae` | `ut negotia. Ecclesiae` ⚠ check that `inject-plate-notes` still places (41) BEFORE the stop (its anchor words in `data/plate-notes/11518.tsv`); the plate order is key, then stop |
| 5 | 1397A | p718 R | `GUARINUS, divina dignatione pauperum ecclesiae` (no comma) | `dignatione, pauperum` | `dignatione pauperum` |
| 6 | 1397B | p719 L | `qui in religione fratres esse debuerunt, inhoneste` | `esse debuerant` | `esse debuerunt` |
