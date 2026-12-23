# Brief: Boethius Tier C, C2–C7 (the logical works), PL 64 — Wilson 2026-12-03: "Let's do C1-7 tonight" (Opus)

C1 *De divisione* has its own brief (`BOETHIUS-C1-BRIEF.md`) and is the pattern. Every work below runs the C1/A7 pipeline in
SEQUENTIAL STINTS of ≈3,000–3,500 Latin words (at chunk boundaries), plus one blind read per work. **At most three works run at once**
(CLAUDE.md rule 5: a multi-million run is throttled to three). Read, in order: `data/briefs/BOETHIUS-C1-BRIEF.md` (your template: its
paragraph-break procedure, Greek rule, stint structure, Do NOT list and Report all apply, with your work's idno in place of 7784), the
files it names (A7 brief, CLAUDE.md sections, runbook, style, anchor pair), and `src/english/7784/cruces.md` once it exists (C1's
glossary). Exceptions and additions are written here.

| # | text idno | work | PL col. | words | stints (≈) | first-printing PDF pages (calibrated 2026-12-03 at the corners) |
|---|---|---|---|---|---|---|
| C2 | 7772 | Interpretatio Elenchorum sophisticorum | 64.1007C–1040D | 13,753 | 4 | **(col + 15)/2**: p509 = 1003/1004, p525 = 1035/1036 → pp. 511–528 |
| C3 | 7781 | De differentiis topicis | 64.1173B–1216D | 17,434 | 5 | **(col + 15)/2**: p592 = 1169/1170, p613 = 1211/1212 → pp. 594–615 |
| C4 | 7773 | Interpretatio Posteriorum analyticorum | 64.711C–762B | 22,461 | 7 | **(col + 11)/2**: p361 = 711/712, p386 = 761/762 → pp. 361–386 |
| C5 | 7788 | De syllogismo hypothetico | 64.831B–876C | 22,755 | 7 | **(col + 11)/2**: p421 = 831/832, p443 = 875/876 → pp. 421–(≈)432 in our scan, then cols 859–876C from the THIRD COPY (see below) |
| C6 | 7789 | Dialogi in Porphyrium (In Isagogen ed. prima) | 64.9A–70D | 25,849 | 8 | **DRIFTS**: p10 = 11/12 (col + 9)/2, p40 = 73/74 (col + 7)/2 → ≈ pp. 9–39; find the break |
| C7 | 7787 | De syllogismo categorico | 64.761C–832A | 27,044 | 8 | **(col + 11)/2**: p386 = 761/762 (C4 ends above it), p421 = 831/832 → pp. 386–421 |

⛔ **OUR SCAN LACKS COLS 859–878** (found by C1 stint 1, 2026-12-03): `pl064.pdf` p443 = 855/856, p444 = 857/858, p445 = 879/880.
The orchestrator's p443 = 875/876 above was a misread. **C5's last columns (859–876C) are not in our scan**: use the THIRD COPY
`raw/scans/pl064-w3/pl64-w3.pdf` (archive.org `PatrologiaLatina`, a Google scan of the FIRST printing; page = (col + 13)/2 at
875–878: calibrate at the corners for 859 onward). The second printing clips the left margin of col 877 on its p434.
Scan `raw/scans/pl064/pl064.pdf`; second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (page = (col − 9)/2 at 875,
(col − 13)/2 at 1217–1338: calibrate at the corners for your range before use). **Read the printed corners of every page anyway.**
E11 as in C1. Scratch `/private/tmp/claude-501/s/926854119007/scratchpad/c<N>-<stint>/`.

## Additions for this tier
- **Shared pages.** C4/C7 share p386, C5/C1 share p443, and so on: translate only your TEI work; a foot note keyed into the
  neighbour is not yours. Say where your work begins and ends on the page.
- **Glossary.** The logical vocabulary is shared across C1–C7 (*propositio, enuntiatio, syllogismus, praedicatum/praedicatio,
  subiectum, terminus, conditionalis, hypotheticus, categoricus, consequentia, locus, maxima propositio, differentia, argumentum,
  argumentatio, elenchus, demonstratio, scientia, principium, medium, genus/species/differentia/proprium/accidens*, the figure
  and mood names). Stint 1 of each work reads `src/english/7784/cruces.md` and every other `src/english/77NN/cruces.md` of this tier
  that exists when it begins, and adopts their renderings; where none exists yet it writes its own, and the orchestrator reconciles
  before stint 2 (a term rendered two ways across the tier is a defect the orchestrator fixes).
- **Aristotle in Boethius's Latin (C2, C4).** These are Boethius's TRANSLATIONS of Aristotle. Translate the Latin in front of you,
  as Latin; do not read, follow or quote any English Aristotle, and do not "correct" Boethius toward the Greek. Greek words printed
  on the page follow the C1 rule. Migne's chapter heads (*CAPUT …*) are kept as printed.
- **Figures and tables** (squares of opposition, syllogism schemes, tables of moods: likely in C5, C7, possibly C3/C4). Use the A8
  figure machinery exactly as `data/briefs/BOETHIUS-A8-BRIEF.md` (sections 0.x spec and Stage 1 "Every figure and every table") lays
  it out: stint 1 inventories every figure/table across ALL the work's pages first, writes `data/plate-figures/<idno>.tsv`, runs
  `python3 scripts/trace-figure.py <idno> fNN`, views each SVG, transcribes tables to `fNN.html` at the plate (both printings),
  then chunks (the injector refuses stamped chunks: figures BEFORE `mark-sentences`). Letter schemes in running text (*si est a,
  est b*) are text, not figures.
- **Paragraphs.** If the TEI runs Migne's paragraphs together, stint 1 restores them as TEI patches before chunking (C1/A7 procedure).
- Plate reads to `data/briefs/<idno>-PLATE-READS-<a|b|c…>.json`. **Do NOT touch `data/plate-notes/coverage.json`** (three works run at
  once): report notes recovered/placed; the orchestrator writes coverage.
- Later stints may NOT re-chunk or re-stamp; a late TEI fault → crux + `data/briefs/<idno>-PENDING-TEI-PATCHES.md`. The last stint
  passes `verify-english <idno>`.

## Estimate (A7 measured ≈105K per 1,000 words multi-stint, incl. blind read; up to ≈120K with figures)
C1 0.75M · C2 ≈1.5M · C3 ≈1.9M · C4 ≈2.5M · C5 ≈2.6M · C6 ≈2.8M · C7 ≈3.0M → **≈ 15M for C1–C7** (range 14–17M).

## Orchestrator rulings during the run
- 2026-12-04 **Migne's inline square brackets** (an editor's *[forte …]* etc. inside the text): TRANSLATED, kept in square brackets, as
  7773 does ("[perhaps: they are pronounced]"). 7781 carries them untranslated: reconcile 7781 to this rule before it ships.
