# Image-check reader brief — Maximus *Quaestiones ad Thalassium* + scholia (kt method, pass 1). Coordinator: Opus, 2026-12-06

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 90, 600 dpi), what the plate prints at each spot a translator flagged. Sheets:
`/Users/wilsonpruitt/patrologia/raw/kraken/maximus-ad-thalassium/sheets/sheet-NNN.png` (24 slots each, 3 columns; 123 sheets, 2,936 rows). Each slot's red label =
`slot. tag [kind] printed → reading`: *printed* is what the OCR gave, *reading* what the translator thinks the plate must say. The red underline marks where the tool
thinks the word is; the red bar at the left marks the line. Slot details: `sheets/ROWS.tsv` (columns: sheet slot chunk tag printed reading kind located);
`located` = word / line / MISSING. The tag `p0251.54` = page 251, line 54 of the Greek column.

**Verdict per slot, one letter:**
- **R** the plate shows the translator's *reading* (letters, accent, breathing, punctuation as the reading has them).
- **P** the plate shows what the OCR *printed* (the translator was wrong; the row is withdrawn).
- **M** the plate prints a faulty form (Migne's own misprint): the plate agrees with *printed* (or shows a third wrong form) AND the *reading* is what the sense needs.
  Add `plate=<form>` if the plate shows a third form.
- **?** you cannot see it: the crop is on the wrong word, on the Latin column, cut off, or the mark is too blotted. Don't guess. Comment why
  (`crop_on_Latin`, `wrong_word`, `blotted`, `clipped_scan`, `worn_sort`, `breathing_1bit`).
If the plate shows a form different from BOTH printed and reading but the reading's sense is right, use **R** with `plate=<form>`. Comments: no spaces (use `_`).

**Comment format:** a `plate=<form>` is the LAST thing in its comment (a script reads every Greek token after `plate=` as the plate's text and stops at the first
Latin letter); any other words go BEFORE it: `blotted_but_plate=ὅλως·`.

**Record each sheet as soon as you have read it**, one Bash call per sheet:

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-ad-thalassium <N> "1R 2R 3?:crop_on_Latin 4M:plate=τόπον …" --out=translate/maximus-ad-thalassium/IMAGE-CHECK-<YOURLETTER>.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and the slot list with
`awk -F'\t' '$1=="NNN"' raw/kraken/maximus-ad-thalassium/sheets/ROWS.tsv` when a label is cut off.
No other files to edit, no web, no agents. Final message, short: sheets done, counts R/P/M/?, every M with its tag, every row that changes the SENSE
(a negative, a name, a numeral, a dropped or restored word) with its tag and verdict, and the sigla of every bracket you met.

## The plates
- Page images: `raw/kraken/maximus-ad-thalassium/pages/p-NNNN.png` (600 dpi; pp. 125–396; col = 2×page − 7 for the left column). The Greek is the LEFT column
  on even pages and the RIGHT on odd pages (check the page in hand: the Greek is the column in Greek type).
- **Spliced pages:** some leaves of our scan were missing or misordered; `translate/maximus-ad-thalassium/SPLICE.tsv` lists the 20 pages whose image comes from
  another copy (Merton `raw/pg-alt/090--merton-bellarmine-1.pdf`). The page image under `pages/` is already the right plate. **Pencil marks on Merton pages are a
  reader's, not Migne's: never a verdict from pencil.**
- **Third witness for clipped or damaged spots: the Google Books copy `raw/pg-alt/wilson-dl/090--content.pdf`, PDF page = (column + 11) / 2** (verified on the corners
  during setup). Render one page: `pdftoppm -r 400 -f N -l N -png <pdf> /private/tmp/claude-501/s/917484470022/scratchpad/gb-<YOURLETTER>` then crop with PIL and READ it.
  Check the printed column numbers in the corners before using a reading. A verdict read on GB gets the comment prefix `GB_` (e.g. `GB_plate=σώσῃ`).
- The whole-line crops often land 1–3 lines off: cut your own crop from the page (PIL, save under `/private/tmp/claude-501/s/917484470022/scratchpad/`) and READ it
  before a verdict or a `?`. One crop at a time.

## Known scan damage (read on GB, not `?`, when our plate fails)
- **Clipped right edge:** p151 (col 296 → GB p153), p235 (col 464 → GB p237), p255 (col 504 → GB p257): the translators filled the line ends from the online
  transcription as `doubt` rows. Read the line end on GB. Possibly also p290 (seven lone «]»): check.
