# BLIND FIXES A8: 11577, Walter of St Victor, *Contra IV labyrinthos Franciae* (Bulaeus's excerpts), fixer F2 (Opus), 2026-12-14

## Scope

**Reports fixed:**
- `data/briefs/VICA-BLIND-READ-B.md`, its 11577 items: F1–F7, M2–M4, and the stray ⟦s1⟧.
- `data/briefs/VICA-BLIND-READ-C.md`, all of it: A-1 to A-14, D-1 to D-15, and the 4 register items.
- The R5 obligation: every remaining A8 `[sic:]`.

**Binding rules:**
- `RUN.md`: "Fixer rulings" 1–5 and R1–R5.
- `GLOSSARY.md` § A8.
- `translation-style.md` Patterns 7a, 8, 11, 12, 14, 17 and 18.

**Method.**
- Each finding was decided on the Latin (`src/latin/11577/`) before the cruces were opened.
- Fathers and Masters were checked by grep in `sources/pl/tei/`, and the Vulgate in `sources/vulgate/clementine-flat.txt`.
- Every Migne-class site was read in both PL 199 copies at 300 dpi, with the corners read first:
  - copy a: `patrologiaecurs145unkngoog`, (odd col + 39)/2;
  - copy b: `patrologiaecurs10unkngoog`, (odd col + 35)/2.
- The pages newly rendered this pass (a585, a590–592, a597, a603; b583, b589, b590, b595, b601) had their corners checked. All agree with the maps.
- The reads are in `BLIND-FIXES-A8-READS.json`: 17 visits per copy, in `data/plate-reads.json` entry shape, for the integrator to merge.

**Files changed:**
- 28 targeted replacements in 13 English chunks, each asserted to match exactly once (`scratchpad/vicA-F2/tools/apply.py`, `log.json`).
- `cruces-S4/S5/S6.md`: one «Blind-read fixes A8» section appended to each.

**Not touched:** the Latin, `data/plate-reads.json`, anchors, `[n:]`, heads, frontmatter, any other work.

**Backup:** `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-F2/bak/11577/`.

## Negation findings (first, ruling 2)

| # | col | decision | was → now | neg (sentence) |
|---|---|---|---|---|
| B F1 | 1137B–C | **APPLY** | "these, neither joined nor disjoined, are man" → "these are man neither joined nor disjoined" (*nec … nec* negates the predicate; the old order read as a concession) | 2 → 2 |
| C A-2 | 1155B | **APPLY-MOD** | "who suffers the sins … not only to be impiously inquired into, but not even to be heard of" → "who does not suffer the sins of the Mother to be, not only impiously inquired into, but even heard of" (*non solum … sed nec … patitur* negates both members). The reader's wording ("not only does not … but does not") would have added a third negative, so it was not used. | 2 → 2 |
| C A-4 | 1161A | **APPLY** | "God, not as he is man, is something" → "God, as he is man, is not something, but of some kind". Peter, TEI 11777: *sicut Socrates non secundum quod est albus est aliquid, sed alicujus modi*. | 1 → 1 |
| C A-5 | 1157A | **APPLY-MOD** | "The Word did not sin, which freed …, so that …" → "The Word, which freed the sins of others, did not sin in such a way that, changed into flesh, it should offer itself for itself" | 1 → 1 |
| C A-6 | 1168C | **APPLY-MOD** | "never existed … , so that … it could rightly be called" → "never existed … in such a way that … it could rightly be called" | 1 → 1 |

## Errors

**Applied:**
- **C A-1, 1160C** *quod nullus*. **APPLY-MOD.** "which no one holds" → "which no one [can do]".
  - Peter's own text (TEI 11777, PL 211.1220B–C) reads *quod nullus potest*. Both plates print *quod nullus.* with no *potest*.
  - The supplied "holds" made Peter disown his master. The verb now comes from the source, bracketed.
  - Negation 1 → 1.
- **C A-3, 1166C** Manichees. **APPLY.**
  - *licet negent* governs *de femina natum* only; the participles are the object of *non audent nec possunt negare*.
  - Now: "although they deny that their Christ was born of a woman, because they dare not and cannot deny that he spoke, suffered and died a man, say that he simulated all things by magic".
  - The reader's added "yet" was not used. Negations 2 → 2.
