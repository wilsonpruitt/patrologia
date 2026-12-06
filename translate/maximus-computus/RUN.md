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
