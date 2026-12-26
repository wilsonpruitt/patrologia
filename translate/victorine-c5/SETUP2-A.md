# SETUP2-A: reader A, idno 11082 De sacramentis, columns 187-248 (b54 sheets c0187-c0247)

All 31 sheets read, both columns, first line to last, with the flag rows; doubtful places enlarged x3 or more. Files: `tools/pass2-A.json` (26 patches, each find tested to occur exactly once in patched.xml and once in one chunk file), `FLAGS2-A.tsv` (669 rows, every verdict filled), `PASS-LOG-A.md` (entry per sheet).

## Patches (col, chunk, what the plate shows)

- 0191, chunk 0006: `locus fuit. in eo scilicet` -> `locus fuit in eo scilicet`. b54 sheet 191, col 191A line 17 (enlarged x3): "faciem abyssi tenebrarum locus fuit in eo scilicet": NO stop after fuit on the plate (only a wider word space); ours has a stray stop and a lower-case in.
- 0191, chunk 0006: `et quae prius aquae, erant factae` -> `et quae prius aquae erant factae`. b54 sheet 191, col 191D, line ends "et quae prius aquae" / next line opens "erant factae sunt aquae" (enlarged x3): no comma after aquae at the line end; ours has one.
- 0192, chunk 0006: `in illa unde facta et in ista` -> `in illa unde facta est et in ista`. b54 sheet 191, col 192D line 1 (enlarged): "in illa unde facta est et in ista quae facta est uno": plate has est after the first facta; ours lost it.
- 0195A, chunk 0007: `*Fiat lux, et* statim` -> `*Fiat lux; et* statim`. b54 sheet 195, col 195A line 14 (enlarged x3): "Deus : Fiat lux; et statim lux facta est (Gen. i)": a semicolon stands after lux (italic), not a comma.
- 0195B, chunk 0007: `*Fiat lux, et divisit lucem a tenebris; et vocavit lucem diem, et tenebras noctem [n: (ibid.)]*` -> `*Fiat lux: et divisit lucem a tenebris; et vocavit lucem diem, et tenebras noctem [n: (ibid.)]*`. b54 sheet 195, col 195B line 1 (enlarged x3): "dixit : Fiat lux : et divisit lucem a tenebris": a colon (spaced, with a speck under it) after lux, not a comma. Compare line 14 of 195A which prints a semicolon in the same words.
- 0196A, chunk 0008: `sermo spiritum: sic` -> `sermo spiritum; sic`. b54 sheet 195, col 196A line 4 (enlarged x3): "sermo spiritum; sic praecursor Joannes Christum;": a semicolon after spiritum; ours has a colon.
- 0196B, chunk 0008: `creatur lux, quando semetipsum` -> `creatur lux; quando semetipsum`. b54 sheet 195, col 196B, line "tur lux ; quando semetipsum agnoscere incipit" (enlarged x3): a semicolon after lux; ours has a comma.
- 0197D, chunk 0009: `bonum esse videtur; et utrumque` -> `bonum esse videtur, et utrumque`. b54 sheet 197, col 197D (enlarged x3): "esse videtur, bonum esse videtur, et utrumque non": comma after the second videtur; ours has a semicolon.
- 0207C, chunk 0012: `desernit tempora` -> `deseruit tempora`. b54 sheet 207, col 207C line 2 (enlarged x3): "deseruit tempora ordinans": u, not n; ours desernit is a non-word.
- 0208A, chunk 0012: `itaque cresudorum` -> `itaque creandorum`. b54 sheet 207, col 208A (enlarged x3): line ends "itaque creэn-" (the a worn to a reversed-c shape, then n), next line opens "dorum": creandorum. Ours cresudorum is a non-word (OCR). Plate letters crean-dorum.
- 0208C, chunk 0013: `tria continent-potestas,` -> `tria continent · potestas,`. b54 sheet 207, col 208C line 5 (enlarged x3): "haec tria continent · potestas, sapientia et bonitas": a raised point (middle dot) with a space either side, no hyphen. Ours has a hyphen and no spaces. Coordinator: the file has no other middle dot; if the pipeline cannot carry U+00B7, use a colon or leave the hyphen and mark it.
- 0209C, chunk 0013: `viderat aerum quoddam` -> `viderat aevum quoddam`. b54 sheet 209, col 209C (enlarged x3): "quem viderat ævum quoddam pro-|lixum": ae-v-u-m (v clear); ours aerum (r for v).
- 0211A, chunk 0013: `in tribus in Trinitas` -> `in tribus his Trinitas`. b54 sheet 211, col 211A line 1 of CAP. XII (enlarged x3): "Et inventa est in tribus his Trinitas ineffabilis": his (h-i-s), ours in.
- 0211A, chunk 0013: `divisium se ad` -> `divisim se ad`. b54 sheet 211, col 211A, next line (enlarged x3): "speciem divisim se ad cognitionem": ends -sim (the last letter m, a little blotted); ours divisium is a non-word.
- 0211C, chunk 0014: `Haec enim, omnia in causis` -> `Haec enim omnia in causis`. b54 sheet 211, col 211C (enlarged x3): "Hæc enim omnia in causis rerum consistunt": no comma after enim; ours has one.
- 0223C, chunk 0018: `in carae posita` -> `in carne posita`. b54 sheet 223, col 223C (line "humana in carne posita immaculata esse possit", enlarged check): carne; ours carae is a non-word.
- 0224C, chunk 0018: `ipse jure nominatur Spiritus autem` -> `ipse jure nominatur. Spiritus autem`. b54 sheet 223, col 224C (enlarged x3): "localis et ipse jure nominatur. Spiritus au-|tem increatus": a small light stop stands after nominatur, then the capital S; ours has no stop. (Faint on the plate, the capital makes it a sentence break.)
- 0226D, chunk 0019: `donum Dei est, quia donum est Patris` -> `donum Dei est; quia donum est Patris`. b54 sheet 225, col 226D (enlarged x3): "donum Dei est; quia donum" - semicolon after est (comma in ours).
- 0227B, chunk 0019: `Cum antem quae in Deo` -> `Cum autem quae in Deo`. b54 sheet 227, col 227B (enlarged x3): "Cum autem quae in Deo": second letter u, not n; ours "antem" is a non-word.
- 0227D, chunk 0019: `Spiritus sanctos; sed non solus` -> `Spiritus sanctus; sed non solus`. b54 sheet 227, col 227D: "bonus Spiritus | sanctus ; sed non solus" - ending -us (native size, clear u); ours sanctos.
- 0228C, chunk 0019: `quia de ipsa solo magis` -> `quia de ipso solo magis`. b54 sheet 227, col 228C (enlarged x3, line "quia de ips? solo magis dubitari"): final letter of ipso is a small closed round bowl, same shape as the o of the line above (de ipso solo, first occurrence, clear); no a-tail seen; type slightly worn. Moderate confidence.
- 0233D, chunk 0022: `quod voluit sed quod voluit,` -> `quod voluit · sed quod voluit,`. b54 sheet 233, col 233D last-but-one line (enlarged x3): "quod voluit · sed quod vo-|luit": a raised point stands after voluit; ours has no mark. Coordinator may render the raised point as a colon/semicolon per house rule.
- 0239B, chunk 0023: `in ambignum,` -> `in ambiguum,`. b54 sheet 239, col 239B first lines (enlarged x3): "in ambi-|guum, ut non facile": the second line opens guum with a clear u; ours ambignum.
- 0240C, chunk 0024: `est bonum quod voluit; et quod noluit` -> `est bonum quod voluit: et quod noluit`. b54 sheet 239, col 240C line 2 (enlarged x3): "bonum quod voluit : et quod noluit malum" - two stacked dots (colon) after voluit; ours semicolon.
- 0246A, chunk 0026: `Et sunt alta multa fortassis` -> `Et sunt alia multa fortassis`. b54 sheet 245, col 246A line 1 (enlarged x8): "Et sunt alia multa fortassis": letters a-l-i-a, the third a short stem without crossbar (dot worn); a t would show an ascender and bar as in "multa" next to it. Ours alta.
- 0247B, chunk 0027: `quando facita est sapientia` -> `quando facta est sapientia`. b54 sheet 247, col 247B line 1 (enlarged x3): "quando fac ta est": letters f-a-c-t-a with a small gap between c and t, no i; ours facita has an extra i.

