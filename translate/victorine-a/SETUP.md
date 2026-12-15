# SETUP: Victorine tier A (A1-A6 letters, A8 Walter), 2026-12-14

Setup agent (Sonnet): no translation, no commits, no deploys, no API calls, no sub-agents. Every page of every work was read at the plate. `coverage.json` NOT written (coordinator). `mark-sentences.mjs` NOT run.

## 1. Text, chunks, spans

| id | idno | work | PL span | chunks | Latin words (chunker) | `[n:]` notes | marks |
|---|---|---|---|---|---|---|---|
| A1 | 11513 | Achard, *Epistolae* (2 letters) | 196.1381B-1382D | 1 | 409 | 0 | 6 |
| A2 | 11517 | Gilduin, *Epistolae* (2) | 196.1379A-1382A | 1 | 434 | 0 | 6 |
| A3 | 10826 | Auctor incertus (Gausselmus?), *Epistola* | 166.1335C-1338D | 1 | 985 | 0 | 10 |
| A4 | 11516 | Ervisius, *Epistolae* (13 items) | 196.1381D-1388D | 2 (1365 / 715) | 2,067 | 0 | 26 |
| A5 | 11518 | Guarinus, *Epistolae* (16) | 196.1387D-1398B | 3 (1076 / 1116 / 855) | 3,031 | 1 | 38 |
| A6 | 11525 | Odo, *Epistolae* (7) | 196.1399A-1418B | 7 (1226/350/903/1021/1215/1307/1055) | 7,071 | 36 | 72 |
| A8 | 11577 | Walter of St Victor, *Excerpta ex libris contra IV labyrinthos Franciae* | 199.1129A-1172A | 14 (1246,1438,1405,1540,1002,1473,1430,1343,1484,645,1533,1540,900,1245) | 18,116 | 120 | 173 |
| | | **Total** | | **29 chunks** | **32,113** | 157 | 331 |

