✅ 2026-12-03 orchestrator: 1017C and 1022A folded into data/tei-patches/7772.json, chunks edited in place. Later stints append below.

# 7772 *Interpretatio Elenchorum sophisticorum*: pending TEI patches

Corpus Corporum transcription errors against BOTH printings of PL 64 (our scan `raw/scans/pl064/pl064.pdf`, page = (col + 15)/2;
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, page = (col − 13)/2), not Migne defects. Not applied (later
stints may not re-chunk or re-stamp). The English renders the plate reading; no marker fired.

## Stint 2 (C2b, chunks 0004–0007, cols 1016D–1026A), read at the plate 2026-12-03

| idno | col | chunk / sentence | TEI reads | plate reads (both printings) | pages |
|---|---|---|---|---|---|
| 7772 | 1017C | 0004 / p2 s3 | `propter ea quae in goemetria` | `… in geometria` (ours: the t worn, `geome:ria`, but g-e-o; second printing clean) | p516 (300 dpi); w2 p502 (clean) |
| 7772 | 1022A | 0006 / p3 s12 | `dicunt oportere, et agero` | `… et agere` (ours heavy-inked, the last letter the same shape as the final e of `oportere` on the line; second printing `agere`, final e matching `oportere`, at 600 dpi) | p518 (300 + 600 dpi); w2 p504 (600 dpi) |

Suggested patches (for `data/tei-patches/7772.json` at the next re-chunk; both `find` strings sit on one TEI line):
- `col` = `1017C`, `find` = `propter ea quae in goemetria`, `replace` = `propter ea quae in geometria`, `why` = "Digitization fault:
  TEI 'goemetria' (a non-word). Our scan p516 col 1017C prints 'geometria' (t worn); the second printing p502 prints 'geometria'
  clean. Both printings agree against the TEI."
- `col` = `1022A`, `find` = `dicunt oportere, et agero`, `replace` = `dicunt oportere, et agere`, `why` = "Digitization fault: TEI
  'agero' (a non-word against 'agere juste magis quam divitiis affluere'). Our scan p518 col 1022A prints 'agere' (heavy ink); the
  second printing p504 prints 'agere'. Both printings agree against the TEI."

Not patches (printing differences where the TEI follows our scan and construes; nothing changes; recorded in `cruces.md`):
1017D first printing `secundum unamquamque artem est falsus syllogismus` (TEI agrees), second printing p502 `artem et falsus`;
1022B first printing `quam divitiis affluere` (TEI agrees), second printing p504 `quam divitis affluere`.

## Stint 3 (C2c, chunks 0008–0010, cols 1025B–1032C), read at the plate 2026-12-03

None. The TEI agrees with our scan pp. 520–523 word for word; at the two sites where our copy's type is damaged (1030A *fa-|c e·?*,
1030B *omnino et potest*) the TEI already reads with the clean second printing (p508 *facies*, *omnino ut*). Printing differences
where ours construes (nothing changes; recorded in `cruces.md`, stint 3): 1026C *interrogatur* / w2 *interrogant*; 1026C *diviso* /
w2 *divisio*; 1029A *redargutionum* / w2 *redargutionem*; 1029A *sit conclusio* / w2 *si conclusio*; 1030A *significat* / w2
*significabat*.

## Stint 4 (C2d, chunks 0011–0014, cols 1032C–1040D), read at the plate 2026-12-03

| idno | col | chunk / sentence | TEI reads | plate reads | pages | class |
|---|---|---|---|---|---|---|
| 7772 | 1036B | 0012 / p1 s49 | `quare idem bonum: malum` | ours: a broken sort after `bonum` at the line end (a low bowl and a dotted stroke, the width of `et`, not a colon; 300 + 600 dpi); second printing `quare idem bonum et malum`, clean | p525; w2 p511 | digitization of a broken `et` (cf. stint 1's 1013D `Quandoque: autem`) |
| 7772 | 1038D | 0013 / p2 s19 | `si int valde inopinabilia` | ours: `si` ends the line, the next line begins with a blank where the `s` of `sint` should be (`·int`, 600 dpi); second printing `si \| sint valde inopinabilia`, clean | p526; w2 p512 | E11 (dropped sort on our printing; the TEI copied it) |
| 7772 | 1039B | 0014 / p1 s3 | `quamdam ratiscinativam de` | ours: `rati·cinativam`, the o worn to fragments, no s (600 dpi); second printing `ratiocinativam`, clean | p527; w2 p513 | digitization of a worn `o` |
| 7772 | 1039C | 0014 / p1 s4 | `sustinentes, tu emur positionem` | ours: `tu emur`, a blank where the second `t` should be (600 dpi); second printing `tutemur`, clean (600 dpi) | p527; w2 p513 (600 dpi) | E11 (dropped sort on our printing; the TEI copied it) |

Suggested patches (for `data/tei-patches/7772.json` at the next re-chunk; each `find` sits on one line of `sources/pl/tei/7772.xml`):
- `col` = `1036B`, `find` = `quare idem bonum:`, `replace` = `quare idem bonum et`, `why` = "TEI 'bonum: malum'. Our scan p525 col 1036B sets a broken sort after 'bonum' at the line end (the shape and width of 'et', not a colon; 300 and 600 dpi); the second printing p511 prints 'quare idem bonum et malum' clean, as the clause's own model 'haec bonum et malum' a line above. The TEI's colon is the broken et."
- `col` = `1038D`, `find` = `int valde inopinabilia`, `replace` = `sint valde inopinabilia`, `why` = "E11: TEI 'si int' (a non-word) follows our printing, p526 col 1038D, where the s of 'sint' has dropped out at the head of the line (blank visible at 600 dpi); the second printing p512 prints 'si | sint valde inopinabilia' clean. Patched toward the construing printing; no marker."
- `col` = `1039B`, `find` = `quamdam ratiscinativam de`, `replace` = `quamdam ratiocinativam de`, `why` = "TEI 'ratiscinativam' (a non-word). Our scan p527 col 1039B prints 'rati·cinativam' with the o worn to fragments (no s; 600 dpi); the second printing p513 prints 'ratiocinativam' clean."
- `col` = `1039C`, `find` = `sustinentes, tu emur positionem`, `replace` = `sustinentes, tutemur positionem`, `why` = "E11: TEI 'tu emur' (not a word) follows our printing, p527 col 1039C, where the second t has dropped out (blank visible at 600 dpi); the second printing p513 prints 'tutemur positionem' clean (600 dpi). Patched toward the construing printing; no marker."

The English (0012, 0013, 0014) already renders the patched readings: "good and evil", "if the things taken are very inopinable", "ratiocinative", "we should defend".

Not patches (printing differences where the TEI follows our scan and construes; nothing changes; recorded in `cruces.md`, stint 4):
1035C w2 p511 `inpossibile` (ours `impossibile`); 1036B w2 `utrumque utique` (ours `utrique`); 1036C head w2 `Dilationes negationis` (ours `Dilutiones nugationis`); 1038D w2 `talium interrogationem` (ours `interrogationum`); 1039B w2 `proposito de iis` (ours `ex iis`); 1039C w2 `sophistice vicinitatem` (ours `sophistices`).


✅ 2026-12-03 orchestrator: stint-4 entries (1036B, 1038D, 1039B, 1039C) folded in, chunks edited in place.
