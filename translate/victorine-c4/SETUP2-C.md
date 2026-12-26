# SETUP2-C: second setup pass, agent C, cols 830-888 (sheets 829 right column through 887), control s262

All sheets read in four native-size views (both columns, upper and lower half), line by line against the TEI, with a column split measured per sheet; doubtful letters enlarged 2-10x and compared with the same letter elsewhere on the sheet. Every OPEN row of FLAGS-S<N>.tsv and FLAGS-S262DIFF.tsv in range viewed; verdicts per sheet are in PASS-LOG-C.md. Nearly all were OCR noise. Sheet 829 was read for its right column (830) only.

## Patches (tools/pass2-C.json, 6, each unique in raw TEI, patched TEI and chunk; chk.py confirms 1/1/1)

| col | chunk | change | confidence |
|---|---|---|---|
| 0836B | 0057 | `per Christianismi professionem, vocati,` -> `professionem; vocati,` | clear: semicolon at 2.4x |
| 0841B | 0059 | `delectabiliter inhaerent.` -> `inhaerent,` (next word lower case) | clear: comma with tail at 2.4x |
| 0850B | 0063 | `se nuntiavit. Fit` -> `Et` | the plate prints a lone E (t dropped) at the line end; Et is the reading |
| 0857A | 0066 | `damnabuntur.` -> `damnabuntur:` | clear: colon at 10x |
| 0860A | 0067 | `innovationem, innovabitur` -> `innovationem. innovabitur` | the plate prints a round full stop and keeps lower-case i (see faults); stop follows the plate |
| 0879C | 0075 | `scribere, id est, noli` -> `id est noli` | moderate: no comma after `id est` at the line end, room for one at 6x |

## s262's own faults (not patched; rows in FLAGS2-C.tsv)

- 0843A `et naturae` for nautae (Apoc. XVIII.17), clear at 4.5x; TEI kept.
- 0850B lone E for Et (TEI patched, above).
- 0852C `eos suis machinis conantur` has no infinitive; `adimadvertendum` (reprints animadvertendum); TEI kept.
- 0860A lower-case i after a full stop (TEI follows the plate's stop).
- 0866B `externario` with no space (ex ternario); TEI as printed.
- 0867B verse block `Et quid loquebatur` (Clementine qui); the commentary two lines below has `qui`; TEI as printed.
- 0870C `aurum et virum mundum` (vitrum intended); TEI as printed.
- 0886A `Tbyatirae` (h printed with a closed bowl); TEI Thyatirae kept.
- Worn, TEI kept (log only): 832D `raproborum` (worn e), 831C `impli` (worn impii), 838C `qu s eadem` (g104 reads quis), 839D worn comma, 869C lemma `quaaraginta` (worn d), 868C `urundine` (worn a), 871C `loeo` (worn c), 850A fleck after `fidelis` (blot). 861C `benedicitur` is one word on the plate. 875A `Nisiqui` and 880C `ad pro / priam` are plate spacing only; TEI has the same word division at 880C.

## Layout and apparatus

- Signature `27` and a "Digitized by Google" watermark at the foot of 834D; `28` at the foot of 866D; `PATROL. CXCVI.` at 833D and 865D. Quire signatures are Migne matter, outside the text.
- Book VI starts at 838D/837 and Book VII at 858C/857, both as printed: a mid-page full-width head (LIBER / DE VISIONE) with the prologue below, which is why pb marks step backwards in the TEI by design. Not patched.
- Heads checked: CAPUT IX of Book V at 830; CAPUT PRIMUM-VIII of Book VI (839-856); CAPUT PRIMUM-X of Book VII (857-885). CAPUT X (885D) is the general recapitulation and carries no verse block.
- Verse blocks of Books VI and VII: every one checked is complete, with « at each line on the plate and one « and one » per block in the TEI (the convention). None missing a verse or line. The Book VII chapter VIII block closes at 877C and the chapter IX block opens at 883D and closes at 884A.
- No foot notes, marginal notes or al. anywhere in cols 830-888.
- The work ends at 888B ("qui est Deus benedictus in saecula. Amen."), as the TEI. The rest of sheet 887 is the title page of the next work (RICHARDI SANCTI VICTORIS OPERUM PARS SECUNDA, THEOLOGICA, DE TRINITATE LIBRI SEX, PROLOGUS), not ours.
- Plate italics that the TEI sets roman (832A-B `relicto`, `id est`; 852B; 889-ish lemma runs) and the plate's roman locators after italic lemmata: cosmetic, the editor's call, not patched.

## Not done

- Tesseract was not run (no OCR cross-check beyond the supplied FLAGS files).
- The repeated sheets c0863r and c0865r were not collated against the first copies; the first copies were fully legible on every doubtful spot, so no second-copy reading was needed.
- Reprints (u0196, g104, cur) were consulted once (838C); the reprint column in FLAGS2-C.tsv is "not checked" throughout.
- Paragraph breaks and italic/roman boundaries were not compared as a pass of their own.
- Sheets outside 829 (right column)-887 not read. No shared files edited.