(Alphabetic words, headings excluded, 31,346: that is RUN.md's 31.3K.) Validator OK on all seven; each printed "PLATE SPOT CHECK OWED" (no coverage recorded). `chunk-work.mjs` warned once: *unrecognized tags stripped: item* (A8). `data/volumes.json` md5 before and after = `788a2ae8186d166d71fc58701af403e2` (unchanged; a backup is in my scratch dir). A8 anchors are non-monotone (pbMonotonic false in works.json: see 8.4); the chunker accepted them.

Per-unit tables: `CROSSWALK.tsv` (45 rows: 16+13+2+2+1+7+4 letters/books), `CHUNKS.tsv` (29 chunks, stints, rounds), `FOOT-INVENTORY.tsv` (46 pages).

## 2. Witnesses and page maps

All maps calibrated at printed corner numbers at both ends and the middle, then verified on every page in range.

| vol | file (`raw/scans/…`) | map (PDF page = …) | our pages |
|---|---|---|---|
| PL196 | `pl196/patrologiaecurs104unkngoog.pdf` (880 pp, existing) | **(odd col + 41)/2** (p710 = 1379/1380) | 710-729 |
| PL166 | `pl166/patrologiaecurs11goog.pdf` (810 pp; downloaded this run; title "PATROLOGIAE LATINAE TOMUS CLXVI") | **(odd col + 15)/2** (p675 = 1335/1336) | 675-676 (677 boundary only) |
| PL199 | `pl199/patrologiaecurs145unkngoog.pdf` (621 pp; downloaded; 1855 Petit-Montrouge printing) | **(odd col + 39)/2** (p584 = 1129/1130) | 584-605 (583 boundary only) |
| PL199 (2nd copy) | `pl199/patrologiaecurs10unkngoog.pdf` (619 pp; downloaded; Garnier 1860 printing, cleaner scan, same line breaks) | **(odd col + 35)/2** (p584 = 1133/1134, so A8 = pp 582-603) | 582-603 |

**Second witnesses for the others (recorded, not downloaded):** Gallica PL166 `ark:/12148/bpt6k56967414` (IIIF recipe in CLAUDE.md; calibrate before use); Google Books ids PL166 `_hcRAAAAYAAJ`, PL196 `PcYUAAAAQAAJ`, PL199 `ygIRAAAAYAAJ` (others for 199 in volumes.json: r7nUAAAAMAAJ, XfYUAAAAQAAJ, VVgCSN7qQpQC, l55BAAAAcAAJ, 6alQUz3xTbYC).

**RULING 1: second witness.** A8 uses the `10unkngoog` copy as witness 2 for the whole range (already on disk). For PL196 the existing scan is the only on-disk witness and is physically poor: see section 4 and FOOT-INVENTORY.tsv (column 12). **Fetch Google `PcYUAAAAQAAJ` (or a Gallica PL196) before round 1 for the A1/A2/A4/A5/A6 pages marked YES**; mandatory for pp 712, 715, 721, 723.

## 3. Interleave: A1 / A2 / A4 / A5 (verified at the plate, pp 710-719)

- p710 (1379/1380): *Epitaphium Achardi* (not in the run) at top, then **Gilduin starts mid-page** (title block + I, II). Gilduin ends at the top of p711 right col (1382A, *Signum G. abbatis, etc.*).
- p711 (1381/1382): **Achard**, full-width title; letter I in the L col (1381B-D) then R col (1382B) continues into II (1382C-D). Both fit one chunk.
- p711 foot: **Ervisius** title is full-width; text starts at the foot of the L col (1381D) and the R col (1382D); TEI order `[1381D] ... [1382D] ... [1383A]` is right. Ends p714, 1388D (XIII Jonas).
- p714 foot: **Guarinus** title; starts 1387D (L), continues 1388D (R); ends p719 at 1398B (XVI).
- p719: Oudin's *Odo ... Notitia* begins full-width (not ours); tail over 1399 (p720). **Odo's letters start 1399A** (p720) after the title lines.
- No text of any other work is in the TEI of the seven. Missing anchors in A1/A2/A4/A5 (e.g. 1379C/D, 1380C/D, 1381B-D for A2) are bands that carry another work's text on the plate: not losses.

## 4. Apparatus (every page read)

**Forte conjectures / asterisk-letter notes / marginalia: none anywhere.** What exists:

1. **18 numbered editorial notes at the foot of the plate, none in the TEI (neither key nor note text).** One contiguous Migne/Martene sequence `(27)`-`(44)` in PL196 pp 710-719 (the series continues from the *Epitaphium*; `(27)` belongs to it and is not ours) plus `(1)` in PL166 p675. Keys sit in the text (`S. Quintini (28)`, `talis (33) in saeculo`). Full Latin of each, page and key position: FOOT-INVENTORY.tsv. Location: A3 (1); A2 (28)(29); A1 (30)(31); A4 (32); A5 (33)-(44). A6 and A8: **no foot notes**.
2. Inline citations already in the TEI as `[n:]`: A6 36 (Scripture locators), A8 120 (locators + 3 attributions), A5 1.
3. Printer's signatures (PATROL. CXCVI. 45 p725; PATROL. CXCIX. 37 p596) are not apparatus.

Size: 18 notes, under 600 Latin words in total. Several carry names, dates, and a Latin ID (A3 (1): the author *Gausselmus*).

**RULING 2: disposition of the 18 numbered notes** (E7 Floss-NOTAE precedent, `translate/eriugena-e7-praedestinatione/SETUP.md`): they are editor's notes saying something, not Forte conjectures, so they are **recovered from the plate** (never inferred), keyed in the Latin with the printed number, and translated as `[nt:]` notes keyed to the same number in the English. Numbered `[cn:]` Latin-only notes stay Latin-only per CLAUDE.md; these are not that class. The sequence `(28)`-`(44)` with no gap is a completeness detector. Stints S1 and S2 carry them; **a re-chunk is owed after recovery** (8, item 9). Recovery requires witness 2 for the YES pages (p715 (33) numeral and line starts, p716 (36) line ends, p718 right-edge line ends).

## 5. Crosswalk

`CROSSWALK.tsv`. Letters: A1 I Achard to Henry II re Richard of Ely (198 w) and II to A., bp of Lisieux (181 w); A2 I to the bp of Beauvais (94) and II *Litterae ... de ecclesia S. Petri de Monte Letherico* (305); A3 one letter, G(?) to A., prior of St Victor Marseille, on the exhumed dead and the reverence due the writer (959); A4 13 items of which 12 are letters TO Ervisius and I is a narrative notice (VI = Alexander III stub, 27 w); A5 16 items (II, III, V, XIV, XV incipit-only stubs with "Vide in Alexandro III / Coelestino III"; XIII to Alexander & Th., 385 w, longest); A6 seven letters 348-1258 w, all by "frater ODO" to anonymous brethren (I-II, IV, V, VII addressed Fratri R./N./R./R./F.; III and VI no salutation). A8: Lib I (1129A-1132B; 1,173 w), Lib II (1131-1144D; 5,200), Lib III (1143-1160B; 6,058), Lib IV (1159-1172A; 5,014); each book = Bulaeus's introduction + capitula list (18 / 8 / 15 / 26-printed) + excerpts; HAERESIS/CATHOLICA dialogue and Lombard/Peter labels run through II-IV.

## 6. Stint plan (`CHUNKS.tsv`)

Opus stints, max 3 concurrent (rule 5), each its own scratch dir, plate render `pdftoppm -f <p> -l <p> -r 300 -png <explicit pdf>` (a glob fails when two PDFs sit in one dir). Round 1 = three concurrent; round 2 = three.

| stint | round | chunks | Latin w | PDF pages (PL196 / PL166 / PL199) | apparatus load |
|---|---|---|---|---|---|
| S1 | 1 | A1 + A2 + A3 + A4 (0000, 0001) | 3,913 | 196: 710-714; 166: 675-676 | (28)-(32), (1) = 6 notes; 4 works, 5 chunks; letters only |
| S2 | 1 | A5 (3 chunks) + A6 0000, 0001 | 4,623 | 196: 714-722 | (33)-(44) = 12 notes (A5 is the heaviest-annotated work); A6 letters I-II: 36-note locator set begins |
| S4 | 1 | A8 0000-0004 (Lib I + II start) | 6,631 | 199: 584-591 (10unk 582-589) | no foot notes; dialogue labels, quotation nesting, **the garbled Lib I capitula list** |
| S3 | 2 | A6 0002-0006 | 5,501 | 196: 722-729 | none; `[n:]` Scripture; uses the S2 TERMS table |
| S5 | 2 | A8 0005-0009 (Lib III) | 6,375 | 199: 591-599 | none; verse at p597 |
| S6 | 2 | A8 0010-0013 (Lib IV) | 5,218 | 199: 599-605 | none; **the garbled Lib IV capitula list**, bracket [abs]/[ad] |

Why this split: the brief wants ≈5 chunks and A1-A6 may share stints; A6 splits between S2 and S3 to keep A8 (the dense, differently-vocabularied text, with its own brief) separate. S1+S2 together own all 18 numbered notes. A8 stints should carry the one TERMS table (persona/natura/aliquid/assumptus) from S4 forward to S5 and S6 (round 2). **RULING 3: S4 goes first in round 1 (not last)** so its TERMS fix the A8 vocabulary before S5/S6.

## 7. Burn estimate

Runbook measured rates: ≈111K tokens per 1,000 Latin words (Boethius tier C), ≈150K for short dense-note works, E7 stated ≈125K, PL122 John measured ≈85K. 32.1K words:

| piece | words | rate | all-in |
|---|---|---|---|
| A1-A5 (letters + 18 notes; plate-recovery heavy; weakest PL196 scan) | 7.9K | 150K | ≈1.2M |
| A6 (no notes; 36 locators) | 7.1K | 110-125K | ≈0.8-0.9M |
| A8 (quotation nesting, dialogue, heavy terms) | 18.1K | 125-140K | ≈2.3-2.5M |
| **Total** | 32.1K | | **≈4.3-4.6M** (range 3.5M if all at the low rate to 4.8M) |

Includes translate, blind read, harmonise, plate-gate; excludes the coordinator's TEI patching and re-chunk. RUN.md's guess (3.5-4.7M) holds. **This setup run: ≈0.5M tokens** (plate-reading 45 pages at 100-300 dpi, three PDF downloads, tools).

## 8. Flags and RULINGs (TEI-vs-plate)

1. **Title blocks missing from the TEI (all seven works).** The TEI begins at the first letter/book. Plate titles: A1 *EPISTOLAE ACHARDI ABBATIS POSTMODUM ABRINCENSIS EPISCOPI*; A2 *EPISTOLAE GILDUINI ABATIS*; A3 *ANNO DOMINI MCXXX / EPISTOLA G. ABBATIS ad A. PRIOREM S. VICTORIS MASSILIENSIS / Arguit Massilienses fratres quod mortuum extumulaverint, queriturque quod debitam sibi non impendant reverentiam. / (Ex archivis S. Victoris eruit D. Furnerius, edidit D. Martene, ampliss. Collect. t. I, col. 691.)* (TEI head = *Epistola*); A4 *EPISTOLAE ERVISII ABBATIS*; A5 *EPISTOLAE GUARINI ABBATIS*; A6 *ODONIS EPISTOLAE DE OBSERVANTIA CANONICAE PROFESSIONIS RECTE PRAESTANDA. (Ex domni Lucae d'Achery Spicilegio, edit. nov. tom. III, p. 529.)*; A8 *EXCERPTA EX LIBRIS GUALTERI DE S. VICTORE CONTRA QUARTUOR LABYRINTHOS FRANCIAE. (Historia Universitatis Parisiensis, auctore Caesare Egassio Bulaeo (Dubouley); Parisiis 1665-1673, 6 vol. in-fol., tom II, p. 629-660.)*. **RULING 4:** patch the TEI with the plate blocks (E13 banner convention) before re-chunk; the A3 description line and source lines are the plate's, keep.
2. **A8 capitula lists garbled (Lib I and Lib IV).** Lib I: item "6. De illo qui dicit quod Christus non est aliquid" displaced before 1-5; items 7-12 merged in one paragraph after `[1129C]`; item 14 italics `« humanitatis nihil est.* »`. Lib IV: items 24, 12, 4 first as fragments, then 1-3, then 5-11 and 13-23 merged after `[1159C]`/`[1159D]`/`[1160B]`; the plate lists 1-26 (25-26 at the top of the right col) though Bulaeus says *decem et octo sunt capita*. **RULING 5:** patch both lists to plate order before chunking (`CHUNKS` for 0000 and 0010 change); keep the 18-vs-26 discrepancy as printed and say so in a crux. Lib II (8) and Lib III (15) lists are in order.
3. **A8 duplicate/bare anchors.** The first `1130C` (after *locutionum « Deus*) is **1130B** on the plate; duplicates `1143D`, `1144D`, `1159B`, `1160B`, `1160C`; bare `1131`, `1143`, `1159` on the full-width book headings; out-of-order run `1144D, 1143, 1143D, 1144D, 1145A` at the Lib II/III break. Missing: 1129D, 1130B, 1130D, 1131C, 1132C, 1160D, 1171B-D (plate prints no B-D letters after text ends at 1172A/B). **RULING 6:** fix 1130C→1130B at TEI patch; leave the book-heading anchors alone (the chunker accepts them), note in `coverage.json` that A8 monotonicity is by design; the stint reports each missing mark it cannot see on the plate as "plate prints none".
4. **A6 final anchor** is 1418B in TEI but the closing *Vale, et ora pro me* is at the foot of 1418 (band D); 1399C/D, 1400C/D, 1417C/D absent (the plate prints A, B only; Odo's text begins mid-page). No loss.
5. **A8 p597 verse/stray word**: `« Constat ergo ex praemissis illam quae *Primam* / *Nec similem visa est nec habere sequentem,*` (the floating *Primam* is on the plate; TEI as printed). Stint checks p597, no change.
6. **Editorial brackets (Pattern 19, not ours):** A4 `[Ervisium]`, A6 `[obliviscitur]` and `[ad]`, A8 `[abs]` (p603) and `[ad]` (p604); inline `(C. 2.)`, `(C. 13.)`, `(C. 14.)`, `(C. 15.)` chapter pointers. Quotation marks: « 138 vs » 58 (paragraph-opening convention); keep.
7. **Stubs.** A4 VI (27 w) and A5 II, III, V, XIV, XV are incipit-only with *Vide in Alexandro III ...* cross-references (Migne text, in TEI); translate the stub and the cross-reference.
8. **A3 attribution.** RUN.md's flag stands: Gausselmus is St Victor of **Marseille**, not Paris (plate title: *S. Victoris Massiliensis*; foot note (1) says *abbas ... Massiliensi*). **RULING 7: keep A3 in the run** (the Latin is in the Parisian-Victorine volume's adjacent PL166 section only by Migne's placement; the reader gets an honest note); Wilson may drop it, a 985-word saving of about 0.1M tokens.
9. **Re-chunk owed: YES.** Owed after (a) the title-block patches, (b) the two capitula-list patches and 1130B, (c) recovered numbered notes added to the TEI. Then the coordinator runs `mark-sentences.mjs`. I did not.
10. **Adjacent Notitiae not in the run (RULING 8: out).** Fabricius/Mansi *Gualterus ... Notitia* (PL199 p583, 1128, with its own note (1)); Oudin's *Odo ... Notitia* (PL196 pp719-720); *Godefridus S. Victoris Notitia et Fragmenta* (11515, p729); the *Epitaphium Achardi* (p710) with note (27). The works' bylines in the TEI say "Gualterus S. Victoris Parisiensis" for A8: **RULING 9:** the English title page names Bulaeus as the excerpter (the Latin heading says so) and Walter as the author excerpted.
11. **Plate legibility.** PL196 (the only copy): right-edge clipping on 710, 712, 714, 716, 722, 724, 726, 728; left-edge clipping on 711, 713, 715 (2-8 letters per line, heavy), 717, 719, 721 (heavy), 723 (2-5 letters), 725, 727, 729; black bar down the right edge of 718 and 720; **p712 1-bit blown-out in the lower half of both columns** (worst page). PL199 145unk: 1-bit binarised ink-bloom throughout, legible; black streak at the right edge of 589, 597, 603. PL166 clean. Plate wins over TEI; a clipped word is not conjectured (hard rule: no `[sic:]`/`[var:]` on unread text); the stint checks witness 2 and, failing that, flags in cruces.
12. **Heads.** **RULING 10:** letter heads follow the plate numerals as `## LETTER I.` (A1-A5; Latin *I.* with Migne's italic argument line translated), `## LETTER I.` for A6 (plate: EPISTOLA PRIMA, II, ...); A8 `## BOOK ONE ... FOUR` with the plate's *EX LIBRO PRIMO*; the Latin headings are kept as the Latin side of the pair.
13. **Terminology.** Cited rulings in `GLOSSARY.md`: `translation-style.md` ~L431 (*substantia / persona* = substance / person, *Verbum* = the Word, *intellectus*, *virtus*), `src/english/11535/CONVENTIONS.md` (*mens / animus / anima / spiritus*, *simultas* = pretense), `src/english/11550/cruces.md` (searched; rules nothing here). **RULING 11:** *aliquid* kept "something" throughout A8 (the heresy-question's technical word), *assumptus* "assumed", HAERESIS/CATHOLICA labels kept.
14. **Two Scripture-locator misprint candidates in A6** (Ep V `Eccle. I, 28` for Eccl 1:18; Ep VI `Hebr. X, 13` for Heb 10:31): plate = TEI; render the printed locator, add `[sic:]` only after the plate is read at 300 dpi in round 1.
15. **Badge default** (RUN.md): "New English translation", unchanged. **Notes I did not verify:** the Martene attribution of the (28)-(44) notes (inferred from the text *edidimus ... Anecdotorum* and the A3 heading *edidit D. Martene*); the Ovid and Sedulius identifications in CENSUS.md are from memory.

## 9. What I touched

- `raw/scans/pl166/patrologiaecurs11goog.pdf`, `raw/scans/pl199/patrologiaecurs145unkngoog.pdf`, `raw/scans/pl199/patrologiaecurs10unkngoog.pdf`: **new**.
- `src/latin/{11513,11517,10826,11516,11518,11525,11577}/`: **new** (chunks + manifest.json), by `chunk-work.mjs`.
- `translate/victorine-a/`: this file, `CROSSWALK.tsv`, `CHUNKS.tsv`, `FOOT-INVENTORY.tsv`, `CENSUS.md`, `GLOSSARY.md`: new.
- `data/volumes.json`: not changed (md5 verified).
- Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-setup/` (page renders, `notes.tsv`, tools).
- Not touched: `coverage.json`, any TEI, `works.json`, `mark-sentences.mjs`, git.
