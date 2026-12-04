# 7781 *De differentiis topicis*: TEI faults found AFTER chunking (later stints may not re-chunk)

✅ 2026-12-03 orchestrator: BOTH entries below RESOLVED (1176A *sunt* in tei-patches + chunk 0000 edited in place; ** key taught to the scripts and the note injected). Later stints append new entries below.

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
