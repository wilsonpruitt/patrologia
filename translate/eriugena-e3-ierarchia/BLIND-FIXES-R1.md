# BLIND FIXES: E3, Eriugena, *Expositiones super Ierarchiam caelestem* (9180), fixer 1 on blind read R1, 2026-12-08

Report: `data/briefs/E3-BLIND-READ-R1.md` (chunks 0000–0011, PL 122.125C–169B, 53 findings). Applied to `src/english/9180/0000–0011.md` only. I checked each finding against `src/latin/9180/` before deciding. Binding: `translation-style.md` Patterns 6, 7/7a, 17, 18, E1–E13; `GLOSSARY.md`; coordinator rulings `FIX-RULINGS.md` 1–7. Decisions are APPLY / MODIFIED / REJECT.

Nothing outside the text was touched. Frontmatter, ⟦p⟧/⟦s⟧ stamps and [col] anchors are byte-identical to the backup (checked by extraction and diff). No sentence boundary moved, so `align-sentences` was not run. Backup: `/private/tmp/claude-501/s/958591025633/scratchpad/e3fix1/`. `cruces.md` and `GLOSSARY.md` were not edited; their lines are below.

## Findings

### 0001
- **F1** 0127B, 0129C (and 0130A, 0130B ×2 in 0002) *datum / data* → **APPLY**. The lemma is now "*Every best thing given,*" and *data* is "things given" at 0129C ("the other things given and gifts"), 0130A ("his best things given"), 0130B ("through the things given of nature") and 0130B s3 ("the divine things given and gifts"). The GLOSSARY row (*datum* "thing given") names this passage, and the sentence's argument is that *datum* and *donum* differ. Pattern 7a″ applies: the lemma had been conformed to the familiar Jas 1:17. POLARITY: none.
- **F2** 0127B *vel ut expressius … transferatur* → **APPLY**: "as it might be translated more expressly" (GLOSSARY *velut expressius transfertur*). POLARITY: none.
- **F3** 0127A *in ea, quae praevisa sunt, facienda procedit* → **APPLY**: "into the things that are foreseen as to be made". *facienda* is a neuter plural gerundive agreeing with *ea*, not a purpose clause. POLARITY: none.
- **F4** 0128A–0129A (×6 in 0001) and 0169A (0011) *condere / conditus* → **APPLY**: "founded" at every site ("the founded universe", "was founded by the Father", "founded lights" ×2, "the light, founded in wisdom", "light founded by the Father of lights", 0169A "founded nature"). The GLOSSARY ⚑ row and ruling 5 require it, and *substitutio* "establishment" sits in the same paragraph. A sweep confirms no other *condere* in 0001–0011 still reads "established" or "created". POLARITY: none.
- **F5** 0129B *ex intimis naturae ordinibus* → **APPLY**: "from the inmost orders of nature". POLARITY: none.
- **F6** 0128C *condita lumina … oportet praedicari* → **MODIFIED**. The quotation marks (Pattern 6) are dropped. The construction is also fixed: *condita* is accusative neuter plural with *lumina* (an ablative would be *conditis*), so it does not qualify *intellectualibus*. Now: "it is of the intellectual and rational things that founded lights, from the Father of lights through the begotten light and through the proceeding light, ought to be predicated". POLARITY: none.

### 0002
- **F7** 0130A *praefata theologica, theoriam orsus est* → **APPLY**: "began from the aforesaid theological [sentence] his *theoria*". *praefata theologica* is ablative feminine singular, and the noun has to be supplied. POLARITY: none.
- **F8** 0130C *Qua autem ratione πατροκίνητος, id est, pater motus a Graecis dicatur* → **MODIFIED**. The Latin has no expressed subject, and πατροκίνητος itself can be the subject of *dicatur*. That is the most literal construal and it leaves the referent open: "But by what reason πατροκίνητος, that is, the Father moved, is said by the Greeks is not unfittingly asked." I preferred this to the reader's "it". POLARITY: none.
- **F9** 0131B *quod est adverbialiter optime, dative, affatim* → **MODIFIED**: "which is adverbially excellently, givingly, abundantly, or well and largely". "good-" (the Greek ἀγαθο- read into *dative*) is gone, and so are the quotation marks we had supplied. I also set the other mention in the same sentence, *illuminationis … ponentes*, as an italic mention (*of illumination*) instead of in quotation marks (Pattern 6; E1 F5 precedent). POLARITY: none.
- **F10** *apparitio* 0131B, 0132C, 0135C, 0147A → **APPLY**: "appearance(s)" at all four (GLOSSARY ⚑). Sweep: no other *apparitio* in range. POLARITY: none.
- **F11** 0131A *coeessentialem* → **REJECT**. This is already E12 and already logged (cruces 0131A). No change. POLARITY: none.

