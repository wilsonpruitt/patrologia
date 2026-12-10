# Cruces — 9179, stint D: chunks 0015–0019 (cols 0390D–0405A)

*De divina praedestinatione* (work 4155), Eriugena queue E7, stint D (Opus), 2026-12-09, round 2. This range covers the end
of Cap. IX (§§ II–VII, the "seats" of transferred speech), all of Cap. X (*a contrario*, sin and punishment as *nihil*), all of
Cap. XI (the authorities), and Cap. XII §§ I–V (Augustine's definition and its conversion). Governed by
`translation-style.md` (Patterns 7/7a, 8/8b, 17; E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`,
`data/briefs/E7-STINT-BRIEF.md` and GLOSSARY § R1, which binds. No translation was consulted. Augustine's quotations
(*contra ep. Fundamenti* 35, *Civ. Dei* XII 7, the John tractates, *Enchiridion* 100, *de Praed. sanct.* 10,
*de Dono persev.* 17–18, *de Quant. animae*) are rendered as Eriugena quotes them, from the printed Latin.

**Plate.** Every column of the range was read at the archive plate on leaves n231–n238, together with the top seven lines
of n239 for 0405A. Corners were read on every leaf, and `leaf = (odd column + 73)/2` held throughout. Google Princeton
`YkVOAAAAYAAJ` PA389–PA405 was the second witness on every leaf. It supplied every line end or start that the archive
clips (the right edge of n232, n234, n236 and n238; the left edge of n235 and n237) and every foot. Tesseract column OCR
was diffed against the twin on both columns of every leaf.

- Reads: `data/briefs/9179-PLATE-READS-D.json`.
- Floss rows: `data/briefs/9179-PLATE-NOTES-D.tsv`, 124 rows: 71 `vl`, 1 `vl-prose` and 52 `fn`. Of these, 122 are
  placeable and 2 are filed UNPLACED (n232 g and h, below).
- A scratch-tree dry run of the injector placed 122 of 124 and skipped the 2 unplaced, as designed.
- TEI divergences: `data/briefs/9179-PENDING-TEI-PATCHES-D.md`. None is filed; three sites were considered.

**Expected verifier mismatch until the merge** ("note markers — Latin 0, English k"):

| chunk | k | ratio |
|---|---|---|
| 0015 | 9 | 1.45 |
| 0016 | 4 | 1.41 |
| 0017 | 5 (4 `fn` + the `vl-prose` n235 10) | 1.47 |
| 0018 | 22 | 1.41 |
| 0019 | 11 | 1.47 |

Against the scratch-injected Latin, `verify-english` reports nothing for 0015–0019. The ratio counts words with all
markers stripped.

**Negations (7a), counted by script per § on both sides and equal everywhere:**

| chunk | negations | by § |
|---|---|---|
| 0015 | 42 | II 4, III 3, IV 13, V 13, VI 8, VII 1 |
| 0016 | 65 | I 3, II 3, III 29, IV 30 |
| 0017 | 54 | V 28, head 2, I 8, II 11, III 4, IV 1 |
| 0018 | 45 | V 8, VI 6, VII 10, I 8, II 4, III 9 |
| 0019 | 38 | IV 25, V 13 |

*nesciendo / nescire / nescitis*, *noluit / nolunt* and *nihilum* are not in the rule's list. They were rendered without an
added English negative where English allows it:
- "by unknowing", "to be ignorant of" (0396A–C);
- "are unwilling" (0397A);
- "was unwilling to have done" (0400B, 0402B);
- "Are ye ignorant" (0403D).

*nihilum* "nothing" (0396A) is counted on both sides. *imo* is "or rather", not "nay". Of the negations, *nihil aliud …
nisi* is kept as "nothing else … except", and *non nisi* as "not except" (0398C).

**`[var:]` fired: 6.** All columns are plate-read. Each quotation was collated against `sources/vulgate/clementine-flat.txt`:
- **0392A** *Maledictus omnis qui pependit in ligno*: the Vulgate has *qui pendet in ligno* (Gal 3:13; Dt 21:23 has
  *maledictus a Deo est qui pendet*). This is a tense difference, the same class as 0008's *Apparuit*. Floss's NOTA d gives
  *Deuter.*, but the wording is Galatians, so the var quotes Galatians' clause.
- **0392A** *qui est super omnia benedictus in secula*: the Vulgate (Rom 9:5) has *super omnia **Deus** benedictus*. The
  omission of *Deus* is the divergence.
- **0394A** *quos praescivit, et praedestinavit secundum propositum gratiae suae, conformes imaginis Filii sui*: the
  Vulgate (Rom 8:29) has *Nam quos praescivit, et praedestinavit conformes fieri imaginis Filii sui*, without *secundum
  propositum gratiae suae*.
- **0398D** Rom 8:28: *his, qui secundum propositum vocati sunt*. The Vulgate has *vocati sunt **sancti***. The other
  differences in 8:28–30 do not change the sense and are not marked: *quos ante praescivit* against *quos praescivit*;
  *illos / ipsos* against *hos*; *quoniam* against *Nam*.
- **0399A** Eph 1:5: *secundum placitum voluntatis suae*. The Vulgate has *secundum propositum voluntatis suae*. The rest
  of the Ephesians text (1:3–11) is an Old Latin form, which Augustine's text also has. It differs throughout in wording
  that keeps the sense, so these are not marked: *in Christo Jesu*; *sine macula* (Vulg. *immaculati*); *praedestinans*
  (Vulg. *Qui praedestinavit*); *ad laudem*; *in nos*; *ostendens nobis* (Vulg. *ut notum faceret nobis*); *ad
  dispositionem … ut restaurentur* (Vulg. *in dispensatione … instaurare*); *super terram*; *propositum Dei ab eo, qui
  omnia operatur*. One `[var:]` marks the sense change. ⚑ The coordinator may want more.
- **0404A** Rom 11:5: *reliquiae per electionem gratiae*. The Vulgate has *secundum electionem gratiae*. Eriugena's own
  paraphrase a line later (0404B) has *secundum*.

Quotations checked and found not divergent:
- Isa 53:1, Job 10:8, Ps 33:16, 1 Cor 1:19 (*sapientum/prudentum* is spelling only), 1 Cor 3:19 (*enim* omitted), Ex 3:14,
  2 Cor 5:21, Ps 111:7, Ps 18:13 (*enim* added).
- John 16:11, 10:26, 10:29; Ps 110:2; 2 Cor 2:16 (the halves are reversed, as in his syntax); Rom 8:30 as Augustine
  quotes it (*ergo … ipsos*); Rom 11:29 (*enim* omitted).
- Rom 11:1, 2, 4, 6, 7 (*plebem* for *populum* gives the same sense); Eph 1:4–5 at 0404B (put into the third person to
  fit his syntax).
- *Tota die extendi manus meas ad populum non credentem, et contradicentem* (0403C) is Rom 10:21's citation of Isaiah,
  not Isa 65:2 as the Clementine prints it, and Floss's NOTA b says *Isai. LXV, 2*. No var: Paul's form, quoted through
  Augustine.

No `[sic:]`, no `[cj:]`, no `[d:]` was fired.

## Standing decisions for this range

- ***a contrario***. GLOSSARY B gives "by contrast" (the trope). It is used wherever something is *intelligitur*,
  *dicitur*, *accipitur* or *praedestinavit* "a contrario" or "e contrario". Examples: 0391C, 0392A, the Cap. X head,
  0394B, 0394D, 0397A, 0398A ×2, 0402C ×2.
  - Where *a contrario* names the dialectical *locus* or *sedes* itself, it is rendered "from the contrary". This applies
    to *a similitudine, a contrario, a differentia* (0390D), *argumentorum … quod sumitur a contrario* (0391B), *qui locus
    a contrario videretur*, *quomodo a contrario sumitur* (0393B), and *loco, qui dicitur a contrario*, *de loco, qui est
    a contrario* (0394A). There it is a source a word is taken from, not a way of understanding it. ⚑ TERMS.
  - *a simili* (0398A) "from the like", paired with "by contrast".
- **Seats and places.** *sedes* "seat"; *locus* "place"; *similitudo* "likeness" (R1); *contrarietas* "contrariety";
  *differentia* "difference"; *aliena, hoc est translata* "alien, that is, transferred"; *translative* "by transfer" (R1);
  *abusionis modo* "in the mode of abusion" (0391A); *abusive* "abusively" (R1).
- **Greek and grecisms.** καταντίφρασις (0393D) is kept in Greek script (E3). *enthymemata* / *enthymema* is rendered
  "enthymemes" / "enthymeme" (C's ruling). *pragmata* (0392B, printed in roman Latin letters) is kept in italic as
  *pragmata*, untranslated: "of which the *pragmata* are foreknowledge and predestination". ⚑ TERMS.
- **Pattern 17.** "thou" for the singular heretic (0400D *Esto … haeretice*; 0402A–D *dicturus es, posuisti, respondebis*;
  0402D *objicias*; 0403A *dicis*). The imperatives *Dic, reprehende* (0401C) are rendered plainly.
- **Pattern 8.** Questions the plate closes with a full stop keep it:
  - 0392B *Qua enim ratione diceretur … nihil ei transeat.*
  - 0404B–C *Quid ergo nos prohibet … intelligere;* (a semicolon)
  - 0404D *quis non videat … praedestinationem.*
  - 0405A *An forte … solent vocari.*

  Under 8b, *Dic, quaeso, utrum ista definitio … vera sit, an falsa?* (0401C) becomes "Tell me, I pray: is this definition
  … true, or false?". *Ubi, quaesumus, respondeas …, utrum … pertineat … ?* (0402C) becomes "answer to what we question:
  does it pertain …?". The verifier's question-mark count flagged three "?" that I had supplied; all three were removed to
  match the plate (0392A, 0395D, 0400C).
- ***verbum*** (0393A) "Word", capital, the Son: "through whom … in whom … in him".
- **Floss's printed brackets** are carried:
  - *G[otescalcus]* (0398B) → "G[ottschalk]".
  - *[salvae]* (0404A, VL 10 *salvae om. cod.*) → "[saved]".
- **Floss's NOTAE** are rendered as in C: *l. l.* → "the book cited"; *ibid.* → "the same"; *Cf. Prud.* → "Cf. Prudentius";
  *seqq.* → "ff."; *in fine* → "at the end"; *tract.* → "tractate"; *III Reg.* → "3 Kings".
- **Augustine's titles in the NOTAE:** *Against the Letter of the Foundation*, *On the City of God*, *On the Perfection of
  Justice*, *On the Predestination of the Saints*, *On the Gift of Perseverance*, *On the Quantity of the Soul*,
  *Enchiridion*, and *homily* 95 *on the Gospel of John* (italics as Floss prints them). In the running text, titles stay
  roman as on the plate ("the book on the Gift of Perseverance").

## 0015 (cols 0390D–0393C)

- **0390D** *Brachium Domini, cui revelatum est* ; : the plate has no "?" (the Clementine has one), so the English has none
  either: "*The arm of the Lord, to whom is it revealed*".
- **0391A** *Tertiae sedis exemplo fiunt* comes straight after the first seat. The second seat (*a contrario*) is held back
  for §§ III–VII. As printed.
- **0391D** *ab ipso … qui solus est esse* is rendered "from him who alone is being".
- **0392C** *Eodem namque modo Deus vidit, praevidit, scivit, praescivit omnia facienda … quo videt et scit eadem*: the
  clauses are reordered for English, and nothing is dropped.
- **0392D** *ita Deo alienum est, praedestinare, quae nunquam facturus* is rendered literally, "to predestine the things
  he is never going to make". The point is that God has no "future making".
- **0393A** *aliter in eo sunt ea, quae ipsa est in eis, quae sub illo sunt*: *ipsa* is feminine and its referent is not
  clear (*vita*? *universitas*?). It is rendered literally, "those things are in him which it itself is in those that are
  under him". ⚑ A crux for a human reader.
- **n232 NOTAE g, h: key misprint on the plate.** Both copies print the text keys d e f **f** g. There is a second raised
  *f* after *fecit* (0392A, 2 Cor 5:21) and a *g* after *justus* (0392C, Ps 111:7). The foot prints g = *II Cor. V, 21* and
  h = *Psalm. CXI, 7*. The two rows are filed with `found = no` and content-proposed unique anchors. **The English carries no
  `[nt:]` for them**, so that note parity holds whichever way the coordinator rules. If the coordinator places them, add
  "[nt: 2 Corinthians 5:21.]" after *he made sin for us*, and "[nt: Psalm 111:7.]" after *The just shall be in everlasting
  memory*.
- **Floss NOTA e** *Gal. III, 13, 4.* (13, 14?) and **NOTA f** *Rom. IX, 9.* (the verse is 9:5) are transcribed as printed
  and rendered "Galatians 3:13, 4." and "Romans 9:9.".

## 0016 (cols 0393D–0396C)

- **0393D** *Indictum est autem* is read as "it has been stated". *indictum* can also mean "unsaid", but *ut praediximus*
  two lines up shows the sense. ⚑ Minor.
- **0394A** *conformes imaginis Filii sui esse futuros*: the italic span is kept whole, and *esse futuros* is rendered
  "as they were to be".
- **0394B** *sinit* "allows" (also 0394D *sinit*), kept apart from *permisit* "permitted" (0394B).
- **0394B** *Non enim vident lumen oculorum interiorum pendentes*: *pendentes* is taken as "hanging in suspense"
  (wavering). "For they, hanging in suspense, do not see the light of the inner eyes". ⚑ The construction is hard.
- **0394C** *ignis ille aeternus*. The archive prints *illa* (the last letter is worn), and Princeton prints *illa*. The
  TEI has *ille*, and the English follows the TEI (E11): "that eternal fire". No patch is filed, because *ignis illa* does
  not construe.
- **0395A** Augustine, *Discite, non substantiam malum esse, sed sicut … amitti speciem*: *species* is "species" (R1),
  "the species is lost". *imperitia* is "unskill" and *peritae animae* "the skilled soul" (an etymological pair).
- **0396A–C** The *nesciendo sciuntur* passage: *nesciendo* "by unknowing", *nescire* "to be ignorant of". This keeps the
  negation count and Eriugena's term.
- **0396C** *Delicta enim quis intelligit* » (b) ! : the key follows the guillemet, and the "!" is the plate's. *delicta*
  is "offences", kept apart from *peccata* "sins".

## 0017 (cols 0396D–0399C)

- **0397A** *quid mors nisi vitae? quid supplicium nisi beatitudinis?*: the ellipsis is filled as "a defect of life", "a
  defect of beatitude".
- **0397A** *non aliud id esse, nisi unam, veramque essentiam* is rendered "is not other, except the one and true
  essence" (both negations kept).
- **0398A** *pro nescivit* is rendered "in place of: he was ignorant of them".
- **0398A n235 VL 10 (`vl-prose`)** *Eadem aut simillima aequalis manus ad marg. adscr. Hic dicit praedestinationem
  necessitatem inferre*. The `[nt:]` reads "The same hand, or a very similar contemporary one, has written in the margin:
  *Here he says that predestination brings in necessity*." Here *aequalis* means "contemporary", and Floss prints no
  closing point.
- **0398B** *G[otescalcus]* → "G[ottschalk]" (the bracket is Floss's).
- **0398C** *non quidem verba in sibi convenientia, sed plane resistentia violenter retorsit*. I read *verba* as "words not
  agreeing with him but plainly resisting him", which he twisted. ⚑ Construction.
- **0398B** *n235 VL 11 Conj., cod. nunquid*: the text's *non quod* is Floss's conjecture, and the English renders it
  (E9), "not that we could not conclude".
- **0399A** *sacramentum voluntatis suae* is rendered "the sacrament of his will". ⚑ TERMS ("mystery" would be the
  Douay-style choice).
- **0399A** *ante constitutionem mundi* is rendered "before the constitution of the world" (also 0404B). "Foundation" was
  avoided because *condere* is "found" (R1).
- **0399B** *Quis in ea non audiat praedestinationem omnimodo esse sanctorum*: *omnimodo* "in every mode".

## 0018 (cols 0399D–0403A)

- **0400A** *Isti indignantes mortui* is rendered "These, being indignant, are dead".
- **0400A** *Non perdunt, nisi ad interitum praedestinatos* is rendered "They do not destroy, except those predestined to
  destruction". *interitus* is "destruction" throughout.
- **0400B** *quod Creator noluit* is rendered "what the Creator was unwilling to have done" (twice, here and at 0402B).
- **0401A** *aut minus artare, aut plus … extendere* is rendered "either to restrict to less or to extend to more".
- **0401C** NOTA c *Rom. VII., 30.* is printed on both copies with the stray point (the verse is Rom 8:30). It is rendered
  as printed, "Romans 7:30.". ⚑ This is Floss's slip, not ours.
- **0402A** *verum est id omnino: nec aliud quidquam est praedestinare, quam …*: the plate's colon is kept: "it is true that
  this is altogether so: to predestine is nothing else whatever than …".
- **0402C** *Ubi, quaesumus, respondeas*: the subjunctive is taken as a request, "Here, we ask, answer".
- **0400A n236 NOTA j** *Augustin. l. l* is printed without a final point, and NOTA f *Augustin* without its point. Both are
  transcribed as printed.

## 0019 (cols 0403B–0405A)

- **0404A *inter, ellat*** (E12). Both copies print a broken p that looks like a comma. The sense, *interpellat* (Rom 11:2),
  is rendered "how he pleads with God against Israel". No marker is fired and no patch is filed (see the PENDING file).
- **0403D** *An nescitis in Helia quod dicit* [0404A] *Scriptura*: the English keeps the column break inside the
  quotation, "*Are ye ignorant, in Elias, what it saith* … [0404A] *the Scripture, how …*". The NOTA d key stays before
  the break, as on the plate.
- **0404A** *[salvae* ] *factae sunt* is rendered "*have been [saved]*". The bracket is Floss's (VL 10), and the key follows
  the bracket.
- **0404B** *hoc est ergo praedestinavit* is rendered "this therefore is, he predestined".
- **0405A** *nulla igitur praescientia pertinens ad electos praedestinatio non est*: the double negative is kept
  ("therefore no foreknowledge pertaining to the elect is not predestination"). Floss's NOTA a (n239, prose) objects at
  exactly this point.
- **0405A** *An forte … solent vocari.* The plate closes this question with a full stop, and the English keeps it. The
  word order is reshaped ("those who are not predestined are often wont to be called predestined by authors").

## Floss apparatus oddities (transcribed as printed, nothing emended)

- **n232 NOTAE g, h:** the text keys are misprinted (above). NOTA e *Gal. III, 13, 4.*; NOTA f *Rom. IX, 9.*
- **n232 VL 3:** no comma after *M.*, and the codex form is printed with a macron (*feruorē*). n233 VL 8 has *Corr. M,* with
  no point after M.
- **n234 VL 2** prints *Corr. B,* on both copies. B is not a siglum defined on the plate, so it is probably a misprint for
  M. Transcribed as printed. VL 8 *al. deficiens quia nec illa effectio est sed defectio* is a bare *al.* reading, so it
  is kept `vl`.
- **n235 VL 10:** the inventory's "VL 5 long prose" is in fact VL 10 (the only prose VL here) and is filed `vl-prose`.
- **n236 VL 5:** the codex form is not settled at the letter: *succure[u?]ntur* (the archive shows a dotted minim group,
  Princeton a u). Latin only.
- **n236 NOTA f** *Augustin* has no point, and NOTA j has *l. l* with no final point. n237 NOTA c reads *Rom. VII., 30.*
  n238 NOTA a reads *Rom. XI 2.* (no comma on either copy).
- **Inventory doubts settled:** n234 keys 12–14 are all printed. n235 keys 1 and 10 are printed (read on Princeton). n238
  keys 5 and 10 are printed (the archive clips them; Princeton is complete). Every leaf's VL/NOTAE count matches
  FOOT-INVENTORY.tsv.

## Seams

- **n231 (with stint C):** I took VL 4 (*accidentia*), VL 5 and NOTA c (both at *revelatum est*, the 5 before the c), NOTA
  d (*Manus tuae fecerunt me*) and NOTA e (*aures ejus in preces eorum*). VL 1–3 and NOTAE a, b are C's.
- **n239 (with stint E):** I read only col 405's first seven lines, which close chunk 0019 (*praescientia pertinens …
  solent vocari.*), and the whole foot. I took NOTA a (prose, keyed after *non est* at 0405A). No VL key stands in those
  lines. VL 1–14 and NOTAE b–l are E's (NOTA b follows *loquentem*, § VI).

## Chunks found clean at the plate

All five: 0015, 0016, 0017, 0018 and 0019 match the twin word for word on both copies. The only exceptions are three
letter-level sites where the plate itself is defective, none of them ours: 0394C *illa* (both copies), Cap. X head
*peccuta* (archive only), and 0404A *inter,ellat* (both copies).

## TERMS (stint D choices; ⚑ = may clash with a peer stint or needs the coordinator)

R1 is applied throughout: *supplicium* "torment"; *poena* "punishment"; *conditor* / *condere* "founder" / "found";
*diligere* "cherish"; *dilectus* "beloved"; *caritas* "charity"; *auctoritas* "authority"; *donum* "gift"; *largitas*
"largesse"; *felicitas* "felicity" (Cap. XI head); *beatitudo* "beatitude"; *species* "species"; *forma* "form";
*similitudo* "likeness"; *translative* "by transfer"; *abusive* "abusively"; *conficitur* "is made out"; *colligitur* "is
gathered"; *ratiocinatio* "reasoning"; *essentia* "essence"; *substantia* "substance"; *incommutabilis* / *immutabilis*
"incommutable" / "immutable"; *electio* "election"; *reprobus* "reprobate"; *damnare* / *damnatio* "damn" / "damnation";
*animus* "mind" (0391A *animorum nostrorum* "our minds"; 0397A *animum suum*).

| Latin | English (as used) | note |
|---|---|---|
| *praedestinatio*, *praedestinare* | predestination, to predestine | |
| *praescientia*, *praescire*, *praescius* | foreknowledge, to foreknow, foreknowing | |
| *praeparatio*, *praeparare* | preparation, to prepare | *gratiae praeparatio* "the preparation of grace" |
| *a contrario* / *e contrario* | by contrast; **from the contrary** where it names the *locus* | ⚑ the split is described in Standing decisions |
| *a simili* | from the like | ⚑ one site, 0398A |
| *locus* · *sedes* | place · seat | the dialectical places, Cap. IX §§ II–VII |
| *contrarietas* · *contrarius* | contrariety · contrary | |
| *alienus* (of words) | alien | *aliena, hoc est translata* "alien, that is, transferred" |
| *translatio*, *transferre* | transfer, to transfer | |
| *abusio* | abusion | ⚑ one site 0391A (*remotissimo abusionis modo*), beside B's "abusive speech" for *abusiva locutio* |
| *enthymema* | enthymeme | C |
| καταντίφρασις | καταντίφρασις (kept) | E3 |
| *pragmata* | *pragmata* (kept, italic) | ⚑ 0392B, untranslated; "the things in question" would be the gloss |
| *conjunctus* · *absolute* | conjoined · absolutely | Cap. IX § III, V |
| *defectus* · *defectio* · *deficere* | defect · defection · fall away / fail | *efficiens … deficiens* "efficient … deficient" (Augustine) |
| *privatio* | privation | |
| *corruptio* · *corrumpere* | corruption · corrupt | |
| *interitus* | destruction | ⚑ *ad interitum* throughout (0398A, 0399C–0400B); never "perdition" |
| *gehenna* | gehenna | *filii gehennae* "sons of gehenna"; Floss *poenae gehennales* "punishments of gehenna" |
| *sinere* · *permittere* | allow · permit | kept apart 0394B |
| *delicta* | offences | ⚑ one site 0396C (Ps 18:13), kept from *peccata* "sins" |
| *sacramentum* | sacrament | ⚑ one site 0399A (Eph 1:9) |
| *constitutio mundi* | the constitution of the world | ⚑ 0399A, 0404B; "foundation" avoided because of *condere* |
| *placitum*, *bonum placitum* | good pleasure | Eph 1:5, 9 |
| *reliquiae* | remnants | Rom 11:5 |
| *tractatores* (*verbi Dei*, *Scripturae*) | treaters | ⚑ 0404B, 0404C; "expositors" would be freer |
| *nesciendo* · *nescire* | by unknowing · to be ignorant of | ⚑ kept negative-free for 7a; Eriugena's term |
| *nihil* (privation) | nothing | *non nihil, sed aliquid* "not nothing, but something" |
| *definitio* · *conversio* | definition · conversion | Cap. XII (the logical conversion of the definition) |
| *gratuitus* | gratuitous | |
| *relicti* | ~~the forsaken~~ **those left** (blind fix B F8; "forsake" is *deserere*) | 0399C *electis per gratiam, relictisque per justitiam* |
| *Gotescalcus* | Gottschalk | *G[otescalcus]* "G[ottschalk]" |
| *sanctus Augustinus* | saint Augustine | lower-case, as C |
| *Pessime docet* · *Male docet* (Floss) | He teaches very badly · He teaches badly | |

## Harmonisation R2

Round-2 harmoniser, 2026-12-09. Rulings in `translate/eriugena-e7-praedestinatione/GLOSSARY.md` § R2; full method and counts in `HARMONISE-R2.md`. Targeted replacements only; Latin untouched; negations unchanged except where noted.

| chunk | site | ruling | was | now |
|---|---|---|---|---|
| 0015 | 0391C | contrario | rightly understood by contrast, | rightly understood from the contrary, |
| 0015 | 0392A | contrario | Rightly therefore by contrast [0392B] | Rightly therefore from the contrary [0392B] |
| 0015 | 0393C head | contrario | that it is to be understood by contrast when | that it is to be understood from the contrary when |
| 0016 | 0394B | contrario | understand it altogether by contrast, | understand it altogether from the contrary, |
| 0016 | 0394C | contrario | except by contrast? | except from the contrary? |
| 0017 | 0396D | contrario | unwilling to understand by contrast, | unwilling to understand from the contrary, |
| 0017 | 0398A | contrario | it is said by contrast, he foreknew | it is said from the contrary, he foreknew |
| 0017 | 0398A | contrario | By contrast: he predestined | From the contrary: he predestined |
| 0018 | 0402C | contrario | is taken by contrast. | is taken from the contrary. |
| 0018 | 0402C | contrario | By contrast therefore he willed | From the contrary therefore he willed |
| 0017 | 0398C | eligere | in those whom God chose to possess | in those whom God elected to possess |
| 0017 | 0399A | eligere | as he chose us in him | as he elected us in him |
| 0019 | 0404B | eligere | *he chose in Christ | *he elected in Christ |
| 0019 | 0403B | torquere | justly tortures the impious | justly racks the impious |
| 0019 | 0403B | torquere | it would not torture, but | it would not rack, but |
| 0015 | 0392A | n232 g | he made sin for us*. For who doubts | he made sin for us* [nt: 2 Corinthians 5:21.]. For who doubts |
| 0015 | 0392C | n232 h | *The just shall be in everlasting memory*. For in | *The just shall be in everlasting memory* [nt: Psalm 111:7.]. For in |
| 0015 | 0392D | praecedere | by no interval of time [0392D] went before, | by no interval of time [0392D] preceded, |
| 0016 | 0394A | constituere | whether in establishing the substance | whether in constituting the substance |
| 0016 | 0395D | constituere | consequences established in death | consequences constituted in death |
| 0018 | 0401D | vitium | otherwise it is altogether faulty | otherwise it is altogether vicious |
| 0018 | 0401D | vitium | lacks faults of this kind | lacks vices of this kind |
| 0016 | 0395B | foedus | and that is called foul which | and that is called hideous which |
| 0016 | 0395C | foeditas | corruption of beauty is foulness | corruption of beauty is hideousness |
| 0016 | 0395B | decus | the comeliness of the right will, by which | the seemliness of the right will, by which |
| 0016 | 0395B | honestas | by the honesty of the right will | by the comeliness of the right will |

- **n232 NOTAE g, h** placed by content (coordinator): TSV D rows set to placed; `[nt: 2 Corinthians 5:21.]` (0392A) and `[nt: Psalm 111:7.]` (0392C) added. 0015 k 9 → 11.
- **0398A *a simili*** "from the like" confirmed (coordinator).
- *pragmata* (0392B), *abusio*, *sacramentum*, *constitutio mundi*, *tractatores*, *nesciendo*, *delicta*, *interitus*: accepted as used (GLOSSARY § R2, last row).

## Blind fixes (E7 blind fixer, 2026-12-09; record `translate/eriugena-e7-praedestinatione/BLIND-FIXES.md`)
Reader B. Negation counts unchanged in every chunk.
- **0395B (0016) B F3** *corruptio fortitudinis ignavia*: "sloth" → "cowardice" (*desidia* "sloth" at 0381C; ruling 3).
- **0396B (0016) B F2** *Nemo autem* [vl: 9 | al. *ergo*]: "Let no one then seek" → "But let no one seek" (E9: Floss's printed *autem*, not the *al.*).
- **0399C (0017) B F8** *relictisque per justitiam*: "the forsaken" → "those left" (ruling 3; TERMS row above amended).
- **0399C (0017) ruling 3** *erroris sui perfidiam conatur astruere*: "tries to build up the perfidy" → "tries to maintain the perfidy".
- **0404A (0019) B F1** *qui non curvaverunt genua* [vl: 9 | al. *genu*]: "the knee" → "the knees" (E9).
