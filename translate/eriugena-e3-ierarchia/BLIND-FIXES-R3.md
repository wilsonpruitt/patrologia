# BLIND FIXES: E3, Eriugena, *Expositiones super Ierarchiam caelestem* (9180), R3 range 0023–0034, fixer 3, 2026-12-08

Report: `data/briefs/E3-BLIND-READ-R3.md` (81 findings, cols 0219C–0266B). Applied to `src/english/9180/0023.md`–`0034.md` only (text only; frontmatter, anchors, ⟦stamps⟧ and the Latin inside markers untouched). Each finding was checked against `src/latin/9180/` before a decision. Binding: `translation-style.md` Patterns 7/7a, 17, 18, E1–E13; `GLOSSARY.md`; `FIX-RULINGS.md` 1–7. Decisions: APPLY / APPLY-MOD / REJECT. Backup of the twelve chunks before the edits: `/private/tmp/claude-501/s/958591025633/scratchpad/e3fix3/`. `cruces.md` and `GLOSSARY.md` were not edited; their lines are in the last two sections. No sentence boundary was changed, so `align-sentences --write` is not needed for this range.

## Findings

### 0023
- **F1** 0220A *in notitiam hominum traducta* → **APPLY**: "into the knowledge of men" (GLOSSARY *notitia* idiom exception).
- **F2** 0220B *imaginationum … figurationum* → **APPLY**: "imaginations and figurations".
- **F3** 0220B *archangeli per angelos … propheticae formationis revelatae sunt* → **APPLY-MOD**: "the Archangels, through the Angels, to holy men the prophetic formations were revealed". The nominative is carried and no preposition is supplied (7a). *formationis* is rendered by the sense *formationes*, because the plural verb settles it (E12, one letter). The order names in the sentence are capitalised (ruling 5), so the printed *angeli … principantur archangelis* now visibly says that Angels rule Archangels, the reverse of the hierarchy. That is rendered as printed and logged in the cruces.
- **F4** 0221C *una providentia simul omnium excelsa* → **APPLY**: "the one exalted providence of all at once", as in the lemma. *omnium* is genitive with *providentia*.
- **F5** 0221C lemma *in vere Dei famulatum* → **APPLY**: "truly into the service of God". *vere* is the adverb.
- **F6** 0222B *animorum* → **APPLY**: "minds" (ruling 5).
- **F7** 0222C *Ordo* → **APPLY-MOD**: "extend those following, whatever powers, with essential will, into him and into the proper principle". *sequentes* is a second accusative, as the lemma and gloss take it. *quascunque* is "whatever", and the lemma's *quasque* keeps "each and every".
- **F8** 0220C *velaeque* → **REJECT** (withdrawn by R3). The cruces already settle it (both copies set one word; Floss reads *vel aeque*).

### 0024
- **F9** 0223A lemma *occultior et manifestior Divinitatis illuminatione purgatur* → **APPLY**: "more hidden and more manifest, it is purged and illuminated and perfected by the illumination of the Divinity". The comparatives are nominative and agree with *dispositio*. *illuminatione* would need *occultiore*. Eriugena's own gloss and the next lemma treat them as predicates of the hierarchy.
- **F10** 0223B *ceteris sequentibus se ierarchiis occultior* → **APPLY**: "more hidden and more manifest than the other hierarchies which follow it". This is an ablative of comparison (cf. *Occultior est ceteris*). "before" was invented.
- **F11** 0224C *sursum dicitur* → **APPLY** (ruling 4): "is said upward [cj: *dicitur*; read *ducitur*, "is led upward"]". The internal control is in the same work: at 0242A Floss himself conjectures *sursum ducuntur* for AB's *dicuntur* (VL 17).
- **F12** 0224A *absolutior* + abl. → **APPLY**: "more loosed from".
- **F13** 0226A *Sed non temere dicendum* → **APPLY**: "But it must be said, not rashly, that …". *non* stands against *temere* (litotes), and s17 asserts the point. Scope fix on the construction.
- **F14** *animus* ×12 in 0024 → **APPLY**: "mind(s)".
- **F15** 0225C *archangelorum … principatus … angelos* → **APPLY**: "Archangels … Principalities … Angels".
- **F16** 0223C lemma *magis simplicata et unificata* → **APPLY-MOD**: "made more simple and unified". This applies GLOSSARY *simplicare* "make simple" in a form that is English and matches the gloss's "made more simple".
- **F17** 0225B lemma *ordinata ductione* → **APPLY**: "ordered leading" (the gloss has *ordinata reductione*). The supplied "[beings]" is now bracketed (E15).
- **F18** *illuminare* "illumined" → **APPLY** across the range (GLOSSARY row "illuminate"). 18 sites in 0024, 0027 and 0028; see the sweep counts.

