# Citation aid: build the same thing here (and on the other large-text Wroot Press sites)

**Status: NOT STARTED here.** Built and deployed on `bonaventure.wrootpress.com` on 2026-12-20
(repo `~/bonaventure-sentences`, commit `896560df`). Copy it, don't redesign it.

## What it is

A slim sticky "Cite" bar above the reading text. Select a passage (or tap a paragraph) and the bar
names the exact locator (e.g. `Chapter X · ¶ 7 · p. 535 · English`). Open it for **Chicago / APA / MLA**
with a one-click Copy (plain text + italic HTML on the clipboard). With nothing selected it cites the
whole chunk. A "cite whole chunk" button resets it.

The citation changes with the column selected: the **original-language** column cites the printed
edition directly; the **English** column adds the translator credit (Wroot Press) and the licence.

## How it works (three pieces, all in `bonaventure-sentences/site/`)

1. **Paragraph data on the rendered text** — `src/components/text-reader.tsx`, `renderParas`.
   Every body `<p>` gets `data-lang`, `data-pg` (printed page it opens on), `data-pg-end` (last page it
   reaches), `data-para` (the edition's own paragraph number), `data-sec` (heading in force, plain
   text) and `data-sec-id` (that heading's anchor id). A running `Ctx {page, section, ids, heads}`
   is threaded through each column; page markers (`<!-- page N -->`) update it. This is the only part
   that depends on how the chunk files are written.
2. **The bar** — `src/components/cite-box.tsx` (client component, ~250 lines). Reads those data
   attributes on `selectionchange` / click; builds the three styles from a small props object
   (titles, volume, year, pages, canonical URL, paragraph range). All formatting lives in one `build()`.
3. **Wiring + CSS** — one `<CiteBox …/>` in `chunk-view.tsx` above the reader; `.cite-bar*` rules at
   the end of `globals.css`.

Permalink priority: `#n-N` if the edition's paragraph number has a unique anchor in this chunk,
else the section heading's id (`#c-10`), else the chunk URL.

## Porting notes for Patrologia (PG/PL)

- **Hard rule 2 (CLAUDE.md) applies to the UI itself:** column numbers follow the ORIGINAL Migne
  plates, not Garnier reprints. The cite box must say so (one line under the formats), and the
  column in the citation must come from our `[0473A]`-style anchors, never be recomputed.
- **PL already has the unit.** The `<pb n="0473A"/>` anchors are the citation-resolving unit and the
  band letter is fused in, so a PL citation is `PL 139, col. 473A` with permalink
  `migne.app/pl/139/473a`. **PG is column-level only** (`#c1425`; `[b: X]` band letters are captured
  but the URL stays column-level, ruling 2026-08-06): cite PG to the column, link to the column, and
  do not offer a band in the PG citation until addressing is turned on. Never mix the two
  granularities inside one series.

- **The unit of citation here is column + section, not "page + ¶".** Migne cites `PG 94, col. 1141B`;
  `PL 113, col. 23`. Replace `pagesText()` and the `vol./p.` strings in `build()` with
  `PG/PL vol, cols. NNNN–NNNN` (and the A/B/C/D lettering if the text carries it). Check what the
  chunk markers are (`<!-- page N -->` equivalents may be column markers); the `Ctx.page` walk in
  `renderParas` just needs the right marker regex.
- **Decide the "work" line.** Patrologia chunks may be by author/work/chapter; the Cite string needs
  author, work title (La + En), editor/edition (Migne, Paris, year), and our translation credit. Pull
  these from the registry the way bonaventure's `loadAllContent()` supplies `titleLa/titleEn/tome/year`.
- **Licence line:** English text is CC BY-NC 4.0, source text PD. Keep `wroot-press-licensing`
  wording (READ that memory before touching any rights statement).
- **No fake dates.** The translation has no publication year of its own; bonaventure uses the
  edition's year in APA and an "Accessed" date from the reader's browser. Don't invent a year.
- **Test in a browser, not just by curl.** The data attributes show up in served HTML, but the
  selection and copy behaviour only shows in a real browser. Playwright MCP works on this machine
  (claude-in-chrome does not): select a paragraph via `getSelection()` and read `.cite-bar-text`.

## Other large-text sites to do afterwards (candidates; verify each has per-paragraph markers first)

Acta Sanctorum · Christian Library · Wesley's Sermons (`sermons.historyofmethodism.com`) ·
Scotus · Henry of Ghent · Maximus · Vasari · Glossa Ordinaria / Douay-Glossa · migne.app.
Order by readership, not by size. Each site's cite string differs (edition, volume, column/page,
paragraph or section numbering), so the **bar and the data-attribute scheme port unchanged; only
`build()` and the props object are per-site.** If three or more sites want it, lift `cite-box.tsx`
into a shared package instead of copying it a fourth time.

## Gotchas learned building it

- A chapter heading that sits on the line **directly under** a paragraph (no blank line) is folded
  into that paragraph by markdown and renders as a literal `###` mid-sentence. Fixed in four
  Bonaventure files on 2026-12-20; a one-minute scan (a heading line whose previous line is
  non-blank prose) will catch the same defect in any repo's chunk files.
- Heading ids exist on only one column in the reader (the Latin, or the English when it is alone).
  The English-column permalinks work in parallel view because the id list is shared by position.
- Paragraph numbers that **restart each chapter** must not be used as `#n-N` anchors; link to the
  chapter heading instead (the code already does this when no unique range is declared).
