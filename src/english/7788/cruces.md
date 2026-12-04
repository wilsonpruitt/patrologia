# *De syllogismo hypothetico* (text 7788, work 2795; PL 64.831B–876C), cruces

Printed by Migne among the logical works of Boethius (title block *AN. MANL. SEV. BOETII / DE SYLLOGISMO HYPOTHETICO / LIBRI DUO. /
LIBER PRIMUS.*; running heads *AN. MANL. SEV. BOETII* / *DE SYLLOGISMO HYPOTHETICO.*). Two books: Book I 831B–859A/860A, Book II
859B–876C (under the head *LIBER SECUNDUS.*), ending *Hic operis longitudinem terminemus.* above the title of *De divisione*.
Stint 1 (C5a, Opus, 2026-12-03): plate read of every page of the work (three copies, two printings) for paragraph breaks, notes,
Greek and figures; letter-by-letter collation of cols 831B–840D; fourteen TEI patches; chunk; sentence anchors (stamped once:
93 paragraphs, 825 sentences); sentences s1–s124 of chunk 0000 (cols 831B–839B, 3,567 of 8,010 Latin words) translated.
Later stints append below under their own headings and KEEP §0–§2.

**Apparatus fired in s1–s124: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 3 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**

## ⚠ CHUNK 0000 IS ONE PRINTED PARAGRAPH OF 8,010 WORDS (read this first)

The plate sets only **three indented first lines** in the whole work: the opening *Cum in omnibus* (831B), Book II's *Conditionalium
propositionum* (859B), and *Ac de his quidem* (873B, after the full-width list of sixteen propositions). All three are already
paragraph starts in the TEI, so no paragraph patch was written (never invent a break). Every other set-off block is a **list** of
propositions (849C, 852D–853A, 853A–B, 855D–856A, 863C–D, 867D, 868B–C, 873A–874B), set flush or with a hanging indent, and the text
after each resumes **flush**: the TEI carries each as a `<list>` and the chunker cuts at them, which is why Book I runs to six chunks.
Book I from 831B to the first list (849B) is therefore **one printed paragraph of 8,010 words** (chunk `0000`, `⟦p1⟧ ⟦s1⟧`–`⟦s287⟧`),
over the 1,600-word line, and it stays whole.

So the stints split **by sentence**: `src/english/7788/0000.md` holds the frontmatter, the head and `⟦p1⟧ ⟦s1⟧`–`⟦s124⟧`, ending at
839B *Ac de connexis quidem ista sufficiant.* (the close of the treatment of connected propositions). **Stint 2 APPENDS `⟦s125⟧`
(*Disjunctivae vero propositiones semper ex contrariis constant*) onward to the end of the SAME paragraph line** (`⟦p1⟧` must not be
repeated, nor a second paragraph opened). `verify-english` fails until the paragraph and the other twelve chunks are done.

## ⚠⚠ THE SCAN: our copy lacks cols 835–838, 863–864 and 867–878, and repeats others out of order

- **Our scan** `raw/scans/pl064/pl064.pdf`: p421 = 831/832, p422 = 833/834, **then p423 = 839/840** (the leaves for 835–838 are not in
  the PDF), p424–p432 = 841/842 … 857/858, p433 = 859/860, p434 = 861/862, then **re-photographs out of order**: p435 = 843/844,
  p436 = 845/846, p437 = 843/844, p438 = 865/866, p439 = 847/848, p440 = 849/850, p441 = 851/852, p442 = 853/854, p443 = 855/856,
  p444 = 857/858 (corners read on every page; pixel-different photographs of the same setting). Absent: 835–838, 863–864, 867–878.
  (The brief's warning was right in kind; the missing range is not exactly 859–876: 859–862 and 865–866 are present.)
- **Third copy** `raw/scans/pl064-w3/pl64-w3.pdf` (Google scan of the **first printing**, same setting): **PDF page = (column + 13)/2**,
  corners read on p424 = 835/836, p425 = 837/838 and p436–p444 = 859/860 … 875/876. Cols 835–838 were collated on it; cols 859–876C
  were read on it. It carries a reader's pen underlinings (*quia*, *quoniam*): not print.
- **Second printing** `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`: **PDF page = (column − 9)/2**, corners read p411 = 831/832
  through p415 = 839/840. Different typeface, same line setting in these columns. Checked at the sites below, not collated in full.
- **The TEI's copy-text is the FIRST printing** (it carries the first printing's worn and dropped sorts at 832C, 833A, 834C, 836B,
  837D, 839C, 839D).

## Titles and bounds (reported, NOT changed)

- Book heads: *LIBER PRIMUS.* → "BOOK ONE." (as 7781); *LIBER SECUNDUS.* → "BOOK TWO." The general title *DE SYLLOGISMO HYPOTHETICO
  LIBRI DUO* is the work's, not a chunk head.
- **The list at 873A–874B** is set across BOTH columns (full width) under 873/874, after 874B *cum propriis proposuimus exemplis.* The
  TEI places a bare `<pb n="0873"/>` before it and `0873B` again after it, so chunk 0012's first anchor is `[0873]` and `[0873B]`
  appears twice in the work (once in 0011, once in 0012). That is the TEI's way of marking a block that belongs to both columns; the
  anchors are left as the chunker emitted them (hard rule 1). Flagged for the orchestrator.

## §0. GLOSSARY (whole work; read ahead in all the Latin; later stints keep these renderings)

Siblings adopted: 7784, 7772, 7781, 7773. Where a term is theirs it is marked so.

