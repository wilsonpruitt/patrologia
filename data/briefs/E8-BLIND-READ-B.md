# E8 blind read, reader B — 9184 chunks 0014–0029 (PL 122.1069–1128D: *Ecclesiastical Hierarchy* whole, *Divine Names* 1–3)

**Method.** `PL122-BLIND-READ-BRIEF-2026-09-16.md`, class-C convention, in the shape of `E6-BLIND-READ-R1.md`. Rules applied: `translation-style.md` E14–E28 and Patterns 7, 8, 17; `translate/eriugena-versio-dionysii/CARD.md`; `GLOSSARY.md` including §§ R1–R7-c.

Each chunk was read as English first. It was then read clause by clause against `src/latin/9184/NNNN.md`. Every `[gr:]` was checked against `src/greek/dionysius-de-ecclesiastica-hierarchia/` and `src/greek/dionysius-de-divinis-nominibus/`, by script for verbatim and by eye for the E19 tests and E27.

Blind conditions:
- No stint report, HARMONISE, LETTER-SWEEP or cruces file was opened before the findings below were formed.
- The cruces files (`src/english/9184/cruces-S3/S4/S5.md`) were keyword-searched afterwards for the "in cruces?" lines. A "no" means the keyword search found nothing. It is not a certified absence.
- No published translation was consulted.

**Negations and question marks.** Latin / English counts per chunk, from a script (`scratchpad/e8-blindB/neg.py`):

| chunk | PL cols | neg LA | neg EN | ? LA | ? EN |
|---|---|---|---|---|---|
| 0014 | 1069–1074B | 15 | 15 | 0 | 0 |
| 0015 | 1074C–1076C | 13 | 14 | 3 | 3 |
| 0016 | 1076D–1079C | 22 | 19 | 1 | 1 |
| 0017 | 1079D–1081C | 6 | 6 | 1 | 1 |
| 0018 | 1081D–1089B | 46 | 42 | 2 | 2 |
| 0019 | 1089C | 0 | 0 | 0 | 0 |
| 0020 | 1089D–1096B | 26 | 26 | 2 | 2 |
| 0021 | 1096C–1101B | 20 | 19 | 1 | 1 |
| 0022 | 1101C–1104C | 23 | 22 | 0 | 0 |
| 0023 | 1104D–1107C | 22 | 20 | 0 | 0 |
| 0024 | 1107C–1112B | 30 | 27 | 4 | 4 |
| 0025 | 1111–1114D | 17 | 15 | 0 | 0 |
| 0026 | 1115A–1119B | 27 | 25 | 3 | 3 |
| 0027 | 1119C–1124C | 51 | 49 | 2 | 2 |
| 0028 | 1124D–1126A | 13 | 12 | 0 | 0 |
| 0029 | 1126B–1128D | 25 | 26 | 2 | 2 |

- Question marks agree in every chunk, and paragraph by paragraph where the paragraphs align.
- Every count difference was traced sentence by sentence. Each is explained by one of these:
  - *non-X* rendered as an English un-/in-/non- word (*non simulata* "unfeigned", *non minorata* "undiminished", *non vocatae* "uncalled");
  - *nescio* / *ignoramus* rendered "I know not" / "we do not know";
  - *aut* after *neque* rendered "nor".
- The polarity defects that remain are in the POLARITY section.
- No sentence or list item is missing in any chunk.

**`[gr:]`.**
- 162 `[gr:]` in 0014–0029. The Greek inside ‹…› or quoted is verbatim in `src/greek` in every case. The script's only misses came from Migne's `[n:]` notes sitting inside a quoted phrase, and all of those were confirmed by eye.
- No gloss copies our Dionysius English (E27).
- The faults found are of other kinds: a `[gr:]` missing where test 1 or test 2 fires, or an R1 apparatus form not used (F2, F14, F57, F65).

**Format observation.** In 0015, 0016, 0018, 0020, 0023, 0024, 0026 and 0027, the English merges a whole paragraph into one stamp (e.g. ⟦s1+…+s92⟧). This loses sentence alignment with the Latin and made the clause-by-clause read slower. Raised here for whoever owns `mark-sentences`; it is not a finding against the text.

