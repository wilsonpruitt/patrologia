# applied after the OCR-table rows (hand rows that undo a translator gloss a table row wrote into the line, and Gale/codex-Gudianus folio-marker residue «(» that the build drops)
_G = 'HAND (builder): translator gloss written into the line by a table row is undone'
_F = 'HAND (builder): residue of a codex Gudianus folio marker «(104 b)»-type (the markers are not carried; IMAGE-CHECK / OCR table says so)'
POST += [
 (646, 1, 'A + …κὸς', 'κὸς', _G + ' (band letter A + word tail)'),
 (700, 1, 'λαβαῖς` (συλ-λαβαῖς)', 'λαβαῖς', _G + ' (συλ-λαβαῖς)'),
 (764, 1, '[A] -στου', 'στου', _G + ' (band letter A)'),
 (659, 1, '(ΙΟθέμις', 'θέμις', _F + '; IMAGE-CHECK p0659.01 plate=θέμις (Gale 180a marker)'),
 (662, 32, '(Ιτως ', '', _F + '; IMAGE-CHECK p0662.32 plate=πέφυκεν (Gale 183a marker)'),
 (609, 2, '( Φασὶ', ' Φασὶ', _F),
 (701, 14, 'νασθαι(.', 'νασθαι.', _F + '; OCR table am-031 p0701.14 stray high'),
 (748, 30, '(̔', '', _F + '; OCR table am-042 p0748.30 stray note call'),
 (768, 51, 'λοφυῶς(', 'λοφυῶς', _F + '; OCR table am-047 p0768.51 lone «(» high'),
 (765, 49, 'ἀπάντων(.»', 'ἀπάντων.»', _F + '; IMAGE-CHECK p0765.49: the «(» is the call of source note (68)'),
 (744, 2, 'μηδενὶ λόγῳ', 'μηδενὶ λώγῳ', 'HAND (builder): p744.02 «λώγῳ» is Migne\'s misprint (M, read by image reader M; on the cruces page, not applied): the table row had also corrected ω/ο; the printed form is restored'),
 (742, 17, 'evve s e vιθα qua i̔viθr Blτ aθη', '', 'HAND (builder): Latin-column leak in front of the restored words (IMAGE-CHECK p0742.17 verdict R, no Greek lost)'),
 (669, 47, ' ΟΙsἰ  εb ci', '', 'HAND (builder): leaked marks at the line end (OCR table am-024 p0669.47 stray, high)'),
 (742, 13, 'τό· τό· Οὐδὲν', 'τό· Οὐδὲν', 'HAND (builder, built-Greek screen): OCR doubling of «τό·»; IMAGE-CHECK p0742.13 reading BIM plate=«τό· Οὐδὲν ἔκρινα εἰδέναι ἐν ὑμῖν» (one τό)'),
 (742, 14, 'ἐσταυρωμένον· ἐσταυρωμένον.', 'ἐσταυρωμένον.', 'HAND (builder, built-Greek screen): OCR doubling; IMAGE-CHECK p0742.14 comment plate=«ἐσταυρωμένον. Ὥσπερ» (one word, full stop)'),
 (576, 10, '(iς μεταδέ-', 'μεταδέ-', _F + '; POST-G7 row 1 (built «(iς μεταδέδωκεν» → «μεταδέδωκεν»; the line text is «(iς μεταδέ-», word runs on «μεταδέ-|δωκεν»), plate read 2026-12-07 [BIM]: folio marker «(… b)», digits blotted'),
 (633, 55, 'Ιv,', '', 'HAND (builder): POST-G7 row 4 (built «καΙv,» → «κα»; the line text is «Ιv,» after «κα-» at col 1153), plate read 2026-12-07 [BIM]: «Ιv,» is a stray, not printed in the Greek column; the word runs on «κα-|ταστήσας» at col 1156'),
]

# Greek-doubling audit repair 2026-12-07 (data/audits/GREEK-DOUBLING-AUDIT.md «## Repair»)
_DA = 'HAND (doubling audit, plate re-read 2026-12-07): '
POST += [
 (673, 22, 'ντα ὁ', 'ὁ', _DA + 'plate: line 21 ends «ἔχει τὰ», line 22 opens «(ὄ)ντα ὁ καὶ πρὶν εἶναι τὰ ὄντα» (the ὄ clipped in our scan): «ὄντα» once there; OCR had it at the end of line 21 as well as the fragment «ντα»; the word kept at the end of line 21, the fragment dropped (same joined text)'),
 (743, 15, 'ᾧ ᾧ', 'ᾧ', _DA + 'plate «ἐφ᾿ / ᾧ δυνηθῆναι»'),
]
