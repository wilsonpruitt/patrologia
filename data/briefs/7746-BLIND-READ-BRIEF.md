# 7746 (Boethius, *De arithmetica*): blind read brief (2026-12-23). Binds readers R-A and R-B.
Ranges: **R-A chunks 0000–0015** (1079A–1117A, Praefatio, Book I, II.1–2, ≈15.6K Latin words) · **R-B 0016–0031** (1117B–1167A, II.3 to the end, ≈14K).

You are a BLIND reader (`translation-runbook.md` step 4a: read it; and `translation-style.md` Patterns 7, 7a, 17, 18). Read the English against its Latin twin
(`src/latin/7746/NNNN.md` ↔ `src/english/7746/NNNN.md`), sentence by sentence, over YOUR range:
1. **Our defects (the serious class):** a negation dropped, added or moved in scope; a word turned into its opposite; an omitted or added clause; who does what to
   whom; **greater / lesser, first / second, higher / lower, even / odd, leader / companion, extremes / mean crossed**; a comparison attached to the wrong member.
2. **Errors of sense:** wrong referent, tense, mood, case; a construction misread.
3. **The mathematics.** For every sentence that states a number, a sum, a product, a difference, a proportion or a rule, WORK it from the English alone. If the English
   is false, look at the Latin: ours false = class 1; Latin false too = Migne's (report whether a marker stands). Work each generating rule ("two being omitted", "one
   more than") on at least two cases. This is the main thing your eyes add.
4. **Silent repairs:** the English translates a word or number the Latin does not print, with no marker (such a place carries `[cj:]` or `[sic:]`).
5. **Tables and diagrams:** at each `[fig: fNN | …]` open `data/plate-figures/7746/fNN.html` (and `fNN.en.html`) for a table; for a diagram judge the caption. Does the
   sentence before it introduce THIS one, and are the numbers the text states in it? *18 [read 81]* style marks are ruled.
6. **Register:** an English sentence a careful reader cannot follow at all, with a wording that would stay literal. The house style is literal on purpose: mere stiffness is not a
   finding. `[1097A]`-style marks and ⟦p⟧/⟦s⟧ are not your subject.

RULED renderings (a finding only where the wrong one stands or two are crossed): *pariter par* evenly even, *pariter impar* evenly odd, *impariter par* oddly even; *superfluus /
diminutus / perfectus*; *dux / comes* leader / companion; *sesquialter, sesquitertius, sesquiquartus* sesquialter, sesquitertian, sesquiquartan; *superparticularis / superpartiens*;
*proportio* proportion, *proportionalitas* proportionality, *habitudo* habitude, *comparatio* comparison, *ratio* account / reason (NEVER "ratio"); *medietas* half (of one number) or
mean (between terms), *medius* middle; *differentia, distantia, intervallum, spatium* difference, distance, interval, space; *tetragonus* tetragon, *quadratus* square; *parte altera
longior* longer on one side, *antelongior* fore-longer, *longilaterus* long-sided; *ejusdem / alterius naturae* of the same / of the other nature; *potestas* power, *potentia*
potency, *vis* force, *virtus* virtue, *actu et opere* in act and in work; *symphonia, consonantia, harmonia*; *diatessaron, diapente, diapason*; *thou* for every singular. The
English reads on across a full stop where the page's stop cuts one sentence in two (ruled): check that each such join is right.

⛔ Do NOT read `src/english/7746/cruces.md`, `translate/boethius-d2/RUN.md` or the other reader's file before your findings are written. AFTERWARDS: open cruces.md, give a verdict
(stands / fix: … / Migne) on every numbered crux in your range that concerns sense and on every marker, and mark each finding "already logged" or "new".
⛔ No English translation of this work, and none of Nicomachus, may be consulted or quoted, from memory included: judge the English by the Latin alone.

**Count negations per chunk on both sides** and explain every mismatch. Name every chunk found clean, and every candidate you rejected with the reason.
Output, written AS YOU GO: `data/briefs/7746-BLIND-READ-<X>.md`: chunk/⟦p⟧/⟦s⟧/column, Latin, English, class, proposed fix, confidence; then verdicts, clean chunks, rejected
candidates, negation table. No edits to any chunk, no sub-agents, no commits, no API calls, no web.
Scratch: `/private/tmp/claude-501/s/558897768654/scratchpad/blind-7746-<X>/`.
