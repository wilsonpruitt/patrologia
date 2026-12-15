# A7 stint brief — Adam of St Victor, *Sequentiae* (11514) + *Epitaphium* (11328), 2026-12-15. Binds S1–S4.

Read first, in full: `translate/victorine-a7/RUN.md` (every ruling, above all "RULING W2 WITHDRAWN" and T1-*..T8-*, P2-*),
`PREP-2.md`, `CHUNKS.tsv` (your chunks, pages, prosae), `MISPRINTS.tsv` (your rows), `ANCHOR.en.md` (the worked register: read it
before you translate a line), `GLOSSARY.md` (rows + "SETUP PROPOSED", accepted by the coordinator), the transcription reports
`transcription/T*-REPORT.md` for your pages. Then `translation-style.md`: register, Patterns 4, 7, 7a, 9, 11–13, 15, 17, 19, the
"Latin verse" LV1–LV11 and "Latin rhymed sequences" LS1–LS12 sections, and `translation-runbook.md` "Agent prompt template" (it
binds you verbatim: sacred markers, ⟦p⟧/⟦s⟧ ids, negation fidelity, em-dashes, do not stop early).

## What you translate, per chunk
1. **The heads** (`## ` lines) 1:1: *DE SANCTO STEPHANO* "ON SAINT STEPHEN"; the banner per RUN P1.
2. **Clichtove's introduction** (prose, LS8: his terms of art from the glossary, one word each).
3. **The verse**: one Latin line = one English line, same order, same ⟦p⟧ ids (LS1–LS6, LV11). The stanza is the unit; a word moves
   at most two rows and never out of its stanza. No rhyme, no padding. Points by sense, LS5.
