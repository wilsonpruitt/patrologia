# E8 round-2 harmonisation (Opus harmoniser, 2026-12-09)

**Scope.** All 30 translated chunks: round 1 (S1a 0000–0003, S3 0014–0018, S5 0025–0029, already harmonised once) and round 2 (S1b 0004–0009, S4 0019–0024, S6 0030–0033). They were made one hand by Latin lemma under `GLOSSARY.md` §§ R1, R2, R2-c and R3. The new rulings are in **`GLOSSARY.md` § R4**.

Every change was an exact, unique string replacement in the English or in a cruces file, logged one per line. No negation was added or dropped. No Latin, `data/*`, scripts, `reports/*.tsv|json`, column anchors or heads' Latin were touched.

**One exception, by the coordinator's instruction:** the frontmatter of 0031 and 0033 was re-copied byte for byte from the re-chunked Latin twins. In 0031 `words` went from 1511 to 1510; in 0033 from 846 to 848. The coordinator also asked for an English `## CHAPTER IV … (cont.)` head in 0033. It was already there: S6 wrote it, and the backup taken before this pass has it. So nothing was added.

**Scratch files:** `/private/tmp/claude-501/s/958591025633/scratchpad/e8-harm2/`. It holds:
- `bak/`: the English before this pass;
- `edits.log`: every replacement;
- `counts.py`, `before.json`, `after.json`: the counts;
- `verify-final.txt`: the verifier output.

## 1. § R3 applied everywhere

| lemma | change | sites |
|---|---|---|
| *aestimo* | "I think", "I judge", "judge", "deemed", "as is reckoned", "as is thought" → "esteem" forms | **S1a** 1033A. **S3** 1074D, 1075A, 1077A, 1078C, 1083A, 1083D, 1084B, 1085A, 1085C. **S5** 1120A, 1120C ×2, 1127D. S1b and S4 already had "esteem" |
| *hostia* | "sacrifice" → "victim". *hostiarum sacrificatio* is now "the sacrifice of the victims" | **S3** 1076D. **S4** 1094A, 1094C (text and `[gr:]`), 1096A, 1097C, 1102A, 1102B, 1107A |
| *diligere* | "love" → "cherish" | **S1a** 1031B. **S1b** 1046A; 1051B ("that loves God diligently" → "that cherishes God"). **S3** 1074B–C ×2 (John 14:23), 1075B. **S4** 1107D (1 Cor 2:9) |
| *fovere* | "cherished" → "fostered", to keep "cherish" for *diligere* | **S6** 1136B |
| *sicsic* | "thus thus" → "thus-thus", with a T note per work | **S1b** 1050C (note added). **S6** 1136B (note reworded) |
| *ypopheta* and its family | *ypofetic* / *ypopheta* / roman "ypophetic(ally)" → *ypophetic* / *ypophet* / *ypophetic(ally)*, italic | **S1b** 1056C. **S4** 1109B–C ×3 |
| *universitas* | "universality" or "universe" → "totality". *universum* keeps "universe" | **S4** 1097A, 1099B. **S5** 1126A. **S6** 1131B, 1133B, 1139A |
| *quies* / *requiescere* | "rest" → "repose" for *quies*; "repose" → "rest" for *requiescere* | *quies*: **S3** 1074C, 1085C; **S5** 1115C. *requiescere*: **S1b** 1042A |
| *incognitus* (§ R2-c) | "unknown" → "uncognised"; "super-unknown" → "super-uncognised" | **S5** 1116A, 1116B, 1116C ×2, 1121C, 1124B, 1128A (text and `[gr:]`) |

These were already conformed, so no change was needed:
- *rationalitas* / *rationabilitas*;
- *distinctio* / *discretio*;
- *amare* and its family;
- *kyriarchy* / *exusiarchy* in roman;
- *theogenesia*, *anadochus*, *metalepsis*, *poderis*, *archas* in italic;
- heads. Every English head matches the Latin's form ("CHAPTER ONE" for *CAPITULUM PRIMUM*, numerals where the Latin prints numerals). This was checked over all 30 chunks.