| Latin | English | Notes |
|---|---|---|
| *syllogismus; categoricus / praedicativus; hypotheticus / conditionalis* | syllogism; categorical / predicative; hypothetical / conditional | 7781. The text's own glosses kept as glosses: *categoricus … id est praedicativus* "categorical, that is, predicative" |
| *propositio; enuntiatio; enuntiare; proponere* | proposition; enunciation; to enunciate; to propose | 7781/7772 |
| *assumptio; assumere* | assumption; to assume | the second premise. *si c terminus assumatur* "if the term *c* is assumed"; *assumamus, atqui …* "let us assume: but …" |
| *conclusio; concludere* | conclusion; to conclude | |
| *complexio* | complexion | a pairing of premises (Book I 856–860, Book II passim). *sexdecim complexiones* "sixteen complexions"; *complexio nullam faciet …* |
| *collectio; colligere; collectibilis / incollectibilis / complectibilis* | collection; to collect; collectible / uncollectible / complectible | 872B *quatuor collectiones*; 863C *nulla est complectibilis* |
| *consequentia; consequens; consequi; sequi; comitari; comes* | consequence; the consequent; to follow on; to follow; to accompany; companion | 7781/7784; *consequi* + accusative "follow on to" (838C–D *consequi veritatem* "follow on to the truth") |
| *praecedens; praecedere; antecedere* | the preceding; to precede; to go before | *praecedens* is NOT "antecedent" (835D–836A *praecedentem dicimus* "we call the preceding") |
| *conditio; conditionalis* | condition; conditional | |
| *connexio; connexus; connectere* | connexion; connected; to connect | *per connexionem* "through connexion"; *in connexis* "among connected propositions" |
| *disjunctio; disjunctus; disjunctivus* | disjunction; disjoined; disjunctive | (7781's *repugnantia* is "incompatibility"; not this word) |
| *conjunctio; conjungere; conjunctus; jungere; copulare; copulatio; committere* | conjunction; to conjoin; conjoined; to join; to couple; coupling; to commit | *conjunctum* (836B) "a conjunct"; *ex … committitur* "is committed from" |
| *simplex; compositus; non simplex* | simple; composite; non-simple | |
| *terminus* | term | *b terminus* "the term *b*"; *terminorum positio* "the position of the terms" |
| *figura; modus* | figure; mode | *prima figura* "the first figure"; *primus modus* "the first mode"; *hoc modo* "in this mode" |
| *aequimodus; inaequimodus / non aequimodus; aequimode / non aequimode* | equimodal; non-equimodal; equimodally / non-equimodally | Book II (859B ff.); *non aequimode praedicari* "to be predicated non-equimodally" |
| *affirmatio; negatio; affirmativus; negativus; affirmare; negare; denegare; abnuere* | affirmation; negation; affirmative; negative; to affirm; to deny; to deny utterly; to refuse | *si c terminus abnuatur* "if the term *c* is refused" |
| *ponere; positio; tollere; interimere; destruere* | to posit; position; to take away; to destroy; to destroy | *altero posito alterum tollitur, et interempto altero ponitur alterum* "one being posited the other is taken away, and one being destroyed the other is posited" |
| *necessitas; necessarius; necesse est* | necessity; necessary; it is necessary | |
| *ratus* | fixed | 847D *rata consequentia* "a fixed consequence"; 865D, 872B *rata conclusio* "a fixed conclusion" |
| *demonstratio; demonstrare; probatio; probare; fides* | demonstration; to demonstrate; proof; to prove; assurance | 7781 *fides* "assurance" |
| *contrarius; contrarietas; medietas; immediatus; medietate privati* | contrary; contrariety; middle; immediate; deprived of a middle | 834C *contrariorum medietatibus* "the middles of contraries"; 861B *medietate privati* |
| *disperatus* | disparate | 834D *Disperata … voco* "Disparates I call" |
| *impossibilis; impossibilitas* | impossible; impossibility | |
| *genus · species* | genus · species | Tier B |
| *secundum accidens; natura* | according to accident; nature | 835B *consequentiam naturae* "a consequence of nature" |
| *hypothesis* | hypothesis | 833D |
| *institutio Categorica* | the Categorical instruction | 7781 *institutio* "instruction"; 834B *categoricae institutionis primi libri* "of the first book of the categorical instruction" (lower case as printed), 835A *primo institutionis Categoricae libro* "in the first book of the Categorical instruction" |

## §1. CONVENTIONS

- **Letter schemes** (*si est a, est b*) are TEXT, set in the English with the letters in italic as Migne prints them (*a*, *b*, *c*,
  *d*), punctuation outside the italic. One English form for each Latin form, regardless of the Latin word order: *si est a* and *si a
  est* → "if *a* is"; *si non est a* → "if *a* is not"; *cum sit a* / *cum est a* → "when *a* is"; *esse b* → "that *b* is"; *non esse b*
  → "that *b* is not"; *erit b* → "*b* will be"; *si non fuerit a* → "if *a* shall not have been"; *atqui* → "but"; *igitur* → "therefore".
  ⛔ The lists (849C, 853A, 856A, 863C–D, 867D, 868B–C, 873/874) are TEXT, not figures: they stay in their own paragraphs, one English
  line per printed line.
- **Example propositions** run on without quotation marks, as printed. The stock examples: *homo animal est* "man is an animal";
  *si homo est, animal est* "if it is a man, it is an animal"; *cum homo sit, animal est* "when it is a man, it is an animal"; *si dies
  est, lux est* "if it is day, there is light"; *lucet* "it is light"; *dies est, lux est* "it is day, there is light"; *si ternarius est,
  impar est* "if it is a three, it is odd". The terms of Book II (*animal, animatum, inanimatum, sensibile, insensibile, rationale,
  irrationale, mortuum, homo, medicus, artifex, niger, albus, aeger, sanus, invitale*): animal, animate, inanimate, sensible, insensible,
  rational, irrational, dead, man, physician, craftsman, black, white, sick, healthy, lifeless.
- **Words cited as words.** 835A *si conjunctione et cum* → "by the conjunction *if* and by *when*": English carries the pair, so the
  English words stand in italics; the examples that follow use the same "if"/"when".
- **Greek.** One phrase, 841C Περὶ ἑρμηνείας, kept in Greek script as 7781 does ("the book … Περὶ ἑρμηνείας"); read at 900 dpi on our
  scan p424 and agreeing with the TEI. The chunker strips the `<foreign>` tag and keeps the text.
- **Names as printed:** Aristotle, Theophrastus, Eudemus (no other names in the work).
- **Thou/you (Pattern 17, by number).** The dedicatee is addressed in the singular (*tecum, tui, tuae, percepisses, quaerebas, tibi*) →
  "thee, thy, thou". The generic second singular stays singular (839A *respicias … referas* "if thou look … if thou turn thy mind";
  later *sumpseris*, *negaveris* "thou"). *Vos* (831D) is plural "You" (see §2). *dicimus, proponamus* stay "we".
- **Punctuation as printed (Pattern 8).** The run-on clauses (*si homo est, animal est, si ternarius est, impar est*) keep their commas;
  a capital after a semicolon (833C *lucet; Atqui dies est*) is kept ("But"); 836C *nec vero necesse est ut sit. id enim* keeps the
  point and the lower case. 837A–B (s98) carries two printed sentences under one stamp (the segmenter did not split at *existimentur.
  [0837B] Omnis*); the English keeps both under ⟦s98⟧, no repeat.

## §2. Stint 1 cruces (s1–s124, cols 831B–839B)

### Plate and printing sites (all fourteen TEI patches are in `data/tei-patches/7788.json`, each `why` naming the pages)

- **Digitization faults, plate clean, PATCHED:** 832C *ni sola* → *in sola*; 833A *diciamus* → *dicimus*; 835C *teminorum* →
  *terminorum*; 837A *selae* → *solae*; 838D *ante converso* → *an e converso*; 839B *hoe* → *hoc*; 840A *eor* → *cor*.
- **First printing worn or dropped, second printing clean, PATCHED (E11 or worn sort), no marker:** 832C *praedicativi propositionibus*
  → *praedicativis* (first printing: a mark where the *s* stands; second p411 clean); 834C *contraris* → *contrariis* (first worn
  *contr.ri's*; second p412 clean); 836B *e se* → *esse* (first *e-se*, the first *s* a faint stroke; second p413 clean); 837D
  *termini-dupli antur* → *termini duplicantur* (first: no hyphen, the *c* worn to a gap; second p414 clean); 839C *contradict one* →
  *contradictione* (first: worn *i*; second p415 clean).
- **839D *neque in u las partes* → *in ullas*. PATCHED to the first printing's letters.** Our scan p423 sets *u'las*: a worn sort one
  letter wide between *u* and *las*, which is *ullas*, and *neque in ullas partes alias deduci potest* construes ("nor can it be drawn
  out into any other parts"). The **second printing (p415) resets it *in nullas***, which with *neque* doubles the negative. Recorded
  here; stint 2 renders s.v.
- **833A (s22) *si homo est, anima est*. PATCHED (punctuation only, E11) + `[cj:]`.** First printing (our scan p422, 600 dpi):
  *anima. est,* with a low point after *anima*; TEI *anima, est,*; second printing (p412): *anima est,*. The comma was patched toward
  the second printing. **Both printings print *anima*, not *animal***, so the word is Migne's; it is a real word ("soul"), and the
  faithful English ("it is a soul") misleads, because the sentence's own predicative twin is *homo animal est* and s24 restates the
  conditional as *necesse sit aliquam rem esse quae animal nuncupetur*. Pattern 18: "it is a soul [cj: *anima*; read *animal*, "it is
  an animal"]".
- **831D (s12) *Vos igitur … suffecimus … suscepimus*. `[cj:]`.** Both printings print *Vos* (our scan p421; second printing p411). A
  real word, but a plural "you" as the subject of first-plural verbs, addressed to a singular dedicatee, does not construe; *Nos* is the
  only reading the verbs allow. "You [cj: *Vos*; read *Nos*, "we"] therefore, as far as we have sufficed …".
- **835D (s68) *haec enim consequentia rara est*. `[cj:]`.** Both printings *rara* (third copy p424; second printing p413). "This
  consequence is rare" asserts the opposite of the point (the consequence is necessary and its cause is the position of the terms); the
  work's own idiom is *rata consequentia* (847D) and *rata conclusio* (865D, 872B). "rare [cj: *rara*; read *rata*, "fixed"]".
- **831D *praemium fero*.** First printing *fero* (our scan p421), = TEI; second printing (p411) *vero*. The TEI construes ("I bear away
  the reward"), so under E11 nothing changes.
- **Other two-printing differences seen, none changing the text:** 831D *Theophrastus* (first) / *Teophrastus* (second); 836A *ab
  Aristotele* (first, = TEI) / *Aristolete* (second); 836B *Cum sit igitur b* (first, = TEI) / *Cum sit igitur, b,* (second).

### Sense and polarity (all rendered literally; no marker)

- **836B (s84) *Cum sit igitur b, non erit b.*** = plate (third copy p424) and second printing. It reads as the absurd result of the
  reductio (from *a*, *b* is; from the posit, *b* is not), which s85 spells out (*erit igitur b ac non erit*): "Since therefore *b* is, *b*
  will not be." No defect.
- **836A (s75) Aristotle's rule** (*Idem cum sit et non sit, non necesse est idem esse, veluti cum sit a, si idcirco necesse est esse b;
  idem a si non sit, non necesse est esse b*): the syntax is loose, rendered word for word; the point (denying the antecedent proves
  nothing) is made by s79 and s95.
- **837A (s98) *cum omnis hypothetica propositio simplex non sit*** → "although every hypothetical proposition is not simple": the
  ambiguity of the universal with the negative (none / not every) is the Latin's and is kept; the sense (all hypotheticals are composite
  from predicatives, yet some count as simple beside others) is plain in context.
- **838C (s114) *vel conditionem consequentiae proposito comitetur*:** *comitetur* (deponent, accusative object) has no expressed
  subject; rendered "or it accompanies the condition of a consequence with the thing proposed", the subject left implicit as printed.
  (The sense: in the reversed order the simple proposition follows the hypothetical.)
- **838A–B (s112) *conditio consequentiae conditionis consequentiam comitatur*** → "a condition of consequence accompanies a condition's
  consequence": the genitives are taken as they stand.
- **833D (s36) *per quamdam inter se consentiendum conditionem*** (gerundive with an accusative noun): "through a certain condition to
  be agreed among themselves".
- **834A (s38) *ponimus id omnem formae naturam a subjecta materia … separamus*:** two verbs run on with no conjunction; rendered "we
  posit that which cannot come about …, we separate every nature of form …", comma as printed.
- **833B (s30) *duobus libellis*:** "in two little books" (the *De syllogismo categorico*); 834B and 835A cite the *institutio
  Categorica* as printed (glossary).

### Seen in passing in later ranges (read depth only; NOT collated, NOT patched)

- **859A *complexio nullam faciet | cessitatem*:** the third copy p436 prints *faciet* at line end and *cessitatem* at the head of the
  next line with no hyphen and no *ne-*: Migne's own dropped syllable, = TEI. A `[sic: *cessitatem*]` candidate for the stint that
  translates chunk 0005, plate already read (and our scan p433 also carries 859/860 for a second look).
- **874A *cum igitur non sit a, est b*:** the third copy p443's first line of col 874 has a damaged letter where the TEI reads *b*;
  check at collation.
- **847B (s257)** prints a bracketed *[pars]* inline (our scan p427), and the TEI carries it: Migne's own bracket (Pattern 19), not ours.
- **855–856 running head** misprinted *AN MAL. SEV. BOETII* (p431): not text.

### Polarity read (own, stint 1)

Every negation in s1–s124 checked against the Latin after drafting: s14, s20–s21 (*non idem … Neque enim omnino*), s42–s43 (*equus non
est*), s45–s52 (negation vs disjunction: *non est per disjunctionem, sed per negationem*; *ratio non procedit*; *nihil sit horum*; *non
perimunt*), s59–s60 (four forms), s63, s66 (*non idcirco … non enim idcirco*), s67, s75, s79, s81–s97 (the reductio: every *non esse
b / non erit a / non necesse est* checked one by one; s89 *Non vero si homo non fuerit, animal non est* kept as a negated example;
s90 *non necesse est ut non sit secundum, nec vero necesse est ut sit*; s91 *nec id dico … necesse est non esse b, sed tantum non
necesse est esse b*), s98, s103, s116 (*non ex simplicibus utrisque* "not from simple ones on both sides"), s122–s123 (*si non est a,
est c*; *si est c, non est a*). No polarity reversal found; nothing marked.

## Stint 2 (s125–s287 + chunk 0001)

C5b, Opus, 2026-12-03. Translated chunk 0000 `⟦s125⟧`–`⟦s287⟧` (839B–849B), APPENDED to the same `⟦p1⟧` line (no second
paragraph opened), and chunk 0001 (the eight-line list, 849C). Collated word by word at the plate: our scan p423 (839/840),
p424 (841/842), p425 (843/844), p426 (845/846), p427 (847/848), p428 (849/850, to the end of the list); second printing
p415, p416, p417, p418, p420 at every site below; third copy (first printing) p426 at 839D. §0–§2 kept unchanged.

**Apparatus fired in s125–s287 and 0001: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Glossary additions (keep)

| Latin | English | Notes |
|---|---|---|
| *inesse; inesse significare; necessario inesse; contingenter inesse* | to be in; to signify being in; being in necessarily; being in contingently | 7781 *inesse* "to be in" |
| *contingit esse a; contingens; contingenter* | it is contingent that *a* is; contingent; contingently | *contingere posse* (s134, s139) "can happen" |
| *possibilis; possibilitas; necessarius* | possible; possibility; necessary | |
| *cum modo / praeter modum* | with a mode / apart from a mode | |
| *universalis, particularis, indefinita, singularis; subalternus* | universal, particular, indefinite, singular; subalternate | 7781 |
| *oppositus; contrarius; objectus* | opposite; contrary; set against | s145 *una contraria, altera vero opposita* |
| *ad esse* (the verb cited) | to the *to be* | s155–s158, italic as a cited word |
| *propositio vel sumptum* | the proposition or the thing taken | s201–s202 |
| *approbatio; probatio; probabilis* | approbation; proof; probable | s203, s216, s248 |
| *repugnare* | to resist | s194 |
| *perimere; auferre; interimere* | to do away with; to remove; to destroy | §0 *interimere* "destroy" kept |
| *complicare; complexae* | to fold together; complexed | s170, s175, s177 |
| *quinquepartitus / quadripartitus / tripartitus* | five-part / four-part / three-part | s205–s207 |
| *M. Tullius; In Rhetoricis* | M. Tullius; in the Rhetorics | as printed (§1's names list now also: Socrates, M. Tullius) |
| *Categoricorum Syllogismorum institutio* | the instruction of Categorical Syllogisms | s160, capitals as printed |

### ⚠ 839D (s134) — *ullas* vs *nullas*, and *et quae* vs *ea quae* (read at 600 dpi on all three copies)

- **First printing, our scan p423 and the third copy p426 (two photographs of one setting):** *quarum quidem e‹›* | *quæ inesse
  significat simplex est, | neque in u‹›las partes alias deduci potest.* At *u‹›las* the line shows **u**, a worn sort one letter wide,
  then **las**: five letter-places, which is *ullas* with the first *l* worn. There is no room for an initial *n*, and the space before
  *u* is ordinary word spacing after *in*. Both photographs agree.
- **Second printing p415:** *quarum quidem ea quæ inesse significat simplex est, neque in nullas partes alias deduci potest.*
- **Decision: *ullas* (the first printing; stint 1's patch stands; no change filed).** *neque … ullas* is the classical negative ("nor
  … any"), and it is what the context requires. The point of s134–s141 is that the proposition *signifying being in* is the ONE
  that has no partition: the necessary and the possible are each said "in three modes" (s135 *tribus dicitur modis*, s139), and s140
  says so in as many words: *quarum necessariarum contingentiumque cum sit trina partitio, singulae … ad eas quae inesse significant
  referuntur*, which is why s141 counts *quinque* differences (1 + 2 + 2). *neque in nullas* would double the negative and make the
  simple proposition divisible into some other parts, contradicting both *simplex est* in the same clause and the count of s141.
  Rendered "and cannot be drawn out into any other parts". The second printing's *nullas* is a resetting error (or the late-Latin
  pleonastic negative, which would still mean "any"); under E11 the TEI's construing reading stays and the crux records the other.
- ***et quae* (TEI) → *ea quae*: E11, filed in PENDING.** At *e‹›* both first-printing photographs show **e** and a narrow worn stub
  that cannot be certified as *t* (or as *a*); the second printing prints ***ea***. The TEI's *et* ("of which indeed also that which
  signifies being in is simple") does not construe in context: *et* "also" implies the others are simple too, the opposite of the
  argument, and nothing answers it. *ea quae* construes and is answered by the next sentence's *Ea vero quae ex necessitate …*
  (s135). The English follows *ea*: "of which indeed that one which signifies being in is simple". No marker (a printing
  difference accuses no one).

### Plate and printing sites (PENDING patches: `data/briefs/7788-PENDING-TEI-PATCHES.md`; the English renders the plate)

- **843B (s191) *ad termium versum* → *tertium*.** Plate *tertium* (our scan p425; second printing p417 *tertium*). Digitization
  fault. "the third line".
- **845D (s238) TEI *atqui non est a, est igitur haec conclusio rursus* → plate *atqui non est a, est igitur b; igitur haec conclusio
  rursus*.** Our scan p426, col. 845D (last line of the column), reads *non est a, est igitur b ; igitur hæc conclusio rursus*: the TEI's eye skipped
  from the first *igitur* to the second and lost *b; igitur*. English renders the plate: "but *a* is not, therefore *b* is; therefore
  this conclusion again …".
- **841D (s165) *quinquie,* → *quinquies*.** First printing (our scan p424, 600 dpi): *quinquies* with the *s* damaged to a comma-like
  mark and no comma after it; second printing p416: *quinquies,*. "five times".
- **844A (s203) *enuntiate* → *enuntiatae*.** First printing p425 *enuntiat:e* (worn *æ*); second printing p417 *enuntiatæ*.
- **839C (s132) *ita proponuntur; Socrates* → *proponuntur : Socrates*.** Both printings set a colon (p423; p415). English colon.
- **849C (0001 line 1) *Si sit, a, cum sit b* → *Si sit a, cum sit b*.** Neither printing (p428; p420) has a comma after *sit*; English
  follows the plate.
- **845A (s224) *protinus*:** first printing p426 has a filled *o* that reads like *pretinus* at 300 and 600 dpi; second printing p418
  *protinus* clean. = TEI. No change.
- **Other two-printing differences seen, none changing the text:** 841D *proponentur* (first, = TEI) / *proponuntur* (second); 844D
  *qui tribus partibus eum* (first, = TEI) / *cum* (second); 845C *alias* in both (see below).
- **The `[0849C]` anchor** stands in its own paragraph (`⟦p8⟧ ⟦s1⟧ [0849C]`) between list lines seven and eight of chunk 0001, as the
  chunker emitted it; the plate's band letter C is set beside the eighth line. Mirrored verbatim in the English (hard rule 1).

### `[cj:]` fired (both printings read)

- **843D (s196) *affirmativa quidem, ut cum dicimus, si est a, est b, si a non est, non est b*. `[cj:]`.** Both printings print *non est
  b* (our scan p425; second printing p417), so the list of AFFIRMATIVE hypotheticals contains *si a non est, non est b*, which is then
  listed again, verbatim in substance, among the NEGATIVES (*si non est a, non est b*). The very next sentence (s197) gives the rule:
  *Ad consequentem enim propositionem respiciendum est*, a hypothetical is affirmative or negative by its consequent, so *non est b*
  makes it negative by the author's own test; and s228 lists the four forms with *si non est a, est b* as the second affirmative.
  The faithful English asserts something false. "if *a* is not, *b* is not [cj: *non est b*; read *est b*, "*b* is"]".
- **844D (s212) *quaelibet probatio quae vel probationi vel assumptioni copulatur, propositionis esse vel assumptionis probatio
  dicitur*. `[cj:]`.** Both printings *probationi* (p425; p417). A proof "coupled to a proof or to an assumption" which "is said to be
  the proof of the proposition or of the assumption": the same sentence's genitive pair and s213 (*ad propositionem vel assumptionem
  referatur*) fix the dative as *propositioni*. "coupled either to a proof [cj: *probationi*; read *propositioni*, "to a
  proposition"] or to an assumption".

### Sense sites rendered literally (no marker)

- **840C (s146) *quolibet modo ex utrisque qui dicit, sunt*** = plate (p423) and second printing (p415). Does not construe; rendered word
  for word, "in whatever mode out of both he who says it, they are"; the sense (the two negations of *necesse esse a*) is given by
  the rest of the sentence and by s147–s150.
- **841D (s165) *vel contingere esse simpliciter, vel necesse esse dupliciter*** = plate. With *quinquies* the count wants the contingent
  *dupliciter* as well (s141, s172 *contingenter inesse dupliciter*); *simpliciter* is a real adverb ("simply") and may qualify the
  phrase rather than count it, so no `[cj:]`: rendered "or being contingent simply, or being necessary doubly".
- **841D (s164) *quae erat ex categoricis poterit invenire*** = plate. Rendered "he will be able to find what it was from the
  categoricals".
- **842A–B (s172–s173)** are garbled in both printings (= TEI): *quinque modos centum efficit complexiones*; *Itemque totidem negabitur
  modis simul non amplius quam decies proponetur* (no point in either printing; the English puts a comma after "modes", the only
  punctuation supplied in this range). Rendered as close to the words as English allows.
- **843A (s185) *infinito … modo*** "in an infinite mode": the word printed; in the logical sense, unquantified (cf. s186 *determinate*).
- **843B (s187) *etenim terminus applicatur*** = plate: "for indeed the term is applied".
- **845C (s234) *potest enim cum sit alias hoc vel esse vel non esse*** = both printings (p426; p418), *alias* in each. Rendered "for it
  is possible, when it is, otherwise for this either to be or not to be"; the sense (an animal may or may not be a man) is plain.
- **846D–847A (s252) *ut a terminus … interimetur*** (future after *ut*) = plate: "so that the term *a* … will be destroyed".
- **847B (s257) *prima [pars]***: Migne's own bracket (stint 1 noted it), kept: "the first [part]".
- **847B (s260) *Hic enim rursus secunda pars propositionis interempta*** has no verb; "is destroyed" (the elided *est*).
- **849A (s282) *nulla erit necessitas syllogismi, in tertio tantum modo ubi …*** = plate: s280 has *nisi in tertio*; here no *nisi* is
  printed. Rendered literally ("no necessity of syllogism, in the third mode only, where …"); the sense is "except in the third", as
  s280 and s283 make plain. Not a real-word substitution, so not a `[cj:]`; recorded here.
- **839D (s133) *Hic enim vere modus est propositionis***: *vere* is cited as the mode of s132's example, so it stands in italics
  (§1 "words cited as words"): "For here *truly* is the mode of the proposition".

### Polarity read (own, stint 2)

Every negation in s125–s287 and 0001 checked against the Latin after drafting: s125–s128 (the disjunction), s148–s154 (*nulla ne legat
necessitate*; *non dicuntur esse contrariae*; *non contingit*), s155–s162 (each negation's placement: before the *to be* or before
the mode), s183–s186 (*nunquam … dissimiliter*; *nec connectuntur*; *ne … quidem*; *non convenit*; *nec … quidem*), s194–s197 (the
`[cj:]` above), s209, s213, s216, s218, s225–s226, s232–s247 (every *non necesse … vel esse vel non esse*), s251–s283 (the destroying
modes: each *non est igitur a*, *erit igitur a*, *idem b erit et non erit*, s255 *non igitur si b non fuerit, erit a*, s269–s270, s272
*si a fuerit, b non esse*, s277 *possit non esse a*), and the eight list lines of 0001 against the plate one by one. Apart from the
two `[cj:]` sites, no polarity reversal found.

## Stint 3 (chunks 0002–0004)

C5c, Opus, 2026-12-03/04. Translated chunk 0002 (849D–852D, `⟦s1⟧`–`⟦s53⟧`), chunk 0003 (the two lists, 852D–853A, and the
sentence between them) and chunk 0004 (853A–856A, `⟦s1⟧`–`⟦s40⟧` and the eight-line list of the first figure, ending at 856A *Si non
est a, non est b, et si non est b, non est c.*). Collated word by word at the plate on **our scan p428 (849/850), p429 (851/852),
p430 (853/854), p431 (855/856)**, all legible at 300 dpi (600 dpi at the sites below), so the re-photographs p440–p443 were not
needed. Second printing read at every site below: **p420 (849/850), p421 (851/852), p422 (853/854), p423 (855/856)**, corners read
on each. §0–§2 and Stint 2 kept unchanged.

**Apparatus fired in 0002–0004: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.** No notes, no figures, no
Greek on these pages (a checked zero).

### Glossary additions (keep)

| Latin | English | Notes |
|---|---|---|
| *vel ita / vel sic* | or thus / or so | the two formulas kept apart throughout the syllogism catalogues |
| *subsequi* | to follow after | beside *sequi* "follow" and *consequi* "follow on to" (§0) |
| *praedictus esse* | to have been said before to be | 850A–D *quia homo esse praedictus est* |
| *contexere; texere; nectere* | to weave (together); to weave; to knit | *contextus* "woven", *contexenda* "to be woven" |
| *membra* | members | 854A |
| *immediata contraria; medietatibus carere* | immediate contraries; to lack middles | cf. stint 2 s272 "immediate ones" |
| *perimere; interimere; interemptio* | to do away with; to destroy; destruction | as §0 / stint 2 |
| *utrobique; in utrisque partibus* | both ways; in both parts | |
| *ratio* | ratio (the rule: *communis est ratio*, *haec ratio est*); reasoning (*ratione solum*, *quaque ratione*, *tali ratione*) | §0 s2 precedent "the ratio of the consequence" |
| *vitale; vivens; invitale* | vital; living; lifeless | 852D list line 6 prints *vivens* where the text has *vitale* |
| *tractatus* | treatment | 855D |
| *perspicuus* | clear | stint 2 s279 precedent |
| *denegare* | to deny utterly | §0 kept. ⚠ Stint 2 rendered 839C s160 *denegatur / denegant* as "is denied / deny": a two-way rendering for the orchestrator to reconcile (not touched here) |

### Plate and printing sites (PENDING patches: `data/briefs/7788-PENDING-TEI-PATCHES.md`; the English renders the plate)

- **850C (0002 s16) TEI *Sed tunc tantum c. cum non fuerit b* → plate *c cum*.** No point after *c* in either printing (our scan p428;
  second printing p420). A digitization fault; the English has no stop there.
- **853A (0003 p10) *lector agnosca.* → *agnoscat.* (E11).** First printing (our scan p430, 600 dpi) sets *agno-|sca* with no *t* and
  no point (the line ends on *sca*); second printing p422 *agno-|scat.* The first printing's *agnosca* is not a word; the second's
  construes, so the TEI is patched toward it (no marker, a printing difference accuses no one). English "so that the reader may know".
- **853A *numerus ponendus est, ut*:** the first printing's mark after *est* is a low worn point or comma (p430, 600 dpi); second
  printing p422 a comma, = TEI. Kept.
- **852A (0002 s41) *igitur est a, Ex septima* and 852B (s44) *est igitur a, In his*:** the first printing (our scan p429, 600 dpi)
  sets a COMMA after *a* at both sites before a capital; the second printing (p421) a point at both, = TEI. The TEI construes, so under
  E11 nothing changes; the English has the point.
- **856A list line 2 *non est c.*:** first printing's final mark is ambiguous (point or comma); second printing p423 a point, = TEI.
- **Band letters:** the first printing (p430) prints **no B in the gutter of 853/854** (A, C, D only), so the TEI's lack of `0853B`
  and `0854B` is the plate's, not a fault; the second printing (p422) sets a B beside col. 854 (*et non esse possit. Tunc vero necesse
  est, si animal*, s13–s14) and none beside 853. Nothing filed; flagged for the orchestrator (no `[0853B]`/`[0854B]` anchor exists).
- **The second printing's own resettings in this range (= TEI not affected):** 849D *consequitur in ipsum*, 850C *insibile*,
  850D *insensile*, 852A *si non est a cum si b*, *non igitur a*, 853A list line 8 *non c.*, 856A list (line 5 garbled
  *Si non est a, et si non est b, est c.*, one line dropped). None changes our text.

### `[cj:]` fired (both printings read)

- **851D (0002 s35) *Ex tertia, si est a, cum non sit b, est c; atqui est a, cum igitur non sit b, non est c*. `[cj:]`.** Both printings
  print *non est c* (our scan p429; second printing p421). The third proposition's consequent is *est c*; positing *a* must yield it,
  as s32 (first: *est c*) and s34 (second: *non est c*) yield their own consequents and s37 states the rule (*si assumptum fuerit eumdem
  a terminum esse, c terminus vel esse vel non esse monstratur*, i.e. as proposed). "*c* is not [cj: *non est c*; read *est c*, "*c* is"]".
- **851D (0002 s36) *Ex quarta, si est a, cum non sit b, non est c; atqui est a, cum igitur non sit b, est c*. `[cj:]`.** Both printings
  *est c* (p429; p421). The mirror of s35: the fourth proposition's consequent is *non est c*. The two conclusions of the third and
  fourth look exchanged between the propositions. "*c* is [cj: *est c*; read *non est c*, "*c* is not"]".

### Sense sites rendered literally (no marker)

- **851A (0002 s24) *c autem si non sit, b esse et non esse possit*** = both printings (p429; p421). Every other mode states the freedom
  of *c* given *b* (s27, the eighth: *cum vero non sit b, terminus c et non esse et esse possit*), and s26's example does the same (if not
  sensible, it can be lifeless or not); the printed clause has *b* and *c* exchanged. But it is not false of the terms (if not lifeless,
  a thing can be sensible or not), and a swap of two letters argued only from parallelism stays a crux (E13). Rendered as printed.
