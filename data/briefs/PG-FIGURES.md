# PG figure path (status block) — built 2026-12-06 (Sonnet), Wilson's go for Maximus's *Computus* (PG 19)

The PL machinery (`BOETHIUS-A8-BRIEF.md`) ported to the PG chain. **Same marker, same data, same look**; a work with no
`data/plate-figures/<name>.tsv` takes none of these paths (regression below: diff 0).

## Format (shared with the Computus setup)
- `data/plate-figures/<name>.tsv` (columns `id page col bbox kind anchor_words caption_la note`; bbox in 400-dpi pixels of the PDF page) +
  `data/plate-figures/<name>/<id>.svg` (`python3 scripts/trace-figure.py <name> <id> --scan <pdf>`) and `<id>.html` for `kind=table`
  (a bare `<table>`; the svg stays beside it as "plate").
- `<name>` = the **kt work name** (`maximus-computus`, the translate/ dir and kt-to-site's first argument) OR the source key; the link to
  the src key is the CONF table in `scripts/kt-to-site.py` (read by `scripts/lib/pg-figures.mjs` and preflight; nothing declared twice).
  ⚠ the work must be in CONF before anything resolves.
- **Greek** (`src/greek/<key>/`): its own block `[fig: fNN | caption]` after the PARAGRAPH containing `anchor_words` (paragraph = the
  `\n\n` block; a long chapter means the figure shows after the whole chapter). Several figures after one paragraph keep tsv order.
  Anchor matching is strict (unique or SKIPPED and reported); invisible to it: `[nnnn]` `[b:]` `[n:]` `[nt:]` `[sic:]` `[ed:]` `[var:]`
  `[lat:]` `[cj:]` `[d:]`, whitespace; NFC, case and ς/σ folded; punctuation (· ; , .) is NOT folded: write the anchor as the text has it.
- **English** carries `[fig: fNN | translated caption]` at the same point, as its own block (own line, blank line either side) —
  numerals and letters unchanged; empty caption legal only if the Greek's is empty too. The translator's card (`translate/<name>/*.en.md`)
  carries them; kt-to-site passes them through untouched (it does NOT inject into the English).
- Stamped: a figure line is its own `⟦pN⟧ ⟦s1⟧ [fig: …]` in both languages (mark-sentences does it; align-sentences copies the Greek ids).
- The caption must contain `]`-free text (injector turns `[ ] |` into `( ) /`).

## Order of the chain
`kt-to-site.py <name>` (writes Greek+English, then calls `inject-plate-figures.mjs <name> --pg` when the tsv exists; exit 2 if a row was
skipped) → `mark-sentences.mjs <key>` → `WIDE_PARA=1 align-sentences.mjs <key> --write` → `verify-english-pg.mjs` → `build-work-page-pg.mjs`.
⛔ Never inject after stamping: the injector REFUSES stamped chunks (rerun kt-to-site, which also resets the English alignment).
Injection lives in kt-to-site (via the shared injector's PG mode, not a twin script) because it must run exactly when the Greek is
regenerated and before stamping, and the PL injector's logic (anchor search, own-block placement, idempotence, stamp refusal, manifest note) is
reusable as-is; one script, two modes, so the rules cannot drift.

## What changed, per script
- `scripts/lib/pg-figures.mjs` (new): name↔key resolution via CONF, FIG_LINE, the figure CSS.
- `inject-plate-figures.mjs`: PG mode (non-numeric name or `--pg`): reads src/greek/<key>, PG apparatus skipped, Greek folding; PL path unchanged.
- `kt-to-site.py`: after writing manifests, injects when the tsv exists (else nothing runs).
- `build-work-page-pg.mjs`: `figureHtml`/`inlineHtml` (paras split; same HTML as PL: `<figure class="plate-fig">`, img `fig/<id>.svg`, table
  inlined + "plate" link, caption in `<p class="figcap">` with the sentence spans), copies used traces to `site/pg/<vol>/<slug>/fig/`,
  appends the `.plate-fig` CSS if the stylesheet lacks it (a PL build writes it anyway), row cutting: `fig` is a marker span (never torn) and a
  figure's end is a row boundary.
- `verify-english-pg.mjs`: figure-id sequence parity per chunk + caption present/absent parity; captions excluded from the EN/GRC ratio.
- `align-sentences.mjs`: figure lines are excluded from both sides (no bead, no row in the report) and the English line is stamped with the Greek
  figure's `⟦pN⟧ ⟦s1⟧`; id mismatch is an error.
- `index-work-pg.mjs`: a figure is not part of a column's incipit. `mark-sentences.mjs`, `segment.mjs`: needed no change (marker already masked).
- `preflight.mjs` check 6b-PG (check 12 of 12): per non-numeric tsv: every row in Greek AND English chunks (once English exists), traced, and its
  `fig/<id>.svg` beside the built page. A tsv naming no PG work fails unless `translate/<name>/` exists (set up, not chunked: a to-do).
- `scan-raw-markers.mjs`: already knew `fig` and scans `site/pg`; unchanged, tested.

## Test evidence (2026-12-06)
- **Regression, old vs new scripts**, full chain (kt-to-site → mark → align `WIDE_PARA=1` → verify → build-work-page-pg → index-work-pg) on
  maximus-capita-caritate (15 chunks), maximus-liber-asceticus (6), maximus-oratio-dominica (6): `diff -r` of src/{greek,pg-latin,english},
  site pages (+ .json/.txt), data/index/pg, sentence-align tsv and site/styles.css = **0 differences**; src also equals the committed files.
- **Toy PG work** (`toy-fig-pg`, 1 chunk, svg f01 + html-table f02; deleted afterwards): inject (2/2, anchors crossing `[b:]`/`[n:]`/`[0002]`) → mark
  (5 ¶: the figures their own ¶) → align (figures passed through, `⟦p2⟧ ⟦s1⟧`) → verify OK → page (figure and table in BOTH columns, captions with
  sentence spans, `fig/f01.svg` copied) → index (incipits clean) → scan-raw-markers clean. Verify bites: dropped English figure, dropped caption;
  injector refuses the stamped chunk.
- **Hook on a live work**: a temporary tsv for maximus-oratio-dominica through the real kt-to-site injected one figure and wrote the manifest note;
  everything restored from backup.
- **Preflight bite**: renamed a tsv id (f02→f09) → `⛔ … in the tsv but not in the Greek chunks`; removed the built `fig/f01.svg` → `⛔ … page is built
  but … is missing`; restored → 12/12 (the toy was then removed; 12/12 without it, after `touch site/lexg/manifest.json`, since the regression
  rebuilds made two chunks newer than the Greek lookup layer; content identical).

## For the Computus setup
- Run order above; `maximus-computus` must be in kt-to-site CONF (key) before inject/builders resolve. The setup agent's `data/plate-figures/maximus-computus.tsv`
  is picked up automatically and preflight skips it until `src/greek/<key>` exists.
- **Empty caption**: the tsv's f01/f02 have `caption_la` empty. Fill every numeral/letter printed in the figure BEFORE kt-to-site; an empty caption is
  legal only if the English one is empty too.
- Both f01 and f02 anchor on the same words (`τὴν ἐξήγησιν, ἔχουσαν οὕτως.`): fine, they keep tsv order after that paragraph.
- Half-width columns: a wide table (T1: 12 × 19 cells) sits in one column of the pair at `.plate-fig table {font-size:.8rem}`: check it in a browser;
  if too tight, add a PG-only rule (e.g. `overflow-x:auto`) rather than changing the PL look.
- Figure captions are not word-lookup targets (build-lookup-grc strips every `[...]`).