### 0003
- **F12** 0132C *aliquando ei pura* → **REJECT**. The literal rendering is right under Pattern 7, and the crux exists (cruces 0132C). POLARITY: none.
- **F13** 0133D *quamvis virtute verborum longius* → **APPLY**: "although farther off in the force of the words". "longer" contradicted the sentence: the short rendering is not the longer one. POLARITY: none.
- **F14** 0134A *pro θεαρχικῷ Patre* → **APPLY**: "for θεαρχικῷ Father". The Greek stays and his Latin is rendered (E3). Crux update below. POLARITY: none.
- **F15** 0135C *ut comprehensibilis nobis esset, qui aliter comprehendi non potest* → **APPLY**: "and that he who otherwise cannot be comprehended might be comprehensible to us, prepared a certain mode of appearance". *qui* (masculine singular) is the subject of *esset*, the ray, and not "us". POLARITY: **fixed**. The printed *non* now governs the ray, as the construction requires; no negation was added or removed.
- **F16** 0133B, 0133C `[nt:]` readings → **APPLY**. Floss's readings are now kept in Latin with an English gloss: "perhaps one should read: *ex divino Patre procedentem claritatem* ("the clarity proceeding from the divine Father")"; "in place of *Filii per generationem* ("of the Son through generation") AB simply give *deitas*, which lacks sense". With *deitas* turned into English, "which lacks sense" could not be followed. POLARITY: none.
- **F17** 0133B *obtutibus* / *contuitu*; *vacillantis* / *non titubantibus* → **MODIFIED**. *obtutibus* is now "beholdings", so that *contuitus* keeps "gaze" alone (GLOSSARY). The same word in 0009 (0159C *humanis obtutibus*) was changed to match. *non titubantibus* is now "unfaltering", which leaves "wavering" to *vacillare*, and the negation stays. GLOSSARY proposals below. POLARITY: unchanged (the negative prefix stands for the printed *non*, as before).

