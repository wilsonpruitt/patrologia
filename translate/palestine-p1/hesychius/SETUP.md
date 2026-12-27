# SETUP H: Hesychius of Jerusalem, *Sermones* (PG 93, 1449-1480) and *Martyrium S. Longini* (PG 93, 1545-1560)
Done 2026-12-27 (Sonnet, setup only; nothing translated, committed, pushed or deployed; no paid API, no sub-agents, no Kraken run).
Work key for the kt tools: `hesychius-p1` (`raw/kraken/hesychius-p1/`; `translate/hesychius-p1` is a symlink to this directory). Edits to shared scripts: `scripts/kt-scaffold.py` got a `WORKS` line and a PDF-text-layer Latin witness (`PDF_TEXT_WITNESS`, `merton_words` takes a pdf argument); nothing else touched.

## 1. Pages and column map
- PDF `raw/pg-pdf/093.pdf`: **pdf page p carries cols 2p-13 / 2p-12.** Sermones = **pdf 731-746** (cols 1449-1480); Martyrium = **pdf 779-786** (cols 1545-1560, ends in the top half of 786, where Leontius of Neapolis begins). 747-778 = *De temperantia et virtute* (1481-1544), not ours.
- Corner numbers of all 24 pages read at the plate (600 dpi strips): the law holds, **no duplicate leaf, no missing leaf, no swap** in either range. Greek side: LEFT on odd pdf pages, RIGHT on even (checked by eye on all 24). Map: `data/pg-column-maps/pg093.json` (new). Pages, xml, text, regions copied/rendered into `raw/kraken/hesychius-p1/` (24 pages at 600 dpi gray). The Kraken run of PG 93 is used as it stood; no Kraken process started.
- No djvu XML exists for PG 93 (only `raw/pg-djvu/093.txt`): the scaffolds' Latin witness is the **volume PDF's own text layer** cut to Kraken's Latin boxes (poor but usable; labelled in each scaffold). ⚑ RULING 4.

## 2. What Migne prints (all Greek with the facing Latin; **no Latin-only piece**)
| # | cols | Greek title | Latin title | source edition on the page |
|---|---|---|---|---|
| I (αʹ) | 1449-50 | Ἡσυχίου ἐκ τοῦ εἰς τὴν Χριστοῦ γέννησιν | Ex Hesychio in Christi Natalem | none stated (notes cite Dufresnius, Hervetus) |
| II (βʹ) | 1449-52 | Τοῦ ἁγίου Ἡσυχίου περὶ τῆς τρίτης ὥρας καὶ τῆς ἕκτης | Sancti Hesychii de hora tertia et sexta, quibus Dominus fuisse crucifixus dicitur | Combefis, *Auct. nov.* I, 775 |
| III (γʹ) | 1452 | Ἡσυχίου πρεσβυτέρου Ἱεροσολύμων τοῦ θεολόγου, περὶ τῆς ἀναστάσεως τοῦ Κυρίου ... καὶ ὅτι κατὰ μηδὲν ἐναντιωθέντες οἱ εὐαγγελισταί ... | Hesychii * presbyteri Hierosolymitani theologi, de Resurrectione Domini ... quodque nullo modo inter se contrarii Evangelistae ... | **incipit only**: Greek "Πάντες μὲν, ἀγαπητοί ... ἀποδέχονται, χ. τ. λ." / Latin "Quanquam omnes ... etc." (about 25 words) |
| IV (δʹ) | 1453-60 | Ἡσυχίου πρεσβυτέρου Ἱεροσολύμων, εἰς τὴν ἁγίαν Μαρίαν τὴν Θεοτόκον | Hesychii presbyteri Hierosolymitani de sancta Maria Deipara Homilia | Combefis, *Auct. nov.* I, 743-774 (a *monitum*-like italic note above the title) |
| V (εʹ) | 1460-67 | Τοῦ αὐτοῦ εἰς τὴν αὐτήν | Ejusdem de eadem | none |
| VI (ϛʹ) | 1467-77 | Ἡσυχίου πρεσβυτέρου Ἱεροσολύμων εἰς τὴν ὑπαπαντὴν τοῦ Κυρίου καὶ Σωτῆρος ἡμῶν Ἰησοῦ Χριστοῦ | Hesychii presbyteri Jerosolymitani in praesentationem Domini et Salvatoris nostri Jesu Christi | none |
| VII (ζʹ) | 1477-79 | Ἡσυχίου πρεσβυτέρου Ἱεροσολύμων ἐκ τοῦ εἰς τὸν ἅγιον Θωμᾶν ἐγκωμίου | Ex Hesychii presbyteri Hierosolymitani Encomio in beatum Thomam [Andream] (1) [Dominica in Albis forte pronuntiato. Joan. 20] | Photius, *Bibl.* (Geneva 1612) p. 1486 (note 1): an **excerpt** |
| VIII (ηʹ) | 1479-80 | Ἡσυχίου πρεσβυτέρου Ἱεροσολύμων εἰς Ἰάκωβον τὸν ἀδελφὸν τοῦ Κυρίου, καὶ Δαυῒδ θεοπάτορα | Hesychii Hierosolymitani Presbyteri, in Jacobum fratrem Domini, et Davidem Christi patrem (1) | Photius, *Bibl.* p. 1522 (note 1) |
| — | 1480 (lower half) ff. | Πρὸς Θεόδουλον λόγος ψυχωφελὴς περὶ Νήψεως καὶ Ἀρετῆς ... | Ad Theodulum sermo ... de Temperantia et Virtute | **not in this run** (begins at p-0746:39) |
| M | 1545-60 | Τοῦ αὐτοῦ Ἡσυχίου Μαρτύριον τοῦ ἁγίου καὶ ἐνδόξου μάρτυρος τοῦ Χριστοῦ Λογγίνου τοῦ ἑκατοντάρχου ... καὶ τῶν σὺν αὐτῷ δύο στρατιωτῶν (§§ αʹ-ιϛʹ) | Ejusdem Hesychii martyrium sancti ac illustris Christi martyris Longini centurionis ... necnon cum eo duorum militum (§§ 1-16) | MS Vaticanus 1190 fol. 117, ed. Bollandists, *Act. Sanct. Mart.* II, 586, 756 |
Plate heading of the Martyrium: EJUSDEM HESYCHII MARTYRIUM SANCTI LONGINI CENTURIONIS. Sermones head: SANCTI HESYCHII HIEROSOLYMITANI SERMONES (1449-50, a title across both columns).
- **Authorship doubts the page itself expresses:** (a) *Sermo* IV: top note says Combefis edited it from a royal MS but "cujus pars maxima sub nomine Severi Antiocheni prodiit" (Gallandi, *Bibl.* XI, 221) and it is read **among the works of Gregory of Nyssa** (Patrologia t. XLVI, 627-652); (b) the asterisk note (cols 1452-53) on III's title: some think this Hesychius is the Leviticus commentator whom Strabo calls **bishop** of Jerusalem, and that the author of the homily (IV) was made bishop (59th in Nicephorus's list, under Gregory the Great): the identity of "Hesychius presbyter" is not settled on the page; (c) *Sermo* VII: Greek title Θωμᾶν, Migne bracketed *[Andream]* and cites Photius (the sermon is on Andrew); (d) in the Martyrium the author names himself (§16) and Migne's heading says "Ejusdem Hesychii"; no doubt is voiced on the page, but the notes cite parallel Acta "sub nomine Metaphrastis" (notes c, f) and the text is edited from one Vatican MS by the Bollandists. Sermones I, II, V, VI, VIII carry no authorship remark on the page (I and VII are "ex ..." excerpts).
- **Not by this Hesychius / not ours:** nothing after 1449 is flagged as spurious by Migne except the doubts above. *De temperantia* (from p-0746:39, col. 1480) is outside the run; Leontius of Neapolis begins on pdf 786 below the Martyrium.