**Classes.**
- **err**: the English says something the Latin does not.
- **neg**: polarity or scope of a negation.
- **gr**: a `[gr:]` that is missing or malformed.
- **gloss**: against a GLOSSARY ruling or E22.
- **note**: a marker or apparatus form.
- **weak**: defensible but improvable.

Confidence is *certain* or *probable*.

**Totals:** 73 findings: err 16, neg 3, gr 4, gloss 10, note 11, weak 29.

---

## 0014 (1069–1074B)

**F1** · 1073C · weak · probable
- Latin: *immaterialiori doctrina et minore quomodo jam caelesti Ierarchia*
- English: "by a more immaterial teaching and, somehow already, a lesser heavenly hierarchy"
- Problem: *minore* goes with *doctrina*, and *caelesti Ierarchia* is an ablative of comparison. The Greek γείτονι … τῆς οὐρανίας ἱεραρχίας chooses this reading (E16).
- Proposed: "by a more immaterial teaching, and one somehow already less than the heavenly hierarchy"
- In cruces? Yes, S3 lists 1073C as "asserts other". The English construal is not discussed there.

**F2** · 1074A · gr · probable
- Latin: *Revelandae tamen sunt symbolorum rationes divinis sacris perfectoribus*
- English: "are to be revealed"
- Problem: the gerundive asserts an obligation where the Greek Ἀνακεκαλυμμένοι … εἰσὶν says "have been revealed". That is test 1, and there is no `[gr:]`. The English is right to the Latin.
- Proposed: add a `[gr:]`.
- In cruces? No.

**F3** · 1074A · neg (scope) · probable
- Latin: *omnem quidem superpositam … laudem non trades alteri*
- English: "thou wilt not hand over to another all the …"
- Problem: the English reads as partial ("not all"). The Greek ἁπάσης … οὐ μεταδώσεις chooses the total sense.
- Proposed: "thou wilt hand over to another none of the superposed hierarchic holy praise"
- In cruces? No.

**F4** · 1073A · weak
- Latin: *Hac omnium summitate … vere existente*
- English: "By this summit …"
- Problem: this is an ablative absolute.
- Proposed: "This summit of all … truly existing, …"
- In cruces? No.

## 0015 (1074C–1076C)

**F5** · 1075A, 1088A, 1088C · weak · probable
- Latin: *Siquidem* (1075A, Greek γάρ); *Siquidem* (1088A and 1088C, Greek εἴπερ)
- English: "If indeed" at 1075A; "Since indeed" at 1088A and 1088C
- Problem: in both places the English renders against the Greek's choice. 1080B gives "For indeed".
- Proposed: "For indeed" at 1075A; "If indeed" at 1088A and 1088C.
- In cruces? Yes, 1088A/C are in S3 as *Siquidem* "(a fact)". The stint reads the Latin as factual.

**F6** · 1075A · gloss · certain
- Latin: *Oziam, Chore, Abiud*
- English: "Uzziah, Korah, Abihu"
- Problem: these are received forms laid over the plate. The standing rule keeps the Latin forms (Elias, Isaias), and E8 0046 already prints "Ozias".
- Proposed: "Ozias … Core … Abiud"
- In cruces? No.

**F7** · 1075D · gloss · certain
- Latin: *si sic conversatus est*
- English: "whether he has thus conversed"
- Problem: R2 rules *conversari* = "live".
- Proposed: "whether he has thus lived"
- In cruces? No.

**F8** · 1074B–C · weak
- Latin: *primordialis motus est Deo divinaque dilectione*
- English: "is to God and by divine dilection"
- Problem: *-que* joins the same case.
- Proposed: "is by God and by divine dilection"

**F9** · 1074D · weak
- Latin: *Aut numquid et nos humanum dicimus subsistere oportet primum*
- English: "do we too say [it is] human [that one] must …"
- Proposed: "do we too say that the human must first subsist …"

**F10** · 1074D, 1080B–C, 1119A · note (mood) · certain
- Latin: future indicatives *inspiciemus*; *respiciemus et videbimus*; *inspiciemus*
- English: "let us look upon", "let us look back and see", "let us look upon"
- Problem: future indicatives are rendered as hortatives. The Latin has hortatives elsewhere (*transeamus*, *intendamus*) and keeps the two moods apart.
- Proposed: "we shall look upon …", "we shall look back and see".
- In cruces? No.

