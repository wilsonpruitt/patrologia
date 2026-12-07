# BUILD brief — Maximus *Quaestiones ad Thalassium* + scholia, local build (Sonnet; written by the coordinator 2026-12-06)

Do the LOCAL site build of `maximus-ad-thalassium` (68 chunks tq-001–068, all Greek) following the recipe the *Capita theologica* used last (same volume, same pipeline, built 2026-12-06):
read `translate/maximus-capita-theologica/BUILD.md` whole and `translate/maximus-capita-theologica/RUN.md` from «## Build» on (and the *Capita de caritate*'s `BUILD.md` where that one points to it). Read `~/patrologia/CLAUDE.md` first, then
`translate/maximus-ad-thalassium/RUN.md` (from «## Step — English fixers» on, and every line that says GREEK-PATCHES, PRINT-ERRORS, heading or restored), and `ENGLISH-FIXES.md`.
Local only: **do NOT deploy, do NOT push, do NOT commit** (the coordinator commits). Max 3 parallel processes. If a step fails twice for the same cause, stop and report rather than improvising.
After any rebuild, restore `data/volumes.json`'s `generated` date with `git checkout data/volumes.json` if that is its only change.
⚠ `scripts/kt-to-site.py` is SHARED: add a CONF entry for this work only; any code change must leave every other work's output byte-identical (guard it, and prove it by rebuilding one other Maximus work and diffing).

## What is different from the *Capita theologica*
1. **Pages 125–396** (272; base `raw/kraken/maximus-ad-thalassium/checked/`), **col = 2×page − 7** for the left column (`data/pg-column-maps/pg090.json`: check it covers these pages), Greek LEFT on even pages, RIGHT on odd.
   The work begins on p0125 BELOW a Latin preface (the Greek title block «ΜΑΞΙΜΟΥ ΤΑΠΕΙΝΟΥ ΜΟΝΑΧΟΥ / ΠΡΟΣ / ΘΑΛΑΣΣΙΟΝ … / ΠΕΡΙ / ΔΙΑΦΟΡΩΝ ΑΠΟΡΩΝ ΤΗΣ ΘΕΙΑΣ ΓΡΑΦΗΣ.»: patched in), and ends on p0396 at scholion οʹ (line 23): nothing of the
   following work may leak in. Check `tq-001.md`'s `range:` header starts at p-0125.
2. **Greek patches: `verify/GREEK-PATCHES.tsv` is COMPLETE and every row was checked to apply in order** (≈360 rows: the 139 kt-apply NOT FOUND, 2 blot dashes, the Q59 heading, the title,
   115 Question/section heading rows, 43 scholion-numeral rows, p0322.30). `¶` in a `to` = a paragraph break (headings only; the one mid-text restoration, p0141.51, is joined with a space).
   kt-to-site's `patched()` applies them; it exits on a row that does not apply — fix by reporting, never by editing a row's text without the plate.
   Leaked Latin heads, running heads («S. MAXIMI CONFESSORIS», «PATROL. GR. XC.»), band letters, lone «]» that the plate does not print: as the *Capita theologica* handled them (the image check settled the «]» rows: `no_bracket` R = drop).
3. **Spliced pages:** `SPLICE.tsv` lists 20 pages whose image is from a second copy (Merton): our plate for those pages. One line on the cruces page names them; pencil marks are not Migne's.
4. **Clipped columns: p0151 (col 296), p0235 (col 464), p0255 (col 504)** — right edge clipped in our scan; the line ends were read on the Google Books copy (verdict comments `GB_…`). Use the `clippedpage`/`clipped`
   mechanism with wording that says the line ends were read on a second copy of the plate. **BLOTTED columns — DERIVE from `IMAGE-CHECK.tsv`**: every page with a `?` verdict whose comment starts «blotted» gets the
   `blotted` cruces note for its Greek column. Never list a column without such a verdict.
5. **Paragraph breaks** = the title block; Maximus's address; the prologue; the scholia prologue (+ its scholia); «Ἐκ τῶν Φωτίου»; for each Question: the heading, the question (italic lemma), the answer, the ΣΧΟΛΙΑ heading, each scholion.
   Matched by sequence to the English (each `QUESTION n` / `SCHOLIA` / `**n.**` in tq-NNN.en.md). List every break placed by hand. Report the count of Questions (65) and of scholia per Question, Greek vs English.
