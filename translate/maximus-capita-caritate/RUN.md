# RUN — Maximus the Confessor, *Capita de caritate* (four centuries on love, PG 90.960–1080), queue #12

Opened 2026-11-29 (Opus coordinator) under **Wilson's standing go 2026-11-28 ("Keep going on Maximus next work … No need to check")**; deploy / push / englishState each still wait for his OK.
**Expected burn ≈6M** (≈18,400 Greek words at #11's measured ≈340K/1,000 words): stated to Wilson in session before launch. Models as #10/#11. English exists: Sherwood (ACW 21, 1955); Berthold (CWS, 1985);
Palmer–Sherrard–Ware, *Philokalia* vol. 2 (1981) → weak badge only.

## Setup 2026-11-29
- **Column map** `pg090.json` extended p493–554: corners read p493 = 959/960, p520 = 1013/1014, p553 = 1079/1080 → col = 2×page − 27 throughout.
- **Range** p0492 (below Photius's notice + Migne's Latin *Monitum* to the Capita: locate the Greek title at the plate) / p0493 «ΠΡΟΛΟΓΟΣ ΠΡΟΣ ΕΛΠΙΔΙΟΝ» – p0553 end (IV.100; Kraken «vʹ» = ρʹ?). p0554 = *Monitum* + Photius on the *Capita theologica*: not ours.
- **Witness**: myriobiblos `onlove_prologos.html` + `onlove1–4.html` (the four centuries).
- `kt-scaffold.py` WORKS entry added. Kraken launched 2026-11-29 on pp. 492–553 (62 pages, beside the whole-PG run).
- ✅ Kraken 62/62 → kt-rules 599 changes. **kt-lost + witness scan:** title capitals p0493 lost (CARD gives them); **p0499.12 restored (plate)**; **p0507.45 I.16's opening restored (plate; last word ἢ under a blot → witness)**;
  **p0516: CLIPPED left margin — «σίαν.» (whole line) and «οʹ. Τὸ μὲν ἐ» (I.70's opening) supplied from the witness** (`RESTORED-LINES.tsv`). FOOT? lines otherwise = Greek foot scholia (apparatus).
- ⚠ **Clipped left margin (our only scan) measured by witness mismatch at line openings: p0514 (30/40), p0516 (23/33), p0530 (22/33) clearly; p0502, p0542 borderline.** Ruling as #10's cols 877/881: fills from the witness,
  `?:clipped_scan` in the image check, cruces note. ⚠ **pp. 0550–0553 have NO witness** (myriobiblos onlove4 stops ≈p0549).
- Witness: prologue + onlove1–4 → **548 doubt rows**. CARD (centuries/chapters, foot scholia = apparatus, clipped pages, no-witness tail) · GLOSSARY = #11's.
- **Chunks** (15, page ends, ≈4 pages): cc-001 493–496 · 002 497–500 · 003 501–504 · 004 505–508 · 005 509–512 · 006 513–516 · 007 517–520 · 008 521–524 · 009 525–528 · 010 529–532 · 011 533–536 · 012 537–540 ·
  013 541–545 · 014 546–549 · 015 550–553 = **20,718 Greek words** → **revised estimate ≈7M** (stated in session). Briefs of 3 chunks: cc-001_003 … cc-013_015.

## Step 1 — translation (Opus, 5 briefs, THREE AT A TIME). cc-001_003, cc-004_006, cc-007_009 LAUNCHED 2026-11-29.
- ✅ Brief cc-007_009 DONE (≈0.18M): cc-007 1,355 → ≈1,494, 12 notes, 33 rows, cols 1008–1013, II.70 (tail)–91 (mid; εὐτε-|κνίας rendered whole here); cc-008 1,452 → ≈1,646, 20 notes, 49 rows, cols 1016–1021, II.91–100 + THIRD CENTURY + III.1–21;
  cc-009 1,376 → ≈1,551, 11 notes, 53 rows, cols 1024–1029, III.22–47 (mid: «But those alone are blessed,»). Numerals lost (by sequence): II.71, 85, 90, 91, 92–99, all logged. **p0528.38–44 line openings damaged: clipped too → add p0528 to the clipped list.**
  Brackets: p0518.38 [r. Ὅρα τί ἔστι κακία] (gloss, out); p0523.07 αἴτια [Fv. αἴτιαι]; p0523.38 [v. ἐκ τοῦ νοῦ ἀπελαύνεις]; p0525.28 [ταῦτα]; p0526.10 [Fv. τὰ λογικὰ καὶ νοερὰ]; p0528.30 [Εv. ἀπολαύσῃ] (sigla garbled → image check).
  Least sure: III.28 ἀλλήλαις («on others», Latin *reliquis*); II.82 εἰ μήτι δ᾿ ἂν; III.24 a lost ἀλλ᾿? (Latin). Terms: **πόνος «hardship» (ὀδύνη pain: SWEEP)**; ἡσυχία stillness; ἰδιώματα idioms; βούλησις wish; οἰκονομία economy (T).
  Negatives: III.37 the witness omits μή, kept (Latin *non afficitur*). cc-010_012 LAUNCHED (sibling terms passed on).
- ✅ Brief cc-001_003 DONE (≈0.20M): cc-001 1,247 → ≈1,519, 17 notes, 64 rows, cols 960–965, title + prologue + I.1–30; cc-002 1,406 → ≈1,649, 29 notes, 73 rows, cols 968–973, I.31–67; cc-003 1,497 → ≈1,693, 17 notes, 56 rows, cols 976–981, I.68–100 (ends mid-sentence at page end).
  Numerals: I.9 lost, I.82 «πθʹ», **I.90–99 koppa lost throughout** (by sequence). **p0502 (col. 977) lines 40–50 line openings misread → clipped (as the card guessed)**, fixed from the witness. I.61 ἐπηρεαζόντων (line-end loss, witness silent).
  Brackets ×14 (variants/glosses; sigla garbled → image check). Least sure: I.35 «Πάθος [πάθος] ἐστὶ ψεκτὸν»; I.25 sigla; I.13 Διὸ. **Terms to SWEEP: φαντασία «image» (cc-007_009 «fantasy»)**; ταπείνωσις lowliness / ταπεινοφροσύνη humility; ἐπιστροφή turning back; ἀνθρωπότης mankind.
  Negatives: I.56 witness ὁ for οὐ — οὐ kept (Latin *non*). cc-013_015 LAUNCHED.
- **Clipped pages so far: p0502, p0514, p0516, p0528, p0530** (+ p0542?).
- ✅ Brief cc-004_006 DONE (≈0.27M): cc-004 1,286 → ≈1,483, 13 notes, 75 rows, cols 984–989, I.100 (end) + SECOND CENTURY (plate «ΤΟΥ ΑΥΤΟΥ. Περὶ ἀγάπης ἑκατοντὰς δευτέρα») + II.1–21; cc-005 1,335 → ≈1,631, 20 notes, 48 rows, cols 992–997, II.21–41
  (κϛʹ printed twice: 2nd = 27); cc-006 1,228 → ≈1,666, 23 notes, **147 rows** (clipped p0514/0516), cols 1000–1005, II.41–70, ends «ἀγρυπ-». II.3 παραφρονεῖν print? (Latin *contemnamus* → καταφρονεῖν, English «despise»).
  ⚠ **On the clipped pages the translator supplied NEGATIVES from the Latin alone (II.50, 62, 63, 66) — kt-witness lists only ≤3-token replace blocks, so the clipped openings were «large blocks» and never shown.**
  Fix: **`WITNESS-CLIPPED.md`** = the myriobiblos text of each clipped column (977, 1001, 1005, 1029, 1033, 1057) cut at its own column markers → the fixer reconciles every clipped line opening against it
  (II.50 «Οὐχ ὁ μὴ ἀγαπῶν» already confirmed). Terms to SWEEP: φαντασία (image / fantasy / imagination: 3 renderings!), ὀργή wrath, φιλία fondness/affection, κακοπάθεια affliction/hardship, ἀρχαί first principles.
- ✅ Brief cc-013_015 DONE (≈0.2M): cc-013 1,641 → ≈1,980, 18 notes, 59 rows, cols 1056–1064, IV.32 (tail)–69; cc-014 1,424 → ≈1,730, 16 notes, 54 rows, cols 1065–1072, IV.69–99 (koppa lost 90–99, by sequence);
  cc-015 1,401 → ≈1,750, 23 notes, 64 rows, cols 1073–1080. ⚠ **CARD corrected by the translator: IV.100 is the FIRST line of p0550 (col. 1073), then the doxology and «Τέλος τῶν περὶ ἀγάπης κεφαλαίων τῆς τετάρτης ἑκατοντάδος»;
  the rest of pp. 0550–0553 is Migne's «ἈΝΕΠΙΓΡΑΦΟΥ ΣΧΟΛΙΑ» (Latin *Incerti auctoris scholia*): 50 numbered scholia glossing the chapters** («vʹ» p0553.49 = scholion 50). Translated in full under `ANONYMOUS SCHOLIA` + T note.
  **Coordinator: KEEP them** (Migne's text of this work, as #10's scholia; that explains the witness gap p0550–553). Scholion 19 mentions iconoclasts burning icons → the scholiast is post-Maximus: say so in the about.
  IV.35 «οὐ οὐράνιος» = article ὁ misread (corrected, no «not»); IV.67 witness drops οὐ, kept (Latin). Least sure: sch. 34, sch. 49 «Ιηδόνιος» (Latin Cedonius [?]), sch. 6 ἀρετῶν vs Latin *scientiae*.
  Terms to SWEEP: ὀργή wrath / θυμός anger; βλασφημέω revile; τὸ λογικόν = rational part (as τὸ λογιστικόν, T).
- **Translation total ≈0.86M** (0.20 + 0.27 + 0.18 + ≈0.2 + ≈0.2 [cc-010_012 pending]).
- ✅ Brief cc-010_012 DONE (≈0.24M): cc-010 1,314 → ≈1,677, 20 notes, 77 rows, cols 1032–1037, III.47–71 (p0530 clipped: openings from witness + Latin; 3 spots witness-silent); cc-011 1,379 → ≈1,702, 11 notes, 69 rows, cols 1040–1045, III.72–97;
  cc-012 1,376 → ≈1,652, 22 notes, 55 rows, cols 1048–1053, III.98–100 + FOURTH CENTURY + IV.1–32. Least sure: III.60 ἐπ᾿ αὐτὸν (Latin: the soul); III.91 ἀμυνόμενον (Latin «bringing help»); IV.3 ὅτε; IV.27 σωτηρίαν ἀγάπην.
- **Translation total ≈1.06M** (0.20 + 0.27 + 0.18 + 0.24 + 0.20). All 400 chapters + prologue + 50 anonymous scholia, in order.

## Step 2 — sweep (Sonnet, `SWEEP.md`) LAUNCHED 2026-11-29

## Step 3 — image check: `kt-sheet` → **676 rows, 29 sheets** (594 word, 82 line); 182 rows on clipped pages. Brief `IMAGE-CHECK-BRIEF.md`. Readers ONE AT A TIME (Opus), ≈5 sheets each: A 001–005 LAUNCHED (beside the Sonnet sweep).
- ✅ Sweep DONE (Sonnet, ≈0.2M): ≈40 edits — ὀργή wrath (θυμός anger), πόνος hardship, φαντασία image (T at first use, cc-002 n29), φιλία friendship, φιλαργυρία love of money, ἀκτημοσύνη non-possession, κακοπάθεια affliction, ἀκρασία incontinence;
  seam 003/004 «principles» doubled → fixed; clipped-page T notes added p0502 (cc-003 n4), p0528 (cc-009 n8); *Of the same.* before FOURTH CENTURY; τὸ λογικόν/λογιστικόν note cc-014 n8 cross-referenced. Sequence unbroken; 14 seams clean.
  **Left for the fixer (clipped pages, by rule): p0502 I.76 affliction, I.80 anger; p0514 II.56 images ×2; p0516 II.66–67 hardship; p0528 III.40 images ×2, III.42 friendship; p0530 III.56 love of money ×2, wrath, III.57 friendship.**
  `[?]`: cc-006 II.66, II.69 (clipped: witness to settle), cc-015 sch. 49 «Cedonius».
- ✅ Reader A (sheets 001–005, 120 slots, ≈0.19M): **R 82 · P 9 · M 7 · ? 22.** M: κακίζεν, κατοκολουθῶν, καθίστασται, φίσσουσι, ἐκόπτων (2 comma-for-«;» M → coordinator: P, print convention). p0496.42 word order «ὀνειδισμόν τε καὶ φέρει ὕβριν» IS printed (P: transposition = conjecture).
  **New: p0495 (col. 963) ink blot along the RIGHT edge of the Greek, ≈10 lines I.13–14** (`?:blotted_scan` ×8). p0502 clipped confirmed (8 `?:clipped_scan`). **Sigla (the editor's own apparatus): [Fr. τῶν λέξεων] · [edit. περιστρ.] · [edit. δύναται] · [Duo Regii ἐπιθυμίαν] ·
  [edit. ὕλης, unusque Reg. et Fr.] · [edit et Fr. τὴν γνῶσιν· alter Reg. τὴν γνώμην] · [edit. et unus Reg. τῶν πραγμάτων] · [Duo Regii tantum πάθος] · [al. φονευόντων] · [unus Reg. δαίμονος] · [edit. et unus Reg. φέρεται] · [edit τῆς εὐχῆς] · [edit. σκευάζ.] · [ed. δῷς] · [unus Reg. καὶ πάντες οἱ ἅγιοι]**. Reader B (006–010) LAUNCHED.
- Apparatus tasks cut (284 tiles): task-1 493–502 · 2 503–512 · 3 513–522 · 4 523–532 · 5 533–542 · 6 543–553 (run after the image check: image agents one at a time).
- ✅ Reader B (sheets 006–010, 120 slots, ≈0.2M): **R 63 · P 4 · M 7 · ? 46.** M: **II.3 παραφρονεῖν (sense καταφρονεῖν, Latin *contemnamus*)**; ἐπισκοποῦ (sense ἐπισκόπου «bishop»); Γριθεῖται (Τριθεῖται); παράδαξος; κακῶν (κακόν); ματαγαγών;
  p0506.28 no ὁ → coordinator: P (missing article ≠ misprint). **p0514 all 14 rows `?:clipped_scan` incl. the supplied negatives (II.49 οὐ πάντως, II.50 Οὐχ ὁ μὴ) → only the witness can settle them (WITNESS-CLIPPED.md).**
  **New: right-edge ink smears on p0507 (col. 987), p0511 (col. 995), p0513 (col. 999)** (as p0495, col. 963) → blotted ruling. Sigla: [edit. ὥσπερ] · [Fr. ἀγαπᾷν] · [Fr. Ὅταν τοίνυν τὸν νοῦν οἱ] · [Fr. τὴν θείαν ἀγάπην] · [in uno Reg. ‹blot› ταύτας] ·
  [edit. δολουργῶς} (brace) · [edit. περιφορ.]. Reader C (011–015) LAUNCHED.
- ✅ Reader C (sheets 011–015, 120 slots, ≈0.2M): **R 19 · P 4 · M 1 · ? 96** (81 `?:clipped_scan` p0514/0516 — incl. the supplied negatives p0516.02 «οὐ δύναται», p0516.14 «Οὐκ ἔστιν» → WITNESS-CLIPPED.md only).
  p0519.33 Οὐ (κλέψεις) R; p0518.38 bracket «[Fr. Ὅρα τί ἔστι κακία]» (P: siglum Fr.); p0518.34 «εἰ μήτι δ᾿ ἂν» printed; p0518.22 εὑρίσκεις printed (not εὑρήσεις); M p0517.15 ἐσφαλμένη (no subscript).
  **New: p0515 (col. 1003) right-edge ink smear** (blotted ruling). Note calls lost by Kraken: p0515.34 (z?), p0517.15 (b), p0519.04 (c), p0519.38 (d), p0516 «κακίας (a)» (apparatus step). Reader D (016–020) LAUNCHED.
- ✅ Reader D (sheets 016–020, 120 slots, ≈0.2M): **R 51 · P 7 · M 2 · ? 60** (37 clipped p0530). **M: p0529.14 «τὸν τόπον ὑπομένωμεν» (sense πόνον, Latin *laborem*)**; p0529.42 «τοῦ τοῖς αὐταῖς» (ταῖς). p0531.42 οὐ R (faint).
  P: ὑπάρχεται, ἀλλήλαις, αὐτὸν printed as the OCR (translators' alternatives not on the plate). **Sigla: [Fr. αἴτιαι] · [Fr. ἐκ τοῦ νοῦ ἀπελαύνεις] (not «v.») · [Calecas ταῦτα] (new siglum) · [Fr. τὰ λογικὰ καὶ νοερὰ] · [Fr. ἀπολαύσῃ] · [Fr. καὶ γνῶναι] (close clipped).**
  Asterisk notes «* Marg. Fr. Φοβεῖ με ταῦτα …» (p0531) and «* Fr. Σημείωσον …» (p0523): the «foot scholia» are the editor's *Marg. Fr.* notes → apparatus readers.
  **Right-edge ink smears are common in this stretch (p0495, 0507, 0511, 0513, 0515, 0521, 0527, 0529, 0531): build = one cruces note per column with `?:blotted_scan` verdicts (derive, don't list by hand).**
  **p0528 = smeared, not clipped (readable) → clipped list = p0502, p0514, p0516, p0530.** Reader E (021–025) LAUNCHED.
- **Wilson 2026-11-29: "after #12 is finished lets pause for reading"** → finish #12 through preflight 10/10, then STOP: do NOT open #13; #10, #11, #12 wait for his read (DRAFT about texts), deploy, push.
- ✅ Reader E (sheets 021–025, 120 slots, ≈0.2M): **R 58 · P 16 · M 8 · ? 38.** **IV.35 p0541.22 «οὐ οὐράνιος» printed (M: English «the heavenly» = ὁ stands)**; IV.35 ἡμῶν printed (P; English «your» + T stands); IV.27 σωτηρίαν ἀγάπην R; IV.3 ὅτι/ὅτε under the smear (?).
  M: σὺν (σήν), «μῖσος τὸν πρὸς», σσρκίῳ, ἀναφαίνωντα, ἄτρωπον; 2 ρ→ο M (συνυποφέοων, πεοί) → coordinator `?:worn_sort` (broken tail possible). Sigla: [Fr. οὕτως ἐστὶ] · [Fr. τῇ σῇ γνώσει] · **[Reg. 1, μέσον]** · **[unus Reg. ἀποχωρίζῃ]** · [Fr. τοῦ κατακεντοῦντος] · **[unus Reg. φθονεῖν]**.
  Smeared right edge: p0533 (severe, l.25–48), p0537, p0539, p0541, p0543; p0546 heavy ink. p0542 NOT clipped. Reader F (026–029) LAUNCHED.
- ✅ Reader F (sheets 026–029, 76 slots, ≈0.24M): **R 40 · P 4 · M 5 · ? 27.** M: μόγος, εὐλογῇ, ἀπιστιδίας, πολεονεξίας; numeral «δ᾿» → coordinator `?:diacritic_1bit`. P: «διὰ τὰ κόσμου» (no τοῦ), ἕξῃς (real form), ταυτὸν. Sch. 34 ἐκέρδησα[ν] R; **sch. 49 name: first letter under a blot (?)**; sch. 6 τῶν ἀρετῶν R.
  **p0553 heavily over-inked across the whole Greek column**; right-edge smears p0547, 0549, 0551; p0552 one left blot. No more clipped pages.
- ✅ **Image check merged → `IMAGE-CHECK.tsv` (676): R 313 · M 24 · P 47 · ? 292** (clipped p0502/0514/0516/0530; blotted right edges ≈15 odd pages; breathing_1bit; worn sorts). kt-apply → `checked/`: 174 applied, 31 applied~, 30 doubt-same, 4 already, **74 NOT FOUND** (mostly cross-line joins → GREEK-PATCHES at build).
- **Image check total ≈1.25M** (6 readers). Coordinator downgrades M → ?/P: 2 commas, 1 missing article, 2 ρ→ο, 1 keraia (no [sic] on a single scan's wear).

## Step 4 — apparatus (Sonnet, 6 readers of ≈10 pages, ONE AT A TIME). Reader 1 (pp. 493–502) LAUNCHED.
- ✅ Apparatus reader 1 (pp. 493–502, ≈0.25M): 32 numbered, 12 lettered, 16 bracket-inline, 1 asterisk; 72 lines; 14 markers illegible (blobbed numerals; paired by order + content); 10 orphan Greek-column calls (1)–(10).
  ⚠ Image display failed on most of its p0493/0494 reads → **coordinator re-read both page feet at the plate: (a), (b) p0493 and «* Idem videtur ac οἰηματίας», (c) p0494 match.**
- ✅ Apparatus reader 2 (pp. 503–512, ≈0.19M): 18 numbered (33–50), 13 lettered (l–x), 4 asterisk, 7 bracket-inline; 50 lines; orphan calls (11)–(17). ⚠ Its pp. 503–509 rows were written before its images dropped out («media removed») and restored without re-reading;
  call 50 read «from the sequence» (flagged). **Coordinator plate checks: p0505 (* Orat. 34, p. 542 · ** Cap. 3 De divin. nom. · (m) opening) and p0509 (41–44 + «* Eadem fere cent. I, c. ult.») match.** Reader 3 (513–522) LAUNCHED.
- ✅ Apparatus reader 3 (pp. 513–522, ≈0.23M): 23 numbered, 13 lettered (y, z, then a new alphabet a–j), 2 bracket-inline; 40 lines; 5 numerals illegible; orphan calls (19) p0518, (20) p0521. First images lost to the request limit → re-cropped and re-read each foot before writing.
  **Coordinator plate check p-0521 (67–72, (g), (h) with its anchor): matches.** Reader 4 (523–532) LAUNCHED.
- ✅ Apparatus reader 4 (pp. 523–532, ≈0.18M): 21 numbered, 11 lettered (k–u; p/q on clipped p0530 keyed from the text calls), 2 asterisk, 6 bracket-inline (Fr. ×5, Calecas); 57 lines; 6 markers illegible; orphan Greek-column calls (21)–(32).
  **Coordinator plate check p-0523 (75–79 + «* Fr. Σημείωσον …»): matches.** Note: the Greek-column «(1)…(32)» calls never have foot notes on their pages — a separate keyed series (to the anonymous scholia at the end? — check at the build: scholia numbered 1–50). Reader 5 (533–542) LAUNCHED.
- ✅ Apparatus reader 5 (pp. 533–542, ≈0.19M): 16 numbered (the count wraps after 99: 1–12 here), 12 lettered, 4 bracket-inline; 40 lines; 2 illegible; orphan Greek calls (33)–(39) (p0535 printed «(55)»?). p0540 locator printed «Rom. xvii, 3» (= Joan.; kept as printed).
  **Coordinator plate check p-0539 ((d) continuation, 3, 4): matches.** Reader 6 (543–553) LAUNCHED.
- ✅ Apparatus reader 6 (pp. 543–553, ≈0.23M): 28 numbered, 8 lettered (p–x), 2 bracket-inline; 53 lines; 3 illegible; orphan Greek calls (40)–(50). **p0550 «ΑΝΕΠΙΓΡΑΦΟΥ ΣΧΟΛΙΑ (x)» keys «(x) Ex Raphaelis Dufrenii, nunc Regio, codice.»** (the scholia's source MS).
  **Coordinator plate check p-0550 (34–38, (x)): matches.**
- **Apparatus total ≈1.25M (6 readers), 0 unread pages.** Coordinator plate checks on every reader (p0493, 0494, 0505, 0509, 0521, 0523, 0539, 0550): all match.
  ⚑ The Greek-column calls (1)–(50) never have a foot note: hypothesis = they key the 50 anonymous scholia → the fixer tests it (ENGLISH-FIXES §D 14).
- ENGLISH-FIXES.md (15 rows; §A = the clipped pages reconciled with WITNESS-CLIPPED.md). Opus fixer LAUNCHED.
- ✅ English fixer (Opus, ≈0.36M): all 15 rows. **Clipped-page negatives vs the witness: II.49, II.50, II.63, II.66 CONFIRMED; II.62 «cannot» not in the witness extract but required by the Greek (Ἐὰν μὴ … εὑρεθῆναι … [δύνατα]ι) and the Latin *non potest*.**
  `[?]` filled from the witness: II.66 «involuntary visitations», II.69 «the materials». II.51 «When thou seest» (witness Ὅταν); II.49 ἔτι rendered. Clipped-page terms applied; one standard clipped note per page (5 per-line notes removed; cc-009's p0528 «clipped» note removed).
  **§D14 CONFIRMED: the numerals (1)–(50) in the Greek key the 50 anonymous scholia** ((1) Prologue, (2) I.2, (10) I.79, (19) II.78, (25) III.47, (40) IV.52, (44) IV.60, (50) IV.92; the editor's notes (b), (r), (p) agree) → T note at the scholia heading (cc-015 n4).
  Editor's notes used: (e) I.25 γνώμη; (p) → I.35; (x) II.41 ἐπιφορᾶς; (o) IV.48 «by wandering aloft»; asterisk notes p0505/p0510 to the S notes. Left: (c) I.2 περιεκτική (editor «containing», English «all-embracing»); (u) IV.70 conjecture Πνεύματος.
  Coordinator: cc-009 p0528 «fantasies» ×2 → «images», «irrational affection» → «irrational friendship».

## Step 5 — build (Sonnet, `BUILD.md`) LAUNCHED 2026-11-29 (scholia: the (1)–(50) calls are confirmed keys → keep them, link if the builder supports an anchor).
