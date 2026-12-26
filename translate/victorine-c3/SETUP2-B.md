# SETUP2-B: second setup pass, idno 11526, cols 335-404D (sheets c0335-c0403)

Control: s262 (1855 plate), read at native size, both columns of every sheet, enlarged where a letter was doubtful.
Reprints (u0196 etc.) used only as a cross-check. No English or modern edition opened. Per-sheet log: PASS-LOG-B.md.

## Sheets compared line by line
All 35 (c0335, 0337, ... 0403), both columns each. No sheet was skimmed. Every OPEN flag of FLAGS.tsv in cols 335-404 was looked at in place.

## Patches (tools/pass2-B.json, 4; each find occurs once in patched.xml and in its chunk)
1. 0340C chunk 0025: describiutr -> describitur
2. 0344D chunk 0026: "nimirum, si illud" -> "nimirum, sic illud"
3. 0345B chunk 0027: requierebat -> requirebat
4. 0349C chunk 0028: "dejicere, et nunc vere" -> "dejicere; et nunc vere"

## Faults s262 itself prints (FLAGS2-B.tsv, 6; not patched)
- 0032 / 0360D: circumpectionis (s dropped)
- 0034 / 0364B: no stop between "universa vanitas" and "Vanitas mutabilitatis"
- 0040 / 0381D: "que" for quae
- 0041 / 0383C: "quam minime operatio" (noun expected)
- 0041 / 0383C: locator "(II Cor. xxi)"
- 0045 / 0397B: "dura contentio effunditur" (psalm text at 0397A has contemptio)

## Notes
- No foot notes, asterisk notes, *al.*, marginal keys or mid-page notes on any sheet. The head at 403/404 ends the work: the last line is 404D "pravi consensus erigitur." with nothing printed below.
- Printer's signature "PATROL. CXCVI. 12" (sheet 353) and "13" (sheet 385) at the foot: not text, not in the TEI, correct.
- Sheet defects (smeared, clipped or inked right margin, words partly lost): cols 360, 364, 368, 372, 376, 380, 384, 396, 404. Read from the visible letters and checked against the u0196 reprint of the same lines; all agree with the TEI. Not patched.
- Known Migne quirks left alone: quemamodum 0355D, "Exod. XXXI", "Rom. XVIII", "(sic)" after divinarum 0352A, 378D "usque / prius fuit" (no ut), "(Job 30)" in arabic numerals at 401A.
- 0392B "ascribitur": the c/e glyph is ambiguous in the 1-bit scan; reprint reads ascribitur; TEI kept.

## Not done
No translation, no commit, no edit of src/ or data/, no check of the reprints beyond the doubtful spots, no second reader.
