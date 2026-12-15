# PREP: Victorine tier A (A1-A6, A8), 2026-12-14

Prep agent (Sonnet): no translation, no commits, no deploys, no API calls, no sub-agents. Governs: RUN.md "Coordinator rulings on SETUP § 8". Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-prep/` (renders, OCR locators, backups of everything touched).

## 1. Google second witness for PL196 (`PcYUAAAAQAAJ`): ONLY TWO PAGES AVAILABLE

Signed-src recipe run per page (fresh cookie jar, click3, signed src with jar + Referer, 1.5 s apart). **Fetched: PA1379 (corners 1379/1380) and PA1381 (corners 1381/1382)**, 575 px, legible, in `raw/scans/pl196/google/`.
**Refused / not served: PA1383, 1385, 1387, 1389, 1391, 1393, 1395, 1397, 1399, 1401, 1403, 1405, 1407, 1409, 1411, 1413, 1415, 1417, 1419** (19 pages). The click3 JSON for these returns only the neighbouring viewable pages (PA1379/PA1381, or random low pages for 1399+) with no `src` for the requested one: this Google copy is a limited-preview volume and only those two pages are viewable. Not scraped another way (the volume has no other Google id in `data/volumes.json`).
Consequence: **PL196 pp 712-729 have the archive copy only**. The clipped foot notes of A5 (33), (35)-(38) could not be completed from a second witness (below). A Gallica PL196 copy or an HathiTrust/Michigan copy (CLAUDE.md "Gallica" / `data/briefs/PL122-WITNESSES.md`) is the only remaining door; it has not been looked for.

## 2. The 18 numbered foot notes (layer `fn`, key = the printed number)

Recovered at 300 dpi, full page width, corners read first, 600 dpi re-read where a glyph was in doubt. Sequence **(28)-(44) complete, no gap**; (27) belongs to the Epitaphium (not ours); (1) on PL166 p675. All 18 injected (`[fn: n | …]` in the Latin chunks, 18/18). TSVs: `data/plate-notes/{11517,11513,10826,11516,11518}.tsv`. Notes are written in the TEI's orthography (ae/oe digraphs spelled out, as 9179). `…` = letters lost to the scan edge, not guessed.

| work | note | key position (our Latin) | plate / witness | legibility |
|---|---|---|---|---|
| A3 10826 | (1) Gausselmus | `peccator G. (1)` | PL166 p675 | clean |
| A2 11517 | (28) | `S. Quintini (28)` | p710 + Google PA1379 | complete (Google settles the ink-bloomed foot) |
| A2 | (29) | `de Longo Ponte (29) assignata est` | p710 + Google PA1379 | complete (archive R foot clipped, Google whole) |
| A1 11513 | (30) | `A. (30) coenobii` | p711 + Google PA1381 | complete |
| A1 | (31) | `reverentia A. (31) episcopo Lexoviensi` | p711 + Google PA1381 | complete |
| A4 11516 | (32) | `frater R. (32) pauperum S. Evurtii` | p713 | complete |
| A5 11518 | (33) | `talia dimisistis (33) in saeculo` | p715 | **⚑ one word lost** (`fuisse … ortum`); the printed numeral is clipped (taken from the sequence) |
| A5 | (34) | `frater GILDUINUS Fontis Joannis (34)` | p715 | `Cis…sis` (L-edge clip, 3 letters of the word lost, line-break completion not written in); `de Cur-|tenaio` = Curtenaio (the setup inventory's "Cur[...]tenaio" was a hyphen); plate reads `dynastis`, not setup's `dynasta`; no full stop after Bituricensis |
| A5 | (35) | `Hugonis (35) archiepiscopus` | p716 | **⚑ tome numeral after `tom.` unreadable** (tops of strokes only at 600 dpi): `tom. … Anecdotorum` |
| A5 | (36) | `abbatis Arwasiae (36) ad tenendum` | p716 | **⚑ R edge clipped, no 2nd witness**: `Aridagamantia, …`, `elogi…`, `bes apud` (line start), `Occi…` |
| A5 | (37) | `HUGO PETRI LEONIS (37), Dei gratia. S. Angeli` | p717 | **⚑ L edge clipped**: `dia…us cardinalis`, `Anglia …cotia legatus` |
| A5 | (38) | `BERNARDUS (38) Dei gratia Portuensis` | p717 | **⚑ L edge clipped**: `creatus …ugenio III`, `tran…s ab Adriano IV` |
| A5 | (39) | `JOANNES Neapolitanus (39) indignus presbyter` | p717 | complete |
| A5 | (40) | `Th. (40) tituli S. Vitalis` | p718 | complete |
| A5 | (41) | `ut negotia (41)` | p718 | complete (plate prints a full stop after the key, TEI none: candidate) |
| A5 | (42) | `COELESTINO (42) Dei gratia` | p718 | complete |
| A5 | (43) | `inhoneste (43) tractando` | p719 | complete |
| A5 | (44) | `consummare velitis (44)` | p719 | complete; 4 ink-blotted spots read through the blot (pacem, Grandimontenses, videntur, Innocentii) |

**Open for the S2 stint (A5):** re-read (33), (35), (36), (37), (38) at the plate and carry every `…` into the English as such (or a crux); a second witness would close them. Every other note is complete and exact. The notes' English is `[nt:]` per RULING 2.

## 3. TEI patches (`data/tei-patches/<idno>.json`, every find unique, applied by `chunk-work.mjs`: all applied)

| idno | patches | what |
|---|---|---|
| 11513 | 1 | RULING 4 title: EPISTOLAE ACHARDI ABBATIS / POSTMODUM / ABRINCENSIS EPISCOPI (three book-title heads) |
| 11517 | 1 | title EPISTOLAE GILDUINI ABBATIS (⚑ see candidate 1) |
| 10826 | 1 | title: ANNO DOMINI MCXXX / EPISTOLA G. ABBATIS / AD / A. PRIOREM S. VICTORIS MASSILIENSIS / italic argument line / source line (Furnerius, Martene, Collect. t. I, col. 691); TEI head `Epistola` kept |
| 11516 | 1 | title EPISTOLAE ERVISII ABBATIS |
| 11518 | 1 | title EPISTOLAE GUARINI ABBATIS |
| 11525 | 1 | title ODONIS EPISTOLAE / DE OBSERVANTIA CANONICAE PROFESSIONIS RECTE PRAESTANDA. / source line (d'Achery Spicilegio, tom. III, p. 529) |
| 11577 | 10 | RULING 4 title block (EXCERPTA / EX LIBRIS GUALTERI DE S. VICTORE / CONTRA / QUARTUOR LABYRINTHOS FRANCIAE. / Historia Universitatis source line, Bulaeus, **Duboulay**); RULING 6 first 1130C -> 1130B; RULING 5 Lib I capitula (3 patches) and Lib IV capitula (5 patches) reordered to 1-18 / 1-26 with the tails (item 6, 4, 12, 24) rejoined to their first lines and every anchor (1129C, 1159C, 1159D, 1160B) kept on its words |

Markup convention: `<head type="book-title">` per printed line (E7/E13). For A3, A6 and A8 the argument/source lines are also book-title heads: they stand above the first text head on the plate and a leading `<p>` before the first head would break the unit/incipit logic. This is a markup proposal; the chunk shows them as plain lines above the `##` head (A1 chunk 0000, A8 chunk 0000 inspected). A8's 18-vs-26 discrepancy is kept as printed (Lib IV: *decem et octo* + 26 items).

