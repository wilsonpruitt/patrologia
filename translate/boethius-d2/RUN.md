# D2 7746 *De arithmetica* (PL 63.1079A–1167A, 28,432 words): run record
Wilson 2026-12-23: "Yes and opus go" (≈4M; *18 [read 81]* for misprinted numbers accepted). Brief `data/briefs/BOETHIUS-D2-BRIEF.md`. One stint at a time; the orchestrator commits. Ends at a LOCAL build with a DRAFT About; deploy gets its own OK.

## Machinery (orchestrator, 2026-12-23)
- `fNN.en.html`: optional English twin of a table, shown in the English column (`build-work-page.mjs`); preflight 6b requires same rows, cells and numerals. Pages of 7764, 7781, 7745 byte-identical to the old builder's.
- `scripts/check-arith-tables.py 7746` with `data/plate-figures/7746.rules.tsv` (`id row rule source`). Misprint mark in a cell: `18 <span class="fig-read">[read 81]</span>`. Self-tested.

## Stints
| stint | chunks | words | markers | notes |
|---|---|---|---|---|
| 1 | setup + 0000 (1079A–1080C) | 564 | cj 1080B *in errato*→*inerrato* (reverses the sense; two words in both printings) | All 45 pages, both printings: 124 rows (74 tables, 50 diagrams), all traced and viewed, 0 skipped; 1,043 table numbers checked, 5 marked misprints (1112C, 1116A ×2, 1116D ×2) + 2 in diagrams (1126D, 1091B rosette), each wrong in both printings; 129 TEI patches (33 lost letters, 4 column marks, 92 paragraph splits so each table stands at its words); foot notes a checked zero; 32 chunks stamped; 8 tiny words of the rosette unreadable; ≈691K. Orchestrator re-ran the checks and saw f03, f43, f62, f110 and the 1116A table |
| 2 | 0001–0003 (1079C–1087D, I.1–9) | 3,036 | none | 5 pages on 208 + witness; every stated sum holds; witness-only slips 1086D 33, 1087D 46; P38 *quodlibet* 1082B, P39 *ea ipsa musica* 1082C pending (by hand, no re-stamp); 22 glossary rows; ≈299K |
| 3 | 0004–0007 (1087D–1096A, I.10–17) | 3,441 | none | 5 pages on 208 + witness; every sum holds in the base; f03 rosette tested number by number (6272 = 28×224 confirmed; two squares not drawn: crux); witness-only slips 1092A 40, 1094D 13; P40 *a superioribus* 1090D pending; sieve worked skip by skip; *intermitto* "omit" → f92, f93 captions; ≈210K |
| 4 | 0008–0010 (1096A–1103A, I.18–25) | 2,949 | none | 5 pages on 208 + witness; all part-lists and subtractions hold; 1101A 6 (witness 7); f04, f05 right; no patch (next P41); 1100C *sub propositione* and 1097B *8 vel 9* crux only; 20 glossary rows; ≈257K |
| 5 | 0011–0014 (1103B–1114A, I.26–32, end of Book I) | 3,229 | none | 6 pages on 208 + witness; f06–f33 all right, f27 81 confirmed; all 13 uses of the three precepts worked; witness-only slips 1103C 8, 1108B clause lost, 1111B 4, f22 16; no patch (next P41); 14 glossary rows; ≈303K |
| 6 | 0015–0016 (1113B–1121B, II.1–4) | 2,431 | none | 5 pages on 208 + witness, no numeral differs in the prose; f34–f47 right; the text disproves all four marked misprints of f38/f40; Greek 1115A = TEI in both, read at 600 dpi; P41 *sesquiquartus* 1118C, P42 *sescupli* 1118D pending (⚠ f47's `anchor_words` in the tsv change with P42); 1114B, 1113C crux only; 13 glossary rows; ≈253K |
| 7 | 0017–0019 (1121B–1132C, II.5–24) | 3,167 | cj 1124C *quinarium*→*ternarium* (both printings; 1+5 is no square, 1+3 stated) | 6 pages on 208 + witness; five generation series worked two terms on; f48–f70 placed and right; dots miscounted by the engraver in f51, f56, f62, f63 (crux only: the numbers are right); 1128D 16 (witness 19), f69 81 (base 83); P43 comma 1130D pending; 15 glossary rows; ≈291K |
| 8 | 0020–0022 (1132D–1139D, II.25–32) | 2,677 | cj 1139B *hic*→*illic* (orchestrator: as printed the infinite falls to the odd, polarity by effect; both printings) | 5 pages on 208 + witness, no numeral differs; powers of 5 and 6 worked; f71–f77 right; P44 comma 1135A head, P45 stop 1137B head, P46 *formantur* 1139A pending; solids table in the cruces; stops mended 1134D, 1136D ×2, 1139C; 17 glossary rows; ≈352K |
| 9 | 0023–0025 (1139D–1150A, II.33–43) | 3,200 | cj 1147C *has simul inferret*→*has non simul inferret* (POLARITY, by Boethius's own rule at 1082B–C; both printings); cj 1146B *si*→*sic* (orchestrator: does not construe) | 6 pages on 208 + witness, no prose numeral differs; f78–f95 right, f93's second arc ends at 7 (crux); f86.en label "set alternately"; P47 *quoque* 1142B, P48 point 1143C, P49 *complacitum* 1146D pending; 1142D *vel* crux only; 15 glossary rows; ≈283K |
| 10 | 0026–0028 (1150B–1159B, II.44–49) | 2,623 | none | 6 pages on 208 + witness, no prose numeral differs; every property, product and symphony worked; f96–f112 right; f99 trace (witness) shows 156 beside the table's 256: crux; P50 *mutuatur* 1153C, P51 *quadrupla* 1158B pending; 12 glossary rows; ≈295K |
| 11 | 0029–0031 (1159C–1167A, II.50–54, end) | 2,332 | cj 1161A *5, 9, 4, 5*→*5, 9, 45*; cj 1161A *reperiri*→*reperire*; cj 1165B *esse*→*ipse* (each in both printings) | 5 pages on 208 + witness; the seven further means worked, every difference clause checked for direction; f113–f124 right; no *explicit* on the page; closing pass: captions uniform, 28 sentences cut by a stop joined in 0000–0019 (table in cruces), non-uniform terms listed; P52 *permutarique* 1159D; ≈401K |

Stint table: 2 = 0001–0003 · 3 = 0004–0007 · 4 = 0008–0010 · 5 = 0011–0014 · 6 = 0015–0016 · 7 = 0017–0019 · 8 = 0020–0022 · 9 = 0023–0025 · 10 = 0026–0028 · 11 = 0029–0031.

## Orchestrator rulings
- 2026-12-23 Misprinted numbers: RULED, see the brief.
- 2026-12-23 *thou* for every second person singular, the generic learner included: Pattern 17, as 7770 and 7747. 7745/7764's "you" is older and is not a precedent here.
- 2026-12-23 *parte altera longior* "longer on one side" STANDS; the *alter* play (1135B) goes in a crux and, at that one place, a short `[ed:]`-free wording that keeps "other" for *alterum/alteritas*.
- 2026-12-23 CONFIRMED: oddly even; leader / companion; fore-longer; of the same / of the other nature; in act and in work; epogdous; curtailed pyramid; *potestas* power, *potentia* potency (the tier's logic ruling; D1's levelling was for the *Consolatio* only).
- 2026-12-23 1080B *facilis venire locus*: it construes, crux only.
- 2026-12-23 f106 (1157A), f118 (1164A): crux only, no mark (no single number provably wrong).
- 2026-12-23 A number in running prose wrong in BOTH printings and disproved by the text's own sum gets `[cj:]` (1124C *quinarium*→*ternarium*, 1161A *5, 9, 4, 5*→*5, 9, 45*: the stint that reaches each confirms at both plates).
- ⛔ `pl063.pdf` is (col+7)/2 to p. 582, (col+11)/2 from p. 585 (1159 on); p. 583 repeats 1155/1156, p. 584 is damaged.
- 2026-12-23 1084A *quilibet latus par numerus*: construes, crux only (*datus* wanted). No marker.
- 2026-12-23 1097B *ut 8 vel 9*: crux only. 9 is truly diminished, so the text does not disprove it; 7745's "8, or 14" is cited there.
- 2026-12-23 *ratio* beside *proportio* (1102C): "account" STANDS; "ratio" stays barred.
- 2026-12-23 1112A *paribus multiplicatis* "the equals multiplied": ACCEPTED, no marker (*par* "equal" is a sense of the word, and the chapter starts from *termini aequales*).
- 2026-12-23 1115A *ἐννοιόφατον*: printed so in both, carried verbatim, crux only; no page note, since we cannot say what it should be.
- 2026-12-23 1113C (four bodies, three named) and 1114B (the sesquiquartan's reduction): crux only, both construe.
- 2026-12-23 1123A *primi anguli* (*trianguli* wanted): crux only.
- 2026-12-23 AT THE FOLD: correct stint 1's notes on f62 (15 dots in the base, 14 in pl063, the copy traced) and f63 (15 is right, only 28 is wrong), cruces §3 and the tsv (seen by the orchestrator in the f62 trace: 14).
- 2026-12-23 AT THE FIX STAGE: 1118A stop inside the clause (*qui ad 18. Subduplus est*, both printings): the English must read as one sentence, crux keeps the plate's stop; same for any other sentence cut by a printed stop.
- 2026-12-23 1139C *totius modi substantiae* (*mundi* wanted): a real word that construes, crux only, as *latus* 1084A.
- 2026-12-23 1135B "[that is, on the *other*]": ACCEPTED, once only.
- 2026-12-23 1142D *vel* for *et*: crux only (construes, the number is right). 1147C `[cj:]` STANDS.
- 2026-12-23 f99: trace LEFT (neither printing is clean: 156 in one, 1638 in the other); the table has both numbers right; crux explains.
- 2026-12-23 The `[cj:]` on *reperiri* and *esse* STAND (neither construes).
- 2026-12-23 AT THE FIX STAGE: the slips of stint 11's table are conformed to §0; the cut sentences after 0019 (0024 p14 s23, 0026 p2 s3–4, 0027 p2 s2, 0028 p7 s1) are joined too.

## After the stints (2026-12-23)
- FOLDED by the orchestrator: P38–P52 (144 patches, audit clean; the paragraph splits relabelled "Split 1–92" to free the numbers); f47 anchor *sescupli*; f62, f63 notes. Regeneration from TEI + patches + figures: 32/32 bodies identical.
- Blind read: 2 Opus readers (A 0000–0015, B 0016–0031), brief `data/briefs/7746-BLIND-READ-BRIEF.md`.
- Blind read DONE (A 0–15 ≈248K, B 16–31 ≈263K): 21 findings, 0 negation, 0 crossed terms; 12 of ours fixed by the orchestrator, `[cj:]` added 1142D *vel*; slips of stint 11 conformed; dispositions in cruces "After the blind read"; data/polarity/7746.json.
- Plate reads merged (99); plate-gate OK; index, RECENT line, DRAFT About; preflight now ignores `*.rules.tsv`.
- **Built locally**: /pl/63/de-arithmetica/, **preflight 13/13**; f02, f03, f06, f38, f62, f80, f86, f120 seen rendered in both columns. f06 now carries the diagonal x's.
- Burn: **≈4.15M** all in (stints 3.64 + blind read 0.51), orchestrator apart, against ≈4M estimated.
- ✅ Wilson "Approve all". **LIVE 2026-12-23** (dpl_5s99fmUyhjRikddq9ECBHsavhoZr), englishState ours on work 2753; live page byte-identical to the build. D2 CLOSED.
- Stint burn: stints ≈3.64M (691+299+210+257+303+253+291+352+283+295+401K).
