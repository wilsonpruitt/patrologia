# E8 round-3 (final) harmonisation (Opus harmoniser, 2026-12-09)

**Scope.** All 49 English chunks of PL 9184 (0000–0048), S1a–S9, and the ten cruces files. The binding rules are GLOSSARY §§ R1–R6, with the new § R7 written by this pass.

Every change was an exact, unique string replacement in the English or in a cruces file, logged one per line. Supplied words were changed ( ) → [ ] by a script that skips notes, and *substituere* by a script that skips notes and italics. No negation was added or dropped. No Latin, anchor, `data/*`, script or `reports/*.tsv|json` was touched. Eriugena was never corrected toward the Greek.

**By the coordinator's instruction:**
- The frontmatter of 0013, 0036, 0038, 0042, 0043 and 0044 was re-copied byte for byte from the Latin twins. The heads are unaffected: the 0038 *magno* already read "great", and 0043's ἀποφατικαί is rendered "apophatic".
- In 0048, verse 1 "By noble patrons once thou hadst been built:" now begins its own paragraph.
- The integrator's `[nt:]` for n573 VL 4 in 0013 was left as it stands.

**Scratch files:** `/private/tmp/claude-501/s/958591025633/scratchpad/e8-harm3/`. It holds:
- `bak/`: the English and cruces before this pass;
- `edits.log`: every replacement, as JSON;
- `rep.py`, `e1.py`–`e11.py`: the edit scripts;
- `counts.py`, `before.json`, `after.json`: the counts;
- `align2.py`, `dp.py`, `terms.py`: the Latin–Greek counts;
- `verify-final.txt`: the verifier output.

## 1. §§ R5–R6 applied everywhere

| lemma | change | sites |
|---|---|---|
| *hostia* (§ R5 over R3) | "victim" → "sacrifice", in the text and in the 1094C `[gr:]` gloss | **S3** 1076D. **S4** 1094A, 1094C, 1096A, 1097C, 1102A, 1102B, 1107A |
| *sacrificium* | "sacrifice" → "sacrificial act" | **S1b** 1044C. **S3** 1073C, 1078D, 1082D |
| *sacrificatio* | "sacrifice(s)" → "sacrificing(s)". *hostiarum sacrificatio* is now "the sacrificing of the sacrifices" | **S3** 1082C, 1083B, 1084C, 1087C. **S4** 1095D, 1096A, 1097A, 1097C, 1101A, 1101D, 1102B |
| *novissimus*, *novissime* | "last", "lastly" → "newest", "newestly", in every work (E22: *ultimus* is "last") | **S1b** 1040B, 1043C, 1043D, 1050A, 1053C. **S3** 1086A, 1086B. **S5** 1115B. **S6** 1130C, 1137C, 1139C ×4. **S7** 1149D, 1151D, 1157A. **S8** 1165D, 1171A ×3, 1173B, 1174B ×2, 1175A ×2, 1175B (28 sites) |
| *extremus* | "last" → "extreme", so that "last" stays *ultimus*'s | **S1b** 1049A. **S3** 1086B. The Praefatio salutation "the last of those who study sophia" is left (⚑ below) |
| *sophia* | "wisdom" or italic → roman "sophia" | **S1a** 1030A, 1031A, 1038A. **S2** 1067B (was italic). **S5** 1113A. **S9** 1188B, 1191A |
| *potentia* (noun) | "power", "might" → "potency". The adjective *potentia* (plural of *potens*) keeps "powerful" | **S1b** 1042D. **S3** 1087B. **S4** 1106D. S7's 1158B already had "potency" |
| *forma* = κάλλος | pick: **"form"**. A script found that every *forma* site already had "form" in S6 and S8 | no change |
| *formificus* / *formificare* (§ R4, missed in R2) | "form-making", "form-makes" → "formific", "formifies" | **S6** 1130A, 1132A, 1137D, 1146D |
| punctuation | 0040's two "?" → "." (the Latin has full stops). A script check finds the "?" count equal in Latin and English in all 49 chunks | **S8** 1165–1167 |
| supplied words | ( ) → [ ] in running text | **S1b** 145 sites (0004 38, 0005 6, 0006 21, 0007 30, 0008 22, 0009 28) |
| heads | in the Latin's word order, without commas the Latin lacks | CH, EH book heads (comma removed). DN → "THE THIRD BOOK OF SAINT DIONYSIUS THE AREOPAGITE. ON THE DIVINE NAMES." MT → "THE FOURTH BOOK OF SAINT DIONYSIUS THE AREOPAGITE ON MYSTICAL THEOLOGY." Ep. → "DIVERSE LETTERS OF SAINT DIONYSIUS THE AREOPAGITE." DN V running head "On being in which". EH VII heads (0023, 0024) "in those who sleep" |
| capitula | one hand | CH IV "cognomination", VI "Which … which … which", XI "heavenly powers", XII "Why according to men high priests are called angels", XIII "purged". DN V "the existing", IX "same, other, … standing", XI "what [things are] so said". Ep. IX "mixing-bowl" |

