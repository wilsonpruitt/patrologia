# SETUP2-B: reader B, 11103 Sermones centum, columns 1009C-1105D (stints S161-S166, chunks 0042-0078)

Read by eye, every printed line of a54 (control) against our Latin, sheet by sheet: c1009 to c1105 (1105 left column only; the package ends at 1105D). 49 sheets. Per-sheet log: `PASS-LOG-B.md`. Verdicts for all 589 flag rows: `FLAGS2-B.tsv` (column `verdict`). Patches: `tools/pass2-B.json` (18 patches; each `find` tested once in `sources/pl/tei/11103.xml` and once in its chunk). Nothing shared was edited.

## Patches (18)

Sense-changing (6):
- 1024A (0047) `fratrem` -> `fratres` (Intremus, fratres in cellam)
- 1025C (0048) `conscientiae` -> `conscientia` (intus conscientia perungitur)
- 1052B (0058) `orationis` -> `orationi` (case in the quotation; both prints)
- 1066D (0064) `junctae` -> `juncta` (Ruth III, agreement; both prints)
- 1071A (0065) `spirituales` -> `spiritualis` (case; both prints)
- 1071C (0065) `cibo` -> `cito` (Apoc. II 5, veniam tibi cito)

Lost or doubled text:
- 1010A (0042) dittography, the clause `et ex altera: Quaecunque vultis ut feceris (Tob. IV);` deleted once
- 1016D (0044) `segregare a conventu` -> `segregare se a conventu` (lost word)

Letters and stops:
- 1046A `adfaciem` -> `ad faciem`; 1049D `ex exhibitionem` -> `et exhibitionem`; 1050C `configtur` -> `configitur`; 1050D `dereliguerit` -> `dereliquerit`; 1071B `logo` -> `loco`; 1085A `veliunt` -> `vehunt`; 1104A `perfidu` -> `perfida`
- 1097D `inquam; auream` -> `inquam, auream` (a54 comma)
- 1100A locator `(Gal.II)` -> `(Gal. II)`

Anchor:
- 1102D (0077) the TEI has `<pb n="1102C"/>` twice; a54 sets band letter D beside "saecula. Amen." so the second pb becomes 1102D (no 1102D existed). The chunk patch changes the second `[1102C]` to `[1102D]`.

## PLATE faults (both prints, not patched; for the translator)
1010C `stanuum` and `mee` (g79 not eyeballed); 1023D `que` for quae; 1035C `cauticum` (second occurrence); 1038A and 1104A `(Psal. xcxiii)` (Ps. XCIII); 1051A `nequeumt`; 1051C `arbritrium`; 1059B `e us`; 1064B/C `mes ores` (messores); 1066A `habe` at line end; 1071C `digno te fructuoso`; 1077D `nobilitum`; 1080C `plenitudino`; 1083B `næc` (haec); 1089D `corum` for coram; 1104B `solummoao` (worn d); 1041 and 1049 `uuiversum`/`uuiversus` printed u-u; 1058D Greek `[τέλον]` (vowel before ν undecidable, for a Greek reader).

## VARIANT (prints differ; a54 rules, not patched)
1015D `Eccclesia` (g79 Ecclesia); 1018A `gustam` (g79 gustum); 1022C `Vtro` (g79 Viro); 1050B second `Regnabit Deus tuas` (a54 glyph worn, reads tuas; g79 tuus; the first, in the quotation, is clear tuus).

## Not patched on SETUP rulings
1090D `vulfur` (plate vul:ur worn); 1116D-1117A `judiees` is outside this package.

## Foot notes and margins
None. The only foot matter: the printer's signature `PATROL. CLXXVII.` under the left column of 1033, 1065 and 1097, and sheet numbers `33`, `34.`, `35` (1033, 1065-66, 1097-98). No footnotes, no asterisk or numbered apparatus on any sheet in the package.

## Paragraphs, stops, italics, locators
- Paragraph indents match ours at every break I checked (e.g. 1095C `Ierunt`, 1096B `Christus itaque`, 1100A `Dies itaque`). Sermon heads run on in the column as ours.
- Quotation bounds and italic edges match ours except two editor's-call notes: first words of some quotations roman on the plate, italic in ours (1029); 1102A `Et stellas.` upright on the plate, roman in ours.
- Stops: 1030B full stop; 1056D semicolon after `in te Belial`; 1012A dot before italic `declarabit`; 1067C locator `(Isai II)` printed after the 1 Cor. XII quotation (ours same).
- Band offset (not patched): 1105D letter sits beside the line `et odoriferi ... dispergendo`; ours anchors one line later, before `Judaicam`.

## What was not read
Nothing in 1009C-1105D is unread. The sheet c1105 right column (1106) is outside package B. g79 was eyeballed only at c1023; elsewhere g79 readings are the FLAGS OCR, so PLATE vs VARIANT for items listed above rests on the OCR except where noted.
