# Image-check reader brief — Maximus *Vita* (PG 90.67–110, kt method, pass 1). Coordinator: Opus, 2026-12-07

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 90, 600 dpi; in this stretch the Greek column is the LEFT on even pdf pages, the RIGHT on odd (pages 37–58)), what the plate prints at each spot a
translator flagged. Sheets: `/Users/wilsonpruitt/patrologia/raw/kraken/maximus-vita/sheets/sheet-NNN.png` (24 slots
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

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-vita <N> "1R 2R 3?:crop_on_Latin 4M:plate=τόπον …" --out=translate/maximus-vita/IMAGE-CHECK-<YOURLETTER>.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and
the slot list with `awk -F'\t' '$1=="NNN"' raw/kraken/maximus-vita/sheets/ROWS.tsv` when a label is cut off.
No other files, no web, no agents, no edits to anything else. Final message, short: sheets done, counts R/P/M/?, and any
reading that changes the sense of a sentence (an M on a negative, a name, a numeral) with its tag.


**Section numerals (Αʹ, Βʹ … in the Relatio and Disputatio; ΙΖʹ–ΚΔʹ on the Hippolytus fragments) were numbered by sequence: a `heading` row is settled by reading the numeral.** Speaker labels ΜΑΞ. / ΘΕΟΔ. are often misread: read them.
**On this 1-bit scan rough and smooth breathings look alike:** breathing-only rows are `?:breathing_1bit` unless unmistakable. **A merely WORN letter is `?:worn_sort`, never M.**
Whole-line crops often land 1–3 lines off: cut your own crop from the 600 dpi page `raw/kraken/maximus-vita/pages/p-NNNN.png` (PIL, save under /private/tmp/) and READ it before a verdict or `?`.
Reserve M for a wrong letter the plate clearly prints whole; a print convention the reading only normalises is P.
**Rows that bear on the sense — look hardest:** every row on a negative (οὐ/μή/οὐκ); **p0093.20 «μὴν» read μὴ (rests on the Latin *inexpers motionis*)**; p0086.51 καὶ μὴ ὁμολογοῦντας (Latin *non eos qui confitentur*); p0078.56 οὐ (chunk seam); the ode-3 heirmos «Οὐκ ἔστιν ἅγιος ὁ Κύριος;»; p0076.05 δέξασθέ με?; p0086.45 «δόοὰς»; p0096.38 «Μένομα»; p0083.06 προσίεται; p0113.37 δεδογμένος/δεδεγμένος; p0060.39 «βυτία ποιῶν καὶ λαιβία» (give the plate's letters whole); p0069.45 «Μxvι,»; names (Βυζύης/Βιζύης p0072.15; «Θείῳ»).
**Supplied lines (not rows; the coordinator reads these at the plate — do not):** p0070 two lines; after p0081.43; p0113.35.

## *Vita* specifics (coordinator, 2026-12-07)
Pages 37–58 (col = 2×pdf − 7; Greek RIGHT on odd pages, LEFT on even). 289 rows, 13 sheets. **A witness exists** (myriobiblos): the translator's row often gives its reading; it is
a pointer, never the plate.
**⭐ p37 (Greek clipped at the right edge) and p39 (smeared) cannot be read on our copy.** For every row on p37/p39 (and any `?:blotted` anywhere), read the SECOND COPY:
`raw/pg-alt/wilson-dl/090--content.pdf`, **page = ours + 2** (so p37 → pdf p39, p39 → p41). Render one page with `pdftoppm -r 400 -f N -l N -png <pdf> /private/tmp/claude-501/s/958591025633/scratchpad/alt`,
**read its corner column numbers before any verdict** (they must be 67/68 for ours p37), then crop. Comment `alt2` on a verdict taken from it. ⚠ `raw/pg-alt/090--PatrologiaGraeca.pdf`
is OUR OWN copy again: never a witness.
Negative and sense rows to read with care: p0042.42 «μάθ᾿» (μήθ᾿?); p0052.15 ἐν / ἐφ᾿ ἡμῖν; p0052.33, p0052.37 (is μίαν printed?); p0051.38 (does the Greek name Mesembria?);
p0051.14 ἔχων / ἔχον; p0057.33 ἐγκαθειρμένῳ; p0044.14 διέστρεψε; p0046.31 Ὅσπερ.
Brackets (printed text, read whole: `plate=[…]`): p0042.09–10 «[ᾜδει γὰρ … Ὡς δ᾿ Ἡράκλειος]» (where does it close?); p0044.30 «[ὑποθάλποντα καὶ αὐτόν]»; p0046.35 ἀποβαλ[λ]όμενοι;
p0050.24 πίλοις [πτίλοις]; p0054.24 προβαλ[λ]όμενοι. Line-end «]» on pp. 42, 44, 46, 50, 54 = the column rule (stray), not Migne's.
**Damage:** p37 right clip, p39 smear, black bar at the left margin pp. 40, 42, 50.
