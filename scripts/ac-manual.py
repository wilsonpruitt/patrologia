# hand patches for ac-tables.py (exec'd inside it: MANUAL is a list of (page, line, from, to, why)).  `from` is matched on the line AFTER the band strip and the removal of note calls.
# Maximus, Acta (2026-12-07).
RR = 'image-check R / plate (kt-apply NOT FOUND, line-break word): '
MANUAL += [
 (62, 44, 'ἱερατικοῦ τὰγ', 'ἱερατικοῦ τάγ-', RR + 'τάγ-|ματος'),
 (64, 15, 'τῶν Ρω', 'τῶν Ῥω-', RR + 'Ῥω-|μαίων'),
 (64, 31, 'τι -', 'τι', RR + 'τι νομοθετοῦντας (the word is completed on the next line)'),
 (64, 32, 'μδετοῦντας', 'νομοθετοῦντας', RR + 'τι νομοθετοῦντας'),
 (66, 45, 'μὴ κοι', 'μὴ κοινω-', RR + 'κοινω-|νῆσαι'),
 (74, 55, 'ἐνε-', 'ἐνερ-', RR + 'ἐνερ-|γείας'),
 (84, 55, 'κατὰ συ', 'κατὰ συ-', RR + 'συ-|νήθειαν'),
 (84, 56, 'ἤθειαν', 'νήθειαν', RR + 'συ-|νήθειαν'),
 (88, 11, 'αὐτὸν γιν', 'αὐτὸν γινο-', RR + 'γινο-|μένων'),
 (72, 36, 'τούτων( αἰτίαι', 'τούτων αἰτίαι', 'stray parenthesis (image check stray); the same row\'s «same» reading is NOT applied: the clause keeps the printed words (T note; the verbless clause is Anastasius\'s reading, RUN.md)'),
 (76, 5, 'αἱρετικοῖς(δέξασθε', 'αἱρετικοῖς (δέξασθε', 'space before the printed parenthesis (image check: (δέξασθε plate; the closing parenthesis is not printed)'),
 (104, 4, 'ψεῦ-  vε, i i', 'ψεῦ-', 'specks at line end (table stray row)'),
 (104, 5, 'Ὅτανvε,', 'Ὅταν', 'specks joined to the word (table stray row)'),
 (106, 4, 'ἡ ἄ-', 'ἡ ἀ-', RR + 'ἀ-|ΐδιος'),
 (106, 5, 'vιος', 'ΐδιος', RR + 'ἀ-|ΐδιος'),
 (106, 6, 'τῶν εὐπρ', 'τῶν εὐπρο-', RR + 'εὐπρο-|σδέκτων'),
 (106, 7, 'δέκτων', 'σδέκτων', RR + 'εὐπρο-|σδέκτων'),
 (69, 1, 'ΠΡΟΣ ΑΝΑΣΤΑΣΙΟΝ ΜΟΝΑΖΟΝΤΑ.', 'ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΑΒΒΑ ΜΑΞΙΜΟΥ ΠΡΟΣ ΑΝΑΣΤΑΣΙΟΝ ΜΟΝΑΖΟΝΤΑ.', 'plate p0069 read by blind reader R1 and the coordinator: the full-width head prints «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΑΒΒΑ ΜΑΞΙΜΟΥ / ΠΡΟΣ ΑΝΑΣΤΑΣΙΟΝ ΜΟΝΑΖΟΝΤΑ.» clean, two lines, nothing between (one title paragraph; the table row\'s «…» was shorthand for the line break)'),
 (72, 55, 'ὑπερήφανον καὶ]', 'ὑπερήφανον καὶ', 'line-end bracket artefact dropped; nothing else changed (the table row\'s «… καὶ» was shorthand)'),
 (95, 1, 'Ασαιτὸν', 'σαι τὸν', 'plate p0095 line 1 seen 2026-12-07: band letter Α stripped, space restored; the plate prints τὸν (a speck after ν), NOT τὸ: the table\'s τὸν→τὸ is not applied'),
 (107, 1, 'Αθεορῆμον', 'θεορῆμον', 'plate p0107 line 1 seen: band letter A stripped; the plate prints ONE ρ (θεορῆμον): the table\'s θεορρῆμον is not applied, no note'),
 (82, 4, 'ἔστι]', 'ἔστι', 'plate p0082 line 4 seen: «ἔστι» printed with the accent; only the line-end bracket is dropped (the table\'s ἐστι is not applied)'),
 (60, 36, '[, τὸν', ', τὸν', 'note call (a) «Anast. legit γενομένου», not a bracket (RUN.md; image check)'),
 (72, 19, 'ὥρισεν ὁ', 'ὥρισεν [προώρισεν] ὁ', 'Migne\'s bracket as printed (image check R: bracket opens and closes on this line)'),
 (70, 1, 'AΝΑΣΤΑΣς.', 'πατράσιν ἡμῶν ἁγίοις γνώριμα καταστῆσαι ταῦτα, τῆς αὐτῆς χάριν αἰτίας.', 'RESTORED-LINES: the two lines at the head of col. 133 read at the plate by the coordinator (Kraken\'s line 1 was the Latin heading leaked)'),
 (113, 35, 'τὸν Κύ-', 'τὸν Κύριον.', 'RESTORED-LINES: «ριον.» (italic) completes «τὸν Κύ-|ριον», read at the plate'),
 (113, 40, 'Θεο', 'Θεοτ.', 'heading «Θεοτ.» (theotokion), Latin and sister headings'),
 (111, 16, 'Θεοτ', 'Θεοτ.', 'heading «Θεοτ.» (point lost)'),
]
UNDROP = {(70, 1)}
EXTRA_DROPS_ADD = {(69, 45): 'Latin foot-note OCR «Μxvι,» (row withdrawn, RUN.md): not Greek text', (93, 2): 'heading fragment «η» (OCR of the heading band; the heading is p0093.01 + .04-.05)', (93, 3): 'heading fragment «αι ΡοvΤι» (as above)'}
MANUAL = [m for m in MANUAL if m is not None]
