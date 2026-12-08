# RUN — Eriugena E6, *Versio Ambiguorum S. Maximi* (idno 9183). Opened 2026-12-08 (Opus coordinator)

Wilson 2026-12-08: "Let's go back and do e6 with a fable pilot. It all needs to be done." Model: **Fable pilot, then Opus.**
Scope (ruled 2026-12-07, CONTEXT.md §5): **web** = 9183 as PL 122 prints it (preface + capitula I–VIII, to PG col 1117), `pl/122/…`,
page says it is Floss's fragment; **print** = the whole version from PG 91's Latin column (Amb 6–71, ~70K words) — a later, separate go.
"It all needs to be done": the queue's other E-works (E1–E5, E7–E9) follow, each with its own go.

Steps: 1 Setup (Sonnet) → 2 Convention pilot (Fable; Wilson rules) → 3 Translation (Opus; every page at the plate) → 4 blind read (Opus) → 5 build/ship (OKs).
Burn stated: ≈0.3M pilot + ≈1.2–1.4M fragment.

## 1. Setup — LAUNCHED

## Print-version Latin base — Tesseract (lat), 2026-12-08 (Wilson: "Tesseract works")
- PG 91 Latin column, pp. 585–771 (Amb 6–71 + preface), 187 pages → `raw/eriugena-versio-ambiguorum/tesseract/p-NNNN.txt` (gitignored; LOG.tsv). ≈75,400 words.
  Crops from Kraken's layout `raw/kraken/maximus-ambigua/regions.json` (`MainText_ColLatin`, top to bottom); `--psm 4`.
- Measured on 4 pages vs PL 122 TEI: 75% word match, much of the gap being real PG/PL spelling differences; est. ≈90% word accuracy. Kraken's
  Greek-model pass over the same column: 44% (unusable). Typical Tesseract errors: æ→z («animz», «quz»), f/t, d/t.
- ⚠ p-0742: layout labelled BOTH columns Greek; left (Latin on even pages) OCRed separately — output is badly garbled (238 words): read that page
  from a second copy (BIM `raw/pg-alt/091--bim-1860.pdf`, HARV) at translation. No other page short (<60% of the 393-word median).
- This is a BASE, not a text: the print-version stints correct it at the plate page by page (exhaustiveness rule); PL 122 TEI collates cols 1062–1117.
