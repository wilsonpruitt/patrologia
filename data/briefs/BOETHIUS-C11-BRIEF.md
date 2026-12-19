# Brief: Boethius Tier C, C11 *In librum De interpretatione, editio prima* (text 7771, work 2778), PL 64.293D–392D
Wilson 2026-12-19: "All your picks" = Opus, go (≈5M). Glossary rows RULED the same day (below).

Same pipeline as C1–C10. Read, in order: `data/briefs/BOETHIUS-TIER-C-BRIEF.md` (the tier brief: ALL of it applies, including
"Additions for this tier" and "Orchestrator rulings during the run"), `data/briefs/BOETHIUS-TIER-C8-C10-BRIEF.md` ("Additions for
C8–C10": the stint rules, the coverage.json backup rule, glossary inheritance), `data/briefs/BOETHIUS-C1-BRIEF.md` (the template:
paragraph procedure, Greek rule, stint structure, Do NOT list, Report), and the files those name. Where they say 7784, read 7771.
C12–C14 are NOT approved: do not touch them.

| text idno | work | PL col. | words | stints (≈) | first-printing PDF pages (calibrated 2026-12-19 at the corners) |
|---|---|---|---|---|---|
| 7771 | In De interpretatione, ed. minor (Migne's running head: *IN LIBRUM DE INTERPRETATIONE EDITIO PRIMA*) | 64.293D–392D | 43,776 | 13 | **DRIFTS**: p150 = 293/294 **(col + 7)/2**; p199 = 387/388 and p201 = 391/392 **(col + 11)/2** → the map gains two pages somewhere in cols 295–386: find the break at the corners. Pages 150–201. Our work begins 293D under its heading (C13 *In Categorias* ends 294C: shared page, see the tier brief); it ends 392D, where C14 (ed. maior) begins 393 |

Scan `raw/scans/pl064/pl064.pdf` (no text layer: read the images). Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`:
calibrate at the corners for your range before use. E11 as in C1. **Read the printed corners of every page anyway.**
⚠ TEI `pbMonotonic: false` for 7771 (405 page breaks): stint 1 checks the column sequence at chunking and reports any anchor out of order
(hard rule 1: anchors are sacred; a TEI anchor fault is a patch with the plate behind it, never a silent fix).
Scratch: `/private/tmp/claude-501/s/495194810034/scratchpad/c11-<stint>/` (stint 1 → `c11-1/`, …).

## Glossary: RULED by Wilson 2026-12-19 (binding from chunk 1)
- ***colligere*** = **"to infer"** where it draws a conclusion (7772's row: *collectio* "inference", *collectivus* "inferential").
  Where Boethius means literal gathering (of terms, of instances), say so in the crux and render the sense.
- ***subalternus*** = **"subaltern"** (7773, 7789, C8/C9). Not "subalternate".
- Live outliers (7788 "to collect"; 7787/7788 "subalternate") are left as shipped: do not copy them.

## Additions for C11
- **Glossary inheritance.** Stint 1 reads EVERY existing Tier C glossary: `src/english/{7784,7772,7781,7773,7788,7789,7787,7774,7777,7775}/cruces.md`
  and adopts their renderings; any departure is stated with the reason. **C11 is the glossary of record for C14** (the second, longer
  commentary on the same book), so its glossary must be whole-work and explicit for the *De interpretatione* vocabulary: *vox, nomen,
  verbum, oratio, enuntiatio/enuntiativa oratio, propositio, affirmatio, negatio, contradictio, contrarium, passiones animae, intellectus,
  significare/significatio, nota, ad placitum / secundum placitum, nomen infinitum / verbum infinitum, casus nominis / verbi, indefinitum,
  verum/falsum, necessarium, possibile, contingens, utrumlibet, futurum, quantitas/qualitas* (of propositions), *universaliter/universalis*.
  For each: one English rendering, with the first column where it occurs.
- **Aristotle in Boethius's Latin.** The lemmata are Boethius's own translation of Aristotle: translate the Latin as Latin; no English
  Aristotle; no correcting toward the Greek. Show how Migne sets the lemmata (italic? separate paragraph?) and keep that setting in the English.
- **The *hoc esse A quod B* ruling** (tier brief) applies from the first chunk.
- **Greek:** C1 Greek rule. Read every printed Greek word at the plate.
- **Figures:** inventory every figure/table across ALL pages in stint 1 BEFORE chunking (A8 machinery). Letter schemes in running text are text.
- **Stints.** Each ≈3,000–3,500 Latin words at chunk boundaries; stint 1 also does paragraphs, notes, Greek, figures, anchor check,
  chunking and the glossary, so it translates less. **Every page the work spans is opened at the plate by the stint that translates it**
  (CLAUDE.md exhaustiveness rule): text collated AND every foot note read, one visit per page. Each later stint reads the glossary,
  conventions and ALL earlier stints' cruces first, writes `data/briefs/7771-PLATE-READS-<letter>.json` with the next letter, appends to
  `cruces.md` under "Stint N (chunks …)". The last stint passes `verify-english 7771`.
- **`data/plate-notes/coverage.json`:** stint 1 backs it up to scratch before chunking and restores it after (`chunk-work.mjs` rewrites it
  even with `--out`), then reports notes recovered/placed. The orchestrator writes coverage.
- Do not commit. The orchestrator commits after each stint.

## Report (exact, short): as C1, plus the stint's chunk range, chunks remaining, and for stint 1 the chunk table with word counts and the page-map break.
