# RUN — Maximus the Confessor, *Computus ecclesiasticus* (CPG 7706; PG 19.1217–1280), queue R2 (print vol. II)

Opened 2026-12-06 (Opus, scoping + setup) under Wilson's go ("opus go for maximus"). Deploy / push / `englishState` each still wait for his OK.
**Status: SCOPED, SETUP STOPPED AT THE BLOCK.** The base text is complete (one scan covers every column), but the work is the
exposition of a drawn calendar (title: «τὸ διαγραφὲν κανόνιον ἑρμηνεύουσα»; Part III: «Ἐξήγησις τοῦ ὑποκειμένου τροχοῦ»), and
**the PG builder cannot carry its tables and wheels** (§3). Per the scoping order, no kt-rules / scaffolds / chunks / briefs were
written. The decisions owed are listed at the end (§8).

## 1. Range, scans, page map
- **Two Google scans of PG 19 on disk; only one is complete.**
  - `raw/pg-pdf/019.pdf` (archive.org `patrologicursus04migngoog`, grayscale, 750 pp.; whole-volume Kraken `raw/kraken/pg-019/`).
    Corners read at the plate on every page 630–672: col = 2×page − 55 for pp. 630–654 (p636 = 1217/1218), then jumps.
    **It lacks four pages: cols 1255–1256, 1275–1276, 1279–1280 (all inside the Computus) and 1287–1288 (Isaac).** Each gap
    shows as two «S. MAXIMI …» running heads in a row; not duplicate leaves, missing ones. (The coordinator's low-res reads
    p660 = 1267, p664 = 1277?, p667 = 1285? were right; p660 is 1267 because of the missing 1255–1256.)
  - `raw/pg-alt/019--patrologia-volumes.pdf` (archive.org `patrologia-volumes/019.pdf`, 54 MB, Google, **1-bit**, 749 pp.;
    downloaded 2026-12-06; its djvu xml `raw/pg-djvu-xml/019-alt_djvu.xml`, 749 objects, object k = pdf page k checked on
    pp. 616, 635, 645, 647). Corners read on **every** page 614–650: **col = 2×page − 15 throughout, no gaps, no duplicates.**
    It has all three missing Computus pages (p635 = 1255/1256, p645 = 1275/1276, p647 = 1279/1280).
  - Same printing (line breaks identical where compared, e.g. col 1257).
- **Base = the alt scan, pdf pp. 616–647 = cols 1217–1280.** Reason: the kt pipeline is one pdf per work (kt-scaffold's one
  column map + one djvu, kt-sheet/kt-crop read `raw/kraken/<work>/pages/`); a mixed-scan base would need new machinery. The
  grayscale scan is then the **second witness** for 29 of 32 pages (§5), which also answers the house rule that a 1-bit copy
  may never be the sole witness for a letter, digit or point.
- **Start:** p616 (col 1217A), below the index of authors that closes Gaza's *De mensibus* («Πλίνιος Ῥωμαῖος … Καῖσαρ ὁ
  θεός», not ours). Title «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ ΜΑΡΤΥΡΟΣ / ΕΞΗΓΗΣΙΣ ΚΕΦΑΛΑΙΩΔΗΣ ΠΕΡΙ ΤΟΥ ΚΑΤΑ
  ΧΡΙΣΤΟΝ ΤΟΝ ΘΕΟΝ ΗΜΩΝ ΣΩΤΗΡΙΟΝ ΠΑΣΧΑ, / Τὸ διαγραφὲν κανόνιον ἑρμηνεύουσα.», then «Τῷ πανευφήμῳ Πατρικίῳ κυρίῳ Πέτρῳ Μάξιμος
  ταπεινὸς μοναχός», Latin «Dionysio Petavio interprete».
- **End:** p647 (col 1280, ≈band C): the last dated entry «Ἐν ἔτει κϛʹ βασιλείας Ἰουστινιανοῦ ἡ εʹ γέγονε σύνοδος …», then a rule
  and «ΙΣΑΑΚ ΜΟΝΑΧΟΥ ΤΟΥ ΑΡΓΥΡΟΥ … ΑΝΔΡΟΝΙΚΩ» (Isaac Argyrus's Computus, Petavius's Latin) on the same page. The lower half of
  p647 is not ours.
- **Divisions printed:** Part I (from 1217; numbered chapters Α′, Β′ … in both columns), «S. MAXIMI COMPUTI PARS SECUNDA»
  (p633, col 1251/1252), «COMPUTI SANCTI MAXIMI PARS TERTIA» (p639, col 1263/1264), then the chronological matter (§4).
- **Greek side:** colLeft mod 4 (1 → left, 3 → right), as PG 90/91; checked at the plate on pp. 616, 617, 627, 633, 634, 635,
  639, 643–647. ⚠ Kraken's region classifier disagrees on pp. 627, 633, 639, 643 (a Greek box on the wrong side) and finds
  NO Greek column on p644 (the list): check those pages' text for Latin leakage / loss at kt-lost time.
- **Map:** `data/pg-column-maps/pg019.json` (alt scan; `otherScan` carries the grayscale scan's segments and its missing
  columns). Main pdf = alt + 20 for alt 616–634, + 19 for alt 636–644, + 18 for alt 646.

## 2. Tables and figures — inventory (every page 616–647 seen whole)
| id | page (alt) | cols | what | size |
|---|---|---|---|---|
| F1 | 617 | 1219/1220, full width | **Wheel 1**, the *laterculum*: outer ring of Greek letter-numerals in cells, inner ring, 8 spokes with numerals, centre circle | ≈70 numerals |
| T1 | 617 | 1219/1220, full width, below F1 | **The κανόνιον**: two mirrored halves (Α–ϛ | Ζ–Α), heads Ἡμέραι ἐμβόλ., Σελήνης ἔτη, Ἐπακταί, Μῆνες Ῥωμαίων, Ποσταῖαι, Προσθεταί; 19 rows (the lunar cycle), «Ἐμβόλ.» markers | ≈12 × 19 cells |
| F2 | 634 | 1253/1254, lower ¾ | **Wheel 2**, four concentric rings (solar years + epacts + bissexts, «Ἡλίου ἔτη, καὶ ἐπακταί, καὶ βίσεξτα καὶ περιττεύοντα»): the 28 × 19 = 532-year great cycle | ≈300 numerals |
| T2 | 635 | 1255/1256, upper ½ | **Table**, mirrored halves (Α Ἐμβόλιμοι, Γ Σελήνης ἔτη, Δ Ἐπακταί, Ε Περιτταί | Ε Προσθεταί, Δ Ποσταῖαι, Γ Μῆνες Ῥωμαίων, Β Ἐπακταί, Α Σελήνης ἔτη), 19 rows | ≈10 × 19 cells |
| F3 | 639 | 1263/1264, lower ½ | **Wheel 3**, the weekday wheel of Part III: outer ring of numerals with «ΒΙΣ.» marks, inner grid of 7 month-pairs (ΑΠΡΙΛ./ΙΟΥΝ., ΜΑΙΟΥ/ΙΑΝ., … ΝΟΕΜ.) × weekday letters | ≈100 cells |
| L1 | 643–646 | 1271D–1277B | **Χρόνων ἀρίθμησις καὶ ὁμάς** (Latin *Temporum putatio et summa*): rulers from Adam (patriarchs, judges, kings, Persians, Ptolemies, Romans, Byzantines) with reign years and years from Adam; a 3-field list set inside each column, Greek and Latin each self-contained | ≈230 rows |
| L2 | 646 | 1277B–C | **Περὶ τῶν ἓξ χιλιετηρίδων** (6 rows) and **Περὶ τῶν ιαʹ περιόδων τῶν ἀπὸ φλβʹ ἐτῶν** (11 rows) | 17 rows |
- Prose with no figure: 616, 618–633, 636–638, 640–642, 647 (the dated events «Δήλωσις τῶν ὑποκειμένων κεφαλαίων» 1277C–1280C are
  prose paragraphs, each «Ἐν ἔτει … Ἦν δὲ τῶν ἀπὸ Ἀδὰμ ,εφλʹ»: numerals inline).