**F11** · 1075B · note
- Latin: *eum quidem illius salute sacre interrogante*
- Problem: *eum* is dropped or made the subject. The Latin does not construe, and there is no `[gr:]` saying so.

**F12** · 1074B · note
- Latin: *quomodo ipsa est … interpretatio*
- English: "this … [is]"
- Problem: the printed *est* is bracketed as if supplied, and *ipsa* is rendered "this".
- Proposed: "how it itself is …", with no brackets.

## 0016 (1076D–1079C)

**F13** · 1076D and 1077A · err · certain
- Latin: *Haec quidem … sacrae hostiae divina generatio nihil … habens* and *Haec ergo etsi nihil aliud divinius haberet … traditio, non immunda esset*
- English: "These things indeed … the divine generation …" and "These things therefore … would not be unclean"
- Problem: the participle *habens* and the verb *esset* are singular. *Haec* is therefore feminine singular, agreeing with *generatio* and with *traditio*.
- Proposed: "This, the divine generation of the sacred sacrifice, having nothing …" and "This symbolic tradition of the things to be perfected, therefore, even if it had nothing else more divine, would not be unclean …"
- In cruces? No. The S4 hit on *Haec quidem* is another site, 1094C.

**F14** · 1076D · gr (R1 form) · probable
- Problem: the first `[gr:]` should use the R1 apparatus form: "Migne's Greek prints …; his apparatus records τελετῆς θεογενεσία (M., Scot.), which the Latin renders."
- In cruces? No.

**F15** · 1077A · err · certain
- Latin: *in perfectorum principia*
- English: "the things to be perfected"
- Problem: *perfectorum* is a perfect participle.
- Proposed: "into the principles of the perfected things"
- In cruces? No.

**F16** · 1078B · err (E17) · certain
- Latin: *amatorem quidem verum et consequentem ducens divini*
- English: "… follower of the divine leader"
- Problem: *ducens* is a nominative participle ("leading"), not a noun. The English takes the Greek ἡγεμόνος.
- Proposed: render as it stands ("leading [him], a true lover and follower of the divine") with a `[gr:]` (test 2).
- In cruces? No.

**F17** · 1078C · err · certain
- Latin: *uniformi facto veritatis amore recipiens*
- English: "[he] having been made uniform, with love of truth"
- Problem: *uniformi facto* agrees with *amore*.
- Proposed: "receiving, the love of truth having been made uniform, …"
- In cruces? No.

**F18** · 1078D · err · probable
- Latin: *operatus est ut bonus, decorus victoribus praemia*
- English: "the comely prizes"
- Problem: *decorus* is nominative masculine and describes him, not the prizes.
- Proposed: "he wrought, as good [and] comely, prizes for the victors"
- In cruces? No.

**F19** · 1079A · weak
- Latin: *ad mortis et corruptionis concertans potentem*
- English: "the power of death"
- Proposed: "the mighty [one] of death and corruption"

**F20** · 1079C · gloss · certain
- Latin: *coadunat consummata divino spiritui*
- English: "makes the consummated things one with"
- Problem: "make one" is the *adunare* English.
- Proposed: "co-unifies the consummated things to the divine spirit"
- In cruces? Partly. S4 rules *coadunatus* elsewhere.

**F21** · 1079C · weak (voice)
- Latin: *cognoscere intellectualiter concedo dignis*
- English: "I grant to be known …"
- Proposed: "I grant to those worthy … to know intellectually"

**F22** · 1079A · note
- Latin: *sacra cum quanta pulchritudine habet symbola*
- Problem: *habet* is singular, so "the sacred things have" does not agree. A `[gr:]` is wanted, or a singular subject.

## 0017 (1079D–1081C)

**F23** · 1081B–C · err · certain
- Latin: *Divinissima autem unius et ejusdem et panis et calicis communio et pacifica traditio*
- English: "the most divine and peaceful tradition of the communion of …"
- Problem: the Latin has two nominative subjects. The English follows the Greek κοινωνικὴ … διάδοσις.
- Proposed: "And the most divine communion of one and the same bread and cup, and the peaceful tradition, promulgates …"
- In cruces? No.