4. **Every `[cl: KEY | …]` note** (Clichtove's commentary, Latin only in the Latin file): in the English, at the SAME position, a
   translated `[nt: …]` holding the WHOLE note (LS9): no key inside the `[nt:]` (the builder prints "Verse N. —"); the lemma first, in
   italics, as the English verse row's words (LS9); then the note as prose. Scripture he quotes: as he quotes it.
   Never shorten, summarise or skip a note: ≈ 29K words of commentary are the bulk of your work.
- English files `src/english/11514/NNNN.md`: frontmatter VERBATIM from the Latin twin (already scaffolded: keep it), then the text.
  Write each chunk as you finish it. Run `node scripts/verify-english.mjs 11514` after each chunk and fix what it reports.

## Plates: every page of your range, one visit, all layers
Copies (calibrated; RUN W1/T4-R2): **u0** `raw/scans/pl196/w-u0196/patrologiaecursu0196mign.pdf` p = (odd col + 45)/2 (clearest);
**cur** `raw/scans/pl196/w-cur196mign/patrologiaecur196mign.pdf` and **ours** `raw/scans/pl196/patrologiaecurs104unkngoog.pdf`, both
p = (odd col + 41)/2; **s262** `raw/scans/pl196/w-s262/patrologiaecurs262unkngoog.pdf`, the CORRECTED printing (the TEI's copy-text),
not linear: calibrate per page at the corners (≈ cur + 75 at p781).
Corners first, every copy. Then collate the verse, the introduction AND the injected `[cl:]` text against the plate at 300 dpi
(600 to settle a letter; on two of u0/cur/ours). Check every printed marginal numeral against the manifest (P2-3). Record every
page read in `data/briefs/11514-PLATE-READS-X.json` (shape: `data/plate-reads.json` entries for 9179), found or not.
**The transcription is a witness, not the plate**: if you find a misread in a `[cl:]` note, report it under `## NOTES` in your
cruces with both copies' readings; do not edit the Latin.

## Misprints (R2, RUN "W2 WITHDRAWN"): read s262 for every row of MISPRINTS.tsv in your range, and for any new one you find
- s262 corrects it (= TEI) → plate-only misprint: translate the TEI, **crux only**, no marker, no patch.
- s262 carries it too → Migne's type in both printings: marker per R5 (`[sic: *word*]` non-word or no grammatical slot;
  `[cj: *word*; read *x*, "…"]` a real word that misleads), translate the sense, and file a patch row (TEI → plate) in
  `data/briefs/11514-PENDING-TEI-PATCHES-X.md`.
- Plate clean, construes, differs from TEI → patch row (TEI → plate) + crux naming s262; translate the plate.
- `[sic:]`/`[cj:]` only on a column you have read, only on a whole word, never on a letter read in u0 alone (T4-R2).
- ⛔ **Inside a `[nt:]` (Clichtove's notes) NO marker of any kind** (RUN ruling N1: parsers read markers flat, a nested `[` cuts the note). Translate by sense where R5 would fire, and record the case with its plate evidence in cruces `## NOTES` (misprints) or `## VULGATE` (divergences).
- Ruled cases: T3-1 *e-*, T3-2 *pœnitentia*, T2-2 *æstiva*, T7-4 *facta*, T8-1 eye-skip crux text, T8-3: follow them.

## Scripture
Clichtove quotes Scripture constantly. His locators stay as printed (*Psal. LXXXIV*), errors and all (crux). Collate each quotation against `sources/vulgate/clementine-flat.txt` (one verse per line,
`Gen 3:24<TAB>…`; never from memory). LIST every divergence word by word in cruces `## VULGATE` (a deliverable); never fire a
marker inside a `[nt:]` (N1): the `## VULGATE` list is the record. Verse lines are allusions, never `[var:]` (LS6).
Translate Scripture as Clichtove prints it; never substitute a version. Fathers he quotes (Augustine, Ambrose, Jerome, Bede,
Gregory…): grep their TEI in `sources/pl/tei/` when the passage is findable and list divergences under `## FONTES` (no marker).

## Also
- **Negations**: count per chunk on both sides (verse, introduction, notes separately) and report; never add or drop one.
- Heads 1:1; Greek/Hebrew words in the notes as printed, glossed by Clichtove's own gloss.
- **Cruces**: `src/english/11514/cruces-X.md` with sections `## VERSE`, `## INTRODUCTIONS`, `## NOTES`, `## MISPRINTS` (each
  MISPRINTS.tsv row of your range: s262 reading, class, action), `## VULGATE`, `## FONTES`, `## TERMS` (recurring Latin → English
  as used; ⚑ any clash with the glossary or the ANCHOR).
- **S1 only** also translates 11328 (*Epitaphium*, `src/latin/11328/0000.md`, 8 lines + the Aquicinctensis note): plain LV rules,
  G1 *clarus* "bright", *Clarae Valles* "the Bright Valleys" with a crux that it is Clairvaux; one witness (W5): no marker; plate
  `raw/scans/pl185/` (`bim_early-english-books-1641-1700_1855_185`, leaf = (odd col − 5)/2; cols 567/568 = leaf 281). Cruces in
  `src/english/11328/cruces-S1.md`.
- **Anchor revision**: the ANCHOR's English rows for I, IV and XII 1–28 are the model, not a frozen text: S1 and S2 use them and
  may improve them, listing every change against the ANCHOR in cruces `## VERSE`.
- No sub-agents, no commits, no API calls, no web. NEVER write a shared file (`data/plate-reads.json`, `data/tei-patches/*`,
  `data/plate-notes/*`, `src/latin/*`), never run chunk-work / inject-plate-notes / mark-sentences. Scratch:
  `/private/tmp/claude-501/s/143311969742/scratchpad/a7-X/` only.
- **Report** `translate/victorine-a7/reports/X.md`: chunks done, pages read (corners, copies), notes translated per chunk (count
  = `[cl:]` count), markers fired with evidence, misprints classed, TEI-vs-plate differences, numerals checked, negation counts,
  verify-english result per chunk, TERMS ⚑. Final message: the report's essentials.
