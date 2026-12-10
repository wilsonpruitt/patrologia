# BLIND FIXES — E7, Eriugena *De divina praedestinatione* (9179), chunks 0000–0030, 2026-12-09

Reports: `data/briefs/E7-BLIND-READ-A.md` (11 findings), `-B.md` (8), `-C.md` (16), 35 in all. Each finding was checked against `src/latin/9179/NNNN.md` before any edit. Binding: `RUN.md` «Blind reads DONE … Coordinator rulings for the fixer» items 1–7, `GLOSSARY.md` §§ R1, R2 and coordinator lines, `translation-style.md` E1–E13 and Patterns 7, 8, 17, 18. Decisions: APPLY / APPLY-MOD / REJECT. Edited: `src/english/9179/*.md` (prose, `[nt:]`, `[var:]`), `cruces-A…F.md` (targeted lines + an appended «## Blind fixes» section in each), and `GLOSSARY.md` (new section «Blind fixes. Coordinator ruling 3 applied»). The Latin was not touched. No stamp was moved. mark-sentences, align-sentences, chunk-work and the injectors were not run. No published translation was consulted.

## Negation findings (ruling 2)

- **A F3** 0360C–D (0004) *ita ut non aliud sit Deo esse et velle, aliud vero esse et praedestinare?* → **APPLY**: "so that to be and to will are not one thing and another to God, but to be and to predestine are one thing and another?" The English "are not one thing" said they are not identical, which reverses the polarity. The new form is the one 0360C already uses for *Non enim aliud est ei esse et velle*. Negations 1 → 1.
- **B F5** 0380B (0011), Cap. VI head *De eo quod non aliunde sit omne peccatum, nisi libero propriae voluntatis arbitrio* → **APPLY**: "*On this, that every sin is from nowhere else, except from the free choice of one's own will.*" "every sin is not from elsewhere" reads as partial negation, which concedes that some sins come from elsewhere. The chapter (*nullum peccatum … aliunde nasci, nisi*) denies that. Negations 1 → 1 ("not" → "nowhere"). The Latin frontmatter `heads` is the Latin's and was not touched.
- **B F7** 0390B–C (0014) *si omnia vocum signa secundum naturam non sunt, sed ex complacito hominum inventa* → **APPLY**: "if all the signs of utterances are, not according to nature, but [0390C] found by the agreement of men". The commas bracket the *non … sed* pair, so the sentence cannot be read as "not all are". No sentence mark was added or moved. Negations unchanged.
- **C F2** 0418B–C (0024), Augustine *De Gen. ad litt.* XI: *Nullo modo in eo naturam … sed malam propriam voluntatem … plectendam esse credendum est; nec ejus naturam esse significatam …, sed vel corpus aereum …* → **APPLY**: "It is to be believed that in him in no way the nature which God created, [0418C] but his own evil will, is to be smitten with the punishment of eternal fire; and that his nature is not signified in what was said: …". *credendum est* is positive, and *nullo modo … sed* is "not X but Y" inside the accusative-infinitive. The old English denied the belief, and so denied that the evil will is punished. Negations 2 → 2 ("In no way", "nor" → "in no way", "not"), matching the Latin's *nullo* and *nec*.
- **C F3** 0416A (0023) *Diximus autem, omnia peccata non esse a Deo* → **APPLY**: "But we have said that sins, all of them, are not from God". The thesis is that no sin is from God (0416C). The syllogistic E-propositions at 0410A and 0420D–0421A are left literal, as the reader advised. Negations unchanged.
- **C F4** 0430B (0028) *Sed ne ista collectio nullomodo in mentibus nostris nutet* → **APPLY-MOD**: "But that this gathering may in no way waver in our minds, let us hear …". In English, "lest … waver in no way" cancels. *ne … nullomodo* is one denial printed twice (a non-cancelling double negative). The reader proposed "lest … in any way at all", which would remove the English "no" and add "at all". This version keeps *nullomodo*'s own English, "in no way", and gives *ne* its purpose sense. The printed *ne … nullomodo* is recorded in cruces-F. The script count of negations is unchanged ("lest" was never counted, and "no" stays). Polarity: the Latin denies any wavering, and so does the English.

## Errors

- **A F1** 0372D (0008) *Si vero eodem munere male uteretur, quod est summum bonum, Creatorem videlicet suum deserere, corruptibilibusque bonis … inhaerere* → **APPLY-MOD**: "But if it should use the same boon badly, which is to desert the highest good, namely its Creator, and to cleave with a perverse will to corruptible goods, a due misery [0373A] would follow penally." Both readings are recorded (ruling 1). Stint B (cruces-B) took *quod est summum bonum* as describing the boon. Reader A took *summum bonum, Creatorem videlicet suum* as the object of *deserere*. Decided on the Latin for reader A: *videlicet* stands after *Creatorem* and glosses *summum bonum*, and s4 has just named the highest good as the contemplation of the creatrix, not the free choice. The old English called deserting the Creator "the highest good". The fix keeps the relative "which is" (*quod est*) where the reader had "that is". No conjecture is needed.
- **A F2** 0372D (0008) *Deus est enim verus, vera Dei praedestinatio, quae antequam omnia fierent … praevidit, et factura disposuit* → **APPLY-MOD**: "For it is true God, the true predestination of God, which, before all things came to be …". The subject is the predestination: *quae*, *ipsa* ×3, *factura* and the following *causa voluntaria … creatricis suae* are all feminine, and the section's thesis is *praedestinationem Dei ipsum Deum esse*. "it" carries s1's subject ("that it is one and alone substantial"). The plate's comma and word order are kept. The reader's "For the true predestination of God is true God, which" would have set "which" after "God".
- **B F1** 0404A (0019) *qui non curvaverunt genua* [vl: 9 | al. *genu*.] → **APPLY**: "who have not bowed the knees before Baal". E9 applies: "the knee" is the *al.* reading, and the received wording.
- **B F2** 0396B (0016) *Nemo autem* [vl: 9 | al. *ergo*.] → **APPLY**: "But let no one seek to know from me …". E9 applies: "then" rendered the *al.* *ergo*. Negations unchanged.
- **C F1** 0409A (0021) *Nam si expelleretur numero praedestinatorum, qui stando vivunt, reciperetur numero illorum praedestinatorum, qui cadendo pereunt.* → **APPLY**: "For if anyone were expelled from the number of the predestined who live by standing, he would be received into the number of those predestined who by falling [0409B] perish." *vivunt* is plural and qualifies *praedestinatorum*, in parallel with *qui cadendo pereunt*. "anyone" supplies the unexpressed subject that carries on s5's *nullus … hominum*.
- **C F5** 0422D–0423A (0025), Augustine *De vera rel.*: *quam male utendo anima corruptionibus noxiavit?* → **APPLY**: "which [0423A] the soul by using it ill has harmed with corruptions?" Floss prints *noxiavit* (late Latin "to harm"), which construes. "made liable" was the *al.* reading of n248 VL 1+ (*corruptioni fecit obnoxiam*), and E9 forbids it. Augustine's *obnoxiavit* is noted in cruces-E.

## Glossary (ruling 3; new rows in GLOSSARY.md)

- **A F5** *constituere* "constitute" (§ R2, whole work) → **APPLY**: 0357C (0003) "is constituted in that discipline"; 0359D (0004) "is constituted in the one predestination"; 0369D (0007) "is constituted in the place of a middle"; 0370B (0007) "it tries to constitute, in the divine predestinations"; 0376C (0009) "is constituted neither in the foreknowledge of God nor in his predestination". The reader missed three more A–C sites, and these were done under the same ruling: 0380B (0011) *primum mandatum in medio constitutum est*, "was constituted in the middle"; 0389C (0014) *constitutas esse*, "have been constituted in the free choice"; 0389C–D (0014) *in ejus sit libertate constitutum*, "nature is constituted in the rational will" (*natura* and *liberum arbitrium* share the verb).
- **A F6** *necessitudines* 0360A–B (0004) → **APPLY**: "the necessitudes of [0360B] thy two predestinations?" (§ R1). The only other site, 0372B, already read "necessitude".
- **A F7** *adstruere* → **APPLY**, with one English chosen for the work: **"maintain"**. 9179 has five sites, and before the fix they had four Englishes. 0359D (0004) "as he himself maintains"; 0364A (0005) "which thou maintainest" (unchanged); 0375D (0009) "an authority … which may maintain that God is foreknowing"; and, under the same ruling, 0389C (0014) *impudentissime adstruunt* "most impudently maintain" (was "assert") and 0399C (0017) *conatur astruere* "tries to maintain the perfidy of his error" (was "build up"). "assert" is left for *asserere* (0364A *asseris*), and "establish" for *substituere*.
- **A F8** 0351 (0001) *Eptateuci* → **APPLY**: "on the* Eptateuch*". This is the printed spelling, as *Exemeron* (ruling 3). The word stays roman inside Prudentius's italic run, as the Latin sets it.
- **B F3** 0395B (0016) *corruptio fortitudinis ignavia* → **APPLY**: "the corruption of fortitude cowardice". *desidia* at 0381C keeps "sloth".
- **B F8** 0399C (0017) *relictisque per justitiam* → **APPLY-MOD**: "the elect through grace and those left through justice". The coordinator's wording ("those left") is used in place of the reader's "the left". The cruces-D TERMS row was amended.
- **C F6** 0423A (0026) *in tractatoribus ejus* → **APPLY**: "in his treaters". Under the same ruling, the Monitum (0001) *omnes catholici tractatores* "all the catholic expositors" was changed to "treaters". 0404B–C already read "treaters".
- **C F7** 0407D (0020) *non esse Filios Dei* → **APPLY**: "that there are no Sons of God besides [0407D] his elect". The plate capitalises here, and § R2 follows it. The lower-case *filios* at the end of the same sentence stays "sons".
- **C F15** 0438B (0030) *et reflexim* → **APPLY**: "and reflexively, as …", the same word as 0421A. *conversim* keeps "conversely".

## Notes

- **A F11** duplicated ⟦s10⟧ (0001, at "St.") and ⟦s9⟧ (0004, *Quid enim? numquid*) → **REJECT** (deferred, ruling 6). Stamps are not hand-edited; the coordinator re-runs `align-sentences --write`.
- **B F4** 0388A (0014) *altera vera inferior* → **REJECT** (no edit). The reader agrees with the stint. *vera* is a real word, and the faithful English adds an epithet without asserting anything false, so Pattern 18's bar is not met. The ⚑ for a human stands in cruces-C.
- **C F10** 0418C (0024) `[var: Vulg. Ps 103:26 …]` → **APPLY** (ruling 5): the `[var:]` is withdrawn. The words are the Old Latin of Job 40:14 (LXX 40:19), as Augustine has them in *De Gen. ad litt.* XI, so there is no divergent quotation of Ps 103:26 to mark. `[nt: Psalm 103:26.]` stays as Floss prints it. The source is recorded in cruces-E item 11. `[var:]` count in 0024: 1 → 0. plate-gate 9179 is still OK.
- **C F16** Floss's NOTAE carrying our words → **APPLY-MOD** (ruling 4):
  - (a) 0420A (0024) n246 VL 8+: "(so printed, the rest illegible)" is removed. The note now ends "*the voluntary motion of the mind, he says,* ad Deo non ....cari." Floss's four dots are carried (E7). The reader's translation of *ad Deo non* ("is not …ed by God") was not adopted: *ad Deo* is not "by God", and rendering the tail would guess at the lost verb. The tail stays Latin, as the stint ruled (cruces-E 16).
  - (b) 0425A (0026) n249 NOTA d: "chapter 5[4]" → "chapter 5…".
  - (c) 0433C (0029) n253 NOTA b: "chapter 10[9 or 0]" → "chapter 10…".
  - In (b) and (c), "…" stands for the digit we cannot read, under ruling 4. The reader proposed "5(4?)" and "10(9?)", as the Latin twin prints them. But the "(4?)" and "(9?)" are our query, carried into the Latin `[fn:]` from the TSV (`c. 5[4?]`, `c. 10[9?]`). They are not Floss's figures, so they go to the cruces (cruces-F, n249 and n253 lines). ⚑ The Latin twins still carry those queries inside `[fn:]` (see the coordinator section).

## Weak

- **A F9** 0347 (0001) *peccare non nisi uniuscujusque individuam voluntatem* → **APPLY**: "that nothing sins except the individual will of each one". Negations 1 → 1.
- **A F10** 0349 (0001) *ac si nunquam … quidpiam fuerit actitatum* → **APPLY**: "as though nothing had ever been treated against their errors". Negations 1 → 1 ("never" → "nothing").
- **A F12** 0353 (0002) *sed et alia* XIX *syllogismis ineptissime conclusa* → **APPLY** (the reader's second form): "*but also the other* XIX, *most ineptly concluded by syllogisms …*". The unmarked "chapters" is dropped, since the antecedent "The four chapters" stands in the same sentence.
- **B F6** 0382B (0012) *quia non est magnum bonum, quo nemo male uti potest* → **APPLY**: "because it is not a great good, such as no one can use ill." The relative can no longer attach to free choice. Negations unchanged.
- **C F8** 0434A (0029) *Hinc namque nequitia est dicta, quod nequicquam, id est nihilum esse contendit* → **APPLY-MOD**: "For hence *nequitia* [wickedness] was named, because it strives to be *nequicquam* [nothing worth], that is, nothing." E3 applies: the etymology keeps its form. Our English is bracketed, in the same form as C F14, where the reader had it unbracketed. Negations unchanged.
- **C F9** 0413A (0022) *Ac si sapienti inter sapientes donum intelligentiae concessum videtur* → **APPLY**: "As if to a wise man among the wise the gift of intelligence seems granted, when it is said to the Apostles: …". This is E2's form for *ac si*.
- **C F11** 0432B (0028) "⟦s5+6⟧" and **C F12** 0435A (0029) second ⟦s3⟧ → **REJECT** (deferred, ruling 6): the coordinator re-runs `align-sentences --write`.
- **C F13** 0406B (0020), Augustine *De corr. et gr.* 9: *Cum ergo filii Dei dicuntur de his, qui perseverantiam non habuerunt, ex nobis exierunt …* → **APPLY-MOD**: "When therefore sons of God are said of these who did not have perseverance, *they went out from us, but they were not of us,* and it is added: …". Pattern 7 applies: *filii Dei* is the subject of *dicuntur*, as printed, and the supplied "it is said:" with its colon is gone (the Latin has a comma). The verb is "said", where the reader had "spoken", to match "what else is said of them" in the same sentence. The crux (cruces-E) records the strain and Augustine's *dicant … addunt … dicunt*. Negations unchanged.
- **C F14** 0415C (0023) → **APPLY** (the reader's first form): "*Parcae*, because they spare [*parcant*] none, likewise *lucus* [a grove], because it does not give light [*luceat*]". Our glosses are now in square brackets. Negations unchanged.

## Checks (script `scratchpad/e7-bfix/check.py`; backups of every English chunk, the cruces and the GLOSSARY in `scratchpad/e7-bfix/bak/`)

English negations were counted by regex (not, no, nor, never, nothing, none, neither, nobody, nowhere, cannot, naught, n't), once on the text with `[nt:]`/`[var:]`/`[cj:]` stripped ("text") and once on the whole body ("all").

| chunk | findings | neg text before → after | neg all | `[nt:]` | `[var:]` | `[cj:]` | anchors | frontmatter | stamps ⟦p⟧/⟦s⟧ |
|---|---|---|---|---|---|---|---|---|---|
| 0001 | A F8, F9, F10, R3 *tractatores* | 49 → 49 | 49 → 49 | 0 | 0 | 0 | same | same | same |
| 0002 | A F12 | 23 → 23 | 24 → 24 | 7 | 1 | 0 | same | same | same |
| 0003 | A F5 | 36 → 36 | 40 → 40 | 6 | 1 | 0 | same | same | same |
| 0004 | A F3, F5, F6, F7 | 32 → 32 | 35 → 35 | 9 | 1 | 0 | same | same | same |
| 0007 | A F5 ×2 | 32 → 32 | 32 → 32 | 1 | 0 | 1 | same | same | same |
| 0008 | A F1, F2 | 50 → 50 | 51 → 51 | 2 | 1 | 0 | same | same | same |
| 0009 | A F5, F7 | 79 → 79 | 80 → 80 | 6 | 2 | 0 | same | same | same |
| 0011 | B F5, R3 *constituere* | 40 → 40 | 40 → 40 | 3 | 0 | 0 | same | same | same |
| 0012 | B F6 | 58 → 58 | 58 → 58 | 4 | 0 | 0 | same | same | same |
| 0014 | B F7, R3 *constituere* ×2, *adstruere* | 29 → 29 | 30 → 30 | 2 | 0 | 0 | same | same | same |
| 0016 | B F2, F3 | 50 → 50 | 56 → 56 | 4 | 1 | 0 | same | same | same |
| 0017 | B F8, R3 *adstruere* | 43 → 43 | 43 → 43 | 5 | 2 | 0 | same | same | same |
| 0019 | B F1 | 33 → 33 | 34 → 34 | 11 | 1 | 0 | same | same | same |
| 0020 | C F7, F13 | 55 → 55 | 58 → 58 | 12 | 0 | 0 | same | same | same |
| 0021 | C F1 | 43 → 43 | 44 → 44 | 6 | 0 | 0 | same | same | same |
| 0022 | C F9 | 57 → 57 | 59 → 59 | 12 | 0 | 0 | same | same | same |
| 0023 | C F3, F14 | 54 → 54 | 54 → 54 | 8 | 0 | 0 | same | same | same |
| 0024 | C F2, F10, F16a | 66 → 66 | 82 → 82 | 21 | **1 → 0** | 0 | same | same | same |
| 0025 | C F5 | 41 → 41 | 49 → 49 | 15 | 0 | 1 | same | same | same |
| 0026 | C F6, F16b | 37 → 37 | 39 → 39 | 16 | 0 | 0 | same | same | same |
| 0028 | C F4 | 62 → 62 | 71 → 71 | 15 | 1 | 0 | same | same | same |
| 0029 | C F8, F16c | 43 → 43 | 45 → 45 | 5 | 0 | 0 | same | same | same |
| 0030 | C F15 | 36 → 36 | 43 → 43 | 8 | 0 | 0 | same | same | same |
| 0000, 0005, 0006, 0010, 0013, 0015, 0018, 0027 | none | unchanged | unchanged | unchanged | unchanged | unchanged | same | same | same |

**The negation counts did not change in any chunk.** Every negation edit swapped one negative word for another in the same place: A F9 "not anything" → "nothing"; A F10 "never" → "nothing"; B F5 "not" → "nowhere"; C F2 "nor" → "not". The other edits (A F3, B F7, C F3, C F4, C F16a) kept their negative words and changed only the word order, the connective, or the material inside a note.

Totals: neg text 1359 → 1359; `[nt:]` 232 → 232; `[var:]` 15 → 14 (C F10); `[cj:]` 2 → 2. Column anchors and frontmatter are identical in all 31 chunks. The ⟦p⟧ and ⟦s⟧ counts are identical everywhere. `node scripts/verify-english.mjs 9179`: **verify OK, 31 chunks** (10 supplied em-dashes noted only). `node scripts/plate-gate.mjs 9179`: gate OK. `git status`: no file under `src/latin/` was modified.

## Counts

35 findings: **APPLY 24, APPLY-MOD 7, REJECT 4.**
- err 6: APPLY 4 (B F1, B F2, C F1, C F5), MOD 2 (A F1, A F2)
- neg 6: APPLY 5 (A F3, B F5, B F7, C F2, C F3), MOD 1 (C F4)
- gloss 9: APPLY 8 (A F5, A F6, A F7, A F8, B F3, C F6, C F7, C F15), MOD 1 (B F8)
- note 4: APPLY 1 (C F10), MOD 1 (C F16), REJECT 2 (A F11 deferred, B F4)
- weak 10: APPLY 6 (A F9, A F10, A F12, B F6, C F9, C F14), MOD 2 (C F8, C F13), REJECT 2 (C F11, C F12 deferred)

Edits beyond the readers' sites, all made under ruling 3: *constituere* at 0380B, 0389C, 0389C–D; *adstruere* at 0389C, 0399C; *tractatores* in the Monitum (0001).

## For the coordinator

1. **Stamps (ruling 6):** three stamp defects are outstanding for the `align-sentences --write` re-run: 0001 ⟦s10⟧ ×2, 0004 ⟦s9⟧ ×2 and 0029 ⟦s3⟧ ×2 (all duplicates), and 0028 "⟦s5+6⟧". B's merged stamps at 0017 (⟦s8+9⟧) and 0018 (⟦s9+10⟧) are the accepted corpus form. Sentence marks that changed inside a stamp: none added or deleted. C F13 replaced a supplied colon with the Latin's comma inside s24.
2. **The Latin `[fn:]` at 0425A and 0433C** carries our query *c. 5(4?)* and *c. 10(9?)*, injected from the TSV. By ruling 4's logic, that query is ours and sits in Floss's voice in the Latin pane too. The Latin was not touched (it is stamped and out of scope). If it is to change, that is a hand edit of the stamped chunks, or a TSV change, at the coordinator's call.
3. ***deserere*** has two Englishes: "desert" (0372D, 0029 ×4 *deseruit / desertos*) and "forsake" (0394B *deseruit*, 0396D *deseritur*, 0433A *deferit* by E12, and other sites in 0016 not checked one by one). This is outside the 35 findings and was not swept. It is an E22 question now that *relicti* has its own English.
4. **A F1 / F2** decide against stint B's construals at 0372D. Both are recorded in cruces-B (the original lines are kept, with a "Blind fix" continuation).
5. **C F10:** the cruces-E line gives the LXX Greek of Job 40:19 from memory of the standard text, as the source of Augustine's Old Latin. No plate or edition was opened for it. It is a source identification, not a marker.
6. **C F16a:** the reader's translation of *ad Deo non ….cari* was declined (see Notes). If a reader-facing English for that tail is wanted, it is a coordinator decision.
