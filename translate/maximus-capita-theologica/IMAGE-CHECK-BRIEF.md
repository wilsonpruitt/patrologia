# Image-check reader brief — Maximus *Capita theologica et oeconomica* (kt method, pass 1). Coordinator: Opus, 2026-12-06

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 90, 600 dpi; in this stretch the Greek column is the LEFT on even pdf pages, the RIGHT on odd), what the plate prints at each spot a
translator flagged. Sheets: `/Users/wilsonpruitt/patrologia/raw/kraken/maximus-capita-theologica/sheets/sheet-NNN.png` (24 slots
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

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-capita-theologica <N> "1R 2R 3?:crop_on_Latin 4M:plate=τόπον …" --out=translate/maximus-capita-theologica/IMAGE-CHECK-<YOURLETTER>.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and
the slot list with `awk -F'\t' '$1=="NNN"' raw/kraken/maximus-capita-theologica/sheets/ROWS.tsv` when a label is cut off.
No other files, no web, no agents, no edits to anything else. Final message, short: sheets done, counts R/P/M/?, and any
reading that changes the sense of a sentence (an M on a negative, a name, a numeral) with its tag.


*Capita theologica* specifics: two centuries of numbered chapters, pages 555–601 (after II.100 on p0600, twelve anonymous scholia in the main column), Greek column on the side the scaffold's page header gives (col = 2×page − 27: Greek RIGHT where the left column number ≡ 3 mod 4, LEFT where ≡ 1).
Migne's own square brackets are printed text with Latin sigla («[r. …]», «[Er. …]», «[Reg. …]», «[ἴσ. …]» …): settle a bracket row by reading the whole bracket on the plate (give it all as `plate=`, siglum included, e.g. `plate=[Er._συνετὸς]`). **List the sigla of every bracket you meet in your final message.**
**Chapter numerals: Kraken cannot read the koppa (ϟ, 90): I.90–99 and II.90–99 were numbered by sequence; a `heading` row is settled by reading the numeral on the plate.**
**⚠ CLIPPED SCAN: p0582 (col. 1137) — our only scan cuts off the LEFT edge of the Greek column, lines 1–52**; openings were supplied from the myriobiblos transcription. Visible letters: R/P/M as usual; letters in the cut-off margin: `?:clipped_scan`, never guess. ⚠ p0582.01 ἀψευδής (privative, witness-only): look hardest.
**Blotted: p0594 (left edge, lines ≈36–52), p0596 (smear across the Greek), p0555 (title, corners); perhaps right-edge smears p0593, p0597, p0599.** Letters under ink: `?:blotted_scan`. Say if you find another clipped or blotted page.
**On this 1-bit scan rough and smooth breathings look alike:** a breathing-only row is `?:breathing_1bit` unless unmistakable. **A merely WORN or broken letter is `?:worn_sort`, never M.**
The whole-line crops often land 1–3 lines off: cut your own crop from the 600 dpi page `raw/kraken/maximus-capita-theologica/pages/p-NNNN.png` (PIL, save under /private/tmp/) and READ it before a verdict or `?`.
Reserve M for a wrong letter the plate clearly prints whole; a print convention the reading only normalises is P.
**Already settled by the coordinator at the plate (give R/M accordingly, don't re-argue):** p0574.02 «οὖν ἁμαρτήσεται» = Migne prints οὖν (M, sense οὐχ, Latin *nihil aberraverit*); p0589.34 a whole line Kraken dropped («φημι, καὶ τὸ πνεῦμα, καὶ τὸ πῦρ, καὶ τὸ πνεῦμα»).
**Rows that bear on the sense — look hardest:** every row on a negative (οὐ/μή/οὐκ), I.19 «ψόνον» = μόνον; I.21 «φαινομένῳ» → -ων; I.48 μή (Latin lacks *non*); II.67 ποιότητα vs πιότητα (Latin *pinguedinem*); II.64 λογισθὲν (λογωθέν?); II.22 γεννητῶν; II.33 αὐτῇ/αὐτῷ; II.45 προερχόμενον/προσερχόμενον; I.100 ἁρμῶν; II.99 «ἀυδῇ»; scholion 4 «Ἰρυδαϊός»; p0593.09 νέῳ (νέωμα); the brackets.
