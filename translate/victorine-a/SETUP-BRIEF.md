# SETUP brief — Victorine tier A (A1–A6 letters + A8 Walter), 2026-12-14

You are the setup agent for a translation run. **No translation, no commit, no deploy, no API call, no sub-agents.**
Read first: `CLAUDE.md` (hard rules 1, 6, 8a; the conjecture-notes and spot-check sections; "a volume has more than one scan"),
`translation-runbook.md` steps 1–1a′ and 4a‴, `translate/victorine-a/RUN.md`, and the precedent you are copying in shape:
`translate/eriugena-e7-praedestinatione/SETUP.md` (+ its `CROSSWALK.tsv`, `CHUNKS.tsv`, `FOOT-INVENTORY.tsv`, `CENSUS.md`, `GLOSSARY.md`).

## Works
| # | idno | work | PL cols |
|---|---|---|---|
| A1 | 11513 | Achard, *Epistolae* | 196.1381B–1382D |
| A2 | 11517 | Gilduin, *Epistolae* | 196.1379A–1382A |
| A3 | 10826 | Auctor incertus (Gausselmus S. Victoris Massiliensis?), *Epistola* | 166.1335C–1338D |
| A4 | 11516 | Ervisius, *Epistolae* | 196.1381D–1388D |
| A5 | 11518 | Guarinus, *Epistolae* | 196.1387D–1398B |
| A6 | 11525 | Odo, *Epistolae* | 196.1399A–1418B |
| A8 | 11577 | Walter of St Victor, *Contra IV labyrinthos Franciae* | 199.1129A–1172A |

## Tasks, in order
1. **Scans on disk (rule 6; never page-by-page fetches).** PL 196 is at `raw/scans/pl196/patrologiaecurs104unkngoog.pdf`
   (stored map PDF page = (col + 41)/2). Download whole-volume PDFs for **PL 166** (`patrologiaecurs11goog`) and **PL 199**
   (`patrologiaecurs145unkngoog`; `patrologiaecurs10unkngoog` is a second archive copy, take it too if it is PL 199) to
   `raw/scans/pl166/` and `raw/scans/pl199/` via `https://archive.org/download/<ID>/<ID>.pdf`. Confirm each is the right tome
   from its title page. Second witnesses: Gallica for PL 166 (`ark:/12148/bpt6k56967414`, IIIF recipe in CLAUDE.md), Google ids
   in `data/volumes.json`. Record them; do not download Google.
2. **Calibrate every page map at the printed corners** for THIS work range in each PDF: read the corner numbers at both ends and
   the middle of each range, `pdftoppm -f <p> -l <p> -r 150 -png`. Report the formula per volume and the PDF page range per work.
3. **Chunk:** `node scripts/chunk-work.mjs <idno>` for each of the 7 idnos (default sizes). Back up `data/volumes.json` first and
   confirm md5 unchanged afterwards (restore if a script rewrites it). Report chunks, column marks, words, validator result.
   ⚠ A1/A2/A4/A5 share columns 1379–1398 (the letters interleave by band): record exactly where each work starts and stops on the
   plate (which letter, which line), and any text that sits in the wrong work in the TEI.
4. **Every page, every foot (exhaustive, not a sample):** for every PDF page of every work, read the corners, then the WHOLE page
   width including the foot band: any numbered *Forte* conjectures, asterisk/letter-keyed notes, editors' notes, marginalia,
   headings the TEI lacks. Write `translate/victorine-a/FOOT-INVENTORY.tsv` (one row per page, E7's columns adapted). If any
   apparatus layer is found, size it and say what disposition the precedents give (do not place notes; stints do).
   Note plate condition (clipped margins, faded ink) per page so stints know where a second witness is needed.
5. **Letters' structure:** for A1–A6 list each letter (Migne's heading: sender → addressee, *Epistola I* etc.), its columns and words,
   in `translate/victorine-a/CROSSWALK.tsv`. Same for A8's sections/books.
6. **Census + glossary seed:** `CENSUS.md` (recurring terms, proper names, scripture density, Greek if any, quotations of other
   authors), `GLOSSARY.md` seed (all PROPOSED). Check `translation-style.md` for existing Victorine rulings (grep Victor, Richard,
   Hugh) and the shipped PL 196 Richard works' cruces for terms already fixed (e.g. `src/english/11550/`, `11535`) and cite them.
7. **Stint plan** in `CHUNKS.tsv`: Opus stints of ≈5 chunks each, max 3 concurrent (CLAUDE.md rule 5); A1–A6 may share stints
   (one brief), A8 separate. For each stint: chunks, PDF pages, apparatus load.
8. **Sentence stamps:** do NOT run `mark-sentences.mjs` yet (the coordinator runs it after any re-chunk); say whether any
   re-chunk is owed (TEI patches, recovered notes).
9. **Burn estimate** for the stints + blind reads, using the runbook's measured rates (say which).
10. Write `translate/victorine-a/SETUP.md` (sections as E7's: text/chunks/spans, witnesses + maps, apparatus, crosswalk,
    stints, burn, census, flags + TEI-vs-plate, what you touched). Mark anything needing a decision **RULING**.
    Do not write `coverage.json` (coordinator does).

Scratchpad: your own subdirectory `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-setup/` only.
Final message: the essentials (maps, chunk counts, apparatus found, flags/RULINGs, burn).
