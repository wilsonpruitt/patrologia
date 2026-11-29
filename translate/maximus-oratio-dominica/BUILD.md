# BUILD brief — Maximus *Expositio orationis dominicae*, step 5 (Sonnet; written by the coordinator 2026-11-28)

Do the LOCAL site build of `maximus-oratio-dominica` (6 chunks od-001–006, all Greek) following the recipe the *Quaestiones et dubia* used (itself the *Diversa capita*'s):
read `translate/maximus-quaestiones-dubia/BUILD.md` whole and `translate/maximus-quaestiones-dubia/RUN.md` § "Step 5" and § "Step 6" (and its `scripts/qd-tables.py`, which you copy as `scripts/od-tables.py`,
and `translate/maximus-quaestiones-dubia/notes/place.py`, which you copy to `translate/maximus-oratio-dominica/notes/place.py`); for the CLIPPED-SCAN handling read `scripts/dc-tables.py` (its `CLIP` rule) and the `clipped` CONF in `scripts/kt-to-site.py`.
Read `~/patrologia/CLAUDE.md` first, then `translate/maximus-oratio-dominica/RUN.md` whole. Local only: **do NOT deploy, do NOT push, do NOT commit**
(the coordinator commits). Max 3 parallel processes. If a step fails twice for the same cause, stop and report rather than improvising.
After any rebuild, restore `data/volumes.json`'s `generated` date with `git checkout data/volumes.json` if that is its only change.
⚠ `scripts/kt-to-site.py` is SHARED: add a CONF entry for this work; any code change must leave every other work's output byte-identical (guard it, as the *Diversa capita*'s `clipped` section was guarded).

## What is different from the Quaestiones et dubia
1. **Pages 439–458** (20; base `raw/kraken/maximus-oratio-dominica/checked/`), **col = 2×page − 7**, Greek LEFT on even pages, RIGHT on odd. `MP_RANGES=439-458`, `MP_WORK=maximus-oratio-dominica`.
   **p0439 begins at line 25** (the title; lines 1–24 are the end of the Ps 59 exposition); lines 29–30 were restored by hand (`RESTORED-LINES.tsv`, already in `checked/`). **p0458 ends at line 34** (the last scholion);
   Migne's Latin *Monitum ad librum asceticum* follows and is not this work. Check mp-bands' band fits against the plate gutter letters where they look wrong (BAND_SET overrides, as before).
2. **⚠ CLIPPED SCAN, TWO COLUMNS: p0442 (col. 877) and p0444 (col. 881)** — our only scan cuts off the left edge of the Greek column; the translator supplied every line opening from the myriobiblos transcription
   (the `ocr` rows of od-001/od-002's OCR tables on those two pages; the image check gave them `?:clipped_scan`). **Ruling (as Diversa capita col. 1181):** the Greek displays the fills (GREEK-PATCHES from those rows, the dc-tables
   `CLIP` rule extended to both pages), and the cruces page says for each column: «In our scan the left edge of this column is clipped; the line openings are supplied from the myriobiblos transcription and the facing Latin,
   and are not checked against the plate.» `kt-to-site.py`'s `clippedpage` is a single page today: if you extend it to a list, GUARD it (every other work byte-identical, diff old vs new on diversa-capita, quaestiones-dubia, ps59).
   **Exception, from the plate:** p0442.02–03 the plate prints «ἧς ἐν | […l. σὺν Θεῷ]» (a bracket variant, opening clipped): patch the Greek to show «[…l. σὺν Θεῷ]» as a bracket, not as running text.
3. **Greek patches** (`verify/GREEK-PATCHES.tsv`): the **1 kt-apply NOT FOUND** (p0440.44 πάρας πεγρα φόμενον· → πέρας περιγραφόμενον·); the OCR tables' stray/space/heading rows (leaked Latin heads «EXPOSITIO ORATIONIS DOMINICAE»,
   «S. MAXIMI CONFESSORIS», lone «]» column rules, band letters, the garbled title lines p0439.25–28 → the plate's «ΤΟΥ ΑΓΙΟΥ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ / ΕΙΣ ΤΗΝ ΠΡΟΣΕΥΧΗΝ ΤΟΥ ΠΑΤΕΡ ΗΜΩΝ, ΠΡΟΣ ΕΝΑ ΦΙΛΟΧΡΙΣΤΟΝ / ΕΡΜΗΝΕΙΑ ΣΥΝΤΟΜΟΣ»,
   «ΣχΟλια.» → «ΣΧΟΛΙΑ.»); **Migne's bracket sigla exactly as the plate prints them** (the list is in `ENGLISH-FIXES.md` §A and `IMAGE-CHECK.tsv` comments: «[alter cudex ἐπιζητεῖ]», «[Ven. et Fr. ἀποκναιόμενος]», «[marg. Fr. Ἄκουε, Νεῖλε]» …;
   Kraken garbled many: «vειΕr.», «r.», «Εr.»); the two parenthesised marginal glosses p0449 «(Marg. Ἑλληνικὸς λόγος)», «Ὁ δὲ, (Marg. ὁ Ἰουδαϊκὸς λόγος)»; **the scholia keys on p0458 as printed** (αʹ. Fr. · βʹ. · γ. Ven. et Fr. · δʹ. Fr. · εʹ. Fr. · ϛʹ. Fr. · ζʹ. Fr. · ηʹ.).
