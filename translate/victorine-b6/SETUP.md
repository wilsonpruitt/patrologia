# SETUP: Victorine bundle B15, Richard of St Victor, *Benjamin minor* (11528, PL 196 cols 1A-64A), 2026-12-25

Nothing translated, committed, pushed or deployed; no API used; no sub-agents; `htr/queue` and every other work untouched. `data/volumes.json` md5 `7507b16e98475490864d7f2f2ae7e671` before and after (chunker run, then restored from the scratchpad backup; chunks NOT stamped). The only shared file edited is `data/plate-notes/coverage.json` (the 11528 entry, appended; JSON re-parsed). Tables here: `PAGE-MAP.tsv`, `FOOT-INVENTORY.tsv`, `FLAGS.tsv`, `FLAGS-S16..S19.tsv`, `CHUNKS.tsv`, `STINTS.tsv`, `CENSUS.md`, `CENSUS-SHARED.tsv`, `ATTRIBUTION.md`; the patches are `data/tei-patches/11528.json`.

## 1. The text and the plate

- 87 chapters, 32 plate pages (cols 1-64), 248 column marks 0001A-0064A, 124 inline `<note>` Scripture citations. The work is the whole of its text on those pages; col 64B-D begins *Benjamin major* (not ours, nothing of ours missing).
- No capitula list: each chapter carries its own italic rubric under CAPUT n. The chunk heads are those rubrics.
- Page map, CALIBRATED FRESHLY (PAGE-MAP.tsv): PDF page = (odd col + 43)/2 on s262 (col 1 = p22, the title page that also carries cols 1/2), (odd col + 45)/2 on u0196, (odd col + 41)/2 on g104 and cur; corners read at cols 1, 33, 63 on all four copies. Inside the volume s262 is (odd col + 127)/2, so the map shifts by 84 pages; do not reuse b4's formula here.
- Foot notes: NONE on any of the 32 pages (no numbered notes, asterisks, letters, *Forte*, *al.*), no Hebrew, no tables, no figures. One inline Greek phrase (gnothi seauton) at 0056A, plate and TEI agree. So no `data/plate-notes/11528.tsv`, no `data/plate-figures/11528.tsv`; `coverage.json` 11528 = `"full"` (every page viewed; see its method line).
- Reader's pencil marks on s262 and a Google "Digitized by" watermark are not Migne's.

## 2. What was compared, and what was not (said plainly)

- ALL 32 pages of s262 (cols 1-64, every column A-D) were compared WORD BY WORD AND LETTER BY LETTER with our TEI by eye, in three whole-width strips per page at 300 dpi. Not compared mark by mark: punctuation, italics and the printer's marks (words and letters were compared, punctuation only where it changed the sense). The reprints were not read line by line: they were viewed on the 259 flagged spots.
- Flags: 259 raised by the sweep (OCR of the three reprints against our TEI; 24,496 tokens), 259 VIEWED on the page images (4 copies per flag, contact sheets); 207 noise, 48 reprint-only variants (s262 = ours; kept, listed in FLAGS.tsv), 4 patched (F096, F153, F200, F258); the eye pass adds 5 further patched readings (X01, X03, X04, X05, X06), one Migne head fault (X07), the s262-only Quoa head (X08) and 12 open cruces (X09-X16, X20-X23, listed in FLAGS.tsv rows with class open). 
- Enlargement before patching: 0033D, 0046B, 0048B, 0059C, 0062D, 0027A, 0058C, 0009D, 0014A were enlarged; the patches rest on the enlarged letters.
- The title block, the one place where the TEI lacks plate text, is patched (RULING 1).
- Not done: no whole-text line-by-line reading of u0196, g104 or cur (flagged spots only); no tesseract on s262 beyond the sweep OCR; no detector for small type run (a visual page-by-page check stands in, see FOOT-INVENTORY).

## 3. Patches (`data/tei-patches/11528.json`, 10 patches, each `find` tested to match exactly once, applied by the chunker: "applied 10 TEI patch(es)")