- **852B (0002 s45) *si quidem a non est esse assumatur*** = both printings. The sense (*a* assumed not to be, as proposed in the fifth
  to eighth) is clear from s37 and s46; the printed *non est esse* does not construe as it stands. Rendered word for word, "if indeed *a*
  is not is assumed to be".
- **852D–853A list (0003) against the text:** line 3 and line 4 print *cum non sit b animatum*, where the text gives the third and fourth
  propositions' *b* as *inanimatum* (850B, 850C: *b inanimatum*); line 6 prints *c vivens* where the text has *c vitale* (850D). The list
  is Migne's, rendered as printed ("animate", "living").
- **855B–C (0004 s35), the eight examples:** printed with the commas and *est/non est* displaced against their terms (*si cum sit a,
  animatum est, b homo est, c animal*; *si cum sit a, animatum non est, b animal, est c insensibile* …), so that, read as printed, some
  negations attach to the wrong term (e.g. the third: "when *a* is, it is not animate", for *si cum sit a animatum, non est b animal*).
  = both printings (p431; p423, with its own further slips). Rendered word for word with the printed commas; not a single-word
  substitution, so no `[cj:]`.
- **853C (0004 s4) *Animatum quippe, ut et homo, vel equus sit fieri potest*** = plate: "For it can come about that the animate is, as
  both a man, or a horse."
