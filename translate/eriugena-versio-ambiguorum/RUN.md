# RUN — Eriugena E6, *Versio Ambiguorum S. Maximi* (idno 9183). Opened 2026-12-08 (Opus coordinator)

Wilson 2026-12-08: "Let's go back and do e6 with a fable pilot. It all needs to be done." Model: **Fable pilot, then Opus.**
Scope (ruled 2026-12-07, CONTEXT.md §5): **web** = 9183 as PL 122 prints it (preface + capitula I–VIII, to PG col 1117), `pl/122/…`,
page says it is Floss's fragment; **print** = the whole version from PG 91's Latin column (Amb 6–71, ~70K words) — a later, separate go.
"It all needs to be done": the queue's other E-works (E1–E5, E7–E9) follow, each with its own go.

Steps: 1 Setup (Sonnet) → 2 Convention pilot (Fable; Wilson rules) → 3 Translation (Opus; every page at the plate) → 4 blind read (Opus) → 5 build/ship (OKs).
Burn stated: ≈0.3M pilot + ≈1.2–1.4M fragment.

## 1. Setup — LAUNCHED

## Print-version Latin base — Tesseract (lat), 2026-12-08 (Wilson: "Tesseract works")
- PG 91 Latin column, pp. 585–771 (Amb 6–71 + preface), 187 pages → `raw/eriugena-versio-ambiguorum/tesseract/p-NNNN.txt` (gitignored; LOG.tsv). ≈75,400 words.
  Crops from Kraken's layout `raw/kraken/maximus-ambigua/regions.json` (`MainText_ColLatin`, top to bottom); `--psm 4`.
- Measured on 4 pages vs PL 122 TEI: 75% word match, much of the gap being real PG/PL spelling differences; est. ≈90% word accuracy. Kraken's
  Greek-model pass over the same column: 44% (unusable). Typical Tesseract errors: æ→z («animz», «quz»), f/t, d/t.
- ⚠ p-0742: layout labelled BOTH columns Greek; left (Latin on even pages) OCRed separately — output is badly garbled (238 words): read that page
  from a second copy (BIM `raw/pg-alt/091--bim-1860.pdf`, HARV) at translation. No other page short (<60% of the 393-word median).
- This is a BASE, not a text: the print-version stints correct it at the plate page by page (exhaustiveness rule); PL 122 TEI collates cols 1062–1117.