1. 0001A title block (see RULING 1): + OPERUM PARS PRIMA / EXEGETICA / DE PRAEPARATIONE ANIMI AD CONTEMPLATIONEM / LIBER DICTUS / BENJAMIN MINOR (13 words added, none lost).
2. 0020D `hilareseat` -> `hilarescat`. 3. 0020D `sanc quam` -> `sane quam`. 4. 0033D `deliciunt` -> `dejiciunt` (s262 de-/jiciunt, enlarged; the three reprints print deliciunt, a non-word here; s262 decides: RULING 4). 5. 0034A `cognosciutr` -> `cognoscitur`. 6. 0039A `soevientes` -> `saevientes`. 7. 0046B `ut eum timor` -> `ut cum timor` (all four copies print cum; enlarged). 8. 0048A/B `Prius non oportet` -> `Prius nos oportet`. 9. 0048B `aquierere` -> `aquicrere` (the plate's letters, line break aquic-/rere; Migne's misprint for acquirere kept, crux). 10. 0062D `meditatie` -> `meditatio` (reprints; s262's worn sort reads meditatic).

Net words: +13 (title), -0; no negative touched; every other change is one letter.

## 4. Chunks and stints

- `chunk-work.mjs 11528` with the DEFAULT target 1200 (max 1600): 23 chunks (0000-0022), 24,725 words as counted by the chunker with heads, sizes 290-1,243, every cut between chapters, no chunk begins or ends on a bare head (default needed no adjustment), "validation OK: 248 column marks, 124 notes, 24628 words conserved". The last chunk (0022, 290 words) is short because the work ends mid-chunk, as it must.
- Stints (STINTS.tsv; numbered S16-S19 as the next free numbers after b4's S13-S15; renumber if another setup took them): S16 chunks 0000-0004, 5,774 words; S17 0005-0010, 6,496; S18 0011-0015, 5,656; S19 0016-0022, 6,799.
- RULING 6: S19 is 6,799 words, 4.6% over the 6,500 cap. Every alternative cut (S17 = 0005-0009, S18 = 0010-0014 ...) leaves a tail stint of about 2,300 words or puts another stint over the cap; four stints with one 4.6% over was judged the best.
- All tables use the FINAL chunk numbers.

## 5. RULINGs

- RULING 1 (title): the plate sets a full-width block above CAPUT PRIMUM that the TEI lacks. The patch makes DE PRAEPARATIONE ANIMI AD CONTEMPLATIONEM the plain `<head>` of a section of its own and the other four lines `<head type="book-title">`. The chunker emits the book-title lines ABOVE the first `## ` head (in the order OPERUM PARS PRIMA, EXEGETICA, LIBER DICTUS, BENJAMIN MINOR), which the page builder returns as `preamble`; the plate prints DE PRAEPARATIONE ... between EXEGETICA and LIBER DICTUS, so the printed order is not kept (the chunker's rule). The title section holds no text of its own (an empty paragraph).
- RULING 2 (reprint-only variants): 48 flagged readings (plus the Quoa/Quod head) where u0196, g104 and cur agree against s262 = ours are kept, listed in FLAGS.tsv with the reprint reading, not patched, not marked.
- RULING 3 (Migne's own type): not patched, to the stints as cruces in FLAGS-S16..S19.tsv: 0025A *in necessitates pauperum*; 0025D *spiritualibus solis; illa dulcedo*; 0035A *tam sero Lia concipiat, vel pariat*; 0039A *irati sunt vade*; 0040B *Erratuum*; 0048B *aquicrere*; 0053A *ad illud se non quidem, isse*; head 0036C CAPUL L. (ours reads CAPUT); head 0059C Quoa on s262 (ours Quod, the reprints); printed locators (0009D Gen. xxix for xxx, 0014A Mich. i for ii, 0027A I Cor. xii for II Cor., 0058C Matth. xi for xvii, 0048C Prov. xxi). No `[sic:]` or `[var:]` without the stint's own plate read of that column (hard rule 8a).
- RULING 4 (0033D): s262 prints de-/jiciunt and the reprints deliciunt (l for j); s262 decides and the sense (dejiciunt) agrees, so the patch follows s262. A stint that reads the column and sees otherwise may revert it.
- RULING 5 (chunk size): default target, no change (see section 4).
- RULING 6: S19 over the cap, see section 4.
- RULING 7 (coverage): `"full"`, not `"spot"`, because every page was viewed, with no note on any.

## 6. CENSUS (CENSUS.md)

(a) negatives per chunk (614 in all: non 376, nisi 81, nec 60, nullus 31, nunquam 27, nihil 20, ne 14, neque 3, haud 2); (b) love words by column; (c) every one of the 124 Scripture citations collated with the Clementine Vulgate (66 ok, 35 weak, 22 low, 1 chapter?; all 58 non-ok rows read by hand, 8 with a wrong or loose printed locator listed); (d) shared runs of 8+ words with all other Victorine TEI (129 runs; CENSUS-SHARED.tsv, with a column for whether the other work has a `src/english` directory, 52 of 129 do; the longest is 19 words, an *Emitte lucem tuam* run at 0055B shared with 11541, none is a long borrowing); (e) the persons table (every person with what he or she stands for, the column where it is stated); (f) every etymology of a name; (g) the terms ratio, affectio, imaginatio, sensualitas, meditatio, contemplatio, spes, timor, dolor, amor, gaudium, odium, pudor (verecundia), discretio by column.

The core allegory (as the text states it): Rachel = ratio, Lia = affectio, Bala = imaginatio, Zelpha = sensualitas; Ruben = timor, Simeon = dolor, Levi = spes, Judas = amor, Issachar = gaudium, Zabulon = odium vitiorum, Dina = verecundia, Dan and Nephtalim = the two speculations of imagination, Gad and Aser = rigor abstinentiae and patientia, Joseph = discretio (also meditatio), Benjamin = contemplatio; Sichem = amor vanae gloriae; mandragoras = praise.
