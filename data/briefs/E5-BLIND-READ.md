# E5 blind read (9182 Eriugena, *Homilia in prologum S. Evangelii secundum Joannem*, *Vox spiritualis*, PL 122.283B–296D, chunks 0000–0003)

Blind reader, 2026-12-08. Binding: `translation-style.md` Eriugena E1–E13, Patterns 7/7a, 17, 18; vocabulary of the live
John commentary (`src/english/9176/cruces.md` standing decisions) and the term rulings of `translate/eriugena-e3-ierarchia/GLOSSARY.md`.
Every sentence of `src/latin/9182/000N.md` was read against `src/english/9182/000N.md`, with Floss's `[vl:]` (Latin-only),
the one `[fn:]`/`[nt:]` pair (NOTA a, 0283C) and the `[vl: 1+]` vl-prose/`[nt:]` pair (0294C). All findings below were written
before I opened `src/english/9182/cruces.md`; the "In cruces" lines were filled in afterwards. I did not open RUN.md.
`data/plate-reads.json` (works.9182: every leaf n178–n184 read `full`) was consulted for the 0294A and 0285A questions.

Classes: **err** = the English departs from the Latin (sense, construction or polarity). **weak** = defensible, but loses a
construction or a fixed-vocabulary word, or reads otherwise than the Latin. **note** = for the adjudicator; low stakes, or a crux to record.

**Counts: err 6 · weak 24 · note 20** (50 findings).

## The one paragraph that aligns only at paragraph level

`data/sentence-align/9182.tsv` row **9182.2.5** (chunk 0002 ¶5, 0292D–0293C, *Erat autem lux vera …*): 11 Latin sentences
against 14 English, worst z 2.26, so the aligner fell back to one merged stamp `⟦s1+…+s11⟧`. **Cause: 0293A *Et quid est
venientem in mundum? et quis est omnis homo …? et unde venit …? et in quem mundum venit?*** The plate sets the second,
third and fourth questions with lower-case *et*, so the Latin is one sentence; the English capitalised "And who … ? And
whence … ? And into …?", which the splitter counts as four. The three surplus English sentences push the length model
past threshold. Lower-casing "and" (as the plate prints, Pattern 8) gives 11:11 (F34). The other two fused stamps in the
work (0000 ¶5 `⟦s3+4⟧`, 0002 ¶1 `⟦s7+8⟧`) are ordinary 2:1 beads inside sentence-level rows: the splitter does not break
after an anchor or a `[var:]`.

## Findings

### 0000 (banner, 0283B–0287A)

**F1 · 0283B banner · weak**
- Latin: `JOANNIS SCOTI HOMILIA IN PROLOGUM S. EVANGELII SECUNDUM JOANNEM. (CAP. I, 1—14.)`
- English: `THE HOMILY OF JOHN SCOTTUS ON THE PROLOGUE OF THE HOLY GOSPEL ACCORDING TO JOHN. (Ch. 1:1–14.)`
- Problem: E7 keeps heads in their form (*CAP. I, 11-29* → *CHAP. I, 11-29*); "(Ch. 1:1–14.)" modernises it. "THE" is supplied; 9176's banner has no article ("COMMENTARY OF JOHN SCOTTUS …").
- Proposed: `HOMILY OF JOHN SCOTTUS ON THE PROLOGUE OF THE HOLY GOSPEL ACCORDING TO JOHN. (CHAP. I, 1–14.)`

**F2 · 0283B source block · note**
- Latin: `Ex cod. ms. bibliothecae Alenconiensis primus edidit M. Felix Ravaisson, … Paris, 1841, pag. 334 sq.; denuo excudit M. Saint-René Taillandier, … Strasb., 1843, pag. 299 sqq.`
- English: translated ("From a manuscript of the library of Alençon, first edited by M. Félix Ravaisson … p. 334 ff.; reprinted by … Strasbourg …").
- Problem: E13 says the title is translated and "the bibliographic citation [is] carried verbatim"; 9176 carries its source block verbatim (`Ex cod. ms. 81 bibl. Laudunensis …`). Here it is translated, and *Felix* gains an accent the plate does not print. Either carry verbatim (as 9176) or record the translated banner as a standing decision.

