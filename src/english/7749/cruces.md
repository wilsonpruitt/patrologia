# *De unitate et uno* (PL 63.1075A–1078D), cruces

One chunk, translated 2026-12-02 in a single Opus stint (Boethius queue A3): plate read, re-chunk, sentence anchors,
translation and verify in one pass. `verify-english.mjs 7749`: OK.

**Apparatus fired: 0 `[nt:]` · 0 `[cj:]` · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]`.**

**Plate: both pages read this stint, word by word.** Our copy `raw/scans/pl063/pl063.pdf` (archive.org `patrologiaecurs12goog`),
PDF page = (column + 7)/2, corners first: p541 (1075/1076), p542 (1077/1078); 300 dpi in column strips, 600 dpi on the doubtful
sorts. p540 (1073/1074, the Murmellius catalogue) and p543 (1079/1080, *De arithmetica*) confirm the work's bounds: it opens under
its own full-width title *AN. MANL. SEV. BOETII DE UNITATE ET UNO.* at the head of p541 and ends in col 1078 above blank space.
Neither page is clipped. **No foot-of-page apparatus of any layer on either page, no raised key in the text or the title, and
no editor's note on authorship** (coverage `full`, a checked zero). Running head of p542: *LIBER DE UNITATE ET UNO.*
**One TEI patch** (1078A, below); otherwise our TEI agrees with the plate at every word. Reads in
`data/briefs/7749-PLATE-READS.json`.

The work's attribution is not settled here; the byline is Migne's heading.

## §0 · GLOSSARY: one English rendering per term

| Latin | English | note |
|---|---|---|
| *unitas* | unity | pl. *unitates* "unities" |
| *unum*, *unus/una* | one, the one | *unum esse* "to be one" |
| *unio* / *unitio* / *unire* | union / uniting / to unite | *unio* and *unitio* are two printed words, kept apart; *unitas* (1077A, participle of *unire*) "united" |
| *esse* / *essentia* / *existentia* | being / essence / existence | |
| *forma* / *materia* | form / matter | |
| *constituo*, *constitutio* | constitute, constitution | |
| *separatio* / *destructio* | separation / destruction | |
| *conservo* / *custodio* | preserve / keep | |
| *retineo* / *colligo* | retain / gather | |
| *dividi*, *spargi*, *multiplicari* | be divided, be scattered, be multiplied | |
| *permutatio* / *mutatio* / *mutabilitas* | alteration / change / mutability | three printed words, three renderings |
| *multiplicitas*, *diversitas* | multiplicity, diversity | |
| *subtilis* | subtle | |
| *spissus*, *spissitudo*, *spissatur*, *inspissatur* | dense, density, is made dense, is thickened | *crassitudo* "thickness" kept apart |
| *obscurus*, *obscuritas*, *obscuratur* | dark, darkness, is darkened | the light figure governs; *clarus* "clear", *lucidus* "lucid" |
| *rarior* / *strictior* / *constringitur* | rarer / tighter / is constricted | |
| *lumen* | light | |
| *intelligentia* | the intelligence | |
| *anima rationalis / sensibilis / vegetabilis* | rational / sensible / vegetable soul | |
| *virtus* | power | 1078B *consensus virtutis* "agreement in virtue" (moral sense) |
| *aptitudo* | aptitude | |
| *elongatio* | distance | *remotior / remotissima* "more remote / most remote" kept as such |
| *defectus* | failing | |
| *degeneratio*, *minoratio* | degeneration, diminution | |
| *cognitio* / *scientia* / *intellectus* | cognition / knowledge / understanding | |
| *quantitas discreta / continua* | discrete / continuous quantity | *quantus* "quantified" |
| *aggregatio* / *disgregatus* | aggregation / disaggregated | the printed pair kept as a pair |
| *multitudo* / *magnitudo* / *pluralitas* | multitude / magnitude / plurality | |
| *continuitas* / *continuatio* / *continuum* | continuity / continuation / the continuous | |
| *dicitur / dicuntur unum* | is said / are called one | |
| *ratio* (1078B) | reason | *ratione consortii* "by reason of fellowship" |
| *natio* / *gens* / *tribus* | nation / race / tribe | *populus* (1078A) "a people" |
| *mos* (1078B *more*) | conduct | |

Second person: 1078C *signaveris* is singular, so "thou hast marked off" (style 17).

---

## §1 · Cruces

- **1075B** *Unitio autem non fit nisi ab unitate qua est, ab unitione quod erat unum dissolvitur.* The second clause has no
  connective, and as printed it says that what was one is dissolved *from uniting*, where the argument (separation destroys, *Soluta
  autem unione, destruitur*) wants dissolution from the loss of uniting. Printed thus on the plate; rendered literally, "from
  uniting, that which was one is dissolved". Something has probably fallen out; no conjecture offered in the text.
- **1075B** *Unum esse et unum inseparabiliter comitantur se*: two members that are nearly the same words. The sense the paragraph
  argues (being and the one go together, *ex quo res habet esse, una est*) suggests *Esse et unum*, but the plate prints *Unum esse
  et unum*. Rendered "To be one and one".
- **1075C (polarity) — *et nihil eorum quae sunt appetit esse, sed omnia sicut appetunt.*** As printed, the clause says nothing that
  is desires to be, and the next sentence says that things cannot have being except as one and so all tend to the one. The *sed*
  clause also has no object (*sicut appetunt* what?). Words have evidently been lost, but which words is not recoverable from the
  page, so no `[cj:]`. The *nihil* is carried: "none of the things that are desires to be, but all things as they desire."
- **1075D** *quia omnis quae facit aliquam rem contrariam agenti, facit contrariam factae rei*: *omnis … quae* has no expressed noun
  (perhaps *causa* or *virtus*); obscure. Rendered literally, "everything which makes some thing contrary to the agent makes [it]
  contrary to the thing made".
- **1076A (polarity) — *ita ut in quadam materia sit habens principium, ut in generatis, et finem, in quodam vero ut in creatis
  principium et finem*.** As printed, created things are given beginning AND end, the same as generated things, so the contrast the
  sentence sets up (*in quadam … in quodam vero*) distinguishes nothing; and 1076A–B goes on to say the heavenly bodies *carent fine,
  quia perpetua sunt*, against generated things *quae habent principium et finem*. The expected reading is *principium et non finem*
  for the created. Rendered literally, the "beginning and end" both carried. Declined as a `[cj:]` because the sentence's word order
  is disturbed throughout (*et finem* stands after *ut in generatis*) and the place of the lost word is not certain; the crux records it.
- **1076A** *sicut haec et illa*: "as this and that", literal.
- **1076C** our copy prints *uuitas* for *unitas* (*Sed quia uuitas subsistens*, 600 dpi, a turned *n*); **1076D** *miuorationis* for
  *minorationis*, same shape; **1077A** *qnantitatem* for *quantitatem*. Our TEI reads the word each time. Turned or worn sorts of
  OUR copy that the TEI does not share (the A1/A2 *a iis* class): no marker, no patch, rendered as the word.
- **1076C–D** *quousque pervenietur ad materiam quae sustinet quantitatem, scilicet, substantiam hujus, quae quia … remotissima est,
  et … opposita … quoniam illa est subjectum …*: *hujus* has no clear referent ("the substance of this", literal), and the
  relative *quae* never reaches a verb of its own. Rendered literally; the English sentence is as incomplete as the Latin.
- **1076D** *fit degeneratio, sive simplicitatis et minorationis suae virtutis*: the genitives hang loose after *sive*. Rendered "a
  degeneration, or [one] of simplicity and of the diminution of its power", the bracket ours.
- **1077B** *ad ultimum autem finis est forma corporis, hic non accidit*: *hic* where *hoc* is wanted; rendered "this".
- **1077C** *tantùm* (with the grave accent) on the plate; TEI *tantum*. Accent normalization, nothing at stake.
- **1078A** *aliud simplicium cognitione unum, ut angelus et anima, quorum unumquodque est unum conjunctione materiae et formae*:
  *cognitione* "by cognition" sits oddly beside the explanation that follows (one by conjunction of matter and form), which would
  fit *compositione*. Printed *cognitione*; rendered "by the cognition of simples".
- **1078A — TEI PATCH `propositione`.** The plate prints *Alia dicuntur **propositione** unum ut rector navis* (p542, col 1078 line 8,
  every letter clean at 300 and 600 dpi); Corpus Corporum's TEI had *praepositione*. The TEI's own line breaks match this setting line
  for line, so this is the transcriber's normalization, not a second printing. Patched in `data/tei-patches/7749.json`, re-chunked
  and re-stamped before translating. *pro-* for *prae-* is an attested medieval spelling (*propositus* = *praepositus*), so under
  Pattern 9 it is no defect; rendered with the literal sense of the printed compound, "by setting-before" (set before, set over),
  which the example (ship's master, city's governor, *similitudine officii*) makes plain.
- **1078B** *ut ens, intellectus et res, aliquid et vocabulum unum genus*: a bare list with no verb, obscure. Literal.
- **1078B** *ut participatione speciei plures homines unus*: verbless; "many men [are] one", the bracket ours.
- **1078B** *ut multitudinis credentium erat cor unum et anima* (Acts 4:32): the Vulgate has *cor unum et anima una*. The printed text
  lacks the second *una*; the sense is unchanged ("one heart and soul"), so no `[var:]`. *qui adhaeret meretrici unum corpus
  efficitur* (1 Cor 6:16) and *spiritus, aqua et sanguis* (1 John 5:8) agree with the Vulgate.
- **1078B** *Alia dicuntur unum more, sed hoc duobus modis, vel quia …* — the second member is a separate printed sentence (*Vel
  secundum consensum ejusdem vitii …*); punctuation kept.
- **1078C** *Quaecunque enim sunt idem quod sunt ut vera unitate esse nituntur, ut eam simulando nituntur.* *ut … ut* most likely
  "either … or" (by true unity, or by imitating it), but that is an interpretation; rendered "as … as", literal.
- **1078C (polarity) — *nihil interest, quia illae disgregatae sunt et illae continuae*.** As printed: there is no difference between
  the unities of discrete and of continuous quantity, *because* the ones are disaggregated and the others continuous. The *quia*
  clause names a difference while the main clause denies one; *nisi quia* ("except that") would make it say what the next sentences
  argue (continuous comes from discrete, both have one root). Rendered literally, the *nihil* carried. No `[cj:]`: the reading
  "there is no difference in the unities themselves, since the difference is only of arrangement" also stands, so it is uncertain,
  not false.
- **1078D** *ipsum corpus erit spissius et magis quantum, ut lapidis*: genitive *lapidis* against nominative *aer* in the balancing
  member; rendered "as of stone" and "as air".

## §2 · Polarity read (own range)

Read the pair against each other for every negation, all carried: 1075A *nec potest … nisi*, *nec quanta nisi*, *Non solum*,
*nullum esse … nisi*, *non est nisi*; 1075B *non permanet, nisi*, *non est aliud*, *non nisi unitate*, *non fit nisi*, *fit non unum*;
1075C *nihil eorum*, *non possunt nisi*, *non habet esse nisi*, *non tenet … nisi*; 1075D *ne materia*, *non unitur*, *non potest*;
1076A *non habet principium neque finem, nec … nec*, *Sicut non divisibile*; 1076B *non adaequatur*, *non retinetur*; 1076C *non
multiplex, nec divisibilis*; 1076D *non est dictus nisi*; 1077A *non habens*; 1077B *non accidit*, *non per materiam*, *non ita*;
1077C *Non enim est possibile*, *nec ad tertiam*, *nec tamen*; 1077C–D *non est illius virtutis*, *non propter lumen*, *non uno
modo*; 1078C *non est nisi*, *nihil interest*, *non est nisi ex discreto*, *non est in continuo, nisi*, *non adveniat … nisi*; 1078D
*non venit … nisi*. Comparatives checked: 1076B *propinquior … magis una*, *remotior … multiplicior*; 1077B *sublimior … subtilior*,
*inferior … spissior*; 1077D *secunda minus … quam prima*; 1078D *magis quantum* / *minus quantum*. Three sites where the plate's
sentence contradicts its neighbour, all Migne's (or his copy-text's) and all logged above: 1075C *nihil … appetit esse*, 1076A
*principium et finem* for the created, 1078C *nihil interest, quia*. No repair hidden in the English. Chunk 0000 read in full.

## §3 · Blind polarity read (Opus, 2026-12-02): four source-side sites, none ours

The blind reader read all 66 sentences against the Latin without the cruces or the plate, and found four places where the
printed sentence contradicts its neighbour, every one in the source and none in our English (60 negation sites checked, 3
privatives, 8 comparative chains). All four are logged above and the English keeps the printed words in each:
**1075B** *ab unitione … dissolvitur* ("dissolved by uniting", against the surrounding sense: expect *separatione*);
**1075C** *nihil eorum quae sunt appetit esse*; **1076A** *in creatis principium et finem* (expect *et non finem*);
**1078C** *nihil interest, quia* (expect *nisi quia*). The three plate-read sites (the whole work was read at the plate in the
translating stint) are Migne's printing or his copy text's, not our digitization. Also noted by the reader and not polarity:
1078A *propositione unum* may stand for *proportione* (the analogy of the ship's ruler and the city's governor); the English
renders the printed word, as the TEI patch above records.

