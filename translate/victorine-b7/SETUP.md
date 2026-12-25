# SETUP: B16, Hugh of St Victor, De arca Noe morali (11072, PL 176 cols 617-680D)

Setup agent (Sonnet 5.5), 2026-12-25. F = `translate/victorine-b7/`. Nothing translated, committed or deployed; no sub-agents; `htr/queue` untouched; no tesseract ran in more than one process at a time. `data/volumes.json` restored (md5 7507b16e98475490864d7f2f2ae7e671, checked before and after the real chunker run).

## 1. Numbers
- Work: prologue + four books with capitula lists; Bk I 4 chapters, Bk II 18, Bk III 15 (+ prologue), Bk IV 9; the work breaks off in IV ix at "Quam, etc." (680D).
- **24 chunks**, `--target 1300 --max 1600` (default 1200 left chunks ending on a bare head: 0006 and 0017 on a head, a 432-word chunk 0014; 1300 is the lowest target with no chunk ending on a bare head), 129 notes (all inline Scripture locators `[n:]`; Migne has no foot notes here), 249 column marks, **26,089 words by the chunk count (25,979 by the chunker's validation)**, brief's 25,596 is the CC count. The difference of +6 is the title (DE ARCA NOE MORALI. LIBRI IV.) patched in, plus the three lacuna words recovered.
- **Stints** (S20-S24, provisional): S20 0000-0004 6,289w; S21 0005-0009 5,611; S22 0010-0015 5,875; S23 0016-0021 5,418; S24 0022-0023 2,896 (SHORT, the end of the work; see STINTS.tsv).
- Chunk numbers in CHUNKS.tsv, STINTS.tsv, CENSUS.md (chunks as built), FLAGS-S*.tsv are FINAL.

## 2. Plate
- Control b54 = `bim1854v176.pdf` (1854 printing, K=1), the TEI follows it. Reprints u0176 K13, u176 K17, g05 K19 as voters only. 128 page images made (`raw/scans/victorine-b7/<copy>/c<odd>.png`). PAGE-MAP.tsv.
- Page structure: each plate page = 2 columns lettered A-D in the gutter; full-width bands carry pbs with no letter (0617, 0619, 0635, 0645, 0663). Odd pb orders are plate-correct and left alone: `0645` after `0646D`; `0663A`, `0664A` then `0663` band then `0663B`; `0635` band then 0635A-C, 0636A-C (no 0635D/0636D).
- **FIGURE: none.** No drawing, diagram or table of the ark on any of the 32 pages (all seen at overview, 617-626 whole-width). The text says Hugh drew one (*depinximus* 629D, 642D). `data/plate-figures/11072.tsv` NOT written (nothing to size). FOOT-INVENTORY.tsv: no foot notes, no asterisks, no Forte/al., no marginalia in print (the 1854 copy has library pen annotations at 619, 621 and a pen stroke at 662B; ignored).

## 3. Patches (`data/tei-patches/11072.json`, 18 patches, each find matched once, tested with the chunker)
1. Title: `<head>DE ARCA NOE MORALI.</head>` + `<head type="book-title">LIBRI IV.</head>` in a section of their own, 0617 anchor kept in front (model 11544; 11073).
2-4. "CAP. I." capitula-list head moved into the paragraph in Bks I, II, IV (III already so), as in 11073.
5. 0622C `so` -> `se`; 6. `libeurit` -> `libuerit` (0633C); 7. `cabitos` -> `cubitos` (0635C); 8. `ascendut.` -> `ascendunt.` (0640D); 9. `invisibli` -> `invisibili` (0641B); 10. `morituti` -> `morituri` (0643C); 11. `Quincunque` -> `Quicunque` (0648D); 12. `spiritulia` -> `spiritualia` (0660C).
13-18. Three LACUNA gaps filled from b54 + 3 reprints: 0673D `quod intus est`; 0676D `frequenter`; 0680C `praesens`; and the three stray `</LACUNA>` closers removed.
- All enlarged before patching (a past patch was wrong). Words added by patches: title 6, `intus` 1 (net -0 for the others), none lost.

### RULINGs (marked for the coordinator's yes/no)
- **RULING 1** Title as a plain head `DE ARCA NOE MORALI.` with `LIBRI IV.` as book-title (YES by 11544/11073 precedent).
- **RULING 2** NOT patched, Migne's own type on b54, crux for the stint: 0623D `sun.` (Duo seraphim duo sun.); 0633D `tempererare` (reprints temperare); 0646A head `trivus paradisis` (list `tribus`); 0648C head `savientiae` (list and text `sapientiae`); 0648C `simus agnoscimus` (reprints `simul`); 0662B `homo testamento` (reprints `novo`); 0672B `gentillum`; 0677C `teinpus`, `cuidem`; 0659D `circum spectionem`. Locators printed wrong by Migne: 0663C (Psal. CXVII, = Ps 118:32); 0680A (Matth. I, = Mt 11:29); 0651A (Psal. XXXVII, the words are Is 37:31); 0661A (II Reg. I for XI). Translator renders the sense and leaves a note.
- **RULING 3** Reprint-only readings (174 rows class V) are printing variants, listed not patched (e.g. 0634C `Haec` / `Hoc`, 0663B `regum` / `regnum`, 0663D `quot` / `quod`).
- **RULING 4** Chapter numbering as the plate: Bk I ch. I head is "CAP. PRIMUM. *Quae igitur sit differentia,* etc." (list gives the full title); CAP. II is split across chunks 0001-0002 (one chapter); `CAP IX.` in Bk II lacks the period on the plate too (not patched).
- **RULING 5** Last stint S24 short (2,896w) because the work ends there; alternative: fold Bk IV ch. VIII into S23.

## 4. Capitula list vs chapter heads (differences, the plate has them so)
- Bk I: list ch. I "Quae sit differentia inter amorem Dei et amorem mundi, et qualiter possimus ad amorem Dei pertingere, et domus ejus ac mansio effici" vs head "Quae igitur sit differentia, etc."; ch. II list "...dicatur inhabitatio, et Deus inhabitator" vs head "...inhabitatio Dei, et inhabitator Deus" (and "quod" added); chapter heads otherwise as list.
- Bk II: ii "ejusdem arcae" / "hujus arc ae"; vii "Quod columna ... erecta sit" / "De columna ... erecta"; x "De duobus quae sunt in ligno; et rursum de libro et ligno vitae" / "De duobus, quae sunt in ligno, et de libro, et ligno vitae"; xv, xvi list without "Item" (head has "Item"); xvii "tribus paradisis" / "trivus paradisis"; xviii list "vero ligno" / head "vero ligno vitae".
- Bk III: list viii "De roboratione ejus per charitatem" / head "De roboratione arboris sapientiae per charitatem"; ix "ejusdem" / "arboris sapientiae"; iii list "sapientiae" / head "savientiae"; x list "Quomodo arbor sapientiae frondescat per circumspectionem, et quae ad eum pertineant" / head without the clause; xi "Quomodo per disciplinam floreat" / "Quomodo floreat arbor sapientiae per disciplinam"; xii list "per virtutum" (not checked on the plate) / head "per virtutem"; xv "cibet" / "cibat". Chunk heads show Bk III ch. X twice (one chapter, split across chunks 0014-0015).
- Bk IV: i list "Ubi et ex quo aedificata sit arca, id est domus Dei" / "Ubi et ex quo aedificata domus Dei"; ix list "opera restaurationis et operationis humanae" / "opera restaurationis humanae"; ii and vii differ in commas.
- The chapter headings are `## ` heads, the capitula lists one paragraph each under `## Cujus haec sunt capitula`, the book heads `## LIBER ...`.

## 5. Flags (FLAGS.tsv, FLAGS-S<n>.tsv)
347 flags by the sweep (OCR of 3 reprints and b54 aligned against the TEI); **all 347 viewed as a b54 line crop (22 sheets)**; the reprint images were NOT viewed for them, except the zoom of the 12 patched sites and the lacunae. Classes: N (OCR noise) 158, V (reprint variant, b54 = TEI) 174, P (patched) 8 (+ the 3 lacunae and the title), M (b54's own fault, crux) 7 rows in FLAGS.tsv; FLAGS-S20..S24 list the cruxes and the printed wrong locators and the unchecked items below.

## 6. What was and was NOT compared (said plainly)
- Line by line by eye against b54, whole width: **cols 617-626D only** (pages 617, 619, 621, 623, 625), TEI vs three whole-width strips per page.
- Cols 627-680D: NOT compared line by line by eye. Covered by (a) the OCR differential of all four copies against the TEI, (b) all 347 flags viewed as b54 line crops, (c) the b54 overview pages. Words every copy shares with the TEI (and so are never flagged) are NOT checked on the plate: seen in reading but not verified: `tria [duo] millia` 0628D; `quatuor et semis unum` 0629A; `a avertice` 0631B; `Trininatis` 0631C; `spiritualibus spiritualibus spirituali` 0632C; `tringinta` (0628A-0630A; 4 hits). Listed in FLAGS-S20.
- **Negatives:** each flagged negative was viewed (5 neg1 flags, all noise); the negatives at large (non/nec/ne/nisi) not re-passed word by word.
- Punctuation not compared mark by mark. Italic/quotation bounds are the editor's (not checked).
- Scripture locators: all 129 printed locators run against the Vulgate by word overlap (65 ok, 34 weak, 26 low, 3 chapter?, 1 unparsed); I checked on the plate the 4 wrong ones above, `Colos. III` (ok, the unparsed one) ; Eccli. XX (printed; the words are Sir 20:32 and 41:17) NOT looked at on the plate; the other 59 weak/low rows are paraphrase and were not looked at on the plate.
- `plate-reads.json` / plate-gate not run. No coverage "full": the `coverage.json` entry for 11072 is "spot" (see its method text).
- Attribution from pages opened: ATTRIBUTION.md.

## 7. Census (CENSUS.md, CENSUS-SHARED.tsv)
(a) negatives per chunk; (c) Scripture collated; (d) shared runs 8+ with all Victorine TEI (Hugh 11052-11093, Richard 11526-11556, 106 runs in 26 pairs; 4 with the live sister 11073: two non-Scripture three-ways-of-considering formulas); (f) argument terms by book; (g) the ark by column beside R3 with agree/clash vs 11073 (five dwellings vs three; no colour scheme, no zona, no limbus here; both: 300x50x30 and a 30-cubit column); (h) the tree of wisdom, 15 steps; (i) which other works are live in English. The terms of Book III are fixed by their chapter heads: seminatio per timorem, rigatio per gratiam, putrefactio per dolorem, radicatio per fidem, germinatio per devotionem, ortus per compunctionem, incrementum per desiderium, roboratio per charitatem, viror per spem, frondescere per circumspectionem, florere per disciplinam, fructificare per virtutem, maturescere per patientiam et perseverantiam, carpi per mortem, cibari per contemplationem.