- **C A-9, 1166C** *sicut novus evangelista*. **APPLY-MOD.** "as does the new evangelist" → "as the new evangelist". "Does" invented a second man.
- **C A-10, 1150A** *religiosi existimant credi*. **APPLY.** "and think they are believed religious if it is said…". *religiosi* is nominative with the heretics.
- **C A-11, 1144C** Leo. **APPLY-MOD.** "what body of Jesus he, having entered with the doors shut, brought to the sight of the disciples".
  - *ingressus* is masculine and *corpus* is the object. The printed genitive *Jesu* stays "of Jesus"; Leo (TEI 7630) has *Jesus*.
- **C A-13, 1149C** *uti non esse nec aliquid sit*. **APPLY.** "then it follows that he neither is, nor is something". The construction is consecutive. Negations 2 → 2.
- **B F2, 1136B** *nunquam retractandam*. **APPLY-MOD.** "never to be reconsidered".
  - s11 *aut retractentur* is left "or be retracted": withdrawn, beside "not be believed", which is coherent.
- **B F4, 1134B.** **APPLY.** "and to know is to be [d: is to be]: From whom he has essence, from it knowledge".
  - Both plates print *scire vero esse est esse … ab illa scientia*. Augustine (TEI 7323) has *scire vero esse … ab illo*.
  - The English had dropped *est esse* and conformed *illa* (7a″). The doubling is now marked (Pattern 11) and the pronoun is rendered as printed.
- **B F5, 1129C** cap. 9. **APPLY-MOD.** "but that his garment only is present". *ejus* is the Word's (cf. cap. 13); *inest* means "is present".
- **B F6, 1132B** *tota est unio*. **APPLY.** "that the union of man and God is whole".

**Rejected:**
- **B F3, 1135A.** Both plates point *nihil est Christus,* and *ipse qui loquitur,*. The construal with Christ as subject matches the condemned *Christum nihil esse secundum hominem* (1136B).
- **B F7, 1135C.** Both plates print *Filius, Dei carnem*. Pattern 8 carries the pointing; crux only.
- **C A-7, 1147D.** Both plates print Num 23:19 with no question marks. Pattern 8 forbids supplying a mark. The S5 crux already tells the reader the verse is rhetorical (Clementine on disk: *et non faciet ? … et non implebit ?*).
- **C A-8, 1154C.** The subject is unexpressed. The schoolman ("neither heretic nor Catholic: he fears … yet believes") is as live as *catholica*, and "he" keeps the Latin open.
- **C A-12, 1159B.** Both plates print *vere Catholica*. The literal sense is coherent: Augustine's humility retracted even things that were in truth Catholic. Walter has just cited the *homo Dominicus* scruple (Retract. I.19, TEI 7295).
- **C A-14, 1159C** cap. 11. The English mirrors an elliptical Latin. The proposed "neither … nor" would add a negation (Latin *nec* ×1).

## Migne-class (both copies read; Pattern 18 `[cj:]` only where a real word misleads AND a source on disk supports)