## 2. Cross-stint terms (§ R4)

| lemma | change | sites |
|---|---|---|
| *arbitror* "reckon" (E3 row 194) | "judge", "think", "judging" → "reckon" forms | **S1a** 1032B. **S5** 1121B, 1122A, 1127A. **S6** 1128D, 1134C, 1134D, 1145B, 1146D |
| *anteperfectus* "anteperfect" (E3 row 156) | "before-perfect" → "anteperfect" | **S1b** 1046C, 1052B, 1059B |
| *princificus* "princific" (E3 row 142) | "prince-making" → "princific" | **S1b** 1056A |
| *medietas* "mediacy" (E3 row 195) | "mediation" or "middle" → "mediacy" | **S1b** 1054C, 1056B. **S3** 1075D |
| *manuducere* "lead by the hand" (E3 row 91) | "manuduced" / "manuducing" → "led" / "leading by the hand" | **S3** 1076B, 1085C |
| *aspectus* "aspect" | "sight" → "aspect" | **S3** 1080C |
| *energumeni* "energumens" | "the defiledly possessed" → "the energumens defiledly" | **S4** 1091B |
| *existens* "existing" (§ R2) | "being" → "existing" | **S6** 1137D, 1144B |

**The three TERMS tables compared.** They agree with each other wherever they overlap: *conversatio*, *pontifex*, *summus sacerdos*, *eloquia*, *ierarchia*, *teleta*, *optimum* / *bonum*, *invisibilis*, *Potestates* / *potestas*, *Virtutes* / *virtus*, *Principes* / *principatus*, *animalis*, *coadunatus* "co-unified".

The Greek behind every row was checked by script against `src/greek`. Eleven of S4's Greek entries (all from memory) and two of S6's were wrong. They are corrected in § R4 (marked †) and in the cruces files.
- **S4:**
  - *aestimo* = οἶμαι / οἴομαι. ἡγοῦμαι does not occur.
  - *hostia* = τελετή.
  - *sacrificatio* = ἱερουργία. θυσία does not occur in EH.
  - *odorifer* = εὔοσμος.
  - *formosissimus* = κάλλιστος.
  - *deividus* = θεοπτικός.
  - *multividus* = πολυθεάμων.
  - *multivius* = πολύπορος.
  - *superpositus* = ὑπερκείμενος.
  - *coadunatus* = ἑνιαῖος.
  - *superfirmans* stands against the printed ὑπερβεβηκυιῶν, which already has a `[gr:]`.
- **S6:**
  - *distinctio* at 1133A = ἀσυμμιξία.
  - *universalitas* at 1134A = ὁλότης.
- No new `[gr:]` was fired on these corrections. In each, the Latin either already carries a `[gr:]` or does not differ in sense.

## 3. First-use notes (one per work)

| change | site | `[gr:]` |
|---|---|---|
| **Added** the CH T note for *sicsic*: `[gr: Migne's Greek ἔχουσαν ὡσαύτως ἀεὶ, "holding ever in the same way": *sicsic*, "thus-thus", renders ὡσαύτως throughout this work]`. The Greek was checked against `src/greek` and `raw/kraken/dionysius-ch/checked/p-0103.txt` | 0007, 1050C (PG 3.205C) | +1 |
| **Reworded** the DN *sicsic* site so that it also serves as the T note: "*sicsic*, "thus-thus", which renders ὡσαύτως throughout this work (1142C, 1145A), answers ὡς αὐτός read as that one word" | 0030, 1136B | 0 |
| **Reworded** the three *interpretatio* notes to the one standing form, "renders σκοπός, "aim", throughout this work". The 0025 one sits in the CH. I head line, so that `##` line's text changed inside its `[gr:]` only. The head's own words are unchanged | 0005, 1044C; 0015, 1074B–C; 0025, 1113 head | 0 |