**F3 · 0283B ¶4 s3 · weak (vocabulary)**
- Latin: `clarissimae superaeque contemplationis obtutibus` — English: `with the gazes of most clear and supernal contemplation`
- Problem: GLOSSARY: *obtutus* "beholding(s)", kept apart from *contuitus* "gaze" (which this work uses at 0293A and 0296A).
- Proposed: `with the beholdings of most clear and supernal contemplation`

**F4 · 0283C ¶4 s5 · note**
- Latin: `ipsius principii et verbi, hoc est Patris et Filii` — English: `of that principle and of the Word`
- Problem: Floss prints lower-case *verbi*; the English capitalises. It names the Son (glossed *Filii*), so the capital is the corpus habit (*Verbum* → "the Word"). No change.

**F5 · 0284B ¶5 s6 · weak**
- Latin: `ea scilicet ratione, qua Petrus in forma actionis ac fidei ponitur` — English: `by that reasoning, namely, by which Peter is set …`
- Problem: GLOSSARY *scilicet* → "that is,"; *ratio* "reason". "reasoning" is a different noun.
- Proposed: `by that reason, that is, by which Peter is set in the form of action and faith`

**F6 · 0284B ¶5 s7 · weak**
- Latin: `alter saepe titubabat, quasi trepidae actionis symbolum` — English: `as the symbol of trembling action`
- Problem: *quasi* is "as it were"; "as the symbol" asserts what Eriugena hedges.
- Proposed: `as it were the symbol of trembling action`

**F7 · *species* rendered "forms" (six sites) · weak (vocabulary)**
- 0284B ¶5 s8 `puras … species virtutum` "the pure forms of the virtues"; 0285D ¶9 s3 `species rerum sensibilium coloresque` "the forms and colours"; 0289C (0001 ¶3 s10) `creaturae species` "the forms of the creature"; 0293B (0002 ¶5) `in species corporeas` "into corporeal forms"; 0294A (0003 ¶1 s14) `species namque visibilium` "the form of visible things". (0290A is F26.)
- Problem: GLOSSARY *species* (2) "species" everywhere except *per speciem* against *fides* ("sight", correctly at 0290B *ad speciem tendens*). "form" is *forma*, which the same sentences print (0289C *formas ac pulchritudines*; 0289A *formae omnium corporum*).
- Proposed: "species" at each site (`the pure species of the virtues`, `the species and colours of sensible things`, `the species of the creature`, `into corporeal species`, `the species of visible things`).

**F8 · *intimus* rendered "inward" (two sites) · weak (vocabulary)**
- 0284C ¶5 s9 `Intimae vero theoriae acies` "the edge of inward *theoria*"; 0284C ¶6 s4 `intima divinorum operum … secreta` "the inward secrets".
- Problem: GLOSSARY *intimus* "inmost", as this work already has it at 0283B *intimae theologiae* "inmost theology" and 0285C *intimae veritatis* "inmost truth". "inward" is *interior* (0283B *interior animus* "the inward mind", 0290A *interiorum* [oculorum]).
- Proposed: `the edge of inmost *theoria*`; `the inmost secrets of the divine works`.

**F9 · 0284D ¶6 s6 · note**
- Latin: `Petrus siquidem fidei symbolum, Joannes significat intellectum.` — English: `For Peter is the symbol of faith, John signifies understanding.`
- Problem: the first member is verbless; the verb may be gapped from *significat*. "is" is a fair supply. No change proposed.

**F10 · 0285A ¶6 s14 · err (construction: who is compared with whom)**
- Latin: `sed conferimus actioni contemplationem, purgando adhuc animo perfecte purgatum, ascendenti adhuc virtute ad incommutabilem habitum per venientem jam virtutem.`
- English: `… the mind perfectly purged with the mind still being purged, virtue still ascending with virtue already arriving at an unchangeable habit.`
- Problem: *conferre* + accusative + dative: the accusative is what is compared, the dative what it is compared with. The English keeps that order in the first two pairs (contemplation [acc] with action [dat]; the purged [acc] with the being-purged [dat]) and reverses it in the third: *virtutem* (acc) is the virtue already arriving, *ascendenti virtute* (dative sense) the one still ascending.
- Proposed: `… the mind perfectly purged with the mind still being purged, virtue already arriving with virtue still ascending to an unchangeable habit.` (with F11 for *per venientem*).