**F24** · 1080A · weak (E14)
- Latin: *ad unum perficientem … collectionem, et … donatione … perficiente*
- English: "[is] perfecting … perfecting"
- Problem: the participles agree with *collectionem* and *donatione*. The English repairs toward the Greek.

**F25** · 1080B · weak (E15)
- Latin: *Finis autem totius … traditio*
- English: "And since …"
- Problem: the connective is not printed in the Latin.
- Proposed: "And the end of the whole … [being] the tradition …"

**F26** · 1080D · gloss
- Latin: *ministratoria dispositione discreti*
- English: "chosen"
- Problem: 1081A already uses "chosen" for *selecti*.
- Proposed: "distinguished", or "set apart".

## 0018 (1081D–1089B)

**F27** · 1087A · err (inversion by idiom, the E6 F22 class) · certain
- Latin: *pro quidem aeterno mortale mutuavit*
- English: "exchanged the mortal for the eternal"
- Problem: the English idiom reverses who gives what (Greek ἀντηλλάξατο).
- Proposed: "took the mortal in exchange for the eternal"
- In cruces? No.

**F28** · 1088A · neg (scope) · probable, and disputed
- Latin: *et non corrumpentibus passionibus juxta mortificatum incompacti et deformes, et non convenientes efficimur*
- English: "and, not by corrupting passions …, we are made uncompacted and deformed …"
- Problem: the English asserts that we are made deformed. The Greek μὴ … γενώμεθα negates the becoming. Read against the *Siquidem* (= εἴπερ, F5), the *non* can govern *efficimur*.
- Proposed: "If indeed we too are compacted to him … and are not, by corrupting passions according to the mortified, made uncompacted and deformed and not fitting …"
- In cruces? Yes. S3 reads the *non* as governing only *corrumpentibus passionibus*, "so the Latin makes us *incompacti*". The stint's reading is defensible. The finding asks for a second judgment on the scope.

**F29** · 1089B · err · probable
- Latin: *Sacra enim divinorum doctrina magnificas eorum, qui discunt, gratias cognoscent*
- English: "the sacred doctrine … will know"
- Problem: *cognoscent* is plural. *doctrina* construes as an ablative.
- Proposed: "For by the sacred doctrine of divine things they will know the magnificent graces of those who learn …"
- In cruces? Yes. S3 says "does not construe". The English nonetheless gives the singular subject a plural verb's sense.

**F30** · 1081D, 1106C · weak
- Latin: *Jesu luciduco*
- English: "Jesus leading the light"
- Proposed: "Jesus [being our] light-leader"

**F31** · 1088D–1089A, 1121A · gloss · certain
- Latin: *factum Dei formosissimum*; *regulam formosissimam veritatis*
- English: "most beauteous"; "most beautiful rule"
- Problem: R4 rules *formosissimus* = "most shapely", which 0020 at 1090A follows.
- Proposed: "most shapely" in both places.
- In cruces? The equivalence is in S4. The English drift is not noted.

**F32** · 1089A · weak (E16)
- Latin: *juxta propriam naturam dignis existentibus … divinissimis donationibus*
- English: "by those existing worthy"
- Problem: the Greek ἀξίων οὐσῶν makes the gifts the worthy ones.
- Proposed: "and indeed, the most divine gifts being worthy according to their own nature, thanks are given [for them]"
- In cruces? Yes, S3 lists 1089A.

**F33** · 1084C · neg (scope) · probable
- Latin: *non omnino ad sacratissimum admittens*
- English: "not … at all"
- Problem: the English is total exclusion. The Greek μὴ παντελῶς chooses "not wholly" (partial exclusion).
- Proposed: "not wholly admitting …"
- In cruces? No.

**F34** · 1086C · weak
- Latin: *deinde narrandum, quanta virtus*
- English: "how great [is the] power"
- Problem: the Greek ὅση δύναμις chooses "as far as".
- Proposed: "as far as [there is] power"

