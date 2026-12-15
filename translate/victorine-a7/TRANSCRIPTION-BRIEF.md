# TRANSCRIPTION brief — A7 Clichtove's commentary (agents T1–T8), 2026-12-15

You transcribe Clichtove's foot commentary on Adam of St Victor's *Sequentiae*, PL 196, for the pages assigned in your prompt.
**No translation, no commit, no deploy, no API call, no sub-agents. Write ONLY your own files** under
`translate/victorine-a7/transcription/` (`<T>.tsv`, `<T>-stanzas.tsv`, `<T>-REPORT.md`) and your scratchpad
`/private/tmp/claude-501/s/143311969742/scratchpad/a7-<T>/`.

Read first: `translate/victorine-a7/TRANSCRIPTION-PLAN.md` (method, witnesses, maps, key syntax, italics, output columns: it binds you),
`translate/victorine-a7/RUN.md` § "Coordinator rulings on setup", your pages' rows in `PAGE-CENSUS.tsv` and your proses in
`PROSE-TABLE.tsv`, and `data/plate-notes/9185.tsv` (first 5 rows) for the TSV shape. `sources/pl/tei/11514.xml` is the TEI of the verse.

## Every page, all layers, one visit
For each page: corners first (all copies), then:
1. **Commentary** → `<T>.tsv`, every keyed note in printed order, per the plan (two copies agree on every letter; 600 dpi to settle;
   `[…]` never a guess). A note whose key is on your last page continues on the next page: read that page's top for its tail.
   A note whose tail sits on your FIRST page belongs to the previous agent: skip it, but report its first and last words.
2. **Verse structure** → `<T>-stanzas.tsv`, columns `page	col	prose	line_no_tei	marginal_numeral	indent_level	first_words`:
   one row per printed verse line on the page; `indent_level` 0 = flush, 1 = stanza indent, 2 = deeper (measure the left edge in
   pixels on the u0 render and state the thresholds in the report); `marginal_numeral` only where printed. `line_no_tei` = the
   line's ordinal within its prose in the TEI (count `<l>` elements).
3. **Plate vs TEI, verse and introductions** → the report: every letter, word or point where the plate differs from the TEI,
   with both copies' readings at 600 dpi and whether it is a misprint in all copies (ruling W2) or a TEI error.
   Include the setup's open items in your range from `PENDING-TEI-PATCHES.md` and settle each.

## Report (`<T>-REPORT.md`)
Corners per page; key sequence per prose with any gap or slip; notes per page vs the census; words per page vs census estimate;
OPEN items (illegible in both copies); plate-vs-TEI list; indent thresholds; time and the copies you used for each page.
Final message: notes transcribed, words, OPEN items, plate-vs-TEI count, anything that needs a coordinator RULING.
