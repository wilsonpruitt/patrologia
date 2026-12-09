# 9184: TEI patches proposed by stint S8 (cols 1163C–1179A), E11

These are proposals only. S8 did not touch `data/*` or the TEI. The English follows the plate in every case below, and each case has a line in `src/english/9184/cruces-S8.md`. Witness: archive.org `patrologiaecurs113unkngoog`, leaf = (odd col + 77)/2. Second witness: Google `YkVOAAAAYAAJ` (PA1163, PA1165, PA1171, PA1173, PA1179).

| col | our TEI (chunk) | plate (archive leaf) | proposal |
|---|---|---|---|
| 1165C | *in unitatem super intellectum* (0040) | *super intellectam* (n621; Google PA1165 the same) | Patch *intellectum* → *intellectam*. Both copies agree. |
| 1172A | *aut ex positionem eorum* (0042) | *aut ex-\|positionem* (n624), a hyphen at the line end | Patch to *expositionem*. Line-break class. |
| 1174C | head *quae* ἀποφατικαἰ (0043) | ἀποφατικαί/ὶ (n625): the final iota carries one accent-like mark and no breathing | Patch ἀποφατικαἰ → ἀποφατικαὶ, as the TEI's own capitula line (0042) prints it. ⚠ The mark's slope cannot be settled at 1-bit, and the Google copy is too small at this size: acute or grave is open; the smooth breathing (ἰ) is not on the plate. |
| 1177D | Ep. IV *Jesus omnium επεκεινα* (0044) | ἐπέκεινα, with smooth breathing and acute (n627, read at 3×) | Patch to ἐπέκεινα (the TEI has lost the diacritics; 1178B and 1178D print it accented). |
| 1178D | *super intelligentiam cogno scens* (0044) | *cogno* at a line end, *scens* at the next line's start, with no hyphen (n627) | Close up to *cognoscens*. Line-break class: the plate drops the hyphen, and the TEI has made a space of the break. |

Not patches. These are recorded so that nobody "fixes" them:
- **1164D head of DN XI, *quae per seipsam virtus*.** The archive copy (n620) reads *seipsum*; the TEI and Google PA1163 read *seipsam*. The copies disagree, so the TEI stands, with a crux (R3).
- **1178A Ep. IV, *coordinatus Non? enim ut causalis*.** The plate prints the question mark after *Non* (n627), exactly as the TEI has it. Migne's misplaced point, not ours. The English puts the question at *coordinated* (punctuation is the editor's) and says so in the crux. No patch.
- **1177A, head of Ep. I.** The TEI head reads "I *Epistola sancti Dionysii …*". The plate prints no "I" above this letter: the title stands alone under *INCIPIUNT EPISTOLAE DIVERSAE SANCTI DIONYSII* (n627). The numeral comes from the chunker or the TEI. It is left, because the heads are the Latin twin's, and recorded here.
- **1172B, MT capitula, and 1176D, Ep. contents.** The TEI scrambles the order: MT V first, then I–IV; Ep. X before VIII–IX, with *insulam* split off behind a stray `[1175]`. The plate prints both lists in order: MT I–V, and Ep. I–VII left, VIII–X right. The English is in plate order, and the anchors are in the Latin's order (R1).
- **1170A *unire dicitur unita, est omnium est unum exemplar*.** The plate (n623) is the same as the TEI, including the doubled *est*. No patch.
- **1166B *ad tanta et ad se invicem*.** The plate (n621) is the same as the TEI. No patch; the English renders it and has a `[gr:]`.
- **1171B, n624 VL 3, *quam non tes fas nominare*.** The archive copy reads *fus*, and Google reads *fas*. The note is not in the TEI, so this goes in the TSV row and the crux only.