## 4. Candidates (TEI or plate differences met; NOT patched, the stints collate)

1. **A2 banner ABATIS / ABBATIS (two printings).** Archive p710 prints `EPISTOLAE GILDUINI . ABATIS` (single B, stray dot, ink-damaged line); Google PA1379 prints `ABBATIS.`. Patched as ABBATIS (Google reading, same word as the other titles); the archive reading is a plate variant for the cruces, NO `[sic:]`. SETUP § 8.1 quoted the archive reading.
2. **A6 source line, `Spicilegio`.** The archive plate prints `Spteilegio` at 600 dpi (two worn sorts); written Spicilegio in the patch; single copy; a crux, no `[sic:]`.
3. **Titles' full stops.** Google PA1379/PA1381 print a full stop after ABBATIS / EPISCOPI (A1, A2, A4 titles), the archive copy none. Archive followed (no stop). Two printings.
4. **A8 second `1160C` should be `1160D`** (plate: band D beside `homo; vel, Christus et Petrus sunt homines`). SETUP § 8.3 lists 1160D as missing; RULING 6 covers only 1130B, so not patched. The stint S6 reports it ("plate prints D here").
5. **A5 (41)**: the plate prints `ut negotia (41). Ecclesiae vestrae, etc.`; the TEI has `ut negotia Ecclesiae vestrae, etc.` (no full stop after the key).
6. **A8 Lib I item 14**: the plate sets the closing « » italic (`« humanitatis nihil est. »` all in italic); the TEI has `» ` outside the `<hi>` (SETUP flag, unchanged).
7. **FOOT-INVENTORY.tsv corrections**: (34) `dynastis` not `dynasta`; `Cur-|tenaio` is one word split at the line end; (33)'s clipped line 2 is ONE word, not "e ortum".
8. **A1 Google comparison not done** (only the foot notes and titles were read); a full collation of A1/A2 against PA1379/1381 is the stint's, since both pages are now on disk.

