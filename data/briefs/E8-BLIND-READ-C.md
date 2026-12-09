# E8 blind read, reader C: 9184 chunks 0030–0048 (PL 122.1129A–1194C)

*Divine Names* 4–13, the *Mystical Theology*, Letters I–X and the verses on Rome.

## Method

- I followed `data/briefs/PL122-BLIND-READ-BRIEF-2026-09-16.md` under the class-C convention, in the shape of `data/briefs/E6-BLIND-READ-R1.md`. The governing rules were `translation-style.md` E14–E28 and Patterns 7, 8 and 17, `translate/eriugena-versio-dionysii/CARD.md`, and `GLOSSARY.md` §§ R1–R7-c.
- For each chunk I read `src/english/9184/NNNN.md` through as English first. I then read it clause by clause against `src/latin/9184/NNNN.md`.
- A scratch script (scratchpad only) aligned each chunk by paragraph. It stripped `[vl:]`/`[fn:]` from the Latin and `[gr:]`/`[nt:]` from the English, then counted negations and question marks per paragraph.
- Wherever the raw counts disagreed, I recounted the negations by hand. Every Latin negation site was located in the English.
- I checked every `[gr:]` I relied on against `src/greek/dionysius-de-divinis-nominibus/`, `-de-mystica-theologia/` and `-epistulae/`, using string greps on the Greek. Every `[nt:]` was checked against Floss's foot note in the Latin `[fn:]`.
- The readings are Eriugena's own. A reading that the Greek merely disfavours is not a finding (E14–E18). The Greek was used only to choose between two honest senses of the Latin (E16).
- Blind rules were kept. I opened no stint reports, HARMONISE-*, LETTER-SWEEP*, or published translations before the findings were formed. The cruces files (`src/english/9184/cruces-S6…S9.md`) were grepped afterwards, by column, to fill the "in cruces?" lines.

## Counts per chunk

"neg" gives raw counts (Latin / English); "hand" is the result once lexical noise was resolved. The noise comes from hyphenated *non-*, "without", "know not" for *nescio*, and English "not … either/neither" for one Latin *neque*. "?" is Latin / English.

