# Image-check reader brief — Maximus *Capita de caritate* (kt method, pass 1). Coordinator: Opus, 2026-11-29

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 90, 600 dpi; in this stretch the Greek column is the LEFT on even pdf pages, the RIGHT on odd), what the plate prints at each spot a
translator flagged. Sheets: `/Users/wilsonpruitt/patrologia/raw/kraken/maximus-capita-caritate/sheets/sheet-NNN.png` (24 slots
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

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-capita-caritate <N> "1R 2R 3?:crop_on_Latin 4M:plate=τόπον …" --out=translate/maximus-capita-caritate/IMAGE-CHECK-<YOURLETTER>.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and
the slot list with `awk -F'\t' '$1=="NNN"' raw/kraken/maximus-capita-caritate/sheets/ROWS.tsv` when a label is cut off.
No other files, no web, no agents, no edits to anything else. Final message, short: sheets done, counts R/P/M/?, and any
reading that changes the sense of a sentence (an M on a negative, a name, a numeral) with its tag.


*Capita de caritate* specifics: four centuries of numbered chapters, pages 493–553 (after IV.100 on p0550, fifty anonymous scholia in the main column), the Greek column on the side the scaffold's page header gives
(LEFT on even pdf pages, RIGHT on odd, in this stretch). Migne's own square brackets are printed text with Latin sigla («[Fr. …]», «[v. …]», «[al. …]» …): a row about a bracket is settled by reading the whole bracket on the plate
(give it all as `plate=`, siglum included: Latin letters are allowed in a bracket `plate=`, written after the Greek, e.g. `plate=[Fr._ἀγαπᾷν]`). **Read the sigla of every bracket you meet on your sheets' lines and list them in your final message.**
**Chapter numerals: Kraken cannot read the koppa (ϟ, 90) and loses many numerals: a `heading` row is settled by reading the numeral on the plate.**
**⚠ CLIPPED SCAN: on p0502, p0514, p0516, p0528, p0530 (and perhaps p0542) our only scan cuts off the LEFT edge of the Greek column**; the translators supplied the line openings from another transcription. For a row there: if the
letters are VISIBLE, give R/P/M as usual; if they fall in the cut-off margin, `?:clipped_scan` — never guess. Say if you find another page clipped.
**On this 1-bit scan rough and smooth breathings look alike:** a breathing-only row is `?:breathing_1bit` unless the mark is unmistakable. **A merely WORN or broken letter is `?:worn_sort`, never M** (single scan: wear vs scan damage undecidable). Letters under an ink blot: `?:blotted_scan`.
The sheet's whole-line crops often land 1–3 lines off: cut your own crop from the 600 dpi page `raw/kraken/maximus-capita-caritate/pages/p-NNNN.png` (PIL, save under /private/tmp/) and READ it before giving a verdict or `?`.
Reserve M for a wrong letter the plate clearly prints whole; a print convention the reading only normalises (an acute for a circumflex, a raised point, a missing coronis) is P.
**Rows that bear on the sense — look hardest:** any row on a negative (οὐ/μή/οὐκ), especially where a translator kept or supplied one against the witness (I.56 οὐ; III.37 μή; IV.35 «οὐ οὐράνιος» → ὁ; IV.67 οὐ); II.3 παραφρονεῖν (print? Latin *contemnamus*);
I.35 «Πάθος [πάθος]»; IV.3 ὅτι/ὅτε; III.60 αὐτὸν; IV.27 σωτηρίαν; the restored lines p0499.12, p0507.45.