## 5. Re-chunk, stamp, counts

`data/volumes.json` md5 before and after = `788a2ae8186d166d71fc58701af403e2` (backup in scratch). All patches applied, validators OK, **18/18 `[fn:` markers in the Latin chunks = 18 TSV rows**.

| idno | chunks | words | notes | paragraphs | sentences |
|---|---|---|---|---|---|
| 11513 A1 | 1 | 417 | 2 | 8 | 22 |
| 11517 A2 | 1 | 439 | 2 | 6 | 20 |
| 10826 A3 | 1 | 1,027 | 1 | 8 | 33 |
| 11516 A4 | 2 | 1,368 / 715 | 1 | 43 | 105 |
| 11518 A5 | 3 | 1,079 / 1,116 / 855 | 12 | 37 | 110 |
| 11525 A6 | 7 | 1,245 / 350 / 903 / 1,021 / 1,215 / 1,307 / 1,055 | 0 | 53 | 359 |
| 11577 A8 | 14 | 1,280 (0000) … 1,553 (0010) | 0 | 177 | 928 |

Chunk boundaries did **not** move (same colFirst/colLast per chunk, same stint assignment); only `latin_words` in `CHUNKS.tsv` changed (A1 417, A2 439, A3 1,027, A4 0000 1,368, A5 0000 1,079, A6 0000 1,245, A8 0000 1,280, A8 0010 1,553: the title blocks and the repaired capitula). S1 = A1-A4, S2 = A5 + A6 0000-0001, S3 = A6 0002-0006, S4 = A8 0000-0004, S5 = A8 0005-0009, S6 = A8 0010-0013 stand.
`coverage.json`: seven entries added as pure text insertion after the 9179 entry (diff = additions only), coverage `full`, method text names SETUP.md and this prep; A6 and A8 have no notes (notes_recovered 0).

## 6. ⚠ TOOLING GAP for the coordinator (before any ship, not before translating)

RULING 2 wants layer `fn` with NUMERIC keys, but the pipeline knew `fn` only as Floss's raised LETTERS.
- **Edited here (backward-compatible regex widening, backups in scratch):** `scripts/inject-plate-notes.mjs` (fn key check and `markerFnFor` accept digits) and `scripts/verify-english.mjs` (line 219, the `[fn:]` form check accepts digits). Existing letter-keyed works take the same path.
- **NOT touched, needs a ruling:** `scripts/build-work-page.mjs` ~L307 renders `[fn: ([a-z]+|\*) | …]` with the label **"Floss, notae"**. A numeric key will not match it (raw brackets reach the page; `scan-raw-markers.mjs` will catch it), and the label would be wrong anyway: these are the editors' (Martene's) notes, not Floss's. It needs its own label/class ("Martène, notes" or neutral "Editors' note") and the digits in its regex. Also check `scripts/index-work.mjs` L155 (`inSeq` counts `fn` generally, probably fine), the sequence pairing `[fn:]` with `[nt:]` in `verify-english.mjs` L100, and `preflight.mjs`.
- The sequence check in the injector covers layer `cn` only; the 28-44 completeness was checked by hand (and above).

## 7. Files touched

New: `raw/scans/pl196/google/PA1379.png`, `PA1381.png`; `data/plate-notes/{10826,11513,11516,11517,11518}.tsv`; `data/tei-patches/{10826,11513,11516,11517,11518,11525,11577}.json`; this file.
Changed: `data/plate-notes/coverage.json` (7 entries added, pure addition); `src/latin/{11513,11517,10826,11516,11518,11525,11577}/` (re-chunked, injected, stamped; `manifest.json` updated); `translate/victorine-a/CHUNKS.tsv` (word counts only); `scripts/inject-plate-notes.mjs`, `scripts/verify-english.mjs` (one regex each).
Not touched: `data/volumes.json`, any TEI, `works.json`, `build-work-page.mjs`, git.
