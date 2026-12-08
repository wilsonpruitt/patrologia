# Cruces — 21405, chunks 0000–0004 (cols 0267D–0284A, the whole work)

*Expositiones in Mysticam theologiam S. Dionysii* (work 21520), Eriugena queue E1. Stint 2026-12-08.
Governed by `translation-style.md` (Pattern 7, E1–E13). The work is TEXTUS + GLOSSA: every lemma is
rendered as its own Latin prints it, never conformed to Dionysius's Greek; where a lemma departs from
the Greek in a way the gloss turns on, a **T note** stands below. No `[gr:]` anywhere.

**Every column of the range was read at the plate**: archive `patrologiaecurs113unkngoog` leaves
n170–n178 (corners checked on each: 267/268 … 283/284), Princeton `YkVOAAAAYAAJ` PA267–PA283 as second
witness. Reads: `data/briefs/21405-PLATE-READS-0000.json`. Floss rows:
`data/briefs/21405-PLATE-NOTES-0000.tsv`. TEI divergences: `data/briefs/21405-PENDING-TEI-PATCHES-0000.md`.

Markers fired: **three `[var:]`** (all 0278C), **seven `[nt:]`** (six Floss sentence-notes, vl-prose:
0275A, 0275B, 0279C ×2, 0280D, 0282C; one Floss NOTA: 0281B). No `[sic:]` (E12, PL 122), `[d:]`,
`[ed:]`, `[cj:]`.

## Standing decisions (vocabulary)

