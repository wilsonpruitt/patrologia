# SETUP2-A: second setup pass, agent A, cols 713-770 (sheets 713-769), control s262

All 29 sheets read in four native-size views (both columns, upper and lower half), line by line against the TEI; doubtful letters enlarged 2-4x. Every OPEN row of FLAGS-S<N>.tsv and FLAGS-S262DIFF.tsv in range viewed; verdicts per sheet are in PASS-LOG-A.md. Nearly all were OCR noise. No repeated sheets (c0787r etc.) fall in my range.

## Patches (tools/pass2-A.json, 7, each unique in raw TEI, patched TEI and chunk)

| col | chunk | change | confidence |
|---|---|---|---|
| 0716C | 0011 | `quod to` -> `quod te` | clear (F155) |
| 0716D | 0011 | `cum admonet` -> `eum admonet` | moderate: initial e at 2.2x; both construe |
| 0720C | 0012 | `eum non hoc` -> `cum non hoc` | clear (F176) |
| 0739B | 0020 | `satus` -> `salus` | clear (F251) |
| 0739C | 0020 | `quia et si quis` -> `quia et, si quis` | low: small comma visible at 2.4x |
| 0757C | 0027 | `humittando` -> `humiliando` | moderate: l and i worn, ten letters fit (F337) |
| 0765A | 0031 | `cum cum secundum` -> `cum secundum` | clear: one cum on plate, dittography in TEI |

## s262's own faults (not patched; rows in FLAGS2-A.tsv)

- 0716C broken bracket `[non}omnino`.
- 0721B `paupertatem suam` (lemma tuam).
- 0759A `divinornm` (reprint divinorum).
- 0759D `andivi` printed twice (n-shaped second letter); our TEI has audivi at the first, andivi at the second, for the same plate shape. Editor to settle.
- 0763A `Apto igitur` for Apte.
- 0765D `bordei` printed twice (b-shaped initial); TEI hordei at the first, bordei at the second. Editor to settle.
- Worn but kept: `monstrabitur` 732B; Matth. XV locator at 732B printed as such.

## Layout and apparatus

- No foot notes, asterisks, *al.*, marginal keys or mid-page notes anywhere in cols 713-770. Book I ends at 742D with a short centred rule; Book II opens on 743 (full-width LIBER SECUNDUS head, PROLOGUS left, CAPUT PRIMUM right).
- Heads CAPUT II-IX of Book II stand where the TEI puts them (centred numeral, italic rubric). Stops after numerals as printed (CAPUT II no stop; III-IX with stop).
- Quire signature `PATROL. CXCVI.` at foot of 769 and sheet number `25` at foot of 770, and running heads (768 reads PARS II. for PARS I.): Migne matter, outside the text.
- Guillemets at 759A (Dionysius quotation) open and close correctly. Books VI and VII verse blocks are outside my range.
- Cosmetic, not patched (editor's call): the plate sets lemma italics ending before the roman locator (Apoc. IV), (Luc. I), (Matth. I), (I Cor. XIII.) etc.; where the TEI italic run swallows the locator and sometimes the next word the difference is typographic only (713/714, 749-756, 762, 769). Emphasis words the plate italicises that the TEI sets roman (716A, 716C, 720B).

## Not done

- Tesseract was not run (no OCR cross-check beyond the supplied FLAGS files).
- Sheets 713-729 were first read with a fixed column crop; the column text was complete on each, but only 731 onward used the per-sheet split. No doubt recorded.
- No sheet outside 713-769. No shared files edited.