- **Damaged line starts** (first letters garbled or lost): p256, p262, p294, p298, p300, p302, p310, p314, p316 (on Merton), p342 ll. 50–58, p344 ll. 37–58
  (p344.58 «ὼ» = σώσῃ?), p346 ll. 47–52, p352 ll. 35–51, p356 ll. 40–50, p366 ll. 37–55 (l. 49 ἥν supplied), p372 ll. 4–8, p380 ll. 19–34, p384 ll. 47–55,
  p388 ll. 39–56 (l. 43 «τὴ» = μή). Our plate first; GB if ours is unreadable.
- **Lost lines** (rows of kind MISSING or `doubt` saying a line is gone): p326 foot (Q62's question breaks at «πετό-»), p0331.33, p0183.01, p0138/p0139 (Q1/Q2
  openings), p141 foot («Μαρίζονται τοίνυν οἱ δαίμονες»), the 033/034 seam (a clipped line end; witness «ἐρεῖ φιλοτιμούμενος»). Read the whole passage and give
  it in full as `plate=…` (on GB if needed).
- A merely WORN or broken letter is `?:worn_sort`, never M. On this 1-bit scan rough and smooth breathings look alike: a breathing-only row is `?:breathing_1bit`
  unless unmistakable. Reserve M for a wrong letter the plate clearly prints whole; a print convention the reading only normalises is P.

## Migne's apparatus in this text
- Square brackets are printed text with Latin sigla («[Fr. …]», «[al. …]», «[ἄλλ. …]», supplements «[… δηλονότι]», deletions): settle a bracket row by reading the
  whole bracket on the plate and give it all as `plate=`, siglum included (e.g. `plate=[Fr._ἀναβιβάζει]`). A lone «]» at a line end: if the plate has NO bracket and the
  reading leaves it out = **R** (comment `no_bracket`); if the plate prints a bracket = P (or R with `plate=` if the reading kept it).
- **Question and scholion numerals** (kind `heading`): read the numeral on the plate. Q23 and Q48 heads, «ερΟτησιΣ Δʹ» (Q64), «eρτσις sε»» (Q65), and scholion
  numerals κʹ twice / κθαʹ / ϛʹ etc. — if the plate prints a WRONG numeral it is M (`plate=<numeral>`); if the plate prints the sequence number, R.
- **Settled by the coordinator, don't re-argue:** p364 «Τὸ λεῖπον ὧδε χεὶρ χαράττει Μαξίμου …» is in Migne's Latin foot note (apparatus); the two colophons
  («ἐπληρώθη ὁ τέταρτος τόμος …») are printed text.

## Rows that bear on the sense — look hardest
- Negatives: **p0251.54 «Μὴ μόνος γάρ»** (is μή printed?), p388.43 «τὴ φέρων» (μή?), every row on οὐ / μή / οὐκ / οὐδέ.
- Candidate misprints: p0302.44 ὀδύνη/ἡδονή; Q59 πόσον/ποῖον; γεγεννημένος (×3); p0159.28 γέννησιν; p0172.28–29 «ᾧ τινι μὲν ἐξάγεται»; p342.48 θέσει
  (Latin suggests θελήσει); p350.04 μετεγκλώσας; p360.10 περισπαρῇ; p364.07 τύπος; p378.56 ἀφανίσας; p378.02 προκαθήμενος; p381.44 ἐνθέοντες; p382.19 τέλος/τάς;
  p383.39 κίνησιν [κένωσιν] (give the whole bracket); p367.12 [πλάτει]; p374.47 (is the whole line bracketed?); p375.26 χορηγός; p375.52 γῆς/τῆς; p370.29 ἔκφασιν;
  p0377.53 «shame of their body» (σώματος?) vs «of the mouth» (στόματος?).
- Capital or lower-case Λόγος / λόγος: p344.26, p346.29, p348.05, p356.08, p357.45, p0328.45 — read the first letter.
