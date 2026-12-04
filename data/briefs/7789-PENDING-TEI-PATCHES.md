# 7789 Dialogi in Porphyrium: pending TEI patches (found after chunking; NOT applied)

Later stints may not re-chunk or re-stamp (BOETHIUS-TIER-C-BRIEF). Each fault below is recorded here and as a crux; the English
renders the reading given in "replace". The orchestrator applies these to `data/tei-patches/7789.json` and re-chunks only if it
decides to. Each `find` is given exactly as it stands in `sources/pl/tei/7789.xml` and was grepped to match once.

## Stint 2 (C6b, chunks 0002–0003)

1. **Col. 0019D, chunk 0002 s92** (E11).
   - `find`: `nisi prius esset constaret`
   - `replace`: `nisi prius esse constaret`
   - `why`: "E11: TEI 'esset constaret' does not construe (two finite verbs). It follows the FIRST printing, which prints 'nisi prius esset
     constaret' at 19D (our scan raw/scans/pl064/pl064.pdf p14). The SECOND printing (raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf
     p14, 300 dpi) prints 'nisi prius esse constaret'. Patch toward the construing printing; no marker."
2. **Col. 0022C, chunk 0003 s7** (digitization).
   - `find`: `quae uno vocabulo apellentur,`
   - `replace`: `quae uno vocabulo appellentur,`
   - `why`: "Digitization: TEI 'apellentur' is a misspelling. The FIRST printing (our scan p15, col. 22C) and the SECOND printing (w2 p15)
     both print 'appellentur'. Patch to the plate; no marker."

✅ 2026-12-04 orchestrator: stint-2 entries 19D esse, 22C appellentur folded in.

## Stint 3 (C6c, chunks 0004–0006)

1. **Col. 0028C, chunk 0005 s7** (digitization: a word dropped).
   - `find` (two TEI lines, one line break):
     ```
     accidentibus quae
     cum principaliter individuis fuerint, in speciebus
     ```
   - `replace`:
     ```
     accidentibus quae
     cum principaliter in individuis fuerint, in speciebus
     ```
   - `why`: "Digitization: the TEI drops 'in' before 'individuis'. The FIRST printing (our scan raw/scans/pl064/pl064.pdf p18, col. 28C, read zoomed at 300 dpi) prints 'cum principaliter in individuis fuerint, in speciebus'; the SECOND printing (raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p18) prints the same. Patch to the plate; no marker."
   - Grepped: the two-line `find` matches `sources/pl/tei/7789.xml` exactly once (lines 1290–1291).

✅ 2026-12-04 orchestrator: stint-3 28C in folded in. 28A proprietatem/unitatem left for the blind read.
