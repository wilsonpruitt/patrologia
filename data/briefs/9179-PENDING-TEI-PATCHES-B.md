# 9179 Eriugena, *De divina praedestinatione*: pending TEI patches (stint B, chunks 0005–0009, cols 0362D–0376D)

Sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Under "What the English translates" and E11, **the English already renders the plate** at every site
proposed below. Do not edit `sources/pl/tei/9179.xml` or `data/tei-patches/9179.json` from here; the
coordinator merges. Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9179.xml`
(raw XML string, newline included).

Working plate: archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n217–n224, corners read on
each, map `leaf = (odd column + 73)/2` holds throughout. Second witness: Google Books Princeton `YkVOAAAAYAAJ`
(PA361–PA375), every site.

The letter sweep (LETTER-SWEEP.md) already covered these leaves; the text was collated again word by word
and **only one further difference** was met.

---

## 0370C *et perficitur* → *et perficitur.*: PROPOSED

```json
{
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "0370C",
  "find": "plenitudo justitiae hominis et inchoatur,\net perficitur</p>",
  "replace": "plenitudo justitiae hominis et inchoatur,\net perficitur.</p>",
  "why": "n221 right column (archive) + Princeton PA369: both print *tur, et perficitur.* with a full stop closing CAP. IV §I before the head II.; the TEI has no stop. Pattern 8: the English carries the plate's stop. Stint B (E7)."
}
```

- **Floss row affected:** none (no key at the word).

---

## Checked and NOT filed

- **0371A *aut ab bene vivendum juste*:** both copies print *ab*; the TEI agrees with the plate. Not a TEI
  difference. The sense (*ad*, matching *aut ad male vivendum* in the same clause) is given in the English as
  `[cj: *ab*; read *ad*, "to"]`; crux in `src/english/9179/cruces-B.md`.
- **0372A *nullam in | evitabilem*:** the plate sets *in* at the end of a line and *evitabilem* at the head of
  the next, with **no hyphen on either copy**; the TEI writes *in evitabilem* (two words). Word division only
  (the coordinator's ruling on *se ipsam*, RUN.md): not filed. The English renders *inevitable* and the crux
  records it.
- **0364C TEI `[0364C]ratiocinatio`** (no space after the anchor): chunker spacing, not a reading.
