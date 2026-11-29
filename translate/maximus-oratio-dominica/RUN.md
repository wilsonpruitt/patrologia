# RUN — Maximus the Confessor, *Expositio orationis dominicae* (PG 90.872–909), queue #10

Opened 2026-11-28 (Opus coordinator). **Wilson's go 2026-11-28: "Opus go"**, given on a ≈0.75M figure (the queue's old 115K/1,000-word rate);
the measured rate on recent works is ≈250K/1,000 (resume note) and #9 ran ≈3.3M for 8.7K words → realistic **≈1.6–2.4M** for ≈6.4K words.
⚠ Restated to Wilson before any agent launches. Models: Opus translation + Opus blind read, Sonnet volume steps. Work dir / Kraken key `maximus-oratio-dominica`.
English exists: **George C. Berthold, *Maximus Confessor: Selected Writings* (Paulist, CWS, 1985)** → weak badge only.

## Setup 2026-11-28
- **Column map** `pg090.json` extended to p458: corners read p450 = 893/894, p458 = 909/910 (Greek left) → col = 2×page − 7 holds (p440 = 873/874 already verified).
- **Range** p0439:25 (title «ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ / ΕΙΣ ΤΗΝ ΠΡΟΣΕΥΧΗΝ ΤΟΥ ΠΑΤΕΡ ΗΜΩΝ, ΠΡΟΣ ΕΝΑ ΦΙΛΟΧΡΙΣΤΟΝ / ΕΡΜΗΝΕΙΑ ΣΥΝΤΟΜΟΣ»,
  below the end of Ps 59 «αἰῶνας. Ἀμήν.») – p0458:34, incl. **Migne's Greek ΣΧΟΛΙΑ αʹ–ηʹ** (p0458.05–34, after «Ἀμήν.»). *Liber asceticus* begins p0459 (not ours).
- **Witness**: myriobiblos `raw/mirrors/myriobiblos-maximos/paterhmon.html`.
- `kt-scaffold.py` WORKS entry added.
- Kraken launched 2026-11-28 on pp. 439–458 (20 pages) beside the whole-PG run (PG 119).
- ✅ Kraken 20/20 → kt-rules 253 changes (glyph 148, accent 78, lexical 27).
- **Lost-line audit:** kt-lost: 2 BODY = garbled Latin heads (not ours); FOOT? p0446 y=6121 = Migne's note (l) (apparatus, correct). **p0439: the first two Greek lines of
  the prologue were lost** (one never segmented, one misclassed FOOT?): **restored by hand from the plate** (`RESTORED-LINES.tsv`), kt-rules re-run.
  Witness scan (every run of ≥5 myriobiblos words absent from the base): only myriobiblos's own page header/footer → **no other body loss**.
- Witness `kt-witness.py` paterhmon: 13 blocks, 92–99% matched → **193 rows** in `checked/DOUBTS.tsv` (36 large blocks skipped).
- Plate seen at p450/458 corners: p0446 foot carries a lettered note «(l) Τὴν παγίαν καὶ ἀμετάθετον. Male Cat. παναγίαν …» → a lettered apparatus layer exists (read at the apparatus step).
- **CARD** (`CARD.md`, from Q&D's: treatise shape, lemmata, the seven mysteries' fixed English, SCHOLIA αʹ–ηʹ in od-006) · **GLOSSARY** = Q&D's + its sweep rulings at the head.
- **Chunks** (6, page ends): od-001 p0439:29–p0442 (1,071) · od-002 p0443–0445 (945) · od-003 p0446–0448 (1,208) · od-004 p0449–0451 (1,143) · od-005 p0452–0454 (1,151) ·
  od-006 p0455–p0458:34 (1,391, incl. the 8 scholia) = **6,909**. Briefs `_briefs/od-001_002`, `od-003_004`, `od-005_006` (≈13K words each).
- ✅ Wilson 2026-11-28: **"Go"** on the corrected ≈2–2.5M all-in.

