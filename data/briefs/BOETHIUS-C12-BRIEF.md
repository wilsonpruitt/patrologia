# Brief: Boethius Tier C, C12 *Commentaria in Topica Ciceronis* (text 7778, work 2785), PL 64.1039D–1174A
Wilson 2026-12-19: "Opus go" (≈6–6.5M). *placitum* question asked, not ruled: keep C11's rendering (below) and log every site.

Same pipeline as C1–C11. Read, in order: `data/briefs/BOETHIUS-TIER-C-BRIEF.md` (the tier brief: ALL of it applies, including
"Additions for this tier" and "Orchestrator rulings during the run"), `data/briefs/BOETHIUS-TIER-C8-C10-BRIEF.md` ("Additions for
C8–C10": the stint rules, the coverage.json backup rule, glossary inheritance), `data/briefs/BOETHIUS-C1-BRIEF.md` (the template:
paragraph procedure, Greek rule, stint structure, Do NOT list, Report), `data/briefs/BOETHIUS-C11-BRIEF.md` ("Additions for C11":
the stint rules as last run), and the files those name. Where they say 7784 or 7771, read 7778.
C13 and C14 are NOT approved: do not touch them.

| text idno | work | PL col. | words | stints (≈) | first-printing PDF pages |
|---|---|---|---|---|---|
| 7778 | Commentaria in Topica Ciceronis | 64.1039D–1174A | 57,270 | 17–18 | **(col + 15)/2 expected** (C2: p525 = 1035/1036; C3: p592 = 1169/1170) → pp. ≈527–594. **Calibrate at the corners**: the C11 map drifted by two pages; do not trust the formula across 135 columns. Shared pages both ends: C2 *Elenchi* (7772) ends 1040D, so the TEI ranges overlap at 1039D–1040D: stint 1 settles where 7778 actually begins on the plate and reports it; C3 *De differentiis topicis* (7781) begins 1173B on our last page. Translate only 7778's TEI text |

Scan `raw/scans/pl064/pl064.pdf` (no text layer: read the images). Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`:
calibrate at the corners for your range before use. E11 as in C1. **Read the printed corners of every page anyway.**
⚠ TEI `pbMonotonic: false` for 7778 (544 page breaks): stint 1 checks the column sequence at chunking and reports any anchor out of order
(hard rule 1: anchors are sacred; a TEI anchor fault is a patch with the plate behind it, never a silent fix).
Scratch: `/private/tmp/claude-501/s/449005677541/scratchpad/c12-<stint>/` (stint 1 → `c12-1/`, …). Never `~/patrologia/scratchpad/`.

## Glossary
- **Inheritance.** Stint 1 reads EVERY existing Tier C glossary: `src/english/{7784,7772,7781,7773,7788,7789,7787,7774,7777,7775,7771}/cruces.md`
  and adopts their renderings; any departure is stated with the reason. **7781 (*De differentiis topicis*) and 7775 (*Interpretatio Topicorum*)
  are the closest kin and govern the topical vocabulary.** C12's glossary is whole-work and explicit for the Ciceronian topics: *locus, argumentum,
  argumentatio, inventio, iudicium, ars inveniendi / iudicandi, definitio, partitio, enumeratio, notatio (etymologia), coniugata, genus, forma,
  similitudo, differentia, contrarium, adiuncta, antecedentia, consequentia, repugnantia, causa, effecta, comparatio (maiorum, minorum, parium),
  testimonium, auctoritas, maxima propositio, differentia (of a locus), probabilis/probabilitas, quaestio (infinita / finita, propositum / causa),
  thesis/hypothesis, dialectica / rhetorica, status*. For each: one English rendering, with the first column where it occurs.
- ***colligere*** = "to infer" where it draws a conclusion; ***subalternus*** = "subaltern" (RULED 2026-12-19 for C11; binding here).
- ***ad placitum / secundum placitum***: "at pleasure" / "according to pleasure" (as 7771, 7787) **unless the sense is legal** (an agreement or
  decision at law). Every occurrence goes in cruces.md under a running list "placitum sites" with column and the rendering chosen; where the sense
  is legal, render the sense and flag it there. Wilson has not ruled the tier split; this list is what he will rule from.
- **Roman law.** The *Topica* is written to a jurist (Trebatius) and its examples are civil-law cases (*ius civile, stipulatio, usus, auctoritas,
  mancipium, nexum, in iure cessio, postliminium, gentilis, testamentum, legatum, dos, tutela*, …). One rendering each, in the glossary, the
  standard English term of Roman law where there is one (e.g. *mancipium* "mancipation"? only if the sense is the act; state it). Do NOT
  explain the law in the English; a `[nt:]` only where the sentence cannot be read without it, and sparingly.

## Additions for C12
- **Cicero in Boethius's text.** The lemmata are Cicero's Latin as Boethius quotes it: translate the Latin as printed; no English Cicero; no
  correcting toward a modern text of the *Topica*. Show how Migne sets the lemmata (italic? separate paragraph? small type?) and keep that
  setting in the English. Where Boethius quotes other authors (Cicero's other works, Victorinus, Aristotle), the same rule.
- **Books.** Migne prints six books (the commentary breaks off in book VI): keep the book heads and any *Prooemium* as headings, as printed.
- **The *hoc esse A quod B* ruling** (tier brief) applies from the first chunk.
- **Greek:** C1 Greek rule. Read every printed Greek word at the plate.
- **Figures:** inventory every figure/table across ALL pages in stint 1 BEFORE chunking (A8 machinery). Letter schemes in running text are text.
- **Stints.** Each ≈3,000–3,500 Latin words at chunk boundaries; stint 1 also does paragraphs, notes, Greek, figures, anchor check,
  chunking, the page-map calibration and the glossary, so it translates less. **Every page the work spans is opened at the plate by the stint
  that translates it** (CLAUDE.md exhaustiveness rule): text collated AND every foot note read, one visit per page. Each later stint reads the
  glossary, conventions and ALL earlier stints' cruces first, writes `data/briefs/7778-PLATE-READS-<letter>.json` with the next letter, appends
  to `cruces.md` under "Stint N (chunks …)". The last stint passes `verify-english 7778`.
- **`data/plate-notes/coverage.json`:** stint 1 backs it up to scratch before chunking and restores it after (`chunk-work.mjs` rewrites it
  even with `--out`), then reports notes recovered/placed. The orchestrator writes coverage.
- Do not commit. The orchestrator commits after each stint.

## Report (exact, short): as C1, plus the stint's chunk range, chunks remaining, and for stint 1 the chunk table with word counts, the
calibrated page map (with any break), where 7778 begins on the plate, and the figure inventory.
