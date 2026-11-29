# Image-check reader brief — Maximus *Liber asceticus* (kt method, pass 1). Coordinator: Opus, 2026-11-28

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 90, 600 dpi; in this stretch the Greek column is the LEFT on even pdf pages, the RIGHT on odd), what the plate prints at each spot a
translator flagged. Sheets: `/Users/wilsonpruitt/patrologia/raw/kraken/maximus-liber-asceticus/sheets/sheet-NNN.png` (24 slots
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

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-liber-asceticus <N> "1R 2R 3?:crop_on_Latin 4M:plate=τόπον …" --out=translate/maximus-liber-asceticus/IMAGE-CHECK-<YOURLETTER>.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and
the slot list with `awk -F'\t' '$1=="NNN"' raw/kraken/maximus-liber-asceticus/sheets/ROWS.tsv` when a label is cut off.
No other files, no web, no agents, no edits to anything else. Final message, short: sheets done, counts R/P/M/?, and any
reading that changes the sense of a sentence (an M on a negative, a name, a numeral) with its tag.


*Liber asceticus* specifics: a dialogue in numbered sections, pages 459–472 and 483–492 (pdf 473–482 are a duplicate scan, never used), the Greek column on the side the scaffold's page
header gives. Migne's own square brackets are printed text with Latin sigla («[Fr. …]», «[al. …]», «[Al. …]», «[M. …]», «[Venet. …]» …): a row about a bracket is settled by reading the whole bracket on the
plate (give it all as `plate=`, siglum included: Latin letters are allowed in a bracket `plate=`, written after the Greek, e.g. `plate=[Fr._ἡμῖν_ἐχαρίσατο]`). **Read the sigla of every bracket you meet on your sheets'
lines even where the row is about something else, and list them in your final message** (the translators saw them garbled: «Εr..M. Νο.», «[Α», «r.»).
**⚠ OBLITERATED LINE ENDS: on p0459 (col. 912) lines 19–36 the last word of each line is covered by heavy ink damage in our only scan**; the translator rebuilt them from the hyphenation and the Latin. For a row
there: if the letters are VISIBLE, give R/P/M as usual; if they are under the blot, `?:blotted_scan` — never guess.
**On this 1-bit scan rough and smooth breathings look alike** (measured on the previous work): a breathing-only row is `?:breathing_1bit` unless the mark is unmistakable.
The sheet's whole-line crops often land 1–3 lines off: cut your own crop from the 600 dpi page `raw/kraken/maximus-liber-asceticus/pages/p-NNNN.png` (PIL, save under /private/tmp/) and READ it before giving a verdict or `?`.
Reserve M for a form the plate really prints wrong; a print convention the reading only normalises (an acute for a circumflex, a raised point, a missing coronis) is P.
**Rows that bear on the sense — look hardest:** any row on a negative (οὐ/μή/οὐκ); a section numeral (§15 p0465, §25 p0468.42 printed «κʹ»?, §37 p0484.50); p0468.03 παρὰ ῥάβδον; p0465.30 ἄλλῳ/ἄλλως; p0471.09 ἀκούομεν;
p0483.01 Δηλοῖ δὲ; p0484.44 ἀνοίσω; p0486.20 περ-|πεῇ; p0488.40 τοῦ Ἰσραήλ; p0490.46 σεαυτόν; p0491.39 ἕξωμεν; the Photius lines p0491.47–54 (restored by hand: check every word).
