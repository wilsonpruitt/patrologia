# E7 blind read, reader A: 9179 chunks 0000–0009 (PL 122.347–376D)

The Monitum (Floss/Migne on Prudentius, Florus and the synods of Valence and Langres), Eriugena's Praefatio to Hincmar and Pardulus with its verses, and Cap. I–IV plus the opening of Cap. V.

## Method

- I followed `data/briefs/PL122-BLIND-READ-BRIEF-2026-09-16.md` and used the shape of `data/briefs/E8-BLIND-READ-C.md`. E7 has no `[gr:]` layer: this is Eriugena's own Latin. The governing rules were `translation-style.md` E1–E13 and Patterns 7, 8, 17 and 18, plus `translate/eriugena-e7-praedestinatione/GLOSSARY.md` §§ A–C, R1 and R2, with the coordinator lines.
- For each chunk I read `src/english/9179/NNNN.md` through as English first. I then read it clause by clause against `src/latin/9179/NNNN.md`.
- A scratch script (scratchpad only) aligned the two files by their ⟦p⟧⟦s⟧ stamps. It stripped `[vl:]`/`[fn:]` from the Latin and `[nt:]`/`[var:]`/`[cj:]` from the English, then counted negations and question marks per sentence. Wherever the raw counts differed I recounted by hand. Every Latin negation site was located in the English.
- Every `[nt:]` was checked against Floss's `[fn:]` (and the two `vl-prose` notes in 0003). Every `[var:]` was checked against the Vulgate wording. The `[cj:]` at 0371A was checked against Pattern 18 and § R1. Thou/you was checked by Latin number (Pattern 17).
- Blind rules were kept. I opened no stint reports, HARMONISE-*, LETTER-SWEEP* or published translation before the findings were formed. `cruces-A.md`, `cruces-B.md` and `cruces-C.md` were grepped afterwards, by column, to fill the "in cruces?" lines.

## Counts per chunk