- **854A (0004 s11) carries two printed sentences under one stamp** (the segmenter did not split at *subsequatur. [0854A] Sextam*);
  both kept under ⟦s11⟧, as §1 did for 837A–B s98.
- **854C (0004 s20) *cognoscimus poterat enim*:** no point in the plate between the two (p430); none supplied: "we know from the nature
  of the propositions described above for the term *a* could be; and not be with *b*".
- **854D (0004 s28) *non est b.***: the last *b* is set roman on the plate (= TEI), and stays roman in the English.
- **850A–B (0002 s9) *insensibile vero potest esse animatum et non esse***: "while the insensible can be animate and not be" (= both
  can and cannot be animate), as printed.
- **0002 s3 *animal esse necesse [0849D] est*:** the D falls beside *est, homo namque* on the plate (p428), as the TEI has it.

### Polarity read (own, stint 3)

Every negation in 0002–0004 checked against the Latin after drafting: 0002 s2–s3, s4 (*b non esse non possit* "cannot not be"),
s8–s10, s11–s17 (each *non sit / non est / non erit* of the inanimate examples), s18–s28 (the lifeless/vital examples, s20 *potest vero
non esse invitale*, s27 *et non esse et esse*), the syllogism catalogue s32–s46 one conclusion at a time against the logic of each
proposition (which is how the two `[cj:]` at s35–s36 were found; every other conclusion is valid), the list lines of 0003 against the
plate one by one, and 0004 s1–s17, s19–s30 (each conclusion checked as above: all valid), s35's eight examples, and the eight first-
figure lines. Apart from the two `[cj:]` sites, no polarity reversal found.

## Stint 4 (chunks 0005–0007)

C5d, Opus, 2026-12-04. Translated chunk 0005 (856A–860A, `⟦s1⟧`–`⟦s48⟧`, the close of Book I), chunk 0006 (the head *LIBER
SECUNDUS.*, "BOOK TWO.") and chunk 0007 (859B–863C, `⟦s1⟧`–`⟦s52⟧`, ending *Sunt autem omnes aequimodae complexiones hae:* above the
list that is chunk 0008). Collated word by word at the plate: **our scan p431 (855/856, from 856A *Ergo si ratio*), p432 (857/858),
p433 (859/860), p434 (861/862)**; cols 863A–C on the **third copy p438 (863/864, first printing; corners 863 / 864 read, so page =
(col + 13)/2 holds here)**. Second printing read at every site below: **p423 (855/856), p424 (857/858), p425 (859/860), p426
(861/862), p427 (863/864)**, corners read on each. §0–§2 and Stints 2–3 kept unchanged.

**Apparatus fired in 0005–0007: 2 `[sic:]` · 0 `[var:]` · 1 `[d:]` · 4 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.** No notes, no figures, no
Greek on these pages (a checked zero).

