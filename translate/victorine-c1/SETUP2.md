# SETUP2: line-by-line pass over cols 101-190 and 197-202 of Benjamin major (11527)

Control plate s262 (1855), native 300 dpi, half-page crops, 3x enlargement where a letter was doubtful. Our Latin set against the plate line by line, both columns of every sheet, bands A-D: sheets 101-189 odd, 197, 199, 201 (48 sheets, PASS-LOG.md line per sheet). Sheets 191, 193, 195 were done by the setup pass. Patches live in `tools/extra11527.py` (11 lines, run as `python3 tools/build_patch11527.py tools/extra11527.py`: "20 patches ok", 9 from setup + 11 here); `data/tei-patches/11527.json` regenerated. The same change was made once in the chunk in `src/latin/11527/`, except 0145A (anchor move) as noted.

## Patches (all confirmed on the plate)
| col | chunk | stint | change |
|---|---|---|---|
| 0104D | 0016 | S50 | `ignoscere debuerunt. Hic` -> `ignescere debuerunt. Illic` |
| 0114C | 0020 | S51 | `augustet` -> `angustet` |
| 0124D | 0024 | S51 | `bibamus, eras enim moriemur` -> `cras` (I Cor 15) |
| 0129C | 0026 | S52 | `magnalis suis` -> `magnaliis` (plate's own misprint, patched to the plate letters; flagged) |
| 0143D | 0031 | S53 | rubric `temperatur cuigue amor` -> `cuique` (chunk had the rubric twice, head and ## line) |
| 0144B | 0031 | S53 | `Propitiatorii nostri claritatis dignitatem` -> `claritas dignitatem` |
| 0145A | 0032 | S53 | head CAPUT X moved: `[0145A]` anchor now above the head (plate: head is first on col 145, top of A band); TEI div2 changed to match |
| 0153A | 0035 | S53 | `liceat vinhaerere` -> `liceat inhaerere` |
| 0172C | 0043 | S54 | `millite, et considerate` -> `mittite` |
| 0186C | 0049 | S56 | `Ut quid superbie terra` -> `superbis` (Eccli X) |
| 0202A | 0054 | S56 | `mysticorum intellectum sententiis` -> `intellectuum` (plate, genitive plural) |

Minor, not patched: 102B plate `facit;` vs ours `facit,`.

## New flags (appended to FLAGS-S50..S56.tsv, status open; s262 itself prints the fault, ours = plate, not patched)
0107D vectibus/vestibus; 0110A sipi (sibi); 0113A areae (arcae); 0118C "omnino et corporea" (incorporea); 0129C magnaliis; 0160D "ad utroque" (ab); 0162D Flius; 0165A plate "legit" vs ours "tegit" (sense is ours; left); 0169A "domum Dei" (donum); 0176A "it saepe" (fit); 0184D line-end "desetor" (deserto), 185A resumes "deliciis affluens"; 0197A sapentiam.

## Checks
Book heads LIBER TERTIUS (107/108), QUARTUS (135/136), QUINTUS (167/168) kept as is (ruling 3). CAPUT X head at 0145A placed. Heads inside text left alone. The foot of 201/202 carries the head of the next work (TRACTATUS DE MEDITANDIS PLAGIS ... CIRCA FINEM MUNDI EVENIENT); our text ends at 202B, correct. The 364 sweep flags were not tracked as a list; those falling on these pages were seen in passing, and every difference found was patched or flagged above.

## Not done
No translation, chunker, commit, push, deploy or English touched; chunks 0000-0011 untouched. No separate pass over the 364 flag list. Italics bounds were not a dedicated pass (captured only where obvious).
