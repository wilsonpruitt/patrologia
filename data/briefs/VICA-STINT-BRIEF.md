# Victorine tier A stint brief (2026-12-14). Binds every stint S1–S6.
Work folder `translate/victorine-a/`: read `RUN.md` (incl. "Coordinator rulings on SETUP § 8"), `SETUP.md`, `PREP.md`, `CHUNKS.tsv`
(your chunks + PDF pages), `FOOT-INVENTORY.tsv`, `CENSUS.md`, `GLOSSARY.md` (seed, PROPOSED + cited rulings). Then `translation-style.md`
in full (register rules, Pattern 4, 7, 7a, 9, 11–13, 15, 19) and `translation-runbook.md` "Agent prompt template" (it binds you verbatim:
sacred markers, ⟦p⟧/⟦s⟧ ids, negation fidelity, known false positives, em-dashes, do not stop early).

- **Files (X = your stint id, e.g. S1):** English `src/english/<idno>/NNNN.md` (frontmatter VERBATIM from the Latin twin; write each chunk as
  you finish it). Stint-scoped apparatus: `src/english/<idno>/cruces-X.md` (one per work you touch), `data/briefs/<idno>-PLATE-READS-X.json`
  (shape: `data/plate-reads.json` entries for 9179), `data/briefs/<idno>-PENDING-TEI-PATCHES-X.md`. NEVER write a shared file
  (`data/plate-reads.json`, `data/tei-patches/*`, `data/plate-notes/*`), NEVER run chunk-work / inject-plate-notes / mark-sentences.
- **Plates — every page of your range (CLAUDE.md "BIAS TO EXHAUSTIVENESS"; runbook 4a″).** One visit per page: read the printed corner
  numbers FIRST, collate the text against the TEI Latin, check the foot. Render `pdftoppm -f <p> -l <p> -r 300 -png` (600 dpi to settle a
  letter). Maps (SETUP § 2): PL196 `raw/scans/pl196/patrologiaecurs104unkngoog.pdf` PDF p = (odd col + 41)/2; PL166 `raw/scans/pl166/…`
  (odd col + 15)/2; PL199 `raw/scans/pl199/` 145unk (odd col + 39)/2, second copy 10unk (odd col + 35)/2. PL196 second witness: Google pages
  in `raw/scans/pl196/google/` exist ONLY for PA1379 + PA1381 (Google is a limited preview; PREP.md). **PL196 pp 712–729 have ONE
  witness (the archive copy).** So on those pages: no `[sic:]` on a single letter; a clipped or blown-out word is never conjectured —
  translate the TEI and log the page/line as "plate unreadable here, TEI followed" in cruces. Nothing stands on one witness.
  ⚠ S2: notes (33), (35)–(38) carry `…` from prep: re-read them at 600 dpi and report the reading (or confirm illegible) in cruces `## NOTES`.
  ⚠ S6: PREP says the second A8 `1160C` is `1160D` on the plate: confirm at the plate and report (do not edit the anchor; integration does).
- **Markers:** `[sic:]`/`[var:]` only on columns you have read at the plate (record the read in your PLATE-READS file, found or not).
  A frequency or internal-corroboration argument proves an error exists, never whose it is (CLAUDE.md 8a). A defect that is OUR TEI's
  (plate is clean) → a pending TEI patch, not a marker. Line/column-break hyphenation is the first hypothesis for a fused or split word.
  Editorial brackets in the Latin (`[Ervisium]`, `[obliviscitur]`, `[ad]`, `[abs]`) and inline `(C. 2.)` pointers are Migne's (Pattern 19).
- **Notes:** the recovered numbered foot notes are injected as `[fn: N | …]` in the Latin. In the English give the SAME key at the same place
  as a translated `[nt: …]` (prose, translated in full: names, offices, sources as printed). Inline `[n:]` Scripture locators: verbatim.
  If you find a foot note PREP missed, or a misread, report it in your cruces under `## NOTES` (do not edit the Latin).
- **Scripture:** translate as Migne prints it; never substitute a version. Collate each quotation against the Clementine Vulgate ON DISK (`sources/vulgate/clementine-flat.txt`, one verse per line, `Jr 31:22<TAB>…`; never from memory) and any Father quoted against his TEI in `sources/pl/tei/` (grep; e.g. Leo's Tome = 7630) and LIST
  every divergence (word by word) in cruces under `## VULGATE` — that list is a deliverable; fire `[var:]` only on plate-read columns.
  A6's two locator misprint candidates (SETUP § 8.14): render as printed, decide `[sic:]` after the 300-dpi read.
- **Register:** twelfth-century curial and monastic letters (A1–A6): formal epistolary Latin; keep salutations and closing formulas as
  formulas, render titles accurately (abbas abbot, prior prior, canonicus canon, dominus papa the lord pope), no modernizing.
  Walter (A8): polemic; Bulaeus's excerpting frame vs Walter's text must stay distinguishable; HAERESIS/CATHOLICA labels kept as labels;
  the quoted theses of Abelard, Lombard, Peter of Poitiers and Gilbert are translated as quoted. *aliquid* "something"; *substantia* /
  *persona* substance / person; *Verbum* the Word (GLOSSARY cited rulings). Persons in English usage (Henry II, Philip, Alexander III).
  Style anchors: `src/english/11535/` (+ its CONVENTIONS.md) for Victorine register.
- **Heads:** translate each `## ` head line 1:1 (no invented labels).
- **Negations:** count them per chunk on both sides and report the counts; never add or drop one.
- **Seams:** A1/A2/A4/A5 interleave on pp 710–719 (SETUP § 3). Take only notes keyed in YOUR work's text; say which you left.
- **TERMS:** end each cruces file with `## TERMS` (recurring Latin → English as used; ⚑ choices that may clash with another stint).
- No sub-agents, no commits, no API calls, no web. Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-X/` only.
- **Report** to `translate/victorine-a/reports/X.md`: chunks done, pages read (corners), notes per page vs inventory, markers fired with
  plate evidence, TEI-vs-plate differences, negation counts per chunk, TERMS ⚑. Final message: the report's essentials.
