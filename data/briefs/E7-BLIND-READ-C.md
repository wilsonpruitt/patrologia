# E7 blind read, reader C: 9179 chunks 0020–0030 (PL 122.405B–440A)

*De divina praedestinatione*, Cap. XII § VI to the end: Cap. XIII–XIX and the Epilogue.

## Method

- I followed `data/briefs/PL122-BLIND-READ-BRIEF-2026-09-16.md`, in the finding shape of `data/briefs/E8-BLIND-READ-C.md`. E7 has no `[gr:]` layer: the Latin is Eriugena's own. The governing rules were `translation-style.md` E1–E13 and Patterns 7, 8, 17 and 18, and `translate/eriugena-e7-praedestinatione/GLOSSARY.md` §§ R1, R2 and the coordinator lines.
- For each chunk I read `src/english/9179/NNNN.md` through as English first. I then read it clause by clause against `src/latin/9179/NNNN.md`, checking every negation, comparative, case, mood and referent, every quotation of Scripture and Augustine, every `[nt:]` against Floss's `[fn:]` or prose `[vl:]`, and the one `[cj:]` (0422A) against Pattern 18.
- A scratch script (scratchpad only) aligned each chunk by paragraph. It stripped `[vl:]`/`[fn:]` from the Latin and `[nt:]` from the English, then counted negations, question marks and ⟦s⟧ markers per paragraph. Wherever the raw negation counts differed, I located every Latin site by hand.
- Blind rules were kept. I opened no stint report, HARMONISE-*, LETTER-SWEEP* or published translation, and consulted no translation. The cruces (`src/english/9179/cruces-D.md`, `-E.md`, `-F.md`) were grepped only after the findings were formed, to fill the "in cruces?" lines.

## Counts per chunk

"neg raw" is the script count (Latin / English). The differences are lexical noise: *nisi* as "but", "save" or "except"; "lest" for *ne*; *nonnulli* "some"; *minime* "least"; *nescientes* "not knowing". "?" is Latin / English.

| chunk | PL | paras | neg raw | hand | ? | ⟦s⟧ | result |
|---|---|---|---|---|---|---|---|
| 0020 | 0405B–0407D | 3/3 | 59/59 | all held | 6/6 | 40/40 | F7, F13 |
| 0021 | 0408A–0409D | 4/4 | 53/46 | all held | 3/3 | 31/31 | F1 |
| 0022 | 0410A–0413B | 5/5 | 60/61 | all held; +1 English is the R2 `[nt:]` of n242 VL 9 | 6/6 | 53/53 | F9 |
| 0023 | 0413C–0416C | 6/6 | 58/59 | all held | 7/7 | 59/59 | F3, F14 |
| 0024 | 0416D–0420A | 5/5 | 76/70 | all held | 11/11 | 58/58 | F2, F10, F16 (site) |
| 0025 | 0420B–0423A | 2/2 | 41/44 | all held | 4/4 | 49/49 | F5 |
| 0026 | 0423A–0426B | 5/5 | 40/39 | all held | 0/0 | 37/37 | F6, F16 (site) |
| 0027 | 0426B–0429B | 6/6 | 49/54 | all held | 2/2 | 25/25 | clean |
| 0028 | 0429C–0432C | 6/6 | 73/70 | all held | 3/3 | 37/35 | F4, F11 |
| 0029 | 0432C–0435D | 5/5 | 43/45 | all held | 2/2 | 39/40 | F8, F12, F16 (site) |
| 0030 | 0436A–0440A | 8/8 | 38/38 | all held | 3/3 | 32/32 | F15 |

No sentence, clause or list item is missing in any chunk. The two ⟦s⟧ mismatches (0028 p6, 0029 p4) are marker defects with all the text present (F11, F12). Question marks agree paragraph by paragraph throughout.

## Findings