- **Kraken cannot read the tables or wheels** (measured on the grayscale scan: p637's table comes out as «Ἀπριλ.ϛΕ / Σεπτ. /
  Φεβρ. / κ / ι …»; p663's list as «Ραγα α δὸδὸὸ λὺγ …»). Every cell of T1, T2, F1–F3, L1, L2 has to be transcribed at the plate,
  numeral by numeral, from BOTH scans where both have it (F2/T2's page and part of L1 exist only in the 1-bit scan).
- **Migne's foot notes** on these pages are Petavius's «f.» / «γρ.» readings (e.g. p617 «f. ἐσομένην», p646 «γρ. ,γωκβʹ»):
  the apparatus layer, as in every kt run.

## 3. Can the PG builder carry them? NO — what is missing
The PL figure machinery (`data/plate-figures/`, `scripts/trace-figure.py`, `inject-plate-figures.mjs`, spec
`data/briefs/BOETHIUS-A8-BRIEF.md`) is PL-only end to end:
1. **Injection:** `inject-plate-figures.mjs` writes `[fig: fNN | caption]` into PL `src/latin/<idno>` chunks, anchored on words of
   our TEI Latin. The PG chain (`kt-to-site.py` → `src/greek`, `src/pg-latin`, `src/english`) has no figure step at all.
2. **Rendering:** `build-work-page-pg.mjs` has no `FIG_LINE` / `figureHtml` / `fig/` copy / `.plate-fig` CSS
   (all live in `build-work-page.mjs` ll. 302–340, 564–569, 962–969). A `[fig:]` line would reach the reader as raw brackets.
3. **Verification:** `verify-english-pg.mjs` has no figure-id parity / caption check (`verify-english.mjs` §9c).
4. **Gate:** `preflight.mjs` 6b reads only `data/plate-figures/<numeric idno>.tsv` against `src/latin/`; a PG work key
   (`maximus-computus`) is never checked.
5. **Downstream unknowns:** how `mark-sentences` / `align-sentences` (`WIDE_PARA=1`) and `index-work-pg.mjs` treat a figure block
   in the Greek and English; `scan-raw-markers.mjs` would at least catch a raw `[fig:`.
6. `trace-figure.py` itself is usable (`--scan raw/pg-alt/019--patrologia-volumes.pdf`; bbox in 400-dpi pixels), and a `table`
   figure needs its hand-transcribed `fNN.html` beside the trace.
**Recommendation:** port the figure path to PG (items 1–4, plus a test of 5) as a builder task BEFORE the translators launch,
not after: the Greek refers to the figures throughout (Part III is literally the explanation of the wheel below it), so the
translators need the fig ids fixed in their scaffolds, and the T1/T2 transcriptions are data the prose computes from. T1, T2,
F1–F3 ship as traced figures (+ `fNN.html` for T1, T2; captions carry every numeral). **L1 and L2 can ship as TEXT** (one row per
line, «name — years — year of Adam», numerals as printed, Greek and English): they are lists set in the column, not drawings,
and the PG builder carries lines today. That is a ruling for the coordinator, not taken here.

## 4. The chronological list: Maximus's or a continuation?
- The plate gives the author's own date twice: col 1271/1272 «ἔτους λαʹ τοῦ εὐσεβεστάτου ἡμῶν Ἡρακλείου βασιλέως, εἰσὶ τνζʹ» (Latin
  «annum xxxi religiosissimi nostri imperatoris Heraclii, numerantur CCCLVII» from Diocletian = AD 640/641); Petavius's own
  dissertation later in PG 19 works from Maximus's year AM 6133/6135.
- L1 runs **past Heraclius without a break**: Heraclius 31 (,ϛρλγʹ = 6133) → Κωνσταντῖνος 1, Κωνσταντῖνος 27 (Constans II,
  641–668, i.e. past Maximus's death in 662) … Λέων ὁ Ἀρμένιος, Θεόφιλος, Μιχαὴλ … Βασίλειος ὁ Θρᾷξ, Λέων καὶ Ἀλέξανδρος, …,
  **«Κωνσταντῖνος καὶ Ῥωμανός»** (Constantine VII and Romanus I, 920s) at 1277B. So every entry after Heraclius (from
  col. 1276D «Κωνσταντῖνος αʹ ,ϛρλδʹ»; Latin 1275D «Constantinus 1 6134») is a **later continuation**, extended by at least one Byzantine hand to the tenth century.
- **Migne/Petavius say nothing about it on the plate:** the foot notes of 1271–1278 are γρ. variants only (e.g. «γρ. Σευῆρος»), no
  rule or sign marks the change of hand, and an OCR search of Petavius's dissertation in the same volume finds no remark on it.
- L2 (six millennia ending «ἐν τῷ τῆς βασιλείας τοῦ Ἀναστασίου ἔτει ιζʹ»; eleven 532-year periods ending «ἐν τῷ τῆς βασιλείας
  Κωνσταντίνου ἔτει κδʹ», ,εωνβʹ = 5852) and the dated events (to Justinian's 26th year, the Fifth Council) fit Maximus's date;
  Petavius treats the eleven periods as Maximus's («ut ex calce computi Maximi colligitur»).
- **Recommendation: IN.** Migne prints the whole list under Maximus's running head; our rule is print what Migne prints. Label it:
  a T note at the first post-Heraclius entry («From here the list runs past the author's own year, Heraclius 31 = AD 641, …:
  a later continuation, to Constantine VII and Romanus») and one sentence in the About.

## 5. Second witness
- **No digital text:** `raw/mirrors/` holds only `myriobiblos-maximos/` (Vita, Caritate, Mystagogia, Ad Thalassium, Ad Marinum,
  Ambigua, Cap. theol., QD, Or. dom., Pyrrhus, Ps 59, Theopemptus, Diversa capita) and the PL zip: **no Computus.**
- **The witness is the other scan:** the grayscale Kraken (`raw/kraken/pg-019/text/`, main pages 636–654, 655–663, 664) for the
  29 pages it has, fed to `kt-witness.py --label "grayscale scan"` as a .txt in place of myriobiblos (a different photograph of
  the same printing, same model, different errors). Pages 635, 645, 647 (alt) have NO second witness: read against the Latin.
  The facing Latin (Petavius) stays the translator's first detector, and for the numerals it is a real check: Petavius prints
  most numbers in roman or arabic beside the Greek letters.
- (Kraken over the alt scan, `htr/pg-ocr.sh raw/pg-alt/019--patrologia-volumes.pdf 616 647 raw/kraken/maximus-computus`,
  was run 2026-12-06 for the measurement below; the command is resumable.)

## 6. Measure and burn
- Kraken over the alt scan, pp. 616–647 (32 pages, ≈1 min/page): **12,637 Greek tokens in range** (p616 from its line 14, below
  Gaza's index; p647 lines 1–35, above Isaac's title). Of these, ≈1,000 are Kraken's noise on the table/wheel pages (617, 635,
  643–646), so prose ≈ 11,600 words, plus ≈1,600 table/list cells and ≈470 wheel numerals that must be transcribed by hand (§2).
  The print plan's «≈15,000» and the queue's «≈12,000» bracket it.
- **Cross-scan agreement** (alt Kraken vs grayscale Kraken, base-letter word sequences): 0.90–0.98 on prose pages (median ≈0.93),
  i.e. the two OCRs disagree on roughly 1 word in 15: that is the second-witness doubt list. 0.32 on p617 and 0.50 on p644
  (tables). The 1-bit scan reads as well as the grayscale one for Kraken.
- **Burn, translation chain at ≈340K tokens per 1,000 Greek words: 12,600 × 340 ≈ 4.3M** (Opus translators → Sonnet sweep → image
  check → apparatus → build → blind read). **NOT included:** (a) the plate transcription of T1, T2, F1–F3, L1, L2 (≈2,000 cells,
  numerals as data, both scans) — a separate image-reading task, est. ≈0.5–0.8M at the image-check rate; (b) the PG figure port
  (§3), a builder task, est. ≈0.3–0.5M. **All-in ≈5.1–5.6M.**

## 7. Proposed chunks (not written; ≈4 pages, page ends; Greek tokens from the alt Kraken)
| chunk | pdf (alt) | cols | Greek | contents |
|---|---|---|---|---|
| cp-001 | 616–619 | 1217–1224 | 1,296 | title, letter to Peter, Part I opening; F1 + T1 on p617 |
| cp-002 | 620–623 | 1225–1232 | 1,749 | Part I |
| cp-003 | 624–627 | 1233–1240 | 1,926 | Part I |
| cp-004 | 628–631 | 1241–1248 | 1,839 | Part I |
| cp-005 | 632–635 | 1249–1256 | 1,413 | end of Part I, PARS SECUNDA (p633), F2 (p634), T2 (p635; no 2nd witness) |
| cp-006 | 636–639 | 1257–1264 | 1,652 | Part II, PARS TERTIA + F3 (p639) |
| cp-007 | 640–643 | 1265–1272 | 1,753 | Part III; Heraclius-31 date (1272); L1 opens (1271D) |
| cp-008 | 644–647 | 1273–1280 | 1,009 | L1 (continuation from 1276D), L2, the dated events; ends 1280C above Isaac (645, 647: no 2nd witness) |
Briefs when unblocked: cp-001_003, cp-004_006, cp-007_008.
**Setup still to do once §8 is settled:** `kt-scaffold.py` WORKS entry `'maximus-computus': ('data/pg-column-maps/pg019.json',
'raw/pg-djvu-xml/019-alt_djvu.xml')` → `kt-rules.py maximus-computus` → `kt-witness.py maximus-computus <grayscale Kraken of the
29 pages, concatenated .txt> --label "grayscale scan"` → scaffolds `--checked` → CARD.md (computus vocabulary: epacts ἐπακταί,
concurrents/ποσταῖαι, regulars/προσθεταί, ἐμβόλιμοι intercalary months, bissext βίσεξτον, indiction ἰνδικτιών, the 19-, 28- and
532-year cycles, Roman / Hebrew / Egyptian months; every Greek numeral read at the plate and kept exactly; the figure ids) →
GLOSSARY.md (from `maximus-capita-caritate/GLOSSARY.md` + computus terms) → CHUNKS.tsv → briefs.

## 8. Decisions owed before translators launch
1. **Figures (blocking):** port the PL figure path to PG (§3 items 1–4, test 5) before the run — recommended — or authorize
   translating with fixed `[fig: fNN]` placeholders and ship nothing until the port exists. Who builds it, and on which model.
2. **L1/L2 as text lines** (recommended) or as table figures.
3. **The continuation (§4): IN, labelled** (recommended), or cut at Heraclius.
4. **Base = the 1-bit alt scan, grayscale scan as witness** (taken here, because only the alt is complete): confirm.
5. **Plate transcription of the tables/wheels:** a separate image-reading task (both scans, every numeral), before or beside the
   translators; model and burn.
6. Badge: «New English translation» unless a verified none-status exists (none in hand; do not hunt).
7. The go: ≈4.3M chain + ≈0.8–1.3M for tables and the port ≈ **5.1–5.6M**, "which model, and go?".

## ✅ WILSON 2026-12-06: "1. yes on port, 2. keep the rulers list, and go for computus"
- (1) Port the PL figure path to PG first (Sonnet, guarded, byte-identical on live PG works). (2) Rulers list L1 kept in full, the post-Heraclius entries labelled a later continuation (T note at the first entry after Heraclius + one About sentence). (3) Go, Opus, ≈5.1–5.6M.
- Coordinator calls (technical, as recommended): alt scan `raw/pg-alt/019--patrologia-volumes.pdf` = base, grayscale `raw/pg-pdf/019.pdf` = second witness; L1/L2 ship as text lines; T1, T2, F1–F3 as traced figures (+ transcribed .html for T1, T2).
- Figure format shared with the port: PL's — `data/plate-figures/maximus-computus.tsv` (id page col bbox kind anchor_words caption_la note) + `data/plate-figures/maximus-computus/<id>.svg|.html`; `[fig: fNN | caption]` own line in the Greek (src/greek) and the same id in the English with the caption translated.
- ✅ PG figure port DONE (Sonnet, b7c4f5ba; `data/briefs/PG-FIGURES.md`): injector PG mode via kt-to-site.py (after write, before stamping), figure rendering + fig/ copy + CSS in build-work-page-pg.mjs, id/caption parity in verify-english-pg.mjs, align passes figures through, index skips them, preflight 6b-PG (now 12 checks). Regression: caritate / liber-asceticus / oratio-dominica rebuilt old vs new, diff 0. Toy work end-to-end OK; preflight bites on a renamed id and a missing svg. ⬜ T1 width at half-column unseen in a browser: check at build.

## 9. SETUP DONE 2026-12-06 (Opus coordinator's setup agent): ready-to-launch, NOT launched
**Chain run** (all on the alt scan, Kraken text in `raw/kraken/maximus-computus/`, gitignored):
1. `kt-rules.py maximus-computus` → `ruled/` (403 changes: glyph 231, accent 90, lexical 82).
2. **`scripts/cp-numerals.py` (new, Computus only)**, after kt-rules: kt-rules' glyph rule turns a numeral's sign into an elision
   (κα᾿ for καʹ). Restores ʹ on every unaccented token of ≥2 letters that parses as a descending Greek numeral (hundreds, tens, units):
   **7 restorations** (p0619.41 τπδʹ, p0623.45 ιδʹ, p0624.05, p0624.51, p0626.27 καʹ, p0630.33 ρνδʹ, p0633.21 ιδʹ; rows `numeral` in
   `ruled/CHANGES.tsv`). A ONE-letter token + mark (δ᾿ = δέ or δʹ = 4) is never touched: **33 such rows** go to
   `ruled/NUMERAL-DOUBTS.tsv` and on into the doubts (kind `numeral?`), for the translator to decide by sense + Latin.
3. `kt-witness.py` with the grayscale Kraken (pp. 636–664 of `raw/pg-pdf/019.pdf` = alt 616–646 minus the three missing pages,
   concatenated as `witness-grayscale.txt`), label «the grayscale scan (Kraken)»: **398 witness doubts** (2 spurious rows on the
   witness-less pages 635/645/647 removed by hand) + the 33 numeral doubts = `checked/DOUBTS.tsv` (431 rows). The grayscale witness
   block for the end of the list (≈p664) could not be located: cp-008 rests on the Latin for its numerals (the plate stint, §10, fills them).
4. `kt-scaffold.py` WORKS entry `maximus-computus` (pg019.json + `raw/pg-djvu-xml/019-alt_djvu.xml`); scaffolds cp-001…008 `--checked`.
5. **`scripts/cp-figlines.py` (new, Computus only)**, after kt-scaffold (idempotent; rerun after any scaffold regeneration): replaces the
   figures' Kraken noise by `FIGURE | [fig: fNN | ]` lines at the plate's place: f01+f02 after p0617.09 (noise p0617.10–143 removed),
   f03 after p0634.14 (noise 15–18), f04 before p0635.92 (noise p0635.01–91 incl. the running head), f05 after p0639.23.
6. `CARD.md` (computus terms; NUMERALS ARE DATA; the ʹ/᾿ doubts; the `[fig:]` rule per `data/briefs/PG-FIGURES.md`: own block, same
   ids, same order, caption empty until the plate stint; L1/L2 one row per line `name — years — year from Adam`, unreadable Greek
   numerals as `{Latin figure}` in braces; **the continuation T note at p0645.89** «Κωνσταντῖνος», the first entry after «Ἡράκλειος»
   p0645.87; Part headings Latin-only; title as read at the plate, below), `GLOSSARY.md` (computus table first, then the *Capita de
   caritate* glossary whole), `CHUNKS.tsv`, briefs `_briefs/cp-001_003.md` (20,813 words), `cp-004_006.md` (21,251), `cp-007_008.md` (15,542).
7. `scripts/kt-to-site.py` CONF entry `maximus-computus` → key **`maximus-confessor-computus`** (the key `scripts/lib/pg-figures.mjs`
   already names), vol 19, cmap pg019, prefix `cp`, the Maximus flags. Resolves: `srcKeyFor('maximus-computus')` = maximus-confessor-computus.
- **Title read at the plate** (alt p616, 300–400 dpi; Kraken lost line 1): «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ ΜΑΡΤΥΡΟΣ /
  ΕΞΗΓΗΣΙΣ ΚΕΦΑΛΑΙΩΔΗΣ ΠΕΡΙ ΤΟΥ ΚΑΤΑ ΧΡΙΣΤΟΝ ΤΟΝ ΘΕΟΝ ΗΜΩΝ ΣΩΤΗΡΙΟΝ ΠΑΣΧΑ, / Τὸ διαγραφὲν κανόνιον ἑρμηνεύουσα.»; address
  «Τῷ πανευφήμῳ Πατρικίῳ κυρίῳ Πέτρῳ Μάξιμος ταπεινὸς μονάζων.» (μονάζων confirmed). The build's title table (cp-tables.py) carries these.

**Chunks** (Greek words after the figure noise is removed; total **12,372**):
| chunk | range | Greek | doubts | figures |
|---|---|---|---|---|
| cp-001 | p-0616:14 – p-0619:56 | 1,138 | 19 | f01, f02 |
| cp-002 | p-0620:1 – p-0623:55 | 1,749 | 55 | |
| cp-003 | p-0624:1 – p-0627:58 | 1,926 | 72 | |
| cp-004 | p-0628:1 – p-0631:57 | 1,839 | 77 | |
| cp-005 | p-0632:1 – p-0635:124 | 1,306 | 34 | f03, f04 |
| cp-006 | p-0636:1 – p-0639:23 | 1,652 | 76 | f05 |
| cp-007 | p-0640:1 – p-0643:84 | 1,753 | 44 | (L1 opens p0643.44) |
| cp-008 | p-0644:1 – p-0647:35 | 1,009 | 52 | (continuation p0645.89) |
(CHUNKS.tsv's `greek_words` column keeps kt-scaffold's count, which includes the removed noise: cp-001 1,296, cp-005 1,413.)

**Figures** (`data/plate-figures/maximus-computus.tsv`, bboxes in 400-dpi pixels of the ALT pdf; measured from row ink profiles,
each crop rendered with pdftoppm and looked at, then traced with `trace-figure.py maximus-computus --all --scan raw/pg-alt/019--patrologia-volumes.pdf`
and the svg looked at again):
| id | page | col | bbox | kind | anchor_words | check |
|---|---|---|---|---|---|---|
| f01 | 617 | 1220 | 600,905,2300,2400 | figure | τὴν ἐξήγησιν, ἔχουσαν οὕτως. | F1 wheel whole (both rings, 8 spokes, hub); no text caught |
| f02 | 617 | 1220 | 120,2405,2480,3805 | table | (same) | T1 whole: both halves, headers to last row; foot notes excluded |
| f03 | 634 | 1253 | 20,1280,2530,3875 | figure | τῶν φλβʹ ἐτῶν πληροῦται περίοδος. | F2 whole incl. its arched heading «Ἡλίου ἔτη …»; ⚠ the wheel is drawn wider than the type area: the left rim runs to the page edge (x≈20) and the bottom rim to y≈3870, both inside the crop on this scan |
| f04 | 635 | 1256 | 120,265,2480,1710 | table | (same as f03) | T2 whole; prose below excluded |
| f05 | 639 | 1264 | 120,1990,2480,3900 | figure | πρὸ αὐτῶν φερομένους. | F3 whole (two rings + the month grid + «ΒΙΣΕΞ.»); the last prose line excluded |
Anchors are copied from the Kraken lines exactly (p0617.08–09 «ἔχου-/σαν οὕτως.» joins to «ἔχουσαν οὕτως.»). f01/f02 and f03/f04
share an anchor and keep tsv order (PG-FIGURES.md). **`caption_la` is EMPTY in all five rows, and the English captions are empty too**
(legal per PG-FIGURES.md only as a pair). The plate stint (§10) must fill BOTH, `caption_la` in the tsv and the English caption in the
`cp-NNN.en.md` files, **before** `kt-to-site.py` runs (an empty/non-empty mismatch fails verify).

## 10. The plate stint (tables, wheels, lists) — NOT done; how to cut it
Separate from the translators, after translation and before the build, on Opus, both scans side by side wherever both exist (1-bit alt
+ grayscale: grayscale page = alt + 20 for alt 616–634, + 19 for 636–644; p635, p645, p647 alt only), every cell read, never inferred
from the cycle arithmetic (a cell that the arithmetic predicts and the plate does not show is a finding, logged, not a correction).
- **Stint A, the two tables + the lists** (text-like, row by row): T1 (p617, 19 rows × 12 columns), T2 (p635, alt only, 19 × 10) →
  `f02.html`, `f04.html` (bare `<table>`, the svg stays as «plate»); then L1 (p643.44 – p646.47, ≈230 rows) and L2 (p646.48–87):
  every numeral read at the plate replaces the translators' `{braced}` Latin figures in cp-007/008 `.en.md` and the `[?]`s; a
  numeral is fixed in the Greek through the OCR table, never only in the English. Crops: each table in 2 halves (left/right) at
  400 dpi, the lists a column-third at a time (≈25 rows per crop). ≈1,700 cells.
- **Stint B, the three wheels** (radial, slow): F1 (p617), F2 (p634; the densest: three lettered outer rings and several numeral rings, ring and sector counts to be taken at the plate), F3 (p639: 2 rings + the 7-row
  month grid). Crops by quadrant at 400–600 dpi; each ring read clockwise from a stated origin, written ring by ring into the
  caption (or an `.html` key) as the build allows. ≈470 cells. Captions for all five figures, Greek and English, are written here.
- Two stints because the reading modes differ and to keep each context small; A first (it settles cp-007/008's numerals).

## 11. For the build (after the translators, sweep, image check and apparatus)
- **`scripts/cp-tables.py` is owed** (as every Maximus work has its `xx-tables.py`): title lines (§9), the Part breaks (p0633.53
  «Ἐξήγησις τοῦ δευτέρου κανονίου.», p0639.09 «Ἐξήγησις τοῦ ὑποκειμένου τροχοῦ.»), the chapter-heading breaks, and **the drop list**:
  p0616.18–19 (leaked Latin title), p0633.51–52 and p0639.08 (the Latin-only PARS heads, garbled), p0617.10–143 (F1+T1 cells),
  p0634.15–18 (F2), p0635.01–91 (T2 + running head); plus every translator `stray` row (band letters at line ends: «Α», «Β», Petavius's
  page numbers «170» …). The L1/L2 lines whose Greek is only garbled numerals are replaced, not dropped, once stint A has read them.
- Chain order (PG-FIGURES.md): `kt-to-site.py maximus-computus` (injects f01–f05 from the tsv) → `mark-sentences.mjs maximus-confessor-computus`
  → `WIDE_PARA=1 align-sentences.mjs maximus-confessor-computus --write` → `verify-english-pg.mjs` → `build-work-page-pg.mjs`. ⛔ Never inject after stamping.
- ⬜ **T1 (12 × 19) at half-column width has never been seen in a browser**: look at it on the built page; if too tight, a PG-only
  rule (e.g. `overflow-x:auto` on `.plate-fig` in PG pages), never a change to the PL look. Same check for F2, the densest wheel.
- About page: one sentence on the continuation of L1 (Wilson's ruling, §8 block above).

## 12. Revised burn (2026-12-06, after setup)
- Translation chain: **12,372 Greek words × ≈340K per 1,000 ≈ 4.2M** (Opus translators 3 briefs, run 3 at a time = one round; then
  Sonnet sweep, image check, apparatus, build, blind read).
- Plate stint A ≈0.4–0.5M, stint B ≈0.3–0.4M (image-check rate; two Opus stints).
- The port is spent (done, Sonnet). **Remaining all-in ≈ 4.9–5.1M**, inside the approved ≈5.1–5.6M.
- ✅ Setup DONE (Opus, d91e23da): 8 chunks, 12,372 Greek words, 431 doubts; f01–f05 traced (alt scan) and placed; burn remaining ≈4.9–5.1M.
- **Coordinator ruling (captions):** a figure's caption = only what Migne PRINTS as its heading/legend; ring and cell numerals live in the traced svg (and T1/T2's .html), never in the caption. Plate stints A/B fill `caption_la` and the English captions together before kt-to-site.
## Step 1 — translation (Opus, 3 briefs). cp-001_003 + cp-004_006 LAUNCHED 2026-12-06 (apparatus reader 2 of Capita theologica holds the third slot); cp-007_008 next.
- cp-007_008 LAUNCHED (continuation ruling in the prompt).
- ✅ cp-004_006 DONE: cp-004 1,839 → 2,287, 14 notes, 51 rows (13 numeral), cols 1241–1248, I.22–30; cp-005 1,413 → 1,600, 13 notes, 42 rows (18 numeral), cols 1249–1256, I.30–34 + closing address + PART TWO 1–2, f03 + f04 after II.1; cp-006 1,652 → 1,980, 7 notes, 45 rows (24 numeral), cols 1257–1264, II.2–5 + PART THREE 1, f05.
  ⚑ For the plate stint / image check: **Part II ch. 2 numeral absent in our reading (p0635.92; maybe inside the dropped figure lines 01–91)**; Greek-vs-Latin numeral disagreements (Greek printed; three malformed Greek settled by the Latin: p0633.07 14, p0638.13 96, p0633.38 17); p0635.103 δ᾿ = 4 (Latin OCR *secundo*); p0632.33–p0633.18 era years (Latin OCR 3→5 slips); p0631.21 τξεʹ δʹ = 365¼; p0631.09 «κηʹ, δδʹ».
  Gaps printed by Migne (Latin dotted too): p0636.11, p0636.37–43. Our loss: p0630.50–53 (two lines run together) [?]. Least sure: p0631.29, p0633.46 (no finite verb), p0636.48 ([?]). Negatives: p0630.14 Οὐ (no witness; Latin *Haud*) kept; none supplied or dropped.
- ✅ cp-001_003 DONE: cp-001 1,296 → ≈1,392, 16 notes, 41 rows, cols 1217–1224, title + I.1–8, f01 + f02 after «ἔχουσαν οὕτως»; cp-002 1,749 → ≈2,139, 17 notes, 62 rows (17 numeral), cols 1225–1232, I.8–15; cp-003 1,926 → ≈2,268, 9 notes, 80 rows (31 numeral), cols 1233–1240, I.16–22.
  ⚑ Plate stint / image check, look hardest: **p0624.16 ηʹ printed 90 (read as koppa; Latin *nonaginta*)**; p0621.07 6935 (sampi); 6133 ×3 (p0624.53, p0625.16, .28); p0620.22/27/30 νζʹ 57 vs grayscale νϛ; δʹ-as-4 ×13; **p0619.52 «ὡς μήτε … διαμαρτεῖν» (sense «not err»: translated as printed + T, no negative supplied)**; p0625.44 τῆς σελήνης vs Latin *solis*.
  Brackets: p0621.21 «(τῆς τε)»; p0622.05 «ἐκ]»; p0622.47 «[ἥλιον]» (not rendered: check at plate whether Migne marks a deletion); p0626.08 «[λὸν». p0624.59–60 = foot apparatus (ch. 16 heading variant) → apparatus step.
  Band letters: logged `stray`, no `[b:]` written — correct for this chain: **mp-bands.py derives bands at build; for this work use the ALT scan's djvu (`raw/pg-djvu-xml/019-alt_djvu.xml`) and `pg019.json`.**
  SWEEP (both briefs): στίχος line vs column; ἡ ἀποκρεώσιμος «feast of Apokreos» vs «putting away of meat»; κανονίζω regulate vs fix; ἐπινέμησις indiction vs assessment; παρείσβασις entry vs «entrance»; ἑβδοματική weekday vs weekly; ληκτικαί terminal.
- ✅ cp-007_008 DONE: cp-007 1,753 → ≈1,992, 19 notes, 66 rows (26 numeral), cols 1265–1272, III.2–11 + list start (16 rows, Adam–Phaleg); cp-008 1,009 → ≈1,710, 18 notes, 165 rows (121 numeral), cols 1273–1280, rest of L1 (168 rows) + two short lists + 16 dated events. Continuation T note [^10] at p0645.89 «Κωνσταντῖνος» (col. 1276).
  ⚠ **Our facing Latin carries almost no list figures** → of 184 ruler rows only 15 have a Greek figure and 2 a braced Latin one; the rest `[?]`. 8 names supplied in braces from the Latin (Levi, Aoth, Tola, Jair, Abijah, Asa, Ahaz, Ochus). Hezekiah 4788 (δ) vs grayscale 5788 (ε): position decides δ. Six event years braced ({4900}, {4970}, {5816}, {5913}, {5943}, {6045}).
  Greek-vs-Latin, printed Greek: p0641.17 Ἰουνίου (Latin *Julii*); p0642.24 «from September» (Latin *ab Aprili*); p0646.105 «to Babylon» (Latin *in Ægyptum*); p0647.13 5501 / 5301; p0647.32 443 / 445.
- **Translation total ≈0.90M** (0.248 + 0.246 + 0.204 + setup). 
## Step 2 — plate stint A2 (LISTS; Opus) + sweep pass 1 (cp-001–006; Sonnet) LAUNCHED 2026-12-06. Tables f02/f04 (stint A1) move to the wheels stint (B). Sweep pass 2 (cp-007/008) after A2.
- ✅ Sweep pass 1 (cp-001–006, Sonnet ≈0.20M): στίχος → row throughout; σελίδιον → column; Apokreos feast; παρείσβασις entry (ἐγγραφή → inscription to keep «entry» reserved); thou/thee for σύ (cp-001 1.1, cp-005 1.34), you for ὑμεῖς; duplicate P/T notes → cross-refs; seams all clean; chapters I.1–34 + address, II.1–5, III.1.
  Coordinator: fixed the sweep's tautology at I.33 (p0632.47 «τὴν ἐπινέμησιν, ἣν ἰνδικτιῶνα οἱ Ῥωμαῖοι προσαγορεύουσι») → «the *epinemesis*, which the Romans call the indiction» (the one place the Greek names both). Accepted as left: εἴσοδος «entrance» where the Greek has it for the fasts; ἑβδομαδικός «weekly» where it qualifies an order/account; μετάθεσις transposition; one Latin-only T note per Part heading.
  ⬜ For the fixer: φέγγος first-use T note (cp-002 1.15); ἰνδικτιών p0624.51 (cp-003 ch. 17) note placement; [?] cp-004 1.26, 1.28 (×3), cp-006 II.1–2.
  Sweep pass 2 (cp-007/008) waits for the list plate stint.
- ✅ Plate stint A2 (lists; Opus ≈0.32M): all 184 L1 rows, L2 6 + 11 rows, 15 dated events, both scans where they exist; 406 numerals read, **no [?] left**; 2 braced (Chusarsathem {3909}, Arcadius {5900}: Migne misprints, same in both copies, T notes). Names Levi … Ochus and event years 4900 … 6045 are printed (braces removed). Every figure prints on its own name's line. Hezekiah 4788 confirmed; third Constantine after Heraclius **6178** (6188 = Justinian). Irene 2 y 6 m. p0646.56, .78, .98 reclassed `print`. Arithmetic findings (3 reign steps off, Chusarsathem 8 vs 50, period sums, event regnal years) in `LIST-FINDINGS.md`, nothing changed. Files: `LIST-READINGS.tsv`, `LIST-FINDINGS.md`.
  Coordinator plate check p645 lower list (Latin column): «Constantinus 17 6178 / Justinianus 10 6188», Heraclius 31 6133 — matches. NB the facing Latin plate DOES carry the list figures; only our archive OCR of the Latin lost them.
- Sweep pass 2 (cp-007/008, Sonnet) LAUNCHED.
- ✅ Sweep pass 2 (cp-007/008): ch. 2 «These, then, are the three zones»; τριετηρίς «three-year cycle» (with the other -ετηρίδες); duplicate notes → cross-refs (cp-007 notes 1, 2, 4, 15; cp-008 15, 16); seams 006/007, 007/008 clean; no list row or figure touched. Braced left: cp-007 {6} ch. 6, {60th} ×2 ch. 8 (prose, for image check C); cp-008 {3909}, {5900} (Migne misprints).
## Step 3 — image check. A (cp-001–003) and B (cp-004–006) running (Opus); C (cp-007/008 prose rows + p0641.18 {6}, p0642.31/40 {60th}) next.
- ✅ Image check A (cp-001–003; Opus): 270 rows — R 132 · P 113 · ? 20 · M 5. `IMAGE-CHECK-A.tsv`, `IMAGE-CHECK-BRIEF.md`, sheets `raw/kraken/maximus-computus/sheets-A/`.
  M: p0616.32 ἐνδεχομένοις (ἐκδεχ-), p0619.12 προτελεύτῳ, p0620.17 semicolon, p0621.51 ἑνδεκαιδέκατον, **p0625.44 «τῆς σελήνης⁷⁶» — Migne's fn 76 «Cor. ἡλίου»: English → «of the sun», crediting the foot note.**
  Changes for the fixer: p0626.43 οὐδέ (not οὐδέν); p0624.16 ϟʹ = 90 CONFIRMED; p0624.30–31 ιζʹ ιηʹ not printed + fn 73 «Delendum videtur καὶ ιϛʹ»; ch. 6 heading p0619.06 fn 55 «Deest αἰτία» → «What is the cause …»; p0622.06 fn 63 f. ἐπικτίσεως; p0622.22 fn 65 f. ἀστασίαν; p0622.54 fn 68 f. τὴν ἀρχήν (νεομηνίας stays genitive); p0623.32 fn 70 «Leg. καὶ τεσσαρ.»; fn 71 ch. 16 heading; fn 72 «Deest verbum» p0624.26; fn 75 «Deest δυνησόμεθα»; all of fns 52–77, 81 in the A report → `IMAGE-CHECK-A.tsv` comments.
  p0619.52 negative: Migne prints NO second μήτε / μή (P) → English as printed + T stands. Brackets: p0621.21 «(τῆς τε)» round, no siglum (P); p0622.05 no bracket (OCR noise); p0622.47 «[ἥλιον]» square, no siglum, no call (P); p0626.08 no bracket (λοι-πὸν).
  Numerals R: 6935 (sampi), 6133 ×3, νζʹ 57 ×3, every δʹ = 4, λδʹ 34; reversed-letter δι'/ει' (P).
  ⚠ **NEW: the Computus has a numbered foot-note apparatus (fns ≈52 → …: «f. X» conjectures, «Leg.», «Deest», «Cor.»).** Not in the plan: a Computus apparatus pass is owed (A transcribed 52–81 in its comments; C told to write FOOTNOTES-C.tsv for 640–647; B's pages 628–639 still need theirs).
- Image check C (cp-007/008 prose; list numerals skipped) LAUNCHED.
- ✅ Image check C (cp-007/008 prose + lost names; Opus): 153 slots — R 77 · P 59 · M 14 · ? 3 (`IMAGE-CHECK-C.tsv`, `FOOTNOTES-C.tsv`, sheets-C/). 404 list rows skipped (already plate-read); p0647.13 ͵εφαʹ, p0647.32 υμγʹ confirmed.
  For the fixer: **p0641.18 {6} → plain 6 (ϛʹ printed both scans; Latin «6»); rewrite note 6.** **p0642.31 ξζʹ + fn 92 «f. ξξʹ ut inf.»; p0642.40 ξξʹ printed → «60th» stands, braces off, rewrite note 12.** p0642.16 ιαʹ + fn 91 «f. ιγʹ.» (= Latin xiii) → note 10 cites it. p0642.59 «ουιγʹ» = the foot-note line (not text). p0643.11 τοῦ περὶ αὐτῆς printed (P), fn 93 «f. συνεπιβάλλοντας». p0643.20 Ιʹ = 10 confirmed. p0643.45 no article (band letter D). p0641.50 τοῖς. p0646.90 τ printed (?): fixer to look again at the sense.
  M (14): p0640.51 αὐτην, p0641.17 Ἰουνίου (Latin «Aprilis, aut Julii»), p0641.37, p0641.49, p0642.31, p0644.43 Σαμψώμ, p0644.57 Ὑχοσίας, p0645.38 Κόμοδος, p0645.51 Γαλῖνος, p0645.54 Αὐρίλλιος, p0645.73 Μαρτιανός, p0646.56, .78, .98.
  Foot notes 640–647: 91, 92, 93, 94/95 (p0644 Chusarsathem «γρ. νʹ», number blotted), 96 «γρ. Σευῆρος», 97 «γρ. ͵γωκβʹ», 98 «γρ. ͵γωπβʹ», 99 «γρ. αἰχμαλώσεως», p0647 restarts at 1 «γρ. αὐτοῦ του». 
  Flag (unchecked): Latin list figure for Adam p0643 looked «250» vs Greek σλʹ 230 → the build's reader / Wilson, low priority.
- ✅ Image check B (cp-004–006; Opus): 268 rows — R 99 · P 166 · M 3 · ? 0 (`IMAGE-CHECK-B.tsv`, `FOOTNOTES-B.tsv` fns 78–90).
  M: p0628.54 λεκτικαί; p0630.10 ἐκδηματικός (fn 79 f. ἑβδομαδικός); p0631.26 ταῖς (τοῖς).
  For the fixer: **p0630.50–53 our loss — the plate prints the full text (plate= on sheet 24): translate it, [?] out.** p0629.52 ζʹ + fn 78 «Leg. τὰς ϛʹ» → English «7» + note «Migne: read 6» (Latin *reliquae sex*). p0631.29 fn 81 f. ἐπίκτησιν → English follows it + note. p0631.30 περιττή πως. p0631.53 fn 82 f. οὐδεμίαν ἐπακ. (Latin *nullas epactas*). p0632.36 fn 83 f. τῷ. p0635.103 δʹ = 4 printed vs Latin *in secundo*: flag in note. p0636.27 γʹ + fn 86 f. δʹ. p0636.47–48 «τὸ κατὰ. Χριστὸν τοῦ⁸⁸ νομικοῦ ἡ⁸⁹ λέλεκται», fn 88 f. πρὸ τοῦ, fn 89 f. ᾗ → the supplied words come from Migne's notes. p0633.38 ζιʹ printed. p0638.45 τὸν. p0637.01 ἐννεαδεκαετηρίδων. p0638.13 ϟϛʹ. p0634.05 fn 84 f. Κυριακήν. fn 80 «Id est 1 1/4» at p0631.19.
  **Part II ch. 2: NO numeral printed (P)** → the «2.» by sequence keeps its T note, now saying Migne prints none. Part headings printed Latin-only full width: «S. MAXIMI COMPUTI PARS SECUNDA.» (p633), «COMPUTI SANCTI MAXIMI PARS TERTIA.» (p639). **Negative p0630.14 Οὐ printed (both copies).** Gaps: p0636.37–43 = Migne's exemplar (fn 87 «Exesæ in exemplari litteræ non potuerunt hic legi, nec describi.») → the note must say so; p0636.11 «Πάσχα δ. . . .» dots, no note. Full-width Greek lines p0633.42, p0637.06, + one after p0637.53 «τοῦτο δι᾿ ἀκριβείας ψηφίζων, εἰ οὕτως ἔχοι καθὼς τῷ λόγῳ διεστειλάμεθα.» → build: check present.
  Coordinator plate check p0633.42: **κβʹ** (κ prints like x in this type, cf. «xατὰ σάρκα» above; Latin «dies xxii»; 89 − 67 = 22) — base right, no change.
  Fn numbering: A 52–77 (pp. 616–627) → B 78–90 (629–638) → C 91–99 (642–646), p0647 restarts at 1. A's «81 at p0616.24» is out of sequence → Sonnet foot-note reader for pp. 616–627 LAUNCHED (FOOTNOTES-A.tsv; also fn 85's call on p635, p0644's 94/95).
- ✅ Foot-note reader A (Sonnet): `FOOTNOTES-A.tsv`, notes **51–77** on pp. 616–626, no gaps (A's «81» = 51). Sequence now complete: 51–77 (616–626) → 78–90 (629–638) → 91–99 (642–646) → p0647 restarts at 1. p0644 call «9?5» → **95** (leaning; 94 is then absent). p0619 call printed like «75» for note 55 (only other call 56). Note 85 (p0635): **no call printed anywhere on the page**; coordinator zoom: the last letter is δ or ϑ, not decidable on the 1-bit scan → record «f. ιδʹ (or ιθʹ)» with the doubt; nothing in the English depends on it.
- ✅ Plate stint B + A1 (figures; Opus): T1 (f02) 13 × 19 = 247 cells, T2 (f04) 10 × 19 = 190, none unread (`f02.html`, `f04.html`); wheels f01 (28 + 28 cells, **7** ΒΙΣΕΞ spokes, not 8), f03 (9 rings, 112 + 280 cells, 2 unread, 5 «(?)», 16 stacked sorts), f05 (84 + 84), all in `FIGURE-READINGS.md`. **Captions: only f03 prints one** «Ἡλίου ἔτη, καὶ ἐπακταὶ, καὶ βίσεξτα καὶ περιττεύοντα» → «Years of the sun, and epacts, and bissextile days and remainders»; f01, f02, f04, f05 print none (empty pair, legal). Findings logged, none corrected: f03 ring 2 col 18 Λ for Α; inner rings print values > ιθ; T2 ΙΑ/ΙΔ, rows 10/14/17/18 date column; f05 year-8 ΙΑ for Η, ΣΕΠ. 6th letter Μ for Ε.
## English fixer (Opus, `ENGLISH-FIXES.md`) LAUNCHED 2026-12-06.
- ✅ English fixer (Opus ≈0.22M): every plate ruling and Migne foot note folded in (I.6 «cause», I.19 «of the sun», I.13 «beginning of the new moon», I.18 «we shall be able», I.26 «the 7 … read 6», I.28 lost lines translated, II.2 «before … as» from fns 88/89, exemplar gaps fn 87, p0646.90 ἥ τ᾿ «both … and», …). **[?] 0; {…} 2 (Chusarsathem, Arcadius).** Non-construing Greek list + Wilson's list in the report (judgement calls: fn 63 «addition»; p0646.90 ἥ τ᾿; p0635.103 «4th» vs Latin; p0636.27 13 vs δʹ; fns 61/64).
## Build — Sonnet, `BUILD.md` (coordinator 2026-12-06). LAUNCHED.

## ✅ Build DONE (2026-12-06, Sonnet; LOCAL BUILD, nothing committed, pushed or deployed)
- kt-apply: 242 rows -> 193 applied, 14 applied~, 4 applied twice, 18 doubt-same, 11 NOT FOUND (these became GREEK-PATCHES), 1 already. Merged `IMAGE-CHECK.tsv` from A/B/C.
- cp-tables: 257 patches, 386 drops, 328 breaks, 114 band letters; L1 184 rows + L2 17 rows + dated events replaced from LIST-READINGS.tsv, one Greek line (one paragraph) per row; the 8 lost names written in. English list rows separated by blank lines (formatting only, no word changed) in cp-007/008.
- Apparatus: 49 foot notes -> 48 placed in the Greek by anchor word, fn 85 on the cruces page only; 123 cruces rows; 22 M rows in PRINT-ERRORS (cruces page, no [sic]).
- Figures f01-f05 injected (5/5); PG-only `style="overflow-x:auto"` on `<figure class="plate-fig">` in build-work-page-pg.mjs (T1 is 14 cells wide, ~145 characters a row: wider than a half column). PL pages and shared CSS untouched; caritate and liber-asceticus pages byte-identical after the change.
- verify-english-pg: ratio floor 1.0 (not 1.1) only for a chunk with 100+ « — » list rows (cp-008: 1.08). Other works unaffected (only cp-008 triggers).
- Chain: mark-sentences (663 sentences), align 336/336 sentence-level, verify OK, plate-gate OK (17 reads), index (32 columns, 123 cruces), build-site, build-lookup-grc, preflight 11 of 12 (only polarity), scan-raw-markers clean. `[?]` 0; `{...}` 2 in the text (3909, 5900), plus {60th} in a cruces row.
- Coordinator after the build: `data/plate-reads.json` re-spliced into the committed formatting (content verified identical to the build's; diff 8,541 → 751 lines); two caritate/liber-asceticus json date-only changes reverted. **List check by script: all 407 printed list numerals of LIST-READINGS are in the built Greek verbatim** (29 «none printed» rows have no figure, as the plate). Gate change accepted and recorded: `verify-english-pg.mjs` ratio floor 1.0 (not 1.1) only for a chunk with ≥100 « — » list rows (cp-008 only). T1/f03 render NOT seen (Playwright blocked file://, local server refused): overflow-x:auto added on PG `.plate-fig` only → **Wilson to look at the built page.**
## Blind polarity read (Opus; `data/briefs/MAXIMUS-COMPUTUS-BLIND-READ-BRIEF.md`): R1 (0001–0004), R2 (0005–0008) LAUNCHED.
- ✅ Blind read R1 (0001–0004): **0 findings** in all five classes (every negative; every numeral and operation, worked examples recomputed). Note fix owed: cruces/T note at col. 1233 ch. 16 «no 17th or 18th is printed» → only the 17th is missing (the 18th is printed in the next clause). Mechanical: duplicated ⟦s⟧ labels (0001 p15, 0002 p9 …) → re-run mark-sentences at the rebuild.
- ✅ Blind read R2 (0005–0008; every list row read, not a sample): **0 unlogged findings**; 0 polarity. Two «print vs sense» numbers already T-noted: III.6 «April and June» (Migne Ἰουνίου, plate-read; sense + Latin July); III.8.2 «7, and 10, and 11» (Migne ιαʹ; his fn 91 ιγʹ, Latin xiii, series needs 13). **Coordinator: kept as printed + T (the foot-note rule: the English follows the printed Greek where it construes) → for Wilson.**
- **Blind read total: 0 polarity findings, 0 unlogged numeral errors.** Rebuild for R1's note fix + ⟦s⟧ duplicates LAUNCHED (Sonnet).

## ✅ Blind fixes + rebuild DONE 2026-12-06 (Sonnet; LOCAL, nothing deployed, pushed or committed)
- **T note fn 4 (I.16, col. 1233, p0624.30–31)**, cp-003.en.md + cruces line 53 (src cruces.md regenerated; no IMAGE-CHECK row or other place repeated the claim): «no 17th or 18th is printed.» → «no 17th is printed in this passage, and the 18th appears only in the next clause, among the years that keep the 14th.» Migne's fn 73 «καὶ ιϛʹ seems to be deleted» kept. No English text outside the note changed.
- **⟦s⟧ duplicates, cause:** `align-sentences.mjs` stamped a bead's tag before EVERY English sentence of the bead (1:n and n:m beads: ⟦s2⟧ A. ⟦s2⟧ B.; merged ⟦s1+2+3+4⟧ repeated around the chapter numeral «16.»), and the paragraph-level fallback used the long form ⟦s1+s2+…⟧ against the beads' ⟦s1+2+…⟧. Same defect the caritate left as «the aligner's standard form». Fix: new env `DEDUP_LABELS=1` (default off, so shipped works are byte-unchanged): one label per bead per English paragraph; fallback in the short form. Run: `DEDUP_LABELS=1 WIDE_PARA=1 node scripts/align-sentences.mjs maximus-confessor-computus --write`. Result: 336/336 sentence-level; a scan finds 0 duplicated and 0 malformed labels per English line. One deliberate repeat remains across lines: 0006 p8 → the English-only line «⟦s1⟧ PART THREE» (a separate English paragraph inside Greek ¶8; a label-less line would fail parity).
- **Polarity recorded:** `polarity-record.mjs maximus-confessor-computus --chunks 8 --sites 0 --ours 0` (2 readers, 8 chunks, 0 polarity sites).
- **Chain:** cp-tables → place → kt-to-site → mark-sentences → align (DEDUP) → verify OK → plate-gate OK → build-work-page-pg → index-work-pg (123 cruces) → build-site → build-lookup-grc → **preflight 12 of 12**; scan-raw-markers clean; `data/volumes.json` restored.
## ⛔ STOP — for Wilson's reading (2026-12-06). Preflight 12/12, LOCAL. Owed: DRAFT About/RECENT (incl. the continuation sentence); **look at the figures on the built page** (T1 13 columns at half-column width with overflow-x:auto; f03 legibility — never seen in a browser); III.6 «June» and III.8 «11» kept as printed + T (sense: July, 13) — keep or print the sense?; LIST-FINDINGS + FIGURE-READINGS arithmetic; the fixer's judgement calls (RUN above); then deploy (own OK) → push (own OK) → `englishState: "ours"` (own OK).

## ✅ SHIPPED 2026-12-06 (Wilson: "lets deploy push and change state")
Deploy dpl_GkksPgkuS5u2s7NQU6sEszj91Mth → migne.app (preflight 12/12; live pages + figures + cruces 200); About DRAFT prefix removed; `englishState: "ours"`; pushed a4c994c2. Open calls left as built (I.74 «rested»; lower-case «word»; Computus III.6 «June», III.8 «11» as printed + T). ⬜ f03 re-trace from the grayscale scan (its left rim is cut on the alt scan): offered, not yet answered.