4. **Paragraph breaks** = the title block, then Migne's paragraphs, matched by sequence to the English; the `SCHOLIA` heading and its 8 scholia (one paragraph each). No lemma heads (the plate has none: the Latin's heads are its own).
   Alignment target 100% sentence-level; list any break you placed by hand.
5. **PRINT-ERRORS** = the **21 M rows** of `IMAGE-CHECK.tsv` (cruces page, not applied) — among them p0449.48 ἀνθύπαρκτος (sense αὐθύπαρκτος), p0445.37 συνενδείξεων, p0446.03 υἱεθεσίας.
   The `?` rows stay as printed (92 clipped by ruling; the rest blotted / breathing on a 1-bit scan, no second scan). plate-reads.json for every page with a PRINT-ERRORS row, and pp. 439, 442, 444, 446, 450, 458 (coordinator reads).
6. **Apparatus — use exactly these files** (all read from images actually seen): `notes/result-1.jsonl` (439–448), `result-2.jsonl` (449–458).
   Series: numbered (Latin Scripture locators), lettered (the editor's Latin notes), asterisk, `bracket-inline` (Migne's brackets and the (Marg.) glosses INSIDE the Greek: already text; they go on the cruces page as notes, NOT placed again).
   Join `continued` notes. Drop `orphanCall`, `none`, `unread`, `work: preceding` lines. Markers recorded illegible (clipped keys p0442/p0444, tiny keys p0451) are placed by their anchorWord where given, else listed. Placement as the Quaestiones et dubia. Report counts per file.
7. **[?] 0 expected** (check the fixer's output). [sic:] 0.
8. **Registry**: key `maximus-confessor-expositio-orationis-dominicae`, slug `oratio-dominica`, volume 90, title "Expositio orationis dominicae", titleEn "On the Lord's Prayer",
   citRange "PG 90, 872–909", 6 chunks, NO `englishState`, status "TRANSLATED 2026-11-28 (kt method, Opus; image-checked; apparatus; LOCAL BUILD, not shipped)", `translationStatus` "exists"-shape as the Quaestiones et dubia's
   (a complete English exists: George C. Berthold, *Maximus Confessor: Selected Writings* (Paulist Press, Classics of Western Spirituality, 1985)), the note ending «Ships the WEAK claim 'New English translation' (never 'First'). Do NOT set 'none'.».
   Place it after the Ps 59 entry (PG 90 by column). **About** (`data/work-about.json`, prefix "DRAFT (Wilson to read). ") + **RECENT** line in `scripts/build-landing.mjs` (DRAFT comment, as the others):
   write the summary FROM THE ENGLISH (read od-001, od-004, od-006): a brief exposition of the Our Father for a «lover of Christ», which finds in the Prayer seven mysteries (theology, adoption by grace, equality of honour
   with the angels, participation in eternal life, the restoration of nature, the abolition of the law of sin, the overthrow of the tyranny of the evil one) and reads it petition by petition; eight Greek scholia follow.
   The Greek is our own OCR of Migne's plates, every doubtful reading checked against the page image; in two columns (877, 881) our only scan clips the line openings, which come from another transcription (say so);
   the editor's notes and bracketed readings shown with working translations; the editor's note (n) says one passage on the daily bread is missing from three of his witnesses and came from the Catena, so he doubts it is Maximus's (say so in one clause). English: Berthold 1985 exists (name it); this is a new translation, not the first. Reuse the Maximus bio. **Do not name an editor of PG 90.**
   Check every detail of the summary against the English.
9. **Chain** as the Quaestiones et dubia (CONF `maximus-oratio-dominica`, prefix `od`) → od-tables → kt-to-site → mark-sentences → `WIDE_PARA=1` align-sentences → verify-english-pg → plate-gate → build-work-page-pg →
   index-work-pg → build-site → build-lookup-grc.py → preflight (target **9 of 10**: the polarity record comes after the blind read).
10. **Read the built page** (`site/pg/90/oratio-dominica/`): title block, the prologue and the seven mysteries, every lemma, the doxology, SCHOLIA 1–8, the clipped-column notes on the cruces page for 877 and 881, no leaked Latin heads / running heads / «]»,
    the restored lines (p0439.29–30) present. `scripts/scan-raw-markers.mjs`. Italic runs crossing a column anchor: fix mechanically, say so.
11. **Report** as before; append "## ✅ Step 5 DONE" to `translate/maximus-oratio-dominica/RUN.md`.