**F1. 0409A (0021 p3 s6)** err (class 2, number/antecedent). Certain.
- Latin: *Nam si expelleretur numero praedestinatorum, qui stando vivunt, reciperetur numero illorum praedestinatorum, qui cadendo pereunt.*
- English now: "For if he who lives by standing were expelled from the number of the predestined, he would be received into the number of those predestined who by falling perish."
- Problem: *vivunt* is plural, so *qui stando vivunt* cannot be the subject of singular *expelleretur*. It qualifies *praedestinatorum*, exactly as *qui cadendo pereunt* qualifies *illorum praedestinatorum* in the second member. The subject of both verbs is an unexpressed "anyone", which carries on *nullus … excluderetur* from s5. The English turns the parallel of two classes of predestined into a sentence about one man.
- Proposed: "For if anyone were expelled from the number of the predestined who live by standing, he would be received into the number of those predestined who by falling perish."
- In cruces? No.

**F2. 0418B–C (0024 p4 s2, Augustine, *De Gen. ad litt.* XI)** neg (scope). Certain.
- Latin: *Nullo modo in eo naturam, quam Deus creavit, sed malam propriam voluntatem poena ignis aeterni plectendam esse credendum est; nec ejus naturam esse significatam, quod dictum est: …, sed vel corpus aereum …*
- English now: "In no way is it to be believed that in him the nature which God created, but his own evil will, is to be smitten with the punishment of eternal fire; nor that his nature is signified …"
- Problem: in the Latin, *nullo modo … sed* is a "not X but Y" pair inside the accusative-infinitive, and *credendum est* is positive: it is to be believed that the will, not the nature, is smitten. The English moves the negation onto "is it to be believed", so it denies the belief. Read as written, it denies that the devil's evil will is punished, which is the opposite of Augustine's point and of Eriugena's use of it (0419A *Si ergo angelica natura … juste non sinitur puniri*).
- Proposed: "It is to be believed that in him in no way the nature which God created, but his own evil will, is to be smitten with the punishment of eternal fire; and that his nature is not signified in what was said: … but either the airy body …"
- In cruces? No.

**F3. 0416A (0023 p6 s2)** neg (scope). Probable.
- Latin: *Diximus autem, omnia peccata non esse a Deo, recte videlicet, quia non secundum naturam, sed contra eam sunt.*
- English now: "But we have said that all sins are not from God …"
- Problem: in prose, English "all … are not" is normally heard as "not all are". That says some sins are from God, which is the thesis the chapter exists to deny (0416C *ab eo igitur, qui est, non sunt*). The Latin is unambiguous by context: no sin is from God. This is unlike the logic-square E-propositions at 0410A and 0420D–0421A (*omnis homo injustus praedestinatus non est*), where the syllogistic frame fixes the reading. I left those alone.
- Proposed: "But we have said that sins, all of them, are not from God …"
- In cruces? No.

**F4. 0430B (0028 p2 s2)** neg (polarity in the English reading). Probable.
- Latin: *Sed ne ista collectio nullomodo in mentibus nostris nutet, audiamus …*
- English now: "But lest this gathering waver in no way in our minds, let us hear …"
- Problem: *ne … nullomodo* is a non-cancelling double negative ("lest it waver in any way"), the same kind as E8's *non … neque* (E8-C F4). In English, "lest … waver in no way" cancels: it means "so that it does waver", which is the opposite of the purpose clause.
- Proposed: "But lest this gathering waver in any way at all in our minds, let us hear …", with a crux line recording the printed *ne … nullomodo*.
- In cruces? No.

**F5. 0422D–0423A (0025 p2 s34, Augustine, *De vera rel.*)** err (E9 / Pattern 7). Probable.
- Latin: *nisi corruptio repentina salutis ejus rei, quam male utendo anima corruptionibus noxiavit?* (Floss n248 VL 1+: *al. corruptioni fecit obnoxiam*).
- English now: "… of that thing which the soul by using it ill has made liable to corruptions?"
- Problem: "made liable to" renders *obnoxiam fecit* (or *obnoxiavit*), which is the "al." reading Floss gives in the apparatus. Floss prints *noxiavit*, a real late-Latin verb meaning "to harm". E9 requires the English to follow Floss's printed text and never the alternative reading. The printed text construes ("harmed with corruptions"), so neither E12 nor Pattern 18 licenses the substitution.
- Proposed: "… of that thing which the soul by using it ill has harmed with corruptions?", with a crux giving the al. reading and Augustine's *obnoxiavit*.
- In cruces? No.

