# 7781 *De differentiis topicis*: TEI faults found AFTER chunking (later stints may not re-chunk)

✅ 2026-12-03 orchestrator: BOTH entries below RESOLVED (1176A *sunt* in tei-patches + chunk 0000 edited in place; ** key taught to the scripts and the note injected). Later stints append new entries below.
✅ 2026-12-03 orchestrator: stint-2 entries 1184A aequam, 1184A maximam, 1189C naturalia folded in (chunk 0002 edited in place); 1188B sappeditat left as is (unsettled, no patch).

Each entry: column, sentence, what the TEI has, what the plate prints, evidence. The English renders the plate; the crux is in
`src/english/7781/cruces.md`. The orchestrator decides whether to fold these into `data/tei-patches/7781.json` and re-chunk (which
would also be the moment to fix the `**` note key: see the last entry).

## 1176A, chunk 0000 ⟦s51⟧: *sum* → *sunt*

- TEI (and so our Latin pane): `quas Graeci hypotheticas vocant partes, sum simplices propositiones,`
- Plate, first printing, our scan p595 right column (strip read at 300 dpi, 2026-12-03): `quas Græci hypo-|theticas vocant partes, sunt
  simplicès propositiones,` (the *t* of *sunt* clean; a stray mark over the *e* of *simplices*).
- A digitization fault (*sum* "I am" does not construe with *partes … simplices propositiones*). Found while translating, after
  `chunk-work.mjs` had run; missed in the pre-chunk collation of the strip. Proposed patch:
  `{"col": "1176A", "find": "vocant partes, sum simplices propositiones,", "replace": "vocant partes, sunt simplices propositiones,"}`
  (the find string is unique in `sources/pl/tei/7781.xml`, line 143).

## 1214D, chunk 0007: the `**` foot note is recorded but NOT injected

- `data/plate-notes/7781.tsv` row 3 records Migne's second asterisk-layer note at the foot of p614, keyed by a raised DOUBLE asterisk
  after *non relinquit* (1214D): *Sensus esse videtur: neque i. ip. in. reb., quod enim ipsis in. reb. inest rerum subs., etc.*
- `scripts/inject-plate-notes.mjs` (`NOTE_NO`), `scripts/verify-english.mjs` (line 208) and `scripts/build-work-page.mjs` (line 284)
  admit the key `*` but not `**`, so the row is marked `no — NOT INJECTABLE` and chunk 0007 carries no `[cn:]` for it. chunk-work
  printed `⛔ note_no "**" is not a Migne note number` and exited the note step with status 2 (the `*` note was placed).
- Needed before chunk 0007 is translated: teach the three scripts the `**` key (asterisk-layer, takes an English `[nt:]`), set the
  row's `anchor_in_our_latin` to `yes — …`, and re-inject (`node scripts/inject-plate-notes.mjs 7781`; injection is idempotent and
  only touches `[cn:]`, so the stamps survive; the anchor phrase lies inside one sentence, so no stamp interrupts it). Not done here: scripts are outside this stint's files.

---

## Stint 2 (C3b, 2026-12-03): Book II, chunk 0002 (cols 1181D–1196B). Open entries; the English renders the plate in each case, no marker.

First printing = our scan `raw/scans/pl064/pl064.pdf` (page = (col + 15)/2); second printing = `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`
(page = (col − 13)/2; corners read on p585 = 1183/1184, p587 = 1187/1188, p588 = 1189/1190, p589 = 1191/1192).

### 1184A, chunk 0002 ⟦s24⟧: *acquam* → *aequam*

- TEI (line 718): `etsi non acquam syllogismo habeat firmitatem.`
- Plate: first printing p599 right col. prints *æquam* with a worn ligature (reads `a:quam` at 300 dpi, no *c*); second printing p585 prints
  `æquam` clean. A digitization fault (the *æ* read as *ac*); *acquam* is no word.
- Proposed: `{"col": "1184A", "find": "etsi non acquam syllogismo", "replace": "etsi non aequam syllogismo"}` (unique, line 718).

### 1184A, chunk 0002 ⟦s26⟧: *maximam* dropped

- TEI (line 722): `At inductio quidem habet probabilitatem, sed interdum veritate deficit`
- Plate: BOTH printings print `At inductio quidem habet maximam probabilitatem, sed interdum` (first printing p599 right col., zoomed
  at 300 dpi; second printing p585 right col.). The TEI has lost a whole word.
- Proposed: `{"col": "1184A", "find": "quidem habet probabilitatem, sed interdum", "replace": "quidem habet maximam probabilitatem, sed interdum"}`
  (check the find against the line break at line 722 of `sources/pl/tei/7781.xml`; `quidem habet probabilitatem` is unique).
- English renders the plate: "induction indeed has the greatest probability".

### 1188B, chunk 0002 ⟦s110⟧: *sappeditat* (NOT settled: no patch proposed)

- TEI (line 987): `argumenta sappeditat`
- Plate: first printing p601 right col. prints `s?ppeditat`, the first vowel a worn sort that reads neither clearly *u* nor clearly *a*
  at 300 dpi (zoomed twice); second printing p587 prints `suppediat` (a *t* dropped, its own defect). Neither printing shows a clean
  *suppeditat*, so E11 has no construing printing to patch toward and the letter is not read. English "supplies" (the sense either
  way); crux in `cruces.md`. A third copy of the first printing could settle the letter.

### 1189C, chunk 0002 ⟦s138⟧: *nataralia* → *naturalia* (E11)

- TEI (line 1069): `nataralia. Locus ab efficientibus causis`
- Plate: first printing p602 left col. prints `nat?ralia`, the vowel worn (not legible as *u* or *a*); second printing p588 left col.
  prints `naturalia` clean. *nataralia* is no word; the construing reading is printed in the second printing, so E11 patches toward it.
- Proposed: `{"col": "1189C", "find": "nataralia. Locus ab efficientibus", "replace": "naturalia. Locus ab efficientibus", "why": "... both printings named ..."}`.
