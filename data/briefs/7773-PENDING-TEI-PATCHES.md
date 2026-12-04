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

## Stint 5 (C4e, chunks 0015–0017, cols 742C–749D), read at the plate 2026-12-03

Two text faults. The English already renders the patched reading; no marker.

| idno | col | chunk / sentence | TEI | plate | pages |
|---|---|---|---|---|---|
| 7773 | 0746D | 0016 / p3 s6 | *et primis, e immediatis* | E11: our scan prints *e* at the line end (= TEI); the second printing prints *et primis, et*, clean, and only *et* construes → patch **e immediatis → et immediatis** (`why` naming both printings) | our scan p378 right column, second line from the foot; second printing p369 right column, same line |
| 7773 | 0749A | 0017 / p3 s11 | *et montisaenei dicere* | both printings set *et montis* at a line end and *aenei dicere* on the next line, no hyphen: a fusion at a line break in our file → patch **montisaenei → montis aenei** | our scan p380 left column; second printing p371 left column |

Two punctuation observations, for the orchestrator to decide (the English punctuates with the plate; no sentence id would change):

| idno | col | chunk / sentence | TEI | plate | pages |
|---|---|---|---|---|---|
| 7773 | 0742D | 0015 / p1 s8 | *opinari, et scire et quare non erit* | *et scire? et quare*, both printings | our scan p376 right column foot; second printing p367 right column foot |
| 7773 | 0744C | 0015 / p6 s5 | *aut non post haec* | *aut non, post haec*, both printings | our scan p377 right column; second printing p368 right column |

Every band in 742D–749D falls on the TEI's anchor line (lone anchors after heads as recorded in the cruces).

✅ 2026-12-03 orchestrator: stint-5 entries 746D, 749A, 742D, 744C folded in (chunks edited in place).

## Stint 6 (C4f, chunks 0018–0021, cols 749D–757B), read at the plate 2026-12-03

One text fault. The English already renders the patched reading; no marker. Each `find` is given exactly as it stands in
`sources/pl/tei/7773.xml` and matches there once (checked by grep).

| idno | col | chunk / sentence | find (TEI) | replace | plate | pages |
|---|---|---|---|---|---|---|
| 7773 | 0754B | 0020 / p1 s16 | `factos necesso` | `factos necesse` | our scan: heavily inked last letter, *e*/*o* not decidable at 300 dpi; second printing: *factos necesse*, clean (as 738D *hoe*) | our scan p382 right column; second printing p373 right column |

One punctuation observation, for the orchestrator to decide (the English punctuates with our scan; no sentence id would change):

| idno | col | chunk / sentence | find (TEI) | plate | pages |
|---|---|---|---|---|---|
| 7773 | 0750C | 0018 / p1 s10 | `lunae. aut exstinctio` (one line; the TEI breaks the line before *lunae*) | our scan *lunæ, aut exstinctio* (comma); the second printing sets *lunæ aut aut exstinctio* (its own doubling, no point) → `lunae, aut exstinctio` | our scan p380 right column; second printing p371 right column |

Band-position observations (as 739D in stint 4; the English keeps the anchors where the Latin has them; no sentence id would change):

| idno | col | chunk / sentence | TEI | plate | pages |
|---|---|---|---|---|---|
| 7773 | 0755D | 0021 / p1 s13 | `[0755D]` before *definitio* | the gutter letter D (shared by both columns) beside the line ending *principium est omnium*, i.e. the anchor stands at that line's end | p383 |
| 7773 | 0756D | 0021 / p1 s28 | `[0756D]` before *primum erit* | the same gutter letter D beside the line *remoto enim quod est sursum, continuum aliorum*, i.e. the anchor stands at that line's end | p383 |

Every other band in 750A–757B falls on the TEI's anchor line ([0750A] inside *di-|centes* at the column break; the lone [0751D] after the
CAPUT XI head, as earlier stints record).

✅ 2026-12-03 orchestrator: stint-6 754B necesse + 750C comma folded in.

## Stint 7 (C4g, chunks 0022–0024, cols 757B–762B), read at the plate 2026-12-03/04

No text fault: the TEI agrees with our scan pp. 384–386 word for word, except one E11 site where the TEI already carries the construing
reading (760A *in quo est e sit*: our scan p385 prints *c*, the second printing p376 prints *e* = TEI). No patch is proposed.

Band-position observations (as 755D in stint 6; the gutter letter stands beside the line at whose END the TEI sets the anchor; the English
keeps the anchors where the Latin has them; no sentence id would change; no change proposed). Each `find` is the TEI's `<pb>` line in
`sources/pl/tei/7773.xml`, which occurs there once:

| idno | col | chunk / sentence | find (TEI) | plate | pages |
|---|---|---|---|---|---|
| 7773 | 0758C | 0023 / p1 s1 | `<pb n="0758C"/>` (after the line ending *et causa est, ut si*) | letter C beside *quis, nunquid cum causatum est, et causa est, ut si* | our scan p384 right column; second printing p375 |
| 7773 | 0758D | 0023 / p1 s6 | `<pb n="0758D"/>` (after the line ending *In f*) | letter D beside *lium, e autem folio fluere, vitis vero in quo f. In f* | our scan p384 right column |
| 7773 | 0759D | 0023 / p1 s17 | `<pb n="0759D"/>` (after the line ending *et medium similiter*) | the gutter letter D (shared with 760D) beside *quatuor aequales qui sunt extra, et medium similiter* | our scan p385 |

Every other band in 757C–762B falls on the TEI's anchor line ([0757D] at the start of cap. XVI's text, the letter beside the head's last
line; the lone [0760C] after the CAPUT XVIII head).
