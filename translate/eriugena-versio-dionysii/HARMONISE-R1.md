# E8 round-1 harmonisation (Opus harmoniser, 2026-12-09)

**Scope.** The English of S1a (0000–0003), S3 (0014–0018) and S5 (0025–0029), made one hand by Latin lemma under `GLOSSARY.md` § R1. The new rulings are written into **`GLOSSARY.md` § R2**. Only targeted string replacements in the English were made. No negation was added or dropped, no Latin, `data/*`, scripts or `reports/*.tsv|json` were touched, and column anchors and heads are unchanged.

One exception, by the coordinator's later instruction: the frontmatter of 0000, 0001 and 0025 was re-copied from the re-chunked Latin twins. Now 0000 `words` is 398, the 0001 head reads *Operum*, and 0025 has `words` 823 and an `incipit` ending "An". English 0000 also gains the banner line "JOHN SCOTTUS'S VERSION OF THE WORKS OF SAINT DIONYSIUS THE AREOPAGITE.", shaped like the 9180 0000 banner. All three frontmatters now match the Latin byte for byte. The other patch sites (*sudicio*, *qui*, *apposui*, *An animum*, *universali*…) were already rendered from the plate by the stints, so no English needed to change.

Backup of the pre-harmonisation English, the count script and the verifier logs: `/private/tmp/claude-501/s/958591025633/scratchpad/e8-harm1/`.

## 1. § R1 applied

### Standing equivalents
**No per-site `[gr:]` was removed.** All three stints had already held back *invisibilis* = νοητός. Every remaining `[gr:]` that quotes ἀγαθός, νοητός, ἕνωσις or διάκρισις fires on something else: a polarity, a construction, or another word. 0014 1072C *de visibilibus* stays fired, because "visible" is the opposite of the equivalence, not the equivalence.

**First-use T notes were added**, written as an English-only `[gr:]` (form: § R2). There are 13, plus the 2 *theosin* notes.

| equivalent | CH | EH | DN |
|---|---|---|---|
| *optimus/bonus* (ἀγαθός/καλός) | 1037C | 1072A | 1112C, capitula IV |
| *invisibilis* (νοητός) | 1039A | 1072B | 1113B |
| *unitas* (ἑνότης, ἕνωσις) | 1037C | 1073A | 1111C, capitula II |
| *adunare* (ἑνόω) | owed | 1088A | owed |
| *discretio* (διάκρισις) | owed | 1084B | 1111C, with *unitas* |
| *theosin* → "deification" | 1039B | 1072B | — |
| *interpretatio* (σκοπός), § R2 ⚑ | — | 1074B–C | 1113 head (reworded) |

### The apparatus-reading rule
- **Added one `[gr:]`.** At CH 1038C, *singulari unitate*, Migne prints ἐνδότητος "inwardness" and records Memmius's ἐνότητος, "followed by Scotus". S1a had left this unfired.
- **Reworded 19 `[gr:]` to the formula** "Migne's Greek prints X; his apparatus records Y (sigla), which the Latin renders". In every one the printed Greek differs in sense, so none was removed.
- **The sites:**
  - EH: 1071C, 1072B, 1075B, 1075C (×2), 1076A, 1077B, 1078D, 1079A, 1080A, 1080C, 1081B, 1082D, 1084D, 1085A.
  - DN: 1117C, 1123C, 1124D, 1128B.
- **Twelve of these were newly found.** S3 had named only 3 apparatus readings and S5 had named 4. A script mapped every `[gr:]` quote to the `[n:]` notes within its span in `src/greek`, and turned up these sites where Migne records Sc. (or M.) with exactly the reading the Latin renders. Examples: 1079A *tanquam Deus* = Θεός (M. Sc.); 1082D *regione* = χώρᾳ (M. Sc.); 1084D *vincula* = δέσματα (M. Sc.); 1076A *erigentem* = ἀνωθοῦντα (M.).
- ⚠ The apparatus strings are quoted from `src/greek`. `raw/kraken/*/checked/` holds the text column only, so they could not be controlled there by script.

### Ruled terms

