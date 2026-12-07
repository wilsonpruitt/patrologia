# Pass-2 image check — Maximus *Acta* (PG 90.109–222): the rows pass 1 marked `?`. Coordinator: Opus, 2026-12-07

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read returns no image,
an error, or "[media removed]"/"request limit", retry ONCE with a crop ≤ 1600 px wide; if that fails too, leave the row `?` and say so. A verdict
written from the label text, the OCR, the Latin or the sense alone is a fabrication.

Read `IMAGE-CHECK-BRIEF.md` (Greek) or `IMAGE-CHECK-LATIN-BRIEF.md` (Latin) in this folder first for the verdict letters (R / P / M / ?) and the
comment format (`plate=<form>` LAST in its comment, no spaces). This pass differs in one thing: **you have THREE copies of the page.**

**The witnesses** (all PG 90; our tags are `pNNNN` = page of OUR copy; Greek LEFT on even pages, RIGHT on odd; col(left) = 2·N − 7):
- **OURS** `~/patrologia/raw/kraken/maximus-acta/pages/p-0NNN.png` (600 dpi, 1-bit: breathings, diaereses and worn sorts blot).
- **ALT1** `~/patrologia/raw/pg-alt/090--PatrologiaGraeca.pdf`: **page = N − 2** (p70 ours = ALT1 p68 = cols 133/134; checked: ALT1 p70 = cols 137/138).
- **ALT2** `~/patrologia/raw/pg-alt/wilson-dl/090--content.pdf`: **page = N + 2** (checked: ALT2 p67 = cols 123/124).
  Render ONE page: `pdftoppm -r 400 -f K -l K -png <pdf> <your scratch dir>/a1` then crop with PIL and READ it.
  **Read the column numbers in the top corners before you use a reading**; if they are off, step ±1 page and say so in your final message.
  A verdict read on an alternate gets the prefix `ALT1_` or `ALT2_` in the comment (e.g. `ALT2_plate=ἀθεΐαν`).
- **Use the alternates for every row our plate cannot settle** before you write `?`. Where two copies are clean and DISAGREE, it is a press
  variant: say so (`ALT1_variant_…`), never M. Nothing stands on one witness against a clean other: if ours blots and an alternate is clean, the
  alternate decides; if all three blot, `?`.

## GREEK reader (73 rows)
Sheets: `~/patrologia/raw/kraken/maximus-acta/sheets2/sheet-NNN.png` (whole-line crops with context), rows in `sheets2/ROWS.tsv`. Pass-1 comments
are in `IMAGE-CHECK.tsv` (the `?` rows): read the reason (breathing_1bit, blotted margin pp. 82–88, diaeresis blob, Ἠχος/Ἤχος marks) first.
Record each sheet as you finish it:
`cd ~/patrologia && python3 scripts/kt-verdict.py maximus-acta <N> "1R:ALT1_… 2?:all_blotted …" --pass2`
(the verdicts REPLACE the `?` rows of `translate/maximus-acta/IMAGE-CHECK.tsv`).

## LATIN reader (35 rows)
Rows: `verify/LATIN-PASS2-ROWS.tsv` (same columns as the pass-1 files; tags `pNNNN.L|R.LL` = our page, column, line). No sheets: cut your own
crops from OURS, then ALT1/ALT2. Write your verdicts to **`verify/LATIN-PASS2.tsv`** (same columns; verdict and comment replaced; one row per input
row, in order); the coordinator merges them.

Final message: counts R/P/M/? per witness used; every row that changed the sense (negatives, numerals, names, a word, not just a mark); every
press variant; any page whose corners did not match the map.