| chunk | PL | neg raw | hand | ? | result |
|---|---|---|---|---|---|
| 0030 | 1129A– | 65/60 | all sites held | 3/3 | F1, F2, F3 |
| 0031 | | 90/87 | all held | 17/17 | clean |
| 0032 | | 109/111 | all held | 19/19 | F4, F5, F6 |
| 0033 | | 54/51 | all held | 7/7 | F7, F8 |
| 0034 | | 34/32 | all held | 1/1 | clean |
| 0035 | | 8/8 | held | 0/0 | clean |
| 0036 | | 41/38 | all held | 3/3 | F9 |
| 0037 | | 38/42 | all held | 3/3 | F10 |
| 0038 | | 36/35 | 36/36 | 3/3 | F11, F12 |
| 0039 | | 4/4 | held | 0/0 | F1 (site), F13, F14, F15 |
| 0040 | | 29/25 | all held | 1/1 | F16 |
| 0041 | | 3/1 | 3/3 | 0/0 | F17 (site) |
| 0042 | | 43/41 | all held | 1/1 | clean |
| 0043 | | 44/43 | all held | 4/4 | F18 |
| 0044 | –1179A | 77/78 | all held (MT V's *neque* list checked member by member) | 3/3 | F17 (site), F19 |
| 0045 | 1179B– | 18/20 | 18/18 + *nescio* ×2 | 3/3 | F1 (sites) |
| 0046 | | 91/96 | all held | 20/20 | F20, F21 |
| 0047 | | 25/24 | 25/25 | 2/2 | F22, F23, F24 |
| 0048 | –1194C | 5/7 | Letter X 4/4; verses 1 vs 2 | 1/1 | F25, F26, F27, F28 |

Paragraph alignment: 0042 has 13 Latin paragraphs against 12 English, and 0044 has 25 against 24. Both differences are offsets in the capitula and letter heads. No sentence or list item is missing in any chunk. Capitula are in plate order, as R1 requires. At Letter IV, Migne's displaced "Non?" is moved to its word, as R6 allows.

## Findings

**F1. 1133B, 1133D, 1134A (0030); 1164A (0039); 1179C, 1180A (0045)** gloss. Probable.
- Latin: *status/statum* (*omnis status et motus*; *temporis statum*; *irreprehensibili statu*; *statum supernaturalissimum*).
- English now: "state(s)" six times in 0030 ("For it is state to all things and motion, above every state…"; "every [1134A] state and motion"). "the state of time" in 0039, in the text and in its `[gr:]` gloss. "stand" ×2 in 0045.
- Problem: R7 fixes *status* as "standing", and the other chunks use "standing". In 0030 *status* is paired with *motus*, so it is the standing that is set against motion, not a "state".
- Proposed: "standing" at every site, including the 0039 `[gr:]` gloss.
- In cruces? S7 lists the R7 row (*status* "standing"). These sites are not logged.

**F2. 1131B–C (0030), s26** gr (E16). Probable.
- Latin: *quia Deus est sol et Creator … proprie procurat*.
- English now: the `[gr:]` says the Latin makes God the sun, against Migne's θεὸς ὢν ὁ ἥλιος.
- Problem: the Latin construes honestly either way. "The sun is God", with *Deus* as predicate, matches the Greek, and E16 lets the Greek choose that reading. The `[gr:]` therefore fires on a reading the English need not take. Neither E19 test is met: the Latin does not assert something different once it is read with the Greek, and it construes.
- Proposed: "that the sun is God and Creator … and properly procures …", and drop the `[gr:]`.
- In cruces? Yes. S6 has a row at 1131C ("asserts other").

**F3. 1136B (0030), s78** weak (class 2). Probable.
- Latin: *redeuntem semetipso*.
- English now: "returning to itself".
- Problem: *semetipso* is ablative ("by/in itself"), so "to" is supplied. Migne's ἀνεκφοίτητον ἑαυτοῦ ("not going out of itself") supports the ablative. No `[gr:]` stands here.
- Proposed: "returning in itself" (or "by itself").
- In cruces? No.

**F4. 1141D (s3) and 1143B (s5) (0032)** neg. Probable.
- Latin: *Non igitur neque in angelis …*; *Non igitur neque in daemonibus …*.
- English now: "Not, then, neither …".
- Problem: the Latin *non … neque* does not cancel; it is the Graecism for οὐκ ἄρα οὐδέ. In English, "not … neither" reads as a double negative, which cancels and so asserts the opposite. Polarity is at risk in the English reading. These are the only two such sites in E8.
- Proposed: "Not, then, in the angels either is evil"; "Not, then, either in demons or in us [is] evil …".
- In cruces? No.

**F5. 1141A (0032), s8** gr. Probable.
- Latin: *et bonum malum*.
- English now: carries a `[gr:]` asserting that the Latin says "the good too will be evil".
- Problem: an asyndetic "both good [and] evil" is honest Latin. Migne's καὶ τὸ ἀγαθὸν καὶ τὸ κακόν chooses it (E16), so the `[gr:]` is removable.
- Proposed: "both good [and] evil", with no `[gr:]`.
- In cruces? Yes. S6 has a 1141A "asserts other" row on the single *et*.

**F6. 1142C (0032), s22** weak (class 2). Probable.
- Latin: *et salvante eis perfectionem virtute infirmitas*.
- English now: "and, the power saving perfection for them, infirmity".
- Problem: as an ablative absolute, the clause states that the power saves, and "infirmity" is left stranded. An ablative of respect gives a clear reading, and Migne's τῆς σωζούσης … δυνάμεως ἀσθένεια chooses it.
- Proposed: "and infirmity in the power that saves their perfection".
- In cruces? No.

**F7. 1146A (0033), s2** neg (scope). Probable.
- Latin: *Non omnino enim malum, vacat malum*.
- English now: "For [it is] not wholly evil, evil is void".
- Problem: *non … omnino* bears both "not wholly" and "not at all" (E6 F11), and Migne's Οὐδαμοῦ chooses "not at all". *malum* is the subject, not a predicate with a supplied "it". The current English weakens a total negation to a partial one.
- Proposed: "For evil [is] not at all; evil is void, …".
- In cruces? Partly. S6 logs a 1146A polarity row (on *secundum virtutem*), not this scope.

**F8. 1145A (0033), s7** weak (class 4). Probable.
- Latin: *numquid* is unrendered in "… whence the virtues?".
- Problem: s8 renders the same particle, so s7 is inconsistent. The question mark is kept.
- Proposed: supply the particle as in s8.
- In cruces? No. S6 logs *numquid* only at 1139A.

**F9. 1156A (0036), s39** weak (class 2). Probable.
- Latin: *et ab omnibus est super omnia, secundum superessentiale absoluta*.
- English now: "and is above all [things] by all, absolved according to …".
- Problem: *ab omnibus* goes with *absoluta* as separation. "By all" is ill-formed English. Migne's πάντων … ἀπολελυμένος chooses this attachment.
- Proposed: "and is above all things, absolved from all according to the superessential".
- In cruces? No.

**F10. 1159C (0037), s39** err (class 2). Probable.
- Latin: *et hoc passione et inertia et privatione redimit*.
- English now: "redeems this too by passion and inertia and privation".
- Problem: the ablative is one of separation: redemption *from* passion, not *by* it. The English makes passion the instrument of redemption. Migne's genitive τοῦ πάθους … ἀπολυτροῦται chooses separation. The English renders the parallel ablative in s38 (*casu redimentem*) as "from the fall", so the current English is also inconsistent with itself.
- Proposed: "redeems this too from passion and inertia and privation".
- In cruces? No.

**F11. 1160C (0038), s7** gr (E17). Probable.
- Latin: *Nusquam enim invenies parvi formam non participans*.
- English now: "nowhere wilt thou find the form of the small not partaking".
- Problem: the nominative *participans* cannot agree with the accusative *formam*, so the Latin does not construe as the English silently takes it. Migne's τὴν τοῦ σμικροῦ ἰδέαν ἀμέθεκτον also differs. Either a `[gr:]` is owed (E17), or the participle should be read with a supplied subject.
- Proposed: "nowhere wilt thou find [anything] not partaking of the form of the small", or keep the current English and add `[gr: … ἀμέθεκτον, "unparticipated": *participans* is nominative and agrees with nothing]`.
- In cruces? No. S7 logs *emunitus* at 1160C, not this.

**F12. 1160C (0038), s4** weak (class 5). Probable.
- Latin: *inacceptibilis magnitudinis*.
- English now: "the unacceptable magnitude".
- Problem: modern "unacceptable" means "objectionable". The Latin (cf. ἀπερινοήτου) means what cannot be taken in.
- Proposed: "the unreceivable magnitude".
- In cruces? No.

**F13. 1164B (0039), s14** weak (E14). Probable.
- Latin: *Pretiosissima autem eloquia inconversibilia sequentes*.
- English now: "following the most precious oracles unturningly".
- Problem: *inconversibilia* is an adjective agreeing with *eloquia*. The adverb belongs to the Greek (ἀπαρατρέπτως), not to the Latin. Elsewhere (0038) *inconversibilis* is "inconvertible".
- Proposed: "following the most precious, inconvertible oracles".
- In cruces? No.

**F14. 1163D (0039), s5** weak (E14). Probable.
- Latin: *in semper movendo manentem*.
- English now: "abiding of himself in being ever moved".
- Problem: the gerund *movendo* is active. The passive comes from the Greek κινεῖσθαι.
- Proposed: "abiding of himself in ever moving".
- In cruces? No.

**F15. 0039 onward** gr (form). Probable.
- Problem: from 0039 on, `[gr:]` notes wrap Migne's Greek in ‹ › (S8 and S9 practice). 0030–0038 quote it bare. The form should be one throughout the work.
- Proposed: the integrator picks one form.
- In cruces? Not as a discrepancy.

**F16. 1166C (0040), s23** neg (scope). Probable.
- Latin: *secundum quam non discimus adhuc pugnare*.
- English now: "according to which we learn no longer to fight".
- Problem: the Latin negates *discimus*. The English moves the negation onto "fight", which is the scope of Migne's μεμαθήκαμεν μηκέτι πολεμεῖν, not of the Latin.
- Proposed: "according to which we no longer learn to fight".
- In cruces? No.

**F17. 1168D (0041); 1177A (0044, Letter I)** gloss. Certain.
- Latin: *supercollocatur*; *supercollocatus*.
- English now: "is supercollocated"; "supercollocated above mind and essence".
- Problem: R1 fixes *supercollocare* as "superplace", and the other sites (0031, 0034, 0036, 0038) use "superplaced".
- Proposed: "is superplaced"; "superplaced above mind and essence".
- In cruces? No.

**F18. 1174A (0043), s14** weak (class 2, sense of negation). Probable.
- Latin: *et nihil cognoscendum super animum sic cognoscentium*.
- English now: "and nothing [is] to be cognised above mind, of those so cognising".
- Problem: the gerundive reading asserts that nothing above mind is knowable. The phrase continues *per id quod melius est*, so it reads honestly as per + gerund. Migne's τῷ μηδὲν γινώσκειν, ὑπὲρ νοῦν γινώσκων chooses that reading.
- Proposed: "and through cognising nothing, above the mind of those so cognising".
- In cruces? No.

**F19. 1178C (0044, Letter V)** weak (class 2). Probable.
- Latin: *Divina caligo est inaccessibile lumen, in quo habitare Deus dicitur, et invisibili existente, propter supereminentem claritatem, et inaccessibili eodem per superexcellentiam …*.
- English now: "…in which God is said to dwell; and [in it], being invisible on account of supereminent clarity, and the same inaccessible …, comes to be everyone worthy …".
- Problem: the ablative absolutes belong to the light and close the first sentence. The English moves them after "and [in it]", so "being invisible … inaccessible" reads as said of the man who comes to be in it.
- Proposed: "…in which God is said to dwell, it being invisible on account of supereminent clarity, and the same inaccessible through the superexcellence of the superessential manation of lights. In this comes to be everyone worthy …".
- In cruces? No.

**F20. 1188B (0046, Letter VIII), s135** err (inversion by English idiom, = E6 F22). Certain.
- Latin: *vide, si bene habere tibi, in chasmate et cum serpentibus mansionem commutare ejus, quae est cum Deo et optimis et humanis angelis*.
- English now: "to exchange a dwelling in the *chasma* and with serpents for that which is with God …".
- Problem: in English, "exchange X for Y" means giving X up to get Y, so the English has Carpus give up the chasm for heaven. The Latin is the reverse. Its genitive *ejus quae est cum Deo* is the thing given up, and *mansionem in chasmate* is the thing taken. Migne's ἀνταλλάξασθαι τὴν ἐν τῷ χάσματι … μονὴν τῆς μετὰ Θεοῦ agrees. The rebuke is: see whether it suits you to take the pit in exchange for heaven.
- Proposed: "to take a dwelling in the *chasma* and with serpents in exchange for that which is with God and the best and humane angels".
- In cruces? No.

**F21. 1187A (0046), s120** weak (class 2). Probable.
- Latin: *et non relinquere admonitum*.
- English now: "and not to leave [him] admonished".
- Problem: *admonitum* is honestly the noun *admonitus*: "not to give up admonition". Migne's μὴ διαλιπεῖν νουθετοῦντα chooses it. The current English is near-nonsense.
- Proposed: "and not to leave off admonition".
- In cruces? No.

**F22. 1190A (0047, Letter IX), s19** weak (E14). Probable.
- Latin: *sic cognata hujusmodi genuit velamina*.
- English now: "as such veils have been born kindred".
- Problem: *genuit* is active ("begot"). The passive sense belongs to Migne's πέφυκε.
- Proposed: "so [it] begot such kindred veils".
- In cruces? No.

**F23. 1191C (0047), s37** weak (class 2). Probable.
- Latin: *quibus sapientissimus Paulus ex sapientia accipiens, vere solidam escam tradit*.
- English now: "from which the most wise Paul, receiving from wisdom, hands on the truly solid food".
- Problem: *ex sapientia* already gives the source. *quibus* is dative with *tradit*, and Migne's οἷς … μεταδίδωσι chooses that reading. The current English makes the senses the source of the food.
- Proposed: "to which the most wise Paul, receiving from wisdom, hands on the truly solid food".
- In cruces? No. S9 logs only the NOTA key at *tradit*.

**F24. 1192A (0047), s40** weak (E14). Probable.
- Latin: *non deficientibus epulis affluentia largiente et supermanante*.
- English now: "bestowing and super-flowing an affluence of unfailing feasts".
- Problem: the Latin is an ablative absolute in which the affluence does the bestowing. The English follows the Greek's nominative participles with ἐπίρροιαν as object.
- Proposed: "with unfailing feasts, the affluence bestowing and super-flowing".
- In cruces? No.

**F25. 1193C/1194A (0048), NOTA a (the Otloh colophon)** note. Probable.
- Floss's note: *Vos qu·que, qui legitis, veniam mihi posc· pe·at·s*.
- English now: "You (qu·que, a letter broken), who read, … pardon for me (posc· pe·at·s, letters broken in both copies)".
- Problem: the parentheticals are not in Floss. "In both copies" refers to our archive copy and the TEI, which a reader of the note cannot know. The ellipsis also drops what is legible: the verb (*posc[ite]*) and "for my sins" (*pe[cc]at[i]s*).
- Proposed: "And you who read, ask pardon for me … (*posc· pe·at·s*: letters broken)". Or move the provenance remark out of the `[nt:]`.
- In cruces? Yes. S9 logs this as a deliberate choice ("never guess a reading").

**F26. 1194B (0048, verse 2)** err (English idiom). Certain.
- Latin: *Subdita nunc servis heu! male Roma ruis*.
- English now: "Subject now to slaves, alas! Rome, thou fallest ill."
- Problem: "fall ill" is the English idiom for becoming sick. *male ruis* means "thou fallest wretchedly", a ruin, not a sickness.
- Proposed: "Subject now to slaves, alas! wretchedly, Rome, thou fallest."
- In cruces? No.

**F27. 1194C (0048, last verse)** neg. Probable.
- Latin: *Jam ni te meritum Petri Paulique foveret, / Tempore jam longo Roma misella fores*.
- English now: "Long since, poor little Rome, thou wouldst be [no more]."
- Problem: the bracket supplies a negation the Latin does not have, and the line then means that Rome would not exist. The Latin construes without it: *misella* is the predicate ("Rome, thou wouldst long since be wretched"). E15 allows a supplement only when English requires it.
- Proposed: "Long since, Rome, thou wouldst be a poor wretched thing" (or "… thou wouldst be wretched").
- In cruces? No.

**F28. 1194B (0048), English verse 2** weak (form). Certain.
- English now: "Subject now to slaves, alas! ⟦s1⟧ Rome, thou fallest ill."
- Problem: a second ⟦s1⟧ marker stands mid-line. The Latin twin has one marker per verse line.
- Proposed: delete the inner marker.
- In cruces? No.

## Polarity summary

- No negation was dropped anywhere. Every Latin negation site was found in the English.
- Polarity or scope differs from the Latin at four places:
  - F4: two sites where English reads "not … neither" as a cancelling double negative.
  - F7: *non omnino* is weakened to "not wholly".
  - F16: the negation is moved from *discimus* to "fight".
  - F27: a negation is added in "[no more]".
- F20 reverses the sense without any negation word.
- The Latin-vs-Greek polarity sites logged in the cruces (1142C, 1146A, 1159C, 1166C *non fortassis neque*, 1172A, 1185A, 1186C, 1190A) are rendered as printed. I found no error in them.

## `[gr:]` spot-check

- Every `[gr:]` I compared quotes Migne verbatim. These were the DN 4 sites, 1160C, 1164A, all of Letter VII (0045), every Letter VIII note I relied on (0046, including 1187C–1188A), and Letter IX's 1190A, 1191A, 1192A–C and 1193A.
- Glosses match our Dionysius English in wording without copying sentences (E27).
- Two notes misfire under E16: F2 and F5.
- One `[gr:]` is owed under E17: F11.
- One inconsistency of form: F15.

## Clean chunks

0031, 0034, 0035 and 0042. 0041 and 0045 are clean apart from the glossary sites gathered under F17 and F1.

## Candidates considered and rejected

- **1132B** (`[gr:]` on διαιρετέον): accurate. The Greek prints no οὐ.
- **1136A s75** *providentia/continentia*: nouns, matching the Greek genitives.
- **1140A s16** *relinquente ea caliditate*: attached to the following clause. Migne's colon decides, even though the Greek attaches it to the preceding clause.
- **1153A** *investigabilem*, "uninvestigable": correct (Vulgate sense). The same holds for **1178C** *investigabiles*, "untraceable".
- **1162C** "guarded from the station": matches ἐκ … στάσεως.
- **1167C** *non participante*, "non-participating": his habitual active for ἀμέθεκτος, rendered consistently.
- **1172A** and Letter IV's "Non?": the question is kept, and R6 allows the displaced mark to move.
- **1189D s15** *complectitur*, taken as passive ("is embraced"): the deponent used passively is attested, and συμπέπλεκται chooses it.
- **1190A** *non partibilem simul et non partitam*: both negations are rendered as printed, with a `[gr:]`.
- **1185A** *illi antea juste fecerunt*: rendered as printed, with a `[gr:]`. The reversal is the Latin's own.

## Counts by class

28 findings in all: err 3 (F10, F20, F26) · neg 4 (F4, F7, F16, F27) · note 1 (F25) · gr 4 (F2, F5, F11, F15) · gloss 2 (F1, F17) · weak 14 (F3, F6, F8, F9, F12, F13, F14, F18, F19, F21, F22, F23, F24, F28).
