# BUILD: Victorine tier A (local build, 2026-12-14, Sonnet builder)

No commit, no push, no deploy, no API calls, no sub-agents. `englishState` NOT set, `workStatus` untouched (null), badge = default "New English translation". Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-build/` (backups in `bak/`, logs `build-site.log`, `preflight2.log`, `resolver-sim.txt`).

## Files changed
- `data/author-bios.json`: +6 entries (Achardus S. Victoris, Gilduinus S. Victoris, `Auctor incertus (Gausselmus S. Victoris Massiliensis?)` with `attributionFlag`, Ervisius S. Victoris, Guarinus S. Victoris, Odo S. Victoris), each bio prefixed «DRAFT (Wilson to read).», facts only from Migne's headings, the editors' `[nt:]` notes, SETUP and CENSUS. **Walter already had an entry** ("Gualterus S. Victoris Parisiensis", filed 2026-07-28, NO draft prefix, built from encyclopedia dates and "prior from 1173"): left UNTOUCHED per the brief; it will go live on the 11577 byline card as is. ⬜ Wilson/coordinator: decide whether to trim it to our files.
  - A3 displayName is "Abbot G. (Gausselmus?) of Saint Victor of Marseille" (NO comma: the comma-containing first draft broke build-cruces' `<title>` regex and silently dropped the 10826 cruces page; fixed and rebuilt).
- `data/work-about.json`: +7 DRAFT About texts (11513, 11517, 10826, 11516, 11518, 11525, 11577).
- `scripts/build-landing.mjs`: seven slugs prepended to `RECENT` (A8, A6, A5, A4, A3, A1, A2), one comment each.
- **Plumbing fix, `scripts/build-authors-index.mjs`:** a bio beginning `DRAFT (Wilson` is no longer printed on `/authors/` (a page that names no work, so preflight check 4a failed 12/13 on it: "DRAFT text on a shipped page (names no work)"). The bio still shows on the work page's author popover (an unshipped-draft page, which preflight names). Removing the prefix publishes it on `/authors/` at the next build. No English or Latin touched.
- Generated: `site/pl/196/{epistolae-gilduini-abbatis,epistolae-achardi,epistolae-ervisii-abbatis,epistolae-guarini-abbatis,epistolae-odonis}`, `site/pl/166/epistola`, `site/pl/199/excerpta-ex-libris-contra-iv-labyrinthos-franciae` (each `/`, `.json`, `.txt`), their cruces under `site/cruces/pl/<vol>/<slug>/`, `data/index/pl/<idno>.json` x7, regenerated indexes/landing/`site/resolver-data.json`/`site/lex/`. `data/volumes.json` was rewritten by build-volumes (twice) and restored each time from backup: md5 **788a2ae8186d166d71fc58701af403e2** verified at the end. No `src/` file touched.

## Chain run
`polarity-record.mjs --gate` (the seven absent; polarity ledgers `data/polarity/<idno>.json` already existed for all seven) -> `build-site.mjs 11517 11513 10826 11516 11518 11525 11577` (runs index-work per work itself; exit 0) -> restore volumes.json -> `build-lookup.py` with `~/.venvs/collatinus-arm` (813 files, 25,045 lemmas) -> `preflight.mjs` -> (after the two fixes above) `build-site.mjs 10826` + volumes restore + `preflight.mjs`. The three letters plate-reads in `BLIND-FIXES-LETTERS-READS.json` were already merged into `data/plate-reads.json`; `plate-gate.mjs` exit 0 on all seven.

## Preflight (final): exit 0, 13/13
All green; check 4a: "clean; 7 unshipped draft page(s) WILL deploy too" (the seven pages, expected). First run failed once on `/authors/` (fixed as above).

## Pre-ship scans
| idno | URL | anchors = Latin marks | raw markers | Ed. note labels = TSV rows | cruces | byline | DRAFT About | badge |
|---|---|---|---|---|---|---|---|---|
| 11517 A2 | /pl/196/epistolae-gilduini-abbatis/ | 6 = 6 | 0 | 2 = 2 | built + linked | Gilduin of Saint Victor | yes | default |
| 11513 A1 | /pl/196/epistolae-achardi/ | 6 = 6 | 0 | 2 = 2 | built + linked | Achard of Saint Victor | yes | default |
| 10826 A3 | /pl/166/epistola/ | 10 = 10 | 0 | 1 = 1 | built + linked | Abbot G. (Gausselmus?) of Saint Victor of Marseille (+ attribution-flag card) | yes | default |
| 11516 A4 | /pl/196/epistolae-ervisii-abbatis/ | 26 = 26 | 0 | 1 = 1 | built + linked | Ervisius of Saint Victor | yes | default |
| 11518 A5 | /pl/196/epistolae-guarini-abbatis/ | 38 = 38 | 0 | 12 = 12 | built + linked | Guarin of Saint Victor | yes | default |
| 11525 A6 | /pl/196/epistolae-odonis/ | 72 = 72 | 0 | none (no notes) | built + linked | Odo of Saint Victor | yes | default |
| 11577 A8 | /pl/199/excerpta-ex-libris-contra-iv-labyrinthos-franciae/ | 173 = 173 | 0 | none (no notes) | built + linked | Walter of Saint Victor (existing bio) | yes | default |

- `scan-raw-markers`: clean, 247 pages. Rule for numeric `[fn: N | …]` exists in `scripts/build-work-page.mjs` (~L309-312) and renders `<span class="floss-label">(N) Ed. note</span>` with title "Editor's note (N) at the foot of this page, reprinted from the source edition, not Migne's own"; confirmed on 11517 ((28), (29)) and counts = TSV rows on 11513/11517/10826/11516/11518 (18 = 2+2+1+1+12). The English `[nt:]` side renders as a prose note beside it (checked on 11517).
- Badge: all seven carry the single default "New English translation". `texts.length` = 1 for every one of the seven works (TEXT-LEVEL OVERRIDE not needed).
- Slugs derive from `manifest.title`, equal to works.json titles (preflight agrees); no directory clash in /pl/196/ (18 `epistolae-*` entries, all distinct) or /pl/166/ (only `epistola`; `/pl/162/epistola/` exists in another volume, no clash). `epistola` is a bare, unhelpful slug (title is Migne's); not changed.
- Lookup: preflight "word lookup" green (210 works).

## Resolver, PL 196 cols 1379-1398 (simulation of `site/resolve/index.html` against `site/resolver-data.json`: `resolver-sim.txt`)
Ranges (integer columns, inclusive): Gilduin 1379-1382, Achard 1381-1382, Ervisius 1381-1388, Guarin 1387-1398, Odo 1399-1418.
- 1379, 1380: Gilduin only. **1381 and 1382: three-way chooser** (Gilduin / Achard / Ervisius). 1383-1386: Ervisius only. **1387 and 1388: two-way chooser** (Ervisius / Guarin). 1389-1398: Guarin only. 1399-1418: Odo only.
- A chooser IS offered ("TWO WORKS SHARE THIS COLUMN", every match listed, each with its nearest preceding anchor). Quarter-letters do not narrow it: the resolver matches on the integer column only, so 1381B lists all three. Where a work has no anchor at or before the cited letter the link has no fragment and lands at the top of that page (e.g. Ervisius for 1381A-C, Guarin for 1387A-C: their text starts at 1381D / 1387D); 1382A-C offers Achard/Ervisius at `#c1381d` (their nearest preceding anchor) and Gilduin at `#c1382a`.
- Open copy issue (resolver page, not changed): the chooser text says "Both are Englished here", wrong for three works, and these seven are not yet "ours".

## Open issues
1. Walter's existing bio (above) is not drafted from our files and carries no DRAFT prefix.
2. `site/sitemap.xml` is not written by any script in `scripts/` and does not list the seven (nor 9179 shipped earlier): a ship-step question, not a build failure.
3. The A3 byline card carries a long displayName and an attribution flag; Wilson may prefer a shorter name ("Gausselmus (?)"), but any comma in it breaks build-cruces (see above) until that regex is hardened.
4. DRAFT bios/About: remove the prefixes before deploy (then rebuild with `build-site.mjs <idno>`; the `/authors/` bios appear only then). `data/work-about.json` text for A5 says "Migne names no source edition ... but the editors' notes refer to the Anecdota they published": the Martène attribution itself is inferred (SETUP 8.15), so the About does not name Martène for A1, A2, A4, A5; A3 names him from the plate heading.
5. Unchanged from RUN: final deploy, push, `englishState: "ours"` await Wilson's OKs.
