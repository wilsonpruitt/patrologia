# Image-check reader brief — Maximus *Ambigua* (kt method, pass 1). Coordinator: Opus, 2026-12-07. Adapted from the *Ad Thalassium* brief.

⛔ **STOP RULE — READ FIRST.** Every verdict must come from an image you have actually SEEN in this conversation. If a Read of a sheet or a crop returns no image,
an error, or "[media removed]"/"request limit", do NOT write verdicts for that sheet: stop at once and say in your final message which sheet failed and why.
A verdict written from the label text, the OCR, the Latin or the sense alone is a fabrication, and it has happened before on this project.

You decide, from crops of Migne's plate (PG 91, 600 dpi), what the plate prints at each spot a translator flagged. Sheets:
`/Users/wilsonpruitt/patrologia/raw/kraken/maximus-ambigua/sheets/sheet-NNN.png` (24 slots each, 3 columns; 84 sheets, 2,008 rows). Each slot's red label =
`slot. tag [kind] printed → reading`: *printed* is what the OCR gave, *reading* what the translator thinks the plate must say. The red underline marks where the tool
thinks the word is; the red bar at the left marks the line. Slot details: `sheets/ROWS.tsv` (columns: sheet slot chunk tag printed reading kind located);
`located` = word / line / MISSING. The tag `p0742.33` = pdf page 742, line 33 of the Greek column.