**Layout of p433 (859/860).** Book I ends across the top of the page in two short columns (859A *tas invenitur* … *non ne-*, then
860A *cesse est vel esse irrationale* … *tractabitur.*), a rule, the head *LIBER SECUNDUS.* set full width, and Book II begins below
it in col. 859 (859B *Conditionalium propositionum*, indented: one of the three indented first lines of §"chunk 0000"), running on
into 860B–D. That is why the TEI goes 0859A → 0860A → `[0859]` (chunk 0006) → 0859B. Band letters at the TEI's anchors throughout
(the first printing sets A only beside 860 at the head of p433, as the TEI's `[0860A]`).

### Glossary additions (keep)

| Latin | English | Notes |
|---|---|---|
| *colligentia* | the collecting | 856A *ratio colligentiae* "the ratio of the collecting"; beside *collectio* "collection" (§0) |
| *imperfectus syllogismus; testimonium probationis* | imperfect syllogism; the testimony of a proof | 856B |
| *ponendo / auferendo assumere; auferre; tollere* | to assume by positing; to remove; to take away | 858A–B |
| *volumen* | volume | 860A *sequenti vero volumine* "in the following volume" (= Book II) |
| *aequimodus / inaequimodus / non aequimodus; aequimode praedicari* | equimodal / non-equimodal; to be predicated equimodally | §0 kept; *in aequimodas* at 859B and 863B rendered "non-equimodal" (below) |
| *complectibilis* | complectible | §0 kept (863C) |
| *ratus* | fixed | §0 kept; 861D *consequentiae ratus esse constabat* "it stood agreed that [the order] of the consequence was fixed" (*ratus* masculine with no expressed noun; *ordo consequentiae*, s11/s15, supplied in brackets) |
| *nihil ad b* | nothing to *b* | 860B, 861D, 862B, 862D: the idiom kept literally |
| *lapis, lignum, corpus animatum, risibile, vivere, arbores, herbae, vegetari* | stone, wood, animate body, risible, to live, trees, grasses, to be quickened | the examples of 856D–863B; *c vivere* "*c* to live" |

### Plate and printing sites (PENDING patches: `data/briefs/7788-PENDING-TEI-PATCHES.md`; the English renders the plate)

- **859A (0005 s45) *complexio nullam faciet | cessitatem*. E11, NO `[sic:]`.** First printing, read on BOTH its photographs (our scan
  p433, third copy p436 per stint 1): *faciet* ends the line, *cessitatem* begins the next, no hyphen, no *ne-*. **Second printing p425:
  *necessitatem*, clean.** So this is a printing difference, not Migne's text: under E11 the English follows the construing printing
  ("the complexion will make no necessity"), no marker (a printing difference accuses no one), and the TEI is filed toward *necessitatem*.
  Stint 1's `[sic:]` candidate is therefore withdrawn.
- **859B (0007 s4) *In | aequimoda vero secundae figurae propositio* and 863B (s49) *secundae quidem figurae in | aequimodas complexiones*.
  Read "non-equimodal", no marker; filed as one word.** On BOTH printings (first: our scan p433, 600 dpi, and third copy p438; second:
  p425, p427), *In* / *in* is the last word of its line and *aequimoda(s)* the first of the next, with **no hyphen and no point**: the
  plate does not decide the word division, and the TEI's space is a transcription choice at a line break (CLAUDE.md, "a hyphen at a
  line or column break": the break is the first hypothesis). Only *inaequimoda(s)* construes: s4's example (*si est a, est b, si autem
  non est a, est c*) is the one s5 calls *non aequimode praedicari*, s3 has just said equimodals make no syllogism, and s49 closes the
  survey of the syllogisms (all non-equimodal) with *si vero aequimodae sint, nullus omnino fit syllogismus*. Same class as 853A
  *agnosca*; for the orchestrator to confirm.
- **862C (0007 s41) TEI *dico quia si b, erit c, … si est non esset a* → plate *dico quia si est b, erit c, … si non esset a*.** Our scan
  p434 (300 dpi; the *t* of the first *est* damaged but present) and second printing p426 both: *si est b* and *si non esset a*. The TEI
  dropped *est* from the first clause and inserted it into the second. Digitization fault; English renders the plate ("if *b* is, *c*
  will be"; "if *a* were not").
- **857D (0005 s30) *qui ita proponitur; si non est a* → *proponitur: si*.** Colon in both printings (our scan p432; second printing
  p424). Digitization fault; the English has the plate's colon.
- **856A (0005 s1) *talis sit, ut*:** first printing (our scan p431, 600 dpi) shows a comma with a speck above it (reads like *sit;*);
  second printing p423 a plain comma, = TEI. Kept.
- **858B *esse neoesse est* (0005 s38):** first printing p432 *neoesse* (worn *c*); = TEI *necesse*. Nothing.
- **861A (0007 s17) *qui medietate privati sunt*:** first printing *qui* (p434, = TEI); second printing p426 *quia*. Both construe; E11,
  nothing changes.
- **Corners:** p434's right corner is ink-damaged (*8?2*); 861 at the left and the sequence fix it as 862; the second printing p426 reads
  861 / 862 cleanly.
- **The second printing's own resettings in this range (= TEI not affected):** 859D last scheme *si est b, non est c* (first printing
  *si est a*); 861A *si vero non sit a, c* (drops *sit*); 862C *sit est a*; 863A *et si a, non est c* (drops *est*); 858B *necessse*.

### `[sic:]` fired (both printings read)

- **857A (0005 s15) *potest enim si lapsis non sit esse lignum*. `[sic: *lapsis*]`.** Both printings *lapsis* (our scan p432; second
  printing p424). The clause is the stone example of the sentence before (*non est lapis, at non est lapis*): *lapsis* (dat./abl. pl. of
  *lapsus*) has no grammatical slot as the subject of *non sit*. Sense rendered beside the marker: "if it is not a stone [sic: *lapsis*]".
- **858B (0005 s38) *non igitur necesse erit ut si vel non sit animatum*. `[sic: *si*]`.** Both printings *ut si vel non sit* (our scan p432;
  second printing p424). The work's formula everywhere is *ut sit vel non sit* / *vel esse vel non esse*; *si* ("if") has no slot between
  *ut* and *vel* (the *t* of *sit* dropped). Sense rendered: "that it is [sic: *si*] or is not animate".

### `[d:]` fired

