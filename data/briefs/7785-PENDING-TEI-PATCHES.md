# ✅ APPLIED 2026-12-02 (orchestrator: patch in data/tei-patches/7785.json; one-word edit to the stamped chunk 0004, dry re-chunk differs from it only by the notes layer)

# 7785 *De persona et naturis duabus* (Contra Eutychen) — pending TEI patches from stint B-4, read at the plate 2026-12-02

Corpus Corporum transcription errors against the plate (`raw/scans/pl064/pl064.pdf`, 300 dpi; second printing
`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`). Not applied (stint B-4 may not re-chunk or re-stamp). The English
(`src/english/7785/`) already renders the plate reading. Apply via `data/tei-patches/7785.json` at the next re-chunk.

| idno | col | chunk | TEI reads | plate reads | pages |
|---|---|---|---|---|---|
| 7785 | 1350B | 0004 | `sed cum alia res materia fundamento nititur` | `sed cum alia res materiæ fundamento nititur` (both printings) | p692 (our copy); p668 (second printing) |

No other divergence between our TEI and the plate in cols 1347C–1354D, word for word. Not patches (Migne's text on both
printings, glossed `[cj:]` in the English): 1347D *duas esse naturas*, 1350D *Ex utrisque vero*.
