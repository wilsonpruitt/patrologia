# 7770 blind read — R-E, chunks 0073–0094 (591C–640A), 2026-12-22

Method: every chunk read sentence by sentence, Latin against English, via a ⟦p⟧⟦s⟧-aligned pairing script
(scratch `blind-7770-E/pair.py`, which also counts negation particles per sentence on both sides; every
count mismatch was read and explained). Findings were formed BEFORE opening `cruces.md`.

## Findings, per chunk (appended as read)

### 0073 (591C–593C)
- **0073 p4s13 @0593A — migne (minor, not polarity).** *Duo supra posuerat …, **at** unum et idem dicere et negare … aut non
  secundum esse …* — the *aut … aut* pair that the lemma (p3s5) and p4s10 both print (*aut idem ipsum … aut non …*) suggests
  *at* = *aut*. English renders literally "but to say and deny … or that …". No change in sense; crux candidate only. Conf: medium.
- `[cj: impossibile → impossibilius]` p3s6: **agree** — the commentary's own re-quotation (p4s12, p4s18) argues from
  *impossibilius* (lemma word the commentary argues from in another form).
- Negations: L 64 / E 64 by crude count; sentence-level read: every *non* carried, placement at mode vs. verb correct
  (p3s7, p4s20, p4s21). Otherwise clean.

### 0074 (593C–596A)
- **0074 p2s13 @0594D — err (binding), low–medium.** *Affirmatio autem affirmationi nunquam opponitur contradictoriae.* Ours: "But an
  affirmation is never opposed to a contradictory affirmation." That makes the second affirmation "contradictory"; the sense is that an
  affirmation is never opposed **as contradictory** to an affirmation. Fix: "But an affirmation is never opposed to an affirmation as its
  contradictory." Not polarity.