## Step 1 — translation (Opus, 3 briefs at once: od-001_002, od-003_004, od-005_006) LAUNCHED 2026-11-28
- ✅ Brief od-005_006 DONE: od-005 1,151 Greek → ≈1,524 English, 14 notes, 42 OCR rows (21 ocr, 13 stray, 1 space, 7 doubt), cols 897–901, end of «daily bread» → «Forgive us our debts»;
  od-006 1,391 → ≈1,830, 22 notes, 44 rows (21 ocr, 13 stray, 2 space, 1 heading, 7 doubt), cols 904–909, «Forgive» (end) → «deliver us from the evil one», recapitulation, Ἀμήν, SCHOLIA 1–8.
  Brackets: p0453.34 [ζωῆς δηλονότι] supplied (Latin *vita scilicet*); p0454.10 [vel Fr. ἀποκναιόμενος] variant (garbled «vειΕr.»); p0454.30 μνήμη[r. μνήμην] (English keeps dative);
  p0454.55 [r. ἥτις ἔσται] (English keeps «is»); p0456.10 [ἄμωμον] variant; **p0456.48–49 [Fr. Ἄκουε, Νεῖλε]** (out of text, T; Latin silent); p0457.14 [ὁ Θεὸς δηλονότι, καὶ ὁ διάβολος] supplied.
  Scholia keys «Fν./Εν./Εr./Fr.» → probably all «Fr.»; «γ.v.εr.» → «γʹ. vel Fr.»? → **read at the plate**.
  Least sure: **p0454.11 μὴ φυλάττων** (kept μή, with the wearied man; Latin positive *id custodiens*, with the forgiver: POLARITY → plate + blind read); p0453.33 τὴν αὐτὴν κτῆσιν «its acquisition» (αὐτῆς?); p0455.20 article lost?
  Terms: **ἐπιούσιος «daily» (lemma) vs ἐφήμερος «day-to-day» — SWEEP vs od-004**; ἔννοια notion / νόημα concept; ἀνυπόστατα πάθη «passions without hypostasis»; ὑπόστασις p0457.52 hypostasis + T (Heb 11:1);
  προκέχρηκε «has lent beforehand»; διαβολή slander (+ T on διάβολος); δικαιοσύνη righteousness (Mt 6:33) / justice; φιλάνθρωπος «one who loves man».
- ✅ Brief od-001_002 DONE (≈0.17M): od-001 1,071 → ≈1,400, 17 notes, 70 rows (63 ocr, 2 space, 4 stray, 1 doubt), cols 872–877, prologue + the seven mysteries + their exposition 1–5, ends «δείκνυ-»;
  od-002 945 → ≈1,270, 27 notes, 86 rows (61 ocr, 8 space, 9 stray, 8 doubt), cols 880–884, first lemma (p0445.10), ends «ἁγιάζοντες αὐτοῦ ἐπὶ».
  ⚠ **p-0442 (col. 877) and p-0444 (col. 881): OUR ONLY SCAN CLIPS THE LEFT MARGIN** (coordinator saw both plates at 150 dpi: the line openings are not on the image; same defect as
  Diversa capita col. 1181, same single scan: `patrologia-volumes/090.pdf` is identical, no Calfa, no Gallica, Google Books images unavailable). Translator rebuilt every opening from
  myriobiblos + the Latin (≈96 `ocr` rows at medium). **Ruling (as col. 1181): NOT plate-checkable → excluded from the image check; the Greek displays the myriobiblos fills; the cruces
  page says so for cols. 877 and 881.** If another PG 90 scan turns up, re-read them.
  Brackets: p0444.10 «[alter codex ἐπιζητεῖ]» (plate; variant, English νομοθετεῖ); p0444.19 [r. ῥήματα]; p0445.06 [r. γυμνάζοντες]; p0445.41 [ἐπειγόμεθα]; lone «]» ×3 = stray.
  Least sure: p0442.02 σὺν/ἐν Θεῷ; p0444.36 (opening lost, Latin *de voto*); p0444.18 «διὰ σαρκὸς» restored from the Latin (witness silent); p0445.01 a short last line lost?
