# 7775 *Interpretatio Topicorum Aristotelis*: pending TEI patches

Faults found after stint 1 chunked and stamped the work. Not applied (later stints may not re-chunk or re-stamp). The English renders
the reading named below; the crux is in `src/english/7775/cruces.md`. Later stints append below under their own heading.

## Stint 2 (C10, chunks 0003–0005, cols 918A–924B), read at the plate 2026-12-04

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0923B | 0005 / p3 s1 | `et nulla valuptas bonum;` | `valuptas`, clean type (p467 left col., 300 + 600 dpi) | `voluptas` (w2 p456 left col.) | **E11** (PL 64): our scan's reading is a non-word and the TEI copies it; the construing reading is printed in the second printing. Patch TOWARD the second printing; no marker. |

Suggested patch (for `data/tei-patches/7775.json` at the next re-chunk; the `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line):
- `col` = `0923B`, `find` = `et nulla valuptas bonum;`, `replace` = `et nulla voluptas bonum;`, `why` = "E11 printing difference (PL 64):
  our scan raw/scans/pl064/pl064.pdf p467 col. 923B prints the non-word 'valuptas' (clean type, read at 300 and 600 dpi) and the TEI
  follows it; the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p456 prints 'voluptas', as both printings do for
  the same word three more times in the sentence. Patched toward the construing printing; no [sic:]."

## Stint 3 (C10, chunks 0006–0007, cols 924C–932B), read at the plate 2026-12-04

All four are digitization faults: BOTH printings agree against the TEI (our scan `raw/scans/pl064/pl064.pdf`, second printing
`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`). None is an E11 printing difference. The English renders the plate.

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0926A | 0006 / p1 s24 | `similiter autem et si ostenderimus inesse,` | `si uni ostenderimus inesse,` (p468 right col., line 2; 300 + 600 dpi, clean) | `si uni ostenderimus inesse,` (w2 p457, 400 dpi) | word dropped by the digitization; patch toward the plate |
| 7775 | 0929D | 0007 / p1 s3 | `neque quod id est amicis` | `neque id quod est ami-` (p470 left col., foot; 600 dpi, clean) | `neque id quod est ami-` (w2 p458, 400 dpi) | transposition by the digitization; patch toward the plate |
| 7775 | 0930B | 0007 / p2 s7 | `impossibile es immobiles esse.` | `impossibile est immobiles esse.` (p470 right col.; 600 dpi, clean) | `impossibile est immobiles esse.` (w2 p458, 400 dpi) | letter dropped by the digitization; patch toward the plate |
| 7775 | 0930A | 0007 / p1 s7 | `hoc autem spernendum` (line end; next line `Similiter autem et in aliis.`) | `spernendum.` with a full point (p470 right col., line 7) | (not consulted) | point dropped by the digitization; punctuation only |

Suggested patches (for `data/tei-patches/7775.json` at the next re-chunk; each `find` string occurs once in
`sources/pl/tei/7775.xml`, on one line, confirmed with `grep -c -F`):
- `col` = `0926A`, `find` = `similiter autem et si ostenderimus inesse,`, `replace` = `similiter autem et si uni ostenderimus inesse,`,
  `why` = "digitization omission: raw/scans/pl064/pl064.pdf p468 col. 926A (300 and 600 dpi) and the second printing
  raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p457 both print 'si uni ostenderimus inesse'; the TEI drops 'uni'."
- `col` = `0929D`, `find` = `neque quod id est amicis`, `replace` = `neque id quod est amicis`, `why` = "digitization transposition:
  pl064.pdf p470 col. 929D (600 dpi) and w2 p458 both print 'neque id quod est ami-|cis male', as the parallel 'id quod est amicis
  benefacere' in the same sentence."
- `col` = `0930B`, `find` = `impossibile es immobiles esse.`, `replace` = `impossibile est immobiles esse.`, `why` = "digitization
  fault: pl064.pdf p470 col. 930B (600 dpi) and w2 p458 both print 'impossibile est'; the TEI drops the t."
- `col` = `0930A`, `find` = `hoc autem spernendum`, `replace` = `hoc autem spernendum.`, `why` = "pl064.pdf p470 col. 930A prints a
  full point after 'spernendum' before 'Similiter autem et in aliis.'; the TEI drops it." ⚠ At a re-stamp this point would split
  0007 ⟦p1⟧ ⟦s7⟧ into two sentences and renumber ⟦s8⟧–⟦s9⟧ of that paragraph; the orchestrator decides whether it is worth it (the
  English already carries the two clauses inside ⟦s7⟧ joined by a semicolon).

## Stint 4 (C10, chunks 0008–0012, cols 932C–942A), read at the plate 2026-12-04

**None.** The TEI agrees with our scan (`raw/scans/pl064/pl064.pdf` pp. 471–476) word for word over 932C–942A. The one difference
found, a semicolon on our scan p471 at 933A (*neque quod minus; aut*) where the TEI has a comma, is a press variant (the second
printing, w2 p459, prints the comma the TEI follows); both construe, the stamped sentence is one unit either way: no patch (crux 7 of
stint 4 in `src/english/7775/cruces.md`). The three `[cj:]` of this stint (934B, 936C, 939C) stand on both printings and are not
TEI faults.

## Stint 5 (C10, chunks 0013–0016, cols 941B–949B), read at the plate 2026-12-04

All three are digitization faults: BOTH printings agree against the TEI (our scan `raw/scans/pl064/pl064.pdf`, second printing
`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`). None is an E11 printing difference. The English renders the plate.

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0942B | 0013 / p2 s13 | `genus paticipare speciem,` | `genus participare speciem,` (p476 right col., clean) | `genus participare speciem,` (w2 p464) | letter dropped by the digitization (non-word) |
| 7775 | 0945C | 0015 head | `<hi>De genera loci alii.</hi>` | `De genere loci alii.` (p478 left col., CAPUT III subtitle) | `De genere loci alii.` (w2 p466) | letter changed by the digitization; ⚠ changes chunk 0015's `heads` and its Latin `## ` line |
| 7775 | 0946D | 0015 / p1 s26 | `primum quidem sit` (next line `contrarium speciei sit in dicto genere`) | `primum quidem si` (p478 right col.; last letter inked, 600 dpi shows two letters) | `primum quidem si` (w2 p466, clean) | letter added by the digitization |

Suggested patches (for `data/tei-patches/7775.json` at the next re-chunk; each `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line, confirmed with `grep -c -F`):
- `col` = `0942B`, `find` = `genus paticipare speciem`, `replace` = `genus participare speciem`, `why` = "digitization fault:
  raw/scans/pl064/pl064.pdf p476 col. 942B and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p464 both print
  'assignatum genus participare speciem'; the TEI drops the r."
- `col` = `0945C`, `find` = `De genera loci alii.`, `replace` = `De genere loci alii.`, `why` = "digitization fault: pl064.pdf p478
  and w2 p466 both print the CAPUT III subtitle 'De genere loci alii.', as the subtitles of CAPP. II and IV."
- `col` = `0946D`, `find` = `tripliciter, primum quidem sit`, `replace` = `tripliciter, primum quidem si`, `why` = "digitization fault:
  pl064.pdf p478 col. 946D (600 dpi) and w2 p466 both print 'primum quidem si contrarium speciei sit in dicto genere'; the TEI has
  'sit' for 'si'."

## Stint 6 (C10, chunks 0017–0019, cols 949B–955A), read at the plate 2026-12-04

**None.** The TEI agrees with our scan (`raw/scans/pl064/pl064.pdf` pp. 480–483) word for word over 949B–955A. Where the second
printing (`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` pp. 468–471) differs (949B *ordinat*, 949C no *ut*, 952B *agitionem*,
954A *qui*, 954C *Proprium*), our scan's reading construes and the TEI follows it: no E11 patch. Our worn *Amplius* at 953A is
already *Amplius* in the TEI (w2 p470 clean). The raised mark after *differentia* at 950D is not a printed point on either printing:
no punctuation patch. Cruces 1–4 of stint 6 in `src/english/7775/cruces.md`.

## Stint 7 (C10, chunks 0020–0022, cols 955B–963B), read at the plate 2026-12-04

One digitization fault (both printings agree against the TEI) and two E11 printing differences (our scan's reading is a non-word, the
TEI copies it, and the construing reading is printed in the second printing). The English renders the construing printed reading in
all three, with no marker. Our scan `raw/scans/pl064/pl064.pdf`; second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`.

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0955D | 0020 / p1 s13 | `vei etiam tota oratio` | `vei` (p483 left col., 300 + 600 dpi: the last letter is x-height with a dot; the third copy `raw/scans/pl064-w3/pl64-w3.pdf` p484 shows the same impression) | `vel` (w2 p471 left col., clean) | **E11** (PL 64): patch TOWARD the second printing; no marker |
| 7775 | 0956C | 0020 / p1 s24 | `rugari videntur` | `nugari` (p483 right col., 600 dpi: inked but an n, beside the gutter C) | `nugari` (w2 p471, clean) | letter changed by the digitization (non-word) |
| 7775 | 0961B | 0021 / p1 s33 | `stare a se, quatetenus` | `quate-` \| `tenus` at a line break (p486 left col., beside the gutter B): the syllable *te* set twice | `quate-` \| `nus` (w2 p474, clean) | **E11** (PL 64): our printing's line-break dittography, which the TEI joins; patch TOWARD the second printing; no marker |

Suggested patches (for `data/tei-patches/7775.json` at the next re-chunk; each `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line, confirmed with `grep -c -F`):
- `col` = `0955D`, `find` = `vei etiam tota oratio`, `replace` = `vel etiam tota oratio`, `why` = "E11 printing difference (PL 64):
  raw/scans/pl064/pl064.pdf p483 col. 955D prints the non-word 'vei' (600 dpi) and the TEI follows it; the second printing
  raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p471 prints 'vel'. Patched toward the construing printing; no [sic:]."
- `col` = `0956C`, `find` = `rugari videntur`, `replace` = `nugari videntur`, `why` = "digitization fault: pl064.pdf p483 col. 956C
  (600 dpi) and w2 p471 both print 'praeter id nugari videntur'; the TEI has the non-word 'rugari'."
- `col` = `0961B`, `find` = `stare a se, quatetenus`, `replace` = `stare a se, quatenus`, `why` = "E11 printing difference (PL 64):
  pl064.pdf p486 col. 961B sets 'quate-|tenus' across a line break (the syllable doubled) and the TEI joins it to the non-word
  'quatetenus'; the second printing w2 p474 sets 'quate-|nus'. Patched toward the construing printing; no [d:]/[sic:]."

## Stint 8 (C10, chunks 0023–0025, cols 963C–970C), read at the plate 2026-12-04

All four are digitization faults: BOTH printings agree against the TEI (our scan `raw/scans/pl064/pl064.pdf`, second printing
`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`). None is an E11 printing difference. The English renders the plate.

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0963C | 0023 / p1 s2 | `erit decens, honesti proprium.` | `erit decens honesti proprium.` (p487 left col., no comma) | `erit decens honesti proprium.` (w2 p475) | comma added by the digitization; punctuation only, no re-stamp consequence |
| 7775 | 0966B | 0023 / p1 s50 | `eo quod disciplina utrisque eorum est,` | `utriusque` (p488 right col., 600 dpi, clean) | `utriusque` (w2 p476, clean) | letter dropped by the digitization |
| 7775 | 0967A | 0023 / p1 s60 | `erit hominis proprium quiscere.` | `quiescere` (p489 left col., clean) | `quiescere` (w2 p477, clean) | letter dropped by the digitization (non-word) |
| 7775 | 0968B | 0024 / p3 s6 | `concupiscibilis concuspiscere,` | `concupiscere` (p489 right col., clean) | `concupiscere` (w2 p477, clean) | letter added by the digitization (non-word) |

Suggested patches (for `data/tei-patches/7775.json` at the next re-chunk; each `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line, confirmed with `grep -c -F` and `grep -o -F | wc -l`):
- `col` = `0963C`, `find` = `erit decens, honesti proprium`, `replace` = `erit decens honesti proprium`, `why` = "digitization fault
  (punctuation): raw/scans/pl064/pl064.pdf p487 col. 963C and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf
  p475 both print 'non utique erit decens honesti proprium' with no comma; the TEI adds one."
- `col` = `0966B`, `find` = `eo quod disciplina utrisque eorum est`, `replace` = `eo quod disciplina utriusque eorum est`, `why` =
  "digitization fault: pl064.pdf p488 col. 966B (600 dpi) and w2 p476 both print 'disciplina utriusque eorum est'; the TEI has
  'utrisque'."
- `col` = `0967A`, `find` = `proprium quiscere`, `replace` = `proprium quiescere`, `why` = "digitization fault: pl064.pdf p489 col.
  967A and w2 p477 both print 'non erit hominis proprium quiescere', as 'quiescere' two lines before; the TEI has the non-word
  'quiscere'."
- `col` = `0968B`, `find` = `concupiscibilis concuspiscere`, `replace` = `concupiscibilis concupiscere`, `why` = "digitization fault:
  pl064.pdf p489 col. 968B and w2 p477 both print 'proprium concupiscibilis concupiscere'; the TEI has the non-word 'concuspiscere'."

## Stint 9 (C10, chunks 0026–0027, cols 970C–980A), read at the plate 2026-12-04

One digitization fault: BOTH printings agree against the TEI (our scan `raw/scans/pl064/pl064.pdf`, second printing
`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`). Not an E11 printing difference. The English is unaffected (punctuation only).

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0977A | 0027 / p1 s72 | `Amplius, si praedicatur, de genere differentia` | `si prædicatur de genere differentia`, no comma (p494 left col.) | `si prædicatur de genere differentia`, no comma (w2 p482) | comma added by the digitization; punctuation only, no re-stamp consequence |

Suggested patch (for `data/tei-patches/7775.json` at the next re-chunk; the `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line, confirmed with `grep -c -F` and `grep -o -F | wc -l`):
- `col` = `0977A`, `find` = `si praedicatur, de genere differentia`, `replace` = `si praedicatur de genere differentia`, `why` =
  "digitization fault (punctuation): raw/scans/pl064/pl064.pdf p494 col. 977A and the second printing
  raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p482 both print 'Amplius, si praedicatur de genere differentia' with no comma; the
  TEI adds one."

## Stint 10 (C10, chunks 0028–0030, cols 980B–988C), read at the plate 2026-12-04

Two digitization faults: BOTH printings agree against the TEI (first printing: our scan `raw/scans/pl064/pl064.pdf` for 980–982 and
the third copy `raw/scans/pl064-w3/pl64-w3.pdf` for 983–988, which our scan lacks; second printing
`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`). Not E11 printing differences. The English is unaffected (punctuation only).

| idno | col | chunk / sentence | TEI reads | first printing | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0980C | 0028 / p1 s8 | `egisse et generasse finis;` | `generasse finis, quam fieri` (pl064.pdf p495 right col.) | `generasse finis, quam fieri` (w2 p483) | semicolon for the plate's comma; punctuation only, inside one stamped sentence, no re-stamp consequence |
| 7775 | 0986C | 0030 / p3 s14 | `neque in syllabis: nulli enim elementorum` | `in syllabis ; nulli enim` (w3 p499 right col.) | `in syllabis ; nulli enim` (w2 p486) | colon for the plate's semicolon; punctuation only, inside one stamped sentence, no re-stamp consequence |

Suggested patches (for `data/tei-patches/7775.json` at the next re-chunk; each `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line (lines 4547 and 4942), confirmed with `grep -c -F` and `grep -o -F | wc -l`):
- `col` = `0980C`, `find` = `egisse et generasse finis;`, `replace` = `egisse et generasse finis,`, `why` = "digitization fault
  (punctuation): raw/scans/pl064/pl064.pdf p495 col. 980C and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf
  p483 both print 'quod est egisse et generasse finis, quam fieri et agere'; the TEI has a semicolon."
- `col` = `0986C`, `find` = `neque in syllabis: nulli enim elementorum`, `replace` = `neque in syllabis; nulli enim elementorum`,
  `why` = "digitization fault (punctuation): the first printing (third copy raw/scans/pl064-w3/pl64-w3.pdf p499, col. 986C; our scan
  lacks cols 983-990) and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p486 both print 'ut neque in syllabis ;
  nulli enim elementorum'; the TEI has a colon."

## Stint 11 (C10, chunks 0031–0034, cols 987D–996B), read at the plate 2026-12-04

One E11 printing difference (the first printing does not construe; the second printing does) and one digitization fault in a head
(BOTH printings agree against the TEI). First printing: the third copy `raw/scans/pl064-w3/pl64-w3.pdf` for 987–990 (our scan lacks
983–990) and our scan `raw/scans/pl064/pl064.pdf` for 991–996; second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`.
The English renders the construing printed reading in both.

| idno | col | chunk / sentence | TEI reads | first printing | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0989D | 0031 / p2 s2 | `quare supposito aliquo sine vero, sive` | `aliquo sine vero, sive` (w3 p501 left col., 600 dpi, clean) | `aliquo sive vero,sive` (w2 p488 left col., clean) | E11 printing difference: the first printing's `sine` does not construe with the correlative `sive … sive`; patch TOWARD the second printing |
| 7775 | 0993C | 0034 / head | `Loci ad instruendum interrogatem.` | `interrogantem` (pl064.pdf p502 left col., under LIBER OCTAVUS.) | `interrogantem` (w2 p490) | letter dropped by the digitization (non-word); ⚠ changes the `heads` value and the Latin `## ` line of chunk 0034 |

Suggested patches (for `data/tei-patches/7775.json` at the next re-chunk; each `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line (lines 5135 and 5403), confirmed with `grep -c -F` and `grep -o -F | wc -l`):
- `col` = `0989D`, `find` = `quare supposito aliquo sine vero, sive`, `replace` = `quare supposito aliquo sive vero, sive`, `why` = "E11
  printing difference (PL 64): the first printing (third copy raw/scans/pl064-w3/pl64-w3.pdf p501, col. 989D, 600 dpi; our scan lacks
  cols 983-990) prints 'supposito aliquo sine vero, sive falso (nihil enim refert)', which does not construe with the correlative; the
  second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p488 prints 'sive vero, sive falso'. The TEI follows the first
  printing; patched toward the construing printing."
- `col` = `0993C`, `find` = `Loci ad instruendum interrogatem.`, `replace` = `Loci ad instruendum interrogantem.`, `why` =
  "digitization fault (head): raw/scans/pl064/pl064.pdf p502 (Lib. VIII cap. I head, col. 993C) and the second printing
  raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p490 both print 'Loci ad instruendum interrogantem.'; the TEI has the non-word
  'interrogatem'."

## Stint 12 (C10, chunks 0035–0036, cols 996B–1002C), read at the plate 2026-12-04

Seven digitization faults: BOTH printings agree against the TEI (first printing: our scan `raw/scans/pl064/pl064.pdf` pp. 504–505;
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` pp. 492–493). Not E11 printing differences. The English renders the
plate at every site (crux 2–5 of stint 12).

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0997B | 0035 / p1 s18 | `quoniam sanitari minori bono` | `sanitati` (p504 left col., 600 dpi) | `sanitati` (w2 p492) | letter changed by the digitization (does not construe in the slot) |
| 7775 | 0999A | 0035 / p1 s48 | `utrum in contrarium, an plura` | `utrum uni contrarium, an plura` (p505 left col., 600 dpi) | `utrum uni contrarium,an plura` (w2 p493) | word changed by the digitization |
| 7775 | 0999B | 0035 / p1 s56 | `utrum ponenda sint alia, an non` | `talia` (p505 left col., 600 dpi) | `talia` (w2 p493) | letter dropped by the digitization (both words construe; the plate is read on both printings) |
| 7775 | 0999C | 0035 / p1 s59 | `Quare manisfestum` | `Quare mani-\|festum` (p505 left col.) | `Quare mani-\|festum` (w2 p493) | letter added (non-word) |
| 7775 | 1000B | 0036 / p1 s7 | `demonstrat, manisfestum est quod` | `manifestum` (p505 right col., 600 dpi) | `manifestum` (w2 p493) | letter added (non-word) |
| 7775 | 1000D | 0036 / p1 s17 | `respondens, manisfestum quoniam ad illius` | `manifestum` (p505 right col.) | `manifestum` (w2 p493) | letter added (non-word) |
| 7775 | 1000D | 0036 / p1 s18 | `qui ponit; manisfestum igitur` | `manifestum` (p505 right col.) | `Manifestum` (w2 p493, after a full point: press variant in the point only) | letter added (non-word) |

Suggested patches (for `data/tei-patches/7775.json` at the next re-chunk; each `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line (lines 5617, 5723, 5746, 5754, 5806, 5835, 5843), confirmed with `grep -c -F` and `grep -o -F | wc -l`; *manisfestum*
occurs exactly four times in the file, all four here). None changes a sentence boundary, so no re-stamp consequence:
- `col` = `0997B`, `find` = `quoniam sanitari minori bono`, `replace` = `quoniam sanitati minori bono`, `why` = "digitization fault:
  raw/scans/pl064/pl064.pdf p504 col. 997B and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p492 both print
  'proferunt enim quoniam sanitati minori bono'; the TEI has 'sanitari'."
- `col` = `0999A`, `find` = `utrum in contrarium, an plura`, `replace` = `utrum uni contrarium, an plura`, `why` = "digitization fault:
  raw/scans/pl064/pl064.pdf p505 col. 999A and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p493 both print 'ut
  utrum uni contrarium, an plura?'; the TEI has 'in contrarium'."
- `col` = `0999B`, `find` = `utrum ponenda sint alia, an non`, `replace` = `utrum ponenda sint talia, an non`, `why` = "digitization
  fault: raw/scans/pl064/pl064.pdf p505 col. 999B and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p493 both
  print 'utrum ponenda sint talia, an non'; the TEI has 'alia'."
- `col` = `0999C`, `find` = `Quare manisfestum`, `replace` = `Quare manifestum`, `why` = "digitization fault (non-word):
  raw/scans/pl064/pl064.pdf p505 col. 999C and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p493 both print
  'Quare manifestum'."
- `col` = `1000B`, `find` = `demonstrat, manisfestum est quod`, `replace` = `demonstrat, manifestum est quod`, `why` = "digitization
  fault (non-word): raw/scans/pl064/pl064.pdf p505 col. 1000B and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf
  p493 both print 'manifestum est quod'."
- `col` = `1000D`, `find` = `respondens, manisfestum quoniam ad illius`, `replace` = `respondens, manifestum quoniam ad illius`,
  `why` = "digitization fault (non-word): raw/scans/pl064/pl064.pdf p505 col. 1000D and the second printing
  raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p493 both print 'respondens, manifestum quoniam'."
- `col` = `1000D`, `find` = `qui ponit; manisfestum igitur`, `replace` = `qui ponit; manifestum igitur`, `why` = "digitization fault
  (non-word): raw/scans/pl064/pl064.pdf p505 col. 1000D prints 'qui ponit; manifestum igitur' and the second printing
  raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p493 'qui ponit. Manifestum igitur'; the TEI has 'manisfestum'. The point is
  left as ours prints it (the TEI follows ours)."

## Stint 13 (C10, chunks 0037–0038, cols 1002C–1008C), read at the plate 2026-12-04

One digitization fault: BOTH printings agree against the TEI (first printing: our scan `raw/scans/pl064/pl064.pdf` p509; second
printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` p495). Not an E11 printing difference. The English renders the plate
(stint 13 crux 1).

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 1003D | 0037 / p1 s18 | `quidem quando ex interrogatis non conciuditur,` | `non concluditur ,` (p509 left col., clean) | `non concluditur,` (w2 p495 left col.) | letter changed by the digitization (non-word) |

Suggested patch (for `data/tei-patches/7775.json` at the next re-chunk; the `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line (line 6033), confirmed with `grep -c -F`; *conciud* occurs nowhere else in the file). It changes no sentence boundary, so
no re-stamp consequence:
- `col` = `1003D`, `find` = `non conciuditur,`, `replace` = `non concluditur,`, `why` = "digitization fault (non-word):
  raw/scans/pl064/pl064.pdf p509 col. 1003D and the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p495 both print
  'Prima quidem quando ex interrogatis non concluditur'; the TEI has 'conciuditur'."
