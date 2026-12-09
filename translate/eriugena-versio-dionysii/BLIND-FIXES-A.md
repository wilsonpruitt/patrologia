# BLIND FIXES A — E8, Eriugena *Versio operum S. Dionysii* (9184), chunks 0000–0013, fixer rulings on blind read A, 2026-12-09

Report: `data/briefs/E8-BLIND-READ-A.md` (78 findings: F1–F64 + F47a–F47n). Applied to `src/english/9184/0000–0013.md` and `cruces-S1a.md`, `cruces-S1b.md`, `cruces-S2.md` (a "Blind fixes A" section in each; two S1b lines annotated). Every finding checked against `src/latin/9184/` and, where E16/E19 was at stake, `src/greek/dionysius-de-caelesti-hierarchia/` (every new `[gr:]` Greek verbatim there and in `raw/kraken/dionysius-ch/checked/`, by script). Binding: RUN.md coordinator rulings 1–8; CARD; GLOSSARY §§ R1–R7-c; E3 GLOSSARY (binds CH; § R6: CH follows the E3 lemma wherever it covers the phrase). Decisions: APPLY / APPLY-MOD / REJECT. Latin untouched; stamps untouched; no injector run.

## 0001 (Testimonia)
- **F1** 1027 *ab nominibus* "from men" → **REJECT** (no change): E12; logged in S1a.
- **F2** *nunquam … quaecunque … traditio prodit* → **APPLY-MOD**: "yet whatever tradition of the writings of the orthodox [there is] discloses, unless I am mistaken, that he never published any little works before …". The negation is *nunquam* on *edidisse*; "no tradition" had moved it. Count unchanged ("no" → "never").
- **F3** *Hlut.* → **APPLY**: "Florence, Hlut." as printed.
- **F4** *probabilia* / *probabilium* → **APPLY-MOD**: "approvable" at both (was "acceptable" / "approved"); one Latin word, one English.

## 0002 (verses, Praefatio)
- **F5** *mentis intuitu* → **APPLY**: "with the whole look of your mind" (E3 row 148: *intuitus* look, *contuitus* gaze).
- **F6** *addidicistis* → **APPLY**: "you have learned besides to consult".
- **F7** Floss note a *vitae inchoantis et Deum recipientis corporis* → **APPLY-MOD**: "the body beginning life and receiving God". *inchoantis* parallels *recipientis* on *corporis*; the reader's "of the beginning life" would break the pair; "that began life" was a wrong tense.
- **F8** *alii sancti fratre convenerunt* "other holy brother came together" → **REJECT**: ruling 6, Floss as printed.
- **F9** 1035A semicolon → **REJECT**: confirmed at both witnesses (Integration R1b); printed stop kept.
- **F10** stamps ⟦s17+18⟧ → **REJECT** (fixer may not edit stamps; for `align-sentences --write`).

## 0003 (Praefatio end, capitula, CH I)
- **F11** *Omne datum optimum* → **APPLY**: "Every best thing given" (E3 *datum* "thing given", Jas 1:17).
- **F12** *aquilae species* ×2 (capitula XV and Floss note a) → **APPLY**: "species of the eagle" (E3 *species* (2)).
- **F13** `[gr:]` accents → **APPLY**: ἀγαθὴ, οἷκείας byte-identical to `src/greek` (both so in the kraken checked text too).
- **F14** → **APPLY**: "of the things that have been provided for, it is multiplied".
- **F15** *Propter hanc … theosin* → **APPLY**: "On account of this our co-reasonable deification, then,".
- **F16** 1038C *in incommutabili similitudine* → **APPLY** (`[gr:]` added): [gr: Migne's Greek ἐν ἀκινήτῳ ταυτότητι, "in unmoved sameness"; the Latin's *similitudine*, "likeness", says likeness where the Greek says sameness]. E19 test 1.

