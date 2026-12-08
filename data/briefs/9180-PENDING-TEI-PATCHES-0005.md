# 9180 Eriugena, *Expositiones super Ierarchiam caelestem*: pending TEI patches (stint B, chunks 0005–0009, cols 0142B–0159D)

These are sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Under "What the English translates" and E11, **the English already renders the plate** at every site
proposed below. Do not edit `sources/pl/tei/9180.xml` or `data/tei-patches/9180.json` from here; the
orchestrator merges. Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9180.xml`.

Working plate: archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n107–n116. Corners were read
on each, and the map `leaf = (odd column + 73)/2` holds throughout. The second witness, Google Books Princeton
`YkVOAAAAYAAJ` (PA141–PA159), was consulted at both sites.

---

## 0142C *parabolas. omnesque* → *parabolas, omnesque*: PROPOSED

- **Find:** `evangelicas parabolas. omnesque`
- **Replace:** `evangelicas parabolas, omnesque`
- **Why:** on plate n107, right column, band C, both copies print *facta dico patriarcharum, evangelicas parabolas,
  omnesque virtutes*: a comma inside the list. The twin's full point breaks the list and leaves
  *omnesque virtutes … visibiliter* without a verb of its own. The English uses the comma.
- **Floss row affected:** none.

## 0157B *decora indulos* → *decora indutos*: PROPOSED

- **Find:** `viros fulgureos, decora indulos`
- **Replace:** `viros fulgureos, decora indutos`
- **Why:** on plate n115, left column, band B/C, the archive copy prints *decora indutos vestimenta*. Princeton PA157
  (4x) is clean and reads *indutos*. *indulos* is a scanning error (t read as l); the commentary's own
  paraphrase a few lines on, *qui pulchra induti sunt vestimenta*, confirms the reading. The English renders
  *indutos* ("clothed in comely garments").
- **Floss row affected:** none. No VL key at the word.

---

## Checked and NOT filed

- **0147A** *sacras descriptiones Postquam*: both copies print no stop between the lemma's end and *Postquam*.
  The twin's *descriptiones.* construes. Under E11 the English follows the reading that construes, so no
  patch is filed toward the defective printing. This is logged as a crux in `src/english/9180/cruces-0005.md`.
- **0149D** a comma after *deformes ¹⁷*: the archive copy may set one. Princeton does not settle it, and the
  English is unaffected. Crux only.
- **0148B** *mundare*: printed on both copies. It may stand for *mandare*. It is not a divergence from the twin;
  the English renders it literally and the crux is logged.
- **0153C** *laudatur, in figura*: a possible faint comma on the archive copy only. It does not affect the
  English, so it is not filed.
