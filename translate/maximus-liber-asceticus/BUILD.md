# BUILD brief — Maximus *Liber asceticus*, step 5 (Sonnet; written by the coordinator 2026-11-28)

Do the LOCAL site build of `maximus-liber-asceticus` (6 chunks la-001–006, all Greek) following the recipe the *Expositio orationis dominicae* used (built today; itself the *Quaestiones et dubia*'s):
read `translate/maximus-oratio-dominica/BUILD.md` whole and `translate/maximus-oratio-dominica/RUN.md` § "Step 5" and § "Step 6" (and its `scripts/od-tables.py`, which you copy as `scripts/la-tables.py`,
and `translate/maximus-oratio-dominica/notes/place.py`, which you copy to `translate/maximus-liber-asceticus/notes/place.py`); the clipped-column handling there (`clippedpage` list, the CLIP fills) is the model for this work's BLOTTED columns.
Read `~/patrologia/CLAUDE.md` first, then `translate/maximus-liber-asceticus/RUN.md` whole. Local only: **do NOT deploy, do NOT push, do NOT commit**
(the coordinator commits). Max 3 parallel processes. If a step fails twice for the same cause, stop and report rather than improvising.
After any rebuild, restore `data/volumes.json`'s `generated` date with `git checkout data/volumes.json` if that is its only change.
⚠ `scripts/kt-to-site.py` is SHARED: add a CONF entry for this work; any code change must leave every other work's output byte-identical (guard it, as the *Diversa capita*'s `clipped` section was guarded).

## What is different from the Expositio orationis dominicae
1. **Pages 459–472 + 483–492** (24; base `raw/kraken/maximus-liber-asceticus/checked/`). ⚠ **pdf 473–482 are a duplicate scan** (`pg090.json` `duplicateLeaves`): never used; kt-to-site skips them. **col = 2×page − 7 to p472,
   2×page − 27 from p483** (the column map has every page). `MP_RANGES=459-472,483-492`, `MP_WORK=maximus-liber-asceticus`. **p0459 begins at line 1** (the title; Kraken lost the capitals: patch the plate's
   «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ / ΜΑΞΙΜΟΥ ΤΟΥ ΟΜΟΛΟΓΗΤΟΥ / ΛΟΓΟΣ ΑΣΚΗΤΙΚΟΣ / Κατὰ πεῦσιν καὶ ἀπόκρισιν» and «ΑΔΕΛΦΟΣ, Ο ΓΕΡΩΝ»). **p0492 ends at line 17** (Photius); Migne's *Monitum* to the *Capita de caritate* follows: not this work.
   Restored lines (`RESTORED-LINES.tsv`: p0464 last line, p0491.47–54 Photius) are already in `checked/`. Band fits checked where they look wrong (BAND_SET overrides).