**Verdict per slot, one letter:**
- **R** the plate shows the translator's *reading* (letters, accent, breathing, punctuation as the reading has them).
- **P** the plate shows what the OCR *printed* (the translator was wrong; the row is withdrawn).
- **M** the plate prints a faulty form (Migne's own misprint): the plate agrees with *printed* (or shows a third wrong form) AND the *reading* is what the sense needs.
  Add `plate=<form>` if the plate shows a third form.
- **?** you cannot see it: the crop is on the wrong word, on the Latin column, cut off, or the mark is too blotted. Don't guess. Comment why
  (`crop_on_Latin`, `wrong_word`, `blotted`, `clipped_scan`, `worn_sort`, `breathing_1bit`).
If the plate shows a form different from BOTH printed and reading but the reading's sense is right, use **R** with `plate=<form>`. Comments: no spaces (use `_`).

**Comment format:** ⚠ **join the words of a multi-word plate form with `_`** (`plate=φησὶ,_πρὸς`): kt-verdict splits its argument on spaces and turns `_` back into a space, so a space cuts the form to its first word (reader D lost nine forms this way). A `plate=<form>` is the LAST thing in its comment (a script reads every Greek token after `plate=` as the plate's text and stops at the first
Latin letter); any other words go BEFORE it: `blotted_but_plate=ὅλως·`.

**Record each sheet as soon as you have read it**, one Bash call per sheet:

    cd /Users/wilsonpruitt/patrologia && python3 scripts/kt-verdict.py maximus-ambigua <N> "1R 2R 3?:crop_on_Latin 4M:plate=τόπον …" --out=translate/maximus-ambigua/IMAGE-CHECK-<YOURLETTER>.tsv

The script refuses a sheet with a slot missing; every slot needs a verdict. Read the sheet image with the Read tool, and the slot list with
`awk -F'\t' '$1=="NNN"' raw/kraken/maximus-ambigua/sheets/ROWS.tsv` when a label is cut off.
No other files to edit, no web, no agents. Final message, short: sheets done, counts R/P/M/?, every M with its tag, every row that changes the SENSE
(a negative, a name, a numeral, a dropped or restored word, a heading) with its tag and verdict, every lost line you read in full, and the sigla of every bracket you met.

## The plates
- Page images: `raw/kraken/maximus-ambigua/pages/p-NNNN.png` (600 dpi; pdf pp. 560–775 of `raw/pg091/091.pdf`). **The Greek is the LEFT column on ODD pdf pages and the RIGHT on EVEN** (check the page in hand: the Greek is the column in Greek type). The facing Latin is Eriugena's version (never a verdict from it).
- **Column numbers:** colLeft = 2(p − d) − 97, d = 0 (p ≤ 567), 6 (574–613), 8 (616–701), 12 (706–729), 14 (732–771). Check the corners of the page in hand.
- **Duplicate leaves = a SECOND COPY of four stretches (alternate plates; read them where the first is blotted):** pdf 570–573 = 564–567; 614–615 = 612–613; 702–705 = 698–701; 730–731 = 728–729. Images under the same `pages/` folder. A verdict read on the duplicate gets the comment prefix `DUP_`. Check the corners first.
- **TWO OTHER COPIES of PG 91 (added 2026-12-07; different physical copies):**
  - **BIM** `raw/pg-alt/091--bim-1860.pdf` (769 pp., good grey scan): **pdf page = (colLeft + 1) / 2**, i.e. col 1031 = p516, col 1101 = p551, col 1237 = p619 (corners read by the coordinator).
  - **HARV** `raw/pg-alt/091--harvard-hopf.pdf` (805 pp., Google scan of a Harvard copy): **pdf page = (colLeft + 27) / 2** (corrected; reader C checked p575 = 1123/1124), i.e. col 1033 = p530, col 1173 = p600. ⚠ **HARV has ~10 extra leaves somewhere between col 1285 (p656, holds) and col 1321 (p684): from about col 1300 on, page = (colLeft+27)/2 + 10** (reader K checked 1321 = p684, 1337 = p692). Always check the corners.
  Render ONE page: `pdftoppm -r 400 -f N -l N -png <pdf> /private/tmp/claude-501/s/917484470022/scratchpad/ic-<YOURLETTER>/alt` then crop with PIL and READ it. **Check the printed column numbers in the corners before using a reading** (if off by a leaf, step ±1 and say so in your final message). A verdict read there gets the prefix `BIM_` or `HARV_` (e.g. `BIM_plate=σώσῃ`). Use them for EVERY row our plate cannot settle (blotted, clipped, worn sort, breathing_1bit) before you write `?`. Where the copies disagree and both are clean, it is a press variant: say so (`BIM_variant_…`), no M.
  Where all copies fail, the verdict is `?` with the reason — never a reading from the witness or the Latin.
- The whole-line crops often land 1–3 lines off: cut your own crop from the page (PIL, save under `/private/tmp/claude-501/s/917484470022/scratchpad/ic-<YOURLETTER>/`) and READ it before a verdict or a `?`. One crop at a time.

## Known scan damage (from the setup screen and the translators)
- **Dark outer-edge strip / clipped line ends:** p672 (≈50 line ends supplied from the Latin/sense as `doubt` rows), p673 (line starts ll. 6–7, 16–17, 24–25, 40–41), p574, p598, p670, p717, p721. Read every line end the translator filled: R where the plate shows it, `?:clipped_scan` where the plate is gone.
- **Heavy inking:** p742 (ll. 11–12, 17, 33, 51, 59 doubtful; the translator judged ll. 19, 25, 29, 42, 47 «noise only, no lost text»: CHECK that too), p743. Ink spots / faint heads p676; smudge p700, p701 (second copy p704, p705!); faint top lines p603, p605, p606; head clipped p598.
- **Lost lines** (rows of kind MISSING, or `doubt` saying a line is gone): read the whole passage and give it in full as `plate=…`:
  **p0599 foot (y5151): the translator supplied «Οὐκ οἶμαι τῆς ἀνθρωπίνης αὐτὸν γενέσεως ἐνταῦ-» from the Latin-column OCR — is this line printed in the Greek column, and with Οὐκ? READ THIS FIRST in its sheet.** Also p0618.52, p0640.07, p0658.55–56, p0665.40, p0679.32, p0683.31, p0721.44/45, p765.49 (Amb 70 lemma cut off?), p0590.25 (Latin clause not in our Greek), p0577.07, p0583.30.
- A merely WORN or broken letter is `?:worn_sort`, never M. Rough and smooth breathings can look alike: a breathing-only row is `?:breathing_1bit` unless unmistakable. Reserve M for a wrong letter the plate clearly prints whole; a print convention the reading only normalises is P.
- Gale's page markers «(104 b)» and the band letters A–D are printed in the margin/text: a row on one is R if the reading drops it (they are not carried).

## Migne's apparatus in this text
- Square brackets: few in this work (p0589.20 «τὸ Θεῶν [θεῖον]», p0626.50 «[οὐσίας]», p0610.32 «[αἰσθήσει»). Read the whole bracket and give it as `plate=`. A lone «[» or «]» at a line edge: if the plate has NO bracket and the reading leaves it out = **R** (comment `no_bracket`); if the plate prints a bracket = P (or R with `plate=` if the reading kept it).
- **Headings (kind `heading`):** read each Ambiguum heading line («Ἐκ τοῦ αὐτοῦ λόγου, εἰς τό· …») and sub-heading in full. ⭐ **p0689.29 «Ἔστω δὲ καὶ ἐνεργείας …»: does the plate print a heading line («Ἐκ τοῦ …» / «Τοῦ αὐτοῦ …») above this lemma, or a break that makes it its own Ambiguum? Describe exactly what stands at p689 lines 25–31 (comment, then `plate=` for any heading line).** This settles the numbering of Amb 26–71. Also p0616.34 «Θεωρία Τύρου» (over a section on Hazor: is it printed so?), p0577.35 (Amb 5 heading garbled), the title p564 («ΤΩΝ ΑΓΙΩΝ» lost?), p0735.06, the Amb 11 heading's numeral «μβʹ».

## Rows that bear on the sense — look hardest
- Negatives: **p0599 foot «Οὐκ οἶμαι»**; **p0737.56 «Οὔτε» (read as Οὕτω)**; p0691.58 «οὗ» → οὐ; p0740.12 «οὗ χρήζων» → οὐ; p0693.26 «μὴ ̓μοιρούσης»; p0742.27 «οὐκεῦν» → οὐκ ἐῶν; p0633.51 «σὺκ» → οὐκ; p0652.44 ἄδηλον (sense wants δῆλον?); p0648.34 «ὅτι μή»; every row on οὐ / μή / οὐκ / οὐδέ / ἀ-privative.
- Candidate misprints: p0576.04 διὸ / δι᾿ ὃ; p0584.08 τρόπον / τροπήν; p0604.04 μέλος / μέρος; p0608.05 διηρμένην; p0623.02 and .46 νοῦ / νῦν; p0632.38 «ἤπερ τούτοις»; p0639.48 Εἴδει / Ἔδει; p0654.38 φυσικόν ×2 (σφυγμικόν?); p0672.33 τέρας / πέρας; p0688.44 ἀποκειμένου / ὑποκειμένου; p0693.18 βάδιζε; p0708.10 ἐπιτροπὴν ἢ ἀποτροπήν; p0710.29; p0732.10 «ἀλλ᾿ καθ᾿»; p0758.08 [εὖ]; p0762.36 ἐξουσίας / ἐξ οὐσίας; p0763.11 μετά.
- Capital or lower-case Λόγος / λόγος where the translator logged it: read the first letter.