| lemma | change | sites |
|---|---|---|
| *conversatio* | "conversation" → "way of life"; *similiter conversantes* "like-conversing" → "living alike" | 1075D, 1077A, 1081B, 1082B, 1082C, 1088D; 1084B |
| *theosin* | *theosis* → "deification" + T note giving *theosin* | 1039B, 1072B |
| *dilectio* | *dilectioni vestrae* "your love" → "your dilection" | 1025 (Test. I) |
| *principium* (time) | "principle" → "beginning" | 1086D, 1087A |
| *adunare* | "uniting" / "unite" → "making … one" / "make one" | 1088A, 1118A |
| *discretio* | "discretion" → "distinction" | 1084B |

Already conformed, so no change was needed:
- *ierarchia* lower case (the capitals left are book titles);
- Princes / Principalities / the Mighty;
- *amor* / *caritas*;
- *animalis*;
- *teleta* italic;
- *consummatio* / *perfectio*;
- *summus sacerdos* "high priest", *pontifex* "pontiff";
- *subsistentia*;
- *praevisa* / *provisa*;
- *collocatio*, *supercollocare*.

### Scripture locators
- *Eccle./Eccles.* occurs three times, all S5 (1117C XVIII, 1118A XLIII, 1118B XXIV). All three must be Ecclesiasticus: Ecclesiastes has 12 chapters. Kept.
- Kings follow the Vulgate count; Psalms, *Apoc.* and *Paral.* are as printed; slips are carried.
- No change was needed.

### `vl-prose` classes: held for the integrator, wording ready
The Latin twins now carry injected notes, and these rows are still plain `vl`. An English `[nt:]` added now would break the verifier's note parity. Reclass each row with the `+` key and re-inject, then insert:

| stint / leaf | chunk, Latin anchor | English `[nt:]` |
|---|---|---|
| S1a n556 VL 5 | 0003 banner, after *AREOPAGITAE* (EN after "THE AREOPAGITE*") | `[nt: E, in red letters: *In this volume are contained the books of Saint Dionysius the Areopagite*.]` |
| S1a n556 VL 8 | 0003, *CAPITULA LIBRI PRIMI* (EN "THE CHAPTERS OF THE FIRST BOOK.") | `[nt: E *These are the chapters in this [book] On the Celestial Hierarchy, fifteen in all*.]` |
| S1a n555 VL 9 | 0002, *aliisque* (1033B) | `[nt: Wrongly E *aliosque*.]` |
| S3 n573 VL 8 | 0014, *INCIPIUNT CAPITULA DE ECCLESIASTICA IERARCHIA* | `[nt: E *These are the chapters in this [book] On the Ecclesiastical Hierarchy*, seven in all.]` |
| S5 n594 VL 7 | 0025, after *TIMOTHEO DIONYSIUS presbyter.* | `[nt: E *Of Dionysius the Areopagite, bishop of Athens, to Timothy, bishop of Ephesus, on the Divine Names*. To the fellow presbyter, and so on.]` |
| S5 n594 VL 8 | 0025, *INCIPIUNT CAPITULA DE DIVINIS NOMINIBUS* | `[nt: E *And these chapters are in this [book] On the Divine Names*, thirteen in all.]` |

n557 VL 1 (*episcopum de caelesti Ierarchia*) is a title reading, not a sentence, and stays `vl`.

## 2. Cross-stint lemmas (§ R2)
The full table is in `GLOSSARY.md` § R2. Changes made under it:
- *corrationabilis/-iter*: "co-rational" and "corational(ly)" → "co-reasonable/-ly" (E3 row 162). Sites: 1039B, 1115C, 1122B.
- *substantificus*: "substantific" → "substance-making" (E3 row 143). Sites: 1115B, 1123C.
- *virtus*: *ut virtus* (ὡς ἡ δύναμις) "virtue" → "power" (E3 row 57). Site: 1078D.
- *participium*: "participation" → "partaking" (E22). Sites: 1122C, 1123B.
- *existens*: "existent" → "existing". Site: 1117B.
- *interpretatio* for σκοπός: made a standing note in EH and DN (⚑ for the coordinator).
- *collocare* "place" and *adunatim* "all together" were recorded with no change.

## 3. 1128A, S5's open case: fired
*Etenim si non et a meipso eloquerer* stands against εἰ μὴ καὶ ἐμαυτοῦ ἐπιλέλησμαι.
- Test 2 does not apply: the Latin construes.
- Test 1 applies: the condition the Latin asserts, speaking out from himself, is a different fact from the Greek's, having forgotten himself.
- Both sides carry one negation, so this is not a polarity case.
- Note: `[gr: Migne's Greek εἰ μὴ καὶ ἐμαυτοῦ ἐπιλέλησμαι, "unless I have forgotten even myself": the Greek's condition is about forgetting, the Latin's about speaking out; both carry the one negation]`.

