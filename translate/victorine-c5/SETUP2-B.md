# SETUP2-B (reader B, idno 11082 De sacramentis, cols 249-320), 2026-12-26

Read: all 36 sheets of b54 c0249 … c0319 (odd numbers), both columns, every line, native crops in thirds, x3 to x10 enlargements for doubtful letters. 1879 reprint (u176) consulted only where b54 was worn. Patches: `tools/pass2-B.json`, 16 rows, each find tested once in the patched TEI and once in the chunk file. Sheet log: `PASS-LOG-B.md`. FLAGS2-B.tsv: all 643 rows have a verdict (7 PATCH, 7 PLATE, 629 noise).

## Patches (column, chunk; letters seen on b54)
1. 0252C ch.0028: lost line. Plate: "quae condi-/tione sibi subjecta fuerant pro concessa potestate/sibi divinitus sine praesumptione valerent". Added "subjecta fuerant pro concessa potestate sibi".
2. 0257B ch.0030: "sed a idcirco gratia" -> "sed idcirco a gratia" (word order as printed).
3. 0258A ch.0030: "Nes tamen" -> "Nec tamen" (c clear at x3).
4. 0258A ch.0030: "mota non est quia si secundum" -> "mota non est. quia si secundum" (round full stop before lower-case quia, x4).
5. 0267D ch.0034: dittography "in dono, sed in iis quae proposita fuerant" printed once, ours twice.
6. 0281A ch.0039: "diligentius non considerare" -> "nos" (final s clear, x4).
7. 0288A ch.0041: "sive aliquando faciat Deus" -> "sive aliquando faciat sive non faciat Deus" (top line of the column, "sive non faciat" lost; changes sense).
8. 0301C ch.0046: "alierum" -> "alterum" (plate alte-/rum; reprint alterum).
9. 0308D ch.0050: "Isaias sit:" -> "Isaias ait:". PLATE-WORN: b54 shows only a dot fragment then "it" (x4); sit is not sense; reprint reads ait. Weakest patch of the set on b54 alone; coordinator may prefer to hold it to the reprint.
10. 0311D ch.0051: "redemptionem generis generis humani" -> generis once (plate "redem-/ptionem generis humani").
11. 0313A ch.0051: italic "delectus." -> "detectus." (the third letter has the same glyph as the t of "tectus" beside it, x10; plate prints roman "sunt detecti" two lines above). Glyph t/l indistinguishable at this wear, so rests on that and on sense.
12. 0315A ch.0053: "in conjugii officio Propterea" -> "officio. Propterea" (full stop printed; reprint too).
13. 0315A ch.0053: "aliena epe egens" -> "aliena ope egens" (first letter of the word is a solid round bowl without the bar of the e in "egens", x5; reprint ope).
14. 0316A ch.0053: "suadendo decepit, femina" -> "decepit; femina" (semicolon printed, x3; reprint also).
15. 0317B ch.0054: "Tertium. quae sit" -> "Tertium, quae sit" (low comma, x5).
16. 0320A ch.0055: "despiciunt, quia" -> "despiciunt. quia" (small round faint dot with no tail, x4, lower-case quia follows). Judgement call, dot vs worn comma; same reading as patch 4.

## Faults of the plate itself (verdict PLATE, never patched; our text kept as printed)
- 0251D "sequitur. aut voluntati": stop before lower-case aut (ours the same).
- 0253A "nomi/natur": hyphen and "na" worn at the line end; ours "nominatur" (kept).
- 0254D "ex / stitisse": hyphen lost in print; ours "ex stitisse".
- 0261B foot note 3: plate prints "Deut. xxxii ubi" with a gap and no visible comma; quotation "Constituit terminos populorum juxta numerum filiorum Israel." is ITALIC on the plate but roman in data/plate-notes/11082.tsv. Not patchable by pass2 (plate-notes file); coordinator to fix there.
- 0261C "qnia" (n for u); 0262D raised dot/dash "nuntient · omnes" (ours " - "); 0263B "dixtinximus"; 0264A "PECCATU"; 0266B "fortis" for foris; 0271C "tam magnam scientia accepit"; 0271D "si inobedentia homo perstitisset"; 0289B "duae in obedientiae" (two words); 0292C head "iusti" (i for j).
- 0271D after "inobedientia hominis" an ink mark like a semicolon touches "per" (x3); ours has no stop. Uncertain: could be a true semicolon. Not patched, FLAG for the coordinator's eye.
- 0315B "ne etiosa" (otiosa intended; first letter c/e shape); 0315D "al a quaedam" (the i of alia worn away, gap printed); 0317D "materiate" (materiale intended; l shaped as t, x8).
- Owner's hand marks, not print: "55" in the margin at 254A, a vertical bar left of 303B, hand underlines under "in medio" at 306C and 319C.
- 302D "(Rom. 1)": the reference is printed in italics with the quotation (ours puts it in a note); same pattern at 304B, 304C, 305A, 306A (Eccl., Ezech., ibid.) where the plate italic covers "(Ezech. xviii)" only in part. Left for the typesetting convention, not a text fault.

## New flags (not in FLAGS2-B)
None beyond the above. No paragraph-indent faults found: in every sheet the CAP. heads and first-line indents of ours agree with the plate (heads are centered on the plate and set as ## in ours).

## Not done
- No Werner comparison beyond using the flag rows as pointers; every row of the 36 sheets was read against the plate regardless.
- No second reader pass. Sheets are read once each, line by line; italic runs and punctuation read at native size, enlarged only where doubtful, so a faint comma/stop variant elsewhere could remain.
- 0261B note italics not edited (plate-notes file is outside pass2).
- No tesseract run at all (not needed); no commit, push, deploy, API, sub-agents or chunker.
