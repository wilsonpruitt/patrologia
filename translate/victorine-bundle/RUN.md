# RUN: Victorine bundle B14-B18
**GO: Wilson 2026-12-25: "Yes on all. We can also bundle a few more Victor texts together that would cost around 15 to 20,000,000 so you don't have to keep coming back and asking."** Opus. CEILING 20M tokens for the five together.
The go is for the translation work. The five Abouts, the deploy, the push of the finished works and "ours" are asked ONCE, at the end (or when a natural stop comes), all together.

| # | idno | work | PL cols | words | est. | folder |
|---|---|---|---|---|---|---|
| B14 | 11054 | Hugh, *Adnotationes elucidatoriae in Pentateuchon* | 175.29A-86D | 23,521 | 2.8M | `translate/victorine-b5/` |
| B15 | 11528 | Richard, *Benjamin minor* | 196.1A-64A | 24,242 | 2.9M | `translate/victorine-b6/` |
| B16 | 11072 | Hugh, *De arca Noe morali* | 176.617-680D | 25,596 | 3.1M | `translate/victorine-b7/` |
| B17 | 11529 | Richard, *De Emmanuele* | 196.601-666A | 25,802 | 3.1M | `translate/victorine-b8/` |
| B18 | 11087 | Hugh, *Eruditio didascalica* (*Didascalicon*) | 176.741-838D | 38,703 | 4.6M | `translate/victorine-b9/` |

Sum 137,864 words, about 16.5M at 120K per 1,000 words. B19 *De Trinitate* (41,527 words, about 5.0M) would pass the ceiling: not in the bundle.
Rules: at most 3 agents at once. Method per work: `translate/victorine-b4/RUN.md`. Glossary `translate/victorine-b1/GLOSSARY.md`, all sections; each harmoniser adds its own. **If spending passes 18M with work still open, stop at the end of the work in hand and report.**

## Log and spending
| work | setup | stints | harmonise | blind | total |
|---|---|---|---|---|---|
| B14 | 0.16 + 0.20 | 1.69 | 0.36 | 0.29 | **2.70** |
| B15 | 0.23 | 2.00 | 0.35 | 0.29 | **2.87** |
| B16 | 0.16 | | | | |
| B17 | 0.13 | | | | |
| B18 | 0.28 | | | | |