- **0074 p2s36 @0595D — migne? (low).** *et eis quas negationes esse dicit, ut affirmationes esse demonstret, alias negationes opponit* —
  the propositions he opposes fresh negations to, in order to show them affirmations, are the ones he says are NOT the negations
  (*possibile non esse*, *necessarium non esse*: p2s37–39). *quas negationes esse dicit* reads against the argument unless taken as
  "which are said [by others] / seem to be negations" (cf. p2s14 *quae videantur esse negationes*). English is literal ("to those which he
  says are negations"); leave, crux candidate only. Conf: low.
- `[cj: admodum → ad modum]` p2s9 and p2s41: **agree** both — the contrast *non ad esse … sed potius ad modum* is the commentary's whole
  point (p2s10 *solis modis vis negationis apponitur*); *admodum* is a real word and the faithful English misleads.
- Rejected: p1s9 lemma *At vero **nec** possibile est non esse … **nunquam** simul verae sunt* vs. the commentary's re-quotation p2s32
  without *nec*: the doubled negative is emphatic (οὐδέ … ποτε) and agrees with the argument → crux only by ruling; English carries both
  ("neither … are never"), which is faithful though an English reader may hear it as cancelling. No change proposed.
- Rejected: p2s11 *omnino negationes non sunt* → "are not negations at all": the sense of the site is "not at all" (they are
  affirmations) — correct.
- Negations L 103 / E 103; all mode/verb placements checked against the Latin (p1s3–p1s12, p2s37–p2s41): exact.

### 0075 (596A–598C)
- **0075 p2s22–23 @0597B — migne? (medium; not a contradiction of a neighbour).** *Diodorus quoque possibile ita diffinit dicens, quod est
  aut **non est***, and p2s23 *id quod Diodorus ait **non est***. As printed, Diodorus defines the possible as "what is or is not" — a
  tautology, and p2s23 then has Aristotle read *non est* as "what, though it does not come about, can come about". Diodorus's known
  definition is "what is or **will be**" (*aut est aut erit*; so, from memory, the critical text). Both sites agree with each other, so
  this is a reading, not a polarity slip; English is literal and right to be. Crux candidate (printed *non est* for *erit*?). No edit.
- Judged: p2s38 *nec esset omnino* → "neither would it be at all" — sense "not at all", correct.
- Negations L 72 / E 72. Otherwise clean (the two-parts-of-the-possible division, p2s12–p2s43, checked clause by clause).

### 0076 (598C–602A, incl. the consequence table)
- No defect of ours found. Table (p3–p10, 8 rows) matches the Latin cell for cell, order and negation placement exact:
  possibile esse | non impossibile esse · contingens esse | non necesse esse · possibile non esse | non necessarium non esse ·
  contingens non esse | non possibile non esse [cj] · non possibile esse | necessarium non esse · non contingens esse | impossibile esse ·
  non possibile non esse | necesse esse · non contingens non esse | impossibile non esse.
- `[cj: impossibile → possibile]` p2s4 @0598D: **agree** — the sentence draws the consequence of *possibile* ↔ *contingens* converting
  (p2s3); an intrusive privative by effect.
- `[sic: possibibile]` p2s23 @0599D: **agree the TEI form is a non-word**; note it stands immediately after the column anchor [0599D], so
  the column/line-break hypothesis (repeated syllable at the break) is the first one for the plate reader before charging Migne.
- `[cj: Nec eam → Necnon eam]` p2s40: **agree** — p2s38 has just defined "possible propositions" as those showing possibility "either in
  affirmation or negation, the other part not shut off", with *possibile non esse* as the example; *Nec eam* then denies the very case.
  Polarity by effect.
- `[cj: Non possibile non esse → Non impossibile non esse]` table row p6 @0602A: **agree** — the lemma (p1s3) and p2s29 give *contingens non
  esse* → *non impossibile non esse*; printed *non possibile non esse* is the necessary (row p9), the opposite consequence.
- Negation count L 141 / E 144: +2 is the `[cj:]` gloss in row p6, +1 is *nolumus* → "do not wish" (p11s2). Explained.

### 0077 (601B–601D, prooemium of Book VI)
- **0077 p2s3 @0601B — migne? (low–medium).** *Neque ego arbitror quibusdam sinistre interpretantibus gloriose factum videri, ut … tenderemus.*
  As printed Boethius denies that anyone will think the length vainglorious — and the next sentence (p2s4) answers exactly those people:
  *Quibus responsum velim non hoc tam mendaciter esse sensuros …*. The neighbour presupposes "I am **not unaware** that to some … it seems";
  *Neque … arbitror* reads against it (a lost *ignoro* / *nescius*?). English is literal ("Nor do I think that to some … it seems"), which
  is correct under Pattern 7; crux candidate. Conf: low–medium (could be read as litotes-irony, hence not firm).
- Negations L 7 / E 8: *nequit* → "cannot" (p2s5). Otherwise clean.

### 0078 (601D–605B, incl. two small tables)
- `[cj: fieri potest → fieri non potest]` p2s12 @0602C: **agree, with a caveat.** The reductio (*Erit ergo quod possibile est impossibile*)
  wants the stock close *quod fieri non potest*; but the printed *quod fieri potest* can just be construed as an appositive restating
  *quod possibile est* ("what is possible — what can come about — will be impossible"), so the printed Latin does not strictly fail. Within
  the ruled class only if the reader takes the clause as the closing comment; I would keep the `[cj:]` but say in the crux that an
  appositive construal exists.
- `[cj: non possibile → non impossibile]` p2s17 @0602D: **agree** — p2s18 concludes *contingens etiam et non impossibile idem designant*
  from the same premisses; printed *non possibile* is the opposite.
- **0078 p8s13 @0604B — migne? (low, not polarity).** *Age enim **oppositioni** quae dicit possibile esse videamus …* — the thing that "says
  possible to be" is a *propositio*; *oppositioni* is likely a slip for *propositioni*. English literal ("the opposition which says").
  Crux candidate only.
- Tables: p3–p5 (impossibile esse | non impossibile esse · non possibile esse | possibile esse · non contingens esse | contingens esse) and
  p9–p11 (possibile esse | non possibile esse · non necesse esse | necesse esse non esse · Contradictoriae / Necesse esse · Contrariae):
  cell for cell exact.
- Negations L 97 / E 99: the two `[cj:]` glosses. Every *non* at mode vs. verb (p7s4–6, p12s10–18) checked: exact.

### 0079 (605B–606C) — CLEAN
- Read every sentence; no defect. Negations L 42 / E 42. The tangled p2s19–p2s20 (anacoluthon around *Impossibile vero ei quod est non
  possibile, consentaneum sit id quod econtrario idem valet*) is rendered as closely as the words allow; rejected as a finding because no
  negation, referent or agency is changed. Rejected: lemma p1s1 *contrariae impossibile necessario redditur idem valens* → "to the necessary
  of the contrary": strained but literal, and the commentary's own gloss (p2s11 *contrario modo reddita*) is rendered right beside it.

### 0080 (606C–609B, incl. two four-cell tables)
- **0080 p1s13 @0606D — err (scope), low.** Lemma *Si vero necesse est esse, vel non esse, non erit possibile **utrumque**.* Ours: "both will not
  be possible", which English readers can take as "neither will be possible". The sense is "not both": fix → "it will not be possible
  both" / "the two will not both be possible".
- `[cj: non necesse est esse → non necesse est non esse]` p5s1 @0608D: **agree** — the same sentence has just excluded *non necesse est esse*
  as one of the three that do NOT consent, and the "fourth" of the four just tabled (p3–p4) is *non necesse est non esse*, which p5s3 and
  p5s6–7 then name. Polarity by effect (dropped *non*).
- Tables p3–p4 and p6–p7: cell for cell exact.
- Judged *omnino* sites: p2s34 *necessitati omnino contraria* "altogether contrary"; p5s5 *omnino revertitur* "turns back altogether" —
  positive *omnino*, correct.
- Negations L 106 / E 109: +2 the `[cj:]` gloss (p5s1), +1 *nondum* → "not yet" (p1s11). Explained.

### 0081 (609B–611B)
- **0081 p1s10 @0609D — err (construal; changes what the argument concludes), medium.** *quare si non possibile est esse, id est, si hoc est non
  possibile esse, **quod impossibile est, fiet id quod necessarium est esse**.* Ours: "…which is impossible, that will come about which is necessary
  to be." That turns *quod impossibile est* into a comment and leaves the apodosis saying nothing. The clause is the reductio's conclusion:
  "what is necessary to be will become that which is impossible" — the next sentence states it outright (*igitur impossibile est esse, id quod
  necesse est esse*). Fix: "wherefore if it is not possible to be, that is, if this is not possible to be, that which is necessary to be will
  become what is impossible." Not a negation miss, but the sentence as rendered drops the point the paragraph turns on.
- **0081 p1s25 @0610C — err (scope), low** — same *non erit possibile utrumque* → "both will not be possible" as 0080 p1s13; same fix
  ("it will not be possible both").
- **0081 p1s30 @0611A — migne?/TEI? (low, not polarity).** *Haec enim **sit** contradictio ejus quae sequitur …* re-quotes the lemma 0080 p1s15,
  which prints *haec enim **fit** contradictio*. Long-s/f confusion at one of the two sites; English renders each literally ("let this be" /
  "this becomes"). Crux candidate (plate read decides which side). No change of polarity.
- Rejected: p1s22 commentary re-quotes the lemma's *nondum erunt illa vera* (0080 p1s11) as *non erunt illa vera*: a paraphrase that agrees
  with the argument; both renderings literal. Crux only by ruling.
- Negations L 72 / E 72. Otherwise clean.

### 0082 (611B–613B)
- **0082 p2s10 @0612A — register, low.** *dandae tamen manus sunt* → "yet hands must be given": a Latin idiom (to yield, concede) rendered
  word for word into English that does not carry it. Fix: "yet we must yield the point" (or "concede"). Sense, not polarity.
- Negations L 57 / E 57. Every *non* in the possible/necessary dilemma (p2s2–p2s28) checked: exact. Otherwise clean.

### 0083 (613B–616A)
- **0083 p2s15 @0614B — neg (scope of *non*), medium.** *Medicinam namque mihi exercere et possibile est, et **possibile non est**.* Ours: "For to
  practise medicine is both possible for me, and **not possible**." That makes Boethius assert a contradiction. The example illustrates a rational
  power "capable of either" (p2s14, p2s18 *ut sit scilicet et non sit*), and the next sentence pairs it *ambulare et non ambulare*: the *non*
  goes with the act (possible **not** to practise), not with *possibile*. The Latin word order allows that; the English closes it off. Fix:
  "For it is both possible for me to practise medicine, and possible not to" — or, keeping the order, "both possible for me, and possible not".
  Not a dropped negative; a *non* moved from the verb to the mode, which is the very distinction this book is about.
- **0083 p2s41 @0615D — neg (scope), low–medium.** *Non modo omne quod dicitur possibile contrariorum esse non potest, sed etiam ea quae sub eadem
  specie sunt, quaedam contraria non possunt.* Ours: "Not only everything which is said to be possible cannot be of contraries…", which reads as a
  universal denial (nothing possible can be of contraries) — the opposite of the chapter's doctrine that rational powers can. Latin *omne … non
  potest* is "not every … can" (cf. p2s21 *non omnis potestas valet opposita*). Fix: "Not only can not everything which is said to be possible be
  of contraries, but even of those which are under the same species, some cannot do contraries."
- `[cj: consentiret → non consentiret]` p2s1 @0613C: **agree** — the two horns of the dilemma (0082) are "possibility does not follow necessity" and
  "possibility follows necessity"; printed *consentiret* makes the first horn the second. Dropped *non* by effect.
- Rejected: p1s3, p2s9 *quae non secundum rationem possunt* → "which are able not according to reason": awkward (reader may hear "able not to"),
  but the *non* is placed where the Latin places it. Rejected: p2s27 *omne quod ambulat potest* (for *ambulare potest*?) — rendered literally;
  no polarity effect. Rejected: p2s19 *non omnis … opposita non potest* → "not every … is unable to do opposites": both negatives carried, correct.
- Negations L 86 / E 86 (count balances but p2s15's *non* sits on the wrong word).

### 0084 (616A–619C)
- **0084 p2s13 @0617A — migne? (low–medium; possible intrusive *non*).** *Neque ignis ut nunc **non** caleret, aliquando non caluit.* Ours (literal): "Nor
  was fire, so that it would now not be hot, at some time not hot." The parallel is the sun, which never passed from potency to act (p2s11–12):
  fire was never at some time not hot **so that it now is hot**. As printed, *ut nunc non caleret* gives a purpose/result the example refutes (fire is
  always hot, p2s15). Could be an intrusive *non*; could also be Boethius's compressed "nor, as if it now were not hot, …". Crux candidate; English
  correct to stay literal.
- **0084 p2s28 @0617D — migne?/TEI? (low, not polarity).** *sub ea **pluralitate** necessitas ponatur quae actu est* — the division is of *possibilitas*
  (p2s27 *sub significatione possibilitatis duo sint*); *pluralitate* likely for *possibilitate*. English literal ("that plurality"). Crux candidate.
- `[cj: ambulantia → ambulat jam]` lemma p1s4 @0616B: **agree** — the commentary re-quotes and argues from *quod ambulat jam* (p2s50, p2s51).
- Judged *omnino* sites: lemma p1s6 *sed non omnino* → "but not altogether" — correct: the commentary glosses it *sed non, inquit, omne* (p2s56),
  i.e. possibility follows necessity but not every possibility; "not at all" would be wrong. p2s6 *nihil omnino prohibet* → "nothing at all" correct.
  p2s53 *atque omnino praedicare* "altogether" correct. p2s61 *tanquam si omnino sex sint* "altogether six" correct. p2s64 *omnino non esse mobilia* →
  "not at all movable" correct.
- Negations L 84 / E 85: *nihilque* (p2s36) escapes the counter. Explained. Otherwise clean.

### 0085 (619C–621C, incl. a four-cell table) — CLEAN
- Every sentence read; no defect. Table p3–p4 (necesse esse | non necesse esse · non possibile non esse | possibile non esse): exact.
  Negations L 31 / E 34: *nondum* ×2 (p5s3, p5s6) and *nullae* (p5s9) escape the counter. Explained. *Videsne* → "Dost thou see"
  (singular, Pattern 17) correct.

### 0086 (621C–622D, "Quae magis aptae enuntiationes contrariae dicantur") — CLEAN
- Every sentence read; Callias lemma (*justus est / justus non est / injustus est*) and the universal examples exact. Negations L 16 / E 16.
  Rejected: p2s10 *universale esse dubium* → "the doubt is universal" (perhaps "the doubt concerns universals"): no change to who/what,
  not proposed.

### 0087 (622D–624B)
- **0087 p2s16 @0623D — migne?/TEI? + err (English left ungrammatical without a marker), low–medium.** *In contrariis igitur **immedietas** idem
  privatoria affirmatio quod negatio valet.* Ours: "In contraries therefore immediacy the privative affirmation is worth the same as the negation."
  The construction wants *immediatis* ("in immediate contraries", cf. p2s13 *in his contrariis in quibus nulla medietas est*, p2s15 *quae sint
  immediata*, p2s26 *in immediatis contrariis*). *immedietas* is a (late) real word that leaves the clause broken; the English reproduces the break
  silently. Recommend a crux (and, if the plate shows *immedietas*, consider whether it meets the ruled "word that leaves the construction broken"
  class for `[cj:]`/`[sic:]`). Conf: medium on the reading, low on which class.
- `[cj: vera, falsae → falsa, verae]` lemma p1s3 @0622D: **agree** — true/false interchanged: the very next sentence asks *quaenam ergo harum contraria
  est verae?* and both candidates offered (opinion of the negation / of the contrary) are the false ones.
- `[cj: dicit esse → dicit non esse]` p2s23 @0624A: **agree** — as printed, "he who posits the negation says that what is, is" describes an
  affirmation; the contrast with privation (*id quod non est dicit esse*) needs the dropped *non*.
- Judged *omnino*: p2s26 *Non enim dicit quod omnino negatio et privatio unum sunt* → "not … altogether one" — correct (they are one in immediate
  contraries only).
- Negations L 19 / E 20: the `[cj:]` gloss. Otherwise clean.

### 0088 (624B–625C)
- `[cj: contrariae esse possunt → contrariae esse non possunt]` p2s9 @0624D: **agree** — p2s6–7 have just shown the two true opinions "are not
  contrary … for both are true", and p2s10 concludes *Non igitur … necesse est subsequi … contrarietatem*. Dropped *non* by effect.
- Negations L 13 / E 14: the `[cj:]` gloss. Every sentence read; otherwise CLEAN.

### 0089 (625C–627D)
- **0089 p2s39 @0627B — migne (case slip; crux only by ruling), medium.** *dubium non est quin negationis opinatio magis contraria sit **ei opinioni** quae
  contrarium aliquid in arbitratione confirmat.* Ours (literal): "…the opining of the negation is more contrary **to** that opinion which confirms
  something contrary." The argument's conclusion (p2s8, p2s26, and the whole of 0090) is that the negation is more contrary *to the true opinion*
  **than** the opinion that affirms the contrary; that needs an ablative of comparison (*ea opinione*) or *quam ea opinio*. The printed dative makes the
  negation contrary to the contrary-opinion, which the argument never says. A case slip is crux-only under the ruling; English must stay literal. Log it.
- **0089 p2s38 @0627B — migne? (low–medium).** *et caeterae generationes ex **generationibus** potius proficiscuntur* — the examples (*ex non dulci*,
  *ex non albo*) and p2s46 (*quod scilicet ad negationem vergit*) say generations proceed from *negations*; *ex generationibus* reads like a slip for
  *ex negationibus*. English literal. Crux candidate.
- **0089 p2s43 @0627C — err (voice), low.** *Cur autem ista non opinantur contrariae docet* → "why these do not opine as contraries": the opinions are not
  the ones opining; sense is "why these are not reckoned contrary". Fix: "But why these are not opined to be contraries he teaches…". Not polarity.
- Rejected: p2s17 *ut non putet bonum neque malum esse … neque expetendum esse …* — Latin's *non … neque … neque* carried as "does not think either … or";
  negation count mismatch (6/4) is the pleonastic *neque* pair. Correct.
- Negations L 75 / E 73: explained at p2s17. Otherwise clean.

### 0090 (627D–630D) — CLEAN
- Every sentence read; per se / per accidens truth and falsity, and the conclusion (negation more false, hence more contrary) carried exactly at
  p2s16–p2s20, p2s28, p4s8, p4s13. Migne's inline *[F. quae vera]* (p2s12) rendered "[perhaps: which true]" — his apparatus, correct.
  Negations L 26 / E 26. Rejected: *magis falsior* → "more falser" (p2s16, p2s25): a Latin pleonasm kept on purpose; not proposed.
  Rejected: lemma p3s1 *maxime* vs commentary p4s9 *magis*: paraphrase that agrees with the argument; each rendered as printed.

### 0091 (630D–632D)
- **0091 p3s9 @0632A — migne? (low, not polarity).** *Si ergo huic **contrariae** opinioni quae est de homine quoniam homo est, illa opponitur quae est de homine
  quoniam homo non est* — the opinion "that a man is a man" is the TRUE one to which the negation is opposed (cf. p2s3 *ea quae est verae opposita*,
  p3s17); calling it "contrary" reads like a slip (for *verae*?) or a misplaced adjective (*huic opinioni … contraria illa opponitur*). English literal
  ("to this contrary opinion"). Crux candidate.
- Rejected: p3s15 *aut nusquam alicubi quidem contrariam reperiet* — unpunctuated run carried as printed ("or nowhere somewhere indeed he will find a
  contrary"), Pattern 8; the lemma (p2s2) supplies the sense.
- Negations L 49 / E 49. *minime* ×2 (p3s13, p3s16) → "by no means" correct. Otherwise clean.

### 0092 (632D–635D, the proportion argument, two tables)
- Tables p3–p5 (1. boni quoniam bonum est | 2. boni quoniam bonum non est · 3. non boni quoniam non bonum est | 4. non boni quoniam bonum est) and
  p9–p11 in the changed order (1. non boni quoniam bonum non est | 2. boni quoniam bonum est · 3. non boni quoniam bonum est | 4. boni quoniam bonum
  non est), with the Verae/Falsae heads: cell for cell exact, and each matches its prose description (p2s12–13, p6s6).
- `[cj: non esse bonum quod bonum est → … quod bonum non est]` p12s5 @0633D: **agree** — the opinion under examination is the first of the changed order,
  *non boni quoniam non bonum est* (p12s3, p12s9–10); printed "what is good is not good" is the false fourth. Dropped *non*.
- `[cj: bonum putat → non bonum putat]` p12s6: **agree** — the argument that follows (*possunt autem simul hae esse verae*, p12s7; parricide p12s8;
  conclusion p12s9 *ea quae id quod bonum non est non bonum putet*) needs both opinions true; the printed one is the false one. Dropped *non*.
- Migne's parenthetical *[n: (hoc quasi interrogativo modo dictum est.)]* p12s27 carried as a translated `[nt:]` — a prose note, Pattern 15. Fine.
- Negations L 127 / E 132: the two `[cj:]` glosses (+3), *nequidquam* (p12s14) and *neutri* (p12s15) counting differences. Explained. Otherwise clean.

### 0093 (635D–638A)
- **0093 p4s4 @0636D — migne?/TEI? (medium; the faithful English misleads).** *Et sensus quidem **homini** est, verba vero sic sunt.* Ours: "And the sense indeed is
  the man's, but the words are thus." Boethius's fixed transition is *Et sensus quidem hujusmodi est, verba autem/vero sic …* (0089 p2s40 verbatim;
  0090 p2s6/p4s1, 0084 p2s37 *Totus quidem sensus hujusmodi est*). *homini* looks like a misread or broken *hujusmodi*. As rendered, the English invents an
  attribution ("the man's") that the transition never makes. Recommend a plate read; if the plate prints *hujusmodi*, render "of this sort" with a pending
  TEI patch; if it prints *homini*, `[cj:]` (real word, faithful English misleads) or crux. Not polarity.
- Judged *omnino*: p4s1 *ut nihil omnino distet* → "stands apart in nothing at all" — correct.
- Rejected: p4s3 *Universalitas enim quantitati opponitur* → "is opposed to quantity" (one expects "belongs to"/*apponitur*?): literal, no polarity
  effect; at most a crux note.
- Negations L 44 / E 44; universal/particular examples (*nullum / nullus / non omne / non omnis*, p5s2–3, p6s7–9) exact. Otherwise clean.

### 0094 (638A–640A, end of the work + Migne's editorial note) — CLEAN
- Every sentence read; the closing syllogism (contraries cannot be in the same at once; what is true at once is not contrary) carried exactly,
  p2s2–p2s17. Negations L 27 / E 27. p2s21 (*labori nostro nihil ut alii nocituro, et si non oportebit, obloquitur*) is broken Latin with no subject for
  *obloquitur*; the English renders it as closely as the words allow and keeps *nihil* and *non* — not a finding (should already sit in cruces, see below).

---

## After the findings: reconciliation with `cruces.md` (stints 23–29, read only after everything above was written)

### Each of my findings: already logged / new
| site | class | status |
|---|---|---|
| 0073 p4s13 *at* | migne (minor) | already logged (stint 23, crux only) — agree |
| 0074 p2s13 *opponitur contradictoriae* | err (binding) | already logged (rendered as adjective on the 483A precedent) — I still propose "as its contradictory"; low |
| 0074 p2s36 *quas negationes esse dicit* | migne? | **new** (low) |
| 0075 p2s22–24 Diodorus *non est* | migne? | already logged (crux, 421B class) — agree |
| 0077 p2s3 *Neque ego arbitror* | migne? | already logged (crux, polarity-adjacent) — agree crux only |
| 0078 p8s13 *oppositioni* | migne? | already logged — agree |
| 0080 p1s13 / 0081 p1s25 *non erit possibile utrumque* | neg (scope of English "both … not") | **new** (low) |
| 0081 p1s10 *quod impossibile est, fiet id quod necessarium est esse* | err (construal) | already logged as "apodosis lacks its predicate" — **I disagree with the crux's reading**: *quod impossibile est* IS the predicate ("what is necessary will become what is impossible"); fix proposed |
| 0081 p1s30 *sit* / lemma *fit* | migne?/TEI | already logged (lemma differences) — agree crux only |
| 0082 p2s10 *dandae tamen manus sunt* | register | **new** (low) |
| 0083 p2s15 *et possibile est, et possibile non est* | **neg (non moved from act to mode)** | **new** (medium) |
| 0083 p2s41 *Non modo omne … non potest* | neg (scope) | already logged ("omne … non scope kept in English order … no repair") — **I propose the repair**: English "everything … cannot" reads as a universal denial |
| 0084 p2s13 *ut nunc non caleret* | migne? | already logged; orchestrator ruled crux only — agree |
| 0084 p2s28 *pluralitate* | migne? | already logged — agree |
| 0087 p2s16 *immedietas* | migne?/err | already logged (crux only) — agree with the ruling; English unavoidably broken |
| 0089 p2s38 *ex generationibus* | migne? | already logged — agree |
| 0089 p2s39 *ei opinioni* | migne (case slip) | already logged, orchestrator question open — my verdict: **crux only** (case slip / misbuilt comparison whose thesis survives), not `[cj:]` |
| 0089 p2s43 *non opinantur contrariae* | err (voice) | already logged (rendered as deponent active) — I propose "are not opined to be contraries"; low |
| 0091 p3s9 *huic contrariae opinioni* | migne? | already logged — agree crux only |
| 0093 p4s4 *sensus quidem homini est* | migne?/TEI | already logged (all three copies *homini*; crux only, "the man's") — agree by ruling, but note the English invents an attribution; I would accept a `[cj:]` (faithful English misleads) if the orchestrator extends Pattern 18 |

### Verdicts on every cruces item named for the blind read in my range
**Stint 23 (0073 only):** 0073 p3s6 `[cj: impossibile → impossibilius]` (orchestrator-added) — **stands**. 0073 p4s13 *at* — **stands** (crux). 0073 p4s9 fragment — stands.

**Stint 24 (0074–0077):** 0076 p2s4 `[cj:]` impossibile→possibile — **stands**. 0076 p2s40 `[cj:]` Nec eam→Necnon eam — **stands**. 0076 table row p6 `[cj:]` — **stands**. 0074 p2s9, p2s41 `[cj:]` admodum (plate: fused at both) — **stand**. 0074 p1s9 *nec … nunquam* — **stands** (crux only, emphatic). 0076 p2s4 and p2s48 direction of *sequi* ("are followed by", after the 598C lemma) — **stand**, the lemma fixes it. 0076 p2s49–51 — **stands** (literal; a broken list). 0075 p2s22–24 Diodorus — **stands** (crux). 0077 p2s3 *Neque ego arbitror* — **stands** (crux only). `[sic: possibibile]` 0076 p2s23 — **stands** (plate: doubled syllable within the line, so my break hypothesis is withdrawn).

**Stint 25 (0078–0081):** 0078 p2s12 `[cj: fieri potest → fieri non potest]` — **stands**, but the crux should name the appositive construal ("what is possible — what can come about — will be impossible"). 0078 p2s17 `[cj:]` — **stands**. 0078 p7s1 lemma *fit* (bracket removed by orchestrator) — **stands as crux**. 0080 p5s1 `[cj:]` — **stands**. 0078 p2s2–3 — stands. 0078 p8s13 *oppositioni* — stands (crux). 604C diagram — stands (table cells match). 0079 p2s19–20 — stands. 0080 p2s6 *mentiretur*, p2s24 *aliquid impossibile*, p2s26–27 — stand (literal). 0081 p1s10 — **fix**: "that which is necessary to be will become what is impossible" (see 0081 above).

**Stint 26 (0082–0084):** 0083 p2s1 `[cj: consentiret → non consentiret]` — **stands**. 0084 p1s4 `[cj: ambulantia → ambulat jam]` — **stands**. 0082 p2s29 *Aristoteles verbis* (sic removed, "Aristotle's") — **stands**. 0084 p2s13 *ut nunc non caleret* — **stands** (crux only). 0083 p2s1 *Non vere illud metuit* — **stands** ("He did not truly fear that"; subject unexpressed, no polarity effect). 0083 p2s27 *ambulat potest* — stands. 0083 p2s41 *omne … non* — **fix**: "Not only can not everything which is said to be possible be of contraries, …". 0084 p2s7, p2s30 — stand.

**Stint 27 (0085–0089):** 0087 p1s3 `[cj: vera, falsae → falsa, verae]` — **stands** (true/false interchanged). 0087 p2s23 `[cj: dicit esse → dicit non esse]` — **stands**. 0088 p2s9 `[cj: possunt → non possunt]` — **stands**. 0087 p2s16 *immedietas* — stands (crux). 0087 p2s26 anacoluthon — stands. 0085 p5s2 *consequentiam consensum* — stands. 0086 p2s10 — stands. 0089 p2s13 P196 *pervagatum* (patched) — stands. 0089 p2s17 *neque expetendum* (polarity-adjacent) — **stands**: the *non putet … neque … neque* reading construes and nothing is reversed. 0089 p2s38 *ex generationibus* — stands (crux). 0089 p2s39 *ei opinioni* — **crux only** (my answer to the open question; see table).

**Stint 28 (0090–0092):** 0092 p12s5 `[cj:]` — **stands**. 0092 p12s6 `[cj: bonum putat → non bonum putat]` — **stands**; the subject-construal with *potius* for *quam* is too strained (and p12s9 restates the pair with *non bonum putet*). 0092 p12s18 inverted proportion — stands (crux). p12s21 — stands. p12s30 *quae verae est contraria* — stands. p2s9 *quaternarius* — stands (crux). p2s12 *Si*/*Sit* — stands (crux). 0090 p2s27 *apta* — stands (crux). 0090 p2s16 supplied "destroys" — stands (the verb is carried from the coordinate clause, nothing added to the argument). 0090 p1s3 lemma *et falsa* — stands ("also false"). 0091 p3s9 *contrariae* — stands (crux). 0091 p3s15 *nusquam alicubi* — stands. 0091 p3s19 — stands. 0090 p2s12 Migne bracket "[perhaps: which true]" — **stands** (translated per the tier ruling).

**Stint 29 (0093–0094):** 0093 p4s3 *quantitati opponitur* — stands (crux). 0093 p4s4 *homini* — stands by ruling (see table). 0093 p6s1 *tollit* — stands. 0093 p6s3 anacoluthon — stands. 0094 p2s2 semicolon — stands (Pattern 8). 0094 p2s9 *Idcirco quoniam* — stands. 0094 p2s21 *nihil ut alii nocituro … obloquitur* — stands (*nihil* and *non* both carried). 0094 p3 the *officio* decision (first printing, no *officio*; "wanting to what is ours") — **stands**.

### `[cj:]` / `[sic:]` agreement (all in range)
- `[cj:]` (16): 0073 p3s6; 0074 p2s9, p2s41; 0076 p2s4, p2s40, table p6; 0078 p2s12 (agree with caveat), p2s17; 0080 p5s1; 0083 p2s1; 0084 p1s4;
  0087 p1s3, p2s23; 0088 p2s9; 0092 p12s5, p12s6 — **agree the printed Latin fails at every one** (0078 p2s12 weakest; an appositive construal exists).
- `[sic:]` (1): 0076 p2s23 *possibibile* — **agree** (non-word; plate-confirmed per crux).

## Clean chunks (read in full, no finding of ours and no new Migne candidate)
0076 (cj agreements only), 0079, 0085, 0086, 0088 (cj agreement only), 0090, 0092 (cj agreements only), 0094.

## Rejected candidates (with reason) — collected
0074 p1s9 *nec … nunquam* (emphatic, agrees with argument); 0074 p2s11 *omnino … non* "not at all" (right); 0075 p2s14 *jam … non* "not yet" (sense fine);
0079 p1s1 *contrariae … redditur* (strained but glossed by its commentary); 0079 p2s19–20 anacoluthon; 0081 p1s22 *non erunt* vs lemma *nondum*
(paraphrase); 0083 p1s3/p2s9 *non secundum rationem possunt* (awkward, placement right); 0083 p2s19 *non omnis … non potest* (both carried);
0083 p2s27 *ambulat potest*; 0086 p2s10 *universale esse dubium*; 0089 p2s17 *neque expetendum*; 0090 *magis falsior*; 0090 lemma *maxime* vs
commentary *magis*; 0091 p3s15 *nusquam alicubi*; 0093 p4s3 *quantitati opponitur*; 0094 p2s21 broken close. 0076 p2s23 break hypothesis (withdrawn: plate shows mid-line).

## Negation table (crude per-chunk count, Latin non/nec/neque/nisi/haud/nunquam/nullus/nihil/nemo/ne/nolo… vs English not/no/nor/neither/never/none/nothing/unless/except/lest/cannot)
| chunk | L | E | mismatch explained |
|---|---|---|---|
| 0073 | 64 | 64 | — |
| 0074 | 103 | 103 | — |
| 0075 | 72 | 72 | — |
| 0076 | 141 | 144 | `[cj:]` gloss row p6 (+2); *nolumus* "do not wish" (+1) |
| 0077 | 7 | 8 | *nequit* "cannot" |
| 0078 | 97 | 99 | two `[cj:]` glosses |
| 0079 | 42 | 42 | — |
| 0080 | 106 | 109 | `[cj:]` gloss (+2); *nondum* (+1) |
| 0081 | 72 | 72 | — |
| 0082 | 57 | 57 | — |
| 0083 | 86 | 86 | balanced, but p2s15's *non* placed on the mode in English (finding) |
| 0084 | 84 | 85 | *nihilque* not counted |
| 0085 | 31 | 34 | *nondum* ×2, *nullae* not counted |
| 0086 | 16 | 16 | — |
| 0087 | 19 | 20 | `[cj:]` gloss |
| 0088 | 13 | 14 | `[cj:]` gloss |
| 0089 | 75 | 73 | p2s17 pleonastic *non … neque … neque* → "does not … either … or" |
| 0090 | 26 | 26 | — |
| 0091 | 49 | 49 | — |
| 0092 | 127 | 132 | two `[cj:]` glosses (+3); *nequidquam*, *neutri* |
| 0093 | 44 | 44 | — |
| 0094 | 27 | 27 | — |

**Our negation defects in range: 3** (0083 p2s15, medium; 0083 p2s41, low–medium; 0080 p1s13 = 0081 p1s25 "both … not" scope, low). No dropped and no added negation found anywhere in 0073–0094; every table row matches its Latin.