| # | col | plate a / b | decision | source |
|---|---|---|---|---|
| B M2 | 1137C | *immortale* / same, mid-line | **`[cj: *immortale*; read *mortale*, "mortal"]`** | Augustine *animal rationale mortale*, TEI 7289, 7293 |
| C D-9 | 1145D | *vetus* / same | **`[cj: *vetus*; read *verus*, "true"]`** ("every old man" = the Pauline old man) | Lombard TEI 11468 *omnis verus homo* |
| C D-6 | 1157C–D | *Nam qui pro se oblatione …* / same | **`[cj: *qui pro se oblatione*; read *qua pro se oblatione*, "for what oblation would he need for himself"]`**; the plate's period kept | Cyril, TEI 8222 (PL 84.156C), 9324 |
| C D-13 | 1169D | *Dominus homo* / same | **`[cj: *Dominus homo*; read *Dominicus homo*, "the Lord's man"]`** | Augustine Retract. I.19, TEI 7295; Walter's cap. 25 |
| C D-14 | 1170A | *habitum* / same | **`[cj: *habitum*; read *halitum*, "breath"]`** ("habit" reads as the theory's term) | Jerome TEI 7170 |
| C D-5 | 1156D | *initium dierum neque vitae* / same | **`[var: Vulg. *neque initium dierum, neque finem vitae habens*, …]`**: Scripture, so Pattern 14, not 18. "having beginning of days" reverses the verse, so it passes A8-6's change-of-sense test inside the conflation. | Clementine Heb 7:3 |
| C D-1 | 1148C | *multa* / same | **crux only** ⚑ | none on disk (Walter's own) |
| C D-2 | 1151B | Jerome abridged / same | **crux only** (an omission, not a word) | Jerome ep., TEI 7132 *Nec bonis adversariorum … detrahendum est* |
| C D-3 | 1149D | *non est Deus* / same | crux only | none |
| C D-4 | 1152C | *visibilitate* / same | crux only (Walter calls the clause *Catholicum*; 10722 also prints *visibilitate*) | Gennadius *versibilitate* (10602 etc.) |
| C D-7 | 1164B | *si* / same | crux only | none |
| C D-8 | 1164C | *non Filius* | earlier ruling stands | — |
| C D-10 | 1143D | *meretricibus* / same | crux only | none |
| C D-11 | 1168C | *abjectio* / same | crux only | none |
| C D-12 | 1166D | *nos … nos* / same | crux only | none |
| C D-15 | 1167B | *ab [abs]* (Migne's bracket) / same | crux only | — |
| B M3 | 1140C | *tria sunt ei unita* / same | crux only | none |
| B M4 | 1132B | *Aliud est … aliud est homo* / same | crux only | none |

⚑ **D-1 for the coordinator.** This is A8's strongest internal case. The sentence's own *nullo modo duplex vel multiplex* and the *quamvis … tamen* contrast both point to *nulla*. So does the next sentence: honour paid to a part is paid to the whole, so there is ONE worship.

As printed, the English asserts the double adoration that Walter refutes. It is held at crux only under ruling 3, because no source is on disk. A promotion on internal control, like 1130B–C and 1133A, is your call.

## R5: every remaining `[sic:]` (8 → 5)

| col | form | decision | reason |
|---|---|---|---|
| 1136A | *tractatui* | **KEPT `[sic:]`** | A real word with no slot: the sentence lacks a finite verb, and a dative noun cannot be rendered as printed. That is R5's first class (cannot be rendered), not Pattern 18, which needs a construing word. |
| 1147B | *erga* | **KEPT** | A preposition with no object (R5's own example). |
| 1149A | *desineret* | **KEPT** | A real verb with no construction with the acc. + inf. that follows, so it cannot be rendered as printed. |
| 1151D | *ipse* | **→ `[cj: *ipse*; read *ipso*, "by this very fact"]`** | It construes as a nominative ("he himself") and misleads by introducing a person. Augustine reads *eo ipso* (7727, 8887). |
| 1160A | *penserunt* | **KEPT** | Not a Latin form. |
| 1161D | *libri* | **WITHDRAWN, crux only** | As R5 rules: the point leaves *libr.* (= *libro*) open. Now "as Aristotle in the book." |
| 1164A | *Humanitatis* | **→ `[cj: *Humanitatis*; read *Humanitas*, "humanity"]`** | The genitive construes ("[it] does not make him a what of humanity") but misleads. Peter (11777) has *humanitas*. English "*Of humanity* [cj: …], they say, *does not make him a what*". |
| 1166C | *Abae lardosanctus* | **KEPT** | Not a Latin word (the break hypothesis failed under H2). |

## Register

All four were applied:
- 1164C: "since neither according to the soul, nor …, nor …, did he do anything?" (3 → 3).
- 1165A: "A rational soul belongs to no one except a man, just as neither does a human body" (3 → 3).
- 1160C Damascene: "One may not take … but one may take it of Peter" (1 → 1).
- 1168D *dignatione*: "deigning", as GLOSSARY A8-3 and 1152C.

## Stray ⟦s1⟧ (0000 ⟦p5⟧, Bulaeus citation)

**Not a misalignment; left.**
- The Latin twin has one sentence (⟦p5⟧ ⟦s1⟧).
- The English segmenter splits at "vol.", and `align-sentences` stamps a 1:2 bead's tag before each English piece. Both pieces carry Latin s1.
- `align --write` re-stamps it identically.

## Checks

- `node scripts/align-sentences.mjs 11577 --write`: 177/177 paragraphs sentence-level (100%), ratio 1.13. ⟦p⟧/⟦s⟧ are identical to the pre-pass English in all 14 chunks.
- `node scripts/verify-english.mjs 11577`: **verify OK, 14 chunks** (note: 2 supplied em-dashes, Migne's own; the earlier 0010 `?` warning no longer prints).
- `node scripts/plate-gate.mjs 11577`: **gate OK**, 12 `[sic:]`/`[var:]` markers, all on read columns (the new `[var:]` at 1156D included).
- Marker inventory: `[sic:]` 8 → 5 · `[cj:]` 6 → 13 · `[var:]` 6 → 7 · `[d:]` 1 → 2.
- Non-paragraph lines (frontmatter, heads, blanks) are unchanged in every chunk.

**Negations per chunk** (English, regex not/no/nor/neither/never/nothing/none/nowhere/except/unless/cannot/lest/without/nobody/n't; Latin per reader C's list):

| chunk | LA | EN text before → after | EN incl. markers before → after |
|---|---|---|---|
| 0000 | 47 | 49 → 49 | 49 → 49 |
| 0001 | 67 | 69 → 69 | 70 → 70 |
| 0002 | 60 | 65 → 65 | 65 → 65 |
| 0004 | 40 | 42 → 42 | 42 → 42 |
| 0005 | 58 | 59 → 59 | 59 → 59 |
| 0006 | 85 | 88 → 88 | 88 → 88 |
| 0007 | 51 | 51 → 51 | 51 → 51 |
| 0008 | 45 | 54 → 54 | 55 → **57** |
| 0010 | 72 | 68 → 68 | 68 → 68 |
| 0011 | 176 | 172 → 172 | 172 → 172 |
| 0012 | 39 | 42 → 42 | 42 → 42 |
| 0013 | 40 | 40 → 40 | 40 → 40 |

- 0003 and 0009 were not touched.
- The only change is in 0008 markers: +2 inside the new Heb 7:3 `[var:]` gloss ("neither", "nor": the Vulgate's own *neque … neque*). No negation was added to or dropped from the text.
- Every rewording that moved a negation is in the tables above, with its per-sentence count.

## Counts

- **Reader B, 11 items:**
  - APPLY: F1, F4, F6, M2 (as `[cj:]`).
  - APPLY-MOD: F2, F5.
  - REJECT: F3, F7 (crux).
  - Crux only: M3, M4.
  - Stray ⟦s1⟧: left.
- **Reader C, 29 items + 4 register:**
  - neg 4: APPLY 1 (A-4), MOD 3 (A-2, A-5, A-6).
  - err 10: APPLY 3 (A-3, A-10, A-13), MOD 3 (A-1, A-9, A-11), REJECT 4 (A-7, A-8, A-12, A-14).
  - migne 15: `[cj:]` 4 (D-6, D-9, D-13, D-14), `[var:]` 1 (D-5), crux only 9, prior ruling 1 (D-8).
  - Register: 4 applied.
- **R5:** 2 `[sic:]` → `[cj:]` (*ipse*, *Humanitatis*), 1 withdrawn (*libri*), 5 kept.

## For the coordinator

1. **D-1 (1148C *multa*)**: the strongest internal case for promotion on internal control (see ⚑ above). It is held at crux only under ruling 3.
2. **New `[cj:]` against prior "no marker" cruces:**
   - 1145D *vetus*, 1157C–D *qui*, 1170A *habitum*: each reversed under ruling 3 (a source is on disk).
   - 1137C *immortale* and 1169D *Dominus homo*: new.
3. **R5 departures from your list:**
   - *tractatui* and *desineret* stay `[sic:]`, because neither can be rendered as printed (no construction).
   - *ipse* and *Humanitatis* became `[cj:]`.
   - *libri* is withdrawn, as ruled.
4. **Integrator:** merge `BLIND-FIXES-A8-READS.json` into `data/plate-reads.json` (works['11577'].reads and .second_witness.reads). These are additional "read" visits on columns already "full".