### 0004
- **F18** 0137A `[nt:]` for `[vl: 3+]` → **APPLY**. It is moved after "τελετάρχη", where the Latin key sits. POLARITY: none.
- **F19** 0137C *τελετή autem a Graecis dicitur hostia purgativa omnium peccatorum* → **APPLY**: "now τελετή is called by the Greeks the purgative sacrifice of all sins". POLARITY: none.
- **F20** 0137C `[nt:]` for `[vl: 11+]` → **MODIFIED**: "[nt: C has which is *theletarchis*. B* writes in the margin *the Father is called theletarcis*.]". The Latin *quod est* no longer stands in the English. The reader's full lead formula is not taken. Per GLOSSARY, inside a longer Floss note the sigla stay as printed ("B* writes in the margin"). POLARITY: none.
- **F21** 0138D *nec propter se ipsas factas, nec propter se ipsas appetendas seu nobis promulgatas* → **APPLY**: "were neither made for their own sake, nor to be desired, or promulgated to us, for their own sake". POLARITY: the two printed negations are still two ("neither … nor"), and their scope now follows the Latin members.
- **F22** 0139A *a superioribus subditur: arbitrans* → **MODIFIED**: "it is supplied from the preceding: reckoning". *subditur* is not *subauditur*. The English formula matches the peers' rendering of the same verb at a later chunk ("it is supplied from the preceding:"). See the *a superioribus* sweep below. POLARITY: none.
- **F23** 0139B *dividicationis*, 0140A *diciplinarum* → **REJECT**. Both are logged in cruces, which say what is rendered. POLARITY: none.
- **F24** 0140A lemma *Et adunati ad divina et ordinati habitus earum, quae hic sunt, dispositionum ordines* → **MODIFIED**. I used the reader's Latin-order option, which needs no bracket: "*And of the habit made one to divine things and ordered, the orders of the dispositions which are here.*" *earum* goes with *dispositionum*, and *habitus* is genitive. *adunatus* is "made one" per GLOSSARY ruling 5, not the reader's "united". The gloss at 0140A–B was conformed to match ("images of the made-one and ordered spiritual habit"). POLARITY: none.
- **F25** 0140B lemma *Et Jesu participationis ipsam divinissimae eucharistiae assumptionem* → **MODIFIED**. I used Latin order, which shows the genitive without a supplied "[an image]": "*And of the participation of Jesus* [nt: …] *the very taking of the most divine eucharist.*" The `[nt:]` for `[vl: 22+]` now sits after "Jesus", at its key. POLARITY: none.
- **F26** 0140B *conficiunt ex sensibili materia … confectam* → **APPLY**: "make … from the sensible matter", "made and sanctified". 0139B *conficiuntur* (chrism, incense) stays "performed". POLARITY: none.
- **F27** 0140D *volunt asserere* (text and Floss's NOTA quoting it) → **APPLY**: "who wish to assert", at both places. POLARITY: none.
- **F28** 0141A `[fn: a]` *Quare quum omnino in Paschasianos hoc loco invehatur* → **APPLY**: "although". *quum* + subjunctive is concessive here (ruling 7: render Floss exactly). POLARITY: none.
- **F29** 0141B *conrationobilem* → **REJECT**. E12, and already logged. POLARITY: none.

### 0005
- (R1 note, unnumbered) 0142B `[nt:]` for `[vl: 27+]` *Qualiter deificatur* → **APPLY**: "*How it is deified.*" The Latin supplies no person, and "one" added one. Not counted among the 53.

### 0006
- **F30** 0145B lemma *Et rotas quasdam igneas super caelum imaginemus* → **APPLY** (reader's first option): "*And imagine certain fiery wheels above heaven, …*". *imaginemus* continues the *ut non … existimemus* clause of 0144C, and Eriugena says so three times (*Et ut non imaginemus …*). "let us imagine" had turned it into a positive jussive. The English now carries the bare verb on from the previous lemma's "that we too may not … suppose". No negation is supplied, because the page prints none here. Crux line below. POLARITY: **fixed** (construction; no negation added or removed).
- **F31** 0144A *subaudis a superioribus: oportet* → **MODIFIED**: "thou understandest from the preceding: it is needful." *subaudis* follows GLOSSARY and ruling 2. *a superioribus* follows the GLOSSARY formula (see sweep). POLARITY: none.
- **F32** 0146C *ita theologica veluti quaedam poetria* → **APPLY**: "so the theological [art], like a kind of poetry". This is the adjective, set against *ars poetica*. POLARITY: none.

### 0007
- **F33** 0150A–B *ut tu falso, quicunque es, prophetizas. Reprehendis* → **APPLY**: "as thou, whoever thou art, falsely prophesiest. Thou reprovest the visions" (Pattern 17, E8, ruling 2). POLARITY: none.
- **F34** 0146D–0150A merged stamp groups → **REJECT** (no hand edit). Ruling 6 says the coordinator re-runs `align-sentences --write` for the whole work. My edits changed no sentence boundary. POLARITY: none.
- **F35** 0149C *pro quo transtulimus laudem oratione* → **MODIFIED** (ruling 4, Pattern 18): "for which we have translated *praise by oration* [cj: *laudem*; read *laudum*, "oration of praises"]". *laudem* is a real word. The internal control is his own lemma two lines up (*laudum oratione*), and the next clause (*laudum oratio*). The printed word now has its English, and the emendation is announced. The quotation marks became an italic mention (Pattern 6). Crux update below. POLARITY: none.
- **F36** 0150C `[nt:]` for `[vl: 25+]`, *pro io* → **APPLY**: "Codex B has *contemplatio-nest*; in place of *io*, (*u*? *a*?) had been written above; …". POLARITY: none.
- **F37** 0147C *non sanctos … verum etiam* → **REJECT**. This is Pattern 7 literal, and the crux exists. POLARITY: carried as printed, unchanged.

### 0008
- **F38** 0152B lemma *dehonestari dicens referri sit turpes formationes deiformibus et sanctissimis dispositionibus* → **MODIFIED** (ruling 4, Pattern 18, 7a′). The English had read *si* silently ("when"). It now renders the printed words as closely as they allow and marks the conjecture against the gloss's own control (*si eis turpes tales formationes … referantur*, 0152C): "saying that [they] are dishonoured, to be referred is [cj: *sit*; read *si*, "if"] foul formations to the deiform and most holy dispositions". "[they]" is bracketed because *dehonestari* has no expressed subject. Crux update below. POLARITY: none.
- **F39** 0153B *paradigmata* → **APPLY**: "paradigms". POLARITY: none.
- **F40** 0154A *divinam similitudinem ipsius* → **APPLY**: "its divine likeness" (the Deity is "it" in the lemmata on either side). POLARITY: the printed *non attingunt* is unchanged.

### 0009
- **F41** 0157B lemma *Quia vero et nostrum animum reducunt magis dissimiles, velut significantius transfertur obscurae, similitudines, non aestimo quemquam bene sapientum contradicere* → **MODIFIED**: "*But because dissimilar,* as it is translated more significantly, obscure, *likenesses also lead back our mind more*, *I do not think that anyone of those who are rightly wise would contradict.*" *magis* goes with the verb (his gloss, 0157B), and *bene* is restored. *et* is kept as "also", which the reader's version dropped. The formula follows the GLOSSARY shape, and the quotation marks we had supplied are dropped (Pattern 6). POLARITY: *non aestimo* is unchanged.
- **F42** 0156D *velut expresse transfertur postremae* → **MODIFIED**: "as it is translated expressly, last,". The formula is no longer reversed. *expresse* is the positive degree, so not "more expressly". No quotation marks, which matches the other formula sites in range. POLARITY: none.
- **F43** 0157C *viros luculentos* → **APPLY**: "brilliant men" (GLOSSARY ⚑). POLARITY: none.
- **F44** 0158D *quae pars animus seu intellectus a sapientibus nominatur* → **APPLY**: "which part is named mind or intellect by the wise". POLARITY: none.
- **F45** 0156C *aquila humana vultu* → **APPLY** (cruces only). The English already has "a human face" (E12, one letter), and the required crux was missing. The line is given below. POLARITY: none.

### 0010
- **F46** 0160B, 0164A lemma *reformare* → **APPLY**: "to re-form" at both (GLOSSARY ruling 5). Eriugena's note on *re* (0164B) has to be visible. POLARITY: 0164A *non dissonas* is unchanged.
- **F47** 0160D *mitis enim leo leo non est* → **APPLY**: "a meek lion is not a lion" (GLOSSARY ⚑ *mitis · immitis*). POLARITY: *non est* is unchanged.
- **F48** 0164A *et eisdem non similiter, … proprietatibus definitis* → **APPLY**: "and the same [taken] not similarly, but the properties both of intellectual and of sensible things being defined compactly and beautifully." This is an ablative absolute, per his gloss. POLARITY: *non similiter* is kept.
- **F49** 0162B lemma *formicam* → **MODIFIED** (ruling 4, Pattern 18). The printed word is now rendered and the conjecture announced: "the invisible and ant* [cj: *formicam*; read *formificam*, "form-making"] *beauty". The italic is closed and reopened around the marker. Eriugena's gloss (*ex qua omnis forma et pulchritudo facta est*, 0162C) is the sense control the crux already cites. Carrying the Latin unmarked inside an italic lemma made it invisible. Crux update below. POLARITY: none.
- **F50** → **MODIFIED** (three parts). (a) The `[nt:]` for `[vl: 1+]` is moved into the lemma after "rationality" (s7), where the Latin key is. **APPLY.** (b) 0161B *severa et inflexibilis in amore caelestium virtutum incommutabilisque possessio* → "the severe, and inflexible in the love of the heavenly powers, and unchangeable possession". **APPLY.** (c) 0161B *primaque bona, summoque bono proxima* → "image the goods both first and nearest to the highest good". This is one group, with *-que … -que* as "both … and". I worded it differently from the reader's apposition. POLARITY: none.

### 0011
- **F51** 0168A *iniquas potestates* → **APPLY**: "the wicked authorities" (GLOSSARY *potestas*). POLARITY: none.
- **F52** 0166D *pantheris* / 0168A *pantheri* → **REJECT**. No change: the reader flags only that both are deliberate, and both are logged. POLARITY: none.

### Across the range
- **F53** *videlicet / scilicet* "namely" → **MODIFIED**. This is ruling 1, applied by sweep (counts below), with one exception kept. At 0150D *causam esse, nostram videlicet proportionem* the English needs "namely" to construe: "the one and single cause … is, namely, our proportion". "is, that is, our proportion" reads as if "that is" glossed the copula. POLARITY: none.

## Tally

53 findings. **APPLY 30 · MODIFIED 16 · REJECT 7.**
- APPLY: F1, F2, F3, F4, F5, F7, F10, F13, F14, F15, F16, F18, F19, F21, F26, F27, F28, F30, F32, F33, F36, F39, F40, F43, F44, F45, F46, F47, F48, F51.
- MODIFIED: F6, F8, F9, F17, F20, F22, F24, F25, F31, F35, F38, F41, F42, F49, F50, F53.
- REJECT: F11, F12, F23, F29, F34, F37, F52.
- Plus the 0005 note: APPLY.

**POLARITY:** 2 sites fixed, both on the Latin construction alone. **F15** 0135C: *qui … non potest* had been put on "us", and the printed *non* now governs the ray. **F30** 0145B: *imaginemus*, continuing an *ut non* clause, had been made a positive "let us imagine". It is now the bare continuing verb, with no negation supplied. No negation was added or removed anywhere. F21, F40, F41, F46, F47 and F48 touch sentences that carry negations, and each keeps its printed negation in the same scope. F17's "unfaltering" keeps the printed *non*.

## Sweeps

- **Ruling 1 (*videlicet / scilicet* → "that is,"):** **34 sites converted**. By chunk: 0001 1, 0002 3, 0003 3, 0004 2 (1 text, 1 in B*'s `[nt:]` at 0138A), 0006 2, 0007 6, 0009 4, 0010 7, 0011 6. One of the 0006 sites was a dropped *videlicet* (0146B *quae videlicet ingeniose …*), now carried as "which, that is, is formed". **1 exception kept as "namely"** (0150D, reason above). No "namely" remains in 0000–0011 except that one. `[vl:]` 16 at 0168 (*de naturis scilicet*) is Latin-only and has no English.
- **Ruling 2 (second-person singular):** every *tu*-form, 2sg verb and 2sg imperative in 0000–0011 was checked by grepping the Latin for pronouns and 2sg endings. **3 sentences fixed, 5 tokens:** 0144A "thou understandest", 0150A "thou … thou art … prophesiest", 0150B "Thou reprovest". Already correct: 0127C "thou mayest", 0129A "to thee" (Mt 11:25), 0129B "thou askest … thee", 0130C "thou askest", "dost thou prove", 0130D "to thee", 0135C "thou askest", 0139B–C "thou understandest" ×2, 0161B "Dost thou see". *ne mireris / ne existimes* ("do not marvel / reckon") and the imperatives (*intuere* "look", *audi* "hear", *subaudi* "understand:") carry no pronoun, so English shows no number there.
- **Ruling 5 (GLOSSARY wins):** **31 sites changed.**
  - *datum/data* "thing(s) given": 5
  - *transferatur* "translated": 1
  - *condere* "founded": 7
  - *apparitio* "appearance": 4
  - *luculentus* "brilliant": 1
  - *reformare* "re-form": 2
  - *mitis* "meek": 1
  - *potestas* "authority": 1
  - *adunatus* "made one": 2 (0140A lemma and 0140A–B gloss)
  - *coadunavit* "co-unified": 1 (0167C, was "united")
  - *subaudis* "thou understandest": 1
  - *paradigma* "paradigms": 1
  - *a superioribus* "from the preceding" (GLOSSARY formula row): 4 (0139A, 0139B, 0144A, 0145C)

  Checked clean in range: *similitudo* likeness (no "similitude"), *dissimilitudo* dissimilitude, *species*, *claritas*, *eloquia* oracles, *hostia* sacrifice, *substitutio* establishment, *deiformis*, *symbolum*, *absolutus*, *animus/anima* mind/soul, *theoria* italic, *manuductio*. The orders appear only as literal objects in range (*thronos materiales* "material thrones", 0145B–C; *principatus angelorum* 0149D, the lemma's "flying principality of angels"), not as order names, so they stay lower case.
- **Ruling 7 (Floss `[nt:]` exact):** all 48 `[nt:]` in 0001–0011 were compared with their `[vl: n+]` / `[fn:]`. **1 sweep fix:** 0141A `[fn: a]` "J. Scotus" → "John Scotus" (GLOSSARY). The finding-driven content fixes F16, F20, F27, F28, F36 and the placement fixes F18, F25, F50a are counted above. There are no nested brackets in any marker.

## Checks

`node scripts/verify-english.mjs 9180`: **verify OK: 35 chunks, columns/notes/sections aligned, no duplicate paragraphs.** Two warnings: "question marks 1 EN vs 0 LA" in 0007 and 0009. Both predate my edits: the backup has the same `?` counts (0007: 5/5, 0009: 1/1), and no edit added or removed a question mark. The `[cj:]` markers (0149C, 0152B, 0162B) pass verify's printed-word check. No errors in any chunk, mine or others'.

## CRUCES additions

Column first, then text. Replace or extend the named existing lines.

- **0127B (replace the "Throughout, *datio / donatio / datum / donum*" standing line).** *datio* "giving", *donatio / donum* "gift", *datum* "thing given" (pl. "things given"), with no exception. The lemma is "*Every best thing given*". It had been "gift", conformed to the familiar Jas 1:17 (7a″), in the very sentence whose argument is that *datum* and *donum* differ. *data* is "things given" at 0129C, 0130A, 0130B ×2 (blind fix R1 F1).
- **0128C.** *condita lumina … oportet praedicari*: *condita* agrees with *lumina* (accusative neuter plural), not with *intellectualibus*. Rendered "that founded lights … ought to be predicated" of the intellectual and rational things. No quotation marks, because the page prints none (R1 F4, F6).
- **0128A–0129A, 0169A (standing).** *condere / conditus* "found / founded" (GLOSSARY ⚑), kept apart from *substitutio* "establishment" in the same paragraph (R1 F4).
- **0129A (amend the *scilicet Patrem* line).** Now "that is, the Father" (ruling 1).
- **0130C.** *Qua autem ratione πατροκίνητος, id est, pater motus a Graecis dicatur*: no subject is expressed. πατροκίνητος is taken as the subject of *dicatur* ("by what reason πατροκίνητος … is said by the Greeks"). That leaves open whether the Father or the procession is meant, as the Latin does (R1 F8).
- **0133B, 0133C.** Floss's readings are kept in Latin inside the `[nt:]`, with an English gloss (*ex divino Patre procedentem claritatem*; *Filii per generationem* / *deitas*). Translated, "which lacks sense" has nothing to refer to (R1 F16).
- **0133B, 0159C.** *obtutus* "beholding(s)", kept apart from *contuitus* "gaze". *non titubantibus* "unfaltering", kept apart from *vacillantis* "wavering" (R1 F17).
- **0134A (replace "Carried as is").** *θεαρχικῷ Patre*: the Greek adjective is kept in Greek and his Latin noun rendered: "θεαρχικῷ Father" (E3; R1 F14).
- **0135C.** *ut comprehensibilis nobis esset, qui aliter comprehendi non potest*: *qui* is the ray, the subject of *esset*, and not *nobis*. The negation stays on the ray (R1 F15, polarity).
- **0139A.** *a superioribus subditur* is "it is supplied from the preceding:". *subditur* is not *subauditur* (R1 F22).
- **0140A.** Lemma *Et adunati ad divina et ordinati habitus earum, quae hic sunt, dispositionum ordines*: *earum* goes with *dispositionum*, and *habitus* is genitive under the understood *imagines* (gloss: *ordines dispositionum … imagines esse … habitudinis*). Rendered in Latin order: "And of the habit made one to divine things and ordered, the orders of the dispositions which are here" (R1 F24).
- **0140B.** Lemma *Et Jesu participationis ipsam divinissimae eucharistiae assumptionem*: Latin order keeps the genitive visible ("And of the participation of Jesus the very taking …"). His gloss reads it as [an image] of the participation (R1 F25).
- **0141A.** Floss NOTA a, *quum … invehatur*, is concessive: "although in this place he inveighs …" (R1 F28).
- **0144A (replace the existing line).** *subaudis a superioribus: oportet* → "thou understandest from the preceding: it is needful" (GLOSSARY; ruling 2).
- **0145B (new).** Lemma *Et rotas quasdam igneas super caelum imaginemus*: *imaginemus* continues the *ut non … existimemus* clause of 0144C, and Eriugena makes it explicit three times (*Et ut non imaginemus …*, 0145C). Rendered "And imagine …", carrying the verb on from "that we too may not … suppose". It had been "let us imagine", which made it a positive jussive. **No negation is supplied, because none is printed here** (R1 F30, polarity).
- **0146C.** *ita theologica veluti quaedam poetria*: the adjective, set against *ars poetica*, so "the theological [art]" (R1 F32).
- **0149C (replace the existing line, which quoted the lemma's form).** The page prints *pro quo transtulimus **laudem** oratione* (accusative singular, a real word), while his lemma two lines up, and the next clause, have *laudum*. Pattern 18 (ruling 4): "*praise by oration* [cj: *laudem*; read *laudum*, "oration of praises"]" (R1 F35).
- **0150D.** *causam esse, nostram videlicet proportionem*: "namely" is kept, the one exception to ruling 1 in 0000–0011. "is, that is, our proportion" would read as a gloss on the copula (R1 F53).
- **0152B (replace "flagged for a human").** Lemma *dehonestari dicens referri sit turpes formationes …*: *sit* is a real word and the clause does not construe. The English is no longer silently *si* ("when"). It is rendered as printed with Pattern 18: "saying that [they] are dishonoured, to be referred is [cj: *sit*; read *si*, "if"] foul formations to the deiform and most holy dispositions". The internal control is the gloss's *si eis turpes tales formationes … referantur* (0152C) (R1 F38; ruling 4).
- **0156C (new).** *de aquila humana vultu configurata*: *humana* does not agree with *vultu*. One letter from *humano*, the only word the phrase can be, so E12 applies: "with a human face", no marker (R1 F45).
- **0156D (amend the *postremae* line).** The formula is rendered in its own shape, "as it is translated expressly, last,". The old English made "last" the word being translated (R1 F42).
- **0157B.** Lemma *reducunt magis dissimiles … similitudines*: *magis* goes with *reducunt*, per his gloss (*dissimiles … similitudines magis quam similes … animum nostrum reducere*), and *bene sapientum* is "rightly wise". *velut significantius transfertur* "as it is translated more significantly" (R1 F41).
- **0161B.** *severa et inflexibilis in amore caelestium virtutum incommutabilisque possessio*: the genitive goes with *amore* (R1 F50b). *primaque bona, summoque bono proxima*: one group, "the goods both first and nearest to the highest good" (R1 F50c).
- **0162B (replace "carried untranslated").** *formicam* is a real word ("ant"). Pattern 18 (ruling 4): "the invisible and ant [cj: *formicam*; read *formificam*, "form-making"] beauty". The sense control is his gloss *ex qua omnis forma et pulchritudo facta est* (0162C). Floss prints no VL at the word (R1 F49).
- **0164A.** *et eisdem non similiter, … proprietatibus definitis*: an ablative absolute ("the properties … being defined"), per his gloss *eisdem similitudinibus non eodem modo consideratis … proprietas definitur* (R1 F48).
- **0160B, 0164A (standing).** Lemma *reformare* "to re-form". Eriugena's note at 0164B (*maxime hae tres: re, et, ad*) has to have its *re* visible (R1 F46).

## GLOSSARY proposals

| Latin | English | test / note | source |
|---|---|---|---|
| obtutus | **beholding(s)** | kept apart from *contuitus* "gaze", *intuitus* "look", *respectus* "regard", *aspectus* "aspect" (0133B, 0159C) | R1 F17 |
| vacillare · titubare | waver · falter | 0133B *vacillantis*; 0133D *non titubantibus* "unfaltering" | R1 F17 |
| *a superioribus* in every formula (*subauditur, subaudis, subditur, aperitur intellectus*) | **from the preceding** | extend row 173 to the formula's other verbs. 0000–0011 had "from above" / "from what is above" and now conform | R1 F22, F31 |
| *a superioribus subditur* | it is supplied from the preceding: | *subditur* ≠ *subauditur* (0139A); matches the peers' rendering later in the work | R1 F22 |
| coadunare | co-unify | pairs with *coadunatio* "co-unification" (0167C) | sweep |
| paradigma | paradigm | 0129B, 0153B, 0167A | R1 F39 |
| intimus | inmost | 0128B, 0129B, 0143B, 0169A | R1 F5 |
| *velut significantius transfertur* · *velut expresse transfertur* | as it is translated more significantly · as it is translated expressly | the shape of row 125, by degree of the adverb | R1 F41, F42 |
| conficere (the eucharist, *ex materia*) | make | 0140B. *conficiuntur* of chrism/incense (0139B) stays "performed" | R1 F26 |
| *videlicet / scilicet* (row 120) | that is, | note the one construal exception: "namely" where it follows a copula and names the predicate (0150D) | ruling 1 |
