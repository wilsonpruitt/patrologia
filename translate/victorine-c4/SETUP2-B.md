# SETUP2-B: second setup pass, agent B, cols 771-829 (sheets 771-829), control s262

All 30 odd sheets (771 ... 829, both columns of each, so cols 771-830) read at native size in four half-column views per sheet, line by line against the TEI lines (teisheet.py); doubtful letters enlarged 3-10x. Every OPEN row of FLAGS-S<N>.tsv and FLAGS-S262DIFF.tsv for each sheet was looked at on the plate: all were OCR noise except the ones listed below (F436, F533 and F612-style rows that came true are marked). Per-sheet log: PASS-LOG-B.md.

## Patches (tools/pass2-B.json, 6; each find occurs once in raw TEI, patched TEI and the chunk)

| col | chunk | change | confidence |
|---|---|---|---|
| 0777C | 0035 | `et terrae motus magnus.` -> `et terraemotus magnus.` (italic lemma, Apoc. 16:18) | clear: one word on the plate |
| 0782B | 0037 | `ut dici non luceret` -> `ut diei non luceret` | clear, x3 (F436); the lemma has diei |
| 0799C | 0043 | `trahebat tertiam parem stellarum` -> `partem` | clear |
| 0800C | 0044 | `angeli ejus praelibantur cum dracone` -> `praeliabantur` | clear, x3 |
| 0801C | 0044 | `supernae pietatis dono, ut bonorum angelorum;` -> `dono, et bonorum angelorum;` | clear, x3 (F533) |
| 0810C | 0048 | `sicut citharaeodorum citharizantium` -> `citharaedorum` | clear, x3; the lemma at 810B is citharaedorum |

## s262's own faults (not patched; rows in FLAGS2-B.tsv, 21)

TEI = plate (the TEI already keeps the fault): 775A cobibitio (b for h; 786A prints h); 783A in moribus (sense minoribus); 788D in cum vera fide (c in both impressions); 790B hi: for hic (c broken, both impressions); 793A cruxifixus (lemma); 797C par justitiam; 811A no stop before Dicat; 811B enlm; 812A par duas bestias; 814B dolo-/lorem (dololorem); 817A ultimis / bus (the syllables die dropped; cur reprint has diebus); 819B transitoris; 828B libertus (829C prints liber); 828C latosos (u filled in?).

TEI differs from the plate (editor to settle; plate misprint kept out of the patch list per the brief): 797A the plate prints `terram.` where the TEI has `terram,`; 812B plate principallum, TEI principalium; 823B plate `del ere` (damaged b), TEI debere; 825C plate dumnasti, TEI damnasti; 828D plate fidelinm (ink-filled u), TEI fidelium.

## Layout and apparatus

- Heads (LIBER TERTIUS/QUARTUS/QUINTUS, PROLOGUS, CAPUT x-ix) and chapter summaries agree with the TEI on every sheet; stops after numerals as printed.
- A hand-drawn bracket in the margin at 791C is a reader's mark, not text. Footer `PATROL. CXCVI.` and the sheet numbers (e.g. 26 at foot of 801) are printers' matter.
- 815D `infinalitatem` is printed as such (fi ligature, enlarged x4) and kept.
- Repeated sheets (787/789 and 799/801 printed twice): the second impressions were used for doubtful letters only (788D, 790B, 799C, 800C, 801C).
- Cols 829-830: sheet 829 carries col 830 (agent C range); read, no discrepancy.
- Books VI/VII verse blocks fall outside this range.

## Not done

- The second impressions c0787r, c0789r, c0799r, c0801r were not read through; they were consulted only at the doubtful letters above.
- Flag rows were judged by looking at the plate line where the row points; not each row was enlarged (only those where the glance was not enough).
- Reprint readings (u0196, g104, cur) were consulted only through their OCR JSON, for specific words (rp.py); the reprints were not read page by page.
- Tesseract was not run by me beyond the supplied FLAGS files.
- No sheet outside 771-829; no shared file edited (src/latin/, data/tei-patches/ untouched). No commit, push, deploy.
