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
