# E7 blind read, reader B: 9179 chunks 0010–0019 (PL 122.377A–405A)

*De divina praedestinatione*, Cap. V end (IV–IX), Cap. VI–XI, Cap. XII start (I–IV).

## Method

- I followed `data/briefs/PL122-BLIND-READ-BRIEF-2026-09-16.md`, in the shape of `data/briefs/E8-BLIND-READ-C.md`. There is no `[gr:]` layer: this is Eriugena's own Latin. The governing rules were `translation-style.md` E1–E13 and Patterns 7, 8, 17 and 18, plus `translate/eriugena-e7-praedestinatione/GLOSSARY.md` §§ A, B, R1, R2 and the coordinator lines.
- For each chunk I read `src/english/9179/NNNN.md` through as English first. I then read it clause by clause against `src/latin/9179/NNNN.md`.
- A scratch script (scratchpad `e7blindB/count.py`) aligned the chunks by paragraph. It stripped `[vl:]`, `[fn:]`, `[nt:]` and `[var:]` and counted sentence stamps, negations and question marks per paragraph. Every raw negation difference was resolved by hand.
- Each `[nt:]` was checked against Floss's `[fn:]`, and each prose `[vl: N+]` against its `[nt:]` twin. Each `[var:]` was checked against `sources/vulgate/clementine` for the content of the divergence. No plate was read, so the plate-read status of a `[var:]` was not checked.
- Blind rules were kept. I opened no stint reports, no HARMONISE-* file, no LETTER-SWEEP* file, and no translation. The cruces files (`src/english/9179/cruces-C.md`, `cruces-D.md`) were grepped only after the findings were formed, to fill the "in cruces?" lines.

## Counts per chunk

"neg" is Latin / English, raw; "hand" is the result after resolving lexical noise (*nesciendo* "by unknowing", *noluit* "was unwilling", one *neque … neque* for "neither … nor", and so on). "?" is Latin / English. "s" is sentence stamps.

| chunk | PL | s | neg raw | hand | ? | result |
|---|---|---|---|---|---|---|
| 0010 | 377A–379B | 54/54 | 82/82 | all held | 20/20 | clean (one rejected candidate, below) |
| 0011 | 379B–382A | 35/35 | 43/44 | all held | 7/7 | F5 |
| 0012 | 382A–385A | 52/52 | 66/67 | all held | 7/7 | F6 |
| 0013 | 385A–387C | 51/51 | 34/33 | all held (p6 *nisi* "but") | 8/8 | clean |
| 0014 | 387C–390C | 45/45 | 40/41 | all held | 12/12 | F4, F7 |
| 0015 | 390C–393C | 54/54 | 43/43 | all held | 6/6 | clean |
| 0016 | 393D–396C | 35/35 | 70/64 | all held (p4 checked sentence by sentence) | 7/7 | F2, F3 |
| 0017 | 396D–399C | 39/37 | 57/55 | all held | 13/13 | F8 |
| 0018 | 399C–403A | 49/47 | 52/50 | all held | 5/5 | clean |
| 0019 | 403A–405A | 38/38 | 39/39 | all held | 4/4 | F1 |

