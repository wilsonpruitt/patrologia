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
- 2026-12-15: **setup DONE** (Sonnet, ≈1.2M): `SETUP.md`, `PAGE-CENSUS.tsv`, `PROSE-TABLE.tsv`, `CHUNKS.tsv` (18 chunks, 4 stints),
  `BUILDER-SPEC.md`, `PENDING-TEI-PATCHES.md`, `TRANSCRIPTION-PLAN.md` (8 agents × 7 pp). Commentary ≈30.5K words, ≈260 notes.
  Remaining burn ≈5.2M (4.2–6.8M); run total ≈6.4M, inside the 7–9.5M go.

## Coordinator rulings on setup (2026-12-15)
- **W1** copy order u0 → cur → ours, s262 reserve. Accepted.
- **W2 PL 196 is ONE printing in all three copies** (same breaks, same misprints). Tier A's R2 ("two printings") does not apply to
  A7, and LS10 is amended: a misprint in all copies is **Migne's type**. So the five pilot cases (*Penetra*, *pluvit*, *imtepuit*,
  *Jordana*, *Haec qui*) are plate text: patch the TEI to the plate (the Latin converges on the plate, locked rule of 2026-09-04),
  and the English carries the marker R5 gives: `[sic:]` for a non-word or a word with no grammatical slot (all five, on present
  evidence), `[cj:]` for a real word that misleads. Each only after the 600 dpi read on two copies (plate gate). The ANCHOR's notes
  saying "TEI followed, crux only" are superseded by this ruling.
- **W3** the work ends 1534A (p787); Joscelinus is not ours. Accepted.
- **W5** the *Epitaphium* stands on one witness: no `[sic:]`/`[var:]` on it; the About says so. Accepted.
- **S1/S2** transcribers also return per-page verse structure (`stanzas.tsv`: each verse line's printed indent level and marginal
  numeral). Accepted; it replaces setup's unfinished stanza count.
- **C1a** keys `<prose>:<VERS. key as printed>` (`XVII:57`; ranges `XXIX:12-13`). **C1b** layer `cl`. **C1c** `XIII:end`. Accepted.
- **C2** indent levels: as many as the plate shows (stanzas.tsv decides; expected 2). **C3** marginal numerals shown once, on the
  Latin row; the English rows align to it.
- **P1** banner = one `<head type="book-title">` (ADAMI A SANCTO VICTORE SEQUENTIAE) + the source line as its own line under it.
  **P2** *Halelu ia* carried as printed in the Latin; English "Alleluia" (LS4). **P3** plate beats TEI `n=` (LS11: slips carried as printed).
- **G1** *clarus* "bright" in both works; in the *Epitaphium* *Clarae Valles* is "the Bright Valleys" with one crux note that it is
  Clairvaux. **merces** recompense, **praemium** reward, **praeconium** proclamation: accepted.
- **K1** chunks 7–8 under 600 words: accepted.
- **T1 Opus agents**, not the API: Wilson's go was on agents, and API spend needs his own OK on a low balance.

- 2026-12-15: transcription round 1 (T1–T3) launched with `TRANSCRIPTION-BRIEF.md`.
