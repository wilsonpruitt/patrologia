# English fixes — Maximus *Vita* (R7). Coordinator: Opus, 2026-12-07

Fixer: edit ONLY `vi-00N.en.md` (body, `## Notes`, and the «why» cell of OCR rows where named). Never touch a negative. Keep note numbering continuous and every marker
paired with exactly one note. Notes speak to the reader about the text (no OCR/tool/witness talk). Report each item done: old → new.

## A. The plate decided (image check, `IMAGE-CHECK.tsv`, `PASS2-EXTRA.md`)
1. **vi-002 §8, p0042.09–10: Migne prints NO brackets** (both copies). Remove the [ ] around «ᾜδει γὰρ … θελήματι. Ὡς δ᾿ Ἡράκλειος» in the English (the sentence stays, as plain
   text); delete T note 9 (the bracket note) and renumber; set OCR rows p0042.09 / .10 to kind `stray`, why «line-end column rule; no bracket printed (both copies)».
2. **Migne's misprints (M): each gets a short T note «Migne prints X», the English follows the sense** (add only where no note already says it; where the English is unaffected
   by an accent-only misprint, NO note — list which you skipped):
   p0045.48 τοῦσο (τοῦτο) · p0046.31 Ὅσπερ (ὅπερ; T1's existing note: reword to «Migne prints») · p0051.14 ἔχων (ἔχον) · p0052.14 «διάφορον.» where the sense is a question
   (the English keeps the question mark; T note) · p0057.33 ἐγκαθειρμένῳ (ἐγκαθειργμένῳ). Accent-only (no note unless the English turns on it): p0049.47, p0051.33, p0054.37,
   p0054.47, p0056.23, p0058.19.
3. **p0057.27 press variant:** our copy prints ἀπάγομένους, the second copy ἀπαγομένους. No note in the English (sense unaffected); the build carries it as a crux.
4. **p0052.33: μίαν is NOT printed** («προὔφερε· τὴν ἐνέργειαν»). If the English says «one operation» or «[one]» there, it must follow the printed «the operation», with a
   T note that the Latin reads *unam*. p0052.15: ἐν ἡμῖν is printed: keep T2's English; reword the doubt note to cite Combefis's foot note p52 (a) (*Sic quoque Nem., Damasc. …*),
   which shows the reading is deliberate.
5. **p0044.23: the plate prints Πύῤῥον (accusative)**: if the English depends on the case, follow the accusative; fix the OCR row's reading cell to Πύῤῥον.
6. **p0044.14 διέστρεψε and p0041.04 πράξοιεν are printed as such (P)**: keep the English sense; any note says «Migne prints … ; the sense wants …» only if the English departs.
7. **p0051.38:** the Greek names no place; T note 16 (Mesembria from the Latin) stands.
8. p37/p39: the second copy confirmed the Greek read from the witness: **no reader note owed**; remove any surviving «witness» wording from Notes.

## B. Sweep rulings (`SWEEP.md`)
9. **Title: ὁσίου = «venerable».** vi-001 heading → «On the Life and Contest of Our Venerable Father and Confessor Maximus» (keep the rest of the heading as it is).
10. **Byzantium:** P note at first use (vi-003 §13): «Byzantium: Constantinople, by its old name».
11. **Dates in P notes:** check every date against the *Acta* English (`src/english/maximus-confessor-acta/*.md`, notes) and say where they differ. **vi-006 n12 «13 August
    662»**: Combefis's foot note p57 (a) says the author of the *Hypomnesticon* puts the death on **24 July**, indiction v (*Epist. ad Theod. At auctor Hypomn. 24 Julii, indict. v,
    mortuum tradit*). Look at what our *Acta* English of the *Hypomnesticon* says, and make n12 state the Life's date and the other with its source, briefly.

## C. Foot notes that answer a doubt (`notes/APPARATUS.json`; they also go to the cruces page — the English cites them only where named)
12. p42 (a) Κῦρον: OCR row p0042.05 «(» = the note call (a): kind `stray`, why «foot-note key (a)».
13. p54 (a) *casula / pallio* (keyed to the Latin): if vi-005 renders the garment with a note, one clause may cite Combefis («Combefis notes that Anastasius has *casula*, a
    priest's vestment, though Maximus is not known to have been a priest»). Only if a note already discusses the garment.
14. p50 «πίλοις [f πτίλοις]»: the *f* is Combefis's *forte*; T2's note 9 (vi-004) on πίλοις/πτίλοις: say the bracket is the editor's conjecture («perhaps πτίλοις»), which the
    English follows.
