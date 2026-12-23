# Brief: Boethius Tier D, D1 *De consolatione philosophiae* (text 7747, work 2754), PL 63.580D–870A
Wilson 2026-12-22: "Opus go" (≈3.5M). 26,419 Latin words (TEI count): prose, 39 metra (908 `<l>`), the ARGUMENTA, the VARIAE LECTIONES.

## Scope (RULED by Wilson 2026-12-19): the TEXT TIER ONLY
Migne reprints Callyus's Delphin edition in three tiers. **Ours: the text tier** = everything our TEI carries (book heads, section heads,
ARGUMENTA, metra, prosae, the VARIAE LECTIONES at cols 863–870), **plus the asterisk foot notes that name each metre** (LV9: the asterisk
layer of project CLAUDE.md; recover ALL of them, one per metrum where printed).
- **INTERPRETATIO** (prose paraphrase under the verse): a WITNESS to construal only (LV7). Read it at the plate for every metrum you
  translate; cite it in a crux when it decides a construal; never translate it, never take a word from it, never transcribe it at length.
- **NOTAE** (the lemma-keyed commentary that fills most of each page): NOT recovered, NOT translated. The page's About says so. Do not
  collate them. You may consult one to decide a construal, and then say so in the crux. The raised keys in the text that point to them are
  not in the TEI: do not add them, and record once in the conventions that they are printed.
- An asterisk note, a Notae item and an Interpretatio line are three different things: say which you are looking at.

## Read first, in this order
1. `translation-style.md`: Pattern 7 / 7a (literalism, negation fidelity), Pattern 18, and **"Latin verse (Boethius, PL 63–64)", LV1–LV11, all of it**.
2. `translate/boethius-verse/GLOSSARY.md` (binding for verse and prose alike; *aevum* and *animus* RULED 2026-12-22) and
   `translate/boethius-verse/ANCHOR.en.md` (the worked register; I m.1, I m.7 and III m.9 are ALREADY TRANSLATED there: use those lines,
   changing one only where the plate or a ruling requires it, and say so).
3. `CLAUDE.md` (project), `data/briefs/BOETHIUS-TIER-C-BRIEF.md` (rules and "Tier rulings, Wilson 2026-12-22"),
   `data/briefs/BOETHIUS-C1-BRIEF.md` (stint structure, Do NOT list), and the "Orchestrator rulings" in
   `translate/boethius-c13/RUN.md`, `translate/boethius-c14/RUN.md` and `translate/boethius-d1/RUN.md`. Where they say 7784/7770, read 7747.
4. `data/briefs/PL-VERSE-MODE-BRIEF.md` (verse mode; 7747 is listed in `data/pl-verse.json`, `boldNumerals: true`).
5. Glossaries of the shipped Boethius: `src/english/{7780,7785,7791,7770}/cruces.md` §0 (*Opuscula sacra* first for theological and
   metaphysical words; 7770 for logic). Stints after the first: all of `src/english/7747/cruces.md` and the previous stint's English.

## The text
- **Copies.** Ours `raw/scans/pl063/pl063.pdf`, **PDF page = (col + 11)/2**: corners seen at p293, 295–298, 333–334, 384–387 (pilot) and p438
  (865/866, orchestrator). The work runs ≈p295–p440. Calibrate at the corners on EVERY page. Second printing on disk
  `raw/scans/pl063-w2/`: `patrologiaecurs204unkngoog.pdf` and `patrologiaecurs208unkngoog.pdf` (A5 measured (col+15)/2 and (col+7)/2 near
  col 1350: maps DRIFT, calibrate for this range). A5 found OUR scan and the TEI's copy text to be DIFFERENT PRINTINGS of PL 63.
- **⚑ BASE TEXT (revised 2026-12-22 after stint 1): the printing of `pl063-w2`** (208: (col+7)/2; 204: (col+15)/2), which our TEI transcribes.
  COLLATE AGAINST 208. `pl063.pdf` ((col+11)/2) is a different, worse-set printing: the witness, opened wherever the base is in doubt and followed only
  where the base does not construe and it does (E11). Both construe → the base stands, crux only if worth knowing. This is A5's ruled convention
  (`src/english/7745/cruces.md`), not Tier C's. Full text: `src/english/7747/cruces.md` §1.7. Never say "read against throughout".
- TEI descents at 0658A→0657C, 0720A→0719B, 0786A→0785C, 0830A→0829C (book openings?) and columns 584, 593, 826 with NO anchor: stint 1
  gives each a plate verdict. Hard rule 1: anchors are sacred; a missing one is a patch only with the plate behind it.
