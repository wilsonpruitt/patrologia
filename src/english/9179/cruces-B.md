## Cruces — 9179, stint B: chunks 0005–0009 (cols 0362D–0376D)

*De divina praedestinatione* (work 4155, text 9179), Eriugena queue E7, round 1, stint B, 2026-12-09.
End of CAP. II (§IV–VI), CAP. III, CAP. IV (the grace chapter), CAP. V §I–III. Governed by
`translation-style.md` (Patterns 7/7a, 8, 17, E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` and
`data/briefs/E7-STINT-BRIEF.md`. Eriugena's own Latin, class A: no `[gr:]`. No translation was consulted.

**Plate.** Every column of the range was read at the archive plate, leaves n217–n224 (corners read on every
leaf: 361/362 … 375/376; `leaf = (odd column + 73)/2` held throughout), with Google Books Princeton
`YkVOAAAAYAAJ` PA361–PA375 as second witness on every leaf; the archive clips the right column of the
even-numbered (JOANNIS SCOTI) leaves n218, n220, n222, n224, and those columns were read on Princeton.
Michigan `AXTYAAAAMAAJ` PA367 was opened for n220's VL line ends. Reads:
`data/briefs/9179-PLATE-READS-B.json`. Floss rows: `data/briefs/9179-PLATE-NOTES-B.tsv` (75 rows: 57 `vl`, of
which key 6* on n218 twice, 18 `fn`, 0 `vl-prose`); a scratch-tree dry run of the injector placed 75/75, and
`verify-english` against that injected Latin reports nothing for 0005–0009. TEI divergences:
`data/briefs/9179-PENDING-TEI-PATCHES-B.md` (one).

**Expected verifier mismatch until the merge** ("note markers — Latin 0, English k"): 0005 k=4, 0006 k=5,
0007 k=1, 0008 k=2, 0009 k=6 (all `fn` twins).

**Em-dashes.** The verifier counts four "supplied" em-dashes (0006 ×2, 0009 ×2). They are not supplied: the
TEI writes `--` and the plate prints a rule at each (0366C *priore —ut*, 0366D *bipertita » —ut*, 0375C
*non fecisse — quomodo … ultor? — nullum*).

## Standing decisions for this range

- **Second person (Pattern 17).** Eriugena's apostrophe to Gottschalk (*haeretice*, *G[otescalce]*, *tu*) is
  singular: **thou** throughout 0005–0007. The apostrophe to Charity (0007 §VI, *O aeterna caritas … te*) is
  singular: **thou**. The plural *poteritis / creditis / potestis / cogemini* (0008 §III, to those who deny
  free choice) is **you**. Augustine's *tu* in the *De libero arbitrio* quotation and the *tu dixeris* that
  follows it (0009 §II) is singular: **thou**. Christ's *potestis* to the disciples (John 15:5) is **you**.
- ***G[otescalce]*** (0005 ×3, 0364A, 0365B, 0365B–C): Floss's bracketed expansion of the codex's *G.* is
  carried as **G[ottschalk]**, the bracket kept. *Gotescalcana* is "Gottschalkian"; *Gotescalci* "of
  Gottschalk". In the NOTAE, *Gotescalci / Gotesc.* is "Gottschalk's".
- **Supplied words in Floss's square brackets** are carried as brackets around the English: 0371D *[ex]* →
  "[from]"; 0375D *futura [sunt]* → "[are] to come".
- **Greek kept in Greek script:** 0365B ἠχώ (his gloss *vocis imago* rendered "the image of the voice");
  0371A ἀποδεικτική (no Latin gloss given; the phrase *rationis specie, quae dicitur ἀποδεικτική* rendered
  "that species of reason which is called ἀποδεικτική").
- **Locator NOTAE** (`fn` + English `[nt:]`, RULING 4): book names in English, the Vulgate psalm numbering
  kept as Floss prints it (Psalm 110:2, Psalm 113:3), on the 9182/9184 model. Augustine's works in English
  italic: *On the Gift of Perseverance*, *Enchiridion*, *On Free Choice*. Floss's trailing comma after
  *c. 7* (n223 b) is carried.

## Cruces

### 0005 (0362D–0365C)

- **0362C–0363A *Ut enim, exempli causa, pauca de multis ponamus.*** A purpose clause with no main verb,
  closed by a full stop on the plate; carried as the fragment "For, to set down, for the sake of example, a few
  things out of many." (Pattern 8).
- **0363A *de sua et in sua universa creatura facienda esse … disposuit*:** "which God disposed … were to be
  made from his universal creation and in it". *de sua et in sua* both govern *universa creatura*.
- **0363C *tormenta … aeterna*:** "eternal tortures", kept apart from *supplicium* ("torment", 0376A) and
  *poena* ("punishment"). See TERMS ⚑.
- **0364A Scripture.** *Magna opera Domini, exquisita in omnes voluntates ejus* agrees with the Clementine
  Ps 110:2 (no `[var:]`); the plural *voluntates* is rendered "wills" because the next sentence turns on it
  (*Non dixit in omnes necessitates ejus, sed in omnes voluntates*). *Omnia quaecunque voluit, Dominus fecit*
  agrees word for word with **Ps 134:6** (*Omnia quaecumque voluit Dominus fecit*), not with the verse Floss's
  NOTA c cites, *Psal. CXIII, 3* (= Clementine Ps 113:11, *omnia quaecumque voluit fecit*, no *Dominus*). Our
  `[nt:]` gives Floss's locator as printed ("Psalm 113:3"); no `[var:]`, since the quotation matches a
  Vulgate verse. *Voluntati enim ejus quis resistit?* = Rom 9:19 verbatim, unmarked on the plate.
- **0364B *Colligitur Dei voluntas ipsa est necessitas*:** no *quod*, no colon on the plate; rendered "It is
  gathered that the will of God is itself necessity" ("that" supplies no punctuation).
- **0364C *quae vel eam impelleret, vel ei impediret*:** *impedire* with a dative; rendered "or be a
  hindrance to it".
- **0365A *quarum nec una, nec altera stare nequit*** (7a, negation fidelity): three negatives; the
  sense the argument needs is "neither of which can stand". Carried as printed, "of which neither the one
  nor the other cannot stand". Both copies print *nequit*; no VL key at the word. Logged, not marked (a real
  word; not a single-word substitution that a `[cj:]` could carry).
- **0365A *Quam et errando separat … finxit*:** the subject is Gottschalk, unnamed in the sentence; rendered
  "he". *pro eo* (masculine against *quam*, feminine) is rendered "in its place".
- **0365C *Fabulosae ergo repertae.*** No verb *sunt*; "Fabulous, then, they have been found."

### 0006 (0365D–0368A)

- **0365C *maxima propositio*:** the topical "maximal proposition" (Boethius's *maxima propositio*), not
  "greatest proposition".
- **0366A *Si autem divina natura, summa omnium, quae sunt, causa multiplex, cum sit simplex et una,
  saluberrime creditur*:** *multiplex* stands between *causa* and the concessive *cum sit simplex et una*;
  read as "the highest and manifold cause … though it is simple and one, is most wholesomely believed in".
  The alternative (*multiplex* predicated: "is believed manifold") contradicts the conclusion that follows.
- **0366B *Non et Deus summa essentia sit, et … causa non sit*** (and 0366B *Non et Deus eorum, quae sunt,
  causa sit, et …*): the dialectical "not both" form; rendered "It is not that God both is … and is not …",
  both negatives carried.
- **0366C–0367A (§IV):** one long anacoluthic period, *Sed quia … excogitasti … —ut enim … —ut quid …
  lites renovas … ?* The *Sed quia* clause never gets its main verb; the dashes (printed rules) and the
  question that closes it are carried. *modica convictus auctoritate*: Floss's correction of the codex's
  *nodica* (VL 7); "convicted by a modest authority".
- **0366D Isidore quoted inside Gottschalk:** *« non enim, ait, duae sunt »*: the *ait* stays inside the
  guillemets (Pattern 5).
- **0367A *De locusta egredietur bruchus*:** italic in the plate and introduced by *dictum est*, but **no
  Vulgate verse has this wording** (Joel 1:4 *residuum locustae comedit bruchus*); Floss gives no locator.
  No `[var:]` (nothing to collate). *bruchus* kept as "bruchus" (Douay's own word at Joel 1:4).
- **0367B *Deus est caritas*:** 1 John 4:16 (Clementine *Deus caritas est*, word order only; no `[var:]`).
  ⚑ **Floss's NOTA b prints *Joan. IV, 16*** without the *I*: our `[nt:]` renders his locator as printed,
  "John 4:16"; the verse is 1 John 4:16. For the coordinator: correct in the `[nt:]`, or leave as printed?
- **0367C *quod, si commutabilitate careat, multiplicari non potest*:** VL 8 shows the codex reads *in
  commutabilitate* (i.e. *incommutabilitate*?) and Floss printed *commutabilitate* by correction or
  conjecture (siglum broken). Printed text rendered: "which, if it lacks changeability, cannot be multiplied".
  The codex's *incommutabilitate* would give the opposite ("if it lacks unchangeability"); Floss's reading is
  the one the argument needs.
- **0367C VL 7:** the printed *praedestinatio unitas est* is Floss's conjecture (*Conj.*) for the codex's
  *praedestinati ounitas sunt* and Mauguin's *p. u. sit*. English follows Floss (E9).

### 0007 (0368B–0371A)

- **0368C *Nonne eodem amore diligimus omnia … manente.*** A question in form, closed by a full stop on the
  plate; carried (Pattern 8).
- **0369A *Illis dedit, unde beatitudo esset futura, istis non dedit, sed permisit, unde miseria eorum
  poenas passura*:** the second *unde* clause has no finite verb (*passura* alone); rendered "whence their
  misery was to suffer punishments".
- **0369A *causa fuit et effectus cruciandi*:** "the cause and the effect of being tortured" (*cruciare*
  kept with *tormentum* "torture", apart from *supplicium* "torment").
- **0369B Augustine *in opusculis suis: « Opera divina », inquit, « quae secula creavit et gubernat,
  quadriformi ratione distinguitur »*:** *opera* is read as the feminine singular "work" (so *quae … creavit*
  and *distinguitur* agree); there is no main verb before the colon; rendered "since Augustine in his little
  works: « The divine work », he says, « … is distinguished by a fourfold reason »". Not traced in Augustine
  (no locator on the plate).
- **0369C *Quasi unitas dum sit … expers, ab ea tamen omnis species … non oriantur!*:** an ironic "as if"
  with exclamation; rendered literally with the plate's "!".
- **0369D *dolia* / *in oleo atque pice ardere*:** Gottschalk's own image of the casks (Floss's NOTA a:
  *Confess. prolixior.*); rendered "casks", "oil and pitch".
- **0370A *de proprietate illius haeresis … prius dicendum*:** impersonal gerundive kept (E5): "first it is
  to be spoken of the property of that heresy".
- **0370C *et perficitur.*** The plate prints the full stop (both copies); the TEI lacks it. English carries
  it; patch filed.
- **0370D *Proprium vero hujus haereseos, quo ipsae … carere probantur.*** No main verb; carried as a
  fragment.
- **0371A *aut ab bene vivendum juste, aut ad male vivendum impie retorquere*** — `[cj:]`. Both copies print
  *ab*; the TEI agrees. *ab* is a real word, so `[sic:]` cannot carry it and E12 (non-words) does not apply;
  rendered literally ("either from living well justly") the English says the necessity turns men **away from**
  good living, the opposite of the parallel *aut ad male vivendum* and of the argument (predestination, as
  Gottschalk is said to hold it, *compels* to good or to evil). Pattern 18 test (the English asserts something
  false) met: `[cj: *ab*; read *ad*, "to"]`. The internal control is the clause's own *ad male vivendum*.
  (The class is the declined 11535 @1360C *ab*/*ad* of 18a; this is a NEW site, not a re-opened one.)

### 0008 (0371B–0374A)

- **0371B *Illuxit enim gratia Dei*** (Tit 2:11): `[var: Vulg. *Apparuit*, "hath appeared"]`. Eriugena's
  argument rests on the verb (*gratiam Dei illuxisse*, the sentence before). Plate read n222.
- **0371B *Non enim simul possunt esse, salus mundi est, et gratia Dei non est.*** and 0371C *Simul vero fieri
  possunt, et liberum arbitrium est, et judicium futurum.*: the plate's commas (no colon) carried.
- **0371C *Si liberum arbitrium credere non poteritis*:** future, "If you shall not be able to believe".
- **0371D *Via igitur regia gradiendum*:** impersonal gerundive, "By the royal road, then, one must walk".
- **0372A *nullam in evitabilem compellentemve necessitatem*:** the plate sets *in* at a line end and
  *evitabilem* at the head of the next, **no hyphen on either copy**; the TEI follows with two words. Read as
  one word *inevitabilem*, "no inevitable or compelling necessity" (the line-break class of CLAUDE.md, PL 113
  8956). *in evitabilem* as two words does not construe. No patch (word division only), no marker.
- **0372A *quae vel eam cogat, ut aliquid … faciat, neque eam ipsam esse causam*:** *vel … neque* is uneven
  in the Latin; carried ("which either compels it … nor that it is itself").
- **0372B *necessitudinem praedestinationis*:** *necessitudo*, not *necessitas*; rendered "necessitude" to
  keep the word apart.
- **0372C *In nullo autem generaliter divina praedestinatione urgetur, captivatur*:** the two verbs without
  a conjunction, carried "is it urged, is it made captive".
- **0372D *Deus est enim verus, vera Dei praedestinatio*:** ambiguous predication (God is true, [being] the
  true predestination of God / the true God is the true predestination of God). Rendered literally with the
  plate's comma: "For God is true, the true predestination of God". ⟶ **Blind fix A F2 (2026-12-09):** now "For it is
  true God, the true predestination of God" (subject the predestination, as the feminine *quae … ipsa … factura* require). *facienda praevidit, et factura disposuit*:
  *factura* read as the future participle with *praedestinatio* ("being about to make them, disposed them");
  the noun reading ("disposed the making") is possible.
- **0372D *contemplatione creatricis suae*:** *creatrix* is feminine because predestination is; rendered
  "its creatress".
- **0372D *Si vero eodem munere male uteretur, quod est summum bonum, Creatorem videlicet suum deserere*:**
  printed so on both copies. *quod est summum bonum* stands where the sense expects a description of the
  misuse (*summum malum*?); read literally, it describes the gift (*munus … quod est summum bonum*), and the
  infinitives *deserere … inhaerere* then explain *male uteretur*. Rendered literally ("which is the highest
  good, namely to desert its Creator"); the English reads awkwardly and the crux is the place for the
  question. No marker: no witness offers another reading. ⟶ **Blind fix A F1 (2026-12-09):** *summum bonum,
  Creatorem videlicet suum* is one object of *deserere* (*videlicet* glosses *summum bonum*); now "which is to desert
  the highest good, namely its Creator". No conjecture: the printed words construe so.
- **0373A *Eo enim modo justissimo benignissimoque pulchritudinis totius universitatis consuluit naturae*:**
  the genitive *pulchritudinis totius universitatis* has no clear head; rendered literally "in that most just
  and most kindly manner of the beauty of the whole universe it provided for the nature …".
- **0373C *Nulla enim anima peccatrix est, quae non velit beatitudinem, et velit miseriam.*** The second
  *velit* has no negative, so read with the first clause it says no soul wills misery … in a form that taken
  literally says the opposite ("no soul … which does not will blessedness, and wills misery"). Carried as
  printed (7a); no VL key.
- **0373C NOTA a** (Prudentius) is keyed at *edocet*, before the clause it answers (*nullam naturam posse
  perire*); placed where the key stands.
- **0373D–0374A *quod post peccans non potest, si velit, si gratia non juverit*:** two *si* clauses, the
  second negative; "which, having sinned, he afterwards cannot, if he would, if grace has not helped".
  *mandatum* "mandate" (kept apart from *praeceptum* "commandment").

### 0009 (0374B–0376D)

- **0374A–B Augustine, *De dono perseverantiae* c. 7** (Floss NOTA b): inside it, Eph 1:11 *in quo sortem
  consecuti sumus, praedestinati secundum propositum ejus, qui universa operatur*: `[var: Vulg. *sorte vocati
  sumus*, "we were called by lot"]` (Clementine *In quo etiam et nos sorte vocati sumus praedestinati
  secundum propositum ejus, qui operatur omnia*). *universa operatur* / *operatur omnia* does not change the
  sense and is not marked.
- **0374B *non nisi … neque nisi*:** "not … except … nor … except", every negative carried.
- **0374B *Quomodo ergo debemus intelligere … quod potuit.*** A direct question closed with a full stop on the
  plate; carried. *sed eam in inferius mutavit* is indicative after *non ut … accipiamus*; carried "but he
  changed it into something lower".
- **0374C Rom 7:18 *Velle adjacet mihi, perficere autem non*:** `[var: Vulg. *perficere autem bonum, non
  invenio*, "but to accomplish the good I find not"]`. Eriugena's truncation is the point of the next
  sentence's contrast with John 15:5. Rom 9:16 *Non volentis, neque currentis, sed Dei est miserentis*:
  word order only (Clementine *sed miserentis est Dei*), not marked. John 15:5 agrees.
- **0374D *quamdiu originalis peccati, propriorumque umbra tegitur*:** *propriorum* with no noun ("of its
  own", i.e. sins); rendered "the shadow of original sin and of its own".
- **0375A–B (CAP. V §I):** one period with *ut … confectum* (an accusative-and-participle with *esse*
  understood); rendered "since it has been established …".
- **0375B *Nunquid dementis est dicere …?*** *Nunquid* normally expects "no"; here the sense is plainly "is
  it not madness?". No negative is printed, none is added: "Is it a madman's part to say …?".
- **0375D Augustine *Cur ergo non vindicet justus, quae fieri non cogit praescius.*** A question closed by a
  full stop on both copies; carried.
- **0376A *Quorum autem non est malus auctor, justus est ultor.*** VL 3 records *al.* omits *malus*. English
  follows Floss's text ("of which he is not the evil author").
- **0376A–B *Quae cum ita se habeant … ut voluntate peccantium fiat*** (Augustine's sequel, outside the
  guillemets): *tantum abest … ut* "it is so far from … that"; *cum tu dixeris* is still the singular
  interlocutor (thou).
- **0376B *Omnino igitur non invenio, nec inveniri posse, et prorsus non esse confirmo, quomodo …*:** three
  negatives carried ("I do not find, nor that it can be found, and I affirm that it utterly is not").
- **0376C *Dicimus enim, morimur peccato … Item morimur peccato dicimus, dum liberati a peccato justitiae
  vivimus.*** The same *peccato* is ablative ("by sin", *merito peccati*) and then dative ("to sin", as
  Rom 6:2, 11); the English distinguishes them, which is Eriugena's own point.
- **0376D *modo quodam abusivae locutionis*:** *abusio* is the rhetoricians' catachresis; rendered "abusive
  speech", the technical sense, not "insulting". ⚑ See TERMS.

## Floss's apparatus in this range (per leaf, against FOOT-INVENTORY.tsv)

| leaf | VL (plate) | inventory | NOTAE (plate) | inventory | taken by B |
|---|---|---|---|---|---|
| n217 | 2 | 2 | a–e | a–e | **none**: all keyed in stint A's text (0361A–0362C); left to A |
| n218 | 9 + 6* (6* keyed twice) | 9 + 6* | a–d | a–d | all |
| n219 | 7 | 7 | a–c | a–c | all |
| n220 | **11** | 10 | a–b | a–b | all |
| n221 | 11 | 11 | a | a | all |
| n222 | 6 | 6 | a | a | all |
| n223 | 5 | 5 | a–f | a–f | all |
| n224 | 6 | 6 | a | a | all (the leaf's last lines are chunk 0010's text, no key there) |

- **n220 VL 11:** the inventory took *cod., M. item et ipsa* as a tail of key 10. The plate prints a raised
  ¹¹ before it (Princeton, Michigan; clipped on the archive), and key 11 stands in the text at *temetipsa*
  (0368B). The plate governs: 11.
- **n218 VL 6*:** one foot entry (*Corr., cod. et M. quae*) whose key is printed at BOTH *quas* in 0364B
  (*naturarum, quas ipsa creavit* and *creaturarum, quas Deus creavit*; the second on Princeton only, the
  archive clipping it). Two TSV rows, same key and text.
- **Undefined sigla met:** *Corr.* (n218 6*, n219 7, n222 3, n224 4, 5), *Conj.* (n220 7), *al.* (n224 1, 3).
  *al.* is read as *alia lectio* (another reading): Floss names no third witness. *Corr.* = his correction
  against both *cod.* and *M.*; *Conj.* = his conjecture. They stay Latin inside `vl` (RULING 6).
- **Flagged, not guessed:** n220 VL 8 siglum (*Co…*, broken on all three copies: *Conj.* or *Corr.*); n220
  VL 11 *[S?]ic*; n221 VL 4 *quatt[u/n?]or*; n222 VL 4 the raised *u* over the *i* of the codex's *possint*
  (carried as U+0367 combining u); n223 VL 2 *Co[d?].*; n223 VL 5 *te[l/t?]igitur*; n223 NOTA c
  *August[i?]n*.
- **OCR diff (tesseract, each foot at 0.8x):** every disagreement with the transcription was an OCR artefact
  (*conezione*, *Sie*, *entimematis* read *entimematis*, *Coa.*/*Cou.* for *Cod.*, *Roin.* for *Rom.*); none
  changed a reading.

## TERMS

| Latin | English as used in 0005–0009 | note |
|---|---|---|
| *praedestinatio*, *praedestinare*, *praedestinatus* | predestination, to predestine, predestined | |
| *praescientia*, *praescire*, *praescius* | foreknowledge, to foreknow, foreknowing | *praescius* (0375D, 0375C) "foreknowing" |
| *praenotio* | pre-notion | 0363A, once; kept apart from *praescientia* |
| *notio* | notion | |
| *praevidere* | to foresee | |
| *gemina* / *geminus*, *geminare*, *geminatio* | twin, to twin, twinning | |
| *bipertita*, *bipertitio*, *bipertiri* | bipartite, bipartition, to divide in two | |
| *dupla* / *duplus*, *duplicare*, *duplicatio*, *duplicitas*, *duplex* | double, to double, doubling, doubleness, double | ⚑ *duplex* (0369B *duplicem complicationem*) and *duplus* both "double" |
| *quadruplus*, *quadripertitus*, *quadruplicari* | fourfold, quadripartite, be quadrupled | |
| *gratia* | grace | *gratuita gratia* "gratuitous grace" |
| *donum* · *munus* | gift · gift | ⚑ both "gift" (0372A *gratiae munus*, *munera gratiae*; 0372D *eo munere*); harmoniser may want "boon" for *munus* |
| *liberum arbitrium* | free choice | *liberum voluntatis arbitrium* "the free choice of the will"; *libertas arbitrii* "freedom of choice"; *libera voluntas* "free will" (0373C, kept apart) |
| *voluntas*, *velle*, *voluntarius* | will, to will, voluntary | *voluntates ejus* (Ps 110:2) "his wills" |
| *nolle* | to will not | *noluit … miser fieri* "he willed not to become wretched" |
| *natura* | nature | |
| *peccatum*, *peccare*, *peccator/peccatrix* | sin, to sin, sinful | *malefacta* "misdeeds" |
| *poena*, *poenaliter* | punishment, penally | |
| *supplicium* | torment | 0376A, once |
| *tormentum*, *cruciare* | torture, to be tortured | ⚑ kept apart from *supplicium*; the harmoniser should rule all three together |
| *justitia*, *justus*, *juste* | justice, just, justly | |
| *ratio* | reason | *rationes misericordiae atque justitiae* "the reasons of mercy and justice" |
| *ratiocinatio* | reasoning | |
| *auctoritas* | authority | |
| *causa*; *causa efficiens*; *effectiva causa*; *causativa* | cause; efficient cause; effective cause; causative | three adjectives, three words |
| *substantia*, *substantialiter*, *substantialis* | substance, substantially, substantial | |
| *essentia*, *essentialiter* | essence, essentially | |
| *aeternitas*, *aeternus*, *coaeternus*, *coaeternitas* | eternity, eternal, coeternal, coeternity | |
| *incommutabilis* · *immutabilis* | unchangeable · immutable | kept apart; *commutabilitas* "changeability" |
| *nihil* | nothing | *nihil enim sunt … quis autem potest invenire nihil?* (0365C) "nothing" both times |
| *malum*, *mala* | evil, evil things | |
| *necessitas*, *necessitudo*, *necesse est* | necessity, necessitude, must necessarily / it is necessary | |
| *caritas* · *dilectio* · *amor* | charity · love · love | ⚑ *dilectio* and *amor* both "love" (0366D *caritas vel dilectio gemina*; 0368B–C) |
| *diligere*, *amare* | to love | |
| *praeceptum* · *mandatum* | commandment · mandate | |
| *condere*, *conditor*, *condita* | to found, founder, founded | E3's ruling applied (OPEN row for E7): ⚑ "deserts its founder" (0363A) reads oddly; *Creator* stays "Creator" |
| *unitas*; *numerositas*; *pluralitas* | unity; numerousness; plurality | |
| *haeresis*, *haereticus*, *secta* | heresy, heretic, sect | *Gotescalcana* "Gottschalkian"; *Pelagiana* "Pelagian" |
| *maxima propositio*; *enthymema*; *syllogismus* | maximal proposition; enthymeme; syllogism | the dialectical terms |
| *abusiva locutio* | abusive speech | ⚑ technical (catachresis); "improper" would lose the term |
| *conficitur*, *colligitur*, *contexitur*, *concluditur* | it is concluded, it is gathered, it is woven together, is concluded | ⚑ *conficitur* and *concluditur* both "concluded" |
| *electus*, *reprobus* | the elect, the reprobate | |
| *beatitudo*, *beatus* · *miseria*, *miser* | blessedness, blessed · misery, wretched | |
| *animus* · *anima* | mind · soul | |

## Harmonisation R1 (Opus harmoniser, 2026-12-09; rulings in `translate/eriugena-e7-praedestinatione/GLOSSARY.md` § R1, every site in `HARMONISE-R1.md`)
Targeted replacements only; negations per chunk unchanged (0005 41, 0006 42, 0007 32, 0008 51, 0009 80, by script).
- **0367B, Floss's NOTA b *Joan. IV, 16*:** ruled. The `[nt:]` stays "John 4:16" as printed (E21, as printed); **the verse quoted (*Deus est caritas*) is 1 John 4:16**, and this crux is where that is said.
- **0371A `[cj: *ab*; read *ad*, "to"]`: kept.** Pattern 18: *ab* is a real word, and the faithful "from living well" asserts the opposite of the sentence's claim. The control is internal: the clause's own *aut ad male vivendum*, and *ab* cannot govern the accusative *vivendum*. It is not E12 (no non-word) and not a `[sic:]`. Rule 18a closes only the 2026-08-18 census, and this is a new site.
- TERMS ⚑ ruled:
  - *supplicium* "torment" (0376A, kept). *tormentum* "torture" (0363C, kept). *cruciare* "torture" (0369A, kept).
  - *munus* → "boon" (0372A ×2, 0372D ×2, 0373D). *donum* stays "gift".
  - *dilectio* → "dilection" (0367A, 0368B). *amor* "love". *diligere* → "cherish" (0368B–D ×12, 0371D). *amare* "love".
  - *conditor* "founder" (0363A, 0373A: kept, by the census rule: *Creator* occurs).
  - *conficitur*/*confectum* → "is/has been made out" (0363C, 0365C, 0368D, 0375A, 0376C). *concluditur* (0366B) and *conclusum* (0371C) keep "concluded".
  - *duplex* → "twofold" (0369B "a twofold folding"). *dupla* keeps "double".
  - *libertas arbitrii* "freedom of choice" and *libera voluntas* "free will": already conformed.
- Also changed:
  - *incommutabilis* "unchangeable" → "incommutable" (0363C, 0367C ×2, 0368B, 0369D, 0373A) and *commutabilitate* → "commutability" (0367C): A and C have "incommutable", with *immutabilis* "immutable".
  - *beatitudo* "blessedness" → "beatitude" (0365C, 0366A, 0366B, 0369A, 0370B, 0373A, 0373C ×2, 0374C): A and C. *beatus* stays "blessed".
  - *creatrix* "creatress" → "creatrix" (0372D): C ×2.
  - *malefacta* "misdeeds" → "evil deeds" (0375B ×2): C's *malefactum* / *recte factum* pair.
  - *animi* (0365A, 0369C): changed to "spirit" and then reverted to "mind" (coordinator: E3 row 55, a logged E22 exception).

## Harmonisation R2

Round-2 harmoniser, 2026-12-09. Rulings in `translate/eriugena-e7-praedestinatione/GLOSSARY.md` § R2; full method and counts in `HARMONISE-R2.md`. Targeted replacements only; Latin untouched; negations unchanged except where noted.

| chunk | site | ruling | was | now |
|---|---|---|---|---|
| 0007 | 0369A | eligere | Christ excepted, chose some, | Christ excepted, elected some, |
| 0005 | 0365A | honeste | more truly and more honourably than | more truly and more comelily than |
| 0008 | 0373A | turpis | most shameful will | most foul will |

## Blind fixes (E7 blind fixer, 2026-12-09; record `translate/eriugena-e7-praedestinatione/BLIND-FIXES.md`)
Reader A. Negation counts unchanged in every chunk.
- **0372D (0008) A F2** *Deus est enim verus, vera Dei praedestinatio, quae …*: "For God is true, the true predestination of God" → "For it is true God, the true predestination of God, which …". The relatives and *ipsa*, *factura*, *creatricis suae* are feminine and have the predestination as subject (0372C *eam esse unam solamque substantialem*); "it" carries s1's subject, the plate's comma and order kept. (Reader's "For the true predestination of God is true God, which" would set "which" after "God".)
- **0372D (0008) A F1** *male uteretur, quod est summum bonum, Creatorem videlicet suum deserere*: "which is the highest good, namely to desert its Creator" → "which is to desert the highest good, namely its Creator". *summum bonum* is the object, *Creatorem videlicet suum* its gloss; s4 names the highest good as the contemplation of the creatrix, not the boon. Stint B's construal (the boon = the highest good) recorded above; decided on the Latin.
- **0370B (0007), 0369D (0007), 0376C (0009) A F5** *constituere*: "is set in the place of a middle" → "is constituted in the place of a middle"; "it tries to establish" → "it tries to constitute"; "is established neither in the foreknowledge" → "is constituted neither …".
- **0375D (0009) A F7** *adstruat*: "which may establish that God is foreknowing" → "which may maintain …". 0364A "which thou maintainest" unchanged.
- **0365A *nec una, nec altera stare nequit*** (reader A, rejected candidate): no change.