6. **The calls «(1)…(n)» in the Greek key the scholia after each Question** (fixer-confirmed): keep them in the Greek as printed (the *Capita theologica* precedent: text, no anchor), unless the builder now supports `#scholion-N`.
7. **PRINT-ERRORS** = `verify/PRINT-ERRORS.tsv` as it stands (the M rows, p0322.30 withdrawn, + the three misnumbered Question heads Q23 «ΚΒʹ», Q48 «ΜΚʹ», Q56 «ΙϚʹ»): cruces page, not applied; never a [sic] on a `?` or `P`.
   plate-reads.json: every page with a PRINT-ERRORS row, plus every page a coordinator read (RUN.md: p0300, p0305, p0322, p0338, p0377, p0125, p0165, p0253).
8. **Apparatus:** run `python3 translate/maximus-ad-thalassium/notes/place.py` (already written; 27 result files, all read from images actually seen) and use its `notes/APPARATUS.json`. Report its counts.
   Migne's long note (o) p0363–364 with the two iambics is apparatus (cruces page). The Hebrew in the lettered notes was checked at the plate (`hebrewChecked` fields): render RTL correctly (`dir="rtl"` span or the builder's existing Hebrew handling; check the page shows letters in the right order).
9. **[?]**: the fixers left these (list them in the report, do not change): tq-004 ×4, tq-005, tq-011, tq-012 ×3, tq-031, tq-032, tq-036, tq-052 ×3. [sic:] 0.
10. **Registry** (where the *Capita theologica* entry is): key `maximus-confessor-quaestiones-ad-thalassium`, slug `quaestiones-ad-thalassium`, volume 90, title "Quaestiones ad Thalassium", titleEn "Questions to Thalassius" (as tq-001's `title:` without the number),
    citRange "PG 90, 243–786" (check against the first and last columns actually built), 68 chunks, NO `englishState`, status "TRANSLATED 2026-12-06 (kt method, Opus; image-checked; apparatus; LOCAL BUILD, not shipped)",
    `translationStatus` "exists"-shape (a complete English exists: Maximos Constas, *On Difficulties in Sacred Scripture: The Responses to Thalassios*, Fathers of the Church 136 (2018); selections in Blowers & Wilken, *On the Cosmic Mystery of Jesus Christ* (2003)),
    the note ending «Ships the WEAK claim 'New English translation' (never 'First'). Do NOT set 'none'.». **About** (DRAFT prefix) + **RECENT** line (DRAFT comment): write FROM THE ENGLISH (read tq-001, a middle chunk, tq-068):
    sixty-five questions the abbot Thalassius put to Maximus on hard places of Scripture, answered by spiritual (anagogical) reading; the scholia printed with them; the Greek is our own OCR of Migne's plates, every doubtful reading checked against
    the page image, with three clipped columns read on a second copy (one clause). English: name Constas (complete) and Blowers–Wilken (selections); this is a new translation. Reuse the Maximus bio. **Do not name an editor of PG 90.** Check every detail against the English.
11. **Chain** as the *Capita theologica* (CONF `maximus-ad-thalassium`, prefix `tq`) → place → kt-to-site → mark-sentences → `DEDUP_LABELS=1 WIDE_PARA=1` align-sentences → verify-english-pg → plate-gate → build-work-page-pg → index-work-pg → build-site → build-lookup-grc.py →
    preflight (target: all checks but polarity — polarity after the blind read).
12. **Read the built page** (`site/pg/90/quaestiones-ad-thalassium/`): title block, all 65 Question heads in the Greek and the English, scholia heads, a sample of scholia, the clipped/blotted/splice notes and the print errors on the cruces page, Hebrew in the notes,
    no leaked Latin heads / running heads / stray «]». `node scripts/scan-raw-markers.mjs`. Italic runs crossing a column anchor: fix mechanically, say so.
13. **Report** as before; append "## ✅ Build DONE" to `translate/maximus-ad-thalassium/RUN.md`.
