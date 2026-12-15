# BLIND FIXES — Victorine tier A LETTERS (11517, 11513, 10826, 11516, 11518, 11525), 2026-12-14

Reports: `data/briefs/VICA-BLIND-READ-A.md` (F1–F10, all six works) and `data/briefs/VICA-BLIND-READ-B.md` (11525 only: M1; its
11577 findings belong to the A8 fixer and were not touched). Binding: `RUN.md` R1–R5 and «Fixer rulings» 1–5; `translation-style.md`
Patterns 7a, 12, 17, 18. Each finding was checked against `src/latin/<idno>/`; the cruces and `HARMONISE-LETTERS.md` were read only
after the decision (no conflict found). Decisions: APPLY / APPLY-MOD / REJECT. The Latin was not touched; no ⟦s⟧ id was edited;
anchors, notes and frontmatter unchanged in number and order (one anchor moved within its sentence, F10).

## Negation findings (first, ruling 2)

- **F2** 11516/0001 @1386D–1387A *quae et alia vobis reddere non possumus, vobis retribuat … Deus* → **APPLY-MOD**: "which, these
  and others alike, we cannot render to you, may God, the rewarder of all good things, repay you." *quae* (the benefits) and *alia*
  are jointly the object of *reddere non possumus*; the old "these, and other things which we cannot render" let the negation fall on
  "other things" only. The reader's "which, and other things besides, we cannot repay you: may God … repay you" was modified to keep
  the stint's "render" and the single sentence. Negation count unchanged.
- **F3** 11525/0002 @1405C–D *quem per apertum malum in facie, nec per velatum in latere decipere valet* → **APPLY-MOD** (Migne-class,
  plate read). PL 196 p. 723 (300 dpi; R corner 1406 first, L lost to the clip): plate = TEI, *quem per* mid-line, so no first *nec*
  fell at a break. The argument needs "neither … nor" and the print has one *nec*, so the main verb reads positive. The reader's fix
  ("neither … nor" in the running text) adds a negation the plate does not print → not applied. Pattern 18, dropped-word form (7561
  @0648; negation class admitted even where the sentence is incoherent): `by open evil [cj: *per apertum*; read *nec per apertum*,
  "neither by open evil"] in the face, nor by veiled evil …`. Running text unchanged. Crux: cruces-S3 «Blind fix».
