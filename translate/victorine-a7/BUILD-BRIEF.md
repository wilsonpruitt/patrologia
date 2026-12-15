# BUILD brief — A7 (11514 *Sequentiae* + Clichtove's commentary; 11328 *Epitaphium S. Bernardi*), 2026-12-15

Local build only. **No commit, no push, no deploy, no API, no sub-agents, no web.** Do NOT set `englishState`, do NOT touch `workStatus`.
Read first: `translate/victorine-a/BUILD.md` (the tier A build: copy its method, its checks and its write-up shape exactly),
`translate/victorine-a7/RUN.md` (the run; P1-2 labels, BUILDER-SPEC.md), `translate/victorine-a7/BUILDER-SPEC.md`, CLAUDE.md rules 6a, 8, 8a.
Back up `data/volumes.json` (md5 788a2ae8186d166d71fc58701af403e2 must hold at the end; build-volumes rewrites it: restore from backup),
`data/author-bios.json`, `data/work-about.json`, `scripts/build-landing.mjs`. Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-build/`.

## Tasks
1. **DRAFT texts** (facts only from Migne's headings, Clichtove's own introductions/notes as translated in `src/english/11514/`, SETUP.md,
   PAGE-CENSUS, RUN.md; never from memory or the web; every text prefixed «DRAFT (Wilson to read).» exactly as tier A):
   - `data/author-bios.json`: one entry for Adam of Saint Victor under the author key the work records carry (find it in `data/works.json`
     for 11514 and 11328; if the two differ, report, do not merge). If an entry already exists, leave it untouched and report it.
   - `data/work-about.json`: About for 11514 (say plainly: the sequences with Josse Clichtove's commentary as Migne prints it, the
     commentary transcribed from the plate because our source text lacks it; verse set line for line) and for 11328.
   - `scripts/build-landing.mjs`: prepend the two slugs to `RECENT`, one comment each, as tier A.
2. **Chain:** `node scripts/polarity-record.mjs --gate` → `node scripts/plate-gate.mjs 11514` and `11328` → `node scripts/build-site.mjs 11514 11328`
   → restore volumes.json → `build-lookup.py` as tier A (`~/.venvs/collatinus-arm`) → `node scripts/preflight.mjs` (must exit 0; fix plumbing
   only, never English or Latin; report every fix). If preflight reads `patch-audit` and fails on the stanza/banner rows' `col` labels
   (e.g. "1529 (prosa XXXV)"), fix the LABEL in `data/tei-patches/11514.json` to a bare column and keep the prose in a `note` field (only if
   the patch schema allows one; else report).
3. **Pre-ship scans** (table as tier A): anchors = Latin column marks; `scan-raw-markers` 0; **Clichtove note labels**: every `[cl:]` renders
   with "Vers. N. —" (Latin) and "Verse N. —"/"Verses N–M. —" (English), `:end` keys with no label; count labels = 268 rows of
   `data/plate-notes/11514.tsv`; verse mode: line numbers, indent and indent-2 render (spot-check 3 proses incl. XXXV); cruces built and linked;
   byline; DRAFT About shown; badge = what `first-english.mjs` computes (`texts.length` per work: check, as tier A).
4. **Resolver:** simulate PL 196 col 568 (and 569): 11328 shares it with Baptista Mantuanus's *Carmen* (find its idno). Report what a reader
   at /pl/196/568 gets (chooser? which anchors?), as tier A did for 1381. Also cols 1423–1534 for 11514's neighbours.
5. Write `translate/victorine-a7/BUILD.md` (files changed, chain run, preflight result, scan table, resolver, open issues).
