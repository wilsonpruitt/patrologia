# Brief: Boethius Tier D, D2 *De arithmetica libri duo* (text 7746, work 2753), PL 63.1079A–1167A

Written 2026-12-23 (Opus orchestrator) after all 45 pages were opened and every table and diagram counted. ⬜ **NOT STARTED: needs Wilson's
"which model, and go" and the ruling in "Misprinted numbers" below.** 28,432 words (TEI count), 32 chunks (dry chunk, 29,567 words with heads,
344 column marks). Praefatio, Book I (32 chapters), Book II (54 chapters). Prose throughout; 1,135 numerals in the running text; one Greek phrase
(1115B *ἐννοιόφατον θεώρημα*, sic, ⬜ stint 2 reads it). No foot notes of any kind were seen on the 45 pages (orchestrator, 150 dpi, one printing):
stint 1 confirms it page by page and only then sets `coverage.json`.

## What the TEI lacks: 127 tables and diagrams (orchestrator's count, 208 printing, 150 dpi)
**The TEI drops every one of them and leaves a blank line.** The text points at them constantly (*ut est descriptio*, *hoc modo*), so the work is unreadable
without them. Count = 76 tables + 51 diagrams, one row per block as it stands in the flow; stint 1's inventory at 400 dpi is the authority and may
split or join a few (allow ±8).

| cols | tables | diagrams |
|---|---|---|
| 1090–1091 | 2 | 1 (the hand-lettered *latitudo/longitudo* rosette: the hardest item in the work) |
| 1102–1109 | 10 (incl. the 10×10 square, full width, 1103–1104) | – |
| 1111–1112 | 16 (three-term strips) | – |
| 1113–1114 | 8 | – |
| 1116 | 3 (stepped triangles, *Latitudo / Angularis*) | – |
| 1117–1119 | – | 7 (arcs over a three-term bar) |
| 1121–1127 | 10 | 7 (figurate numbers as dots and strokes) |
| 1129–1132 | 5 | 2 (pyramids; lettered) |
| 1133–1137 | 6 | – |
| 1140–1145 | 9 | 5 |
| 1148–1152 | 5 | 7 |
| 1154–1158 | 1 | 11 |
| 1160–1167 | 1 (the ten means, 1164D) | 11 |

The last diagram (*Consonantiae musicae*) stands at the head of col. 1168, above the title of *De musica*: it belongs to THIS work.

## Machinery
`data/plate-figures/7746.tsv` + `scripts/trace-figure.py` + `inject-plate-figures.mjs`, spec `data/briefs/BOETHIUS-A8-BRIEF.md` (read "STAGE 0 — BUILT").
A diagram = traced vector + caption holding every letter, numeral and word in it. A table = `fNN.html`, trace beside it. **Order is load-bearing:
all rows in, then `chunk-work.mjs`, then `mark-sentences.mjs`, ONCE, before a word is translated.**
Two additions, made by the orchestrator before stint 1, with the A8 regression test (pages of 7764, 7781 and one work without figures byte-identical):
1. **English tables.** Today one `fNN.html` is shown in both columns, so a Latin label stays Latin in the English. Add optional `fNN.en.html`, used in the
   English column when present. Needed for the dozen or so tables with words (*Longitudo, Tetragoni, Parte altera longiores, Differentiae duplae,
   Pentagoni*, the ten means); number-only tables need no twin. The twin must have the same cells in the same order: preflight checks it.
2. **`scripts/check-arith-tables.py`.** Nearly every table follows a rule the text states. Give each table row in the tsv its rule and compute it; the script prints
   every cell where the plate and the rule differ. This proves our transcription and finds Migne's misprints in one step. It never changes a cell.

## The copies
- **Base text = the 208 printing** (`raw/scans/pl063-w2/patrologiaecurs208unkngoog.pdf`, **PDF page = (col + 7)/2**, corners seen on all of pp. 543–587).
  Our TEI follows it: 1111B TEI and 208 *qui sunt 3*; `pl063.pdf` *qui sunt 4*.
- **Witness = `raw/scans/pl063/pl063.pdf`, also (col + 7)/2 HERE** (seen at 1091, 1095, 1111, 1115). ⚠ It is (col + 11)/2 for D1 and A8: maps drift. Often cleaner
  type than 208. Third copy `…204unkngoog.pdf`: (col + 19)/2, seen at 1087 only. Calibrate at the corners on EVERY page.
- `trace-figure.py` renders from `pl063.pdf` by default: trace from whichever printing is less broken (`--scan`) and say which in the tsv `note`.
- The printings DIFFER IN NUMBERS (1111B 3/4; 1112A second row 16-20-25 in 208, 16-20-16 in `pl063`; 1092A 48/40). Every numeral in the text and
  tables is read in both. E11 as ruled for D1: base stands unless it does not construe and the witness does. **For a number, "construe" means the arithmetic.**