- 2026-12-04 **Line-break and column-break word divisions** with no hyphen (*in | aequimoda*): joined where only the one word construes
  (7788 859B, 863B, 864A).
- 2026-12-04 **The idiom *hoc/id esse A quod B*** means "what is B is A" (the subject sits in the *quod* clause): render it subject-first,
  "what is B is A". C6's blind read found three inversions of ours from the English cleft "that is A which is B".
- 2026-12-04 **Wilson's rulings on the owed decisions:** (1) C7's 14 logged printed reversals take `[cj:]`, as C5/C6 (C2 1024A/1026C and
  C4's other logged reversals NOT yet ruled); (2) doubled negatives stay literal, with `[cj:]` where the English flips the sense (7773 726A);
  (3) 7772 1032B *negando non esse* literal + `[cj:]`; (4) line-break joins confirmed; (5) 7784 s316 "gender" kept as the one exception;
  (6) 7781 *ab effectibus* / *ab effectis* both "from effects".

## Tier rulings, Wilson 2026-12-22
- ***placitum*:** *secundum placitum* "according to pleasure", *ad placitum* "at pleasure" across the tier (7770, 7771, 7787; 7784 conformed from "by convention"). Other senses stand: 7774 *ad placitum concessi* "by agreement", 7769 198D "tenet".
- ***animus*:** "mind". "Spirit" only for courage or temper (7775 0006 *magnum animum*, 7782 s236) or where *mens* "mind" stands beside it (7769 251D, 7778 1100A, 7782 s250–s251). *anima* is "soul". Changed: 7775 0004 s27, 7782 s246, 7789 0000 s53.
- **About pages:** never say a page "was read against" another copy unless every page was. Ours is read in full; the other copies are consulted where a reading is in doubt.