- **859D (0007 s8) *si non est a, non est b, b si est a, est c*. `[d: *b*]` on the second *b*.** Both printings set *b, b si est* on one
  line (our scan p433; second printing p425, *b, b, si est*): not a line-break artefact. The two copies are identical; the second is
  the intrusion (the list's pattern is *…, non est b, si est a, est c*), marked per Pattern 11.

### `[cj:]` fired (both printings read)

- **858B (0005 s35) *octo vero in quibus id quod praecedit aufertur, necessitatem in eadem ratione conservant*. `[cj: *conservant*; read
  *non conservant*]`.** Both printings (our scan p432; second printing p424). The faithful English says the eight complexions that remove
  the preceding term PRESERVE necessity; s37–s47 then show every one of them yielding nothing (*nihil eveniet necessarium*, *nulla
  necessitas invenitur*, eight times), and the parallel sentences say so in the negative (s1 *nihil idoneum*, s33 *nullus efficitur
  syllogismus*). A missing negative, glossed additively.
- **860D (0007 s15) *nam quoniam si est a, erit b, si non est a, erit c, si est c, erit a*. `[cj: *erit c*; read *non erit c*]`.** Both
  printings (our scan p433; second printing p425). The recapitulated proposition is the SECOND (*si est a, est b, si non est a, non est
  c*, stated at the head of the same sentence), and *si est c, erit a* follows only from *si non est a, non erit c*; with *erit c* the
  English misstates the proposition the syllogism rests on.
- **862A (0007 s32) *si igitur c, non est b*. `[cj: *c, non est b*; read *non c, est b*]` (E13, a displaced negative).** Both printings (our
  scan p434; second printing p426). The sentence before has just derived *si non est c, non est a* and *si non est a, est b*; the
  conclusion is *si non c, est b*, and the very next clause (*quod si sit c, … ne b quidem esse vel non esse necesse sit*) says nothing
  follows from *c*. The printed form asserts what the next clause denies.
- **862D (0007 s44) *Nam si non est c, erit a, si non est a, non erit b*. `[cj: *erit a*; read *non erit a*]`.** Both printings (our scan
  p434; second printing p426). The seventh proposition is *si non est a, non est b, si est a, est c*; denying *c* removes *a* (s43 *si
  quidem negemus, erit syllogismi perfecta necessitas*), and the chain's own next link begins *si non est a*. With *erit a* the chain
  does not connect.

### Sense sites rendered literally (no marker)

- **857B (0005 s17) *ita dicetur, atqui est igitur a, est igitur c*** = plate (p432): "it will be said thus, but therefore *a* is,
  therefore *c* is" (the first *igitur* is surplus; rendered).
- **856B (0005 s6) *si sit b, consequi necessario ut c*** = plate: "that it follows necessarily that *c*" (no verb after *c*, as printed).
- **0005 s32 *fiant*** (subjunctive) "let sixteen … complexions come about".
- **0007 s5 *hic igitur animal quod est, a non est; uno modo propositum in utrisque*** = both printings (p433; p425): the semicolon splits
  what reads as one clause (*a* is not posited in one mode in both). Rendered with the printed point: "here therefore animal, which is
  *a*, is not; posited in one mode in both, but …".
- **0007 s8 carries two printed sentences under one stamp** (*cum c. [0859D] Rursus*); both kept under ⟦s8⟧, as §1 did for s98.
- **0007 s15 *atqui est, animatum non necesse est esse animal*** = both printings (comma after *est*): "but it is, it is not necessary
  that the animate is an animal".
- **0007 s14 *nihil animatum vel esse vel non esse necesse erit*:** "nothing animate will be necessary either to be or not to be" (the
  sense: nothing about *animate* is necessary).
- **0007 s31 *Sed non animatum quidem vel esse vel non esse necesse est*:** "But it is not necessary indeed that the animate either is or
  is not" (*non* taken with *necesse est*, as the argument requires; not "the non-animate").
- **0007 s32 *cum vero animal non sit, non necesse est insensibile vel esse vel non esse*** = both printings. On the proposition (*si animal
  non est, insensibile est*) "not an animal" yields "insensible"; the clause means "since it is not necessary that it is an animal (or not)",
  but it is not a one-word substitution, so it stays a crux. Rendered as printed.
- **0007 s44 *non necesse est tantum esse animal vel non esse*** = plate: "it is not necessary only that it is an animal or is not".
- **0007 s49 *omnes, (ut arbitror) explicuimus*:** the comma before the parenthesis is the plate's; kept.

### Polarity read (own, stint 4)

Every negation in 0005–0007 checked against the Latin after drafting, and every syllogism checked for validity against its own
proposition: 0005 s1–s2 (*nihil idoneum*), s5–s31 (the eight positing modes: each conclusion valid; each "nothing necessary" example
checked), s33, s35 (the `[cj:]`), s37–s47 (the eight destroying modes: each valid; each failed assumption checked), 0007 s3–s8 (the
equimodal/non-equimodal schemes, line by line against the plate), s11–s24 (modes 1–4, each conclusion and each *c*-assumption), s26–s47
(modes 5–8, where the three `[cj:]` at s15, s32, s44 were found; every other step valid), s48–s51. Apart from the four `[cj:]` sites, no
polarity reversal found.

## Stint 5 (chunks 0008–0009)

C5e, Opus, 2026-12-04. Translated chunk 0008 (the five-line list of equimodal complexions, 863C) and chunk 0009 (863C–867C,
`⟦s1⟧`–`⟦s101⟧`, the third figure, ending *Omnes autem aequimodae propositiones sunt hujusmodi:* above the list that is chunk 0010).
**Our scan lacks these columns**: collated word by word on the **third copy (first printing) p438 (863/864, from the 863C list), p439
(865/866), p440 (867/868, to 867C)**, corners read on each (p439's left corner ink-damaged, *8?5*; 866 at the right and the sequence
fix it), so page = (col + 13)/2 holds. **Second printing** read at every site below: **p427 (863/864), p428 (865/866), p429 (867/868)**;
p429's corners are misprinted **967 / 968** (the text is 867/868, = page = (col − 9)/2). §0–§2 and Stints 2–4 kept unchanged.

**Apparatus fired in 0008–0009: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.** No notes, no figures, no
Greek on these pages (a checked zero). Band letters at the TEI's anchors throughout (863D, 864A–D, 865A–D, 866A–D, 867A–C).

### Glossary additions (keep)

| Latin | English | Notes |
|---|---|---|
| *constantia* | constancy | 863C s1 |
| *imbecillus* | weak | s1 *imbecillam conclusionem* |
| *mortuus; corporeus; canis vivens* | dead; corporeal; a living dog | the examples of 864B–866B |
| *protinus* | forthwith | s61, s96 *fiet protinus syllogismus* |
| *adesse* | to be present | s81 |
| *constringere; perducere; cadere* | to bind; to bring through; to befall | s89, s78, s96 |
| *firma conclusio; perfecta conclusio; rata conclusio* | firm / perfect / fixed conclusion | s87, s77, s82 (§0 *ratus* kept) |

### Plate and printing sites (PENDING patches: `data/briefs/7788-PENDING-TEI-PATCHES.md`; the English renders the plate)

- **863D/864A (0009 s6) *omnes figurae tertiae in | aequimodas propositiones*. Read "non-equimodal", no marker; filed as one word.**
  First printing (third copy p438): *in* is the last word of col. 863D and *æquimodas* the first of col. 864A, no hyphen; second
  printing (p427, a different setting): *tertiæin* closes its line and *æquimodas* opens the next, no hyphen. The plate does not decide
  the division (the break is the first hypothesis, as stint 4's 859B/863B). Only *inaequimodas* construes: s5 has just said the third
  figure's syllogisms come about *ita ut non aequimodae propositiones ponantur*, and the list is the eight non-equimodal propositions
  that s13–s96 work through. English: "all the third figure's [0864A] non-equimodal propositions".
- **864A (0009 s9) TEI *a secundae, figurae primodo modo* → plate *a secundae figurae primo modo*.** Both printings (p438; p427):
  *secundæ figuræ pri-|mo modo*, no comma. Digitization fault. "from the first mode of the second figure".
- **867C (0009 s96) *exemplo; si sit* → *exemplo: si sit*.** Colon in both printings (p440; p429). English colon.
- **863C list (0008).** = TEI in both printings (p438; p427, its own comma in *non est, c*). Lines 1–2 carry four clauses each (the
  four *si est a* complexions in pairs); lines 3–5 carry 3 + 3 + 2 clauses, so the *si non est a* complexions run across the printed
  line breaks (*b, c | b, non c | non b, c | non b, non c*: line 3 ends after the first clause of the second pair). Migne's setting;
  English keeps the printed lines (one English list line per printed line), no marker.
- **The second printing's own resettings in this range (= TEI not affected):** 864A *Rursus vero a quidem b non esse* (drops *cum*);
  864A *Illic enim si c esset* (first printing *a*, = TEI); 867A *firma conclusio :* (first printing a semicolon, = TEI).
- **865B *inanimatnm*** (first printing, s53): turned *u*; = TEI *inanimatum*. Nothing.

### `[cj:]` fired (both printings read)

- **864A (0009 s8) the eighth non-equimodal proposition of the list, *si non est b, non est a, si non est c, non est a*. `[cj: *non est
  a*; read *est a*]` on the last clause.** Both printings *non est a* (third copy p438; second printing p427). s8 introduces the four
  propositions in which *a* is NOT with *b* but IS with *c* (*a quidem cum b non esse, cum c vero esse proponatur*); the other three
  give *est a* to every *c*-clause, and with *non est a* the proposition is equimodal (*a* denied to both), which s100 defines as making
  no syllogism. The eighth mode is then worked at s91 as *si non est b, non est a, et si non est c, est a*. A swapped conclusion in a
  letter scheme, as stints 3–4. "if *c* is not, *a* is not [cj: *non est a*; read *est a*, "*a* is"]".
- **867A (0009 s91) *dico quia si non est b, non est c*. `[cj: *non est c*; read *est c*]`.** Both printings *non est c* (third copy
  p440; second printing p429). The eighth proposition is *si non est b, non est a, et si non est c, est a*; *b* denied removes *a*, and
  *a* denied gives *c* (s92 *Quod si non sit a, erit c*), so the conclusion is *si non sit b, erit c*, which s93 states in as many words.
  The printed conclusion contradicts the sentence after it. "if *b* is not, *c* is not [cj: *non est c*; read *est c*, "*c* is"]".

### Sense sites rendered literally (no marker)

- **865A (0009 s39) *Si affirmetur, c nulla est necessitas*** = both printings (p439; p428): the comma stands before *c*, which is the
  subject of *affirmetur*. Rendered with the printed comma: "If it is affirmed, *c* there is no necessity".
- **865A (0009 s41) *si enim non sit, est b, est a*** = both printings (p439; p428). The step wanted is *si non sit b, est a* (the third
  proposition's first part); *est* stands before *b*. Not a reversal of sense (nothing false is asserted), so no `[cj:]`: "for if it
  is not, *b* is, *a* is".
- **866C–D (0009 s83) *neque enim si sit c, … ad b terminum necessitas nulla perveniet*:** a doubled negative (*neque … nulla*) whose
  sense is plainly "no necessity" (the sentence opens *nihil est necessarium*; the example ends *non necesse est esse mortuum*). Taken as
  the pleonastic negative (cf. stint 2 on *neque in nullas*): "for neither, if *c* is, … will any necessity come to the term *b*". The
  literal "will no necessity come" would assert, with *neither*, that some necessity comes.
- **Term-borne inferences (s44, s60, s83, s96):** where the *b*- or *c*-assumption is said to make *a* necessary or not (*necesse est
  quidem non esse a*; *Sequitur enim ut non sit a*; *quamvis a non esse necesse sit*; *nam et si a terminum non esse necesse est*) the
  proposition alone does not yield it; the terms chosen do (animate/inanimate, insensible/animal). Boethius argues from the example;
  rendered as printed.
- **0009 s15 *est enim, si b non sit, …*** "for it is so, if *b* is not, …" (*est enim* taken absolutely, comma as printed).
- **0009 s17 *non necesse est esse, vel non esse animatum*** keeps the printed comma: "it is not necessary that it is, or is not animate".
- **0009 s63 *si non est b est a*:** no comma in either printing (p439); none supplied.
- **0009 s73 *quae si esset c, terminus a quoque esse dicebat*:** the comma after *c* is the plate's (p439); "which if *c* were, said
  that the term *a* also is".
- **0009 s87 *At si per c [0867A] terminum fiat assumptio*:** the anchor falls between *c* and *terminum*; English "if through the *c*
  [0867A] term the assumption is made" keeps it there.

### Polarity read (own, stint 5)

Every negation in 0008–0009 checked against the Latin after drafting, and every syllogism checked for validity against its own
proposition: the five list lines of 0008 against the plate one by one; 0009 s6 and s8 (the eight non-equimodal propositions, each
*c*-clause against s7/s8's rule: the `[cj:]` at s8), s13–s28 (first proposition: *b* → *a* → not *c*; *c* → not *a* → not *b*; the
failed assumptions), s29–s40 (second), s41–s54 (third), s55–s67 (fourth), s71–s78 (fifth), s79–s83 (sixth), s84–s90 (seventh),
s91–s96 (eighth: the `[cj:]` at s91; every other step valid), s97–s100. Every *ne … quidem* / *neque … neque* / *nihil necessarium*
rendered as a negation of necessity, never of being. Apart from the two `[cj:]` sites, no polarity reversal found.

## Stint 6 (chunks 0010–0011)

C5f, Opus, 2026-12-04. Translated chunk 0010 (the eight-line list of the third figure's equimodal propositions, 867C–D; 867D–868B,
`⟦p10⟧ ⟦s1⟧`–`⟦s7⟧`; the sixteen-line list of propositions from two hypotheticals, 868B–C) and chunk 0011 (868C–874B, `⟦s1⟧`–`⟦s98⟧`,
the sixteen propositions' terms and their forty syllogisms, ending *cum propriis proposuimus exemplis.* above the full-width list that
is chunk 0012). **Our scan lacks these columns**: collated word by word on the **third copy (first printing) p440 (867/868, from the
867C list), p441 (869/870), p442 (871/872), p443 (873/874, the top half to 874B *exemplis.*; the list and the bottom half are chunk
0012's, read only for the layout question below)**, corners read on each (867/868, 869/870, 871/872, 873/874), so page = (col + 13)/2
holds through 874. **Second printing** read at every site below: **p429 (printed 967/968, = 867/868), p430 (869/870), p431 (871/872),
p432 (873/874)**. §0–§2 and Stints 2–5 kept unchanged.

**Apparatus fired in 0010–0011: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 6 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.** No notes, no figures, no
Greek on these pages (a checked zero). Band letters: the first printing sets ONE set of letters in the gutter, serving both columns
at that height; every TEI anchor in this range stands at its letter (867D beside list line 5 of 0010; 868A–D, 869A–D, 870A–D,
871A–D, 872A–D, 873A, 873B, 874A, 874B).

### ⚠ 873/874: the TEI's repeated `[0873B]` (and `[0874B]`) — MARKS repeat, the Latin does NOT
Read at the plate on both printings (third copy p443; second printing p432, the same layout). The page is set in three tiers:
(1) two columns at the head, col. 873 *duodecima, si cum non sit a* … *atqui cum non sit* (873A, 873B) and col. 874 *c, non est d,
cum igitur* … *cum propriis propo-|suimus exemplis.* (874A, 874B); (2) the sixteen-line list set FULL WIDTH across both columns;
(3) two columns again, col. 873 *Ac de his quidem qui per connexionem* (indented) … and col. 874 *in contrariis medietate
carentibus* …. The text runs straight on: tier 1 left → tier 1 right → the list → tier 3 left → tier 3 right. **No word is
printed twice; 0011's tail and 0012's head do not overlap.** The gutter carries A and B in tier 1 only (B beside 873 *hoc modo : si
cum non est a* and 874 *ut in propositione fuerant collocatae*) and C, D in tier 3 (first printing: C beside *ficta sint*, D beside
*faciet syllogismum*; second printing: C beside *Ac de his*). **No second B is printed** at *Ac de his* or at *in contrariis*: the
TEI's second `<pb n="0873B"/>` (line 2780) and second `<pb n="0874B"/>` (line 2806), and the bare `<pb n="0873"/>` before the list
(line 2761), are the digitizer's way of resuming each column below the full-width block. The Latin of 0011 was translated exactly
as it stands; nothing filed (anchors are the orchestrator's: hard rule 1).

### Glossary additions (keep)

| Latin | English | Notes |
|---|---|---|
| *praeter; sine; cum; simul esse* | apart from; without; with; to be at the same time | the term relations of 868D–871D: *a praeter c esse non possit* "*a* cannot be apart from *c*" |
| *astruere* | to establish | 868A, opposite *destruere* "to destroy" (§0) |
| *continuo* | straightway | 868D (*protinus* stays "forthwith", stint 5) |
| *copulare; connectere; texere / contexere; conjugatus* | to couple; to connect; to weave / to weave together; conjugated | stint 3 kept |
| *medicus, medicina; artifex, artificium; aeger, aegritudo; sanus, sanitas* | physician, medicine; craftsman, craft; sick, sickness; healthy, health | the terms of 868D–874B |
| *rationale / rationabile; irrationale / irrationabile* | rational; irrational | both forms are printed (871A–C) and English has one word for each pair; recorded, not distinguished |
| *invitale; inanimatum; niger / nigrum; albus / album* | lifeless; inanimate; black; white | §1 |
| *differentiae propositionum* | the differences of the propositions | 868B |
| *hoc pacto* | on this agreement | 870A |
| *desiderare* | to desire | 869D |
| *per exempla currentes* | running through the examples | 867D |
| *proferre; collocare* | to bring forth; to place | 874A–B |

### Plate and printing sites (PENDING patches: `data/briefs/7788-PENDING-TEI-PATCHES.md`; the English renders the plate)

- **868B (0010 list line 1, `⟦p11⟧`) TEI *Si cum est a, est b, sit c, est d.* → plate *cum sit c*.** First printing (third copy p440,
  600 dpi) *Si cum est a, est b, cum sit c, est d.*; second printing p429 the same. The TEI dropped *cum*; digitization fault. English
  "when *c* is".
- **872A (0011 s57) *superius positatarum propositionum*: E11, NO `[sic:]`.** First printing (p442): *posita-|tarum*, the syllable
  *ta* set twice across the line break; second printing p431: *posi-|tarum*, clean. A printing difference, not Migne's text: under E11
  the TEI is filed toward *positarum* and the English reads "set out above", no marker.
- **874A (0011 s90, the third syllogism of the fifteenth) TEI *cum igitur non sit a, est b;* → plate *est c;*.** First printing (p443,
  600 dpi): an x-height italic letter with a filled bowl and NO ascender, not *b* (every italic *b* on the page has its ascender);
  stint 1 flagged it as damaged. Second printing p432: ***c***, clean (*cum igitur non sit, a, est c ;*). The plate prints *c*; the
  TEI's *b* is the digitizer's. Filed toward *c*; the English renders *c* with a `[cj:]` (below), since the syllogism requires *b*.
- **Read and kept (= TEI):** 873A–B (s86) *Atqui cum non sit a, non est b, cum sit c, est d* without *igitur* in BOTH printings
  (p443; p432): rendered without "therefore", no marker (nothing false is asserted). 873B (s88) *est d, cum igitur*: the first
  printing's mark is a point or a comma (p443, 600 dpi), the second printing a comma (p432), = TEI. 873A (s87) *quarta-decima*
  hyphenated in the first printing, *quarta decima* in the second, = TEI. 867D *agnosce:e* (worn *r*), 868A *pos:erior*, 868B
  *proposi:ione* (worn sorts, first printing), all = TEI. 868D *animatum est, ani-|mal est* (both printings): see sense sites.
- **The second printing's own resettings in this range (= TEI not affected):** 868B list line 5 *est non b*; 868C list line 12 (*Si
  cum non sit a, est b, cum non sit c, non est d.*) DROPPED (15 lines); 870D *et b sine b* (first printing *sine d*); 872C (s76) *cum
  igitur sit c, est b* (first printing *sit a*); 874A *non sit, a,*.

### `[cj:]` fired (both printings read)

- **870C–D (0011 s40) *ita enim si cum a sit negatum, b sequatur, cum a negabitur, d esse necesse est*. `[cj: *a*; read *c*]` on the
  second *a*.** First printing p441 (600 dpi) *cum a nega-|bitur*, an italic *a*; second printing p430 the same. The eleventh
  proposition is *si cum non est a, est b, cum non sit c, est d*: the second condition denies *c*, which s41 says in its own terms
  (*cum negabitur esse invitale*, and *c* is *invitale*). With *a* the clause denies again the term already denied. "when *a* [cj: *a*;
  read *c*, "*c*"] shall be denied".
- **871A (0011 s43) *Si tamen inanimatum homo sit, et sit album*. `[cj: *homo*; read *non*]`.** Both printings *homo sit* (p442;
  p431). The twelfth proposition is *si cum non sit a, est b, cum non sit c, non est d* with *a* inanimate; its instance is "if the
  inanimate is NOT, and it is white, when it is not lifeless, it will not be black", as every other proposition's closing example runs
  (s22, s26, s31, s35, s49). "the inanimate is a man" is a real phrase that misleads. "If however the inanimate is a man [cj: *homo*;
  read *non*, "is not"]".
- **872B–C (0011 s71) the sixth: *vel ita, atqui cum sit c, non est d. Cum igitur sit a, est b*. `[cj: *non est d*; read *est d*]`.**
  Both printings (p442; p431). The sixth is *si cum est a, non est b, cum sit c, non est d*; the destroying syllogism assumes the
  opposite of the second condition (*cum sit c, est d*) and concludes the opposite of the first (*cum sit a, est b*), as every other
  proposition's second syllogism does (s60, s63, s65, s67, s79, s81, s83, s84, s88, s92). As printed it assumes the consequent itself.
- **872C (0011 s76) the eighth: *atqui cum sit a, non est b, cum igitur non sit c, est d*. `[cj: *est d*; read *non est d*]`.** Both
  printings (p442; p431). The eighth is *si cum est a, non est b, cum non sit c, non est d*; positing its first condition must yield
  its second as proposed. A swapped conclusion, as stints 3–5.
- **873B (0011 s90) the fifteenth, second syllogism: *atqui cum non sit a, est b, cum igitur non sit c, est d*. `[cj: *est d*; read
  *non est d*]`.** Both printings (p443; p432). The fifteenth is *si cum non est a, non est b, cum non sit c, est d*; its four
  collections run in pairs (as the fifth's, s69, and the seventh's, s74): the reversed first condition yields the reversed second
  (*cum non sit c, non est d*). As printed it yields the same conclusion as the first syllogism.
- **874A (0011 s90) the fifteenth, third syllogism: *cum igitur non sit a, est c* (plate). `[cj: *c*; read *b*]`.** See the plate site
  above: both printings print a letter that is not *b* (second printing *c*). The conclusion of a destroying syllogism is about *b*
  (*atqui cum non sit c, non est d, cum igitur non sit a, est b*), as the fourth syllogism of the same sentence shows (*… non est b*).
  "therefore when *a* is not, *c* [cj: *c*; read *b*, "*b*"] is".

### Sense sites rendered literally (no marker)

- **868D (0011 s4) *Neque enim idcirco quod animatum est, ani-|mal est, quia qui homo est, animal est*** = both printings (p440; p429).
  The example of s3 is *cum sit animatum, corpus est*, so the point wants *quod animatum est, corpus est* ("it is not because a man is
  an animal that the animate is a body"); the printed *animal* may be an anticipation of the next clause. Not a polarity reversal, and
  the sentence's point (condition does not follow condition) stands either way, so no `[cj:]`: "For neither is what is animate an
  animal on this account, because he who is a man is an animal".
- **869A–B (0011 s13) *homo vero praeter animatum nigrum aut cum albo esse non possit*** = both printings: the second relation (black
  with white) is run into the first with *aut*. Rendered with the printed order: "but a man could not be apart from the animate, black or
  with white".
- **869B (0011 s14), 870A (s23), 871C (s50): the term relations as printed** do not always state the one the proposition needs (s14
  *c vero vel cum a vel cum d esse non possit*, where *b → d* is wanted; s23 *b etiam cum c*; s50 *a quidem si non sit, c non esse
  necesse sit*); the examples carry the needed relations. Rendered as printed.
- **870D (0011 s40) *quocirca ne invitale quidem artifex*** has no verb: "wherefore not even the lifeless a craftsman".
- **871D (0011 s55) *non quo aliter inesse termini esse non possint*** (two infinitives): "not because otherwise the terms could not be
  in, to be".
- **873A (0011 s84) and 872D (s77)** each carry two printed sentences under one stamp (*non est d, atqui* with a comma in the plate;
  *syllogismi. [0872D] Nunc*); both kept under their single stamp, as §1 did for s98.
- **0011 s1 *in omnibus a terminus*:** the first *a* is set roman on the plate (p440), = TEI; kept roman ("the term a"), as stint 3
  kept 854D's roman *b*.
- **0010 s5 *Sive autem prima denegetur*:** "is denied utterly" (§0 *denegare*).
- **0011 s95 *ita ut in prima propositione est posita*:** "as it is posited in the first proposition", as printed.

### Polarity read (own, stint 6)

Every negation in 0010–0011 checked against the Latin after drafting, and every syllogism checked for validity against its own
proposition: the eight list lines of 0010 (867C–D) and the sixteen (868B–C) against the plate one by one; 0010 s4–s5; 0011 s7–s54
(each proposition's *esse / non esse / praeter / cum / sine* and each closing example: the `[cj:]` at s40 and s43); s59–s93, the
forty conclusions one by one (for each proposition (A→B)→(C→D): the positing syllogism (A→B) ⊢ (C→D), the destroying syllogism
(C→¬D) ⊢ (A→¬B), and for the fifth, seventh, thirteenth and fifteenth also (A→¬B) ⊢ (C→¬D) and (C→D) ⊢ (A→B) in their
reversed forms): the `[cj:]` at s71, s76 and the two at s90 were found so; every other step valid; s94–s97 (16 + 16 + 8 = 40).
Apart from the six `[cj:]` sites, no polarity reversal found.

## Stint 7 (chunk 0012)

C5g, Opus, 2026-12-04. Translated chunk 0012 (873/874 below the full-width list, to the end of the work): the sixteen-line list
(`⟦p1⟧`–`⟦p16⟧`, set full width across 873/874) and `⟦p17⟧ ⟦s1⟧`–`⟦s55⟧` (873B *Ac de his quidem* … 876C *Hic operis longitudinem
terminemus.*). **Our scan lacks these columns**: collated word by word on the **third copy (first printing) p443 (873/874: the list
and the bottom tier) and p444 (875/876)**, corners read on each (p443 873 / 874; p444 875 / 87‹6›, the last digit ink-blotted, fixed by
875 at the left and the sequence); 600 dpi at every site below. **Second printing** read at every site below: **p432 (873/874)** and
**p433 (875/876)**, corners read on each. §0–§2 and Stints 2–6 kept unchanged.

**Where the work ends.** p444 (first printing): col. 876 closes at 876C on *Hic operis | longitudinem terminemus.*; a full-width rule;
the title *AN. MANL. SEV. BOETII / LIBER DE DIVISIONE.*; then *De divisione* (7784) in two columns below (*Quam magnos studiosis* …,
gutter D beside *probatus*). Col. 875 ends above the rule at *Si vero sit b, erit a ; quod si sit a, vel non sit b,* (875D). Nothing of
7784 is translated here. The second printing p433 sets the same layout.

**Apparatus fired in 0012: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.** No notes, no figures, no Greek on
these pages (a checked zero: p443 and p444 carry no foot apparatus).

### Glossary additions (keep)

| Latin | English | Notes |
|---|---|---|
| *aut … aut* | either … or | the disjunctive schemes: *aut est a, aut est b* "either *a* is, or *b* is" |
| *conjunctio quae disjunctiva ponitur* | that conjunction *or*, which is put as disjunctive | 876C s52: *aut* cited as a word (§1), so the English word stands in italics |
| *disjunctus; disjunctivus; connexus* | disjoined; disjunctive; connected | §0 kept |
| *sibimet adhaerentia; de majoribus ad minora / a minoribus ad majora* | things adhering to one another; from greater to lesser / from lesser to greater | 875C, 876A |
| *intelligere; sentire* | to understand; to intend | 874C s8, 876C s50 *intelligit* "understands"; 875A s18, 876C s52 *sentit* "intends" |
| *statim* | at once | 876A s39, 876C s50 (*continuo* stays "straightway", *protinus* "forthwith") |
| *accidere; cadere* | to happen; to befall | 876A s42; 876B s46 (stint 5 *cadere* "befall" kept) |
| *segregare; procreare; praemittere* | to segregate; to produce; to premise | 876B s47; 875B s21; 875C s33 |
| *incollectibilis* | uncollectible | §0 kept; 875B s25 (printed *in collectibiles*, below) |
| *aeger, sanus; album, nigrum* | sick, healthy; white, black | the disjunctive examples 874D–875C |

### The list (873/874, `⟦p1⟧`–`⟦p16⟧`)

Collated line by line on the first printing (p443): = TEI in all sixteen lines (line 1 *Sj* worn *i*). Second printing p432: = first
printing except its own resetting of line 12 *cum sit c invitale* (first printing *cum non sit c*). English: one line per printed line;
the scheme *Si cum sit a homo, est b medicus* is rendered "If, when *a* man is, *b* physician is", the letter labelling the term as at
0011 s8 ("as if the terms are *a* man, *b* physician"). **Against the text of 0011** the list prints, in both printings, line 7 *a
animal* (text 870A s23: *a* animate) and line 10 *c inanimatum* (text 870C s36: *c* animate; with *a* inanimate the proposition wants
*c* animate). Migne's list, rendered as printed ("animal", "inanimate"), as stint 3 did for 852D–853A; no marker.

### Plate and printing sites (PENDING patches: `data/briefs/7788-PENDING-TEI-PATCHES.md`; the English renders the plate)

- **873C (s1) TEI *haec ficta sint* → *dicta sint*. E11.** First printing (third copy p443, 600 dpi and enlarged): the first letter is
  an ink-filled sort, bowl-heavy on the left, not certifiable as *f* or *d*; *icta* clean. Second printing p432: ***dicta sint***,
  clean. *haec dicta sint* is the work's closing formula for a section (876B s47 *quae superius dicta sunt*, 876C s54 *sufficienter
  dictum est*); the TEI's *ficta* ("let these have been devised") construes only loosely. Filed toward *dicta* as stint 2 did for
  839D *et*/*ea*; English "let these things have been said". No marker (a printing difference accuses no one). For the orchestrator to
  confirm.
- **874C–D (s12) TEI *sive affirmativo. [0874D] faciet syllogismum.* → *affirmativo,*.** A comma in both printings (first p443 at 600
  dpi, the same tailed mark as after *consequentem* and *modo*; second p432 *affirmativo,*). The TEI's point leaves *faciet syllogismum*
  without a subject; digitization fault. English comma.
- **875A (s16) TEI *negahitur* → *negabitur*.** First printing p444 *negabitur* (top line of col. 875), second printing p433
  *negabitur*. Digitization fault; English "denied".
- **Read and kept (= TEI):** 875A *es· sanus* (first printing, worn *t*); 875A *Item ca propositio* (worn *e*); 876A *in ais terminis*
  (worn *h*); 875B *in collectibi-|les* (see `[cj:]` below); 876A (s39) *ut sit b,* *Sed*: first printing a tailed comma before the
  capital, second printing p433 a point, = TEI (the TEI construes; E11, nothing changes); 876A (s42) *accidere* + a blotted mark
  (first printing), point in the second printing, = TEI.
- **Band letters:** at the TEI's anchors, except that the first printing sets **B beside the line *Et in ea igitur … dicit, aut*
  and C beside *venias quoque … quae***, while the TEI puts `0876B` before *non est a* and `0876C` before *id intelligi*, i.e. at the
  start of the next line: the digitizer's habit throughout this work. Nothing filed (anchors are the orchestrator's: hard rule 1).
  The repeated `[0873B]` (873B *Ac de his*) and `[0874B]` (874B *in contrariis*) and the bare `[0873]` before the list are kept as the
  Latin has them (Stint 6 crux; orchestrator ruling 2026-12-04).
- **The second printing's own resettings in this range (= TEI not affected):** list line 12 *cum sit c invitale*; 875B *et si sit a,
  non erit b* (first printing *si sit b, non erit a*).

### `[cj:]` fired (both printings read)

- **874D (s15) *et si b non sit, erit a; si b non fuerit, non erit a*. `[cj: *non fuerit*; read *fuerit*]`.** Both printings *si b non
  fuerit, non erit a* (first printing p443; second printing p432). The disjunction *aut est a, aut est b* is of contraries lacking a
  middle (s7), and its four consequences run *a → not b; not a → b; not b → a; b → not a*, as s13 sets them out for the connected
  proposition (*sive sit b, non erit a*) and s14 says the disjunctive is the same. As printed the fourth clause contradicts the third
  (*b* not being, *a* both will and will not be). "if *b* shall not have been [cj: *non fuerit*; read *fuerit*, "if *b* shall have
  been"], *a* will not be".
- **875B (s25) *totidem vero in collectibiles complexiones*. `[cj: *in collectibiles*; read *incollectibiles*]`.** Both printings set
  *in* and *collectibi-|les* as two words with an ordinary word space MID-LINE (first printing p444 at 600 dpi; second printing p433),
  so this is the plate's division, not a line-break transcription (the 2026-12-04 ruling covers breaks only). As printed, "as many in
  collectible complexions" says the opposite of the argument: s21–s24 have just counted two complexions that produce syllogisms and
  two that make nothing necessary, and the disjunctive has "as many syllogisms, but as many uncollectible complexions"; §0 already
  carries *incollectibilis* "uncollectible". Glossed additively: "but as many in collectible [cj: …] complexions".

### Sense sites rendered literally (no marker)

- **873C (s3)** is loosely built (*Si … propositarum propositionum ad causarum similitudinem monstravero quae in connexione positae …,
  quot modi, qualescunque conclusiones …, tot etiam in his esse necesse est*): rendered clause by clause with no words supplied.
- **874B (s6) *Quarum quidem ea quae prima est et proponit, aut est a, aut est b.*** has no main verb and is closed by a point in both
  printings; s7 *In his tantum dici potest* supplies it. Kept as two sentences, as printed.
- **875A (s19) *cum si assumatur esse a, non erit b*** = both printings: "when, if it is assumed that *a* is, *b* will not be".
- **875A (s20) *si sit a, non esse b*** (infinitive): "if *a* is, that *b* is not" (§1).
- **875C (s31) *aut est a, aut non b*** (no *est*) = plate: "either *a* is, or not *b*".
- **875C (s33) *in hac vero*:** "but in this one", i.e. the connected proposition *si non est a, non est b*; the imperfects of s33–s34
  and s40–s41 recall what was shown earlier, kept as imperfects.
- **876A (s37) *approbabimur*** (passive form) = plate: "we shall approve".
- **876C (s54) *Et quoniam … sufficienter dictum est.*** a subordinate clause closed by a point, as printed; s55 completes it.
- **s12 *assumpseris*, s49 *Invenias*:** the generic second singular, "thou" (§1).

### Polarity read (own, stint 7)

Every negation in 0012 checked against the Latin after drafting: the sixteen list lines against the plate one by one (each *sit /
non sit / est / non est*); s4–s5 (the four connected and four disjunctive forms); s7–s13 (*si non est a, est b* and its four modes);
s15 (the `[cj:]`), s16 (the sick/healthy example, all four valid); s17–s29 (*aut non a, aut non b* ≈ *si a, non b*: two syllogisms,
two failed assumptions, each *non necesse … vel esse vel non esse*); s30–s37 (*aut a, aut non b* ≈ *si non a, non b*: valid steps
s31–s32, s35–s36; s33–s34 against the connected form; the animal/man example); s38–s46 (*aut non a, aut b* ≈ *si a, b*: s39–s43
valid, s42 and s44 the failed assumptions; the man/animal example s45–s46); s48–s52. Apart from the `[cj:]` at s15 (and the word
division at s25), no polarity reversal found.

### The work is complete

All thirteen chunks are translated; `node scripts/verify-english.mjs 7788` → `verify OK: 13 chunks, columns/notes/sections aligned,
no duplicate paragraphs`. **Apparatus across the work (stints 1–7): 2 `[sic:]` · 0 `[var:]` · 1 `[d:]` · 21 `[cj:]` · 0 `[ed:]` ·
0 `[nt:]`** (3 + 2 + 2 + 4 + 2 + 6 + 2 `[cj:]`).

## Orchestrator, after the blind read (2026-12-04)
- **860C (0007 s15), OUR Latin-file defect, fixed.** The TEI dropped *non* in *dico quia si non est b, non est c*; the plate (third copy
  p436) prints it and the English already rendered it. TEI patched (data/tei-patches/7788.json).
- **855B–C (0004 s35), OUR English, re-pointed.** Following Migne's commas, the English attached each *non* to the wrong term and reversed
  the term polarity of examples 3, 4, 6, 7, 8 against the scheme at 853B–854B. Re-pointed by attaching each *non … est* to the letter that
  follows it (*cum sit a animatum, non est b animal, non est c homo*); no Latin word added or dropped.
- **859C (0007 s5), OUR English, re-pointed:** "is not posited in one mode in both; but…" (the plate's semicolon falls after *non*;
  the English had made the sentence assert the equimodal case).
- **New `[cj:]` (reversals the English had carried unmarked):** 852D list lines 3 and 4 *animatum* → *inanimatum* (850B–C set *b* as
  *inanimatum*); 873 list line 10 *inanimatum* → *animatum* (870C sets *c* as *animatum*); 865A *si enim non sit, est b* → *non sit b*
  (E13: the step runs from not-*b*). Supersede the "rendered literally" entries for these sites.
- Plate map: for cols 841–858 our scan runs (col + 7)/2, not (col + 11)/2 (blind reader; p428 = 849/850).
- Blind read verified all 24 earlier markers; none unwarranted.

- **Wilson 2026-12-04:** the line-break joins *inaequimoda(s)* (859B, 863B, 864A), "non-equimodal", no marker: KEPT.