**F6. 0423A (0026 p1 s2)** gloss (§ R2). Certain.
- Latin: *et in Scripturis suis, et in tractatoribus ejus*.
- English now: "both in his Scriptures and in his expounders".
- Problem: § R2 (last row) rules *tractatores* "treaters", and cruces-D applies it at 0404B–C. "expounders" is a second English word for the same Latin word.
- Proposed: "both in his Scriptures and in his treaters".
- In cruces? No (only D's sites are logged).

**F7. 0407D (0020 p3 s5)** gloss (§ R2; cruces-E TERMS). Certain.
- Latin: *non esse Filios Dei praeter electos ejus*.
- English now: "that there are no sons of God besides his elect".
- Problem: the ruling is a capital where the plate capitalises *Filii* and lower case where it prints *filii*. Here the plate capitalises *Filios*, and the English sets it lower case. Everywhere in 0021 the same phrase is capitalised.
- Proposed: "that there are no Sons of God besides his elect".
- In cruces? The rule is logged (cruces-E l.157). This site is not.

**F8. 0434A (0029 p3 s4)** weak (E3, etymology). Probable.
- Latin: *Hinc namque nequitia est dicta, quod nequicquam, id est nihilum esse contendit.*
- English now: "For hence wickedness was named, because it strives to be nothing worth, that is, nothing."
- Problem: the sentence is an etymology, and in the English it no longer shows one: "wickedness" cannot be "named" from "nothing worth". E3 says etymologies keep their form. Stint E kept the Latin, italicised, for *Parcae* and *lucus* at 0415C.
- Proposed: "For hence *nequitia*, wickedness, was named, because it strives to be *nequicquam*, nothing worth, that is, nothing."
- In cruces? Yes. cruces-F logs it as an "untranslatable pun, noted here only". The E3 treatment was not weighed.

**F9. 0413A (0022 p5 s7)** weak (class 2, mood of the comparison). Probable.
- Latin: *Ac si sapienti inter sapientes donum intelligentiae concessum videtur, dum Apostolis dicitur: …*
- English now: "Even as to a wise man among the wise the gift of intelligence seems granted …"
- Problem: *ac si* is "as if". Eriugena is listing what was said to Judas *e contrario*: it is as if he were treated as a wise man among the wise. "Even as" turns the counterfactual into a plain comparison and loses the irony the paragraph turns on (s8 *Si haec … intelligenda sunt e contrario*).
- Proposed: "As if to a wise man among the wise the gift of intelligence seems granted, when it is said to the Apostles: …"
- In cruces? No.

**F10. 0418C (0024 p4 s2)** note (`[var:]`). Probable.
- Latin: *Hoc est initium figmenti Domini, quod fecit, ut illudatur ab angelis ejus* [fn: e | Psalm CIII,26.].
- English now: `[nt: Psalm 103:26.] [var: Vulg. Ps 103:26 *draco iste quem formasti ad illudendum ei*, …]`.
- Problem: Augustine is quoting the Old Latin of Job 40:14 (LXX 40:19, τοῦτ' ἔστιν ἀρχὴ πλάσματος κυρίου, πεποιημένον ἐγκαταπαίζεσθαι ὑπὸ τῶν ἀγγέλων αὐτοῦ), as he does at *De Gen. ad litt.* XI. He is not quoting Ps 103:26. Floss's locator is wrong, and it stays wrong in the `[nt:]` as printed, which is correct. But the `[var:]` then asserts that Migne's Scripture diverges from a verse the text does not quote. Pattern 14 is for a quoted verse whose wording differs, not for a different verse. (I cannot confirm from here whether 0418C has been plate-read for the ratchet.)
- Proposed: drop the `[var:]`, keep `[nt: Psalm 103:26.]`, and add a crux line: "the words are the Old Latin of Job 40:14 (LXX 40:19); Floss's locator is wrong."
- In cruces? Yes. cruces-E item 11 logs the `[var:]` and notes that the Clementine Job 40:14 lacks the words. It does not identify the LXX/Old Latin source.

**F11. 0432B (0028 p6)** weak (form). Certain.
- English now: "⟦s5+6⟧ O eternal truth, … Show, most wise creatrix, …"
- Problem: the Latin twin has ⟦s5⟧ *O aeterna veritas …* and ⟦s6⟧ *Ostende, creatrix …* as two markers. The English fuses them into a non-standard "⟦s5+6⟧", so the sentence alignment breaks at the prayer.
- Proposed: "⟦s5⟧ O eternal truth, and true charity, show thyself … in which thou art. ⟦s6⟧ Show, most wise creatrix, …"
- In cruces? No.

**F12. 0435A (0029 p4)** weak (form). Certain.
- English now: a second "⟦s3⟧" before "For in this, that they serve him unwilling …"
- Problem: the Latin paragraph has three markers. *In eo enim, quod ei inviti serviunt …* has no marker of its own, because it continues s3 after the `[fn: a]`. The English duplicates ⟦s3⟧.
- Proposed: delete the second ⟦s3⟧.
- In cruces? No.

**F13. 0406B (0020 p1 s24, Augustine, *De corr. et gr.* 9)** weak (class 2). Probable.
- Latin: *Cum ergo filii Dei dicuntur de his, qui perseverantiam non habuerunt, ex nobis exierunt …*
- English now: "When therefore, of these who are called sons of God and did not have perseverance, it is said: *they went out from us* …"
- Problem: the English makes *filii Dei* part of the relative clause ("who are called sons of God") and supplies "it is said" as the main verb. The printed *dicuntur* has *filii Dei* as its subject. The sentence is hard: Augustine's own text has *dicant*, and Floss's apparatus records nothing at this word. The English nonetheless rebuilds it instead of carrying it.
- Proposed: "When therefore sons of God are spoken of these who did not have perseverance, *they went out from us, but they were not of us,* …", with a crux noting that the construction is strained.
- In cruces? No.

**F14. 0415C (0023 p5 s2)** weak (added text). Probable.
- Latin: *Parcae, quod nulli parcant, item lucus, quod non luceat*.
- English now: "*Parcae*, because they spare (*parcant*) none, likewise *lucus*, a grove, because it does not give light (*luceat*)".
- Problem: keeping *Parcae* and *lucus* in Latin is right (E3). "a grove" is the translator's gloss, though, set unbracketed in the running text. The parenthesised verbs are also additions.
- Proposed: "*Parcae*, because they spare [*parcant*] none, likewise *lucus* [a grove], because it does not give light [*luceat*]". Alternatively, move the glosses to the crux.
- In cruces? Partly. cruces-E logs the parenthesised verbs as deliberate. "a grove" is not logged.

**F15. 0438B (0030 p6 s1)** gloss (consistency). Probable.
- Latin: *et reflexim*.
- English now: "and, turned back,".
- Problem: 0421A (0025 p1 s10) renders the same adverb, in the same logical use (the converse of a proposition), as "and reflexively". These are two English words for one Latin word across stints E and F.
- Proposed: "and reflexively," (or "conversely" at both sites).
- In cruces? Partly. cruces-F logs 0438B "turned back" but not the collision with 0421A.

**F16. Floss's NOTAE carried with our words inside the `[nt:]`: 0420A (0024), 0425A (0026), 0433C (0029)** note. Probable.
- (a) 0420A n246 VL 8+: the Latin is *motum mentis voluntarium dicit ad Deo non ....cari*. The English has "… ad Deo non ....cari (so printed, the rest illegible)". The parenthesis is ours, inside a marker that renders Floss. *dicit … non* is also translatable ("he says that the voluntary motion of the mind is not …ed by God").
- (b) 0425A n249 NOTA d: the Latin twin prints *c. 5(4?)*. The English has "chapter 5[4]", which drops the query.
- (c) 0433C n253 NOTA b: the Latin twin prints *c. 10(9?)*. The English has "chapter 10[9 or 0]", which offers a reading the twin does not print.
- Problem: as E8-C F25. A provenance or legibility remark belongs in the crux, not in Floss's voice.
- Proposed: (a) "*he says that the voluntary motion of the mind is not* ….cari *by God*", with the leader dots carried (E7) and nothing added. (b) "chapter 5(4?)". (c) "chapter 10(9?)", as the twin prints.
- In cruces? Yes, all three, as deliberate choices (cruces-E 16, cruces-F n249 and n253).

## Polarity summary

- No negation is dropped or added anywhere in 0020–0030. Every Latin negation site was found in the English, including the printed double negative at 0407B *nunquam reprobus non fuit* (rendered with both negations, as cruces-E 12 says).
- Polarity or scope differs in the English reading at three sites:
  - F2: the negation is moved from *naturam* to *credendum*, so the sentence denies that the will is punished.
  - F3: "all sins are not" reads as "not all sins".
  - F4: "lest … waver in no way" cancels in English.
- F1 changes the sense without any negation word.

## Clean chunks

0027. It was read in full, including the long *domus* period at 0427C–0428A, the *Confessions* VIII quotation and the two Prudentius notes, and is clean.

## Candidates considered and rejected

- **0410A *a praedestinatis*** ("discern the predestined from the predestined"): rendered as printed, and the crux is logged. The English is odd but asserts nothing false, so Pattern 18 does not fire.
- **0410A, 0420D–0421A** (*omnis homo injustus praedestinatus non est*; *omne vitium boni ex bono non est*): syllogistic E-propositions inside a logic frame that fixes the reading. Literal is right here (contrast F3).
- **0418C *futurae etiam noxiae voluntati simul praevidens*** (dative attached to "foreseeing" rather than to *in praebenda vita*): Augustine's sense prefers the latter, but Migne's comma after *substantia* supports the English (Pattern 8).
- **0433D *merito relicta superbiae atque inobedientiae*** ("deservedly left to its pride"): this could also be read as *merito superbiae*, "by the merit of pride". Both construe.
- **0436A *qua puniuntur legibus suis, refrenandam*** (whether "by his laws" goes with "punished" or "reined in"): the plate comma supports the English.
- **0437C *tacto accensus, ab igni extingui nequit*** ("cannot be extinguished by fire"): Isidore's sense would attach *ab igni* to *accensus*, but the plate comma stands (Pattern 8).
- **0436C *Ite, maledicti*** "Go, ye cursed": the plural is correctly marked, and the scripture-echo licence covers the wording (Pattern 17 boundary).
- **"Son" for lower-case *filii* of Christ** (0406D, 0409D, 0411A, 0431A, 0436A): R2's row is about the plural *Filii Dei*. Capitalising the divine Son is English convention and is not a breach.
- **0405C *periit*** "is lost": a sound sense of the verb, and matches the printed Latin.
- **0417C *nihil aliud sit*** rendered "is": the jussive/potential nuance is slight, and the English construes.
- **0422A `[cj: *eum*; read *cum*]`**: matches § R2's coordinator ruling and Pattern 18's form.
- **0433A *deferit***, **0427A *liis***: one-letter non-words rendered by sense (E12). 0433A is logged.
- **Vocabulary checked and conformed at every site:** *proditor* "traitor" (0020 ×5, 0023), *traditor* "betrayer" (0407C, 0412D), *torquere* "rack", *cruciatus/tormentum* "torture", *supplicium* "torment", *poena* "punishment", *diligere* "cherish" (Scripture included, 0430B), *eligere* "elect", *a/e contrario*, *auctoritas* "authorship" (0420B, 0435B), *honestas* "comeliness", *turpis* "foul", *decorus* "seemly", *praeque destinator* "fore-destiner", *felicitas* "felicity", *Exemeron*, *prohibere* "prohibit" in *quid nos prohibet*, *creatrix*, *conditor* "founder", *substituere* "establish", *constituere* "constitute", *munus* "boon", *contumelia* "contumely", *recludere* "shut away".

## Counts by class

16 findings in all:
- err 2 (F1, F5)
- neg 3 (F2, F3, F4)
- gloss 3 (F6, F7, F15)
- note 2 (F10, F16)
- weak 6 (F8, F9, F11, F12, F13, F14)
