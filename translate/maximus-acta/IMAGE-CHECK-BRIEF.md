# Image-check reader brief — Maximus *Acta* (PG 90.109–222, kt method, pass 1). Coordinator: Opus, 2026-12-07

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 90, 600 dpi; in this stretch the Greek column is the LEFT on even pdf pages, the RIGHT on odd (pages 58–114)), what the plate prints at each spot a
translator flagged. Sheets: `/Users/wilsonpruitt/patrologia/raw/kraken/maximus-acta/sheets/sheet-NNN.png` (24 slots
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

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-acta <N> "1R 2R 3?:crop_on_Latin 4M:plate=τόπον …" --out=translate/maximus-acta/IMAGE-CHECK-<YOURLETTER>.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and
the slot list with `awk -F'\t' '$1=="NNN"' raw/kraken/maximus-acta/sheets/ROWS.tsv` when a label is cut off.
No other files, no web, no agents, no edits to anything else. Final message, short: sheets done, counts R/P/M/?, and any
reading that changes the sense of a sentence (an M on a negative, a name, a numeral) with its tag.


*Acta* specifics: pages 58–114 (col = 2×pdf − 7). Pieces: Relatio motionis (p58–70), Ep. ad Anastasium (p69–70), Disputatio Bizyae (p71–89), Hippolytus fragments (p93–97), Adv. Constantinopolitanos + two liturgical offices (p104–114). The other pages are Latin only and have no rows here.
**⚠ NO WITNESS for this Greek** (no transcription exists): every row stands on this scan and the facing Latin. Look harder than usual; `?` stays honest.
Migne's square brackets are printed text: settle a bracket row by reading the whole bracket (`plate=[…]`). Brackets to read whole: p0060.36 «[, τὸν ἐπίκλην Χιλὰ» (closed?); p0072.19 «ὥρισεν [προώρισεν]»; p0078.09–12 a whole exchange in [ ] (where does the bracket open and close?); p0082.21 «ἀπέφηνε [ἐπέφηνε]»; p0089.10–12 «[Μάξιμον … Ἀναστασίου]»; and in the offices ἀνίας [λύπης], αὐτοῖς [αὐτῶν], σκιρήντριον [σκιριτήριον], εἰσέδυς [εἰσδὺς], **Μακαρίου [Ἀναστασίου]**. **List every bracket you meet in your final message.**
**Section numerals (Αʹ, Βʹ … in the Relatio and Disputatio; ΙΖʹ–ΚΔʹ on the Hippolytus fragments) were numbered by sequence: a `heading` row is settled by reading the numeral.** Speaker labels ΜΑΞ. / ΘΕΟΔ. are often misread: read them.
**Damage:** dark left-margin stripe pp. 82–87; p83 right foot; p85 one garbled line; p58 title area; p93 Hippolytus heading; p114 lines 15–16 (Latin «EXAPOSTILARIUM» leaked into the Greek). Letters under ink: `?:blotted_scan`. Say if you find another damaged page.
**On this 1-bit scan rough and smooth breathings look alike:** breathing-only rows are `?:breathing_1bit` unless unmistakable. **A merely WORN letter is `?:worn_sort`, never M.**
Whole-line crops often land 1–3 lines off: cut your own crop from the 600 dpi page `raw/kraken/maximus-acta/pages/p-NNNN.png` (PIL, save under /private/tmp/) and READ it before a verdict or `?`.
Reserve M for a wrong letter the plate clearly prints whole; a print convention the reading only normalises is P.
**Rows that bear on the sense — look hardest:** every row on a negative (οὐ/μή/οὐκ); **p0093.20 «μὴν» read μὴ (rests on the Latin *inexpers motionis*)**; p0086.51 καὶ μὴ ὁμολογοῦντας (Latin *non eos qui confitentur*); p0078.56 οὐ (chunk seam); the ode-3 heirmos «Οὐκ ἔστιν ἅγιος ὁ Κύριος;»; p0076.05 δέξασθέ με?; p0086.45 «δόοὰς»; p0096.38 «Μένομα»; p0083.06 προσίεται; p0113.37 δεδογμένος/δεδεγμένος; p0060.39 «βυτία ποιῶν καὶ λαιβία» (give the plate's letters whole); p0069.45 «Μxvι,»; names (Βυζύης/Βιζύης p0072.15; «Θείῳ»).
**Supplied lines (not rows; the coordinator reads these at the plate — do not):** p0070 two lines; after p0081.43; p0113.35.