## 2. § R7: TERMS unified

The full table is in GLOSSARY § R7. These are the text changes:

| lemma | change | sites |
|---|---|---|
| *ordinatio* | "ordination(s)" → "ordering(s)" (E3) | **S1b** 11 (0005; 0006 ×5; 0008 ×3; 0009 ×2, including the CH X head). **S6** 1129C. **S7** ×5 (0034, 0036 ×2, 0037 ×2). **S8** 0041 |
| *traditio* | "handing down", "handings-on" → "tradition(s)" | **S2** 1062C, 1066B |
| *ablatio* | "taking-away" → "ablation" | **S2** 1061A |
| *substituere*, *substitutor*, *substitutrix* | S7's "substitute", "substitutor", "substitutrix" → "establish", "establisher" (E3 row 87: "never substitution") | **S5** 1116A. **S6** 1136A, 1140B, 1142B, 1146B. **S7** 0034 ×6, 0036, 0037, 0038 ×3. **S8** 0040 ×5 (this pass first moved S8 toward "substitutor", then reverted once E3 row 87 was found; S8's "establisher" and its `[gr:]` stand as they were) |
| *aedificatio* | "edifice" → "edification" | **S8** 1163B–C ×2 |
| *unitrix* | "unitive" → "uniting", leaving "unitive" to *unitivus* | **S8** 1165C |
| *quiescere* | "we fall quiet" → "we repose" | **S9** 1192D |

## 3. Standing-equivalent first-use notes

There is one note per term per work, at the first site. Each was reworded so that it says only what holds in that work; "throughout this work" was removed wherever it was false.

**Method.** The Latin was aligned to Migne's Greek (`src/greek/dionysius-*`) by a monotone dynamic-programming alignment, anchored on the 539 Greek strings already quoted in the `[gr:]` notes (`align2.py`, `dp.py`). Every exception named in a note was then read in the Greek directly. ⚑ The DP counts are approximate. The notes therefore say "usually" or "often" rather than give numbers, except where the sites can be counted by hand (MT, Ep.).

| term | CH | EH | DN | MT | Ep. |
|---|---|---|---|---|---|
| *optimus* / *bonus* | 1037C reworded (εὐ- of εὐταξία, εὐκοσμία) | 1072A reworded (plural "goods" = ἀγαθά) | 1112C reworded (*bonum* = τὸ ἀγαθόν from 1138D to the end of IV) | 1171C: *bonus* clause dropped (there is no *bonus* in MT) | 1177B reworded (*bonus* is more often ἀγαθός) |
| *invisibilis* | 1039A "often" | 1072B "usually" | 1113B "usually" | 1173A: νοητός here and 1175A only | 1189A "usually" |
| *unitas* | 1037C (+ ἑνάς 1053B) | 1073A (+ μονάς) | 1111C (+ ἑνάς, μονάς) | 1173A (ἕνωσις; ἑνότης 1176B) | 1189A (1189B = ἑνιαῖος) |
| *adunare* | **added** 1039B (*adunati* = ἐναρμονίου: in CH only words of fitting, never ἑνόω); **removed** 1067D | 1088A reworded (1104A = ἑνιαῖος) | **added** 1118B (καὶ ταῦτα ἡνωμένως, the first ἑνόω site); **removed** 1132D | 1175B "at its one site" | 1194A unchanged |
| *discretio* | none in CH | 1084B reworded (once ἀφορισμός, 1109D) | in the 1111C note (once διαίρεσις, 1120C) | none | 1189A "at its one site" |
| *sicsic* | 1050C unchanged | none | 1136B reworded ("elsewhere … usually ὡσαύτως") | none | 1191B unchanged |
| *interpretatio* | 1044C unchanged | 1074B–C unchanged | 1113 unchanged | none | none |
| *theosin* | 1039B unchanged | 1072B unchanged | none | none | none |

