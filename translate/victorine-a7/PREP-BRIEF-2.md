# PREP brief, part 2 — A7 patches, chunk, inject, stamp (2026-12-15)

You turn the transcription into chunks ready for the stints. **No translation, no commit, no deploy, no API call, no sub-agents.**
Read: `CLAUDE.md`; `translate/victorine-a7/RUN.md` in full (every ruling, especially "RULING W2 WITHDRAWN", P1-*, T1-*..T8-*);
`PREP-1.md` (the tools you will run and their order); `SETUP.md`; `PENDING-TEI-PATCHES.md`; every `transcription/T*-REPORT.md`;
`translation-style.md` LS10, LS11; the precedent `translate/victorine-a/PREP.md`.

## Tasks, in order
1. **The *Epitaphium* (11328) and the s262 classification are NOT yours**: stints read s262. You patch only what is TEI error
   against a sound plate (the reports' "TEI wrong, plate sound" lists) plus the stanza/indent/numeral/banner/head patches. A plate
   MISPRINT (reports' W2 lists) is NOT patched now: its class depends on s262 (R2), and the stint files it. List every such
   item in `translate/victorine-a7/MISPRINTS.tsv` (`prose line_or_note plate_reading tei_reading copies_read pdf_page note`) so the
   stints have one list. Where a T-report filed a misprint as a patch (e.g. PENDING items), move it to MISPRINTS.tsv.
2. **Text patches** → `data/tei-patches/11514.json` (shape: read an existing file; text patches must not cross `<l>` tags or touch
   `n=`/`rend`), from the reports' TEI-error lists, the banner as `<head type="book-title">` (P1: one head + the source line as its own
   line; read p732 at 300 dpi for the exact text), the head fixes (XXXI without stop, XI head stop as the plate). Then
   `node scripts/a7-stanza-patches.mjs --base-patches …` over ALL eight stanzas files, appended after the text patches (P1-3).
   Report counts. Check: all 2,373 lines' text unchanged by the stanza patches; per-prose `<p>` count = plate stanzas.
3. **Commentary** → `node scripts/a7-merge-transcription.mjs` over T1–T8 to `data/plate-notes/11514.tsv`. Report rows, the slips,
   failures. Correct `PAGE-CENSUS.tsv`/`PROSE-TABLE.tsv` per T7-5 and the reports.
4. **Teach the three remaining scripts `cl`** (P1-4): `scripts/index-work.mjs`, `scripts/align-sentences.mjs`,
   `scripts/lemma-inventory.mjs`, as `cn|fn|vl` are handled; Clichtove's parenthetical references are NOT harvested as citations.
   Regression: outputs for 3 shipped works byte-identical before/after.
5. **Verse listing**: merge `translate/victorine-a7/pl-verse-entries.json` into `data/pl-verse.json` (11514 and 11328; 11328's
   "plate" text: PL 185 read in `bim_early-english-books-1641-1700_1855_185`, leaf 281–282, one witness).
6. **Chunk**: back up `data/volumes.json`; `node scripts/chunk-work.mjs 11514` with the options PREP-1 used (18 chunks at prose
   boundaries) and `node scripts/chunk-work.mjs 11328`; md5 of volumes.json unchanged. The injector runs inside chunk-work:
   report placed / skipped / CHECK rows; every CHECK row checked by hand against the T-report and fixed in the TSV anchor (not by
   moving the marker), then re-chunk once. Target: all rows placed, 0 skipped.
7. **Stamp**: `node scripts/mark-sentences.mjs 11514` and `11328`. Confirm 0 stamps inside a `[cl:]`.
8. **English scaffolds**: copy frontmatter to `src/english/11514/` and `11328/` as the tier A prep did (no English text).
9. **Coverage**: `data/plate-notes/coverage.json` entry for 11514 = `full` (all 56 pages read, two copies) with the count; 11328 =
   `spot`, one witness. Only those two entries change (diff it).
10. `translate/victorine-a7/PREP-2.md`: what you did, counts, every exception, the chunk → page map for stints (`CHUNKS.tsv`
    updated: per chunk pages, prose, lines, intro words, notes, commentary words), and MISPRINTS.tsv per chunk.
Scratchpad `/private/tmp/claude-501/s/143311969742/scratchpad/a7-prep2/`. Final message: counts, exceptions, anything needing a RULING.
