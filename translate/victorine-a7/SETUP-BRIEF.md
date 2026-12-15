# SETUP brief — A7 Adam of St Victor (11514 *Sequentiae* + 11328 *Epitaphium*), 2026-12-15

You are the setup agent. **No translation, no commit, no deploy, no API call, no sub-agents, no edits to shared builders
or scripts** (you may READ any script and write a spec). Read first: `CLAUDE.md` (hard rules 1, 6, 8a; conjecture notes;
spot check; "a volume has more than one scan"), `translation-runbook.md` steps 1–1a′, `translation-style.md` sections
"Latin verse" (LV1–LV11) and "Latin rhymed sequences" (LS1–LS12), then everything in `translate/victorine-a7/`
(RUN.md rulings C1–C3, PILOT.md § 3, ANCHOR.en.md, GLOSSARY.md). Shape precedent: `translate/victorine-a/SETUP.md` and
its companions; verse precedent: `data/pl-verse.json`, `data/briefs/PL-VERSE-MODE-BRIEF.md`, the 9185 run
(`translate/eriugena-e4-versus/RUN.md`, `data/plate-notes/9185.tsv`).

## Witnesses
- PL 196 copy a: `raw/scans/pl196/patrologiaecurs104unkngoog.pdf`, PDF p = (odd col + 41)/2 (verified at 1423, 1425,
  1427, 1435, 1437, 1459, 1461, 1463). No text layer (pdftotext is empty). It clips the right column of rectos.
- Google `PcYUAAAAQAAJ` is a limited preview: useless.
- **Task 1: find a second complete copy of PL 196 covering cols 1423–1534.** Try archive.org advanced search (title
  "Patrologiae cursus completus", volume/tomus 196 or CXCVI; check each candidate's title page and a corner), Gallica
  (search Migne PL "tomus CXCVI"), HathiTrust full view (catalog record for Patrologia Latina; pick the v.196 item;
  page images via `https://babel.hathitrust.org/cgi/imgsrv/image?id=<htid>;seq=<n>;size=...`), Google Books other ids.
  Whole-volume download where the host offers it (rule 6: archive `_jp2.zip` or PDF, never IIIF bursts; Gallica/Hathi
  single-page server crops are allowed as on PL 113). Record id, host, URL recipe, and a CALIBRATED map (corners read
  at both ends and the middle of 1423–1534). Say whether it is the same printing (compare line breaks on 3 pages).
  If none can be found after a real search (list what you tried), say so: the coordinator rules.
- **PL 185 for the *Epitaphium* (col. 569):** archive `patrologiaecurs161unkngoog` per `data/volumes.json`. Download the
  PDF to `raw/scans/pl185/`, confirm the tome from its title page, calibrate at col. 569, read the epitaph and the
  Aquicinctensis note under it against `sources/pl/tei/11328.xml`. Second witness the same way as PL 196 (one page).

## Census of 11514 (every page, PDF pp. 732–787 or as calibrated; exhaustive, not a sample)
For every page: corners first, then the whole page width. Write `translate/victorine-a7/PAGE-CENSUS.tsv`, one row per
page: pdf_page, cols, sequences on the page, verse lines (first–last by marginal numeral), introductions present,
commentary notes (the VERS. keys as printed, in order), anything else (headings, banners, notes keyed by letter or
number, marginalia), plate condition (clipped, faded) and which lines need the second witness.
Then, per prose (36): introduction on the plate yes/no and in the TEI yes/no; stanza count on the plate vs TEI `<p>`;
the marginal-numeral slips; the list of VERS. keys (a gap or a non-rising key is a detector: report it). Word count of
the commentary per page, estimated by line count × words/line measured on three pages. Total.
**Do not transcribe the commentary.** Transcription is the next phase; you size it and plan it.

## Mechanism
1. Back up `data/volumes.json`; do NOT chunk yet. Read `scripts/chunk-work.mjs`, `scripts/lib/pl-verse.mjs`,
   `scripts/inject-plate-notes.mjs`, `scripts/verify-english.mjs`, `scripts/build-work-page.mjs` (verse mode, notes
   rendering, the `fn` rule) and say exactly what each needs for: (a) listing 11514/11328 in pl-verse.json; (b) a new
   plate-notes layer `cl` with a translated `[nt:]` (ruling C1), including notes of 300+ words and lemmas covering two
   lines; (c) a second indent level (LS11); (d) showing the marginal numerals as printed (LS11); (e) the TEI's three
   kinds of stanza-start marking normalised. Write it as `translate/victorine-a7/BUILDER-SPEC.md` (changes per file,
   with the test that proves each). Do not edit those files.
2. Draft the TEI patches `translate/victorine-a7/PENDING-TEI-PATCHES.md` in the shape of `data/tei-patches/*.json`
   rows: the banner (ANCHOR head list), stanza starts and second-level indents per the plate, XII 4 *Haleluia*, IV 9
   comma, plus every plate-vs-TEI difference you see in the verse while doing the census at 200 dpi (mark each
   "needs 600 dpi + second witness" unless already settled). Do NOT apply them; do not write `data/tei-patches/`.
3. Propose chunking: chunk boundaries at prose boundaries, ≈ 600–900 Latin words of verse+introduction per chunk
   PLUS its commentary. Give the chunk list with words of TEI and of commentary per chunk.

## Plans
- **Transcription plan** (`TRANSCRIPTION-PLAN.md`): agents of ≈ 6–8 pages each, max 3 at a time, Opus; method (300 dpi
  render, 600 dpi to settle a letter, both witnesses, one TSV row per note with columns
  `page col note_no note_text anchor_words anchor_in_our_latin layer` as 9185, note_no = the VERS. key as printed,
  layer `cl`); the italics convention for lemmas and Scripture refs; what a transcriber does with an illegible word
  (`[…]` + the second witness; never a guess). Burn per agent.
- **Stint plan** (`CHUNKS.tsv`): Opus stints of ≈ 4–5 chunks, max 3 concurrent; per stint chunks, pages, words of
  verse/intro/commentary.
- **Census + glossary**: append to `GLOSSARY.md` a section "SETUP PROPOSED" (do not change existing rows), settling the
  OPEN rows against the whole text with counts and line refs; proper names (saints, places, biblical figures) with
  their forms. Note any Greek, Hebrew, or quoted authors in the introductions.
- **Burn estimate** for transcription, stints, blind reads, using the measured rates in the runbook and
  `translate/victorine-a/RUN.md`.

Write `translate/victorine-a7/SETUP.md` (sections: witnesses + maps; census summary; apparatus sized; mechanism needs
pointing to BUILDER-SPEC; patches pointing to PENDING; chunk + stint plan; transcription plan; burn; flags marked
**RULING** where the coordinator must decide; what you touched). Do not write coverage.json, plate-reads.json, any
src/ file, or tei-patches.

Scratchpad: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-setup/` only (renders go there).
Final message: witnesses and maps, commentary size, RULINGs, burn.