**F35** · 1082B · weak (word missing)
- Latin: *omnium summo sacerdotalissimo*
- English: "from the most sacerdotal of all"
- Problem: *summo* is unrendered, and "from" follows the Greek.

**F36** · 1082A · weak
- Latin: *involuta et simplex habeat et complicitum principium*
- Problem: *involuta* is nominative and goes with *teleta*. The English follows the Greek accusatives.

**F37** · 1084B · weak (E14)
- Latin: *non indito*
- English: "unyielding"
- Problem: "unyielding" is the sense of the Greek ἀνενδότῳ. The Latin is a calque.
- Proposed: "not put in", with a `[gr:]`.

**F38** · 1083C · note
- Latin: *introductio alimento*
- Problem: the dative is rendered as a genitive.

## 0019 (1089C): clean.

## 0020 (1089D–1096B)

**F39** · 1094D, 1121B, 1113C · weak (E14) · probable
- Latin: *utcumque demonstrata sit*; *utcumque … conspiciens … est ratio*; *et utcumque ipsa de seipsa … manifestat*
- English: "so that … may be shown in some way"; "so that every reason may be well conspicuous"; "as"
- Problem: *utcumque* means "however, in whatever way". The purpose clauses come from the Greek ὅπως ἄν.
- Proposed: "however it may be shown …", etc.

**F40** · 1094C · weak (E15)
- Latin: *Totius … theophaniae … descriptae*
- English: "Since …"
- Problem: the connective is not printed in the Latin.

**F41** · 1089D · note
- Latin: *propter essentiae differentiam*
- Problem: the Greek has παρὰ ("except for"), which is test 1. There is no `[gr:]`.

**F42** · 1093B · note
- Latin: *a Spiritu*
- English: "spirit"
- Problem: the Latin capitalises and the English does not. The reverse happens at 1113A, where the Latin has *spiritu movente* and the English "the Spirit moving". One rule is wanted.

**F43** · 1095C, 1105C · note (form)
- Floss: *Exoq. ˄V*; the Psalms note
- Problem: the `[nt:]` carries the stint's commentary instead of the R3 form "(numeral illegible)", and the Latin `[fn:]` carries English commentary.

## 0021 (1096C–1101B)

**F44** · 1096C–D · err · certain
- Latin: *Horum igitur est primorum, deividum secundis … ostendere*
- English: "to show the deivid [ones] second"
- Problem: *primorum, deividum* is genitive plural ("of these first, deivid [ones]") and *secundis* is dative (Greek τῶν πρώτων … θεοπτικῶν τοῖς δευτέροις).
- Proposed: "It is of these first deivid [ones], then, to show to the second, copiously …, the divine spectacles …"
- In cruces? No.

**F45** · 1101A · err · probable
- Latin: *tanquam in ipso purgatis animis supermundane oblatis*
- English: "offered by purged minds"
- Problem: this is an ablative absolute. The minds are offered, not the offerers.
- Proposed: "as the purged minds [are] supermundanely offered in it"
- In cruces? No.

**F46** · 1099A, 1099C, 1100C, 1109B, 1109C · err (lexical) · certain
- Latin: *consummationis principi Deo*; *a perfectionis principe Deo*; *perfectionis principe bonitate*; *a perfectionum principe movendus*; *perfectionis principe spiritu*
- English: "principle"
- Problem: *princeps* has been rendered as if it were *principium*. 1099D ("prince of perfection") and 1110A ("prince of consummation") are right.
- Proposed: "prince" at all five sites.
- In cruces? No.

**F47** · 1099B · weak
- Latin: *tanquam sub Deo agentes, perfectos*
- English: "under God, the perfected"
- Problem: the English reads as apposition to God.
- Proposed: "it teaches the perfected to perform all the priestly operations as acting under God"

**F48** · 1099C · note
- Latin: *et sic viventes*
- Problem: the English supplies "[marks]" straight after it has supplied "[teaches]".
- Proposed: "[teaches]" both times.

**F49** · 1099D · weak (class 3)
- Latin: *Tu sacerdos in aeternum secundum ordinem Melchisedech*
- English: "Thou art … after the order"
- Problem: this is the received English wording, not the Latin.
- Proposed: "Thou [art] a priest for ever according to the order of Melchisedech"

