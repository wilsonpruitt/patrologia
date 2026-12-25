# SETUP: B19 = 11530, Richard of St Victor, De Trinitate libri sex, PL 196 cols 887C-992B (2026-12-25)

Control: s262 (1855). PDF page = (odd col + 115)/2 up to col 929; **(odd col + 119)/2 from col 931** (s262 pdf 523-524 repeat 521-522). Reprints u0196 (+45), g104 (+41), cur (+41) only vote. See PAGE-MAP.tsv. Images: `raw/scans/victorine-b10/<copy>/c0887..c0991.png` (53 each, 300 dpi gray).

## Built
- **37 chunks** in `src/latin/11530/` (0000-0036), `--target 1220` (default max 1600), 41,610 words, 419 column marks, 24 notes (all inline locators), validation OK, **not stamped**. Target 1200 (the default) ended chunk 0027 on the bare head LIBER SEXTUS; 1220 ends none on a bare head (tested 1000-1300). CHUNKS.tsv.
- Book heads fall inside chunks 0004 (LIBER SECUNDUS 901/902), 0009 (TERTIUS 915/916), 0014 (QUARTUS 930D), 0020 (QUINTUS 948D), 0027 (SEXTUS 968B); the chunker does not cut at a book head.
- **7 stints, S41-S47** (STINTS.tsv; the brief's 6 would exceed 6,500 words each: 41,769 words): S41 0000-0004 (5,911), S42 0005-0009 (5,845), S43 0010-0014 (6,224), S44 0015-0020 (6,616, 116 over 6,500 to keep the Book IV/V junction chunk 0020 whole), S45 0021-0025 (5,822), S46 0026-0030 (5,478), S47 0031-0036 (5,873). `FLAGS-S41..S47.tsv` (open rows only: 87 = Migne's own cruxes, reprint-only variants, X01-X13, F526).
- `data/tei-patches/11530.json`: **16 patches** (below). Words: +4 title, +1 `principalitas` restored, +1 `pro similitudinis` split; none lost.
- No notes found, **no `data/plate-notes/11530.tsv`, no `data/plate-figures/11530.tsv`**; coverage.json entry written (`full`, 0 notes recovered, all 53 sheets read).
- `data/volumes.json` untouched (md5 7507b16e98475490864d7f2f2ae7e671, restored from `translate/victorine-bundle/volumes.bak.json.keep` after the chunker runs and re-verified).
- Files here: PASS-LOG.md, verdicts.tsv, FLAGS.tsv (529 sweep flags + X01-X13), FLAGS-S41..S47.tsv, CENSUS.md, CENSUS-SHARED.tsv (60 runs), PAGE-MAP.tsv, FOOT-INVENTORY.tsv, ATTRIBUTION.md, CHUNKS.tsv, STINTS.tsv, tools/ (build_patch11530.py, mkflags.py, scrip*.py), sweep/ (census11530.py etc.).

## Patches (all quoted in the JSON with `why`)
1 title: inserted `<head>DE TRINITATE LIBRI SEX.</head>` in its own section, with anchor 0887C (volume-part lines left out). 2 anchor 0887C removed from the Prologue's first word. 3 anchor 0891A moved above the LIBER PRIMUS head. 4 empty duplicate anchor 0915B removed. 5-6 `<LACUNA>`/`</LACUNA>` tags removed (919D/920B; words untouched). 7 893C `logo`->`lego`. 8 914B `tamem`->`tamen`. 9 923C `nolte`->`nolle`. 10 935B rubric VIII `Quid`->`Quod`. 11 973A `est processionis`->`est principalitas processionis`. 12 975A `sine quod`->`sine quo`. 13 976C `prosimilitudinis`->`pro similitudinis`. 14 986D full stop before `(Hebr. I)` removed. 15 990C `hahet`->`habet`. 16 919D `charitats`->`charitas`.