- **F4** 10826/0000 @1336C *nec, si placet, … non renuas* → **APPLY-MOD** (Migne-class, plate read). PL 166 p. 675 (300 dpi; corners
  1335/1336 first): plate = TEI, comma after *nec*, *nec* and *non* on different lines. **The *necnon* reading is rejected:**
  (1) *necnon* "and also" would consume BOTH negatives and leave *accommodare renuas*, "and also refuse to lend the ears", the
  opposite of the request, so the reader's "and also … do not refuse" double-counts the *non*; (2) the same writer prints *necnon et*
  unsplit at 1338B; (3) a split *necnon* is not set with a comma after *nec*. It is a pleonastic double negative meaning one denial
  (8195 @1250B *nec … non aquiescas*, Pattern 18 ✅ list; 11577 @1130B *Nec … non est homo* in this run). The literal "nor … mayest
  thou not refuse" reads as a cancelling double negation, i.e. "refuse": `mayest thou not refuse [cj: *non renuas*; read *renuas*,
  "nor … refuse"] to lend the ears`. Both printed negatives still carried in the running text. Crux: cruces-S1 «Blind fix».

## Errors

- **F1** 11518/0002 @1396A *simultatibus omnibus scandalisque sedatis* → **APPLY**: "all feuds and scandals being calmed". *simultas*
  = enmity/feud; the house's quarrels after the Ervisius affair. **11518 only** (coordinator: 11535's *simultas*/*simulatio* pairing
  keeps "pretence" there; no sweep). The cruces-S2 TERMS row is superseded for this work. ⚑ `GLOSSARY.md` lines 13 and 138 still
  state `*simultas* | pretense/pretence` for the run without a per-work exception: the coordinator may want to add "11518: feud".
- **F9** 11516/0000 @1385D *qui praedae nostrae nocte dieque insidiantur* → **APPLY-MOD**: "who lie in wait night and day to prey on
  what is ours." Keeps *praeda* as prey (the reader's "to plunder us" drops the noun's sense of prey; "our booty" read as plunder we
  had taken). "livestock" (the charter sense) was considered and not used: it asserts a narrower sense than can be shown here.

## Migne-class, already logged

- **F5** 11513 @1381D *zelus laetitiae*; **F6** 11516 @1382D *1145* for 1165; **F7** 11518 @1396A *non interveniamini*; **F8** 11525
  @1404B–C Prov locators swapped → **REJECT** (no action). Each is in its cruces with the plate read, the English renders the print,
  and none is a negation/correlative misleading the English (F7's *non* is printed and carried). Reader concurred ("No action").
- **M1** (R-B) 11525/0003 @1407D *quis scilicet etiam vellet, et dies bonos videre diligeret?* → **REJECT for the text; crux added**
  (Migne-class, plate read). PL 196 p. 724 (corner 1407 first): plate = TEI, mid-line. Ps 33:13 (Clementine on disk) *qui vult
  vitam*, and Odo's own *vitam et dies bonos … consequeris*, point to *vitam*. A reported paraphrase, not a quotation, so not
  `[var:]`; "would also wish" is elliptical, not false, and no negation/correlative, so Pattern 18 ❌. Crux only (cruces-S3).

## Marker

- **F10** 10826/0000 @1337B → **APPLY**: anchor moved from "those [1337B] passing by" (s8) to "by the vice of cupidity [1337B] bound,
  I demanded", matching *cupiditatis vitio [1337B] vinctus*; "bound" placed after its agent so that no 1337A text follows the anchor.
  Same sentence, so no ⟦s⟧ id moves.
- Housekeeping (R-A, not a finding): duplicate ⟦s⟧ ids (10826 ⟦s10⟧ at *supersedeo* "I forbear."; 11516/0000 ⟦s8⟧; 11518/0002 ⟦s1⟧;
  11525/0001 ⟦s4⟧) — not hand-edited (ruling 5); `align-sentences --write` left them as they were, with 100% sentence-level
  alignment in all but 11516 (97.7%, unchanged: S1's salutation merge).

## Checks (scratch `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-F1/`; backups in `bak/`)

| chunk | neg text (before → after) | neg incl. markers | anchors | notes | frontmatter |
|---|---|---|---|---|---|
| 10826/0000 | 24 → 24 | 24 → 25 (the "nor" inside the new F4 `[cj:]` gloss) | same set; 1337B moved within s8 | same | same |
| 11516/0000 | 12 → 12 | 12 → 12 | same | same | same |
| 11516/0001 | 18 → 18 | 18 → 18 | same | same | same |
| 11518/0002 | 11 → 11 | 13 → 13 | same | same | same |
| 11525/0002 | 22 → 22 | 22 → 23 (the "neither" inside the new F3 `[cj:]` gloss) | same | same | same |
| all other chunks (11517/0000, 11513/0000, 11518/0000–0001, 11525/0000–0001, 0003–0006) | unchanged | unchanged | same | same | same |

Counts by regex (not, no, nor, neither, never, nothing, none, unless, cannot, lest, nobody, nowhere, naught, n't); "text" strips
`[var:]`/`[cj:]`/`[sic:]`/`[n:]`/`[nt:]`/`[fn:]`. Word-diff of every chunk against the backup shows only the edits listed above.

- `node scripts/align-sentences.mjs <idno> --write`: ×6, 100% sentence-level except 11516 97.7% (as before).
- `node scripts/verify-english.mjs <idno>`: **verify OK ×6** (1/1/1/2/3/7 chunks); both new `[cj:]` pass the printed-word-in-Latin check.
- `node scripts/plate-gate.mjs <idno>`: **gate OK ×6**.
- New plate reads (3: PL 166 p675; PL 196 p723, p724) recorded in `translate/victorine-a/BLIND-FIXES-LETTERS-READS.json` in
  `data/plate-reads.json`'s shape for the integrator. `data/plate-reads.json` not edited.
- `[cj:]` in the letters: 1 → 3 (11525 @1400A existing; +10826 @1336C, +11525 @1405C). `[sic:]`/`[var:]` unchanged.

## Counts

11 findings (R-A F1–F10, R-B M1): **APPLY 2** (F1, F10), **APPLY-MOD 4** (F2, F3, F4, F9), **REJECT 5** (F5–F8 logged; M1 crux only).
neg 3: MOD 3 (F2, F3, F4) · err 2: APPLY 1 (F1), MOD 1 (F9) · migne 5: REJECT 5 (one new crux, M1) · marker 1: APPLY 1 (F10).
