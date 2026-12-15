# RUN — Victorine queue A7: Adam of St Victor, *Sequentiae* (11514, PL 196.1423A–1534A) + *Epitaphium* (11328, PL 185.569)
Opened 2026-12-15 (Opus coordinator). Wilson: "Opus go" on the pilot's estimate **≈ 7–9.5M** (verse + introductions +
Clichtove's foot commentary, recovered and translated). Rules: `translation-style.md` LV1–LV11 + **LS1–LS12**; anchor
`ANCHOR.en.md`; glossary `GLOSSARY.md`; scope `PILOT.md`. Pipeline: `translation-runbook.md`; precedent
`translate/victorine-a/RUN.md` (its rulings R1–R5 apply here unchanged). Badge "New English translation" (Wrangham 1881).

## Coordinator rulings (opening)
- **C1. The commentary is a plate-notes layer**, the 9185 Floss precedent: one row per *VERS.* note in
  `data/plate-notes/11514.tsv`, layer **`cl`** (Clichtove), injected at its lemma line by `inject-plate-notes.mjs`,
  with a translated `[nt:]` in the English (LS9). Not `[cn:]`, not `[fn:]`. The note's own column (where its text
  starts on the plate) is recorded in the TSV.
- **C2. Transcription is its own phase**, after setup and before the stints, so injection precedes `mark-sentences`
  (the injector refuses stamped chunks). Stints translate verse, introductions and the notes of their range in one
  pass, and read every page of their range at the plate (one visit, all layers).
- **C3. Nothing on one witness** (LS10). Setup finds the second copy before transcription starts.

## Log
- 2026-12-15: run opened; setup launched with `SETUP-BRIEF.md`.