## RULINGs
1. RULING: s262 decides. Where s262 itself prints a fault it is NOT patched; it is a crux in FLAGS-S*.tsv (M rows and X01-X13). A reading found only in the reprints is a printing variant: V rows, listed, not patched. No `[sic:]` or `[var:]` was written.
2. RULING: title = a plain `<head>DE TRINITATE LIBRI SEX.</head>` in a section of its own; the volume-part lines (RICHARDI SANCTI VICTORIS / OPERUM PARS SECUNDA. / THEOLOGICA.) are Migne's running matter and are left out.
3. RULING: book-head layout. Where a full-width book head cuts the page (901/902, 915/916, 930/931, 948/949, 968), the TEI reading order is: upper half, head, lower half, so band anchors step backward (0902B then 0901C; 0968B then 0967C). That is the plate's order and stays. Where the same band is cut by the head, its anchor is repeated under the head (0916B, 0929D/0930D, 0947D/0948D): kept, because each has text under it. Only the empty repeat 0915B was removed. A stint must not "fix" these.
4. RULING: no capitula lists exist in this work; each chapter's rubric is inline (150 chapters, 25 per book; the head `CAPUT VIII`, `CAPUT XI` are printed without a stop, as in TEI).
5. RULING: `LIBER QUARTUS` is printed without a final stop (plate), the other book heads with one; kept as in the TEI.
6. RULING: patch 15 (`habet`, 990C) is on the reprint vote with s262 ambiguous (b/h blob at 300 dpi x3). It is the one patch not made on s262's plain reading; if a stint reads the plate and finds a plain h, restore `hahet` as a crux.
7. RULING: wrong printed locator `(Rom. VIII)` at 967D (the quotation is Rom 1:20) is kept as printed (CENSUS section 3). Is 7:9 is cited twice in the Old Latin form `intelligetis/intelligitis` (891B, 987C), not the Vulgate `permanebitis`.
8. RULING: rubric `quoa`/`Quoa` (897 XVII, 960C XIV, 898C italic) is worn type for `quod`; the TEI has `quod`; no marker.
9. RULING: `ompotentiae` (992A, `om-|potentiae`) is Migne's own sort; kept as in the TEI/plate.

## Open cruxes (Migne's own; see FLAGS-S*.tsv)
887/888 `spe et`, 901A `consideraratione`/`considetione`, 903B `enlm`, 906B `nitio`, 906D X01 (`non habere` lost), 913C `convencitur`, 917C `qui cui`, 919D `cretionis`, 923C `qui a summe`, 926B `qua de alieno`, 926B `vera dignitate`, 930B `apoterit`, 934B-935B no verb, 939D `quaereret` (extra glyph, F268), 957C `quas`, 965B `quasi si hoc`, 969C `pro cedentem`, `transumere. possumus`, 970C `Filius ... procedit`, 978B `qua ra-|rione`, 979A `inspiratur. ut`, 982D `existens de existendi`, 988A `unde a divinorum`, 988D `sapienti Filii sit accepta`, 990B no stop before `Nam`, 992A `ompotentiae`.

## NOT done (stated plainly)
- The sweep (OCR vs TEI, four copies) cannot see a place where the TEI and s262 are both wrong the same way, nor a word missing from both. The eye pass (53 spreads, half-page crops at 300 dpi, TEI beside the plate) was the cover for that class, and it was not infallible: it missed the rubric `Quid`/`Quod` at 935B (found by flag F243), and my first reading of flag F157 (`charitats`) was wrong (found by re-checking every flag whose s262 OCR equals the reprint reading). The 157 chapter heads were also checked mechanically against the s262 OCR; the 36 with an unmatched word were mostly `ae` OCR artefacts, and the five non-`ae` ones were viewed. I did not re-read the whole work a second time line by line.
- Flags F001-F175 were classified in an earlier part of this session; I did not re-view them. Only the rows where s262's OCR equals the reprints' reading (39) were re-checked. Flags F176-F529: each viewed once on the four-copy contact sheet; most 'N' rows were not enlarged; the P, M and ambiguous rows were enlarged (F157, F176, F235, F243, F268, F526 at 300 dpi crops).
- Near the book heads the reprint pages repaginate and the contact sheet shows s262 alone (F133-F139, F208, F314, F412).
- The reprints were not read line by line: only at flags (all 529 sheets show them).
- The Vulgate collation was done on the 26 italic quotations and 24 locators; Scripture used without italics or locator (allusions) was not collated.
- Nothing translated, committed, stamped or deployed; no paid API; no sub-agents; no English translation or modern edition opened. Only `data/tei-patches/11530.json`, the coverage.json entry, `src/latin/11530/` (generated) and files under `translate/victorine-b10/` and `raw/scans/victorine-b10/` were written.
