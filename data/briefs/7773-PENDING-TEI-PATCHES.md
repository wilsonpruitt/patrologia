# 7773 *Interpretatio Posteriorum analyticorum*: pending TEI patches

Faults in the TEI against the plate found after chunking (later stints may not re-chunk or re-stamp). Our scan `raw/scans/pl064/pl064.pdf`,
page = (col + 11)/2; second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, page = (col − 7)/2. Later stints append below.

## Stint 3 (C4c, chunks 0007–0010, cols 727C–735A), read at the plate 2026-12-03

No text fault: the TEI agrees with our scan pp. 369–373 word for word.

One anchor-position observation, for the orchestrator to decide (not a reading; the English keeps the anchor where the Latin has it):

| idno | col | chunk / sentence | TEI | plate | pages |
|---|---|---|---|---|---|
| 7773 | 0730D | 0009 / p1 s5 | `[0730D]` before *Ad veritatem autem* (after *syllogizat dialectice.*) | band letter D in the gutter beside the line *autem non esse per hoc syllogizans, syllogizat dialec-*, one line above | p370 right column (300 dpi); the second printing p361 clips the gutter there |

If moved, the anchor would stand at *videtur [0730D] autem non esse*, inside the same sentence stamp (⟦p1⟧ ⟦s5⟧), so no sentence id
changes. Every other band in 727C–735A falls on the TEI's anchor line.

## Stint 4 (C4d, chunks 0011–0014, cols 735B–742C), read at the plate 2026-12-03

One text fault (E11: the TEI sides with the unreadable/defective reading; the second printing prints the construing one). The English
renders *hoc*; no marker.

| idno | col | chunk / sentence | TEI | plate | pages |
|---|---|---|---|---|---|
| 7773 | 0738D | 0013 / p2 s9 | *et hoe accipere* | our scan: heavily inked, c/e not decidable at 600 dpi; second printing: *et hoc acci-*, clean → patch **hoe → hoc** | our scan p374 right column, last lines; second printing p365 right column, last lines |

Band-position observations, for the orchestrator to decide (as 730D in stint 3; the English keeps the anchors where the Latin has them;
no sentence id would change):

| idno | col | chunk / sentence | TEI | plate | pages |
|---|---|---|---|---|---|
| 7773 | 0736C | 0012 / p2 s5 | `[0736C]` before *cum ipsum cognoscimus* | band letter C beside the line *monstrationis. Magis autem scimus unumquodque*, one line above | p373 right column |
| 7773 | 0739D | 0013 / p4 s6 | `[0739D]` before *non inest* | the gutter letter D (shared by both columns) beside *sit notior privativa propositio, utrum igitur quia a b*, i.e. the anchor stands at that line's end | p375 |
| 7773 | 0740D | 0014 / p1 s2 | `[0740D]` before *neque sicut frequenter* | the same gutter letter D beside *demonstrationem. Neque enim sicut necessarium,*, one line above | p375 right column |

Every other band in 735B–742C falls on the TEI's anchor line.

✅ 2026-12-03 orchestrator: 738D hoe → hoc folded in (chunk 0013 edited in place). Band-position observations left as is.
