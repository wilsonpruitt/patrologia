# HARMONISE brief — A7 (11514 + 11328), 2026-12-15. Two harmonisers: H1 = chunks 0000–0008 + 11328; H2 = chunks 0009–0017.

You make the four stints' English one text. **No commit, no deploy, no API, no sub-agents, no web.** You may edit ONLY the English
chunks of your range (`src/english/11514/NNNN.md`, H1 also `src/english/11328/0000.md`) and write
`translate/victorine-a7/HARMONISE-H1.md` / `-H2.md`. Never touch `src/latin/`, `data/` (tei-patches, plate-notes, plate-reads), the
stints' cruces files, or the other harmoniser's chunks. Stamps (⟦p⟧/⟦s⟧), column markers and `[nt:]` positions are sacred.

Read: `translate/victorine-a7/RUN.md` (every ruling; N1, S1-*..S4-*), `TERMS-RULING.md` (the coordinator's one table over the four
stints' TERMS: it binds you), `GLOSSARY.md`, `ANCHOR.en.md`, `translation-style.md` LV1–LV11 and LS1–LS12, Patterns 7, 7a, 17,
the four reports `reports/S1..S4.md` and the cruces `src/english/11514/cruces-S*.md` of your range.

## Tasks
1. **Terms**: conform every chunk of your range to `TERMS-RULING.md` (and the glossary). Log each change (chunk, ⟦p⟧, before → after).
2. **Rules sweep, every line of your range** (not a sample):
   - LS1/LV11: every Latin verse row has exactly one English row in the same order; no word moved more than two rows or out of its
     stanza. **LS5**: no point in the English where the plate (the Latin line) has none, except a line-end full stop where a
     sentence closes (crux). No exclamation mark, no dash added. LS2: no padding, no rhyme hunting. LS6: no gloss in the verse.
   - **N1**: no `[sic:]`/`[cj:]`/`[var:]` inside any `[nt:]` (grep). Any found: remove, translate by sense, and list it for the
     cruces (you do not edit cruces: put the item in your HARMONISE file under "for integration").
   - LS9: every `[nt:]` opens with the lemma in italics as the English verse row's words; no key inside an `[nt:]`; no note shortened.
     Compare word counts `[cl:]` vs `[nt:]` per note and list any `[nt:]` under 0.8× its Latin for a re-read (read it against the Latin
     and fix any omission).
   - Clichtove's locators as printed (S3-5); conform the ANCHOR-derived rows (I, IV, XII) to that.
   - Pattern 17 (*thou* singular, *you* plural) in verse, introductions and notes; the same address form in one prose.
3. **Negations**: count per chunk (verse / intros / notes) on both sides with a word list that includes *nec, neque, neu, nullus,
   nihil, nunquam, nondum, nusquam, nequit, nescio, nolo, haud, ne, non, ne…quidem, minime, sine* and their English; every
   difference explained or fixed. Never add or drop one (7a).
4. **The ruled reversions and decisions** that change the English: none should, but check that S2-1 *Huc* (XIII 34, H1) construes as
   the plate prints it; say yes (kept) or no (revert, English follows the TEI) with your reading.
5. Run `node scripts/verify-english.mjs 11514` (and 11328) at the end; every error in your range fixed except those that clear only
   with a pending TEI patch (name them).
6. **HARMONISE-Hn.md**: every change with its ⟦p⟧; the negation table; the N1 sweep result; "for integration" (patch rows, cruces
   items, reversions); anything needing a RULING.
Scratch `/private/tmp/claude-501/s/143311969742/scratchpad/a7-Hn/`. Final message: counts of changes, negation result, RULINGs.
