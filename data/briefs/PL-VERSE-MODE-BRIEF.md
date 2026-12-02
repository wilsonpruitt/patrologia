# Brief: PL verse mode (chunker + builder), opt-in per work

**Status: BUILT 2026-12-02 (Wilson: "Let's work on a pl verse display"; Opus, inline).** What was built differs from the spec below in
one way: the indent is NOT a text marker (`[in]` would have leaked into ~15 readers of the chunks, and `build-lookup.py` would have counted it
as the word *in*). The chunker lifts it into the manifest (`verseIndent`: body-line indexes per chunk), and the builder keys it by the Latin
line's `⟦p⟧` id, so the English line with the same id takes the same indent. Code: `scripts/lib/pl-verse.mjs` (the list loader),
`scripts/lib/chunk-core.mjs` (`verse` option), `chunk-work.mjs` / `chunk-scan.mjs` (pass it), `build-work-page.mjs` (`<p class="verse">`,
`.vin`, `b.edpage`). Regression: old vs new `chunkWork` with verse off over all **1,503** PL TEI containing `<l>`: identical; three unlisted built
pages (10804, 8715, 7745) byte-identical before and after. 7783 listed, re-chunked, re-stamped (343 sentences, words unchanged), English
renumbered (two splits, no word changed), verify + plate-gate + preflight 10/10. Section C (a verify check) was not needed: `⟦p⟧` parity
already enforces LV1 line for line once every line is its own `⟦p⟧`.

**Original spec (kept as written):** SPEC, not built. Needs Wilson's go. Written by the Fable verse pilot, 2026-12-02, for a cheaper session
(Sonnet-shaped: three small code changes with a fixed test, then one re-chunk of a 6-chunk work). Rules it serves:
`translation-style.md`, "Latin verse (Boethius, PL 63–64)", LV6, LV10, LV11. Anchor: `translate/boethius-verse/ANCHOR.en.md`.

## Why

Three faults stand between the PL pipeline and verse. None is in the text; all three are in how lines reach the page.

1. **The first line of every verse passage is glued to the prose before it.** `scripts/lib/chunk-core.mjs` turns only
   `</l>` into a line break (`NL`, line ≈247) and deletes the opening `<l>` (line ≈248). So the first `<l>` after running
   text has no break in front of it.
   - 7783 (A6), col. 1238D: *Consiliabar item gnatorum solvere carmen,* is `⟦s82⟧` of the prose paragraph ending *etc.*
   - 7747 (*Consolatio*): TEI line 84–86 is `…statum.</hi> <l> <emph>2</emph> Carmina qui quondam…`, so line 1 of
     every one of the 39 metra would sit inside its ARGUMENTUM.
2. **The builder flattens line breaks.** `scripts/build-work-page.mjs` `blockHtml` (≈ line 282) renders every non-list
   block as `<p>${inlineHtml(b.replace(/\n/g, ' '), opts)}</p>`. Verse shows as run-in prose. (PG has the precedent:
   `build-work-page-pg.mjs` ≈ line 191, `work.verse` turns an in-paragraph newline into `<br>`.)
3. **The pentameter indent is dropped** (`<l rend="indent">`, 102 of them in 7747), and **bold page numerals come out
   italic**: `<emph>N</emph>` becomes `*N*` (chunk-core ≈ line 190). 7747 has 342 numeric `<emph>`, and they are the
   key the VARIAE LECTIONES cite (LV10). Neither builder knows a bold marker today.

## The design (decided by the pilot; do not redesign)

**Opt-in per work.** A new file `data/pl-verse.json`, keyed by text idno:

```json
{
  "7783": { "plate": "PL 64 cols 1225B, 1238D read at 600 dpi on both printings (A6 stint): every multi-line block is lineated on the plate", "boldNumerals": false },
  "7747": { "plate": "<fill in when the plate confirms the lineation across the work>", "boldNumerals": true }
}
```

Why opt-in and not global: TEI `<l>` also tags lemma lines in commentaries and quoted verse Migne prints run-in; a
global change would move line breaks and `⟦p⟧` ids in works already shipped (no-retrofit ruling, project `CLAUDE.md`).
**A work not in the file must chunk and build byte-for-byte as it does today.** That is the regression test.

**7747 is NOT added by this brief.** List 7783 only. 7747 joins when it is chunked, after a plate read of its lineation.

### A. Chunker (`scripts/lib/chunk-core.mjs`; option passed from `chunk-work.mjs` and `chunk-scan.mjs`)
When the work is listed:
- emit `NL` at `<l …>` OPEN as well as at `</l>`, and collapse any run of NLs (with whitespace or a `<pb/>` anchor
  between them) to ONE line break. ⚠ Without the collapse, `</l> <l>` yields two breaks and the stamper reads a
  paragraph division between every pair of lines.