"neg raw" is the script count (Latin / English). The noise comes from *quin*, *ne* = "lest", *ignoro*/*nescio*, "without" for *absque*, and English "either … or" for *neque … neque* after *nemo*. "?" is Latin / English.

| chunk | PL | sentences | neg raw | hand | ? | result |
|---|---|---|---|---|---|---|
| 0000 | title | 4/4 | 0/0 | — | 0/0 | clean |
| 0001 | 0347–0351 (Monitum) | 48/48 | 58/56 | all held | 2/2 | F9, F10, F11 (stamp), F8 |
| 0002 | 0351–0355 (Monitum) | 37/37 | 26/27 | all held | 1/1 | F12 |
| 0003 | 0355A–0359A | 36/36 | 36/38 | all held | 3/3 | F5 (site) |
| 0004 | 0359A–0362C | 55/55 | 48/43 | all held (0359D *nemo … neque … neque* ×2 checked member by member) | 10/10 | F3, F5 (site), F6, F7 (site), F11 (stamp) |
| 0005 | 0362D–0365C | 49/49 | 39/39 | all held | 3/3 | F7 (site); 0365A *nequit* considered (see Rejected) |
| 0006 | 0365D–0368A | 56/56 | 46/48 | all held | 8/8 | clean |
| 0007 | 0368B–0371A | 45/45 | 37/41 | all held | 8/8 | F5 (sites ×2) |
| 0008 | 0371B–0374A | 63/63 | 49/52 | all held | 8/8 | F1, F2 |
| 0009 | 0374A–0376D | 46/46 | 87/89 | all held | 6/6 | F5 (site), F7 (site) |

The sentence counts match in every chunk, and no sentence or list item is missing. That includes the Monitum's nineteen-item *Docet enim* list (0347–0349), with every *nec / neque / non nisi / nihil / nullo modo* in it. Question marks match per paragraph. Pattern 8 holds at 0349 (*omittendum Verum*, no stop), at 0358C (*utemur Cum*), and at 0368C (*Nonne … manente.*, a question closed by a full stop on both sides). The sentence at 0375D (*Cur ergo non vindicet … praescius.*) is the same. Thou/you follows number throughout: the Monitum's reader, Prudentius's John, Gottschalk and Augustine's interlocutor take "thou"; Hincmar and Pardulus, the disciples and the "you" of 0371B take "you".

## Findings

**F1. 0372D (0008, p3 s5)** err (class 2). Probable, close to certain.
- Latin: *Si vero eodem munere male uteretur, quod est summum bonum, Creatorem videlicet suum deserere, corruptibilibusque bonis voluntate perversa inhaerere, debita miseria poenaliter sequeretur.*
- English now: "But if it should use the same boon badly, which is the highest good, namely to desert its Creator, and to cleave with a perverse will to corruptible goods, a due misery would follow penally."
- Problem: the current English calls deserting the Creator "the highest good". The Latin construes without strain. *quod est* is the explanatory "that is", and the two infinitives explain *male uteretur*. *summum bonum, Creatorem videlicet suum* is one object of *deserere*, set in apposition: *videlicet* stands after *Creatorem* and so glosses *summum bonum*. The previous sentence (0372D) already names the highest good as the contemplation of the creatrix (*summo sui bono, hoc est, contemplatione creatricis suae*). So nothing calls for *summum malum*, and no conjecture is needed. The literal reading the stint chose is not forced (Pattern 7 does not oblige it), and it asserts the opposite of the argument.
- Proposed: "But if it should use the same boon badly, that is, to desert the highest good, namely its Creator, and to cleave with a perverse will to corruptible goods, a due misery [0373A] would follow penally."
- In cruces? Yes. cruces-B 0372D logs it as a crux ("rendered literally … the crux is the place for the question"). It was logged, but my construal differs.

**F2. 0372D (0008, p3 s2)** err (class 2). Probable.
- Latin: *Deus est enim verus, vera Dei praedestinatio, quae antequam omnia fierent … facienda praevidit, et factura disposuit.*
- English now: "For God is true, the true predestination of God, which, before all things came to be …".
- Problem: the subject is *vera Dei praedestinatio* and the predicate is *Deus verus*. The relative *quae*, *ipsa* (×3 in the clause), *factura*, the next sentence's *Est enim omnium creaturarum causa voluntaria*, and the *creatricis suae* that follows are all feminine, and all have the predestination as subject. The section's thesis (0372C *eam esse unam solamque substantialem*; Cap. II–III, *praedestinationem Dei ipsum Deum esse*) is that predestination is God. "God is true" is a different and trivial claim, and it leaves "the true predestination of God" dangling as an appositive to God.
- Proposed: "For the true predestination of God is true God, which, before all things came to be which were made from it, and through it, and in it, foresaw …".
- In cruces? Yes. cruces-B 0372D logs it as ambiguous and rendered with the plate's comma. Logged, but I argue that the gender of the relatives settles it.

**F3. 0360C–D (0004, p3 s1)** neg (class 1 by English reading). Probable.
- Latin: *ita ut non aliud sit Deo esse et velle, aliud vero esse et praedestinare?*
- English now: "so that to be and to will are not one thing to God, but to be and to predestine another?"
- Problem: the Latin says that to God, to be and to will are not different, while to be and to predestine are different. In English, "X and Y are not one thing" means they are not identical, which is the opposite polarity. The second member, "another", then has nothing to be "another" to. The same Latin form one paragraph earlier (0360C, *Non enim aliud est ei esse et velle*) is rendered correctly: "are not one thing and another to him".
- Proposed: "so that to be and to will are not one thing and another to God, but to be and to predestine are one thing and another?"
- In cruces? No.

**F4.** Number not used. The candidate it was reserved for, 0365A *nequit*, was rejected (see the Rejected section).

**F5. 0357C (0003), 0359D (0004), 0369D and 0370B (0007), 0376C (0009)** gloss.
- Latin: *sit constitutus* (0357C); *causa constituta est* (0359D); *medietatis loco constituta est* (0369D); *causas conatur constituere* (0370B); *sit constituta* (0376C).
- English now: "is established in that discipline"; "the inevitable and effective cause is established in the one predestination"; "is set in the place of a middle"; "it tries to establish … causes"; "is established neither in the foreknowledge".
- Problem: § R2 rules *constituere, constitutio* "constitute, constitution" against *substituere* "establish" (E3 row 87), and states the rule for the whole work. Its sweep changed only D–F sites, so these five A–B sites were missed. Four of them take exactly the word that § R2 reserves for *substituere*.
- Proposed: "is constituted in that discipline"; "is constituted in the one predestination"; "is constituted in the place of a middle"; "it tries to constitute, in the divine predestinations, … necessary and inevitable causes"; "is constituted neither in the foreknowledge of God nor in his predestination".
- In cruces? No. § R2 lists only 0394A, 0395D, 0433C and n254.

**F6. 0360A–B (0004, p2 s1)** gloss.
- Latin: *duarum praedestinationum tuarum necessitudines?*
- English now: "the necessities of [0360B] thy two predestinations?"
- Problem: § R1 rules *necessitudo* "necessitude", apart from *necessitas* "necessity". Stint B used "necessitude" at 0372B. This is the first occurrence, and it collapses into "necessity", the very word the next paragraph argues about (*Ubi autem est necessitas …*).
- Proposed: "Where, then, G[ottschalk], are the necessitudes of [0360B] thy two predestinations?"
- In cruces? No (cruces-A has no *necessitudo* row).

**F7. 0359D (0004), 0364A (0005), 0375D (0009)** gloss.
- Latin: *ut ipse adstruit*; *quas astruis*; *quae Deum … esse praescium, causam vero eorum efficientem adstruat non esse*.
- English now: "as he himself builds up"; "which thou maintainest"; "which may establish that God is foreknowing …".
- Problem: one verb is given three Englishes across three sites. "builds up" is a calque and does not say "asserts/maintains". "establish" is § R2's word for *substituere*.
- Proposed: "maintain" at all three: "as he himself maintains"; (0364A unchanged); "an authority … which may maintain that God is foreknowing of all evils … but is not their efficient cause".
- In cruces? No.

**F8. 0351 (0001, p9 s7)** gloss. Low weight.
- Latin: *quaestionum vel locutionum* Eptateuci.
- English now: "*Heptateuch*".
- Problem: the printed form is modernised. § R2 rules *Exemeron* to be carried "as printed, in italic, not modernised". By the same reasoning Prudentius's *Eptateuci* would be kept.
- Proposed: "on the *Eptateuch*" (or record the ruling as a different case).
- In cruces? No.

**F9. 0347 (0001, p2 s4)** weak (class 2).
- Latin: *peccare non nisi uniuscujusque individuam voluntatem*.
- English now: "that not anything sins except the individual will of each one".
- Problem: "not anything" is not idiomatic English for *non nisi*, and it reads as a slip. The polarity is right.
- Proposed: "that nothing sins except the individual will of each one".
- In cruces? No.

**F10. 0349 (0001, p5 s8)** weak (class 1 by English reading).
- Latin: *ac si nunquam adversus eorum errores quidpiam fuerit actitatum*.
- English now: "as though anything had never been treated against their errors".
- Problem: the negation's scope is garbled in the English ("anything … never"). The sentence is hard to read as "as though nothing had ever been done".
- Proposed: "as though nothing had ever been treated against their errors".
- In cruces? No.

**F11. 0349 (0001, p5) and 0359D (0004, p1)** note (mechanical).
- The English carries a duplicated sentence stamp at two places. In 0001 it is "Nor can, as St. ⟦s10⟧ Jerome says, …": the splitter broke at "St.", and the Latin has one ⟦s10⟧. In 0004 it is "For what? ⟦s9⟧ Is it said through the prophet …": the Latin *Quid enim? numquid …* is one ⟦s9⟧.
- Problem: the text is complete in both places, but the stray stamps break one-to-one sentence alignment for any tool that keys on them. A naive aligner reads 0001 s10 as missing its first half, "Nor can, as St.", which is how this surfaced.
- Proposed: delete the second ⟦s10⟧ in 0001 and the second ⟦s9⟧ in 0004.
- In cruces? No.

**F12. 0353 (0002, p5 s3)** weak (Pattern 7, a supplied word).
- Latin: *sed et alia* XIX *syllogismis ineptissime conclusa*.
- English now: "*but also the other* XIX *chapters*, most ineptly concluded by syllogisms".
- Problem: the English adds "chapters" without marking it. The neuter *alia* implies *capitula* from the first clause, so the sense is right, but the word is ours.
- Proposed: "*but also the other* XIX [chapters], most ineptly concluded by syllogisms", or "*but also the other* XIX, most ineptly concluded …".
- In cruces? No.

## Clean

0000, 0005 and 0006 are clean (0005 apart from the F7 site). 0002, 0003, 0007 and 0009 have only the gloss or weak items named above.

## Candidates considered and rejected

- **0365A *quarum nec una, nec altera stare nequit*** (0005): "neither the one nor the other cannot stand". There are three negatives, and in English the double negation reads as cancelling, while the argument needs "neither can stand". The English, however, reproduces the Latin's polarity exactly. *nequit* is a real word printed on both copies, and no witness offers another reading, so a `[cj:]` would rest on sense alone, which E13 leaves to the cruces. cruces-B 0365A logs it. No change.
- **0372A *nullam in evitabilem compellentemve necessitatem*** (0008): rendered "inevitable" with no marker. cruces-B shows a line-break division with no hyphen on either copy (the CLAUDE.md line-break class), and the stint logged it. That is correct.
- **0371A `[cj: *ab*; read *ad*, "to"]`** (0007): the form and placement match Pattern 18 and § R1.
- **`[var:]` sites:** 0353 Prov 10:19 (*non effugies*), 0359A 1 Cor 11:19 (*multas*), 0361A Col 2:3 (*scientiae, et sapientiae*), 0371B Tit 2:11 (*Illuxit*), 0374A Eph 1:11 (*sortem consecuti sumus*), 0374C Rom 7:18 (*perficere autem non*). Each is a genuine divergence from the Vulgate. The columns are recorded as plate-read in `data/plate-reads.json` (stints A, B).
- **Every `[nt:]` against Floss's `[fn:]`** (0002 ×7, 0003 ×4 plus 2 vl-prose, 0004 ×9, 0005 ×4, 0006 ×5, 0007 ×1, 0008 ×2, 0009 ×6): each is translated whole and in order. The Psalm numbers are kept as Floss prints them (Vulgate numbering), and "John 4:16" is kept by § R1.
- **0359D, 0375B *numquid*** rendered as a neutral question ("Is it said …?", "Is it a madman's part …?"): both are rhetorical and the polarity is unaffected.
- **0366D Gottschalk's *non enim, ait, duae sunt, quia non sunt*** ("for they are not two, he says, because they are not"): a literal rendering of a quotation that is itself paradoxical. Kept.
- **0373A *pulchritudinis totius universitatis*** with no clear head: logged in cruces-B and rendered literally. Not a finding.
- **0373C *Nulla … anima peccatrix est, quae non velit beatitudinem, et velit miseriam***: the scope is ambiguous in both columns alike. The English mirrors the Latin.
- **0363B *praescire bonos et malos*** "the good and the wicked" against 0359D "good and evil": an acceptable variation of person-sense, so not reported.
- **0368B *bipertiri*** "to divide them in two" (0368A): R1 rules the adjective, not the verb. Taste, so not reported.

## In cruces? summary
F1 and F2 were logged by stint B, and I dispute the construal. F3, F5, F6, F7, F8, F9, F10, F11 and F12 are not logged.