The Greek of the two added notes was checked verbatim:
- τῆς ἐναρμονίου πρὸς τὰ θεῖα is in CH `0001.md`;
- καὶ ταῦτα ἡνωμένως is in DN `0002.md` and in `raw/kraken/dionysius-dn/checked/p-0298.txt`.

There are no duplicates. The net change in `[gr:]` is zero:
- CH: 0003 +1, 0013 −1;
- DN: 0026 +1, 0030 −1.

## 4. Cruces

Each `cruces-S1a` … `cruces-S9` now ends with a "Harmonisation R3" section. It lists that stint's changes and names the lines above it that it supersedes:
- the *hostia* "victim" lines in S4;
- S2's *sophia* row, its *ablatio* and *traditio* rows and its 1067D *adunare* row;
- S6's 1132D *adunare* row;
- S7's *substitutor* row;
- S8's *aedificatio*, *unitrix*, *forma* and *hostia* rows;
- S9's *quiescere* row;
- the "throughout this work" wording of the first-use rows.

## 5. Counts (scripted, before → after)

The negation counts cover the text with the notes stripped, and then the whole chunk. They are unchanged in every chunk; the totals are 1292 (text) and 1611 (all). `[gr:]` is 539 → 539. `[nt:]` is 290 → 291; the +1 is the integrator's n573 VL 4 note in 0013, not this pass. Anchors are identical in all 49 chunks. The frontmatter equals the Latin twin's in all 49 chunks.

Only the rows that changed are marked with →:

| chunk | neg (text) | neg (all) | `[gr:]` | `[nt:]` | anchors | frontmatter |
|---|---|---|---|---|---|---|
| 0000 | 3 | 3 | 0 | 0 | = | = Latin twin |
| 0001 | 20 | 20 | 0 | 2 | = | = Latin twin |
| 0002 | 35 | 37 | 0 | 4 | = | = Latin twin |
| 0003 | 6 | 6 | 8→9 | 10 | = | = Latin twin |
| 0004 | 35 | 37 | 7 | 10 | = | = Latin twin |
| 0005 | 5 | 5 | 2 | 1 | = | = Latin twin |
| 0006 | 13 | 14 | 3 | 15 | = | = Latin twin |
| 0007 | 12 | 12 | 2 | 4 | = | = Latin twin |
| 0008 | 8 | 8 | 0 | 7 | = | = Latin twin |
| 0009 | 14 | 14 | 2 | 9 | = | = Latin twin |
| 0010 | 13 | 13 | 3 | 1 | = | = Latin twin |
| 0011 | 12 | 16 | 21 | 2 | = | = Latin twin |
| 0012 | 0 | 1 | 1 | 1 | = | = Latin twin |
| 0013 | 21 | 23 | 16→15 | 14→15 | = | = Latin twin (re-copied) |
| 0014 | 13 | 15 | 26 | 2 | = | = Latin twin |
| 0015 | 14 | 19 | 16 | 5 | = | = Latin twin |
| 0016 | 17 | 20 | 15 | 1 | = | = Latin twin |
| 0017 | 4 | 6 | 7 | 0 | = | = Latin twin |
| 0018 | 37 | 46 | 26 | 11 | = | = Latin twin |
| 0019 | 0 | 1 | 1 | 0 | = | = Latin twin |
| 0020 | 24 | 36 | 21 | 3 | = | = Latin twin |
| 0021 | 16 | 21 | 5 | 4 | = | = Latin twin |
| 0022 | 22 | 23 | 1 | 0 | = | = Latin twin |
| 0023 | 20 | 22 | 3 | 3 | = | = Latin twin |
| 0024 | 27 | 30 | 5 | 9 | = | = Latin twin |
| 0025 | 15 | 20 | 12 | 3 | = | = Latin twin |
| 0026 | 24 | 29 | 9→10 | 84 | = | = Latin twin |
| 0027 | 45 | 47 | 5 | 13 | = | = Latin twin |
| 0028 | 11 | 12 | 2 | 1 | = | = Latin twin |
| 0029 | 26 | 27 | 7 | 1 | = | = Latin twin |
| 0030 | 59 | 71 | 28→27 | 9 | = | = Latin twin |
| 0031 | 85 | 95 | 8 | 0 | = | = Latin twin |
| 0032 | 105 | 130 | 17 | 2 | = | = Latin twin |
| 0033 | 50 | 70 | 11 | 2 | = | = Latin twin |
| 0034 | 30 | 47 | 17 | 1 | = | = Latin twin |
| 0035 | 8 | 8 | 7 | 1 | = | = Latin twin |
| 0036 | 37 | 52 | 18 | 9 | = | = Latin twin (re-copied) |
| 0037 | 42 | 70 | 20 | 1 | = | = Latin twin |
| 0038 | 35 | 60 | 13 | 2 | = | = Latin twin (re-copied) |
| 0039 | 4 | 5 | 8 | 2 | = | = Latin twin |
| 0040 | 25 | 35 | 18 | 0 | = | = Latin twin |
| 0041 | 1 | 1 | 4 | 2 | = | = Latin twin |
| 0042 | 39 | 48 | 15 | 4 | = | = Latin twin (re-copied) |
| 0043 | 41 | 48 | 25 | 1 | = | = Latin twin (re-copied) |
| 0044 | 78 | 100 | 18 | 6 | = | = Latin twin (re-copied) |
| 0045 | 19 | 29 | 12 | 6 | = | = Latin twin |
| 0046 | 92 | 114 | 39 | 18 | = | = Latin twin |
| 0047 | 23 | 31 | 25 | 2 | = | = Latin twin |
| 0048 | 7 | 14 | 10 | 2 | = | = Latin twin |