- Known faults to patch: I m.1 l.1 *peregi.*→comma; I m.1 l.22 lacks the pentameter indent; I m.7 l.28 *adsit.*→comma.
- **Bold numerals** (`<emph>`) are the Delphin page numbers, text (LV10). Parenthesised numerals *(5)*, *(10)* in the prose are that edition's
  LINE numbers, to which the VARIAE LECTIONES are keyed: stint 1 checks how the plate sets them, rules one treatment for the whole work
  in the conventions (default: kept verbatim at their place in Latin and English, as LV10), and reports it.

## Register
- **Verse:** LV1–LV11. One printed line = one English line. No metre, no rhyme, no padding.
- **Prose:** the house literal register, with the dialogue's turns as printed (*inquam*, *inquit* carried; no quotation marks we do not find).
  Philosophy and Boethius address each other as *tu*: thou/thee, as the verse pilot and the shipped Boethius do; *vos* is ye/you.
- **Philosophia** is she; *fortuna* personified is she where the Latin personifies.
- V pr. 6: *aeternus/aeternitas* "eternal/eternity"; *perpetuus* "perpetual", never "eternal". *providentia* "providence", *praevidentia* kept
  apart from it, *praescientia* "foreknowledge", *fatum* "fate", *casus* "chance", *liberum arbitrium* "free choice" (Tier C):
  stint 1 fixes the whole-work glossary, including *fortuna, felicitas, beatitudo, bonum, summum bonum, dignitas, potentia, gloria, fama,
  opes, voluptas, improbus, malus, nequitia, ratio, intelligentia, imaginatio, sensus*. *felicitas* and *beatitudo* must be kept apart.
- **Variae lectiones:** translate the editor's prose; readings stay Latin, italic, as printed (M2); sigla in one fixed English form
  (*Th. primus* "the first Th.", etc., fixed by the stint that reaches them; the opening note explains them).
- **Greek:** every printed Greek word read at the plate.
- Many English translations exist, several in copyright. Never consult, quote or echo any of them, the famous phrasings included.

## Markers and conjectures: the Tier C / C14 limits
Polarity by EFFECT, a word division or fused word that breaks the construction, a paraphrase misnaming its own lemma → `[cj:]` (Pattern 18
form). `[sic:]` only for a non-word read at the plate that no printing cures. A real word that reads oddly, a case slip, an unmetrical line
(LV8) → crux only. The VARIAE LECTIONES are Migne's own evidence: where they discuss a line you mark or doubt, cite them in the crux.

## Stints
≈8–9 in all, ≈3,000–3,500 words each at chunk boundaries, ending at a section boundary where possible. Every page is opened by the stint that
translates it: text tier collated word by word, asterisk notes read, INTERPRETATIO read for the verse. One `"depth": "full"` entry per
page in `data/briefs/7747-PLATE-READS-<letter>.json` (`page`, `from`, `to`, `corners_read`, `found`), whose `found` says "text tier" so the
record never claims the Notae were collated. Cruces under "Stint N (chunks …)". Pending patches P-numbered, folded by the orchestrator.
**Stint 1 (setup):** maps for all copies; lineation and indents of ALL 39 metra at the plate, then rewrite the `7747` note in
`data/pl-verse.json`; all asterisk metre notes → `data/plate-notes/7747.tsv`; every other foot note, figure and Greek word inventoried;
anchors; TEI patches applied BEFORE chunking; chunk (back up `data/plate-notes/coverage.json` and restore it after); glossary and
conventions in cruces; then translate the first chunk or two.
Scratch: `/private/tmp/claude-501/s/558897768654/scratchpad/d1-<stint>/`. Do NOT commit, touch other works, deploy, call any API, or use the web.

⛔ **Never run `chunk-work.mjs 7747` (even with `--out`) or `inject-plate-notes.mjs 7747` on the stamped chunks.** The injector writes to `src/latin/7747` whatever
`--out` says, and the stamps break its head anchors: it strips the 39 metre notes and cannot put them back (happened 2026-12-22, restored). For a regeneration
check: commit first, `chunk-work.mjs --out <scratch>`, then `inject-plate-notes.mjs 7747 --chunks-dir <scratch>`, then restore `src/latin/7747` from git.
✅ FIXED 2026-12-23: `chunk-work.mjs --out <dir>` now passes `<dir>` to the note injector, so a scratch run no longer touches `src/latin`.
