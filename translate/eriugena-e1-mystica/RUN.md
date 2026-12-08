# RUN — Eriugena queue E1: *Expositiones in Mysticam theologiam S. Dionysii* (text 21405, work 21520), PL 122.267D–284A, 4,840 words.
Opened 2026-12-08 (Opus coordinator). Wilson: "Keep going opus go with E1". Burn ≈0.5–0.7M (≈110–140K per 1,000 words).
- **Spurious**: byline **Ps.-Eriugena** (gap map; attribution is part of the text). No English known → badge per rule 8 (check workStatus, never hunt).
- Already chunked (5 chunks, `src/latin/21405/`, 2026-09-16 queue setup). Form: prologue + *Textus cum glossis* (Dionysius's text in a Latin version, each lemma followed by GLOSSA).
- Protocol: `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` (one stint, all five chunks; every leaf at the plate on both witnesses; Floss VL + NOTAE recovered; seam with 9181 at 267–268).
- Steps: 1 stint (Opus) → coordinator merge/inject → 2 blind read (Opus) → fixes → build → Wilson's OKs.

## Pipeline fixes (2026-12-08, merge agent, Sonnet)
- **A. Starred VL keys (`14*`, `5*`, …).** `scripts/inject-plate-notes.mjs` accepts a `vl` / `vl-prose` key `N*` (it takes part in no sequence; the anchor form `(14*)` already parsed); `scripts/verify-english.mjs` (form check + `inSequence`), `scripts/index-work.mjs` (`inSeq`), `scripts/build-work-page.mjs` (the `[vl:]` renderer) accept `N*` too. Marker form: `[vl: 14* | Sic cod.]`, Latin-only like any bare reading. *Proof:* scratch tree, the pre-fix injector vs the new one on 9176, 9178, 9181 (and 9183, 8949): output byte-identical, manifests included.
- **A2. Italic-insensitive fallback in the injector.** Rows read against the italic-less chunks (21405's whole TSV) failed after the chunker began carrying `<i>`. `inject-plate-notes.mjs` now tries the exact search first (unchanged); only when no unique site is found does it retry with `*` ignored on both sides, placing the marker after any closing `*`. Side effect, measured: 11613 note 58 (`*Efficit, et pluviae … umbram*`, skipped before) now places (65/71 instead of 64/71). Nothing else changed on 9176/9178/9181/9183/8949. Do not re-run the injector on stamped chunks.
- **B. `<i>` in TEI.** `scripts/lib/chunk-core.mjs` now carries `<i>…</i>` as `*…*` exactly as `<hi>` (and `<emph>` wrapping an `<i>` is a no-op wrapper). *Proof:* scratch trees, old vs new core, `chunk-work --out`: 9176, 9183, 9001, 9175, 90001 chunks byte-identical; 21405 and 21413 (which carry `<i>`) differ, as intended.
- **NOTE FOR WILSON: shipped works whose TEI contains `<i>`.** These WOULD CHANGE if ever re-chunked (italics appear in the Latin; word-count/`noteCount` stay but chunk files and stamps differ). **Do NOT re-chunk them**; their English is untouched:
  - **21413** Alcuinus, *In Cantica canticorum* (work 21528): 441 `<i>` .
  - **21425** Berno Augiensis, *Liber qualiter adventus Domini celebretur* (work 21539): 35 `<i>`.
  Method: every `englishState: "ours"` text in `data/works.json` (187 works) and `data/pl-pieces.json` (1 piece, 90001, built via `buildPieceXml`): only these two. PG-series sources not examined (the chunker fix is PL-side `<i>`; PG TEI is not under `sources/pl/tei`).

## Merge DONE (2026-12-08, Sonnet)
- **Plate notes:** `data/plate-notes/21405.tsv` = **147 rows** (142 stint rows + the 5 starred: 14*, 5*, 22*, 13*, 17*); 140 `vl`, 6 `vl-prose`, 1 `fn`; **147/147 injected** (one on a 2-word window: 0271C note 8). Coverage 21405 → `full` (147/147).
- **Plate reads:** 9 reads + floss_notae → `data/plate-reads.json` `works.21405` (inserted as text; nothing else in the file touched; `unplaced_starred_keys` dropped, now placed).
- **TEI patches** → `data/tei-patches/21405.json`: 0275B *subtrahitur*, 0278A *juxta*, 0282C *quia*, and the **0267D book-title banner** (the chunker HAS the `<head type="book-title">` path: 9176/9181 precedent, so it is in). Banner = two Latin lines in the Latin 0000; the English 0000 carries the title translated ("EXPOSITIONS OR GLOSSES OF JOHN SCOTTUS ON THE MYSTICAL THEOLOGY OF SAINT DIONYSIUS.") and the codex line verbatim. ⚑ The shelfmark digits **136** are unsettled at digit level on both witnesses. 0282D *es* not filed.
- **Re-chunk** done; English frontmatter re-copied from the Latin twins (0000 also gained the banner body lines). `[nt:]` per chunk 0/2/0/4/1 = Latin `[vl:N+]` + `[fn:]` (0275A, 0275B | 0279C×2, 0280D, NOTA a 0281B | 0282C).
- ⚑ **Italics now in the Latin:** heads carry them (`## *INCIPIT LIBER S[UPER] MYSTICA THEOLOGIA*. *TEXTUS CUM GLOSSIS.*`, same in `heads:` frontmatter); the English heads stay roman by the standing decision. The unit incipit is now the banner line. English body otherwise unaffected.
- **Gates:** `verify-english 21405` OK (before and after stamping); `plate-gate 21405` OK; `mark-sentences 21405` 47 paragraphs / 151 sentences; `align-sentences 21405 --write` **47/47 sentence-level (100.0%)**, ratio 1.10. `data/volumes.json` untouched; `coverage.json` diff = only the new 21405 entry. No commits, no build.

## Build DONE (2026-12-08, builder agent)
- **Page:** `site/pl/122/expositiones-in-mysticam-theologiam-s-dionysii/` (`/pl/122/expositiones-in-mysticam-theologiam-s-dionysii/`); cruces `/cruces/pl/122/expositiones-in-mysticam-theologiam-s-dionysii/`. Local build only; no commit, no deploy, englishState not set.
- `src/english/21405/cruces-0000.md` → `cruces.md` (content unchanged).
- **Byline Ps.-Eriugena:** mechanism = `data/author-overrides.json` (keyed by workIdno, read by `chunk-work.mjs`) `"21520": "Pseudo-Joannes Scotus Erigena"` + a new `data/author-bios.json` entry (displayName "Ps.-Eriugena", attributionFlag). Chunks NOT re-chunked (injector must not re-run): the `authors:` frontmatter in `src/latin/21405/*` + `manifest.json` + `src/english/21405/*` was edited in place to the same string, exactly what a re-chunk would write.
- **About text** in `data/work-about.json` (21405), DRAFT-prefixed. `scripts/build-landing.mjs` RECENT: 21405 prepended.
- **Builder fix:** `build-work-page.mjs` `[vl:]` title attribute leaked a literal `*` for starred keys (`13*`) into the global italic pass and cross-paired italics; the key is now written with U+2217 in the title.
- `build-lookup.py` (collatinus-arm) run; `build-site.mjs 21405` OK; scan-raw-markers clean; polarity recorded; preflight 13/13.

## SHIPPED 2026-12-08 — 21405 (work 21520) ours, deployed dpl_AtUUS8ueUt9F4E7Jwc1AtTZGXXYn (Wilson: "Approve all")
Live https://migne.app/pl/122/expositiones-in-mysticam-theologiam-s-dionysii/. Open: 0276A–B *in figura linea* ("a linen figure") crux stays open; 5 scribal-slip cruces; shelfmark "136".