- **B15 SETUP DONE** (Sonnet; `translate/victorine-b6/SETUP.md`): 23 chunks, no notes, 10 patches, whole text compared line by line with s262, 259 flags all viewed. Coordinator: title is one head (*De praeparatione animi ad contemplationem, liber dictus Benjamin minor*), the heading of the volume part left out; other RULINGs YES. Stints S16-S19; notes `WORK-NOTES.md`.
- **B14 SETUP, first pass** (Sonnet, 0.16M): not enough: pages seen in strips only, 301 flags not enlarged, Hebrew left out. **Second pass (Sonnet, `translate/victorine-b5/SETUP2-BRIEF.md`): RUNNING.** 32 foot notes recovered. Ruling: Hebrew restored from the plate. Stints will be S20-S23.
- **B16 SETUP DONE** (Sonnet): 24 chunks, 18 patches, three lacunae of our file filled from the plate, 347 flags viewed; no figure of the ark printed. ⚠ Only 617-626 compared line by line: the stints do the rest (`translate/victorine-b7/WORK-NOTES.md`). Stints renumbered S24-S28. RULINGs YES; title one head; chunker `--target 1300 --max 1600`.
- **B17 setup (Sonnet): RUNNING** (stints from S29).
- **B15 S16 DONE** (0.46M; 0000-0004; 1 `[sic:]`, 3 `[cj:]`, all confirmed). Coordinator read 0001 and most of 0004: right, no negative lost, lively. *mentis excessus* "excess of mind" adopted. **S17 RUNNING.**
- **B15 S17 DONE** (0.51M; 0005-0010; 7 `[cj:]`, 2 `[var:]`; no patch; plate compared word by word). Coordinator read 0006 and 0010: right, no negative lost. All seven `[cj:]` CONFIRMED (*non* lost 0019C; *timorem / tumorem* exchanged 0021C). *merces* wage, *terra* land, *zelator* zealous man, tenderness 0030C and 0031A: YES. For the harmoniser: 0020B "he who has resolved ..., what difficulty" hangs: mend; 0030B Elijah and 150 prophets (3 Kings 18:22 has 450): crux if not there. **S18 RUNNING.**
- **B15 S18 DONE** (0.54M; 0011-0015; 8 `[cj:]`, 1 `[sic:]`; 1 patch 0042D *eorum*, accepted, goes in at integration). Coordinator read 0012 and 0014: right, no negative lost. All markers CONFIRMED (*odium* lost 0033C; *nimis* for *minus* 0044B). Setup was wrong on *Erratuum* (sound). For the harmoniser: 0040C *notitia* "acquaintance"; 0038C *suis favoribus non favere*. **S19 RUNNING.**
- **B14 SETUP, second pass DONE** (0.20M): all 29 pages at native size, line by line; 32 more patches; Hebrew and Greek restored; 32 foot notes re-read; coverage full. No 1854 copy to be had by script: Google Books id 1KasbjUZEiAC looks like it (captcha; Wilson could save it by hand into `raw/scans/pl175-1854/`). Coordinator withdrew two patches: 0059A *vivificatus* (ours, *vilificatus*, is right) and 0029A the Greek of *teuchos*. **S20 (0000-0005) RUNNING.** Notes `translate/victorine-b5/WORK-NOTES.md`.
- **B15 S19 DONE** (0.49M; 0016-0022, to the end; 6 `[sic:]`, 4 `[cj:]`, 3 `[var:]`). **All 23 chunks translated; stints 2.00M.** Coordinator read 0019 and 0022 and the markers: right, no negative lost. All `[cj:]` CONFIRMED (*incomprehensibile* 0058C; *mysterii* 0059A). Rulings for the harmoniser: (a) *theoriae* in the heads of LXXVI and wherever it stands: an English word (not "theories"), said in the crux. (b) *oblectamentum* "enjoyment" where contemplation is meant, "amusement" elsewhere: YES. (c) *damnum / detrimentum*: one way through the work. (d) *status*: one rule. (e) 0058C "in whom I have well pleased myself": YES. (f) *montem apprehendere* "lay hold of": YES. (g) 0053C the lost member (*secunda juxta rationem*, Thomas the Cistercian, PL 206.0417D): crux, and a line in the About. (h) 0053A pointing: YES. (i) 0038C *suis favoribus non favere*: make it clear. (j) 0054D "that it be rather a punishment": "so that it is".
- **B15 harmonise (Opus): RUNNING.**
- **B14 S20 DONE** (0.42M; 0000-0005; 1 `[sic:]`, 4 `[cj:]`). Coordinator read 0003 and part of 0000 and 0005: right, the glosses short and plain. Title joined, note 24 moved to its head. For the harmoniser: 0037A "had brought forth, that is, brought forth" (*produxerant, id est produxerunt*): show the two tenses; 0038A *in hoc quod Deus notet*. **S21 RUNNING.**
- **B17 SETUP DONE** (Sonnet, 0.13M, a model of its kind): 28 chunks, all 33 pages line by line at native size, 173 speeches each its own paragraph, 2 foot notes, 15 letter and Hebrew patches, 4 wrong locators. Coordinator saw the garbled *bethula* at 605A himself. Title one head. RULINGs YES. Stints S29-S33; `translate/victorine-b8/WORK-NOTES.md`.
- **B18 setup (Sonnet): RUNNING** (stints from S34).
- **B15 HARMONISED** (0.35M; `translate/victorine-b6/HARMONISE.md`, GLOSSARY § R6; 98 edits, table read by the coordinator; 0060D "most beloved of the Lord" YES). **INTEGRATED** (`translate/victorine-bundle/integrate.py`): stamped, 105 paragraphs, 1,327 sentences; verify and plate-gate OK. ⛔ do not re-chunk 11528. **Blind read (Opus): RUNNING.**
- **B15 blind read DONE** (0.29M): 15 findings, no negation of ours lost, none confused in the household. Twelve taken (seven new `[cj:]`, *noluerunt* 0036D among them); *rimari* 0038A, *suo* 0020D, *vigorem* 0019A cruxes only.
- ✅ **B15 BUILT LOCALLY 2026-12-25** `site/pl/196/benjamin-minor/`: 2.87M against 2.9M; DRAFT About (Thomas's words checked in PL 206, 11703); five index corrections. Preflight 12/13: the one failure is polarity on 11054, still being translated.
- **B14 S21 DONE** (0.41M; 0006-0009; 3 `[cj:]`, 1 `[var:]`; Gen. 4-43). Coordinator read 0009 (end) and 0006 (head): right. Starred notes re-keyed `*`; two capitals patched. **S22 RUNNING. B16 S24 RUNNING.**
- **B14 S22 DONE** (0.43M; 0010-0013; 3 `[sic:]`, 3 `[cj:]`, 1 `[var:]`). Coordinator read the first half of 0012: right. Markers CONFIRMED (*vitem* 59B, *area* 71C; *operitur* 70C near smoothing: harmoniser may make it a crux). Setup's 59C *potentium* withdrawn: ours, *potantium* "of those who drink", is right. For the harmoniser: 0065A-B *ut interponatur relativum ejus ad quod refertur*: make it followable. **S23 (0014-0020, last) RUNNING.**
- **B16 S24 DONE** (0.57M; 0000-0004; 10 `[sic:]`, 14 `[cj:]`, 2 `[var:]`; 3 patches, accepted, go in at integration). Coordinator read 0001 and the sums: right, the ark's geometry reckoned through (two of Migne's hypotenuses fail; one marked). *solium* throne. **S25 RUNNING.**
- FORECAST after four stints of B14 and one of B16: B14 2.7, B15 2.87, B16 3.4, B17 3.2, B18 4.9: about 17M. Under the 18M line.
- **B14 S23 DONE** (0.43M; 0014-0020, to the end; 4 `[sic:]`, 3 `[cj:]`, 4 `[var:]`). **All 21 chunks translated; stints 1.69M.** Coordinator read 0016 (half) and the Hebrew of 78B on the plate (*mem*: S23 right, setup wrong). Markers CONFIRMED (*mundus* 81D, the letter *n* 85D); 75A *si de ovibus* probable. Rulings for the harmoniser: (a) sacrifice words as S23 has them, brought back into 0010-0013. (b) *primitivi* "first produce" against *primitiae* "firstfruits": YES. (c) 0065A, 0037A, 0038A, 0070C as noted above. (d) 81C, 78A, 84A: cruxes with the sums. (e) S20's roman lemmata stay roman. (f) A gloss that an English reader cannot attach to its lemma gets the Latin word shown or two supplied words, no more. (g) The Jewish matter ("in the Hebrew", the opinions of the Hebrews): exact, no comment in the text; a list with columns for the About.
- **B14 harmonise (Opus): RUNNING.**
- **B16 S25 DONE** (0.44M; 0005-0009; 1 `[sic:]`, 8 `[cj:]`, 1 `[var:]`; 6 patches, accepted, at integration; 0646B needs `[sic: *dediceritis*]` then). Coordinator read the first half of 0005 and part of 0008: right. 0633C-0634C is Cassian, *Conl.* IV 12, nearly word for word: for the About. **S26 (tree of wisdom) RUNNING.**
- **B14 HARMONISED** (0.36M; `translate/victorine-b5/HARMONISE.md`, GLOSSARY § R7; 134 edits). New `[cj:]` 77D *tabernaculi* CONFIRMED; question marks on plain statements dropped: YES (as B13); the edition's brackets Englished: YES. Table of the Jewish matter there, § 5. **INTEGRATED**: 154 paragraphs, 1,491 sentences; verify and plate-gate OK. ⛔ do not re-chunk 11054. **Blind read (Opus): RUNNING.**
- **B18 SETUP DONE** (Sonnet, 0.28M): 35 chunks, all 50 pages line by line, 42 patches (32 Hebrew strings restored), 576 flags all viewed, one foot note, no figure. Chunker `--target 1290`. RULINGs YES. Seven stints S34-S40; `translate/victorine-b9/WORK-NOTES.md`. Book VII: Migne's editor says it is not in the Didascalicon but a kind of appendix (for the About).
- **B17 S29 RUNNING.** All five setups are done: 1.29M in all.
- **B14 blind read DONE** (0.29M): 18 findings, no negation of ours lost. Fourteen taken (six new `[cj:]`), four cruxes only.
- ✅ **B14 BUILT LOCALLY 2026-12-25** `site/pl/175/adnotationes-in-pentateuchon/`: 2.70M against 2.8M; DRAFT About; three index corrections. Preflight 12/13 (polarity on the works still in stints).
- **B16 S26, B17 S29, B18 S34 RUNNING.**