- *caligo* "gloom" vs *tenebrae* "darkness"; *excessus* "excess", *excessio* "excession".
- *unitio* "unition" vs *unio* "union"; *couniatur* "be co-united".
- *ablatio* "ablation", *remotio* "removal", *positio* "position", *auferre* "take away", *ponere* "posit".
- *ratio* / *intellectus* / *intelligentia*: reason / intellect / intelligence; *animus* and *mens* both "mind".
- *eloquia* "oracles"; *sententiae* "meanings"; *palpare* "touch".
- *dilectio* "dilection", *amor* "love", *caritas* "charity" (one site only, 0269D: see the crux there).
- *sermo* "speech" (pl. "speeches"), *dictio* "saying", *verbum* "word" (blind-read fix, 2026-12-08). Kept
  apart so that the gloss's pick-up of the lemma's *sermo* stays visible (0279A *descendens sermo* "the
  speech, descending" → 0279D *omnis sermo* "all speech"), and so that where the gloss paraphrases the
  lemma's *sermones* with *verba* (0279B–C *plus abundant in verbis*, *verborum brevitatem*) the English
  shows the same change of word.
- *verbum* takes a capital only where the Latin plainly means the Son: the eternal Word that the Father
  speaks (0270A *verbi aeternalis*, 0270B, 0271B *verbum aeternum … quod Pater … loquitur*, *generatio
  talis verbi*), the Word in which things are contemplated (0272A *de verbo aeterno*, *in ipso verbo*;
  0282D *in verbo*), and 0275D *rationes Verbi* (capital on the page). Lower case elsewhere: 0270A *verbi
  vocalis vel mentalis*, 0270C *in isto statu verbi* (it may pick up the eternal Word of s4, but not
  plainly), 0271B *a verbo oris*, 0272C *ex illo verbo* (a saying), 0274A, 0279C, 0282B.
- *crapula* "surfeit" at all three sites (0277C, 0279B, 0280A); *ebrietas* "drunkenness"; *insania* "madness".
- *absolutus*: E6 GLOSSARY §8 ruling. "absolute" as a bare predicate (0270A, 0271A, 0271C *irretentibili
  et absoluto*); "loosed" with an ablative of separation (0270C *a verborum velaminibus*, 0271D *a cunctis*,
  0281D *ab omnibus simpliciter absoluti*, 0284A *ab omnibus … absolutus*). Never "absolved".
- *compositus* "composed" (0272C, 0277C *sanctae compositae formationes*, 0278C *aliis compositis formationibus*).
- *super-* compounds set as one word: supersubstantial, superunknown, supersplendent, superbrightest,
  superlucent, supermental, superintellectual, superdivine (for *superdea*, 0270B).
- *inspectrix* "inspector"; *mundare* "cleanse", *purgatio* "purgation", *mundus* "pure"; *agnoscit* "recognizes".
- *architipias* "archetypes"; *ypotifoses* kept in the Latin spelling (not normalised to *hypotyposes*).
  E6's E24 (italic *archetypia*) binds Eriugena's versions, and only where the Greek word stands
  unglossed; here the gloss itself glosses it (*architipias sive rationes, sive exemplaria*), so the
  English word stands.
- **thou** for Timothy and for the Trinity; God "he", the *causa* of the TEXTUS of chs. IV–V "it".
- *reprehensibilis* / *reprehensio* (0282B, 0282D) "graspable" / "grasping": the sense is seizing,
  not blame. English "reprehensible" would mislead.
- *s[cilicet]* rendered "namely", *S[UPER]* "ON", *ut s[upra]* (0278A) "as above": Floss's
  expansion brackets are not carried, because the bracketed letters have no English counterpart.
  His **supplied words** are carried as brackets round the English word: [super]intellectual,
  [what], [and], [is], [to be], [descending, but here from the last].
- Italics follow plate and TEI: whole TEXTUS paragraphs, the *Sensus talis est* openers, cue
  lemmata, the chapter titles (set roman in the `##` heads as in 9181/9176), *Explicit* rubrics.
  ⚑ Pipeline: `scripts/lib/chunk-core.mjs` handles `<hi>`/`<emph>` but not `<i>`, which is what
  21405's TEI uses (57 instances; 41 TEI files of the 21xxx series use it), so **the Latin chunks
  have lost every italic**. The English follows the TEI/plate, not the chunk.

## Chunk 0000 (0267D–0272B)

- **0269A *memoratur*.** Used as a deponent ("he recalls"); rendered so.
- **0269A *ad communem notitiam reponendos*.** "set out for common knowledge" (published); "laid up"
  read in English as storing away.
- **0269B *inducere apicem personis inviam*; *considerata causa*.** Floss conj. on the latter. Literal.
  *personis* is rendered with *inducere* ("to bring in for persons the pathless summit"); its place
  inside *apicem … inviam* also allows the dative with *invius* ("the summit pathless to persons").
  Both construe; the English is left as it stands.
- **0269D *Divina lux est divinae cognitionis caritas*.** Printed *caritas*, rendered "charity". The
  pair *lux … claritas* ("clarity") is the expected one and is one letter away; it is the work's only
  *caritas*, so the vocabulary line "charity" rests on this site. Not emended, no marker: *caritas* is a
  real word and construes (E12 does not apply).
- **0270A *restringatur*.** Subjunctive kept ("Sic cod.", Floss 14*, a starred key: see the reads JSON).
- **0270B *superdea*.** Feminine (Pattern 9; codex *super dea*), "superdivine".
- **0270C.** *optima positio Mariae* echoes Luke 10:42 (indirect, no marker); *nos quidem
  superignotus* (*nos* for *nobis*?) rendered "us"; *ad te … qui est*, third person kept.
  ⚑ *positio*: given the allusion (*optimam partem elegit*), the word behind it is very probably *portio*
  ("Mary's best portion"). The page prints *positio*, so the English stays "position" (Pattern 7a).
- **0270C *in isto statu verbi*.** "this state of the word", lower case: it may pick up the eternal Word
  of the sentence before, but not plainly (see the *verbum* standing decision).
- **0271A *per modum creationis … per creationem*.** Rendered "by way of creation … through creation".
  The gloss answers the TEXTUS *ista sunt oratione postulata* ("asked … in prayer"), and *orationis /
  orationem* ("by way of prayer … through prayer") would answer it exactly. *creationis / creationem* is
  printed twice and construes, so it may be the codex's own reading. Literal, not emended.
- **0271A *nisi … impetretur*.** Subject shift kept. Archive "impetretur, Et" is a blot; Princeton
  and TEI read "impetretur. Et".
- **0271B *statum*** (Sic cod.). Isa 53:8 agrees with the Vulgate: no `[var:]`.
- **0271B *dicti … silentii*; 0272D *sum, esse*.** The words named are set in italics ("*of the spoken*",
  "*of silence*", "*am*, *to be*"): the page prints no quotation marks (Pattern 6).
- **0271C *per se ipsas et alia a se ipsis videntes*.** "seeing through themselves and things other than
  themselves": *alius ab* is "other than". The Latin leaves open whether *alia* is a second object of
  *videntes* or a second object of *per*; the English keeps the same ambiguity.
- **0271C TEXTUS *et omnia existentia*, Floss vl 9.** Floss records that the codex reads so, while the
  Greek has καὶ πάντα οὐκ ὄντα καὶ ὄντα and Eriugena's own version *et omne non ens et ens*. So this lemma
  lacks the "non-beings" of the Greek and of the *versio*. Rendered as printed ("all things existing"),
  nothing supplied. The note stays Latin-only (vl): it is in apparatus form (reading, Greek, version), with
  no sentence, like 0271C vl 8 and 0277C vl 14.
- **0272A *conanime*** ⚑ HUMAN. Printed so on both copies and in the TEI: a metathesis of *conamine*.
  Rendered "effort" by analogy with E12, no marker. *prodiderint* "[they] have recorded": the Latin
  expresses no subject, so the supplied one is bracketed (perhaps *prodierint*, "which have gone forth",
  with *quae* as subject); *scienterve scitur* (Floss conj.).

## Chunk 0001 (0272C–0275D)

- **0272C–0273A *Et qui tales putant … quantum magis excedit*** ⚑ HUMAN. The sentence does not
  construe (no main verb for *qui tales*; *quantum magis* without *tanto*). Rendered word for word.
- **0272C Exod 3:14** « Ego sum qui sum » agrees with the Vulgate.
- **0273A *Oportet autem enim*.** "But indeed".
- **0273B *rationabilis, sicut neque rationem habens*: T note.** The Greek has ἄλογος (without
  reason); the lemma prints *rationabilis* and the gloss reads it as beyond reason. Rendered as printed.
- **0274B Exod 20:21.** Paraphrased (*accessit*/*ascendit*), indirect: no marker.
- **0275B *subtrahitur*.** Plate (both copies) *subtrahitur*, TEI *subrahitur*: rendered "is
  withdrawn"; patch filed.
- **0275B *qui apex intelligentiae non penetratur*.** Literal ("which apex … is not penetrated").
- **0275C *illa / haec*.** "that one / this one".
- **0274C *emanantia cum candore radios*.** *radios* is the object of *emanantia* ("emanating … rays with
  whiteness"), echoing the lemma's *lumina … emittentia … radios* (0274B); *simplices / multiplices* agree
  with *radios*.

## Chunk 0002 (0276A–0279B)

- **0276A *sicut ipsius naturae insigne facientes*.** *insigne* rendered "emblem". The Greek is
  ἄγαλμα (statue); the gloss's sculptors (0276C) fit either. Not a T note: the gloss does not turn on the word.
- **0276A *est*** (Floss corr., cod. *et*): "it is to praise".
- **0276A–B *sicut est videre in figura linea, a qua tanto magis videtur pulchritudo figurae***
  ⚑ HUMAN. *tanto magis* has no *quanto*; *figura linea* does not construe cleanly. Rendered "as is
  to be seen in a linen figure, from which the beauty of the figure is seen so much the more": *linea*
  taken as the adjective *lineus* agreeing with *figura*, the only way the printed words construe (the
  earlier "the figure line" was not English). *lignea* ("a wooden figure") is one letter away and would
  suit the sculptors of the gloss at 0276C; it is not adopted (Pattern 7a), and the crux stays open.
- **0275D–0276A lemma *In hac superlucenti caligine nos fieri precamur*.** *in* + ablative with *fieri*:
  "In this superlucent gloom we pray to come to be", matching the gloss's own *nos fieri in caligine
  superlucenti* (0276B); cue 0276B "*In this superlucent etc.*".
- **0276B *Modus vero hujus laudis et in opere …*** No verb; rendered as a fragment. Floss 10:
  "Sic cod., fort. leg. et in *hoc* opere" (kept Latin-only, vl).
- **0277A *quod contrario illis*.** Floss conj. *illis* (cod. *m'*); "which is contrary to those".
- **0277B *humanae naturae virtutibus substantia factus*: T note.** The Greek has "in true human
  nature" (ἀληθέσι); the lemma prints *virtutibus*, and the gloss (0278B) reads *factus est homo
  secundum veram humanitatem*, i.e. the Greek sense. Rendered as printed, "by the virtues of human nature".
- **0277B *In theologicis quidem ypotifosibus*.** *quidem* "indeed" (Floss prints *In*; the codex's *Ig.*,
  vl 6, is not followed).
- **0277C *et quae insaniae*, Floss vl 14** (*Conj., cod. infamido; text. graec. μήνιδες, vers. maniae*).
  Kept Latin-only (vl): a conjecture with the Greek and the version cited in apparatus form, no sentence.
- **0277D *In tribus voluminibus … in quarto*.** Three cataphatic books, then the fourth (this one).
  Not a contradiction; kept.
- **0278A *juxta illud*.** TEI *juxto*, plate *juxta* (both copies): patch filed.
- **0278B *permanet coaeterno Patri … qui tamen nihilominus totus manet in Patre*: T note.** *coaeterno*
  is dative and agrees with *Patri*; it is not a predicate of *plenitudo*. Rendered as the grammar says,
  "abides for the coeternal Father". The lemma (0277B) has *coaeterna*, agreeing with the lights
  ("coeternal with the sprouting"), and a gloss reading *coaeterna Patri* ("coeternal with the Father")
  would echo it; the page prints *coaeterno*, and the earlier "abides coeternal with the Father" was a
  repaired agreement (7a), now withdrawn. *qui … totus*: masculine singular, by Floss's correction (cod.
  *tota*, which took *plenitudo* as subject); the antecedent is *uterque* by sense, though *Patri* is
  grammatically possible. The English "who" keeps that ambiguity; *totus* "whole", *tamen nihilominus*
  "yet none the less".
- **0278A John 15:26** « Spiritum veritatis, qui a Patre procedit » agrees with the Vulgate.
- **0278C scripture in the gloss** (all read at the plate, n175):
  - Phil 2:6 « qui cum in forma Dei esset »: agrees.
  - « Quasi leaena »: agrees with Os 13:7 (Os 5:14 also).
  - **Ez 3:12 « Benedicta gloria Domini de loco sancto suo »: `[var:]`**, the page adds *sancto*.
  - **« Vestitus pondere »: `[var:]`** ⚑ HUMAN for the identification. No Vulgate verse reads it.
    Taken as Apc 1:13 *vestitum podere* ("clothed with a garment down to the feet"), with *pondere*
    "weight" for *podere* on the page (both copies). Rendered as printed, "Clothed with weight".
  - Ps 6:2 « Domine, ne in furore »: truncated, agrees (also Ps 37:2).
  - Mt 26:38 « Tristis est anima mea »: truncated, agrees.
  - **Os 9:7 « Scito te Israel stultum, prophanum, insanum »: `[var:]`.** The Vulgate has *stultum
    prophetam, insanum virum spiritualem*: the page makes Israel the fool and prints *prophanum*
    for *prophetam*.
- **0278D *paucorum sermonum esse, quam symbolicam theologiam*.** Positive with *quam*;
  "of few speeches, as against the symbolic theology".
- **0278D *conturbantur*: T note.** The Greek has συστέλλονται (are contracted). The lemma prints
  *conturbantur* ("are confounded"). The gloss (0279B–D) reads contraction (*brevitatem*,
  *contrahitur, id est coartatur*). Rendered as printed, "are confounded".
- **0279B *Aut non magis vita … quam non dicitur et non intelligitur?*** All five negatives carried.
  The gloss (0280A) drops the last two (*quam dicitur vel intelligitur*), and its English drops them
  too (7a: no repair either way).

## Chunk 0003 (0279C–0282A)

- **0279B *minus sunt in verbis prolixiores*.** Double comparative; "are less prolix".
- **0279C *secundum majorem vel minorem prolixitatem et, quanto …*.** The *et* hangs (archive blot
  reads "ej,"; Princeton *et*). Kept.
- **0279C *eodem sensu . . . . .*** Floss's leader dots carried dot for dot (E7), then his
  note 10 "Una vox deest" as `[nt:]`.
- **0280A *quam dicitur vel intelligitur*.** See 0279B. "than that he is said or understood".
- **0280B *ut est non substantia, tum ut non ens*.** Literal. *eorum quae sunt, et vivunt, et non
  sentiunt*: "which are, and live, and do not sense" (stone named just before). Kept as printed.
- **0280C TEXTUS.** All 22 negatives carried. *nec sine substantia est …*: "neither without substance" (Greek ἀνούσιος).
- **0280D *Asserimus quod Deus … est aliquid materialiter substantiatum, sive nec vivens …***
  ⚑ HUMAN. The polarity is inverted against the lemma (God *is* something materially substantiated).
  Floss marks it (*Locus corruptus esse videtur*, rendered `[nt:]`). Rendered literally, no
  negation supplied (7a). No `[cj:]`: Floss's own flag already stands at the spot.
- **0280D *quam ea, quae sunt et vivunt, nec rationantur, intelligunt*.** Asyndetic; literal.
- **0281A *cum non sit aliquid eorum, aut in se habeat, nec sit aliquid sensibilium*.** After *non*, *aut*
  carries the negation on to *habeat* (neither is nor has). Rendered "since he neither is anything of these,
  nor has [them] in himself, nor is he anything of sensible things": three negated members in the Latin,
  three in the English; the earlier "is not …, or has them" let "has" read as affirmative. No negation added.
- **0281B *causa causabilissima*** "most causable cause" (vs *causalissima* 0280B, "most causal").
- **0281B *ibi cadit causa in sensibus remotionem*.** "there the cause falls, in the senses, into
  removal". Floss 4 *remoco (sic!)*.
- **0281C *nec spiritus est, sicut nos videmus*.** *videmus* "see" (Greek εἰδέναι, "know"). Not a T note.
- **0281D *nec existentia ipsum cognoscunt esse secundum quod ipsa est*.** "know it to be according as it
  is": *esse* rendered (it had dropped). *ipsum* (masc./neut.) against *ipsa est* (fem., the cause) is a
  gender clash on the page; *ipsum … esse* could also be read "being itself". The gloss (0282D) drops *esse*
  and reads *ipsum … ipse* (God). Kept literal.
- **0281D–0282A *et super omnem ablationem … et super omnem ablationem*: T note.** The Greek has
  "above every *position*" first. The lemma prints *ablationem* twice, and the gloss (0284A) reads
  *super positionem … et super ablationem*. Rendered as printed (two "above every ablation").

## Chunk 0004 (0282A–0284A)

- **0282A *citra solum causam*** (Floss 6, cod. *et solum*): "short of the sole cause".
- **0282B *quia nulli rei comparabilis*.** No *est*; "because comparable to no thing".
- **0282C *nec vera est*.** Feminine (*causa*? *veritas*?) while God is "he" around it. Rendered
  "nor is it true".
- **0282B–C *nec veritatem habet, quasi ab alio solidetur, nec vera est, quasi ab alio mutuetur*.** The
  gloss walks the lemma's list in order (0281C *nec virtutem habet, nec virtus est, nec lumen, nec vivit*),
  and this first pair stands where *virtutem / virtus* stand; *solidetur* ("made solid", made strong) suits
  *virtus*, and *veritas* gets its own place at 0282C (*nec veritas, quia non est intellectum aequalis*).
  So *virtutem habet … nec virtus est* is probably the reading behind *veritatem habet … nec vera est*.
  The page prints *veritatem* and *vera*; rendered "truth … true", not emended.
- **0282C *ad regendum adque corpus accomodatum*.** *adque* = *atque* or *ad que*? Rendered "accommodated
  to ruling and to the body".
- **0282C *nec est scientia, quia non est cognoscibilis*.** The plate prints *quia* (both copies);
  the TEI omits it. Rendered with "because"; patch filed.
- **0282C *intellectum aequalis*** (Floss 8 "Sic legendum esse videtur; cod. *eq̄l*", `[nt:]`):
  "equal to the intellect".
- **0282D *nec es aliquid*.** Printed *es* on both copies (a dropped *t*); TEI *est*. Not filed:
  the TEI's reading is the only sense, and E12 adds no marker on PL 122.
- **0282D *sed secundum quod sunt in verbo*** "in the Word": the Word in which things are (cf. 0275D
  *rationes Verbi*), lower-case on the page. Same rule as 0270A–0272A (see the *verbum* standing decision).
- **0281D, 0284A *ab omnibus … absoluti / absolutus*.** "loosed from all things" (was "absolved"), as at
  0271D *a cunctis absolutus*: E6 GLOSSARY §8.
- **0284A *Explicit opus multum utile, et obscurum valde*.** "*Here ends a work very useful, and
  very obscure.*"

## Cruces needing a human

1. 0272A *conanime* (rendered as *conamine*).
2. 0272C–0273A the unconstruable *Et qui tales putant …* sentence.
3. 0276A–B *in figura linea … tanto magis* (now "a linen figure"; *lignea* named, not adopted).
4. 0278C « Vestitus pondere » taken as Apc 1:13 *podere*.
5. 0280D *Asserimus quod Deus … est aliquid materialiter substantiatum*: inverted polarity, kept literal.
6. Borderline vl vs vl-prose calls (Floss rows): n172 ⁹ (0271C, apparatus form, Latin-only),
   n173 ⁴, n174 ¹⁰ (0276B), kept vl; n174 ¹/⁴ (0275A/B), n176 ⁹/¹⁰/¹⁷, n177 ⁸, made vl-prose.
   Blind-read review (2026-12-08): n172 ⁹ and n175 ¹⁴ (0277C) re-tested and kept vl (apparatus form,
   no sentence); what n172 ⁹ tells the reader is carried in the 0271C crux above.
