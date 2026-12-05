# Brief: Boethius Tier C, C8–C10, PL 64 — Wilson 2026-12-04: "C8-10" (Opus, ≈12.5M)

Same pipeline as C1–C7. Read, in order: `data/briefs/BOETHIUS-TIER-C-BRIEF.md` (the tier brief: ALL of it applies, including
"Additions for this tier" and "Orchestrator rulings during the run"), `data/briefs/BOETHIUS-C1-BRIEF.md` (the template: paragraph
procedure, Greek rule, stint structure, Do NOT list, Report), and the files it names. Where those briefs say 7784, read your idno.
C11–C14 are NOT approved: do not touch them.

| # | text idno | work | PL col. | words | stints (≈) | first-printing PDF pages (calibrated 2026-12-04 at the corners) |
|---|---|---|---|---|---|---|
| C8 | 7774 | Interpretatio Priorum analyticorum | 64.639A–712C | 33,873 | 10 | **(col + 11)/2**: p325 = 639/640 (C14's end sits above our heading on that page), p361 = 711/712 (C4 begins 711C below our end) → pp. 325–361 |
| C9 | 7777 | Commentaria in Porphyrium (In Isagogen ed. secunda) | 64.71A–158D | 36,715 | 11 | **(col + 7)/2**: p39 = 71/72 (title at the head), p82 = 157/158 → pp. 39–82 |
| C10 | 7775 | Interpretatio Topicorum | 64.909D–1008C | 41,667 | 12 | **DRIFTS**: (col + 11)/2 at p460 = 909/910, p462 = 913/914, p486 = 961/962; (col + 15)/2 at p509 = 1003/1004 (tier brief) → the map shifts by two pages somewhere in cols 963–1002: find the break at the corners. Ends 1008C, where C2 (7772) begins 1007C |

Scan `raw/scans/pl064/pl064.pdf` (no text layer: read the images). Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`:
calibrate at the corners for your range before use. E11 as in C1. **Read the printed corners of every page anyway.**
Scratch: `/private/tmp/claude-501/s/843395518891/scratchpad/c<N>-<stint>/` (C8 → `c8-1/`, …).

## Additions for C8–C10
- **Glossary inheritance.** Stint 1 reads EVERY existing Tier C glossary — `src/english/{7784,7772,7781,7773,7788,7789,7787}/cruces.md` —
  and adopts their renderings. C8 is the companion of C4 (7773, *Posteriora*) and C7 (7787, categorical syllogism: figure and mood
  names); C9 is the second, longer commentary on the *Isagoge* — C6 (7789, *Dialogi*, the first) is its glossary of record for
  *genus, species, differentia, proprium, accidens*, the "five voices"; C10 shares *locus, maxima propositio, argumentum,
  argumentatio* with C3 (7781). Any departure is stated in the glossary with the reason.
- **Aristotle in Boethius's Latin (C8, C10).** As C2/C4: these are Boethius's translations. Translate the Latin as Latin; no English
  Aristotle; no correcting toward the Greek.
- **The *hoc esse A quod B* ruling** (tier brief) applies from the first chunk: subject-first, "what is B is A".
- **Figures** (C8 especially: syllogism schemes, term diagrams in the margin or the column): A8 machinery as the tier brief says,
  inventory in stint 1 BEFORE chunking. Letter schemes in running text are text.
- **C9 Greek:** Porphyry's Greek terms may be printed; C1 Greek rule.
- **Large works, many stints.** Each stint ≈3,000–3,500 Latin words at chunk boundaries; stint 1 also does the paragraphs, notes,
  Greek, figures, chunking and glossary, so it translates less. Each later stint reads the glossary, conventions and ALL earlier
  stints' cruces first, writes `data/briefs/<idno>-PLATE-READS-<letter>.json` with the next letter, appends to `cruces.md` under
  "Stint N (chunks …)". The last stint passes `verify-english <idno>`.
- **Do NOT touch `data/plate-notes/coverage.json`** (three works at once; and ⚠ `chunk-work.mjs` rewrites it even with `--out`:
  stint 1 backs it up to scratch before chunking and restores it after, then reports notes recovered/placed for the orchestrator).
- Do not commit. The orchestrator commits after each stint.

## Report (exact, short) — as C1, plus: the stint's chunk range, chunks remaining, and for stint 1 the chunk table with word counts.