## Plate faults of b54 itself (PLATE in verdict, not patched)

- 0202D: "servi utem" (gap) and "religit" with a blot over the d (redigit).
- 0203D: con-|ruptione (reprint corruptione); head CAP. XXVIII prints "comme" / "morantur" without a hyphen.
- 0214D: "quiquid" (reprint quidquid). 0216C: "non potet" for potest. 0216D: black smear over "utrum".
- 0218A: "conspisciuntur". 0218C: head prints "Exvlicatio" (worn p).
- 0219B: "visibila". 0220C: "quood". 0223A: "Creato rem vero spiritum" printed as two words.
- 0235D: "noc voluntas Dei", first letter pale, no ascender seen (doubt; kept). 0240B: "honum" (h printed for b). 0248A: "habueruut".

## Notes and new flags (not patched)

- Heads printed at the TOP of a column on b54 (CAP. VII at 193A, XVII at 200A, XXV at 203A, IV at 208A, VII at 209A, VI at 219A, XXV at 227A, and others) stand in ours before the column anchor, at the end of the previous column. Left as is.
- 205B: [CAP. I.] is run in on the plate but separate in ours. 233D/234C and 245C/246C: the PARS QUARTA / PARS QUINTA title blocks are set as four display lines on the plate and carried in one head in ours.
- A word split by a hyphen at a column end stays whole in the earlier column (continebatur 190D, approbando 240D): house rule, unchanged.
- 208C patch uses a middle dot with spaces; the file has no other raised point, so the coordinator may prefer a colon. Same for 233D. 228C (ipso) is a moderate-confidence reading of a worn final letter.
- 212D (end of CAP. XVI) has no full stop on the plate and none in ours; 226B head CAP. XXIII likewise.
- Italics and [n:] parentheses were compared; no wrong start or end of an italic span found beyond the house convention of the note sitting inside the italic span. No missing paragraph indent was seen that needs reporting.
- FLAGS2 verdicts: default text is "read at b54: ours agrees with the plate; OCR noise" (650 rows); 9 rows say PATCH pass2-A; 10 rows say PLATE. Defects found that were not on any flag row appear only as patches or in PASS-LOG-A.md.

## Not done

- Nothing unread within 187-248. No Werner comparison beyond using his reading as a pointer. No commit, push, deploy, paid API, sub-agent or chunker used.
