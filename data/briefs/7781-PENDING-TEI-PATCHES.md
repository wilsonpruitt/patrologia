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

## Stint 3 (C3c, 2026-12-03): Book III, chunks 0003–0006 (cols 1195B–1206B). Open entries; the English renders the plate in each case, no marker.

### 1199A, chunk 0004 ⟦s88⟧: *Tunc* → *Tune*

- TEI (line 1659): `Tunc eum dicas vigilare, qui stertat? Quaestio de`
- Plate: BOTH printings print `Tune eum dicas vigilare, qui stertat?` (first printing p607 left col., zoomed at 300 dpi; second printing
  p593 left col.). *Tu-ne*, the interrogative the question mark asks for; the TEI's *Tunc* "then" is a digitization fault.
- Proposed: `{"col": "1199A", "find": "Tunc eum dicas vigilare", "replace": "Tune eum dicas vigilare"}` (unique, line 1659).
- English renders the plate: "Dost thou say that he is awake who snores?"

### 1199B, chunk 0004 ⟦s103⟧: *Calum* → *Caium*

- TEI (line 1686): `ex ea capitur argumentum hoc modo: Si Calum`
- Plate: BOTH printings print `Si Caium` / `Gracchum` (first printing p607 left col., zoomed; second printing p593 left col.). *Calum* is no
  name; the *i* read as *l*.
- Proposed: `{"col": "1199B", "find": "hoc modo: Si Calum", "replace": "hoc modo: Si Caium"}` (unique, line 1686).
- English renders the plate: "Caius Gracchus".


✅ 2026-12-03 orchestrator: stint-3 entries 1199A Tune, 1199B Caium folded in (chunk 0004 edited in place).

## Stint 4 (C3d, 2026-12-03): Book IV, chunk 0007 (cols 1205C–1216D). Open entries; the English renders the plate in each case, no marker.

First printing = our scan p611 = 1207/1208, p612 = 1209/1210, p613 = 1211/1212 (corners read); second printing p597 = 1207/1208, p598 =
1209/1210, p599 = 1211/1212 (corners read).

### 1208C, chunk 0007 ⟦s51⟧: *ei dem* → *eisdem* (E11)

- TEI (line 2309): `suis speciebus inest, ei dem inerunt. Nec potius`
- Plate: first printing p611 right col. prints `inest, ei dem inerunt` with a blank where the *s* should be (a sort that did not ink;
  the same column has `e sdem inerit` at 1208D, which the TEI reads correctly as *eisdem*); second printing p597 right col. prints
  `inest,eisdem inerunt` clean (zoomed). The construing reading is printed in the second printing; E11 patches toward it.
- Proposed: `{"col": "1208C", "find": "inest, ei dem inerunt", "replace": "inest, eisdem inerunt", "why": "first printing p611 a blank sort (ei dem); second printing p597 eisdem clean"}` (unique, line 2309).
- English: "they will be in the same".

### 1210D/1211A, chunk 0007 ⟦s109⟧: *impermistasibimet* → *impermistae* / *sibimet*, and the column anchor one word early

- TEI (lines 2459–2461): `causae tamen impermistasibimet` / `<pb n="1211A"/>` / `variantur:`
- Plate: BOTH printings end col. 1210 with `causæ tamen impermistæ` (first printing p612, last line of the right column; second printing
  p598, same) and open col. 1211 with `sibimet variantur` (first printing p613, first line of the left column; second printing p599).
  The TEI has fused the two words across the page break (*æ* lost) and set the `<pb/>` after *sibimet* instead of before it.
- Proposed: `{"col": "1210D", "find": "causae tamen impermistasibimet\n<pb n=\"1211A\"/>\nvariantur:", "replace": "causae tamen impermistae\n<pb n=\"1211A\"/>\nsibimet variantur:"}`
  (check the line breaks at lines 2459–2461 of `sources/pl/tei/7781.xml`). ⚑ Moves a column anchor by one word: chunk 0007's
  `[1211A]` would then fall before *sibimet*; the English sets `[1211A]` after "unmixed with one another," (= after *sibimet*, as the
  chunk now has it) and would move with it.
- English renders the plate: "the cases nevertheless, unmixed with one another, [1211A] vary".

✅ 2026-12-03 orchestrator: stint-4 entries 1208C eisdem and 1210D/1211A impermistae | sibimet (anchor moved) folded in, chunk 0007 edited in place.
