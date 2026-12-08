# Cruces: 9180, stint F, chunks 0023–0028 (cols 0219C–0242C)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint F, 2026-12-08.

These cruces are governed by:
- `translation-style.md` (Pattern 7, E1–E13);
- `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`;
- `data/briefs/E3-STINT-BRIEF.md`, including "Added after round 1";
- `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds the vocabulary.

The lemmata are rendered as Eriugena's Latin version prints them. They are never conformed to the Greek, and no `[gr:]` is used. Where Eriugena himself cites the Greek, the Greek script is carried as printed.

**Plate.** Every column of the range was read at the archive plate, on leaves n146–n157:
- The corners were read on every leaf, and `leaf = (odd column + 73)/2` held throughout.
- Each leaf was read in column strips with zooms, and its foot was cropped full width in four tiles.
- A tesseract-lat OCR of every column was diffed against the twin on every leaf.
- The second witness, Google Books Princeton `YkVOAAAAYAAJ`, **worked** this session. It is the same printing as the archive copy, with identical type damage. It was used at the patch sites and for clipped right margins on n146–n148, n150–n153 and n157.

The records are in four places:
- Reads: `data/briefs/9180-PLATE-READS-0023.json`.
- Floss rows: `data/briefs/9180-PLATE-NOTES-0023.tsv`, 381 rows (371 `vl`, 6 `vl-prose`, 4 `fn`).
- TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0023.md`, eight sites, two of them the coordinator's call.
- A dry run in a scratch copy merged all six round TSVs and injected 1736/1736. `verify-english` then passed 0023–0028, note-marker parity included. The real tree was NOT injected.

No `[sic:]` or `[var:]` is fired anywhere in the range.

**Seams.**
- n146 (219/220) is shared with stint E. Keys 1–14 (219A–B) are E's; keys 15–41 are taken here.
- n157 (241/242) is shared with stint G. 242D, the § 4 incipit, carries no key on this leaf, so **no note is left to G** from it. Keys 1–28 all stand in 241A–242C.

## Standing decisions for this range

- **`[nt:]` twins.** There are 6 `vl-prose` rows and 4 `fn` rows. Each has a translated `[nt:]` in the English at the keyed word:

  | key | col | note | chunk |
  |---|---|---|---|
  | n147 ¹⁶ | 0222A | B\*'s marginal gloss on *viritim* | 0023 |
  | n148 (a) | 0223A | ch. X title | 0024, head |
  | n150 (a) | 0228A | ch. XI title | 0025, head |
  | n152 ² | 0231A | *titulus om. A, add. ex conj.* | 0026, head |
  | n152 (a) | 0231A | ch. XII title | 0026, head |
  | n153 (a) | 0234A | ch. XIII title | 0027, head |
  | n154 ⁹ | 0235B | *simpliciter om., add. ex vers. et text. graec.* | 0027 |
  | n154 ¹⁵ | 0235C | *Exspectes: Sed ille alius seu alter* | 0028 |
  | n154 ³⁰ | 0236A | *proportionaliter om. AB, add. ex vers. et text. graec.* | 0028 |
  | n157 ¹⁰ | 0241B | *igneam om., addidi ex conj.* | 0028 |

  The head NOTAs follow E's precedent (0020): the `[nt:]` sits inside the `## CHAPTER` line before the closing ` .`.
- **Two stint calls are flagged for the coordinator:**
  - **n147 ¹⁶** (*i. e. singillatim vel ut expressius dicatur unam uni vel unamquamque unicuique vel singula singulis*). It opens like a word gloss (*i. e.*), but it runs on into a clause about how to say the thing more expressly, so it is classed `vl-prose`. If the coordinator reads it as a word gloss, flip the row to `vl` and remove the `[nt:]` at 0222A in 0023.
  - **n154 ¹⁵** (*Sic AC, B alium. Exspectes: Sed ille alius seu alter*). Floss proposes a reading in words, like *fortasse legendum*, so it is classed `vl-prose`. Its `[nt:]` keeps the proposed Latin in italics, because the point is a matter of Latin case.