## 4. Cruces files
Each cruces file now has a harmonisation section listing every added or reworded `[gr:]` with its PL and PG 3 columns. No `[gr:]` was removed, so no line is marked removed.
- `cruces-S1a.md`: new §E. The "not fired: *unitate*" bullet is struck through and marked fired.
- `cruces-S3.md`: new §6. The *theosis* entry in §5 is struck through.
- `cruces-S5.md`: new section. The "not fired: 1128A" bullet is marked fired.

## 5. Counts (scripted, before → after)

Method:
- **Negation words:** not, no, nor, neither, never, nothing, none, nobody, nowhere, cannot, n't. They are counted in the running text with `[gr:]`/`[nt:]` stripped ("text"), and over the whole body ("all").
- **Anchors and heads:** the sequence of column anchors and the list of `#` lines are compared exactly.

| chunk | neg text | neg all | `[gr:]` | `[nt:]` | anchors | heads |
|---|---|---|---|---|---|---|
| 0000 | 3 → 3 | 3 → 3 | 0 → 0 | 0 → 0 | same | same |
| 0001 | 20 → 20 | 20 → 20 | 0 → 0 | 2 → 2 | same | same |
| 0002 | 35 → 35 | 37 → 37 | 0 → 0 | 3 → 3 | same | same |
| 0003 | 6 → 6 | 6 → 6 | 3 → 8 | 8 → 8 | same | same |
| 0014 | 13 → 13 | 15 → 15 | 22 → 26 | 1 → 1 | same | same |
| 0015 | 14 → 14 | 18 → **19** | 15 → 16 | 5 → 5 | same | same |
| 0016 | 17 → 17 | 20 → 20 | 15 → 15 | 1 → 1 | same | same |
| 0017 | 4 → 4 | 6 → 6 | 7 → 7 | 0 → 0 | same | same |
| 0018 | 37 → 37 | 46 → 46 | 24 → 26 | 11 → 11 | same | same |
| 0025 | 15 → 15 | 20 → 20 | 9 → 12 | 1 → 1 | same | same* |
| 0026 | 24 → 24 | 29 → 29 | 9 → 9 | 84 → 84 | same | same |
| 0027 | 45 → 45 | 47 → 47 | 5 → 5 | 13 → 13 | same | same |
| 0028 | 11 → 11 | 12 → 12 | 2 → 2 | 1 → 1 | same | same |
| 0029 | 26 → 26 | 27 → 27 | 6 → 7 | 1 → 1 | same | same |

- **Negations in the running text did not change in any chunk.** The one change in "all" (0015, +1) is inside a reworded `[gr:]` note: "the sentence still does not construe" (1075C).
- `[gr:]` totals: S1a 3 → 8, S3 83 → 89, S5 31 → 35.
- \* The 0025 head text is unchanged. The only difference on that `##` line is the wording of the `[gr:]` that S5 had already placed in the CH. I head.

`node scripts/verify-english.mjs 9184` exits 1. Its only errors are the 35 untranslated chunks (`MISSING English chunk`: 0004–0013, 0019–0024, 0030–0048). The 14 round-1 chunks report no errors. The one note line is: "14 supplied em-dashes (1.0/chunk; corpus median 5.3). Migne prints none".

## 6. For the coordinator
1. **T-note form.** The § R1 "T note" is written as an English-only `[gr:]`, because no other English-only marker takes Greek. Confirm, or name another marker.
2. **⚑ *interpretatio* = σκοπός as a standing equivalent** (2 of 2 sites).
3. **Owed T notes:**
   - *adunare* in CH and DN: no round-1 site renders ἑνόω. DN 1118A *adunabunt* renders ἐφαρμόσει and S5 weighed it.
   - *discretio* in CH.
   - All five equivalents in MT and Epp.
   These fall to whichever later stint meets the first site.
4. **Six `vl-prose` reclasses for the integrator** (§1 table). The English `[nt:]` goes in after the re-injection.
5. **Open E22 question:** *ignotus* and *incognitus* are both "unknown" (S5).
6. **Not checked here:** S1a's question about the stop at 1035A *causas; et causativas*. It needs the plate.