## 6. Verifier

`node scripts/verify-english.mjs 9184` (exit 0):

```
note: 48 supplied em-dashes (1.0/chunk; corpus median 5.3). Migne prints none — see data/emdash/labels.tsv before sweeping any.
verify OK: 49 chunks, columns/notes/sections aligned, no duplicate paragraphs
```

## 7. For the coordinator

1. **R1's *optimum*/*bonum* rule does not hold for DN IV.19–35 or for the Letters.** From 1138D *bonum* renders τὸ ἀγαθόν (about 130 sites), and in Ep. *bonus* answers ἀγαθός at most sites. The English keeps the lemma rule and the notes now say so. No per-site `[gr:]` was added. You should decide whether R1's wording should be amended.
2. **In MT, *invisibilis* renders νοητός at only 2 of its 6 sites.** In CH, *adunare* never renders ἑνόω. The notes say so.
3. **The DN *adunare* note moved from 1132D to 1118B**, and the CH note moved from 1067D to 1039B, because each is the first site.
4. ***substituere* follows E3 row 87 ("establish")**, not S7's "substitute". 21 sites were changed. If you prefer a loan, "substitutor" would have to replace E3's rule in both corpora.
5. **Left as they stand:**
   - the Praefatio *extremus sophiae studentium* "the last of those who study sophia" (a humility formula; "extreme" reads badly);
   - parenthetical asides in running text where the Latin has commas or "--" (0021 ×2, 0022, 0026 ×2, 0036, 0042, 0043), and the "(cont.)" heads;
   - *sacrificus*/*sacrifice* "sacrificing(ly)", which now shares its form with the noun *sacrificatio*;
   - the participles *sacrificantes*, *ministrantes*;
   - the DN capitula XI wording, per § R6.
6. ***ablatio* at 1061A:** E3's "offering" lemma renders *oblationem* (9180/0027), a different word, so § R6's E3 exception does not apply.
7. **Two Greek citations in the stints' TERMS tables are wrong** (GLOSSARY § R7 †):
   - S2's ἀκήρατος for *imputribilis*: CH has ἄσηπτος;
   - S7's ἀιδιότης, συνεσπειραμένως and ἀμέτρως: none occurs in `src/greek` DN.

   No `[gr:]` in the English turns on them.
