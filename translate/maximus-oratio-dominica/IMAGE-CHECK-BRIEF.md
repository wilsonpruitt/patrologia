# Image-check reader brief — Maximus *Expositio orationis dominicae* (kt method, pass 1). Coordinator: Opus, 2026-11-28

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 90, 600 dpi; in this stretch the Greek column is the LEFT on even pdf pages, the RIGHT on odd), what the plate prints at each spot a
translator flagged. Sheets: `/Users/wilsonpruitt/patrologia/raw/kraken/maximus-oratio-dominica/sheets/sheet-NNN.png` (24 slots
each, 3 columns). Each slot's red label = `slot. tag [kind] printed → reading`: *printed* is what the OCR gave, *reading*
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

**Comment format:** a `plate=<form>` is the LAST thing in its comment (a script reads every Greek token after `plate=`
as the plate's text, and stops at the first Latin letter); any other words go BEFORE it: `blotted_but_plate=ὅλως·`.

**Record each sheet as soon as you have read it**, one Bash call per sheet:

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-oratio-dominica <N> "1R 2R 3?:crop_on_Latin 4M:plate=τόπον …" --out=translate/maximus-oratio-dominica/IMAGE-CHECK-<YOURLETTER>.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and
the slot list with `awk -F'\t' '$1=="NNN"' raw/kraken/maximus-oratio-dominica/sheets/ROWS.tsv` when a label is cut off.
No other files, no web, no agents, no edits to anything else. Final message, short: sheets done, counts R/P/M/?, and any
reading that changes the sense of a sentence (an M on a negative, a name, a numeral) with its tag.


*Expositio orationis dominicae* specifics: a continuous treatise, pages 439–458, Greek LEFT on even pdf pages, RIGHT on odd. Migne's own square brackets are printed text
(«[alter codex …]», «[r. …]», «[Fr. …]», «[vel Fr. …]»): a row about a bracket is settled by reading the bracket's letters on the plate (give the whole bracket as `plate=`).
**⚠ CLIPPED SCAN: on p0442 and p0444 our only scan cuts off the LEFT edge of the Greek column** (the first letters, often a whole word, of every line are not on the image; the
translator supplied them from another transcription). For a row on those two pages: if the flagged letters are VISIBLE on the plate, give R/P/M as usual; if they fall in the
cut-off margin, the verdict is `?:clipped_scan` — never guess what the margin held.
The sheet's whole-line crops often land 1–3 lines off: where a slot is undecidable on the sheet, cut your own crop from the 600 dpi page
`raw/kraken/maximus-oratio-dominica/pages/p-NNNN.png` (PIL, save under the scratchpad /private/tmp/) and READ it before giving a verdict or `?`.
Reserve M for a form the plate really prints wrong; a print convention the reading only normalises (an acute for a circumflex, a raised point) is P.
On p0458 the SCHOLIA (lines 5–34) carry garbled keys after the numerals («Fν.», «Εr.», «γ.v.εr.»): read exactly what the plate prints there (`plate=` with Latin letters is allowed for these rows only: write it after the Greek, e.g. `plate=γʹ._Fr.`).
**Rows that bear on the sense — look hardest:** any row on a negative (οὐ/μή/οὐκ), especially **p0454.11 μὴ φυλάττων**; p0449.29 ὃν/ὂν; p0449.48 ἀνθύπαρκτος/αὐθύπαρκτος; p0442.02–03 σὺν/ἐν Θεῷ;
p0453.33 τὴν αὐτὴν; the od-004 parentheses «(Δα. Ἑλληνικὸς λόγος)» / «(Μαὁ Ἰουδαϊκὸς λόγος)» (p0449–0450: what does the plate print, and in what type?).
