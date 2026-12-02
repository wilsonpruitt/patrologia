# 7782 *De diffinitione*: pending TEI patches (stint 2, A7b, s107–s205), read at the plate 2026-12-02

A Corpus Corporum transcription error against BOTH printings of PL 64 (our scan `raw/scans/pl064/pl064.pdf`,
page = (col + 11)/2; second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, page = (col − 9)/2),
not a Migne defect. Not applied (stints 2–3 may not re-chunk or re-stamp). The English renders the plate reading.

| idno | col | chunk / sentence | TEI reads | plate reads (both printings) | pages |
|---|---|---|---|---|---|
| 7782 | 0898B | 0000 / s111 | `illic enim ponitur genus quod quid res ipsa sit de qua quaeritur explicetur` | `… ponitur genus quo quid res ipsa sit …` | p454 (300 dpi, zoomed); p444 (clean) |

Suggested patch (for `data/tei-patches/7782.json` at the next re-chunk): `find` = `ponitur genus quod quid res`,
`replace` = `ponitur genus quo quid res`, `why` = "TEI 'quod' for 'quo': both printings print 'quo' (p454 col 898B;
second printing p444); digitization fault".

Not patches (recorded for completeness): 0903C our scan and TEI `quid luxuriosus, et universa`, second printing
`luxuriosus. et` (a press difference in a point; both construe; nothing changes). Accent-only Greek differences
are in `src/english/7782/cruces.md` (Stint 2).

## Stint 3 (A7c, s206–s313), read at the plate 2026-12-02

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7782 | 0906B | 0000 / s242 | `tota accusatio ista mnnita est` | our scan `mnnita` (turned *u*; the TEI copied it); second printing `munita`. **E11**: ours does not construe, the second does | p458 (zoomed); p448 (clean) |
| 7782 | 0907C | 0000 / s262 | `Quinta decima species est αἰτιωδὴς.` (grave) | our scan `αἰτιωδής` (acute on η); second printing `αἰτιώδης`. Neither prints the grave | p459 (zoomed ×2.5; stint 1 read the same at 600 dpi); p449 |

Suggested patches (for `data/tei-patches/7782.json` at the next re-chunk):
- `find` = `ista mnnita est`, `replace` = `ista munita est`, `why` = "E11 (PL 64): our scan p458 col 906B prints 'mnnita' (turned
  u), which does not construe; the second printing p448 prints 'munita'; TEI patched toward the construing printing".
- `find` = `species est αἰτιωδὴς`, `replace` = `species est αἰτιωδής`, `why` = "Greek accent: our scan p459 col 907C prints
  αἰτιωδής (the second printing p449 αἰτιώδης); the TEI's grave is printed by neither; digitization fault".

Not a patch: 910B `nisi sorte` is printed by BOTH printings (p460; p450) and the TEI: Migne's own type, carried in the English as
`[sic: *sorte*]` (see cruces, Stint 3). Printing differences where the TEI construes (904B `definiuntur`/`definitur`, 904C
`turba … chaos est legum`/`tuaba … chaos legum`, 907A `dicit`/`dicitur`) are recorded in the cruces only.

## ✅ APPLIED 2026-12-02 by the orchestrator (post-translation re-chunk)
All three entries above (0898B *quo*, 0906B *munita* under E11, 0907C *αἰτιωδής*) are now in `data/tei-patches/7782.json`. Re-chunked and re-stamped with `mark-sentences --force`: exactly those three words changed in the Latin; all 313 sentence ids unchanged; `words:` unchanged (8,103). The English already rendered each; no English edit.