## 1. Setup DONE (2026-12-08, Sonnet) — full report: `SETUP.md`; crosswalk: `CROSSWALK.tsv`
- **Chunked** (`chunk-work.mjs 9183`, default 1200/1600): 10 chunks, 10,284 words, 111 column marks, cols 1193–1222B with no gap; one non-monotone anchor (`[1196C]`→`[1195D]`, a real gutter-letter quirk). Extent = exactly 9183's: E8 (9184) ends in the upper part of leaf n635 (1193/94), E6 starts below the Gale/Mabillon title block; E6 ends in the upper part of n649 (1221/22), E4 begins below. ⚠ Band labels **1193C and 1194C are claimed by both 9183 and 9184** (builder decision owed); the **Gale/Mabillon title line is missing from the TEI** (banner owed, E13).
- **Plate:** archive map for this range is **leaf = (odd col + 77)/2** (NOT +73): n635–n649, corners read; Google Princeton `pg=PA<odd col>` held (PA1193, PA1221). Foot of all 15 leaves viewed: **NO Variae lectiones** (Floss's text here is Gale's print of Mabillon's copy: no codex); **45 NOTAE** on 13 leaves (n644, n645 checked zeros), Greek-heavy collations of Eriugena against the Greek. None transcribed or placed: the stints do that (expect 45 `fn` rows, 0 `vl`). Coverage entry `partial` in `data/plate-notes/coverage.json`. One TEI-vs-plate flag: preface *archiepiscopi* (TEI) vs *archiepiscopo* (plate, both copies).
- **Crosswalk:** Caps. I–V = Amb 6, 7, 8, 9, 10 (opening); **Caps. VI–VIII = Amb 10 sub-headings 1–3**; the fragment ends at **pdf p. 612, Latin col 1115 / Greek 1116** (CONTEXT's "1117" is the Greek column where the omitted part begins, p. 613).
- **PG 91 Latin:** pdf pp. 585–612, Latin right on odd / left on even, Latin column numbers interleave with Greek ones (Latin 1062 faces Greek 1061); 54 lettered notes (Gale's) listed by page in SETUP §4; PG p. 585's star note says PG collated PL 122 (so the preface is a conflation, not an independent printing).
- **Pilot slice proposed (≈ 710 Latin words):** S1 preface apology + Greek terms (0000), S2 literalism *gravatus pueris* / *cogitando decenter* (0001, Cap. I), S3 *permotata* + the added clause *qui sacram … introduxerunt* (0001/0002, Cap. II), S4 Caps. VI–VII plain argument (0008); optional Cap. IV. Details and reasons in SETUP §5.
- Not touched: `data/volumes.json` (verified byte-identical), `data/plate-reads.json`, `src/english/*`. No commit, no deploy.

## 2. Pilot DONE (2026-12-08, Fable) — full document: `PILOT.md`; drafts: `CARD.md`, `GLOSSARY.md` (both marked DRAFT until Wilson rules)
**Recommendation: render Eriugena's Latin AS LATIN (Convention A).** S1–S4 translated under A; S2 + S3 also under B (window on his Greek) side by side. B converges on our Maximus English, and it has to pick "the Greek": at 1199D *habitum* and *permotata* answer ἕξιν / περικινηθέντα, which PG 91's own Variae lectiones (pdf p. 589, keys 73–74) give as ed. Gal.'s readings against Migne's text. Cost of A: a new English-only marker `[gr:]` (est. 120–200 in the fragment, 700–1,200 in the whole version).
Proposed rulings (Wilson adopts or changes):
- E14 Latin as Latin: the English says what his Latin says, never what the Greek says (*pueris* = "children").
- E15 Smoothing stops at what English requires; a word the Latin lacks goes in [brackets].
- E16 The Greek may choose between two senses the Latin bears, never supply one it cannot (*virtus* → power).
- E17 Latin that will not construe: rendered as it stands, `[gr:]`, no `[sic:]`.
- E18 His additions, omissions and other Greek are his text: rendered in line, noted.
- E19 `[gr: …]` new marker, mirror of Pattern 16; fires on a different assertion or a non-construing Latin only.
- E20 Notes say "Migne's Greek" and "answers", never "he misread"; PG 91's Variae lectiones read first.
- E21 Floss's NOTAE carried whole (E10), his Greek as he prints it, his corrections never in the text.
- E22 Vocabulary from the Latin word; the Maximus English shared where it is also natural for the Latin.
- E23 λόγος: render the word he chose (*Verbum / sermo / ratio*); never "principle".
- E24 A Greek word he left untranslated stays (*archetypia*).
- E25 Lemma = his Latin of Gregory, as printed; CAPITULUM n = CHAPTER n; no Ambiguum number in the text.
- E26 E11 extended: PG 91's Latin is a second printing; follow the construing form.
- E27 Our Maximus English is cited and linked, never borrowed or re-hosted.
- E28 Address by Pattern 17 and the printed capitals.
13 questions for Wilson in PILOT §6. Corrections to SETUP: *id est curis* is Maximus's own gloss (ἤτοι ταῖς φροντίσι), not Eriugena's patch; S4 carries four Floss notes (n647 c; n648 a, b, c).
Plate: archive leaves n635–n638, n647, n648 and PG 91 pp. 589, 610 read; Google second witness NOT opened, so the one-letter calls (*archiepiscopo*, *eum* for TEI *cum*, *καταφατικὴ*, *ipse*) are candidates. Not touched: translation-style.md, src/english, builders, data/. No commit.

## 2a. RULED — Wilson 2026-12-08: "All as recommended"
Convention A (Latin as Latin); E14–E28 into `translation-style.md` § Eriugena; all 13 questions as the pilot answered; CARD + GLOSSARY adopted.
Next: 3a `[gr:]` builder work (Sonnet: verify-english, build-work-page, scan-raw-markers, index/cruces) ∥ 3b translation (Opus stints, every leaf at the plate, `[gr:]` from day one).

## 3a. [gr:] builders DONE (2026-12-08, Sonnet)
`[gr: Migne's Greek ‹Greek words›, "gloss"]` (E19) is now an English-only marker the pipeline knows. Modelled on `[lat:]` (PG-only, Pattern 16) and `[nt:]`. No commit; `src/english/9183`, `src/latin/9183` untouched.
**Files changed:**
- `scripts/verify-english.mjs`: new check 9d. Errors: `[gr:]` in the Latin chunk; empty; no Greek script (U+0370–03FF / U+1F00–1FFF); missing space after the colon; nested `[`; unclosed. No Latin twin required; it is not in the positional `[n|nt|cn|fn|vl]` note sequence (so it may follow an `[nt:]` freely, E21); stripped from the word-ratio and question-mark counts; added to the em-dash apparatus list.
- `scripts/build-work-page.mjs`: renders `[gr:]` as `<span class="notecite prose grnote">` (the `.notecite` family keeps click-a-word lookup off it), small-caps label "Greek", ‹…› replaced by `<span class="gk" lang="grc">` set in `--didot` (GFS Didot, the PG face). CSS rules `.notecite.grnote`, `.gr-label`, `.gk` added to the builder's CSS block, so `site/styles.css` (generated) gained them: the one rebuilt file kept, intentionally.
- `scripts/scan-raw-markers.mjs`: `gr` added to MARKERS.
- `scripts/lib/segment.mjs`, `scripts/lib/sentence-markers.mjs` (`isEditorialOnly`), `scripts/align-sentences.mjs` (`plain`), `scripts/emdash-sites.mjs`, `scripts/lemma-inventory.mjs`: `gr` added to the marker alternations beside `lat`/`nt`.
- `site/api/_lib/extract.js` (the `/q/` share-card extractor): `grnote` added to DROP, so a quote card never carries the Greek note.
- Checked, no change needed: `index-work.mjs` (reads Latin; English only for `[n|nt]` pairing), `mark-sentences.mjs` (uses segment.mjs), word-lookup.js (skips `.notecite`), the `.txt`/`.json` exports (raw `joined()` text, markers stay inline as for `[nt:]`/`[ed:]`; README already says so). `build-work-page-pg.mjs` not taught `[gr:]` (PL-only marker).
**Rendered snippet** (scratch work 99175 = copy of 9175, title changed; `[gr:]` placed after the `[nt:]`):
```
<span class="notecite prose">… <i>ut praedictum est</i>, "as was said before".</span> <span class="notecite prose grnote" title="Migne's Greek column, where it parts company with his Latin"><span class="gr-label">Greek</span> Migne's Greek <span class="gk" lang="grc">ἕξιν</span>, "habit"</span> concerning saint Augustine.
```
**Proofs:**
- Scratch pair `verify-english.mjs 99175` OK with two `[gr:]` (one after an `[nt:]`, one containing Greek `;`); six malformed variants each fail with a specific message; built page has 0 raw `[gr:`; `scan-raw-markers` clean (228 pages, 15 forms); `segment()` does not split inside `[gr: … ;…]` (the marker is masked), and the Greek `;` still breaks a bare Greek sentence; share extractor drops the note text. Scratch src dirs, built page, index json removed (a copy of the page is in the session scratchpad only).
- Rebuilt 9175 (PL 122, has `[nt:]`) and 9001 (PL 114, has `[nt:]`): pages and `.json` byte-identical to HEAD except the known `shelves.js` script-tag drift; restored with `git checkout`. No PL work has `[lat:]` (PG-only marker, PG builder untouched), so no PL `[lat:]` rebuild was possible.
- `data/volumes.json` unmodified. `node scripts/preflight.mjs` 13/13 (after touching the nine index pages' mtimes; the rebuild had made them look stale).

## 3c. Merge DONE (2026-12-08, Sonnet)
- **Merged:** 45 `fn` rows → `data/plate-notes/9183.tsv`; 17 plate reads → `data/plate-reads.json` `works.9183`; coverage 9183 → `full` (45/45 placed); TEI patches B (1208C `quid esse`) and C (1213C `relinquens`, 1216C `sincere`) → `data/tei-patches/9183.json`. **HELD, not applied:** A's 1194C *archiepiscopo*, 1198B *eum*, 1201A *quidem:* (await a Google-witness read Wilson has not authorized). Gale/Mabillon banner untouched.
- **Re-chunk** (`chunk-work.mjs 9183`): 111 column marks, 10285 words conserved, 45/45 injected; English `[nt:]` = Latin `[fn:]` per chunk; English frontmatter re-copied from the Latin twins (0004 words, 0008 heads). Injector already searches the body only (fix of 2026-09-19); Floss n637 d lands once, in the body head.
- **Harmonized:** Cap. II head (3 heads), *notio* "conception" (2), *dilectio* "dilection" (1), *conversatio* "way of life" (1), *habitudo* "relation" (1, + `[gr:]`). Logged in `src/english/9183/cruces.md` §0.3; GLOSSARY §8 added.
- **Merged cruces** → `src/english/9183/cruces.md` (§0 plate reads, OPEN list, harmonization log; stint sections verbatim); the three part files deleted.
- **Gates:** `verify-english 9183` OK; `plate-gate 9183` OK (1 `[var:]`, 1215B); `mark-sentences 9183` (27 paragraphs, 237 sentences); `align-sentences 9183 --write` (26/27 sentence-level). Site not built; `englishState` not marked; `volumes.json` untouched. No commits.

## 5. Build DONE (2026-12-08, Sonnet) — LOCAL BUILD, no commit, no deploy, `englishState` NOT set, `workStatus` left `null` (badge: "New English translation")
- **Page:** `site/pl/122/versio-ambiguorum-s-maximi/index.html` (`/pl/122/versio-ambiguorum-s-maximi/`); cruces `/cruces/pl/122/versio-ambiguorum-s-maximi/`.
- **Files changed:** `data/work-about.json` (9183 entry, «DRAFT (Wilson to read).»); `scripts/build-landing.mjs` (9183 prepended to `RECENT`, which the landing build requires); `scripts/build-work-page.mjs` (see below); regenerated `site/` indexes, `site/lex/`, `site/resolver-data.json`. `data/volumes.json` restored; `coverage.json` unchanged.
- **Builder fix:** the stints wrote `[gr:]` Greek bare (no ‹ ›), so 3a's `.gk` Greek face never fired. `build-work-page.mjs` now also wraps each run of Greek-script words in `<span class="gk" lang="grc">` when the marker has no ‹ ›. 134 Greek runs on the page.
- **Checks on the built page:** 111 column anchors (`id="cNNNN[a-d]"`); 107 `[gr:]` rendered (label "Greek"), 45 Floss `[nt:]` (`notecite floss`), 0 raw `[gr:`/`[nt:`/`[fn:`; `scan-raw-markers` clean (228 pages); CAPITULUM I `##` head carries Floss's note (d), rendered; byline Eriugena; badge "New English translation"; about text shown with DRAFT prefix and the /pg/91/ambigua/ link; cruces page linked and built.
- **Preflight:** 12 of 13 pass; only polarity fails (9183 NOT POLARITY-CHECKED, awaiting the blind read). Also noted: "no DRAFT text" passes but warns that the 9183 page WILL deploy as a draft page.

### E8 must handle: columns 1193 / 1194 in the resolver
- `/pl/122/1193c` goes through the `vercel.json` rewrite `/pl/:vol/:col` to `site/resolve/index.html`, which reads `site/resolver-data.json` (written by `build-landing.mjs` from the BUILT pages). Each work record = `{series, vol, colFirst, colLast, anchors}`; `anchors` are the `id="c…"` values scraped from the built page.
- **Matching is by numeric range only**: `cite.c >= colFirst && cite.c <= colLast` (letters ignored). 9183 is now `colFirst 1193 / colLast 1222`, anchors `1193, 1193c, 1194c, 1195a …`. So today **every** cite of 1193 or 1194 (any letter) resolves to 9183, including 1193A/B and 1194A/B, which are really the END of 9184 (Dionysius, 1025–1194C); they land on 9183's `#c1193` / `#c1193c`.
- **When 9184 ships** its record will be `colLast 1194`: columns 1193 and 1194 will match BOTH works, and the resolver (`matches.length > 1`) shows its "TWO WORKS SHARE THIS COLUMN" chooser, with the anchor for each from `anchorFor` (exact `1193c` / `1194c` if 9184's page carries those ids, else nearest preceding). No code change is needed for that; the chooser is the designed behaviour. Likewise 9183's end (1221/1222) will collide with E4 when that ships.
- **What E8 must do:** (1) give 9184's page ids `c1193`, `c1193a`/`b` if it carries them, `c1193c`, `c1194a`, `c1194b`, `c1194c` as printed (ids are per page, so no site collision); (2) set its range so `colLast` is 1194 (the band label `1194C` is where 9184 ends and 9183 starts, 1193C is the mirror seam: 9183 begins mid-1193 below the Gale/Mabillon title block); (3) expect the chooser for 1193/1194 and check it lists both; (4) consider whether 9183's anchors `1193`+`1193c`+`1194c` should be trimmed to `1193c`+`1194c` so that a cite of 1193A/B prefers the 9184 choice (the resolver cannot do this by letter today: it ranges by number only).

## 6. SHIPPED 2026-12-08 — 9183 (work 4159) ours, deployed dpl_3Uhcq3na3rKT5qzxykgvUBeAxVtG, pushed 49ca049d (Wilson: "I like the about mark as ours deploy and push")
Live https://migne.app/pl/122/versio-ambiguorum-s-maximi/ (200; 107 Greek notes; cruces 200; on landing; no DRAFT).
⬜ Open (cruces §0.2): 1204B *intelligibilis* vs PG *inintelligibilis* (Wilson); Gale/Mabillon banner; καταφατικὴ + Floss *?obis* unsettled; 1210A ἄφετον;
   Maximus file `src/greek/maximus-confessor-ambigua/0006` μόνην/μονήν (1069A). ⬜ E8 must handle the 1193/1194 resolver overlap (note above).
⬜ NEXT in E6: the full PRINT version (Amb 6–71 from PG 91's Latin; Tesseract base in raw/; ≈8–10M) — its own go.
⚑ Found while shipping: works.json records 4152 (9176) and 4154 (9178) say englishState "untranslated" though both are LIVE — a data flaw for Wilson, not fixed.
