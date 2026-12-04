# 7787: pending TEI patches (found after chunking; later stints may not re-chunk)

For the orchestrator: add to `data/tei-patches/7787.json` and re-chunk when the work is next chunked. Each `find` is given exactly
as in `sources/pl/tei/7787.xml` and matches once (grep-checked). The English already renders the patched reading.

## Stint 2 (C7b, 2026-12-04)

1. **771B *prae er ea* → *praeter ea*** (E11).
   - `find`: `quod prae er ea esse`
   - `replace`: `quod praeter ea esse`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p391, 771B, read at 300 and 600 dpi) prints 'præ er ea' with the t dropped (a gap), and the TEI copies it; the SECOND printing (patrologiaecurs12unkngoog p382, 771B) prints 'præter ea' clean. Patched toward the construing printing; no marker."
   - English (0002 ⟦s7⟧): "besides these".

2. **771C *dostruat* → *destruat*** (E11).
   - `find`: `hominem dostruat,`
   - `replace`: `hominem destruat,`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p391, 771C, read at 300 and 600 dpi) prints 'do-|struat' across a line end, and the TEI copies it ('dostruat', not a word); the SECOND printing (patrologiaecurs12unkngoog p382, 771C) prints 'de-|struat' clean. Patched toward the construing printing; no marker."
   - English (0002 ⟦s10⟧): "if one destroy".

✅ 2026-12-04 orchestrator: stint-2 entries 771B praeter, 771C destruat folded in.
