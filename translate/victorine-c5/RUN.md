# RUN: C5 = 11082, Hugh of Saint Victor, *De sacramentis Christianae fidei* (PL 176.173-618B, 183,424 words, two Books, 12 + 18 parts)
**GO: Wilson 2026-12-26 ("Yes" to: translate on Opus, about 17-19M tokens, stop line 21M; built locally first, one request at the end for the About, deploy, push and "ours").** The plan binds: `PLAN.md` (§ 6 decided; a short cost report to Wilson after Book I, which does not wait for an answer unless the projection passes 21M). **Stop line 21M:** when spending nears it with work open, finish the work in hand, stop, report.
Method, briefs and rules as C1-C4: `translate/victorine-c4/RUN.md`, `data/briefs/VICBUNDLE-*-BRIEF.md`. F = `translate/victorine-c5/`. Stints from **S89**. Glossary: next section § R16. At most 3 agents at once.

## Log and spending
| setup | stints | harmonise | blind | total |
|---|---|---|---|---|
| A .13 Q .26 P .24 | | | | |

- **2026-12-26 SETUP, first pass: RUNNING** (Sonnet; `SETUP-BRIEF.md`). Then the line-by-line pass (six agents, two rounds of three), then the pilot (S89 and the stint with I.9 / II.8).
- **SETUP, first pass: HALF DONE** (Sonnet, 0.13M; `SETUP.md`): scans, page map, tables restored in plate order, Werner aligned. Coordinator took out 12 bad patches (4 paragraph splits, 3 in mid-sentence; 8 moved anchors), added forced breaks (`data/chunk-breaks.json`), re-chunked: **173 chunks, 31 stints S89-S119** (`STINTS.tsv`). **Second half RUNNING:** agent P (plate, flags), agent Q (census); `SETUP-B-BRIEF.md`.
- **Agent Q (census) DONE** (Sonnet, 0.26M; `CENSUS.md`, `SHARED-ENGLISH.tsv` 195 stretches, `FATHERS.tsv` 670, `WERNER.tsv` sorted, 30 wrong locators). Found a numbered foot note at 432B missing from our file: agent P told to read the foot of every sheet and write `data/plate-notes/11082.tsv`. After P re-chunks: rerun census_shared, shared_english, fathers, werner, werner_sort, census_doubles.
- **Agent P (plate) DONE** (Sonnet, 0.24M; `SETUP-P.md`): Hebrew of 186A-C restored (6 patches; coordinator saw *ונקרא* and *קלורת* on the plate: Migne's own faults), four foot notes (3)-(6) recovered (no (1), (2) on any sheet), 15 stray column marks out (now 91 patches), all 39 doubtful locators as printed, no printed line missing (test 51 of 52). 173 chunks. Packages evened by the coordinator (about 29K words each). **Line-by-line pass, round one RUNNING:** A 187-248, B 249-320, C 321-398 (`SETUP2-BRIEF.md`). Then D, E with the pilot.
