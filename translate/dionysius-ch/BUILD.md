# BUILD record — Pseudo-Dionysius, *De caelesti hierarchia* (local build, 2026-12-08)

Page `/pg/3/de-caelesti-hierarchia/` (site/pg/3/de-caelesti-hierarchia/index.html); cruces `/cruces/pg/3/de-caelesti-hierarchia/`. Local only: nothing committed, pushed or deployed. Model: `translate/dionysius-mt/BUILD.md`.

## Chain, in order
1. `scripts/ch-tables.py` (new; adapted from mt-tables.py): GREEK-DROPS 27 rows (Step-0 rows with a numeric line, minus p0060.2, plus p0163.59-60 foot junk); GREEK-BREAKS 84 (15 chapter heads/titles/bodies, the greeting, and every English paragraph start of ch-015 (16) and ch-016 (23), each read against its Greek line); GREEK-PATCHES +53 `CH-TABLES` rows (title block, 15 italic chapter titles, 17 word-division bars `|` removed, p0069.28 call glyph ʃ, p0083.25 «:,»→«,», p0103.37 call mark, p0129.04 stray); GREEK-BANDS p-0060 row moved line 1→2; APPARATUS.json: variant 19 moved from `unplaced` to greek['ch-001'] (idempotent; run AFTER place.py).
2. Title block: line p0060.1 now carries the four restored title lines joined (ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ ΠΕΡΙ ΤΗΣ ΟΥΡΑΝΙΑΣ ΙΕΡΑΡΧΙΑΣ), line 2 (the Latin CAPUT I., no longer dropped) is patched to the head ΚΕΦΑΛΑΙΟΝ Αʹ. (band A with it), lines 3–4 the greeting. Variant 19 stands on ΟΥΡΑΝΙΑΣ in the title. Ch. 15's head+title = p0163.41–58 (RESTORED-LINES), one italic paragraph.
3. `ch-001.en.md` (build edit): «CHAPTER 1» moved before the greeting «To the fellow presbyter Timothy…», so the English runs in plate order (title / head / greeting / chapter title / body) and paragraph for paragraph with the Greek. Original kept in scratchpad `pdch-build/ch-001.en.md.orig`.
4. `notes/result-1.jsonl`: variant 30 (p0164, «τῇ περὶ τά») anchorWord `τά`→`τὰ` (the plate prints the grave; the acute found a later substring and the note fell off). place.py → 252 recorded, 252 placed, 0 unplaced.
5. `kt-to-site.py dionysius-ch` → mark-sentences (85 ¶, 256 s) → `DEDUP_LABELS=1 WIDE_PARA=1` align-sentences: **85/85 paragraphs sentence-level = 100.0 %**, 13 ragged groups, 2 wide beads, ratio 1.13 → verify-english-pg OK → plate-gate OK (0 markers, 48 reads) → build-work-page-pg (48 column blocks) → index-work-pg (178 cruces) → build-site → build-lookup-grc → scan-raw-markers clean (235 pages) → preflight 13/13 exit 0.
6. Data: registry entry in pg-works.json (no englishState; citRange "PG 3, 120–340"; translationStatus "exists"; the landing computes 119–340 from the leaf pair), `data/plate-reads.json` (48 pages), `data/work-about.json` `pg:dionysius-de-caelesti-hierarchia` (DRAFT), RECENT line in build-landing (DRAFT), `data/polarity/dionysius-de-caelesti-hierarchia.json` (129 sites read, 0 polarity errors; 1 supplied «not» on ἀγνοοῦμεν fixed, recorded).

## Shared-script changes
`kt-to-site.py`: `CONF['dionysius-ch']` only (no logic change; MT's two guards are reused). Nothing else shared was touched, so MT and Mystagogia outputs are unaffected.

## Checks of the built page
Column anchors (48): 120 121 124 136 137 140 141 144 145 164 165 168 177 180 181 196 200 201 205 208 209 212 237 240 241 257 260 261 272 273 284 285 292 293 300 301 304 305 308 321 325 328 329 332 333 336 337 340; 144 band spans; 252 variants as `notecite` spans; 178 English notes on the cruces page (per chunk 11/23/9/17/2/5/20/15/10/5/3/4/13/3/18/20); 15 Greek italic chapter titles; badge «New English translation»; DRAFT About. Resolver: client-side; exact anchors resolve to `#cN`, other columns in 119–340 to the nearest preceding Greek anchor, cols 341–370 (Cordier's notes / Pachymeres) resolve to nothing.

## Open / not done
- Greek paragraphs are by chapter part (head, title, body), the English by Cordier's §; only ch. 15–16 are broken at every English paragraph. Other chapters pair 1 Greek body : 4–9 English at sentence level.
- Plate prints «ἀναπεπλασμένον» etc. as shown in IMAGE-CHECK-FINDINGS; PRINT-ERRORS (4) shown as printed.
- Eriugena's Latin *Versio operum S. Dionysii* has no live page: not linked.
- Owed to Wilson: About read, `englishState: "ours"`, deploy. Parker dates (1894, 1899) are as briefed, not re-verified.