**F11 · 0285A ¶6 s14 · note (crux)**
- Latin: `per venientem [vl: 1 | Corr., R. *pervenientem*.] jam virtutem` — English: `virtue already arriving`
- Problem: the plate (n179, read `full`) and the twin print two words, *per venientem*, and Floss's note gives Ravaisson's *pervenientem*. The English renders *pervenientem*. Two real words construe otherwise ("through virtue now coming"), though the comparison then loses its third accusative. Pattern 7: the crux must name the printed division and say why the English reads it as one word (Floss's own note; the parallel with *purgatum*). If no crux exists, one is owed.

**F12 · 0285B ¶7 s1 (and 0296A, 0003 ¶5 s18) · weak + note**
- Latin: `Dei Verbum per se absolutum et infinitum in principio suo, hoc est, in Patre suo miratur` — English: `the Word of God, absolute and infinite in itself, in its principle, that is, in its Father`
- Problem: (a) *suo … suo* refers to the Word as person; "its Father" is odd English for the Son's Father. Proposed "in his principle, that is, in his Father" (same at 0296A `in principio suo apud Patrem suum` "in its principle with its Father" → "in his principle with his Father"). (b) note: the lemma *In principio* is "In the beginning" (E6, Douay echo) while Eriugena's gloss reads *principium* as the Father ("principle", 0287A *Dei ex Deo principio*, 0287B *Principium, ex quo omnia, Pater est*). The two Englishes hide that the gloss is on the lemma's word. A standing-decision line in the cruces should say so.

**F13 · 0285B ¶8 s1 · note (vocabulary)**
- Latin: `Spirituale igitur πετηνόν … citivolum, deividum` — English: `swift-flying, God-seeing`
- Problem: E3 GLOSSARY carries *deivida* as "the deivid (coinage kept)". Here it is an adjective, paired with 0283B *altividi volatilis* "the high-seeing bird". Record the choice; changing one without the other would break the pair.

**F14 · *ac si aperte diceret* (two sites) and the adverb order · weak (formula)**
- 0286B ¶9 s13 `ac si aperte diceret` "as if he said openly:"; 0292B (0002 ¶3 s5) `Ac si aperte diceret` "As if he said openly:".
- Problem: E2 / GLOSSARY: "As if he openly said:", the adverb before "said".
- Proposed: `as if he openly said:` / `As if he openly said:`

**F15 · 0286B ¶9 s11 · note**
- Latin: `Nam et positio ejus, id est *sum,*` — English: `that is *I am,*`
- Problem: the word is mentioned, not used (the grammarians' *positio* of *erat*); E3 practice keeps a mentioned word as printed. "*I am*" is defensible because "*was*" is used for *erat* in the same sentence. No change.

**F16 · 0286D ¶10 s1 · err (lemma vs the argument on the Greek)**
- Latin: `*Hoc erat in principio apud Deum,* ac si diceret: hoc Verbum, quod Deus est, … Sed significantius ex Graecorum exemplaribus … In eis enim οὗτος scribitur, id est, *hic* …`
- English: `*The same was in the beginning with God,*`
- Problem: E3: where the argument turns on the Greek against the Latin lemma, both renderings must stay distinct. The lemma's *Hoc* (neuter, "this", referred at once to *hoc Verbum*) is set against οὗτος / *hic* (masculine, "this one", referable to Θεός or λόγος). "The same" (Douay) hides the Latin side of the contrast; E6 says echo Douay only where the Latin matches it.
- Proposed: `*This was in the beginning with God,*`

**F17 · 0286D ¶10 s1 · note**
- Latin: `et non aliud quid erat in principio` — English: `and no other thing was in the beginning`
- Problem: the negation stands on *aliud quid* ("and it was not some other thing that was in the beginning"); the English keeps it there. No change.

### 0001 (0287A–0290A)

**F18 · 0287A ¶1 s4 · weak (vocabulary)**
- Latin: `ipsius ex Patre generatio ipsa est causarum omnium conditio` — English: `is itself the establishment of all causes`
- Problem: "establishment" is fixed for *substitutio* (GLOSSARY), which this work prints at 0293C *substitutio est et permansio* "the establishment and the abiding". Two Latin words, one English. This work renders *conditus / conditor* "founded / founder" (0289D, 0293D).
- Proposed: `the founding of all causes` (E3's row gives *conditio* "condition", which reads as "prerequisite" here; say so in the crux).

**F19 · 0287C ¶1 s18 · note**
- Latin: `non autem *pro*creatum, sed *con*creatum` — English: `not *fore*-created, but *co*-created`
- Problem: *pro-* is rendered "fore", a temporal reading of the prefix; the point (time not made before things, but with them) supports it. Record.

**F20 · 0287D ¶1 s27 · note ([var:] candidate)**
- Latin: `« Extra me nihil potestis facere »` — English: `« Outside me ye can do nothing »`
- Problem: Vulg. Jn 15:5 *sine me*; Eriugena's argument (s26–s30) is exactly *sine* against *extra*/χωρίς. Col. 0287 is read `full` (n180, left column). Pattern 14: the divergence changes the sense the passage argues for. Proposed `[var: Vulg. Jn 15:5 *sine me*, "without me"]`.

**F21 · 0288A ¶1 s30 · weak (Pattern 6/E2)**
- Latin: `potest putare sine ipsius consilio vel adjutorio` — English: `he can think "without his counsel or help,"`
- Problem: quotation marks supplied that the plate does not print.
- Proposed: `he can think: without his counsel or help; and …` — or simply drop the marks: `he can think without his counsel or help,`

**F22 · 0288C ¶2 s8 · note**
- Latin: `aliter in ipso sunt ea, quam ipse est` — English: `in another way those things are in him, than he himself is`
- Problem: literal, and odd (*quam* perhaps for *quae*). Crux owed if not present (plate-read says "cruces, not filed").

**F23 · 0289A ¶2 s14 · weak (vocabulary)**
- Latin: `Considera multiplicem et infinitam seminum virtutem` — English: `the manifold and infinite power of seeds`
- Problem: GLOSSARY *virtus* (2) "virtue" for "the native potency of a natural thing (the mustard seed's *virtus*)".
- Proposed: `the manifold and infinite virtue of seeds`

**F24 · 0289D ¶3 s14 · err (POLARITY: scope)**
- Latin: `Ut enim nullum bonum substantiale, ita nulla essentia praeter ipsum est vel substantia.`
- English: `For as there is no substantial good, so there is no essence or substance save him.`
- Problem: the first member has no verb of its own; *praeter ipsum est* is shared by both members ("as no substantial good [is] save him, so no essence … is save him"). The English gives the first member its own "there is" and leaves "save him" in the second, so it asserts flatly that **there is no substantial good**, the opposite of the passage (*quidquid est, ipse est*). The negation is carried but its scope is widened past the construction.
- Proposed: `For as no substantial good, so no essence or substance is save him.`

**F25 · 0290A ¶3 s19 · weak (vocabulary)**
- Latin: `non in phantasia` — English: `not in phantasm`
- Problem: GLOSSARY *phantasia* "phantasy", *phantasma* "phantasm". Proposed: `not in phantasy`.

**F48 · 0287A ¶1 s1, s3 · note**
- Lemma *Omnia per ipsum facta sunt* "All things were made **by** him" (Douay echo), while the gloss renders the same *per ipsum* "through him" (s3, s24). Defensible under the Scripture-echo licence. No change.

**F47 · 0289A ¶2 s12, 0289A s14, 0286A · note**
- *Conspicare* (0289A), *intuere* (0289A), *Intuere* (0286A) all "behold". GLOSSARY has *intuitus* "look". Low stakes; record.

### 0002 (0290A–0293C)

**F26 · 0290A ¶1 s5 · weak (vocabulary, a contrast lost)**
- Latin: `non exteriorum [oculorum], quibus sensibilium formae coloresque sentiuntur, sed interiorum, quibus intelligibilium species et pulchritudines discernuntur`
- English: `… by which the forms and colours of sensible things are perceived, … by which the forms and beauties of intelligible things are discerned`
- Problem: Eriugena sets *formae* (sensible) against *species* (intelligible); both are "forms" in the English, so the pairing disappears.
- Proposed: `by which the species and beauties of intelligible things are discerned`

**F27 · 0290B ¶1 s8 · weak (formula)**
- Latin: `Ac si evidenter diceret:` — English: `As if he said plainly:`
- Problem: "plainly" is the GLOSSARY's word for *plane*; *evidenter* is another adverb, and the adverb goes before "said".
- Proposed: `As if he evidently said:`

**F28 · 0291A ¶1 s18 · weak**
- Latin: `quia ego sum lux intelligibilis mundi, hoc est, rationalis et intellectualis naturae` — English: `because I am the intelligible light of the world, that is, of rational and intellectual nature`
- Problem: the gloss *rationalis et intellectualis naturae* (genitive adjective + noun) expounds *intelligibilis mundi* (genitive adjective + noun): the world that is rational nature is the intelligible world. Taking *intelligibilis* with *lux* breaks the parallel.
- Proposed: `because I am the light of the intelligible world, that is, of rational and intellectual nature`

**F29 · 0291C ¶2 s8 · weak**
- Latin: `caelique caelorum spiritualium secreta penetrans` — English: `the secrets of the spiritual heaven of heavens`
- Problem: *spiritualium* agrees with *caelorum*. Proposed: `the secrets of the heaven of spiritual heavens`.

**F30 · 0291D ¶2 s11 · weak (vocabulary)**
- Latin: `ab homine divinitate et humanitate coadunato et compacto` — English: `from the man joined in one and compacted of divinity and humanity`
- Problem: GLOSSARY *coadunare* "co-unify". Proposed: `from the man co-unified and compacted of divinity and humanity`.

**F31 · 0292B ¶2 s19 · weak (vocabulary)**
- Latin: `in spiritualem filietatem baptizatorem` — English: `the baptizer into spiritual sonship`
- Problem: GLOSSARY *filietas* "filiation". Proposed: `the baptizer into spiritual filiation`.

**F32 · 0292C ¶4 s1 · weak (lemma and formula)**
- Latin: `*Non erat ille lux, sed ut testimonium perhiberet de lumine;* a superioribus subaudi, et sic intellige: Non erat ille lux, sed missus est, ut testimonium perhiberet de lumine.`
- English: `*He was not the light, but was to give testimony of the light;* from the preceding understand: and understand thus: He was not the light, but was sent to give testimony of the light.`
- Problem: (a) the lemma is elliptical and the gloss exists to supply *missus est*; Douay's "but was to give" already supplies a verb, so the gloss seems to fix nothing (E6: echo Douay only where the Latin matches). (b) The plate has a comma after *subaudi*, not a colon (Pattern 8).
- Proposed: `*He was not the light, but to give testimony of the light;* from the preceding understand, and understand thus: He was not the light, but was sent to give testimony of the light.`

**F33 · 0292D ¶5 s1 · err (lemma conformed, 7a″)**
- Latin: `*Erat autem lux vera, quae illuminat omnem hominem venientem in mundum.*` — English: `… every man that cometh into this world.*`
- Problem: "this" is the Vulgate/Douay's *in hunc mundum*; the lemma prints *in mundum*, and the very next lines turn on it (*et in quem mundum venit?*, 0292D; the answer is the invisible world, 0293B). The English repeats the lemma at s4 and 0293B without "this".
- Proposed: `… which enlighteneth every man that cometh into the world.*`

**F34 · 0292D ¶5 s5 · weak (Pattern 8 capitals; the paragraph-level row)**
- Latin: `Et quid est *venientem in mundum?* et quis est omnis homo …? et unde venit in mundum? et in quem mundum venit?`
- English: `And what is *that cometh into the world?* And who is … ? And whence … ? And into what world …?`
- Problem: see the alignment section. Proposed: lower-case "and" after each "?".

**F35 · 0293A ¶5 s6 · weak (vocabulary)**
- Latin: `de quietudine silentis naturae in inquietudinem tumultuantis miseriae` — English: `from the quiet of silent nature into the unquiet of tumultuous misery`
- Problem: GLOSSARY *quietudo* "quietude". Proposed: `from the quietude of silent nature into the inquietude of tumultuous misery`.

**F36 · 0293A ¶5 s7 · weak**
- Latin: `Dic, quaeso, qualis lux erat spiritualis et vera procreatis in vita transitoria et falsa?`
- English: `what kind of light was the spiritual and true light to those procreated …?`
- Problem: "the … light" is a second subject the Latin does not have; *spiritualis et vera* describes *lux*. Proposed: `what kind of spiritual and true light was there for those procreated in a transitory and false life?`

**F37 · 0293A ¶5 s9 · err (POLARITY: intruded negation)**
- Latin: `Numquid regio umbrae mortis, … non immerito dicitur?` — English: `Is it not, not undeservedly, called the region of the shadow of death, …?`
- Problem: the Latin prints one negation (*non immerito*, a litotes). The English adds a second ("Is it **not**"), rendering *Numquid* as if it were *Nonne*. *Numquid* is the same particle the sentence before renders "Is this world …?". 7a: no negation appears that the Latin does not print.
- Proposed: `Is it, not undeservedly, called the region of the shadow of death, …?`

**F38 · 0293A ¶5 s9 · weak (vocabulary)**
- Latin: `ex veri luminis contuitu interiores oculos elimitans` — English: `shutting out the inward eyes from the beholding of the true light`
- Problem: GLOSSARY *contuitus* "gaze" (as 0296A *altissimo mentis contuitu* "the highest gaze"). Proposed: `from the gaze of the true light`.

### 0003 (0293C–0296D)

**F39 · 0293C ¶1 s5 · err (silent repair, 7a)**
- Latin: `Ut enim, qui loquitur, dum loquitur, desinit vox ejus esse, desinit et evanescit: sic caelestis Pater si Verbum suum loqui cessarit, …`
- English: `For as, when one who speaks ceases speaking, his voice ceases to be, ceases and vanishes, so if the heavenly Father should cease to speak his Word, …`
- Problem: *dum loquitur* is "while he speaks"; "ceases speaking" is not printed. The English supplies the condition the analogy seems to want (by the *si … cessarit* of the apodosis). The printed clause construes: the voice of one who speaks passes away even as he speaks. Render it and log the crux.
- Proposed: `For as, of one who speaks, while he speaks, his voice ceases to be, ceases and vanishes: so if the heavenly Father should cease to speak his Word, …` (the plate's colon after *evanescit*, Pattern 8).

**F40 · 0294A ¶1 s13 · note (the existing `[cj:]`, verdict)**
- Latin: `Secundus, qui praefato opponitur e diverso, quoniam absolute ex invisibilibus et corporalibus constituitur naturis.`
- English: `… constituted absolutely of invisible [cj: *invisibilibus*; read *visibilibus*, "visible"] and corporeal natures.`
- **Verdict: the conjecture is needed and is within Pattern 18.** (1) The printed word is real Latin, so Pattern 12 has nothing to wrap, and the plate (n183, read `full`) and the twin both print *invisibilibus*, so it is not our file. (2) The faithful English asserts something false about the passage's own scheme: the second world is defined as the contrary (*opponitur e diverso*) of the first, which is *solis invisibilibus et spiritualibus … substantiis*; the contrary of *invisibilibus et spiritualibus* is *visibilibus et corporalibus*, and "invisible and corporeal" opposes only one of the two terms. (3) Internal controls in the next sentence: this world is *the first step for those who wish to ascend through the senses*, and *species namque visibilium ad cognitionem invisibilium … attrahit animum*. (4) Class: a single word, with a negative prefix intruded, asserting the opposite of the author's definition. That is the ✅ word-substitution class (*Oro*/*Pro*, *praediceris*/*laudaris*) and close to the negation class. Form is correct (printed word first, in italics, *read*, short gloss). No change.

**F41 · 0294A ¶1 s15; 0294B; 0296C · weak (vocabulary)**
- 0294A `qui rationem medietatis habet` "which has the reason of a middle": GLOSSARY *medietas* "mediacy". Proposed `which has the reason of mediacy`.
- 0294B `in quo omnis creatura adunatur` "in whom every creature is united"; 0296C ¶5 s29 `in unitatem unius substantiae adunati sunt` "were united": GLOSSARY *adunare* "make one" (passive "be made one"). Proposed `is made one`, `were made one into the unity of one substance`.

**F42 · 0295B ¶4 s3 · note**
- Latin: `in confiliolitatem unigeniti Dei Filii` — English: `into the co-sonship`
- Problem: Eriugena's coinage (cf. *filietas* F31). By the GLOSSARY coinage rule a calque ("co-filiolity") is the pattern. Record; "co-sonship" is readable.

**F43 · 0295C ¶5 s1 · note**
- Latin: `*Et verbum caro factum est.*` (lower case) — English: `*And the Word was made flesh.*`
- Problem: the plate's lower case at this site (0286A prints *Verbum*). The capital is the corpus habit for the Son. No change.

**F44 · 0295D ¶5 s11 · note (E12)**
- Latin: `in monte tranformationis tempore` — English: `at the time of the transformation`
- Problem: *tranformationis* is a one-letter non-word with one possible reading. E12: sense plus crux, no marker. The plate-read records a crux; confirm.

**F45 · 0296D ¶5 s32 · note**
- Latin: `« In quo habitat plenitudo divinitatis corporaliter » ; plenitudinem videlicet divinitatis mysticos … intellectus appellans`
- English: "the fullness of the Godhead" in the quotation and in Eriugena's gloss.
- Problem: Douay's "Godhead" is licensed in the quotation; in the gloss it is a repeat of the quoted phrase, so keeping it is defensible. Elsewhere in the work *divinitas* is "divinity". Record. (Col 2:9 Vulg. *quia in ipso inhabitat omnis plenitudo*; the difference does not change the sense, so no `[var:]`.)

**F46 · 0294D ¶3 s6 · note**
- Latin: `possibilitas efficiendi Dei filium` — English: `the possibility of being made a son of God`
- Problem: an active gerund with an object read passively ("of becoming"); late-Latin usage, and the sense needs it. No change.

**F49 · 0284B ¶5 `⟦s3+4⟧` and the [0284B] anchor · note**
- Latin: `… quae tibi revelata et declarata sunt, [0284B] humanis mentibus ac sensibus intimare? ⟦s4⟧ Dic, quaeso, …`
- English: `… to make known to human minds and senses those things which have been revealed and declared to thee? [0284B] Say, I pray thee, …`
- Problem: English word order moves *humanis mentibus … intimare* before the clause it follows in the Latin, so the anchor falls one clause late; the 2:1 bead is the aligner's (no break after an anchor). Anchors are not the fixer's to move; record.

**F50 · Greek · note**
- All Greek carried verbatim in Greek script: ᾧ ἐχαρίσατο, πετηνόν, οὗτος, Θεός, λόγος, χωρὶς αὐτοῦ, ἄνεν, χωρίς, ἔμπροσθέν μου, ὁμοούσιον, ἑτεροούσιον; Eriugena's Latin glosses rendered beside them (*cui donatum est* "to whom it has been given"; *hic* "this one"; *extra ipsum* "outside him"; *coram me* "in my presence"; *Patri coessentialem*, *alterius essentiae*). ἄνεν (for ἄνευ) is carried as printed; plate-read says crux. NOTA a `[nt:]` renders Floss's note fully (the Hebrew as "(Hebrew)", per E10). The 0294C vl-prose `[nt:]` renders *non om. cod., add. ex conj.* correctly. No finding.

## Scripture and `[var:]`

Rendered from the Latin as printed throughout. Existing `[var:]` English checked: Is 7:9 (0284D) ✓; Ps 44:2 (0287B) ✓; Jn 1:5 *eum/eam* (0290B) ✓; Jn 8:12 (0293A) ✓. One candidate (F20, Jn 15:5). Lower-stakes divergences not proposed (no change of sense): Eph 5:8 *Fuistis* (Vulg. *eratis*), Is 9:2 *Sedentibus* (Vulg. *habitantibus*; = Mt 4:16), Jn 12:28, Jn 1:17 *autem*, Col 2:9. Jn 1:29 *peccata* falls at a clipped line-end (plate-read), so no `[var:]` there.

## Pattern 17

Clean. Every "you" (0290D–0291A, four sentences) renders plural *vos* (Mt 10:20 and Eriugena's expansion of it); every singular address (to John 0283C, 0289B, 0295D–0296D; to Paul 0285C; to the reader 0287D, 0288D, 0289B, 0293A, 0295B, 0296C–D) is "thou"; *quaeso* "I pray thee" (0284B, 0293A) is singular. Ye for plural Scripture (Is 7:9, Jn 15:5, Eph 5:8) ✓.

## POLARITY

Latin negation tokens (*non, nec, neque, nisi, nunquam, nullus, nihil, nil, nequaquam, nemo, ne, noluit*; Floss's bracketed *[non]* counted): **0000 35 · 0001 42 · 0002 38 · 0003 42 = 157**. Every site was read on the construction. English tokens 30 · 40 · 39 · 40; the differences are accounted for by *ne* "lest" (5), the litotes *non immerito* "not undeservedly" / *nec non et* "and also" / *non incongrue* "not unfittingly" / *non irrationabiliter* "not unreasonably", *nisi* "save/except/unless", and paired *neque … neque* rendered "neither … nor" / "would not … either … or".

- **0289D *Ut … nullum bonum substantiale, ita nulla essentia praeter ipsum est* (F24): scope widened.** The *praeter ipsum est* shared by both members is given only to the second, so the English denies that any substantial good exists. **err.**
- **0293A *Numquid … non immerito dicitur?* (F37): a negation intruded** ("Is it not, not undeservedly …"). **err.**
- 0294C *Et sui eum [non] receperunt*: Floss's supplied *[non]* carried as "[not]" with the vl-prose `[nt:]` ✓ (the codex omits it; the bracket keeps the plate's own marking).
- 0284C *nequaquam repercutitur, nunquam fallitur, nulla caligine occultatur* ✓ (three negations, three in the English).
- 0285C *non es raptus* ×2 ✓; 0286C–D *ne … non autem … non defuturi … non de uno* ✓; 0287B *non factum … non genita* ✓; 0287C *non in vanum, non infructuose, non sine* ✓; 0288A *non ἄνεν … non sine* ✓; 0288A–B *non totum, non omnia … nihil … non sit* ✓; 0288C *non aliud nisi* ✓; 0288D *neque … nec* ✓; 0289C *Non aliud, nisi* ✓; 0289D *nil aliud … nihil contemplaturus* ✓; 0290A *Non … neque … non in phantasia* ✓; 0290A–B *non … non … non* ✓; 0290C *etsi non peccaret … non posset* ✓; 0290D–0291A *Non vos* ×3, *non estis* ✓; 0291A *non desinit, nec … nec unquam* ✓; 0292A *homo fuit, non Deus* ✓; 0292C *non erat … non proprio … non propria … non a seipso … non erat … suum non erat … nulla* ✓; 0293B–C *Non ergo … non eos* ✓; 0293C *nunquam … desistit*, *non substiterit* ✓; 0293D *non a Creatore*, *Non enim in alienis* ✓; 0294B–C *non cognovit, neque … neque*; *Non cognovit … neque … nec* ✓; *Noluit* ×4 ✓; 0294D *non humanitas … sed voluntas*, *non recipientibus*, *A nullo* ✓; 0295A *non credunt* ×2, *non prodest* ✓; 0295B *non ex sanguinibus … neque … neque* ✓; 0295C *nemo … ambigit*, *Non propter seipsum*, *non nisi* ✓; 0296B *nullis praecedentibus meritis* ✓; 0296C *non solum … verum etiam* ✓.
- Not a polarity site but the same family (force): **F39** 0293C *dum loquitur* rendered "ceases speaking".

No negation was flipped, and none is proposed to be flipped on sense.

## In cruces (filled in after opening `src/english/9182/cruces.md`)

Already in cruces before the blind read: **F11** (0285A *per venientem*: the two-word print and Floss's VL are
logged; the order of the comparison, F10, is not); **F19** (*fore*-/*co*-created); **F20** (Jn 15:5 logged "NOT
fired", with a reason); **F22** (*aliter … quam ipse est*); **F40** (the 0294A `[cj:]`, with the same three
arguments; the cruces asks for a human check against the Alençon codex or Jeauneau); **F42** (*confiliolitas*
"co-sonship"); **F44** (*tranformationis*); **F45** (Col 2:9 logged); **F31** and **F18** and **F5** are standing
decisions in the cruces that depart from the GLOSSARY (*filietas* "sonship", *conditio* "establishment", *scilicet*
"namely" as a "glossary exception"), so they are conflicts, not oversights. **F2**: the cruces says the source
line was translated "pattern 21405 0000", but 21405 0000 (and 9176 0000) carry it verbatim.

Not in cruces: F1, F3, F6–F8, F10, F12–F17, F21, F23–F30, F32–F39, F41, F43, F46–F49. Of the six err, none was
logged (F10, F16, F24, F33, F37, F39).
