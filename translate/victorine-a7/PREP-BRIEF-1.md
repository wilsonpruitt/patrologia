# PREP brief, part 1 — A7 mechanism (scripts), 2026-12-15

You implement the script changes A7 needs. **No translation, no commit, no deploy, no API call, no sub-agents.** Do NOT chunk 11514
or 11328 into `src/` (transcription is still running; part 2 does the real chunking), do not write `data/tei-patches/`,
`data/plate-notes/11514.tsv`, `plate-reads.json` or `coverage.json`. You MAY edit: `scripts/inject-plate-notes.mjs`,
`scripts/verify-english.mjs`, `scripts/build-work-page.mjs`, `scripts/lib/chunk-core.mjs`, `scripts/lib/pl-verse.mjs`,
`scripts/scan-raw-markers.mjs`, `scripts/preflight.mjs` (only if a check must learn the layer), the site CSS the builder emits,
and new files under `scripts/` and `translate/victorine-a7/`. Every change must leave every OTHER work byte-identical.

Read: `CLAUDE.md`; `translate/victorine-a7/BUILDER-SPEC.md` (your spec); `translate/victorine-a7/RUN.md` (rulings C1a–C1c, C2, C3,
P1–P3, T2-5, T3-3); `translation-style.md` LV11 and LS9, LS11; `data/pl-verse.json`; `data/briefs/PL-VERSE-MODE-BRIEF.md`;
one finished transcription file `translate/victorine-a7/transcription/T3.tsv` and `T3-stanzas.tsv` (the real data you must handle).

## Rulings that settle the spec's RULING items
- C1a key `<prose>:<VERS. key as printed>` (`XVII:57`, `XI:38-39`, `XIII:end`); C1b new layer **`cl`**; C1c `XIII:end` anchors after
  XIII's last verse line. Placement is by LEMMA within its prose, never by number (T3-3: a key slip anchors at its lemma's line).
  `note_text` excludes the key; the builder prints the key label (`VERSE 28. —`) from `note_no`.
- C2 indent levels: as the plate shows; data says 2 (stanza indent; XII's deeper close, 16 lines). Build `indent2`.
- C3 marginal numerals: shown as printed, once per row on the Latin side (the English row sits beside it); from `n=` (patched to the
  plate at part 2).
- The Latin `[cl:]` and its English `[nt:]` are both stripped from the ratio count (spec (b)6: test this FIRST).

## Deliverables
1. The changes of BUILDER-SPEC (a)–(e) and "Other items" 1–2, each with its test run and shown passing, including: a 400-word `cl` row
   injects, `mark-sentences` stamps it as one unit, `verify-english` pairs it and the ratio passes, the builder renders it (Latin and
   English), `scan-raw-markers` is clean; `indent2` and numerals render; two regressions (7783 and 9185 rechunk/rebuild byte-identical;
   one unlisted prose work rechunk byte-identical).
   Test on a scratch copy: chunk 11514 to `--out /private/tmp/claude-501/s/143311969742/scratchpad/a7-prep1/chunks`, inject T3.tsv's rows
   into that scratch copy (add a `--chunks-dir`/`--out` option to the injector if it lacks one), stamp, verify with a stub English.
2. `scripts/a7-merge-transcription.mjs` (or .py): concatenates `translate/victorine-a7/transcription/T*.tsv` in page order into one TSV
   with the 9185 columns, normalising French spacing in `note_text` only (T2-5), checking: header, 7 columns, layer `cl`, key syntax,
   unique `prose:key`, rising keys per prose (report, not fail, on the printed slips XII:35, XVII:57, III:45, XV:60-61), no `[`/`]`.
   Output path is an argument (part 2 writes `data/plate-notes/11514.tsv`).
3. `scripts/a7-stanza-patches.mjs` (or .py): from `T*-stanzas.tsv` + the TEI, generates the stanza/indent/numeral patch rows in the
   `data/tei-patches/*.json` shape (read one existing file for the shape): every plate stanza = one `<p>`, first line of a stanza at
   indent level 1 as the plate, `indent2` lines, `n=` as printed (P3), the 19 folded introductions split into their own `<p>`. Output
   to a path argument; do not write `data/tei-patches/`. Run it on T1–T6 stanzas files (T7, T8 not yet in) and report counts.
4. `translate/victorine-a7/PREP-1.md`: what changed per file, each test and its result, anything you could not do.
Scratchpad: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-prep1/` only. Final message: the changes, tests, open problems.
