# INTEGRATION brief — A7 (11514 + 11328), 2026-12-15

You fold the stints' and harmonisers' pending items into the shared files. **No commit, no deploy, no API, no sub-agents, no web.**
Do NOT run `chunk-work.mjs`, `inject-plate-notes.mjs` or `mark-sentences.mjs` (stamps stay intact): every Latin change is applied BY
HAND to the stamped chunk (token-level replace; ⟦p⟧/⟦s⟧/column markers untouched) AND as a row in `data/tei-patches/11514.json`.
Precedent to copy in method and in the shape of your write-up: `translate/victorine-a/INTEGRATION.md`.
Read: `translate/victorine-a7/RUN.md` (every ruling: R2/"W2 WITHDRAWN", S1-*..S4-*, H1-*, H2-*, N1), `PREP-2.md`, `MISPRINTS.tsv`,
`data/briefs/11514-PENDING-TEI-PATCHES-S{1,2,3,4}.md`, `HARMONISE-H1.md`, `HARMONISE-H2.md` ("for integration" sections),
`src/english/11514/cruces-S*.md`, `data/briefs/11514-PLATE-READS-S*.json`.
Back up first (scratch `/private/tmp/claude-501/s/143311969742/scratchpad/a7-integ/bak/`): tei-patches/11514.json, src/latin/11514,
src/english/11514, plate-reads.json, plate-notes/11514.tsv, volumes.json (md5 must be unchanged at the end).

## Tasks
0. **English edits ruled (only these):** H1-5 VII:24 *impetus* "force" → "onset" (chunk 0003, inside that `[nt:]`); add cruces for the six line-end full stops H1 lists (III 6, 15, 28, 40; IV 13; V 51) in cruces-S1/S2 under `## VERSE`.
1. **Patches** (class "plate clean" and "both printings" rows from the four PENDING files): add each to `data/tei-patches/11514.json`
   (find unique in the TEI after the earlier patches, in order) and hand-apply to the Latin chunk. Expected among them: III 31
   *Fondis*, VIII 19 *aestiva* (S1), XXX 63 *vivi.*, XXXV 19 *etiam.* (S4), S3's B2–B4, and anything S2 filed.
2. **Reversions** (remove the prep patch row AND restore the TEI word in the Latin chunk): S1-3 *creberrima,*; S2-1 X 17 *Tu*,
   XVIII 2 *Triumphale*, XVIII 32 *Causa*, and XIII 34 *Hic* only if H1 ruled *Huc* does not construe; S3-2 XIX 21 and XX 31.
   In every reversion restore exactly the TEI's own word (read `sources/pl/tei/11514.xml`), whatever a report spells.
   After each reversion confirm the English already renders the TEI word (the stints say it does); list any that does not.
3. **Plate-notes** (`data/plate-notes/11514.tsv` + the injected `[cl:]` in the Latin chunks): apply any transcription misreads the
   stints reported under `## NOTES` as misreads (NOT the eye-skips: S1-1 keeps the plate's text). Edit the TSV row and the
   injected `[cl:]` text identically. Keys never change (S2-2).
4. **Plate reads**: merge the four `11514-PLATE-READS-S*.json` into `data/plate-reads.json` (`works.11514`) by TEXT INSERTION (the
   file is not re-dumpable: a Python re-dump changes its indent); also a `works.11328` entry for S1's epitaph read. Valid JSON after;
   `git diff --stat` shows pure additions there.
5. **Cruces**: update the stale English quotations H2 listed (and H1's) so each crux quotes the English as it now stands. Do not
   change any crux's substance. Add, in the right stint's cruces, the N1 cases H1/H2 moved out of notes if any are not there yet.
6. **Counts**: where a patch changes a word count, update the frontmatter `words` of the Latin and the English twin and
   `manifest.json` `sourceWords`, as tier A's integration did.
7. **Gates**: `node scripts/verify-english.mjs 11514` and `11328` OK; `node scripts/plate-gate.mjs 11514` and `11328` OK;
   `node scripts/align-sentences.mjs 11514 --write` and `11328 --write` (report %); `node scripts/scan-raw-markers.mjs` if it takes
   a work. Any failure: fix if it is yours, else report.
8. Write `translate/victorine-a7/INTEGRATION.md` (sections as tier A's). Final message: counts, gates, anything for a RULING.
