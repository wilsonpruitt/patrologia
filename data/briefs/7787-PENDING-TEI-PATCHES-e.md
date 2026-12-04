# 7787: pending TEI patches, stint 5 (C7e, chunk 0010, 2026-12-04)

For the orchestrator to merge into `data/briefs/7787-PENDING-TEI-PATCHES.md` (numbering continues after stint 4's 9) and then into
`data/tei-patches/7787.json`. The `find` is given exactly as in `sources/pl/tei/7787.xml` and matches once (grep-checked). The English
already renders the patched reading.

## Stint 5 (C7e, 2026-12-04)

E1. **800C *contraiis* → *contrariis*** (digitization fault; plate clean).
   - `find`: `ipsis contraiis positae`
   - `replace`: `ipsis contrariis positae`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p405, 800C, read at 300 dpi) prints 'contrariis' clean; the TEI's 'contraiis' is not a word. Patched toward the plate; no marker."
   - English (0010 ⟦s9⟧): "placed naturally under the contraries themselves".

✅ 2026-12-04 orchestrator: E1 800C contrariis folded in.
