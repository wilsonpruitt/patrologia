# Brief: Boethius Tier C, C14 *In librum De interpretatione, editio secunda / maior* (text 7770, work 2777), PL 64.393–640A
Wilson 2026-12-22: "Keep going with c14" (go, ≈9–12M; Opus per runbook model policy, as every tier C run).

Same pipeline as C1–C13. Read, in order: `data/briefs/BOETHIUS-TIER-C-BRIEF.md` (the tier brief: ALL of it applies, including
"Additions for this tier" and "Orchestrator rulings during the run"), `data/briefs/BOETHIUS-TIER-C8-C10-BRIEF.md` ("Additions for
C8–C10"), `data/briefs/BOETHIUS-C1-BRIEF.md` (the template: paragraph procedure, Greek rule, stint structure, Do NOT list, Report),
`data/briefs/BOETHIUS-C11-BRIEF.md` (C11 = the editio prima of THIS book: its glossary is the glossary of record for C14),
`data/briefs/BOETHIUS-C13-BRIEF.md` (the stint rules as last run) and the **"Orchestrator rulings" of `translate/boethius-c12/RUN.md`
AND `translate/boethius-c13/RUN.md`** (they bind here too, as tier rulings: the FIRST PRINTING is the base text, E11 where it is a
non-word; names in established English form; cited single words in quotation marks; worn-mark rule as extended; the construe test does
not govern a dropped or doubled negative; the paraphrase-against-its-own-lemma `[cj:]` class and its limits; `non omnino` by sense, each
site logged; standing fold-after-the-stints rule for pending patches). Where they say 7784/7771/7778/7769, read 7770.

| text idno | work | PL col. | words | stints (≈) | first-printing PDF pages |
|---|---|---|---|---|---|
| 7770 | In De interpretatione, ed. maior (Migne's running head to be read: *EDITIO SECUNDA*?) | 64.393–640A | 108,131 | 32–34 | **(col + 11)/2 expected** (C11 7771: p199 = 387/388, p201 = 391/392) → begins p202 (393/394), ends ≈p325 (639/640). **Calibrate at the corners on every page**: C11's map drifted by two pages inside its range (a repeated photograph), so trust nothing across 248 columns. C11 7771 ends 392D, so 7770 should open at the head of col. 393: confirm, and report whether 640A is shared with the next work (translate only 7770's TEI text) |

Scan `raw/scans/pl064/pl064.pdf` (no text layer: read the images). Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`
and third copy (first printing) `raw/scans/pl064-w3/`: calibrate at the corners for your range before use (C13 found w2 changes formula
mid-volume and LACKS leaves: when a leaf is missing, use w3). E11 as in C1.
⚠ TEI `pbMonotonic: false` for 7770 (1,012 page breaks): stint 1 checks the column sequence at chunking and reports every anchor out of
order (book heads produce descents: confirm each at the plate; a TEI anchor fault is a patch with the plate behind it, never a silent fix).
Scratch: `/private/tmp/claude-501/s/558897768654/scratchpad/c14-<stint>/` (stint 1 → `c14-1/`, …). Never `~/patrologia/scratchpad/`.

## Glossary
- **Inheritance.** Stint 1 reads EVERY existing Tier C glossary: `src/english/{7784,7772,7781,7773,7788,7789,7787,7774,7777,7775,7771,7778,7769}/cruces.md`
  and adopts their renderings; departures stated with the reason. **7771 (*De int.* ed. prima) is the glossary of record**: the same
  lemmata, the same vocabulary, the same author two years on. Where 7771 and a later work (7778, 7769) disagree, follow 7771 for the
  *De interpretatione* vocabulary and say so; follow the later work's ORCHESTRATOR RULING where one exists (e.g. *praedicamentum*
  "predicament" vs *categoria* "category"; *intelligentia* "intelligence" / *intellectus* "understanding").
  C14's glossary is whole-work and explicit; at minimum: *vox, nomen, verbum, oratio, enuntiatio / enuntiativa oratio, propositio,
  affirmatio, negatio, contradictio, contrarium, passiones animae, intellectus, intelligentia, significare / significatio, nota,
  ad placitum / secundum placitum, nomen infinitum / verbum infinitum, casus nominis / verbi, indefinitum, verum / falsum, necessarium,
  possibile, contingens, utrumlibet, futurum, quantitas / qualitas* (of propositions), *universaliter / universalis, determinatum /
  indeterminatum, simpliciter, secundum aliquid, praedicatum, subjectum, consequentia / consecutio, colligere, subalternus*. For each:
  one English rendering, with the first column where it occurs.
- ***placitum* / *ad placitum*:** THE term of this book. Follow 7771's rendering, and **log EVERY site** in a running list in cruces
  (column, phrase, rendering, sense). Wilson's tier ruling on *placitum* ("pleasure" 7771/7787 vs "convention" 7784, "agreement" 7774)
  is still OPEN: the list exists so that a ruling, when it comes, is applied mechanically. Do not switch renderings mid-work on your own.
- ***animus*:** ⚑ RULED 2026-12-22, see the tier brief. (Was: log every site with its rendering; tier split pending: "mind" 7769 vs "spirit" 7775/7778).

## Additions for C14
- **Aristotle in Boethius's Latin.** The lemmata are Boethius's own translation of *De interpretatione*: translate the Latin as Latin; no
  English Aristotle; no correcting toward the Greek. Show how Migne sets the lemmata and keep that setting in the English. Where a lemma
  here differs from the same lemma as printed in 7771, translate what THIS work prints and log the difference in cruces (it is data for
  the print edition's Greek comparison, `translate/BOETHIUS-QUEUE.md` "Print edition"); never harmonize.
- **Books and prooemia.** Migne prints six books. Keep every book head, prooemium and dedication as printed (the opening of Book II
  carries Boethius's programme for translating Aristotle and Plato: translate it as printed, no commentary of ours).
- **Modern English translations of this commentary exist and are in copyright** (Zelzer rules): never consult, quote or echo them.
- **The *hoc esse A quod B* ruling** (tier brief) applies from the first chunk.
- **Greek:** C1 Greek rule. This commentary cites Greek commentators (Porphyry, Alexander, Aspasius, Herminus, Syrianus) and Greek terms:
  read every printed Greek word at the plate (our copy is 1-bit and fills accents: read accents on w2/w3). Names in established English form.
- **Figures:** inventory every figure/table across ALL pages in stint 1 BEFORE chunking (A8 machinery). Letter schemes in running text are text.
- **Stints.** Each ≈3,000–3,500 Latin words at chunk boundaries; stint 1 also does paragraphs, notes, Greek, figures, anchor check,
  chunking, page-map calibration and the glossary, so it translates less. **Every page the work spans is opened at the plate by the stint
  that translates it** (CLAUDE.md exhaustiveness rule): text collated AND every foot note read (numbered, asterisk and letter layers),
  one visit per page. Each later stint reads the glossary, conventions and ALL earlier stints' cruces first, writes
  `data/briefs/7770-PLATE-READS-<letter>.json` with the next letter, appends to `cruces.md` under "Stint N (chunks …)".
  **Record every page you collate word by word as its own `"depth": "full"` read** (one entry per page, `page`, `from`, `to`), even if
  stint 1 already logged that page as `"read"`. The last stint passes `verify-english 7770`.
- **TEI patches:** record pending patches in cruces with the plate behind them (P-numbers continue across stints); the orchestrator folds
  them after the stints (standing rule). Stint 1 may apply patches BEFORE chunking, as C13's stint 1 did.
- **`data/plate-notes/coverage.json`:** stint 1 backs it up to scratch before chunking and restores it after (`chunk-work.mjs` rewrites it
  even with `--out`). The orchestrator writes coverage.
- C15+ / D-tier are NOT approved: do not touch them. Do not commit. The orchestrator commits after each stint.

## Report (exact, short): as C1, plus the stint's chunk range, chunks remaining, words translated, pending patches (with P-numbers),
new `[cj:]`/`[sic:]`/`[d:]`, what is owed to the next stint (the rest of a page, a figure), and for stint 1 the chunk table with word
counts and columns, the calibrated page map (with any break, for all three copies), where 7770 begins and ends on the plate, every
anchor descent and its plate verdict, the figure inventory and notes found.