- **Kept `vl`:**
  - The bare *Ex vers. et text. graec.*, *Conj.* and *Emend.* notes (e.g. n155 ⁵; n156 ¹⁵, ¹⁶, ¹⁹–²¹, ²⁵, ³³; n157 ¹², ¹⁴, ¹⁷, ¹⁸, ²⁷). Each names the source of the printed reading against the codices and adds no clause of its own. Only notes with a verb of adding (*add.*, *addidi*) are `vl-prose`, as with E's n136 ¹³ and n145 ¹³.
  - Word glosses: n154 ⁴⁰ (*quam scilicet distributionem*).
- **Floss's sigla.** A, B, C and B\* are kept as printed. *a. m.* (n157 ², ³) is *alia manu*; it appears in `vl` rows only. In the NOTAs, *litteris miniatis* is "in red letters", *atramento* "in ink", *punct. adj./subj.* "set points under", and *obliteravit* "blotted out". The codex spelling *Ysaias* is kept inside the NOTAs, and the title itself has "Isaiah".
- ***Seraphim* / *Cherubim* in the singular.** Eriugena uses both as singulars (*Praecedit itaque Seraphim alium Seraphim*; *ipse Seraphim*). The English keeps the Latin form in the singular ("one Seraphim precedes another Seraphim", "a Seraphim") rather than coining *Seraph*/*Cherub*. ⚑ See TERMS.
- ***virtus*.** "Power" throughout, as the general noun and as the lemmata's *virtutes caelestes*. It is "Virtues" only for the order (0229A *post Virtutes*, 0229C *ab ipso ordine virtutum*, *sanctarum virtutum*). Chapter XI turns on exactly this distinction: why all the orders are called *virtutes* though *Virtutes* is the name of one. In that chapter the order is "Virtues" wherever Eriugena means the fifth order, and the shared name is "powers".
- **Scripture.** No `[var:]` is fired. The range quotes almost no Scripture:
  - **Ps 81:6** (0240A, *Ego dixi, dii estis, et filii excelsi omnes*) agrees with the Clementine. Collated, no marker.
  - **Dt 32:9**, in the 0221C lemma (*facta est portio Domini*), is Dionysius's Greek Bible (ἐγενήθη μερὶς Κυρίου), where the Clementine has *Pars autem Domini, populus ejus*. The sense is the same: Israel is the Lord's portion. It is cited obliquely (*ait*), so it is left unmarked.
  - The other passages are allusions, not quotations, and are not collated. Mal 2:7 is behind 0231B *angelus Domini omnipotentis*, and Is 6:5–7 behind 0235A *se peccasse in verbis suis … in medio peccanti(s) populi* and *mundare labia*.

## 0023 (cols 0219C–0223A)

- **0219C/D *o Timothee, tuam summam sacerdotalem intelligentiam*.** Both copies print *tuam*, which our twin has dropped. The English renders the plate ("thy supreme priestly intelligence"), and a TEI patch is filed.
- **Lemma *veri Dei ministri* against gloss *viri Dei ministri*.** Both are printed so. Floss's VL 19 says AB have *viri* in the lemma and B\* corrected it. The English renders each as printed: "ministers of the true God" in the lemma, "men of God, ministers" in the gloss.
- **0220C *velaeque honorabiliter*.** Both copies set it as one word. Floss's VL 40 itself reads *vel aeque*, so the English is "or equally honourably", with no marker and no patch.
- **0220A *Hyperbaton est …*.** Eriugena's *ordo* is rendered as it stands. The lemma's word order is kept close so that the *ordo* has something to reorder.
- **0221C *Factus est, ut subaudiatur Israel*.** Eriugena's own alternative construal is rendered "He became, so that 'Israel' is to be understood, the portion of the Lord".

## 0024 (cols 0223A–0228A)

- **Head NOTA (a).** See the standing decisions. B\*'s *synagoge* is rendered "synagoge", as E rendered *synage* in 0020.
- **0223A rubric *trium. caelestium*.** The plate has no point. A TEI patch is filed. The English is unaffected.
- **0223A lemma *sic ipsa quidem honorabilissima*.** Both copies print *ipso*. That is one letter. *ipsa* agrees with *dispositio*, and the gloss repeats *ipsa honorabilissima dispositio*. Under E11/E12 the English follows the twin. No patch is filed.
- **0223A lemma *teletharchica*, gloss *teletarchica* / *teletarchis*.** Both spellings are printed so. E's rule keeps Floss's spellings apart, so the lemma has "teletharchic" and the gloss "teletarchic" and "teletarchis". ⚑ See TERMS.
- **0224B lemma *laxiarchiae*.** The plate prints *taxiarchiae* on both copies, and the gloss has *taxiarchiae*. A TEI patch is filed. The English is "taxiarchy".
- **0224B *Ab ipsa autem … ierarchice reducitur*.** The long lemma ends on *reducitur*, after the column anchor 0224C. The English keeps the verb after the anchor ("hierarchically [0224C] *is led back*").
- **0226A *vel certe non solum singulae ierarchiae, et ipsa generalis … dividuntur*.** The syntax is loose: there is no *sed* before *et ipsa*. It is rendered literally ("not only the single hierarchies, the general one itself too is divided").
- **0226C *in ordinibus episcopus episcopum …*.** Rendered "in the orders, a bishop a bishop", that is, the ecclesiastical orders.
- **0227A *Possem, nquit*.** The plate prints *inquit*. A TEI patch is filed. The English is "I could, he says".
- **0227D *impendent*.** The archive copy prints *impendunt*. A PROPOSED patch is filed, the coordinator's call (both forms construe). The English ("spend their operations") is the same either way. **Coordinator, 2026-12-08: patch DECLINED** (one legible copy at letter level); the twin's *impendent* stands and this is a crux.
- **0227D *theologicae, physicae, morales*.** Rendered "theological, physical, moral".

## 0025 (cols 0228B–0231A)

- **Head NOTA (a).** The verb of B's rubric is damaged on both copies (*voc' itur*). It is transcribed *voc[…]tur* and not guessed; the English carries "call[…]".
- **0228C *sancta et decora* / *sanctos decente illuminatione*.** Eriugena's alternative rendering is kept apart: "holy and comely" for *sancta et decora*, and "the holy ones by a becoming illumination" or "becoming the holy ones" for *sanctos decente*.
- **0228D *Seraphim autem et Throni et Dominationes nullo modo,\* omnes divini intellectus vocantur*.** The italic boundary falls mid-sentence in the print. The English follows the italics as printed.
- **0229A *cum virtutes inter excelsas substantias computatae sint*.** Here *virtutes* is the fifth order (*Est enim mediae ierarchiae primus ordo*), so it is rendered "the Virtues".
- **0229D–0230A περιφραστικῶς.** Carried in Greek three times, as printed. Eriugena glosses it *per circumlocutionem*, "by circumlocution".
- **0230B *in libris περὶ φύσεων*.** Eriugena's reference to his own *Periphyseon*. The Greek is carried: "in the books περὶ φύσεων".
- **0230D ⚑ NEEDS A HUMAN: *superordinati divini animi abundanter sanctas proprietates non habent*.** Plate n151 prints exactly this, the same as the twin. The gloss contradicts the lemma it explains (*superfirmatae dispositiones abundanter habent et minorum sacras proprietates; ultimae vero … non habent*). Something like *…habent, ultimi vero majorum…* has probably dropped out, by homoeoteleuton on *habent*.
  - Pattern 7a (negation fidelity) binds, so the English keeps the negation as printed: "the superordinated divine souls do not have the holy properties abundantly".
  - There is no marker, because the defect may be Eriugena's, the codices', or Floss's, and the plate is clean.
- **0230B *ut primas in essentia, medias in virtute, ultimas in operatione*.** "Power" for *virtus* here, the middle of the triad essence, power, operation.

## 0026 (cols 0231B–0234A)

- **Head VL ² (vl-prose) and NOTA (a).** VL ² sits on *titulus*. Its `[nt:]` comes after "title" in the head line, and the NOTA's comes after the title. Floss's VL 2 prints at the foot with its number lost: a blank before *titulus* on both copies. It was placed by the sequence 1, [2], 3.
- **0231B *summus sacerdos angelus Domini omnipotentis*.** "High priest" for *summus sacerdos*. Mal 2:7 is in view but is not quoted, so it is not collated.
- **0231D μετέχω, μετέχω σου, *participo tui et te*.** Eriugena's grammatical note. The Greek and the Latin examples are carried in their own languages (*participo tui* and *te*), because the point is about case.
- **0232D–0233A *manifestativam* (lemma) / *manifestivam* (gloss).** Both are printed so. Rendered "manifestative" and "manifestive", kept apart.
- **0233A *Ut enim homini prophetae sunt summorum angeli sacerdotum*.** Rendered "as the angels are prophets of the high priests to man". The dative *homini* is kept.

## 0027 (cols 0234B–0235B)

- **Head NOTA (a).** See the standing decisions.
- **0234A *§ .*** The plate prints the section mark with no numeral, on both copies. Our twin's *§ 1.* is the right number, so it is kept, with no action.
- **0234B ἀπορήσειε, προφήτης.** Carried in Greek as printed. Eriugena glosses them himself.
- **0234B *in numeris*, *essentialibus numeris*.** "In rank" and "ranks", for the angelic orders numbered by rank.
- **0235A *in medio peccanti populi*.** The plate prints *peccantis*. A TEI patch is filed, and the English renders the plate ("a sinning people").
- **0235A « incendens », « calefaciens ».** Migne's guillemets are kept: « burning », « warming ».

## 0028 (cols 0235C–0242C)

- **0235C *Sed illud alium seu alterum qui sit*.** It is printed so, and Floss's VL 15 proposes *ille alius seu alter* (`vl-prose`, `[nt:]`). The English gives the sense, "who that other or second one is", which both readings share.
- **0235C *Dicit, inquit*.** Rendered "He says, he says", literally. The first verb is Dionysius reporting the other's apology, and the second is Eriugena's *inquit*.
- **0236B *vel, ut proprie transfertur, pervenire faciens*.** "Or, as it is properly translated, making them reach".
- **0236C *tranferri*.** The plate prints *tranferri*, the same as the twin. Under E12 it is rendered "translated", with no marker and no patch.
- **0236C ἐπιφαίνεται, ἐγχειρίζουσα.** Carried in Greek as printed. Eriugena's alternative English renderings are given in quotation marks.
- **0237B *neque hoc ex tarditate materiarum*.** Rendered literally, keeping the negation (Pattern 7a): "and this not from the slowness of the matters". The next sentence (*Non enim capaces sunt*) supplies the real cause, which is incapacity, not slowness. So the negation construes, although the lemma's *ex … importunitate* reads at first as if it asserted the slowness.
- **0238A–B *salamandra*.** "The salamander sleeping in the fire, often even extinguishing it by the coldness of its body". *it* = the fire, supplied from *in igne*.
- **0239B *quae post sunt essentiae*.** The plate prints *es-|sentiae*, hyphenated across a line. Our twin has *essentia*. A TEI patch is filed, and the English renders the plate ("the essences that are after").
- **0239C *Hunc locum … ita transtulimus*.** Eriugena on his own translation. Rendered "This place we translated thus", with the second, "more express" rendering given word for word: "water not indeed then also reaching into all proportionally?".
- **0240A φωτοζομένοις.** Carried as printed, for φωτιζομένοις. It is Eriugena's own Greek, and the plate and the twin agree.
- **0240A « ut » *in hoc loco apponitur pro causali conjunctione*.** Rendered « as » …, so that the English word the note is about is the one in the lemma ("as the essence of light").
- **0240B *Infinitiva loco nominum posuit*.** "He put the infinitives in place of nouns" (*esse*, *videre*).
- **0240C Ἐποχετεύεσθαι, ἡγοῦνται.** Carried in Greek as printed.
- **0241A *Ergo mirantur simul essentiae omnium reliquarum caelestium essentiarum dispositiones*.** The doubled *essentiae … essentiarum* is printed so. Rendered "the essences, the dispositions of all the remaining heavenly essences", with no repair.
- **0241A *Propter, quod*.** The plate has no comma. A PROPOSED patch is filed, the coordinator's call. The English is unaffected. **Coordinator, 2026-12-08: DECLINED** (the comma's absence is recorded on the archive copy only).
- **0242A *Re enim saepissime pro rursum ponitur*.** Eriugena's note on *reductae*. The Latin forms are kept in italics: "For *re* is very often put for *rursum*".
- **0242B *quarum participatio … subsistentes fiunt*.** The lemma and Eriugena's two construals are rendered literally, because his closing note on ὧν μετουσία (nominative, or dative for ablative) depends on the case being visible.

## Chunks found clean at the plate

- **Clean at word level:** n147, n149, n151, n152, n153 and n155, that is, cols 221–222, 225–226, 229–234 and 237–238. Nothing diverges there except 0234A's missing § numeral, where the twin is right.
- **0023** carries one twin defect (0219C/D *tuam*).
- **0024** carries three (0223A point, 0224B *laxiarchiae*, 0227A *nquit*) and one proposed vowel (0227D).
- **0025** and **0026** are clean.
- **0027** carries one (0235A *peccanti*).
- **0028** carries one (0239B *essentia*) and one proposed comma (0241A).
- All are ours, and none is a claim against Floss or Migne.

## TERMS (stint F; GLOSSARY binds; ⚑ = new, or a choice that may clash)

| Latin | English | note |
|---|---|---|
| ierarchia, ierarchice | hierarchy, hierarchically | |
| taxiarchia | taxiarchy | |
| teletarchis, teletarchicus · ⚑ teletharchicus (0223A lemma) | teletarchis, teletarchic · teletharchic | Floss's spellings kept apart, as E did with *theletarchicus* |
| Seraphim, Cherubim, Throni | Seraphim, Cherubim, Thrones | ⚑ singular use kept as "a Seraphim", "one Cherubim": no *Seraph*/*Cherub* |
| Virtutes, Potestates, Dominationes, Principatus | Virtues, Powers, Dominations, Principalities | |
| virtus | power · Virtues (the order only) | ch. XI turns on the two |
| intellectus | intellect(s) | |
| eloquium | oracle | |
| theologus · theologia · theosophi | theologian · theology · theosophers | |
| dispositio · ordinatio · ornatus | disposition · ordering · adornment | |
| similitudo | likeness | |
| adunatio | unification | |
| manuductio | manuduction | |
| anagoge (pl. anagogas) | anagoge(s) | |
| reductio · reducere · reditus | reduction · lead back · return | |
| ⚑ pontificata | pontificated | Eriugena's "more unusual" rendering of *sanctificata* |
| ⚑ sublimare | sublimate | |
| ⚑ anteperfectus · superincognitissimus | anteperfect · most super-unknown | |
| ⚑ superconsummativus | superconsummative | |
| superprincipalis | superprincipal | E's term |
| ⚑ superponere · superordinatus · superfirmatus | superpose · superordinated · superfirmed | *superfirmed* is D's |
| supercollocare | superplace | D's term |
| corrationabiliter | co-reasonably | E's term |
| ⚑ superapparitio | super-appearing | |
| ⚑ distributivus | distributive | |
| ⚑ praeoperatrix, praeoperative, praeoperari | pre-operating, pre-operatively | |
| ⚑ manifestativus · manifestivus | manifestative · manifestive | both printed, kept apart |
| manifestator | manifester | |
| ⚑ sessivus · susceptorius (Dei) | sessive · God-receptive | |
| ⚑ univocatio | univocation | gloss *divino nomine* |
| ⚑ cognominatio · nominatio | cognomination · nomination | |
| ⚑ aequivocus, aequivocatione | equivocal, by equivocation | |
| ⚑ restitutorius | restoring | |
| ⚑ viritim | man by man | B\*'s margin glosses it *singillatim* |
| ⚑ potestativus · providus | potestative · provident | *potestativus* as D |
| conditus · natura condita | founded · founded nature | E's rule |
| substitutus / substituere | established / establish | |
| summus sacerdos | high priest | |
| *expressius transfertur* · *proprie transfertur* | as it is translated more expressly · as it is properly translated | GLOSSARY / parallel |
| *Ordo dictionum* · *Ordo simul et sensus* · *Ordo et sensus* | The order of the words · The order and the sense together · The order and the sense | |
| *hoc est* · *id est* · *videlicet* · *scilicet* | that is, | GLOSSARY |
| *Ac si diceret* · *Ac si aperte diceret* · *Tanquam (si) diceret* | As if he said: · As if he openly said: · As though he said: | |
| *Sequitur* · *subauditur* / *subaudiatur* · *A superioribus subauditur* | There follows: · it is to be understood: · From the preceding it is to be understood: | |
| *subaudis* | so that thou understandest | as E's *ut subaudias* |
| Floss: *om.* · *add. ex conj.* · *addidi ex conj.* · *add. ex vers. et text. graec.* · *Exspectes* | is omitted · added by conjecture · I have added it by conjecture · added from the version and the Greek text · One would expect | |
