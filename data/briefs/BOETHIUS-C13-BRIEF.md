# Brief: Boethius Tier C, C13 *In Categorias Aristotelis* (text 7769, work 2776), PL 64.159A–294C
Wilson 2026-12-20: "let's keep going with c13" (go, ≈6.5M; Opus as every tier C run).

Same pipeline as C1–C12. Read, in order: `data/briefs/BOETHIUS-TIER-C-BRIEF.md` (the tier brief: ALL of it applies, including
"Additions for this tier" and "Orchestrator rulings during the run"), `data/briefs/BOETHIUS-TIER-C8-C10-BRIEF.md` ("Additions for
C8–C10"), `data/briefs/BOETHIUS-C1-BRIEF.md` (the template: paragraph procedure, Greek rule, stint structure, Do NOT list, Report),
`data/briefs/BOETHIUS-C12-BRIEF.md` (the stint rules as last run) and **`translate/boethius-c12/RUN.md` "Orchestrator rulings"** (they
bind here too, as tier rulings: the FIRST PRINTING is the base text, E11 where it is a non-word; names in established English form;
cited single words in quotation marks; standing fold-after-the-stints rule for pending patches). Where they say 7784/7771/7778, read 7769.
C14 is NOT approved: do not touch it.

| text idno | work | PL col. | words | stints (≈) | first-printing PDF pages |
|---|---|---|---|---|---|
| 7769 | In Categorias Aristotelis | 64.159A–294C | 58,284 | 18 | **(col + 7)/2 expected** (C9 7777: p82 = 157/158; C11 7771: p150 = 293/294) → pp. ≈83–150. **Calibrate at the corners on every page**: C11's map drifted inside its range (a repeated photograph), so trust nothing across 135 columns. Our work ends 294C on p150, shared with 7771's head at 293D: translate only 7769's TEI text |

Scan `raw/scans/pl064/pl064.pdf` (no text layer: read the images). Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`
and third copy (first printing) `raw/scans/pl064-w3/`: calibrate at the corners for your range before use. E11 as in C1.
⚠ TEI `pbMonotonic: false` for 7769 (545 page breaks): stint 1 checks the column sequence at chunking and reports any anchor out of order
(book heads produce descents: confirm each at the plate; a TEI anchor fault is a patch with the plate behind it, never a silent fix).
Scratch: `/private/tmp/claude-501/s/449005677541/scratchpad/c13-<stint>/`. Never `~/patrologia/scratchpad/`.

## Glossary
- **Inheritance.** Stint 1 reads EVERY existing Tier C glossary: `src/english/{7784,7772,7781,7773,7788,7789,7787,7774,7777,7775,7771,7778}/cruces.md`
  and adopts their renderings; departures stated with the reason. **7789 and 7777 (the Porphyry commentaries) and 7771 (*De int.* ed. minor)
  are the closest kin.** C13's glossary is whole-work and explicit for the *Categories* vocabulary: *praedicamentum, categoria, aequivoca,
  univoca, denominativa, substantia (prima / secunda), accidens, in subjecto / de subjecto, genus, species, differentia, quantitas (continua /
  discreta), ad aliquid / relativa, qualitas (habitus, dispositio, potentia naturalis, passio, figura / forma), facere, pati, situs, ubi,
  quando, habere, opposita (relativa, contraria, privatio et habitus, affirmatio et negatio), prius / simul, motus (generatio, corruptio,
  augmentum, diminutio, alteratio, secundum locum mutatio), significare / significatio, vox, res, intellectus*. For each: one English
  rendering, with the first column where it occurs. Already ruled tier-wide: *ad aliquid* "towards something" (7778 stint 7; state how the
  category name is handled), *colligere* "to infer" where it concludes, *subalternus* "subaltern", *intelligentia* "intelligence" /
  *intellectus* "understanding", *consecutio* "sequel" / *consequentia* "consequence".
- ***placitum***: log every site (running list in cruces) as C12 did; render "at / according to pleasure" unless the sense is otherwise, and say so.

## Additions for C13
- **Aristotle in Boethius's Latin.** The lemmata are Boethius's own translation of the *Categories*: translate the Latin as Latin; no
  English Aristotle; no correcting toward the Greek. Show how Migne sets the lemmata and keep that setting in the English.
- **Books.** Migne prints four books: keep the book heads, any prooemium and any dedication as printed.
- **The *hoc esse A quod B* ruling** (tier brief) applies from the first chunk.
- **Greek:** C1 Greek rule. Read every printed Greek word at the plate (our copy is 1-bit and fills accents: read accents on w2).
- **Figures:** inventory every figure/table across ALL pages in stint 1 BEFORE chunking (A8 machinery).
- **Stints.** Each ≈3,000–3,500 Latin words at chunk boundaries; stint 1 also does paragraphs, notes, Greek, figures, anchor check,
  chunking, page-map calibration and the glossary. **Every page the work spans is opened at the plate by the stint that translates it**:
  text collated AND every foot note read, one visit per page. Each later stint reads the glossary, conventions and ALL earlier stints'
  cruces first, writes `data/briefs/7769-PLATE-READS-<letter>.json` with the next letter, appends to `cruces.md` under "Stint N (chunks …)".
  **Record every page you collate word by word as its own `"depth": "full"` read** (one entry per page, `page`, `from`, `to`), even if
  stint 1 already logged that page as `"read"`. The last stint passes `verify-english 7769`.
- **`data/plate-notes/coverage.json`:** stint 1 backs it up to scratch before chunking and restores it after (`chunk-work.mjs` rewrites it
  even with `--out`). The orchestrator writes coverage.
- Do not commit. The orchestrator commits after each stint.

## Report (exact, short): as C1, plus the stint's chunk range, chunks remaining, and for stint 1 the chunk table with word counts and
columns, the calibrated page map (with any break), where 7769 begins and ends on the plate, the figure inventory and notes found.
