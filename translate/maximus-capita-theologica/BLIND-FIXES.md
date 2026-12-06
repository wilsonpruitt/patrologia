# Blind-read fixes for the rebuild (coordinator rulings 2026-12-06; Sonnet applies, then rebuilds)

Reports: `data/briefs/MAXIMUS-CAPITA-THEOLOGICA-BLIND-READ-R{1,2,3}.md` (read each finding there for the exact Greek and English). **0 polarity findings in all three.**
Apply the English changes in `translate/maximus-capita-theologica/ct-0NN.en.md` (targeted Edits, notes renumbered if one is added; markers stay in their sentence), the Greek changes as GREEK-PATCHES rows, then rebuild with the BUILD.md chain (kt-to-site onward) and run preflight. LOCAL only: no deploy, no push, no commit.

## English — apply
- **R1 F1, I.21**: «comprehension of themselves» → «comprehension of those contemplations» (ἑαυτῶν = the contemplations; Latin *sui*).
- **R1 F2, I.19**: ἀφυῶς «ungraciously» → «witlessly» (Migne's note c: *stulte, inepte*).
- **R2 F1, I.87**: «and in it none of those who have it fears» → «and in that last incorruption none of those who have it fears».
- **R2 F2, II.12**: ἤγουν «or rather» → «that is».
- **R3 F2, II.68**: εὐθύνων agrees with the Word → «he directing their steps» (as R3 proposes; Latin *praestans*).
- **R3 F3, II.80**: ἐν ᾗ = the pure heart → «In the heart God …» (R3's wording).
- **R3 F4, II.87**: ἧς = the knowledge → «at whose appearing» becomes «at the appearing of which [knowledge]» — use R3's proposed text, making the antecedent unambiguous without brackets.
- **R3 F5, II.98**: the plate prints a full stop after «πότε ἥξεις πρός με», and εἴσεται makes it indirect → render as an indirect question (no «?»), keeping thou/thee as the Greek has it; T note: «Migne prints a full stop; the clause depends on εἴσεται».
- **R3 F6, scholion 1**: the plate prints τινῶν → English «not as though some of those who aspire to display succeed» (R3's text); Greek patch below.
- **R3 F10, scholion 12**: «apart from reason» → «apart from the word» (the scholion glosses II.55's «word of teaching»).
- **R3 F7**: the scholia-heading T note (ct-012) must not say that nothing shows a further line: the plate's foot carries the asterisk note «Ex V. Cl. Raphaelis Dufrenii cod., nunc Regio» keyed to the heading (the note already quotes it in English: make the two sentences agree).
- **Scholion 4 (R3)**: the plate prints Ἰρυ-|δαῖός, προδιδρὺς, ὁπόκειται — Migne's misprints, not our misreads: the T note says «Migne prints …»; add the three to the PRINT-ERRORS (M) list on the cruces page (ὁπόκειται is already M at p0600.28; add the other two, plate-read by R3 on p0600).

## Greek — patch
- **R3 F1, II.67 (p0590, col. 1153)**: restore Migne's printed **φρυσσομένοις** where the file lost it (R3 gives the place).
- **R3 F6, scholion 1 (p0600)**: restore **τινῶν** (R3 gives the place).
- **R1 lead, I.21**: the file reads «μὴ φαινομένῳ»» — look at the plate (p0560 or wherever I.21 stands: one crop, read it) and patch the Greek to what Migne prints (stray «» out; the case ending as printed). If the plate prints the dative, keep it and add it to PRINT-ERRORS as M.

## Apparatus / build
- **R3 F8, scholion 7**: Migne's note 72 (Psal. lxxxi, 1, p0600) has no `[n:]` though 70 and 71 on the same page do: find why (place.py anchor) and place it.
- **R3 F9**: the siglum *Fr.* in scholion 9 stays out of the text (logged on the cruces page by decision). No change.

## Not changed (recorded)
II.39 ὑπεράγνωστον «beyond unknowing» (the Dionysian phrase) kept. I.100 / II.10 / II.54 / II.66 lower-case «word» kept for Wilson. All brief cases otherwise «keep».

## Report
Each item: done (old → new) or why not; the plate page you opened for I.21 and what it shows; preflight result (target 12/12 once polarity is recorded as read: follow how the caritate recorded its blind read for preflight's polarity check — see `translate/maximus-capita-caritate/RUN.md` § Step 6); append "## ✅ Blind fixes + rebuild DONE" to RUN.md.
