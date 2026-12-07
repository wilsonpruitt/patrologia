# Image-check reader brief, LATIN-ONLY chunks — Maximus *Acta* (PG 90.109–222, kt method, pass 1). Coordinator: Opus, 2026-12-07

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 90, 600 dpi; Migne's LATIN, the Latin-only pieces: no Greek is printed on these columns), what the plate prints at each spot a
translator flagged. Sheets: `/Users/wilsonpruitt/patrologia/raw/kraken/maximus-acta/sheets-latin-ac-0NN/sheet-NNN.png` (one folder per chunk; 20 slots each, 2 columns), each tile = the tagged line with one line above and below, red bar on the target line. Slot details in that folder's `ROWS.tsv` (sheet slot chunk tag printed reading kind located); `located` = tag / moved±n / tag? / MISSING.
what the translator thinks the plate must say. The red underline marks where the tool thinks the word is; the red bar at
the left marks the line. Slot details are in `sheets/ROWS.tsv` (columns: sheet slot chunk tag printed reading kind located);
`located` = word / line / MISSING.

**Verdict per slot, one letter:**
- **R** the plate shows the translator's *reading* (letters, accent, breathing, punctuation as the reading has them).
- **P** the plate shows what the OCR *printed* (the translator was wrong; the row is withdrawn).
- **M** the plate prints a faulty form (Migne's own misprint): the plate agrees with *printed* (or shows a third
  wrong form) AND the *reading* is what the sense needs. Add a comment `plate=<form>` if the plate shows a third form.
- **?** you cannot see it: the crop is on the wrong word, on the Latin column, cut off, or the mark is too blotted.
  Don't guess. A `?` gets a whole-line crop in pass 2. Comment why (`crop_on_Latin`, `wrong_word`, `blotted`).
If the plate shows a form different from BOTH printed and reading but the reading's sense is right, use **R** with
`plate=<form>`. Comments: no spaces (use `_`).

**Calibration:** about a third of whole-line crops (`located` = line) land on the wrong line; a `?` is fine, a guess is not. A raised point (·) after a word is punctuation: if the reading adds or drops one, look for it.

**Comment format:** a `plate=<form>` is the LAST thing in its comment; any other words go BEFORE it, joined with `_`: `worn_but_plate=quæ`.

**Record each sheet as soon as you have read it**, one Bash call per sheet:

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-acta <N> "1R 2R 3?:wrong_line 4M:plate=quæ …" --rows=raw/kraken/maximus-acta/sheets-latin-ac-0NN/ROWS.tsv --out=translate/maximus-acta/IMAGE-CHECK-LATIN-ac-0NN.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and
the slot list with `awk -F'\t' '$1=="NNN"' raw/kraken/maximus-acta/sheets-latin-ac-0NN/ROWS.tsv` when a label is cut off.
No other files, no web, no agents, no edits to anything else. Final message, short: sheets done, counts R/P/M/?, and any
reading that changes the sense of a sentence (an M on a negative, a name, a numeral) with its tag.


*Latin* specifics: comments' `plate=` take the LATIN as printed (æ/œ, j, accents as printed; no spaces: use `_`). The OCR of this 1-bit scan confuses æ/z, e/c, u/n, rn/m, li/h, ſ/f: a row the translator corrected for one of those is R if the plate shows the reading.
**`[w9284: …]` rows** (a word supplied from PL 129): read whether the PLATE prints it. R = printed as supplied; P = the plate does not print it (the fill is withdrawn); comment the plate's actual text.
**Columns tops and feet were read at the plate already** (`translate/maximus-acta/verify/LATIN-EDGES.tsv`): use it, don't redo it; lines tagged `.00a` and foot lines `.57`+ are newly restored from the OCR (their OCR faults are rows for you only if a row names them).
Migne's square brackets and bracketed roman numbers ([xliij]) are printed text: give them whole. A merely WORN letter is `?:worn_sort`, never M. Reserve M for a wrong letter the plate clearly prints whole (e.g. p0102.R.07 «Juliano» = M, already settled).
Whole-line crops may land off the line: cut your own crop from `raw/kraken/maximus-acta/pages/p-NNNN.png` (PIL, save under /private/tmp/claude-501/), READ it, note `own_crop`.
**Rows that bear on the sense — look hardest:** every negative (non/nec/neque/nullus/nihil/nunquam); names (Theodosius, Anastasius, Euprepius/Euprepes, Schemaris/Chemareus, Lazica, Perberis, Bizya, Mesembria, Trapezus); numerals and dates (Kalends, indictions); Migne's foot-note calls (a), (b), * — give the note text in the comment if a row is a call.
