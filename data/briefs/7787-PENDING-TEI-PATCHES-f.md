# 7787: pending TEI patches, stint 6 (C7f, chunks 0011–0012, 2026-12-04)

For the orchestrator: merge into `data/briefs/7787-PENDING-TEI-PATCHES.md` / `data/tei-patches/7787.json`. The `find` is exactly as in
`sources/pl/tei/7787.xml` (line 3124) and matches once (grep-checked). The English already renders the patched reading.

f1. **808B *quae nor* → *quae non*** (E11).
    - `find`: `nulla res est quae nor`
    - `replace`: `nulla res est quae non`
    - `why`: "E11: the FIRST printing (our scan pl064.pdf p409, 808B, line end, read at 300 and 600 dpi) prints 'quæ nor' (a damaged n), and the TEI copies it ('nor', not a Latin word); the SECOND printing (patrologiaecurs12unkngoog p399, 808B) prints 'quæ non' clean. Patched toward the construing printing; no marker."
    - English (0011 ⟦s21⟧): "there is no thing which is not [0808C] an animal".

No other TEI fault in 807B–814B. (Markup only, NOT filed as a patch, for the orchestrator's judgment: the 807 table of four contrapositions
is carried by the TEI as a `<list>` of four `<item>`s with the two printed columns run together and no cell separator; the plate (p409)
sets it as two columns. The English mirrors the Latin as it stands: one line per item, no separator. If it is re-marked as a table, the
English rows take " | " between the cells.)

✅ 2026-12-04 orchestrator: f1 808B non folded in.