The stamp differences in 0017 (⟦s8+9⟧, 0398A) and 0018 (⟦s9+10⟧, 0401C) are merged stamps. Both Latin sentences are present in full. The form occurs in 1,192 English chunks corpus-wide, so it is not a finding. Paragraph counts match in every chunk, and no sentence, list item or quotation is missing. Pattern 17 holds throughout. The singular *tu* (Augustine's *vides*, *cernis*, *tene*; the heretic addressed in Cap. XI–XII) takes "thou". The plural *vos* (0010 Cap. VI–VIII, 0398A–0399C) and Rom 11:2 *nescitis* ("ye") take the plural forms. The glossary terms were checked as ruled. Spot sites: *conficitur* "made out"; *Concluditur … in* "concluded in"; *munus* "boon"; *diligere* "cherish"; *supplicium* "torment"; *torquere* "rack"; *cruciatus* "torture"; *honestas*, *turpis*, *foedus*, *decus*; *a / e contrario*; *eligere* "elect"; *quid nos prohibet* "what prohibits us"; *substituere* "establish"; *rationabilis* "reasonable"; *conditor* "founder"; *tractatores* "treaters".

## Findings

**F1. 0404A (0019), p1 s21** err (class 3: received wording over the plate; E9). Certain.
- Latin: *Reliqui mihi septem millia virorum, qui non curvaverunt genua* [vl: 9 | al. *genu*.] *ante Baal*.
- English now: "*I have left me seven thousand men, who have not bowed the knee before Baal*".
- Problem: Floss prints the plural *genua*. "the knee" is the received Douay/KJV wording, and it is also the reading of Floss's *al.* variant *genu*. E9 says the English renders the printed text, never the variant.
- Proposed: "*I have left me seven thousand men, who have not bowed the knees before Baal*".
- In cruces? No.

**F2. 0396B (0016), p4 s6** err (E9: the variant followed over the text). Probable.
- Latin: *Nemo autem* [vl: 9 | al. *ergo*.] *ex me scire quaerat, quod me nescire scio*.
- English now: "Let no one then seek to know from me what I know myself to be ignorant of".
- Problem: "then" renders the *al.* reading *ergo*. The printed text has *autem*.
- Proposed: "But let no one seek to know from me what I know myself to be ignorant of".
- In cruces? No.

**F3. 0395B (0016), p3 s13 (Augustine, *C. ep. Fund.*)** gloss (E22 collision). Probable.
- Latin: *corruptio fortitudinis ignavia*.
- English now: "the corruption of fortitude sloth".
- Problem: at 0381C (0011, Augustine's list) *desidia sepelire* is already "sloth bury it". Two Latin words share one English word. Here *ignavia* is set against *fortitudo*, and the opposite of fortitude is cowardice.
- Proposed: "the corruption of fortitude cowardice".
- In cruces? No.

**F4. 0388A (0014), p1 s16** note (Pattern 18 candidate). Probable that no change is needed.
- Latin: *quarum una superior …, altera vera inferior*.
- English now: "the other true, inferior".
- Problem: the sense wants *vero* ("but the other inferior"). *vera* is a real word, so E12 does not apply. My own read agrees with the stint: the faithful English adds an epithet but does not assert anything false about the two causes, so Pattern 18's bar is not met. I record it only because the stint flagged it for a human.
- Proposed: none. If a `[cj:]` is wanted, use "the other true [cj: *vera*; read *vero*, "but"], inferior".
- In cruces? Yes, cruces-C 0388A ⚑ "For a human".

**F5. 0380B (0011), the Cap. VI head** neg (scope). Probable.
- Latin: *De eo quod non aliunde sit omne peccatum, nisi libero propriae voluntatis arbitrio.*
- English now: "*On this, that every sin is not from elsewhere, except from the free choice of one's own will.*"
- Problem: in English, "every X is not Y" is read idiomatically as partial negation ("not every sin is from elsewhere"). On that reading the head allows that some sins come from elsewhere, which is the opposite of the chapter's thesis (*nullum peccatum … aliunde nasci, nisi*, 0380B s1). The Latin *non … nisi* can be kept without the ambiguity.
- Proposed: "*On this, that every sin is from nowhere else, except from the free choice of one's own will.*"
- In cruces? Yes, cruces-C 0380B. The stint kept "not … except" deliberately, but the scope reading was not weighed there.

**F6. 0382B (0012), p1 s4** weak (relative attachment). Probable.
- Latin: *Respondetur, quia non est magnum bonum, quo nemo male uti potest.*
- English now: "It is answered: because it is not a great good, which no one can use ill."
- Problem: the non-restrictive "which" attaches to "it" (free choice), so the English can be read as "no one can use it ill". That contradicts the question just asked (*cur eo male uti potuit*). The relative defines a great good, as the stint's own crux says.
- Proposed: "It is answered: because it is not a great good, such as no one can use ill."
- In cruces? Yes, cruces-C 0382B (literal kept). The misreading risk was not noted there.

**F7. 0390B–C (0014), p4 s5** neg (scope). Probable.
- Latin: *Amplius si omnia vocum signa secundum naturam non sunt, sed ex complacito hominum inventa, quid mirum …*
- English now: "Further, if all the signs of utterances are not according to nature, but found by the agreement of men, what wonder …".
- Problem: this is the same English partial-negation trap as F5. "all … are not" reads as "not all are". The argument needs the opposite: none is by nature, and all are conventional.
- Proposed: "Further, if all the signs of utterances are, not according to nature, but found by the agreement of men, what wonder …".
- In cruces? No.

**F8. 0399C (0017), p5 s1** gloss (E22 collision). Probable.
- Latin: *electis per gratiam, relictisque per justitiam*.
- English now: "the elect through grace and the forsaken through justice".
- Problem: *deserere* is "forsake" at 0394B (*quos juste deseruit* "whom he justly forsook") and at 0396D (*summum bonum deseritur*). cruces-D's TERMS table gives *relicti* "the forsaken". That is two verbs with one English word, in the same argument about the reprobate. Nearby, *relinquere* is "left" (0403D *relictas reliquias* "the remnants had been left"; 0404A *reliqui mihi* "I have left me").
- Proposed: "the elect through grace and the left through justice" (or "those left behind through justice").
- In cruces? Yes, as a TERMS row (cruces-D) without the collision.

## Chunks read and found clean

0010, 0013, 0015 and 0018. The other chunks are clean apart from the findings above.

## Candidates considered and rejected

- **0378D (0010) *sinite contra eam latrare*** — rendered "allow barking against it"; M. prints *desinite*. The printed *sinite* construes as a concessive ("let there be barking, it cannot take God's justice away"), so the literal English is not a false assertion. Pattern 18 is not met. Logged in cruces-C.
- **0404A (0019) *inter, ellat*** — rendered "pleads" with no marker. This is a broken *p* in both copies, so it is the single-letter class E12 covers (sense plus crux). Logged in cruces-D.
- **0393D (0016) *Indictum est*** — "It has been stated". *ut praediximus* settles the sense. Logged in cruces-D.
- **0397A (0017) *quid mors nisi vitae?*** — the English fills the ellipsis with "a defect of life", unbracketed. This is a sense-carrying supplement of the word the previous clause prints (*defectus justitiae*). Logged in cruces-D. Not reported.
- **0398A / 0401C merged stamps** — this is an accepted corpus form, and the content is complete.
- **0379D Eph 1:11 *secundum propositum Dei ab eo*** against the Vulgate's *propositum ejus qui*. This is a divergence with no `[var:]`, but a `[var:]` may only be fired on a plate-read column, so it is outside a blind read. The `[var:]` that does stand at 0399B is correct in content: Eph 1:5 *placitum* against the Vulgate's *propositum*. Its neighbours were also checked in content: Deut 21:23 *pependit*, Rom 9:5 without *Deus*, Rom 8:28 without *sancti*, Rom 8:29 with *secundum propositum gratiae suae*, and Rom 11:5 *per electionem* against *secundum electionem*.
- **0386C (0013) *ea fieri rationem*** — "that reason comes about by it". *ea* is read as an ablative, and the sentence construes. Kept.
- **0388C (0014) *eam laudare*** — *eam* has no clear antecedent, and the English "praise it" keeps the ambiguity, as it should. Logged in cruces-C.
- **Floss's misprinted keys carried in `[nt:]`** (Rom. VII, 30; Rom. IX, 9; Rom. XI 2) — these are as printed and correct by rule.
