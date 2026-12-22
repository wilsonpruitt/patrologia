# 7770 blind read — R-B, chunks 0018–0035 (447C–495A), 2026-12-22

Reader R-B. Read every sentence, Latin against English, before opening `cruces.md`. Findings appended per chunk.
Negation counts by script (`/private/tmp/claude-501/s/558897768654/scratchpad/blind-7770-B/negcount.py`, Latin
non/nec/neque/nisi/nullus/nihil/ne/… vs English not/no/nor/neither/none/never/nothing/cannot/unless/nonetheless…),
mismatches explained in the table at the end.

## Findings per chunk

### 0018 (447C) — clean
Lemma. 3 negations each side, all in place.

### 0019 (447C–451D) — clean
Read all 71 sentences. Every *non*/*nec*/*neque*/*nullus* carried with its scope (s2, s3, s6–8, s12, s14, s17–18, s28–31,
s36–38, s43–46, s53–56, s61–67, s69–70). s43 *cum sine conjunctione non est* = "when it is not without conjunction"
(double negative kept, correct). s64 *nec verum … nec falsum* = "neither … nor" correct.

### 0020 (447D–453D) — clean
Read p1–p3 (2+30+3 sentences). 9 negations each side. p2 s12 *neque enim simile videtur quod ait* = "for neither does what
he says seem alike": literal, obscure in both; not a finding (rejected candidate R1 below). p2 s30 carries `[cj: *aliquid de quo*]`
(verdict in the cruces section).

### 0021 (453D–457C) — clean
Read all 56 sentences. Count gap 68/65 explained: s1 *nec non* = "and also" (correct idiom, 2 Latin tokens, 0 English);
s11 *nihil … nisi ut* = "nothing … except that" (*nisi* = "except", not counted by the script). s7 (affirmation only *de esse*,
negation *non de eo quod est esse … sed tantum de non esse, nunquam etiam de esse*) rendered with every negation in place.
s21 *et … non desistit, nec … tenetur* both negations carried. s45 *neque … neque … neque … neque* = "neither … nor … nor … nor".

### 0022 (457C–459A) — clean
Lemma (the four enunciations: *quod est non esse / quod non est esse / quod est esse / quod non est non esse*) and its exposition:
all four forms, their order and their truth-values (s2–s7) match the Latin exactly. s8 *nec … cui negatio non contradicat, nec …
nulla affirmatio* kept as printed (the double negatives after *quis dubitaverit* are the Latin's). 25/25.

### 0023 (459A–462B) — no polarity defect; two low-confidence notes
Read p1 lemma + p2 s1–s52. 71/69: gap is p2 s4 *nec non etiam* = "and also" (idiom). Every example's negations in place:
s1 *Aethiops albus non est*; s3 *Socrates philosophus non est*; s4 *Plato Romanus non est*; s9/s13/s15 the two Catos;
s17 *Cato fortis non est*; s28 *homo non ambulat*; s29–30 *oculus albus non est*; s30 *decem dupli non sunt*; s31–32
*Socrates non sedet*; s34 *catulus non videt*. s30 *nec si … dicat, nulla inde contradictio procreatur* kept doubled as printed
(emphatic, agrees with the argument).
⚑ **non omnino** — p2 s11 *Et id non omnino perimit negatio, quod constituit affirmatio* = "does not **at all** do away with".
Judged: correct. The two Catos are different men and s15 says both propositions are true, so the negation destroys the
affirmation in no respect; "not at all" is the sense. Stands.

- **B-1** · 0023 ⟦p2⟧⟦s23⟧ · 0460C · *nec sola si non sit aequivocatio, ratio firma est ad constituendam oppositionem* →
  "nor, if only there be no equivocation, is the account firm for constituting opposition". Class **err** (clarity, not polarity):
  "if only" can be read as a wish or a proviso ("provided there is no equivocation"), which inverts the point: *sola* says absence
  of equivocation is **not enough by itself** (s27–35 then list the other conditions). Proposed: "nor is the account firm for
  constituting opposition merely if there be no equivocation". Confidence: medium.
- **B-2** · 0023 ⟦p2⟧⟦s51⟧ · 0462B · *aut in qualitate oppositionum, aut in quantitate* → "in the quality of oppositions". Faithful.
  Class **migne?** (crux only, not polarity): the same sentence continues *de qualitate propositionum*, and s52 *propositionum
  contradictio*; *oppositionum* looks like an assimilation to the *oppositio* just before. Real word, not a reversal: crux only by
  ruling. Confidence: medium that the intended word is *propositionum*.

### 0024 (462B) — clean
Head + lemma (universal / singular; *inest aliquid aut non*). 2/2.

### 0025 (462C–468A) — one negation-scope defect (ours), one Migne candidate
Read all 91 sentences. Count 114/102 fully explained: every *nullus*/*nec*/*nec ullus*/*nec unus* that the argument MENTIONS as a
word is correctly kept in Latin quotes (s76, s78, s79, s81, s85–87, 9 tokens); s6 *nisi* = "except"; s64 *ne* = "lest". The square
(s55: *omnis … est / quidam … est / nullus … est / quidam … non est*), the placement rules (s56–s70: *nullus homo justus est*,
*non omnis homo justus est*, *quidam homo justus non est*, *homo justus non est*, *Socrates justus non est*, and the rejected forms
*omnis homo justus non est*, *non quidam homo justus est*, *non homo justus est*, *non Socrates justus est*) and the *nullus* =
*nec ullus* analysis (s81–s90) match the Latin in every negation, its position and its order — except:

- **B-3** · 0025 ⟦p1⟧⟦s63⟧ · 0466C · Latin *Nam si aliquis est justus, non repugnat ne vera sit propositio quae dicit, omnis homo justus
  est, **non enim est justus omnis homo**, si alii justi sint, alii vero injusti.* English: "…for **every man is not just**, if some are
  just, but others unjust." Class **neg (scope)**. The Latin fronts *non*, so it falls on the whole clause / on *omnis*: "for not every
  man is just". The English puts the "not" at the verb and so prints, verbatim, the very form this paragraph is condemning as
  ambiguous (s61, s64, s65: *omnis homo justus non est* = "every man is not just", which can mean "no man is just") — and on the
  "no man is just" reading the clause contradicts its own condition *si alii justi sint*. In a passage whose subject is exactly where
  the *non* falls, the English must keep it where Boethius put it. Proposed: "for not every man is just, if some are just, but
  others unjust." Confidence: high.
- **B-4** · 0025 ⟦p1⟧⟦s75⟧ · 0467B · *Haec ergo, **non omnis**, et quidam, determinationes planissimae sunt, et communi intelligentiae
  subjectae: has duae particulares recipiunt negationes, ut ea quae est quidam non determinationem particularem negat, ea vero
  quae est non omnis universalem negat determinationem.* English faithful ("These, therefore, 'not every', and 'some', are the
  plainest determinations … these two take the particular negations"). Class **migne?** (polarity: intrusive *non*). The sentence
  goes on to say these two determinations RECEIVE the particular negations, *quidam non* negating the particular determination
  and *non omnis* negating the universal one: so the two determinations are *omnis* and *quidam*, and "*non omnis*" cannot be a
  determination that receives *non omnis* as its negation. Either *non* before *omnis* is intrusive, or (less likely) *quidam* has
  lost a *non* so that the pair named is the two negations. Report only, do not fix; crux. Confidence: medium.
- Rejected: s63 *non repugnat ne vera sit* = "it is not repugnant that … be not true": *ne* after a verb of resisting read as "that …
  not"; it agrees with the argument (a just man existing does not conflict with "every man is just" being false). Stands.
  s78 *videtur quodammodo non potius esse negatio quam affirmatio* = "not to be a negation rather than an affirmation": literal,
  sense right (no more a negation than an affirmation, by its form). s83 *Diminutio namque unius ullus est tanquam, si dicerem
  nullus* — the Latin does not construe (expected something like *unulus*); English renders it as printed ("just as, if I should say
  'nullus'"); crux-only candidate for Migne, not polarity. s75 also: if B-4 is not Migne's, the English is still literal.

### 0026 (468A–468D) — clean
Lemma (*omnis homo albus est, nullus homo albus est* = contraries) and the four-way division of simple propositions (s3–s6), the
square's corners (p3–p7, labels and examples, each *non* in place). 12/11: p2 s1 *ne lector … turbetur* = "lest the reader be troubled".

### 0027 (468D–472D) — clean
Read p1 s1–s68 and the f02 caption (all fourteen cells match the Latin cell for cell: *Contrariae / Subalternae / Contradictoriae ×2 /
Subalternae / Subcontrariae*, the four corner propositions with *non* only on *quidam homo iustus non est*). Subalterns (s3–s9),
contraries with/without a mean (s11–s29; s20 *nec nullus … cum sit quidam; nec omnis … cum non sit quidam* exact), subcontraries
(s31–s41), contradictories (s42–s48; s43 double negatives kept), indefinites ≈ particulars (s50–s58), singulars (s59). 68/69:
s37 *nequeunt* = "cannot" (not in the Latin list). s59 *proposueris* = "thou shalt have put" (Pattern 17, singular). Rejected: s49 *de
infinitis disputandum* = "about the infinite" where the next sentence says *Indefinitae* — rendered as printed per the glossary
(*infinitus* "infinite"); Boethius's own looseness or a slip, crux-only, not polarity.

### 0028 (472D–475D) — no defect of ours in polarity; one low err, one Migne candidate
Read lemma p1 s1–s3 and p2 s1–s47. 104/102: p2 s47 *nulla determinatio neque particularitatis neque universalitatis* = "no
determination either of particularity or of universality" (correct after "no"). The whole *non universaliter / neque particulariter*
argument (s1–s16), Herminus (s19–s23), Alexander (s24–s27), Porphyry (s28–s33) and the closing rule (s42–s47) carry every negation,
including s16's stacked *non eas volebat nunc non esse subcontrarias … non universaliter non addidit*.

- **B-5** · 0028 ⟦p2⟧⟦s28⟧ · 0474C · *Et haec quidem sententia habet aliquid rationis, non tamen integre … ostendit, et meliorem sententiam
  sponte rejecit, quam Porphyrius approbavit.* → "…and **it** rejected of its own accord the better sentence". Class **err (referent)**,
  low stakes: grammatically the subject runs on from *sententia*, but an opinion does not reject anything *sponte*; s38–s39 make the
  agent Alexander (*Eam tamen … sponte rejecit*). Proposed: "and he rejected of his own accord…". Confidence: medium.
- **B-6** · 0028 ⟦p2⟧⟦s30⟧ · 0474D · *nam qui niger est albus non est, sed nigrum esse et album **non** esse contrarium est* → "but to be black
  and not to be white is contrary". English faithful. Class **migne?** (polarity, intrusive *non*): the clause just said that being black
  and not being white go together (*qui niger est albus non est*), so they cannot be "contrary"; the parallel in s29 (*non est sanus
  significat aeger est, quod est contrarium sano esse*) wants "to be black and to be white are contrary". A reading that saves the
  print ("being black, i.e. not being white, is the contrary") is strained. Crux only; confidence low–medium.
- Rejected: s46 *in his tantum quae essent in subjecto de quo fit affirmatio naturalis* → "in those which were natural in the subject of
  which the affirmation is made": *naturalis* agrees with *affirmatio*, the English moves it to *quae essent*; sense unchanged (s47
  explains it as natural inherence). Not reported.

### 0029 (475D–476D) — clean in polarity; one Migne candidate
Lemma (*nulla … affirmatio erit vera … omnis homo est omne animal*) and exposition s1–s14; 14/14, every *non*/*nunquam*/*neque*/*neutrum*
in place.
- **B-7** · 0029 ⟦p2⟧⟦s7⟧ · 0476B · *Nam si dicamus, homo est animal, animal … per hanc determinationem … contrahimus* → "For if we say, man is an
  animal, by this determination we contract animal…". English faithful. Class **migne?** (omission, not polarity): the example has lost the
  determination it is about (expected *homo est omne animal* / *homo omne animal est*, cf. s3, s9, s10); as printed, "this determination"
  has no antecedent. Crux only. Confidence: medium.
- Rejected: s14 *Eisque rei notionem exemplo aperit* → "And to them he lays open the notion of the thing": *Eisque* is odd (expected
  *Ejusque*); English construes the printed dative; no change of sense. Crux-only at most.

### 0030 (476D–479B) — clean
Head *De regulis oppositorum*; lemma p1 (contradictories *omnis / non omnis*, *nullus / quidam*; contraries *omnis / nullus*; s2 *non omnis homo albus
est, et quidam homo albus est* true together) and p3 lemma (*Socrates albus est, non est Socrates albus*); exposition p2 s1–s32, p4 s1–s6.
59/59. The search for the contradictory of *omnis homo justus est* (s15–s26: *nullus* fails, indefinite *homo justus non est* fails, *non omnis*
and *quidam … non* succeed and are equivalent, s24 both conditionals exact) and of *nullus homo justus est* (s27–s31) match the Latin in
every negation and conclusion. p2 s12 carries `[sic: *Hisvero*]` (verdict below).

### 0031 (479B–481C) — one *nec omnino* site judged wrong
Lemma p1 s1–s5 and exposition p2 s1–s39. 77/77 by count; p2 s2 *non posse dividere* = "unable to divide" (negation in "unable");
s14 `[sic: *inondum*]` rendered "is not yet" (force kept: the clause keeps its negation). Contraries example (s3–s8), the *fit homo
probus* example (s11–s16), Syrianus (s32–s38) all exact.
⚑ **non omnino / nec omnino** in this chunk, four sites, judged one by one:
  - s23 *non omnino de tota universalitate negat* = "does not altogether deny about the whole universality" — correct (it denies part).
  - s28 *non omnino significat quoniam nullus homo albus est* = "does not altogether signify" — correct (s26: it is sometimes true with it).
  - s30 *non omnino est universalis negatio* = "there is not altogether the universal negation" — correct (not in every case).
  - s25 — finding B-8:
- **B-8** · 0031 ⟦p2⟧⟦s25⟧ · 0480D · *Dico autem quoniam **nec omnino** quotiescunque dictum fuerit quoniam non est homo albus, mox significat
  quoniam nullus est homo albus.* → "But I say that **not at all**, whenever it has been said that man is not white, does it forthwith
  signify that no man is white." Class **neg (non-omnino site)**. With *quotiescunque*, the claim is "not in every case": the lemma says
  only *neque simul necessario* (p1 s5), and the very next sentence (s26) says that when *nullus homo albus est* holds, *non est homo albus*
  holds with it; s28 makes the same claim with *non omnino* and is rendered "not altogether". "Not at all, whenever…" reads as "never",
  which is stronger than the Latin and against s26. Proposed: "But I say that it is not altogether the case that, whenever it has been
  said that man is not white, it forthwith signifies that no man is white." Confidence: medium–high.

### 0032 (481C–484A) — clean
Lemma p1 (one negation of one affirmation; s4 the three contradictory pairs *omnis / non omnis*, *aliquis / nullus*, *homo albus est / non est
homo albus*), p3 lemma (*non omnis vera vel falsa contradictio*), exposition p2 s1–s16 and p4 s1–s20 (contraries and subcontraries under
natural / non-natural / impossible predicates: s13–s20 truth-values all exact). 44/44.

### 0033 (484A–485D) — clean
Head *De affirmatione et negatione una*; lemmata p1 (the six forms, *si album unum significat*), p3 (*non est una affirmatio, neque una
negatio*), p5 (*tunica* = man + horse); exposition p2, p4, p6. 41/42: p4 s4 *nequeat* = "cannot" (not in the Latin list). Every negation and
the six example forms in order (p1 s1 and p2 s9) match.

### 0034 (485D–488B) — clean in polarity; one low err
Lemma p1 s1–s3 (*multa vel nihil significat, neque enim aliquis est homo equus*; in past/present contradictions necessary, *in his vero quae in
universalibus non universaliter dicuntur, non est necesse*) and exposition p2 s1–s27 (Herminus's *gressibilis*, the two Ajaxes, Brutus / spring /
Franks and Goths). 38/37: s16 *ne … ferat* = "lest … bring". *nihil omnino* (s1, s5, s6, s18) = "nothing at all", correct each time.
⚑ **omnino non** — s14 *Sed sententia Aristotelis omnino non sequitur* = "does not follow at all": "not at all" is the sense (Herminus is
dismissed outright, s15). Stands as to the negation; but see B-9.
- **B-9** · 0034 ⟦p2⟧⟦s14⟧ · 0486D · *Sed sententia Aristotelis omnino non sequitur* → "But **by the view of Aristotle** it does not follow at all".
  Class **err (construction)**, low: *sententia* is the nominative subject — "But the meaning of Aristotle does not follow at all" (i.e. Herminus's
  example does not give Aristotle's sense). The English turns it into an ablative of standard and supplies "it" (= Herminus's claim). The result
  is still a rejection of Herminus, so no change of polarity. Proposed: "But Aristotle's meaning does not follow at all". Confidence: medium.

### 0035 (487B–495A) — clean (one `[cj:]` site, which I agree with)
Head *Liber tertius*; the long preface on necessary / contingent / future propositions, chance, free choice and the possible, s1–s126, read in
full. 139/145, every gap explained: words the script does not list but which carry a negation in English — s46 *nequibat* "could not",
s54 *ignorantibus* "who do not know", s55 *ignoremus* "do not know", s102 *quodni* "if it were not so", s125 *ignoratur* "is not known";
s65 *nisi* = "otherwise than"; s85 *nesciat* = "would not know"; s57 the `[cj:]` gloss supplies "not". Checked with special care, all exact:
s20–s21 (*lavandum / non esse lavandum*; *non tamen interclusum est, ut non canescat*); s29–s34 (*quod factum est, non est non factum … nondum
factum est*; the four true/false assignments for past and present); s39–s47 (the friend, the journey, the tunic: every *ut non …, fieri
non poterat / poterat*); s50 (*rursus definite non invenire non est necesse … quod non est verum me non invenisse*); s92 (*neque in necessitate,
neque in eo quod ex necessitate quidem non est, non tamen in nobis est*); s94–s100 (possible / possible not to come about); s116–s125.
I had marked s57 *notum vero naturae* as a dropped *non* before opening the cruces (s56 *Sed non ita* and s58 *non modo ad nostram, sed ad
naturae ipsius notitiam … incertum* both require "not known to nature"); the English already carries `[cj:]` there.

---

## Findings summary (written before opening `cruces.md`; "already logged" / "new" marked after)

| id | site | class | status vs cruces | verdict / proposed fix | conf. |
|---|---|---|---|---|---|
| **B-3** | 0025 ⟦p1⟧⟦s63⟧ 466C *non enim est justus omnis homo* | **neg (scope) — OURS** | **new** (stint 9 counts the *non enim*, does not judge its scope) | fix: "for not every man is just, if some are just, but others unjust" | high |
| **B-8** | 0031 ⟦p2⟧⟦s25⟧ 480D *nec omnino quotiescunque … mox significat* | **neg (non-omnino site) — OURS** | site logged for the sweep (stint 10); the rendering judged wrong here = **new** | fix: "But I say that it is not altogether the case that, whenever it has been said that man is not white, it forthwith signifies that no man is white." | med–high |
| B-1 | 0023 ⟦p2⟧⟦s23⟧ 460C *nec sola si non sit aequivocatio, ratio firma est* | err (clarity; "if only" invites the inverse reading) | **new** | fix: "nor is the account firm for constituting opposition merely if there be no equivocation" | medium |
| B-4 | 0025 ⟦p1⟧⟦s75⟧ 467B *Haec ergo, non omnis, et quidam, determinationes* | migne? (intrusive *non*) | **new** | report; crux. English stays literal | medium |
| B-2 | 0023 ⟦p2⟧⟦s51⟧ 462B *in qualitate oppositionum* | migne? (word, not polarity) | already logged (stint 8) | stands, crux only | medium |
| B-5 | 0028 ⟦p2⟧⟦s28⟧ 474C *et meliorem sententiam sponte rejecit* "it rejected" | err (referent) | already logged (stint 10, kept the grammatical subject on purpose) | optional fix "he rejected"; not a defect if the stint's literalism is preferred | medium |
| B-6 | 0028 ⟦p2⟧⟦s30⟧ 474D *nigrum esse et album non esse contrarium est* | migne? (intrusive *non*) | already logged (stint 10: agrees with the argument) | after reading the stint's construal ("not white" holds the contrary "black" within it): **stands, crux only**; I withdraw it as a polarity candidate | low |
| B-7 | 0029 ⟦p2⟧⟦s7⟧ 476B *homo est animal … per hanc determinationem* | migne? (omission) | already logged (stint 10) | stands, crux only | medium |
| B-9 | 0034 ⟦p2⟧⟦s14⟧ 486D *Sed sententia Aristotelis omnino non sequitur* "by the view of Aristotle" | err (construction) | already logged (stint 11 read the ablative on purpose) | stands: the stint's construal is defensible; mine is a preference, not a defect. *omnino non* "not at all" correct | low |

**Our negation defects: 2** (B-3, B-8). **Migne polarity candidates new to the cruces: 1** (B-4). No dropped or added *non* anywhere in
0018–0035 in the English against the Latin.

## Verdicts on the cruces items in my range

Every item that a stint section (7–12) names for the blind read, every *polarity-adjacent* / *non omnino* item, every `[cj:]` and `[sic:]`:

- **0020 ⟦s30⟧ 453C `[cj: *aliquid de quo*; read *aliquid de aliquo*]`** — **stands; I agree the printed Latin fails.** The clause quotes its lemma
  and misnames it, while the second half of the same sentence quotes *aliquid ab aliquo* correctly; "something of which" says nothing.
  The paraphrase-misnames-lemma class.
- **0035 ⟦s57⟧ 490D `[cj: *notum vero naturae*; read *notum vero naturae non*]`** — **stands; I agree.** Found independently before opening the
  cruces (see 0035 above): s54, s56 *Sed non ita*, s57's own *non enim … sed casu*, and s58 *non modo ad nostram, sed ad naturae ipsius
  notitiam* all require "not known to nature". Polarity by effect.
- **0030 ⟦p2⟧⟦s12⟧ 477D `[sic: *Hisvero*]`** — **stands; I agree the printed form fails** (a fusion that leaves no word; the plate read on three
  copies shows it is Migne's, not a TEI join). Force kept in the English ("But for those opposed to these").
- **0031 ⟦p2⟧⟦s14⟧ 480A `[sic: *inondum*]`** — **stands; I agree** (non-word; the negation is kept in "is not yet", 7a⁗ satisfied).
- **0023 ⟦s11⟧ 459D *non omnino perimit*** "does not at all do away with" — **stands** (both Catos' propositions true, s15).
- **0023 ⟦s30⟧ 461A–B *nec si … nulla … procreatur*** (stint 8 question 2) — **stands, crux only**: the emphatic doubled negative agrees with the
  argument (third case in the *nec si* series); no `[cj:]`.
- **0023 ⟦s51⟧ 462B *oppositionum*** — **stands, crux only** (= my B-2).
- **0020 ⟦s12⟧ *neque enim simile videtur*** — **stands** (my rejected R1).
- **0025 ⟦s63⟧ *non repugnat ne vera sit*** — **stands** as to *ne*; but the SAME sentence's *non enim est justus omnis homo* is **fix: B-3**.
- **0025 ⟦s78⟧ *non potius esse negatio quam affirmatio*** — **stands**. **⟦s83⟧ *tanquam, si dicerem nullus*** — **stands, crux only**.
- **0027 ⟦s20⟧, ⟦s24⟧, ⟦s43⟧** (double negatives) — **stand**. **0027 ⟦s49⟧ *de infinitis*** "about the infinite" — **stands** (glossary; crux only).
- **0028 ⟦s28⟧ "it rejected"** — stands as filed; optional fix "he" (B-5). **0028 ⟦s30⟧ *album non esse*** — **stands, crux only** (B-6 withdrawn).
- **0029 ⟦s7⟧ no *omne*** — **Migne, crux only, stands** (B-7). **0029 ⟦s4⟧ *omne animal omnis homo est*** — **stands**. **⟦s14⟧ *Eisque*** — **stands**.
- **0030 ⟦s18⟧ *utraeque enim falsae sunt*** — **stands**.
- **0031 *non omnino* ×4 (stint 10):** ⟦s23⟧ "does not altogether deny" — **stands**; ⟦s28⟧ "does not altogether signify" — **stands**; ⟦s30⟧ "there is
  not altogether the universal negation" — **stands**; **⟦s25⟧ *nec omnino quotiescunque* "not at all, whenever" — fix: B-8.**
- **0031 ⟦s16⟧ *non invalida*** — **stands**. **⟦s36⟧ chiastic pairing** — **stands**.
- **0032 ⟦s5⟧, ⟦s14⟧ *contradictoriae*** — **stands** (construed by agreement each time).
- **0034 ⟦s14⟧ *omnino non sequitur*** "does not follow at all" — **stands** (B-9 withdrawn to a preference). **0034 ⟦s21⟧ *non primus instituit*** — stands.
- **0035 ⟦s29⟧, ⟦s39⟧, ⟦s50⟧** (double negatives) — **stand**. **⟦s99⟧ *quod non fiat, non potest permutari*** — **stands**. **⟦s101⟧ *facere***,
  **⟦s110⟧ *propositam***, **⟦s114⟧ *reperiebat*** — **stand, crux only**.
- Stint 7 items for 0018–0019 (⟦s43⟧ *sine conjunctione non est*; ⟦s27⟧–⟦s28⟧ *perceptibile*; ⟦s64⟧ *Socrates vel ambulat*; ⟦s67⟧ *Erunt*) — **all stand**.

## Clean chunks
**0018, 0019, 0020, 0021, 0022, 0024, 0026, 0027, 0029 (polarity), 0030, 0032, 0033, 0034 (polarity), 0035** (0035's only defect is
Migne's, already under `[cj:]`). Chunks with findings: 0023 (B-1 err; B-2 Migne, logged), 0025 (**B-3 ours**, B-4 Migne new), 0028 (B-5, B-6
logged), 0031 (**B-8 ours**).

## Rejected candidates (with reasons)
- R1 0020 ⟦p2⟧⟦s12⟧ *neque enim simile videtur quod ait* — literal; obscure in the Latin too; already logged.
- 0021 ⟦s6⟧ *omnis aut generis diffinitio* "every definition, or of a genus" — literal of an odd *aut*; logged; not polarity.
- 0025 ⟦s63⟧ *non repugnat ne* — *ne* read as "that … not", agrees with the argument.
- 0025 ⟦s78⟧, ⟦s83⟧ — literal; ⟦s83⟧ does not construe in the Latin (crux only).
- 0027 ⟦s49⟧ *de infinitis* — glossary; looseness of the author.
- 0028 ⟦s46⟧ *affirmatio naturalis* attached in English to *quae essent* — same sense.
- 0029 ⟦s14⟧ *Eisque* — construes.
- 0032 lemma s4 *aliquis homo albus est / nullus homo albus est* as contradictories — that is the printed lemma (Boethius's Latin), not ours to correct.
- 0034 ⟦s21⟧ "did not first institute" for *non primus instituit* — acceptable; "was not the first to institute" would be crisper, not a defect.

## Negation table (script count, Latin / English, with every mismatch explained)

| chunk | Latin | English | explanation of the difference |
|---|---|---|---|
| 0018 | 3 | 3 | — |
| 0019 | 49 | 50 | s50 *nihilominus* "nonetheless" (not in the Latin list) |
| 0020 | 9 | 9 | — |
| 0021 | 68 | 65 | s1 *nec non* "and also" (idiom, −2); s11 *nisi* "except" (−1) |
| 0022 | 25 | 25 | — |
| 0023 | 71 | 69 | p2 s4 *nec non etiam* "and also" (idiom, −2) |
| 0024 | 2 | 2 | — |
| 0025 | 114 | 102 | *nullus / nec / nec ullus / nec unus* cited AS WORDS and kept in Latin (s76, s78, s79, s81, s85, s86, s87: −9); s6 *nisi* "except", s64 *ne* "lest" (−2); s83 *nec gemmulam* "not even a little gem" counted once each side, s83 *nullus* cited (−1) |
| 0026 | 12 | 11 | p2 s1 *ne* "lest" |
| 0027 | 68 | 69 | s37 *nequeunt* "cannot" (not in the Latin list) |
| 0028 | 104 | 102 | p2 s47 *nulla … neque … neque* = "no … either … or" (−2) |
| 0029 | 14 | 14 | — |
| 0030 | 59 | 59 | — |
| 0031 | 77 | 77 | (p2 s2 *non posse* "unable" −1, s14 `[sic: *inondum*]` "not yet" +1) |
| 0032 | 44 | 44 | — |
| 0033 | 41 | 42 | p4 s4 *nequeat* "cannot" |
| 0034 | 38 | 37 | s16 *ne* "lest" |
| 0035 | 139 | 145 | s46 *nequibat*, s54 *ignorantibus*, s55 *ignoremus*, s85 *nesciat*, s102 *quodni*, s125 *ignoratur* all carry an English "not" (+6); s57 `[cj:]` gloss "not" (+1); s65 *nisi* "otherwise than" (−1) |

No mismatch is a dropped or added negation. The two defects of ours (B-3, B-8) are SCOPE/strength defects with the count balanced, which
is why no count could have found them.
