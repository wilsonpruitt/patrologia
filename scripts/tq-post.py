# applied after the OCR-table rows: POST += [(page, line, from, to, why)]   (plate rows the tables quote with different spacing)
T_ = 'OCR-TABLE row quoted with different spacing / accent than the line (translator reading, not plate-checked)'
POST += [
 (139, 44, 'as printed', 'Fr.', 'kt-apply wrote the sheet gloss «as printed» into the line; the plate prints the bare siglum Fr. after the numeral (verdict R, IMAGE-CHECK p0139.44)'),
 (139, 50, 'as printed', '[Fr. καὶ διὰ τί παρὰ τοῖς]', 'kt-apply wrote the sheet gloss «as printed» into the line; the plate prints this bracket (IMAGE-CHECK p0139.50 plate=)'),
 (233, 43, 'ἀνεν-αι', 'ἀνεν-', 'ἀνενόχλητος across lines 43-45: the gutter marks «αι» / «η» removed (table row p0233.43-45)'),
 (233, 37, 'μέλλου- τωι', 'μέλλου-', 'μέλλουσιν across the break: the junk «τωι» removed (table row p0233.37)'),
 (170, 10, 'τὸ,· προφητεύων', 'τὸ, προφητεύων', T_),
 (190, 16, 'λέγειγίνεται,ἔσταιαὐτῷ,?»', 'λέγει γίνεται, ἔσται αὐτῷ', T_),
 (278, 43, 'μηλοιΜαδιὰν', 'μηλοι Μαδιὰν', T_),
 (310, 3, 'ηγεῖσθαιπαθήματα', 'ηγεῖσθαι παθήματα', T_),
 (310, 5, 'προμαρτυρούμενον[Fr.', 'προμαρτυρούμενον [Fr.', T_),
 (314, 18, 'ἀνακεφαλαίωσις.Τοῦτό', 'ἀνακεφαλαίωσις. Τοῦτό', T_),
 (299, 45, 'ττισαιυος ἰς .» ,', '', 'image check R: no such text on the plate (junk at the line opening)'),
 (267, 24, 'ηʹ.  Τί', 'ηʹ. Fr. Τί', "HAND (coordinator): the siglum Fr. is printed (apparatus readers 15, 21, 23; plate); the table's stray row had deleted it"),
 (334, 8, 'αʹ.  Βλέπε', 'αʹ. Fr. Βλέπε', "HAND (coordinator): the siglum Fr. is printed (apparatus readers 15, 21, 23; plate); the table's stray row had deleted it"),
 (348, 6, 'ιδʹ.  Βλέπε', 'ιδʹ. Fr. Βλέπε', "HAND (coordinator): the siglum Fr. is printed (apparatus readers 15, 21, 23; plate); the table's stray row had deleted it"),
 (189, 1, 'κησιν (κατοί-κησιν)', 'κησιν', 'HAND (coordinator): undo translator gloss inserted into the Greek by a table row'),
 (193, 1, 'έκεινα (ἐπ-έκεινα)', 'έκεινα', 'HAND (coordinator): undo translator gloss inserted into the Greek by a table row'),
 (352, 45, 'ἐν (band letter)', 'ἐν', 'HAND (coordinator): undo translator gloss inserted into the Greek by a table row'),
 (353, 1, 'θος (πά-θος)', 'θος', 'HAND (coordinator): undo translator gloss inserted into the Greek by a table row'),
 (355, 1, 'νους (διακό-νους)', 'νους', 'HAND (coordinator): undo translator gloss inserted into the Greek by a table row'),
 (257, 30, 'θʹ.  Ἄκουε', 'θʹ. Fr. Ἄκουε', 'HAND (coordinator): the siglum Fr. is printed (apparatus reader 14); a table stray row had deleted it'),
 (273, 23, 'Εἰ δὲ χρόνου', 'θʹ. Εἰ δὲ χρόνου', 'HAND (coordinator/plate): scholion θʹ printed (crop read); a table stray row had deleted the numeral'),
]

# Greek-doubling audit repair 2026-12-07 (data/audits/GREEK-DOUBLING-AUDIT.md «## Repair»): kt-apply (pre-fix) wrote reading context twice into checked/; plate re-read for each row.
_D = 'HAND (doubling audit, plate re-read 2026-12-07): '
POST += [
 (235, 10, 'καὶ, συν- δέσμῳ', 'καὶ, συν-', _D + 'p0235 is clipped at the right edge; Google Books col. 464 prints «τῷ, καὶ, συν- / δέσμῳ διακρινομένην» (3rd occurrence: one word συνδέσμῳ); kt-apply had put «συν- δέσμῳ» on this line and left «δέσμῳ» on the next'),
 (235, 16, 'καὶ, συν- δέσμῳ', 'καὶ, συν-', _D + 'same as p0235.10 (Google Books: «τῷ, καὶ, συν- / δέσμῳ διακρινομένην»)'),
 (235, 38, 'κατὰ κατὰ', 'κατὰ', _D + 'plate «εἴτε κατὰ πρόσθεσιν» once'),
# HELD (alignment collapses in tq-044, see Repair in GREEK-DOUBLING-AUDIT.md): (298, 39, 'τὸ ἐνεργουμένη.', 'ἐνεργουμένη.', _D + 'Q.57 title: plate «τί ἐστι τὸ / ἐνεργουμένη.» (τὸ once)'),
# HELD (alignment collapses in tq-044, see Repair in GREEK-DOUBLING-AUDIT.md): (298, 40, 'ἐνεργουμένη.', '', _D + 'Q.57 title: «ἐνεργουμένη.» printed once (line 39); this line is the doubled copy'),
 (298, 46, 'ψιλῷ ψιλῷ', 'ψιλῷ', _D + 'plate «μὴ μόνον [ἐν] ψιλῷ λόγῳ» (ψιλῷ once; left edge blotted)'),
 (310, 13, '[κατὰ χάριν θεώσεως δηλονότι]', '[Marg. κατὰ χάριν', _D + 'plate: «τὴν διάθεσιν [Marg. κατὰ χάριν / θεώσεως δηλονότι], καὶ τῶν»: the bracket opens on this line (Merton splice leaf p310)'),
 (310, 14, 'Θεώσεως δηλονότι],', 'θεώσεως δηλονότι],', _D + 'bracket tail printed once, small theta (cf. the «θέωσις» of the second Marg. note)'),
 (332, 11, 'πως πως', 'πως', _D + 'plate «Εἰ δέ τινί πως δοκεῖ»'),
 (337, 17, 'φησιν φησιν', 'φησιν', _D + 'plate «καθά πού φησιν αὐτὸς ὁ Θεὸς»'),
 (346, 50, 'μέσος μέσος', 'μέσος', _D + 'plate «ὧν ἵστα- / ται μέσος ὁ Λόγος»'),
 (365, 37, 'γενομένην γενομένην', 'γενομένην [Fr. γενωμένην]', _D + 'plate «γενομένην [Fr. γενωμένην] τῶν ἀγομένων»: the doubled word was the bracketed variant mis-merged'),
 (374, 36, 'ἀηδίας [ἀλλ.', '[ἀλλ.', _D + 'plate: line 35 ends «ἀηδίας», line 36 opens «[ἀλλ. ἀειδίας]»'),
]