- ✅ Brief od-003_004 DONE (≈0.17M): od-003 1,208 → ≈1,566, 28 notes, 42 rows (24 ocr, 3 space, 6 stray, 9 doubt), cols 885–889, «Hallowed» (cont.) → «Thy kingdom come» (Gal 3:28);
  od-004 1,143 → ≈1,390, 21 notes, 37 rows (23 ocr, 3 space, 7 stray, 4 doubt), cols 892–896, kingdom (cont.) → «Thy will be done» (lemma p0451.10), ends «συν-».
  Brackets: [ἐξορία]; [, γῆν, μέσην]; [ἐπαιρόμενος ἢ κενοδοξῶν]; [λυπούμενος]; [r. τὸν Χριστοῦ μαθητὴν]; [σο, καὶ ἀλλοκότων]; [v. συλλέγουσαι· Fr. συνάγουσαι] (all variants, English = printed).
  **Plate: (a) p0446.05/.17 the Latin sets lemma heads *Sanctificetur* / *Adveniat* — lost Greek lemma lines? (b) od-004 garbled parentheses «(Δα. Ἑλληνικὸς λόγος)», «(Μαὁ Ἰουδαϊκὸς λόγος)»: kept out
  of the English as glosses (neither Latin nor witness has them) — author's text or apparatus?** p0449.48 ἀνθύπαρκτος → αὐθύπαρκτος; p0449.29 ὃν → ὂν (Latin); p0451.25 God speaks «to David» (T).
- **Translation burn ≈0.50M** (0.17 + 0.17 + 0.16).

## Step 2 — sweep (Sonnet, `SWEEP.md`) LAUNCHED 2026-11-28

## Step 3 — image check pass 1: `kt-sheet` → **250 rows, 11 sheets** (197 word, 53 line); **103 rows on clipped p0442/p0444** (verdict only where the letters are visible, else `?:clipped_scan`).
Brief `IMAGE-CHECK-BRIEF.md`. Readers ONE AT A TIME (Opus): A = 001–006 LAUNCHED beside the Sonnet sweep (reads no images); B = 007–011 after A.
- **Wilson 2026-11-28: "Keep going on Maximus next work after this is done. No need to check"** → no burn stops for the rest of #10 or for #11 *Liber asceticus*; deploy / push / englishState still each wait for his OK (hard stops).
- ✅ Sweep DONE (Sonnet, ≈0.16M): 17 edits — ἀπαθής/ἀπαθῶς → dispassionate/dispassionately (impassible of God), κένωσις → self-emptying, **seam 002/003: ἐπί had been lost, restored**;
  ἐπιούσιος T notes cross-referenced to od-005 n2; scholion 4 «accounts» (λόγων); 2 duplicate S notes → cross-refs. Seams clean; lemmas match the Greek; thou/you right; no `[?]`.
  Coordinator: ἀϊδίου ζωῆς = «eternal life» stands (SWEEP.md was wrong to say everlasting; CARD/glossary right); seam joined as «hallowing his name upon | [885] earth, both»; scholion 4 «Hellenic» → «Greek» (= od-004).
