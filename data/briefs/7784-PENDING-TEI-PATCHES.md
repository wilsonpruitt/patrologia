✅ 2026-12-03 orchestrator: both entries below folded into data/tei-patches/7784.json and chunk 0000 edited in place.

# 7784 *De divisione*: pending TEI patches (stint 2, C1b, s184–s337), read at the plate 2026-12-03

Not applied (stint 2 may not re-chunk or re-stamp). The English already renders the reading in the right-hand column. First printing =
our scan `raw/scans/pl064/pl064.pdf` (page = (col + 11)/2) and the third copy `raw/scans/pl064-w3/pl64-w3.pdf` (page = (col + 13)/2);
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (page = (col − 9)/2).

| idno | col | chunk / sentence | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7784 | 0885A | 0000 / s206 | `corporum alia sunt animala` | `animata`, BOTH printings: a digitization fault | p448 (300 + 600 dpi); second printing p438 (clean) |
| 7784 | 0890D | 0000 / s331 | `quidquid ipsorum dividitus [0891A] in opposita` | first printing `dividitu` + a blotted last letter (neither *r* nor *s* legible, no hyphen) on both copies; second printing `dividitur` clean. **E11** | p450 (600 dpi); third copy p451 (600 dpi); second printing p440 (600 dpi) |

Suggested patches (for `data/tei-patches/7784.json` at the next re-chunk):
- `col` = `0885A`, `find` = `alia sunt animala`, `replace` = `alia sunt animata`, `why` = "TEI 'animala' for 'animata': our scan p448
  col 885A and the second printing p438 both print 'animata'; digitization fault".
- `col` = `0890D`, `find` = `ipsorum dividitus`, `replace` = `ipsorum dividitur`, `why` = "E11 (PL 64): TEI 'dividitus' (a non-word);
  the first printing (our scan p450 and the third copy p451, 600 dpi) ends the line 'dividitu' with the last letter lost in a blot; the
  second printing p440 prints 'dividitur' clean. Patched toward the construing printing; no marker".

Check after applying: `node scripts/chunk-work.mjs 7784` then `mark-sentences --force` (orchestrator only); exactly these two words
should change in the Latin and all 337 sentence ids stay; no English edit needed.

Not patches (recorded in `src/english/7784/cruces.md`, Stint 2): 890C first printing `pone, ponè` (a mark over the e in an over-inked
band) vs second printing and TEI `pone, pone` (the TEI construes; nothing changes); 884B first printing over-inks `medium`, second
printing clean `medium` = TEI.
