# SETUP2-C: reader C, 11103 Sermones centum, columns 1106A-1210A (stints S167-S172, chunks 0079-0119)

Read by eye, every printed line of a54 (control) against our Latin, sheet by sheet: c1105 (right column, 1106, only) through c1209 (ends at 1210A, "qui est Deus benedictus in saeculorum saecula. Amen."). 53 sheets (c1105 half). Per-sheet log: `PASS-LOG-C.md`. Verdicts for all 656 flag rows: `FLAGS2-C.tsv` (column `verdict`). Patches: `tools/pass2-C.json` (35 patches; each `find` tested once in `sources/pl/tei/11103.xml` and once in its chunk, by script). g79 was used for doubtful letters. Nothing shared was edited.

## Patches (35)

Sense-changing:
- 1129A (0087) `licentiorum` -> `licentiorem` (usum licentiorem; case ending)
- 1148A (0095) `nemorosa` -> `nemorosae` (ut valles nemorosae)
- 1159C (0099) `exstingnuntur` -> `exstinguuntur`
- 1177D (0106) `mirera` -> `misera` (VARIANT, a54 slip; g79 misera)
- 1181B (0107) `contidis` -> `confidis`; `meditate` -> `meditare`
- 1196B (0114) `ligurantur` -> `figurantur`
- 1198D (0115) `vestita` -> `vestitu` (in vestitu deaurato)
- 1200B (0115) `ceruit` -> `cernit`

Lost text:
- 1206B (0118) `corporaliaper dexteram` -> `corporalia. per dexteram` (stop and space lost)
- 1162B (0100) opening guillemet before `Hinc David` (both prints)
- 1110D `congruedici` -> `congrue dici`; 1200A `magni fica` -> `magnifica` (hyphen lost at line break)

Letters and stops:
- 1111A `Ibi:` -> `Ibi`; 1120D `concinit, ubi`; 1122C `fidelium. Barba`; 1124C `scelera, quae`; 1141A `(Ose. X)*.` full stop before quia; 1151A `animam,` comma removed; 1152A `vocent, quia`; 1153A `Ut, jam`; 1180C `Verbi gratia:`; 1191B `canticorum`; 1193D `multi!` -> `multi` (neither print has the mark)
- 1126D `ab ingressu`; 1160C `jutitia` -> `justitia` (VARIANT, a54 slip); 1177B `eece` -> `ecce` (VARIANT, a54 slip); 1201D `aeargentatae` -> `deargentatae` (VARIANT, a54 slip)
- 1111B locator `(Ibid.)`; 1116A `(sic)` without inner spaces; 1161B stray `>` after `(Hebr. IV)` removed

Italics:
- 1150B locator `(Joan, I)` roman, outside the italic; 1171C colon after the quotation is roman; 1175D lost full stop after `oculos ejus`; 1208D `Si` roman, italic opens at `enim`

## PLATE faults (both prints, not patched; for the translator)
1116D `comtemptis`; 1135B locator `(Prov, xiv)` with a comma; 1140A `blaphemiae`; 1149D/1150A `transcuntes` (transeuntes); 1167D `Virorsmaragdi` fused; 1183D/1184A `subje-|tos` (subjectos); 1184B Rom. xv `ad confirmandus promissiones` (Vulgate confirmandas; the glyph is u-shaped at zoom); 1193D locator `(I Cor. ii)` for xi (the later one at 1194D reads xi); 1191/1192 `copiosor` at the boundary; 1202B `Beatus a utem` (gap inside the word).

## VARIANT (prints differ; not patched, or patched as noted above)
1123B `noster.` and 1123C `volvitur.` (a54 full stop, g79 comma; ours comma); 1123B `praesta re` (a54 gap, g79 praestare; ours a54); 1124D `prole virtutum; ac` (doubtful speck); 1113A `qua dicit` (worn); 1150D `Unde. quia`, `exstitit. nemo` (worn commas); 1155 `calamos. sphaerulaeque`; 1159/1160A `incedamus, ut` (speck); 1197A `factum, Allegoria` (a54 blob, g79 comma; ours comma); 1197B `(Eccl, IX)` (a54 comma-tailed mark; g79 `Eccl.`; ours a54); 1198A-B `butyrum et mel, cum` (doubtful blob); 1198C `(Cant. IV).` stop lost at the a54 line end, present on g79 and ours; 1201C `quod optima` (a54 worn o); 1206C `Videamus, itaque` (a54 tiny speck, g79 none; ours none). g79-only variants stand as a54 has them.

## Not patched on SETUP rulings
1116D-1117A `judiees` (left); missing full stops after the heads XVIII, LXX and LXXIX are the print's; the chunk-made "(cont.)" heads and doubled paragraph marks at chunk starts are artefacts. 1185B the Ps. xxx locator is roman between two italic runs in print; ours keeps it inside one italic span (convention).

## Foot notes and margins
None. The only foot matter: the printer's signature `PATROL. CLXXVII.` under the left column of 1129, 1161 and 1193, with sheet numbers `36`, `37`, `88` (as printed). No footnotes, asterisks, numbered apparatus or marginal notes on any sheet read. A black scan edge runs down the right margin on some sheets (c1175, c1199, c1203) with no text in it; the left edge of 1205A is slightly clipped on a54 (g79 and ours complete).

## Paragraphs, stops, italics, locators
- Paragraph indents match ours at every break checked. Heads and title numbers SERMO LXVII-XCIX agree; SERMO C (In festo sanctae Crucis) begins at the foot of 1206D/top of 1207A.
- Layout the print has and ours runs on (no patch): 1111B two verse lines; 1130B five verse lines and the indented `Haec omnia, fratres` paragraph; 1133C five Horace lines with the locator on its own line; 1135C five verse lines; 1164D-1165A the rhythmic verse (`Quantum tui gratulentur ...`) one line each, indented. Heads in print use a spaced em dash where ours has `--`.
- Locators compared digit by digit and agree except 1135B (comma) and 1193D (ii for xi, plate fault). 1185B see above.
- Quotation bounds agree except the points patched above.

## What was not read
Nothing in 1106A-1210A is unread. The sheet c1105 left column (1105) is outside package C; sheet c1209 below the rule at the foot of 1210A (the next work, De Assumptione B. Virginis) is outside the package. g79 was checked only at doubtful letters and stops, not line by line.