## 3. Text prep
- `kt-lost.py` (min 8 and min 3 letters): 3 BODY hits (running heads p-0781, p-0786; one false alarm p-0786 y=1234, line present) and 3 FOOT? hits (notes); **one real loss found by reading the plate foot of III: p-0732 line 51 `χ. τ. λ.`** (a short last line Kraken never segmented; kt-lost is blind to these). Restored in `raw/kraken/hesychius-p1/text/p-0732.txt` and listed in `RESTORED-LINES.tsv`; `kt-rules.py` re-run (215 changes: glyph 82, accent 71, lexical 62; `ruled/CHANGES.tsv`). The mechanical gap check I tried (line pitch, PDF-layer line counts) was too noisy to trust; the Latin witness and the translators' lost-line doubts are the remaining net.
- Scaffolds by `kt-scaffold.py` (ruled Greek + PDF-layer Latin witness): `CHUNKS.tsv`, 9,161 Greek words incl. leaked running heads and band letters:

| chunk | range | piece | words |
|---|---|---|---|
| hs-001 | p-0731:3 – p-0732:51 | I, II, III (incipit) | 628 |
| hs-002 | p-0733:1 – p-0736:49 | IV | 1522 |
| hs-003 | p-0736:50 – p-0740:15 | V | 1440 |
| hs-004 | p-0740:16 – p-0745:4 | VI | 2081 |
| hs-005 | p-0745:5 – p-0746:38 | VII + VIII | 635 |
| hs-006 | p-0779:3 – p-0782:40 | Martyrium §§1-8 | 1352 |
| hs-007 | p-0782:41 – p-0786:19 | Martyrium §§9-16 (Amen) | 1503 |
Cuts are at piece bounds and (Martyrium) at a section mark (θʹ). Chunk text from p-0746:39 on and the Leontius lines at p-0786:20-22 are outside every chunk.
- No Latin-only piece, so `kt-scaffold-latin.py` was not needed (its column-top trap does not arise). **Latin twins** (`src/pg-latin/<key>/`): in the Sophronius/Maximus runs they are built from the djvu XML at site-build by `kt-to-site.py`, not at setup; there is none for PG 93 (as for Dionysius), so the twin would come from the same PDF text layer. Not done here. ⚑ RULING 4.
- Band letters A-D leak into the Greek lines (glued, e.g. `ἔσται.ΤίνοςΛ`, `Α ἓν νόμῳ`); `mp-bands.py` is the tool at site-build.