- Column marks: descents 1080C→1079C, 1104B→1103C, 1114A→1113B are the full-width heads and the 10×10 square (columns restart below them): correct, not
  defects. Bands with no mark at 1122, 1127, 1130, 1133, 1149, 1151, 1155, 1166–1167 fall inside diagrams or tables: stint 1 gives each a verdict.

## Misprinted numbers ⬜ RULING OWED (Wilson)
Some numbers are wrong in BOTH printings and the text proves it: 1112C *18* for 81; 1116A *105* for 108 and *143* for 243; 1116D *1080* for 1280 and *2125* for
3125. Candidates seen in 208 only, not yet read in the witness: 1108D *11* for 14, 1114B *12* for 128, 1131C *83* for 81, 1151D *1638* for 16384.
- **Recommended:** the printed number stays in both columns, with a visible mark giving the right one, *18 [read 81]*, and a crux with the working. In running
  prose the same thing is the existing `[cj:]`. Where only one printing errs, take the good number silently into the text and record it as a printing variant.
- Not recommended: silent correction (hides Migne), or leaving it unmarked (a reader checking the sum finds the page wrong).

## Register and vocabulary
House literal register (`translation-style.md`). Numerals stay numerals and number-words stay words, exactly as printed.
**7745 (A5) already fixed the number vocabulary; it is binding:** `src/english/7745/cruces.md` lines ~170–200: evenly even / evenly odd; multiple, superparticular,
superpartient, multiple superparticular; the sub- forms; sesquialter, sesquitertian, sesquiquartan; *tetragonus* tetragon, apart from *quadratus* square;
*medietas* "half" of a number, "mean" between terms. 7764 adds *terminus* "term", *descriptio, formula, figura, forma*, all kept apart.
Stint 1 fixes the rest for the whole work before translating: *impariter par*; *primus et incompositus*; *superfluus, diminutus, perfectus* (numbers); *dux / comes*;
*habitudo, proportio, proportionalitas, comparatio*; *parte altera longior* against *antelongior* and *longilaterus*; *laterculus, asser, cuneus, sphericus, cybus*;
*pyramis curta*; *ejusdem / alterius naturae*; *intervallum, spatium*; *symphonia, consonantia, harmonia*; *diatessaron, diapente, diapason, epogdous, tonus*,
with an eye to D3 *De musica*, which inherits all of it. *potestas* "power" against *actu / opere* (unity is a triangle *vi et potestate*, not *actu*): fix the pair.
The text follows Nicomachus: never import a modern term (prime, square root, ratio-notation) the Latin does not say. The published English translation of this work
is in copyright: never consult, quote or echo it.

## Read first (every stint)
`translation-style.md` (Pattern 7 / 7a, 18); `CLAUDE.md`; `data/briefs/BOETHIUS-TIER-C-BRIEF.md` with its "Tier rulings, Wilson 2026-12-22"; `BOETHIUS-C1-BRIEF.md`
(stint structure, Do NOT list); orchestrator rulings in `translate/boethius-{c13,c14,d1}/RUN.md`; the 7745 and 7764 glossaries; this work's own cruces.
Marker limits are Tier C's: polarity by effect, broken construction → `[cj:]`; `[sic:]` only for a non-word no printing cures. **Any English word or number no copy
prints carries a marker.** Never say "read against throughout".

## Stints (≈11, Opus)
- **Stint 1, setup (no translation beyond the Praefatio):** maps; all 45 pages for notes, anchors and figures; the tsv with bbox, caption and anchor words; traces, each
  one VIEWED; tables transcribed from both printings; the arithmetic check run; patches; chunk + stamp once; glossary. If it runs long, split at col. 1121.
- **Stints 2–10:** ≈3,000–3,400 words each at chunk boundaries (0001–0003, 0004–0007, 0008–0011, 0012–0014, 0015–0017, 0018–0020, 0021–0023, 0024–0026, 0027–0029),
  **stint 11:** 0030–0031. Each collates its pages word by word and number by number, translates captions and labels, and logs one `"depth": "full"` read per page.
- Then fold, **two blind readers** (halves split at 0015/0016; each also re-does the sums the English states), fixes, local build, preflight, DRAFT About. **Stop
  there: deploy gets its own OK.**
Scratch in the session scratchpad. Stints do NOT commit, deploy, call an API, use the web, or run `chunk-work.mjs` / an injector on stamped chunks
(it strips injected layers: see the end of the D1 brief).

## Estimate
Measured all-in rates per 1,000 words: C11 107K, C12 112K, C13 84K, C14 90K, D1 163K (verse and three tiers).
Text 28.4K words at 100–120K ≈ 2.8–3.4M, plus 127 tables and diagrams at ≈5K each ≈ 0.6M (the ≈5K is a guess: A8's figure cost was not recorded apart), plus the two
additions ≈ 0.1M. **≈4M; plan on 3.5–4.5M.** Report the burn after stint 1: if the figures run over 1M, stop and tell Wilson.
