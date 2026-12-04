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