**Duplicates and per-site `[gr:]` resting only on a standing equivalent:** none in rounds 1–2. Every round-2 `[gr:]` that quotes ἀγαθός, καλός, νοητός, ἕνωσις, διάκρισις, ἑνόω or σκοπός fires on something else (30 were checked).

**Still owed:**
- CH: *adunare* and *discretio* (CH I–X has neither for ἑνόω or διάκρισις).
- MT and Epp.: all of them.

## 4. Cruces

Each of `cruces-S1a/S1b/S3/S4/S5/S6.md` gains a "Harmonisation R2" section. It lists every changed text site, and every added or reworded `[gr:]` with its PL and PG 3 columns.

Lines that the changes made false were amended in place:
- S1b: the 1050C, 1056C, 1059B and *princificus* rows;
- S4: the 1094C `[gr:]` row and the § 5 *aestimo* and *hostia* bullets;
- S5: the *ignotus* / *incognitus* line;
- S6: the 1136B `[gr:]` row.

No `[gr:]` was removed.

## 5. Counts (scripted, before → after)

The method is the same as in R1:
- **Negation words** (not, no, nor, neither, never, nothing, none, nobody, nowhere, nought, naught, cannot, n't) are counted twice: in the running text with `[gr:]` and `[nt:]` stripped (nested-bracket aware), and over the whole body.
- **Anchors** are the exact sequence of column anchors, compared before and after, and against the Latin twin.

| chunk | neg text | neg all | `[gr:]` | `[nt:]` | anchors (= Latin) | heads | frontmatter (= Latin) |
|---|---|---|---|---|---|---|---|
| 0000 | 3 → 3 | 3 → 3 | 0 → 0 | 0 → 0 | same ✓ | same | same ✓ |
| 0001 | 20 → 20 | 20 → 20 | 0 → 0 | 2 → 2 | same ✓ | same | same ✓ |
| 0002 | 35 → 35 | 37 → 37 | 0 → 0 | 4 → 4 | same ✓ | same | same ✓ |
| 0003 | 6 → 6 | 6 → 6 | 8 → 8 | 10 → 10 | same ✓ | same | same ✓ |
| 0004 | 35 → 35 | 37 → 37 | 7 → 7 | 10 → 10 | same ✓ | same | same ✓ |
| 0005 | 5 → 5 | 5 → 5 | 2 → 2 | 1 → 1 | same ✓ | same | same ✓ |
| 0006 | 13 → 13 | 14 → 14 | 3 → 3 | 15 → 15 | same ✓ | same | same ✓ |
| 0007 | 12 → 12 | 12 → 12 | 1 → **2** | 4 → 4 | same ✓ | same | same ✓ |
| 0008 | 8 → 8 | 8 → 8 | 0 → 0 | 7 → 7 | same ✓ | same | same ✓ |
| 0009 | 14 → 14 | 14 → 14 | 2 → 2 | 9 → 9 | same ✓ | same | same ✓ |
| 0014 | 13 → 13 | 15 → 15 | 26 → 26 | 2 → 2 | same ✓ | same | same ✓ |
| 0015 | 14 → 14 | 19 → 19 | 16 → 16 | 5 → 5 | same ✓ | same | same ✓ |
| 0016 | 17 → 17 | 20 → 20 | 15 → 15 | 1 → 1 | same ✓ | same | same ✓ |
| 0017 | 4 → 4 | 6 → 6 | 7 → 7 | 0 → 0 | same ✓ | same | same ✓ |
| 0018 | 37 → 37 | 46 → 46 | 26 → 26 | 11 → 11 | same ✓ | same | same ✓ |
| 0019 | 0 → 0 | 1 → 1 | 1 → 1 | 0 → 0 | same ✓ | same | same ✓ |
| 0020 | 24 → 24 | 36 → 36 | 21 → 21 | 3 → 3 | same ✓ | same | same ✓ |
| 0021 | 16 → 16 | 21 → 21 | 5 → 5 | 4 → 4 | same ✓ | same | same ✓ |
| 0022 | 22 → 22 | 23 → 23 | 1 → 1 | 0 → 0 | same ✓ | same | same ✓ |
| 0023 | 20 → 20 | 22 → 22 | 3 → 3 | 3 → 3 | same ✓ | same | same ✓ |
| 0024 | 27 → 27 | 30 → 30 | 5 → 5 | 9 → 9 | same ✓ | same | same ✓ |
| 0025 | 15 → 15 | 20 → 20 | 12 → 12 | 3 → 3 | same ✓ | same* | same ✓ |
| 0026 | 24 → 24 | 29 → 29 | 9 → 9 | 84 → 84 | same ✓ | same | same ✓ |
| 0027 | 45 → 45 | 47 → 47 | 5 → 5 | 13 → 13 | same ✓ | same | same ✓ |
| 0028 | 11 → 11 | 12 → 12 | 2 → 2 | 1 → 1 | same ✓ | same | same ✓ |
| 0029 | 26 → 26 | 27 → 27 | 7 → 7 | 1 → 1 | same ✓ | same | same ✓ |
| 0030 | 59 → 59 | 71 → 71 | 28 → 28 | 9 → 9 | same ✓ | same | same ✓ |
| 0031 | 85 → 85 | 95 → 95 | 8 → 8 | 0 → 0 | same ✓ | same | re-copied ✓ |
| 0032 | 105 → 105 | 130 → 130 | 17 → 17 | 2 → 2 | same ✓ | same | same ✓ |
| 0033 | 50 → 50 | 70 → 70 | 11 → 11 | 2 → 2 | same ✓ | same | re-copied ✓ |

- **Negations are unchanged in every chunk,** in the running text and in the notes. The one replacement that touches a negated clause, 1120C "we do not judge" → "we do not esteem", keeps its "not".
- `[gr:]`: total 248 → 249. The only addition is the CH *sicsic* T note in 0007.
- `[nt:]`: unchanged.
- \* 0025: the `##` CH. I line differs only inside its `[gr:]` (the *interpretatio* rewording).

**Verifier.** `node scripts/verify-english.mjs 9184` exits 1. Its only failures are the 19 untranslated chunks (`MISSING English chunk`: 0010–0013, 0034–0048). The 30 translated chunks report no errors. The one note line is: "24 supplied em-dashes (0.8/chunk; corpus median 5.3). Migne prints none".

## 6. For the coordinator

1. **⚑ *hostia*: § R3 against E3.** § R3's "victim" overrides E3 GLOSSARY row 99, which says *hostia* is "sacrifice, never victim" for the *Expositiones* and rests on Eriugena's etymology there. That is applied here. Confirm that the two works are meant to differ.
2. **⚑ *hostia* renders τελετή.** It does at 1076D, 1094C and 1096A, and probably at every EH site. If rounds 3–4 confirm it, *hostia* = τελετή may be ruled a standing equivalent. The two per-site `[gr:]` at 1076D and 1094C would then go.
3. **⚑ *sacrificium* collides with *sacrificatio*.** Both are "sacrifice", and both render ἱερουργία (round-1 sites 1073C, 1078D, 1082D). E22 wants a second English. "Offering" is taken by *oblatio*. Not changed; needs a ruling.
4. **⚑ *metalepsis*.** It is italic here under § R3. E3 row 168 has it roman.
5. **⚑ Left unchanged, flagged:**
   - 1111A *diligens defendere* "lovingly": the Latin may be the adjective;
   - 0002 1033C *medietatum* "middles" (Praefatio);
   - *beneolentia* "fragrance", which breaks the calque set.
6. **Owed T notes:**
   - CH *adunare* and *discretio*. CH has no more chunks after S2's 0010–0013, so check there.
   - Every equivalent in MT and Epp.
7. **Frontmatter.** 0031 and 0033 were re-copied from the Latin. The 0033 `(cont.)` head was already present, so nothing was added.
