# RUN — Eriugena queue E5: *Homilia in prologum S. Evangelii secundum Joannem* (*Vox spiritualis*) (text 9182), PL 122.283B–296D, 5,343 words.
Opened 2026-12-08 (Opus coordinator). Wilson: "Opus go". Burn ≈0.6–0.8M. Not yet chunked (first step). English exists (Bamford 1990; O'Meara 1988) → badge "New"; never consulted.
- Pairs with the live John commentary 9176: its vocabulary binds (cruces standing decisions: theoria italic, inhumanation/incarnation/humanation kept apart, forerunner, Elias, etc.).
- Seam: 9181 ends / 9182 starts on the same leaf near 283 (E3 stint G and 21405's stint handled 265–284); 9182/9176 seam at 296–297.
- Protocol: PL122-RUN-BRIEF-2026-09-16.md (single stint) → merge → blind read + fix → build → OKs.

## Merge DONE (2026-12-08, Sonnet)
- **TEI patches** → `data/tei-patches/9182.json`, **12 applied** (the 9 filed + 0296B + two at 0292A): banner (two `book-title` heads under `<div1>`, `<pb 0283B>` moved above them; source line **pag. 334 sq.**, per both copies, not 351), 0283B *Ierarchiae*, 0285D *quae*, 0286A *Animadverte*, 0287B *dicentem :*, 0287C *procreatum/concreatum*, 0289D *cognitionis*, 0290A *suaeque*, 0291C *aethereus* (description fixed: both copies break *aethe-|reus*), **0296B *accipimus***, **0292A the two commas after *ab eo*** (two find strings, TEI lines 575–576). **1 DECLINED** by coordinator ruling: 0292D comma after *vera* (Princeton only; the archive is clipped there; a point needs two witnesses). Recorded in cruces.md.
- **Plate notes:** `data/briefs/9182-PLATE-NOTES-0000.tsv` → `data/plate-notes/9182.tsv` (5 rows). `chunk-work 9182` run once: **5 injected, 0 skipped**; 4 chunks 1276/1390/1436/1374 words, 5,480 conserved. Coverage 9182 = `full` (5/5).
- **Plate reads:** `works.9182` inserted as text into `data/plate-reads.json` (7 reads, both witnesses per leaf, banner page number 334); nothing else changed.
- **English:** frontmatter re-copied from the Latin twins; banner paragraphs added to 0000 ("THE HOMILY OF JOHN SCOTTUS ON THE PROLOGUE OF THE HOLY GOSPEL ACCORDING TO JOHN. (Ch. 1:1–14.)" and the source line translated, French titles kept, p. 334 ff.); the "(cont.)" heads and the in-head `[0283B]` removed to match the new Latin (the `[0283B]` is its own paragraph, as in Latin); 0296B "we all have received" → "we all receive" (present *accipimus*). `cruces-0000.md` → `cruces.md`, updated for the rulings (banner 334, *accipimus* patched, 0292D declined, Hebrew word-level only, n179 VL 2 *veta?um* illegible and stays).
- **Gates:** `verify-english 9182` OK (0 errors); `plate-gate 9182` OK (7 reads, 4 markers); `mark-sentences 9182` 23 paragraphs / 270 sentences; `align-sentences 9182 --write` **22/23 sentence-level (95.7%)**, 1 paragraph at paragraph level, ratio 1.13. `data/volumes.json` backed up and byte-identical after. No commits, no build.

## Coordinator: F49 (0284B anchor one clause late in the English)
Left as is: the Latin anchor falls mid-sentence inside a clause the English reorders; the English anchor sits at the nearest clause boundary in the same sentence. Normal for reordered sentences; no change.

## Build DONE (2026-12-08, builder agent)
- **Page:** `/pl/122/homilia-in-prologum-evangelii-secundum-joannem/`; cruces `/cruces/pl/122/homilia-in-prologum-evangelii-secundum-joannem/`. Local build only; no commit, no deploy. workStatus and englishState null on work 4158 (badge "New English translation", class `first fresh`).
- **About text** `data/work-about.json` "9182", DRAFT-prefixed (Ravaisson 1841 / Taillandier 1843 source line, Floss's notes, two copies, the 0294A conjecture, links to the John commentary, E3 and E4). Nothing on Bamford/O'Meara or priority.
- **Pipeline:** build-lookup (collatinus-arm), `build-site.mjs 9182`, RECENT prepended in `build-landing.mjs`. No shared builder touched. polarity recorded (4 chunks, 2 sites); `preflight` 13/13. volumes.json byte-identical after.
- **Checks:** anchors c283c..c296d (all 54 columns except 283B, see below); 283D then 284B (no 284A on the page); banner present; 5 Floss notes (1 notae + 4 var. lect.); 4 var, 1 cj; byline John Scottus Eriugena; cruces linked; DRAFT about; scan-raw-markers 0.
- **Open 1:** the `[0283B]` marker is its own paragraph inside the banner block, so it renders as `<a class="anchor" href="#c283b">` with NO id; the page has no `#c283b`, and the resolver anchor list starts at 283c. Result: `/pl/122/283` gives 9182 a link with no hash (page top).
- **Open 2:** the English banner's source line ("Ex cod. ms. bibliothecae Alenconiensis primus edidit ...") is still LATIN in English 0000 (RUN's Merge note says it was translated; 9176 live keeps its Latin source line the same way). Left as is; Wilson to rule.
- **Resolver seams (simulated from resolver-data.json with the resolver's own rule):** `/pl/122/283` -> chooser: 21405 (Ps.-Eriugena Mystica Theologia, 267-284) #283a, 9182 no anchor (page top). `/284` and `/284a` -> chooser: 21405 #284a; 9182 #c283d (nearest preceding; it has no 284a). `/296` -> 9182 only, #296a. `/297` -> 9176 only, #297a (no chooser: 9182 ends 296).

## Coordinator: 283B anchor (2026-12-08)
The builder emits anchor ids only in body text, so [0283B] (in the preamble after the banner) had no target. TEI patch now places <pb 0283B> at the start of the first <p> (data/tei-patches/9182.json, second 0283B patch); English moved to match. ⚠ A full re-chunk of 9182 re-introduces "(cont.)" heads in 0001–0003 (the chunker adds them); only 0000 was taken from this re-chunk. If 9182 is ever re-chunked, restore 0001–0003 heads:[] or add matching English heads.

## SHIPPED 2026-12-08 — 9182 ours, deployed dpl_G5DW62PFzZnyVRvWyWKrMNN61nPs (Wilson: "Approve all four")
Open: 0294A [cj:] visibilibus wants Jeauneau / the Alençon codex.
