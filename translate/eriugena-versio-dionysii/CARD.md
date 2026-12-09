# TRANSLATOR CARD: Eriugena, *Versio operum S. Dionysii* (E8, idno 9184; PL 122.1025–1194C)

> Adopted by the Opus coordinator 2026-12-09 (rulings in `RUN.md` «Coordinator after setup»). E14–E28 are adopted (Wilson 2026-12-08); only the Dionysius substitutions below are new.

Read in this order: this card → `GLOSSARY.md` (this folder) → `translate/eriugena-e3-ierarchia/GLOSSARY.md` (BINDS for every phrase of CH: E3's lemmata are this Latin) → `CENSUS.md` → `translation-style.md` E1–E28 and Patterns 7, 8, 17 → `SETUP.md` (§2 plate map, §3 apparatus, §4 crosswalk) → `CROSSWALK.tsv` / `CHUNKS.tsv`.

## What this work is
Eriugena's Latin of the Dionysian corpus for Charles the Bald (CH, EH, DN, MT, Epp. I–X), made word for word from a Greek copy that was not Migne's. PL 122 prints Floss's text: eight manuscripts' *Variae lectiones* (845 notes) and NOTAE (271, almost all Scripture locators). The span also holds three Testimonia (Nicholas I ×2, Anastasius), Eriugena's dedicatory verses and Praefatio, epigrammata, and the verses on Rome.
**You are translating Eriugena, not Dionysius.** We have an English of Dionysius's Greek. This one says what the Latin says.

## The rule (E14–E18), unchanged from E6
1. Translate the Latin as Latin. 2. Smooth only what English requires; a word English cannot do without goes in [square brackets]. 3. The Greek may choose between two honest senses (*virtus*), never supply. 4. Latin that will not construe is rendered as it stands with a `[gr:]`, never `[sic:]`. 5. His additions, omissions and other Greek are his text.

## What you hold for every sentence
- the Latin chunk `src/latin/9184/NNNN.md`;
- **the PL 122 plate**, every leaf your chunk spans (archive `patrologiaecurs113unkngoog`, **leaf = (odd column + 77) / 2**; read the corner numbers first; the leaf range is in `CHUNKS.tsv`). Second witness for a word-level doubt: Google `YkVOAAAAYAAJ`, `pg=PA<odd col>` (never one letter);
- the Greek of the passage in `src/greek/dionysius-<work>/` and OUR English of it in `src/english/dionysius-<work>/` (`CROSSWALK.tsv` gives the chunk and the `~prop` estimate);
- the PG 3 plate for Greek letters quoted in Floss's notes. **There is no second printing of this Latin** (PG 3 prints Corderius's version): E11 applies, E26 does not.

## Notes (all anchored at the word, in the text)
1. **Floss's VL** (numbered keys, restart per page, sigla A–H): `[vl: n | …]` Latin only; `vl-prose` with a translated `[nt:]` where it says something (E3 GLOSSARY preamble is the rule; follow its classes). 845 in all; you recover and place those on your leaves, reading each key at the plate (never by inference). The expected count per leaf is in `FOOT-INVENTORY.tsv`: **report any leaf where yours differs**.
2. **Floss's NOTAE** (lettered keys): `[fn: a | …]` Latin; `[nt: …]` English at the same point (E10, E21). The ≈ 260 Scripture locators: per the coordinator's ruling 3: `[fn:]` Latin + a short English `[nt:]` locator with English book names. n597 (66 keys) and n598 (26): the stint S5 splits the leaf reading into two sittings.
3. **`[gr: …]`** (E19, E20) only on the two tests: the Latin asserts what Migne's Greek would not, or does not construe and the Greek shows why. Say "Migne's Greek". Gloss in the wording of OUR Dionysius English (E27), never copied; Greek verbatim from `src/greek` checked at the PG 3 plate. Each `[gr:]` gets a `cruces.md` line.
4. **Cruces** → `src/english/9184/cruces-<stint>.md`.

## Dionysius-specific
- Heads: `CAPITULUM n. …` → `CHAPTER n. …` with the rubric as printed; EH's italic *Mysterium …* and *Theoria.* lines → "The Mystery of …" / "*Theoria.*" as the Latin writes them (E4: *theoria* italic). The capitula tables are read at the plate (the TEI scrambles them). Epigrammata and the EH summary: rendered as printed.
- Verse (dedicatory verses, epigrammata, verses on Rome): one English line per Latin line, no rhyme; Greek words stay Greek (E3).
- Vocabulary: `CENSUS.md` §1 and `GLOSSARY.md`. Shared words with our Greek English are in the table; **do not "harmonise" the ruled exceptions** (*ablatio* "ablation", *positio* "position", *ignorantia* "ignorance", *anagoge*, *substantia* "substance"). A Latin word with two possible Greek behind it: the Latin decides (E22).
- *ὄν* (and its accent-forms) stays Greek in DN 4 and carries the Latin gloss where he gives one (E3, E24).
- *Super-* coinages: English calque of the same shape ("superessential", "supermundane", "superplace"); one English word per Latin word, never varied.
- Address: the letters are *Compresbytero Timotheo Dionysius presbyter* → "To the fellow presbyter Timothy, Dionysius the presbyter" (as our English); Charles is *Vos* (E28); Epp. to named persons per Pattern 17.
- Column anchors exactly as in the Latin, same order, including the non-monotone steps listed in `SETUP.md` §1.

## Do not
Do not consult Corderius's Latin (PG 3), Jeauneau's or any modern translation in the text. Do not copy sentences from our Dionysius English. Do not soften Eriugena or Floss. No `[sic:]` on a single letter in PL 122.

## Report (end of stint)
Leaves read with corners; VL and NOTAE found per leaf against `FOOT-INVENTORY.tsv`; `[gr:]` count per chunk; every term chosen that is not in the GLOSSARY, with the Greek behind it (a TERMS table, for harmonisation); every TEI/plate difference (patches proposed per E11); anything in the card that did not fit the page.