### 0025
- **F19** 0228D lemma *caelestes quidem virtutes omnes divini intellectus nominantur* → **APPLY**: "all the divine intellects are indeed named heavenly powers". The chapter title, s13 and s15 (*cur nomine virtutum omnes divini intellectus vocitantur*) make *divini intellectus* the subject. The unitalicised *omnes divini intellectus vocantur* is rendered "all the divine intellects are called", unbracketed, since every word is printed.
- **F20** 0228C lemma s7 and s8 → **APPLY-MOD**: s7 "in the holy and comely illumination of the newest"; s8 "in the holy and comely of the newest essences they participate, or, as it is translated more expressly, in the illumination befitting the holy ones the orders … participate". Eriugena's own s9 gloss settles both construals. s8's bare *sancta et decora* (no noun) is kept bare.
- **F21** 0231A *Copiose habent primo ordines …* → **APPLY-MOD**: "The orders have first, copiously, both their own and those of the lesser, but the divine illuminations appearing first in themselves; not copiously, however, …, are the same illuminations distributed." *divinas … illuminationes* is still the object of *habent*, *eaedem illuminationes* is the subject of the verb, and *primo* is the adverb. R3's "[also]" is not taken. *primo*/*primi* goes to the cruces.
- **F22** 0228B *sanctarum virtutum* → **APPLY**: "the holy Virtues" (the order; this follows the stint's own standing decision).
- **F23** *animus* ×9 (title, 0228B, 0229B–0230A, 0230B, 0230D) → **APPLY**: "mind(s)". This includes the NEEDS-A-HUMAN site 0230D, where the negation is kept.
- **F24** 0229B *proprietatatem* → **APPLY-MOD**: crux only, English "property" unchanged. Stint F read col. 229 clean at word level, so the plate prints the doubled syllable. It is not a one-letter case (E12), and a `[d:]` (Pattern 11) is a claim about Migne's type, which is the coordinator's call. Flagged below.
- **F25** head NOTA ch. XI → **APPLY-MOD**: "Why according to men hierarchies are call(…) angels". "(…)" is used as Floss prints it, with no nested brackets (E10, ruling 7). *ierarchiae* is taken as printed, nominative plural. The B\* "hierarchs" reading goes to the cruces.

### 0026
- **F26** 0232B *non fortassis quis errans definiet* / *non definiet quis errans idipsum* → **APPLY**: "one will not, perhaps, define erring of all the divine minds" and "one will not define this very thing erring of all the divine minds". The negation is back on the verb, and *idipsum* is the object. Scope fix on the construction.
- **F27** title *ierarchiae angeli vocantur* → **APPLY-MOD**: literal "hierarchies", with a crux naming B\*'s *hominum ierarche* ("hierarchs") as the sense. No silent third reading.
- **F28** NOTA *duodecim* → **APPLY**: "*twelve*" (ruling 7).
- **F29** *animus* ×2 (0232D, 0234A) → **APPLY**.
- **F30** 0232A *perspicacius et potius* → **APPLY-MOD**: "more perspicaciously and more potently". *potius* is taken as the comparative of manner (root *potis*) beside *perspicacius*. "more potently" avoids "powerfully", because GLOSSARY reserves "power" for *virtus*.

### 0027
- **F31** 0234D lemma *dictorum oblationem peccatorum* → **APPLY**: "the said sins".
- **F32** 0234B *in numeris* / *essentialibus numeris* → **APPLY**: "in numbers" and "essential numbers" (Pattern 7). This overrides the stint's deliberate "rank": *numerus* is "number" at 0234A in the same passage.
- **F33** 0234A lemma *secundum virtutem* → **APPLY**: "according to [our] power" (E15).

### 0028
- **F34** 0236D lemma *omnium lucidiorem* → **APPLY**: "the more lucid [matter] of all", which keeps the comparative as the gloss does.
- **F35** 0237B *neque hoc ex tarditate* → **REJECT** (withdrawn by R3). The cruces argue that it construes, and the English keeps the negation.
- **F36** 0237D/0238A *absconso primitivae operationis* → **APPLY-MOD**: lemma "no trace from the hidden of the primitive operation" and s28 "from the hidden of the primitive operation". *absconso* is a substantive ablative, after Eriugena's paraphrase *ex occultato*. The supplied "its" is dropped.
- **F37** 0241B *in se ipsas referunt. Sed primo in Deum* → **APPLY** (crux only). The English stays literal and no negation is supplied.
- **F38** 0236B lemma *in submunitas … bene ornate* → **APPLY-MOD**: "it distributes itself well, adornedly, into the *submunitas*". It is not a one-letter case and there is no Floss note. *submunitas* may be a real participle (*submunire*; cf. 0244A *summe munitis*), so neither E12 nor a silent "subordinate" holds. The word is carried in italics, with a crux naming *submissas* (ὑφειμένας). *bene ornate* has no *et*.
- **F39** 0239D lemma *causales* → **APPLY** (crux only). The English keeps "cause" (E12, one letter; s56 quotes *causalis*).
- **F40** 0240C lemma *Superposita ei post se unaquaeque* → **APPLY**: "That each one, superposed to the one after it, conveys the divine lights through itself into that one" (gloss *subsequenti se essentiae*).
- **F41** *animus* ×2 (0240C, 0241A) → **APPLY**.
- **F42** 0236A *subaudis* → **APPLY**: "thou understandest:" (GLOSSARY; stint F's TERMS row departs and is superseded).

### 0029
- **F43** 0248B *inconversabiles* → **APPLY** (ruling 4): "unapproachable [cj: *inconversabiles*; read *inconversibiles*, "inconvertible"]".
- **F44** 0243C, 0245A *a superioribus subauditur* → **APPLY**: "from the preceding it is to be understood:" (×2).
- **F45** head and body name forms → **APPLY**: the 0029 head now reads "Isaiah … by a Seraphim", as in 0027 and 0028, and the body's "Isaias" is "Isaiah" at 0243C, 0248C and 0253A. The NOTAs keep the codex spelling *Ysaias*.
- **F46** 0243A *nou* → **REJECT**: the crux is already in place (coordinator declined the patch) and the English is correct.
- **F47** 0242D–0243A *reposuisse, hoc est retulisse* → **APPLY-MOD**: "he laid it back, that is, referred it". The same distinction is extended to the other *reponere* sites in the chunk (0247C *reposuit* "laid back", 0247D–0248A *reponentibus* "laying back", *reponit* "lays back"), so *reponere* is "lay back" and *referre* "refer" throughout, as 0028 has it.
- **F48** 0247B *ex luceducente eum angelo* → **APPLY**: "from the angel light-leading him".
- **F49** 0243C `[var:]` Is 6:4–7 → **APPLY-MOD** (the coordinator's instruction). The marker now states the page: "the page prints *impleta* "filled" for *repleta* and adds "of incense", and reads "he said" for "I said" and "I have touched" for "this hath touched"". The Vulgate quotation in it is unchanged. 6:1 *implebant*/*replebant* (0243B, outside the marker's range) and the Vulgate's further clause go to the cruces only, since neither changes the sense.

### 0030
- **F50** 0251B Ps 135:5 *in intellectu* → **APPLY**: "in intellect", so that the gloss "thou madest them intellects" visibly turns on the word (E6 literal where the gloss exploits it). *fecisti* is already logged in the cruces.
- **F51** *commensuritionem*, *lacit* → **REJECT**: both are already in the cruces (E12).
- **F52** 0250C → **APPLY**: "blessed Jerome", "saint Dionysius" (E4).

### 0031
- **F53** 0254B *se posse … circumdare eas* → **APPLY-MOD**: "… would say not incongruously that he can beautifully and truly surround the sacredly made forms in the Scriptures with first and last and middle powers". *se* is the subject and the forms are the object, as the *Ordo* (0254C) says outright. The existing frame of the sentence is kept. The lemma 0254A, which prints no *se*, keeps the forms as subject.
- **F54** 0254C lemma → **APPLY-MOD**: "and to be provident toward the things that come, by a sociable procession, [and] that they are in the participation of power, he will not falsely co-unify …". The two items are now separate, as in the gloss (0255A), with one supplied "[and]".
- **F55** *coadunabit* ×7 → **APPLY-MOD**: "co-unify to". *coadunatio* is "co-unification" in GLOSSARY, so the verb takes the co- form, and "make one" stays for *adunare*. GLOSSARY proposal below.
- **F56** 0251D *theoria* → **APPLY**: "*theoria*".
- **F57** 0252A *vel requiescere volentes* → **APPLY-MOD**: "wishing even to rest". *vel* is intensive ("even"), its literal sense here (B\* *veluti*). R3's "or [rather]" would supply a word.
- **F58** 0255C `[nt:]` ×2 → **APPLY**: "I have added it from the version and the Greek text." (ruling 7; GLOSSARY *ex vers.*).
- **F59** 0254C *a Deo conversio* → **APPLY** (crux only). The English stays literal.
- **F60** 0254C *superpositi*, 0255A *particuliariter* → **APPLY-MOD**. *superpositi* is a real form, so the English is now literal "superposed" (was "superposedly", a silent reading of *superposite*), with a crux. *particuliariter* is a one-letter non-word, so it is E12, "particularly", with a crux.
- **F61** 0255D ⟦s6+7⟧ → **REJECT**. The merged group is the aligner's: the same form stands in 0003, 0004, 0016 and 0017, and verify passes. Stamps are not hand-edited (ruling 6).

### 0032
- **F62** 0256B *siquidem sine aliqua materia est* → **APPLY**: "if indeed it is without any matter". The construction decides it. The clause conditions *Incognitus*, just as the gloss's *dum non habet materiem* and the lemma's ablative absolute *non accumbente materia* do. Causal "since" asserted what the same sentence denies. This supersedes the 0256B crux line.
- **F63** 0260A lemma *Factivas* → **APPLY** (ruling 4): "the factive [cj: *Factivas*; read *Tactivas*, "the tactile"]". The control is the gloss *in sensu tangendi*.
- **F64** 0259B lemma *conspectivas … respectum* → **APPLY**: "the most clear regard itself toward the divine lights signifies the conspective powers". The gloss decides the two accusatives. "conspective" follows the coinage rule.
- **F65** *concupiscentia* ×2 → **APPLY**: "concupiscence".
- **F66** 0259A *data … dona* → **APPLY**: "among the things given of nature, not among the gifts of grace". GLOSSARY supplies the pair, so this supersedes the stint's line.
- **F67** 0258C *luculentum* → **APPLY**: "brilliant".
- **F68** 0259B lemma *Est … invenire* → **APPLY**: "And it is also, as I judge, to find the heavenly powers through each [part] of our bodily manifold partition". This follows GLOSSARY *Est* + infinitive. *corporalis* is an adjective.
- **F69** 0259B → **APPLY**: "the intention of our eyes"; *puram et planam impassibiliter* "pure and level, impassibly".
- **F70** 0257A lemma *Non receptus* → **APPLY-MOD**: "Not received by the insult of diminution". The passive is kept, and Eriugena's active alternative (*non recipiens*) follows at s17.
- **F71** 0257C *solverentur* → **APPLY**: "dissolved", as at 0238B.

### 0033
- **F72** *absolutas* + abl., *absolutum*, *absoluti* → **APPLY**: "loosed from every weight", "absolute", "free and absolute".
- **F73** *luculentum*, *luculentiam* → **APPLY**: "brilliant", "brilliance".
- **F74** 0262C *theoriam* → **APPLY**: "*theoria*".
- **F75** *adunantur*, *adunationem* → **APPLY**: "are made one with one another", "unification".
- **F76** 0262D *partium significativarum intellectus* → **APPLY**: "of the other parts significative of understanding".
- **F77** 0263D `[nt:]` → **APPLY**: "from the version and the Greek text".

### 0034
- **F78** 0265B *adunare* → **APPLY**: "to make the visible beautifully one with the invisible".
- **F79** 0265A lemma → **APPLY-MOD**: "those symbols too which have been borne are of the divine judgments upon us". *agere* is taken in its sense "drive, bear along", so that Eriugena's *hoc est gesta sunt* "that is, have been carried" reads as a gloss. *sunt* is printed, so "are" is unbracketed.
- **F80** Mt 3:10 *arboris* → **REJECT**: already collated in the cruces and not fired.
- **F81** 0266B → **APPLY**: "saint Augustine" (E4).

## Tally

81 findings. **APPLY 55 · APPLY-MOD 20 · REJECT 6.**
APPLY-MOD: F3, F7, F16, F20, F21, F24, F25, F27, F30, F36, F38, F47, F49, F53, F54, F55, F57, F60, F70, F79. REJECT: F8, F35, F46, F51, F61, F80.

**POLARITY:** 3 sites fixed, each on the Latin construction alone:
- 0226A *non temere* (F13): litotes scope.
- 0232B *non … definiet*, lemma and gloss (F26): the negation is back on the verb.
- 0256B *siquidem* = *si quidem* (F62): a conditional, not an assertion.

No negation was added or removed beyond what the Latin prints. These stay as printed, with the negation kept or not supplied:
- 0230D *non habent* (NEEDS-A-HUMAN; English "do not have");
- 0237B *neque hoc*;
- 0241B *in se ipsas referunt. Sed …* (no *non* supplied; crux);
- 0243A *nou* (E12 "not", crux).

F53 changes subject and object only; *non incongrue* is unchanged.

## Sweep counts (rulings 1, 2, 4, 5, 7)

- **Ruling 1** (*videlicet* / *scilicet* "namely" → "that is,"): **20 changed**, in four chunks:
  - 0029 ×9 (0243A, 0244C, 0245A, 0247B, 0248C, 0249C, and 0249C–0250A ×3);
  - 0030 ×1;
  - 0031 ×3;
  - 0032 ×3;
  - 0033 ×4.

  **1 kept**: 0249C *dicere, Deo videlicet dante*. There *videlicet* sits inside the ablative absolute between noun and participle, and "that is," would read as glossing "God" by "giving it", so "namely" is needed to construe. 0031 0255B "namely" renders *quidem*, not *videlicet*, so it is outside the ruling and left.
- **Ruling 2** (thou/thee): **0 changes**. The range has no "you/your" at all, and every singular address checked was already "thou/thee/thy".
- **Ruling 4**: **3 `[cj:]`** markers: 0224C *dicitur*, 0248B *inconversabiles*, 0260A *Factivas*. Their companion R1 sites are not in this range.
- **Ruling 5** (GLOSSARY wins):
  - *animus* "mind(s)" **26** (0023 1, 0024 12, 0025 9, 0026 2, 0028 2). 0029–0034 were already "mind"; the remaining "soul" is *anima* (0032, 0033 ×2).
  - *potestas* "authority" **2** (0023).
  - *nominatio* "nomination" **1** (0029).
  - *absolutus* **4** (0024 1, 0033 3).
  - *adunare / coadunare / adunatio* **10** (0031 7, 0033 2, 0034 1).
  - *theoria* **2**.
  - *luculentus / luculentia* **3**.
  - *data/dona* **1**.
  - *reformare / reformatio* "re-form(ation)" **5** (0028).
  - *dissimilis* "dissimilar" **3** (0031 1, 0033 2).
  - *condere* already "found" everywhere, **0**.
  - *illuminare* "illuminate" **18** (0024 5, 0027 1, 0028 12).
  - Order names capitalised **8** (0023 4, 0024 3, 0025 1).
  - *notitia* idiom 1; *imaginatio/figuratio* 2; *simplicare* 1; *concupiscentia* 2; *intentio* 1; *subaudis* 1; *a superioribus subauditur* 2; E4 *sanctus/beatus* 3; *Isaias* → "Isaiah" 4 (and the 0029 head's "a Seraphim" 1); *numerus* 2; *conspectivus* 1.
- **Ruling 7** (Floss `[nt:]` exact; no nested brackets): **7**.
  - *ex vers.* "from the version", not "on the authority of John Scotus's version", ×4 (0031 ×2, 0032, 0033).
  - *duodecim* "twelve" (0026).
  - "call(…)" for "call[…]" (0025).
  - "hierarchies" for "those of the hierarchy" in the same NOTA (0025).
  - Left as is: the 0025 NOTA's "*according … are called*" renders Floss's *secundum vocantur* with an ellipsis the twin lacks. It is probably a lost dash, so it was not changed; for the coordinator.

## CRUCES additions

(New or replacement lines for `src/english/9180/cruces.md`. "Supersedes" names the line to replace.)

**Stint F TERMS / standing decisions:** delete the *subaudis* "so that thou understandest" row; *subaudis* is "thou understandest:" (GLOSSARY). Replace the 0234B line ("in rank", "ranks") with the 0234B line below. Replace the 0228C *sancta et decora* line with the 0228C line below.

- **0220B *et consequenter archangeli per angelos sanctis hominibus propheticae formationis revelatae sunt*.**
  - It does not construe. Nominative *archangeli* has no verb of its own, and genitive singular *formationis* stands beside the plural *revelatae sunt*.
  - The English carries the nominative: "the Archangels, through the Angels, to holy men the prophetic formations were revealed". No preposition is supplied.
  - *formationis* is rendered by the sense *formationes* (E12, one letter; the plural verb settles it).
  - The preceding *Prius ergo angeli … principantur archangelis* is rendered as printed: Angels rule Archangels, against the order of the hierarchy. It is not repaired.
- **0221C lemma *in vere Dei famulatum*.** *vere* is the adverb: "truly into the service of God".
- **0222C *Ordo dictionum*.** *sequentes* is a second accusative beside *quascunque virtutes*, as in the lemma and gloss: "extend those following, whatever powers, …".
- **0223A lemma *occultior et manifestior Divinitatis illuminatione purgatur*.**
  - The comparatives are nominative with *dispositio*: "more hidden and more manifest, it is purged … by the illumination of the Divinity". This follows Eriugena's gloss and the next lemma.
  - At 0223B, *ceteris sequentibus se ierarchiis* is an ablative of comparison: "than the other hierarchies".
- **0224C *in se ipsum reducitur, hoc est, sursum dicitur*.** The page prints *dicitur*, a real word, so it takes a `[cj:]` to *ducitur* (Pattern 18; FIX-RULINGS 4). The internal control is 0242A, where Floss conjectures *sursum ducuntur* for AB *dicuntur* (VL 17).
- **0225B lemma *ordinata ductione*.** "ordered leading" (gloss *ordinata reductione*).
- **0226A *Sed non temere dicendum*.** *non* goes with *temere* (litotes): "it must be said, not rashly, that …". s17 asserts the point. Scope only.
- **0228B *sanctarum virtutum*.** "the holy Virtues" (the order, parallel to *angelicus ordo*).
- **0228C lemma *sancta et decora illuminatione*; gloss *sanctos decente illuminatione*.** Construed as Eriugena's own gloss (s9) takes them: "in the holy and comely illumination of the newest", and "in the illumination befitting the holy ones". s8's bare *sancta et decora* is kept bare. *(Supersedes 0228C.)*
- **0228D lemma *caelestes quidem virtutes omnes divini intellectus nominantur*.**
  - *omnes divini intellectus* is the subject and *caelestes virtutes* the predicate. The chapter title, s13 and s15 (*cur nomine virtutum omnes divini intellectus vocitantur*) settle it.
  - The unitalicised *omnes divini intellectus vocantur* is rendered "all the divine intellects are called". *(Extends 0228D.)*
- **0229B *proprietatatem*.**
  - Col. 229 was read clean at word level (n151), so the plate prints the doubled *ta*. The English is "property".
  - It is a two-letter dittography, so E12 does not cover it. **Coordinator: `[d:]` (Pattern 11) or crux only.** It is left crux only here.
- **0230D (NEEDS A HUMAN).** The English now reads "the superordinated divine minds do not have …" (GLOSSARY *animus*). The negation is kept as printed.
- **0231A *Copiose habent primo ordines …***
  - It is rendered literally. *primo* is the adverb, *divinas … illuminationes* is still the object of *habent*, and *eaedem illuminationes* is the subject of *distribuuntur*.
  - *primi* ("the first orders") would give the old English. It is recorded, not adopted.
- **Ch. XI head NOTA (0228A) and ch. XII title (0231A), *Quare secundum homines ierarchiae angeli voc(…)tur / vocantur*.**
  - Both are rendered as printed, with *ierarchiae* as nominative plural: "hierarchies".
  - The sense wants *ierarchae* "hierarchs", which B\*'s margin prints (*hominum ierarche vocantur angeli*). One letter, recorded, not adopted.
  - The NOTA's damaged verb is now "call(…)", as Floss prints, because no brackets may nest (E10). *(Supersedes the 0025 head NOTA line's "call[…]".)*
- **0231A ch. XII NOTA *(B\* atramento corr. duodecim)*.** "corrected to *twelve*", as Floss prints *duodecim*, not *duodecimum*.
- **0232A *perspicacius et potius*.** "more potently". *potius* is the comparative of manner beside *perspicacius*, and "rather" does not construe as one.
- **0232B *non fortassis quis errans definiet* / *non definiet quis errans idipsum*.** The negation is on the verb, as printed: "one will not, perhaps, define erring …". *idipsum* "this very thing" is the object. Scope only.
- **0234B *in numeris*, *essentialibus numeris*.** "in numbers", "essential numbers" (Pattern 7; cf. 0234A *ex numero* "of the number"). *(Supersedes 0234B.)*
- **0234D lemma *dictorum oblationem peccatorum*.** "the said sins": *dictorum* agrees with *peccatorum*.
- **0236B lemma *in submunitas se bene ornate distribuit*.**
  - No Floss note. The Greek ὑφειμένας suggests *submissas*. That is more than one letter, so E12 does not apply.
  - *submunitas* may be a real participle (*submunire*; cf. 0244A *summe munitis*). It is carried in italics: "into the *submunitas*". *submissas* is recorded, not adopted.
  - *bene ornate* has no *et*: "well, adornedly". The gloss has *bene et ornate*.
- **0236D lemma *omnium lucidiorem*.** The comparative is kept: "the more lucid [matter] of all" (gloss *lucidiorem ceteris mundi partibus materiam*).
- **0237D lemma and 0238A *absconso primitivae operationis*.** A substantive ablative: "from the hidden of the primitive operation". This follows Eriugena's paraphrase *ex occultato* and his praise of the word.
- **0239D lemma *causales*.**
  - The plate prints a plural (B *casualis*, B\* *causalis*), and Eriugena quotes *causalis* at 0240A.
  - The English is "cause", by E12 (one letter).
- **0240C lemma *Superposita ei post se unaquaeque*.** "each one, superposed to the one after it" (gloss *subsequenti se essentiae*).
- **0241B *in se ipsas referunt. Sed primo in Deum*.**
  - Printed so. The English is literal: "into themselves. But first into God".
  - It pulls against the lemma, 0241A (*in Deum … referunt*), and 0242C (*non in seipsum, sed in ipsas ierarchias*). *Sed* reads as if a *non* had stood before *in se ipsas*.
  - No negation is supplied (Pattern 7a).
- **0237C–0238A *reformationibus*, *reformat*, *reformatur*.** "re-formation(s)", "re-forms", "re-formed" (GLOSSARY *reformare*).
- **Ch. XIII heads 0027–0029.** "Isaiah … by a Seraphim" in all three. The body's *Isaias* is "Isaiah" (0243C, 0248C, 0253A). The NOTAs keep *Ysaias*.
- **0242D–0243A *reposuisse, hoc est retulisse*.** "laid it back, that is, referred it". *reponere* is "lay back" at 0247C, 0247D and 0248A as well, so the gloss shows which word glosses which.
- **0243B–C, Is 6.**
  - The `[var:]` on 6:4–7 now says the page prints *impleta* (Vulg. *repleta*).
  - Not fired, because the sense is the same: 6:1 *implebant* (Vulg. *replebant*) at 0243B, and the Vulgate's further *et peccatum tuum mundabitur*.
- **0246B *nominationis*.** "nomination".
- **0247B lemma *ex luceducente eum angelo*.** "from the angel light-leading him".
- **0248B lemma *inconversabiles*.**
  - A real Late Latin word ("unapproachable"), so it takes a `[cj:]` to *inconversibiles* "inconvertible" (cf. 0230C *inconversibilem*; FIX-RULINGS 4).
  - If the coordinator holds that it is Eriugena's own form, the marker becomes a crux.
- **0249C *dicere, Deo videlicet dante*.** "namely" is kept, the one exception to FIX-RULINGS 1. *videlicet* stands inside the ablative absolute.
- **0251B Ps 135:5 *in intellectu*.** "in intellect", so that the gloss *fecisti eos intellectus* "thou madest them intellects" visibly turns on the word.
- **0252A *vel requiescere volentes*.** "wishing even to rest": intensive *vel* (B\* *veluti*).
- **0254A–B *se posse … circumdare eas*.**
  - In the gloss *se* is the subject and the forms the object: "that he can … surround the sacredly made forms … with first and last and middle powers". The *Ordo* at 0254C says so outright (*qui se dicit posse circumdare easdem formas*).
  - The lemma (0254A), which has no *se*, keeps the forms as subject.
- **0254C lemma *providas eas in participatione virtutis esse*.** These are two items, as the gloss has them (0255A *providas esse erga venientia*; *Eas esse in participatione … coadunabit*). Rendered with one "[and]".
- **0254C *Siquidem a Deo conversio illarum est pulchra et vera formatio*.**
  - Literal: "conversion from God".
  - The paragraph is about conversion toward God (*Ad Deum … convertuntur*). *ad Deum* may be meant. Recorded, not adopted.
- **0254C lemma *aliis quidem superpositi et universaliter*.**
  - *superpositi* is a real form, though the adverb *superposite* is expected beside *universaliter*.
  - The English is now literal: "superposed" (was "superposedly").
- **0255A *particuliariter*.** A one-letter non-word, so E12 applies: "particularly".
- **0254C–0255A *coadunabit* ×7.** "co-unify to". See the GLOSSARY proposal.
- **0256B *siquidem sine aliqua materia est*.**
  - Read *si quidem*: "if indeed it is without any matter". The clause conditions *Incognitus*, as the gloss's *dum non habet materiem* and the lemma's *non accumbente materia* do.
  - Causal "since" asserted what the sentence denies. *(Supersedes 0256B.)*
- **0257A lemma *Non receptus contumelia minorationis*.** The passive is kept: "Not received by the insult of diminution". Eriugena's active *non recipiens* follows.
- **0257C *solverentur*.** "dissolved", as at 0238B.
- **0259A *inter data naturae, non inter dona gratiae*.** "among the things given of nature, not among the gifts of grace" (GLOSSARY *datum · donum*). *(Supersedes 0259A.)*
- **0259B lemma *Est … invenire*; *conspectivas … respectum*.**
  - "And it is also, as I judge, to find …" (GLOSSARY *Est* + inf.).
  - The regard signifies the "conspective" powers, as the gloss decides.
- **0260A lemma *Factivas*.** A real word, so it takes a `[cj:]` to *Tactivas* "the tactile". The gloss *in sensu tangendi* and the order of the senses settle it.
- **0262D *ceterarumque partium significativarum intellectus*.** "of the other parts significative of understanding". *intellectus* is governed by *significativarum*.
- **0265A lemma *quae acta sunt, hoc est gesta sunt*.**
  - *acta* is "borne" (*agere* "drive, bear along"), so that Eriugena's *gesta* "carried" reads as a gloss.
  - *sunt* is printed, so "are" is unbracketed. *(Extends 0265A.)*

## GLOSSARY proposals

- **coadunare** → "co-unify (to)" (dative), with *coadunatio* "co-unification" (existing row). *adunare* keeps "make one". 0031 ×7.
- **conspectivus** → "conspective" (coinage rule; 0259B).
- **numerus** (of the orders: *in numeris*, *essentialibus numeris*) → "number(s)", never "rank".
- **reponere · referre** → "lay back · refer", kept apart wherever Eriugena glosses one by the other (0242D, 0242C).
- ***illuminare*** row: add "never 'illumine'". Stint F's range had drifted (18 sites fixed).
- ***videlicet / scilicet*** row: add the exception "namely" where *videlicet* stands inside an ablative absolute (0249C *Deo videlicet dante*).
- **Question for the coordinator:** the verb ***concupiscere*** (0245C *concupiscunt* "desire") has no row. With *concupiscentia* "concupiscence" and *desiderium* "desire" kept apart, it may want "covet" or "desire". It is left "desire".
- **Stint TERMS to drop:**
  - F's *subaudis* "so that thou understandest" (departs from GLOSSARY);
  - F's *superapparitio* "super-appearing" (GLOSSARY "super-appearance");
  - G's *humaniformis · igniformis* "human-formed · fire-formed" (GLOSSARY "humaniform · igniform").

  The English of 0028–0032 already conforms to the GLOSSARY on these; only the TERMS tables are stale.

## Checks after the edits

- `node scripts/verify-english.mjs 9180`: **verify OK: 35 chunks, columns/notes/sections aligned, no duplicate paragraphs**. No errors in 0023–0034. The two warnings are in 0007 and 0009, outside this range.
- Stamps and anchors are unchanged. Every edit is a text substitution inside a sentence, and no sentence boundary was moved.
- No commits.
