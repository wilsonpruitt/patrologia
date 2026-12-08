# 9183 Eriugena, *Versio Ambiguorum S. Maximi*: pending TEI patches (stint B, chunks 0003–0005, cols 1203C–1212B)

Sites where this translator read the column at the PL 122 plate and the type differs from our Corpus
Corporum twin. **The English already renders the plate** at the site below; this file records the
divergence so the Latin converges on it when the patch pass lands. Do not edit
`sources/pl/tei/9183.xml` or `data/tei-patches/9183.json` from here; the orchestrator merges.

Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9183.xml`.

Opened by: E6 stint B, 2026-12-08. Working plate: archive.org
`patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n640–n644, printed corners read FIRST on every
leaf (n640 = 1203/1204, n641 = 1205/1206, n642 = 1207/1208, n643 = 1209/1210, n644 = 1211/1212).
Map `leaf = (odd column + 77)/2` held on all five. Second witness: Google Books Princeton
`YkVOAAAAYAAJ` at zoom=3.

Range otherwise collated with zero divergences (see `9183-PLATE-READS-0003.json`).

---

## 1208C: our twin reads `quidesse`, the plate reads `quid esse` — PROPOSED (two copies, word division)

- **Our twin prints:** `neque aliud quidesse praeter hoc, eorum, quae sunt, capitulum`
- **The plate prints:** `neque aliud quid esse praeter hoc, eorum, quae sunt, capitulum`
- **Plate:** archive leaf **n642**, corners **1207 / 1208**, right column, band C. Two words with
  ordinary spacing between them.
- **Second witness:** Princeton `YkVOAAAAYAAJ` PA1207, same line: `quid esse`. Two copies agree.
- **Why it matters:** `quidesse` is not a Latin word; the plate's `aliud quid esse` ("anything else
  is") construes and answers Migne's Greek μὴ ἄλλο τι εἶναι (PG 91, 1088D–1089A).
- **English as written** (`src/english/9183/0004.md`): "and that nothing else is, besides this, the
  head [that is, consummation] of the things that are".
- **Proposed patch:** `find` `aliud quidesse praeter` → `replace` `aliud quid esse praeter`