## 4. Foot notes and margins: `NOTES.tsv` (106 rows)
Every page of both ranges read by image (low-resolution on the numbered scripture strips: digits damaged on the plate are marked in the row). Sermones: Dufresnius/Hervetus variants (1)-(10) on p731; Latin-column scripture locators numbered **1-57 in one running series** (732-746) with two Migne slips (a second 37 at p740; locators printed `Isa. ii, 1`, `Joa. vii, 14`, `Psal. ii, 7`, `Luc. xxiii, 19`, `Ezech. xxiv et xxvi` for the texts they quote); editor's notes 22, 23, 26, 29; VARIAE LECTIONES a-c (p745), d-e (p746); NOTAE (1) Photius at 745 and 746; the asterisk note (1452-53) and Combefis source note (733 top). Martyrium: **two series on the same pages**: Greek marks (1)-(9) (editor's notes: MS readings, conjectures, Latin misprint, better translation) and Latin letters (a)-(h) (philology, chronology, parallel Acta of Metaphrastes, MS variants), plus an asterisk locator and a numbered locator `¹` (Matth. 27:54) in the Latin. Marks (2), (3), (4) on p781 checked on the plate (the PDF text layer misreads them (5)/(1)). p785 (4) = probably (g): read at the plate. Leontius's notes (p786) are not ours.

## 5. Quality
- Two full Greek columns read against the plate (600 dpi): **col 1460 (p736, 51 lines, ≈376 words): ≈27 wrong words (7%)**; **col 1469 (p741, 56 lines, ≈450 words): 10 wrong words (2%)**: overall **≈37 of 826 words (4.5%)** after the rule pass; most are breathings/accents/initial capitals (Θ/Ο/Λ for θ/Ο/Α), a few mangled words (Προφήτην, Υἱός, εὐδόκησα, Θυσίαν, ἐξελεύσεται, ἐθεμελίωσεν), no lost line. Band letters and a stray `́` leak. The prose column is far cleaner than the one dense with citations.
- Systematic: initial breathing/capital lost in every title (`Ισυχίου`, `Ησύχιος`, `Αμήν`, `Υψιστος`); the rule pass wrongly turns `εἶς` into `εἷς` for εἰς (p782:13, p786:19) and moves Ἱερουσαλήμ to Ἰερουσαλήμ (12 places).
- `OCR-DOUBTS.tsv` (98 rows): the 62 lexical edits (names, negatives not among them), mixed-script tokens, numerals (the chronology of I: the plate's ,ε ,ϛ ,αξζʹ figures lost), my plate readings (names, endings: p732:42 τῶν for τῷ, p741:21 `τὰ νοῦ νόμου` is Migne's own print). No negative needed correction in the columns read; the negative-near-garble scan found none.

## 6. NAMES.tsv; scripture
`NAMES.tsv` (persons, places, editors). Scripture locators as printed are in `NOTES.tsv` (Latin-column series 1-57; the Greek columns carry no locators; the Martyrium's are the asterisk and `¹`).

## RULINGS needed (⚑)
1. **Sermo III is an incipit only** (about 25 Greek words + "etc."): translate it (title + incipit, a T note that Migne prints no more) or skip it? Proposed: translate, it costs nothing.
2. **Byline and title for IV and VII.** IV: "Hesychius of Jerusalem (attributed)" with a note giving Combefis's two other ascriptions (Severus of Antioch; Gregory of Nyssa) and the asterisk note on the identity? VII: translate the Greek title as printed (Thomas) and give Migne's bracket [Andream] in a note, or title it "On Saint Andrew"? Proposed: as printed, bracket in a note.
3. **Is Sermo I/VII (excerpts) and III (incipit) a "work"?** Proposed: one book (8 sermons + Martyrium); the Martyrium a separate work page.
4. **Latin twins** for PG 93 need a builder that reads the PDF text layer (as `kt-scaffold.py` now does for the witness); `kt-to-site.py` has none for this key. Proposed: add it at site-build (Sonnet), no earlier.
5. Whether to give the Martyrium's two note series (Greek numbers, Latin letters) one numbering in the English (the global rule: every note numbered and anchored in the text in the same edit). Proposed: one running series, the original mark in the note.
6. `kt-rules` Ἱερουσαλήμ and εἶς repairs: image-check before apply (OCR-DOUBTS).
7. `De temperantia et virtute` (1480 ff., about 65 columns) is a separate decision, not in this run.

## Stints proposed (two)
- **Stint 1 (Opus or Sonnet per the rubric): hs-001 – hs-005, the eight Sermones (≈6,300 Greek words).** One card (the style anchor: a homiletic register; first piece IV or VI), glossary (Θεοτόκος/Deipara, παρθενία, σφραγίς, ἑορτή, καθαρσίων, ὑπαπαντή). Heavy scripture overlay (the citations in the Greek are Septuagint; check LXX numbering against the Latin locators).
- **Stint 2: hs-006 – hs-007, the Martyrium (≈2,850 Greek words)**, narrative; the notes in two series need ruling 5 first.
