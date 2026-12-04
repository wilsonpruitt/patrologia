# 7787: pending TEI patches, stint 7 (C7g, 2026-12-04, chunks 0013–0014)

For the orchestrator to merge into `data/briefs/7787-PENDING-TEI-PATCHES.md` / `data/tei-patches/7787.json`. Each `find` is given exactly
as in `sources/pl/tei/7787.xml`, on one line, and matches once (grep-checked). The English already renders the patched reading.

g1. **814C *consensis e* → *consensisse*** (E11).
   - `find`: `consensis e, qui sunt`
   - `replace`: `consensisse, qui sunt`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p412, 814C, read at 300 and 600 dpi) prints 'consensis e' with an s dropped (a speck in the gap), and the TEI copies it; the SECOND printing (patrologiaecurs12unkngoog p402, 814C) prints 'consensisse' clean. Patched toward the construing printing; no marker."
   - English (0013 ⟦p8⟧ ⟦s2⟧): "seems to have consented".

g2. **815B *particulareme olligens* → *particularem colligens*** (E11).
   - `find`: `particulareme olligens`
   - `replace`: `particularem colligens`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p413, 815B, zoomed) prints 'particularemc olligens', the word space displaced one letter; the TEI's 'particulareme olligens' is in neither printing; the SECOND printing (patrologiaecurs12unkngoog p403, 815B) prints 'particularem colligens' clean. Patched toward the construing printing; no marker."
   - English (0013 ⟦p8⟧ ⟦s16⟧): "collecting a particular affirmative".

g3. **820A *quoties universali affirmatione* → *quoties ex universali affirmatione*** (digitization fault; plate clean).
   - `find`: `Quartus modus tertiae figurae est quoties universali`
   - `replace`: `Quartus modus tertiae figurae est quoties ex universali`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p415, 820A, zoomed) prints 'quoties ex univer-|sali', and the SECOND printing (patrologiaecurs12unkngoog p405, 820A) prints 'quoties ex univer-|sali' too; the TEI drops 'ex'. Patched toward the plate; no marker."
   - English (0014 ⟦p21⟧ ⟦s1⟧): "as often as from a universal affirmation".

✅ 2026-12-04 orchestrator: g1–g3 folded in.
