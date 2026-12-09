# DN plate fixes (plate-fix translator, 2026-12-09)

Corpus rule GLOSSARY § 9 with § 16's clarifications, applied site by site: **(a)** the plate construes, so it is translated (a T note names a Migne variant only where it would change the English meaningfully); **(b)** the plate fails grammatically or names nothing and Migne's apparatus gives a reading that does, so the English follows the variant, T note with cycle.number; **(c)** a misprint whose intended word is certain, so the English translates the intended word, T note giving the plate's letters. Text = `raw/kraken/dionysius-dn/checked/`; variants = `notes/result-1.jsonl` as verified (`notes/VERIFY.md`, `notes/MATERIAL.md`). Every plate reading below marked *zoomed* was read by the plate fixer at 600 dpi. Notes keep their numbers; a new note took the next free number in its chunk, with its marker in the same edit (so marker order in the prose is not always 1…n; every marker has one definition and every definition its marker, checked by script). "Cordier's facing Latin" = Balthasar Cordier's Latin column on the same Migne page.

## 1. Image-check findings, print errors, stint doubts and the four `checked/` items

| chunk | tag | plate | rule | English before → after | note |
|---|---|---|---|---|---|
| dn-001 | p0293.13–14 | καταδεί-\|σασθαι, call 99 (no word) | b (c1.99 «καταδήσασθαι, M. S. P. … Lege καταδείξασθαι») | unchanged ("that we show") | T note 17 added; OCR row added (kind `print`) |
| dn-001 | p0294.06 | ἀγνωσία (nominative, no subscript; the raised ² is call c2.2) | a (c2.2 γρ. ἀγνωσίας named) | "For to the unknowing itself of the superessentiality … the superessential science is to be referred" → "For the unknowing of the superessentiality itself, above word and mind and essence: to it the superessential science is to be referred" (pendent nominative taken up by αὐτῇ) | T note 16 added; row → `stray` (» = call), reading ἀγνωσία |
| dn-001 | p0296.10 | ὑποοτάσεων | c | unchanged "hypostases" | T note 19 added; row → `print` |
| dn-001 | p0296.26 | μεριοτῶν | c | unchanged "partitioned" | T note 18 added; OCR row added (`print`) |
| dn-002 | p0297.10 | αὐτῆς (η and final ς, zoomed) | c (αὐτή; no variant) | unchanged "but itself universally ungraspable" | T note 18 added; row → `print`; added to PRINT-ERRORS |
| dn-003 | p0319.12 | «το» = call numeral 70 | – | unchanged | row reworded; token removed from checked/ (and ruled/) |
| dn-003 | p0320.29 | οὐδεμιάς (acute) | c | unchanged | T note 27 added; row → `print` |
| dn-003 | p0320.29 | καὶ Πνεύματος | a (c2.81 καὶ ἁγίου Πνεύματος, S. P. D. Ch.) | unchanged "and of the Spirit" | T note 28 added |
| dn-004 | p0325.23 | προσαγωγῇ | a (c3.34 παραγωγῇ D. P. Sc. Sar.; προαγωγῇ S.) | unchanged "bringing-to" | T note 14 extended; row amended |
| dn-004 | p0325.37 | ἐν τοῖς μεριστοῖς, ἡνωμένος ἑαυτῷ | a (c3.37 S. ἐν τοῖς ἀμερίστοις, ἡνωμένως ἐν ἑαυτῷ: inverts) | unchanged "unpartitioned in the partitioned" | T note 19 added |
| dn-004 | p0326.04 | ἡνωμένα 37* καὶ (no point) | a (37* «Ἴσως ἡνωμέναι. Edit. Patrol.») | unchanged ("none the less united even after") | T note 20 added; OCR row added; point removed from checked/ (and ruled/) |
| dn-004 | p0324.25, p0325.03 | call 9 (not a stop); ὅ τι | (P) / a | unchanged | rows amended |
| dn-006 | p0348.45 | τἀγ‘θοῦ | c | unchanged "from the Good" | T note 15 added; row → `print` |
| dn-007 | p0351.40 / p0352.02 | «(ὅθεν καὶ κάλλος λέγεται)» closes on p0351.40; the mark after μεθ᾿ ἑαυτοῦ is call 9 | a | unchanged (English already closed after κάλλος) | T note 3 rewritten; both rows amended; closing bracket added to checked/ (and ruled/) p0351.40 |
| dn-007 | p0351.29 | διαιρετέον (no α-) | a | unchanged | T note 2 and row amended |
| dn-007 | p0352.16 | πᾶσον | c | unchanged "every" | T note 7 added; row → `print` |
| dn-007 | p0353.49 | ἵνα (the plate prints it; ἕνα was Kraken's) | a (c4.30 καί for ἢ, no sigla) | unchanged | T note 6 rewritten ("the plate prints ἵνα"); row → `ocr` |
| dn-008 | p0355.11 | ἱερωτικὰς (Migne's print, a non-word; no foot entry on it) | c (ἐρωτικάς: Cordier's facing Latin «in amatoriis de Deo sermonibus»; c4.44 S. θεολογικὰς ἐρωτήσεις named) | unchanged "erotic theologies" | T note 5 rewritten (misprint of the page, not of the OCR); row → `print`; added to PRINT-ERRORS |
| dn-009 | p0357.09 | φύσικὸν (two accents) | c | unchanged "natural" | T note 11 added; row → `print` |
| dn-010 | p0362.01 | Διὸ (zoomed; the image check's doubts row «Διὰ» overruled) | a | unchanged "wherefore" | T note 6 rewritten; row → `ocr` |
| dn-011 | p0365.12 | Ἢ | a | unchanged "or" | T note 6 rewritten; row → `ocr` |
| dn-011 | p0365.41 | ἢ ἀγαθόν (zoomed: no subscript) | a (c5.27 ᾗ ἀγαθόν, S. P. D. named) | "God knows evil as good" → "God knows evil or good" | T note 8 rewritten |
| dn-013 | p0408.11 | ἕνωσιν ⁿ) ἀλλὰ (bracket present) | a | unchanged (English already closed there) | T note 2 rewritten; row amended |
| dn-015 | p0429.11 | φύσιν ⁹⁸ (no bracket) | a (c5.98 τὸ αὐτὸ παρὰ φύσιν, M. Sc. named) | 'to say "contrary to nature" [?];' → 'as to saying "contrary to nature":' (articular infinitive) | T note 6 rewritten; [?] removed; row → `stray` |
| dn-015 | p0429.16 | ξωοῖ | c (c5.100 named) | unchanged "makes alive" | T note 9 added; row → `print` |
| dn-015 | p0429.25–26 | ἀνυμνή-\|σαι. | a | "or however one may hymn" (ἀνυμνήσειε) → "or however it may be for one to hymn" (the infinitive ἀνυμνῆσαι) | T note 8 rewritten; row amended |
| dn-016 | p0433.14 | λόγοο, | c | unchanged "reason" | T note 26 added; OCR row added (`print`) |
| dn-016 | p0435.27 | οἴσεται (Migne's print; "will bear") | c (εἴσεται: Cordier's facing Latin «sciet omnia»; no variant) | "will know [?]" → "will know" | T note 16 rewritten; [?] removed; row → `print`; added to PRINT-ERRORS |
| dn-016 | p0437.02 | ωορᾶς | c | unchanged "transport" | T note 27 added; row → `print` |
| dn-017 | p0446.04 | η with breathing + grave, no subscript (breathing unresolved at 600 dpi) | a (read as ἣ) | "by which, through abundance of what is able, it empowers" → "which, through abundance of what is able, empowers" | T note 19 added; row → `doubt`, reading ἣ |
| dn-017 | p0446.34 | εὐθυμοσύνας | a (c6.40 εὐθημοσύνας P.) | unchanged "good cheer" | T note 6 rewritten |
| dn-017 | p0447.05–06 | ἀδιά-\|λυτον | a (c6.42 εὐδιάλυτον μονήν, P., faint: the opposite sense) | unchanged "indissoluble" | T note 18 added |
| dn-018 | p0457.23 | αὐτὸ τὴν θείαν ἑτερότητα | a (c6.75 on the same line: D. adds εἰρήσεται, P. εἴρηται) | "the divine otherness itself" → "this very thing, the divine otherness" | T note 10 rewritten; T note 16 added (c6.75) |
| dn-018 | p0457.45 | ὁμοίως | a (c6.79 ὁμοίοις P. Sc. Sar.) | unchanged | row amended (variant named), no note |
| dn-018 | p0458.40 | ἑλικοειδὲς (the plate prints κ) | a | unchanged "spiral" | T note 15 rewritten (Calfa no longer the authority); row → `ocr` |
| dn-019 | p0469.35 | ἄφθαστα (σ) | c (ἄφθαρτα: Cordier's facing Latin «et incorrupta»; no variant) | "the unovertaken" → "the incorruptible" | T note 7 rewritten; row → `print` |
| dn-020 | p0476.07 | ἐσγάταις | c | unchanged "uttermost" | T note 19 added; row → `print` |
| dn-020 | p0476.23 | οὐχ ἂν | a | unchanged | row amended |
| dn-020 | p0477.36 | τιθέμεθα. (full stop ending the question) | c (point) | unchanged (question kept) | row → `print`; added to PRINT-ERRORS |
| dn-020 | p0477.42 | ἄλλη θεότητα | c (ἄλλην; no variant) | unchanged "another" | T note 20 added; row → `print`; added to PRINT-ERRORS |
| dn-020 | p0477.48 | (οὐχ ²⁵ ὄντας) | a | unchanged "(as they are not)" | OCR row added; checked/ (and ruled/) οὐκ → οὐχ; result-1.jsonl c7.25 anchor re-pointed to οὐχ |
| dn-021 | p0485.22 | κῦρος/κύρος | – | unchanged | row amended (accent immaterial) |
| dn-022 | p0489.28 | ταύτην (acute on υ, nothing on η) | c (ταὐτήν: Cordier's facing Latin «una et eadem»; no variant) | unchanged "same" | T note 4 rewritten; row → `print`; added to PRINT-ERRORS |
| dn-022 | p0489.40 | πρὸς παντὸς ἑνὸς (ς zoomed) | c (πρό: the same phrase printed πρὸ at p0490.35; Cordier «ante omne unum»; c7.45 παντὸς αἰῶνος D. named) | unchanged "before" | T note 5 rewritten; row → `print`; added to PRINT-ERRORS |
| dn-022 | p0490.12 | ἔστα. | c | unchanged "will be" | T note 14 added; row → `print` |
| dn-022 | p0491.04 | Οὐδεμία (a round Ο with an ink fleck, not Migne's narrow Θ) | – | unchanged | row amended; checked/ (and ruled/) Θὐδεμία → Οὐδεμία; row removed from PRINT-ERRORS |
| dn-022 | p0491.42, p0492.09; dn-001 p0296.03 | οὐχ; raised stops | – | unchanged | rows amended |

### The four `checked/` items (plate read, zoomed; hand edits in `checked/`, mirrored identically in `ruled/`; kt-apply NOT run)

- **p0477 l.48**: the plate prints «ᾔδεισαν ²⁴ (οὐχ ²⁵ ὄντας)»: **οὐχ** (χ clear). checked/ οὐκ → οὐχ. `notes/result-1.jsonl` c7.25 anchorWord/anchorLine re-pointed from οὐκ to οὐχ (the page has another οὐκ, so the old anchor would have placed the call on the wrong word).
- **p0491 l.4**: the plate prints **Οὐδεμία**. The first glyph is a wide round Ο with an ink fleck inside; Migne's Θ is narrow with a full crossbar (Θεολογία p0490.20), and his Ο is wide and round (Οἱ p0488.41). No misprint: checked/ Θὐδεμία → Οὐδεμία; the p0491.04 row removed from `verify/PRINT-ERRORS.tsv`.
- **p0326 l.4**: the plate prints «ἡνωμένα ³⁷* καὶ», **no point**. checked/ «ἡνωμένα·» → «ἡνωμένα».
- **p0319 l.12**: «το» at the line end is the **call numeral 70** (on θεαρχικὴν). Removed from the text line.
- One more hand edit, not among the four: **p0351 l.40** the plate prints the closing bracket «(ὅθεν καὶ κάλλος λέγεται)», which checked/ lacked; added (checked/ and ruled/).
- After the edits: `python3 translate/dionysius-dn/notes/place.py` → **574 placed, 0 unplaced, 0 anchors missing, 0 by word only, 0 in no chunk**; GREEK-BANDS 64 strip_from rows, 0 mismatches; GREEK-PATCHES 21 `from` rows, 0 mismatches.

## 2. Migne's material variants (`notes/MATERIAL.md`, 391 rows, every row decided)

Decisions: **(a), no note: shown at foot 323** · (a) with a T note 49 · (b) 2 · (c) 1 · handled in § 1 above 16. One line for every ⚑ row and every noted, (b), (c) or handled row; the rest in bulk by chunk. Every remaining row is listed by number in the bulk list after the table.

| chunk | page.line | no. | ⚑ | rule | note | decision |
|---|---|---|---|---|---|---|
| dn-001 | p0293.13-14 | c1.99 |  | § 1 |  | caller: print no word, English follows Migne's «Lege» (T note 17) |
| dn-001 | p0293.18 | c2.1 |  | a | +20 | SILENT: the English had "the union better than our … power" (= variant τῆς); the print τὴν κρείττονα τὴν καθ᾿ ἡμᾶς … ἕνωσιν construes ("the better union, the one in us, of rational and noetic power"), so the English is brought back to the print and the variant named; OCR row added (doubt) |
| dn-001 | p0294.06 | c2.2 | ⚑ | § 1 |  | caller: T note 16 |
| dn-001 | p0294.30 | c2.8 |  | a | +21 | print "would declare scientifically"; S. "would deny sensibly" turns declaring into denying, P. "would depart": a near-inversion, named |
| dn-001 | p0296.14 | c2.24 |  | a | +22 | Christological wording: print ἐγεγόνει "had come to be within our nature"; S. ἕως τῆς "as far as", P. ἐληλύθει "had come": named |
| dn-001 | p0296.29 | c2.28 |  | a | +23 | print χριστοειδοῦς "Christ-formed"; Ch. χρηστῆς "good" drops the Christological word: named |
| dn-001 | p0296.33 | c2.30 |  | a | ~14 | SILENT (mild): English "as round the disciples" leaned to γρ. ὡς; the print ἃς construes (relative, the flashings), English set to "those round the disciples", variant added to existing note 14; OCR row added (doubt) |
| dn-002 | p0297.8-9 | c2.34 |  | a | +19 | print gives the epithet chain; «hæc desunt in S. P.» drops some or all of "conjoining, taking together, taking beforehand" (extent not stated): a missing phrase, named with its uncertainty |
| dn-003 | p0320.29 | c2.81 | ⚑ | § 1 |  | caller: T note 28 (Holy Spirit) |
| dn-003 | p0321.39 | c3.1 |  | a | +29 | Christological: print ᾗ Θεός "inasmuch as he is God and Word of God"; P. ἢ καὶ Θεός "or also God" changes the predication: named |
| dn-004 | p0324.20 | c3.8 |  | a | +21 | Trinitarian naming: print Ἰησοῦς "Jesus (and the Spirit are shoots)"; S. P. D. Sc. Sar. Υἱός "the Son": named |
| dn-004 | p0323.28 | c3.16 |  | a | +22 | Christological naming: print τοῦ Ἰησοῦ "of Jesus"; S. P. τοῦ Υἱοῦ "of the Son": named |
| dn-004 | p0325.23 | c3.34 | ⚑ | § 1 |  | caller: T note 14 |
| dn-004 | p0325.27 | c3.35* |  | a | +23 | Migne's own «l. ὤν ut supra» recommends the masculine; the plate's neuter μέρος ὄν construes and is translated; note owed because the foot recommends |
| dn-004 | p0325.37 | c3.37 | ⚑ | § 1 |  | caller: T note 19 |
| dn-004 | p0326.04 | c3.37* |  | § 1 |  | caller: T note 20 |
| dn-005 | p0342.19 | c3.67 |  | a | +16 | inversion: print ὅσα τὰ ῥητά "as many as are the speakable things"; S. P. Sc. ὡς ἄῤῥητα "as unspeakable": named |
| dn-006 | p0347.17 | c3.70 |  | a | +16 | near-inversion: print ἐξῃρημένως "set apart"; D. ἐξηρτημένον "dependent": named |
| dn-006 | p0348.24 | c3.76 |  | a | ~4 | different word: print σιγῆς "silence" (which the angels announce); M. S. P. πηγῆς "source": named in existing note 4 |
| dn-006 | p0348.45 | c3.82 | ⚑ | a, no note |  | ⚑ line p0348.45 settled by the caller (τἀγ‘θοῦ, T note 15); ὅσα ἤ is a construction variant, same sense |
| dn-007 | p0351.31 | c4.5 |  | a | +8 | print ἐπὶ τῶν ὄντων ἁπάντων "in all beings"; M. S. τῶν νοητῶν "the intelligibles" narrows what the division applies to: named |
| dn-007 | p0352.16 | c4.12 | ⚑ | a, no note |  | ⚑ p0352.16 settled by the caller (πᾶσον, T note 7); καὶ τοῦ is an article, same sense |
| dn-007 | p0353.47 | c4.29 |  | a | +9 | in the list of causes the print has τελική "final"; S. Sc. τελειωτική "perfecting" changes the kind of cause: named |
| dn-007 | p0353.49 | c4.30 | ⚑ | § 1 |  | caller: T note 6 |
| dn-008 | p0355.11 | c4.44 | ⚑ | § 1 | 5 | caller's site (note 5 already names c4.44 θεολογικὰς ἐρωτήσεις) |
| dn-008 | p0355.28 | c4.47 | ⚑ | a | +14 | SILENT: the English read "which is not true eros" (= variant ὅς); the plate's ὡς οὐκ ἔστιν construes ("as it is not true eros"), so the English is brought back to the print and the variant is named |
| dn-008 | p0356.09 | c4.52 | ⚑ | a, no note |  | ἀληθής/ἀληθῶς: "a true lover" / "truly a lover", same sense; English follows the print |
| dn-008 | p0356.23 | c4.55 |  | a | +15 | change of object: the print has God (αὐτόν) shown zealous, M. P. Sc. the longing (αὐτήν); the print construes and is translated |
| dn-008 | p0356.35 | c4.57 |  | a | ~13 | note 13 is about this very pronoun (αὐτό vs αὐτόν); D.'s αὐτόν named there, print translated |
| dn-009 | p0357.18 | c4.59 | ⚑ | a, no note |  | print οἷαι ("what kind of knowledges and powers") construes; P. ὅσοι ("how many") would not change the sentence's claim; English follows the print |
| dn-009 | p0357.35 | c4.64 | ⚑ | a, no note |  | after Ἄγε δή the print's subjunctive εἴπωμεν ("let us say") construes and is rendered; P. Vien. εἴπομεν is a mood/tense shift with no new content |
| dn-010 | p0360.24 | c4.91 | ⚑ | a, no note |  | print's singular «τῆς ἕξεως» construes ("the habit has departed"); S.'s plural habits is number only, same sense |
| dn-010 | p0362.20 | c4.100 |  | a | +10 | the angel "image of God" (print) vs D. "image of the Good": a divine name at the defining phrase; print construes and is translated |
| dn-010 | p0362.30 | c5.1 |  | a | +11 | print κολάζεσθαι "being chastised" vs κολάζειν "chastising": the agent of the argument changes; print construes and is translated |
| dn-011 | p0364.17 | c5.14 |  | a | +9 | φυλακτικόν "guarding" (print) vs ὑλακτικόν "barking": a different word with a different meaning; print construes and is translated |
| dn-011 | p0365.41 | c5.27 | ⚑ | § 1 | 8 | caller's site: note 8 already names c5.27 ᾗ ἀγαθόν and translates the print ἢ |
| dn-012 | p0366.28 | c5.31 |  | a | +9 | the foot says «duobus verbis lege παρ᾿ ὑπόστασιν, M.»; the plate's one word παρυπόστασιν construes and is translated; the «lege» makes the note owed, though the two words say the same as the compound |
| dn-012 | p0368.08 | c5.43* |  | a | +10 | the Patrologia editor recommends adding ἢ τῆς φύσεως "or of nature" from Cordier's Latin («addendum, imo restituendum»); no Greek witness, the plate construes without it and is translated; note owed because the foot recommends the addition |
| dn-012 | p0368.16 | c5.47 |  | a | ~7 | title of the lost treatise: plate Περὶ δικαίου vs Περὶ δικαιοσύνης; named in note 7, which already identifies the work |
| dn-013 | p0408.24 | c5.51 |  | a | ~4 | αὐτο-coinage "self-superessential" (plate, one word) vs M. Sc. Vien. αὐτοῦ ὑπερούσιον "his superessential": a different construction of a name of God; named in note 4, which already treats the word |
| dn-013 | p0409.06 | c5.55 |  | a | ~6 | note 6 already explains the loose accusative ὑπερεκτεινομένην; S. P. D.'s genitive named there, the print translated |
| dn-013 | p0409.20 | c5.58 |  | a | +19 | change of subject: print τὰ λογικά "the rational" surpass the sensitive, M. Sc. τὰ λοιπά "the rest"; print construes and is translated |
| dn-013 | p0410.02 | c5.64 |  | a | ~12 | print τοῦ προόντος "him who is before" vs προνοοῦντος "him who provides" (M. Sc.) / τοῦ ὄντος (Vien.): a different divine name; named in note 12 (ὁ προών), print translated |
| dn-014 | p0413.05 | c5.81 |  | a | +12 | ἕνωσιν "union" (print) vs γνῶσιν "knowledge": a different word with a different meaning governing the sentence; print construes and is translated |
| dn-014 | p0413.20 | c5.84 |  | c | +13 | SILENT: the English already read "being present" (παρών) with no T note; the plate prints παρ᾿ ὧν (image check P), which does not construe with the participles προϊών, μένων, ἑστώς; Migne's own foot «παρών legendum; ita Vien.» makes the intended word certain; English kept, T note added giving the plate's letters, OCR row → print |
| dn-015 | p0428.10 | c5.87 |  | a | +10 | ἀεικινησίας "ever-motion" (print) vs P. Vien. ἀειζωΐας "ever-life" (S. omits): a different word with a different meaning; print construes and is translated |
| dn-015 | p0429.11 | c5.98 | ⚑ | § 1 | 6 | caller's site: note 6 already names c5.98 τὸ αὐτὸ παρὰ φύσιν and translates the print |
| dn-015 | p0429.16 | c5.100 | ⚑ | § 1 | 9 | caller's site: note 9 (ξωοῖ → ζωοῖ, c) names c5.100 |
| dn-016 | p0434.02 | c6.9 |  | a | +28 | print καὶ μὴ ἑαυτῶν "and not our own" construes and is translated; M. Sc. καὶ μέλη αὐτῶν "and their members" drops the negation and changes the sense |
| dn-016 | p0434.18 | c6.12 |  | a | +29 | print πλήθους "multitude" construes; the unsigled πάθους "passion" is a clearly different word |
| dn-016 | p0435.06 | c6.23 |  | a | +30 | print τοῦ ὁρατοῦ φωτός "the visible light" construes; M. Sc. ἀοράτου inverts it |
| dn-016 | p0436.50 | c6.33 |  | a | +31 | print μαινόμενον (of the believer) construes; S. μαινόμενοι makes the opponents the ones raving: change of subject |
| dn-017 | p0446.34 | c6.40 | ⚑ | § 1 |  | caller: note 6 (εὐθυμοσύνας translated, P. εὐθημοσύνας named) |
| dn-017 | p0447.06 | c6.42 |  | § 1 |  | caller: note 18 |
| dn-017 | p0448.12 | c6.52 |  | a | +20 | print τοῖς αὐτοκινήτοις τὴν ἑτεροκίνητον ἀνάγκην construes; D. turns the pair round (self-motion to the other-moved): inversion |
| dn-017 | p0449.23 | c6.58 |  | a | +21 | print ὑπερείδουσα "propping up" construes; S. ὑπεριδοῦσα "overlooking" is near-opposite |
| dn-017 | p0449.31 | c6.59 |  | a | +22 | print ἐξορίζεται "is banished" construes; S. ὁρίζεται "is defined" changes what justice does to inequality |
| dn-018 | p0455.16 | c6.62 |  | a | ~1 | Migne «θεωνυμικῶν lege»; print θεωνυμιῶν construes in apposition (note 1) and is translated; the lege is named in note 1 |
| dn-018 | p0455.43 | c6.64 |  | a | +17 | print χύσιν "outpouring" construes; D. S. φύσιν "nature" a clearly different word |
| dn-018 | p0456.09 | c6.68 |  | a | ~5 | D. S. P. omit τε and the Heb 4:12 clause καὶ κριτικὸν ἐνθυμήσεων; print has it and it is translated; named in S note 5 |
| dn-018 | p0456.35 | c6.73 |  | b | +18 | print neuter μένον has nothing to agree with among masculine participles of God (ἑστηκώς, ἐπιδιδούς); Migne «μένων lege; ita Cod. Vien.»; English ("abiding in himself") already rendered μένων silently: kept, T note + OCR row (doubt) |
| dn-018 | p0457.23 | c6.75 |  | § 1 |  | caller: note 16 |
| dn-018 | p0457.45 | c6.79 |  | § 1 |  | caller |
| dn-018 | p0458.31 | c6.86 |  | a | +19 | print οὐ τὴν φυσικήν "not the natural" construes; D. drops the negation |
| dn-019 | p0469.08 | c6.91 |  | a | ~2 | print ἐπάρχουσα "ruling over" construes (note 2 names ἐπάρχω); S. P. Sc. ἐπαρχοῦσα (ἐπαρκέω "supplying") a different verb, named in note 2 |
| dn-019 | p0469.21 | c6.94 |  | a | +12 | print πολιός "grey-haired" construes; S. P. D. Sc. παλαιός, the word of the name "Ancient of Days" |
| dn-020 | p0476.01 | c7.5 |  | a | +21 | print συνεχομένη "held together" construes; P. Sc. συγχεομένη "confounded" is the opposite |
| dn-020 | p0477.17 | c7.13 |  | a | +22 | print ἑαυτῷ "to himself" construes; the unsigled ἐν Πνεύματι καὶ δι᾿ ἑαυτοῦ adds the Spirit: Trinitarian wording |
| dn-020 | p0477.19 | c7.14 |  | b | +23 | SILENT: English "the sacred inspiration … bearing further witness" already rendered the variant; the plate's gen. pl. προσεπιμαρτυρούντων has no plural subject (ἐπιπνοίας sg., τῶν λογίων depends on it); c7.14 προσεπιμαρτυρούσης agrees; English kept, T note + OCR row (doubt) |
| dn-020 | p0477.30 | c7.18 |  | a | +24 | print ὑποστάτην construes and is the word the question turns on; S. ἐπιστάτην "overseer" a different word |
| dn-021 | p0485.22 | c7.32 |  | a | ~8 | the etymology: print κῦρος translated; S. κυρῶ, D. κῦρος and κυρῶ give another derivation, named in note 8 |
| dn-022 | p0489.14 | c7.38 | ⚑ | a | ~2 | «sic correctum in D. Sar. ἐπ αὐτῷ»: print Ἐπ᾿ αὐτὸ … τὸ καρτερώτατον construes ("to the mightiest itself") and is translated; the corrected dative named in note 2 |
| dn-022 | p0489.40 | c7.45 | ⚑ | § 1 |  | caller: note 5 (πρό misprint; D. παντὸς αἰῶνος named) |
| dn-022 | p0490.26 | c7.53 |  | a | +15 | print ἐνδίκως "justly" construes; Ch. D. ἑνικῶς "unitively" a clearly different word |
| dn-022 | p0491.04 | c7.59 | ⚑ | a, no note |  | Migne: οὔτε/οὐδέ eodem sensu; English unchanged |

**(a), no note: shown at foot** (by chunk):

- dn-001 (15): c1.100, c2.3, c2.4, c2.5, c2.6, c2.7, c2.11, c2.12, c2.15, c2.17, c2.18, c2.21, c2.22, c2.27, c2.32
- dn-002 (14): c2.33, c2.35, c2.36, c2.37, c2.38, c2.39, c2.43, c2.44, c2.46, c2.49, c2.50, c2.51, c2.54, c2.57
- dn-003 (20): c2.61, c2.62, c2.63, c2.64, c2.66, c2.67, c2.70, c2.73, c2.77, c2.78, c2.79, c2.87, c2.88, c2.89, c2.90, c2.94, c2.96, c2.97, c2.98, c2.99
- dn-004 (21): c3.2, c3.3, c3.4, c3.5, c3.6, c3.7, c3.10, c3.11, c3.12, c3.18, c3.20, c3.21, c3.22, c3.23, c3.26, c3.29, c3.30, c3.32, c3.33, c3.36, c3.39
- dn-005 (12): c3.41, c3.44, c3.50, c3.53, c3.54, c3.55, c3.57, c3.59, c3.60, c3.61, c3.64, c3.66
- dn-006 (11): c3.71, c3.72, c3.73, c3.80, c3.83, c3.84, c3.85, c3.86, c3.90, c3.92, c3.94
- dn-007 (16): c3.100, c4.1, c4.4, c4.6, c4.8, c4.10, c4.15, c4.16, c4.18, c4.19, c4.20, c4.22, c4.24, c4.25, c4.26, c4.27
- dn-008 (13): c4.31, c4.32, c4.35, c4.36, c4.37, c4.39, c4.43, c4.48, c4.49, c4.51, c4.53, c4.54, c4.56
- dn-009 (17): c4.58, c4.60, c4.62, c4.63, c4.66, c4.67, c4.68, c4.71, c4.72, c4.73, c4.74, c4.76, c4.77, c4.82, c4.83, c4.84, c4.86
- dn-010 (8): c4.89, c4.90, c4.92, c4.93, c4.94, c4.96, c4.97, c4.98
- dn-011 (16): c5.4, c5.5, c5.7, c5.9, c5.10, c5.11, c5.12, c5.13, c5.16, c5.17, c5.19, c5.20, c5.21, c5.23, c5.24, c5.25
- dn-012 (14): c5.29, c5.32, c5.33, c5.35, c5.36, c5.37, c5.40, c5.41, c5.42, c5.44, c5.45, c5.46, c5.48, c5.49
- dn-013 (11): c5.52, c5.53, c5.56, c5.57, c5.61, c5.63, c5.65, c5.66, c5.67, c5.68, c5.69
- dn-014 (12): c5.71, c5.72, c5.73, c5.74, c5.75, c5.76, c5.77, c5.78, c5.79, c5.80, c5.82, c5.85
- dn-015 (15): c5.86*, c5.88, c5.89, c5.90, c5.91, c5.92, c5.93, c5.94, c5.95, c5.96, c5.97, c5.99, c6.1, c6.2, c6.3
- dn-016 (18): c6.4, c6.5, c6.7, c6.8, c6.11, c6.13, c6.14, c6.15, c6.16, c6.17, c6.18, c6.19, c6.20, c6.24, c6.25, c6.27, c6.29, c6.31
- dn-017 (15): c6.34, c6.36, c6.39, c6.43, c6.45, c6.46, c6.47·48, c6.49, c6.50, c6.51, c6.53, c6.54, c6.55, c6.56, c6.60
- dn-018 (20): c6.61, c6.63, c6.65, c6.66, c6.67, c6.69, c6.70, c6.71, c6.72, c6.74, c6.76, c6.77, c6.80, c6.81, c6.82, c6.83, c6.84, c6.85, c6.87, c6.88
- dn-019 (5): c6.92, c6.93, c6.95, c6.96, c6.97
- dn-020 (18): c7.1, c7.2, c7.3, c7.7, c7.8, c7.10, c7.11, c7.12, c7.16, c7.17, c7.19, c7.20, c7.21, c7.23, c7.25, c7.27, c7.28, c7.29
- dn-021 (6): c7.30, c7.33, c7.34, c7.35, c7.36, c7.37
- dn-022 (19): c7.39, c7.40, c7.41, c7.42, c7.43, c7.46, c7.47, c7.51, c7.52, c7.54, c7.55, c7.57, c7.61, c7.62, c7.63, c7.65, c7.66, c7.68, c7.70

## 3. Counts

- **Rule (a): 395 sites** = 23 in § 1 (the English changed at 6: p0294.06 ἀγνωσία, p0365.41 ἢ, p0429.11, p0429.25–26 ἀνυμνῆσαι, p0446.04 ἣ, p0457.23 αὐτό) + 49 material variants with a T note + 323 with no note (shown at foot). Two material sites where the English had silently followed a variant were brought back to the print: p0293.18 c2.1 (κατὰ τὴν κρείττονα τήν: "the better union, the one in us, of rational and noetic power"), p0355.28 c4.47 (ὡς: "as it is not true eros"); one leaned on a γρ. reading and was brought back: p0296.33 c2.30 (ἃς, "those round the disciples").
- **Rule (b): 3** — p0293.13 καταδεί-|σασθαι → c1.99 «Lege καταδείξασθαι»; p0456.35 μένον → c6.73 «μένων lege; ita Cod. Vien.»; p0477.19 προσεπιμαρτυρούντων → c7.14 προσεπιμαρτυρούσης. English unchanged at all three (each had followed the variant without a note; now noted).
- **Rule (c): 20** — p0296.10 ὑποοτάσεων, p0296.26 μεριοτῶν, p0297.10 αὐτῆς → αὐτή, p0320.29 οὐδεμιάς, p0348.45 τἀγ‘θοῦ, p0352.16 πᾶσον, p0355.11 ἱερωτικάς → ἐρωτικάς, p0357.09 φύσικόν, p0413.20 παρ᾿ ὧν → παρών (Migne's own c5.84 «legendum»), p0429.16 ξωοῖ, p0433.14 λόγοο, p0435.27 οἴσεται → εἴσεται, p0437.02 ωορᾶς, p0469.35 ἄφθαστα → ἄφθαρτα, p0476.07 ἐσγάταις, p0477.36 (point), p0477.42 ἄλλη → ἄλλην, p0489.28 ταύτην → ταὐτήν, p0489.40 πρὸς → πρό, p0490.12 ἔστα. English changed only at p0469.35 ("unovertaken" → "incorruptible") and p0435.27 ([?] dropped).
- **T notes: 61 added, 30 rewritten or extended** (added by chunk: 001 8 · 002 2 · 003 3 · 004 5 · 005 1 · 006 2 · 007 3 · 008 2 · 009 1 · 010 2 · 011 1 · 012 2 · 013 1 · 014 2 · 015 2 · 016 6 · 017 5 · 018 4 · 019 1 · 020 6 · 021 0 · 022 2). **[?] left in the English: 0** (the two there, p0429.11 and p0435.27, resolved).
- `verify/PRINT-ERRORS.tsv`: p0491.04 removed (no misprint); 10 rows added (p0293.13, p0297.10, p0355.11, p0435.27, p0477.36, p0477.42, p0489.28, p0489.40, p0413.20, p0456.35): 22 data rows.

## 4. For the coordinator

1. **Four (c) rulings overrule a print that is itself a Greek word**, on the evidence of Cordier's Latin on the facing column of the same page (not on sense alone): p0435.27 οἴσεται ("will bear") → εἴσεται («sciet omnia»); p0469.35 ἄφθαστα ("not to be overtaken") → ἄφθαρτα («incorrupta»); p0489.28 ταύτην → ταὐτήν («una et eadem»); p0489.40 πρὸς → πρό («ante», and Migne's own πρὸ in the same phrase at p0490.35). None has a foot entry. The first two the image check had already called misprints; the last two reverse its "keep the print" reading (IMAGE-CHECK-FINDINGS A.12 said a "before" reading was not supported: the facing Latin and p0490.35 support it). If the coordinator holds that a construing Greek word is always (a), the English changes at all four (notes 16, 7, 4, 5 give the print's rendering).
2. **p0355.11 ἱερωτικάς** is ruled (c) on Cordier's «in amatoriis de Deo sermonibus»; ἱερατικάς was the other candidate in letters.
3. **p0365.41 ἢ ἀγαθόν**: ruled (a), "God knows evil or good", because the print is grammatical; the witnesses' ᾗ (c5.27, S. P. D.) is what the chapter's argument expects. This is the strictest application of "never on sense alone" in the work.
4. **p0293.18 c2.1**: the material agent brought the English back to the print (τὴν … τήν, "the better union, the one in us, of rational and noetic power") from the variant τῆς ("the union better than our rational … power", also the modern critical text). The plate prints τὴν (zoomed). Ruled (a) since it construes; Cordier's facing «secundum eam unionem, quæ …» appears to render τῆς (only the line's opening was read). A candidate for review, with item 3.
5. **p0446.04**: the plate's breathing cannot be told at 600 dpi (ἣ or ἢ; no iota subscript in either case). Read ἣ, "which"; note 19 leaves it open for the editor.
6. **p0362.01** the plate prints Διὸ (zoomed), not the image-check doubts row's Διὰ.
7. MATERIAL.md descriptions corrected by the agents: c4.37 and c5.42 are not added negations (the plate prints οὐκ already); c7.51 differs only by articles (the plate already prints εἷς Θεὸς ὁ Πατήρ … εἷς Κύριος). dn-013 note 4 speaks of a diaeresis on αὐτοϋπερούσιον that checked/ does not carry (αὐτοῦπερούσιον): for the image or build step.
8. Borderline (a)-no-note calls the agents named, if the coordinator wants more notes: c2.36, c2.77, c3.64, c4.22, c6.39, c6.63, c6.88, c7.2, c7.11, c7.40, c7.63, c7.70.
