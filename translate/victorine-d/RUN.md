# RUN: tier D, first run (D1 11068 + D0 11101 + D2a 90021)
**GO: Wilson 2026-12-26 ("Yes"): *De modo dicendi* and both halves of Richard's *Book of Selections*, Opus with Sonnet for setup, 9.5-12.5M tokens, STOP LINE 14M.** Nothing deployed or pushed without asking. Short report to Wilson after part one (D0). `PLAN.md` binds. Setup brief: `SETUP-BRIEF.md`. Stints from S120 (D0, F = `translate/victorine-d0/`) and S130 (D2a, F = `translate/victorine-d2/`). At most 3 agents at once.

## Log and spending (agents, M tokens)
| setup | stints | harmonise | blind | total |
|---|---|---|---|---|
| | | | | |

- PL 177: `patrologiaecurs105unkngoog` = **1854, first printing** (title page seen); `...28unkngoog` = 1879. PL 175: reprints only (Gallica 403 to scripts; Google captcha).
- 90021 registered as a piece of 11052 (`data/pl-pieces.json`): ends before "LIBER QUINTUS. IN JOANNEM". 11101 has `workStatus: none`: the badge would say "First"; a partial English is recorded (VTT 3 has parts of the *Liber exceptionum*): set `badgeNew` + `badgeNote` before it is built.
- **D1 (11068) TRANSLATED** by the coordinator, both sheets read whole on the 1854 print; one foot note recovered; `[cj:]` 3, `[sic:]` 1. Integrated. DRAFT About. Blind read DONE: no error of sense; five wordings mended, three statements in the cruces corrected.
- **Setup of 11101 DONE** (Sonnet, .32M; `../victorine-d0/SETUP.md`): 32 chunks, S120-S125; 48 foot notes of Thomas Garzoni recovered, the title page restored, 21 patches; but only six sheets read by eye. **Line-by-line reader A RUNNING** (191-285, all). The five starred notes need English `[nt:]` twins.
- **Setup of 90021 DONE** (Sonnet; `../victorine-d2/SETUP.md`): 69 chunks, S130-S142; three editor's notes (51)-(53) recovered; 55 patches; 135 variants for the readers. **Line-by-line readers** (`../victorine-d2/SETUP2-BRIEF.md`): **A DONE** (633-698: 33 sheets, 14 patches, 17 variants that matter in `VARIANTS2-A.tsv`; at 0679D the print's *dulcem* is better than our *ducem*; 0665D the reprint drops words that we have). **B DONE** (698-760: 22 patches, 15 variants; `VARIANTS-B.tsv`). **C RUNNING.** Patches of all three are applied together, by script.
- **The prologue fixes the extent of the work** (PLAN § 3): four books on the New Testament, so 90021 is cut rightly; book ten of part two, the sermons, is not in it.
- Listed, not changed: live 11065 0002 "disordered love" for *dilectionem* (before the ruling).
- **S120, PILOT, RUNNING** (Opus; 11101 0000-0004, cols 191-210A, already read by eye). `../victorine-d0/STINT-PROMPT.md`, `WORK-NOTES.md`. One patch waits there: 0201B *per annum* > *per anum*.
- **Schools redesign built into `site/`** (Wilson: "I like these"); ✅ LIVE 2026-12-26 (dpl_Gx12DjTQwCnvki7i6a3YhRKG98Zb) with 11068; pushed.
- **LINE-BY-LINE READING OF BOTH HALVES DONE** (part one A .25M, 13 patches; part two A .31 B .15 C .22M, 77 patches; all applied, both re-chunked, 32 and 69 chunks as before). Setup in all: .32 + .30 + .93 = **1.55M**.
- **S120, PILOT, DONE** (Opus, .47M; 0000-0004; 4 `[cj:]`, 2 `[sic:]`). Coordinator read 0000, 0001, 0003 whole: right, no negative lost; rulings in WORK-NOTES "After S120". Garzoni's 48 notes moved to the `[fn:]` layer (starred keys now allowed in the injector, the verifier and the page builder): every one gets an English twin. **S120 COMPLETE with its 25 notes** (coordinator read ten: right; note 12 names Hugh as the author, for the About). **S121, S122, S123 RUNNING.**
- **S122 DONE** (.42M; 0011-0015; 4 `[cj:]`, 14 notes; 5 patches WAIT, coordinator saw 0237B on the print: right). Coordinator read 0012 (Medes and Persians) and every marker: right, reads well, no negative lost. *foedus* between states "treaty": YES. **S124 RUNNING** (with S121, S123). Pending patches of S120-S125 are applied together when part one is translated.
- **S121 DONE** (.41M; 0005-0010; 8 `[cj:]`, 8 notes; 2 patches wait). Coordinator read half of 0005 and 0007 and every marker: right, no negative lost; rulings in WORK-NOTES. For the harmonising: 0214B marker out, 0210C Miriam and Hur. **S125 RUNNING** (with S123, S124): the last of part one.
- **S123 DONE** (.46M; 0016-0020; 1 `[cj:]`, no patch). Coordinator read the siege of Jerusalem against the Latin: right, strong, no negative lost. **S124, S125 and S130 (PILOT of part two) RUNNING.**
- **Spending so far (agents): D1 .14 · setup 1.55 · S120-S123 1.78 = 3.47M.** Projection: S124, S125 .9 · harmonise and blind of part one .85 · part two 13 stints 5.8, harmonise 1.1, blind .9 = **13.0M, and the coordinator about 1M: close to the stop line of 14M.** Said in the report after part one.
- **S124 DONE** (0021-0025; 5 `[cj:]`; 3 patches wait). S125, S130 RUNNING.
