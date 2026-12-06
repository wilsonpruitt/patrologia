# Image-check brief — Maximus *Computus ecclesiasticus* (kt method). Coordinator: Opus, 2026-12-06

Adapted from `translate/maximus-capita-theologica/IMAGE-CHECK-BRIEF.md`. Reader A = cp-001 … cp-003 (pp. 616–627); cp-004 … cp-008 are other readers'.

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns
no image, an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop and say which sheet failed and why. A verdict written
from the label, the OCR, the Latin, the sense or the arithmetic alone is a fabrication.

## What is checked
1. **Every row of the `## OCR` table** of each chunk (all kinds: ocr, doubt, heading, space, stray, numeral…).
2. **Every row of `raw/kraken/maximus-computus/checked/DOUBTS.tsv` on the chunk's pages** (kind `witness` = the grayscale Kraken disagrees; kind
   `numeral?` = a one-letter token + mark, δ᾿ = δέ or δʹ = 4). A doubt row already answered by an OCR-table row on the same line and word is checked
   once, as the OCR row (its label carries `‖DOUBT: …`). A doubt row the translator left out of the table (translator kept the base text) is its own
   slot, labelled `[witness/D]`: **printed = our base text, reading = the grayscale Kraken's reading**, so the kt verdicts keep their meaning
   (P = base is what the plate prints, nothing to do; R = the witness's reading is right).

## Scans (look at BOTH where both exist)
- **Base:** `raw/pg-alt/019--patrologia-volumes.pdf`, 1-bit, page images `raw/kraken/maximus-computus/pages/p-NNNN.png` (3813 × 6388).
- **Second:** `raw/pg-pdf/019.pdf`, grayscale page = alt + 20 for alt 616–634 (RUN.md §10). ⚠ Despite the name, this pdf is mixed: pdf pp. 636, 637, 639
  are 1-bit 600-dpi JBIG2, pp. 638 and 640–647 are 150-dpi colour JPX (soft, but grey levels show breathings and accents the 1-bit copy loses).
  Rendered at 5250 × 7334 (the size of the `raw/kraken/pg-019/xml` coordinates) with `pdftoppm -scale-to-x 5250 -scale-to-y 7334 -gray`.
- Greek column side: colLeft mod 4 (1 → left, 3 → right).

## Sheets
`raw/kraken/maximus-computus/sheets-A/` (built by `sheets-A/rows.py` → `ALLROWS.tsv`, then `sheets-A/sheets.py 4`; kt-sheet.py was not used because
it globs every chunk of the work and knows one scan). One slot per row, 4 a sheet (taller sheets are downscaled on view: keep them ≲2,600 px), one column: label, then the ALT crop (word-centred ±520 px, line ±1
line; black bar = target line, grey underline = where the word should be), then the GRAY crop of the same line found by text match. `ROWS.tsv` there
has sheet/slot/chunk/tag/printed/reading/kind/located (`+g` = the grayscale crop was found). When a crop misses, cut your own from the page image and
READ it before a verdict or `?`.

## Verdicts (one per slot)
- **R** the plate shows the *reading* (if it shows a third form whose sense is the reading's, R with `plate=<form>`).
- **P** the plate shows what was *printed* (the row is withdrawn).
- **M** the plate prints a faulty form whole and clear (Migne's misprint); `plate=<form>` if a third form.
- **?** not decidable, with a subtype: `clipped_scan`, `blotted_scan`, `breathing_1bit` (rough/smooth indistinct and the gray copy does not settle it),
  `worn_sort` (a worn or broken letter: never M), `diacritic_1bit` (accent/iota subscript/numeral mark lost in the 1-bit and unsettled by the gray).
- A print convention the reading only normalises is P. Comments without spaces (`_`); `plate=` LAST in its comment.
- Record: `python3 scripts/kt-verdict.py maximus-computus <N> "1R 2P 3?:breathing_1bit …" --rows=raw/kraken/maximus-computus/sheets-A/ROWS.tsv --out=translate/maximus-computus/IMAGE-CHECK-A.tsv`

## Computus specifics
- **NUMERALS ARE DATA.** Read the numeral the plate prints; never compute it. A value the cycle arithmetic predicts but the plate does not show is a
  finding (comment it), not a correction. The numeral sign ʹ versus an elision/apostrophe ᾿ is part of the reading: δʹ (4) vs δ᾿ (δέ).
- Kraken cannot read koppa (ϟ, 90) or sampi (ϡ, 900): rows on 90s/900s and the chapter numerals restored by sequence are settled at the plate.
- Brackets/parentheses in the Greek are Migne's printed text: give the whole bracket as the plate prints it (`plate=…`).
- Band letters (A–D) in the margin are `stray`: R if the plate shows a band letter there.
- Look hardest (RUN.md Step 1): p0624.16 ηʹ printed 90; p0621.07 6935; 6133 at p0624.53, p0625.16, .28; p0620.22/27/30 νζʹ vs νϛ; the δʹ-as-4 rows;
  **p0619.52 «ὡς μήτε … διαμαρτεῖν» (the negative)**; p0625.44 τῆς σελήνης (Latin *solis*); the brackets p0621.21 «(τῆς τε)», p0622.05 «ἐκ]»,
  p0622.47 «[ἥλιον]», p0626.08 «[λὸν».
- Out of scope here: kt-apply, any .en.md / scaffold / figure-tsv edit, cp-004 … cp-008.