- a leading or trailing NL in a block is trimmed (no empty first line).
- `<l rend="indent">` keeps its indent as a marker at the head of the line. Proposed: `[in]` (short, bracketed like the
  other markers, impossible in Migne's text). It must be stripped from word counts by `verify-english.mjs` and from the
  sentence text by `mark-sentences.mjs`, and it must be in `scan-raw-markers.mjs`'s known list.
- ⚠ the TEI writes the indent TWO ways: `<l rend="indent">` and, on lines that carry a line number,
  `<l n="10" indent="1">` (7747, I m.1 line 10). Both are the indent. The `n="…"` is the plate's marginal line number:
  layout, not text (LV6); do not emit it into the chunk.
- when `boldNumerals` is true, an `<emph>` whose whole content is digits becomes `**N**`, not `*N*`.
- a column anchor that falls inside `<l>` opens the line it falls in (as V9; TEI line 88–89 of 7747 is the test case:
  `<l>\n<pb n="0582A"/>Ecce mihi…`).

Not listed: no change at all.

### B. Builder (`scripts/build-work-page.mjs`)
When the work is listed:
- in `blockHtml`, a non-list block containing `\n` is rendered with `<br>` between lines, inside `<p class="verse">`;
- a line that opens with `[in]` gets `<span class="vin"></span>` (CSS `display:inline-block; width:1.5em`) in the
  Latin; the English line with the same index in the same block gets the same indent **from the Latin** (the English
  chunk does not have to carry `[in]`; if it does, treat it the same and do not double it);
- `**N**` renders `<b class="edpage">N</b>` in both columns;
- the parallel reading view aligns verse blocks **by line index within the block**, not by sentence (LV11; LV1
  guarantees equal counts). If the counts differ, fail the build for that work with the block's first Latin words:
  that is an LV1 violation and must not ship.
- `scripts/scan-raw-markers.mjs` over the built page must report no `[in]` and no `**`.

Not listed: no change at all.

### C. `verify-english.mjs`
For a listed work, add one check: every multi-line block has the same number of lines in Latin and English. (It already
enforces `⟦p⟧` parity, which covers this once each line is its own `⟦p⟧`; make the message name the line.)

## Test, in this order

1. **Regression.** `chunk-work.mjs` takes `--out <dir>`: use it, and never write a shipped work's chunks into `src/`.
   Pick three shipped works whose TEI contains `<l>` (`grep -l "<l[ >]" sources/pl/tei/*.xml` crossed with the works
   that have `src/english/<idno>/`): one commentary with lemma lines, one with quoted verse, and 7783. BEFORE any code
   change, chunk each with `--out <scratch>/before/<idno>` and save their built pages. AFTER the change, with
   `data/pl-verse.json` EMPTY (`{}`), chunk each with `--out <scratch>/after/<idno>` and diff the two trees: zero bytes
   of difference. Then rebuild the two unlisted works' pages and diff the HTML against the saved copies: zero. (Check
   first that `--out` also redirects the plate-note injection; if it does not, say so and compare before injection.)
2. **7783.** Back up `src/latin/7783/` and `src/english/7783/`. Add 7783 to `data/pl-verse.json`. Run
   `node scripts/chunk-work.mjs 7783`, then `node scripts/mark-sentences.mjs 7783 --force` (licensed for this work by
   this brief). Expected diff against the backup, and nothing else:
   - chunk 0005: *Consiliabar item gnatorum solvere carmen,* leaves the end of `⟦p1⟧` and becomes its own
     `⟦p2⟧ ⟦s1⟧`; the old `⟦p2⟧`–`⟦p8⟧` become `⟦p3⟧`–`⟦p9⟧`; four lines gain `[in]` (lines 2, 4, 6, 8);
   - col. 1225B (*Cibariorum … / Potus … / Vestium …*): check at the plate crop in the A6 scratch notes whether its
     first line is likewise glued; if it moves, say so;
   - sentence count stays **343**; `words:` unchanged.
   Then edit `src/english/7783/0005.md` (and the 1225B chunk if it moved) so its `⟦p⟧` ids match: move the English line
   "I was taking counsel likewise to loose the song of sons," to its own `⟦p2⟧ ⟦s1⟧` and renumber. **No English word
   changes.** Update the two notes in `src/english/7783/cruces.md` that say line 1 sits on the *etc.* line.
3. `node scripts/verify-english.mjs 7783` and `node scripts/plate-gate.mjs 7783` pass; `node scripts/build-site.mjs 7783`;
   `node scripts/preflight.mjs` exits 0; open the built page and confirm eight lines, pentameters indented, in both
   columns, and that col. 1229D's run-in couplet is still inside its prose sentence (8a).

## Do NOT
Add 7747 or any other work to `data/pl-verse.json`; re-chunk any shipped work in `src/`; touch
`data/plate-reads.json`; change the PG builder; deploy; push. If the regression diff in step 1 is not zero, stop and
report: do not adjust the test.

## Report
The diff summary for each step, the regression result (bytes), verify and preflight output, and the built 7783 verse
as text (eight lines per column).
