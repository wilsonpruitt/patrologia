# BUILD: Victorine A7 (11514 Sequentiae + Clichtove's commentary; 11328 Epitaphium S. Bernardi), local build 2026-12-15

No commit, push, deploy, API call, sub-agent or web. `englishState` NOT set, `workStatus` untouched (null), badge = default "New English translation". Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-build/` (backups in `bak/`, logs `polarity.log`, `gate-*.log`, `build-site.log`, `lookup.log`, `preflight.log`, `raw.log`).

## Files changed
- `data/author-bios.json`: +1 entry, **`Adamus de Sancto Victore`** (the `author` key on both work records: 6466/11514 and 6285/11328 agree, nothing to merge; no prior entry). displayName "Adam of Saint Victor", dates "undated in our files" (works.json carries a catalogue year 1192, deliberately not used: not from Migne or our files' text), bio prefixed «DRAFT (Wilson to read).», facts from Clichtove's introduction (the "distinguished man ... abundant and ready ... in the rhythmic modulation of proses" line), Migne's banner, RUN.md.
- `data/work-about.json`: +2 DRAFT About texts (11514: the sequences with Clichtove's commentary as Migne prints it, the commentary transcribed from the plate because our source text lacks it, 268 notes, verse line for line, marginal numerals as printed, N1 note-misprint evidence on the notes page; 11328: eight lines, one copy, no marker, the *clarus* play and Clairvaux).
- `scripts/build-landing.mjs`: `pl/185/epitaphium` and `pl/196/sequentiae` prepended to `RECENT`, one comment each.
- Generated: `site/pl/196/sequentiae/`, `site/pl/185/epitaphium/` (each `/`, `.json`, `.txt`), their cruces under `site/cruces/pl/<vol>/<slug>/`, `data/index/pl/11514.json` (1 scripture, 0 fontes, 36 heads, 2 headnotes) and `11328.json` (2 heads, 1 headnote), regenerated indexes/landing/`resolver-data.json`/`site/lex/`. No `src/` file, no script plumbing touched. No plumbing fix was needed.
- `data/volumes.json` rewritten by build-site, restored from backup; md5 **788a2ae8186d166d71fc58701af403e2** verified after the build and again after preflight.

## Chain run
`polarity-record.mjs --gate` (exit 0; 249/249 works) -> `plate-gate.mjs 11514` (OK, 5 markers all on read columns, e.g. `[sic: *Nestra*]` 1534A) and `11328` (OK, 0 markers, 2 reads) -> `build-site.mjs 11514 11328` (exit 0) -> restore volumes.json -> `build-lookup.py` with `~/.venvs/collatinus-arm/bin/python` (813 files, 25,110 lemmas) -> `preflight.mjs`.

## Preflight: exit 0, 13/13
All green first time. Plate ratchet "ceiling 928 across 79 works, not exceeded". Word lookup 212 works. Check 4a: clean, "9 unshipped draft page(s) WILL deploy too" (the seven tier A pages plus these two). It did not read `patch-audit` as failing: the stanza/banner `col` labels needed no change, `data/tei-patches/11514.json` untouched.

## Pre-ship scans
| item | 11514 /pl/196/sequentiae/ | 11328 /pl/185/epitaphium/ |
|---|---|---|
| anchors = Latin column marks | 253 = 253 (`id="c1423a"` ... `1534a`) | 2 = 2 (`c568`, `c569`; bare columns) |
| `scan-raw-markers` | 0 (249 pages, 17 marker forms) | same run, clean |
| Clichtove note labels | 267 Latin "Vers. N. —" + 267 English "Verse N. —" (250) / "Verses N–M. —" (17); the `XIII:end` row carries no label (renders as an unlabelled "Moreover the author of this prose, ..." note) = **268 rows** of `data/plate-notes/11514.tsv`; no non-"Vers."/"Verse" label anywhere | none (no notes) |
| verse mode | 460 marginal numerals (`class="ln"`, = the 460 recorded); spot-check IV (17 numerals, 32 `vin`), XII (14, 42 `vin`, 16 `vin2`), XIII (11, 43), XXXV (14, 24 `vin`, 12 `vin2`); 60 `vin2` in all | 8 verse lines, no indents |
| cruces | built, linked once from the page | built, linked |
| byline | "Adam of Saint Victor" (bio popover, DRAFT) | same |
| DRAFT About shown | yes | yes |
| badge | "New English translation" (1, no "First"); `texts.length` = 1 for both works (6466, 6285); build-landing's own badge assertion passed (exit 0) | same |
| landing | both in `site/index.html` | |

## Resolver (`site/resolver-data.json`, rule from `site/resolve/index.html`: integer-column range match over BUILT works only; anchor = exact, else nearest preceding, a letterless cite ranking as "a")
- **The shared column is PL 185 (not 196)**, cols 568-569. Baptista Mantuanus's *Carmen encomiasticum* is **11345** (PL 185, 567B-568C); also 11333 *Descriptio Claraevallensis* (569A-574B). Neither is built, so neither is in the resolver data. **/pl/185/568 and /pl/185/569 each resolve straight to the Epitaphium (no chooser)**: 568 -> `#c568`, 569 -> `#c569`; 568B-D falls back to `#c568`, 569A-D to `#c569`. 567 and 570 resolve to nothing. ⚑ Honest side effect: a reader citing 568A/B (the Carmen's text) lands on the epitaph; a chooser appears only if 11345 is ever built. The chooser copy issue noted in tier A ("Both are Englished here") applies then.
- **PL 196 1423-1534:** 1423 -> `#c1423a` ... 1534 -> `#c1534a`, a single work, no chooser (spot: 1421, 1422, 1535 -> nothing; no built neighbour overlaps: Odo ends 1418). All 112 columns have anchors on the page (253 marks, a/b per column plus the quarter letters printed).

## Open issues
1. `/authors/` still prints no Adam bio (DRAFT bios are held off that page, as tier A); remove the prefix, then rebuild.
2. Date line is "undated in our files" while works.json carries 1192: Wilson to decide.
3. 11328 stands on one witness (W5): the About says so.
4. N1 (RUN.md): a corrected misprint inside a Clichtove note shows no marker on the page, only on the cruces page.
5. Slug `epitaphium` is bare (Migne's title); unchanged.
6. Unchanged from RUN: DRAFT prefixes, deploy, push and `englishState: "ours"` await Wilson's OKs. sitemap.xml question as tier A.