**F50** · 1098B · weak (word missing)
- Latin: *aliae sanctificativae dispositiones*
- Problem: *aliae* is unrendered.

## 0022 (1101C–1104C)

**F51** · 1102D · weak (E14)
- Latin: *perficiente intentius confitente … signatus*
- English: "he who is being perfected … attentively … signing him"
- Problem: toward the Greek, the active participle is made passive, the comparative is lost, and the passive *signatus* is made active.

**F52** · 1101D, 1103B, 1104D · gloss · certain
- Latin: *transordinare / transordinatio*
- English: "re-order", "re-ordering"
- Problem: other chunks use "transordered" (0015) and "transordination" (0023), and "re-ordered" is already the English for *reordinandos* (1097D).
- Proposed: "transorder", "transordination".

**F53** · 1102B · gloss
- Latin: *unificante eos*
- English: "making them one"
- Problem: "make one" is the *adunare* English.
- Proposed: "unifying them"

## 0023 (1104D–1107C)

**F54** · 1105B · err · certain
- Latin: *non recte privantes ad finem venientia divinissimorum cursuum*
- English: "[the souls] that have come"
- Problem: *venientia* is neuter plural, i.e. the bodies (Greek τὰ … ἐλθόντα).
- Proposed: "[the things] that have come to the end of the most divine courses"
- In cruces? No.

**F55** · 1105B · weak (E15)
- Latin: *non intelligentes … inchoaverunt*
- English: "[that] they have already begun"
- Problem: the bracketed "[that]" imports the Greek ὅτι.

## 0024 (1107C–1112B)

**F56** · 1109B · gr (test 1, polarity) · certain
- Latin: *a perfectionum principe movendus, et quia rectam orationem consequitur*
- English: "being one who should be moved by the principle of perfections, and because he obtains a right prayer"
- Problem: the English is faithful to the Latin (E18). But the Greek is μὴ πρὸς τοῦ τελετάρχου κεκινημένος, ἀλλ᾿ ὅτι καὶ τῆς ἐναγοῦς εὐχῆς ἀποτεύξεται ("not moved by the perfection-prince … he will fail of the prayer"). That is two polarity reversals inside the Latin, and neither has a `[gr:]`. The next sentence's *Non ergo* has one.
- Proposed: add a `[gr:]` naming both reversals. Correct "principle" to "prince" (F46).
- In cruces? The *Non ergo* at 1109B is in S4. These two are not.

**F57** · 1109C · err · probable
- Latin: *hoc proprio deiformiter habitu ostendens bonorum amico Deo*
- English: "showing this, deiformly, by his own habit of goods to God the friend"
- Problem: *bonorum* goes with *amico* (Greek τῷ φιλαγάθῳ Θεῷ).
- Proposed: "showing this, deiformly, by his own habit, to God the friend of goods"
- In cruces? No.

0024 was otherwise read clause by clause and found sound. This includes the *componderatum* question, 1 Cor 2:9, *Sepsit … Deus adversum se*, the Samuel `[gr:]`, *Non ergo* `[gr:]`, and *omni perficiendi errore* `[gr:]`. At 1111A, *diligens defendere* "lovingly" is left as it stands per R5.

## 0025 (DN front matter, 1111–1114D)

**F58** · 1111–1113 (chapter title, twice), 1115A, 1125B · gloss · probable
- Latin: *rationis interpretatio*; *In autem rationis speculationem*
- English: "the account"
- Problem: everywhere else in these chunks *ratio* = "reason" ("the same reason of truth" 1113C; "every reason" 1121B; "true reason" 1123B). E22 wants one word, unless "account" is a ruled exception.
- Proposed: "reason" ("What is the interpretation of the reason …")
- In cruces? S5 lists *rationis interpretatio* as asserts other (for σκοπός). The English word is not discussed.

**F59** · 1113B · note (E17) · probable
- Latin: *et inspiciuntur thearchicae bonitatis in salutari justitia … distinguente*
- English: "are looked into, the thearchic goodness, in saving justice, divinely distinguishing"
- Problem: the genitive *bonitatis* and the ablative *distinguente* do not construe together (Greek genitive absolute). The English makes a nominative absolute without saying so.
- Proposed: render as it stands with a `[gr:]` (test 2).
- In cruces? No.

