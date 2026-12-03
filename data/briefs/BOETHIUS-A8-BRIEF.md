# Brief: Boethius A8 *Geometria* (text 7764, work 2771), PL 63.1307A–1352C, WITH ITS FIGURES

Written 2026-12-02 (Opus orchestrator) after Wilson asked to test ways of reproducing the figures ("I think it would be great to test
ways of reproducing them for A8") and approved the brief ("Yes write the brief"). The test is
`translate/boethius-figures/A8-FIGURE-TEST.html`: four figures (Euclid I.1, the pentagon of IV.10–11, the surveyor's hill, the
counter table) each shown as scan crop / cleaned 1-bit crop / potrace vector / hand redraw. **Decision, recommended to Wilson and
built into this brief:**

- **Every figure is reproduced as a TRACED VECTOR (potrace SVG) of the plate**, never redrawn. A redraw idealises (the plate's
  pentagon is irregular and one diagonal is printed broken) and for freehand figures (the hill) it would be invention. The trace keeps
  exactly what Migne printed, scales cleanly, is 15–80 KB, and is automatic.
- **Every figure gets a caption carrying, as TEXT, every letter, numeral and word printed inside it**, so the figure is searchable and
  can be read aloud: Latin caption in the Latin column, translated caption in the English column.
- **A figure that is really a TABLE (rows and columns of text) is transcribed as an HTML table**, not traced (e.g. the counter table
  at 1352C). The trace stays beside it as the witness.
- Migne's PL is public domain; so are these scans (archive.org Google scans). Publishing crops and traces is free.

Two stages. **Stage 0 builds the machinery (Sonnet-shaped; one session; needs Wilson's go). Stages 1–3 translate (Opus stints, as
A5–A7), and cannot start before Stage 0, because the figure markers must be in the Latin chunks before a word is translated.**

---

## STAGE 0 — ✅ BUILT 2026-12-02 (Sonnet, inline; Wilson: "Sonnet for stage 0")
Code: `scripts/trace-figure.py` (row → 400-dpi crop → 1-bit → potrace → `data/plate-figures/<idno>/<id>.svg`),
`scripts/inject-plate-figures.mjs` (`--dir`, `--dry-run`; hooked into `chunk-work.mjs`, `--out` respected), and the readers:
`segment.mjs` (masks `[fig:]`), `verify-english.mjs` (check 9c), `build-work-page.mjs` (`<figure class="plate-fig">`, copies the traces to
`site/pl/<vol>/<slug>/fig/`, CSS), `scan-raw-markers.mjs`, `preflight.mjs` (gate 6b, 11 checks now). `build-lookup.py` needed no change (it already
strips every `[...]`); `index-work`/`plate-gate` ignore the marker. **Where it differs from the spec below:**
- **Placement:** the marker is its OWN line (own block, own `⟦p⟧` when stamped) right AFTER THE PARAGRAPH that contains `anchor_words`, not inline
  after the words (a mid-paragraph block would split the sentence stamps). Two figures after one paragraph keep the tsv order. A figure that sits mid-way
  through a very long paragraph shows after it; if A8 turns up such a case, say so and the injector can split.
- **Order is load-bearing:** the injector REFUSES stamped chunks (a figure line shifts every `⟦p⟧` after it). Always `chunk-work.mjs` (which injects) →
  `mark-sentences.mjs`, never the reverse. A figure found after stamping goes in `data/briefs/7764-PENDING-FIGURES.md` and the orchestrator re-chunks.
- **Caption** sits in `<figcaption><p class="figcap">` with the `⟦p⟧⟦s⟧` spans inside it, so the hover-highlight pairs a figure's caption across the columns.
  `alt` is just "Figure N" (the letters are in the caption; no duplication for a screen reader). A `table` row inlines `fNN.html` and links "plate" to the trace.
- **An empty caption** is legal (`[fig: f04 | ]`): the Latin and English captions must be both empty or both non-empty (verify).
- **Tested end to end on the four test figures** (trace, chunk hook, idempotent re-injection, stamp, refuse-stamped, throwaway English twin, verify
  pass + two deliberate failures, built page rendered in a browser, preflight gate pass + three deliberate failures, injector skip report exit 2),
  then ALL test files deleted. Regression: old vs new page builder byte-identical on 10804, 8715, 7745, 7783, 7782; no work without
  `data/plate-figures/<idno>.tsv` is touched by any of it.
- ⚠ **Figure SIZE (found on the first real A8 build, fixed same day):** potrace's default (1 pt per pixel) plus `max-width: 100%` blew every small figure up to the full column (~10x print). `trace-figure.py` now traces with `--resolution 267` (400 dpi / 1.5): every SVG is 1.5x the size Migne printed it. Re-trace after changing `DISPLAY_SCALE`.
- ⚠ **Known, not caused by figures:** the two columns of a section are independent flows and drift apart over a long section (the English font is a
  hair larger: ~3 px per block, ~290 px over 85 blocks). Figures are the same height in both columns.

### (original Stage 0 spec, kept)

Pattern it copies: the plate-note layer (`data/plate-notes/<idno>.tsv` → `scripts/inject-plate-notes.mjs`, run by `chunk-work.mjs`
as its last step, idempotent, strict anchoring; read that script first). Figures are a plate layer the TEI does not carry, exactly
like the notes.

### 0.1 Data
- `data/plate-figures/<idno>.tsv`, one row per figure, columns:
  `id  page  col  bbox  kind  anchor_words  caption_la  note`
  - `id` `f01`, `f02` … in plate order; `page` PDF page; `col` column + band (`1329C`); `bbox` `x0,y0,x1,y1` in pixels of the
    page rendered at **400 dpi** (`pdftoppm -r 400`), so any crop can be regenerated; `kind` `figure` or `table`;
  - `anchor_words`: the words of OUR Latin after which the figure stands (unique; strict, as the notes);
  - `caption_la`: every letter / numeral / word printed inside the figure, in reading order, as printed (e.g.
    `A, B, C, D` or `850 · 200 · 750 · 1400` or `Circu-lus`); empty only if the figure prints nothing.
- `data/plate-figures/<idno>/fNN.svg` (the trace) and, for `kind = table`, `data/plate-figures/<idno>/fNN.html` (a bare `<table>`).

### 0.2 Tools
- `scripts/trace-figure.py <idno> <id>`: reads the row, renders the page at 400 dpi from the work's scan (path from the tsv header
  or `data/plate-reads.json`), crops `bbox`, thresholds at 150 (the test's value), trims to content + 20 px, writes a PBM and runs
  `potrace -s --turdsize 8` → `data/plate-figures/<idno>/fNN.svg`. Deterministic; `--all` does every row. (potrace is installed at
  /opt/homebrew/bin; PIL is available to `python3`; numpy is NOT, so do not use it.) The test's generator `translate/boethius-figures/make_compare.py`
  has working crop/threshold code to lift.
- `scripts/inject-plate-figures.mjs <idno> [--dry-run]`: puts `[fig: fNN | caption_la]` into the Latin chunk after `anchor_words`;
  idempotent (strips existing `[fig: …]` first); a row whose anchor is missing or not unique is REPORTED AND SKIPPED, never guessed;
  called by `chunk-work.mjs` after `inject-plate-notes.mjs` when the tsv exists.

### 0.3 The marker, and every reader that must learn it
`[fig: f03 | A, B, C, D]` in the Latin; the English chunk carries `[fig: f03 | <the English caption>]` at the same point (the
translator writes the English caption: letters and numerals unchanged, Latin words translated). Update, each with a test:
- `verify-english.mjs`: the `[fig:]` id sequence must be identical in Latin and English (like column anchors); caption text excluded
  from the word ratio on both sides.
- `build-work-page.mjs` (PL): `[fig: id | cap]` → `<figure class="plate-fig"><img src="fig/id.svg" alt="Figure id (cap)"
  loading="lazy"><figcaption>cap</figcaption></figure>`; for a `table` row, inline the `.html` table, with a small "plate" link to the
  SVG. Copy `data/plate-figures/<idno>/` into `site/pl/<vol>/<slug>/fig/`. The figure is a block: close the paragraph before it.
  CSS: `.plate-fig img { max-width: 100%; height: auto; }`, caption small. Both columns show the figure (the parallel rows stay aligned).
- `scan-raw-markers.mjs`: `[fig:` is a known marker (must never reach the page as brackets).
- `scripts/build-lookup.py`: the `[fig: fNN |` prefix is not a word (strip it; the caption's Latin words may count).
- `mark-sentences.mjs`: check that a `[fig:]` marker does not create or break a sentence in a way that moves ids; if the figure sits
  between paragraphs, give it its own line (it then becomes its own `⟦p⟧`; that is acceptable and must be mirrored in English).
- `index-work.mjs`, `plate-gate.mjs`: confirm they ignore it.
- `preflight.mjs`: a built page whose chunks carry `[fig: fNN …]` must have `fig/fNN.svg` (or `.html`) beside it.

### 0.4 Regression (must pass before Stage 1)
- With no `data/plate-figures/*.tsv` present, chunk output for every PL work and the built pages of three shipped works are
  byte-identical before and after (method: the PL verse-mode regression of 2026-12-02, `data/briefs/PL-VERSE-MODE-BRIEF.md`:
  old vs new `chunkWork` over the corpus; cmp of built pages).
- A test tsv for 7764 with the four test figures (their bboxes, from the test: page 670 f1 = quarter-scale
  `(195,905,385,1055)`, f2 `(150,165,430,345)`; page 681 hill `(195,785,440,947)`, table `(512,598,735,908)`; ×4 for 400 dpi), chunked
  to a scratch `--out` dir, injected, rendered by a throwaway English twin: figures appear in both columns, verify passes, scan-raw-markers
  is clean. Then DELETE the test tsv (Stage 1 writes the real one).
- Do NOT translate, deploy or push. Commit locally.

---

## STAGES 1–3 — the translation (Opus stints, the A5–A7 pipeline)

Read `data/briefs/BOETHIUS-A7-BRIEF.md` and `BOETHIUS-A6-BRIEF.md` (the pipeline, "Do NOT" list, Report format), `CLAUDE.md` sections
(conjecture notes, asterisk/letter layer, second witnesses, exhaustiveness), `translation-runbook.md`, `translation-style.md` (E11 as
extended to PL 63/64), the 9741 anchor pair, and the PL precedents `src/english/7745/` (A5: same volume, surveying vocabulary,
**the next work on the plate**) and `src/english/7782/`.

### The work
*Euclidis Megarensis Geometriae libri duo ab An. Manl. Severino Boetio translati* (plate head, p659): Euclid's definitions,
postulates, common notions and propositions in Latin (book I), then surveying rubrics (measures; triangles; polygons from the
triangle to the decagon; the circle; hills), the abacus and the counter names, fractions (*De minutiis*). Running heads alternate
*AN. MANL. SEV. BOETII* and *INTERPRETATIO EUCLIDIS GEOMETRIAE LIB. I / II*. **Do not name an author but Migne's heading.**
Dry chunk (2026-12-02): **9 chunks, 8,468 words, 177 column marks, 208 paragraphs, 39 heads** (the TEI's paragraphing is real here):
0000 566w 1307A–1311C · 0001 1,521w 1311D–1326C · 0002 218w 1326D–1329B · 0003 1,245w 1329C–1333C · 0004 1,084w 1333D–1336D ·
0005 973w 1337A–1340B · 0006 1,036w 1340C–1343C · 0007 1,202w 1343D–1349D · 0008 672w 1350A–1352C.
⚠ 0001 spans 1311D–1326C (15 columns for 1,521 words): those columns are mostly FIGURES. Expect the figure count there to be large.

### Scan and page map
`raw/scans/pl063/pl063.pdf`, **PDF page = (column + 11)/2** (read at the corners: p659 = 1307/1308, p670 = 1329/1330,
p680 = 1349/1350, p681 = 1351/1352). Pages **659–681** (23 pages). The work ends at 1352C, above *BOETII LIBER DE GEOMETRIA*,
which is A5 (7745, already live): the counter table at 1352C belongs to A8. Second printing: `raw/scans/pl063-w2/`
(`…204unkngoog.pdf` was (col + 15)/2 and `…208unkngoog.pdf` (col + 7)/2 at cols 1349–1364 for A5; check which volume covers
1307–1352 and calibrate at its corners). In PL 63 the two printings DIFFER (A5): collate a difference against both.

### Euclid in English: OUR translation of THIS Latin
The definitions and propositions have famous English versions (Heath). **Translate the Latin on the plate, literally, in the house
register; never reproduce Heath's (or anyone's) English wording**, and never "correct" the Latin toward Euclid's Greek: where Boethius's
Latin differs from Euclid, the English follows the Latin, and the cruces may say what the Greek has. Glossary (stint 1, whole work):
*punctum* point, *linea* line, *superficies* surface, *terminus* boundary, *angulus* angle (*rectus, obtusus, acutus*), *circulus*,
*centrum*, *diametrus*, *semicirculus*, *figura rectilinea*, *trilaterus/quadrilaterus/multilaterus*, *aequilaterum*, *isosceles*,
*scalenon*, *orthogonium*, *amblygonium*, *oxygonium*, *rhombos*, *rhomboides*, *trapezium*, *parallelae*, *petitio* (postulate),
*communis animi conceptio* (common notion), *rubrica*, the measures (*pes, passus, pertica, actus, jugerum, uncia, digitus…*) as A5
fixed them (read `src/english/7745/cruces.md` glossary and keep its renderings wherever the word is shared).

### The figures, in each stint
For every page in the stint's range, in the same visit as the collation (exhaustiveness rule):
1. Every figure and every table on the page gets a row in `data/plate-figures/7764.tsv` (bbox measured on the 400-dpi render;
   check the crop by viewing the generated SVG, never by assumption); then `python3 scripts/trace-figure.py 7764 fNN`.
2. `caption_la`: everything printed inside it, as printed. Letters stay letters; numerals stay numerals; words are Latin.
3. Tables: transcribe to `fNN.html` cell by cell AT THE PLATE, against BOTH printings; any mark you cannot resolve is written
   `[?]` in the cell and listed in the cruces. ⚠ Known: the counter table at 1352C (12 × 12, letters A–M with value marks under
   them). Rows 1–3's marks read *i, x, c*; from row 4 down the marks carry overbars/dots that change the value and are NOT legible on
   our scan at 800 dpi; one cell (row 5, under F) seems to print *A* where its row has *X*. Use the second printing.
4. **Stint 1 inventories ALL 23 pages first** (rows for every figure with bbox and caption) and runs `chunk-work.mjs 7764` +
   `mark-sentences.mjs 7764` ONCE, so the `[fig:]` markers are in the Latin before translation. Stints 2–3 then only translate and
   mirror the markers (and may add the English captions). A figure found later by stint 2/3 goes in `data/briefs/7764-PENDING-FIGURES.md`
   and the orchestrator re-chunks.

### Stints (proposed split; the orchestrator confirms after stint 1's inventory)
- **Stint 1 (A8a):** all 23 pages for notes + figures + paragraph check; tsv + traces; patches; chunk + stamp; glossary; translate
  0000–0002 (1307A–1329B, 2,305 words + the bulk of the figures).
- **Stint 2 (A8b):** 0003–0005 (1329C–1340B, 3,302 words).
- **Stint 3 (A8c):** 0006–0008 (1340C–1352C, 2,910 words) + the counter table transcription; passes verify for the whole work.
- Then: blind polarity read (Opus), orchestrator build, preflight, DRAFT about text for Wilson.

### Do NOT (all stints)
As A7 (edit only the files named; no build, deploy, push, commit, delegation; never touch `data/plate-reads.json`; never write a
reading, figure, caption or cell you did not see; one image at a time; stop at the first failed read). And: **never redraw a figure**;
never "complete" a broken line in a figure; never reproduce another translation's English.

---

## Estimate (for Wilson's "which model, and go?")
- Stage 0 (Sonnet): ≈ 150–250K.
- Stages 1–3 (Opus): text at the A5–A7 rate (105–150K per 1,000 words) × 8.5K ≈ **0.9–1.3M**, plus the figure work (bbox + trace +
  caption per figure, image-heavy; 23 pages, likely 40–80 figures) ≈ **+0.2–0.4M**, plus the blind read ≈ 0.1M.
- **Total ≈ 1.4–2.0M tokens.**
