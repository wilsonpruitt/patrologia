# 11525 Odo, *Epistolae*: pending TEI patches from stint S2 (2026-12-14), letters I–II (1399A–1404B)

Plate clean, TEI differs; read on the archive copy (p = (col+41)/2) at 300 dpi and confirmed at 600 dpi; single witness. The English
already follows the plate. Find strings as in `sources/pl/tei/11525.xml` (`\n` = newline in the XML), each matching exactly once,
except row 6, which targets the prep's own patch in `data/tei-patches/11525.json`. NOT patched (plate defective, TEI sound):
*promissimus*, *ceterior*, *et omnibus*, *divitans*, *obedieniia*, *magnam*, *decuit*. Plate = TEI misprints left as Migne's: *cam*,
*fatres*. See `src/english/11525/cruces-S2.md`.

| # | col | page | plate | TEI find (exactly once) | replace |
|---|---|---|---|---|---|
| 1 | 1401D | p721 L | `ut nec immunda vio-|lentia corrumpat carnem` | `immunda violatio` | `immunda violentia` |
| 2 | 1402A | p721 R | `aliis esse conjunctum` / `et per propriam voluntatem` (no stop) | `esse conjunctum.\net per` | `esse conjunctum\net per` |
| 3 | 1403C | p722 L | `Non miror ista sunt enim, ut verum fatear` (no semicolon) | `Non miror ista;\nsunt enim` | `Non miror ista\nsunt enim` |
| 4 | 1404A | p722 R | `Quis, quaeso, decuit is[tos?]` (commas; *decuit* is the plate's misprint, NOT patched) | `Quis quaeso docuit` | `Quis, quaeso, docuit` |
| 5 | 1404B | p722 R | `ibi erit u[bi abbas] Antonius. Habes certe` | `abbas Antonius,\nHabes` | `abbas Antonius.\nHabes` |
| 6 | title | p720 | `(Ex domni Lucae d'ACHERY Spteilegio, edit. nov. tom. III, p. 529).` | prep's title patch writes `p. 529.)` | `p. 529).` (stop outside the parenthesis). *Spteilegio*: the plate's own misprint (worn/wrong sorts, one witness): coordinator's call per RUN.md; S2 recommends keeping *Spicilegio* in the Latin with the crux, since a one-copy misprint takes no marker |
