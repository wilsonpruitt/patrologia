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
- ✅ Apparatus reader 2 (pp. 449–458, ≈0.21M; all 10 seen): 15 numbered (3 keys illegible p0451, not completed), 3 asterisk, 3 lettered (m, n, o), 10 bracket-inline; p0458 none; orphan calls (4), (5) p0449, (6)–(8) p0454.
  ⚠ Its first pass on pp. 449–453 + 458 was written from crops that never displayed: it DELETED those lines itself and redid every page from seen images; its summary says 47 lines, the file has 37 (miscount).
  **Coordinator plate check p-0450 note (m): matches word for word.** (o) p0453 has four line ends under black scan bars: [...] (not restored).
- **Apparatus total ≈0.42M, 0 unread pages.** ENGLISH-FIXES.md (15 rows: brackets with sigla as printed, the (Marg.) glosses, 6 plate readings, lemma heads, scholia sources, the editor's notes). Opus fixer LAUNCHED.
- ✅ English fixer (Opus, ≈0.15M): all 15 rows; sigla quoted as printed in every bracket note; **p0442.02 «with God» → «in God»** (bracket variant «[…l. σὺν Θεῷ]», T); (Marg.) glosses quoted;
  **p0449.29 οὐχ ὃν does NOT construe → participle kept, T «Migne prints ὃν; sense + Latin need ὂν»**; ἀνθύπαρκτος / συνενδείξεων misprint T notes; p0453.33 «the same acquisition» (as printed); od-003 lemma-head notes rewritten;
  p0444.36 «the Lord» = witness, confirmed by the lemma of note (g); scholia-sources T note. Editor's notes: **(d) p0443 σαφηνίσας kept by the editor → added to od-002 n3**; others agree.
  ⚑ **Note (n) p0452: the passage «πλὴν ὁ τὸν ἄρτον τοῦτον … δέξασθαι δύναται» (od-005) is missing from Reg., Ven. and Fr.; the editor took it from the Catena and doubts it is Maximus's** — shown on the page with its working English (placement at build); mention in the about text.
  Coordinator: od-002 n25 «Migne prints ἅγιαν» dropped (p0445.24 is `?` blotted); od-004 n8 headword συλλήγουσαι (plate, result-2).

## Step 5 — build (Sonnet, `BUILD.md`) LAUNCHED 2026-11-28

## ✅ Step 5 DONE 2026-11-28: LOCAL site build (Sonnet; nothing deployed, pushed or committed)
`scripts/od-tables.py` (adapted from `qd-tables.py`; run after `MP_STRICT=1 MP_WORK=maximus-oratio-dominica MP_DJVU=raw/pg090/090_djvu.xml MP_CMAP=data/pg-column-maps/pg090.json MP_BYCLASS=1 MP_RANGES=439-458 python3 scripts/mp-bands.py`) rebuilds `verify/GREEK-{DROPS,BREAKS,BANDS,PATCHES}.tsv`; `CHUNKS.tsv` written (od-001..006, p-0439:25 – p-0458:34); `od-001.md`'s header `range:` changed p-0439:29 → p-0439:25 (kt-to-site reads the range there; the title block was otherwise cut off); `notes/place.py` = copy of the Quaestiones et dubia's with two result files (1: 439–448, 2: 449–458). `CONF['maximus-oratio-dominica']` added to `kt-to-site.py`; the ONLY other code change: `clippedpage` may be a LIST (two clipped columns) in the cruces "readings checked" sentence; a string behaves as before. **Verified byte-identical** (old vs new script, every file of src/greek, src/pg-latin, src/english incl. cruces.md): diversa-capita (60 files), quaestiones-dubia (21), ps59 (9): diff 0; their src restored from git.
**Greek:** GREEK-PATCHES **197 rows** = 44 hand (title block ×3; the kt-apply NOT FOUND p0440.44 πάρας πεγρα | φόμενον → πέρας περιγρα-|φόμενον; Migne's bracket sigla as the plate prints them; the two «(Marg. …)» glosses p0449; scholia keys; stray «]» / band-letter remnants) + 59 table rows (stray/space/heading) + **94 clipped-column fills** (pp. 442 and 444: every `ocr`/`doubt` row, line openings anchored on the line start; hyphen-joined rows patch the opening of the second line; source column says «COL. 877/881 … NOT read at the plate»); **plate-exception p0442.02–03** patched to «ἧς ἐν | […l. σὺν Θεῷ]» (bracket). **Six more plate readings by hand** (found when the page was read, not in the image check): p0454.16 ἔφεαιν→ἔφεσιν, p0451.40 με-→μι- (μι-|μούμενοι), p0458.33 ούσεως→φύσεως (φ blotted), p0458.29 μιένη→μένη, p0458.30 τὸν→τον, p0441.44 Αόγος→Λόγος. Drops 1 (p0456.56 running head). Bands 72 (mp-bands' fit kept; p0441 and p0455.29 C checked on the plate; the other pages NOT eyeballed one by one; p0442's D at line 41 looks high). **Breaks 54** (title + 53 paragraph starts, ALL placed by hand from the English; 59 paragraphs, counts equal chunk by chunk: 11/9/7/6/9/17). PRINT-ERRORS 21 M rows (cruces, not applied); `[sic:]` 0, `[?]` 0.
**Apparatus:** result-1 59 lines → 55 kept (3 orphanCall, 1 none): 31 numbered, 12 lettered, 11 bracket-inline, 1 asterisk; result-2 37 lines → 31 kept (5 orphanCall, 1 none): 15 numbered, 3 lettered, 10 bracket-inline, 3 asterisk. 0 continuations to join, 0 unread / preceding / following. **85 notes**; 0 Greek-keyed numbered `[n:]` placed (all numbered keys are Latin-column Scripture locators); **32 of 43 Scripture locators mirrored** to the translators' S notes (od-001 4, od-002 5, od-003 11, od-004 2, od-005 2, od-006 8); the other **53 on the cruces page** (20 bracket-inline, 15 lettered, 14 numbered, 4 asterisk). Cruces: the clipped-column notes for **877** and **881** stand under their own headings; «of them 99 stand on the clipped columns 877 and 881».
**Chain:** od-tables → place → kt-to-site → mark-sentences (59 paragraphs, 163 sentences) → `WIDE_PARA=1` align-sentences **96.6%** (57/59 sentence-level; 2 paragraphs at paragraph level: od-003 ¶3 (Greek 9 sentences vs the aligner's 4 English: the `[n:]` notes after sentence-final `*` hide the English break from the shared segmenter) and od-006 ¶5 (3 vs 1, one long English sentence); 0 ragged groups; 3 wide beads) → verify-english-pg OK → plate-gate OK (0 markers, 15 reads) → build-work-page-pg (20 column blocks) → index-work-pg (33 scripture, 0 fontes, 1 unparsed «Matth. vi, 25. 26.») → build-site → build-lookup-grc → **preflight 9 of 10** (only NOT POLARITY-CHECKED); scan-raw-markers clean; `data/volumes.json` restored. Registry entry after Ps 59 (no `englishState`), DRAFT about, DRAFT RECENT line, `data/plate-reads.json` entry (15 pages). **English: no change** (no italic run crosses a column anchor).
**Built page read** (`site/pg/90/oratio-dominica/`): title block (3 paragraphs), prologue, the seven mysteries, the five lemma paragraphs (Πάτερ ἡμῶν … / Γενηθήτω … / Τὸν ἄρτον … / Καὶ ἄφες … / Καὶ μὴ εἰσενέγκῃς …) each its own paragraph, the doxology, ΣΧΟΛΙΑ and scholia 1–8 with keys «αʹ. Fr. · βʹ. · γ. Ven. et Fr. · δʹ. Fr. · εʹ. Fr. · ϛʹ. Fr. · ζʹ. Fr. · ηʹ.»; restored p0439.29–30 present; no leaked Latin heads / running heads / lone «]». ⚠ The shared Maximus bio on the page names an editor (Combefis), as on the other Maximus pages. ⚠ Non-words still in the Greek where the plate is blotted and no reading could be settled: p0454.53 φύ-|τεως (φύσεως?), p0455.28–29 τει-|ρασμῷ (πειρασμῷ?), p0455.39 ἀφθαρσίες, p0456.43 ἐγωγῇ (ἀγωγῇ?): left as Kraken read, for the coordinator. ⬜ Next: blind polarity read (Opus), then Wilson: DRAFT about/RECENT → deploy (own OK) → push (own OK).
- Coordinator after the build (≈0.35M): builder's 6 extra Greek fixes are plain OCR slips (ἔφεαιν, Αόγος, ούσεως …: accepted); 4 blotted non-words left as Kraken read them (Q&D precedent: `?` stays as printed);
  alignment 96.6% (2 paragraphs paragraph-level: od-003 ¶3, od-006 ¶5) accepted; ⚠ the SHARED Maximus bio names Combefis (all Maximus pages; Wilson's call, not changed here).

## Step 6 — blind polarity read (2 Opus readers, `data/briefs/MAXIMUS-ORATIO-DOMINICA-BLIND-READ-BRIEF.md`) LAUNCHED 2026-11-28
- ✅ Blind read (2 Opus readers, ≈0.27M; reports `data/briefs/MAXIMUS-ORATIO-DOMINICA-BLIND-READ-R{1,2}.md`): **no negative dropped or added in the work.** R2 (0004–0006, scholia): 0 findings.
  R1 (0001–0003): 4 probable, applied 3 in od-003 — F1 col. 888 lost question mark («… the great King? In which …»); F2 col. 889 ἀπέθετο restored as main verb («he had already put away»); F4 col. 885 «desire's own pleasures» (οἰκείων = desire's);
  **F3 «singular» → «monadic» REJECTED** (Epistulae glossary: μοναδικός is NOT «monadic»; T note stands). Greek: plate p0441 «τῶν λε-|χθέντων» (file λα-) → HAND patch in od-tables. Withdrawn by R1: μητέρα παρθένων (already a PRINT-ERROR).
  Rebuild + `polarity-record.mjs` (6 chunks, 3 sites) handed to the step-5 builder (resumed).

## ✅ Step 6 DONE 2026-11-28: rebuild after the blind read (Sonnet; LOCAL, nothing deployed, pushed or committed)
Coordinator's changes in: three od-003 English fixes (question mark restored; ἀπέθετο as main verb; «desire's own pleasures») + HAND patch p0441.36 λα- → λε- (plate: «τῶν λε-|χθέντων»). Re-ran mp-bands → od-tables (198 patches: 45 hand, 59 table, 94 clipped; 54 breaks) → place → kt-to-site → mark-sentences (59 ¶, 163 sentences) → `WIDE_PARA=1` align-sentences **96.6%** (57/59; same two paragraph-level fallbacks, od-003 ¶3 and od-006 ¶5) → verify-english-pg OK → plate-gate OK. `polarity-record.mjs maximus-confessor-expositio-orationis-dominicae --chunks 6 --sites 3` recorded. Then build-work-page-pg → index-work-pg → build-site → build-lookup-grc → **preflight 10 of 10**; scan-raw-markers clean; `data/volumes.json` restored. src/greek/…/0001.md reads **λεχθέντων**; the three English fixes appear on the built page.

## ⬜ For Wilson (#10)
Read the DRAFT about text (`data/work-about.json`, key maximus-confessor-expositio-orationis-dominicae) + the DRAFT RECENT line (`scripts/build-landing.mjs`); then strip DRAFT → rebuild (`node scripts/build-site.mjs maximus-confessor-expositio-orationis-dominicae`, preflight) → ONE deploy (own OK) → push (own OK) → `englishState: "ours"` (own OK). ⚠ the shared Maximus bio names Combefis (all Maximus pages).
**Burn #10 all-in ≈2.6M** (translation 0.50 · sweep 0.16 · image check 0.39 · apparatus 0.42 · fixer 0.15 · build 0.35 + rebuild 0.05 · blind read 0.27 · coordinator ≈0.3) vs the ≈2–2.5M go.