## 0004 (CH II)
- **F17** 1040B *et non … circumpositas multiformitates* → **APPLY-MOD**: "and not [to have] the earthly and newest multiformities set around the heavenly and deiform simplicities". Passive participle kept; the *non* stands.
- **F18** *Hoc quidem* → **APPLY**: "this indeed would both be more sublime for us" (the "for" was γάρ).
- **F19** 1040C *reclusa describendo … similitudines* → **APPLY** (E17 + `[gr:]`): "as [things] reclosed toward the inconsequent and the ignoble and the passible, in describing, the likenesses of the clearly manifestative oracles, deformed throughout." [gr: Migne's Greek ὅσα πρὸς τὸ ἄτοπον καὶ νόθον καὶ ἐμπαθὲς ἀποκλιθεῖσαι διαγράφουσιν αἱ κατὰ πᾶν ἀνόμοιοι … ὁμοιότητες, … the Latin's neuter *reclusa* cannot agree with *similitudines*, and *describendo* has no subject: the clause does not construe as the Greek's does].
- **F20** 1041C *non turpes replent caelestes ornatus* → **APPLY-MOD**: "do not fill the heavenly adornments [as] base [ones]". *turpes* is accusative, not an instrument; the standing `[gr:]` stays.
- **F21** *animam* → **APPLY**: "purging the soul upward".
- **F22** *Est* + inf. (1042B, 1042D, 1066C, 1070A) → **APPLY**: "It is, then, to understand …"; "It is, therefore, to reform …"; "And it is also, as I esteem, to find …"; "And it is also, through another anagoge, to dijudicate …" (E3 row 124). 1042D was included (same construction, *Est itaque … reformare*).
- **F23** → **APPLY**: "beauty of a truly eternal and invisible society" (αἰωνίας ὄντως chooses).
- **F24** 1042D *in conversibili* → **APPLY** (`[gr:]` added): [gr: Migne's Greek ἐπὶ τοῦ συντόνου καὶ ἀνεπιστρόφου, "on the intense and unturning"; the Latin, printed as two words, *in conversibili*, says "in the convertible" where the Greek says "unturning" (read as one word, *inconversibili*, it would agree with the Greek)]. English "in the convertible" kept as printed.
- **F25** 1043B *eisdem non similiter … definitis* → **APPLY-MOD**: "and the same being defined not similarly, but compactly and beautifully, for both the intellectual and the sensible properties" (ablative absolute; Greek genitive absolute agrees).
- **F26** *fluminaque redundantem* → **APPLY**: "and overflowing [in] rivers".
- **F27** *divini sapientes* → **APPLY**: "the divine wise men" (E3 row 84).
- **F28** *in porcos projicere* → **APPLY-MOD**: "to throw to swine".

## 0005 (CH III)
- **F29** *scientia* "science" → **APPLY**: "knowledge" (0005 ×5 incl. *scientiis* "knowledges", 0006 ×1, 0007 ×1), E3 row. Same ruling carried to 0000's Testimonia ("of much learning" ×2 → "of much knowledge"; ruling 3: other works follow CH).
- **F30** *hoc est* → **APPLY-MOD**: "there is perfection, that is, to ascend …".
- **F31** 1045C *ante perfecta*, 1059B *ante perfectum* → **APPLY**: "anteperfect" both (E3 row 156).
- **F32** *aliis tradere propria castitate* → **APPLY-MOD**: "the purgers, by the greatness of purgation, hand on to others with their proper chastity" (ablative; *tradere* has no object in the Latin).
- **F33** 1045A *nisi … appetant* → **APPLY** (`[gr:]` added): [gr: Migne's Greek εἰ τῆς θεωτικῆς αὐτῆς ἀγλαΐας ἐφίενται, "if they long for its deifying splendour": the Latin's *nisi*, "unless", makes the desire the condition of their subsisting, where the Greek denies them any other way of being if they desire it (Floss: A reads *si*)]. Polarity; English "unless" kept.
- **F34** *speciositas* / *decor* both "comeliness"; *habitudo* / *habitus* both "habit" → **REJECT here, for the coordinator**: both collisions run across ranges (*speciositas* also 0030, 0032; *habitudo* in 0007, 0016, 0021–0022, 0030–0032), and no E8 or E3 row rules either word. E6's GLOSSARY has *habitudo* "relation" (E22). Proposed: *habitudo* "relation", *speciositas* "beauteousness" (or "speciosity"), work-wide, one sweep.

## 0006 (CH IV–V)
- **F35** *laudabimus* → **APPLY**: "and we shall at the same time praise" (ruling 3: futures stay future).
- **F36** *viventia autem eadem … vivifica virtute* → **APPLY**: "and the living things [participate it] by the same vivifying power above all life; the rational and intellectual things by the same wisdom above all both reason and intellect, perfect through itself and anteperfect."
- **F37** *et inde* → **APPLY-MOD**: "that theophanies came about, even thence, immediately to certain of the saints".
- **F38** 1047B → **APPLY** (rendered in the Latin's order, active, `[gr:]`): "has revealed that vision which is described in it, divine, as in the form of likenesses of the formless things, from the reduction of those seeing into the divine, to be beautifully called theophany, as through it a divine illumination is made from those seeing, and they themselves wondrously teach something of divine things." [gr: Migne's Greek καί τι τῶν θείων αὐτῶν ἱερῶς μυουμένων, "and they being sacredly initiated into something of the divine": the Latin's active *perdocentibus*, "teaching", has the seers teach what the Greek has them taught].
- **F39** 1049C *haec docentes nos … exponemus* (**err**) → **APPLY** + `[gr:]`: "these, teaching [them], we shall set out, as far as we are able." [gr: Migne's Greek ταῦτα μυηθέντες ἡμεῖς, "these we, having been initiated into them": the Latin's *docentes*, "teaching", is active].
- **F40** 1048B *Insto enim dicere ut scienti … expressa* → **APPLY**: "For I press on to say,[gr: Migne's Greek ἐῷ γὰρ εἰπεῖν, "for I pass over saying": the Latin's *insto*, "I press on", says the opposite] as to one knowing the things expressed by our priestly traditions, also about …" (*expressa* object of *scienti*: ὡς εἰδότι τὰ … chooses).
- **F41** orders lower case → **APPLY**: "the Princes and Powers and Virtues" (ruling 3 *Principes* "Princes"), "*archas* or Thrones or Seraphim", "Angels and Archangels and Principalities" (E3 row 147).
- **F42** 1049B *ratio* → **APPLY**: "that the reason may be more discerned by us" (E23).
- **F43** *praeoperantibus*, *praeoperatrice* → **APPLY**: "pre-operating" both (E3 row 156).
- **F44** (a) *conversos* → **APPLY** `[gr:]`: [gr: Migne's Greek ὡς τῇ τῶν πολλῶν ἀναχωρήσει καὶ ἡσυχίᾳ κεκαθαρμένους, "as purified by withdrawal from the many and by quiet": the Latin's *conversos*, "converted", says what the Greek's "purified" does not (Floss: A reads *purgatos*)]. (b) *superessentialis essentia* → **APPLY** `[gr:]`: [gr: Migne's Greek τῶν ὑπερουρανίων οὐσιῶν ὑπερούσιος αἰτία, "the superessential cause of the supercelestial essences": the Latin says "essence" where the Greek says "cause"]. (c) *novissime* → **APPLY-MOD**: "And newestly [he says is] the disposition of the three heavenly hierarchies".
- Ruling 4 (names), not a finding: *Zachariam* (Lk 1) "Zachary" → "Zacharias" (our CH English); 0008 the prophet *Zacharias* "Zachary" → "Zechariah".

## 0007 (CH VI–VII)
- **F45** *deividum* → **APPLY**: "deivid" (§ R4, E3 row 117).
- **F46** *collocatio* "placing" 1051B, 1052D → **REJECT**: E3's lemmata cover both phrases (9180/0015 "the most pure placing", 9180/0017 "ever-mobile placing"); § R6.
- **F47** 1051B *neque ut materialibus receptas phantasiis* → **APPLY** (E3 lemma's English + `[gr:]`): "nor as received by material phantasies,[gr: Migne's Greek οὐδ᾿ ὡς προσύλων ἀνεπιδέκτους φαντασιῶν, "nor as unreceptive of material phantasies": the Latin's *receptas*, "received", has no privative, so the denial falls on a different thing]". "nor" kept.
- **F47a** 1051C *Contemplativasque … speculationes* → **APPLY** (E17 + `[gr:]`): "And again contemplative, speculations of sensible symbols or of intellectual [ones],[gr: Migne's Greek Θεωρητικὰς δὲ αὖθις, οὐχ ὡς αἰσθητῶν συμβόλων νοερῶν θεωρούς, … (his apparatus records ἢ νοερῶν, Sc. among the witnesses): the Latin has no negation here, so it affirms what the Greek denies, and its accusative *speculationes* does not construe with *contemplativas*] not as led back …". **Polarity found by the fixer**: the Greek denies, the Latin has no negation; none added in the English.
- **F47b** → **APPLY**: "but not leaping ahead of the illumination put in through divine procession".
- **F47c** *eam implens* → **REJECT**: Eriugena's own *ordo verborum* (9180/0016: *suo siquidem infinito lumine theletarchia primam implet ierarchiam*) takes *implens* with the theletarchy; the E3 lemma governs (§ R6).
- **F47d** → **APPLY-MOD**: "be blessed by the theodoch intellects, [and,] as far as possible, be cognized and praised."
- **F47e** *monas est* → **APPLY**: "And because it is monad and unity" (E3 row 140, predicated).
- **F47f** *speculationem* = σκοπόν at 1051A → **APPLY** (notes reworded): 1039C `[gr:]` now "the Latin has *speculationem* here, as again at 1051A; *interpretatio* renders σκοπός once in this work (1044C)"; the 1044C note "renders σκοπός, "aim", here; elsewhere in this work σκοπός is *speculatio* (1039C, 1051A)" (§ R6: the note says only what holds; *interpretatio* occurs once in CH).

## 0008 (CH VIII)
- **F47g** *ad nullum vana videntium, sed … conversam* → **APPLY**: "turned toward none of those seeing vain things, but toward the properly ὂν universal".
- **F47h** *per medietatem perfectorum* → **REJECT**: the reader calls the rendering correct; "than [that]" is the bracket English needs for the comparative.
- **F47i** *traductione* → **APPLY**: "leading-across" (E3 row 197).
- **F47j** *metalepsim* → **APPLY**: roman (§ R5).
- **F47k** → **APPLY**: "[to the one] it said".
- **F47l** 1055C *caelestium thearchiarum* → **APPLY** `[gr:]`: [gr: Migne's Greek περὶ τῆς τῶν οὐρανίων ἱεραρχιῶν θεοειδοῦς εὐκοσμίας, "about the deiform good order of the heavenly hierarchies": the Latin says "thearchies" where the Greek says "hierarchies"].
- **F47m** 1054B *insuper essentialem* (plate two words) → **APPLY-MOD**: "steadfastly bearing toward the superessential … power". The division is *in superessentialem* (= εἰς τὴν ὑπερούσιον; E12, a word-division slip, no marker); the English had dropped the *in*. Crux in S1b.
- **F47n** *Invenies*; *tuam* → **APPLY**: "thou wilt find" (0008), "thy high-priestly understanding" (0009) (Pattern 17).

## 0009 (CH IX–X)
- **F48** 1059B (**neg + err**) → **APPLY**: "For there is nothing perfect by itself, needing universal perfection, except the truly most perfect and anteperfect.[gr: Migne's Greek Ἔστι γὰρ οὐδὲν αὐτοτελὲς, ἢ ἀπροσδεὲς καθόλου τελειότητος, "for nothing is self-perfect, or without any need of perfection": the Latin's *indigens*, "needing", stands where the Greek has "without need", and the Greek's "or" is absent; the Latin makes need the mark of what is not perfect by itself]". Latin negations 1 (*nihil*); English text before 2 ("nothing", "not needing"), after 1. The supplied "[or]" (the Greek's ἢ) also gone.
- **F49** 1058C *occultior et manifestior* (**err**) → **APPLY** + `[gr:]`: "…, by ascending immediately into it, more hidden and more manifest, is purged and illuminated and perfected by the illumination of the divinity.[gr: Migne's Greek prints κρυφιωτέρᾳ καὶ φανοτέρᾳ τῆς θεαρχίας φωτοδοσίᾳ, …; his apparatus records the nominative κρυφιωτέρα καὶ φανοτέρα (M.), which, it says, Scotus's version follows, and which the Latin renders: the disposition, not the illumination, is more hidden and more manifest] More hidden indeed, …". The Latin's full stop after *perficitur* now followed.
- **F50** 1058D (**err**) → **APPLY**: "And all are manifesters and angels of those who are before them".
- **F51** 1057A *et alios gentium amicos* (**err**) → **APPLY** + `[gr:]`: "and others, friends of the nations.[gr: Migne's Greek prints καὶ ἄλλους ἐθνῶν ἑτέρων, "and others (princes) of other nations"; his apparatus records that Scotus's codex had καὶ ἄλλους ἐθνῶν ἑτέρους; the Latin's *amicos*, "friends", takes ἑτέρους as ἑταίρους, "companions"]".
- **F52** *alias ierarchice duci* → **APPLY**: "and that others are led hierarchically".
- **F53** → **APPLY-MOD**: "inasmuch as their hierarchy also is about the more significant, and more adorned around".
- **F54** *praecipere* → **APPLY**: "to command the human hierarchies" (E3 row 198).
- **F55** → **APPLY**: "makes the gift of light, the paternal goodness being superfull, either …".
- **F56** → **APPLY**: "but one principle of all [ruled]".
- **F57** *providum et potestativum* (neuter) → **APPLY-MOD**: "the provident and authoritative [thing]".
- **F58** *viritim*; unbracketed "like" → **APPLY**: "man by man, [like] the other nations" (E3 row 163; E15).
- **F59** *praevidit* → **APPLY**: "has … foreseen for each" (§ R1 *praevideo* foresee).

## 0010–0013 (CH XI–XV)
- **F60** 1059C *Participatae … excelsissimis … proprietatibus* → **REJECT**: the E3 lemma renders it as ours (§ R6); the polarity `[gr:]` stands.
- **F61** 1062A → **APPLY**: "and desiring supereminently the divine virtue, have been made worthy to become pre-operating, as far as is possible, by a power and action like God's" (two honest constructions; πρωτουργοὶ γενέσθαι … ἠξίωνται chooses, E16).
- **F62** 1062C → **APPLY**: "the mystic, most exalted [tradition] of the knowledge of the divine illuminations".
- **F63** 1064B → **APPLY**: "But the high priest and leader after God, the very adornment of the pre-eminent essences, by whom I was deiformly instructed to purge, he, then, is the one purging thee through me". The E3 lemma (9180/0029) has "is", but it ends before *ipse igitur est*, so it does not cover the construction.
- **F64** 0013 stamps (each of seven English paragraphs carries ⟦s1+…+s76⟧) → **REJECT for the fixer** (stamps untouched by rule); for the coordinator's `align-sentences --write`.
- Ruling 3, not a finding: 1061B *super hujusmodi statu* "upon a state [of the question]" → "upon a standing of this kind" (*status* "standing", R7).
- Ruling 5: `‹ ›` removed from every `[gr:]` in 0003–0013 (64 pairs).

## Tally
78 findings. **APPLY 54 · APPLY-MOD 14 · REJECT 10.** By the reader's class (a finding with two classes counted under its first):

| class | n | APPLY | APPLY-MOD | REJECT |
|---|---|---|---|---|
| err (F39, F49, F50, F51) | 4 | 4 | 0 | 0 |
| neg (F48) | 1 | 1 | 0 | 0 |
| gr (F16, F24, F33, F40, F47, F47l) | 6 | 6 | 0 | 0 |
| gloss | 21 | 19 | 1 (F30) | 1 (F46) |
| weak | 31 | 17 | 11 (F2, F7, F17, F20, F25, F28, F32, F37, F47d, F53, F57) | 3 (F47c, F47h, F60) |
| note | 15 | 7 | 2 (F4, F47m) | 6 (F1, F8, F9, F10, F34, F64) |

REJECT reasons: as printed / E12 (F1, F8, F9); stamps are the aligner's (F10, F64); coordinator ruling owed (F34); the E3 lemma governs, § R6 (F46, F47c, F60); the reader calls the rendering correct (F47h).

**`[gr:]` added: 15** (F16, F19, F24, F33, F38, F39, F40, F44a, F44b, F47, F47a, F47l, F48, F49, F51); in-range total 65 → 80. Two reworded (1039C, 1044C, F47f), two made byte-identical (F13). `[nt:]` 81 → 81.

**POLARITY / negations (English text, notes stripped; script `scratchpad/e8-bfixA/counts.py`):** 0009 14 → 13: F48, "not needing" removed (Latin *indigens* has no negation; *nihil* kept as "nothing"). 0001 20 → 20: F2, "no tradition … ever" → "… never published" (*nunquam* back on its verb; count unchanged). Every other chunk unchanged. New polarity `[gr:]`s where Latin and Greek differ in polarity and the English follows the Latin: F24, F33, F40, F47, F47a (fixer-found: the Greek's οὐχ ὡς at 1051C has no Latin negation), F48.

**Checks:** column anchors, frontmatter and heads of all 14 chunks identical before/after (script); `node scripts/verify-english.mjs 9184` → "verify OK: 49 chunks". Every new `[gr:]` Greek verbatim in `src/greek/dionysius-de-caelesti-hierarchia/` and in `raw/kraken/dionysius-ch/checked/` (script). Backups: `scratchpad/e8-bfixA/bak/`; edit log `scratchpad/e8-bfixA/edits.log`.

**For the coordinator:** (1) F34: *speciositas* / *decor* and *habitudo* / *habitus* collide work-wide; proposal above. (2) F64: 0013's paragraph stamps. (3) F47m: the word-division reading *in superessentialem* at 1054B (no marker, E12) — confirm. (4) F47a: a Latin-vs-Greek polarity difference the reader did not list (1051C). (5) 0009 F49 changed the sentence end after *perficitur* to the Latin's full stop; the ⟦s1+2⟧ stamp is left for the aligner.