2. **⚠ INK-BLOTTED COLUMNS (our only scan):** p0459 (col. 912) line ENDS 19–36; **p0484 (col. 941) line OPENINGS ≈20–55**; p0486 (col. 945) top, openings; p0488 (col. 949) openings 1–45 (mostly legible); **p0490 (col. 953) openings 2–13, 16–24, 40, 45**; p0491 (col. 955) line ENDS ≈28–40.
   The translators supplied the hidden letters (no witness: from the sense, the Septuagint, the facing Latin); the image check gave them `?:blotted_scan`. **Ruling (as the clipped columns of #10):** the Greek displays the fills
   (GREEK-PATCHES from those `ocr`/`doubt` rows), and the cruces page says for each column: «In our scan ink damage covers the line openings [ends] of this column; the hidden letters are supplied from the sense, the Septuagint and the facing
   Latin, and are not checked against the plate.» Use the `clippedpage`/`clipped` mechanism (it is a list now) with this wording; GUARD any code change (every other work byte-identical: oratio-dominica, quaestiones-dubia, diversa-capita).
3. **Greek patches** (`verify/GREEK-PATCHES.tsv`): the **4 kt-apply NOT FOUND** (p0463.35 bracket «[al. κατάγει. Fr. κατῆγε]»; p0472.21–22 «[Fr. φιλο-|σκῶπται]»; p0484.28 the period «πάλιν· Ὁρῶν …» as the image check comment gives it; p0488.46
   «[Six. Ἑώρακας ὡς κατενύγη. Fr. εἶδες ὅτι]»); the OCR tables' stray/space/heading rows (leaked «LIBER ASCETICUS», «S. MAXIMI CONFESSORIS», lone «]» / «[» column rules — many in this work, band letters, **section numerals as the
   plate prints them** «αʹ.» … «μεʹ.»: read a few on the plate and keep the form; §15, §25, §37 numbered by sequence where the plate's numeral is lost — patch what the plate shows); **every bracket with its siglum exactly as the plate prints it**
   (`ENGLISH-FIXES.md` §A lists them all; Kraken garbled most); the p0460.25 bracketed stretch (keep its brackets); the Photius head «ΕΚ ΤΩΝ ΦΩΤΙΟΥ.».
4. **Paragraph breaks** = the title block, the persons line, each numbered section (1–45) — and within a section the paragraph breaks Migne prints — then «Ἀμήν», then FROM PHOTIUS (title line + 2 paragraphs). Matched by sequence to the English; list any break you placed by hand.
5. **PRINT-ERRORS** = the **17 M rows** of `IMAGE-CHECK.tsv` (cruces page, not applied) — among them p0484.06 ναῦν (Rom 1:28 νοῦν), p0487.54 ἔτι, p0488.40 Ἰσραήλ (sense Jezreel), p0490.46 σεαυτὸν, p0464.12 ἐνεδείκνυτα.
   The `?` rows stay as printed (blotted by ruling; breathing_1bit; worn sorts — **3 worn sorts were downgraded from M by the coordinator: never a [sic] on them**). plate-reads.json for every page with a PRINT-ERRORS row, and pp. 459, 460, 464, 468, 484, 485, 486, 491 (coordinator reads).
6. **Apparatus — use exactly these files** (all read from images actually seen; result-1's p0459/p0460 re-checked at the plate by the coordinator): `notes/result-1.jsonl` (459–466), `result-2.jsonl` (467–472, 483–484), `result-3.jsonl` (485–492).
   Series: numbered (Latin Scripture locators, one sequence 1–≈110; p0484's «1», «2» may be 100, 101 printed short: keep as printed, place by anchorWord), lettered, asterisk (Photius), `bracket-inline` (to the cruces page as notes, NOT placed again).
   Drop `orphanCall`, `none`, `unread`, `work: following` lines. Illegible markers placed by anchorWord where given, else listed. Report counts per file.
7. **[?] 0 expected** (the fixer removes la-005's). [sic:] 0.
8. **Registry**: key `maximus-confessor-liber-asceticus`, slug `liber-asceticus`, volume 90, title "Liber asceticus", titleEn "The Ascetic Discourse", citRange "PG 90, 911–956", 6 chunks, NO `englishState`,
   status "TRANSLATED 2026-11-28 (kt method, Opus; image-checked; apparatus; LOCAL BUILD, not shipped)", `translationStatus` "exists"-shape as #10's (complete Englishes exist: Polycarp Sherwood, *St. Maximus the Confessor: The Ascetic Life; The Four Centuries on Charity*
   (Ancient Christian Writers 21, Newman Press, 1955); George C. Berthold, *Maximus Confessor: Selected Writings* (Paulist Press, 1985)), the note ending «Ships the WEAK claim 'New English translation' (never 'First'). Do NOT set 'none'.».
   Place it after the *Expositio orationis dominicae* entry. **About** (`data/work-about.json`, prefix "DRAFT (Wilson to read). ") + **RECENT** line in `scripts/build-landing.mjs` (DRAFT comment):
   write FROM THE ENGLISH (read la-001, la-003, la-006): a dialogue in forty-five sections between a brother and an old man on the aim of the Lord's becoming man, keeping the commandments through love (of enemies too), unceasing prayer and the war with the demons,
   ending in a long lament and call to compunction woven from the prophets and Paul; Migne prints after it Photius's notice of the work from the *Bibliotheca*. The Greek is our own OCR of Migne's plates, every doubtful reading checked against the page image;
   our only scan has ink damage over parts of six columns (912, 941, 945, 949, 953, 955), where the hidden letters are supplied and marked (say so); ten leaves of our scan are a duplicate and are skipped (do NOT say this on the page: internal); the editor's notes and bracketed
   readings shown with working translations. English: Sherwood 1955 and Berthold 1985 exist (name them); this is a new translation. Reuse the Maximus bio. **Do not name an editor of PG 90.** Check every detail against the English.
9. **Chain** as #10 (CONF `maximus-liber-asceticus`, prefix `la`) → la-tables → place → kt-to-site → mark-sentences → `WIDE_PARA=1` align-sentences → verify-english-pg → plate-gate → build-work-page-pg → index-work-pg → build-site →
   build-lookup-grc.py → preflight (target **9 of 10**: the polarity record comes after the blind read). ⚠ #10's builder had to fix `od-001.md`'s `range:` header so the title block was read: check `la-001.md`'s.
10. **Read the built page** (`site/pg/90/liber-asceticus/`): title block, sections 1–45 in order, the Amen, FROM PHOTIUS, the blotted-column notes on the cruces page, no leaked Latin heads / running heads / «]», the restored lines present,
    **p0472 → p0483 runs on without a gap or a doubled page**. `scripts/scan-raw-markers.mjs`. Italic runs crossing a column anchor: fix mechanically, say so.
11. **Report** as before; append "## ✅ Step 5 DONE" to `translate/maximus-liber-asceticus/RUN.md`.
