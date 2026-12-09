# Letters plate fixes (plate-fix translator, 2026-12-09)

Corpus rule GLOSSARY § 9 with § 22's sharpening, applied site by site, in DN's shape (`translate/dionysius-dn/PLATE-FIXES.md`):
**(a)** the print is a Greek word and construes, so it is translated (a T note names a variant or a recommended reading only where the English's choice depends on it); **(b)** the print does not construe and Migne's own apparatus gives a reading that does, so the English follows the variant, T note with cycle.number; **(c)** a non-word or non-construing print whose intended word is certain and for which the foot offers nothing, so the English translates the intended word, T note giving the plate's letters. A variant is never followed silently. Text = `raw/kraken/dionysius-ep/checked/`; variants = `notes/APPARATUS.json` / `notes/MATERIAL.md`. Plate readings marked *zoomed* were read by the plate fixer on `raw/kraken/dionysius-ep/pages/` at native pixels (the scans are ~150 dpi upsampled to 600). Notes keep their numbers; a new note takes the next free number in its chunk, with its marker in the same edit, so marker order in the prose is not always 1…n (every marker has one definition and every definition its marker, checked by script). "p. 10xx" in notes = Migne column, as elsewhere in the English.

## 1. Image-check findings, print errors and the brief's named sites

| chunk | tag | plate | rule | English before → after | note |
|---|---|---|---|---|---|
| ep-001 | p0533.21 | ὑπουσίως (call 13), Migne's misprint | b (c1.13 «γρ. ὑπερουσίως») | unchanged "superessentially" | T note 7 rewritten ("the plate prints ὑπουσίως, Migne's misprint", the γρ. named; "for the image check" gone); OCR row amended (sure high) |
| ep-001 | p0533.14 | ὃν/ὂν unresolved (one blurred mark); checked/ keeps ὃν | – (reading, not a misprint) | unchanged "light that is" | T note 5 rewritten: says what the plate shows and why the relative fails (masc. relative, neuter φῶς) |
| ep-001 | p0537.03 address; p0533 title lines 1–2 | printed (zoomed: ΔΩΡΟΘΕῼ ΛΕΙΤΟΥΡΓῼ.) but absent from checked/ (RESTORED-LINES, hand-set at build) | – | unchanged | T notes 17 and 1 reworded: the plate prints it; it is not in our Greek text file; the Greek column sets it by hand from the plate read. (Settles "ep-001 n.17": the claim is true of the plate, and the note now says checked/ lacks the line.) |
| ep-002 | p0539.31 | ἕκαστυς (zoomed, native pixels: the vowel is open-topped with straight arms, the same glyph as the υ of αὐτὸς on that line; the ο of τὸ and αὐτὸς on that line is closed) | c | unchanged "each" | T note 23 added; OCR row added (`print`); PRINT-ERRORS row kept (comment extended) |
| ep-002 | p0539.32 | low full stop after βασιλικόν, then small καί | a | "the kingly coin; and perhaps" → "the kingly coin. And perhaps" | T note 24 added; OCR row reading → the print |
| ep-002 | p0540.25 | δφξαν (zoomed: a stem above AND a descender below the bowl, as φ in φημι p0540.15; the ό of δόξαν ten lines above has a slanted acute and no descender; Calfa read δρξαν, also a descender) | c | unchanged "opinion" | T note 7 extended; OCR row added (`print`); PRINT-ERRORS row kept |
| ep-002 | p0541.27 | δυνατὸν (ν clear, ατ smudged) | – | unchanged | T note 21 rewritten (no "machine reading / Calfa" claim) |
| ep-003 | p0545.04 | ἐγχειρήσασα (η, zoomed) | b (c1.75 ἐγχειρίσασα, D.) | "committing [?]" → "committing" | T note 32 rewritten; OCR row amended; PRINT-ERRORS row added. Ruling: in this letter ἐγχειρέω takes the thing undertaken in the dative or an infinitive (p0545.19, .27, .40, p0546.24); here the thing is the accusative τὴν μετάδοσιν and the persons ἑτέροις … τοῖς ἐνδοτέροις αὐτῶν have no construction with it. ἐγχειρίζω (acc. of thing, dat. of persons) construes, and Migne's foot gives it. |
| ep-003 | p0546.21 | ἀποπέπ, line end, no hyphen, no «τωκε» on this or the next line | c | unchanged "has fallen away" | T note 57 added; OCR row → `print` |
| ep-003 | p0546.40 | ἀφορίζεσθαι, raised call, comma, πλὴν (zoomed): **no closing bracket**, here or anywhere after the «(» at p0546.36 | c (punctuation: a sort missing) | unchanged: the English closes the parenthesis before "yet" (πλήν, which takes up the main εἰ-clause), now on the sense, not on the plate | T note 54 rewritten; OCR row → `stray` (checked/'s «»» is the call); PRINT-ERRORS row added |
| ep-003 | p0542.06 | Περὶ ⁴⁶ | a (c1.46 ὑπέρ, C. D. S., same sense) | unchanged | T note 2: "the variants are read in a separate step" replaced by the variant |
| ep-004 | p0547.50 | δια- (hyphen at the foot of col. 1093) | – | unchanged | OCR row's "image check" lead replaced by the verdict |
| ep-005 | p0553.36 | no point after ἐναπεπλησμένα, a gap, then capital Μὴ | a | unchanged (new sentence at the capital) | OCR row reading → the print |
| ep-005 | p0554.09 | αὐτὸ τὴν, nothing between but call 38 | a (c2.38 αὐτό D., αὐτὴν τήν P. named) | unchanged "this very thing" | T note 19 rewritten |
| ep-005 | p0554.43 | πολυειδέσι (ει present) | – (machine misread) | unchanged "many-formed" | T note 24 rewritten («as read prints πολυιδέσι» deleted); OCR row → `ocr`, R |
| ep-006 | p0555.19 | ἐφιεμένην (final ν, zoomed), call, stop | b (c2.51 ἐφιεμένη, D. S. P.) | unchanged "longing" | T note 3 rewritten; OCR row `print` → `doubt`; PRINT-ERRORS row added. Ruling: σοφία … αὐτή is the subject and the other participles are nominative; there is no accusative for ἐφιεμένην to agree with, so the print does not construe. |
| ep-006 | p0555.44 | μένων· ἐφ᾿ ἑαυτοῦ, (raised point, zoomed) | a | "and abiding upon himself, and standing ever and being moved" → "and abiding; upon himself, both standing ever and being moved" | T note 6 rewritten. The print construes (ἐφ᾿ ἑαυτοῦ with ἑστὼς … κινούμενος; cf. ἐφ᾿ ἑαυτῆς ἑστῶσαν, p. 1104), and the plate's points govern (CARD). |
| ep-006 | p0556.11 | ἀγαθότητα (-α), call | b (c2.58 ἀγαθότητι, D. P.) | "in goodness[?]" → "in goodness" | T note 9 rewritten; OCR row amended; PRINT-ERRORS row added. Ruling: χειραγωγέω has its object (τοὺς τρεφομένους) and goal (ἐπὶ … θεογνωσίαν); a second accusative has no construction. |
| ep-006 | p0557.05 | εὐφραίνειν then the raised call (zoomed) | a (c2.65 εὐφραίνοντος, D. named) | unchanged | T note 14 rewritten (Calfa's glyph = the call; "for the image check" gone) |
| ep-006 | p0557.22 | ὑμῶν; no variant | a | unchanged "your" | T note 16 reworded |
| ep-006 | p0555.06 | πᾶσατροφὴ set tight | – | unchanged "all food" | no note (checked/ keeps the print) |
| ep-007 | p0560.03 | ὕστερος (final ς), call | b (c2.69 «ὕστερον») | unchanged "a little later" | T note 10 added; OCR row → `doubt`; PRINT-ERRORS row added. Ruling: the nominative has nothing to agree with (subject τὸ ἐναντίον; the persons are acc. ἡμᾶς … ἑνωθησομένους), and νῦν μέν wants the adverb. |

### Step 2: ἕκαστυς p0539.31 and δφξαν p0540.25

Both re-read on `pages/p-0539.png` and `p-0540.png` at native pixels (NEAREST zoom), each beside same-line controls. **Both kept as misprints**; `checked/` and `ruled/` unchanged; PRINT-ERRORS rows kept with the re-read added to the comment; T notes added (ep-002 n.23, n.7).
- **ἕκαστυς**: the glyph before ς has two straight arms rising to x-height and an open top, the same shape as the υ of αὐτὸς on the same line; the ο of τὸ and of αὐτὸς on that line is a closed ring. Calfa (an independent machine reading) also read υ; only Kraken read ο, and the image checker hand-set the plate form.
- **δφξαν**: the second glyph has a stroke rising above x-height and a descender connected to the bowl, reaching well below the baseline, deeper than the ξ's tail; this is the φ of φημι (p0540.15). The ό of δόξαν ten lines above (p0540.15) has a slanted acute and no descender. Calfa read δρξαν (also a descender). Whether φ or ρ, the plate does not print δόξαν. Residual doubt: at this scan an ink flaw can't be ruled out in principle, but two independent machine readings and the image checker all see a descender, and so do I.

## 2. Migne's material variants (`notes/MATERIAL.md`, 141 rows, every row decided)

Brief's test: a T note only where the English's choice depends on the variant (a doubt, a reading the English rests on, or Migne's own «lege/legendum» recommending another reading). Decisions: **(a), no note: 124** · (a) with a T note 8 · (b) 1 · handled in § 1 above 8.

| chunk | page.line | no. | rule | note | decision |
|---|---|---|---|---|---|
| ep-001 | 0533.21 | c1.13 | § 1 (b) | 7 | γρ. ὑπερουσίως: the English follows it, now said |
| ep-002 | 0541.10 | c1.42 | a | ~17 | ἀπορίαν S. "perplexity" named in the note on ἀπειρία, on which the English rests |
| ep-003 | 0542.06 | c1.46 | a | ~2 | ὑπέρ for Περί, same sense; named because the note spoke of the call |
| ep-003 | 0543.28 | c1.54 | a | +55 | Migne recommends προποιοῦντας («legendam … optimi codices»); the print προσποιοῦντας "make their own" construes and is translated |
| ep-003 | 0545.04 | c1.75 | § 1 (b) | 32 | ἐγχειρίσασα D. followed |
| ep-003 | 0545.45 | c1.85 | a | +56 | Migne «legendum οὐχ ἀνέχεται» would add a negation; the print construes; translated as printed, no negation added |
| ep-003 | 0546.40 | c1.92 | § 1 |  | the call at the parenthesis site; S.'s wording does not bear on where the bracket closes; shown at foot |
| ep-004 | 0548.24 | c2.5 | a | +36 | Migne's punctuation note (full stop after ἐξεδίκησας, «?» after ἀγαθόν, Ἄπαγε at once); the English's sentence end at the raised point agrees; named |
| ep-004 | 0549.04 | c2.9 | b | +37 | SILENT: the English "having made wickedness or goodness dwell with themselves" already rendered συνοικίσαντες; the print συνοικήσαντες has no construction for κακίαν ἢ ἀγαθότητα; Migne «lege συνοικίσαντες, ut habet D.»; English kept, T note + OCR row (doubt) + PRINT-ERRORS row |
| ep-004 | 0549.15 | c2.15 | a | ~28 | δικαιοτάτου D. P. named in the note on δικαιωτής, on which the English rests |
| ep-005 | 0554.06 | c2.37 | a | ~18 | τυπωτικῆς S. "typifying" named in the note on τυπικός "typical" |
| ep-005 | 0554.09 | c2.38 | § 1 (a) | 19 | named |
| ep-005 | 0554.15 | c2.39 | a | ~18 | τυπωτικῶν S., with c2.37 |
| ep-006 | 0555.19 | c2.51 | § 1 (b) | 3 | followed |
| ep-006 | 0556.11 | c2.58 | § 1 (b) | 9 | followed |
| ep-006 | 0557.05 | c2.65 | § 1 (a) | 14 | named |
| ep-007 | 0560.03 | c2.69 | § 1 (b) | 10 | followed |

**(a), no note: shown at foot** (by chunk; each read against the English for a silent following of the variant: none found besides c2.9):

- ep-001 (16): c1.11, c1.12, c1.16, c1.17, c1.19, c1.20, c1.21, c1.22, c1.23, c1.24, c1.25, c1.26, c1.27, c1.28, c1.29, c1.30
- ep-002 (10): c1.31, c1.33, c1.34, c1.35, c1.36, c1.39, c1.41, c1.43, c1.44, c1.45
- ep-003 (36): c1.48, c1.50, c1.51, c1.52, c1.53, c1.55, c1.56, c1.57, c1.58, c1.59, c1.60, c1.61, c1.62, c1.63, c1.64, c1.65, c1.66, c1.67, c1.68, c1.69, c1.70, c1.71, c1.72, c1.73, c1.74, c1.76, c1.77, c1.78, c1.79, c1.81, c1.82, c1.83, c1.87, c1.88, c1.89, c1.91
- ep-004 (26): c1.93, c1.94, c1.95, c1.96, c1.97, c1.98, c1.99, c2.1, c2.2, c2.3, c2.4, c2.6, c2.7, c2.8, c2.10, c2.11, c2.12.13, c2.14, c2.17, c2.18, c2.19, c2.20, c2.22, c2.23, c2.24, c2.25
- ep-005 (18): c2.26, c2.28, c2.29, c2.30, c2.31, c2.32, c2.33, c2.34, c2.35, c2.36, c2.40, c2.41, c2.42, c2.43, c2.44, c2.45, c2.46, c2.47
- ep-006 (16): c2.48, c2.50, c2.52, c2.53, c2.54, c2.55, c2.56, c2.57, c2.59, c2.60, c2.61, c2.62, c2.63, c2.64, c2.66, c2.67
- ep-007 (2): c2.68, c2.70

Notable but not noted under the brief's test (the English rests on the print): c1.59 τὰ μὴ ὄντα D. S. Ch. (adds a negation: "makes non-beings to be"), c1.82 Ὀζᾶ D. for Miriam, c2.19 (D. P. lack ἐκοιμήθη), c2.59 εὖ ἔχειν for εὐωχεῖν, c2.70 ἡμῖν for ὑμῖν.

## 3. Counts

- **Rule (a): 138** = 6 in § 1 (p0539.32, p0553.36, p0554.09, p0555.44, p0557.05, p0557.22; English changed at p0539.32 and p0555.44) + 8 material variants with a T note + 124 with no note (shown at foot).
- **Rule (b): 6** — p0533.21 ὑπουσίως → c1.13; p0545.04 ἐγχειρήσασα → c1.75; p0549.04 συνοικήσαντες → c2.9 (English had followed it silently); p0555.19 ἐφιεμένην → c2.51; p0556.11 ἀγαθότητα → c2.58; p0560.03 ὕστερος → c2.69. English unchanged at all six except the two [?] removed.
- **Rule (c): 4** — p0539.31 ἕκαστυς, p0540.25 δφξαν, p0546.21 ἀποπέπ, p0546.40 the missing closing bracket.
- Wording only, no ruling: p0533.14 (n.5), the Ep. V address and title (n.17, n.1), p0541.27 (n.21), p0554.43 (n.24), p0547.50 (row).
- **English prose changed at 4 places:** ep-002 p0539.32 (";" → "." and capital), ep-003 p0545.04 ([?] removed), ep-006 p0555.44 (follows the raised point), ep-006 p0556.11 ([?] removed). **[?] left: 0.**
- **T notes: 8 added** (ep-002 n.23, 24; ep-003 n.55, 56, 57; ep-004 n.36, 37; ep-007 n.10), **19 rewritten or extended** (ep-001 n.1, 5, 7, 17; ep-002 n.7, 17, 21; ep-003 n.2, 32, 54; ep-004 n.28; ep-005 n.18, 19, 24; ep-006 n.3, 6, 9, 14, 16). No renumbering. Every «for the image check», «as read prints», «scaffold reads» phrase is gone; every "the plate prints" note matches checked/ (n.1 and n.17 now say the restored lines are not in checked/).
- **OCR rows:** 3 added (p0539.31, p0540.25, p0549.04), 15 amended.
- `verify/PRINT-ERRORS.tsv`: 4 → **10** data rows (+6: p0545.04, p0546.40, p0549.04, p0555.19, p0556.11, p0560.03; none removed; ἕκαστυς/δφξαν/ὑπουσίως/ἀποπέπ comments extended).
- **Per-chunk checks (script, after):** markers = definitions = 1…n in all seven chunks (23, 24, 57, 37, 24, 17, 10). Negation words in the prose unchanged in every chunk (27, 18, 52, 43, 11, 9, 4). In the notes they rose (001 15→20, 002 16→19, 003 25→36, 004 3→4, 005 12→13, 006 9→10, 007 1→2): every rise is note wording ("no word", "not in our Greek text file", "no construction", "no closing bracket", n.56 quoting Migne's «οὐχ ἀνέχεται»); no negation added to or dropped from the translation.

## 4. For the coordinator

1. **Borderline (b) rulings.** p0545.04: the same form ἐγχειρήσασα construes as ἐγχειρέω at p0545.40 (with an infinitive); here I hold that it does not, because of the acc. + dat. of persons. p0556.11: an accusative of respect ("as to goodness") could be argued; I hold that it does not construe. If either is (a), the English becomes "putting its hand to the imparting … for others" / "in respect of goodness" (notes 32 and 9 give the print).
2. **p0555.44**: the English now follows the plate's raised point. This is a recast of a translated clause ("abiding; upon himself, both standing ever and being moved").
3. **Call numbers disagree between the image check and the apparatus**: p0546.40 (IMAGE-CHECK says call 93; the apparatus sequence, gap-checked, has c1.92 as p546's last) and p0557.05 (IMAGE-CHECK 68; apparatus c2.65, p557 = 65–67). At 150 dpi the numerals cannot be told; the notes say "the raised variant call" without a number. The apparatus is probably right; FINDINGS A/B carry the wrong numbers.
4. **checked/ shows non-words or machine misreads at `?` sites** that the Greek column will print as Migne's: p0553.35 «Θεουιδῆ πόντα», p0553.38 «ἀποῤῥη του», p0553.40 ἀνακαλύττεσθαι, p0559.34 ἀφεμένυυς (and the real-word misreads p0533.14 ὃν, p0535.02 εἶ, p0547.30 εἲ). The English follows the grammatical forms, as the OCR tables say. I didn't touch the Greek (step 2 only). The coordinator should decide whether checked/ takes the grammatical form where the plate is unresolved (none of these is a proven misprint).
5. **checked/ p0546.40 «ἀφορίζεσθαι»,»**: the » is the variant call (a stray). Like the other glued » calls (p0543.47, p0548.04, p0549.15), it relies on the build to strip it.
6. ἕκαστυς and δφξαν: kept as misprints (§ 1 above). If the coordinator wants a second reader on δφξαν, that is the one with a residual doubt.
