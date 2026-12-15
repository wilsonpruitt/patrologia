# Victorine tier A: blind read, reader R-C (2026-12-14)

Range: **11577** (Walter of St Victor, *Contra IV labyrinthos Franciae*, Bulaeus's excerpts), chunks **0004–0013**,
cols 1142B–1172A. Every sentence of every chunk read, Latin against English, sentence by sentence (interleaved by
`⟦s⟧` key; keys match in all chunks except the two marker merges noted under Rejected).

Method: findings formed blind and written to scratch (`/private/tmp/claude-501/s/143311969742/scratchpad/vicA-RC/formed.txt`)
**before** any cruces file was opened. Only then were `src/english/11577/cruces-S4/S5/S6.md` read, to mark each finding
**logged** or **new**. A logged entry was not taken to mean the rendering was right (7a′): where a crux defends a rendering
I think is wrong, the finding stands and is marked **logged, disputed**. One finding was then checked against a local source
TEI (Peter of Poitiers, `sources/pl/tei/11777.xml`).

Classes: **neg** (negation dropped/added/scope changed) · **err** (sense, referent, agency) · **migne** (the printed Latin
contradicts its own neighbour; report, do not fix) · **register**.

---

## A. Our defects: neg and err (the serious class)

### 1. 0010 @1160C. *quod nullus* supplied with the wrong verb. **err (sense reversed). High. Logged, disputed.**
- LA: *Alii dicunt, in quorum opinione est magister meus, quod potentia increata potuit deponere animam, quando vellet; quod nullus.*
- EN: "Others say, and in their opinion is my master, that the uncreated power could lay down the soul when it would; **which no one holds**."
- The supplied "holds" makes Peter say that nobody holds the opinion he has just given as his own master's. **Peter of Poitiers'
  own text (TEI 11777, PL 211 col. 1220B–C) reads *quod nullus potest*.** The sense is "which no one [else] can do" (cf. John 10:18).
  The crux (S6 l.20) defends "holds" by analogy with 1161B *quod nemo dicit*. The source refutes it.
- Fix: "…could lay down the soul when it would, **which no one [else] can do**." (Or "which no one can.")

### 2. 0008 @1155B. *non solum … sed nec … patitur*: negation scope lost. **neg (scope). High. New.**
- LA: *quartum addemus talem, qui non solum impie quaerere, sed nec audire patitur peccata Matris.*
- EN: "a fourth such, who **suffers** the sins of the Mother **not only to be impiously inquired into**, but not even to be heard of."
- The Latin idiom *non solum X sed ne Y quidem patitur* negates both members: he does not allow the sins to be inquired into, nor
  even mentioned. The English puts "suffers" before "not only", so the first member reads as permission: Augustine "suffers the
  sins of the Mother to be impiously inquired into". That is the opposite of the next sentence (*nullam prorsus haberi volo quaestionem*).
  The negation count matches (2/2), so a count cannot see this one.
- Fix: "a fourth, who not only does not suffer the sins of the Mother to be impiously inquired into, but does not suffer them even to be heard of."

### 3. 0011 @1166C. Manichees: denial and admission merged. **err (scope/agency). Medium-high. New.**
- LA: *Similibus fabulis Manichaei Christum suum, licet negent de femina natum, locutum, passum et mortuum hominem, quia non audent nec possunt negare, omnia illum per magiam simulasse dicunt.*
- EN: "although they deny that their Christ was a man born of a woman, **who spoke, suffered and died**, because they dare not and cannot deny it, say that he simulated all things by magic."
- The concessive *licet negent* governs only *de femina natum*. The participles *locutum, passum et mortuum hominem* are what
  they *non audent nec possunt negare*. The English puts all of it inside "they deny". The sentence then says they deny
  his speaking, suffering and dying "because they dare not deny it", which contradicts itself, and it breaks the parallel with
  1166B (*quia negare mortuum Christum non audes*).
- Fix: "although they deny that their Christ was born of a woman, yet, because they dare not and cannot deny that he spoke, suffered and died a man, they say he simulated all these things by magic."

### 4. 0010 @1161A. *non secundum quod est homo, est aliquid, sed alicujus modi*: negation bound to the wrong term. **neg (scope). Medium. New.**
- LA: *Si enim accidens, habebitur quod Deus, non secundum quod est homo, est aliquid, sed alicujus modi; si vero praedicat personam, verum est quod Deus, secundum quod est homo, est … aliquid.*
- EN: "it will be held that God, **not as he is man, is something**, but of some kind".
- The *non … sed* contrasts *aliquid* with *alicujus modi*, and the second limb (*secundum quod est homo, est … aliquid*) is
  the positive of it. The English attaches "not" to "as he is man", so it says that God *apart from his manhood* is something.
- Fix: "it will be held that God, as he is man, is not something, but of some kind".

### 5. 0008 @1157A. Athanasius: *Non peccavit … ut … offerret*: negation reaches the purpose clause. **neg (scope). Medium-low. New.**
- LA: *Non peccavit Verbum quod aliorum peccata liberavit, ut mutatum in carnem, semetipsum pro seipso offerret, et sacrificium seipsum liberaret. Absit, non est ita; pro nobis corpus suum obtulit.*
- EN: "The Word did not sin, which freed the sins of others, **so that**, changed into flesh, it should offer itself for itself…"
- *non … ut* = "did not sin, so as to [have to] offer itself for itself". The relative clause sits between "did not sin" and
  "so that", so the English reads as if the Word freed others' sins *in order to* offer itself for itself. The next sentence
  (*Absit, non est ita*) denies exactly that.
- Fix: "The Word, which freed the sins of others, did not sin, so as to offer itself, changed into flesh, for itself and to free itself as a sacrifice."

### 6. 0012 @1168C. *nunquam … exstitit, ut … posset dici*: same shape. **neg (scope). Low-medium. New.**
- LA: *quia quod factum est, vel quod suscepit, nunquam ens alienum extra suam personam exstitit, ut post assumptum recte posset dici abjectio vel personae immutatio.*
- EN: "never existed as an alien being outside his person, **so that** after the assumption it could rightly be called a casting-off or a change of person."
- The negative governs the result clause. The English "so that … could rightly be called" reads as an affirmed consequence.
- Fix: "…never existed as an alien being outside his person, in such a way that after the assumption it could rightly be called…" (or "…so that it could not rightly be called…" if the English prefers to move the negative). See also D-11 on *abjectio*.

### 7. 0005 @1147D. Num 23:19 rendered as statements. **err / migne (punctuation). Medium. Logged, disputed.**
- LA: *Dixit ergo et non faciet; locutus est et non adimplebit*
- EN: "He said, therefore, and he will not do; he spoke, and he will not fulfil"
- The English asserts that God will not do what he said. It does so one sentence after *nec mentiri … potest Deus*, in a
  passage adduced to prove that he cannot lie. Latin needs no particle to be interrogative, and the question mark is the
  editor's punctuation, not a word. The crux (S5 l.24) sees this ("the plate's punctuation makes it look as if he will not")
  and still keeps the statements. By 7a the English should not assert what the argument denies when the words themselves
  allow the question.
- Fix: "Hath he said, then, and will he not do? hath he spoken, and will he not fulfil?" Keep the crux noting the plate's points.

### 8. 0007 @1154C. *Tamen est indubitanter et in eum credit*: subject. **err (agency). Low-medium. Logged, disputed.**
- EN: "Yet it is beyond doubt, and **he** believes in him, who…"
- The nearest subject is the schoolman (*homo totus humanis sensibus … timet*). "He believes" therefore reads as the schoolman
  believing, which reverses Walter's charge. The subject Walter means is *catholica* (fides/Ecclesia), the last word before the colon.
- Fix: "Yet [the Catholic faith] is beyond doubt, and believes in him who…", or at least "she believes".

### 9. 0012 @1166C. *sicut novus evangelista*: a second person invented. **err (referent). Low-medium. New.**
- LA: *ita sacramentum Incarnationis irridet, sicut novus evangelista quem habemus in Francia.*
- EN: "he so mocks the sacrament of the Incarnation, **as does** the new evangelist whom we have in France."
- In Bernard the "new evangelist in France" is Abelard himself: he mocks it *as* (being) the new evangelist. "As does" adds a
  second man.
- Fix: "he so mocks the sacrament of the Incarnation, like the new evangelist whom we have in France [that he is]", or just drop "does".

### 10. 0006 @1150A. *religiosi existimant credi*. **err (agency). Low. New.**
- EN: "and think **it** religious to be believed if it is said…"
- *religiosi* is nominative plural, agreeing with the heretics: "they think they will be believed devout if it is said…". The
  English turns it into a neuter predicate.
- Fix: "and think they will be believed religious if it is said that…"

### 11. 0004 @1144C. Leo, *quale corpus Jesu … ingressus intulerit*. **err (agency). Low. New.**
- EN: "what body of Jesus, the doors being shut, **brought itself in** to the sight of the disciples"
- *ingressus* is masculine, so the one who entered is Jesus. *corpus* is the object of *intulerit*: "what body Jesus, having
  entered with the doors shut, brought before the disciples' sight". The English makes the body the agent.

### 12. 0009 @1159B. *Augustinus ille vere Catholica aliqua temere se scripsisse retractans*. **err/migne. Low-medium. Logged, disputed.**
- EN: "That Augustine, retracting that he had rashly written some **truly Catholic** things"
- As rendered, Augustine retracts things that were truly Catholic. That is absurd in the argument, which holds him up as the
  model of humility about his *errors*. The likely sense is *vere Catholicus* ("that truly Catholic Augustine, retracting that he
  had rashly written some things"). Either take *Catholica* as a defect (crux) or construe it so that the English does not say
  this. The crux (S5 l.86) only records the rendering.

### 13. 0006 @1149C. *uti non esse nec aliquid sit*. **err. Low. Logged.**
- EN "then it follows that, **so as not to be**, neither is he something": the purpose sense is imported. The consecutive reading,
  "it follows that he neither is nor is something", is closer to *ut*. The crux records the rendering only.

### 14. 0010 @1159C, capitulum 11. *et quod homo, nec humanitas facta quid*. **err. Low. New.**
- EN: "and that man, nor humanity, was made a what". The English line reads affirmatively for "man". Cf. 1161B (*Non enim
  humanitas facit eum quid*): "and that neither man nor humanity made [him] a what".

## B. Migne's defects (report only; the English is literal in each case)

| # | Chunk @col | Printed | Neighbour it contradicts / expected | Conf. | Status |
|---|---|---|---|---|---|
| D-1 | 0006 @1148C | *quamvis multis constet, **multa** tamen ratione multiplici vel saltem duplici veneratione coli potest* | Same sentence: *nullo modo duplex vel multiplex*; next: *nec in persona, nec in cultura dividi potest*. *saltem* + *tamen* after *quamvis* want **nulla** ("by no means can he be worshipped with manifold or even twofold veneration"). EN "can yet in many a respect be worshipped with manifold or at least twofold veneration" asserts the heresy Walter is refuting. | Medium-high | **New** |
| D-2 | 0006 @1151B | Jerome: *Nec adversariorum, si honestum quid habuerint, nec amicorum laudanda sunt vitia* | Jerome's maxim has two predicates (*adversariorum … vituperanda sunt bona; nec amicorum laudanda sunt vitia*). A homoeoteleuton lacuna makes the adversaries' *vices* "not to be praised if they had anything honourable". | Medium (from memory of Jerome, *In Is.* on 5:20; not checked against TEI) | **New** |
| D-3 | 0006 @1149D | *Deus quem colitis non est **Deus*** | Next sentence: *quoniam Deus non est homo*. Expected *homo*. | Medium | Logged (S5 l.34) |
| D-4 | 0007 @1152C | *non naturae **visibilitate**, sed Dei dignatione* | Gennadius/Lombard *versibilitate*. | Medium-high | Logged (S5 l.52) |
| D-5 | 0008 @1156D | Heb 7:3 *sine matre, **initium dierum neque vitae** habens* | First *neque* and *finem* dropped, so the English says Christ has "beginning of days". | High (defect exists; whose is a plate question) | Logged as Vulgate divergence only (S5 l.127). ⚑ The English consequence ("having beginning of days") is not noted in the crux. |
| D-6 | 0008 @1157D | *Nam qui pro se oblatione pro sacrificio indigeret, ab omni peccato liber est* | Says that one who needs an oblation for himself is sinless. Cyril has a question. | Medium | Logged (S5 l.77) |
| D-7 | 0011 @1164B | *Vere poterat dici non esse homo, **si** illa duo inter se unita … fuissent* | Next: *Cum vero inter se nunquam unita fuerint, … nec homo nec hominis sunt*. The logic wants **nisi**. | Medium | **New** |
| D-8 | 0011 @1164C | *Christus est **non** Filius, id est Verbum divinum, humana phantasia non natura vestitum* | Definition frame (*habens … habens*). | Low | Logged (S6 l.42) |
| D-9 | 0005 @1145D | *omnis homo **vetus** constituitur* | Lombard *verus*. | Medium | Logged (S5 l.18) |
| D-10 | 0004 @1143D | *totum mundum **meretricibus** repleverunt* | Sense wants martyrs/believers. | Low | Logged (S4 l.69) |
| D-11 | 0012 @1168C | *posset dici **abjectio** vel personae immutatio* | Same sentence: *nihil … adauctus*; cf. 1150C *nec adjectio*. Expected **adjectio** ("an addition"). | Low-medium | **New** |
| D-12 | 0012 @1166D | *Catholica veritas undique **nos** premit … perfidia … **nos** obruit* | Capitulum 20 (1160A): the *heretics* are overwhelmed by the Jews' faithlessness. Expected *vos*. | Low | **New** |
| D-13 | 0013 @1169D | *non potest recte dici **Dominus** homo* | Capitulum 25: *non debet dici **Dominicus** homo*. | Low-medium | **New** |
| D-14 | 0013 @1170A | *naribus **habitum** trahit* | Jerome *halitum*. | High | Logged (S6 l.67) |
| D-15 | 0012 @1167B | *ab [abs] ipsa corruptione* | Parallel *absque peccato*. Sense "without". EN "from [abs] that very corruption" can read as "living a life out of corruption". Low **err** on our side too. | Low | Logged (S6 l.55, as Migne's bracket) |

## C. Register

- 0011 @1164C *nec … quidquam fecerit* → "since he did anything neither according to…": negation correct but unidiomatic. Prefer "since he did nothing either according to the soul, or…".
- 0011 @1165A *Anima rationalis non est nisi hominis* → "A rational soul is not, except of a man": prefer "A rational soul belongs to none but a man".
- 0010 @1160C Damascene *Non est communem speciem … accipere* → "It is not to take": prefer "One may not take" (logged S6 l.19).
- *dignatione*: "deigning" (0007 @1152C) vs "condescension" (0013 @1168D) for the same thesis quoted twice. Harmonise.

## D. Clean chunks

No chunk in the range is free of every finding. No chunk was found with a **dropped or added negation**: every
per-sentence mismatch is explained below. The following have **no our-side neg defect** (findings there are err, migne or register only):
**0004, 0005, 0006, 0007, 0009, 0013.** Chunks carrying a neg-scope defect: **0008** (A-2, A-5), **0010** (A-4), **0012** (A-6).
0011 carries A-3 (scope/agency of a concessive, err class but negation-bearing).

## E. Rejected candidates (with reason)

- 0004 @1142C *animam et carnem non amisit*: "What Christ was from the parts, soul and flesh, he did not lose". Equivalent. OK.
- 0004 @1143B Bernard *et tunc absque praejudicio*: rendered as printed. OK.
- 0004 @1143C `[d: eternal,]`: the doubling is the plate's (*aeternum, antiquum, aeternum*). A marker, not my subject.
- 0005 @1145D *Etsi his locutionibus non dicitur*: Lombard asks *an … dicatur*, but the *non* is printed and the English carries it. OK.
- 0005 @1146C *Facta est igitur illa persona, vel ut quibusdam placet, quoddam subsistens*: the comma after "was made" is slightly misleading but the sense is recoverable. Not raised.
- 0005 @1147B *Nunquid … vere diceretur*: rendered as a plain question. Acceptable.
- 0006 @1148D *uni hominis*: crux withdrawn the [sic]. English "one [thing] of the man" is right.
- 0006 @1150A Pope Euticius, *ut verum Deum, ita et verum ignorat hominem*: the English ("as he is ignorant of … true God, so also … true man") follows the *ut … ita* construction with *ignorat* governing both. Defensible.
- 0006 @1150B–C Nestorius fragments: literal. OK.
- 0006 p6 / 0007 p1: English `⟦s1+2⟧` / `⟦s2+3⟧` merges where the Latin splits at the abbreviations *SS.* and *De doc. Christ.* Sentence-marker matter, no sense effect.
- 0007 @1153A *velut inimicum sibi dignitatis*: garbled in the Latin, rendered literally. Not raised.
- 0008 @1154D *post concessum angeli* → "after the angel's granting": loose (perhaps "after her consent to the angel"), but no polarity issue.
- 0008 @1157D `[cj: factum ipsum; read factum non ipsum]`: the English renders the printed text with the conjecture marked. Correct handling.
- 0009 @1158C *sed nec … legitur de sanguine, vel saltem de sanguine*: "or at least" under a negation reads oddly ("or even" is better). Not raised as a finding.
- 0010 @1160D *veritatem carnis et sanguinis* (Lombard *animae*): a real word that construes. Not raised.
- 0011 @1163D *Ita tunica Petri, quamvis … conjungatur, copuletur, uniatur*: the English turns the *quamvis* subjunctives into a main clause. The Latin itself has no main verb. Not raised.
- 0011 @1165A *quia corpus non est aliquid quod non moveatur*: double negation carried. OK.
- 0012 @1168B *nec … nec … minime valet … quin*: the English "neither … nor … by no means able … but that" mirrors the Latin. OK.
- 0013 @1170A `[cj: voluerint; read noluerint]`: correct handling (Jerome reads *noluerint*).

## F. Negation table

Counted mechanically: Latin non nec neque nisi haud nunquam null- nihil nil nemo ne nescio nolo nequaquam nullatenus minime
neutr- necdum nonne quin. English not no nor neither never nothing none nowhere except unless cannot lest without, n't,
"no one". Markers stripped. Whole-chunk totals:

| Chunk | LA | EN |
|---|---|---|
| 0004 | 39 | 42 |
| 0005 | 58 | 59 |
| 0006 | 88 | 88 |
| 0007 | 48 | 51 |
| 0008 | 46 | 54 |
| 0009 | 23 | 24 |
| 0010 | 71 | 70 |
| 0011 | 176 | 172 |
| 0012 | 38 | 42 |
| 0013 | 40 | 40 |

Every **per-sentence** mismatch (24 sentences) was checked and explained. None is a dropped or added negation:
- *nisi* rendered "but"/"except"/"nothing but" with one English token for two Latin (*non … nisi*): 0004 p2.s1; 0005 p32.s3; 0008 p1.s3; 0010 p34.s6; 0011 p2.s19, p4.s5.
- *nescio quis/quod* = "some … or other" (idiom, not a negation): 0008 p6.s7; 0011 p1.s19.
- *nec non* = "and also": 0009 p1.s1.
- *non … neque … neque* → "understanding neither … nor": 0004 p2.s3.
- *-ne* enclitic counted as *ne*: 0013 p1.s22 (*Quisquam ne*).
- English-only tokens for Latin negatives the regex misses (*nequit* "cannot", *negabat* "denied", *nihilo/nihilque*, *noluerunt* "would not", *nescivimus* "did not know", *quin* "but that", *de nihilo* "from nothing", *nulli dubium quin* "doubtful to no one but that"): 0004 p2.s15; 0006 p1.s6, p7.s12; 0007 p2.s1, p2.s5, p7.s3; 0008 p1.s6, p2.s1; 0012 p3.s16, p3.s17, p3.s24.
- *neutrum nec … nec* compressed to "neither … nor": 0011 p2.s15, p3.s11.

The three serious items in A (A-2, A-3, A-4) all have **matching counts**. Each is a scope or binding error, which is exactly what the runbook's 4a note warns a count cannot see.

## G. Tally

- **Ours (neg):** 4: A-2, A-4, A-5, A-6.
- **Ours (err):** 10: A-1, A-3, A-7, A-8, A-9, A-10, A-11, A-12, A-13, A-14.
- **Migne:** 15: D-1 to D-15.
- **Register:** 4.
- **New vs logged:** new are A-2, A-3, A-4, A-5, A-6, A-9, A-10, A-11, A-14, D-1, D-2, D-7, D-11, D-12, D-13. Logged and **disputed** are A-1, A-7, A-8, A-12. All other items are logged.