**F60** · 1113A · note
- Latin: *spiritu movente*
- English: "the Spirit moving"
- Problem: the Latin does not capitalise. See F42.

## 0026 (1115A–1119B)

**F61** · 1115A · gloss · certain
- Latin: *ex qua ut unifica virtute unimur*
- English: "we are made one"
- Problem: "made one" is the *adunare* English. *unire* is "unite" (0027 has "United" for *unita*).
- Proposed: "we are united"
- In cruces? S3 has *unimur* only for 1088C.

**F62** · 1116D · gloss · certain
- Latin: *… essentia, statu, collocatione …*
- English: "state"
- Problem: the GLOSSARY rules *status* = "standing", and 0025's chapter list (p14) renders *statu* as "standing".
- Proposed: "standing"
- In cruces? No.

**F63** · 1118B · err · certain
- Latin: *quando divinis responsis in sacris templis aut aliis formis magistros, aut prophetas illuminantibus*
- English: "when by divine responses in sacred temples or in other forms they illuminate teachers or prophets"
- Problem: *illuminantibus* agrees with *responsis*, as an ablative absolute (Greek θείων φασμάτων … καταλαμψάντων, genitive absolute). The English makes the Theologians illuminate the prophets.
- Proposed: "when, divine responses illuminating teachers or prophets in sacred temples or in other forms, they name …"
- In cruces? No.

**F64** · 1119A · gr (test 2) · probable
- Latin: *Et quod quidem semper per omnem nobis. ⟦s28⟧ Theologiam ierarchica lex induxit, … inspiciemus*
- English: "And what indeed the hierarchic law has brought in for us always through all. Theology, let us look upon …"
- Problem: the English moves *ierarchica lex induxit* back across the printed stop and leaves "Theology," dangling as if vocative. *Theologiam* belongs with *per omnem* (Greek διὰ πάσης ἡμῖν τῆς θεολογίας ὁ ἱεραρχικὸς ὑφηγήσατο θεσμός). *inspiciemus* is future (F10).
- Proposed: render as it stands ("And what indeed [is] always [so] for us through all. Theology the hierarchic law brought in: we shall look upon …") with a `[gr:]` giving the Greek.
- In cruces? No.

**F65** · 1116C · weak
- Latin: *laudant ipsum potissime*
- English: "most strictly"
- Problem: *potissime* means "chiefly, most especially".

## 0027 (1119C–1124C)

**F66** · 1119C · err · probable
- Latin: *Divinam totam subsistentiam, quia est per seipsam bonitas, segregans et exprimens ab eloquiis laudatur*
- English: "The whole divine subsistence … is praised by the oracles as setting apart and expressing"
- Problem: *subsistentiam* is accusative, the object of *segregans et exprimens*. The subject of *laudatur* is the goodness (Greek τὴν ὅλην … ὕπαρξιν … ἀφορίζουσα καὶ ἐκφαίνουσα … ὕμνηται). The English turns the object into the subject.
- Proposed: "Setting apart and expressing the whole divine subsistence, [it], because it is goodness through itself, is praised by the oracles"
- In cruces? No. The S3 *segregans* hit is 1085B.

**F67** · 1121A · weak (E14)
- Latin: *viventium parens*
- English: "life-parent"
- Problem: "life-parent" is the Greek ζωογόνον.
- Proposed: "parent of the living"

**F68** · 1122C · weak (E14)
- Latin: *sicut rota in medio circuli*
- English: "as the hub"
- Proposed: "as the wheel in the middle of a circle"

**F69** · 1122D · weak · probable
- Latin: *Ac per hoc non signum causa*
- English: "And through this the seal is not cause"
- Problem: the English reads as a conclusion that the seal is no cause, against the argument. The Greek Τούτου δὲ οὐχ ἡ σφραγὶς αἰτία chooses "for this".
- Proposed: "And for this the seal [is] not the cause"