- ✅ Reader A (sheets 001–006, 144 slots, ≈0.18M; own 600 dpi crops for most): **R 22 · P 4 · M 7 · ? 111** (92 `?:clipped_scan` on p0442/p0444; 19 blotted / breathing: rough = smooth on this 1-bit scan).
  **Sense: p0442.02–03 the plate prints «ἧς ἐν | […l. σὺν Θεῷ]»: σὺν Θεῷ is Migne's BRACKET VARIANT (opening letters clipped, prob. «[al.»), the running text ἐν → English «in God» + T (fixer).**
  **Bracket sigla as printed (fixer: quote them):** p0444.10 «[alter cudex ἐπιζητεῖ]» (sic cudex); p0444.19 «[Cat. Fr. Venet., … ῥήματα]» (rest clipped); p0445.06 «[Venet. et Fr. γυμνάζοντες]»; p0445.41 «[in cat. ἐπειγόμεθα]»; p0446.09 «[cat. ἐξορία]».
  M: p0440.40 λογιομοὶ, p0440.42 την, p0445.28 «εἶναι (j).», p0445.36 «γενόμενα. δι᾿», **p0445.37 συνενδείξεων (sense -εως)**, **p0446.03 υἱεθεσίας**, p0446.33 ἄγγελοὶι. **p0446.05/.17: NO lemma lines on the plate** (P; the Latin's heads are its own). p0444.36 before περὶ = a note key «…)·», not Κυρίῳ (clipped).
- Reader B (sheets 007–011) LAUNCHED.
- ✅ Reader B (sheets 007–011, 106 slots, ≈0.21M; own crops nearly throughout): **R 59 · P 11 · M 14 · ? 22.** **p0454.11 μή IS printed** (R: English stands). p0449.29 plate **οὐχ ὃν** (P; translator read ὂν with the Latin → fixer: keep ὂν as sense + T «Migne prints ὃν»? decide);
  **p0449.48 ἀνθύπαρκτος printed** (M; αὐθύπαρκτος = correction, T); p0453.33 «πρὸς τὴν αὐτὴν κτῆσιν» printed (P: English «its acquisition» → «the same acquisition»? fixer).
  **The parentheses = «(Marg. Ἑλληνικὸς λόγος)», «Ὁ δὲ, (Marg. ὁ Ἰουδαϊκὸς λόγος)»: Migne's marginal glosses** → out of the running English, T quoting them.
  **Sigla as printed:** p0447.05 [alter codex, γῆν, μέσην] · p0448.16 [Fr. alterque Reg. τὸν Χριστοῦ μαθητὴν] · p0448.23 [alter codex, καὶ ἀλλοκότων] · p0450.17 [Venet. συλλέγουσαι· Fr. συνάγουσαι] ·
  p0453.34 [marg. ζωῆς δηλονότι] · **p0454.10 [Ven. et Fr. ἀποκναιόμενος]** · p0454.30 [Fr. μνήμην] · p0454.55 [Fr. ἥτις ἔσται] · **p0456.48 [marg. Fr. Ἄκουε, Νεῖλε]** · p0457.14 [marg. ὁ Θεὸς δηλονότι, καὶ ὁ διάβολος].
  **Scholia keys (p0458): αʹ. Fr. · βʹ. — · γ. Ven. et Fr. · δʹ. Fr. · εʹ. Fr. · ϛʹ. Fr. · ζʹ. Fr. · ηʹ. —** (sources of the scholia, not notes).
  M with sense: Ἰωρδάνης, Ηατρὶ, «τῆς νοουμένων» (no τῶν), «ῥητῶν δύναμιν» (no τὴν), πρεσβεύεται, παρθένων, Μονογενο ς, πυλυαρχίας, ἀγαθων, σύνολεν + 3 broken sorts. Numbered calls (3), (6), (7), (8) in the Greek on p0448/p0454.
- ✅ **Image check merged → `IMAGE-CHECK.tsv` (250): R 81 · M 21 · P 15 · ? 133** (92 clipped). `kt-apply` → `checked/`: 53 applied, 12 applied~, 15 doubt-same, 1 already, **1 NOT FOUND** (p0440.44 πάρας πεγρα φόμενον· → GREEK-PATCH).
  Clipped p0442/p0444 fills → GREEK-PATCHES at build (the dc-tables CLIP rule) + `kt-to-site` `clipped` note for cols 877 and 881.

## Step 4 — apparatus (Sonnet, 2 readers of 10 pages, ONE AT A TIME). Tiles `notes/img` (76). Reader 1 (pp. 439–448) LAUNCHED.
- ⚠ CARD § Terms edit of 2026-11-28 did not land (header mismatch): the translators worked without the seven-mysteries list; the sweep applied it (consistent).
- ✅ Apparatus reader 1 (pp. 439–448, ≈0.20M; all 10 seen, own crops): 31 numbered, 12 lettered, 11 bracket-inline, 1 asterisk; p-0439 none. 5 markers illegible (clipped keys p0442/p0444); orphan calls (1) p0440, (2) p0447, (3) p0448.
  **Coordinator spot-check: note (l) p-0446 matches my own plate read.** Weak: p0443 `*` note «δ[ι᾽]ὅ»; p0445 (j) «præelum» (en a guess); p0444 [Cat. Fr. Venet., … cut at line end. Reader 2 (pp. 449–458) LAUNCHED.