**F70** · 1122A–B · weak
- Latin: *supercollocari … in corporalibus … unitatibus, sed et his*
- English: "above bodily unities … above those"
- Problem: the Latin has *in*. The English follows the Greek genitive.

## 0028 (1124D–1126A)

**F71** · 1125D · weak
- Latin: *ex se deificatione secundum virtutem uniuscujusque deiformi deorum multorum factorum*
- English: "many gods being made deiform"
- Problem: *deiformi* agrees with *deificatione*.
- Proposed: "out of the deiform deification from itself, according to the power of each one, of the many gods made"

## 0029 (1126B–1128D)

**F72** · 1127A · err · probable
- Latin: *ante omne et magis ex theologica oratione inchoari oportet*
- English: "before everything, and especially in theological discourse, one must begin from prayer"
- Problem: one word, *oratione*, has been rendered twice ("discourse" and "prayer"). That is E22, and it imports the Greek's θεολογίας … εὐχῆς split.
- Proposed: "before everything, and more, one must begin from theological prayer"
- In cruces? No.

**F73** · 1126C · weak (E15)
- Latin: *ut et a quodam … transcendat*
- English: "so as either to be [absent] from somewhere"
- Problem: the bracket supplies a verb of sense.
- Proposed: "so as both [to be] from somewhere, or to pass over …"

---

## POLARITY

**Defects of negation:**
- F3, 1074A *omnem … non trades*: the scope is "none", not "not all".
- F28, 1088A *non … efficimur*: the scope is disputed with S3.
- F33, 1084C *non omnino*: "not wholly", not "not at all".

**Latin-vs-Greek polarity left without a `[gr:]`:** F56, 1109B *movendus* and *rectam orationem consequitur*.

**Inversion by idiom:** F27, 1087A *mutuavit*.

**Checked and sound:**
- 1114A *Non … communicabile*, with its `[gr:]`
- 1109B *Non ergo*, with its `[gr:]`
- 1119C–1120A *si non de tota*, *si non secundum totam*, *si non totam*: the negation stands before the phrase, as in the English
- 1122C *a nullo … nulla parte*, and *in nullo secundum nullam partem*: the double negatives are kept
- 1126B *non omnia vero ei adsunt*
- 1128A *si non et a meipso eloquerer*, with its `[gr:]`
- 1128B *nequaquam … conati essemus*

## `[gr:]` spot-check

- All 162 are verbatim. The E19 tests are met in every case read, and no gloss copies our Dionysius English.
- Missing `[gr:]`: F2, F41, F56, F59, F64; also F16, which needs a `[gr:]` once rendered as it stands, and F11.
- Form: F14 (R1 apparatus form).

## Chunks read and found clean

- 0019.
- 0028 apart from F71.
- 0029 apart from F72 and F73.

## Considered and rejected

- 1072B *ex quibus* "by which": minor.
- 1071A *sacratissima*, rendered quasi-vocative: the `[gr:]` covers it.
- 1080A *Non … fere* "hardly": acceptable.
- 1081D *intus adesse, sacratissimorum*: Migne's apparatus (τῶν πανιέρων, καὶ τὸ νοητόν, M., Sc.) supports the English.
- 1091C *a solis … sacratissimis … anagogis*: the Greek supports the split.
- 1105A *perventura* "[they] who will arrive": low stakes.
- 1106C *aeque militantem chorum*: minor.
- 1116A *ipsa omni essentia summitas, et omni scientia est remota*: the Latin is ambiguous, and the Greek ἡ πάσης οὐσίας ἐπέκεινα may choose the English reading (E16).
- 1116B *sine vocabulo*: the Greek ἀκλήτου … δεικνυμένης chooses the English attachment.
- *quomodo* rendered "that" (1119D, 1120C, 1121A): Eriugena's regular use for ὡς/ὅτι, and accepted.
- 1120C *contradicere* "will contradict": the future comes from the Greek infinitive. Minor, not fired.
- *investigabilem* "untraceable" (1114A): the Vulgate sense, correct.
- Floss `[vl:]` without "+" are not carried into the English. This is consistent with the chunk convention (only the "+" notes at 1111C and in the chapter-list head are carried).
- 1111A *timens … diligens defendere* "fearing and lovingly": R5 leaves it.
