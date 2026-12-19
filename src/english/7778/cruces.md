# *Commentaria in Topica Ciceronis* (text 7778, work 2785; PL 64.1039D–1174A), cruces

Boethius, commentary on Cicero's *Topica*, six books (the sixth breaks off). 57,311 Latin words (chunk-work count), 42 chunks.

## Titles, bounds, layout (reported, NOT changed)

- **Page map.** Our scan `raw/scans/pl064/pl064.pdf`: PDF page = (column + 15)/2 on every page, p527 = 1039/1040 to p594 = 1173/1174,
  corners read on all 68 pages; no break. Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`: PDF page = (column − 13)/2
  (p513 = 1039/1040 … p520; p575 … p580 = 1173/1174). w2's running heads at 1165/1166 and 1169/1170 read LIB. IV. (ours LIB. VI.): a
  running-head difference only. Signatures (ours): p540 PATROL. LXIV. 34, p556 35, p572 36, p588 37.
- **Where 7778 begins.** p527: 7772 (*Elenchi*, CAPUT IX) ends at 1039D *…manifestum.* and 1040D *…prosequi gratias.*; double rule;
  a full-width title block **AN. MANL. SEV. BOETII / IN TOPICA CICERONIS COMMENTARIORUM / LIBRI SEX. / LIBER PRIMUS.**; then two lines in
  each column: 1039D *Exhortatione tua … futurae aetatis*, 1040D *utilitati conjuncta est … ad instruen-*, and the text runs on at 1041A.
  The TEI carries only *LIBER PRIMUS.*; the title block is not added (reported, as at 7771/7781).
- **Where it ends.** p594 top: 1174A *…non debita accedere.* over a double rule; 7781's title block and LIBER PRIMUS below on the same page.
  Boethius's own commentary ends 1169D *Talis etiam fortuitarum rerum concursio est \** with the asterisk note (below); 1169D *Hujus etiam
  generis est fama vulgi* to 1174A is Cicero's *Topica* text, set in italic as one paragraph in TEI and plate.
- **Anchor order (pbMonotonic false).** Five descents, every one at a full-width book head where the plate's reading order runs
  left-column-foot, right-column-foot, then the head and the new book back at the left column: 1064B→1063 (LIBER SECUNDUS, p539),
  1084B→1083 (TERTIUS, p549), 1108B→1107 (QUARTUS, p561), 1130C→1129 (QUINTUS, p572), 1156A→1155 (SEXTUS, p585). The repeated band
  anchors 1063B, 1083B, 1129C, 1155B are the same. Plate order; no fault, no patch (C11 precedent). No missing column.
- **Paragraphs.** The TEI's 116 `<p>` are the plate's (indent detector over pp. 527–594 plus visual check): Cicero's lemmata are separate
  italic paragraphs, indented; commentary paragraphs indented roman. None added or removed. Printed paragraphs over 1,600 words stand
  whole and make the long chunks: 0002 (2,556w, 1048B–1054B), 0004 (2,030w), 0014 (3,244w, 1083B–1090D), 0026 (2,450w), 0028 (3,030w,
  1129C–1137A), 0035 (2,060w).
- **Figures.** None on any of pp. 527–594 (checked zero, all 68 pages viewed). p548 a black blot before *Ut si ita respondeas* (1082B):
  ink, not text.
- **Foot notes.** Three, all the ASTERISK layer, `data/plate-notes/7778.tsv`, injected as `[cn: * | …]` (English `[nt: …]` opposite):
  1. p555, 1096B: *Haec verba,* nam quia, *redundare videntur.* (key after *sic disseram:*; note under the left column; w2 p541 same).
  2. p567, 1119B: *Legendumne,* ea ἀποφατικά Graecis aientibus? (key in the italic lemma after *contraria aientibus*; the text prints
     ἀποφατικὰ grave, the note ἀποφατικά acute; w2 p553 at 600 dpi the same).
  3. p592, 1169D: *Finis hujus sexti desideratur et totus septimus, quo sequens Ciceronis textus exponebatur.* (w2 p578 prints *Fini*.)
  No numbered or lettered notes anywhere. coverage.json not written by me (orchestrator).
- **Migne's inline brackets** (in the TEI, seen on the plate): 1065B *[est]*, 1068B *[F. esse]*, 1120C *[an. inveniuntur?]*,
  1147C *[an solitum?]*. Translated and kept in square brackets as Migne's own (Pattern 19), e.g. "[perhaps: to be]".
- **Greek** (TEI `<foreign>`, ~45 words), read at the plate (300–400 dpi) and agreeing with the TEI everywhere; no Greek patch:
  1068C/D συζυγία ×3; 1082A/B ἀτέχνους; 1093B ἔννοιαν; 1099A κατ' ἀντίλεξιν, τύπος; 1099B ἐννοηματική; 1099C ποιῶδες, ὑπογραφική;
  1099D κατὰ διαφοράν, ὑποτύπωσις; 1104D εἰδέας; 1105A ἔννοιαν, πρόληψιν; 1106C ἔννοιαν; 1110D ἐτυμολογῖαν (circumflex as printed);
  1111A–B σύμβολον (1111B the plate also prints *Aritstoteles*, TEI the same); 1111C ἐτυμολογία, ἔτυμον, λογός (accent as printed);
  1116D ἐπαγωγὴν; 1119A στερητικὰ; 1119B ἀποφατικὰ; 1119C ἀντικείμενα; 1121B/C στερητικὰ; 1122A ἀποφατικά; 1134A ὑπεραποφαντική;
  1165B κατ' ἀντίλεξιν, ὡς τύπος, ἐννοηματικὴ; 1165C ποιώδης, ὑποτύπωσεις; 1170B ὑπόθεσιν, θέσιν; 1170D ὑπογραφήν; 1172B στάσις;
  1172C κρινόμενον. ⚑ Read only at 150 dpi (letters, not accents): 1108D/1109B σχήματα, 1112B συζυγίαν, 1115D ἐπαγωγὴ: the stint
  translating those columns re-reads the accents.

## §0. GLOSSARY (whole work; later stints keep these renderings)

Inherited from 7781 (*De differentiis topicis*) and 7775 (*Interpretatio Topicorum*), which govern the topical vocabulary, and from
7784, 7772, 7773, 7771 (Tier C logic). Counts are over the whole Latin of 7778; "first" is the first column where the term stands.

**The art and its parts**

| Latin | English | first / note |
|---|---|---|
| *ratio disserendi; disserere* | method of discoursing; to discourse | 1041C (7781). *ratio* elsewhere split by sense as 7781: "method" (*ratio disserendi*, *ratio judicandi*), "account" (*morum ratio* 1042D, *formae ratio* 1047A, *eadem ratio* 1046A), "reason" (the faculty, 1044D *ratio … decreverit*; *via et ratione* 1043B; and the *argumentum … ratio* of the definition, 1041C/1048A) |
| *invenire; inventio; inventum* | to discover; discovery; thing discovered | 1041C / 1043A (7781). *ars inveniendi* "the art of discovering" |
| *judicare; judicium; judicatio* | to judge; judgement; judging | 1041C / 1042D. *judicatio* (the act) "judging", kept apart from *judicium* "judgement" |
| *logice; logica; dialectica / dialectice; topice; analytice* | *logice*; logic; dialectic / *dialectice*; *topice*; *analytice* | 1045A–1047C. The Greek-form names (in -e, accusative -en) italic in their nominative, as 7781; the Latin forms *logica, dialectica* roman. *analytice prior / posterior* "*analytice* prior / posterior"; *elenchi* italic |
| *Topica (Ciceronis / Aristotelis); topicus* | the *Topics*; topical | 1041A. Italic as a title where the book is meant; Cicero's own reference to Aristotle's books (*in Aristotelis Topica quaedam*, 1042A) roman, "certain Topics of Aristotle" |
| *disciplina; scientia; peritia; ars; artificium; facultas* | discipline; knowledge; skill; art; art (craft); faculty | 1041A–1045B (7781/7775) |
| *colligere; collectio* | to infer; inference | 1045B (RULED). Where *colligere* is literal gathering it is rendered "gather" and logged: 1044B *breve … quod colligit* "what it gathers"; 1045B Plato's *in unum … colligere* "gather into one"; 1045D/1046A *specierum collectione* "by the gathering of species" |
| *subalternus* | subaltern | (RULED; no occurrence counted yet) |
| *partitio; partiri; divisio; dividere* | partition; to partition; division; to divide | 1045B. Kept apart: Cicero's *partitio* vs *divisio* matter in Book II |
| *definitio / diffinitio; definire / diffinire; diffinitivus* | definition; to define; definitive | 1041C; both spellings as printed |
| *enumeratio (partium)* | enumeration | 1056B |
| *notatio; nota; etymologia (Greek ἐτυμολογία)* | notation; mark; etymology | 1062B; 7781 *a nota (notatione)* "from the mark (from notation)" |
| *conjugata* | conjugates | 1064B (7781/7775) |
| *genus; forma; species* | genus; form; species | 1048C. *forma* = Cicero's term for the species is "form" (7781 *a forma* "from the form"); *forma* the formal cause (1046A, 1047A) also "form" |
| *similitudo; differentia; contrarium* | likeness; difference; contrary | 1041C / 1045B / 1058C. *a similitudine* "from likeness" |
| *adjuncta; antecedentia; consequentia; repugnantia* | adjuncts; antecedents; consequents; incompatibles | 1057D, 1064B (7781). *consequentia* the abstract "consequence", *repugnantia* the abstract "incompatibility" (7781 stint 2) |
| *causa; effecta / effectus; efficiens* | cause; effects; efficient | 1064B. *causa* split as 7781: "case" where it is the rhetorical/forensic case (1041D *paribus in causis* "in like cases"), "cause" the cause of an effect; *X causa* "for the sake of X" |
| *comparatio (majorum, parium, minorum)* | comparison (of greater, equal, lesser things) | 1064B |
| *testimonium; auctoritas* | testimony; authority | 1044A / 1080B. ⚑ *usus auctoritas* (1080B, Roman law) is a different word: see the law table |
| *locus; loci; sedes argumenti* | place; places; seat of an argument | 1041B / 1048A (7781) |
| *argumentum; argumentatio* | argument; argumentation | 1041C (7781) |
| *fides; facere fidem* | assurance; to produce assurance | 1043A, 1048A (7781) |
| *maxima propositio; propositio; enuntiatio* | maximal proposition; proposition; enunciation | 1052A (7781) |
| *differentia (of a place)* | difference | as 7781 *differentiae topicae* "topical differences" |
| *probabilis; probabilitas; verisimilis; verisimilitudo; necessarius* | probable; probability; verisimilar; verisimilitude; necessary | 1045B (7781) |
| *sophisticus; cavillatorius; cavillatio; cavillari* | sophistical; cavilling; cavil; to cavil | 1045C (7784 *cavillatio* "cavil") |
| *quaestio; propositum; causa; thesis / hypothesis* | question; proposal; case; thesis / hypothesis | 1047C. *quaestio infinita / finita* "infinite / finite question" (1108C onward); *propositum* "proposal" (7781). Greek ὑπόθεσιν, θέσιν at 1170B stay Greek |
| *status; constitutio* | state; constitution | 1172B στάσις in Greek; Latin *status* in the rhetorical sense "state" (7781); 1074C *prioris status permutatio* is legal standing, "state" too |
| *dialecticus; orator; rhetor; philosophus; jurisconsultus / jurisperitus* | dialectician; orator; rhetorician; philosopher; jurisconsult / one skilled in law | 1042A |
| *syllogismus; inductio (ἐπαγωγή); enthymema; exemplum* | syllogism; induction; enthymeme; example | 1046D |
| *speculatio; speculari; inspectio* | speculation; to speculate; inspection | 1044D |
| *negotium* | business | 1047D (7772/7781) |
| *prooemium; benevolentia; attentio; docilitas; auditor* | proem; goodwill; attention; docility; hearer | 1042A–D. *captare benevolentiam* "capture goodwill" |
| *juris interpres; cavere* | interpreter of the law; to take precautions | 1042B–C, 1044A (Trebatius's office: *cavere* is the jurist's drafting of safeguards; rendered "take precautions", no note) |

**Roman law (one rendering each; no explaining in the English)**

| Latin | English | first |
|---|---|---|
| *jus civile; jure civili* | the civil law; by civil law | 1058D |
| *aequitas* | equity | 1041D |
| *stipulatio* | stipulation | 1108C |
| *usus auctoritas (fundi)* | use-and-warranty (of land) | 1080B. The Twelve Tables' term, two nouns; kept as one hyphenated term |
| *usucapio* | usucapion | 1081A |
| *mancipium; mancipatio; res mancipi; emancipatio* | mancipium; mancipation; things of mancipium; emancipation | 1075D, 1094B. *mancipatio* the act "mancipation"; *mancipium* (the power or the thing held) left as "mancipium" |
| *nexum; traditio alteri nexu* | nexum; delivery to another by nexum | 1094B (*connexum* 1046D is logic, "connected") |
| *in jure cessio* | cession at law | 1094B |
| *postliminium* | postliminium | 1111A |
| *gens; gentilis; gentilitas; agnatio* | gens; gentile; gentility; agnation | 1092A, 1093B |
| *testamentum; legare; legatum; haeres* | testament; to bequeath; legacy; heir | 1060B, 1072A, 1055D |
| *dos* | dowry | 1063C, 1075D |
| *tutela* | tutelage | 1074C |
| *ususfructus* | usufruct | 1072A |
| *census; vindicta; manumittere* | census; the rod (of freedom); to manumit | 1060B–C |
| *capitis diminutio* | diminution of head | 1074C |
| *sui juris* | of their own right | 1075A |
| *aedes; servitus* | house; servitude | 1071D, 1060B |
| *fiducia; mandare; procurator; socius* | trust; to commission; procurator; partner | 1115D |
| *sponsio* | sponsion | 1154C |
| *judicium (forensic); formula* | trial; formula | 1108C *judiciorum formulam* "the formula of trials" |

**placitum sites** (running list; Wilson has not ruled the split): **none.** A search of the whole Latin (`placit`) finds no occurrence
of *placitum* in 7778. Later stints: nothing to add unless a re-chunk changes the text.

## §1. CONVENTIONS

- Heads: `## BOOK ONE.` … `## BOOK SIX.`; a continuation chunk `## BOOK ONE. (cont.)`, as the Latin. The title block on p527 is not in
  the TEI and not added.
- **Cicero's lemmata** are set by Migne as separate indented paragraphs in italic: the English keeps each as its own paragraph, wholly
  italic, translated from the Latin as printed (no English Cicero, no correction toward a modern *Topica*). Short quotations of Cicero
  inside Boethius's prose that Migne prints in italic (1041B–D incipits) stay italic and are translated. Greek-form names inside an italic
  lemma (1044C *dialecticen*, *Topicae*) run in the lemma's italic.
- Second person singular **thou** (Patricius at 1039D; Trebatius in Cicero's proem; the generic *inspicias*, 1046D), Pattern 17.
- Examples run on without quotation marks (7781).
- Migne's inline brackets translated, kept in brackets.
- Greek kept in Greek script as printed (accents as printed).
- The Cicero text 1169D–1174A (after the lost commentary) is translated as a lemma (italic).
- *hoc esse A quod B* → "what is B is A" (tier ruling), from the first occurrence.

## §2. TEI PATCHES

### Written before chunking (`data/tei-patches/7778.json`, applied)
- **1044C** lemma *partes, unam inveniendi* → *unum*: the plate prints *unum* in both printings (our p529, w2 p515). Gender slip is
  Migne's; Pattern 9, no exponent ("one of discovering").
- **1048A** lemma *sic eum* → *sic cum*: both printings (our p531, w2 p517).

### PENDING (found after chunking; the English renders the sound printing; no marker)
- **1042C** Cicero's proem *et si admonitore non egis* → *eges*. Our p528 prints a dropped sort *eg s,*; the second printing (w2 p514,
  300 dpi) prints *eges*; the TEI's *egis* is the digitizer's guess at our damaged copy. E11: English follows the construing printing,
  "even if thou needest no reminder". Proposed patch: `{"col":"1042C","find":"admonitore non egis","replace":"admonitore non eges"}`.
- **1048D** (stint 2, chunk 0002 ⟦s20⟧) *nunc explicandis locus* → *explicandi*. Both printings print *explicandi* (our p531, w2 p517,
  300 dpi, zoomed: no *s*); the TEI's *explicandis* does not construe. English renders the plate, "the place does not now seem suited
  for explaining". Proposed patch: `{"col":"1048D","find":"nunc explicandis locus","replace":"nunc explicandi locus"}`.
- **1050A** (stint 2, chunk 0002 ⟦s42⟧) *Ili vero sunt praedicatus* → *Hi*. Both printings print *Hi* (our p532, w2 p518); *Ili* is a
  non-word of the digitization. English renders the plate, "And these are". Proposed patch:
  `{"col":"1050A","find":"Ili vero sunt praedicatus","replace":"Hi vero sunt praedicatus"}`.
- **1069D** (stint 5, chunk 0009 ⟦p4⟧ ⟦s10⟧) *quidam testamento mulien argentum* → *mulieri*. Both printings print *mulieri* (our p542, w2 p528);
  *mulien* is a non-word of the digitization. English renders the plate, "to a woman". Proposed patch:
  `{"col":"1069D","find":"testamento mulien argentum","replace":"testamento mulieri argentum"}`.
- **1070D** (stint 5, chunk 0009 ⟦p6⟧ ⟦s4⟧) *in quamdam contrabitur portionem* → *contrahitur*. Both printings print *contrahitur* (our p542,
  w2 p528). English renders the plate, "is contracted". Proposed patch:
  `{"col":"1070D","find":"in quamdam contrabitur portionem","replace":"in quamdam contrahitur portionem"}`.
- **1074D** (stint 5, chunk 0010 ⟦p7⟧ ⟦s22⟧) *quae testamentum confeceret* → *confecerat*. Both printings print *confecerat* (our p544,
  w2 p530); *confeceret* is a non-word. English renders the plate, "had made". Proposed patch:
  `{"col":"1074D","find":"quae testamentum confeceret","replace":"quae testamentum confecerat"}`.
- **1077D** (stint 6, chunk 0011 ⟦p4⟧ ⟦s1⟧, lemma) *ancillarum usum fructum legavit a filio* → *usumfructum*. Our p546 prints one word at
  the line start (*ancillarum / usumfructum legavit*), as the lemma's own *usumfructum non amittet* and the prose throughout. A word
  division of the digitization; no English effect ("the usufruct"). Proposed patch:
  `{"col":"1077D","find":"ancillarum usum fructum legavit","replace":"ancillarum usumfructum legavit"}`.

## Stint 1 (chunks 0000–0001, 1039D–1048A, 3,017 Latin words; pp. 527–531 collated word by word)

### Collation result
pp. 527–531 read at 300 dpi against the chunk text: two TEI faults patched before chunking (above), one pending (1042C). Otherwise the
TEI is the plate word for word, including the readings below.

### Markers
- **1041D ⟦p1⟧ ⟦s15⟧** *Quanta vero pars reliqua si Topicorum*: *si* printed in both printings (our p528, w2 p514). A real word that
  wrecks the construction (*quanta … pars reliqua sit* is needed for the indirect question) → `[cj: *si*; read *sit*, "is"]`.
- **1044D ⟦p2⟧ ⟦s1⟧ (chunk 0001)** *vel judicium constituatur, ascensus vel exercendae vitae dirigatur intentio*: our p529 prints
  *ascensus* "ascent"; the pairing with *judicium* wants *assensus* "assent" → `[cj: *ascensus*; read *assensus*, "assent"]`.
- **1047B ⟦s47⟧ (chunk 0001)** *Illa vero pars quae in indicando posita est*: printed *indicando* (our p531); the antithesis to *quae de
  inventione docet* is the part of judging → `[cj: *indicando*; read *judicando*, "judging"]`.

### Sense, as printed (no marker)
- **1042B ⟦p2⟧ ⟦s5⟧** *velut eos per te ipse legeres, vel ut totam rationem … acciperes*: printed *velut* (both printings), against the
  *vel ut … vel ut* pairing Cicero's sentence needs. It construes loosely ("as though thou shouldst read them"), so rendered as printed.
- **1042C ⟦s13⟧** *ut veni Veliam tanquam et tuos vidi*: printed *tanquam* (both printings); construes thinly ("as though also I saw
  thine"); rendered as printed.
- **1042C ⟦s13⟧** *ne si tuto id quidem* "not even if that were safely permitted me": *ne … quidem* carried.
- **1044C ⟦p1⟧ ⟦s4⟧** lemma *artem quae Topicae dicitur*: plate *Topicae* (italic within the italic lemma). Rendered *topice*, the name,
  Pattern 9.
- **1046D ⟦s39⟧** *omnemque compositum*: gender slip, Pattern 9, "every composite".
- **1046B ⟦s29⟧** *prior illa partitio, logice tribus partibus segregata*: *logice* taken as the Greek-form noun (nominative), "*logice*
  being set apart into three parts"; the participle could go with *partitio*; the English keeps the ambiguity as close as it can.
- **1041C ⟦s11⟧** *Argumentum autem rationem, quae rei dubiae faciat fidem, secundi libri explanatio subsistat*: the segmenter split
  the quotation of Cicero's definition from its clause; the Latin is roman on the plate (not italic), and the English keeps it roman:
  "An argument, however, a reason …: there the explanation of the second book halts."
- **1044B ⟦s29⟧** *attentionis necesse est animadversione fungatur* rendered close, "must needs discharge the regard of attention".
- **1044A ⟦s27⟧** *se ne debitam redderet gratiam occupationum necessitate constrictum* "constrained … so that he did not render the
  favour owed" (*ne* = result, carried as a negative).

### Polarity read (own, stint 1)
Every *non / nec / neque / nisi / ne / nullus / nihil / minime* in 0000–0001 checked against the English: 0000 ⟦s2⟧ *non quod*, ⟦s5⟧
*nec … imminuit*, ⟦s6⟧ *non … sed*, *non dedecet* "it is not unbecoming", ⟦s7⟧ *non me oportuisset … nisi*, ⟦s15⟧ *neque … neque*,
*nisi*, p2 ⟦s4⟧ *sine ullo errore*, ⟦s8⟧ *minime sum admiratus* "wondered at very little", *non esse cognitum*, ⟦s9⟧ *eo minus
ignoscendum … non modo*, ⟦s10⟧ *Non potui … ne … ne*, ⟦s11⟧ *ne si*, ⟦s13⟧ *nec … nec … nec … ne si … quidem … nolui … ne … quidem*,
⟦s14⟧ *non haberem … non egis*; p3 ⟦s12⟧ *non casu … minime concessit*, ⟦s13⟧ *non proprii … non sit alienus*, ⟦s18⟧ *non negligentes
… non facilis … minime … miratum*, ⟦s19⟧ *non … non*, ⟦s20⟧ *non poterit abesse*, ⟦s22⟧ *ne … quidem*, ⟦s25⟧ *nullam*, ⟦s27⟧ *ne*,
⟦s28⟧ *ne … quidem … nulla*, ⟦s31⟧ *non eges, ne*, ⟦s34⟧ *nec … stringat* "let not … graze", ⟦s35⟧ *nec*. 0001 ⟦p2⟧ ⟦s1⟧ *aut non
faciendum*, ⟦s3⟧ *nisi*, ⟦s4⟧ *ne*, ⟦s8⟧ *nihil*, ⟦s16⟧ *non potest*, ⟦s17⟧ *nemo*, ⟦s18⟧ *non potest abesse*, ⟦s19⟧ *Neque … nisi*,
⟦s20⟧ *non est dubium quin*, ⟦s23⟧ *Nisi … non potest*, ⟦s24⟧ *nequit*, ⟦s25⟧ *Non … nec … nec*, ⟦s33⟧ *non necessaria … sed*,
⟦s36⟧ *neque … neque*, ⟦s37⟧ *non possint*, ⟦s48⟧ *nihil*, ⟦s49⟧ *non laborat*, ⟦s53⟧ *non totam … nihil*, ⟦s54⟧ *non potest … nisi*.
All carried; no litotes resolved.

### Owed to stint 2
- Collate p531 lower half (1048B–) and onward from p532; chunk 0002 is one printed paragraph of 2,556 words (1048B–1054B).
- File the 1042C *eges* patch (orchestrator decides whether to re-chunk; re-chunking erases the sentence stamps, and mark-sentences is
  not to be re-run by a stint).

## Stint 2 (chunks 0002–0003, 1048A–1054B, 2,614 Latin words; pp. 531 lower right column–534 collated word by word)

### Collation result
p531 right column from *Post divisionem* (1048A), pp. 532, 533, and p534 down to the end of the lemma *longeque disjuncta sunt.* (1054B),
read at 300 dpi against the chunk text, corners first (1047/1048, 1049/1050, 1051/1052, 1053/1054; running heads AN. MANL. SEV. BOETII /
IN TOPICA CICERONIS COMMENTARIA. LIB. I.). Column marks A–D all where the TEI anchors them. No figures; **no foot notes on any of the four
pages** (each page foot viewed whole). Two TEI faults → PENDING patches (§2: 1048D *explicandi*, 1050A *Hi*); otherwise the TEI is the
plate word for word, including the readings below. Variant sites re-read on the second printing (w2 pp. 517, 518, 520).
Setting: chunk 0002 is one printed paragraph, roman, indented, 1048A–1054B (no break inside it on the plate); chunk 0003 is Cicero's
lemma, italic, indented, its own paragraph (kept wholly italic, wording as 7781 0004 ⟦s7⟧/⟦s10⟧–⟦s11⟧ for the same lemma).

### Markers
- **1049B, 0002 ⟦s25⟧ `[cj: *prohibetur*; read *perhibetur*, "is called"]`.** *Coelum rotundum esse, et non esse, contradictio
  prohibetur*: printed *prohibetur* in both printings (our p532 clean; w2 p518 worn *probibetur*); the TEI the same. A real word ("is
  prohibited") where the sentence names the pair (⟦s24⟧ *totum hoc contradictio nuncupatur*); the work's own *perhibetur* "is termed"
  (1045C *sophistica … cavillatoria perhibetur*) is the verb wanted. Faithful English kept: "is a contradiction prohibited".

### Printing differences (E11; no marker, no patch)
- **1049B ⟦s26⟧** *hoc enim ipso quo dubitabilis est*: our p532 prints *ipse*, w2 p518 *ipso* (= TEI). *ipse* does not construe; the
  TEI already carries the construing printing; English "by this very thing".
- **1049B ⟦s27⟧** *utrumne coelum rotundum sit*: ours *utrumne* (= TEI), w2 *utrumque*; ours construes; nothing changes.

### Sense, as printed (no marker)
- **1048B ⟦s8⟧** *et id esse argumentum dicamus, quod rationem quae faciat fidem*: both printings print the accusative *rationem* with
  no verb in the *quod* clause. Construed as ⟦s13⟧'s full form *id esse argumentum quod sit ratio* and rendered by the tier ruling,
  subject-first: "say that what is a reason which produces assurance is an argument". Nothing supplied in brackets.
- **⟦s13⟧** *id esse argumentum quod sit ratio, rei dubiae faciens fidem* "what is a reason producing assurance for a doubtful matter is
  an argument" (*hoc esse A quod B* ruling; the definition is thereby subject-first, as ruled).
- **⟦s17⟧** *Propositio vero est ratio verum falsumve designans*: *ratio* "account" here (§0 split: the definiens of a proposition, not
  the faculty); ⟦s5⟧/⟦s105⟧ *ratio … faciat fidem* stays "reason" (the definition of argument, as 1041C/1048A).
- **⟦s32⟧** *eam sibi quaestionis partem assumpserit, quam esse defendit*: "that part of the question which he defends, that it is" (the
  affirmative part, *esse*, against ⟦s33⟧ *non esse*).
- **⟦s37⟧** *ne dum stupeamus* (printed in two words, both printings) "much less should we be astonished".
- **⟦s47⟧** *Omnis autem quaestio … necesse est ut …*: anacoluthon as printed; the English keeps the hanging subject.
- **⟦s63⟧** *ejus conclusionis … illa quasi effectrix et propria propositio videtur esse, quae prima est; haec autem est, omnis homo
  substantia est*: *haec* most naturally the conclusion just named; the English keeps the printed order and the ambiguity ("and this is,
  every man is substance").
- **⟦s82⟧** *in paucas atque universales colligere differentias*: literal gathering, rendered "gather" and logged (§0 *colligere* rule).
- **⟦s91⟧** *Item propositiones a partibus ductae … genus est, quod a partibus*: nominative *propositiones* where ⟦s90⟧'s pattern wants a
  genitive; anacoluthon rendered as printed ("Likewise propositions drawn from the parts, … the genus is that which is from the parts").
- **⟦s95⟧** *ut fit integer locus argumenti sedes*: indicative *fit* after *ut*; rendered "so that the place comes to be, entire, the seat
  of an argument".
- **1053D ⟦s102⟧** *locus putabitur maxime propositionis differentia*: both printings (our p534, w2 p520) *maxime* for *maximae*, the
  e/ae spelling (Pattern 9, attested orthography, not a defect); the run of the paragraph (*maximae propositionis differentia* ×3) settles
  the sense: "the difference of the maximal proposition". Logged, no marker.
- **⟦s105⟧** *quae sit vero res dubia, id est pars altera quaestionis* "the one part of the question" (*altera* = one of the two, as
  ⟦s29⟧ *ex alterutra parte*).
- **⟦s107⟧** *Topica Ciceronis atque Aristotelis* is roman on the plate; italic *Topics* in the English per §0 (the books are meant).
- **⟦s20⟧ / ⟦s49⟧** Boethius's own *De topicis differentiis*: ⟦s20⟧ printed lower-case *de topicis differentiis* "concerning topical
  differences" (roman, the subject); ⟦s49⟧ *in Topicis differentiis*, capital, "in the *Topical Differences*" (the title).

### Glossary additions (stint 2; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *praedicatus (terminus); subjectus; praedicare; subjicere; supponere* | predicate; subject; to predicate; to subject; to place under | 1050A |
| *terminus major / minor / medius; extremi termini* | greater / lesser / middle term; extreme terms | 1050A (7787 "greater / lesser") |
| *propositio major / minor* | greater / lesser proposition | 1051A. Kept "greater / lesser", not "major / minor premise", so the link to the greater/lesser term and to *maxima propositio* "maximal proposition" stays visible (⟦s66⟧–⟦s67⟧ build the maximal on the greater and lesser) |
| *medietas* | middle | 1050C, 1051A (*medietatis inventio* "the discovery of a middle"); as 1047B *de medietate* "about the middle" |
| *dubitabilis; indubitatus; ambiguus* | doubtable; undoubted; ambiguous | 1048D |
| *contradictio; affirmatio; negatio* | contradiction; affirmation; negation | 1049A |
| *astruere; destruere; ponere; oppugnare; labefactare* | to establish; to destroy; to posit; to attack; to shake | 1049B (*astruere* as 7781/7771) |
| *ratiocinatio* | reasoning | 1053B (7781) |
| *contextio; contexio; elocutio; prolatio / proferre* | contexture; contexture; elocution; proffering / to proffer | 1050B, 1053B (*prolatio* as 7771; *elocutio* as 7781) |
| *sententia; mens; sensus* | meaning; mind; sense | 1053B–D (*sententia* "meaning" as 7781's logical sense) |
| *continentia (differentiarum); continens* | containing; containing | 1052D (7771 "containing") |
| *differentia divisibilis / specifica* | divisive / specific difference | 1052C. "divisive" for the technical dividing difference; 1046A *divisibilis* (of the power of discovery) stays "divisible" |
| *universalis; particularis; indefinitus; singularis; individuus* | universal; particular; indefinite; singular; individual | 1051C (7781/7771) |
| *enthymema* | enthymeme | 1050B (§0) |
| *constanter; pronuntiative* | firmly; declaratively | 1048D |
| *haerere (in ipso); extrinsecus; quodammodo affecta* | to be fixed (in the thing itself); from without; in some manner disposed | 1054B lemma, as 7781 0004 |
| *Analytici (priores, posteriores); Topicae differentiae* | *Analytics* (prior, posterior); *Topical Differences* | 1051B, 1050B; italic as titles |
| *regnum; consulatus* | kingship; consulate | 1051D |

**placitum sites:** none in 0002–0003 (none in the work, §0).

### Polarity read (own, stint 2)
Every *non / nec / neque / nisi / ne / nullus / nihil / nemo / minime* in 0002–0003 checked against the English: ⟦s4⟧ *Non … docet …
sed*; ⟦s6⟧ *non sunt, ne … quidem … non est … ne … quidem*; ⟦s9⟧ *Minime* "By no means"; ⟦s10⟧ *nemo dubitat*; ⟦s11⟧ *Nullo modo … nihil
… nisi*; ⟦s12⟧ *Nisi … non poterit*; ⟦s15⟧ *non poterit, nullo modo*; ⟦s20⟧ *non videtur*; ⟦s21⟧ *non vero … neque … nemo … et non esse*;
⟦s22⟧ *an non sit*; ⟦s24⟧ *non est*; ⟦s25⟧ *et non esse*; ⟦s27⟧ *an non sit*; ⟦s28⟧ *non est … nec*; ⟦s30⟧ *Nihil … interest*; ⟦s33⟧
*non esse*; ⟦s34⟧ *non totam … sed*; ⟦s36⟧ *minus … ne … causetur* "let him not allege"; ⟦s37⟧ *ne dum … non omnia*; ⟦s44⟧ *nullo modo*;
⟦s45⟧ *non dicitur, nemo*; ⟦s48⟧ *nisi … non poterit*; ⟦s52⟧ *non recedit*; ⟦s53⟧ *non potest … nisi*; ⟦s61⟧ *nihil … aliud*; ⟦s64⟧
*minime dubitat* "does not doubt at all"; ⟦s65⟧ *non intelligit minime comprehendit* "does not at all grasp … does not understand";
⟦s69⟧ *nullus … non est … non est*; ⟦s71⟧ *non egeant*; ⟦s72⟧ *non quaeritur*; ⟦s74⟧ *minime continentur* "are in no way contained";
⟦s75⟧ *neque indigens*; ⟦s77⟧ *non esse … non autem … non est*; ⟦s78⟧ *non videtur … sed*; ⟦s84⟧ *et si non vere*; ⟦s96⟧, ⟦s102⟧ ×1,
⟦s104⟧ *non est dubium quin*; ⟦s102⟧ *nihilominus*; ⟦s109⟧ *non … sed*. 0003: none. All carried; no litotes resolved.

### Owed to stint 3
- **Page split at the boundary:** p534 below the lemma (*Post diffinitionem loci*, 1054B/C onward, chunk 0004) is NOT collated; stint 3
  collates it (p534 foot already viewed: no notes).

## Stint 3 (chunks 0004–0005, 1054B–1060B, 2,715 Latin words; p534 lower right column–p537 to 1060B collated word by word)

### Collation result
p534 right column below the lemma (*Post diffinitionem loci*, 1054B, owed from stint 2), pp. 535 and 536 whole, and p537 down to the end of
the lemma *non est igitur liber.* (1060B), read at 300 dpi against the chunk text (600 dpi at one site), corners first (1053/1054,
1055/1056, 1057/1058, 1059/1060; running heads as stint 2). Column marks A–D all where the TEI anchors them. No figures; **no foot notes
on any of the four pages** (each page foot viewed whole: rules, specks, a stray stroke on p537). **The TEI is the plate word for word over
the whole range: no TEI fault, no pending patch.** Variant sites re-read on the second printing (w2 pp. 521, 522, 523; map (col − 13)/2
holds: w2 p522 = 1057/1058, p523 = 1059/1060).
Setting: chunk 0004 is one printed paragraph, roman, indented, 1054B–1058D; the lemma *Sed ad id totum … juris civilis scientia.* (1058D,
0005 ⟦p1⟧) and the lemma *Tum partium enumeratio … non est igitur liber.* (1060B, 0005 ⟦p3⟧) are italic, indented, each its own paragraph
(kept wholly italic); 0005 ⟦p2⟧ roman, indented. Cicero's words quoted inside Boethius's prose (1054C *Ex his locis …*, 1056B *In ipso tum
ex toto …*, 1056C/D, 1059A *Tum, inquit, dicimus …*, and the in-text formula 1059C/D) are ROMAN on the plate and roman in the English.

### Markers
None fired.

### Printing differences and plate marks (E11; no marker, no patch)
- **1058D** before *Post locorum bifariam* (0005 ⟦p2⟧ ⟦s1⟧): our p536 prints a black mark at the indent; at 600 dpi it is no letter (a
  risen space), and w2 p522 has nothing there. Not text; nothing added.
- **1059D ⟦s15⟧** *Diffinio igitur jus civile*: ours *Diffinio* (= TEI), w2 p523 *Diffinitio*. Ours construes ("I define"); nothing changes.
- **1055B ⟦s20⟧** *nihil est*: our p535 worn, reads *ett*; TEI *est*. **1056A ⟦s34⟧** *claudunt in se*: our p535 worn *so*, w2 p521 *se* (=
  TEI). Worn sorts; nothing changes.

### Sense, as printed (no marker)
- **1054C 0004 ⟦s5⟧** *Id autem minime extrinsecus positos esse designat, quod si inter id quod dicimus … haerere argumentorum locos, et
  non haerere nihil est medium*: *id … minime* = the *aut minime* of ⟦s4⟧; the *quod si* clause has no apodosis (anacoluthon). Rendered
  as printed: "And that "not at all" designates that they are placed from without, because if between … there is nothing middle."
- **1055C 0004 ⟦s24⟧** *Quaerit enim quaestio ipsa de quo agitur an habeat locum*: nominative *quaestio* fronted out of the indirect
  question; rendered "he asks whether the question itself, which is treated, has a place" (Victorinus the subject of *quaerit*).
- **1055D 0004 ⟦s31⟧** *ut brevi sententia colligam*: literal gathering (summing up), rendered "to gather it in a brief sentence" and
  logged (§0 *colligere* rule).
- **0004 ⟦s52⟧–⟦s57⟧, ⟦s61⟧** *idem est A quod B* (*Unaquaeque res idem est quod totum*; *idem est Roma quod tota civitas*; *idem est
  dicere … quod …*; *idem rei diffinitio quod nomen significat*): the identity idiom, rendered "is the same as" (symmetric); NOT the
  ruled *hoc esse A quod B*. **⟦s68⟧** *Quis enim dicat id esse cujuslibet rei vocabulum quod ipsa res est, quam designat?* IS the ruled
  idiom, rendered subject-first: "who would say that what the thing itself is, which it designates, is the word of any thing you please?"
- **1057C/D 0004 ⟦s66⟧** *licet unum sit, quod ipsum est totum, et quot sunt partes undique confluentes*: *quot* in both printings (our
  p536, w2 p522); construes thinly ("as many as are the parts"); rendered as printed.
- **1058C 0004 ⟦s79⟧–⟦s80⟧** *non igitur locus esse poterit loci, sed velut genera in species. Ita nunc sit divisio locorum*: the
  segmenter's break after *species*; the English keeps it ("but as genera into species. So let the division of places now be").
- **1058C 0004 ⟦s82⟧** *quod in locorum speciebus, aliter sese habet* "which stands otherwise in the species of places".
- **0005 ⟦p1⟧ ⟦s1⟧** lemma *Sed ad id totum … quasi involutum evolvit id de quo quaeritur*: no expressed subject for *evolvit*; "it
  unrolls", nothing supplied.
- **1059D 0005 ⟦s16⟧** *quae diffinitio quaestionum totum est*: plural *quaestionum* in both printings (our p537, w2 p523) where ⟦s8⟧ has
  *ejus termini totum*. A real word; the English "the whole of the questions" asserts nothing false (the term is in the question), so no
  `[cj:]`; logged.
- **1060A 0005 ⟦s22⟧** *eodem autem loco qui in ipso est, et a toto*: elliptical ablative, "and in the same place which is in the thing
  itself, and from the whole"; nothing supplied.
- **0005 ⟦p3⟧** lemma *censu … vindicta … testamento*: "by census, nor by the rod, nor by testament" (§0; 7781 1185B "by the census, … by
  testament, or by the rod").
- **0004 ⟦s14⟧** *in quaestionibus disceptandis* "in questions that are to be disputed".

### Glossary additions (stint 3; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *ipsum (de quo agitur); in ipso; de quo agitur* | the very thing (which is treated); in the thing itself; which is treated | 1054C (0003 lemma "that very thing which is treated"; 7781 0004 "in the thing itself") |
| *haerere; inhaerere; adhaerere* | to be fixed; to inhere; to adhere | 1054C, 1054D, 1059C (*haerere* as stint 2) |
| *affecta; ab / ex affectis* | the things disposed; from the things disposed | 1056B (7781) |
| *partium enumeratio; ex partibus; a / ex toto; a / ex nota* | enumeration of parts; from the parts; from the whole; from the mark | 1056B (§0, 7781) |
| *tractare; tractatus* | to handle; treatment | 1056B, 1058A; kept apart from *agitur* "is treated" (*de quo agitur*) |
| *principales ac maximi loci* | principal and maximal places | 1056A |
| *res; per se* | thing; through itself | 1055D |
| *copia (argumentorum)* | abundance (of arguments) | 1055B |
| *relatio; cognatio; referre; reducere* | relation; kinship; to refer; to lead back | 1056B, 1058A (*cognatio* as 7771) |
| *vocabulum; nomen; oratio* | word; name; speech | 1056C (7781/7771); *simplex orationis pars* "a simple part of speech", *orationes integrae* "entire speeches" 1060A |
| *involutus; involute; evolvere; explicare; explicatio; complicatus; coactus* | wrapped up; wrapped up (adv.); to unroll; to unfold (to explain, of exposition: 1056C *explicabo*); unfolding; folded together; compressed | 1057B, 1058D |
| *partes substantiales; magnitudo* | substantial parts; magnitude | 1057B–C |
| *ratus (conjunctio)* | ratified | 1055B |
| *jus civile; aequitas constituta; formula* | the civil law; equity established; formula | 1058D lemma (§0; 7782 "established equity") |
| *census; vindicta; testamento liber factus* | census; the rod; made free by testament | 1060B lemma (§0; 7781) |
| *Victorinus* | Victorinus | 1055B |

**placitum sites:** none in 0004–0005 (none in the work, §0).

### Polarity read (own, stint 3)
Every *non / nec / neque / nisi / ne / nullus / nihil / nondum / minime / nequit* in 0004–0005 checked against the English: 0004 ⟦s2⟧
*neque … nec*; ⟦s3⟧ *Nihil … addi vel minui*; ⟦s4⟧ *aut minime*; ⟦s5⟧ *minime … et non haerere nihil est medium*; ⟦s6⟧ *nulla est
medietas*; ⟦s7⟧ *non inhaerere … dubium non est quin nihil*; ⟦s12⟧ *an minime*; ⟦s13⟧ *si non inest*; ⟦s14⟧ *non inesse*; ⟦s20⟧ *nihil …
nisi*; ⟦s21⟧ *non possunt, neque*; ⟦s22⟧ *nullam … neque … neque*; ⟦s23⟧ *ne … quidem*; ⟦s24⟧ *minime oportuit*; ⟦s25⟧ *non … sed*;
⟦s26⟧ *non potest … non est dubium quin … non possit*; ⟦s28⟧ *Non est … non sunt*; ⟦s29⟧ *non possunt*; ⟦s30⟧ *nondum*; ⟦s31⟧ *nihil …
aliud nisi*; ⟦s32⟧ *non possunt, neque*; ⟦s33⟧ *nec … nec*; ⟦s49⟧ *Nihil*; ⟦s50⟧ *non est dubium quin*; ⟦s51⟧ *tanquam non*; ⟦s56⟧ *Nihil
differt*; ⟦s57⟧ *ne … quidem … nihil*; ⟦s64⟧ *non quae … sed*; ⟦s66⟧ *nihil … nisi … non tamen*; ⟦s71⟧ *in nulla*; ⟦s77⟧ *Nihil … non
convenit*; ⟦s79⟧ *non essent … non igitur*; ⟦s80⟧ *nec*; ⟦s82⟧ *non possunt*; ⟦s84⟧ *nequit*. 0005 ⟦p2⟧ ⟦s2⟧ *minime divisurus*; ⟦s5⟧ *non
terminus … sed*; ⟦s7⟧ *non recedit, ne … quidem recedit, neque enim … sed*; ⟦s15⟧ *non potero … non sejungitur, ne … quidem*; ⟦s18⟧ *Nec
… ulla*; ⟦s19⟧ *Non … sed*; ⟦p3⟧ lemma *neque … neque … neque … non est … nec ulla … non est*. All carried; no litotes resolved.

### Owed to stint 4
- **Page split at the boundary:** p537 below the 1060B lemma (*Sit quaestio utrum aliquis*, chunk 0006) is NOT collated; stint 4 collates
  it (p537 foot already viewed: no notes).

## Stint 4 (chunks 0006–0008, 1060B–1068C, 3,650 Latin words; p537 lower right column–p541 to 1068C collated word by word)

### Collation result
p537 right column below the lemma (*Sit quaestio utrum aliquis*, 1060B, owed from stint 3), pp. 538, 539, 540 whole, and p541 down to
*subjungam.* (1068C), read at 300 dpi against the chunk text, corners first (1059/1060, 1061/1062, 1063/1064, 1065/1066, 1067/1068; our
p539 left corner prints a worn 3 that looks like 5, w2 p525 reads 1063 clean). Running heads LIB. I. on p538, LIB. II. from p540. Column
marks A–D all where the TEI anchors them. No figures; **no foot notes on any of the five pages** (each page foot viewed whole; p540
signature PATROL. LXIV. / 34). **The TEI is the plate word for word over the whole range: no TEI fault, no pending patch.** Variant sites
re-read on the second printing (w2 p525 = 1063/1064, p527 = 1067/1068; map (col − 13)/2 holds).
**p539 and the book head.** Upper section: 1063A–B left (*jubet locupleti … jubet*) and 1064A–B right (*locupleti et caetera … hucusque
sistamus.*); double rule; full-width **LIBER SECUNDUS.**; lower section left 1063B–D (*In tam difficillimi … Sed hoc*), right 1064B
(*genus in plures …*), 1064C (*Postquam locos*). The plate's reading order is the TEI's (stint 1's finding confirmed); chunk 0007's
⟦p1⟧ ⟦s1⟧ `[1063]` is the empty anchor paragraph of the head, kept empty in the English (7781 0006 ⟦p24⟧ precedent); head `## BOOK TWO.`
Setting: 0006 ⟦p1⟧ and ⟦p3⟧ roman, indented; lemma *Tum notatio … ab aere dando.* (1062B–C, 0006 ⟦p2⟧) italic, indented, own paragraph;
0007 ⟦p2⟧ (the prooemium to Patricius) roman, indented; lemma *Ducuntur etiam … aut minorum.* (1063D–1064B, 0007 ⟦p3⟧) italic, indented,
own paragraph across the column turn; 0008 one printed paragraph, roman (1064C–1068C). Cicero quoted inside the prose (1067C/D *Sed hoc
genus in plures partes distributum est*; 1063B *Cum lex Aeliasanctia … et caetera*) roman, roman in the English. Migne's inline brackets
1065B *[est]* "[is]" and 1068B *[F. esse]* "[perhaps: to be]" translated and kept in brackets (§1).

### Markers
- **1063A, 0006 ⟦p3⟧ ⟦s18⟧ `[cj: *nomina*; read *nominis*, "of a name"]`.** *Maxima propositio est, interpretationem nomina idem valere
  quod nomen*: *nomina* in both printings (our p539, w2 p525), = TEI. A real word with no slot in the clause (the maximal proposition is
  about the interpretation OF a name, ⟦s15⟧–⟦s17⟧ *a nominis interpretatione* ×3); faithful English "that the interpretation names is
  worth the same as the name" kept.
- **1063C, 0007 ⟦p2⟧ ⟦s2⟧ `[cj: *mentientes*; read *metientes*, "measuring"]`.** *qui maximum hujus scientiae fructum putant, sua caeteros
  segnitie mentientes*: both printings (our p539, w2 p525) *mentientes*, = TEI. *mentiri* with an accusative person and an instrumental
  ablative does not give the sense; *sua … segnitie metientes* "measuring the rest by their own sloth" is what the antithesis (they rate
  the science highly but think us unequal to it) wants. Faithful English "counterfeiting the rest by their own sloth" kept.
- **1068A, 0008 ⟦s85⟧ `[cj: *nos*; read *eos*, "those"]`.** *Cur igitur ea etiam quae affecta sunt … inter nos numeravit locos, qui ipsi
  de quo quaeritur termino cohaerent*: *nos* in both printings (our p541, w2 p527), = TEI. "Among us" has no sense here; the question is
  why Cicero counted the things disposed among THOSE places which cohere with the term (⟦s80⟧–⟦s84⟧). Faithful "among us … places" kept.
- **1068C, 0008 ⟦s92⟧ `[d: towards]`.** *in ipsis haerere dicuntur ad quae ad affecta sunt*: the preposition printed twice, our p541
  (w2 p527 the same, *ad quae ad effecta*). The first *ad* governs *quae*; the second is the intrusive copy (Pattern 11/11a), marked on it:
  "to which [d: towards] they are disposed". A compositor's doubling (the *affecta ad* collocation of the whole paragraph).

### Printing differences (E11; no marker, no patch)
- **1068C 0008 ⟦s92⟧** ours *ad affecta*, w2 p527 *ad effecta*; ours (= TEI) is the paragraph's term. **⟦s93⟧** ours *vel quae sit alia
  locorum partitio*, w2 *vel sit alia*; ours (= TEI) construes. Nothing changes.
- Worn sorts, TEI sound: p537 *nou* (non) ×2; p538 1062D *assem da s* (dans); p539 left corner *1065*-like (1063).

### Sense, as printed (no marker)
- **1060B 0006 ⟦s2⟧** *Quoniam faciendi liberi tres sunt partes.*: a *quoniam* clause standing as its own sentence (the plate's point);
  rendered as printed, "Since there are three parts of making free."
- **0006 ⟦s5⟧** *vindicabat … vindicta*: the etymological link (*vindicare* / *vindicta*) is not reproducible; "claimed … into liberty",
  "the rod" (§0). Nothing added.
- **1061C 0006 ⟦s27⟧** *is quem servum fuisse, subjectus est terminus*: the term is cited clipped (no *constitit*); rendered as clipped,
  "he whom to have been a slave is the subject term". Nothing supplied. ⟦s27⟧ *constitit* (perfect) vs ⟦s35⟧ *constiterit*: both as printed.
- **1061D 0006 ⟦s34⟧** *Hic vero libertatis partes enumerantur. qui est terminus praedicatus.*: point and lower case as printed (Pattern 8);
  the relative refers back to *libertatis*.
- **0006 ⟦s36⟧** *in ipso, id est in praedicato*: §0/stint 3 *in ipso* "in the thing itself", here glossed by Boethius as the predicate.
- **1062B 0006 ⟦s47⟧** *universalia sunt per se totaque et continentia diffiniri*: the passive infinitive has no construction (*diffiniti*
  "of what is defined" would give it). Both printings *diffiniri* (our p538, w2 p524), = TEI. Obscure rather than misleading, so no
  `[cj:]`; rendered as printed, "universal through themselves, and whole, and containing, to be defined". Logged for the blind read.
- **1062B 0006 ⟦p2⟧** lemma *Tum notatio, tum ex vi verbi argumentum aliquod elicitur*: printed *tum … tum* (both = TEI); rendered "Then
  notation, then from the force of the word …", no correction toward a modern *Topica* (brief). *jubèat* printed with a grave: no English
  exponent.
- **0006 ⟦p2⟧ ⟦s1⟧ / ⟦p3⟧** the Aelia Sentia vocabulary: see glossary. *is est assiduus* "that man is an *assiduus*" (no "for"; nothing
  supplied).
- **1063B 0006 ⟦s19⟧** *maximum praestat errorem* "furnishes the greatest error" (superlative kept, not "very great").
- **1064A 0006 ⟦s24⟧** *hoc autem tantumdem valet, quod ait …* "this is worth just as much as what he says": an equivalence idiom, not the
  ruled *hoc esse A quod B*. ⟦s18⟧ *idem valere quod nomen* likewise "is worth the same as" (stint 3: identity idiom, symmetric).
- **1064A 0006 ⟦s26⟧** *probatio vero est rationis assiduum esse locupletem … et hanc intulit conclusionem*: genitive *rationis* rendered
  "the proof is of the reason, that …"; *hanc … conclusionem* calls the proof a conclusion, against *conclusionem priorem posuit, subjecit
  vero probationem* in ⟦s25⟧. Real words, construe; rendered as printed, "and this conclusion he brought in". Logged.
- **1063C 0007 ⟦s2⟧** *tanto nos operam pares esse non existimant*: accusative *operam* where *tanto … operi* is wanted; both printings
  (our p539, w2 p525), = TEI. Construed as an accusative of respect, "do not reckon us equal in effort to so much"; the English asserts
  nothing the sentence does not, so no `[cj:]`. ⟦s2⟧ *quorum quidem priores si non invidia … sed … consentiunt, nullo modo ferendos esse
  puto*: the conditional is odd in sense (unbearable if NOT from envy) but construes; rendered as printed.
- **0007 ⟦s1⟧** *In tam difficillimi operis* "so most difficult": *tam* with a superlative, carried.
- **0007 ⟦s4⟧** *proh divinam atque humanam fidem* "by divine and human faith" (exclamation kept, no idiom substituted).
- **0007 ⟦s7⟧** *ut cujus opinionem affectes, ejusdem despicias veritatem*: generic 2nd singular → thou (§1).
- **0007 ⟦s8⟧** *ut cantor ille discipulum sibi ac Musis canere jubebat*: the singer is not named; nothing added. *Musarum praesidi*
  "the president of the Muses". *quod multo labore studioque collegi*: literal gathering, rendered "gathered" and logged (§0 *colligere*).
- **1064D 0008 ⟦s6⟧** *quae quodammodo aliquid referri possunt, ad id ad quod referuntur*: *aliquid* (for *ad aliquid*?) printed in both
  printings (our p539, w2 p525); taken as an accusative of respect, "can in some manner be referred in some respect to that to which they
  are referred". Logged.
- **0008 ⟦s15⟧** *ut a justitia justus, justum, juste* "as from justice just, just, justly": English cannot tell *justus* from *justum*;
  carried twice, as 7781 ("as from justice, just, justly"), nothing added.
- **0008 ⟦s17⟧** *in eo quod quid est praedicatur* "is predicated in what it is" (7773/7777 row).
- **0008 ⟦s30⟧** *Quod enim nigrum est, quale est* "what is black is qualified" (*quale* the qualified thing, as against ⟦s31⟧'s relation).
- **0008 ⟦s41⟧** *Saepe quae naturaliter antecedunt, et in propositione priora sunt; namque inimicitiae prius existere quam bella solent*:
  the *namque* clause illustrates natural priority, which in the example is NOT priority in the proposition (⟦s42⟧–⟦s43⟧); the sentence
  as printed is true of ⟦s44⟧'s case (pride) and is not a dropped negative on the plate's evidence. Rendered as printed; flagged for the
  blind read (polarity-adjacent, no marker).
- **1066D 0008 ⟦s50⟧** *multo magis ne Tullius quidem* "much more not even Tullius" (ellipsis of *pelli debet* kept).
- **0008 ⟦s52⟧** anchor [1067A] falls between *contulit* and *merita*: "has conferred on the commonwealth no [1067A] merits".
- **0008 ⟦s77⟧** *Sed, ut in superioribus locis dictum est, qui … haerebant, … ut ex toto eo intelligatur termino …*: no main verb after
  the *ut* clause (anacoluthon); rendered as printed.
- **0008 ⟦s83⟧** *Partes etiam in ipso illo sunt, quod collectione conjungunt*: literal gathering, "which they conjoin by gathering",
  logged (§0 *colligere/collectio*).
- **0008 ⟦s84⟧** *ad id de quo agitur quae non referuntur, nisi extrinsecus posita intelligerentur*: the relative clause and the past
  subjunctive as printed: "and which are not referred to that which is treated, unless they were understood to be placed from without".
- **0008 ⟦s88⟧** *nihil vero ipsum e sese [F. esse] clarius*: printed *e sese* with Migne's bracketed conjecture *esse*; rendered "from
  itself [perhaps: to be]" (Pattern 19; Migne's own apparatus, not ours).
- **0008 ⟦s91⟧** *illae … illae* "the former … the latter". [1068C] falls inside *proposito termino [1068C] cognationem*: placed "having
  some [1068C] kinship with the proposed term".
- **0008 ⟦s93⟧** *in topicis differentiis* lower-case on the plate: "in the topical differences", roman (stint 2's rule for the lower-case
  form).

### Glossary additions (stint 4; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *lex Aeliasanctia* | the Aeliasanctian law | 1062B lemma. Migne prints one word *Aeliasanctia* (plate *Æliasanctia*); rendered as printed, not normalized to "Aelia Sentia" |
| *assiduus; as (assem dare); aes (ab aere dando)* | *assiduus*; *as* (to give an *as*); *aes* (from giving *aes*) | 1062B. Left in Latin, italic, because the argument IS the etymology (*assiduus* < *assem dans*); inside the italic lemma they run in the lemma's italic. No [nt:] |
| *vindex; vindicare* | vindex; to vindicate | 1062B, 1062C (Roman law, roman type; Boethius glosses it himself: *veluti quos nunc procuratores vocamus*). 1060C *vindicabat* of the lictor "claimed (into liberty)" |
| *locuples* | wealthy man; wealthy | 1062B |
| *procurator* | procurator | 1062C (§0) |
| *census; censeri; vindicta; lictor; manumittere; testamentum; suprema voluntas; servitus* | census; to be entered in the census; the rod; lictor; to manumit; testament; last will; servitude | 1060B–C (§0) |
| *faciendi liberi partes / species* | parts / species of making free | 1060B |
| *species; membra; fundamentum; paries; tectum* | species; members; foundation; wall; roof | 1060D |
| *notatio; notare; interpretatio nominis; vis verbi* | notation; to note; interpretation of the name; force of the word | 1062B (§0 *notatio*) |
| *declarare; expedire; diffundere; evolute; involute confuseque* | to declare; to disentangle; to spread out; unrolled (adv.); wrapped up and confusedly | 1062C (stint 3 *involute/evolvere*) |
| *affecta; affecta (esse) ad; ab / ex affectis* | the things disposed; (to be) disposed towards; from the things disposed | 1064B (§0, 7781) |
| *amica; dissidentia; adversa; differentia (pl. adj.)* | friendly things; disagreeing things; adverse; different things | 1064D–1065A (7775 *dissidens* "disagreeing"; 7775 *adversa* "adverse") |
| *conjuncta; adjuncta; adjungere; finitimus* | things conjoined; adjuncts; to adjoin; neighbouring | 1064B lemma, 1065D (7781 *ex conjunctis* "from things conjoined"). *finitimus* "neighbouring" here (a nature bordering on a thing), departing from the geometric "bounding" of 7745/A-tier, because the sense is not a boundary line |
| *comparatio majorum / parium / minorum; comparare; conferre* | comparison of greater things / of equal / of lesser; to compare; to bring together | 1064B, 1066D. *conferre* kept apart from *comparare* |
| *cognatio; cognatus; congruentia; e regione conspicere* | kinship; akin; congruence; to look upon one another as from opposite quarters | 1065A, 1067A |
| *inflectere; flectere; varia prolatio* | to inflect; to inflect; varied proffering | 1065B (7781 "inflected"; stint 2 *prolatio* "proffering") |
| *rationabilitas* | rationability | 1065D (7789/7777 *rationabilis* "rationable") |
| *unitas qualitatis; quale* | unity of quality; qualified | 1065C, 1065D |
| *discrepare; differre; recedere* | to be at variance; to differ; to recede | 1065D |
| *pallor; timor; metus; dissimulatio; indicium* | pallor; fear; fear; dissimulation; sign | 1066A |
| *nocendi voluntas; contrarietas* | the will to harm; contrariety | 1066C |
| *proponere; praeponere; in propositione* | to put first / to propose; to put first; in the proposition | 1066B |
| *perficere; efficere; emittere* | to perfect; to effect; to send forth | 1066C–D, 1067A |
| *liberator patriae; exsilium; respublica* | liberator of his country; exile; commonwealth | 1066D |
| *ad aliquid* | towards something | 1067D (kept on the *affecta ad* line, not "relative") |
| *perhiberi* | to be termed | 1068C (as 1045C) |
| *mi Patrici; Musae; Musarum praeses; cantor* | my Patricius; the Muses; president of the Muses; singer | 1063B–D |
| *reprehensio; cavillatio; segnitia; invidia* | reproof; cavil (§0); sloth; envy / odium (*invidia pravae opinionis* "the odium of a depraved opinion") | 1063B–C |

**placitum sites:** none in 0006–0008 (none in the work, §0).

### Polarity read (own, stint 4)
Every *non / nec / neque / nisi / ne / nullus / nihil / nemo / minime / neutrum / nequeunt / nolit* in 0006–0008 checked against the
English: 0006 ⟦p1⟧ ⟦s7⟧ *non esse … neque … neque … neque … non est*; ⟦s8⟧ *nulla*; ⟦s9⟧ *Non*; ⟦s11⟧ *nulla*; ⟦s15⟧ *nullo modo … minime …
neque … neque*; ⟦s16⟧ *nisi … non possis*; ⟦s20⟧ *nisi … non potes*; ⟦s21⟧ *non sufficit … non esse factum … nullo*; ⟦s24⟧ *non esse …
non esse … non potest*; ⟦s25⟧ *nisi … non valebis*; ⟦s27⟧ *neutrum*; ⟦s28⟧ *non possunt*; ⟦s30⟧ *nulla*; ⟦s31⟧ *non esse*; ⟦s32⟧ *non
solum*; ⟦s37⟧ *nihil … ne … quidem*; ⟦s39⟧ *non conjungitur*; ⟦p3⟧ ⟦s5⟧ *non potest dubitari*; ⟦s10⟧ *non potero*; ⟦s11⟧ *nulla*; ⟦s13⟧
*nisi … nisi … non potest*; ⟦s25⟧ *Nisi … non consequitur*. 0007 ⟦s1⟧ *non sum nescius quin*; ⟦s2⟧ *non existimant … si non invidia …
nullo modo*; ⟦s5⟧ *Nullus … qui … nolit* "no one who does not wish"; ⟦s8⟧ *non Musae … non … tantum*. 0008 ⟦s2⟧ *non potuit*; ⟦s22⟧ *non
potest*; ⟦s23⟧ *non poterit, nisi*; ⟦s28⟧ *nullus ignorat*; ⟦s33⟧ *neque … cogantur*; ⟦s34⟧ *non tamen semper*; ⟦s39⟧ *nequeunt*; ⟦s42⟧
*non possumus*; ⟦s43⟧ *Non … possumus*; ⟦s45⟧ *Nec interest*; ⟦s50⟧ *nemo … ne … quidem … non … solum*; ⟦s51⟧ *non debet … nec … quidem*;
⟦s52⟧ *nemo … nemo … nulla*; ⟦s53⟧ *nullus ignorat*; ⟦s55⟧ *non modo*; ⟦s56⟧ *Neque idem*; ⟦s58⟧ *dubium non est*; ⟦s59⟧ *non sint*;
⟦s61⟧ *non … potest*; ⟦s64⟧ *nisi … non potest … nisi … non potest*; ⟦s71⟧ *nihil*; ⟦s84⟧ *non referuntur, nisi*; ⟦s86⟧ *non idem*;
⟦s87⟧ *non idem*; ⟦s88⟧ *nihil*; ⟦s89⟧ *non recedit*; ⟦s92⟧ *neque … idem*. All carried; no litotes resolved. ⟦s41⟧ flagged above (no
negative printed, none supplied).

### Owed to stint 5
- **Page split at the boundary:** p541 below 1068C (the lemma *Conjugata dicuntur … jus est compascere.* and *Diffinitio conjugatorum …*,
  chunk 0009, with the Greek συζυγία ×3 at 1068C/D) is NOT collated; stint 5 collates it (p541 foot already viewed: no notes).

## Stint 5 (chunks 0009–0010, 1068C–1075C, 2,961 Latin words; p541 lower right column–p545 left column to 1075C collated word by word)

### Collation result
p541 right column below *subjungam.* (1068C, owed from stint 4), pp. 542, 543, 544 whole, and p545 left column down to the end of the lemma
*… nihil oportet.* (1075C), read at 300 dpi against the chunk text (600 dpi at the Greek and at 1075B), corners first (1067/1068,
1069/1070, 1071/1072, 1073/1074, 1075/1076; running heads LIB. II. / AN. MANL. SEV. BOETII). Column marks A–D all where the TEI anchors
them. No figures; **no foot notes on any of the five pages** (each page foot viewed whole: rules, blots). Three TEI faults → PENDING
patches (§2: 1069D *mulieri*, 1070D *contrahitur*, 1074D *confecerat*); otherwise the TEI is the plate word for word. Every variant and
defect site re-read on the second printing (w2 pp. 527–531; map (col − 13)/2 holds at every corner).
**Greek** (C1 rule, 600 dpi): 1068C/D συζυγία ×3. Our p541 lemma prints συζυγια with no accent visible (worn; the body's two print the
acute on ι, the second with a speck over the sigma); w2 p527 prints συζυγία with the acute in all three. TEI συζυγία ×3 = the plate; no
patch. Kept in Greek in the English, outside the lemma's italic as in the Latin.
Setting: lemmata italic, indented, each its own paragraph: *Conjugata dicuntur …* (1068C–D), *A genere sic ducitur …* (1069B), *A forma
generis …* (1070C), *A similitudine …* (1071D–1072A, across the column turn), *A differentia …* (1072C–D), *Ex contrario autem sic …*
(1073B–C), *Ab adjunctis …* (1074A), *Ab antecedentibus autem …* (1075B–C). All kept wholly italic. Cicero quoted inside the prose (1070B–C
*Forma enim a genere … legata igitur videtur*) is roman on the plate and roman in the English. Commentary paragraphs roman, indented.

### Markers
- **1073C, 0010 ⟦p5⟧ ⟦s3⟧ `[cj: *oleasque*; read *oleariasque*, "and oil cellars"]`.** *mulier cellas vinarias oleasque plenas ad
  usumfructum proprium devocabat*: *oleasque* in both printings (our p544, w2 p530 *oleas-|que*), = TEI. A real word ("and olives"); the
  faithful English says the woman claimed olives, where the lemma (*cellis vinariis et oleariis plenis*) and ⟦s5⟧ (*cellae autem vinariae
  atque oleariae*) put the case on the oil cellars. Faithful "the wine cellars and olives, full" kept, gloss beside it.
- **1075B, 0010 ⟦p7⟧ ⟦s32⟧ `[cj: *abjunctis*; read *adjunctis*, "adjuncts"]`.** *ab affectis scilicet ab abjunctis*: our p545 at 600 dpi
  prints *ab ab-|junctis* (hyphen at the line end), w2 p531 the same; = TEI. *abjunctis* (from *abjungere*, to unyoke) is a real word whose
  faithful English, "from things unyoked", names the opposite of the place being argued (⟦s31⟧ *ab adjunctis*, ⟦s33⟧ *ex adjunctis
  adjuncta*). Faithful English kept, gloss beside it. (Not a line-break artefact: the break falls after *ab-*, and both letters read *b*.)

### Printing differences and plate marks (E11; no marker, no patch)
- **1070B 0009 ⟦p4⟧ ⟦s18⟧** *ut dictum est; an*: ours a semicolon, w2 p528 a comma (= TEI). English as the TEI.
- Worn sorts, TEI sound: p542 1069D *eum* (cum), 1069B lemma *aulem* (autem); p543 1071D *cam* (eam), *subjectuur* (subjectum).

### Sense, as printed (no marker)
- **1068D 0009 ⟦p1⟧ ⟦s2⟧ / ⟦p2⟧ ⟦s4⟧** *haec verborum conjugatio συζυγία dicitur*: the Greek kept in Greek, nothing glossed (Boethius glosses
  it himself in ⟦p2⟧ ⟦s4⟧). ⟦p2⟧ ⟦s3⟧ *justitia, justus, juste, justum*: "justice, just, justly, just" (English cannot tell *justus* from
  *justum*; stint 4 precedent).
- **0009 ⟦p1⟧ / ⟦p2⟧** *compascuus (ager); compascuum; compascere*: "(the field) of common pasture; common pasture; to pasture in common".
  The conjugate tie is the *compasc-* stem; the English keeps "common pasture" / "pasture in common" so the kinship stays visible.
- **0009 ⟦p3⟧** lemma *non potest ea pecunia … non esse legata*: the double negative carried, "cannot not have been bequeathed".
- **0009 ⟦p4⟧ ⟦s6⟧** the anchor [1069D] falls inside ⟦s6⟧ before *Ubicunque* (no stamp of its own); kept there.
- **0009 ⟦p6⟧ ⟦s10⟧** *mater vero familias esse non poterat*: Migne prints *mater … familias* split by *vero*; the English cannot split
  "mother of the family", rendered whole. *nisi quae convenisset* "except one who had come".
- **0009 ⟦p6⟧ ⟦s18⟧** *Quidam igitur extremo judicio omne Fabiae uxori legavit argentum, si quidem …, quaeritur an …*: two main clauses
  run together (anacoluthon) as printed; *extremo judicio* "by his last judgement" (the will; literal kept).
- **0009 ⟦p6⟧ ⟦s26⟧** *Omnis enim species ad suum genus refertur, id est forma*: *id est forma* glosses *species*; placed beside it in the
  English ("every species, that is, form, is referred to its genus").
- **0009 ⟦p6⟧ ⟦s25⟧** *species uxoris, ea scilicet quae in manum non convenit quae ad eam affecta est*: two relatives unjoined, as printed.
- **1072B 0010 ⟦p1⟧ ⟦s7⟧** *Similes est enim servi ususfructus legatio*: plural *similes* with singular *est* and *legatio*, both printings
  (our p543, w2 p529), = TEI. "is like" has no number exponent (Pattern 9); logged, no marker.
- **0010 ⟦p1⟧ ⟦s1⟧** *aedes … hae coeperunt*: *aedes* "house" (§0), so the plural pronoun and verbs go singular in English ("this began").
- **1072D 0010 ⟦p2⟧ ⟦s3⟧ / ⟦p3⟧ ⟦s7⟧** *in arca ne positum sit argentum, an …*: the plate sets the enclitic *-ne* as a separate word
  (*arca ne*) in the lemma and the prose, both printings; it is the interrogative of the double question, rendered "whether … or …". Not
  a negative; no marker.
- **1073B 0010 ⟦p3⟧ ⟦s12⟧** *ab eo quod in arca positum est plurimum differet*: future *differet* in both printings (our p544, w2 p530),
  where ⟦s7⟧ has *differt*. A real form that asserts nothing false; rendered "will differ very greatly". Logged.
- **0010 ⟦p4⟧** lemma *cui vir bonorum suorum ususfructus legavit*: nominative *ususfructus* as object of *legavit*; no English exponent
  ("bequeathed the usufruct of his goods"). Logged.
- **0010 ⟦p5⟧ ⟦s8⟧** *non id quod sunt … sed hoc ipsum quod contraria sunt, in contrariis esse dicuntur*: accusatives of respect rendered
  "not by that which they are … but by this very thing, that they are contraries".
- **0010 ⟦p7⟧ ⟦s2⟧** *haec vel antecedere rem volunt, ut amor saepe concubitum*: *volunt* "wish" literal ("either wish to precede the
  thing"); the ellipsis of the example filled with the clause's own verb ("as love often precedes lying together"), nothing else.
- **0010 ⟦p7⟧ ⟦s4⟧, ⟦s7⟧** *potitus est*, *concubuisse*: no object printed; none supplied ("has … obtained", "has lain together").
- **0010 ⟦p7⟧ ⟦s7⟧** *ex vicinis vicina colligimus*: draws a conclusion → "we infer" (§0 ruling).
- **0010 ⟦p7⟧ ⟦s8⟧** *haec similitudo est* "this is the likeness" (*similitudo* §0, here the illustrating example; kept).
- **0010 ⟦p7⟧ ⟦s21⟧** *Quid enim officere potest, ne … possessio deferatur?*: *officere … ne* (hindering) rendered with its negative
  carried, "what can stand in the way, that possession should not be conferred …?". Polarity-adjacent: for the blind read.
- **0010 ⟦p7⟧ ⟦s25⟧** *Proxima namque est rei de qua quaeritur, quod ejus est consequens*: feminine *proxima* with no feminine noun;
  rendered impersonally, "For next to the thing … is what is its consequent". ⟦s27⟧ *Quam rem consequitur ut …* "Upon which thing it follows
  that …".
- **0010 ⟦p7⟧ ⟦s32⟧** *de mulieris nunquam diminutae tabulis*: *capite* absent here (present in ⟦s18⟧, ⟦s20⟧, ⟦s26⟧); rendered as printed,
  "of a woman never diminished".
- **0010 ⟦p8⟧** lemma *et si mulier nuntium remisit*: "even if the woman sent back notice" (*nuntium remittere*, the notice of divorce; no
  note).

### Glossary additions (stint 5; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *conjugatio; συζυγία; inflectere; varie commutari* | conjugation; συζυγία (Greek kept); to inflect; to be varied in different ways | 1068C |
| *compascuus (ager); compascuum; compascere; jus compascendi* | (field) of common pasture; common pasture; to pasture in common; right of pasturing in common | 1068D |
| *argentum; pecunia; pecunia numerata; signatum / non signatum* | silver; money; counted money; stamped / not stamped | 1069B, 1073A |
| *legare; legatum; legatio (ususfructus); legans; testator* | to bequeath; legacy / bequeathed; bequest (of usufruct); the bequeather; the testator | 1069B (§0 *legare, legatum*) |
| *extremum judicium; supremae voluntatis arbitrium* | last judgement; the decision of his last will | 1071B, 1073C (§0 *suprema voluntas* "last will") |
| *sejungere; separare; dispartiri; deducere; contrahi* | to disjoin; to separate; to be parted; to lead down; to be contracted | 1069B–1070D (*sejungere* as 0004–0006) |
| *uxor; vir; materfamilias (mater … familias); paterfamilias* | wife; husband / man; mother of the family; father of the family | 1069D. English, not Latin italic: the phrase is literal English and the argument turns on it as a species of *uxor* |
| *in manum convenire; in manum conventio* | to come into the hand (of a husband); the coming into the hand | 1070C |
| *usus; farreatio; confarreatio; coemptio; in coemendo; nuptiae* | use; farreation; confarreation; coemption; *in coemendo* "in the coemption"; nuptials | 1071A–B. *usus* the mode of marriage "use"; the same word against *abusus* (1073C) also "use" |
| *pontifex; solemnitas; Ulpianus, Instituta* | pontiff; solemnity; Ulpian, *Institutes* | 1071B |
| *ususfructus; usus / abusus; uti / abuti* | usufruct (§0); use / abuse; to use / to abuse | 1071D, 1073C |
| *aedes; exesus; vitium facere; ruina; corruere; restituere; reficere; deperire; damna compensare* | house (§0); eaten away; to make a fault; ruin; to fall (down); to restore; to rebuild; to perish; to make good the damages | 1071D–1072A |
| *haeres; restitutio* | heir (§0); restoration | 1072A |
| *nomina (in nominibus esse / debere); tabulae (in tabulis debere); arca* | book-entries (to be / be owed in book-entries); tablets (be owed in the tablets); chest | 1072C. One rendering of *tabulae* for the account and the will (1074A *secundum tabulas* "according to the tablets") |
| *mutuum dare; debitor; creditor* | to give as a loan; debtor; creditor | 1073A |
| *bona; penus; cellae vinariae / oleariae; vinum; oleum* | goods; store; wine cellars / oil cellars; wine; oil | 1073B–D |
| *edictum praetoris; possessio (bonorum) secundum tabulas; possessionis concessio; deferre; permittere* | the edict of the praetor; possession (of goods) according to the tablets; granting of possession; to confer; to permit | 1074A |
| *capite (se) diminuere; capite diminutus; capitis diminutio maxima / media / minima* | to diminish (oneself) in head; diminished in head; diminution of head (§0), greatest / middle / least | 1074A, 1074C |
| *libertas; civitas; deportatio; in Latinas colonias transmigratio; adoptatio; status prior* | liberty; citizenship; deportation; migration into Latin colonies; adoption; prior state | 1074C (§0 *status* "state") |
| *tutela; tutor; tutoris auctoritas; dominus* | tutelage (§0); tutor; the authority of a tutor; master | 1074C–D |
| *servi; exsules; pueruli; pueri* | slaves; exiles; little boys; boys | 1074A |
| *proximus; finitimus; vicinus; consecutio* | next; neighbouring (stint 4); neighbouring / neighbours; consequence | 1074A–B, 1075B |
| *divortium; nuntium remittere; liberi* | divorce; to send back notice; children | 1075C |
| *perpendere* | to weigh | 1072C, 1075B |

**placitum sites:** none in 0009–0010 (none in the work, §0).

### Polarity read (own, stint 5)
Every *non / nec / neque / nisi / ne / nullus / nihil / nunquam / minime* in 0009–0010 checked against the English: 0009 ⟦p3⟧ lemma *non
potest … non esse legata … nunquam sejungitur* ("cannot not have been bequeathed … never disjoined"); ⟦p4⟧ ⟦s4⟧ *nullo modo*; ⟦s6⟧ *non
relinquat*; ⟦s8⟧ *nullo modo*; ⟦s14⟧ *non relinquit*; ⟦s15⟧ *nihil … non … sed*; ⟦s16⟧ *nulla*; ⟦p5⟧ lemma *non convenerat, nihil … non
videtur*; ⟦p6⟧ ⟦s3⟧ *non posse … non possit*; ⟦s5⟧ *non utique … nisi tantum* "by no means … but only"; ⟦s10⟧ *non poterat, nisi*; ⟦s12⟧
*minime* "by no means"; ⟦s21⟧ *non convenit, nec … non fuit*; ⟦s22⟧ *non convenit … non videtur*; ⟦s25⟧ *non convenit*; ⟦s27⟧ *non
convenire*; ⟦p7⟧ lemma *non debet, nec … non magis quam*. 0010 ⟦p1⟧ ⟦s6⟧ *non cogitur … ne nunc quidem*; ⟦s8⟧ *non restitui … non refici*;
⟦s13⟧ *non cogitur*; ⟦p2⟧ lemma *Non si … idcirco* "Not, if …, have … therefore"; ⟦p3⟧ ⟦s1⟧ *non videtur*; ⟦s6⟧ *non potest*; ⟦s8⟧ *non est
… non cogitur … sed*; ⟦s9⟧ *non sunt … sed*; ⟦s10⟧ *vel non positae, sed non modis omnibus … ne quis non … sed*; ⟦s11⟧ *non … sed*; ⟦s12⟧
*non potest*; ⟦s17⟧ *non posse*; ⟦p4⟧ lemma *Non debet … non abusus*; ⟦p5⟧ ⟦s1⟧ *non potest*; ⟦s2⟧ *nullo modo*; ⟦s5⟧ *non potest … sed
potius*; ⟦s6⟧ *non potuit … non potest*; ⟦s7⟧ *non ita … sed*; ⟦s8⟧ *non id … sed … non secundum … sed*; ⟦s9⟧ *non convenire*; ⟦p6⟧ lemma
*nunquam … non videtur*; ⟦p7⟧ ⟦s4⟧ *neque … non amavit*; ⟦s5⟧ *Nec … non timens*; ⟦s6⟧ *Nec … non iratus*; ⟦s7⟧ *non quod … sed*; ⟦s13⟧
*nec … nec*; ⟦s16⟧ *nunquam … minime*; ⟦s18⟧, ⟦s20⟧ *nunquam … nihil causae … cur non*; ⟦s21⟧ *ne … nunquam* (flagged above); ⟦s22⟧ *non
fuit*; ⟦s24⟧ *non esset … minime*; ⟦s26⟧ *nunquam*; ⟦s27⟧ *non oportet, ne … quidem*; ⟦s28⟧ *Nec … sed*; ⟦s29⟧ *non vero*; ⟦s32⟧ *nunquam*;
⟦p8⟧ lemma *nihil oportet*. All carried; no litotes resolved.

### Owed to stint 6
- **Page split at the boundary:** p545 below the 1075C lemma (*Antecedentia sunt*, chunk 0011, and the whole right column 1076) is NOT
  collated; stint 6 collates it (p545 foot already viewed: no notes).
- For the blind read: 0010 ⟦p7⟧ ⟦s21⟧ *officere … ne* (polarity-adjacent); 0010 ⟦p2⟧ ⟦s2⟧ lemma *Non si … idcirco* word order.

## Stint 6 (chunks 0011–0013, 1075C–1084B, 3,620 Latin words; p545 below the 1075C lemma–p549 upper section collated word by word)

### Collation result
p545 below the lemma *… nihil oportet.* (1075C, owed from stint 5: left column *Antecedentia sunt* onward and the whole right column
1076), pp. 546, 547, 548 whole, and p549's upper section (1083A–B left, 1084A–B right) down to the full-width head, read at 300 dpi against
the chunk text (600 dpi at the Greek), corners first (1075/1076, 1077/1078, 1079/1080, 1081/1082, 1083/1084; running heads AN. MANL. SEV.
BOETII / IN TOPICA CICERONIS COMMENTARIA. LIB. II.). Column marks A–D all where the TEI anchors them. No figures; **no foot notes on any of
the five pages** (each page foot viewed whole). One TEI word division → PENDING patch (§2: 1077D *usumfructum*); otherwise the TEI is the
plate word for word. Variant and defect sites re-read on the second printing (w2 p531 = 1075/1076, p533 = 1079/1080, p534 = 1081/1082;
map (col − 13)/2 holds).
**p549 and the book head.** Upper section: 1083A–B left (end of the lemma *… non satiatum discedere.*, then *Omne elementum … et id*) and
1084A–B right (*quod ex elementis efficitur … habet proprium modum.*); double rule; full-width **LIBER TERTIUS.**; the lower section
(1083B *Antequam latiorem* …, chunk 0014) begins back at the left column. Stint 1's descent 1084B→1083 is the plate's reading order. Chunk
0013's ⟦p6⟧ ⟦s1⟧ `[1083]` is the empty anchor paragraph of the head, kept empty in the English (stint 4's 0007 precedent); head
`## BOOK THREE.`
**Greek** (C1 rule, 600 dpi): 1082A lemma ἀτέχνους (our copy: smooth breathing clear, epsilon and accent worn; w2 p534 ἀτέχνους, acute on
the epsilon); 1082B body ἀτέχνους (breathing and acute clear). TEI = plate; no patch. Kept in Greek; in the lemma it stands outside the
italic, as the Latin chunk sets it.
Setting: lemmata italic, indented, each its own paragraph: *A consequentibus …* (1076D, printed with NO final point, kept so), *A
repugnantibus …* (1077D), *Ab efficientibus causis …* (1078C), *Ab effectis rebus …* (1079B–C), *Ex comparatione autem …* (1080B), *Quae autem
assumuntur extrinsecus …* (1082A), *Ut si ita respondeas …* (1082B–C), *His igitur locis …* (1082D–1083A). All kept wholly italic. Cicero
quoted inside the prose (1080D *Quod in re majori valet, valeat in minori*; 1081A, 1081B–C the *usus auctoritas* clauses; 1082C–D the
Scaevola response) is roman on the plate and roman in the English. Commentary paragraphs roman, indented.

### Markers
- **1079B, 0012 ⟦p1⟧ ⟦s14⟧ `[cj: *effecto*; read *affecto*, "a thing disposed"]`.** *Argumentum ab eo quod in ipso est de quo agitur, id
  est in vitii restitutione, ex effecto, id est ex causa*: *effecto* in both printings (our p547, w2 p533), = TEI. A real word whose faithful
  English ("from a thing effected, that is, from the cause") makes the argument from efficient causes an argument from the effect, the
  very place Cicero takes next (0012 ⟦p2⟧–⟦p3⟧). Every other place in this book is assigned by the same formula *ab affecto, id est …*
  (1076C *affectum est*, 1077D *Ex affectis*, 1080D *ab affecto scilicet, id est a majori*, 1081A, 1081D, 1078C *velut affectum*), and the
  cause is here the thing disposed. Faithful English kept, gloss beside it.
- **1082C, 0013 ⟦p3⟧ ⟦s4⟧ `[cj: *angendi*; read *tegendi*, "of roofing"]`.** *Respondeas tu, inquit, Trebati, id jus esse angendi parietis
  communis*: *angendi* in both printings (our p548, w2 p534 at 600 dpi), = TEI. A real word (*angere*, to squeeze, choke) whose faithful
  English, "the right of choking a common wall", has no sense in the case; the question just put is *an sit aliquod jus tegendi* (⟦s3⟧) and
  the lemma's *parietis communis tegendi causa*. A turned sort would give *augendi* ("of raising") instead; *tegendi* is preferred because
  the sentence answers ⟦s3⟧'s question in its own word. Faithful English kept, gloss beside it.

### Printing differences and plate marks (E11; no marker, no patch)
- **1076B 0011 ⟦p1⟧ ⟦s23⟧/⟦s24⟧** ours *divortium factum est, Non igitur* (a comma before the capital), w2 p531 *factum est.Non igitur*
  (= TEI). English follows the TEI's point.
- **1082B** the black blot before *Ut si ita respondeas* (stint 1): ink, not text; nothing added.
- Worn sorts, TEI sound: p545 *nibil* (nihil); p548 *argumentnm*; p546 corner 1078 (broken 8).

### Sense, as printed (no marker)
- **0011 ⟦p1⟧ ⟦s7⟧** the anchor [1075D] falls inside ⟦s7⟧ before *Antecedens vero prius est* (no stamp of its own); kept there.
- **0011 ⟦p1⟧ ⟦s10⟧** *liberi retinentur in patrum arbitrio* "in the decision of their fathers" (*arbitrium* literal). *multabatur* "she was
  mulcted" (*multare* "mulct" throughout).
- **0011 ⟦p1⟧ ⟦s11⟧** Paulus, *Institutionum libri secundi titulo de Dotibus*: "in the title On Dowries of the second book of the
  *Institutes*" (title italic, as Ulpian's *Institutes*, stint 5).
- **0011 ⟦p1⟧ ⟦s19⟧** *quod non sua factum est, sed viri culpa divortium* "because the divorce was made not by her own fault, but by the
  husband's" (word order normalized only within the clause; nothing supplied).
- **0011 ⟦p1⟧ ⟦s27⟧** *versatur … intentio* "the intent turns on"; *quod quia praecedens est, affectum est* "which, because it is preceding,
  is a thing disposed".
- **0011 ⟦p1⟧ ⟦s28⟧** *sextas non retineri* "that the sixths are not retained" (plural as printed).
- **0011 ⟦p2⟧** lemma printed without a closing point on our p545 (= TEI; w2 p531 prints *oportet.*): the English, following ours,
  ends without a point (Pattern 8).
- **0011 ⟦p3⟧ ⟦s4⟧** *cui princeps populusve … non permisisset*: dative *cui* with no antecedent; rendered "by one to whom"; *princeps*
  "the emperor".
- **0011 ⟦p3⟧ ⟦s15⟧** *Quod si per quod nihil dotis nomine manere oporteret, probaretur …*: construes thinly; rendered as printed, "But
  if, by that through which it would be fitting that nothing remain …, it were proved …".
- **0011 ⟦p3⟧ ⟦s16⟧–⟦s18⟧** the model argument "from consequents" as printed: the conditional in ⟦s16⟧ (*Si quid … oporteret, probatur …
  cum eo nupta esse mulier, cum quo connubii jus erat*), the assumption ⟦s17⟧, and ⟦s18⟧ *Concludo antecedens: Nihil igitur …* (what is
  concluded is the denial of ⟦s16⟧'s antecedent). The logic is Boethius's; nothing adjusted. For the blind read (polarity-adjacent; no
  negative missing on the plate).
- **0011 ⟦p4⟧ / ⟦p5⟧** *usumfructum legavit a filio … a secundo haerede* "bequeathed … the usufruct … from his son … from the second
  heir" (the legacy charged on the heir; literal *a*, no explaining). *invitus* "unwilling"; *invito eo* "against the will of him".
- **0011 ⟦p5⟧ ⟦s5⟧** the anchor [1078B] falls inside ⟦s5⟧ before *Quaeritur*; kept there.
- **0011 ⟦p5⟧ ⟦s9⟧** *Repugnans vero est, si …* "And it is incompatible if …"; ⟦s11⟧ *Repugnat … invitum reddere ei quod est recte
  accipere* "To give back unwilling … is incompatible with that which is to receive rightly".
- **0011 ⟦p6⟧** lemma *non debebit praestare quod fornix vitii fecerit* "what fault the arch has made" (partitive *quod … vitii*); 0012
  ⟦s13⟧ *quod fornix vitium fecerit* the same in English.
- **0012 ⟦p1⟧ ⟦s7⟧** *signinam fabricam* "Signine work".
- **0012 ⟦p1⟧ ⟦s11⟧** *Si penes parietis formam constitit ut eo adjungente parietem qui … promiserat, vitium fieret*: the relative *qui*
  after *eo … parietem* rendered "when he was adjoining a wall who had promised" (the printed order kept as far as English allows).
- **0012 ⟦p3⟧ ⟦s1⟧** *velut si quaerat* "as if one should ask" (no expressed subject).
- **0012 ⟦p3⟧ ⟦s8⟧** *scilicet ab effectis, id est a causae effectis* "namely from effects, that is, from the effects of a cause": here, in the
  place from effects, *effectis* construes and asserts nothing false, so no `[cj:]`; but the book's formula is *ab affecto/affectis, id est
  …* (see the 1079B marker). Logged for the blind read.
- **0012 ⟦p3⟧ ⟦s12⟧** *Sed dicat quis, ex eo quod …, id est approbare quod defunctae bona ad virum debeant pertinere*: no governing verb
  for the *ex eo quod* clause (anacoluthon); rendered as printed. *id est* = "that is", not the *hoc esse A quod B* idiom.
- **0012 ⟦p3⟧ ⟦s13⟧** *vel idem est, vel neutrum alteri causa est* "either is the same, or neither is cause to the other"; *ab effectis vero
  non oportet aliud nisi causam probari* "but from effects it is fitting that nothing other be proved than the cause".
- **0012 ⟦p4⟧** lemma *ut si in urbe fines non reguntur, nec aqua in urbe arceatur* "neither let water be kept off"; *licet idem exemplum
  convertere, item.* "it is permitted to convert the same example, likewise." (printed point and word order kept); *et sunt caeterarum
  omnium* "and it is among all the other things" (*aedes* "house", singular in English, §0 / stint 5).
- **0012 ⟦p5⟧ ⟦s1⟧** the anchor [1080C] opens ⟦s1⟧ with no space before *A comparatione*, as the Latin; kept.
- **0012 ⟦p5⟧ ⟦s8⟧** the anchor [1080D] stands between ⟦s8⟧ and *Hic igitur* (no stamp); kept there. Likewise [1081D] in ⟦s31⟧.
- **0012 ⟦p5⟧ ⟦s19⟧** *eas firma juris auctoritate possideat* "possesses them by the firm authority of the law" (*auctoritas* here is not
  the Roman-law *usus auctoritas*; §0 "authority").
- **0012 ⟦p5⟧ ⟦s21⟧** *usus aedium unone anno, an biennio capiatur* "whether the use of a house is taken in one year, or in two years"
  (*capere* = the *-capio* of usucapion; "taken" kept).
- **0012 ⟦p5⟧ ⟦s27⟧** *concludit nihil definiens, nisi valeat aequitas …* "he concludes defining nothing, except, let equity avail …".
- **0012 ⟦p5⟧ ⟦s37⟧** *ut quod medico in medicina, geometrae in geometria, caeterisque in propria studiorum facultate veritatis*: the genitive
  *veritatis* hangs at the end (no noun to govern it); rendered "as what seems so to a physician in medicine, … of truth", the verb supplied
  from *videntur* in the same sentence only.
- **0012 ⟦p6⟧** lemma *ἀτέχνους* Greek kept; *artis expertes* "void of art" (7781 *artis expers* "void of art"). 0013 ⟦s4⟧ *inartificiales*
  "inartificial" (7781).
- **0013 ⟦p2⟧ ⟦s1⟧, ⟦p3⟧ ⟦s2⟧, ⟦s6⟧** the Scaevola definition: ⟦s2⟧ *id esse ambitus aedium solum, quod tecti diffusione tegeretur* IS the
  ruled idiom, rendered subject-first, "what was covered by the spreading of the roof is the ground of the compass of the house"; the lemma's
  and ⟦s6⟧'s *id/hoc … esse … quantum* are rendered the same way for consistency ("as much as the roof was projected … is the ground of the
  compass of the house"). *solum* = "ground" (the noun), not "only", throughout.
- **0013 ⟦p2⟧** lemma *ex quo in tectum ejus aedes qui protexisset aqua deflueret*: *aedes* (nominative/accusative) has no slot; rendered
  "onto the roof of him who had roofed it over", *aedes* without an exponent. Logged.
- **0013 ⟦p3⟧ ⟦s4⟧** *ut in ejus qui tegit non aliud quodlibet tectum stillicidii aqua fundatur*: *in ejus* with *tectum* understood from
  *aliud … tectum*; rendered "onto the roof of him who roofs, and not any other roof you please". *Trebati* vocative "Trebatius"; *Respondeas
  tu* "Thou shouldst respond" (§1 thou).
- **0013 ⟦p3⟧ ⟦s7⟧** *Jus est igitur projicere tectum, qui intra ambitum … tegit* "It is the right therefore of him to project the roof who
  roofs …" (*qui* without antecedent; "of him" the minimum English needs).
- **0013 ⟦p4⟧** lemma *Utrum igitur hactenus satis est, … ? puto;* "Whether then thus far is it enough …? I think so;" (*puto* answers
  the question); *sic accipiam* "I shall so entertain thee" (*accipere* of a guest; the feast image of the next clause).
- **0013 ⟦p5⟧ ⟦s4⟧** *Idcirco quoniam argumentorum quaedam videntur esse principia, alioqui elementum omne …*: the *quoniam* clause has no
  main clause (the plate's point after *principia* is a comma); rendered as printed, "Therefore, since they seem to be certain principles of
  arguments; otherwise every element …". [1084A] falls between *id* and *quod*; kept.
- **0013 ⟦p5⟧ ⟦s8⟧** *factaque est a convivando translatio jucundissima* "and a most pleasant transference has been made from feasting"
  (*translatio* = metaphor; "transference" kept literal).
- **0013 ⟦p5⟧ ⟦s10⟧** *quoniam secundus liber habet proprium modum* "since the second book has its own measure".

### Glossary additions (stint 6; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *antecedens; consequens; repugnans; repugnare* | antecedent; consequent; incompatible; to be incompatible | 1075C (§0 *antecedentia, consequentia, repugnantia*) |
| *aequale; simul; prius / posterius; minus* | equal; simultaneous; prior / later; lesser | 1075C |
| *risibilis; arrogans; odiosus* | risible; arrogant; hateful | 1075C (*risibilis* as 7777/7789) |
| *emancipatio; in patrum arbitrio; in patris potestate* | emancipation (§0); in the decision of their fathers; in the power of the father | 1075D |
| *divortium; repudium; libellus repudii; nuntium mittere / remittere; nuntiare* | divorce; repudiation; bill of repudiation; to send / send back notice (stint 5); to announce | 1075D–1076B |
| *multare (dotis parte); multandus; damnum (= loss)* | to mulct (of part of the dowry); to be mulcted; loss | 1075D, 1076B. *damnum* "damage" in the *damni infecti* case (below) |
| *dos; dotis nomine; repetere; retinere; retentio; permansio* | dowry (§0); under the name of dowry; to claim back; to retain; retention; remaining | 1075D–1076A |
| *Paulus, Institutiones, titulus de Dotibus* | Paulus, *Institutes*, the title On Dowries | 1075D |
| *connubium; jus connubii; nuptiae; nupta* | connubium; right of connubium; nuptials (stint 5); married | 1076D. *connubium* kept as the Roman-law term, roman type, as *mancipium*/*nexum* (§0) |
| *civis Romanus / Romana; Latinus; peregrinus; servus; princeps populusve* | Roman citizen / citizeness; a Latin; a foreigner; a slave; the emperor or the people | 1077A |
| *impar matrimonium; suscipere (filios); procreare; applicari (matri)* | unequal marriage; to beget; to procreate; to be attached (to the mother) | 1077A–B |
| *paterfamilias; ancillae; secundus haeres; haeres institutus; substituere; pubertas; succedere; agere; extorquere* | father of the family (stint 5); handmaids; second heir; instituted heir; to substitute; puberty; to succeed; to bring an action; to wrest | 1077D–1078A |
| *recte accipere; invitus reddere; invito eo* | to receive rightly; to give back unwilling; against his will | 1077D, 1078B |
| *contrarietas* | contrariety (stint 4) | 1078C |
| *causae efficientes; efficiens causa; effecta / effectus; ab effectis rebus* | efficient causes; efficient cause; effects / effect; from things effected | 1078C–1079C (§0 *causa; effecta; efficiens*). The lemma's *effectis rebus* "things effected"; Boethius's *effecta* "effects" |
| *damnum infectum; damni infecti promissio / promittere; satis dare (damni infecti)* | threatened damage; the promise / to promise against threatened damage; to give security (against threatened damage) | 1078C. The standard English term of Roman law (*cautio damni infecti*); no note |
| *paries communis; paries directus / solidus / fornicatus; fornix; arcus; signina fabrica; demoliri; suspendi; sustineri; junctura* | common wall; straight / solid / arched wall; arch; arch; Signine work; to demolish; to be suspended; to be sustained; juncture | 1078C–1079A |
| *praestare; restituere; restitutio; restaurare; pensare; obstringere* | to make good; to restore; restitution; to repair; to make good; to bind | 1078C–1079A (stint 5 *damna compensare* "make good the damages") |
| *culpa; vitium (facere)* | fault / blame; fault (to make a fault, stint 5) | 1075C (*culpa* "fault" of the spouses in the divorce case; "blame" in the wall case, where *vitium* is already "fault") |
| *in manum conventio; in manus viri conventio* | the coming into the hand (stint 5); the coming into the hands of the husband | 1079C |
| *ex comparatione; a comparatione majorum / minorum / parium; tripartito scindi* | from comparison; from comparison of greater / lesser / equal things (§0); to be cut in three | 1080B–C |
| *fines regere; aquam arcere; jus arcendi; meare; spatia* | to regulate boundaries; to keep off water; the right of keeping off; to pass; spaces | 1080B–C |
| *valere* | to avail | 1080B (Cicero's *Quod in re majore valet, valeat in minore*) |
| *usucapio; usucapere; usus (aedium); annuus; biennium; usus auctoritas* | usucapion (§0); to usucapt; use (of a house); annual; two years; use-and-warranty (§0) | 1080B–1081C |
| *res mobilis; immobilis; fundus; aedes* | movable thing; immovable; land; house (§0) | 1081A–B |
| *lex duodecim tabularum; taciturnitas legis; praescribere* | the law of the Twelve Tables; the silence of the law; to prescribe | 1081C |
| *extrinsecus; ex auctoritate; auctoritas judicii* | from without (§0); from authority; the authority of judgement | 1081D–1082A |
| *ἀτέχνους; artis expers; inartificialis* | ἀτέχνους (Greek kept); void of art; inartificial | 1082A–B (7781) |
| *testimonia; tabulae; fama; rumor* | testimonies; tablets (stint 5); report; rumour | 1082A |
| *solum (aedium); ambitus aedium; tectum; tegere; protegere; projicere tectum; stillicidium; servitus; vicinus* | ground (of the house); the compass of the house; roof; to roof; to roof over; to project the roof; eavesdrip; servitude (§0); neighbour | 1082B–D |
| *respondere; responsum* | to respond; response | 1082B (the jurist's answer) |
| *P. Scaevola; Trebatius* | P. Scaevola; Trebatius | 1082B |
| *elementum; principium* | element; principle | 1083A |
| *significatio; demonstratio* | signification; demonstration | 1083A (lemma) |
| *epulae; avidus; satiatus; degustatus; reliquiae; convivari; translatio* | feasts; greedy; sated; having tasted; leftovers; to feast; transference | 1083A, 1084A |

**placitum sites:** none in 0011–0013 (none in the work, §0).

### Polarity read (own, stint 6)
Every *non / nec / neque / nisi / ne / nullus / nihil / minime / neutrum* (and *invitus*) in 0011–0013 checked against the English: 0011
⟦p1⟧ ⟦s17⟧ *non posse*; ⟦s18⟧ *non permittit*; ⟦s19⟧ *Non … sed … non sua … sed*; ⟦s20⟧ *non retineri*; ⟦s22⟧ *nullo modo*; ⟦s24⟧ *Non
igitur*; ⟦s25⟧ *non multabitur … nihil … non multabitur … nihil*; ⟦s26⟧ *nihil*; ⟦s28⟧ *non retineri*; ⟦p2⟧ lemma *non esset … non
sequuntur … nihil*; ⟦p3⟧ ⟦s2⟧ *non satis*; ⟦s3⟧ *non jure … non erant*; ⟦s4⟧ *Non … nec … non inter … non permisisset*; ⟦s5⟧ *non patrem*;
⟦s6⟧ *non erat ×2*; ⟦s7⟧ *non erat*; ⟦s9⟧ *nullum … non sequantur*; ⟦s10⟧ *non sequuntur, ne … quidem … non sunt … non poterit*; ⟦s11⟧ *non
erat … nihil*; ⟦s12⟧ *non permisso … non sequuntur, ne … quidem … non patrem*; ⟦s13⟧ *nihil … non erat*; ⟦s14⟧ *Non … sed*; ⟦s15⟧ *nihil …
non esset*; ⟦s17⟧ *non est*; ⟦s18⟧ *Nihil … non sequuntur*; ⟦s20⟧ *nullum*; ⟦s22⟧ *non est … ne … quidem*; ⟦p4⟧ lemma *neque … non amittet
… invito … non potest … invitum*; ⟦p5⟧ ⟦s3⟧ *neque*; ⟦s5⟧ *minime … invita*; ⟦s7⟧ *invitam*; ⟦s9⟧ *non recte ×2 … invitum*; ⟦s10⟧ *invitus …
non*; ⟦s11⟧ *invitum*; ⟦s12⟧ *invito … non potest … invitae non poterit*; ⟦s16⟧ *non posse*; ⟦p6⟧ lemma *non debebit … Non … sed … non
possit*. 0012 ⟦p1⟧ ⟦s3⟧ *non tempore, sed*; ⟦s10⟧ *non posset … non ea natura … non cogitur*; ⟦s11⟧ *non cogitur*; ⟦s12⟧ *non posset*; ⟦s13⟧
*Non igitur*; ⟦s15⟧ *non culpa*; ⟦p3⟧ ⟦s1⟧ *non tempore … sed*; ⟦s4⟧ *non … sed*; ⟦s9⟧ *non ab effectis, sed*; ⟦s13⟧ *neutrum … ac non … non
oportet aliud nisi*; ⟦s15⟧ *non separari*; ⟦p4⟧ lemma *non reguntur, nec … non appellantur*; ⟦p5⟧ ⟦s6⟧ *non patitur*; ⟦s8⟧ *non reguntur …
ne … quidem*; ⟦s20⟧ *nihil*; ⟦s24⟧ *nec*; ⟦s26⟧ *non appellantur*; ⟦s27⟧ *nihil … nisi*; ⟦s28⟧ *nihil*; ⟦s34⟧ *etiamsi non*. 0013 ⟦p1⟧ ⟦s2⟧
*non ipse … sed*; ⟦s3⟧ *Non … sed … nec … sed*; ⟦s5⟧ *non … sed*; ⟦p3⟧ ⟦s2⟧ *nec*; ⟦s4⟧ *non aliud … non esse juris*; ⟦s5⟧ *nisi … nihil*; ⟦s6⟧
*ne … quidem … non quantum*; ⟦s7⟧ *nec*; ⟦s8⟧ *neque … neque*; ⟦p4⟧ lemma *non satiatum*; ⟦p5⟧ ⟦s3⟧ *non … integre … sed*; ⟦s5⟧ *non pars …
sed*; ⟦s7⟧ *non habeat*; ⟦s8⟧ *non vult … sed … non desit … sed*. All carried; no litotes resolved. 0011 ⟦p3⟧ ⟦s16⟧–⟦s18⟧ flagged above
(logic as printed; no negative missing on the plate).

### Owed to stint 7
- **Page split at the boundary:** p549 below the LIBER TERTIUS head (1083B *Antequam latiorem M. Tullii divisionem* … and the right column
  1084C–D, chunk 0014) is NOT collated; stint 7 collates it (p549 foot already viewed: no notes).
- For the blind read: 0012 ⟦p1⟧ ⟦s14⟧ (`[cj:]` *effecto*) and ⟦p3⟧ ⟦s8⟧ *ab effectis, id est a causae effectis* (same formula, left literal);
  0013 ⟦p3⟧ ⟦s4⟧ (`[cj:]` *angendi*; *augendi* the alternative); 0011 ⟦p3⟧ ⟦s16⟧–⟦s18⟧ the model argument from consequents.

## Stint 7 (chunk 0014, 1083B–1090D, 3,244 Latin words; p549 lower section–p552 to 1090D collated word by word)

### Collation result
p549 below the LIBER TERTIUS head (left 1083B–D, right 1084B–D, owed from stint 6), pp. 550 and 551 whole, and p552 down to *… quod uno
declaratur exemplo.* (1090D), read at 300 dpi against the chunk text (600 dpi at 1086B, 1086D, 1087A, 1087D, 1088D and the p552 foot),
corners first (1083/1084, 1085/1086, 1087/1088, 1089/1090; running heads AN. MANL. SEV. BOETII / IN TOPICA CICERONIS COMMENTARIA. LIB. III.).
Column marks A–D all where the TEI anchors them (the gutter letters serve both columns: 1083C/1084C, 1083D/1084D on p549). No figures;
**no foot notes on any of the four pages** (each page foot viewed whole; p552 a short rule and a raised sort under the right column, spacing
material, no text, w2 nothing there). Three TEI faults and one point → PENDING patches (§2 form, below); one plate defect → `[sic:]`;
otherwise the TEI is the plate word for word. Every variant and defect site re-read on the second printing (w2 p536 = 1085/1086, p537 =
1087/1088, p538 = 1089/1090; map (col − 13)/2 holds; w2 p536's left margin is clipped by about six sorts), and 1085B also on the third copy
`raw/scans/pl064-w3/pl64-w3.pdf` (p549 = 1085/1086 there; a first-printing copy).
Setting: chunk 0014 is ONE printed paragraph, roman, indented (*Antequam*), 1083B–1090D, 146 sentences; no lemma inside it; Cicero is not
quoted in it. The anchors [1083B]→[1083D]→[1084B]→[1084C]→[1084D] follow the plate's lower section (left column, then right), as stint 1
found. [1089B] and [1090D] stand between sentences without stamps of their own (⟦s108⟧, ⟦s144⟧); kept there.

### PENDING TEI patches (stint 7; the English renders the construing printing; no marker)
- **1086B** (0014 ⟦s49⟧) *In hoc igitur quaetio est* → *quaestio*. Our p550 prints *quætio* (the *s* not set, 600 dpi); w2 p536 prints
  *quaestio*. E11 (the construing printing; a printing difference, no `[sic:]`). English "the question". Proposed patch:
  `{"col":"1086B","find":"In hoc igitur quaetio est","replace":"In hoc igitur quaestio est"}`.
- **1086D** (0014 ⟦s55⟧) *eum fuerit in usu quaestio* → *cum*. Both printings print *cum* (our p550 at 600 dpi, w2 p536); *eum* is the
  digitization's. English "since the question was in use". Proposed patch:
  `{"col":"1086D","find":"eum fuerit in usu quaestio","replace":"cum fuerit in usu quaestio"}`.
- **1087A** (0014 ⟦s62⟧) *cum eo nupta esset muner quicum* → *mulier*. Our p551 prints *muner* (600 dpi, clear); w2 p537 prints *mulier*.
  E11, as 1086B. English "the woman". Proposed patch:
  `{"col":"1087A","find":"nupta esset muner quicum","replace":"nupta esset mulier quicum"}`.
- **1087D** (0014 ⟦s77⟧) *argumentum ducitur ab effectis Efficitur enim* → *ab effectis. Efficitur*. Both printings print the point (our p551
  at 600 dpi, *ab ef-|fectis.*; w2 p537); the TEI drops it, running two printed sentences into one stamp. English carries the plate's point
  ("from effects. For it is effected …") inside ⟦s77⟧ (no new stamp: mark-sentences is not re-run). Proposed patch:
  `{"col":"1087D","find":"ducitur ab effectis Efficitur","replace":"ducitur ab effectis. Efficitur"}`.

### Markers
- **1085B, 0014 ⟦s30⟧ `[sic: *relatiotionem*]`.** *quod ad ejus ducitur relatiotionem*: our p550 prints *relatio-|tionem*, the syllable
  *tio* set twice across the line break (300 dpi, clear); the third copy (w3 p549, first printing) the same; = TEI. A non-word, Migne's
  type in the first printing (two physical copies agree), so `[sic:]` with the sense beside it: "to its relation [sic: *relatiotionem*]"
  (Pattern 7 amended; 7a⁗: nothing governed is lost). ⚑ **w2 p536 is clipped here**: it sets *rela-|* and the next line opens with about
  six sorts cut off before *, ac sine*; the width fits *tionem* and not *tiotionem*, so the second printing very probably prints
  *relationem*. That is inference from a margin, not a reading, so E11 is not applied. **For the orchestrator:** if another copy of the
  second printing shows *relationem*, this becomes an E11 printing difference: withdraw the `[sic:]`, keep "relation", and file the patch
  `{"col":"1085B","find":"ducitur relatiotionem","replace":"ducitur relationem"}`.
- **1089D, 0014 ⟦s122⟧ `[cj: *similitudinis*; read *dissimilitudinis*, "of unlikeness"]`.** *Rursus quoniam differentia similitudinis
  auctor est, dissimilius est id quod ab aliquo differt, quam id quod consequitur vel antecedit*: *similitudinis* in both printings (our
  p552, w2 p538), = TEI. A real word whose faithful English ("difference is the author of likeness") gives the premise the opposite force
  to its own conclusion (what differs is MORE UNLIKE); the parallel steps ⟦s121⟧ (likeness holds nearness) and ⟦s123⟧ (the contrary departs
  furthest) want "difference is the author of unlikeness". Faithful English kept, gloss beside it (Pattern 18).

### Printing differences and plate marks (E11; no marker, no patch)
- **1086B ⟦s44⟧** *matrifamilias uxori.*: ours a worn low mark (comma or point), w2 p536 a point (= TEI). **1088D ⟦s101⟧** *justum est.*:
  ours a worn low mark, w2 p537 a point (= TEI). Nothing changes.
- Worn sorts, TEI sound: p549 *terminuuque* (terminumque); p550 *codcm* (eodem), *ci ox* (ei ex), *carum* (earum); p552 *illud 'dem* (idem;
  w2 *idem*).

### Sense, as printed (no marker)
- **⟦s1⟧** *pauca … mihi videntur esse tractanda* "a few things … seem to me to need handling" (gerundive; *tractare* "handle", stint 3).
- **⟦s2⟧** *atque illud quidem planissime expeditum est, ipsos dici terminos illos …, horum esse alterum praedicatum, alterum vero subjectum,
  superior expeditio patefecit*: two main verbs for one object clause (anacoluthon), commas as printed; "and that indeed has been most plainly
  disentangled, that those terms … are said to be the very things, …, the earlier disentangling laid open." *expedire / expeditio*
  "disentangle / disentangling" (stint 4); *qui in quaestione versantur* "which turn about in the question" (*versari*, here and ⟦s21⟧, ⟦s88⟧).
- **⟦s3⟧, ⟦s4⟧, ⟦s7⟧, ⟦s9⟧, ⟦s14⟧–⟦s16⟧, ⟦s138⟧, ⟦s143⟧** *idem (esse) … quod …*: the identity idiom, "is the same as" (stint 3), NOT the ruled
  *hoc esse A quod B*. ⟦s3⟧ *neque enim est aliud esse quemlibet terminum in quaestione propositum, quam totum esse terminum eumdem …*:
  "it is not one thing that any term you please be proposed in the question, and another that the whole be the same term …".
- **⟦s9⟧** *si locus haeret …, atque ab ipso de quo quaeritur capi non potest, argumentum fieri potest*: no expressed subject for *capi*;
  rendered "and from the very thing about which it is asked it cannot be taken", nothing supplied.
- **⟦s10⟧** *Sed haec differentia ipsum est quod confuse ac singulariter intelligitur*: *haec differentia* has no verb of its own (the
  difference is then stated); rendered "But this difference, the thing itself is that which is understood confusedly and singly", no verb
  supplied and no stronger mark than the comma English needs. [1084B] falls between *singulariter* and *intelligitur*; placed after "singly".
- **⟦s13⟧** *illud … illud* "the one … the other"; *res significationi supposita* "the thing placed under the signification".
- **⟦s19⟧** *siquidem orationem, rem vocari placet* "if indeed it is pleasing to call a speech, a thing" (the printed comma kept between the
  two accusatives). *placet* (impersonal), not *placitum*: no placitum site.
- **⟦s23⟧** *quem partium collectione conjungit*: literal gathering, "by the gathering of the parts", logged (§0 *colligere/collectio*).
  ⟦s26⟧ *conventus partium* "the coming-together of the parts".
- **⟦s27⟧** *cujus intelligentiam signat* "whose understanding it signs" (*signare* kept apart from *designare* "designate" and *significare*
  "signify"); *de quo versatur intentio* "about which the intent turns" (stint 6).
- **⟦s29⟧, ⟦s31⟧–⟦s35⟧, ⟦s128⟧, ⟦s130⟧** *ad aliquid* "towards something" (stint 4's row, kept even where the category of relatives is meant);
  *relativa praedicatione* "relative predication"; *relative* "relatively"; ⟦s31⟧ *in praedicamentis* lower case on the plate: "in the
  categories", roman (7771 *praedicamentum* "category"; stint 2's lower-case rule).
- **⟦s31⟧** *Nam si id de quo quaeritur … perpendas, ea quae perhibentur affecta … consideres, nihil enim …*: the *si* clause's apodosis runs
  into a fresh *enim* clause (anacoluthon), rendered as printed with "thou wouldst consider" (§1 thou).
- **⟦s32⟧** *alterius se statim subjicit intellectus* "the understanding of the other at once subjects itself" (*subjicere* "subject", §0).
- **⟦s39⟧** *id de quo quaeritur in forma, haerere necesse est*: the printed comma kept, "that about which it is asked, in the form, must
  needs be fixed".
- **⟦s48⟧** *res siquidem de quo quaeritur*: masculine *quo* after *res*; no English exponent (Pattern 9).
- **⟦s53⟧** *in arca ne sit positum, an in nominibus scriptum*: the enclitic *-ne* set apart (stint 5's 1072D case), "whether it is placed
  in the chest, or written in book-entries". Not a negative.
- **⟦s61⟧** *Consecutum est viri culpa factum esse divortium, nihil apud patrem pro liberis permanere*: two accusative-infinitive clauses in
  asyndeton; rendered as printed, "It has followed, that the divorce was made by the husband's fault, that nothing remains …".
- **⟦s62⟧–⟦s66⟧** the model argument "from consequents" (stint 6's 0011 ⟦p3⟧ case restated): ⟦s63⟧ *Si quid … oporteret, … cum eo nupta
  esset mulier, quicum connubii jus esset* (affirmative consequent), ⟦s65⟧ *non cum eo nupta esse cum quo connubii jus erat … nihil … manere
  oportere*. Every negative carried; the logic is Boethius's. ⟦s64⟧ *Consequens vero, cum eo mulier nupta, …* has no verb: none supplied
  ("But the consequent, the woman married …").
- **⟦s70⟧** *Pugnat … invitam reddere et recte accipere* "to give back unwilling and to receive rightly fight" (*pugnare* "fight", kept
  apart from *repugnare* "be incompatible"; singular verb, plural English).
- **⟦s77⟧** *Quoniam ergo in manum ex conventione perficitur*: *in manum … conventione* split by *ex* as printed; "since therefore from the
  coming into the hand it is perfected".
- **1088A ⟦s82⟧** *Contrariae vero, si a minore argumentum ducatur, …*: *Contrariae* in both printings (our p551, w2 p537), = TEI; a real
  form (feminine plural) with no noun and no construction (*Contra vero* or *E contrario* would give "But conversely"). The sentence's sense
  is clear either way, so no `[cj:]`; rendered "But contrary ones, if …". For the blind read.
- **1088B ⟦s86⟧** *Ac de vi quidem locorum, quoque a se non quaestiones et loci argumentorum separentur, haec dicta sint*: both printings
  (our p551, w2 p537), = TEI. *quoque* taken as *quo* + *-que* (the subjunctive wants an interrogative): "and by what questions and the places
  of arguments are not separated from one another". The *non* is printed and carried; whether Boethius summed up how question and place are
  NOT separated (⟦s21⟧–⟦s27⟧, the places fixed in the term) or how they ARE (⟦s36⟧–⟦s85⟧, "in the one … in the other") is not decidable from the
  plate. **For the blind read (polarity-adjacent; nothing fired).**
- **⟦s99⟧** *quoniam sine his esse non possunt quorum prima sunt conjugata*: the relative left ambiguous as printed, "since they cannot be
  without those of which the first are conjugates".
- **1088D ⟦s101⟧** *Nam id quod justum est. et justitia participat, et …*: point and lower case as printed (Pattern 8; w2 the same): "For that
  which is just. both participates in justice, and …".
- **⟦s108⟧** *illud idem … illud idem* "that same thing … that same thing".
- **⟦s111⟧** *ad amica sibi affecta* "to the things disposed that are friendly to itself" (*sibi* reflexive to *res*, the subject).
- **⟦s112⟧** *sed inter se judicii* "but of judgement among themselves": printed *judicii* in both printings (*indicii* "of indication"?
  would ease it); real word, construes thinly, rendered as printed. Logged.
- **⟦s120⟧** *plus etiam est contrarium quam repugnans* "more also is the contrary than the incompatible" (no infinitive in this member,
  against *simile esse*, *differre* before it).
- **⟦s123⟧** *ab eo qui contrarium est* "from that which is contrary" (masculine *qui*; Pattern 9).
- **⟦s125⟧** *Praeterea a comparatione loci, postremum ordinem tenent*: the printed comma kept.
- **⟦s135⟧** *quia non si quid in argumentis fuerit sumptum, illud … locus dicendus est, nisi non solum insit …*: "that not, if anything has
  been taken up in arguments, is that to be called the place …, unless it not only is in …".
- **⟦s141⟧** *animalium inanimatum* "of animals the inanimate" (genitive plural as printed); *igitur ne animal quidem vivere* "therefore not
  even does to live follow the animal" (the verb supplied from the same sentence, stint 5 precedent).
- **⟦s142⟧** *quamvis genus hujusmodi contineat argumentum* "although an argument of this kind contains the genus" (subject fixed by ⟦s144⟧
  *Hoc … argumentum, et genus continet*); *animali esse, substantiae est esse* "for an animal to be is to be of substance".
- **⟦s146⟧** *facile in reliquis colliget* draws a conclusion → "he will easily infer" (§0 ruling).

### Glossary additions (stint 7; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *vis atque ordo locorum* | the force and order of the places | 1083B |
| *versari (in quaestione)* | to turn about (in the question) | 1083C |
| *expeditio* | disentangling | 1083C (stint 4 *expedire* "disentangle") |
| *confuse; singulariter; implicite* | confusedly; singly; implicitly | 1083D, 1088C |
| *dispertire; dinumerare* | to part out; to count out | 1084B, 1088D |
| *significatio; signare; denotare* | signification; to sign; to denote | 1083D, 1084C, 1085A |
| *respicere; respicientia* | to look back upon; looking back upon | 1085A (as 0004/0008) |
| *ad aliquid; relatio; relativa praedicatio; relative* | towards something (stint 4); relation; relative predication; relatively | 1085B–D |
| *praedicamenta (in praedicamentis)* | the categories | 1085C (7771 "category") |
| *conventus partium; conjunctio partium* | the coming-together of the parts; the conjunction of the parts | 1085A |
| *altrinsecus* | on the other side | 1085D |
| *pugnare* | to fight | 1087C (kept apart from *repugnare* "be incompatible") |
| *apponere; annumerare; praeponere* | to set beside; to number in addition / to number among; to put before | 1088C–1089A |
| *inflexio; inflexum vocabulum* | inflexion; inflected word | 1088D (stint 4 *inflectere* "inflect") |
| *conformare; conficere* | to shape; to make up | 1090A (0002 *conformat* "shapes") |
| *amica (sibi)* | friendly (to itself) | 1089B (stint 4 *amica* "friendly things") |
| *vicinitas (naturalis)* | (natural) neighbourhood | 1089C |
| *evidens* | evident | 1089C |
| *fusilia metalla; lapides; inanimatum; animal* | fusible metals; stones; the inanimate; animal | 1090C |

**placitum sites:** none in 0014 (none in the work, §0; ⟦s19⟧ *placet* is impersonal "it is pleasing").

### Polarity read (own, stint 7)
Every *non / nec / neque / nisi / ne / nullus / nihil / nunquam / minime* in 0014 checked against the English: ⟦s3⟧ *neque … aliud … quam*;
⟦s4⟧ *non est dubium quin*; ⟦s9⟧ *Neque … non potest … potest*; ⟦s13⟧ *non sunt dubiae*; ⟦s17⟧ *neque … nec … nec*; ⟦s28⟧ *non idem*; ⟦s29⟧
*non videntur*; ⟦s30⟧ *nunquam*; ⟦s31⟧ *nihil … ex se ipso esse potest … non tamen ita*; ⟦s32⟧ *non potest*; ⟦s33⟧ *nec*; ⟦s44⟧ *non esse …
non fuerit … tantum*; ⟦s48⟧ *non sibi, sed*; ⟦s49⟧ *non oportet … sicut nec*; ⟦s53⟧ *minime*; ⟦s55⟧ *minime … non potest … sed potius*; ⟦s57⟧
*nunquam*; ⟦s58⟧ *minime*; ⟦s60⟧ *nullo modo*; ⟦s61⟧ *nihil*; ⟦s62⟧ *non esset*; ⟦s65⟧ *non cum eo … minime … nihil*; ⟦s66⟧ *nulla*; ⟦s68⟧
*minime*; ⟦s73⟧ *non oportere … non is*; ⟦s81⟧ *minime … neque*; ⟦s82⟧ *minime … ne … quidem*; ⟦s86⟧ *non* (flagged above); ⟦s94⟧ *nihil*;
⟦s98⟧ *nihil … sed tantum*; ⟦s99⟧ *jam non … sed … non possunt*; ⟦s100⟧ *Nihil … nisi*; ⟦s104⟧ *ne … quidem … sed*; ⟦s105⟧ *nihil*; ⟦s108⟧
*nec … sed*; ⟦s109⟧ *nihil … nisi*; ⟦s112⟧ *non eo modo … non sunt … sed*; ⟦s122⟧ the `[cj:]` (no negative involved; the polarity of
*similitudinis/dissimilius* is the crux); ⟦s133⟧ *non faciant … non inter … sed*; ⟦s135⟧ *non si … nisi non solum … verum etiam*; ⟦s137⟧
*non statim … nisi*; ⟦s138⟧ *non idem … ne … quidem … neque*; ⟦s139⟧ *nunquam … ne … quidem*; ⟦s140⟧ *non ex genere … sed potius*; ⟦s141⟧
*non sequitur … ne … quidem*; ⟦s142⟧ *Non ergo … sed potius … non est, sed*; ⟦s143⟧ *Non est*; ⟦s145⟧ *non quid … sed … neque*. All carried;
no litotes resolved.

### Owed to stint 8
- **Page split at the boundary:** p552 right column below 1090D (the italic lemma *Quando ergo unusquisque … explicat quid sit.* and
  *Propositis igitur breviter argumentorum locis, eos-*, chunk 0015) is NOT collated; stint 8 collates it (p552 foot already viewed: no notes).
- For the blind read: 0014 ⟦s122⟧ (`[cj:]` *similitudinis*); ⟦s86⟧ *quoque a se non … separentur* (polarity-adjacent, nothing fired); ⟦s82⟧
  *Contrariae vero*; ⟦s30⟧ `[sic: *relatiotionem*]` (E11 question above); ⟦s112⟧ *inter se judicii*.

## Stint 8 (chunks 0015–0016, 1090D–1098A, 3,110 Latin words; p552 right column below 1090D–p556 to 1098A collated word by word)

### Collation result
p552 right column below *… quod uno declaratur exemplo.* (1090D, owed from stint 7: the lemma *Quando ergo unusquisque … quid sit.* and
*Propositis igitur breviter argumentorum locis, eos-*), pp. 553, 554, 555 whole, and p556 down to *… parietes tectumque perficiunt.* (1098A),
read at 300 dpi against the chunk text (600 dpi at the Greek and at 1094A, 1094C), corners first (1089/1090, 1091/1092, 1093/1094,
1095/1096, 1097/1098; running heads AN. MANL. SEV. BOETII / IN TOPICA CICERONIS COMMENTARIA. LIB. III.). Column marks A–D all where the TEI
anchors them. No figures. **Foot notes: one, the asterisk note on p555** (below); every other foot viewed whole and empty (p554 a small stray
sort in the gutter below the text, no note text; p556 signature PATROL. LXIV. / 35). Three TEI faults → PENDING patches (below); one plate
defect → `[sic:]`; otherwise the TEI is the plate word for word. Every variant and defect site re-read on the second printing (w2 p539 =
1091/1092, p540 = 1093/1094, p541 = 1095/1096, p542 = 1097/1098; map (col − 13)/2 holds).
**Greek** (C1 rule): 1093B ἔννοιαν. Our p554 is overinked there (letters only, at 600 dpi); w2 p540 at 600 dpi prints ἔννοιαν, smooth
breathing and acute on the epsilon. TEI = plate; no patch. Kept in Greek.
Setting: lemmata italic, indented, each its own paragraph: *Quando ergo unusquisque …* (1090D, 0015 ⟦p1⟧), *Definitionum autem duo sunt
genera …* (1092A, ⟦p3⟧), *Atque etiam definitiones …* (1094A–B, ⟦p5⟧). All kept wholly italic. Cicero quoted inside the prose (1091C
*Definitio, inquit, est oratio …*; 1094C *Jus civile est quod in legibus …*; 1094D–1095A *Abalienatio est ejus rei …*), Aristotle (1092A),
Cicero's *Timaeus* (1092D) and Caius (1095A–C) are ROMAN on the plate and roman in the English. Commentary paragraphs roman, indented.

### The asterisk note (1096B; stint 1's note 1)
p555, under the left column: *\* Haec verba,* nam quia, *redundare videntur.* (the two words italic); key after *sic disseram:* in the right
column; w2 p541 the same. = `data/plate-notes/7778.tsv` = the `[cn: * | …]` injected at 0016 ⟦s46⟧. English opposite it, same point:
`[nt: These words, *nam quia*, seem to be redundant.]`. The text itself is rendered as printed, *nam quia* included ("for since every
definition unfolds …"). Notes found 1, placed 1.

### PENDING TEI patches (stint 8; the English renders the plate / the construing printing; no marker)
- **1091A** (0015 ⟦p2⟧ ⟦s1⟧) *per suas partes et convenentia membra* → *convenientia*. Our p553 prints *convenentia* (= TEI); w2 p539 prints
  *convenientia*. E11 (the construing printing; a printing difference, no `[sic:]`; stint 7's 1086B *quaetio* precedent). English "fitting
  members". Proposed patch: `{"col":"1091A","find":"et convenentia membra","replace":"et convenientia membra"}`.
- **1091C** (0015 ⟦p2⟧ ⟦s14⟧) *Dictum vero cautissime exlicat* → *explicat*. Our p553 prints *expli-|cat* (clear at a 300 dpi zoom); *exlicat*
  is the digitization's. English "unfolds". Proposed patch: `{"col":"1091C","find":"cautissime exlicat","replace":"cautissime explicat"}`.
- **1095A** (0016 ⟦s20⟧) *Caii libro primo Institutionem de nexu* → *Institutionum*. Our p555 prints *Institutionum* (clear); w2 p541 prints
  *Institutionem* (= TEI, which follows the second printing here). The accusative has no construction; E11, the construing printing (ours).
  English "in the first book of the *Institutes*". Proposed patch:
  `{"col":"1095A","find":"libro primo Institutionem de nexu","replace":"libro primo Institutionum de nexu"}`.

### Markers
- **1094C, 0016 ⟦s6⟧ `[cj: *civerit*; read *sciverit*, "has enacted"]`.** *Lex igitur est quam populus centuriatis comitiis civerit*: both
  printings (our p554 worn *eiverit* at 600 dpi; w2 p540 *civerit*), = TEI. *civerit* is a real form (*ciere*, to summon, set in motion); the
  faithful English "what the people has called forth in the centuriate assemblies" does not say what a law is; *sciscere* (*populus jubet,
  plebs sciscit*) is the verb of enacting. Faithful English kept, gloss beside it (Pattern 18). For the blind read.
- **1097B, 0016 ⟦s68⟧ `[sic: *sigillalatim*]`.** *eidem quo sigillalatim majora sunt*: our p556 prints *sigilla-|latim*, the syllable *la* set
  twice across the line break (300 dpi, clear); w2 p542 the same setting (*sigilla-|latim*); = TEI. A non-word, Migne's type in both
  printings, so `[sic:]` with the sense beside it: "than which they are severally [sic: *sigillalatim*] greater" (stint 7's 1085B
  *relatiotionem* precedent; Pattern 7 amended, nothing governed lost). Not our line-break join: the plate itself carries both syllables.

### Printing differences and plate marks (E11; no marker, no patch)
- **1094A 0015 ⟦s42⟧** ours *cur eum dixisset* (600 dpi), w2 p540 *cur cum* (= TEI). The TEI carries the construing printing; "why, when he
  had said".
- **1095A 0016 ⟦s15⟧** ours *traditio alteri nexu* (= TEI), w2 p541 *altera*. **1095D ⟦s34⟧** ours *Quod si* (= TEI), w2 *Quid si*. **1097B
  ⟦s69⟧** ours *substantiae ratione* (= TEI), w2 *substantia*. Ours construes each time; nothing changes.
- Worn sorts, TEI sound: p553 *opiulonem* (opinionem); p554 *ereditaeque* (creditaeque), *eiverit* (civerit).

### Sense, as printed (no marker)
- **0015 ⟦p1⟧ ⟦s2⟧, ⟦s13⟧** Cicero's definition *Definitio est oratio quae id quod definitur explicat quid sit* "Definition is a speech which
  unfolds what that which is defined is" (*explicare* "unfold", stint 3's row); not the *hoc esse A quod B* idiom.
- **0015 ⟦s14⟧** *Dictum vero cautissime explicat* (after the pending patch): the cited word of the definition; "And "unfolds" has been said
  most cautiously" (quotation marks ours, as stint 3's "not at all").
- **0015 ⟦s4⟧** *Ex tot … partibus …, quantas …* (mixed correlative *tot … quantas*) "from as many parts … as".
- **0015 ⟦s6⟧, ⟦s21⟧** *confuse atque indigeste* "confusedly and without order"; *substantiam digerit* "sets out the substance in order" (the
  *digerere / indigeste* link kept by "order").
- **0015 ⟦s19⟧** *Sola enim definitio explicat quid sit quod oratione perficitur*: no comma printed; *quod* taken as the relative to
  *definitio* ("definition alone … unfolds what it is, which is perfected by a speech"), the reading the next clause's contrast (genus
  proffered by single names) supports. Logged.
- **0015 ⟦s20⟧** *non in eo quod quale vel quantum est* "not in this, that it is qualified or so much" (*quale* "qualified", stint 4).
- **0015 ⟦s21⟧** *sicut in his dictum est, ubi de genere … tractatum est* "as has been said in those where genus … were handled": *his*
  without a noun (Boethius's Isagoge commentaries); nothing supplied.
- **0015 ⟦s23⟧** Aristotle's *oratio quid est esse significans* "a speech signifying what it is to be".
- **0015 ⟦p3⟧** lemma: *fundum, aedem, … mancipium, pecudem, supellectilem, penus* "a piece of land, a house, a wall, an eavesdrip, a mancipium,
  a beast, furniture, a store" (§0 / stint 5–6 rows; *mancipium* the thing held, left "mancipium"); *quarum rerum nullum subest quasi corpus*
  "of which things no body, as it were, lies beneath"; *conformatio insignita, et impressa intelligentia* "a certain shaping marked out, and
  an understanding impressed" (stint 7 *conformare* "shape"); *definias* generic → thou (§1).
- **0015 ⟦s17⟧** *Quorum alterum, intelligentiae ratione comprehenditur*: the printed comma kept, "Of which the one, is grasped …";
  *alterum affert opinionem sensui rationis expers* "the other, void of reason, brings opinion to sense" (*expers* with *alterum*; "void of",
  stint 6).
- **0015 ⟦s28⟧** *communis nominis liberorum societas* "the society of the children of a common name" (*liberi* "children", stint 5).
- **0015 ⟦s28⟧–⟦s29⟧** *intelligentia* and *intellectus* both "understanding" (the work's practice for *intelligentia* since stint 7 ⟦s27⟧;
  7777 has *intellectus* "understanding", *intelligentia* "intelligence"). Logged, not changed mid-work.
- **0015 ⟦s34⟧** *Sed occurritur, quoniam …* "But it is countered, since …"; *tanquam umbrae quaedam corpus* elliptical, "as certain shadows a
  body", no verb supplied; the sentence ends with *et caetera.* and ⟦s35⟧ opens *Aut si quando* (the plate's point), kept.
- **0015 ⟦s37⟧** *exaequatur* "is made level with"; ⟦s41⟧ *coaequantur* "are made equal" (kept apart).
- **0015 ⟦s7⟧–⟦s20⟧** *corporalis / corporeus*, *incorporalis / incorporeus*: "corporal / corporeal", "incorporal / incorporeal", as printed.
- **0015 ⟦p5⟧ ⟦s3⟧** lemma *Ut si quis jus civile dicat id esse quod in legibus … consistat* IS the ruled idiom: "As if anyone should say that
  what consists in laws, … equity, is the civil law" (subject-first). 0016 ⟦s5⟧ *Jus civile est quod … consistit* is a plain copula, "The
  civil law is what consists in …". 0016 ⟦s79⟧ *definitio …, domum esse quam fundamenta, parietes tectumque perficiunt* IS the idiom:
  "that what foundations, walls and roof perfect is a house".
- **0016 ⟦s8⟧** the stamp covers two printed sentences (the plate's point after *judicantur.*; [1094D] stands between them); English keeps
  both in ⟦s8⟧. *sententia judicum* "the sentence of judges"; *probatae … creditaeque sententiae* "the sentences, approved … and believed"
  (legal sense, the jurists' opinions; departs from 0002's logical *sententia* "meaning" because the sense is the law's).
- **0016 ⟦s9⟧** *quae praetores … jura dixere* "those rights which the … praetors … have declared".
- **0016 ⟦s10⟧** *quod in civitatem solitum est fieri*: accusative *civitatem* after *in*; "in the city", no exponent (Pattern 9).
- **0016 ⟦s12⟧** *velut hominem, caput, brachia, …* elliptical: "as head, arms, chest, belly, legs and feet a man"; no verb supplied.
- **0016 ⟦s20⟧–⟦s22⟧** Caius: *puberibus* "past puberty" (stint 6 *pubertas*); *libripens* named, kept Latin italic (*assiduus* precedent:
  the word is what is named); *isque mihi emptus est* "and he has been bought for me" (indicative as printed); *aes* "bronze" (the
  metal; stint 4's italic *aes* was the etymology).
- **0016 ⟦s23⟧** *Quaecunque igitur res, lege duodecim tabularum, aliter nisi per hanc solemnitatem abalienari non poterat.*: a *quaecunque*
  relative with no main clause (anacoluthon); rendered as printed, "Whatever thing, then, … could not be alienated otherwise than through
  this solemnity."
- **0016 ⟦s24⟧** *Sui juris autem caeterae res nec mancipi vocabantur, eaedem vero etiam in jure cedebantur*: "But the other things, of their
  own right, were called not of mancipium, and these same were also ceded at law" (*sui juris* §0).
- **0016 ⟦s27⟧** *an contra vindicet* "whether he vindicates in turn"; *legis actio* "an action of the law".
- **0016 ⟦s36⟧** *alteram quae per partium divisionem. utraque vero …*: *partium* (where *specierum* is meant) and the lower case after the
  point both printed (both printings); rendered as printed (Pattern 8), "the other which through the division of parts. but each definition
  …". ⟦s37⟧ *haec … illa* "this one … that one".
- **0016 ⟦s41⟧** *idem … quod* ×3: the identity idiom, "is the same as" (stint 3), not the ruled idiom.
- **0016 ⟦s42⟧** *si definitionum ipsarum formas ac distantias colligamus*: literal gathering (assembling the kinds), "gather", logged (§0
  *colligere*). Likewise ⟦s62⟧ *in unum accidentia colliguntur … accidentium collectione* "gathered … gathering", ⟦s73⟧ *per accidentium
  enumerationem colligitur* "is gathered", ⟦s79⟧ *partium illa collectio* "that gathering of parts".
- **0016 ⟦s44⟧** *per abusionem* "by abuse" (stint 5 *abusus* "abuse").
- **0016 ⟦s46⟧** *nam quia omnis definitio …*: Migne's note calls *nam quia* redundant; the English renders them ("for since …") and carries the
  note.
- **0016 ⟦s53⟧** *proprietatis partes* "parts of the property" (*proprietas* "property", as 7777 and 0015 ⟦s2⟧).
- **0016 ⟦s57⟧** *Non enim solum speciem complet, nisi …* "For it does not alone complete the species unless …".
- **0016 ⟦s67⟧** *majores … ab ea re*, *majus … ab homine*: *ab* of comparison, "greater than".
- **0016 ⟦s68⟧** *eidem quo … majora sunt coaequantur* "are made equal to the same thing than which they are … greater" (*quo* ablative of
  comparison). *sigillatim* "severally", kept apart from *singulariter* "singly" (stint 7).
- **0016 ⟦s77⟧** *fundamenta, parietes et tectum domus est, id non est necesse*: singular *est* with the plural list, as printed; the plate's
  comma before *id* kept.
- **0016 ⟦s78⟧** *propter ampliores sonitus exhibendos* "for the sake of exhibiting fuller sounds".

### Glossary additions (stint 8; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *membra; convenientia membra; substantialia membra* | members; fitting members; substantial members | 1091A (stint 4 *membra*) |
| *distributim; enodatius; indigeste; digerere* | distributively; more lucidly; without order; to set out in order | 1091A–D |
| *explicare; explicatio* | to unfold; unfolding | 1091C (stint 3); kept for the definition formula throughout |
| *proprietas* | property | 1091A (7777 "property (abstract)"); *proprium* the predicable also "property" (7777) |
| *notio; ἔννοια; conformatio; conceptio; imaginatio* | notion; ἔννοιαν (Greek kept); shaping; conception; imagination | 1092A–1093B (7777 *notio*, *imaginatio*) |
| *intelligentia; intellectus* | understanding; understanding | 1092A, 1093B (see Sense) |
| *corporalis / incorporalis; corporeus / incorporeus; moles* | corporal / incorporal; corporeal / incorporeal; mass | 1092C–1093A |
| *demonstrative* | demonstratively | 1092A |
| *fundus; pecus; supellex; penus* | piece of land; beast; furniture; store | 1092A lemma (*fundus* "land", stint 6) |
| *usucapio; usucapere; tutela; tueri; gens; gentilitas; agnatio* | usucapion; to usucapt; tutelage; to protect; gens; gentility; agnation | 1092A–1093B (§0) |
| *exaequari; coaequari; aequivocus; multivocus* | to be made level with; to be made equal; equivocal; multivocal | 1093D–1094A |
| *abalienatio; abalienare; dominium* | alienation; to alienate; ownership | 1094B |
| *res mancipi / nec mancipi; mancipium; mancipatio; nexus (nexum)* | thing(s) of mancipium / not of mancipium; mancipium; mancipation; nexum | 1094B–1095A (§0). *nexus* (4th decl.) rendered "nexum" with §0's *nexum* |
| *traditio; pura traditio; in jure cessio; in jure cedere* | delivery; pure delivery; cession at law; to cede at law | 1094B–1095D (§0) |
| *senatusconsultum; res judicatae; jurisperitorum auctoritas; edicta magistratuum; mos* | decree of the senate; things judged; the authority of those skilled in law; edicts of magistrates; custom | 1094A lemma |
| *comitia centuriata; praetores urbani / peregrini; aediles curules; jus dicere* | centuriate assemblies; urban / peregrine praetors; curule aediles; to declare rights | 1094C–D |
| *Caius, Institutiones; commentarius* | Caius, *Institutes*; commentary | 1095A–C |
| *imaginaria venditio; libra aenea; libripens; aes; pretium* | imaginary sale; bronze scale; *libripens*; bronze; price | 1095A–B |
| *ex jure Quiritium; vindicare; contra vindicare; addicere; legis actio; praeses provinciae* | by the right of the Quirites; to vindicate (stint 4); to vindicate in turn; to adjudge; action of the law; governor of a province | 1095B–C |
| *solemnitas; pleno jure* | solemnity; with full right | 1095A, 1095D |
| *per abusionem; abusivus* | by abuse | 1096B (stint 5 *abusus* "abuse") |
| *distantia; absolutio (quaestionis)* | distance; resolution | 1096B |
| *nuncupatio; distributio* | naming; distribution | 1096C |
| *descriptio* | description | 1097A (7777) |
| *sigillatim; universalior; transgredi* | severally; more universal; to pass beyond | 1097B |
| *porticus; theatrum* | portico; theatre | 1097D |

**placitum sites:** none in 0015–0016 (none in the work, §0).

### Polarity read (own, stint 8)
Every *non / nec / neque / nisi / nullus / nihil / nunquam / minime* in 0015–0016 checked against the English: 0015 ⟦p2⟧ ⟦s2⟧ *si non …
solum, verum etiam*; ⟦s5⟧ *non latebit*; ⟦s8⟧ *non principaliter … sed*; ⟦s17⟧ *nisi ita dixisset*; ⟦s18⟧ *sed non explicat*; ⟦s19⟧
*minime*; ⟦s20⟧ *non quoquo modo … non in eo … non in quolibet … sed*; ⟦p3⟧ lemma *Non esse … non possunt … nullum subest*; ⟦p4⟧ ⟦s3⟧ *non
potest esse idem*; ⟦s9⟧ *non esse, non quod … non sint, … nec*; ⟦s10⟧ *omnino non est, nec … ulla*; ⟦s12⟧ *non magis … non sensibus, sed*;
⟦s13⟧ *minime*; ⟦s14⟧ *non ad veritatem*; ⟦s16⟧ *nec ullum … nec unquam*; ⟦s18⟧ *nunquam*; ⟦s19⟧ *non esse, non ad veritatem, sed*; ⟦s20⟧
*non sunt … non posse, sed*; ⟦s21⟧ *non esse … nullum … nec*; ⟦s23⟧ *non est*; ⟦s26⟧ *nihil omnino*; ⟦s31⟧ *non inter affecta*; ⟦s33⟧ *nec
est*; ⟦s34⟧ *non possunt … non significant*; ⟦s36⟧ *Non … non solum … sed … nec … non sola … sed*; ⟦s37⟧ *neque … neque … sed*; ⟦s41⟧ *si non
sit … non sit*; ⟦s42⟧ *non ipsas … sed*. 0016 ⟦s1⟧ *non relinquat*; ⟦s16⟧ *non inter alios, nisi*; ⟦s17⟧ *aut non mancipi*; ⟦s20⟧ *non minus
quam*; ⟦s23⟧ *aliter nisi … non poterat*; ⟦s24⟧ *nec mancipi*; ⟦s30⟧ *nulla … non poterit, nisi*; ⟦s32⟧ *non explicatur*; ⟦s33⟧ *non partes*;
⟦s41⟧ *non est dubium quin*; ⟦s47⟧ *minime cognita*; ⟦s51⟧ *non potest, nisi … nihil*; ⟦s57⟧ *Non … solum … nisi*; ⟦s58⟧ *non solum … sed
etiam*; ⟦s62⟧ *non in substantia, sed*; ⟦s63⟧ *non substantialiter … sed*; ⟦s64⟧ *non accidentia … sed*; ⟦s65⟧ *non … membra, sed*; ⟦s70⟧
*non possint ×2*; ⟦s75⟧ *non ad definitionem, sed*; ⟦s76⟧ *nullam aliam … nisi*; ⟦s77⟧ *Nec … non est necesse*; ⟦s79⟧ *si nihil esset aliud
… nisi*. All carried; no litotes resolved; nothing flagged.

### Owed to stint 9
- **Page split at the boundary:** p556 right column below 1098A (the italic lemma *Sunt etiam alia genera definitionum … qui sit definitionis
  modus.* and *Hunc locum Victorinus …* to 1098D, chunk 0017) is NOT collated; stint 9 collates it (p556 foot already viewed: no notes).
- For the blind read: 0016 ⟦s6⟧ (`[cj:]` *civerit*); ⟦s68⟧ `[sic: *sigillalatim*]`; 0015 ⟦s19⟧ *quid sit quod oratione perficitur*; 0016
  ⟦s36⟧ *per partium divisionem* (as printed, where *specierum* is meant); 0016 ⟦s23⟧ anacoluthon.

## Stint 9 (chunks 0017–0018, 1098A–1104D, 2,810 Latin words; p556 right column below 1098A–p559 to 1104D collated word by word)

### Collation result
p556 right column below *… parietes tectumque perficiunt.* (1098A, owed from stint 8: the lemma *Sunt etiam alia genera definitionum …* and
*Hunc locum Victorinus …*), pp. 557 and 558 whole, and p559 down to *… ex accidentibus communitatibus congregantur.* (1104D), read at 300 dpi
against the chunk text (600 dpi at the Greek and at 1100A), corners first (1097/1098, 1099/1100, 1101/1102, 1103/1104; running heads AN. MANL.
SEV. BOETII / IN TOPICA CICERONIS COMMENTARIA. LIB. III.). Column marks A–D all where the TEI anchors them. No figures. **No foot notes on any of
the four pages** (each page foot viewed whole; p556 signature PATROL. LXIV. / 35). One TEI fault → PENDING patch (below); otherwise the TEI is
the plate word for word. The variant site and the Greek re-read on the second printing (w2 p543 = 1099/1100, 600 dpi; map (col − 13)/2 holds).
**Greek** (C1 rule): 1099A κατ' ἀν-|τίλεξιν, τύπος; 1099B ἐννοηματική; 1099C ποιῶδες, ὑπογραφική; 1099D κατὰ διαφοράν, ὑποτύπωσις. Our copy is
1-bit and fills the accents even at 600 dpi (letters clear); w2 p543 at 600 dpi gives every breathing and accent as the TEI (ὑπογραφική acute,
zoomed). TEI = plate; no Greek patch. All kept in Greek, roman (Boethius's prose, not a lemma). Ours prints a comma after τύπος, w2 none (= TEI
comma): nothing changes.
Setting: lemmata italic, indented, each its own paragraph: *Sunt etiam alia genera definitionum …* (1098A, 0017 ⟦p1⟧) and *Sic igitur veteres
praecipiunt … definiendum est.* (1100B–D, 0017 ⟦p3⟧). Both kept wholly italic. Cicero's words quoted inside Boethius's prose (1100D–1104C: the
definition formula, *Jure*, *Jam a communitate …*, *Nondum est satis …*, the inheritance and gentility definitions) and the definition examples
(*Homo est animal rationale, mortale*, *Lex est mens …*) are ROMAN on the plate and roman in the English. 0018 opens at 1100D on p557 (the
TEI's chunk *colFirst* 1101A is the first anchor inside it).

### PENDING TEI patch (stint 9; the English renders the construing printing; no marker)
- **1100A** (0017 ⟦s28⟧) *quae per quamdam laudem neri potest* → *fieri*. Our p557 prints *neri* (600 dpi: the *fi* ligature has lost its
  top stroke, reading as *n*), = TEI; w2 p543 prints *fieri*. E11 (the construing printing; a printing difference, no `[sic:]`; stint 7's 1086B
  *quaetio* and stint 8's 1091A *convenentia* precedent). English "can come about". Proposed patch:
  `{"col":"1100A","find":"laudem neri potest","replace":"laudem fieri potest"}`.

### Markers
None fired.

### Printing differences and plate marks (E11; no marker, no patch)
- **1100A 0017 ⟦s34⟧** ours *per proportionem* (= TEI), w2 p543 *per proportionum*; ours construes; nothing changes. **1100B ⟦s36⟧** ours
  *respondetur, Cui* (= TEI), w2 *respondetur. Cui*; nothing changes. **1099A ⟦s13⟧** ours *τύπος,* with a comma, w2 none (= TEI).
- Worn sorts, TEI sound: p557 *Adolesceatia* (Adolescentia), *dicát*; p558 *H.ered tas*, *p opriotas*.

### Sense, as printed (no marker)
- **0017 ⟦p1⟧** lemma *sed ad hujus libri institutum illa non pertinent, tantum est dicendum …*: the plate's comma (no stronger stop) kept;
  *institutum* "plan"; *qui sit definitionis modus* "what the manner of definition is" (*modus* "manner", as 0016 ⟦s44⟧ "the true and entire
  manner of definition"; see 0018 for "measure").
- **0017 ⟦s1⟧** *quae definitiones esse pene ab omnibus reclamantur* "which, that they are definitions, are cried out against by almost all"
  (*reclamare* "cry out against"; the anchor [1098B] after "definitions", as the Latin).
- **0017 ⟦s2⟧ / ⟦s12⟧** *conticescere* (1098B) and *conticere* (1099A) both printed (both printings at 1099A); English cannot tell them apart:
  "to fall silent" both times; *Tacere* "To be silent". ⟦s2⟧'s question is printed with a comma, not a question mark (*Quid est conticescere,
  et respondeatur*), kept (Pattern 8).
- **0017 ⟦s12⟧–⟦s13⟧** *Quid est haurit? Percutit*: a word glossed by a word (κατ' ἀντίλεξιν). *haurit* is rendered "pierces" (its sense in the
  poets, the one the gloss *percutit* "strikes" gives), not "drains", so that the synonymy the example turns on stays visible; no
  quotation marks (§1: examples run on). The segmenter's break after *haurit?* kept: "What is pierces? ⟦s13⟧ Strikes; …". For the blind read.
- **0017 ⟦s4⟧** *quod ne ipse quidem Victorinus ignorat* "which not even Victorinus himself is ignorant of" (he knows it; both negatives carried).
  *ex quolibet alio modo conjunctis* "from parts conjoined in any other manner you please" (*partibus* understood from *ex substantialibus
  partibus*; "parts" the minimum English needs).
- **0017 ⟦s5⟧** *ad disserendi sumpsisse propositum* "to have taken as his proposal for discoursing" (*propositum* "proposal", §0).
- **0017 ⟦s7⟧** the two manners of unfolding worded as stint 8's 0016 ⟦s47⟧ (same Latin): "one indeed when something plainer is brought forward
  for a thing in no way known".
- **0017 ⟦s8⟧** *ut nec vera definitio nesciatur, et quae non sit proprie … sub scientiam cadat* "so that neither the true definition be unknown,
  and what is not properly … may fall under knowledge" (*nec … et* as printed); *in notitiam* "into notice"; *talis definitionum differentia*
  "such a difference of definitions" (*differentia* "difference", §0).
- **0017 ⟦s9⟧, ⟦s11⟧, 0018 ⟦s74⟧** *abusivo … modo* "in a manner of abuse"; *abutendo* "by abuse" (stint 8 *per abusionem* "by abuse"; "abusive"
  avoided for its modern sense).
- **0017 ⟦s19⟧** *pluribus quidem qualitatibus …, accidentibus tamen* "by several qualities indeed, yet accidental ones"; *ubi pietas inesse
  potest* "where piety can be in" (*inesse* "be in").
- **0017 ⟦s21⟧** *in his rebus quae in discreto fine conjunctae sunt* "in those things which are conjoined within a distinct boundary" (literal;
  obscure in the Latin); *dicit eum tyrannum fuisse* "he says", no subject supplied. *ad signandam differentiam* "for signing a difference"
  (*signare* "to sign", stint 7).
- **0017 ⟦s27⟧** *quadrans … dodrans … as* kept Latin, italic (stint 4's *as*: the coin-fractions are the point of the example).
- **0017 ⟦s28⟧** *Lex est mens, et animus, et consilium, et sententia civitatis* "Law is the mind, and the spirit, and the counsel, and the
  sentence of the city" (*sententia* legal "sentence", stint 8; *animus* "spirit", *mens* having "mind").
- **0017 ⟦s29⟧** *Quod maxime ratione caret* "Which most of all lacks reason".
- **0017 ⟦s37⟧** *atque ita diem definitionem monstravimus*: two accusatives as printed (both printings at 1100B; *diei definitionem* "the
  definition of day" would ease it). A real construction (double accusative), obscure rather than misleading, so no `[cj:]`; rendered as
  printed, "and so we have shown the day a definition". For the blind read.
- **0017 ⟦s38⟧** *annumeravit* "numbered" (stint 7 *annumerare* "number among").
- **0017 ⟦s39⟧** *ne quid perfectio deesset operi* "lest perfection be lacking in anything to the work" (*quid* adverbial).
- **0017 ⟦p3⟧** lemma: *cum sumpseris ea quae sunt ei rei quam definire velis cum aliis communia* "when thou hast taken those things which are
  common, with others, to the thing which thou wouldst define" (§1 thou); *proprium* "property" (7777/stint 8); *Confectum est* "It is made up"
  (stint 7 *conficere* "make up"); *Abest etiam nunc* "Something is lacking even now"; *Scevolam* printed with *e* (both 1100D and 1104B
  *Scevolae*): the name rendered as printed, "Scevola", where stint 6 (1082B, printed *Scaevola*) has "Scaevola" (e/ae spelling, Pattern 9;
  the reconciliation pass may unify). *Atque haec ratio valet* "this method avails" (*ratio* "method", §0 split: the procedure of defining).
- **0018 ⟦s1⟧** *cum definitionum esse dixit, vel earum rerum quae corporeae essent, vel earum quae incorporeae*: the genitive *definitionum*
  with *esse* has no noun; rendered "when he said that there are definitions either of those things which were corporeal, or of those which
  incorporeal" (nothing supplied beyond the English verb). *maximeque totam definitionem intelligentiam significare potest*: two accusatives
  as printed (our p557 clear; = TEI); rendered "and can most of all signify the whole definition, intelligence" (*intelligentia*
  "intelligence", the ORCHESTRATOR RULING binding from this stint). *intelligentiae* "to the intelligence" would ease it; real word, obscure,
  no `[cj:]`. For the blind read. *exsequitur* "follows out".
- **0018 ⟦s2⟧** *in omnibus, quae-|cunque quomodolibet fiunt*: the word divided across the page turn (p557 foot / p558 head), TEI *quae [1101A]
  cunque*; joined in the English, "whatsoever" (tier ruling 2026-12-04 on line- and column-break divisions; only the one word construes), the
  anchor placed after it. No patch (the anchor stands inside the word in the TEI, as on the plate).
- **0018 ⟦s3⟧, ⟦s22⟧** *ut … definitio colligatur*, *collectis communitatibus*: literal gathering (assembling the common things into one), rendered
  "be gathered", "gathered" and logged (§0 *colligere* rule). Likewise ⟦s9⟧ *alias differentias colligere atque aptare* "to gather and fit other
  differences", ⟦s54⟧ *in hac collectione … hujus collectionis intellectus* "in this gathering … the understanding of this gathering".
- **0018 ⟦s3⟧ onward** *communitas / communitates* "community / communities" (7777's row: *communitates* the features in common); *a communitate*
  in the lemma and its citations "from community".
- **0018 ⟦s4⟧–⟦s22⟧** quantity words: *ambitus* "compass" (stint 6); *cohibere* "restrain"; *minuere* "diminish"; *decrescere* "decrease"; *in
  tantum modum*, *in minorem modum* "to such a measure", "into a lesser measure" (*modus* of quantity "measure", stint 6's *proprium modum*);
  *particularitas* "particularity", *determinatio* "determination" (7773 row); *redigere* "reduce"; *contrahere* "contract"; *copulare / copulatio*
  "couple / coupling"; *amplitudo* "amplitude"; *amplius* "ampler". Equalling: *aequalis* "equal"; *adaequari* "to be made equal" (7777),
  *coaequari* "to be made equal" (stint 8); *aequari* (⟦s19⟧ *id aequatur ad hominem*) "is equalled".
- **0018 ⟦s6⟧, ⟦s7⟧** *minus … a simplici*, *a simpliciter animali*: *a* of comparison, "less than" (stint 8). ⟦s7⟧ and ⟦s16⟧ keep the Latin's
  fronted *Minus* and the anchor where the Latin has it ("For less [1101B] is rational animal …"; "Less, then, is the animal [1101D] rational
  than animal properly").
- **0018 ⟦s13⟧** *Dicimus igitur hominem esse animal, nondum est definitio*: the plate's comma kept (two clauses run together).
- **0018 ⟦s18⟧** *sicut Platoni quoque de astris placet* "as it pleases Plato also concerning the stars": impersonal *placet*, NOT *placitum*
  (no placitum site). *rationabilia* "rationable" (stint 4).
- **0018 ⟦s23⟧** *Hoc est igitur quod ait Cicero, hunc esse definitionis modum, …* IS the ruled idiom: "What Cicero says, then, is this, that this
  is the manner of definition …" (subject-first). *his verbis et hac sententia* "by these words and this meaning" (*sententia* logical "meaning",
  stint 2).
- **0018 ⟦s24⟧ onward** *haereditas* "inheritance" (new row: the standard English of Roman law for *hereditas*; *haeres* "heir", §0); *pecunia*
  "money", plural *pecuniae* "moneys" (stint 5); *haereditates jure capiuntur* "inheritances are taken by right" (*capere*, stint 6 "taken");
  *jure* "by right" (the word Cicero adds); ⟦s59⟧ *jure dictum est* "rightly it has been said" (the adverbial sense; the pun is Boethius's and is
  not reproduced).
- **0018 ⟦s25⟧** *conveniens … ut donationibus, ut furtis* "befitting … as gifts, as thefts" (datives after *conveniens*; no English exponent).
- **0018 ⟦s33⟧** *si legata pecunia est* "if it is money bequeathed"; *capta tamen morte alicujus jure pecunia est* "yet it is money taken by
  someone's death by right".
- **0018 ⟦s34⟧** *Nam si testamenta jure fiunt, pecunia etiam jure legatur, adjiciendum est aliquid*: two commas as printed; the second clause is
  the apodosis of the first, then the conclusion runs on. *legata* (n. pl.) "legacies".
- **0018 ⟦s37⟧–⟦s38⟧** the question opened in ⟦s37⟧ ends with a point and its *?* falls in ⟦s38⟧ after *tenebatur* (plate); both kept. *proprietas*
  here the legal "property" (ownership as against usufruct; stint 8's "property"); *dominium* "ownership" (stint 8); *competit* "belongs".
  ⟦s38⟧ *neque tamen haereditas esse potest, adjiciendum igitur est, minime possessione esse retentam*: commas as printed; *retentam* feminine
  (the money).
- **0018 ⟦s42⟧** *hanc haereditatem esse necesse est* "this must needs be an inheritance".
- **0018 ⟦s43⟧** *quae morte alicujus ad quempiam pervenisset, jure ait :*: the plate (our p559) sets the comma BEFORE *jure*, so *jure* is the word
  Cicero adds, cited, and *ait* introduces his next words; rendered with the comma where printed, "had come to anyone, by right, he says: Now the
  thing will seem …".
- **0018 ⟦s46⟧** *nec a communitate disjunctam*: accusative after *quasi non sit explicata definitio* (nominative); case slip, Pattern 9, no
  exponent ("nor disjoined from community").
- **0018 ⟦s48⟧** the anchor [1103B] stands between two printed sentences inside one stamp (*segregavit. [1103B] Haereditatem …*); kept there.
- **0018 ⟦s49⟧** *contractu viventium* "by a contract of the living"; the plate's comma before *addidit jure* kept.
- **0018 ⟦s50⟧** *non inter utrosque vivos, sed inter unum vivum atque alterum mortuum* "not between both living, but between one living and another
  dead"; *legitimum acquirendi modum* "a lawful manner of acquiring".
- **0018 ⟦s53⟧** *itemque et quae jure* "and likewise also which by right"; *apposita sunt* "have been set beside" (stint 7 *apponere*).
- **0018 ⟦s54⟧** *reliqua fuit haereditas, de qua intelligi possit pecunia …* "inheritance was what remained, of which money … can be understood".
- **0018 ⟦s57⟧** *relinquitur pars superior, …, quae substantiam haereditatis ostendat, ea quae sit explicata definitio a caeterisque disjuncta*:
  the closing apposition as printed, "that which is the unfolded definition and disjoined from the rest".
- **0018 ⟦s58⟧** *hujus definitionis intelligentia* "the intelligence of this definition" (ruling); *ad discretionem integram designandam* "for
  designating an entire distinction" (*discretio* "distinction", new row).
- **0018 ⟦s59⟧** *Jam a communitate res disjuncta videtur* printed (the lemma has *videbitur*): "seems", as printed.
- **0018 ⟦s62⟧** *ut Scipiones, Bruti* "as the Scipios, the Bruti".
- **0018 ⟦s66⟧** *Quid si libertinorum nepotes civium [1104B] Romanorum eodem nomine nuncupentur?* "What if the grandsons of freedmen, Roman
  citizens, [1104B] be named by the same name?" (*civium Romanorum* in apposition to *libertinorum*; the English apposition keeps the Latin's
  order; the anchor after "citizens").
- **0018 ⟦s68⟧** Boethius's own formula *Neque capite sunt diminuti* "Nor are they diminished in head" (against the lemma's *Qui capite non sunt
  diminuti* "Who are not diminished in head"); both as printed. *servitutem servire* "to serve in servitude" (§0 *servitus*).
- **0018 ⟦s71⟧** *id esse Cicero dicit quod corporale sit, id non esse quod est incorporale* IS the ruled idiom with an existential *esse*:
  "Cicero says that what is corporal is, that what is incorporal is not" (subject-first). *corporalis / corporeus* kept apart as stint 8
  ("corporal" here, "corporeal" in ⟦s1⟧, each as printed).
- **0018 ⟦s73⟧** *distant a se definitiones* "definitions stand apart from one another" (*distantia* "distance", stint 8).

### Glossary additions (stint 9; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *institutum (libri)* | plan (of the book) | 1098A lemma |
| *reclamare* | to cry out against | 1098A |
| *conticescere; conticere; tacere; haurire; percutere* | to fall silent (both); to be silent; to pierce; to strike | 1098B, 1099A (see Sense) |
| *notitia; in notitiam deducere* | notice; to lead into notice | 1098D (*scientia* "knowledge", §0) |
| *abusivo modo; abutendo* | in a manner of abuse; by abuse | 1098D (stint 8 *per abusionem* "by abuse") |
| *denotare; depromere; promere* | to denote (stint 7); to bring forth; to bring forth | 1098D–1099A |
| *κατ' ἀντίλεξιν (ad verbum); τύπος; ἐννοηματική; ποιῶδες; ὑπογραφική; κατὰ διαφοράν; ὑποτύπωσις* | Greek kept; *ad verbum* "word for word" | 1099A–D |
| *exempli gratia* | for the sake of example | 1099A |
| *diversitas* | diversity | 1099A |
| *conceptio (rationalis); mortalitas* | (rational) conception (stint 8); mortality | 1099B |
| *pietas; aequitas; malitia; versutia; justitia; temperantia; intemperantia; crudelitas* | piety; equity (§0); malice; cunning; justice; temperance; intemperance; cruelty | 1099B–D |
| *luxuriosus; deliciae; sumptus; libido; effusior* | the luxurious man; delights; expenses; lust; more unrestrainedly | 1099C |
| *imperator; tyrannus; rex* | emperor; tyrant; king | 1099C–D |
| *per translationem; ex privatione contrarii; per indigentiam pleni; per laudem; per proportionem; a relationibus* | through transference (stint 6); from the privation of the contrary; through the want of the full; through praise; by proportion; from relations | 1099D–1100B |
| *quadrans; dodrans; as* | *quadrans*; *dodrans*; *as* (Latin, italic) | 1099D (stint 4 *as*) |
| *laudare; vituperare; inconveniens* | to praise; to blame; unfitting | 1100A |
| *minor mundus* | a lesser world | 1100A |
| *communitas / communitates* | community / communities | 1100C lemma, 1101A (7777) |
| *particularitas; determinatio; ambitus; cohibere; minuere; decrescere; redigere; contrahere; copulare / copulatio* | particularity; determination; compass; to restrain; to diminish; to decrease; to reduce; to contract; to couple / coupling | 1101A–1102A |
| *modus (of quantity)* | measure | 1101B, 1102A (stint 6); *definitionis modus* "manner of definition" |
| *aequalis; aequari; adaequari; coaequari* | equal; to be equalled; to be made equal; to be made equal | 1101B–D (7777, stint 8) |
| *haereditas; pecunia; pecuniarius; donatio; furtum* | inheritance; money; monetary; gift; theft | 1100C lemma, 1102B |
| *legare; legatum; possessione retinere; possessionis retentio; proprietas (legal); dominium; ususfructus; competere* | to bequeath; legacy (§0); to retain by possession; retention of possession; property; ownership; usufruct (§0); to belong | 1100C, 1102C–D |
| *contractus viventium; legitimus acquirendi modus* | contract of the living; lawful manner of acquiring | 1103B |
| *discretio* | distinction | 1103D |
| *gentiles; gentilitas; gens; familia; ingenuus; libertinus; nepos; servitutem servire; adoptio; capite diminutus; capitis diminutio; pontifex* | gentiles; gentility; gens (§0); family; free-born; freedman; grandson; to serve in servitude; adoption; diminished in head; diminution of head (§0, stint 5); pontiff (stint 5) | 1100C lemma, 1104A–C |
| *Victorinus; Nero; Aeneas, Venus, Anchises; Scipiones, Bruti; Scevola (as printed)* | Victorinus; Nero; Aeneas, Venus, Anchises; the Scipios, the Bruti; Scevola | 1098A–1104B |

**placitum sites:** none in 0017–0018 (none in the work, §0; 1101D *placet* is impersonal, "it pleases").

### Polarity read (own, stint 9)
Every *non / nec / neque / nisi / ne / nullus / nihil / nemo / nondum / nunquam / minime* in 0017–0018 checked against the English: 0017 ⟦p1⟧
lemma *non pertinent*; ⟦s2⟧ *non videtur … nullo modo*; ⟦s4⟧ *non sit … non posse … ne … quidem … non ex … sed … ne … quidem … ignorat*; ⟦s7⟧
*minime cognita*; ⟦s8⟧ *nihil … praetermittat … nec … nesciatur … non sit*; ⟦s11⟧ *non proprie, sed*; ⟦s13⟧ *et si non proprie*; ⟦s14⟧ *neque*;
⟦s17⟧ *non adjiciunt*; ⟦s18⟧ *non est, sed*; ⟦s19⟧ *etiamsi non … nullus*; ⟦s20⟧ *non necessariis … minime*; ⟦s25⟧ *malum non est*; ⟦s30⟧
*Non*; ⟦s31⟧ *non quo*; ⟦s32⟧ *cur non*; ⟦s38⟧ *minime necessarias*; ⟦s39⟧ *ne quid*; ⟦p3⟧ lemma ⟦s1⟧ *nullam*; ⟦s3⟧ *nondum … sine*; ⟦s5⟧
*Nondum … Nec … aut … aut*; ⟦s7⟧ *non est satis*; ⟦s8⟧ *Ne … quidem … nemo*; ⟦s9⟧ *non sunt diminuti*; ⟦s11⟧ *Nihil*. 0018 ⟦s1⟧ *minime
pertinerent*; ⟦s9⟧ *non necesse*; ⟦s11⟧ *non … solum, verum*; ⟦s13⟧ *nondum … non potest*; ⟦s18⟧ *nondum … non sunt*; ⟦s25⟧ *non sunt …
minime*; ⟦s28⟧ *ne … quidem*; ⟦s33⟧ *minime … non potest*; ⟦s34⟧ *non sit*; ⟦s36⟧ *Minime*; ⟦s38⟧ *neque … minime … non legatum … non
retineatur*; ⟦s40⟧ *non legata, neque*; ⟦s42⟧ *neque … neque … neque … neque*; ⟦s45⟧ *nisi … nihil*; ⟦s46⟧ *non sit … nec … Nondum … Nec … aut
… aut*; ⟦s49⟧ *non … sed*; ⟦s50⟧ *non … sed*; ⟦s52⟧ *non essent*; ⟦s54⟧ *nec … essent*; ⟦s55⟧ *Non … nisi* ("does not effect … unless"); ⟦s56⟧
*nec … quidem … sed tantum … non sit*; ⟦s57⟧ *non modo non … verum etiam … nisi … nihil … sed tantum … non sit*; ⟦s60⟧ *non immerito … Non est
satis*; ⟦s63⟧ *num ulla*; ⟦s64⟧ *Minime*; ⟦s66⟧ *num … ulla*; ⟦s67⟧ *Ne … quidem … nemo*; ⟦s68⟧ *nunquam … non manet, ne … quidem … Neque*;
⟦s69⟧ *nihil … nemo … nulla*; ⟦s71⟧ *non sunt … non esse*; ⟦s74⟧ *non verae sed*. All carried; no litotes resolved; nothing flagged.

### Owed to stint 10
- **Page split at the boundary:** p559 right column below 1104D (the italic lemma *Partitionum autem et divisionum genus quale esset … Genus et*,
  chunk 0019, with the Greek εἰδέας) is NOT collated; stint 10 collates it (p559 foot already viewed: no notes).
- For the blind read: 0017 ⟦s12⟧–⟦s13⟧ *haurit* "pierces"; 0017 ⟦s37⟧ *diem definitionem monstravimus*; 0018 ⟦s1⟧ *totam definitionem
  intelligentiam*; 0018 ⟦s43⟧ *pervenisset, jure ait* (comma placement).

## Stint 10 (chunks 0019–0020, 1104D–1111B, 2,756 Latin words; p559 right column below 1104D–p563 left column to 1111B collated word by word)

### Collation result
p559 right column below *… congregantur.* (1104D, owed from stint 9: the italic lemma *Partitionum autem et divisionum genus …*), pp. 560,
561 and 562 whole, and p563 left column down to *… sine exceptione intelligi posse.* (1111B), read at 300 dpi against the chunk text (600 dpi
at every Greek word and at 1105B, 1108A, 1108D, 1111A), corners first (1103/1104, 1105/1106, 1107/1108, 1109/1110, 1111/1112; running heads
LIB. III. on p560, LIB. IV. on p562). Column marks A–D all where the TEI anchors them. No figures. **No foot notes on any of the five pages**
(each foot viewed whole; p563's foot too, though p563 below 1111B is stint 11's). Four TEI faults → PENDING patches (below); otherwise the TEI
is the plate word for word. Variant sites and the Greek re-read on the second printing (w2 p545 = 1103/1104, p547 = 1107/1108, p548 =
1109/1110, p549 = 1111/1112, 600 dpi; map (col − 13)/2 holds).
**p561 and the book head.** Upper section: 1107A–B left (*munitas quaedam … sed splen-*) and 1108A–B right (*doris atque ornatus … in posterum
differamus.*); double rule; full-width **LIBER QUARTUS.**; lower section 1107C–D left (*Explicare non possum, mi Patrici …*) and 1108C–D right
(*superiore tractatu.* …). Stint 1's descent 1108B→1107 is the plate's reading order. Chunk 0020's ⟦p1⟧ ⟦s1⟧ `[1107]` is the empty anchor
paragraph of the head, kept empty in the English (0007, 0013 precedent); head `## BOOK FOUR.`
**Greek** (C1 rule; owed re-read of the 150-dpi accents): 1108D σχήματα and 1109B σχήματα: our copy at 600 dpi shows the acute on η clearly at
both sites, and w2 p547/p548 at 600 dpi the same; = TEI. 1104D εἰδέας: ours fills the accents (1-bit), w2 p545 at 600 dpi shows the marks over
ι and ε as the TEI; w2 sets a point after the word, ours none (nothing changes). 1105A ἔννοιαν, πρόληψιν, 1106C ἔννοιαν, 1110D ἐτυμολογῖαν
(circumflex on ι as printed, 600 dpi), 1111A σύμβολον (acute on υ, 600 dpi): = TEI. No Greek patch. All kept in Greek; inside an italic lemma
they stand outside the italic, as the Latin chunk sets them.
Setting: lemmata italic, indented, each its own paragraph: *Partitionum autem … reliqua videamus.* (1104D–1105B, 0019 ⟦p1⟧), *Partitione autem sic
utendum est … distare voluerunt.* (1108C–D, 0020 ⟦p3⟧), *Multa etiam ex notatione … intelligi posse.* (1110D–1111B, 0020 ⟦p5⟧). All kept wholly
italic. Cicero's words quoted inside Boethius's prose (1106A–C the definitions of genus and form, 1106C the definition of notion, 1109D *Partitione
sic utendum est, ut nullam partem praetermittas*) are ROMAN on the plate and roman in the English. The prooemium to Patricius (1107C–1108C) roman,
indented. Commentary paragraphs roman, indented.

### PENDING TEI patches (stint 10; the English renders the plate / the construing printing; no marker)
- **1105B** (0019 ⟦p1⟧ ⟦s14⟧, lemma) *quarentibus iis ad quos id pertinebat* → *quaerentibus*. Our p560 prints *quærentibus* (600 dpi, clear); the
  TEI's *quarentibus* is the digitization's. English "asked". Proposed patch:
  `{"col":"1105B","find":"vultis, quarentibus iis","replace":"vultis, quaerentibus iis"}`.
- **1108A** (0019 ⟦s41⟧) *quibus lucutenta oratio curae est* → *luculenta*. Both printings print *luculenta* (our p561 at 600 dpi, w2 p547); the
  TEI's *lucutenta* is a non-word of the digitization. English "brilliant speech". Proposed patch:
  `{"col":"1108A","find":"quibus lucutenta oratio","replace":"quibus luculenta oratio"}`.
- **1108D** (0020 ⟦p4⟧ ⟦s2⟧) *comprehensibilesque partes hebent* → *habent*. Our p561 prints *hebent* (600 dpi), = TEI; w2 p547 prints *habent*.
  E11 (the construing printing; a printing difference, no `[sic:]`; stint 9's 1100A *neri* precedent). English "have". Proposed patch:
  `{"col":"1108D","find":"comprehensibilesque partes hebent","replace":"comprehensibilesque partes habent"}`.
- **1111A** (0020 ⟦p5⟧ ⟦s7⟧, lemma) *quam in meditullio ullium* → *tullium*. Our p563 opens the line with a space before *ullium* (a dropped sort at
  the line start), = TEI; w2 p549 prints *meditullio tullium*. *ullium* breaks the parallel the sentence draws (*fini-timo*, *legi-timo*,
  *aedi-timo* : *medi-tullio*), and Boethius's own commentary at 1112A (read at the corner check: *pars medium significat, tullium vero nihil*)
  has *tullium*. E11. English "tullium". Proposed patch:
  `{"col":"1111A","find":"quam in meditullio ullium","replace":"quam in meditullio tullium"}`.

### Markers
- **1111B, 0020 ⟦p5⟧ ⟦s10⟧ `[cj: *exceptione*; read *acceptione*, "acceptance"]`.** *Nam neque deditionem, neque donationem sine exceptione
  intelligi posse*: *exce-|ptione* in both printings (our p563, w2 p549), = TEI. A real word whose faithful English ("without exception") does not
  give the reason the lemma's own clause states (*quoniam non sit receptus*: Mancinus was not received); Boethius's own paraphrase of this lemma
  (chunk 0021 ⟦s20⟧, 1112: *nec deditio, nec datio, nec donatio, praeter acceptionem videtur posse consistere*) reads *acceptionem*. The author's own
  text settles it (as 1079B *effecto*), not a modern *Topica*. Faithful English kept, gloss beside it (Pattern 18). For the blind read.

### Printing differences and plate marks (E11; no marker, no patch)
- **1108D 0020 ⟦p4⟧ ⟦s4⟧** ours *infinitior numerus est, et confusior perspectio minus vitiosum* (= TEI), w2 p547 *numerus est et confusior
  perspectio, minus vitiosum*. Ours construes; the English puts the comma where the sense falls ("and the inspection more confused, it is less
  faulty"), as w2 prints it. **1108D ⟦p3⟧ ⟦s6⟧** ours *σχήματα, non fit*, w2 no comma. **1104D** w2 a point after εἰδέας. **1111A** w2 *equa, quae
  frena*, ours *equa quae*. Nothing changes.
- Worn sorts, TEI sound: p560 *eit* (est), *Gehus* (Genus), *totnm* (totum); p561 heavily overinked upper right and lower left (legible).

### Sense, as printed (no marker)
- **0019 ⟦p1⟧ ⟦s3⟧–⟦s4⟧ / ⟦p2⟧ ⟦s15⟧–⟦s16⟧** the argument is about the Latin case forms: *specierum, speciebus, speciei* and *formis, formarum* are
  kept Latin (italic in the roman prose; in the italic lemma they run in the lemma's italic), as stint 4's *assiduus / as*. *species* the term
  itself stays "species" and *forma* "form" (§0). ⟦s16⟧ *non arbitratus est negligendum* (neuter after *commoditatem*): no exponent (Pattern 9).
- **0019 ⟦p1⟧ ⟦s9⟧, ⟦p2⟧ ⟦s28⟧, ⟦s35⟧** *enodationis indigens*, *enodatione ac divisione* "needing unknotting", "unknotting and division": the noun
  of the definition keeps its image (7781 *enodatis partibus* "unknotted parts"); stint 8's adverb *enodatius* "more lucidly" is not touched.
- **0019 ⟦p1⟧ ⟦s10⟧, ⟦s38⟧–⟦s39⟧** *jus in legem, morem, aequitatem* "right into law, custom, equity": *jus* "right" (stint 9 *jure* "by right"), kept
  apart from *lex* "law"; ⟦s39⟧ *juris vocabulo* "to the word right".
- **0019 ⟦p1⟧ ⟦s14⟧** *cum de littoribus ageretur, omnia publica esse vultis, quaerentibus iis …*: no *quae*, so *omnia publica esse vultis* stands
  as a clause of its own between commas; rendered as printed, "when shores were being treated, you would have all to be public, used, when those
  … asked …". *vultis* plural: "you" (the jurists), not thou. *qua fluctus eluderet* "where the wave sported" (⟦s43⟧, ⟦s48⟧ the same).
- **0019 ⟦s43⟧** *dicebat littus esse quo fluctus eluderet* IS a definition in the ruled form: "said that where the wave sported is a shore"
  (subject-first, stint 8's 0016 ⟦s79⟧ precedent for definitions in this shape).
- **0019 ⟦s44⟧–⟦s48⟧** *eludere … lusus*: "to sport … sport", so that the transference Boethius explains (*eludere* from those who move *causa lusus*)
  stays visible in English. *agitatio* "agitation".
- **0019 ⟦p2⟧ ⟦s1⟧** *Quoniam definitionum formas in partitionem divisionemque, distribuit nequaquam rerum auditor similitudine turbaretur*: a purpose
  clause with no *ut* and with *nequaquam* (where *ne quaquam* "lest in any way" is the usual form); the comma after *divisionemque* as printed.
  Rendered "Since he distributed …, so that the hearer would by no means be troubled". **Polarity-adjacent: for the blind read** (the negative is
  carried; the sense is the same either way).
- **0019 ⟦p2⟧ ⟦s3⟧** *partes totius membra conjungunt, species vero genus dividit*: subject and object are not marked by case; taken by the parallel
  of the second member (object first, *genus* the subject of singular *dividit*): "the members conjoin the parts of the whole, but the genus
  divides … the species". [1105C] stands between two printed sentences inside one stamp; kept there.
- **0019 ⟦p2⟧ ⟦s5⟧** *species vero non totius, scilicet universalis rei, id est generis, species esse dicuntur*: no *sed* before *scilicet*; rendered as
  printed, "species to be species not of the whole, namely of the universal thing, that is, of the genus".
- **0019 ⟦p2⟧ ⟦s12⟧** *maneat genus quod in partibus totoque contrarium est* "the genus remains, which is the contrary in parts and whole" (the
  relative refers to the whole state of affairs; literal).
- **0019 ⟦p2⟧ ⟦s15⟧** *Idcirco, quoniam …* a causal fragment standing as a sentence (the plate's point); rendered as printed.
- **0019 ⟦p2⟧ ⟦s21⟧** *Idem vero significat haec definitio quod etiam vetus* "signifies the same as the old one too": the identity idiom (stint 3), not
  the ruled *hoc esse A quod B*. *in eo quod quid est praedicatur* "is predicated in what it is" (stint 4).
- **0019 ⟦p2⟧ ⟦s29⟧** [1106D] stands between two printed sentences inside one stamp (*fierent. [1106D] At vero Aristoteles*); kept there. *ideas*
  "ideas" (Plato's word, lower case on the plate).
- **0019 ⟦p2⟧ ⟦s35⟧** *similium intelligentia est omnis notio* "every notion is an intelligence of similar things" (*intelligentia* "intelligence",
  ORCHESTRATOR RULING); ⟦s18⟧ *intellectus* "understanding".
- **0019 ⟦p2⟧ ⟦s36⟧** *deducitur inquirendum* (gerundive, no noun) "is led down … to inquire".
- **0019 ⟦p2⟧ ⟦s38⟧** *si qua dividentem forma praetereat* "if any form slip past the one dividing" (0020 ⟦p4⟧ ⟦s4⟧ *si qua dividentem pars … praetereat*
  the same). *vitium vel maximum* "a fault, even the greatest".
- **0019 ⟦p2⟧ ⟦s47⟧** *quoties habentis rei nomen … a re simili nomen imponitur*: genitive *habentis rei* where a dative is wanted; rendered as printed,
  "whenever, of a thing having a name, … a name is imposed from the like thing". Logged.
- **0019 ⟦s50⟧** *tertio volumini* "for the third volume" (stint 6 0013 ⟦s10⟧ "volume").
- **0020 ⟦p2⟧** prooemium to Patricius: thou (§1). ⟦s1⟧ *Explicare* "unfold" (§0 / stint 3 *explicare*). ⟦s2⟧ *injudicata atque etiam incastigata
  promuntur* "brought forth unjudged and even uncorrected" (*promere* "bring forth", stint 9). ⟦s3⟧ *voluptarium* "pleasurable"; *quod in tuae
  praescriptum jucunditatis impenditur* "which is spent on what thy pleasantness has prescribed". ⟦s4⟧ *vereor ne … par esse non possim* "I fear that I
  may not be able to be equal" (the negative carried: the fear is of failing); *imparato muneri* "to an unprepared office"; *deficientis culpa in
  adhortantis cedat injuriam* "the fault of the one who fails may pass over into a wrong done to the one who exhorts". ⟦s6⟧ *oblatrantis … invidiae*
  "of barking envy"; *livor* "spite". ⟦s7⟧ *te amici pudor dignus possit convenire, si displicet* "a fitting shame of a friend may meet thee, if it
  displeases" (*convenire* + accusative "meet"; obscure in the Latin; literal). *assertor* "defender".
- **0020 ⟦p2⟧ ⟦s9⟧** *a nota* "from the mark", *ex affectis* "from the things disposed" (§0). ⟦s10⟧ *rectam ordinis viam scilicet insistens* "keeping,
  that is, to the right way of order".
- **0020 ⟦p3⟧** lemma: *partiare* (generic) → thou (§1); *in re infinita* "in an infinite thing"; *infinitior* "more infinite" (kept through ⟦p4⟧);
  *subjungitur absolute* "is subjoined absolutely"; *ornamenta verborum sententiarumque* "the ornaments of words and of thoughts" (see glossary:
  *sententia* in its rhetorical sense); *quod velimus … interesse* "what we would have the difference to be".
- **0020 ⟦p4⟧ ⟦s3⟧** *sub intelligentiam cadunt* "fall under the intelligence" (ruling). ⟦s8⟧ *partium natura multiplex saepius obtendit errorem*
  "the manifold nature of the parts more often spreads error before him" (*obtendere* "spread before"; "him" the partitioner of the clause).
- **0020 ⟦p4⟧ ⟦s16⟧** *in promptu vero est exemplum partium, quod de tutelis est dictum, magis enim ut genus in formas … tutela divisa est*: "the example
  of parts which has been said of tutelages is ready to hand, for tutelage has been divided rather as genus into forms": Boethius's point (the
  tutelage example is really a division) as printed.
- **0020 ⟦p4⟧ ⟦s18⟧** *quod nescio an quisquam jurisperitiae professor tales tutelae partes ediderit* "and I do not know whether any professor of skill
  in law has set out such parts" (literal *nescio an*; not resolved to the idiomatic "I rather think someone has"). For the blind read.
- **0020 ⟦p4⟧ ⟦s19⟧** Merobaudes quotes the lemma as *ut nullam partem praetermittas* (the lemma has *relinquas*): as printed, roman, "that thou pass
  over no part".
- **0020 ⟦p4⟧ ⟦s27⟧** *respondebo leviter, Elocutione mutata, figuram quoque mutari*: the capital after the comma as printed; the accusative-infinitive
  rendered "that, the elocution having been changed, the figure also is changed".
- **0020 ⟦p4⟧ ⟦s28⟧** *sed ne id quidem rerum ratio permittit* "but not even that does the account of things permit" (*ratio* "account", §0).
- **0020 ⟦p4⟧ ⟦s37⟧** *ut in ea non queat aliquid sine culpa praeteriri* "that in it something cannot be passed by without fault" (*culpa* "fault", stint
  6; "something" keeps the scope of the negative clear).
- **0020 ⟦p4⟧ ⟦s38⟧** *ut … diversa etiam vocabula rebus inter se distantibus viderentur*: no complement for *viderentur*; rendered "diverse words also
  should be seen for things standing apart among themselves", nothing supplied.
- **0020 ⟦p5⟧ ⟦s1⟧** *id est verbum ex verbo veriloquium* "that is, word from word, true-speaking". ⟦s3⟧ *quod Latine est nota* "which in Latin is mark".
- **0020 ⟦p5⟧ ⟦s7⟧–⟦s8⟧** the etymology of *postliminium*: *post*, *liminium*, *limen*, *timum*, *tullium* and the printed ablatives *finitimo, legitimo,
  aeditimo, meditullio* kept Latin (they are the words being taken apart; in the italic lemma they run in its italic), as stint 4's *assiduus*. *limen*
  is kept Latin also where the things go out *ex suo tanquam limine* and return *ad idem limen*, so that the etymology stays visible; nothing added.
  *productionem esse verbi* "is a lengthening of the word".
- **0020 ⟦p5⟧ ⟦s8⟧** *Scevola autem P. filius* (printed *Scevola*, both printings): **Scaevola** (ORCHESTRATOR RULING, established English form); *P.
  filius* "the son of P.". [1111B] falls inside the relative clause before *alienata*; kept there ("so that the things which, [1111B] alienated from
  us, …").
- **0020 ⟦p5⟧ ⟦s9⟧** *postliminio rediisse, deditum non esse, quoniam non sit receptus* "that he returned by postliminium, that he was not surrendered,
  since he was not received".

### Glossary additions (stint 10; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *notio; ἔννοια; πρόληψις; cognitio; insitus; ante perceptus; enodatio* | notion (stint 8); ἔννοιαν, πρόληψιν (Greek kept); cognition; inborn; beforehand-perceived; unknotting | 1105A (*cognitio* "cognition", kept apart from *scientia* "knowledge", §0, and *notitia* "notice", stint 9) |
| *forma; species; εἰδέας; formis, formarum; speciei, specierum, speciebus* | form; species (§0); Greek kept; case forms kept Latin | 1104D lemma |
| *commoditas (in dicendo); inflexio casuum; asperitas; usurpare* | convenience (in speaking); inflexion of the cases (stint 7 *inflexio*); roughness; to usurp | 1104D–1106A |
| *membra; caput, humeri, manus, latera, crura, pedes; thorax, venter, surae; oculi, labia, nares, aures; particulae* | members; head, shoulders, hands, sides, legs, feet; chest, belly, calves; eyes, lips, nostrils, ears; particles | 1104D, 1109A (0016 "head, arms, chest, belly, legs and feet") |
| *jus (alone); lex; mos; aequitas* | right; law; custom; equity (§0) | 1105A |
| *translatio; eludere; lusus; agitatio; littus; flos aetatis; occasus vitae; adolescentia; senectus* | transference (stint 6); to sport; sport; agitation; shore; flower of age; setting of life; youth (stint 9); old age | 1105A–1108B |
| *Aquilius; Merobaudes rhetor; Servius noster; Scaevola, P. filius; Mancinus* | Aquilius; Merobaudes the rhetorician; our Servius; Scaevola, the son of P.; Mancinus | 1105A, 1109D, 1111A–B |
| *ideae; participare; humanitas; rationabilitas / irrationabilitas* | ideas; to participate; humanity; rationability / irrationability (stint 4 *rationabilitas*) | 1106C–D |
| *ambulabilis; reptibilis; volatilis; natabilis* | walking; creeping; flying; swimming | 1106B |
| *splendor; ornatus; luculentus; autumare* | splendour; ornament; brilliant; to affirm | 1107B–1108A, 1110C |
| *infinitus; infinitior; finitus; absolute* | infinite; more infinite; finite; absolutely | 1108C–1110A |
| *sententia (rhetorical); ornamenta verborum sententiarumque; figurae loquendi / locutionum / sententiarum; σχήματα; figura generalis / universalis* | thought; the ornaments of words and of thoughts; figures of speaking / of locutions / of thoughts; Greek kept; the general / universal figure | 1108D. A THIRD sense of *sententia* beside stint 2's logical "meaning" and stint 8's legal "sentence": here the rhetorical *figurae sententiarum*, "figures of thought" in the standard English of rhetoric |
| *elocutio; locutio; univocus* | elocution (stint 2); locution; univocal | 1110A–C |
| *tutela; tutor; gradus consanguinitatis; jus patronatus; jurisdictio urbani praetoris; jurisperitiae professor* | tutelage (§0); tutor (stint 5); degree of consanguinity; right of patronage; jurisdiction of the urban praetor; professor of skill in law | 1108C–1109D |
| *quaestio de facto / de qualitate facti / de nomine* | (question) about the fact / about the quality of the fact / about the name | 1110A |
| *notatio; nota; ἐτυμολογῖαν; veriloquium; σύμβολον* | notation; mark (§0); Greek kept; true-speaking; Greek kept | 1110D–1111A |
| *postliminium; postliminio redire; mulus clitellarius; frena recipere; productio verbi; limen* | postliminium (§0); to return by postliminium; pack-mule; to take the bridle; lengthening of the word; *limen* (Latin, the etymology) | 1111A–B |
| *deditio; dedere; donatio; exceptio* | surrender; to surrender; gift (stint 9); exception (`[cj:]` *acceptione* "acceptance") | 1111B |
| *amicitiae contemplatio; munus; assertor; livor; invidia oblatrans; sarcina* | the contemplation of friendship; office; defender; spite; barking envy; burden | 1107C–D |

**placitum sites:** none in 0019–0020 (none in the work, §0; no *placet* either).

### Polarity read (own, stint 10)
Every *non / nec / neque / nisi / ne / nullus / nihil / nunquam / minime / nequaquam / nescio* (and *sine ullius*) in 0019–0020 checked against the
English: 0019 ⟦p1⟧ lemma ⟦s3⟧ *non pessime* "not at all badly"; ⟦s4⟧ *Nolim … ne si … quidem*; ⟦s5⟧ *non arbitror*; ⟦s10⟧ *sine ullius praetermissione*;
⟦s11⟧ *non satis acute*; ⟦s13⟧ *nisi necessario non recedam*; ⟦p2⟧ ⟦s1⟧ *nequaquam* (flagged above); ⟦s2⟧ *nunquam*; ⟦s3⟧ *non suscipiunt*; ⟦s4⟧ *Neque
… nisi … non habebunt*; ⟦s5⟧ *non totius*; ⟦s6⟧ *minime*; ⟦s7⟧ *non suscipiunt … non est*; ⟦s11⟧ *Nisi … non potest*; ⟦s13⟧ *non erit*; ⟦s15⟧ *non satis*;
⟦s16⟧ *non arbitratus est … nulla*; ⟦s17⟧ *non potest … nihil*; ⟦s29⟧ *nullas*; ⟦s35⟧ *non sufficit*; ⟦s37⟧ *nullam*; ⟦s40⟧ *non curant*; ⟦s41⟧ *non
proprietatis … sed*; ⟦s42⟧ *non aliter … quam si*. 0020 ⟦p2⟧ ⟦s1⟧ *non possum*; ⟦s2⟧ *nihil … periculi*; ⟦s4⟧ *vereor ne … non possim* "I fear that I may
not be able"; ⟦s5⟧ *ne … feras* "lest"; ⟦s10⟧ *non solum … verum*; ⟦p3⟧ lemma *nullam … si ullam*; *non est vitium*; *non fit idem*; ⟦p4⟧ ⟦s5⟧ *non solum
… verum etiam*; ⟦s6⟧ *nihil*; ⟦s7⟧ *non sit facilis*; ⟦s8⟧ *non erit*; ⟦s13⟧ *non difficulter*; ⟦s16⟧ *non erit*; ⟦s17⟧ *non solet*; ⟦s18⟧ *non quae …
nescio an* (flagged above); ⟦s19⟧ *nullam*; ⟦s20⟧ *minime*; ⟦s23⟧ *non erit*; ⟦s24⟧ *non ita … sed*; ⟦s25⟧ *Nullae … non possint*; ⟦s27⟧ *non … sed
potius*; ⟦s28⟧ *ne id quidem*; ⟦s33⟧ *non species*; ⟦s35⟧ *non genus … sed*; ⟦s36⟧ *nihil … vitii*; ⟦s37⟧ *non queat … sine culpa*; ⟦p5⟧ ⟦s2⟧ *non satis
apti*; ⟦s5⟧ *non dico*; ⟦s7⟧ *nihil … nisi … non plus … quam*; ⟦s9⟧ *non esse … non sit receptus*; ⟦s10⟧ *neque … neque … sine*. All carried; no litotes
resolved.

### Owed to stint 11
- **Page split at the boundary:** p563 below 1111B (left column *Post enumerationem partium recto ordine de notatione perpendit …* to the foot, and
  the whole right column 1112, chunk 0021) is NOT collated; stint 11 collates it (p563 foot already viewed: no notes; corner 1112 read).
- For the blind read: 0020 ⟦p5⟧ ⟦s10⟧ (`[cj:]` *exceptione*); 0019 ⟦p2⟧ ⟦s1⟧ *distribuit nequaquam … turbaretur* (purpose clause, polarity-adjacent);
  0019 ⟦p2⟧ ⟦s3⟧ *partes totius membra conjungunt* (subject/object); 0019 ⟦s47⟧ *habentis rei nomen*; 0020 ⟦p2⟧ ⟦s7⟧ *te amici pudor dignus possit
  convenire*; 0020 ⟦p4⟧ ⟦s18⟧ *nescio an*.

## Stint 11 (chunks 0021–0022, 1111C–1118A, 2,940 Latin words; p563 below 1111B–p566 right column to 1118A collated word by word)

### Collation result
p563 below *… sine exceptione intelligi posse.* (1111B, owed from stint 10: left column *Post enumerationem partium …* to the foot and the
whole right column 1112), pp. 564 and 565 whole, and p566 left column whole and right column down to the end of the lemma *… eodem modo
solvere.* (1118A), read at 300 dpi against the chunk text (600 dpi at every Greek word and at 1111C, 1113A, 1113D, 1114C, 1115A, 1117C,
1117D), corners first (1111/1112, 1113/1114, 1115/1116, 1117/1118; running heads AN. MANL. SEV. BOETII / IN TOPICA CICERONIS COMMENTARIA.
LIB IV.). Column marks A–D all where the TEI anchors them. No figures. **No foot notes on any of the four pages** (each foot viewed whole:
p564 a stray hook-shaped mark under the left column, p566 a blot in the left margin at 1117D and a black wedge at the right edge, ink, no
text, nothing in w2). Three TEI faults → PENDING patches (below); otherwise the TEI is the plate word for word. Every variant site and the
Greek re-read on the second printing (w2 p549 = 1111/1112, p550 = 1113/1114, p551 = 1115/1116, p552 = 1117/1118, 600 dpi; map (col − 13)/2
holds), and 1113D also on the third copy `raw/scans/pl064-w3/pl64-w3.pdf` (p563 = 1113/1114 there, map (col + 13)/2 here; first printing).
**Greek** (C1 rule; the owed 150-dpi accents re-read): **1112B συζυγίαν** (lemma): ours at 600 dpi acute on ι, w2 p549 at 600 dpi acute on ι;
= TEI. **1115D ἐπαγωγὴ** (lemma): ours at 600 dpi smooth breathing and a GRAVE on η (= TEI); w2 p551 at 600 dpi prints ἐπαγωγή with an
ACUTE. A printing difference in the accent only; the TEI follows ours and construes; nothing changes, no patch. 1116D ἐπαγωγὴν (grave, 600
dpi) = TEI. 1111C σύμβολον, ἐτυμολογία, ἔτυμον = TEI; **λογός** printed with the acute on the final syllable in ours (600 dpi, = TEI), w2 p549
prints λόγος: printing difference, nothing changes (the English keeps λογός as the Latin pane has it; see Questions). All kept in Greek; in the
italic lemmata they stand outside the italic, as the Latin chunk sets them.
Setting: lemmata italic, indented, each its own paragraph: *Sequitur is locus qui constat …* (1112B–C, 0021 ⟦p2⟧), *Cum autem a genere ducetur
argumentum …* (1113A, ⟦p4⟧), *Commode etiam tractatur …* (1114C, ⟦p6⟧), *Similitudo sequitur …* (1115D–1116B across the column turn, 0022
⟦p2⟧), *Sequitur similitudinem differentia …* (1118A, ⟦p4⟧). All kept wholly italic. Cicero's words quoted inside the prose (1112D–1113A the
Mucius response, 1114D *Sit dolus malus …*, 1116D–1117D the induction, the Curian case and the jurists' example) are ROMAN on the plate and
roman in the English. Commentary paragraphs roman, indented.

### PENDING TEI patches (stint 11; the English renders the plate / the construing printing; no marker)
- **1111C** (0021 ⟦p1⟧ ⟦s4⟧) *id Aritstoteles σύμβολον nominavit* → *Aristoteles*. Our p563 prints *Aritstoteles* (600 dpi, = TEI; stint 1 saw
  it on ours only); w2 p549 prints *Aristoteles*. E11 (the construing printing; a printing difference, no `[sic:]`; stint 9's 1100A *neri*
  precedent). English "Aristotle". Proposed patch:
  `{"col":"1111C","find":"id Aritstoteles σύμβολον","replace":"id Aristoteles σύμβολον"}`.
- **1113D** (0021 ⟦p5⟧ ⟦s13⟧) *ne id quod est interius superiori praeponatur ut genus* → *inferius*. Our p564 prints *inferius* (600 dpi: the
  third letter has the f's top hook; this face's t has a short stub and no hook, compare *ut*, *Et* on the same line), and the third copy (w3
  p563, first printing) prints *inferius* clearly; w2 p550 prints *interius* (= TEI). The two printings differ; *inferius* is the reading that
  construes in the argument (the opposition is *superius / inferius* throughout: 1113C *id quod est inferius collocetur*, 1114A *paulo inferius
  invenire*); *interius* "more inward" names nothing in the scheme. E11, patched toward the first printing (the TEI follows the second here, as
  at 1095A). English "that which is lower". Proposed patch:
  `{"col":"1113D","find":"ne id quod est interius superiori","replace":"ne id quod est inferius superiori"}`.
  ⚑ Judgement for the orchestrator: if *interius* is held to construe, E11 leaves the TEI and the English becomes "more inward".
- **1114C** (0021 ⟦p6⟧ ⟦s1⟧, lemma) *persequare partes hoc modo; Si dolus malus est* → *hoc modo: Si dolus*. Both printings print a colon (our
  p564 *modo :*, w2 p550 *modo:*, 600 dpi); the TEI's semicolon is the digitization's. English carries the colon ("in this way: If …").
  Proposed patch: `{"col":"1114C","find":"partes hoc modo; Si dolus","replace":"partes hoc modo: Si dolus"}`.

### Markers
- **1113A, 0021 ⟦p4⟧ ⟦s1⟧ `[cj: *si*; read *sit*, "is"]`** (lemma). *dummodo supra si quod sumitur quam id ad quod sumitur*: *si* in both
  printings (our p564 at 600 dpi, w2 p550), = TEI. A real word that wrecks the clause: *dummodo* wants its verb (*dummodo supra sit quod
  sumitur* "provided that what is taken is above that to which it is taken"), and Boethius's own paraphrase gives the sense (1113B *ut semper
  genus superius sit eo ad quod praedicatur*). Same defect and same treatment as stint 1's 1041D *si* → *sit*. Faithful English kept ("provided
  that above if what is taken than that to which it is taken"), gloss beside it. For the blind read.

### Printing differences and plate marks (E11; no marker, no patch)
- **1111C** ours λογός, w2 λόγος (above). **1115D** ours ἐπαγωγὴ, w2 ἐπαγωγή (above).
- **1115A 0022 ⟦s9⟧** ours *rationalis est. animal* (a point, or a worn comma, then lower case), w2 p551 *est, animal* (= TEI). English as the TEI.
- **1117C 0022 ⟦s19⟧** ours *non succederet, quae vocatur* (comma, 600 dpi), w2 p552 *succederet quae* (= TEI; w2 also misprints *substituto*).
  The English has the comma (the reading of our printing, which English punctuation needs here); the TEI is not patched (both construe).
- **1117C 0022 ⟦s21⟧** ours *fingitur. id est*, w2 *fingitur,id est* (= TEI). English as the TEI.
- Worn sorts, TEI sound: p564 *vitiosnm* (vitiosum).

### Sense, as printed (no marker)
- **0021 ⟦p1⟧ ⟦s4⟧** *quod notam facit rem* "that it makes known the thing" (*notus*; the *nota* link is not reproducible in English).
- **0021 ⟦s5⟧** *quoties aliquid ex notatione … colligitur* draws a conclusion → "is inferred" (§0 ruling). [1111C] falls before *colligitur*; kept
  there ("is [1111C] inferred").
- **0021 ⟦s6⟧, ⟦s7⟧** *veriloquium* "true-speaking" (stint 10). ⟦s7⟧ *interpretatione nominis notationem Tullius appellat*: ablative
  *interpretatione*; rendered "Tullius calls the interpretation of the name notation" (the sense of the sentence: the Latin name for the thing).
  Logged.
- **0021 ⟦s9⟧** *post liminio* printed as two words (both printings, = TEI, mid-line, not a break); no English exponent ("by postliminium").
- **0021 ⟦s10⟧** *equa quae frenos recipere solet, id est domita* "a mare which is wont to take the bridles, that is, a tamed one" (plural
  *frenos*; the lemma 1111A has *frena*).
- **0021 ⟦s13⟧–⟦s17⟧** the word-pieces of the etymology *post, liminium, meditullium, tullium, legitimum, aeditimum, timum, lex, aedes, limen,
  limine* kept Latin, italic in the roman prose (stint 10's practice in the lemma); *postliminium* the legal term stays roman (§0). ⟦s13⟧ *supervacuo
  … productum* "lengthened superfluously"; *protractionem* "a protraction". ⟦s14⟧ *Ad horum nominum formam, meditullium* (no verb) "After the form
  of these names, *meditullium*", nothing supplied.
- **0021 ⟦s17⟧** *Scevola P. filius* (both printings *Scevola*): **Scaevola**, the son of P. (ORCHESTRATOR RULING).
- **0021 ⟦s19⟧** *quem cum populus Romanus … dedisset* "had given him over" (*dare*, kept apart from *dedere* "surrender"); the anchor [1112B] falls
  before *videbatur*: "who, when he had returned, [1112B] seemed to have returned by postliminium".
- **0021 ⟦s20⟧** *Idcirco quia si cum hostes recepissent deditum …, non videretur*: *si cum* as printed, "because if, when the enemies had received
  the one surrendered …, he would not seem"; *praeter acceptionem* "apart from acceptance" (this is the paraphrase that settles stint 10's 1111B
  `[cj:]`).
- **0021 ⟦s21⟧** *jure postliminio rediisse* "to have returned by right by postliminium" (*jure* "by right", stint 9).
- **0021 ⟦p2⟧** lemma: *Mutius* printed (1112C and 1113A, both printings): **Mucius**, the established English form of the jurist's name (the
  Scaevola ruling applied to a t/c spelling; no earlier occurrence in the work). If the orchestrator wants the printed form, the two sites are
  0021 ⟦p2⟧ ⟦s2⟧ and ⟦p3⟧ ⟦s9⟧. *pluvia et pluendo* kept Latin (the conjugates named; in the italic lemma they run in its italic; in the prose ⟦p3⟧
  ⟦s6⟧ italic); *aqua pluvia* "rain water"; *pluendo* "by raining"; *finitimus notationi* "neighbouring to notation" (stint 4). *ambigitur* "there is
  doubt" (the work's practice).
- **0021 ⟦p3⟧ ⟦s3⟧** *confinium* "common border". ⟦s7⟧ *diversus nominum terminus* "a diverse ending of the names": *terminus* here the word's
  ending, not the logical "term" (§0 split by sense; logged).
- **0021 ⟦p3⟧ ⟦s5⟧, ⟦s8⟧, ⟦p5⟧ ⟦s1⟧, ⟦s15⟧** *colligitur / colligatur / colliguntur*: rain water collecting, and genera and species gathered up the tree:
  literal gathering, "gathered", logged (§0 *colligere* rule).
- **0021 ⟦p3⟧ ⟦s8⟧** *Jus est aquam pluviam arceri* "It is right that rain water be kept off"; *nocitura concrescat* "grows together so as to harm".
  ⟦s9⟧ *atque arceri deberi* "and ought to be kept off" (passive *deberi* as printed; no English exponent).
- **0021 ⟦p4⟧** lemma: *usque a capite arcessere* "to fetch it all the way from the head"; *citra* "short of it"; *ultimo genere* "by its last genus";
  *loci vitio, et manu nocens* "by fault of the place, and harming by hand"; *ab arbitro coerceri* "to be restrained by the arbiter".
- **0021 ⟦p5⟧ ⟦s3⟧** *corpus alterius genus invenies* "thou wilt find body the genus of the other" (*alterius* = of animate body; construes).
- **0021 ⟦p5⟧ ⟦s12⟧** *ita etiam ex alterius constitutis* "so also from those established of another": *alterius* in both printings (our p564 at
  600 dpi, w2 p550), = TEI. The sense wanted is "from genera set higher" (*altius*?); a real word, obscure rather than misleading (it asserts
  nothing false), so no `[cj:]`; rendered as printed. **For the blind read.**
- **0021 ⟦p5⟧ ⟦s14⟧** *Et sententia quidem talis est* "And the meaning indeed is such" (*sententia* logical "meaning", stint 2).
- **0021 ⟦p5⟧ ⟦s18⟧** *Si igitur ejus aquae quam quis arceri velit, ne sibi noceat, a vicino genus velit exquirere*: the plate's commas leave *a
  vicino* between *noceat* and *genus … exquirere*; the English keeps the order and the ambiguity ("which someone would have kept off, lest it
  harm him, from a neighbour, he should wish to seek out the genus").
- **0021 ⟦p5⟧ ⟦s19⟧** *hoc enim arceri quis cogitur quod manu fit noxium* "for one is compelled to keep off this, what becomes noxious by hand".
- **0021 ⟦p5⟧ ⟦s23⟧** *commentarios quos de genere, specie, differentia, proprio, atque accidenti, composuimus, libris quinque digestos* (the second
  Isagoge commentary, 7777): "property" for *proprium* (7777 / stint 8); *quo caliget* "at which he would grow dim".
- **0021 ⟦p6⟧** lemma: wording as 7781's rendering of the same Cicero (*dolus malus* "malicious fraud"); *hoc modo* "in this way" (the work's
  practice) with the plate's colon (pending patch).
- **0022 ⟦p1⟧ ⟦s1⟧** *ut nisi id quod est superius adhiberi non debeat* "that, unless it is that which is higher, it ought not to be applied": both
  negatives carried (the rule restated, not reversed).
- **0022 ⟦s5⟧** *scilicet ut si ita contingit dolus malus* "namely as, if it so happens, malicious fraud" (elliptical as printed; nothing supplied).
- **0022 ⟦s6⟧** *Nec si enumeramus partes, … idcirco non a genere, sed ab enumeratione partium ducitur argumentum* "Nor, if we enumerate parts, …,
  is the argument therefore drawn not from the genus, but from the enumeration of parts": both negatives carried; Boethius's point (enumerating
  species does not turn a genus argument into a partition argument), as ⟦s9⟧ confirms.
- **0022 ⟦s9⟧** *aggregamus* "join"; *in unaqualibet divisione* "in any one division you please"; *in assumpti continentia generis redigeretur* "might
  be reduced into the containing of the assumed genus" (*redigere* "reduce", stint 9; *continentia* "containing", stint 2); *fides fieret* "assurance
  might be produced" (§0).
- **0022 ⟦s10⟧** *jure dicetur* "it will rightly be called" (adverbial, stint 9's ⟦s59⟧).
- **0022 ⟦s14⟧** the rule *Quae de genere praedicantur, eadem de specie modis omnibus praedicari* (infinitive, capital as printed): "What things are
  predicated of the genus, that the same are predicated of the species in all modes".
- **0022 ⟦s16⟧** *superpositum genus semper species probare desiderat* "the genus set above always desires to prove species".
- **0022 ⟦s17⟧** *Socrates vero cui fidem praestat homo, quoniam rationalis est, genus hominis non est*: as printed the subject is *Socrates* and the
  statement ("is not the genus of man") is true but beside the point; the argument wants "man is not Socrates' genus" (*homo* is a species, ⟦s16⟧).
  Real words, construe; no negative missing; rendered as printed. **For the blind read (polarity-adjacent: which term the *non est* denies of).**
  *fidem praestat* here logical "furnishes assurance" (§0 *fides* "assurance").
- **0022 ⟦s18⟧** *et de substantia fides praedicati ducitur* "the assurance of the predicate is drawn also concerning substance"; *quam sortem …
  speciem … obtinere* "which lot … the species obtains".
- **0022 ⟦p2⟧** lemma: *vobis*, *vestra*, *vos* (the jurists) "you", plural; *tibi*, *utare*, *te*, *mandaris* thou (§1). *collatio* "collation" (kept apart
  from *comparatio* "comparison", §0, and *conferre* "bring together", stint 4); *perveniunt quo volunt* "arrive where they wish". *adjicere arbitrum*
  (lemma) "to add an arbiter", kept apart from Boethius's *arbitrum adigere* (0022 ⟦s15⟧, ⟦s17⟧) "to bring in an arbiter". *Curiana causa* "the Curian
  case"; *in suam tutelam venisset* "had come into his own tutelage" (literal; no note). *Finge* "Suppose": the anchor [1116B] falls after it in the
  Latin; placed "Suppose [1116B] that someone". *quae hyperbole dicitur*: Latin on the plate (not Greek), "which is called hyperbole".
  *ab inferis excitentur* "are raised from the underworld" (also ⟦s22⟧).
- **0022 ⟦p2⟧ ⟦s4⟧, ⟦p3⟧ ⟦s7⟧–⟦s9⟧** *fidem praestare* of the tutor, partner, procurator: the LEGAL sense, "to keep faith"; *restituendi fides* "the
  faith of restoring". Departs from §0 *fides* "assurance" (the rhetorical *facere fidem*) because the sense is the law's good faith; ⟦s17⟧ and
  ⟦p1⟧ ⟦s9⟧ keep "assurance".
- **0022 ⟦p3⟧ ⟦s1⟧** *expedite* "readily"; *quibus magis … contingerent* "to whom … would rather befall".
- **0022 ⟦p3⟧ ⟦s3⟧** *sed aliquoties verisimilia colligunt* draws conclusions → "infer verisimilar things" (§0 ruling). The rest of the sentence
  (*quo id facilius persuadeant …, similitudo rerum saepe est inquirenda*) runs on without a new main clause (anacoluthon); commas as printed.
- **0022 ⟦p3⟧ ⟦s6⟧, ⟦s10⟧, ⟦s11⟧** *ex pluribus similitudo colligitur*, *Hac similitudinis collectione*, *hoc modo colligitur argumentum*: assembling (the
  likeness gathered from several instances; the argument put together), "gathered", "gathering", logged (§0 *colligere* rule).
- **0022 ⟦p3⟧ ⟦s9⟧** *mancipare; remancipare; mancipans; mancipatio fiduciaria* "to mancipate; to remancipate; the one mancipating; fiduciary
  mancipation" (§0 *mancipatio* "mancipation").
- **0022 ⟦p3⟧ ⟦s12⟧** *finalia litigia* "boundary disputes"; *arbitrio* "by their decision" (stint 6 *arbitrium* "decision").
- **0022 ⟦p3⟧ ⟦s17⟧** *ne aquae quidem arcendae … possis adigere* "not even for keeping off water canst thou bring in an arbiter" (*ne … quidem*
  carried).
- **0022 ⟦p3⟧ ⟦s19⟧** the Curian case: *scripsit haeredem posthumum* "wrote as heir a posthumous child"; *ante obiret diem* "should meet his day";
  *firmo judicio* "with firm judgement"; *jure civili instituto … haerede defungi* "die with an heir instituted by civil law"; *substitutio pupillaris*
  "pupillary substitution" (the standard English term of Roman law); *valeret ita instituta ratio* "whether a method so instituted availed" (*ratio*
  "method", §0; *valere* "avail", stint 6).
- **0022 ⟦p3⟧ ⟦s20⟧** *Crassus, igitur multa protulit exempla, quibus ita institutus haeres obtinuisse haereditatem, quae exemplorum commemoratio judices
  movit*: the accusative-infinitive has no governing verb (anacoluthon; *ostendit* or the like understood); the comma after *Crassus* as printed.
  Rendered as printed, "by which an heir so instituted to have obtained the inheritance", nothing supplied. For the blind read.
- **0022 ⟦p3⟧ ⟦s21⟧** *cum fingitur, id est imaginatur, propositio* "when a proposition is feigned, that is, imagined"; *aut se reo facto potuit
  obligasse* "or could he have bound himself, made a party liable" (*reus* the party bound in the transaction, new row); *minime* "by no means";
  *nil retinet firmitatis* "retains nothing of firmness".
- **0022 ⟦p3⟧ ⟦s22⟧** *qua Coelium defendit* (printed *Cœlium*): **Caelius**, the established English form (Cicero's *Pro Caelio*; names ruling).
- **0022 ⟦p3⟧ ⟦s23⟧** *spatiari ac devagari* "to roam and to wander off"; *causis* "cases" (§0 forensic sense).
- **0022 ⟦p4⟧** lemma: *sine tutore auctore* "without a tutor authorizing" (stint 5 *tutoris auctoritas* "the authority of a tutor"); *pupillo aut
  pupillae* "to a male or a female ward"; *Non quemadmodum …, ita …* "Not as …, so canst thou …" (the negative kept at the head, as printed).

### Glossary additions (stint 11; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *nota; notam facere; notatio; veriloquium; ἐτυμολογία, ἔτυμον, λογός; σύμβολον* | mark (§0); to make known; notation (§0); true-speaking (stint 10); Greek kept | 1111B–C |
| *postliminium; postliminio redire / reverti / regredi; captivitas; jus civis; reversio; protractio; productum* | postliminium (§0); to return / come back by postliminium; captivity; the right of a citizen; reversion; protraction; lengthened | 1111C–D |
| *dare (Mancinum); dedere; deditio; datio; donatio; acceptio; suscipere* | to give over; to surrender; surrender; giving; gift; acceptance; to take up | 1112A–B (stint 10 *deditio*, *donatio*) |
| *foedus male ictum* | a treaty badly struck | 1112A |
| *conjugatio; conjugata (verba); συζυγία; derivatio; confinium; terminus (of a word)* | conjugation; conjugate (words) (§0); Greek kept; derivation; common border; ending | 1112B–D |
| *aqua pluvia; pluere (pluendo); imber; arcere; arcendae aquae arbiter; fines regere; finium regendorum arbiter; finalia litigia; fluvius; fruges; pascua; campi* | rain water; to rain (by raining); shower; to keep off (stint 6); arbiter for keeping off water; to regulate boundaries (stint 6); arbiter for regulating boundaries; boundary disputes; river; crops; pastures; plains | 1112C–1117B |
| *manu nocens; loci vitio (nocens); noxius; incommoditas; coercere* | harming by hand; (harming) by fault of the place; noxious; inconvenience; to restrain | 1113A–1114B |
| *arbiter; arbitrum adigere / adjicere; arbitrium; magistratus* | arbiter; to bring in / to add an arbiter; decision (stint 6); magistrate | 1113A, 1116A, 1117A–B |
| *ascendere; descensus; maxima / principalia genera; ultimum genus; proximum genus; superponere; praeponere* | to ascend; descent; greatest / principal genera; last genus; nearest genus; to place over; to put before (stint 7) | 1113A–D |
| *inscitia; vitiosus* | ignorance; faulty | 1113C |
| *continens (ex continenti); amplior* | the containing (stint 2); ampler | 1113D, 1115C |
| *dolus malus* | malicious fraud | 1114C (7781's rendering of the same lemma) |
| *aggregare; redigere (in continentiam)* | to join; to reduce (into the containing) (stint 9) | 1115A–B |
| *regula* | rule | 1115B |
| *collatio; collectio (similitudinis); inductio; ἐπαγωγή* | collation; gathering (of likeness); induction (§0); Greek kept | 1115D–1117A |
| *fidem praestare (legal); fides (restituendi); fiducia; fiduciam accipere; mandare; socius; procurator* | to keep faith; faith (of restoring); trust (§0); to receive a trust; to commission (§0); partner (§0); procurator (§0) | 1115D, 1116D |
| *mancipare; remancipare; mancipio dare; mancipatio fiduciaria; res non mancipi* | to mancipate; to remancipate; to give by mancipium; fiduciary mancipation; a thing not of mancipium (stint 8) | 1116B, 1116D–1117D |
| *exempla; ficta exempla; fingere; imaginari; commemoratio exemplorum; hyperbole; muta; ab inferis excitare* | examples; feigned examples; to feign; to imagine; recounting of examples; hyperbole; mute things; to raise from the underworld | 1116A–1117D |
| *Curiana causa; Curius; Crassus; haeres posthumus / posthumus; substituere; secundus haeres; substitutio pupillaris; obire diem; haerede defungi* | the Curian case; Curius; Crassus; posthumous heir / posthumous child; to substitute (stint 6); second heir (stint 6); pupillary substitution; to meet one's day; to die with an heir | 1116A, 1117B–C |
| *reus (se reo facto obligare); obligare; contrahere (non jure contractum); momentum; firmitas* | party liable; to bind; to contract (what has not been contracted by right); moment; firmness | 1116B, 1117D |
| *tutor auctor (sine tutore auctore); pupillus / pupilla* | a tutor authorizing (without a tutor authorizing); male ward / female ward | 1118A lemma |
| *Mutius (printed); Coelius (printed); Mancinus; Servius; Socrates; Plato* | Mucius; Caelius (established English forms, names ruling); Mancinus; Servius; Socrates; Plato | 1112C, 1117D, 1112A, 1111D, 1115C–1117A |

**placitum sites:** none in 0021–0022 (none in the work, §0; no *placet* either).

### Polarity read (own, stint 11)
Every *non / nec / neque / nisi / ne / nullus / nihil / nil / nemo / minime / nolle* (and *sine*, *praeter*) in 0021–0022 checked against the English:
0021 ⟦p1⟧ ⟦s9⟧ *non illud videtur*; ⟦s14⟧ *tullium vero nihil*; ⟦s16⟧ *timum vero nihil omnino*; ⟦s19⟧ *suscipere noluere* "would not receive"; ⟦s20⟧
*non videretur … nec … nec … nec … praeter acceptionem … qui non sit susceptus, ne deditus quidem*; ⟦s21⟧ *qui non deditus*; ⟦p3⟧ ⟦s2⟧ *multum … non
differunt*; ⟦s8⟧ *ne defluat*; ⟦p4⟧ lemma *non erit necesse … altera non jubetur*; ⟦p5⟧ ⟦s4⟧ *non necesse erit*; ⟦s7⟧ *non erit necesse … non necesse
est*; ⟦s8⟧ *nihil differt*; ⟦s13⟧ *ne id quod*; ⟦s15⟧ *non nocens*; ⟦s17⟧ *si locus is non sit*; ⟦s18⟧ *ne sibi noceat … non necesse est*; ⟦s20⟧ *non
cogitur*; ⟦s22⟧ *in nulla individua … nec est … sed*; ⟦s23⟧ *nihil horum*. 0022 ⟦p1⟧ ⟦s1⟧ *nisi … non debeat* (flagged above, carried); ⟦s6⟧ *Nec si …
non a genere, sed*; ⟦s9⟧ *non partitione … sed*; ⟦s12⟧ *non id efficit … sed*; ⟦s16⟧ *non potest*; ⟦s17⟧ *non est, sed* (flagged above); ⟦s18⟧ *nemo
dubitat*; ⟦p2⟧ lemma ⟦s6⟧ *non possis ×2*; ⟦s8⟧ *non potest*; ⟦s10⟧ *nullo modo*; ⟦p3⟧ ⟦s3⟧ *non in omnibus … non tamen solis*; ⟦s13⟧ *non possunt*;
⟦s17⟧ *non possis, ne … quidem*; ⟦s19⟧ *non succederet*; ⟦s21⟧ *non jure … nullius … non mancipi … minime … non jure … nil*; ⟦s23⟧ *nec idcirco minus*;
⟦p4⟧ lemma *Non quemadmodum … sine tutore auctore*. All carried; no litotes resolved.

### Owed to stint 12
- **Page split at the boundary:** p566 right column below the 1118A lemma (*Ejusdem facultatis est similitudines differentiasque cognoscere …* to the
  foot, chunk 0023) is NOT collated; stint 12 collates it (p566 foot already viewed: no notes; corner 1118 read). Stint 12's 0023 also carries the
  asterisk note 1119B (p567) and its `[nt:]`.
- For the blind read: 0021 ⟦p4⟧ ⟦s1⟧ (`[cj:]` *si*); 0021 ⟦p5⟧ ⟦s12⟧ *ex alterius constitutis*; 0021 ⟦p5⟧ ⟦s13⟧ *inferius* (E11 against the TEI's
  *interius*); 0022 ⟦s17⟧ *Socrates … genus hominis non est*; 0022 ⟦p3⟧ ⟦s20⟧ *quibus … obtinuisse haereditatem* (anacoluthon); 0021 ⟦p1⟧ ⟦s7⟧ ablative
  *interpretatione*.

### Questions for the orchestrator
- *Mutius* → "Mucius" and *Coelius* → "Caelius" applied under the names ruling (established English forms); confirm, or the printed forms at
  0021 ⟦p2⟧ ⟦s2⟧, ⟦p3⟧ ⟦s9⟧ and 0022 ⟦p3⟧ ⟦s22⟧.
- 1113D *inferius* (first printing, ours + w3) against *interius* (second printing = TEI): E11 applied toward the first printing; confirm that
  *interius* counts as not construing.
- Greek accent printing differences (1111C λογός / w2 λόγος; 1115D ἐπαγωγὴ / w2 ἐπαγωγή): left as the TEI and ours print; no patch.

## Stint 12 (chunks 0023–0025, 1118A–1124B, 2,695 Latin words; p566 right column below 1118A–p569 to 1124B collated word by word)

### Collation result
p566 right column below the lemma *… eodem modo solvere.* (1118A, owed from stint 11: *Ejusdem facultatis est similitudines …* to the foot),
pp. 567 and 568 whole, and p569 left column whole and right column down to the end of the lemma *… ut cohaerere nunquam possit.* (1124B), read
at 300 dpi against the chunk text (600 dpi at every Greek word, the asterisk note, and at 1120C, 1122B, 1123B), corners first (1117/1118,
1119/1120, 1121/1122, 1123/1124; running heads IN TOPICA CICERONIS COMMENTARIA. LIB IV. / AN. MANL. SEV. BOETII). Column marks A–D all where the
TEI anchors them. No figures. **Foot notes: one, the asterisk note on p567** (below); every other foot viewed whole and empty. Three TEI faults →
PENDING patches (below); otherwise the TEI is the plate word for word. Variant sites re-read on the second printing (w2 p554 = 1121/1122 at 600
dpi, p555 = 1123/1124; map (col − 13)/2 holds) and 1122C also on the third copy (w3 p567 = 1121/1122, map (col + 13)/2 here; first printing).
**Greek** (C1 rule, 600 dpi): 1119A στερητικὰ (grave on the final α), 1119B ἀποφατικὰ (smooth breathing, grave), 1119C ἀντικείμενα (smooth
breathing, acute on ι), 1121B στερητικὰ (grave), 1122A ἀποφατικά (ACUTE, clear at 300 dpi): = TEI everywhere, no patch. The text thus prints the
word grave at 1119B and acute at 1122A; both kept as printed. All kept in Greek; in the italic lemma they stand outside the italic, as the Latin
chunk sets them.
Setting: lemmata italic, indented, each its own paragraph: *Deinceps locus est qui a contrario dicitur … contraria non convenire.* (1119A–B, 0023
⟦p2⟧; the two *in* set ROMAN inside the italic, kept so in the English), *Ab adjunctis autem posui equidem exemplum … possunt movere.* (1122B–C,
0024 ⟦p2⟧), *Deinceps est locus dialecticorum proprius … nunquam possit.* (1124A–B, 0025 ⟦p2⟧). All kept wholly italic. Cicero quoted inside the
prose (1122D *Si secundum mulieris …*, 1123B *Quanquam locus hic ab adjunctis … tractandus est*) is ROMAN on the plate and roman in the English.
Commentary paragraphs roman, indented. Chunk 0023 ⟦p1⟧ runs on from 1118A to 1119A as one printed paragraph.

### The asterisk note (1119B; stint 1's note 2)
p567, under the left column: *\* Legendumne,* ea ἀποφατικά Graecis aientibus? (*Legendumne,* roman, the rest italic; ἀποφατικά ACUTE in the note,
600 dpi, against the grave of the text). Key after *contraria aientibus* inside the italic lemma, followed on the plate by a comma. = `data/plate-notes/7778.tsv`
= the `[cn: * | …]` injected at 0023 ⟦p2⟧ ⟦s7⟧. English opposite it, same point: `[nt: Should it be read, *ea ἀποφατικά Graecis aientibus*?]` (the
proposed reading kept in Latin and Greek, as stint 8 kept *nam quia*: a reading needs no translation; the question around it is translated). The
text itself is rendered as printed, with no verb for *Graeci*: "these ἀποφατικὰ the Greeks, contrary to affirming things". Notes found 1, placed 1.

### PENDING TEI patches (stint 12; the English renders the plate; no marker)
- **1120C** (0024 ⟦p1⟧ ⟦s21⟧) *neque veritas neque falsitas in est* → *inest*. Our p567 prints *inest* as one word (600 dpi); a word division of the
  digitization. No English effect ("there is neither truth nor falsity"). Proposed patch:
  `{"col":"1120C","find":"neque falsitas in est","replace":"neque falsitas inest"}`.
- **1122B** (0024 ⟦p2⟧ ⟦s4⟧, lemma) *Admonet autem hic locus ut quaeretur quid ante rem* → *quaeratur*. Both printings print *quaeratur* (our p568 at
  600 dpi, w2 p554 at 600 dpi); *quaeretur* is the digitization's. English "that it be asked". Proposed patch:
  `{"col":"1122B","find":"hic locus ut quaeretur quid","replace":"hic locus ut quaeratur quid"}`.
- **1124A** (0025 ⟦p1⟧ ⟦s22⟧) *secundum temporis priorem posteriorem ve rationem* → *posterioremve*. Our p569 prints one word (w2 p555 the same); a word
  division of the digitization. No English effect ("the prior or later account"). Proposed patch:
  `{"col":"1124A","find":"priorem posteriorem ve rationem","replace":"priorem posterioremve rationem"}`.

### Markers
None fired. `[nt:]` placed opposite the asterisk `[cn:]` (above).

### Printing differences and plate marks (E11; no marker, no patch)
- **1122C 0024 ⟦p2⟧ ⟦s5⟧** (lemma) *tu tamen patiare*: our p568 prints *puliare* (the second letter an open *u*, compare the closed italic *a* later in
  the same word, 600 dpi), and the third copy (w3 p567, first printing) the same; w2 p554 prints *patiare* (= TEI). A non-word of the first printing
  (two copies agree); E11, the construing printing, which the TEI already carries. English "do thou allow". Nothing changes. (Not a `[sic:]`: the
  second printing is read and construes, unlike 1085B, where it was clipped.)
- Worn sorts, TEI sound: p566 *diffesentiae*; p567 lemma *eôdem* (a mark over the o); p568 1122D *possessie*.

### Sense, as printed (no marker)
- **0023 ⟦s3⟧** *Omnis quippe res aut substantia eaedem sunt*: singular *omnis res* with plural *eaedem sunt* (both as printed); "For indeed all
  things whatever are the same either in substance …" (number slip, Pattern 9).
- **0023 ⟦s5⟧** *sed simile idem est, differentia vero diversum* "but the like is the same, and difference the diverse"; ⟦s6⟧ *eademque intelligentia*
  "and the same intelligence" (ORCHESTRATOR RULING).
- **0023 ⟦s8⟧, ⟦s12⟧** *differentiae … generum divisibiles* "divisive of genera" (stint 2's row: the technical dividing difference "divisive");
  *constitutivae* "constitutive". ⟦s10⟧ *si … intelligentur* (future, as printed) "shall be understood"; *fides … aptabitur* "assurance will be fitted".
- **0023 ⟦s13⟧** *quia contrariae veluti differentiae comparantur* "because contrary ones are compared as it were as differences".
- **0023 ⟦s14⟧–⟦s16⟧** the tutelage example: *pupilli … agunt* "wards … live"; *renuente tutore* "the tutor refusing"; *exsolvere* "pay off", *solvere*
  "pay"; ⟦s15⟧ *illae … continentur* "the former are kept" (kept apart from ⟦s14⟧ *tenebantur* "were held"); *illorum tutelae certus annorum numerus
  terminum facit* "of the latter a certain number of years makes the end of their tutelage" (*terminus* here the limit in time, not the logical
  "term": §0 split by sense, as stint 11's word-ending). ⟦s16⟧ *cum sit aliquis mulieribus, et si non firmus, … delectus*: *aliquis* agrees with
  the noun *delectus* "discernment" (4th declension), "while there is in women some discernment, even if not firm"; *suae rei administrandae*,
  *familiaris rei* "of administering his own estate", "the household estate" (*res* of property "estate", new row); *utilitas* "utility" (0000).
- **0023 ⟦p2⟧ ⟦s2⟧** lemma *eodem autem genere dicuntur, quibus propositis occurrunt, tanquam e regione quadam contraria*: "and those are said to be of
  the same genus to which, when they are proposed, contraries run to meet as if from some opposite quarter" (*e regione* as stint 4's "from opposite
  quarters"); *ut celeritati tarditas, non debilitas* "as to swiftness slowness, not weakness".
- **0023 ⟦p2⟧ ⟦s4⟧–⟦s5⟧** *privantia licet appellemus Latine* "which we may call privative in Latin"; *Praepositio enim* in *privat verbum ea vi …* "For
  the preposition *in* deprives the word of that force …"; the roman *in* inside the italic lemma kept roman.
- **0023 ⟦p2⟧ ⟦s8⟧** *tantum intelligatur … contrariis omnibus contraria non convenire* "let it only be understood … that to all contraries contraries do
  not fit": the scope as printed (the dative *contrariis omnibus*, the negative with the infinitive); not "not all". *convenire* "fit" (0022).
- **0024 ⟦p1⟧ ⟦s1⟧** *Divisio, differentiae loco, nunc de contrariis tractat* "The division, in the place of difference, now handles contraries":
  *Divisio* (Cicero's division of the places) the subject as printed; *loco* literal; *tractare* "handle" (stint 3).
- **0024 ⟦s2⟧** *uti rerum ordo clarius colliquescat* "that the order of things may become clearer" (*colliquescere*, to melt, of becoming plain);
  *re quidem* "in the thing indeed". [1119C] after *interpretatione*: "in the interpretation of names [1119C]".
- **0024 ⟦s6⟧** *dominus, servus* "master, slave" (stint 5 *servi* "slaves"); *est dies, non est dies* "it is day, it is not day".
- **0024 ⟦s8⟧, ⟦s9⟧** *rubeus*, *rubrum*: both "red" (English cannot tell them apart; as *conticescere / conticere*, stint 9). *medius … color*
  "the middle of these"; ⟦s9⟧ *in horum medietate* "in the middle of these" (*medietas* "middle", stint 2).
- **0024 ⟦s12⟧** *Quod autem sit corpus quod neque sursum neque deorsum feratur, nihil poterit inveniri* "But that there should be a body which is borne
  neither upward nor downward, nothing can be found" (both negatives carried).
- **0024 ⟦s15⟧** *quoniam horum contrariorum alterum semper subjecto inesse est*: *inesse est* (no *necesse*) printed, our p567, = TEI; rendered as
  printed, "the one is always to be in the subject". *non omne quod videri potest, aut videt, aut caecum est*: passive *videri* printed (our p567
  clear, = TEI), where the argument wants what is apt to see; rendered as printed, "not everything which can be seen either sees or is blind". A
  real word, the sentence asserts nothing false, so no `[cj:]`. **For the blind read.** *nondum processit in luce* "has not yet come forth in light"
  (ablative as printed).
- **0024 ⟦s17⟧** *ex habitus absentia colliguntur* draws a conclusion → "are inferred" (§0 ruling). *privatoria* "privatives"; Boethius's *privatoria*
  and Cicero's *privantia* are both "privative(s)" in English (7781 *privantia* "privative"; 7771 *privatorius* "privative"); likewise ⟦s31⟧
  *privatoriis syllabis* and *privantibus syllabis*, "privative syllables" both. Logged; English cannot keep them apart without coining.
  *simul esse* "be simultaneous" (stint 6 *simul* "simultaneous").
- **0024 ⟦s21⟧** *contraria vero et privatoria et relationes … invenitur [ *an.* inveniuntur?]*: the singular verb printed with Migne's bracketed query
  (Pattern 19, his apparatus, not ours); the English keeps the singular so that the bracket has something to answer: "is found [perhaps: are
  found?]" (stint 4's "[perhaps: to be]" form). *in est* (TEI) is *inest* on the plate (pending patch).
- **0024 ⟦s22⟧** *neque verum, neque mendacium* "neither the true nor a lie" (*mendacium* kept apart from *falsitas* "falsity"); *orationes sunt*
  "are speeches" (*oratio* "speech", §0).
- **0024 ⟦s24⟧** *ad aliquid* "towards something" (stint 4's row); *signentur* "are signed" (stint 7 *signare*); *quos edidimus libris* "the books which
  we have set out" (stint 10 *edere* "set out"); *in collatione* "in collation" (stint 11 *collatio*); ⟦s23⟧ *in comparatione* "in comparison" (§0).
- **0024 ⟦s25⟧** *e contrario aientibus constituta* "established as contrary to affirming things".
- **0024 ⟦s31⟧** *ut ea ( in ) praepositio* "as that (*in*) preposition" (the parenthesis and italic *in* as printed); *semper fere* "almost always";
  *apposita* "set beside" (stint 7), *praeposita* "put before"; *confirmat* "confirms" (0022); *finitur* "is bounded"; *efferri* "are brought out";
  *cum … tum* "both … and".
- **0024 ⟦s32⟧** *ex qua privationes arbitrantur existere* "from which they judge privations to arise" (no expressed subject; "they" the minimum).
- **0024 ⟦s35⟧** *Id tantumdem est tanquam si diceret* "This is just as much as if he said" (stint 4's equivalence idiom, not the ruled *hoc esse A
  quod B*); *reciprocantia* "reciprocating"; *septimo casu*, *secundum septimum casum* "in the seventh case", "according to the seventh case" (the
  grammarians' name for the ablative; literal, no note); *duplum simplo duplum est* "the double is double to the single"; *pauca ad multa, et
  magnum ad parvum* "few towards many, and great towards small" (*ad* "towards", the *ad aliquid* row).
- **0024 ⟦s37⟧** *fieri non potest quin ei filius sit* "it cannot come about but that he has a son" (*non … quin* carried).
- **0024 ⟦s38⟧** *haec … affirmatio illam perimit negationem* "this affirmation destroys that negation"; *cur … constituerit mirandum est* "why he has
  established these to be negating is to be wondered at".
- **0024 ⟦s39⟧** [1122B] stands between two printed sentences inside one stamp (*nox non est. [1122B] Atque …*); kept there.
- **0024 ⟦p2⟧** lemma: *ex edicto* "by the edict"; *secundum eas tabulas possessionem dari* "that possession is given according to those tablets"
  (stint 5); *cui testamenti factio nulla esset* "who had no testamentary capacity" (the standard English term of Roman law; new row);
  *conjecturales causas quae versantur in judiciis* "conjectural cases which turn about in trials" (*causa* forensic "case", *judicium* forensic
  "trial", *versari* "turn about", all §0/stint 7); *formula* "formula" (§0).
- **0024 ⟦p2⟧ ⟦s4⟧–⟦s5⟧** *nihil hoc ad jus* "this is nothing to right" (*jus* alone "right", stint 10's row, literal). *Ad Ciceronem inquiebat Gallus
  noster, si quis …* "To Cicero, our Gallus used to say, if anyone had referred …" (the elliptical answer, as printed; Boethius explains it at 0025
  ⟦s8⟧). *artis institutae* "of the art established"; *patiare* thou (§1); *ne si … putaris, nimium te amare videar* "lest, if thou thinkest …, I seem
  to love thee too much".
- **0024 ⟦p2⟧ ⟦s7⟧–⟦s8⟧** the signs: *apparatus* "preparations"; *colloquia* "conversations" (7775 *colloquium*); *locus* "place" (here the physical
  place, the same English as the topical "place", as the Latin); *constitutum convivium* "an appointed banquet"; *pedum crepitus* "the noise of
  feet"; *strepitus hominum* "the din of men"; *corporum umbrae* "the shadows of bodies"; *pallor* (stint 4), *rubor* "blushing", *titubatio*
  "faltering"; *signa conturbationis et conscientiae* "signs of disturbance and of conscience"; *restinctus ignis* "a fire put out"; *gladius
  cruentus* "a bloody sword"; *suspicionem facti* "suspicion of the fact" (*factum* "fact" throughout, as *de facto* "about the fact", stint 10).
- **0025 ⟦s1⟧** [1122D] falls after *Si secundum*; placed "If, according to [1122D] the tablets …". *pueri* "boys" (stint 5).
- **0025 ⟦s2⟧, ⟦s6⟧** ⟦s2⟧ *argumentatione colligitur* draws a conclusion → "is inferred by argumentation" (§0 ruling). ⟦s6⟧ *multa … quae unicuique
  adjuncta rei variorum eventu temporum colliguntur*: literal gathering (things accumulating around a fact), "are gathered by the event of various
  times", logged (§0 *colligere* rule). ⟦s6⟧ *qui vel fuerit, vel sit, vel futurum sit* taken as the adverb *qui* "how" (no masculine antecedent;
  *id factum* is the subject); "how it either was, or is, or will be". Logged.
- **0025 ⟦s3⟧** *Approbatur* "it is approved" (0012 *approbare* "approve").
- **0025 ⟦s4⟧** *circa rem fere quae quaeritur inveniantur* "they are found, for the most part, around the thing which is asked".
- **0025 ⟦s7⟧** *communio* "communion" (kept apart from *communitas* "community", stint 9); *rhetorica facultas* "the rhetorical faculty"; *peritus juris*
  "one skilled in law" (§0).
- **0025 ⟦s9⟧** *In quo Tullius facere ad Trebatium locum miscuit dicens*: printed so in both printings (our p569 at 600 dpi; w2 p555), = TEI. *facere ad*
  taken in its sense "to bear upon, to be relevant to"; rendered as printed, "In which Tullius mixed in the place, to bear upon Trebatius, saying". The
  sentence is obscure: the context (Cicero's half-joking apology to Trebatius) would read more easily with a word for a jest, but no witness offers
  one, so nothing is conjectured and no `[cj:]` is fired. **For the blind read.** *consultorum juris* "of those learned in law" (new row, kept apart
  from *jurisconsultus* "jurisconsult" and *jurisperitus* "one skilled in law"); *patiere* "thou wilt allow" (§1); *tuae tantum gratiae videatur
  addictus* "it seem devoted only to thy favour" (third person as printed, against *conscripsero*; "it", the book). **Polarity:** *qui non modo
  jurisconsultis, sed ne philosophis quidem praeter oratores non patet*: the printed *non* with *patet* goes with *praeter oratores* ("lies open to
  none but orators"); a word-for-word English ("not even to philosophers … does not lie open") would read as an affirmative, so the English sets
  the clause in the order that keeps every negative and the sense: "which does not lie open, apart from orators, not only to jurisconsults, but not
  even to philosophers". All three negatives carried; no `[cj:]` (the English does not flip the sense: tier ruling (2)). For the blind read.
- **0025 ⟦s11⟧** *colloquia fieri enim potuit ut amaverit*: no point after *colloquia* (both = TEI); "conversations, for it could come about that he loved".
- **0025 ⟦s13⟧** *arguatur* "is argued" (0022 "argue"); *atque horum omnium ante rem … exempla sunt* "and of all these there are examples before the
  thing …" (literal).
- **0025 ⟦s14⟧** *haec cum ipsis … inspecta, eisdem tamen intelliguntur adjuncta* "these, inspected together with the very things …, are yet
  understood as adjoined to them".
- **0025 ⟦s15⟧** *ut tutius notitiam submoventibus tenebris committeretur* "so that it might be committed more safely, the darkness removing notice"
  (*notitia* "notice", stint 9).
- **0025 ⟦s17⟧** *et semper ante rem, cum re, et post rem, … intelligendum est* impersonal, "and always before the thing, with the thing, and after the
  thing is to be understood …" (singular as printed).
- **0025 ⟦s19⟧** *Omnia quippe simul sunt* "For all are simultaneous" (*simul*); *statim* "at once" (stint 7), kept apart.
- **0025 ⟦s21⟧** *secundum principalitatem naturae* "according to the principality of a nature" (new row; literal, keeping the link with *principalis /
  principaliter* "principal / principally"); *secum simul aliquid trahentis* "drawing something along with itself simultaneously".
- **0025 ⟦s22⟧** *coepere vocabulum* "have taken up the word".
- **0025 ⟦p2⟧** lemma *conjuncta* "the things conjoined" (§0/stint 4), [1124B] after it; *repugnantia* "incompatibles", *repugnat* "is incompatible"
  (§0); *cohaeret* "coheres".

### Glossary additions (stint 12; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *differentiae substantiales / inseparabiles / mobiles; constitutivae / divisibiles* | substantial / inseparable / movable differences; constitutive / divisive | 1118B–C (stint 2 *divisibilis* "divisive") |
| *distare* | to stand apart | 1118B (stint 9 *distant* "stand apart") |
| *tutela perpetua; tutoris auctoritas; renuente tutore; pupillus; persona* | perpetual tutelage; the authority of a tutor (stint 5); the tutor refusing; ward (stint 11); person | 1118C–D |
| *solvere; exsolvere; debitum* | to pay; to pay off; debt / what is owed | 1118D |
| *res (of property); res familiaris; utilitas; delectus* | estate; the household estate; utility (0000); discernment | 1119A |
| *contrarium; contrarietas; opposita (ἀντικείμενα); privatio et habitus; relativa; contradictoria; contradictio* | contrary; contrariety (stint 4); opposites (Greek kept); privation and habit; relatives; contradictories; contradiction | 1119A–1120C (7781/7784/7771) |
| *adversa; privantia (στερητικά); privatoria; negantia (ἀποφατικά); aientia; quae cum aliquo conferuntur; in comparatione; in collatione* | adverse; privative (Greek kept); privative; negating (Greek kept); affirming; those which are brought together with something; in comparison; in collation | 1119A–1121D (7781 "adverse; privative; relative; negating"; stint 4 *conferre* "bring together") |
| *mediata / immediata; medium; medietas* | mediate / immediate; middle; middle (stint 2) | 1119C–1120A |
| *celeritas; tarditas; debilitas; firma valetudo; motus* | swiftness; slowness; weakness; firm health; motion | 1119A, 1121A |
| *sapientia; stultitia; bonitas; malitia; dignitas; indignitas; humanitas; inhumanitas* | wisdom; folly; goodness; malice (stint 9); dignity; indignity; humanity (stint 10); inhumanity | 1119A–B |
| *duplum; simplum; dimidium; multa / pauca; longum / breve; majus / minus* | the double; the single; the half; many / few; long / short; greater / lesser | 1119B, 1120C |
| *visus; caecitas; videns; caecus; catuli; infans* | sight; blindness; seeing; blind; whelps; infant | 1119C–1120B |
| *gravitas; levitas; sursum / deorsum ferri; rubeus / rubrum; pallidus* | heaviness; lightness; to be borne upward / downward; red (both); pale | 1119C–D |
| *abscessus; absentia* | departure; absence | 1120B |
| *mendacium; falsitas; veritas* | a lie; falsity; truth | 1120C–D |
| *reciprocantia; conversio; septimus casus; genitivus; accusativus* | reciprocating; conversion; the seventh case; the genitive; the accusative | 1121D |
| *perimere; aversari; consectari* | to destroy; to turn away from; to pursue | 1121D, 1122A |
| *syllaba; praepositio; praeponere; apponere; demere* | syllable; preposition; to put before; to set beside (stint 7); to take away | 1119A, 1121B–C |
| *Peripatetici* | the Peripatetics | 1121C |
| *testamenti factio* | testamentary capacity | 1122B lemma (standard English of Roman law) |
| *causae conjecturales; quaestio facti; factum* | conjectural cases; question of fact; fact | 1122B, 1123A–B (stint 10 *de facto* "about the fact") |
| *apparatus; colloquium; constitutum convivium; pedum crepitus; strepitus; umbra corporis; rubor; titubatio; conturbatio; conscientia; restinctus / exstinctus ignis; gladius cruentus; facinus; adulter; cubiculum* | preparation; conversation (7775); an appointed banquet; the noise of feet; din; shadow of a body; blushing; faltering; disturbance; conscience; a fire put out / extinguished; a bloody sword; crime; adulterer; bedchamber | 1122C, 1123C–D |
| *Gallus; Trebatius* | Gallus; Trebatius | 1122B, 1123B |
| *consulti juris; jurisconsultus; peritus juris* | those learned in law; jurisconsult (§0); one skilled in law (§0) | 1123B |
| *communio* | communion | 1123A (kept apart from *communitas* "community", stint 9) |
| *principalitas (naturae)* | principality (of nature) | 1124A |
| *simul; statim* | simultaneous / at once (adv. "simultaneously"); at once | 1120B, 1123D (stint 6, stint 7) |

**placitum sites:** none in 0023–0025 (none in the work, §0; no *placet* either).

### Polarity read (own, stint 12)
Every *non / nec / neque / nisi / ne / nullus / nihil / nemo / nondum / nunquam / minime / nequeunt / quin* (and *sine*, *praeter*) in 0023–0025
checked against the English: 0023 ⟦s7⟧ *non substantiales … neque constantes*; ⟦s14⟧ *sine … minime* "by no means"; ⟦s15⟧ *Non sicut … sine … nisi
… non poterit*; ⟦s16⟧ *non perpetua … nullum … et si non firmus*; ⟦p2⟧ lemma ⟦s2⟧ *non debilitas*; ⟦s5⟧ *si in praepositio non fuisset*; ⟦s7⟧ *illud
non est*; ⟦s8⟧ *contraria non convenire* (scope noted above). 0024 ⟦s8⟧ *non necesse*; ⟦s9⟧ *Neque … aut … aut*; ⟦s10⟧ *nihil medium … nihil est
medium*; ⟦s12⟧ *neque … neque … nihil*; ⟦s14⟧ *medium non habent*; ⟦s15⟧ *non habent … non semper … non omne … nondum … neque … nondum … neque …
nondum*; ⟦s16⟧ *nequeunt … nec … nec*; ⟦s17⟧ *non quod … neque … neque … neque … non poterit … nequeunt … neque … sine … nec … non sit*; ⟦s18⟧ *non
referuntur*; ⟦s19⟧ *Nemo*; ⟦s21⟧ *neque … neque*; ⟦s22⟧ *neque … neque … nulla … non est*; ⟦s23⟧ *non tam … quam*; ⟦s25⟧ *illud non est*; ⟦s27⟧ *neque
… opponenda*; ⟦s28⟧ *nec quidquam … nisi*; ⟦s31⟧ *non haberet*; ⟦s32⟧ *non erit … sed … non habet*; ⟦s36⟧ *non est … non est*; ⟦s37⟧ *fieri non potest
quin* "it cannot come about but that"; ⟦s38⟧ *non potuit*; ⟦s39⟧ *non possunt … non esse … non est … non est … nequeunt … non est*; ⟦p2⟧ lemma ⟦s1⟧
*nulla*; ⟦s4⟧ *nihil hoc ad jus*; ⟦s5⟧ *nullum … ne si nihil nisi*; ⟦s6⟧ *non modo non … sed ne … quidem*. 0025 ⟦s1⟧, ⟦s3⟧ *nunquam* (*non debere …
nunquam*); ⟦s4⟧ *neque … necesse*; ⟦s7⟧ *neque … ulla … non etiam*; ⟦s8⟧ *nihil ad nos*; ⟦s9⟧ *nihil … nullam … ne si … nihil praeter … non modo … sed ne
… quidem praeter … non patet* (flagged above); ⟦s17⟧ *neque ita*; ⟦s19⟧ *nec*; ⟦s21⟧ *non secundum … sed*; ⟦p2⟧ ⟦s1⟧ *non semper*; ⟦s5⟧ *nunquam*. All
carried; no litotes resolved.

### Owed to stint 13
- **Page split at the boundary:** p569 right column below the 1124B lemma (*Expedito adjunctorum loco, nunc de antecedentibus …* to the foot, chunk
  0026) is NOT collated; stint 13 collates it (p569 foot already viewed: no notes; corner 1124 read).
- For the blind read: 0024 ⟦s15⟧ *non omne quod videri potest* (passive as printed); 0025 ⟦s9⟧ *facere ad Trebatium locum miscuit* (obscure, as printed)
  and its *non modo … sed ne … quidem praeter oratores non patet* (word order of the English, polarity); 0023 ⟦p2⟧ ⟦s8⟧ *contrariis omnibus contraria non
  convenire* (scope); 0023 ⟦p2⟧ ⟦s7⟧ the verbless *ea ἀποφατικὰ Graeci* (Migne's asterisk note); 0024 ⟦s21⟧ "is found [perhaps: are found?]"; 0025 ⟦s6⟧
  *qui* "how".

## Stint 13 (chunks 0026–0027, 1124B–1130C, 2,453 Latin words; p569 right column below 1124B–p572 upper section collated word by word)

### Collation result
p569 right column below the lemma *… ut cohaerere nunquam possit.* (1124B, owed from stint 12: *Expedito adjunctorum loco …* to the foot),
pp. 570 and 571 whole, and p572's upper section (1129A–C left, 1130A–C right) down to the full-width head, read at 300 dpi against the chunk
text (600 dpi at 1124D and 1130C), corners first (1123/1124, 1125/1126, 1127/1128, 1129/1130; running heads AN. MANL. SEV. BOETII / IN TOPICA
CICERONIS COMMENTARIA. LIB IV., LIB. V. on p572). Column marks A–D all where the TEI anchors them. No figures. **No foot notes on any of the
four pages** (each foot viewed whole; p572 signature PATROL. LXIV. / 36; p572's foot belongs to the lower section, chunk 0028, and is empty).
Three TEI faults → PENDING patches (below); two plate defects → `[sic:]`; one real-word reversal → `[cj:]`; otherwise the TEI is the plate word
for word. Every variant and defect site re-read on the second printing (w2 p555 = 1123/1124, p556 = 1125/1126, p557 = 1127/1128, p558 =
1129/1130; map (col − 13)/2 holds).
**p572 and the book head.** Upper section: 1129A–C left (*sitio id esse subjectum dicit … tractari non va-*) and 1130A–C right (*leat, nisi
eorum aliquem … quinto caetera redditurus.*); double rule; full-width **LIBER QUINTUS.**; lower section 1129C–D left (*De omnibus quidem
hypotheticis syllogismis, Patrici …*) and 1130C–D right. Stint 1's descent 1130C→1129 is the plate's reading order (the TEI's [1129C] in 0026
⟦s92⟧ and the repeated band [1129C] at 0028's start are the same band, upper and lower section). Chunk 0027's ⟦p1⟧ ⟦s1⟧ `[1129]` is the empty
anchor paragraph of the head, kept empty in the English (0007, 0013, 0020 precedent); head `## BOOK FIVE.`
Setting: chunk 0026 is ONE printed paragraph, roman, indented (*Expedito*), 1124B–1130C, 99 sentences (stint 1's 2,450-word paragraph);
no lemma inside it. Cicero's definition of the civil law (1128B–C) and the syllogism examples are ROMAN on the plate and roman in the English.
No Greek on these pages (*hypothesin* 1129B is set in Latin letters, roman: "hypothesis").

### PENDING TEI patches (stint 13; the English renders the plate / the construing printing; no marker)
- **1124D** (0026 ⟦s13⟧) *id quod praecedit si id quod comitatur* → *et*. Our p569 prints *et* (600 dpi: a round *e* and a crossed *t*, no
  dot), w2 p555 prints *et*; the TEI's *si* is the digitization's. English "and that which accompanies". Proposed patch:
  `{"col":"1124D","find":"quod praecedit si id quod comitatur","replace":"quod praecedit et id quod comitatur"}`.
- **1124D** (0026 ⟦s13⟧) *sed eo distant quod antecedentium* → *distant, quod*. Both printings print the comma (our p569, w2 p555 *distant,quod*);
  the TEI drops it. English has it ("they stand apart in this, that"). Proposed patch:
  `{"col":"1124D","find":"sed eo distant quod antecedentium","replace":"sed eo distant, quod antecedentium"}`.
- **1130C** (0026 ⟦s99⟧) *quoniam dil gentius explananda est* → *diligentius*. Our p572 (600 dpi) sets *dil*, a low point, *gentius*: the *i* has
  dropped (a damaged sort, not a word division); w2 p558 prints *diligentius*. E11 (the first printing is a non-word here; the construing
  printing; no `[sic:]`; stint 9's 1100A *neri* precedent). English "more diligently". Proposed patch:
  `{"col":"1130C","find":"quoniam dil gentius explananda","replace":"quoniam diligentius explananda"}`.

### Markers
- **1125C, 0026 ⟦s23⟧ `[sic: *Repugantia*]`.** *Repugantia sunt ita*: our p570 prints *Repugantia* (300 dpi, clear; the *n* not set), w2 p556
  the same (*Repugantia sunt ita:*), = TEI. A non-word in both printings, so `[sic:]` with the sense beside it: "Incompatibles [sic:
  *Repugantia*] are thus" (Pattern 7 amended; 7a⁗: the subject is supplied in plain words beside the marker, nothing governed is lost). Not a
  line-break artefact: mid-line in both settings.
- **1126D, 0026 ⟦s48⟧ `[sic: *perititiam*]`.** *quae hujus quam maxime rei perititiam profitetur*: our p570 prints *perititiam* (syllable *ti*
  set twice, mid-line), w2 p556 the same (mid-line in a different setting), = TEI. A non-word in both printings (§0 *peritia* "skill"):
  "which professes skill [sic: *perititiam*] in this matter" (stint 7's *relatiotionem*, stint 8's *sigillalatim* precedent; nothing governed lost).
- **1127C, 0026 ⟦s59⟧ `[cj: *speciem*; read *species*, "species precedes genus"]`.** *Nam genus semper speciem sequitur, speciem genus
  praecedit, contraria simul esse non possunt*: *speciem* in both printings (our p571, w2 p557), = TEI. A real word (accusative) that makes
  *genus* the subject of *praecedit*, so the faithful English, "genus precedes species", contradicts the clause before it in the same sentence
  (genus always FOLLOWS species) and the scheme the objection rests on (s52 *animal sequitur quidem hominem*; the consequent ~ genus, the
  antecedent ~ species, answered in ⟦s60⟧ *non omne consequens genus est, nec omnis … antecedens* [species]). *species* (nominative) gives the
  sense. Faithful English kept, gloss beside it (Pattern 18; tier ruling (1) on printed reversals). For the blind read.

### Printing differences and plate marks (E11; no marker, no patch)
- **1126A 0026 ⟦s35⟧** ours *nisi a conditione copulentur* (= TEI), w2 p556 *nisi conditione,copulentur*. **1126D ⟦s50⟧** ours *Neque enim
  ambulationem* (= TEI), w2 *Neque etiam*. Ours construes each time; nothing changes.
- Worn and overinked sorts (p570 right column, p571 heavily inked in places) all legible; TEI sound at each.

### Sense, as printed (no marker)
- **⟦s2⟧** *Qui locus sit unus in tria velut membra divisus est* "Which place, though it is one, has been divided into three, as it were,
  members" (concessive *sit*).
- **⟦s3⟧** *totus conditionalis appellandus videtur* "it seems that the whole should be called conditional"; *conditionalis* "conditional"
  (7781/7788 row).
- **⟦s6⟧** the colon after *consequatur* as printed. *antecedens / consequens / repugnans* "antecedent / consequent / incompatible" (§0).
- **⟦s9⟧** *consentanea … dissidentia* "things agreeing … things disagreeing" (stint 4 *dissidentia* "disagreeing things"; new row
  *consentaneus*). The vocabulary of agreement is kept apart throughout: *consentire* "agree", *consensus* "agreement", *dissentire*
  "dissent", *dissensus* "dissent" (noun), *dissidere* "disagree", *discordare* "be in discord", *concordia* "concord".
- **⟦s13⟧** *id quod praecedit et id quod comitatur* (after the pending patch) "that which precedes and that which accompanies"; *ratio* here
  "reason" (the faculty, §0 split), *intelligentiae ratio* "the reason of the intelligence"; *intelligentia* "intelligence" (ORCHESTRATOR RULING)
  throughout 0026.
- **⟦s14⟧** *perspicere* "perceive"; *spectet* "regard"; *comprehendit* "grasps" (stint 8). *dissensus vero in repugnantibus dissimilitudo*
  (verbless member) "but the dissent in incompatibles is unlikeness" (the copula from the parallel member only).
- **⟦s15⟧** *Marcus Tullius* printed in full here (elsewhere *M. Tullius*): each as printed.
- **⟦s16⟧, ⟦s20⟧, ⟦s43⟧, ⟦s82⟧** *ratio* "account" (the reasoning or way of a thing, §0 split): *secundum propositam rationem* "according to the
  account proposed"; *Quae ratio non valde videtur idonea* "Which account does not seem very suitable"; *quadam … ratione* "by a certain
  account"; *Alia … ratio est* "there is another account".
- **⟦s20⟧** the stamp covers two printed sentences (*accommodaretur. [1125C] Conditionalis*); kept in one stamp, the anchor between them.
- **⟦s20⟧–⟦s31⟧** the light examples: *lucet* "it shines" (literal *lucere*), *lux est* "there is light", *lux non est* "there is not light" (the
  *non* kept beside *est*, as the argument turns on *lucem non esse*); *diem esse* "that it is day". ⚑ *levis / levitas* (⟦s63⟧–⟦s66⟧, fire)
  "light / lightness" (stint 12's *levitas* row): English cannot keep *lux* and *levis* apart by the word alone; "there is light" (*lux*) vs
  "it is light" (*levis est*) keeps them apart by the construction. Logged.
- **⟦s22⟧** *Nam si rebus consequentibus negatio interponatur, … hoc modo: Si dies est, lux est.* The example given is the consequent one, and
  the incompatible follows in ⟦s23⟧; as printed.
- **⟦s26⟧** *Consequens vero noctis, lucem non esse, quare …* (no verb for the first member) "But the consequent of night, that there is not
  light, wherefore that it is day and that there is not light is incompatible": nothing supplied; commas as printed.
- **⟦s27⟧** *Argumentum vero est, hanc repugnantiam in conditione consistere, quia …* "And there is an argument that this incompatibility
  consists in the condition, because …" (*argumentum* "argument", §0). *deficiat* "fail" (also ⟦s50⟧). *sententias* "meanings" (stint 2's
  logical *sententia*, throughout 0026).
- **⟦s29⟧** *superiorum quidem, ita sententia copulatur* the printed comma kept ("of the former indeed, the meaning is so coupled"); *si dies
  est lux est* printed without a comma, kept.
- **⟦s30⟧** *effecta est una* "has been effected as one" (*efficere* "effect", stint 4).
- **⟦s35⟧** *quoniam duae sunt ex illis quoque propositionibus quae sunt, dies est, lux non est: una esse non poterit …*: no point after *duae
  sunt* in either printing (our p570, w2 p556), so the *ex illis* phrase can go either back with *duae sunt* or forward with *una esse non
  poterit*; the English keeps the printed points and the ambiguity ("since they are two out of those propositions also which are, it is
  day, there is not light: one will not be able to be"). The anchor [1126B] falls inside *non [1126B] poterit*: "will not [1126B] be able".
  *adjunctio* "adjunction" (new row); *reducantur* "are led back" (stint 3). For the blind read.
- **⟦s36⟧, ⟦s41⟧** *a semet invicem repugnat ac dissidet* "is incompatible with and disagrees from the other in turn"; ⟦s41⟧ "is incompatible
  and disagrees".
- **⟦s37⟧** *antecedere* "antecede" kept apart from *praecedere* "precede" throughout (both printed, often side by side: ⟦s51⟧ *Praecedentia*
  "preceding things", ⟦s97⟧ *neque sequi, neque antecedere*); *connexae partem contrariam tenet* "holds the part contrary to the connected".
- **⟦s38⟧** *Contrariae vero differentiae sub eodem genere poni solent* "But contrary differences are wont to be placed under the same genus"
  (construes; not stint 7's 1088A *Contrariae vero* case).
- **⟦s39⟧** *jure conditionalis vocetur* "is rightly called conditional" (adverbial *jure*, stint 9); *divisis partibus* "its parts having been
  divided".
- **⟦s40⟧** *Connexaeque namque propositionis* both *-que* and *namque* printed: "For of the connected proposition, too, …" (the *-que*
  rendered "too"). Logged.
- **⟦s45⟧** *si uno posito aliud inferatur* "if, one thing being posited, another is brought in" (*inferre* "bring in", stint 4, kept apart
  from *colligere* "infer"); *nisi id jus conditionis efficiat* "unless the right of the condition effect it" (*id* object; *jus* "right").
- **⟦s48⟧** *quid vel quamque rem consequitur* "either what follows each thing" (*quamque* = *quamcunque*); *hunc esse locum totum
  dialecticorum* "that this place is wholly the dialecticians'" (the 1124A lemma's *locus dialecticorum proprius*).
- **⟦s49⟧** *prodere* "set forth" (as ⟦s5⟧ *prodenda* "to be set forth"); *denuntiare* "announce"; *adimplere* "fill up"; *pedum strepitus* "the
  noise of feet" (stint 12). ⟦s50⟧ *ut sit pedum strepitus auctor est* "is the author that there be a noise of feet"; *strepere* "make a
  noise"; *praeter* "apart from" (stint 11).
- **⟦s52⟧–⟦s53⟧, ⟦s79⟧, ⟦s86⟧, ⟦s93⟧** *si homo est, animal est* "if it is a man, it is an animal", *omnis homo animal est* "every man is an
  animal" (0011's wording); *Repugnat vero mortuo* "And it is incompatible with dead".
- **⟦s55⟧** *quomodolibet modo in temporibus sint, nihil refert* "it makes no difference in what manner you please they are in times".
- **⟦s56⟧** *priora saepe temporibus comitantur* "prior things often accompany in times" (literal; no object).
- **⟦s57⟧** *inconnexa* "unconnected" (new row, against *connexa* "connected").
- **⟦s60⟧** *nec omnis species antecedens*: *omnis* can agree with *antecedens* (common gender) as well as with *species*; taken in the parallel
  of *non omne consequens genus est* (subject first), "nor every antecedent a species". Real words, construe; no `[cj:]`. Logged.
- **⟦s62⟧–⟦s63⟧** *assumere / assumptio* "assume / assumption" (7787/7788 rows); *approbare* "approve" (stint 12); *atqui ignis est* "but it is
  fire" (7787 *atqui* "but"). ⟦s63⟧ *sed neutrum neutri est genus aut species* "but neither is genus or species to the other".
- **⟦s64⟧, ⟦s66⟧** the conclusions as printed: "therefore it is light", "therefore it is not fire" (the plate's comma after *monstratur*
  kept).
- **⟦s67⟧** *Vides* generic → thou (§1).
- **⟦s68⟧** the anchor [1128A] falls inside *ex genere [1128A] argumentum*; placed "from the genus [1128A]". *aptari* "be fitted" (stint 12).
- **⟦s70⟧** the Fabia case (stint 5): *uxori Fabiae* "to his wife Fabia"; *materfamilias* "mother of the family"; *ab in manus conventione*
  "from the coming into the hands" (stint 6 row); *a legati jure sejungimus* "we disjoin … from the right of the legacy"; *derivamus* "we draw
  off" (*derivare*, new row; literal leading-off of a stream).
- **⟦s71⟧** *interius dispiciendum* "to need examining more inwardly" (*interius* "more inward", stint 11; *dispicere* "examine", new row);
  *supervacaneus* "superfluous".
- **⟦s72⟧** *ad id quod praecedit, quod sequitur igitur* printed so in both printings (our p571, w2 p557), = TEI: a compressed formula (to the
  antecedent assumed, the consequent follows); no verb, rendered as printed, "to that which precedes, that which follows therefore". *ducitur*
  "is drawn" vs *tractum* "taken" (⟦s95⟧ *trahitur* "is taken"): *ducere* keeps "draw" (the work's *argumentum ducitur*); *trahere* "take".
  For the blind read.
- **⟦s73⟧** *si neque censu, neque caeteris, non est liber, at censu vel caeteris, est igitur liber: at non est liber; neque censu igitur, neque
  caeteris manumissus est*: the enumeration argument as printed (the second step affirms the antecedent's opposite; the third denies the
  consequent). Every negative carried; the logic is Boethius's. For the blind read (polarity-adjacent; nothing missing on the plate).
- **⟦s75⟧** *ut a diffinitione fiat sic* "as, from definition, it comes about thus" (no subject; nothing supplied).
- **⟦s77⟧** *Stichus* the stock slave name, kept.
- **⟦s80⟧, ⟦s82⟧–⟦s83⟧** *si peperit, cum viro concubuit* "if she has given birth, she has lain with a man" (stint 5 *concubuisse* "lain"); *quae
  peperit, cum viro concubuit* "she who has given birth, has lain with a man" (the printed comma kept).
- **⟦s81⟧** *ipsum peperisse, id esse quod cum viro concumbere … hominem id esse quod animal sit*: each has an EXPRESSED subject (*ipsum
  peperisse*, *hominem*) with *id … quod* as predicate, so NOT the ruled *hoc esse A quod B* (where *id* is the subject): rendered "that to have
  given birth itself is that which to lie with a man is, … that a man is that which is an animal". **⟦s83⟧** *praedicativa propositio id esse
  subjectum dicit, quod fuerit praedicatum* IS the ruled idiom: subject-first, "says that what has been the predicate is the subject". For the
  blind read.
- **⟦s84⟧** *Conditionalis vero id ponit, ut si id quod antecedens fuerit necessario comitetur quod subsequitur* "But the conditional posits this,
  that, if that which is antecedent has been, that which follows after necessarily accompanies it" (*fuerit* the verb of the *si* clause;
  *it* the minimum English needs for *comitetur*).
- **⟦s86⟧** the second *cum vero, si homo est, animal est* has no verb of saying; "when it is said" supplied from the first member of the same
  sentence (stint 5 precedent).
- **⟦s87⟧, ⟦s90⟧** *antecessio et consecutio* "antecedence and consequence" (*antecessio* new row; *consecutio* "consequence", stint 5, which
  also renders the abstract *consequentia*: the collision is the work's since stint 5). *potestas* "power". [1129B] inside *caetera [1129B]
  argumenta*: "the other [1129B] arguments".
- **⟦s89⟧** *per hypothesin* (Latin letters, roman) "through hypothesis" (§0); *promatur* "is brought forth" (stint 9).
- **⟦s92⟧** [1129C] inside *ipsa [1129C] quidem*: "the things themselves [1129C] indeed".
- **⟦s93⟧** *tractari non valeat* "did not avail to be handled" (*valere* "avail", stint 6; *tractare* "handle", stint 3); [1130A] after the
  column-turn *va-|leat*, placed after "otherwise," as the Latin. *praediximus* "we have named before". *corvus … niger* "a raven … black".
- **⟦s95⟧–⟦s96⟧** the places' differences: *a nota* "from the mark", *ab interpretatione* "from interpretation", *a continenti* "from the
  containing" (stint 2), *discrepat* "is at variance" (stint 4), *ab eo quod a se longe diversa sunt* (singular *eo quod* with a plural verb, as
  printed) "from what are far diverse from one another", *ab his qui efficiendi vim habent* (masculine *qui*, Pattern 9) "from those which have
  the force of effecting", *vim alterius efficientiae* "the force of another's effecting" (*efficientia* new row, kept on the *efficere* stem),
  *a vicinitate naturae* "from the neighbourhood of nature" (stint 7), *a relatione* "from relation", *ad aequalem vel inaequalem
  quantitatem* "towards equal or unequal quantity" (*ad* "towards", the *ad aliquid* row). The plate's comma after *inveniri* kept.
- **⟦s97⟧** *modis omnibus* "in all modes" (stint 11); *quae in conditione consistere dubium non est* "which, there is no doubt, consist in the
  condition".
- **⟦s98⟧** *expeditis* "disentangled" (stint 4); *proprietatem loci* "the property of the place" (stint 8); *ut in transcursu potuit* "as he
  could in passing"; *adjungit* "adds".
- **⟦s99⟧** *Quae Topicorum pars, quoniam diligentius explananda est, finem quarto volumini faciam, quinto caetera redditurus* (after the pending
  patch): the relative *Quae … pars* has no verb of its own (only the *quoniam* clause's *explananda est*); rendered as printed, "Which part of the
  *Topics*, since it is to be explained more diligently, I shall make an end to the fourth volume, being about to render the rest in the
  fifth" (*Topics* italic as the title, §0; *volumen* "volume", stint 6).

### Glossary additions (stint 13; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *conditio; conditionalis (locus, propositio, syllogismus)* | condition; conditional | 1124B (7781/7788 rows) |
| *propositio connexa; connexus; inconnexus; disjunctus* | connected proposition; connected; unconnected; disjoined | 1125D–1127B (7788 *connexus* "connected") |
| *praedicativus; categoricus; per hypothesin* | predicative; categorical; through hypothesis | 1128C–1129B (7781/7788) |
| *assumere; assumptio; atqui* | to assume; assumption; but | 1127C–D (7787/7788) |
| *antecedere; praecedere; praecedentia; subsequi; comitari* | to antecede; to precede; preceding things; to follow after; to accompany | 1124C–1130B |
| *antecessio; consecutio* | antecedence; consequence (stint 5) | 1129A |
| *consentaneus; consentire; consensus; dissentire; dissensus; dissidere; dissidentia; discordare; concordia* | agreeing; to agree; agreement; to dissent; dissent; to disagree; disagreeing things (stint 4); to be in discord; concord | 1124C–1126C |
| *perspicere; spectare; dispicere* | to perceive; to regard; to examine | 1125A, 1128A |
| *adjunctio (conditionis)* | adjunction (of a condition) | 1126B |
| *lucet; lux; levis; levitas* | it shines; light; light (in weight); lightness (stint 12) | 1125C, 1127D (see Sense) |
| *prodere; denuntiare; adimplere; strepere* | to set forth; to announce; to fill up; to make a noise | 1124C, 1126D |
| *supervacaneus* | superfluous | 1128B |
| *derivare (legatum ad speciem)* | to draw off (the legacy to the species) | 1128A |
| *efficientia* | effecting | 1130B (kept on the *efficere* stem) |
| *corvus; niger; mortuus* | raven; black; dead | 1127B, 1130A |
| *Stichus; Fabia* | Stichus; Fabia | 1128C, 1128A |

**placitum sites:** none in 0026–0027 (none in the work, §0; no *placet* either).

### Polarity read (own, stint 13)
Every *non / nec / neque / nisi / nullus / nihil / nemo / nunquam / neutrum* (and *sine*, *praeter*, *negatio*) in 0026–0027 checked against the
English: 0026 ⟦s7⟧ *esse non possit*; ⟦s13⟧ *nullus ignorat*; ⟦s14⟧ *Neque … nisi … nec … nisi … nemo … nisi*; ⟦s17⟧ *non eodem modo*; ⟦s18⟧ *non
qualitatis … sed*; ⟦s19⟧ *sine se … sine se … non possunt … non videtur … ulla* "there does not seem to be any"; ⟦s20⟧ *non valde … nec explicat*;
⟦s22⟧ *negatio*; ⟦s23⟧ *lux non est … lucem non esse*; ⟦s25⟧ *lux non est*; ⟦s26⟧ *lucem non esse … non esse lucem*; ⟦s27⟧ *nulla … lux non est …
nec quidquam … nec repugnant*; ⟦s28⟧ *nulla … lux non est, nulla*; ⟦s31⟧ *lux non est*; ⟦s32⟧ *Negatum*; ⟦s35⟧ *non potest nisi … non potest … lux
non est … non poterit, nisi*; ⟦s37⟧ *non possunt*; ⟦s39⟧ *non est dubium quin*; ⟦s43⟧ *Nec … turbet* "Nor let … trouble"; ⟦s44⟧ *lux non est*; ⟦s45⟧
*non potest nisi*; ⟦s48⟧ *nullius … nisi … tantum*; ⟦s49⟧ *non vero … non potest*; ⟦s50⟧ *Neque … nec vero … nullus … non mutato … praeter … non
semper*; ⟦s51⟧ *nunquam*; ⟦s53⟧ *mortuum non est*; ⟦s55⟧ *nihil refert*; ⟦s57⟧ *non possunt, nec … nihil … necessitatis*; ⟦s58⟧ *nihil … differre*;
⟦s59⟧ *non possunt* (the `[cj:]` is not a negative; it is a reversal of subject and object); ⟦s60⟧ *non omne … nec omnis*; ⟦s61⟧ *non ipsa … sed*;
⟦s62⟧ *etiamsi non*; ⟦s63⟧ *etiamsi … non sit … neutrum neutri*; ⟦s65⟧ *non est levis*; ⟦s66⟧ *non est … ignis*; ⟦s68⟧ *non quasi … sed*; ⟦s69⟧ *non
recedit*; ⟦s70⟧ *non convenit*; ⟦s71⟧ *non recedant*; ⟦s73⟧ *non est utile … non est … utilis … neque … neque … non est liber … non est liber; neque …
neque*; ⟦s77⟧ *neque ×3 … non est … neque ×3 … non est*; ⟦s80⟧ *Non … omnis*; ⟦s81⟧ *Nemo*; ⟦s86⟧ *non id … sed*; ⟦s91⟧ *ac non locus*; ⟦s93⟧ *non
valeat, nisi*; ⟦s94⟧ *nec … nec … nec ullum*; ⟦s96⟧ *non potest*; ⟦s97⟧ *non modo … neque … neque … verum etiam … non possunt … dubium non est*.
0027: none. All carried; no litotes resolved. ⟦s73⟧ flagged above (logic as printed).

### Owed to stint 14
- **Page split at the boundary:** p572 below the LIBER QUINTUS head (lower section: left 1129C–D *De omnibus quidem hypotheticis syllogismis,
  Patrici …* and right 1130C–D *… enim omnem vim propositionis …*, chunk 0028) is NOT collated; stint 14 collates it (p572 foot already viewed:
  no notes; signature PATROL. LXIV. / 36).
- For the blind read: 0026 ⟦s59⟧ (`[cj:]` *speciem*); ⟦s35⟧ *duae sunt ex illis … : una esse non poterit* (points as printed, ambiguous scope);
  ⟦s60⟧ *nec omnis species antecedens* (taken "nor every antecedent a species"); ⟦s72⟧ *ad id quod praecedit, quod sequitur igitur* (verbless
  formula); ⟦s73⟧ the enumeration argument (logic as printed); ⟦s81⟧ / ⟦s83⟧ the *id esse quod* forms (⟦s81⟧ not the ruled idiom, ⟦s83⟧ the ruled
  idiom); ⟦s84⟧ *si id quod antecedens fuerit*; ⟦s99⟧ verbless *Quae … pars*.

## Stint 14 (chunks 0028–0029, 1129C–1137B, 3,131 Latin words; p572 lower section–p576 left column to 1137B collated word by word)

### Collation result
p572 below the full-width LIBER QUINTUS head (owed from stint 13: left 1129C–D *De omnibus quidem hypotheticis syllogismis …*, right
1130C–D), pp. 573, 574, 575 whole, and p576 left column down to the end of the lemma *… legata igitur numerata pecunia est.* (1137B), read at
300 dpi against the chunk text (600 dpi at 1130D, 1131B and the Greek), corners first (1129/1130, 1131/1132, 1133/1134, 1135/1136, 1137/1138;
our p574 left corner prints a worn 3 that reads like 1135, the right corner sits at the trimmed edge; w2 p560 reads 1133/1134 clean; running
heads LIB. V.). Column marks A–D all where the TEI anchors them. No figures. **No foot notes on any of the five pages** (each foot viewed
whole). Five TEI faults → PENDING patches (below); two `[cj:]`; otherwise the TEI is the plate word for word. Every variant and defect site
re-read on the second printing (w2 p558 = 1129/1130, p559 = 1131/1132, p560 = 1133/1134, p561 = 1135/1136, p562 = 1137/1138; map (col − 13)/2
holds).
**Greek** (C1 rule, 600 dpi): 1134A ὑπεραποφαντική (breathing and accent on υ, acute on the final η; w2 p560 the same) = TEI; no patch. Kept in
Greek.
Setting: chunk 0028 is ONE printed paragraph, roman, indented (*De omnibus*), 1129C–1137A, 115 sentences (stint 1's 3,030-word paragraph);
no lemma inside it. The Virgil line 1134A *Nec non Ausonii Troja gens missa coloni* is ITALIC on the plate and italic in the English. Chunk
0029 is Cicero's lemma *Cum tripartito igitur … numerata pecunia est.* (1137A–B), italic, indented, its own paragraph: kept wholly italic.

### PENDING TEI patches (stint 14; the English renders the plate / the construing printing; no marker)
- **1130D** (0028 ⟦s14⟧) *si e verbo autem nulla est propositio* → *sine*. Our p572 sets *si*, two dots where the minims of the *n* stand, *e* (a
  broken sort, 600 dpi); w2 p558 prints *sine verbo*. E11 (stint 13's 1130C *dil gentius* precedent). English "without a verb". Proposed
  patch: `{"col":"1130D","find":"si e verbo autem nulla","replace":"sine verbo autem nulla"}`.
- **1130D** (0028 ⟦s14⟧) *aut non esse d catur* → *dicatur*. Our p572 *dica-|tur* (worn *i*), w2 p558 *dicatur*; the TEI's gap is the
  digitization's. English "is said". Proposed patch: `{"col":"1130D","find":"aut non esse d catur","replace":"aut non esse dicatur"}`.
- **1131B** (0028 ⟦s28⟧) *al ae ex duabus affirmativis* → *aliae*. Our p573 prints *al æ* (the *i* dropped), = TEI; w2 p559 *aliae*. E11.
  English "some". Proposed patch: `{"col":"1131B","find":"fiunt, al ae ex duabus","replace":"fiunt, aliae ex duabus"}`.
- **1132D** (0028 ⟦s50⟧) *probatio praedecente propositione* → *praecedente*. Both printings print *præcedente* (our p573, w2 p559); the TEI's
  *praedecente* is a non-word of the digitization. English "the preceding proposition". Proposed patch:
  `{"col":"1132D","find":"probatio praedecente propositione","replace":"probatio praecedente propositione"}`.
- **1134B** (0028 ⟦s79⟧) *subsequens, u id quod praecesserat* → *ut*. Our p574 prints *u* (the *t* dropped), = TEI; w2 p560 *ut id quod*. E11.
  English "so that". Proposed patch: `{"col":"1134B","find":"subsequens, u id quod","replace":"subsequens, ut id quod"}`.

### Markers
- **1131D, 0028 ⟦s34⟧ `[cj: *nox non est*; read *nox est*, "it is night"]`.** *sive priori auferatur, ut sit ita, si dies est, nox non est,
  repugnantem fieri propositionem necesse est*: both printings (our p573, w2 p559), = TEI. Taking the negation away from the prior part of *si
  dies non est, nox est* (⟦s32⟧–⟦s33⟧) gives *si dies est, nox est*, which is incompatible; the printed *nox non est* is the sound conditional
  (day excludes night) and the sentence calls it incompatible. Boethius's own restatement settles it: ⟦s87⟧ *si a priori parte negatio
  subtrahatur, fiet repugnans, hoc modo: si dies est, nox est*, and ⟦s106⟧ *non si dies est, nox est*. A printed reversal (tier ruling (1));
  faithful English kept, gloss beside it (Pattern 18). For the blind read.
- **1135C, 0028 ⟦s98⟧ `[cj: *is*; read *si*, "if"]`.** *in qua is assumatur esse diem, noctem non esse consequitur*: both printings (our p575, w2
  p561), = TEI. *is* "he" is a real word with no construction (no masculine antecedent; the passive *assumatur* wants an impersonal *si*
  clause), and the sense is the conditional of every parallel step (⟦s103⟧–⟦s113⟧ *assumitur … ut*; ⟦s92⟧ *sed dies est, nox igitur non est*). A
  transposition of the two letters; faithful English "in which he is assumed that it is day" kept, gloss beside it (stint 1's 1041D and stint
  11's 1113A *si*/*sit* treatment).

### Printing differences and plate marks (E11; no marker, no patch)
- **1131A ⟦s19⟧** ours *aliae quidem … aliae vero* (= TEI), w2 p559 *alia … alia*. **1134A ⟦s75⟧** ours *Nec non* (two words, = TEI), w2 p560
  *Necnon*. Ours construes each time; nothing changes.
- **1131B ⟦s22⟧** *His si conjunctis interveniat*: ours worn at the word's end (could be read *conjunctio*); w2 p559 clear *conjunctis*; = TEI.
  Not a variant (see Sense).
- Worn sorts, TEI sound: p573 *d cativæ* (1131A, praedicativae), *negatior.em*; p574 *nox* for *non* (1133C, worn n), *quıd* (1135B).

### Sense, as printed (no marker)
- **⟦s1⟧** *Patrici rhetorum peritissime* "Patricius, most skilled of rhetoricians" (§1 thou for the address; *rhetor* "rhetorician", §0);
  *digessimus* "we have set things out in order" (stint 8 *digerere*); *de eorum principaliter institutione* "principally on their
  instruction" (7781/7788 *institutio* "instruction"; Boethius's *De hypotheticis syllogismis*, 7788); *cui resolvendi illa vacuum tempus est*
  "who has free time for resolving them".
- **⟦s2⟧** *rite praelibata* "duly foretasted"; *contextio* "contexture" (stint 2).
- **⟦s8⟧, ⟦s13⟧–⟦s15⟧** the parts of a simple proposition: *nomen et verbum* "name and verb" (§0 *nomen* "name"); *incompositam propositionem* "an
  uncompounded proposition" (kept apart from *simplex* "simple" and *compositus* "composite"); *dies vernus est* "it is a spring day"; *dies
  serenus est* "the day is clear". Where Boethius cites single words of an example as terms (*dies … serenus … est verbum*; *transire in Africam
  … utile … Romanis*), the English sets them in quotation marks ("day", "clear", "is"), as stint 3's "not at all" and stint 8's "unfolds";
  whole example propositions run on without quotation marks (§1). *dies est* "it is day" throughout (0026), so ⟦s14⟧'s analysis reads ""day" is
  subjected, "is" … predicated" over "it is day"; the English cannot do better without abandoning the work's rendering of the example.
- **⟦s14⟧** *sine verbo* (pending patch) "without a verb": the plate's broken *n*, not a negation; the English is the sense both printings
  carry.
- **⟦s19⟧** *copulativa conjunctione nectuntur* "are bound by a copulative conjunction"; *et dies est, et lux est* "both it is day, and there is
  light" (*et … et*; likewise ⟦s95⟧ ff. *non et … et* "not both … and").
- **⟦s20⟧** *ad consequentiam conditionesque ducuntur* "are drawn to consequence and conditions" (*consequentia* "consequence", §0; the new
  *consecutio* ruling does not touch it).
- **⟦s22⟧** *His si conjunctis interveniat, faciet, si homo est, animal est*: no expressed subject for *interveniat* and *faciet* (the
  *conjunctio* of ⟦s20⟧ and ⟦s23⟧ is meant); rendered "If it intervenes between these, conjoined, it will make, if it is a man, it is an animal",
  "it" the minimum English needs (stint 13 ⟦s84⟧ precedent). Whether the first *si* is the conditional or the cited conjunction itself is
  open; the English keeps it as the conditional. For the blind read.
- **⟦s21⟧, ⟦s37⟧** *Age enim* "For come"; ⟦s23⟧ *Vides* generic → thou (§1).
- **⟦s26⟧–⟦s36⟧** the example propositions: *lux est* "there is light", *lux non est* "there is not light" (0026), *lucet* "it shines" (0026;
  ⟦s63⟧ ff.), *nox est* "it is night", *vigilat* "he is awake", *stertit* "he snores", *homo / animal est* "it is a man / an animal" (0026's
  wording). *negativum adverbium* "the negative adverb"; *dematur* "is taken away" (stint 12 *demere*); *detrahatur* "is drawn off";
  *subtrahatur* "is withdrawn"; *auferatur* "is taken away" in ⟦s32⟧–⟦s34⟧ (with *negatio*), "is removed" from ⟦s70⟧ on (with a part of the
  proposition); see glossary.
- **⟦s31⟧** *haec connexio est ex duabus proposita negativis* "this connexion has been proposed out of two negatives" (*est … proposita*,
  perfect passive). The example ⟦s29⟧–⟦s32⟧ offers first is the sound base proposition and then the incompatible, as printed.
- **⟦s36⟧** *et vis quaestionis includitur et argumenti* "both the force of the question is included and that of the argument".
- **⟦s37⟧** *idque approbandum sit* "and let this be to be approved" (*approbare* "approve", stint 12; *approbatio* "approval", ⟦s46⟧, ⟦s49⟧).
- **⟦s38⟧** *quaestionis est* "is the question's".
- **⟦s42⟧** *partem alteram quaestionis* "the one part of the question" (stint 2 ⟦s105⟧ *altera*); *dubitabilis / indubitabilis* "doubtable /
  undoubtable" (stint 2); *in veritate patentibus* "lying plain in truth".
- **⟦s45⟧** *capient fidem* "will take assurance" (§0 *fides*).
- **⟦s47⟧** *quinquepartitus (ut Cicero etiam in Rhetoricis auctor est)*: the parenthesis as printed; *Rhetoricis* lower in rank than a title
  on the plate (roman, capital) but the book is meant: "in the *Rhetorics*" (§0 practice for books); *auctor est* "is the author" (stint 13).
  *quinquepartitus / tripartitus / quadripartitus* "five-part / three-part / four-part" (7788).
- **⟦s50⟧** *praecedente* (pending patch).
- **⟦s53⟧** *Dies est praecedit, annectitur lux est.* "It is day precedes, there is light is annexed." The examples stand as subjects,
  without quotation marks (§1); obscure in English only as the Latin is.
- **⟦s55⟧** *jure antecedens vocatur … jure subsequens dicitur* "is rightly called antecedent … is rightly called subsequent" (adverbial *jure*,
  stint 9). *subsequens* "subsequent" kept apart from *consequens* "consequent" and from the verb *subsequi* "follow after" (stint 13).
- **⟦s57⟧** *atque insuper denegata* "and this being besides denied utterly" (7788 *denegare* "deny utterly"; *negare* "deny", ⟦s70⟧;
  *abnuere* "refuse", ⟦s86⟧, 7788).
- **⟦s60⟧** *hypotheticae conclusiones* "hypothetical conclusions"; *in Topicis* "in the *Topics*".
- **⟦s61⟧, ⟦s70⟧** *prolatum* "proffered" (stint 2 *prolatio*); ⟦s70⟧ *contrario modo atque in propositione prolatum est* "in the contrary manner
  to that in which it is proffered in the proposition"; *non mox sequitur* "it does not straightway follow"; *potest enim non esse dies, et
  tamen lucere* "for it can be not day, and yet shine" (the *non* kept with *esse*, as the Latin); *non tollitur* "is not done away with" (see
  glossary: *tollere*).
- **⟦s63⟧** *si igitur lucere monstremus, assumamus, necesse est diem esse* "if then we would show that it shines, it is necessary that we
  assume that it is day" (the asyndetic *assumamus, necesse est* rendered as one clause; nothing supplied).
- **⟦s66⟧** *Inveniuntur tamen in quibus …* "Yet there are found some in which …" ("some" the minimum English needs).
- **⟦s68⟧** *aequi sunt termini* "are equal terms"; *risibile* "risible" (stint 6).
- **⟦s74⟧–⟦s75⟧** *ὑπεραποφαντική* Greek kept; *superabnegativa* "superabnegative" (new row; no Tier C precedent: the Latin calque rendered
  by its own elements, *super-ab-negativus*). *non si dies est, lux non est* "not if it is day, there is not light" (no colon after "not":
  the plate sets none). ⟦s75⟧ *ut non est dies* as printed (a single negation offered as the instance; nothing adjusted).
- **⟦s75⟧** the Virgil line *Nec non Ausonii Troja gens missa coloni* (italic) "*Nor not the Ausonian settlers, the race sent from Troy*": the
  two negatives are the point of the citation, so *nec non* is rendered word for word ("Nor not"), not by the idiom "and also". Translated
  from the Latin as printed (brief: no English Virgil).
- **⟦s77⟧** *in eo modo qui sit ab antecedentibus* "in that mode which is from antecedents" (*sit* printed, both printings).
- **⟦s80⟧** *adversum quippe est ac repugnat* "for it is adverse and incompatible" (*adversus* "adverse", stint 4).
- **⟦s81⟧** *rata positio est* "the position is fixed" (7788 *ratus* "fixed"; stint 2's 1055B *ratus* "ratified" is of a conjunction in law-like
  sense; here the logical term, 7788's word). *revocatur* "is called back".
- **⟦s82⟧** *et sit consimilis affirmationi* "and is quite like the affirmation" (*sit* printed, both printings; the subjunctive has no English
  exponent here); *geminata negatio* "a doubled negation".
- **⟦s83⟧** *argumenta … jungatur*: singular *jungatur* (the proposition understood) as printed, "whether it is joined by …".
- **⟦s86⟧** *haec nihilominus abnuatur* "let this none the less be refused" (*abnuere*, 7788).
- **⟦s90⟧** *praecepto … exemplo* "by precept … by example"; *procreatur* "is procreated" (stint 6 *procreare*).
- **⟦s95⟧** *et disjunctiva propositione detracta* "and the disjunctive proposition being drawn off": as printed (the disjunctive conjunction is
  meant, ⟦s97⟧); nothing adjusted. *additaque conjunctiva* "and a conjunctive added".
- **⟦s97⟧** *Ex hac igitur propositione sublata, aut conjunctione, quae erat disjunctiva adjecimus, et quae copulativa est, praeposuimusque
  negationem*: the commas as printed (both printings) do not mark the construction. Construed with *aut* and *et* as the cited conjunctions
  (the operation ⟦s95⟧ describes): "the conjunction *or*, which was disjunctive, having been removed, we added *and*, which is copulative, and
  put the negation before". The cited words are set in English italics (*or*, *and*), as 7788's cited *aut*. For the blind read.
- **⟦s100⟧** *aegritudinem vel salutem* "sickness or health".
- **⟦s102⟧** *apposuimus* "we have set beside" (stint 7 *apponere*); *M. Tullii sententiam* "M. Tullius's meaning" (stint 2's logical
  *sententia*).
- **⟦s103⟧** *Ut … cuncta quae diximus breviter colligantur*: summing up, literal gathering, "may be gathered briefly", logged (§0 *colligere*
  rule).
- **⟦s105⟧** *quod prius est* "what is prior"; *sic ut in propositione est enuntiatum* "just as it has been enunciated in the proposition".
- **⟦s106⟧** one long sentence, the four further third-mode cases, as printed; each example checked step by step against its description
  (all four sound as printed).
- **⟦s108⟧** *Nam non sicut in propositione conditionali quia negata repugnantia partium fit vera, prior pars ponitur, …, ita eam reddit
  assumptio* "For not as, in the conditional proposition, since it becomes true when the incompatibility of the parts has been denied, the
  prior part is posited, whether affirmatively or negatively, so does the assumption render it": the *quia* clause has no expressed subject
  (the proposition); rendered as printed. ⟦s109⟧ the stamp covers two printed sentences ([1136D] between them); kept.
- **⟦s113⟧** *Sextus modus cum …* (no verb) "The sixth mode, when …", nothing supplied; *medietate carentibus* "lacking a middle" (stint 2
  *medietas*).
- **⟦s115⟧** *His … ita praedictis* "These things having been thus said beforehand".
- **0029 (lemma)** *Cum tripartito … distribuatur locus hic in consecutionem, antecessionem, repugnantiam* "Since, then, this place is
  distributed in three, into sequel, antecedence, incompatibility" (ORCHESTRATOR RULING: *consecutio* "sequel"; *antecessio* "antecedence",
  stint 13; *repugnantia* "incompatibility", §0). *reperiendi argumenti locus est simplex, tractandi triplex* "the place of finding the argument
  is simple, of handling it threefold" (*reperire* "find", kept apart from *invenire* "discover", §0; *tractare* "handle", stint 3). *quid
  interest* "what difference does it make"; *sumpseris*, *concludas* thou (§1). *pecunia numerata* "counted money", *pecunia signata* "stamped
  money", *argentum* "silver", *legare* "bequeath" (stint 5). The three model arguments as printed, every negative carried; the third is
  Cicero's *Non et … et non …* "Not both … and … not …". The anchor [1137B] falls inside *non est numerata pecunia [1137B] argentum*: "counted
  money is not [1137B] silver".

### Glossary additions (stint 14; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *syllogismus hypotheticus / conditionalis / praedicativus; propositio praedicativa; enuntiatio conditionalis* | hypothetical / conditional / predicative syllogism; predicative proposition; conditional enunciation | 1129C–1131A (7788) |
| *propositio simplex / composita / incomposita* | simple / composite / uncompounded proposition | 1129D |
| *nomen; verbum; subjectum; praedicatum; subjicere; adjungere* | name; verb; subject; predicate; to subject; to adjoin | 1129D–1130D (§0, stint 2) |
| *connexio; connexus; annectere; disjunctio; disjunctivus; disjunctus* | connexion; connected; to annex; disjunction; disjunctive; disjoined | 1131B (7788; stint 13 *connexus*, *disjunctus*) |
| *conjunctio copulativa; conjunctivus; copulare; nectere; jungere; conjungere* | copulative conjunction; conjunctive; to couple; to bind; to join; to conjoin | 1131A, 1135C (7788) |
| *negativum adverbium; negatio media; geminata negatio* | the negative adverb; a middle negation; a doubled negation | 1131C–1134C |
| *negare; denegare; abnuere; denegatio* | to deny; to deny utterly; to refuse; denial | 1133A–1136C (7788) |
| *demere; detrahere; subtrahere; auferre; tollere* | to take away (stint 12); to draw off; to withdraw; to take away (of a negation) / to remove (of a part of the proposition); to do away with | 1131C–1137A. *tollere* departs from 7788's "take away" because *demere* already holds "take away" in this work (stint 12); one occurrence (1133D) |
| *ponere; positio; ratus; interimere; perimere; evertere; astruere; confirmare* | to posit; position; fixed (7788); to destroy; to destroy (stint 12); to overturn; to establish (§0); to confirm | 1133B–1136C |
| *praecedens; subsequens; antecedens; consequens* | preceding; subsequent; antecedent; consequent | 1132D–1133A (stint 13 *praecedere* "precede", *subsequi* "follow after") |
| *modus (of a syllogism); primus … septimus modus* | mode; the first … seventh mode | 1129D, 1133A (7788) |
| *assumere; assumptio; atqui; concludere; conclusio* | to assume; assumption; but; to conclude; conclusion | 1132B (7788, stint 13) |
| *probatio; approbatio; adjumenta approbationis* | proof; approval; the aids of approval | 1132B–D (stint 12 *approbare*) |
| *quinquepartitus; quadripartitus; tripartitus* | five-part; four-part; three-part | 1132C (7788) |
| *ὑπεραποφαντική; superabnegativus* | Greek kept; superabnegative | 1134A (new) |
| *aequi termini* | equal terms | 1133C |
| *Rhetorici (libri)* | the *Rhetorics* | 1132C |
| *consecutio; antecessio; repugnantia* | sequel (ORCHESTRATOR RULING); antecedence (stint 13); incompatibility (§0) | 1137A lemma |
| *reperire* | to find | 1137A lemma (kept apart from *invenire* "discover") |
| *pecunia numerata / signata; argentum* | counted / stamped money; silver | 1137A lemma (stint 5) |
| *vigilare; stertere; lucere; lux; nox; dies vernus / serenus* | to be awake; to snore; to shine (0026); light; night; a spring day / the day is clear | 1129D–1136C |
| *aegritudo; salus* | sickness; health | 1135D |
| *Ausonii coloni; Troja gens missa* | the Ausonian settlers; the race sent from Troy | 1134A (Virgil, italic) |

**placitum sites:** none in 0028–0029 (none in the work, §0; no *placet* either).

**consecutio sites (new ruling, binding from this stint):** 0029 ⟦s1⟧ *in consecutionem* "into sequel". None in 0028.

### Polarity read (own, stint 14)
Every *non / nec / neque / nisi / nullus / nihil / nil / ne … quidem / neutrum / sine* (and *negatio*, *denegare*, *abnuere*, *auferre*,
*interimere*) in 0028–0029 checked against the English, and every model proposition and conclusion of the seven modes checked against the
operation the sentence describes: 0028 ⟦s14⟧ *sine verbo* (pending patch) *… nulla … nisi … aut non esse … nulla*; ⟦s28⟧ the four connected
forms (*si lux non est, dies non est; lucem non esse, et diem non esse; si dies est, nox non est; si dies non est, nox est*); ⟦s29⟧–⟦s30⟧ *lux
non est*; ⟦s31⟧–⟦s32⟧ *si animal non est, homo non est … homo non est … si animal non est, homo est*; ⟦s32⟧ *si dies non est, nox est*; ⟦s34⟧ *si
dies non est, nox non est* (sound) and *si dies est, nox non est* (`[cj:]`, above); ⟦s35⟧–⟦s36⟧ *non stertit … si vigilat stertit*; ⟦s54⟧ *non est
… non possint, nullo modo*; ⟦s62⟧ *nullus omnino*; ⟦s64⟧ *non necesse … nulla … nulla … ne … quidem*; ⟦s69⟧ *non est … non esse universale*;
⟦s70⟧ *non lucere … non lucet … non esse diem … non tollitur … non est dies, non mox sequitur, non lucere … non esse dies*; ⟦s71⟧ *non lucet, non
est*; ⟦s72⟧–⟦s73⟧ *non potest*; ⟦s74⟧ *lux non est … non si … lux non est … fieri non potest ut lux non sit*; ⟦s75⟧ *non est dies … Nec non*
("Nor not"); ⟦s76⟧ *non si … lux non est*; ⟦s79⟧ *neutrum … neque … nec*; ⟦s80⟧ *non esse lucem*; ⟦s82⟧ *non esse lucem … non si … lux non est*;
⟦s85⟧ *si non est lux, dies non est … si non est lux, est dies … non si lux non est, dies est … lux non est … dies igitur non est*; ⟦s86⟧ *si dies
non est, nox est … nox non est … non si dies non est, nox non est … dies non est … nox igitur est*; ⟦s87⟧ *si dies non est, nox est … si dies
est, nox est … non si dies est, nox est … nox igitur non est*; ⟦s88⟧–⟦s89⟧ *si vigilat non stertit … si vigilat stertit … non si vigilat stertit
… non stertit igitur*; ⟦s92⟧ *nox igitur non est*; ⟦s93⟧ *non esse noctem*; ⟦s94⟧ *dies non est*; ⟦s95⟧, ⟦s98⟧, ⟦s99⟧, ⟦s113⟧, ⟦s114⟧ *non et …
et* "not both … and", *noctem non esse … non est igitur nox … dies non est, nox igitur est*; ⟦s100⟧ *medium non habet*; ⟦s102⟧ *non quod … sed*;
⟦s104⟧ *non est lux, non est igitur dies*; ⟦s105⟧ *non si dies est, lux non est*; ⟦s106⟧ *non esse lucem* and the four further cases (each sound
against its description); ⟦s108⟧ *Nam non sicut … ita*; ⟦s109⟧–⟦s110⟧ *negativa … affirmativa*; ⟦s111⟧ *nox igitur non est*; ⟦s112⟧ *non est
autem dies*. 0029 ⟦s2⟧ *Si numerata pecunia non est legata, non est numerata pecunia argentum*; ⟦s3⟧ *Non et legatum argentum est, et non legata
est numerata pecunia*. All carried; no litotes resolved. One printed reversal fired (⟦s34⟧, `[cj:]`).

### Owed to stint 15
- **Page split at the boundary:** p576 below the 1137B lemma (left column *Eum locum qui ex antecedentibus, consequentibus et repugnantibus
  esset …* to the foot, and the whole right column 1138, chunk 0030) is NOT collated; stint 15 collates it (p576 foot already viewed: no notes;
  corners 1137/1138 read).
- For the blind read: 0028 ⟦s34⟧ (`[cj:]` *nox non est*, polarity); ⟦s98⟧ (`[cj:]` *is*); ⟦s22⟧ *His si conjunctis interveniat* (no subject;
  "it"); ⟦s97⟧ the cited conjunctions *aut* / *et* (commas as printed); ⟦s75⟧ *ut non est dies* and "Nor not"; ⟦s53⟧ the verbless *Dies est
  praecedit, annectitur lux est*; ⟦s108⟧ *quia … fit vera*; ⟦s13⟧–⟦s15⟧ the quotation marks for cited single words (a convention question).

### Questions for the orchestrator
- Cited single words (⟦s13⟧–⟦s15⟧ "day", "clear", "is") put in quotation marks, whole example propositions left without (§1): confirm, or
  name the convention.
- *tollere* "do away with" (one site, 1133D) departs from 7788's "take away", because this work's *demere* holds "take away" (stint 12): confirm.

## Stint 15 (chunks 0030–0032, 1137B–1145B, 3,515 Latin words; p576 below 1137B–p580 left column to 1145B collated word by word)

### Collation result
p576 below the 1137B lemma (owed from stint 14: left column *Eum locum qui ex antecedentibus …* to the foot, and the whole right column 1138),
pp. 577, 578, 579 whole, and p580 left column down to *… videntur adjecti.* (1145B), read at 300 dpi against the chunk text (600 dpi at 1139B
and 1145A), corners first (1137/1138, 1139/1140, 1141/1142, 1143/1144, 1145/1146; running heads LIB. V. / AN. MANL. SEV. BOETII). Column marks
A–D all where the TEI anchors them (within the printed line every time). No figures. **No foot notes on any of the five pages** (each foot
viewed whole). No Greek in the range. Three TEI faults → PENDING patches (below); three `[cj:]`; otherwise the TEI is the plate word for word.
Every variant and defect site re-read on the second printing (w2 p562 = 1137/1138, p563 = 1139/1140, p564 = 1141/1142, p565 = 1143/1144,
p566 = 1145/1146; map (col − 13)/2 holds).
Setting: chunk 0030 is one printed paragraph, roman, indented (*Eum locum*), 1137B–1141B, ending *… dinumerat hoc modo:*; chunk 0031 is
Cicero's lemma *Appellant autem dialectici … ad hanc institutionem necessariae.* (1141B–1142A), italic, indented, its own paragraph: kept
wholly italic; chunk 0032 is one printed paragraph, roman, indented (*Etsi multipliciter*), 1142A–1145B. Cicero quoted inside the prose
(1138A–B *Nam quid interest … probes?*; 1142C *cum id quod annexum est negaris …*; 1144C–D *Reliqui … modi plures sunt*, *Deinde … addunt
conjunctionum negantiam*; 1145B *Ex his igitur … modis*) is ROMAN on the plate and roman in the English. The plate sets the cited conjunctions
*si* and *et* (1140C–D) in italic; the English puts them in quotation marks ("if", "and") under the ruling for cited single words.

### PENDING TEI patches (stint 15; the English renders the plate / the construing printing; no marker)
- **1139B** (0030 ⟦s23⟧) *deneganda est Dicam igitur* → *deneganda est. Dicam igitur*. Our p577 (600 dpi) sets a space and no point after
  *est* before the capital *Dicam* (= TEI); w2 p563 prints the point. E11 toward the construing printing (the capital opens a new sentence);
  the English has the stop ("it must be denied utterly. I shall say, then:"). Proposed patch:
  `{"col":"1139B","find":"deneganda est Dicam igitur","replace":"deneganda est. Dicam igitur"}`.
- **1141C** (0031 ⟦s1⟧, lemma) *conclusionem argumenti, [1141C] menti, in qua* → *conclusionem argumenti, [1141C] in qua*. Both printings
  print *argu-|menti, in qua* (one word across the line break: our p578, w2 p564); the TEI carries the word whole AND the second line's
  *menti,* again (a doubled syllable of the digitization, the hyphen-break class). The anchor stays where it is (the gutter C stands on the line
  *menti, in qua cum primum assumpseris*). English renders the plate, "that conclusion of the argument, [1141C] in which". Proposed patch:
  `{"col":"1141C","find":"argumenti,\n<pb n=\"1141C\"/>\nmenti, in qua","replace":"argumenti,\n<pb n=\"1141C\"/>\nin qua"}` (unique in the TEI).
- **1145A** (0032 ⟦s47⟧) *non consequitur. ut sit nigrum* → *non consequitur ut sit nigrum*. Neither printing prints a point after
  *consequitur* (our p580 at 600 dpi, w2 p566); the TEI's point is the digitization's. English "it does not follow that it is black". Proposed
  patch: `{"col":"1145A","find":"non consequitur. ut sit nigrum","replace":"non consequitur ut sit nigrum"}`.

### Markers
- **1141D, 0031 ⟦s8⟧ (lemma) `[cj: *hoc autem non, igitur illud*; read *hoc autem, non igitur illud*, "but this, therefore not that"]`.**
  Cicero's lemma gives the fourth mode as *aut hoc, aut illud, hoc autem non, igitur illud*: both printings (our p578, w2 p564), = TEI. The
  words are in the fourth mode's order; the comma stands after *non*, which makes the line read as the FIFTH mode (but this not, therefore
  that), the mode the lemma gives next (⟦s9⟧ *non autem hoc, illud igitur*) and calls the later of the two (⟦s10⟧ *prior quartus, posterior
  quintus*). Boethius's own quotation settles it: 1144C (0032 ⟦s37⟧) *aut hoc, aut illud, hoc autem, non igitur illud, qui est quartus
  modus*, and his day/night instance *Dies autem est, non igitur nox est*. A printed reversal of a mode (tier ruling (1); E13: the author's own
  text settles it); faithful English "but this not, therefore that" kept, gloss beside it. The marker stands outside the lemma's italic run
  (the run closed and reopened around it). For the blind read.
- **1140C, 0030 ⟦s42⟧ `[cj: *casualem*; read *causalem*, "causal"]`.** *Sed nos idcirco casualem conjunctionem apposuimus eam quae est si*:
  both printings (our p577, w2 p563), = TEI. *casualis* is a real word ("of case", the grammarians' term for what belongs to the cases of a
  noun), and "the casual conjunction" tells the English reader that *si* is accidental; the grammarians' class of *si* is the causal
  conjunctions (*causales: si, etsi, …*), one transposed letter away. Faithful English kept, gloss beside it. For the blind read (the conjecture
  rests on the grammatical tradition, not on this work's own text).
- **1140D, 0030 ⟦s44⟧ `[cj: *sit*; read *si*, "if"]`.** *Connexum vero nulla aeque ut sit conjunctio posset ostendere, quanquam idem efficiat
  et copulativa conjunctio*: both printings (our p577, w2 p563), = TEI. *ut sit* "as it is" is a real verb with no construction here; the
  sentence compares *si* (named in ⟦s42⟧) with *et*, the copulative, and the plate itself sets the two cited conjunctions in italic while
  *sit* is roman. Faithful English "could show the connected equally as it is" kept, gloss beside it (stint 1's 1041D and stint 11's 1113A
  *si*/*sit* treatment, here the other way).

### Printing differences and plate marks (E11; no marker, no patch)
- **1141D lemma** w2 p564 *rethoribus*, ours *rhetoribus* (= TEI). Ours construes; nothing changes.
- Worn sorts, TEI sound: p576 *consecut one*, *posili* (positi), *p cunia*; p577 *manero* (manere), *pecuni a'*, *Qĥoniam* (Quoniam); p578 *ex c u-*
  (contrariis, line end); p579 *metu t* (metuit); p580 *posuci it* (posuerit, in chunk 0033's range).

### Sense, as printed (no marker)
- **0030 ⟦s1⟧** *intellectum quidem ejus considerationemque … unam esse* "its understanding indeed and its consideration … is one" (§0
  *intellectus* "understanding"); *per argumentationis tractationem* "through the handling of the argumentation" (*tractatio* new row, on the
  *tractare* "handle" stem, stint 3); *tripartito dividi* "is divided in three" (0029 *tripartito* "in three").
- **0030 ⟦s3⟧** *exercitata intelligentia* "the intelligence, first exercised" (ORCHESTRATOR RULING *intelligentia* "intelligence"; likewise
  ⟦s20⟧ *apertioris intelligentiae causa* "for the sake of a more open intelligence"); *sine magno negotio* "without great business" (§0
  *negotium*). [1137C] falls inside *primo statim auditu [1137C] comprehendantur*: placed after "hearing".
- **0030 ⟦s4⟧, ⟦s10⟧** *inferatur*, *intulimus* "may be brought in", "we have brought in" (stint 4 *inferre* "bring in"; kept apart from
  *colligere* "infer"). *rata propositio* "this proposition be fixed" (stint 14 *ratus* "fixed"). *antecedit* "antecedes" / *praecedit*
  "precedes" kept apart (stint 13).
- **0030 ⟦s7⟧** the second-mode demonstration with its commas as printed (Pattern 8): "I shall say, but he is not an animal, it follows that he
  is not even a man, but that is plainly false, …". *ne esse hominem quidem* "that he is not even a man".
- **0030 ⟦s9⟧** *repugnat enim esse hominem et animal non esse* "for to be a man and not to be an animal is incompatible" (singular verb kept);
  *conversus est* "has been converted".
- **0030 ⟦s10⟧** *repugnantiam denegantes eorum quae sibi sunt consequentia* "denying utterly the incompatibility of those things which are
  consequent to one another" (*consequentia* here the neuter plural participle, not the abstract "consequence").
- **0030 ⟦s12⟧** *loci in consecutione, antecessione et repugnantia positi* "of the place placed in sequel, antecedence and incompatibility"
  (ORCHESTRATOR RULING *consecutio* "sequel"); *reperiendi … argumenti simplicem esse intellectum, tractandi autem triplicem* "the
  understanding is indeed simple for finding the argument, but for handling it threefold" (0029's lemma wording). Cicero's sentence after
  *adjecit:* roman, unquoted, as the plate; *cum tibi sumpseris* thou (§1).
- **0030 ⟦s13⟧** *eadem sententia in conclusione colligitur* "the same meaning is inferred in the conclusion" (*colligere* draws a
  conclusion → "infer", §0; *sententia* logical "meaning", stint 2).
- **0030 ⟦s14⟧** *tali ratione contexitur* "is woven together by such a method" (§0 *ratio* "method"); *totius argumentationis hic textus*
  "the texture of the whole argumentation" (new row: *texere / contexere / textus*). [1138C] inside *numerataque argentum [1138C] est*:
  placed after "silver".
- **0030 ⟦s15⟧** *ad saepius praemissa … superius enodata* "to the things set forth more often before and unknotted above" (stint 10
  *enodatio* "unknotting").
- **0030 ⟦s16⟧–⟦s20⟧, ⟦s46⟧** the clause *cum (ei) sit argentum omne legatum* rendered "when all the silver has been bequeathed (to her)"
  every time (one rendering for Boethius's added clause, whether it reads as concessive or causal); *Sed cum sit* ⟦s19⟧ "But since it is".
- **0030 ⟦s17⟧, ⟦s18⟧, ⟦s22⟧, ⟦s24⟧, ⟦s26⟧** *auferre* of a part of the proposition "remove" (stint 14); ⟦s17⟧ *affirmatio namque tollit
  negationem* "for an affirmation does away with a negation", ⟦s23⟧ *negatione tollamus* "we do away with … by a negation" (ORCHESTRATOR
  RULING *tollere* "do away with"); *interimere* "destroy" (stint 14).
- **0030 ⟦s22⟧** *utraeque ex affirmatione sunt constitutae* "both are established from affirmation" (the plural as printed).
- **0030 ⟦s26⟧** *utraeque. in negatione sunt positae*: the point printed mid-sentence (our p577, = TEI) kept, "both. are placed in negation"
  (Pattern 8; stint 4's 1061D precedent). *dicendum est argentum esse pecuniam numeratam* "it must be said that silver is counted money": the
  accusative-and-infinitive does not fix which is subject; the English keeps the printed order, which inverts ⟦s16⟧'s *numeratam pecuniam
  argentum non esse*. Logged for the blind read.
- **0030 ⟦s28⟧** *inconveniens … subjecit exemplum* "set beneath … an unfitting example" (stint 9 *inconveniens* "unfitting").
- **0030 ⟦s29⟧–⟦s36⟧** the connubium case in the wording of the lemma at 0011 ⟦p2⟧: *nuntium remisit* "sent back notice", *pro liberis manere
  nihil oportet* "it is fitting that nothing remain for the children", *connubii jus* "the right of connubium" (stint 6). ⟦s29⟧ *quicum
  connubii jus concessum non esset* "with whom the right of connubium had not been granted"; ⟦s31⟧ *nupta mulier praeter connubii jus* "the
  woman married outside the right of connubium". **⟦s33⟧** *et id quod assumendum; est posterius*: both printings set the semicolon after
  *assumendum* (our p577, w2 p563), = TEI; rendered with it, "and that which is to be assumed; is later" (Pattern 8). The worked argument
  ⟦s33⟧–⟦s36⟧ checked step by step: the conditional puts the question first (something of the dowry must remain) and the connubium second;
  the assumption denies the second; the conclusion destroys the first. Sound as printed.
- **0030 ⟦s38⟧** *pecunia enumerata* both printings (our p577, w2 p563), = TEI, against *numerata* everywhere else: a real word ("money
  counted out"), rendered as printed, "money counted out"; asserts nothing false.
- **0030 ⟦s39⟧** *pugnat* "fights" (stint 7 *pugnare* "fight", kept apart from *repugnare*); *ad veritatem … reducitur* "is led back to truth".
  The acc.-inf. clauses after *consequens erat:* and *dictumque est* keep their "that" ("that counted money too had been bequeathed").
- **0030 ⟦s43⟧** *id ex consequenti connexo negatione addita fit repugnans* "it becomes incompatible from the connected consequent, a negation
  having been added" (*consequens connexum* taken as one phrase).
- **0030 ⟦s45⟧** *ex hoc quod paulo ante diximus; quod argumentum …* "from this which we said a little before; that the argument …" (the
  semicolon as printed; the *quod* clause states what was said).
- **0030 ⟦s48⟧** the stamp covers two printed sentences ([1141A] between *satis est.* and *Illud autem*; the plate's p578 opens with *Illud*
  flush, a page turn, not a paragraph); kept. *minus callidus* "less shrewd".
- **0030 ⟦s50⟧** *in conditione enumerationem proponere* "to propose an enumeration in a condition": both printings *enumerationem* (our p578,
  w2 p564), = TEI. *enuntiationem* "enunciation" would be smoother, but with *eisdem partibus assumptis* an enumeration of parts construes;
  no marker, for the blind read. *quoniam nunquam species a genere separatur* "since a species is never separated from its genus".
- **0030 ⟦s51⟧** *Nam neque dies lucis, neque lux diei species, aut genus est* "For neither day of light, nor light of day, is a species, or a
  genus" (the comma before *aut* kept).
- **0030 ⟦s53⟧** *ex universalitatis speciei ac partis ratione* "from the account of the universality of species and of part" (genitives as
  printed; *ratio* "account", §0).
- **0031 (lemma)** *annexum* "annexed" (stint 14 *annectere*); *rhetorum ex contrariis conclusa* "those things of the rhetoricians concluded
  from contraries"; *sententia* here Cicero's rhetorical "thought" (stint 10, the third sense), ⟦s2⟧ ×2 and ⟦s7⟧ *ex repugnantibus sententiis*
  "from incompatible thoughts"; Boethius's own ⟦s13⟧ 0030, ⟦s22⟧/⟦s33⟧ 0032 *sententia* is the logical "meaning". *vestras … disputationes*
  "your disputations" (plural: the jurists; Pattern 17). ⟦s3⟧–⟦s5⟧ the three enthymemes, Cicero's second singular → thou; *Bene quam meritam
  esse dicis* with its printed capital. **⟦s7⟧** *Sed philosophorum magis, quibus cum oratoribus illa … communis conclusio, quae …* has no verb
  in the relative clause; "is common" is the minimum English needs (stint 14 ⟦s22⟧ precedent), logged. ⟦s11⟧ *conjunctionem negativam* "a
  negative conjunction"; ⟦s14⟧ *institutionem* "instruction" (7781/7788).
- **0031 ⟦s12⟧ / 0032 ⟦s45⟧** the seventh mode as printed (*non et hoc et illud, non autem hoc, illud igitur*): sound only for disjoined
  things lacking a middle, which Boethius says himself (0032 ⟦s46⟧–⟦s48⟧); no marker.
- **0032 ⟦s1⟧** *mediocris lucem commentationis* "the light of a moderate commentation" (*commentatio* "commentation", kept apart from
  *commentarius* "commentary", stint 8); *operae pretium* "worth the labour".
- **0032 ⟦s2⟧, ⟦s38⟧** *quod dicit hoc, primum est, quod vero ait illud, secundum* "what he says, "this", is the first, and what he says,
  "that", the second": the cited words in quotation marks (ruling). ⟦s38⟧ *et semper, quod ait Cicero; hoc ad praecedens spectat* "and always,
  what Cicero says; "this" regards the preceding": the semicolon as printed (both printings) falls between *Cicero* and the cited *hoc*.
- **0032 ⟦s4⟧** *connexis propositionibus textum* "woven of connected propositions"; *abnuatur* "is refused" (7788/stint 14 *abnuere*).
- **0032 ⟦s6⟧** *quasi connexa propositione affirmativis partibus juncta* "as though with the connected proposition joined of affirmative parts"
  (ablative absolute rendered with "with"); *universaliter autem rectius diceretur* "but it would be said more rightly universally".
- **0032 ⟦s9⟧** *propter excellentiam speciemque inventionis* "on account of the excellence and beauty of the discovery": *species* here is
  the outward look of the thing, not the logical species; rendered "beauty" (departure from §0 *species* "species" for this one site, by
  sense; the logical rendering would assert something Boethius does not). *enthymema … est mentis conceptio* "a conception of the mind";
  ⟦s16⟧ *brevis animi conceptio* "a brief conception of the mind" (*animus* "mind", as 0000). *inventio / inventa* "discovery / things
  discovered" (§0). *ex contrariis colliguntur* "are inferred from contraries" (draws a conclusion, §0 "infer").
- **0032 ⟦s10⟧** *Hunc versum poeta locutus est* "The poet spoke this verse": an example sentence, unquoted (§1).
- **0032 ⟦s11⟧** *Paucos cives interficere metuis, ne respublica intereat nihil laboras* "Thou fearest to kill a few citizens, that the
  commonwealth may not perish thou labourest not at all": active *interficere* as printed (⟦s14⟧ has the passive *interfici*, "be killed");
  *ne* carried. Lentulus, Cethegus (established forms). ⟦s12⟧ *noluit interire paucos cives* "has been unwilling that a few citizens perish".
- **0032 ⟦s15⟧** *Quae duae negationes uni affirmationi partes sunt* "Which two negations are parts to one affirmation": both printings *partes*
  (our p579, w2 p565), = TEI. *pares* "equal" would give the plainer sense (two negations equal one affirmation; stint 14 ⟦s82⟧ *geminata
  negatio … consimilis affirmationi*); *partes* construes thinly and asserts nothing false. No marker; for the blind read. *tantumdem valet*
  "is worth just as much" (stint 4).
- **0032 ⟦s18⟧** *haec … Ciceronis similitudo* "this likeness of Cicero's" (*similitudo* of an illustrating example, stint 5 ⟦s8⟧).
- **0032 ⟦s19⟧, ⟦s22⟧** *verborum prolatio* "the proffering of the words" (stint 2 *prolatio*).
- **0032 ⟦s25⟧** the sentence runs Cicero's second enthymeme into the first's question form (*quam nihil accusas, damnas, bene quam meritam
  esse autumas, male mereri.*) as printed (both printings); rendered as printed. *autumare* "affirm" (stint 10). *detracta* "drawn off"
  (stint 14 *detrahere*).
- **0032 ⟦s26⟧** *collectio* of the enthymeme's syllogism "inference" (§0). **⟦s28⟧** *dempta negatione* "the negation having been taken away"
  (stint 12 *demere*); *in interrogationem deductum* "led down into a question" (stint 5 *deducere*).
- **0032 ⟦s34⟧** *male mereri de ea* "to deserve ill of her" (*mereri de* "deserve of", i.e. to treat); the Cicero lemma's bare *male mereri*
  stays "to deserve ill". *in causa* "in the case" (§0 *causa* forensic "case").
- **0032 ⟦s36⟧** *plures dixit* "he said "more"" (the cited word in quotation marks). [1144C] between *plures* and *dixit*: placed before
  the cited word.
- **0032 ⟦s43⟧** *Sed si ponamus esse album vel auferamus, non necesse erit non esse vel esse nigrum* "if we posit that it is white or remove
  it, it will not be necessary that it is not, or is, black": the positing half is false logic (white excludes black), but nothing is
  reversed on the plate (both printings); Boethius's claim rendered as printed. For the blind read (polarity-adjacent, no marker).
- **0032 ⟦s44⟧** *addunt conjunctionum negantiam* "they add the negating of the conjunctions" (*negantia* on 7781's "negating"), against
  the lemma's own *conjunctionem negativam* "a negative conjunction" (0031 ⟦s11⟧): Boethius's quotation differs from the lemma; both as
  printed. *praedictus est* "has been said beforehand".
- **0032 ⟦s45⟧** *nox non autem est* (word order as printed, both printings) "but it is not night".
- **0032 ⟦s51⟧** *quilibet* "any … you please"; *persequi* "follow out" (stint 6).

### Glossary additions (stint 15; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *tractatio* | handling | 1137B (on *tractare* "handle", stint 3; *tractatus* "treatment" kept apart) |
| *texere; contexere; textus* | to weave; to weave together; texture | 1138B–C, 1142B, 1143A (stint 2 *contextio* "contexture") |
| *annexum; annectere* | annexed; to annex (stint 14) | 1141B lemma, 1142B–C |
| *conjunctio casualis* (printed) | casual conjunction (`[cj:]` *causalem* "causal") | 1140C |
| *conjunctio negativa; conjunctionum negantia* | negative conjunction; the negating of the conjunctions | 1142A lemma, 1144D (7781 *negantia* "negating") |
| *enthymema; mentis / animi conceptio; inventio; inventum* | enthymeme (§0); conception of the mind; discovery; thing discovered (§0) | 1141C lemma, 1142D–1143C |
| *sententia* (Cicero's lemma, rhetorical) | thought | 1141C (stint 10's third sense); Boethius's logical *sententia* "meaning" (stint 2) at 1138B, 1143D, 1144B |
| *commentatio* | commentation | 1142B (kept apart from *commentarius* "commentary", stint 8) |
| *species* (= appearance, beauty) | beauty | 1143A only, by sense (see Sense) |
| *autumare; male mereri (de); bene meritam esse* | to affirm (stint 10); to deserve ill (of); to have deserved well | 1141D lemma, 1143D–1144B |
| *damnare; accusare; prodesse; obesse* | to condemn; to accuse; to profit; to harm | 1141D lemma |
| *metuere; in metu ponere* | to fear; to place in fear | 1141D lemma |
| *Homerus; poeta; Lentulus; Cethegus* | Homer; the poet; Lentulus; Cethegus | 1141C, 1143A |
| *callidus* | shrewd | 1141A |
| *universalitas* | universality | 1141B |
| *album; nigrum; rubrum* | white; black; red | 1144D |
| *quartus … septimus modus* | the fourth … seventh mode (stint 14) | 1141D–1145B |

**placitum sites:** none in 0030–0032 (none in the work, §0; no *placet* either).

**consecutio sites (ruling):** 0030 ⟦s12⟧ *in consecutione* "in sequel"; 0032 ⟦s52⟧ *consecutionem* "sequel". *consequentia* the abstract
"consequence": 0030 ⟦s39⟧ *huic consequentiae*, ⟦s53⟧ *consequentiae … ordine*; 0030 ⟦s10⟧ *consequentia* the participle "consequent".

### Polarity read (own, stint 15)
Every *non / nec / neque / nisi / ne / nullus / nihil / nunquam / neutrum / sine / praeter* (and *negatio*, *negare*, *denegare*, *abnuere*,
*auferre*, *tollere*, *perimere*, *interimere*, *demere*, *detrahere*) in 0030–0032 checked against the English, and every model proposition,
assumption and conclusion checked step by step against the operation the sentence describes:
0030 ⟦s3⟧ *sine magno negotio*; ⟦s4⟧ first mode (*Tullius si homo est, animal est … sed homo est … animal esse*): sound; ⟦s5⟧–⟦s8⟧ second mode
(*atqui non est animal … ne esse hominem quidem … falsum est … animal non esse … Tullius igitur animal est*): the reductio as printed, sound;
⟦s9⟧ third mode (*non si homo est Tullius, animal non est … esse hominem et animal non esse … atqui homo est, animal igitur est*), converted from
*si homo est, animal est* (two affirmatives): sound; ⟦s10⟧ *non esse animal … repugnantiam denegantes*; ⟦s13⟧ *non in re, sed*; ⟦s14⟧ the first
mode on the legacy (*Si pecunia signata numerataque argentum est, legata mulieri est; at est …, igitur legata est*): sound; ⟦s15⟧ *non
ignorabit … non est legata … non est argentum*; ⟦s16⟧–⟦s19⟧ the second mode with two negative parts (*Si non est … legata …, non est argentum;
atqui est argentum, legata est igitur*): the consequent *non est argentum* removed by the affirmation, the antecedent *non est legata* removed by
the affirmation: sound; ⟦s20⟧ *nec perturbare … per negationem … per negationem … per affirmationem*; ⟦s22⟧–⟦s23⟧ *Si dies est, lux est … Atqui
non est lux … dies igitur non est*: sound; ⟦s24⟧ *non ab aliis nisi ab affirmationibus*; ⟦s25⟧–⟦s26⟧ *si legata non est …, non est … argentum …
non esse legatam … non esse … argentum … argentum esse … Legata igitur … est*: sound; ⟦s28⟧ *non a consequentibus … sed ab antecedentibus*;
⟦s29⟧–⟦s31⟧ *concessum non esset … non sequuntur … nihil oportet … non fuit … non sequuntur … nihil oportet … non est a consequentibus … non id
quod consequebatur … sed … praeter connubii jus … non sequebantur … nihil*: Boethius's demonstration that Cicero's example assumes the
antecedent, sound; ⟦s33⟧–⟦s36⟧ the corrected second mode (*Si quid … manere oportebit …, cum eo nupta est … quicum connubii jus esset … Sed
non est nupta … patrem non sequuntur … nihil oportet*): sound; ⟦s37⟧ *nihil … praetermissum*; ⟦s38⟧ *Non et legatum omne argentum est, et non
est legata … enumerata*; ⟦s39⟧ the construction of the third-mode proposition (*Si … legatum, … legatam* → middle negation *numeratam pecuniam
non esse legatam* → *Non si legatum argentum est, non est legata numerata pecunia*, agreeing with the affirmation): sound; ⟦s40⟧ *Non si …, non
est legata …, atqui legatum argentum est, legata est igitur*: sound; ⟦s41⟧ *Non et … et non est legata*: sound; ⟦s44⟧ *nulla … ut sit*
(`[cj:]`, not a negative); ⟦s45⟧ *juncta negatione … denegata*; ⟦s48⟧ *minus callidus*; ⟦s50⟧ *nunquam … separatur … praeter genera*; ⟦s51⟧
*neque … neque … aut*.
0031 ⟦s1⟧ the three modes (*negaris … negandum … negaris … alia negatio … tollendum*): sound; ⟦s2⟧ *non quod omnis sententia … enthymema non
dicatur*: carried (double negative, "not that every thought is not called"); ⟦s3⟧–⟦s5⟧ *in metu non ponere … nihil accusas … nihil … obest*;
⟦s8⟧ the fourth mode `[cj:]` (above); ⟦s9⟧ *non autem hoc, illud igitur* (fifth): sound; ⟦s10⟧ *plus uno verum esse non potest*; ⟦s11⟧ *non et
hoc est et illud, hoc autem est, non igitur illud* (sixth): sound; ⟦s12⟧ *non et hoc et illud, non autem hoc, illud igitur* (seventh): as
printed (see Sense); ⟦s14⟧ *ne … quidem*.
0032 ⟦s1⟧ *nec … indiget*; ⟦s2⟧–⟦s3⟧ first mode: sound; ⟦s4⟧–⟦s5⟧ second mode (*illud autem non est, igitur ne hoc quidem est … animal autem
non est, homo igitur non est*): sound; ⟦s6⟧ the universal statement of the second mode (affirmative annexed part destroyed by negation,
negative by affirmation; affirmed first part denied in the conclusion, negative first part done away with by the affirmation): sound;
⟦s7⟧–⟦s8⟧ third mode (*Non et homo et non animal est … Atqui homo est … non est animal, aufertur … animal igitur est*): sound; ⟦s9⟧ *non quod …
non possit*; ⟦s10⟧ *non alius … praeter … non quod … non sint*; ⟦s11⟧ *in metu non ponere … ne respublica intereat nihil laboras*; ⟦s12⟧
*noluit … nolit*; ⟦s14⟧ *Si quis metuit …, is metuit … → is non metuit … → Non si …, non metuit*: sound; ⟦s15⟧ *hoc metuis, illud non metuis*;
⟦s16⟧ *non totus … sed*; ⟦s18⟧ *non tam … quam*; ⟦s19⟧–⟦s22⟧ *non metuere … nisi … in metu non ponere … non metuere … non ponere*; ⟦s24⟧ *non si
nihil accusas damnas, sed nihil accusas, non damnas igitur*: sound; ⟦s25⟧ base *si nihil accusas, non damnas* (two negatives), negation drawn
off the later part, whole denied → *non si nihil accusas, damnas*: sound; ⟦s26⟧ *non et bene … et male mereri, atqui bene …, non male igitur
mereri*: sound; ⟦s27⟧–⟦s28⟧ base *si bene …, non male mereri* (affirmation and negation) → *non si bene …, male mereri*: sound; ⟦s29⟧–⟦s30⟧
*non id quod scis prodest, et id quod nescis non obest. At id quod scis prodest, obest igitur id quod nescis*: sound; ⟦s31⟧ two affirmations,
middle negation, denied: sound; ⟦s32⟧ *nihil … obest*; ⟦s34⟧ *nihil accusat … non potest*; ⟦s37⟧ fourth mode *hoc autem, non igitur illud …
Dies autem est, non igitur nox est*: sound; ⟦s38⟧–⟦s39⟧ fifth mode *non autem hoc, illud igitur … non autem dies, nox igitur est*: sound;
⟦s40⟧ *medium non … uno sublato alterum esse, unoque posito alterum non esse*: sound; ⟦s41⟧ *nec vera … nec rata*; ⟦s43⟧ *non necesse erit non
esse vel esse* (logged above, as printed); ⟦s44⟧ sixth mode *non et hoc et illud, hoc autem, non igitur illud; … non et nox et dies est, nox
autem est, non igitur dies est*: sound; ⟦s45⟧ seventh mode *non et nox et dies est, nox non autem est, dies igitur est*: sound for day/night
(no middle); ⟦s46⟧ *nisi … non poterunt*; ⟦s47⟧ *non et album, et nigrum … non esse album, non consequitur ut sit nigrum*: sound (the middle);
⟦s48⟧ *per negationem … non erit*; ⟦s51⟧ *nullus est numerus*. All carried; no litotes resolved. One printed reversal fired (0031 ⟦s8⟧,
`[cj:]`).

### Owed to stint 16
- **Page split at the boundary:** p580 below 1145B (left column from the italic lemma *Proximus est locus rerum efficientium, quae causae
  appellantur …* (1145C) to the foot, and the whole right column 1146, chunk 0033) is NOT collated; stint 16 collates it (p580 foot already
  viewed: no notes; corners 1145/1146 read).
- For the blind read: 0031 ⟦s8⟧ (`[cj:]` the fourth mode's comma, polarity); 0030 ⟦s42⟧ (`[cj:]` *casualem*); 0030 ⟦s44⟧ (`[cj:]` *sit*);
  0030 ⟦s26⟧ *argentum esse pecuniam numeratam* (order kept); 0030 ⟦s50⟧ *enumerationem*; 0032 ⟦s15⟧ *partes* (*pares*?); 0032 ⟦s43⟧ *non
  necesse erit non esse vel esse nigrum* (logic as printed); 0031 ⟦s7⟧ verbless relative ("is common"); 0032 ⟦s9⟧ *speciem* "beauty";
  0030 ⟦s33⟧ the printed semicolon *assumendum; est*.

### Questions for the orchestrator
- 0031 ⟦s8⟧: a `[cj:]` whose printed form differs from the reading only by the place of a comma (words identical, order identical). Fired
  because the comma reverses the mode and Boethius's own 1144C settles it; confirm that a punctuation reversal takes `[cj:]`, or say whether
  it should stand as a crux only.
- 0030 ⟦s42⟧ *casualem*: the conjecture rests on the grammarians' class of *si* (*causales*), not on this work's text; fired as misleading
  ("casual"). Confirm or withdraw to a crux.

## Stint 16 (chunks 0033–0034, 1145C–1150D, 2,392 Latin words; p580 below 1145B–p582 right column to 1150D collated word by word)

### Collation result
p580 below *… videntur adjecti.* (1145B, owed from stint 15: the lemma *Proximus est locus rerum efficientium …* and *Post eum locum …* to the
foot of the left column, and the whole right column 1146), p581 whole, and p582 left column whole and right column down to the end of the
lemma *… aut certe ignorata videantur.* (1150D), read at 300 dpi against the chunk text (600 dpi at 1148A), corners first (1145/1146,
1147/1148, 1149/1150 with the right corner worn; running heads IN TOPICA CICERONIS COMMENTARIA. LIB. V. / AN. MANL. SEV. BOETII). Column
marks A–D all where the TEI anchors them. No figures. No Greek in the range. **No foot notes on any of the three pages** (each foot viewed
whole: p581 an ink mark in the lower left margin, no text). Two TEI readings → PENDING patches (E11, below); one `[cj:]`; otherwise the TEI
is the plate word for word. Every variant site re-read on the second printing (w2 p566 = 1145/1146, p567 = 1147/1148, p568 = 1149/1150; map
(col − 13)/2 holds), and 1148A also on the third copy (w3 p580 = 1147/1148, first printing; (col + 13)/2 holds here).
Setting: lemmata italic, indented, each its own paragraph: *Proximus est locus rerum efficientium … quaestio est.* (1145C–D, 0033 ⟦p1⟧),
*Quare cum in disputationem … inflammatur navis necessario.* (1147D–1148A across the column turn, 0033 ⟦p3⟧), *Atque etiam est causarum
dissimilitudo … causae non necessariae.* (1149C–D, 0034 ⟦p2⟧), *Omnium autem causarum … ignorata videantur.* (1150C–D, 0034 ⟦p4⟧). All kept
wholly italic. Cicero quoted inside the prose (1148D–1149B: *Atque illud quidem genus causarum …*, *Non enim si sine parentibus …*, the
Ennian line *Nisi enim cecidissent …*) is ROMAN on the plate and roman in the English. Commentary paragraphs roman, indented.
**Page split at the end:** chunk 0034 ends at 1150D with the lemma; the plate continues on p582 right column below it with *Rursus causarum
divisionem aliam claram ac perspicuam prodit …* (chunk 0035, whose TEI *colFirst* is 1151A): owed to stint 17.

### PENDING TEI patches (stint 16; the English renders the construing printing; no marker)
- **1148A** (0033 ⟦p3⟧ ⟦s6⟧, lemma) *nisi enimc ecidissent abiegnae* → *nisi enim cecidissent abiegnae*. Our p581 (600 dpi) and the third copy
  (w3 p580) both print *enimc ecidissent* (the space set one sort late, first printing, two copies), = TEI; w2 p567 prints *enim cecidissent*.
  E11 (the first printing gives two non-words; the construing printing; no `[sic:]`; stint 12's 1122C *puliare* class, but here the TEI
  follows the defective printing, so patch). Boethius's own quotation 1148D (0034 ⟦s13⟧ *Nisi enim cecidissent abiegnae trabes*) agrees.
  English "for unless the fir beams had fallen". Proposed patch:
  `{"col":"1148A","find":"trabes! nisi enimc ecidissent abiegnae","replace":"trabes! nisi enim cecidissent abiegnae"}`.
- **1148A** (0033 ⟦p3⟧ ⟦s6⟧, lemma) *nec tamen fuit in hic trabibus* → *in his trabibus*. Our p581 (600 dpi; the last sort c-shaped, compare
  *enimc*) and w3 p580 print *hic* (first printing, two copies), = TEI; w2 p567 prints *his*. *in hic trabibus* does not construe (the adverb
  "here" has no place between the preposition and its noun). E11, toward the construing printing. English "in these beams". Proposed patch
  (the TEI breaks the line after *hic*): `{"col":"1148A","find":"fuit in hic\ntrabibus efficiendi","replace":"fuit in his\ntrabibus efficiendi"}`.

### Markers
- **1147B, 0033 ⟦p2⟧ ⟦s22⟧ `[cj: *interea*; read *inter ea*, "among those"]`.** *Sed mirum videri potest cur congressionem amoris causam non
  interea enumeravit, quae habent efficiendi vim, sed inter eas posuerit causas, sine quibus effici non potest*: both printings set *in-|terea*,
  ONE word divided by a printed hyphen at the line end (our p581, w2 p567, the same line break in both settings), = TEI. *interea* "meanwhile" is
  a real word whose faithful English makes the sentence ask why Cicero did not "meanwhile" enumerate meeting, leaving *quae habent efficiendi
  vim* (plural) with no antecedent; the antithesis in the same sentence (*non inter ea … quae habent …, sed inter eas posuerit causas sine
  quibus …*) and Boethius's own conclusion two sentences on (1147D *recte inter praecursorias, ac non inter efficientes causas est collocata*)
  give *inter ea* "among those [causes] which have the force of effecting". A division at a printed hyphen, Migne's own (not the TEI's
  hyphen-break class). Faithful English "meanwhile" kept, gloss beside it (Pattern 18; E13: the author's own text settles it). **For the blind
  read and the orchestrator** (a `[cj:]` on a word division: confirm, or withdraw to a crux).

### Printing differences and plate marks (E11; no marker, no patch)
- **1148A 0033 ⟦p3⟧ ⟦s6⟧** ours and w3 *trabes !* (= TEI), w2 p567 *trabes ?*. Ours construes (Cicero's exclamation); nothing changes.
- **1148D 0034 ⟦s15⟧** ours *navim. quia* (a point or a worn comma, then lower case), w2 p567 *navim, quia* (= TEI); ours *causa est; et*
  (= TEI), w2 *causa est , et*. English as the TEI.
- Worn sorts, TEI sound: p580 1146D *causá* (a worn sort, accent-like mark; no English effect).

### Sense, as printed (no marker)
- **0033 ⟦p1⟧** lemma: *rerum efficientium … rerum effectarum* "things efficient … things effected" (stint 6's lemma *ab effectis rebus* "from
  things effected"); *aes* "bronze" (stint 8, the metal); *ferramenta* "iron tools"; *quieta … stolida quodammodo* "quiet … stolid in a manner";
  *praecursio* "precursion" (new row); *ut amori congressio causam attulerat, amor flagitio* "as meeting had brought a cause to love, love to
  the shameful deed" (the verb of the second member supplied from the first, stint 5 precedent); *fatum a Stoicis nectitur* "fate is bound by
  the Stoics" (stint 14 *nectere* "bind"). ⟦s4⟧ *genera dividi, sic etiam … dividi possunt*: the first member has the infinitive only; "can be
  divided" supplied from the second member of the same sentence (stint 5 precedent). ⟦s5⟧ *beatos efficiat* "effects the happy" (*beatus*
  "happy", new row: the Stoic question of the happy life); *necne sola per se* "or not alone, of itself".
- **0033 ⟦p2⟧ ⟦s1⟧** *consequens erat is qui considerabatur ex causis* "the one consequent was that which was considered from causes" (the place
  next in order; *consequens* "consequent", §0, not the *consecutio* ruling). *praestabat* "furnished" (stint 4).
- **0033 ⟦s3⟧** Aristotle's four causes: *quae movendi principium est* "which is the principle of moving"; *materia* "matter"; *rationem ac
  speciem, qua unumquodque formatur* "the account and species, by which each thing is formed" (*species* here Aristotle's form, which the
  Latin calls *species*; kept "species", §0, as the philosophical term; stint 15's "beauty" at 1143A was appearance, a different sense);
  *finem* "the end". *conficitur* "is made up" (stint 7). The *Cum … at vero* period kept ("Since, then, … yet M. Tullius …"). *tum … tum*
  "at one time … at another time".
- **0033 ⟦s4⟧** [1146B] after *ignis* in the Latin; "the cause is fire [1146B]". *permutat* "changes".
- **0033 ⟦s5⟧, ⟦s25⟧–⟦s28⟧** *existere* "arise" (stint 12) throughout, including *statua non possit existere* "a statue could not arise".
  *clarescet* "will become clear".
- **0033 ⟦s6⟧** *nisi agendi extra motus accesserit* "unless a motion of acting has come to them from outside" (*extra* "outside", kept apart
  from *extrinsecus* "from without", §0).
- **0033 ⟦s7⟧** *ad aliquid explicandum* "for unfolding anything" (*ad* + gerundive; NOT the category *ad aliquid* "towards something", stint 4's
  row does not apply); *egerint* "will have done" (future perfect as printed; likewise ⟦s8⟧ *perfecerit*). *artifex* "craftsman".
- **0033 ⟦s12⟧** the Stoic chain: *perplexio* "entanglement"; *catenae more continentiam* "a holding-together in the manner of a chain"
  (*continentia* departs here from stint 2's logical "containing": the sense is the links' cohesion, not one thing containing another);
  *amica* "a mistress" (the noun, not stint 4's neuter plural *amica* "friendly things"); *idcirco parentum iracundiam successione non ferebat*:
  *successione* printed in both printings (our p580, w2 p566), = TEI; rendered as printed, "he did not bear the anger of his parents in
  succession" (obscure: the chain is a succession; no witness offers another word, nothing conjectured). For the blind read. *quod saepe fuerat
  ante congressus*, *ideo congressus est*, *ut congrederetur*: no object printed; none supplied ("he had often met before", "he met").
- **0033 ⟦s14⟧, ⟦s23⟧** *adminiculatio* "propping", *adminiculum* "a prop"; ⟦s17⟧ *juvamen* "help"; *adjumentum* "aid"; 0034 *auxilium*
  "assistance"; *extrapositus* "placed outside" (new rows, one each).
- **0033 ⟦s16⟧** *itaque ea causa quae vi sua efficit aliquid, aut talis est, ut ei nulla sint extrinsecus adjumenta quaerenda, veluti artifici
  instrumenta quaedam …*: the *aut* has no second member (anacoluthon), and the *veluti* example belongs logically to the missing one (a cause
  that does need aids); rendered as printed. *fortunae bona, vel corporis* "the goods of fortune, or of the body".
- **0033 ⟦s20⟧** *quae sunt efficienti substantia naturae* "which are to the efficient the substance of nature": both printings (our p581, w2
  p567), = TEI; obscure, rendered word for word, nothing supplied. *instrumenta vero ei causae sunt quae ad finem spectant, sed non ipsa finis*:
  plural *spectant* goes with *instrumenta*, "instruments are, to that cause, things which regard the end, but are not themselves the end"
  (*spectare* "regard", stint 13; *respicere* "look back upon", stint 7). *vel materiae vice supposita* "or placed under in the stead of matter".
- **0033 ⟦s22⟧** the `[cj:]` above; *congressionem amoris causam* "meeting, the cause of love" (apposition).
- **0033 ⟦s24⟧** *Merobaudes rhetor* "Merobaudes the rhetorician" (stint 10).
- **0033 ⟦s25⟧** *praecursoriae* "precursory" (new row, on *praecursio*); *etiamsi eis antecedentibus aliquid existit* "even if something arises
  when they antecede" (*antecedere* "antecede", stint 13); *principaliter operatur* "principally operate".
- **0033 ⟦s26⟧** *ista … praecurrit, illa vero res* "this … runs before, but that thing"; *sub quadam occasione* "under a certain occasion".
  *velut in congressione solum [ an solitum?] est fieri*: Migne's inline bracket (Pattern 19, his apparatus), translated and kept in brackets at
  the word it questions, "as in meeting it is only [perhaps: wont?] to come about" (stint 4's "[perhaps: to be]" form).
- **0033 ⟦s27⟧** *quem non congressio principaliter appetebat* "which meeting was not principally seeking" (*appetere* "seek").
- **0033 ⟦s28⟧** *quandoquidem nec principaliter ut efficiat, spectat* "inasmuch as it does not even principally regard that it should effect"
  (the comma as printed).
- **0033 ⟦p3⟧** lemma: *non fere solet* "is hardly wont" (also 0034 ⟦s15⟧, ⟦s19⟧ in Boethius's quotations); *conturbat* "disturbs" (stint 12
  *conturbatio* "disturbance"); ⟦s5⟧ *Non enim si …, propterea …* "For not, if …, was there therefore …" (the negative kept at the head, stint 11's
  0022 ⟦p4⟧ precedent). ⟦s6⟧ Ennius as printed: *Utinam ne in nemore Pelio cecidissent abiegnae ad terram trabes!* "Would that in the Pelian grove
  the fir beams had not fallen to the earth!" (translated from the Latin as printed; no English Ennius); *Argo illa* "that Argo". ⟦s7⟧
  *crispisulcans igneum fulmen* "the crisp-furrowing fiery thunderbolt" (the compound kept as one epithet); *inflammatur* "is set aflame",
  kept apart from *accendere* "kindle".
- **0034 ⟦s1⟧** *in gemina item partitus est* "he likewise partitioned in twain" (*partiri* "partition", §0; no noun supplied for *gemina*).
- **0034 ⟦s2⟧** *statim secum conclusionem comitem trahit* "at once draws the conclusion with it as a companion"; *adfuisse* "has been present".
- **0034 ⟦s5⟧** *nullam in efficiendis rebus adhibet necessitatem* "it applies no necessity in effecting things": no expressed subject (the
  non-necessary cause of ⟦s4⟧); "it" the minimum English needs.
- **0034 ⟦s6⟧** *Neque enim si congressus est, mox amavit* "For neither, if he has met, has he straightway loved" (*mox* "straightway", stint 14).
- **0034 ⟦s10⟧** *Non necessariarum vero, quae sunt partim efficientes, quod nunc tacuit, sed paulo ante praedixit, non habent …*: the commas
  as printed; *partim* has no second *partim* (the other part, the causes without which, is what he "has now passed over in silence"); rendered
  as printed.
- **0034 ⟦s11⟧** *in parentibus efficiendi causa necessaria* "a necessary cause of effecting" (Boethius's restatement; the lemma has
  *gignendi* "of begetting"): each as printed. *in hominum esse potestate ne gignant* "that it is in the power of men not to beget" (*ne*
  carried).
- **0034 ⟦s16⟧** *neutro conveniens exemplum similitudine dedit* "he gave to neither a fitting example by likeness": both printings
  *similitudine* (our p582, w2 p568), = TEI; construes as printed.
- **0034 ⟦s18⟧** *Parentes enim et maxime masculini sexus efficiens causa est*: plural *Parentes* with singular *est* (both = TEI); "For parents,
  and most of all of the male sex, are the efficient cause" (number, Pattern 9).
- **0034 ⟦s19⟧** *videtur tacuisse in propositione id cujus posuit exemplum* "he seems to have been silent in the proposition about that of
  which he set down the example" (*propositio* here Cicero's statement, "proposition", §0).
- **0034 ⟦s21⟧** *Quod vero subjecit* "But what he set beneath" (stint 15 *subjecit exemplum* "set beneath").
- **0034 ⟦s24⟧** *praemittenda* "to be sent before"; *subsequatur* "follow after" (stint 13); *pervidenda* "seen through".
- **0034 ⟦p2⟧** lemma: *appetitio animi* "appetition of the mind" (kept apart from ⟦p3⟧ ⟦s2⟧ *appetitus* "appetite"); *voluntas* "will";
  *opinio* "opinion"; *perturbatio animi* "perturbation of the mind" (7775); *habitus* "habit" (stint 12 *privatio et habitus*); *casus* "chance"
  (7781/7771's non-grammatical *casus*, split by sense from §0's grammatical "case"); *omne intereat quod ortum est* "everything which has
  originated perishes" (*oriri* "originate", *ortus* the noun "origin", kept apart from *existere* "arise", *fieri* "come about", *nasci* "be
  born"); *ut tu cum hunc libellum legis* thou (§1: Trebatius); *libellus* "little book"; ⟦s10⟧ *sed hujusmodi causae non necessariae*
  verbless, "but causes of this kind not necessary" (nothing supplied).
- **0034 ⟦p3⟧ ⟦s1⟧** the anchor [1149D] stands fused to *Facit* in the Latin; kept so in the English ("[1149D]He makes"). *ut est interire omnia
  quae orta sunt* "as it is for all things which have originated to perish". ⟦s2⟧ *idcirco etiam necesse interire* (no *est*) "for this reason it
  is also necessary to perish"; *ab aeterno rerum statu* "from the eternal state of things" (§0 *status* "state").
- **0034 ⟦p3⟧ ⟦s6⟧** *de juris ratione* "about the account of the law" (*jus* as the discipline, the orchestrator's *nihil hoc ad jus* ruling);
  *civilis scientiae habitum* "a habit of civil knowledge"; *efferatus* "made savage"; *iracundia* "anger", *iracundus* "irascible", *irasci*
  "be angered".
- **0034 ⟦p3⟧ ⟦s8⟧** *quia ejus artis peritus esse proponatur* "because he is put forward as skilled in that art".
- **0034 ⟦p3⟧ ⟦s10⟧** *nec quidquam est in rebus quod non aliqua causa perficiat* "nor is there anything in things which some cause does not
  perfect" (both negatives carried). The stamp covers two printed sentences ([1150B] between them); kept.
- **0034 ⟦p3⟧ ⟦s11⟧** *Id est enim causa propter quam unumquodque fit* IS the ruled *hoc esse A quod B* idiom (the subject in the relative):
  subject-first, "For that on account of which each thing comes about is the cause".
- **0034 ⟦p3⟧ ⟦s13⟧–⟦s14⟧** *illa causa est, quae in ratione consistit* "that cause is the one which consists in the account"; *Species … ac ratio*
  "the species and account" (the formal cause of ⟦s3⟧ 0033, same rendering).
- **0034 ⟦p3⟧ ⟦s15⟧** *exterior causa* "an exterior cause"; *annumeratur* "is numbered among" (stint 7).
- **0034 ⟦p4⟧** lemma: *constantia* "constancy"; *perspicuus* "perspicuous"; *latere* "lie hidden", *latenter* "hiddenly", *latens* "hidden";
  *fortuna* "fortune"; *fortunae eventus* "the outcome of fortune"; *ignorata … voluntaria* "unwitting … voluntary" (*ignoratus* of what is
  done without knowing; kept apart from ⟦s9⟧ *ignoratio* "ignorance"); *consilium* "counsel" (7781); ⟦s7⟧ *ferire quem volueris* thou
  (generic, §1); ⟦s8⟧ *aries ille subjicitur in vestris actionibus* "that ram is substituted in your actions" (*vestris*: the jurists, "you"
  plural; *subjicere* here the putting of the ram in the slayer's place, so "substituted", departing from §0's "to subject" by sense; *actio*
  "action", stint 8 *legis actio*; no note on the law); *si telum manu fugit, magis quam jecit* "if the weapon has fled from the hand rather
  than he has thrown it". ⟦s9⟧ *ignoratio* "ignorance" (⚑ the work already has *inscitia* "ignorance", stint 11, one site at 1113C; English
  cannot keep the two apart without coining; logged); *imprudentia* "inadvertence" (the legal sense, want of intent; not "imprudence");
  *objurgatio* "rebuke"; *admonitio* "admonition"; *dejiciuntur* "they are cast down".

### Glossary additions (stint 16; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *res efficientes / effectae; causa efficiens; vis (sua)* | things efficient / effected; efficient cause; (its own) force | 1145C lemma (§0, stint 6) |
| *causa sine qua non efficitur / fit* | the cause without which it is not effected / does not come about | 1145C |
| *quietus; stolidus; immobilis* | quiet; stolid; immovable | 1145C, 1146B |
| *praecursio; praecursorius; praecurrere; praeparatio* | precursion; precursory; to run before; preparation | 1145C, 1146C, 1147C |
| *adjumentum; adminiculum; adminiculatio; juvamen; auxilium; adjuvare; juvare* | aid; prop; propping; help; assistance; to help; to help | 1145C–1148B |
| *extrapositus; extra* | placed outside; outside | 1148B, 1146B (kept apart from *extrinsecus* "from without", §0) |
| *fatum; Stoici; Stoica disputatio; perplexio; catena; continentia (catenae more)* | fate; the Stoics; the Stoic disputation; entanglement; chain; holding-together (in the manner of a chain) | 1145D, 1146C (*continentia* by sense here; stint 2's "containing" elsewhere) |
| *congressio; congredi; amica; flagitium* | meeting; to meet; mistress; shameful deed | 1145C, 1146C–D |
| *aes; statua; ferramenta; instrumentum; artifex* | bronze (stint 8); statue; iron tools; instrument; craftsman | 1145C–1147A |
| *materia; finis; movendi principium; principium motus; ratio ac species (formal cause)* | matter; end; the principle of moving; the principle of motion; the account and species | 1145D–1146A, 1150B |
| *accendere; accensio; inflammare* | to kindle; kindling; to set aflame | 1145C, 1146A, 1148A |
| *sapientia; sapiens; beatus* | wisdom (stint 12); the wise; happy | 1145D, 1146D |
| *bona fortunae / corporis* | the goods of fortune / of the body | 1146D |
| *existere; oriri; ortus (noun); interire* | to arise (stint 12); to originate; origin; to perish | 1146A, 1149C–D |
| *occasio; appetere* | occasion; to seek | 1147C |
| *Argo; Ajax; nemus Pelium; abiegnae trabes; crispisulcans fulmen; Ennianus versus* | the Argo; Ajax; the Pelian grove; fir beams; crisp-furrowing thunderbolt; the Ennian verse | 1147D–1148D |
| *appetitio animi; appetitus; voluntas; opinio; perturbatio animi; habitus; natura; ars; casus (= chance)* | appetition of the mind; appetite; will; opinion; perturbation of the mind (7775); habit; nature; art; chance (7781/7771) | 1149C–1150B |
| *libellus; pallescere; bella civilia; efferatus; iracundia; iracundus; irasci; prosperitas navigandi* | little book; to grow pale; civil wars; made savage; anger; irascible; to be angered; the prosperity of sailing | 1149C–1150A |
| *constantia; constans; perspicuus; latere; latenter; latens; exterior causa* | constancy; constant; perspicuous; to lie hidden; hiddenly; hidden; exterior cause | 1150B–C |
| *fortuna; eventus; ignoratus; voluntarius; ignoratio; imprudentia; consilium* | fortune; outcome; unwitting; voluntary; ignorance; inadvertence; counsel (7781) | 1150C–D |
| *telum; jacere; ferire; aries (subjicitur); actiones (vestrae); objurgatio; admonitio* | weapon; to throw; to strike; ram (is substituted); (your) actions; rebuke; admonition | 1150C–D |
| *Merobaudes rhetor; Trebatius; Aristoteles; Stoici* | Merobaudes the rhetorician (stint 10); Trebatius; Aristotle; the Stoics | 1147B, 1149D |

**placitum sites:** none in 0033–0034 (none in the work, §0; no *placet* either).

**consecutio sites (ruling):** none in 0033–0034. *consequens* 0033 ⟦p2⟧ ⟦s1⟧ "consequent" (the place next in order); *consequentium* 0033 ⟦s13⟧
"consequent things".

### Polarity read (own, stint 16)
Every *non / nec / neque / nisi / ne / nullus / nihil / necne / nequit / nequeant / minime / sine / praeter* in 0033–0034 checked against the
English: 0033 ⟦p1⟧ ⟦s2⟧ *non habet, sed sine quo … non possit … sine eo non possit*; ⟦s3⟧ *sine quo non efficitur … nihil agentia … etsi non
necessaria*; ⟦s4⟧ *sine quibus … non potest*; ⟦s5⟧ *nulla re adjuvante … necne* "or not". ⟦p2⟧ ⟦s3⟧ *sine quibus … nequeant … sine quo non fit*;
⟦s5⟧ *sine qua … nequit … sine eo … non possit … non ea ipsa … sine qua non efficitur, sed*; ⟦s6⟧ *sine qua … non potest … nihil agentia … nisi*;
⟦s7⟧ *nisi … nisi … nihil*; ⟦s8⟧ *nihil*; ⟦s9⟧ *nihil agentia*; ⟦s12⟧ *non poterat … non ferebat*; ⟦s15⟧ *nullo penitus* "by nothing at all";
⟦s16⟧ *nulla … adjumenta*; ⟦s18⟧ *non convenit … sed potius*; ⟦s20⟧ *sine qua non fit … sed non ipsa … non finis … sed*; ⟦s22⟧ *non interea …
sed … sine quibus … non potest* (the `[cj:]` keeps the *non* and both members); ⟦s23⟧ *sine adminiculo non potest*; ⟦s25⟧ *non tamen*; ⟦s27⟧
*non propter amorem … sed … non … appetebat*; ⟦s28⟧ *praeter … non potuit … sine quibus non efficitur … non efficit … nec principaliter … ac
non inter*. ⟦p3⟧ ⟦s1⟧ *sine dubitatione*; ⟦s2⟧ *non sit … non sequitur*; ⟦s3⟧ *non fere* "hardly"; ⟦s4⟧ *sine quo non efficitur*; ⟦s5⟧ *Non enim si
sine … non possunt, propterea … sine quo non fit*; ⟦s6⟧ *Utinam ne … cecidissent* "Would that … had not fallen" *… nisi … non esset, nec*.
0034 ⟦s1⟧ *sine quibus … non posset … neque ullius … nisi … non posset*; ⟦s3⟧ *non eadem … neque enim … ita necesse*; ⟦s4⟧ *Non … nisi … non habet …
sine ea non provenit*; ⟦s5⟧ *nullam … non statim*; ⟦s6⟧ *Neque … nec*; ⟦s7⟧ *minime* "by no means"; ⟦s8⟧ *Non necessariarum … sine quibus non*;
⟦s9⟧ *non solet*; ⟦s10⟧ *Non necessariarum … non habent*; ⟦s11⟧ *Neque … sine parentibus non sunt … ne gignant* "not to beget"; ⟦s12⟧ *non
efficit … sine ipsa … non potest*; ⟦s13⟧ *Nisi … non esset*; ⟦s14⟧ *nulla … necessitas*; ⟦s15⟧ *non fere … sine quo non*; ⟦s16⟧ *neutro*; ⟦s17⟧
*sine qua non … non sine … Non enim si sine … non possunt*; ⟦s18⟧ *non sine … non sine … sine qua … non possit … non habeat*; ⟦s19⟧ *nec … nec …
sine qua … nihil … non tamen … non fere … non habet … sine quo non*; ⟦s20⟧ *nullum*; ⟦s21⟧ *non necessariae … sine qua nihil*; ⟦s22⟧ *non
necessaria*; ⟦s23⟧ *non efficiat … sine qua … non possit*; ⟦s24⟧ *nec omnis … sed … tantum*; ⟦p2⟧ ⟦s1⟧ *sine ulla … sine … sine*; ⟦s9⟧ *Nihil
… sine*; ⟦s10⟧ *Nec quidquam … non necessariae*; ⟦p3⟧ ⟦s1⟧ *sine ×3*; ⟦s2⟧ *nec tamen*; ⟦s9⟧ *nullo modo … tamen*; ⟦s10⟧ *nihil … vacuum … nec
quidquam … quod non*; ⟦s15⟧ *nec inter*; ⟦p4⟧ ⟦s1⟧ *non inest*; ⟦s2⟧ *nulla*; ⟦s3⟧ *non sunt*; ⟦s5⟧ *nihil sine causa*. All carried; no litotes
resolved. No printed reversal found.

### Owed to stint 17
- **Page split at the boundary:** p582 right column below the 1150D lemma (*Rursus causarum divisionem aliam claram ac perspicuam prodit …* to the
  foot, the opening of chunk 0035, whose TEI *colFirst* is 1151A) is NOT collated; stint 17 collates it (p582 foot already viewed: no notes;
  corners 1149/1150 read).
- For the blind read: 0033 ⟦p2⟧ ⟦s22⟧ (`[cj:]` *interea* / *inter ea*, a word division at a printed hyphen); 0033 ⟦s12⟧ *successione non ferebat*
  (as printed); 0033 ⟦s20⟧ *quae sunt efficienti substantia naturae* (obscure, literal); 0033 ⟦s16⟧ the *aut* without a second member; 0033 ⟦s26⟧
  "[perhaps: wont?]"; 0034 ⟦s10⟧ *partim* without its pair; 0034 ⟦s18⟧ *Parentes … est* (number); 0034 ⟦p4⟧ ⟦s8⟧ *aries ille subjicitur*
  "substituted".

### Questions for the orchestrator
- 0033 ⟦p2⟧ ⟦s22⟧: a `[cj:]` on Migne's own word division (*in-|terea*, both printings, printed hyphen) where *inter ea* construes and the same
  sentence and 1147D settle it. Confirm, or withdraw to a crux ("meanwhile" kept either way).
- 1148A two E11 patches toward the second printing (*enim cecidissent*, *his*) against the first printing read in two copies (ours, w3): the
  base-text ruling's E11 exception (first printing does not construe) applied.

## Stint 17 (chunks 0035–0036, 1150D–1159A, 3,522 Latin words; p582 right column below 1150D–p587 to the 1159A lemma collated word by word)

### Collation result
p582 right column below the 1150D lemma (owed from stint 16: *Rursus causarum divisionem aliam claram ac perspicuam prodit …* to the foot),
pp. 583, 584, 585 and 586 whole, and p587 left column down to the end of the lemma *… cognitionem eventorum facit.* (1159A), read at 300 dpi
against the chunk text (600 dpi at 1154A–B, 1155C, 1156C, 1157A–B), corners first (1149/1150, 1151/1152, 1153/1154, 1155/1156, 1157/1158,
1159/1160; running heads IN TOPICA CICERONIS COMMENTARIA. LIB. V. / AN. MANL. SEV. BOETII, and from p586 LIB VI.). Column marks A–D where the
TEI anchors them (p586 right column B, C, D stand beside the line above the TEI's word: within a line, no patch). No figures. No Greek in the
range. **No foot notes on any of the six pages** (each foot viewed whole). Seven TEI readings → PENDING patches (E11 / TEI defect, below);
one `[cj:]`; otherwise the TEI is the plate word for word. Every variant site re-read on the second printing (w2 p570 = 1153/1154, p571 =
1155/1156, p572 = 1157/1158, and p569 = 1151/1152 at 1152A; map (col − 13)/2 holds; w2's running head on p572 reads LIB. VI.) and on the third copy of the first printing
(w3 p583 = 1153/1154, p584 = 1155/1156, p585 = 1157/1158; map (col + 13)/2 holds).
**Book head (p585):** upper section (left 1155A–B, right 1156A to *… obnitatur.*), full-width rule, **LIBER SEXTUS.**, rule, then the lower
section (left *Fore quosdam …* 1155B–D, right 1156B–D). The descent 1156A → 1155B is the plate's reading order, as the TEI and stint 1 have
it; 0036 ⟦p1⟧ ⟦s1⟧ [1155] kept as the empty anchor paragraph, ⟦p2⟧ ⟦s1⟧ "[1155B]I should not doubt" fused as the Latin.
Setting: lemmata italic, indented, each its own paragraph: *Toto igitur loco causarum … de consultationibus suis disputare.* (1157A–C, 0036
⟦p3⟧) and *Conjunctus huic causarum loco … cognitionem eventorum facit.* (1158D–1159A, 0036 ⟦p5⟧ across the page turn). Both kept wholly
italic, sentence by sentence as 0034. Cicero quoted inside the prose is ROMAN on the plate and roman in the English: 1151D *Cum omnia certis de
causis fiant …*; 1152B the Tusculans *Sed tamen tantum abest …* and *Et rursus, nos qui sequimur probabilia …*; 1154C *Si telum manu fugit
magis quam jecit*; 1154D *Tamen habent tantos motus …*; 1155A *Aut necessaria esse, aut ignorata*; 1156D the definition *Argumentum est ratio
…*; 1157D–1158A *Etsi non tam uberes opportunitates …*; 1158C *Illi enim, inquit, dolum malum …*. Commentary paragraphs roman, indented.
**Page split at the end:** chunk 0036 ends at 1159A with the lemma; the plate continues on p587 left column below it with *Omnia quae ad se
referuntur recte dicuntur esse conjuncta …* (chunk 0037): owed to stint 18 (foot already viewed: no notes; corners 1159/1160 read).

### PENDING TEI patches (stint 17; the English renders the construing reading; no marker)
- **1154A** (0035 ⟦s59⟧) *Prior vero ne essitas jam* → *necessitas*. Ours (600 dpi) and w3 p583 print *ne essitas* with a blank where the *c*
  stands (a dropped sort, first printing, two copies), = TEI; w2 p570 prints *necessitas*. E11 (the first printing gives a non-word; the TEI
  copies it; stint 16's 1148A class). English "necessity". Proposed patch:
  `{"col":"1154A","find":"Prior vero ne essitas jam","replace":"Prior vero necessitas jam"}`.
- **1154B** (0035 ⟦s61⟧) *veluti si tetum manu jaciat* → *telum*. Ours (600 dpi) and w3 p583 print *te'um*, the *l* broken to an apostrophe-like
  stub (first printing, two copies); the TEI reads the stub as *t*. w2 p570 prints *telum*, and both printings print *telum* clean twice in the
  same paragraph (1154C *Si telum manu fugit*, *fugisse manu telum*). E11. English "weapon". Proposed patch:
  `{"col":"1154B","find":"veluti si tetum manu jaciat","replace":"veluti si telum manu jaciat"}`.
- **1155C** (0036 ⟦p2⟧ ⟦s3⟧) *decipi panitur* → *patitur*. Ours (600 dpi) and w3 p584 print *pa?itur*, the *t* broken to a short stem (no *n*);
  w2 p571 prints *patitur*. *panitur* is a non-word; the TEI misread the broken sort. English "suffers". Proposed patch:
  `{"col":"1155C","find":"decipi panitur","replace":"decipi patitur"}`.
- **1156C** (0036 ⟦p2⟧ ⟦s16⟧) *quos Victorimus* → *Victorinus*. Ours (600 dpi) and w3 p584 set *Vi-|ctori?us* with a damaged sort after the *i*
  (an *n* filled to an *m*-like mark); w2 p571 prints *Victorinus*, and the work has *Victorinus* throughout (§ stint 3, 1055B; stint 9). E11.
  English "Victorinus". Proposed patch: `{"col":"1156C","find":"quos Victorimus","replace":"quos Victorinus"}`.
- **1157A** (0036 ⟦p2⟧ ⟦s29⟧) *Nunc suceptae expositionis* → *susceptae*. Ours p586 prints *susceptæ* clean (w2 p572 the same); the TEI dropped
  the *s*. A TEI defect, not a printing difference. English "undertaken". Proposed patch:
  `{"col":"1157A","find":"Nunc suceptae expositionis","replace":"Nunc susceptae expositionis"}`.
- **1157B** (0036 ⟦p3⟧ ⟦s4⟧, lemma) *aequius parati esse debent* / *Illi dolum malum* → *debent.* Ours (600 dpi) and w3 p585 set *de-|bent  Illi*
  with a wide space and no point (first printing, two copies), = TEI; w2 p572 prints *debent. Illi*. Without the point the capital *Illi* opens
  nothing and *debent* runs into the list of what the jurists handed down; E11, toward the construing printing (a point, not a word). English
  "they ought to be ready. They malicious fraud, …". Proposed patch (the TEI breaks the line after *debent*):
  `{"col":"1157B","find":"parati esse debent\nIlli dolum malum","replace":"parati esse debent.\nIlli dolum malum"}`. ⚑ If the fold declines
  punctuation patches, the English stands either way (the point is the minimum English needs); for the orchestrator.
- **1157B** (0036 ⟦p3⟧ ⟦s6⟧, lemma) *Quid eum aui mandasset* → *qui*. Ours (600 dpi) and w3 p585 print an italic *a*-shaped sort (the italic *q*
  without its descender, first printing, two copies), = TEI; w2 p572 prints *qui*. *aui* is a non-word; the parallel *Quid eum qui negotia aliena
  curasset* two lines above and Boethius's own 1158C *quid is qui mandaverit* settle it. E11. English "he who had commissioned". Proposed patch:
  `{"col":"1157B","find":"aui mandasset, eumve","replace":"qui mandasset, eumve"}`.

### Markers
- **1152A, 0035 ⟦s21⟧ `[cj: *aliter*; read *alter*, "the one"]`.** *Quo fit ut si aliter effectae rei noverit causam, id quod accidit fortunae non
  sit eventus; idem tamen sit alteri fortunae eventus, si rationem alter ignoret*: our p583 and w2 p569 both print *aliter* (= TEI; no witness
  offers another word). *aliter* "otherwise" is a real word whose faithful English leaves *noverit* without a
  subject and breaks the pairing the sentence builds (*alter … alteri … alter*: to the one who knows the cause the thing is not fortune, to the
  other who does not, it is), which is the whole point of ⟦s20⟧ (*casum … non re, sed opinione metitur*). Faithful English kept, "if one knows
  otherwise", gloss beside it (Pattern 18; E13: the author's own sentence settles it). **For the blind read and the orchestrator** (confirm,
  or withdraw to a crux).

### Printing differences and plate marks (E11; no marker, no patch)
- **1155C 0036 ⟦p2⟧ ⟦s4⟧** ours and w3 *ab oratoria facultate* (= TEI), w2 p571 *ab oratorio facultate*. Ours construes; nothing changes.
- **1156D 0036 ⟦p2⟧ ⟦s22⟧** ours *si nihil oratione aliud agimus* (= TEI), w2 p571 *orationes*. Ours construes.
- **1157A 0036 ⟦p2⟧ ⟦s25⟧–⟦s26⟧** ours *queruli*, *ferre nolimus* (= TEI), w2 p572 *querili*, *fere nolimus*. Ours construes.
- **1157B 0036 ⟦p3⟧ ⟦s1⟧** ours *copia . in vestris* (a point or a worn comma, then lower case), w2 p572 *copia, in* (= TEI). English as the TEI.
- **1156D 0036 ⟦p2⟧ ⟦s24⟧** ours *possunt;* with a stray raised mark, w2 *possunt,* (= TEI). **1158D** ours *oratoribus'* a stray mark.
- p585/w2 p571 lower section: w2's gutter letters stand on other lines (B beside *Fore quosdam*, its own line breaks): a reset, not a variant.
- Worn sorts, TEI sound: p584 *fac t*, *e,t*, *percute:e*; p585 *in Topic s* (*Topicis*), *reperiri|quiddam* (stray mark), *crimèn*; p586 *has'as*
  (*hastas*), *tradid runt*, *cogni'is*, *perit:s*.

### Sense, as printed (no marker)
- **0035 ⟦s3⟧** *non fere variatur* "hardly varies" (stint 16 *non fere*). *facilioribus mutationibus* "by quite easy changes".
- **0035 ⟦s6⟧** the anchor [1151A] stands after *statuas* in the Latin (*similes statuas [1151A] format*); in the English after "statues not very
  similar [1151A]" (the English order puts the verb first). *tum … tum* "at one time … at another" (stint 16). *efficientia* "effecting".
- **0035 ⟦s8⟧** *materiae potius applicatur* "it is applied rather to the matter" (*applicare*: the blame laid on the matter); *diuturnitate
  habendi* "by long continuance of having" (the etymology of *habitus* from *habere* kept visible).
- **0035 ⟦s9⟧** *habitus … consuetudine quadam collectus est* "habit … has been gathered by a certain custom": *colligere* literal gathering,
  "gather" (logged per the *colligere* practice; not "infer"). *propria ratione* "their own account".
- **0035 ⟦s11⟧** *judicii ratione* "the reason of judgement" (*ratio* by sense, the faculty).
- **0035 ⟦s12⟧** *qui tametsi boni aliquando habet judicium, nunquam tamen ejus rei quam efficit notionem relinquit* "which, even though it
  sometimes has a judgement of the good, yet never leaves behind the notion of that thing which it effects": as printed (one might expect
  "not of the good"; both printings carry no negative at this site, nothing supplied). *funditus mente capiuntur* "are utterly taken in mind"
  (the Latin idiom for the insane, kept literal). For the blind read.
- **0035 ⟦s14⟧** *aeque incerta … atque* "as uncertain as".
- **0035 ⟦s15⟧–⟦s16⟧** *solis defectus lunaeve* "the failings of the sun or of the moon" (eclipses; *defectus* literal, new row); *quae …
  administratur* singular as printed, "which is administered". ⟦s16⟧ *An casus quidem putaretur …* closes with a point on the plate (= TEI), not
  a question; rendered as a statement, "Or rather, it would indeed be thought chance …" (the verifier's question-mark count kept equal).
- **0035 ⟦s17⟧** the order of the Latin (*non quod videretur …, sed quid omnino … esset diffinitionis rationem monstrabat*) recast so that the
  object *rationem* governs both members: "was showing the account of the definition, not of what might seem …, but of what …".
- **0035 ⟦s18⟧** *certis de causis* "from definite causes" (*certus* "definite", as 0035 ⟦s43⟧ *certam … utilitatem*).
- **0035 ⟦s22⟧** *nec de fortuna ipsa, quorum eventum causa sit, monstrat* "he does not show, concerning fortune itself either, of what things it is
  the cause of the outcome": *eventum* accusative with *causa sit* does not construe word for word; rendered by the sense of the clause, nothing
  supplied. For the blind read.
- **0035 ⟦s23⟧** *Nec me saevae hominum mentes arrogantiae notent* "Nor let the fierce minds of men brand me with arrogance" (*arrogantiae*
  genitive of the charge with *notare*, not with *saevae*); *Tullianis sententiis* "Tullian thoughts" (rhetorical *sententia*, §0); *compensem*
  "I set in the balance against them".
- **0035 ⟦s26⟧** *secundo Tusculanarum disputationum libro* "in the second book of the *Tusculan Disputations*" (italic as a title).
- **0035 ⟦s28⟧** *quod verisimile occurrit* "what has met us as likely".
- **0035 ⟦s29⟧, 0036 ⟦p2⟧ ⟦s22⟧** *quae malum ratio est* "what reason, plague take it, is there" (*malum* the interjection, as in Cicero; both sites
  alike; new row).
- **0035 ⟦s30⟧** *ex Aristotelis secundo Physicorum volumine* "from the second volume of Aristotle's *Physics*"; *advertisse* "noted";
  *quae sunt profundiora naturae* "things which are the more profound of nature" (as printed); *pigrescere ac dilassari* "grow sluggish and
  wearied out"; *ut ad legendum studiosos teneat, nullum cogat ignavum* "holds the studious to reading, and compels no idle man".
- **0035 ⟦s31⟧** *sors* "lot" (new row).
- **0035 ⟦s32⟧** anchor [1152D] after *quadrupes* in the Latin; English "a horse is born four-footed [1152D]" (the word order of English).
- **0035 ⟦s43⟧** *respiciunt* "look back upon" (stint 7); *momenta* "movements".
- **0035 ⟦s44⟧, ⟦s46⟧–⟦s48⟧** *casus lapidis* "the fall of the stone": *casus* literal, "fall", where the Latin plays on the word; ⟦s48⟧ *incertis
  casibus* "uncertain chances" (the glossary's sense). The pun cannot be kept in English; logged.
- **0035 ⟦s49⟧** *extra tamen accidit* "yet … happens outside" (*extra* "outside", stint 16).
- **0035 ⟦s50⟧** *et voluntates consuetudo ministrat* "custom both supplies wills" (*ministrare* "supply", as 0036 ⟦p3⟧ ⟦s2⟧ *hastas ministrant*
  "supply spears"); *peritia* "skill" (§0).
- **0035 ⟦s54⟧** *habilitas* "aptitude", *habiles* "apt" (new rows).
- **0035 ⟦s55⟧** *Sed natura inter perspicuas causas ponitur, quae judicio quoque conjuncta est* "But that nature is placed among the perspicuous
  causes which is joined also to judgement" (the relative restricts *natura*; "that … which" carries it).
- **0035 ⟦s57⟧, ⟦s73⟧, ⟦s76⟧** *ignorans* "unknowing" (the participle; kept apart from *ignoratus* "unwitting", stint 16); *peremerit* "has slain".
- **0035 ⟦s59⟧** *Prior vero necessitas jam talis est* "But the former necessity now is such" (after the patch).
- **0035 ⟦s61⟧** *Voluntatem … secrevit* "will he separated".
- **0035 ⟦s67⟧** *machinamentum* "contrivance" (new row); *caedis accusetur* "is accused of slaying"; *ignorantia* "ignorance" (⚑ the third Latin
  word the work renders "ignorance", with *ignoratio* and *inscitia*; English cannot keep them apart without coining; logged, as stint 16 did
  for *ignoratio*). The quotation *Si telum manu fugit magis quam jecit* in stint 16's English for the lemma ("If the weapon has fled from the
  hand rather than he has thrown it").
- **0035 ⟦s71⟧** *intantum … ut* "so far … that"; *discretio* "distinction" (stint 9).
- **0035 ⟦s73⟧** the Cicero quoted as stint 16's lemma English ("Yet they have such great motions that the things which are voluntary seem
  either at times necessary, or certainly unwitting"); *rationis retinaculis* "the reins of reason"; the semicolons kept: "unknowing; as when
  one transgresses unknowing by chance, …; or does it knowing". *delinquere* "transgress", ⟦s76⟧ *delictum* "transgression" (new rows; *culpa*
  stays "fault").
- **0036 ⟦p2⟧ ⟦s1⟧** *in Topicis* "in the *Topics*" (§0, the book meant); *quia inter logicam disputationem physicam interposuit* "because he has set
  physics in among a logical disputation": third person as printed (Boethius of himself, or of the work's author; nothing supplied); *Patrici*
  vocative, Patricius (§1).
- **0036 ⟦p2⟧ ⟦s12⟧** *artificialiter vestigentur* "be tracked out with art" (*vestigare* "track", as ⟦p4⟧ ⟦s4⟧); *sub exempli notatione* "under
  the notation of an example" (§0 *notatio*).
- **0036 ⟦p2⟧ ⟦s14⟧** *qui ab Aristotele topica vocati sunt* "which were called 'topica' by Aristotle": the plate prints *topica* lower-case,
  roman, the word cited, not the book; kept Latin in quotation marks (§0's cited-word rule), not italic *Topics*.
- **0036 ⟦p2⟧ ⟦s19⟧** Cicero's definition in the work's established English (stint 2 and after): "An argument is a reason which produces assurance
  for a doubtful matter."
- **0036 ⟦p2⟧ ⟦s21⟧–⟦s22⟧** *oratio* "speech" (§0); *sententiarum gravitas* "the weight of thoughts".
- **0036 ⟦p2⟧ ⟦s25⟧** *provectus suos culpare volentium quibus provectibus proficerent* "wishing to blame their own advancements, by which advancements
  they would profit" (the repeated noun kept); ⟦s26⟧ *antiqua … aetas* "the ancient age".
- **0036 ⟦p3⟧** lemma: *in magnis quidem causis vel oratorum vel philosophorum* "in great cases indeed, whether of orators or of philosophers"
  (§0 *causa* split: the forensic/rhetorical case; *causarum locus* stays "the place of causes"); *in vestris* "in yours" (plural, the jurists,
  §1); *privata … judicia* "private trials" (§0 forensic); *prudentia* "prudence" (new row); *hastas ministrant* "supply spears"; *ex fide bona*
  and *ut inter bonos bene agi oportet* in quotation marks inside the italic, as the formulae "added" to the trial; *arbitrium rei uxoriae*
  "the arbitration of the wife's estate" (⚑ *arbitrium* departs here from stint 6's "decision": this is the named action, the arbitration;
  *res uxoria* "the wife's estate", stint 12's *res* of property); *quid melius, aequius* "what is better, more equitable"; ⟦s4⟧–⟦s7⟧ *Illi
  dolum malum, illi fidem bonam, illi aequum bonum, illi quid socium socio. … tradiderunt* "They malicious fraud, they good faith, they the
  equitable good, they what partner to partner. … they have handed down": *illi* nominative, the subject of the closing *tradiderunt*, the
  members verbless as printed (one verb for the whole list); *curasset* "had cared for"; *alterum alteri praestare* "furnish, the one to the
  other" (*praestare* "furnish"; stint 11's *fidem praestare* "keep faith" is the fixed phrase); *de consultationibus suis* "about their
  consultations". The anchor [1157C] after *argumentorum* in the Latin; English "the places of arguments [1157C]".
- **0036 ⟦p4⟧ ⟦s2⟧** *multa … copia* "much abundance" (the lemma's *magna … copia* "a great abundance"; each as printed).
- **0036 ⟦p4⟧ ⟦s3⟧** *his … illis* "these … those" (the philosophers, the orators).
- **0036 ⟦p4⟧ ⟦s8⟧** *Sed ut … videatur* purpose: "But that M. Tullius … may be seen to have given almost everything to Trebatius, he shows …";
  *juris … consultis* "those learned in law" (§0 *consultus juris*); the Cicero as printed, *subtilius [1158A] certe atque acutius … tractari
  potest* "it can more subtly certainly and more acutely be treated" (the order kept around the anchor).
- **0036 ⟦p4⟧ ⟦s9⟧** *enitere* "shine forth" (*enitere*, not *eniti*).
- **0036 ⟦p4⟧ ⟦s10⟧** *maximeque in illis negotiis; hic causarum locus examinabitur, in quibus bonae fidei judicia nectuntur*: the semicolon is the
  plate's (= TEI); the *in quibus* clause belongs to *negotiis* across it. Rendered with the printed semicolon, "and most of all in those affairs;
  here the place of causes will be examined, in which trials of good faith are bound" (*nectere* "bind", stint 14). For the blind read.
- **0036 ⟦p4⟧ ⟦s12⟧** *statuitur quibus, quidque de causis administratum sit*: the comma is the plate's, but *quibus … de causis* is one phrase;
  rendered by the construing sense, "it is settled from what causes each thing has been [1158B] administered" (the anchor, after *de* in the
  Latin, set before the verb). For the blind read.
- **0036 ⟦p4⟧ ⟦s15⟧** *matrimonio constante* "while the marriage stands"; *in uxoris jure* "in the right of the wife".
- **0036 ⟦p4⟧ ⟦s16⟧–⟦s20⟧** *quod melius aequius* "what is better, more equitable"; *aequius melius* "more equitable, better" (each in the printed
  order); *sextans* "a sixth" (stint 6's plural *sextas* "the sixths"; here singular as printed).
- **0036 ⟦p4⟧ ⟦s23⟧** *Illi enim, inquit, dolum malum, …, quid vir uxori, quid uxor viro tradiderit* "For they, he says, malicious fraud, …, what
  the husband to the wife, what the wife to the husband has delivered": Boethius's paraphrase has the singular *tradiderit* governing only the
  last members, so *illi* has no verb of its own (verbless as printed, nothing supplied); *tradere* "deliver" here (the dowry), the lemma's
  *tradiderunt* "handed down". *ad posteriora causae sunt* "are causes to the later things". For the blind read.
- **0036 ⟦p4⟧ ⟦s24⟧** *verbi gratia* "by way of example"; *in uxoris ac viri causa* "in the case of wife and husband" (§0 forensic *causa*);
  *mandato rei cui mandaverit, obligatus esse judicandus est* "he is to be judged to be bound by the commission of the thing to him whom he has
  commissioned"; *mandator* "commissioner", *susceptor* "undertaker" (new rows).
- **0036 ⟦p5⟧** lemma: *ille locus est qui efficitur ex causis* "that place which is effected from causes"; *denuntiant* "announce".

### Glossary additions (stint 17; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *constans; inconstans; mutatio* | constant; inconstant; change | 1150D |
| *monstrosus; diuturnitas habendi* | monstrous; long continuance of having | 1151A |
| *defectus (solis, lunae)* | failing (of the sun, of the moon) | 1151C |
| *sors* | lot | 1152C |
| *quae malum ratio est* | what reason, plague take it, is there | 1152B, 1156D |
| *Tusculanae disputationes; Physica (Aristotelis)* | the *Tusculan Disputations*; the *Physics* | 1152A, 1152C; italic as titles |
| *habilitas; habilis* | aptitude; apt | 1153D |
| *ignorans; ignorantia* | unknowing; ignorance | 1154A, 1154C (*ignoratus* "unwitting"; ⚑ *ignorantia* the third "ignorance", with *ignoratio*, *inscitia*) |
| *machinamentum; caedes* | contrivance; slaying | 1154B–C |
| *delinquere; delictum* | to transgress; transgression | 1155A, 1156A (*culpa* "fault") |
| *cupiditas; honestas* | desire; honesty | 1156A |
| *vestigare; notatio exempli* | to track; the notation of an example | 1155D, 1157C |
| *topica (Aristotle's word, lower-case)* | "topica" | 1156B (cited Latin, not the title) |
| *prudentia; hasta; consultatio* | prudence; spear; consultation | 1157A–C |
| *arbitrium rei uxoriae; judicium uxoriae rei; res uxoria* | the arbitration of the wife's estate; the trial of the wife's estate; the wife's estate | 1157B, 1158A–B (⚑ *arbitrium* "arbitration" here, the action; stint 6 "decision" elsewhere) |
| *quod melius aequius; aequum (et) bonum; sextans* | what is better, more equitable; the equitable (and) good; a sixth | 1157B, 1158B–C |
| *mandator; susceptor (negotii); negotia (aliena) curare* | commissioner; undertaker (of the business); to care for (another's) affairs | 1157B, 1158D |
| *contrahentes; litigantes; stipulationes strictae* | the contracting parties; the litigants; strict stipulations | 1158A |
| *matrimonium; divortium; dos* | marriage; divorce; dowry | 1158B |

**placitum sites:** none in 0035–0036 (none in the work, §0). 0035 ⟦s25⟧ *si eis M. Tullius … nimium placet* is the ordinary verb, "pleases
 them overmuch", not the *placitum* term; logged.

**consecutio sites (ruling):** none in 0035–0036. *consequamur* 0036 ⟦p2⟧ ⟦s26⟧ "attain" (the verb, not the logical term).

**colligere sites:** 0035 ⟦s9⟧ *collectus est* "has been gathered" (literal, logged). *conclusit* 0036 ⟦p4⟧ ⟦s25⟧ "concluded"; *concludendum* ⟦s5⟧.

### Polarity read (own, stint 17)
Every *non / nec / neque / nisi / ne / nullus / nihil / nunquam / minime / sine / praeter* in 0035–0036 checked against the English: 0035 ⟦s3⟧
*non fere* "hardly"; ⟦s5⟧ *nisi … obstet*; ⟦s6⟧ *non admodum similes … non est … non potest … non aequaliter*; ⟦s8⟧ *non naturae vitio … non ita
potuit … nec mutabile*; ⟦s9⟧ *non tam … quam … non ratione*; ⟦s10⟧ *non sunt constantia*; ⟦s12⟧ *non ignorat … nunquam tamen … nulla voluntas*;
⟦s15⟧ *non videtur integra*; ⟦s16⟧ *non possent … nullo quidem modo*; ⟦s17⟧ *non quod … minime perspexissent, sed*; ⟦s18⟧ *non posse … nulla ratione*;
⟦s20⟧ *non re, sed opinione*; ⟦s21⟧ *non sit eventus*; ⟦s22⟧ *non determinat … nec de fortuna*; ⟦s23⟧ *Nec … notent … non nostra, sed*; ⟦s24⟧ *non
personarum … sed … nec odisse potius … quam*; ⟦s26⟧ *ut scribi contra nos nolimus* "so far are we from not wishing" (both negatives carried);
⟦s27⟧ *nunquam … nisi*; ⟦s28⟧ *nec ultra … sine pertinacia … sine iracundia*; ⟦s30⟧ *non est … invidendum … neque pigrescere … nullum cogat*;
⟦s32⟧ *nihil interest*; ⟦s33⟧ *nihil habet … neque … ac non semper, nisi*; ⟦s34⟧ *non est*; ⟦s35⟧ *Ne … quidem … nullus*; ⟦s36⟧ *Nec vero … non
videntur*; ⟦s38⟧ *minime* "not at all"; ⟦s39⟧ *nullis usibus*; ⟦s49⟧ *nec ab eo fine*; ⟦s51⟧ *in non perspicuis*; ⟦s52⟧ *nulla ratio*; ⟦s54⟧
*Neque … nisi forte*; ⟦s56⟧ *non volumus … ne si velimus quidem* "not even if we should will"; ⟦s58⟧ *non quod … non potuisset, nisi … non idcirco*;
⟦s59⟧ *nulla voluntas … ne id quod cupit efficiat* "lest it effect"; ⟦s60⟧ *nulla … non cadendi* "not to fall" *… quo non vult*; ⟦s64⟧ *neque …
jecisset*; ⟦s65⟧ *Neque jecit*; **⟦s66⟧ *Si autem non ignorasset, non percutere potuisset* "if he had not been ignorant, he could have not struck":
the second *non* governs *percutere*, not *potuisset* (he could have refrained); carried literally, not resolved to "he could not have struck",
which would reverse it**; ⟦s67⟧ *si alia non suppetit … non voluntati … sed*; ⟦s70⟧ *non fugienda … non appetenda*; ⟦s71⟧ *neque … aliter … nisi
… ut nollet … non inter voluntarias, sed*; ⟦s74⟧ *non pugnat*; ⟦s75⟧ *nulla … nequit … nulla*; ⟦s76⟧ *sine dubio … non possit … nulla … non
habent … nullo modo*. 0036 ⟦p2⟧ ⟦s1⟧ *non dubitaverim*; ⟦s2⟧ *non existiment*; ⟦s3⟧ *neque decipi … neque ullo modo*; ⟦s11⟧ *nemo … nisi*; ⟦s15⟧
*non uno modo*; ⟦s18⟧ *non cujuslibet … sed tantum*; ⟦s22⟧ *nihil … aliud … nisi*; ⟦s23⟧ *sine*; ⟦s24⟧ *nisi*; ⟦s25⟧ *Neque ita cursim*; ⟦s26⟧
*neque … nec … nolimus*; ⟦p3⟧ ⟦s1⟧ *si non uberior*; ⟦s8⟧ *non modo … sed*; ⟦p4⟧ ⟦s6⟧ *neque … neque … praeter … sine*; ⟦s8⟧ *non tam*; ⟦s11⟧ *vix …
nisi*; ⟦s12⟧ *non strictas … sed*; ⟦s16⟧ *non esset*; ⟦s17⟧ *non tantum … verum etiam … non tam … sed*; ⟦s19⟧ *nihil*; ⟦s25⟧ *non defuturam*. All
carried; no litotes resolved. No printed reversal found.

### Owed to stint 18
- **Page split at the boundary:** p587 below the 1159A lemma (*Omnia quae ad se referuntur recte dicuntur esse conjuncta …*, the opening of chunk
  0037, to the foot of the left column, and the whole right column 1160) is NOT collated; stint 18 collates it (p587 foot already viewed: no
  notes; corners 1159/1160 read).
- For the blind read: 0035 ⟦s21⟧ (`[cj:]` *aliter* / *alter*); 0035 ⟦s12⟧ *boni aliquando habet judicium* (no negative, as printed); 0035 ⟦s22⟧
  *quorum eventum causa sit* (by sense; w2 p569 the same); 0035 ⟦s66⟧ "he could have not struck" (polarity); 0036 ⟦p3⟧ ⟦s4⟧–⟦s7⟧ the verbless *Illi …* list with
  *tradiderunt*; 0036 ⟦p4⟧ ⟦s10⟧ the printed semicolon; ⟦s12⟧ *quibus, quidque de causis* (by the construing sense); ⟦s23⟧ verbless *illi*;
  0036 ⟦p2⟧ ⟦s1⟧ third-person *interposuit*.

### Questions for the orchestrator
- 0035 ⟦s21⟧: a `[cj:]` (*aliter* read *alter*) on the sentence's own *alter … alteri … alter* pairing; confirm, or withdraw to a crux.
- 1157B: one of the seven patches is punctuation only (*debent.* toward w2, first printing two copies without the point). Fold it, or leave the
  TEI and let the English carry the point.
- *arbitrium rei uxoriae* "the arbitration of the wife's estate" departs from stint 6's *arbitrium* "decision" by sense (the named action);
  confirm the split.

## Stint 18 (chunks 0037–0039, 1159B–1166D, 3,395 Latin words; p587 below the 1159A lemma–p590 to 1166D collated word by word)

### Collation result
p587 left column below the 1159A lemma (owed from stint 17: *Omnia quae ad se referuntur recte dicuntur esse conjuncta …*) and the whole
right column (col. 1160), pp. 588 and 589 whole, and p590 whole, read at 300 dpi against the chunk text (600 dpi at 1159C and for the Greek
at 1165B–C), corners first (1159/1160, 1161/1162 with the right corner printed *1102*, a worn 6, 1163/1164 worn, 1165/1166; running heads AN.
MANL. SEV. BOETII / IN TOPICA CICERONIS COMMENTARIA. LIB VI.; signature PATROL. LXIV. 37 at the foot of p588). Column marks A–D where the TEI
anchors them (each within its line). No figures. **No foot notes on any of the four pages** (each foot viewed whole; p590's right foot carries
an ink blot, not text). Greek at 600 dpi = TEI: 1165B κατ' ἀντίλεξιν, ὡς τύπος, ἐννοηματικὴ; 1165C ποιώδης, ὑποτύπωσεις (as stint 1 listed).
Four TEI readings → PENDING patches (below); two `[cj:]`, one `[sic:]`; otherwise the TEI is the plate word for word. Every variant site re-read
on the second printing (w2 p573 = 1159/1160, p575 = 1163/1164, p576 = 1165/1166 with its left margin clipped and its running head LIB. IV.;
map (col − 13)/2 holds) and on the third copy of the first printing (w3 p586 = 1159/1160, p588 = 1163/1164, p589 = 1165/1166; map (col + 13)/2
holds).
**Setting.** Lemmata italic, indented, each its own paragraph: 1159B–1160A *Reliquus est comparationis locus … quod sequitur igitur.* (0037 ⟦p2⟧,
running over the column turn to the top of 1160); 1164A–B *Perfecta est omnis argumentorum inveniendorum praeceptio … quaerenda sit.* (0039
⟦p1⟧); 1166B–C *Sed quoniam ita a principio divisimus … prodesse possimus.* (0039 ⟦p3⟧); 1166D *Haec ergo argumentatio … ad faciendam fidem.*
(0039 ⟦p5⟧). All kept wholly italic, sentence by sentence as 0036. Cicero quoted inside the prose (1163C–1164A, the *Si consilio juvare cives*
syllogism; 1164A *Atqui primum est*) is ROMAN on the plate and roman in the English. Commentary paragraphs roman, indented.
**Page split at the end: none owed.** Chunk 0039 ends at 1166D with the lemma *… ad faciendam fidem.*; p590's last line below it, *Extrinsecus
positum argumenti locum, quem M.* (the opening of chunk 0040), was collated too (= TEI) and the foot viewed. Stint 19 begins on p591 (1167/1168).

### PENDING TEI patches (stint 18; the English renders the construing reading; no marker)
- **1159C** (0037 ⟦p2⟧ ⟦s4⟧, lemma) *ipsis etiam utilibus, proclavia laboriosis* → *proclivia*. Ours (600 dpi) and w3 p586 print *procl.via*: an
  *i* whose dot is set low beside a short stem (a broken or loose sort), no *a*; w2 p573 prints *proclivia* clean; Boethius's own commentary
  prints *proclivia* (1161B, twice with *proclivi*). The TEI's *proclavia* is the digitizer's guess at the broken sort, a non-word. English
  "downhill things". Proposed patch: `{"col":"1159C","find":"utilibus, proclavia laboriosis","replace":"utilibus, proclivia laboriosis"}`.
- **1163A** (0038 ⟦s59⟧) *ex affectione videntur es e meliora* → *esse*. Ours and w3 p588 print *es e* with a blank where the second *s*
  stands (a dropped sort, first printing, two copies), = TEI; w2 p575 prints *esse*. E11 (stint 17's 1154A *ne essitas* class). English "to be".
  Proposed patch: `{"col":"1163A","find":"videntur es e meliora","replace":"videntur esse meliora"}`.
- **1166D** (0039 ⟦p4⟧ ⟦s2⟧) *plurimis pro utura conscriberet* → *profutura*. Ours and w3 p589 print *pro utura* (the *f* not set; w3 a stray
  mark in the gap), = TEI; w2 p576 prints *profutura*. E11. English "to be of profit". Proposed patch:
  `{"col":"1166D","find":"plurimis pro utura conscriberet","replace":"plurimis profutura conscriberet"}`.
- **1166D** (0039 ⟦p5⟧ ⟦s1⟧, lemma) *argumentatio quae dici ur artis expers* → *dicitur*. Ours and w3 p589 print *dici ur* (the *t* not set),
  = TEI; w2 p576 prints *dicitur*. E11. English "is called". Proposed patch:
  `{"col":"1166D","find":"quae dici ur artis expers","replace":"quae dicitur artis expers"}`.

### Markers
- **1159D, 0037 ⟦p2⟧ ⟦s8⟧ (lemma) `[cj: *Parum*; read *Parium*, "the comparison of equals"]`.** *Parum autem comparatio nec elationem habet, nec
  submissionem; est enim aequalis*: *Parum* in all three copies (ours p587, w3 p586, w2 p573; clean, mid-line), = TEI. *Parum* ("too little") is a
  real word, so no `[sic:]`; but the faithful English ("But too little comparison has neither elevation nor lowering") breaks the lemma's own
  scheme (*majora, minora, paria*: ⟦s2⟧ *aut paria dicuntur*), and Boethius's own commentary on this very sentence reads *Parium vero nulla
  discretio est. Neque enim quod par est, aut intentionem sumere, aut remissionem potest* (1163B, 0038 ⟦s62⟧–⟦s63⟧). Class of 1131D / 1141D
  (printed sense contradicted by the work's own exposition). Faithful English kept, gloss beside it (Pattern 18; italic closed around the marker,
  as 0031 ⟦s8⟧). **For the blind read and the orchestrator.**
- **1165A, 0039 ⟦p2⟧ ⟦s22⟧ `[sic: *ambigitu*]`.** *Is vero locus qui in ipsis de quibus ambigitu positus est*: ours (300 dpi) and w3 p589 print
  *ambigitu* with a blank after it (the *r* not set), = TEI; **w2 p576 prints *ambigitus*, also a non-word** (a different defect in the other
  setting). No printing construes, so E11 cannot apply; a non-word on the plate in both printings takes `[sic:]` with the sense beside it (stint
  7 *relatiotionem*, stint 13 *Repugantia*, *perititiam*): "about which there is doubt [sic: *ambigitu*]" (*de quo ambigitur* "about which there
  is doubt", 0014, 0021, and the lemma ⟦p3⟧ ⟦s1⟧ two columns on). Nothing governed is lost. ⚑ For the orchestrator: if a dropped sort (a gap,
  not a wrong letter) should rather be a PENDING patch to *ambigitur* (as 1154A *ne essitas*, where w2 was sound), the English stands either way.
- **1166B, 0039 ⟦p2⟧ ⟦s46⟧ `[cj: *in scientia*; read *inscientia*, "in ignorance"]`.** *Necessariarum pars in vi, pars in scientia posita est*:
  both printings break the line after *in* with no hyphen (*pars in | scientia*: ours p590, w2 p576 alike; w3 = ours), = TEI. As divided the words
  construe ("placed in knowledge"), so the 2026-12-04 line-break ruling (join only where one word alone construes) does not license a silent join.
  But the sense reverses the work's own division: these are the *ignoratae* causes (⟦s44⟧–⟦s45⟧ *aliae ignoratae. Ignoratarum pars in casu, pars in
  necessitate*), and Boethius's exposition of that necessity at 1154A (0035 ⟦s56⟧–⟦s59⟧) splits it into the force of nature (*validiore necessitate
  constringitur*) and the unknowing act (*ut aliquis ignorans jacto … lapide*): force and ignorance, never knowledge. Polarity-class, like 0035
  ⟦s66⟧'s question but here the printed word itself carries the reversal. Faithful English kept, "part in knowledge", gloss beside it (Pattern 18;
  E13: the author's own exposition settles it). **For the blind read and the orchestrator** (confirm, or withdraw to a crux).

### Printing differences and plate marks (E11; no marker, no patch)
- w2's running head on p576 (1165/1166) reads LIB. IV. (ours LIB VI.): the running-head difference stint 1 logged.
- p588 right corner printed *1102* for 1162 (a worn 6); p589 corners worn.
- Worn sorts, TEI sound: p587 *recte-|que ,ai',* (= *recteque, ait,*), *pl..ribus*, *compa atione*, *conclu luntur*, *elation.m*, *quam!quae*; p588
  *pulchritud.nis*, *ne:essariis*, *me'ior*, *immot.*, *indig:t*, *comparat.*, *plur bus*, *mult.s*; p589 *pro.osita*, *loci.*, *pa.ia*, *jur.s*,
  *vocabu'o*, *jit* (= *ut*); p590 *partitionè* (stray mark over the e), *cumquo* (= *cumque*), *negli.entiam*.

### Sense, as printed (no marker)
- **0037 ⟦p1⟧ ⟦s1⟧** *quod si causa alicujus causa est, non alterius, nisi sui effectus est causa* "for if a cause is the cause of something, it is the
  cause of no other except of its own effect" (*non … nisi* carried). *ab effectis locus* "the place from effects" (tier ruling (6)).
- **0037 ⟦p1⟧ ⟦s2⟧** *ubertas* "richness" (new row; kept apart from *copia* "abundance", stint 3, and *uber* "abundant", 0036). *aequantur* "are
  equalled" (stint 9).
- **0037 ⟦p1⟧ ⟦s3⟧** *causa praeter effectum esse non potest* "a cause cannot be apart from its effect"; *cum sit causa super effectum* "since the
  cause is over the effect" (as printed); *plurima contrahuntur* "very many are drawn together" (*contrahere* by sense; stint 9's "contract" is of
  quantity, stint 5's legal "be contracted"; logged).
- **0037 ⟦p1⟧ ⟦s4⟧** *Nam sicut cujuslibet effectus potest causa tractari, si ex qualibet causa potest, qui sit eventus ostendi, recteque, ait, …*:
  *si* as printed (one might expect *sic* to answer *sicut*; both printings *si*, clean), so the *sicut* clause has no main clause of its own and
  runs on into *recteque, ait*; rendered literally, "For just as the cause of any effect whatever can be handled, if from any cause whatever it
  can be shown what the outcome is, and rightly, he says, …". Nothing supplied. *in praedicamentis* "in the categories" (stint 7). For the blind read.
- **0037 ⟦p2⟧** lemma: *genus et exemplum … positum est* singular verb kept ("has been set down"); *tractatio* "handling" (stint 15); *spectantur*
  "are regarded"; *affectio* "affection" (new row, 7781's rendering of the same word; it keeps the tie to *affecta* "things disposed" and
  *affectus* that runs through the work); *quaeque plures imitentur et faciant* "those which more people imitate and do" (*plures* the subject;
  Boethius's paraphrase 0038 ⟦s18⟧ *quod plures imitentur ut faciant*); *proclivia* "downhill things" (new row; after the patch), Boethius's own
  *proclivi facilique itinere* "by a downhill and easy route" (0038 ⟦s25⟧); *ratione vigentia* "things thriving in reason" (0017 *vigere*
  "thrive"); *rationis expertibus* "void of reason" (*artis expers* "void of art", 0039 ⟦p5⟧); *possis* "thou canst" (§1 thou);
  *Principum commoda* "the advantages of the chief men"; *ab optimo quoque* "by each of the best"; *elatio / submissio* "elevation / lowering"
  (new rows); ⟦s9⟧ *at quod primum est, quod sequitur igitur* "but what is first is; what follows, therefore" (the dialecticians' formula, as
  Boethius parses it 0038 ⟦s75⟧–⟦s77⟧; the order of *igitur* kept). The anchor [1160A] after *ponendum* in the Latin, before "those who
  counsel" in the English (the page turns mid-sentence).
- **0038 ⟦s6⟧** *in aliqua locata extrinsecus affectione* "in some affection located from without" (§0 *extrinsecus* "from without").
- **0038 ⟦s7⟧** *ex aliorum quodammodo continentia* "from the containing, in a manner, of other things" (stint 2 *continentia* "containing");
  *circumstantium* "the things standing around it".
- **0038 ⟦s10⟧** *compensantur* "are set in the balance against each other" (stint 17 *compensem* "set in the balance against").
- **0038 ⟦s11⟧** *e regione locata* "located … as from opposite quarters" (stint 4 *e regione*).
- **0038 ⟦s13⟧** *quod in numero positum esse nullus ignorat* "which no one is ignorant is placed in number" (*ignorare* "be ignorant", the verb).
- **0038 ⟦s14⟧** *diuturnitas* "long continuance" (stint 17); *fatetur* "confesses".
- **0038 ⟦s18⟧** *quae in numero constare quis nesciat* "and who would not know that these consist in number": the relative *quae* rendered as a
  connective "and … these" (the double question as printed).
- **0038 ⟦s20⟧** *salus* "health" (stint 14); *judicium promimus* "we bring forth this judgement" (stint 9 *promere*).
- **0038 ⟦s27⟧** *appetitio* "appetition" (stint 16); *indigentia* "want" (stint 9); *expleant* "fill" (kept apart from *adimplere* "fill up",
  stint 13).
- **0038 ⟦s31⟧** *alienus* "another's" throughout (*illud alienum* "the latter another's"), not "foreign", to keep the lemma's *sua alienis*.
- **0038 ⟦s32⟧, ⟦s33⟧** *approbat* "approves" (stint 14 *approbatio* "approval": the place approves = confirms); *antecedunt* "antecede" (stint 13
  *antecedere*; here of rank).
- **0038 ⟦s34⟧** *quod his facile, illo aequo animo carere non possumus* "because these we can lack easily, that we cannot lack with an even mind":
  the first member's *possumus* is understood from the second (the Latin's ellipsis carried by English order; the negative governs only *illo*).
  For the blind read (polarity-adjacent; checked).
- **0038 ⟦s42⟧** *inertia* "inertness" (the want of art, against *ars*; new row).
- **0038 ⟦s47⟧** *Nec aliquid efficiens, nisi formam … susceperit* verbless as printed: "Nor effecting anything, unless it has received form …"
  (the matter is the subject carried from ⟦s46⟧). For the blind read.
- **0038 ⟦s52⟧** *si horum adversa videamus* "if we look at their adverse things" (stint 12 *adversa* "adverse").
- **0038 ⟦s53⟧** *pensetur* "is weighed" (*pensare* by sense; stint 6's legal "make good" is the damages sense; *perpendere* "weigh", stint 5).
- **0038 ⟦s54⟧** *id est ut reipublicae vel principibus non considerantes ut sese res habeat, sed quantum … adjuncta sit*: anacoluthon (*ut* with no
  verb, the participle unattached), rendered literally, "that is, so that, as to the commonwealth or the chief men, not considering how the thing
  holds in itself, but how much …". For the blind read.
- **0038 ⟦s55⟧** *statum* "state" (§0).
- **0038 ⟦s58⟧** *ad aliquid esse* "to be towards something" (stint 4); *ad alatum* "towards the winged".
- **0038 ⟦s60⟧** *quod tu melius re proposita monstrare contendas* "that which thou strivest to show to be better than the thing proposed"
  (*re proposita* ablative of comparison). The anchor [1163B] before *monstraveris* in the Latin; English "if thou show that he has agreed with
  thee, [1163B] and …" (English order puts the verb first; the anchor kept at the clause boundary).
- **0038 ⟦s63⟧** *intentionem … remissionem* "intension … remission" (degree; *intentio* "intent" elsewhere, stint 6, is the mind's aim; new row).
- **0038 ⟦s65⟧** *Nam quae vel numero, vel specie, vel vi, vel affectione fuerint, aeque paria esse dicuntur* "For things which have been either by
  number, or by species, or by force, or by affection, are said to be equally equal": *fuerint* without a predicate, as printed; nothing
  supplied. For the blind read.
- **0038 ⟦s67⟧** *una quaedam qualitas* "a certain one quality".
- **0038 ⟦s70⟧** *jurisperiti / periti juris* "those skilled in law" (§0); *valet* "avails" (stint 6); *blandiendum* "flatter".
- **0038 ⟦s72⟧** Migne's own *( Supple, …)*, the word *Supple* italic inside the parentheses (an editor's direction printed in the text):
  "(*Supply,* of equal glory ought to be those who counsel, …)", italic and parentheses as printed (Pattern 19: Migne's apparatus inside the
  text, not ours).
- **0038 ⟦s74⟧–⟦s78⟧** *lucet* "it shines", *lux est* "there is light" (stint 13); *Atqui / At* "but" (stint 13); *tantumdem est ac si*
  "is as much as if".
- **0038 ⟦s79⟧–⟦s80⟧** the reported conclusions in the infinitive (*pari gloria esse oratores …*; *pares esse …*) kept as reported speech, "that
  orators … were of equal glory", "that those who counsel and defend are equal" (tense as printed: *esse* after *dicebat / statuebat*).
  *jurisque consultos* "those learned in law" (§0 *consultus juris*).
- **0039 ⟦p1⟧** lemma: *ab affectis* in the list where Cicero's order (*a causis*, then the effects) and Boethius's own summary (0039 ⟦s31⟧ *alii a
  causa, alii ab effectis*) lead one to expect *ab effectis*: both printings print *ab affectis* (ours p589, w2 p575), = TEI. A real place name
  of the work ("from things disposed"), so the sentence is not reversed, only odd; translated as printed, no marker (the 1068C *affecta/effecta*
  class was a printing difference; here there is none). **For the orchestrator** (keep, or `[cj:]` as the 1141D class).
- **0039 ⟦p2⟧ ⟦s1⟧** *ad ampliorem doctrinae fidem approbandam reor* "I think … is to be approved for the ampler assurance of the doctrine"
  (*fides* "assurance", §0; *approbare* "approve"); *certa ratione* "by a definite method" (§0 *ratio* "method").
- **0039 ⟦p2⟧ ⟦s2⟧** *partitur* "partitions" (§0); *deducens* "leading down" (stint 5).
- **0039 ⟦p2⟧ ⟦s4⟧, ⟦s21⟧** *de quo quaeritur* "about which it is asked" (0014); ⟦s22⟧ and ⟦p3⟧ ⟦s1⟧ *de quo ambigitur* "about which there is doubt".
- **0039 ⟦p2⟧ ⟦s5⟧** the anchor [1164C] between *omittentem* and *divisionem* in the Latin; English "through a [1164C] division that omits nothing".
- **0039 ⟦p2⟧ ⟦s7⟧** *perspicue apparet* "it appears perspicuously" (stint 16 *perspicuus*); *discretio* "distinction" (stint 9).
- **0039 ⟦p2⟧ ⟦s8⟧** *voce … prodit* "sets forth by voice" (stint 13 *prodere*); *intellectus* "understanding" (§0 / 7771).
- **0039 ⟦p2⟧ ⟦s11⟧, ⟦s21⟧** *colligemus*, *colligatur* "we shall gather", "may be gathered" (literal summing-up, not inference; logged below).
- **0039 ⟦p2⟧ ⟦s13⟧, ⟦s17⟧, ⟦s19⟧** *accidentia* (adjectival, beside *substantialia*) "accidental"; ⟦s18⟧ *in accidentibus* "among accidents"
  (the noun, tier *accidens* "accident"); ⟦s19⟧ *accidentes* "accidental".
- **0039 ⟦p2⟧ ⟦s17⟧** *Est etiam substantiale, genus, …* singular verb as printed: "Substantial also is genus, species, …".
- **0039 ⟦p2⟧ ⟦s25⟧–⟦s27⟧** the definitions as Victorinus's list at 1099A–D (stint 9, 0017): Greek kept; *pandere* "lay open"; *subjicere nomen*
  "subjoin a name"; *praeter genus* "apart from the genus" (0017 "do not add the genus"); *collectio* "gathering" (stint 11's *collectio
  similitudinis*; not inference); *ad differentiam* "towards a difference" (0017's κατὰ διαφοράν kind); *per translationem* "through transference",
  *ex privatione contrarii*, *per indigentiam pleni*, *per proportionem* as stint 9; *per relationem* "through relation" (0017 *a relationibus*
  "from relations").
- **0039 ⟦p2⟧ ⟦s32⟧–⟦s33⟧** *suprema genera* "supreme genera"; *ultimas species* "last species" (stint 11 *ultimum genus* "last genus").
- **0039 ⟦p2⟧ ⟦s34⟧** *Similium* "of like things" (*a simili* "from the like", ⟦s31⟧; *similitudo* "likeness", §0).
- **0039 ⟦p2⟧ ⟦s37⟧** *existunt* "arise" (stint 12, stint 16 *existere*).
- **0039 ⟦p2⟧ ⟦s40⟧** *aliae sunt necessariae nihilo indigentes ut efficiant, aliae vero indigentes ut efficiant, aliae vero indigentes et non
  necessariae* as printed (three members; the second has no *necessariae*); nothing supplied.
- **0039 ⟦p2⟧ ⟦s42⟧** *non spontaneae* "not spontaneous" (new row); *ex perturbatione* "from perturbation" (stint 16).
- **0039 ⟦p2⟧ ⟦s44⟧–⟦s45⟧** *ignoratae* "unwitting" (stint 16). The anchor [1166B] after *necessitate* in the Latin, at the end of the English
  sentence.
- **0039 ⟦p2⟧ ⟦s50⟧** *nihil jurisconsultis est utilis* "it is of no use to jurisconsults"; *perfecto operi* "the perfected work".
- **0039 ⟦p3⟧** lemma: *vestras disputationes* "your disputations" (plural, the jurists, as 0036 ⟦p3⟧); *detur opera* "let pains be given";
  *recta studia* "right studies"; *tu is es* "thou art one" (§1 thou).
- **0039 ⟦p4⟧ ⟦s1⟧** *Ne locus nihil jurisperito profuturus negligentiam sui faceret* "Lest the place, being about to profit the man skilled in law
  nothing, should cause neglect of itself"; *reddit attentum* "renders … attentive" (0000); *idonee disputatum sit* "there has been fit
  disputation".
- **0039 ⟦p4⟧ ⟦s2⟧** the indirect statement *Neque enim hunc esse Trebatium, qui …* (still governed by ⟦s1⟧ *ait*) rendered as direct statement,
  "For Trebatius is not such a one as …", nothing supplied; *plurimum valens* "very powerful"; the anchor [1166D] between *ingenio* and
  *plurimum* in the Latin, English "in diligence and [1166D] talent"; *prodesse iis integrum posset* "it might be able, entire, to profit those";
  *beneficii nomine* "under the name of a favour"; *profutura* (after the patch) "to be of profit".
- **0039 ⟦p5⟧** lemma: *artis expers* "void of art" (0012/0013); *ad faciendam fidem* "to produce assurance" (§0).

### Glossary additions (stint 18; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *ubertas* | richness | 1159A (kept apart from *copia* "abundance") |
| *affectio (ad res aliquas / alias)* | affection (towards some / other things) | 1159B lemma (7781 "affection") |
| *numerus; species; vis* (of comparison) | number; species; force | 1159B lemma |
| *diuturnior; pervagatus; angustus; coarctatus; propagare* | longer-lasting; spread; narrow; squeezed; to propagate | 1159C, 1160C–D |
| *innatus; insitus; assumptus; adventitius; integer; contaminatus; vitiatus* | innate; inborn; assumed; adventitious; entire; contaminated; vitiated | 1159C, 1161A |
| *jocundus / jucundus; honestus; proclivis; laboriosus; desiderabilis; inchoatus* | pleasant; honest; downhill; laborious; desirable; begun | 1159C, 1161B |
| *ratione vigentia; rationis expers; animatus / inanimatus; artificiosus / inartificiosus* | thriving in reason; void of reason; animate / inanimate; artificial / inartificial | 1159C |
| *principes (in comparison)* | the chief men | 1159D |
| *elatio; submissio; intentio (of degree); remissio* | elevation; lowering; intension; remission | 1159D, 1163B |
| *pulchritudo; pulcher* | beauty; beautiful | 1160D (*species* stays "species"; stint 15's "beauty" for *species* at 1143A only) |
| *inertia* | inertness | 1162A |
| *exemplar* | exemplar | 1160A |
| *non spontaneus* | not spontaneous | 1166A |
| *praeceptio* | precept | 1164A lemma |
| *Supple* (Migne's direction) | *Supply* | 1163C (italic, in Migne's parentheses) |

**placitum sites:** none in 0037–0039 (none in the work, §0; no *placet* either).

**consecutio sites (ruling):** none in 0037–0039. *consequens* 0038 ⟦s80⟧ "the consequent"; 0039 ⟦s18⟧, ⟦s31⟧, ⟦s38⟧ *consequentia /
consequentibus / consequens* "consequents / consequent" (the place); none is *consecutio*.

**colligere sites:** 0039 ⟦p2⟧ ⟦s11⟧ *colligemus* "we shall gather"; ⟦s21⟧ *colligatur* "may be gathered" (the division summed up: literal,
logged). *conclusio / concludere* 0038 ⟦s73⟧, ⟦s77⟧; 0039 ⟦s49⟧ *partitionem conclusit* "concluded the partition".

### Polarity read (own, stint 18)
Every *non / nec / neque / nisi / ne / nullus / nihil / nemo / nondum / minime / sine / praeter* in 0037–0039 checked against the English: 0037
⟦p1⟧ ⟦s1⟧ *non alterius, nisi sui* "of no other except of its own"; ⟦s3⟧ *praeter effectum esse non potest*; ⟦s4⟧ *non potest, praeter*; ⟦p2⟧ ⟦s4⟧
*necessaria non necessariis, naturalia non naturalibus, artificiosa non artificiosis*; ⟦s5⟧ *non efficiens … eripi non possunt*; ⟦s8⟧ *nec … nec*
(with the `[cj:]` *Parum*). 0038 ⟦s3⟧ *non per se … sed*; ⟦s9⟧ *nullo modo*; ⟦s10⟧ *non in contrario*; ⟦s11⟧ *non possunt*; ⟦s13⟧ *nullus ignorat*
"no one is ignorant" (litotes kept); ⟦s17⟧ *quis non judicet*; ⟦s18⟧ *quis … non arbitretur … non sint … quis nesciat*; ⟦s20⟧ *non ad … nec
postremo … sed*; ⟦s25⟧ *nemo*; ⟦s27⟧ *non necessariis … non boni ratione, sed … nullus sapiens*; ⟦s28⟧ *cum non necessaria sint*; ⟦s29⟧ *sine eo
… nequit*; ⟦s30⟧ *non est necessarium*; ⟦s34⟧ *carere non possumus* (scope: *illo* only); ⟦s35⟧ *minime* "not at all"; ⟦s37⟧ *nondum … nisi*;
⟦s38⟧ *nullus dubitat*; ⟦s39⟧ *non necessaria … non fuerint necessaria*; ⟦s40⟧ *Non necessaria … negatione*; ⟦s41⟧ *non naturalibus*; ⟦s44⟧ *non …
solum, verum etiam*; ⟦s46⟧ *nihil efficit*; ⟦s47⟧ *Nec … nisi*; ⟦s48⟧ *nullo indiget*; ⟦s51⟧ *quis non intelligat … non possunt*; ⟦s53⟧ *non per
semetipsam, sed*; ⟦s54⟧ *non considerantes … sed*; ⟦s58⟧ *nihil … impedit*; ⟦s62⟧ *nulla discretio*; ⟦s63⟧ *Neque … aut … aut* "neither … nor".
0039 ⟦p1⟧ *nulla praeterea*; ⟦p2⟧ ⟦s1⟧ *nullum … nihil omisisse … nihil omnino*; ⟦s2⟧ *Nulla … non potest*; ⟦s4⟧ *nihil medium*; ⟦s5⟧ *nihil
omittentem*; ⟦s7⟧ *nihil relictum*; ⟦s15⟧ *Nec id dico … sed*; ⟦s24⟧–⟦s25⟧ *non propriae*; ⟦s27⟧ *non singulis, sed*; ⟦s35⟧ *non substantiales …
neque … neque*; ⟦s39⟧, ⟦s41⟧ *sine quibus … non*; ⟦s40⟧ *nihilo indigentes … non necessariae*; ⟦s42⟧ *non spontaneae*; ⟦s49⟧ *nihil … nullam*;
⟦s50⟧ *nihil … non … sed ne quid*; ⟦p3⟧ ⟦s1⟧ *nihil omnino*; ⟦s2⟧ *Neque … nihil nisi*; ⟦p4⟧ ⟦s1⟧ *Ne … nihil … non oportere*; ⟦s2⟧ *Neque … qui
… negligat, verum*. All carried; no litotes resolved. **Printed reversals: two, both `[cj:]`:** 1159D *Parum* (the lemma's comparison of equals)
and 1166B *in scientia* (knowledge for ignorance, against 1154A). One to watch without a marker: 0039 ⟦p1⟧ *ab affectis* (above).

### Owed to stint 19
- **Nothing at the boundary:** p590 is collated to its last line (chunk 0040's *Extrinsecus positum argumenti locum, quem M.*, = TEI) and its foot
  viewed; stint 19 begins on p591 (1167/1168).
- For the blind read: 0037 ⟦p2⟧ ⟦s8⟧ `[cj:]` *Parum*; 0039 ⟦p2⟧ ⟦s46⟧ `[cj:]` *in scientia* (POLARITY); 0039 ⟦p2⟧ ⟦s22⟧ `[sic:]` *ambigitu*;
  0039 ⟦p1⟧ *ab affectis* (as printed); 0037 ⟦p1⟧ ⟦s4⟧ *si* for *sic*? (anacoluthon as printed); 0038 ⟦s34⟧ ellipsis and negative scope; ⟦s47⟧
  verbless; ⟦s54⟧ anacoluthon; ⟦s65⟧ *fuerint* without predicate; ⟦s18⟧ relative as connective; 0039 ⟦p4⟧ ⟦s2⟧ indirect statement made direct.

### Questions for the orchestrator
- 1159D `[cj:]` *Parum* → *Parium* (all three copies print *Parum*; Boethius's own 1163B *Parium vero …*): confirm, or withdraw to a crux.
- 1166B `[cj:]` *in scientia* → *inscientia* (a line-break division without a hyphen in both printings; as divided it construes but reverses the
  work's own division of necessity): confirm, or withdraw to a crux.
- 1165A *ambigitu*: `[sic:]` (no printing construes: w2 *ambigitus*), or a PENDING patch to *ambigitur* as a dropped sort.
- 0039 ⟦p1⟧ lemma *ab affectis* where *ab effectis* is expected (both printings *affectis*): keep as printed (done), or `[cj:]`.

## Stint 19 (chunks 0040–0041, 1167A–1174A, 2,924 Latin words; pp. 591–593 whole and p594 top section collated word by word)

### Collation result
pp. 591, 592, 593 whole and p594's top section (1173A left, 1174A right, to *… non debita accedere.* over the double rule) read at 300 dpi
against the chunk text (600 dpi at 1168B, 1172C, 1173A/1174A and for every Greek word), corners first (1167/1168 with the right corner worn
*1:68*; 1169/1170; 1171/1172; 1173/1174; running heads AN. MANL. SEV. BOETII / IN TOPICA CICERONIS COMMENTARIA. LIB VI.; p594's head already
DE DIFFERENTIIS TOPICIS. LIB. I.). Column marks A–D where the TEI anchors them. No figures. Every foot viewed whole: **one note, the asterisk
note at 1169D** (below); pp. 591, 593 empty; p594's foot lies under 7781's text and keys nothing to 7778. Greek at 600 dpi = TEI: 1170B
ὑπόθεσιν, θέσιν; 1170D ὑπογραφήν; 1172B στάσις; 1172C κρινόμενον (upright Greek inside the italic). Two TEI readings → PENDING patches
(below), one press variant for the orchestrator (1174A); no `[cj:]`, `[sic:]` or `[d:]`; otherwise the TEI is the plate word for word. Variant
sites re-read on w2 (p577 = 1167/1168, p579 = 1171/1172, p580 = 1173/1174; (col − 13)/2 holds) and w3 (p592 = 1171/1172, p593 = 1173/1174;
(col + 13)/2 holds).
**Setting.** 1167A–1167D Boethius's commentary, roman; lemma 1167D–1168B *Persona autem non qualiscunque … veritas vix potest.* (0040 ⟦p2⟧)
italic, indented, its own paragraph; commentary 1168B–1169D roman, ending *Hinc dicit Cicero : Talis etiam fortuitarum rerum concursio est \*.*
(the quoted words ROMAN on the plate, so roman in the English, as 0037–0039's quotations inside the prose). Then **1169D *Hujus etiam generis
est fama vulgi …* to 1174A *… non debita accedere.* is one italic paragraph** (0041 ⟦p1⟧), Cicero's text after the lost commentary: kept wholly
italic sentence by sentence, translated from the Latin as printed (no English Cicero; nothing corrected toward a modern *Topica*: 1170A *viam*,
1171A *expetendo fugiendoque* without *de*, 1171C *hanc … hanc*, 1174A *Sic ubi nos* all as printed). No head is printed in this stretch
(none in the TEI either); the chunk carries the book's continuation head as every chunk does. **Where 7778 ends:** p594, top section of both
columns, 1174A *… voluimus non debita accedere.*; double rule; 7781's title block and LIBER PRIMUS below (not ours, not translated).

### The asterisk note (1169D; stint 1's note 3)
Plate p592, key after *est*, before the point; the note under the left column, roman: *\* Finis hujus sexti desideratur et totus septimus, quo
sequens Ciceronis textus exponebatur.* (worn sorts *Fiuis*, *seuuens*, *expenebatur*; = the injected `[cn: *]`; w2 p578 prints *Fini*, stint 1).
English at 0040 ⟦p3⟧ ⟦s28⟧, same point: `[nt: The end of this sixth book is wanting, and the whole of the seventh, in which the following text
of Cicero was expounded.]` (*sextus* "sixth" with "book" supplied as the sense of *hujus sexti* in a note heading a book's end; *desideratur*
"is wanting"; *exponebatur* "was expounded"). Parity with 0016 ⟦s46⟧ and 0023 ⟦p2⟧ ⟦s7⟧: all three asterisk notes now carry an `[nt:]`.

### PENDING TEI patches (stint 19; the English renders the construing reading; no marker)
- **1168B** (0040 ⟦p2⟧ ⟦s10⟧, lemma) *rei capitalis jure damnatus est Huic simile* → *damnatus est. Huic*. Ours (600 dpi) sets *est* and a space
  before the capital *Huic*, no point (= TEI); w2 p577 prints *est.Huic*. E11, class of 1139B / 1157B (a point, not a word). English "he was
  condemned by law on a capital charge. Something like this …". Proposed patch:
  `{"col":"1168B","find":"jure damnatus est Huic simile","replace":"jure damnatus est. Huic simile"}`.
- **1172C** (0041 ⟦s75⟧, lemma) *aliquid de ut litate, honestate* → *utilitate*. Ours (600 dpi) and w3 p592 print *ut litate* with a blank where
  the *i* stands (a dropped sort, first printing, two copies), = TEI; w2 p579 prints *utilitate* clean. E11 (stint 18's 1163A *es e* class).
  English "about utility". Proposed patch: `{"col":"1172C","find":"aliquid de ut litate, honestate","replace":"aliquid de utilitate, honestate"}`.

### Press variant (for the orchestrator; no marker, no patch written)
- **1174A** (0041 ⟦s94⟧, lemma) *plura quam a te desiderata erant*: the first printing prints **quum** (ours at 600 dpi and w3 p593 alike, the
  second letter the same italic *u* as the first); w2 p580 prints *quam*; the TEI follows w2. *quum* is a real word (= *cum*) but after *plura*
  it does not construe; *quam* "than" is the comparison the sentence needs. The base-text ruling (stint 12) says patch toward the first printing
  where the TEI follows w2, but its parenthesis keeps E11 for a non-word; this is neither a non-word nor a construing reading. The English
  follows the construing reading, "more things than had been desired by thee", with nothing marked. ⚑ Orchestrator: (a) leave as is (E11 by
  sense; crux only), or (b) patch the TEI to *quum* and fire `[cj: *quum*; read *quam*, "than"]` in the English.

### Markers
None fired. The asterisk `[nt:]` above is the only bracket added.

### Printing differences and plate marks (E11; no marker, no patch)
- p591 right corner *1:68*; p593 1171B *alio. ut* (a worn comma; w2 *alio, ut*, TEI comma).
- Worn sorts, TEI sound: p591 *qual t.te*, *not tia*, *mu aretur*, *absump is*, *diriqunt*, *ex -affectis*; p593 *Cæs r*, *h:bentur*, *q..o*;
  p594 *Hotum* (= *Horum*), *ccncedant*, *od.um*, *vendiderint.,*, *legere,-cum*.

### Sense, as printed (no marker)
- **0040 ⟦p1⟧ ⟦s5⟧** *ea quae adjuncta esse negotio superius diximus* "those which we said above to be adjuncts of the business" (§0 *adjuncta*,
  *negotium* "business"); *signis* "signs".
- **0040 ⟦p1⟧ ⟦s10⟧** *ex tempore* "on the moment"; *ante rem praecurrentia* "running before the thing" (stint 16 *praecurrere*); *in adjunctis ab
  oratore conjectura colligitur* "in adjuncts a conjecture is inferred by the orator" (*colligere* draws a conclusion: RULED "infer"; logged);
  *intimatur* "intimated"; *auditorum* "hearers" (§0).
- **0040 ⟦p1⟧ ⟦s14⟧** *nulla cognatione* "by no kinship"; *notitia* "notice" (stint 9) here and ⟦s16⟧–⟦s17⟧, ⟦p3⟧ ⟦s18⟧.
- **0040 ⟦p1⟧ ⟦s15⟧** *conformat* "conforms".
- **0040 ⟦p1⟧ ⟦s17⟧** *quod neutrum evenire necesse est* "neither of which must of necessity come about" (the necessity denied of each; the
  English keeps the Latin's *neutrum … necesse* without resolving it into a positive). For the blind read (polarity-adjacent).
- **0040 ⟦p2⟧** lemma: *ingenium* "talent" (0002, 0039), *ingeniosos* "the talented"; *opes* "wealth"; *aetas* "age"; *usus* "use" (stint 5);
  *concursio (rerum fortuitarum)* "concurrence (of fortuitous things)" (new row; *concurrentia* 0040 ⟦p3⟧ ⟦s27⟧ "concurring"); *species virtutis*
  "species of virtue" (§0 *species*; the sense is "semblance", kept literal as the glossary word; logged); *imprudentia / imprudentes*
  "inadvertence / inadvertent" (stint 16, legal); *vinolentia* "drunkenness"; *existimant* "estimate" (*existimatio vitae* ⟦p3⟧ ⟦s16⟧ "the
  estimation of a life"); *subauscultantibus* "listening secretly"; *Staterio* "Staterius" and *Pausania* "Pausanias", *Palamedem* "Palamedes"
  (names as printed; Staterius has no established English form to take); *interventum est casu* impersonal, "one has come upon it by chance".
- **0040 ⟦p3⟧ ⟦s1⟧** *fidem suam interponentium* "interposing their own assurance" (§0 *fides*); *expedire* "set out".
- **0040 ⟦p3⟧ ⟦s5⟧** *artem atque usum tertium quiddam* verbless as printed: "and art and use, a certain third thing" (nothing supplied).
- **0040 ⟦p3⟧ ⟦s6⟧** *in naturae ratione* "in the account of nature" (§0 *ratio* "account"); *doctrina* "teaching" (also 0041 ⟦s9⟧, ⟦s25⟧; 0039's
  *doctrinae fidem* "the assurance of the doctrine" is Boethius's own teaching as a body; logged); *ascita* "acquired".
- **0040 ⟦p3⟧ ⟦s7⟧** *aut ex … venit, aut ab his quae inferiore loco sunt constituta, fidem … capit*: the second member changes verb and
  construction (*ab his* with *capit*); rendered as printed, "or, from those which are constituted in a lower place, takes its assurance …";
  *ex vulgo insitis opinionibus* "from opinions inborn in the crowd" (stint 18 *insitus* "inborn").
- **0040 ⟦p3⟧ ⟦s9⟧** *principalis boni … statum* "the state of the principal good" (*status* §0).
- **0040 ⟦p3⟧ ⟦s16⟧** *quae quia mutari vix potest, ad eam cuncta diriget, eaque sibi tractanda regendaque proponet orator*: the relative *quae*
  is resumed by *ad eam* (anacoluthon), and *eaque … tractanda* is neuter plural; rendered "which, because it can scarcely be changed, to it the
  orator will direct all things, and these he will propose to himself to be handled and ruled". For the blind read.
- **0040 ⟦p3⟧ ⟦s19⟧, ⟦s24⟧** *auctoritate subnixa / subnixis* "supported by authority"; ⟦s20⟧–⟦s21⟧ *prodit*, *prodita* "sets forth", "set forth"
  (stint 13 *prodere*); *calliditatis* "craftiness".
- **0040 ⟦p3⟧ ⟦s22⟧** *ignorantia … vinolentia, somnus … produxit* singular verb with three subjects (Pattern 9: English plural).
- **0040 ⟦p3⟧ ⟦s23⟧** *capitali sententia* "by a capital sentence" (*sententia* legal "sentence", stint 8).
- **0040 ⟦p3⟧ ⟦s27⟧** verbless as printed (*Phryx exstinctus, … repertae Priami litterae, Phrygia manus imitata, quae …*): "A Phrygian slain, …
  letters of Priam found, a Phrygian hand imitated, which, concurring, would produce assurance of treachery." Nothing supplied.
- **0041 ⟦s1⟧** *fama vulgi* "the report of the crowd" (stint 6 *fama* "report").
- **0041 ⟦s5⟧** *oratio* "speech" (§0) and *oracula* "oracles" (the etymology carried by the sense only); *ornatus* "ornament" (stint 10);
  *ardores* "burnings"; *praesensio* "presentiment"; *exta* "entrails".
- **0041 ⟦s9⟧** *quorumque viam constantem et probatam*, accusative with no verb of its own (*vident* understood), and *viam* where a modern text
  reads otherwise: as printed, "and whose way constant and approved"; the main verb *videntur eis esse* then has no expressed subject ("they seem
  to them to be"). For the blind read.
- **0041 ⟦s11⟧** *nec fere omnes locos incidere in omnem quaestionem* "nor that nearly all places fall into every question" (the *nec* kept on the
  clause; checked).
- **0041 ⟦s12⟧–⟦s13⟧** *infinitum / definitum* "infinite / definite" (§0 *quaestio infinita* "infinite"; *definitus* "definite"); *causa*
  "case", *propositum* "proposal" (§0); Greek kept.
- **0041 ⟦s18⟧** *cognitionis / actionis* "of cognition / of action" (stint 10 *cognitio* "cognition").
- **0041 ⟦s19⟧** *jus* "right" (stint 10); *conditione … et pactione* "condition … and compact".
- **0041 ⟦s22⟧** *juris et injuriae* "of right and injury" (*injuria* "injury", 0000).
- **0041 ⟦s23⟧, ⟦s27⟧** *conjecturae ratio* "the method of conjecture" (§0 *ratio* "method"); *mutatio* "change", *commutatio* "alteration" (kept
  apart); *infantia* "speechlessness" (the opposite of *eloquentia*; "infancy" would mislead; logged).
- **0041 ⟦s30⟧** *Sitne id aequum quod ei qui plus potest utile est?* — the *id esse A quod B* idiom: subject-first per the tier ruling,
  "Whether what is useful to him who has more power is equitable?" *aegritudo* "sickness" (stint 14) here and ⟦s45⟧ (the sense is distress; the
  glossary word kept; logged).
- **0041 ⟦s32⟧** *avarus* "the avaricious man"; *assentator* "flatterer".
- **0041 ⟦s34⟧** *Simplicium tria genera sunt, expetendo fugiendoque, de aequo …*: the first member printed without *de* (both printings);
  rendered bare, "seeking and fleeing", nothing supplied.
- **0041 ⟦s41⟧** *planeve tollendum* "or doing away with it entirely" (*tollere* RULED "do away with").
- **0041 ⟦s44⟧** *querelae incitationes miserationesque flebiles* "complaints, incitements and tearful commiserations".
- **0041 ⟦s52⟧** *convenient in … quaestionem* "will suit the question"; *adjunctis … duobus iis* "those two being adjoined".
- **0041 ⟦s53⟧** *Nam si hanc rem illa sequitur, hanc non sequitur; aut si huic rei illa antecedit, huic non antecedit; aut si huic rei repugnat,
  illi non repugnat …?*: the demonstratives as printed (*hanc … hanc*, *huic … huic*; the third member has no subject), and the sentence closes
  with *?* on the plate. Rendered literally, "For if that follows this thing, does not follow this; or if that antecedes this thing, does not
  antecede this; or if it is incompatible with this thing, is not incompatible with that; … can be found?" Nothing supplied or corrected. **For
  the blind read** (the two *hanc* are two different things, or the text is lame: not settled by any witness, so not conjectured).
- **0041 ⟦s56⟧** *aequitatis loci colliguntur* "the places of equity are gathered" (literal collecting; *colligere* site, logged).
- **0041 ⟦s58⟧–⟦s61⟧** *tuitionem sui* "the protection of oneself"; *ulciscendi jus* "the right of avenging"; *institutio* "institution";
  *legitima* "lawful" (stint 9 *legitimus*); *conveniens* "agreed" — **a stated departure** from stint 9's *conveniens* "befitting": here it is
  the part of equity that rests on agreement (between *legitima* and *moris vetustate confirmata*), so "befitting" would misstate it; *manes* "the
  shades"; *pietas* "piety" (stint 9), *sanctitas* "sanctity", *justitia* "justice", *aequitas* "equity" (§0).
- **0041 ⟦s62⟧** *De proposito satis multa* "About the proposal, enough and more" (*satis multa* "many things enough").
- **0041 ⟦s63⟧** *judicii, deliberationis, laudationis* "of trial, of deliberation, of praising" (*judicium* forensic "trial", §0; *laudatio* the
  genus "praising", plural "praisings" ⟦s72⟧, ⟦s75⟧); *ex quo etiam nomen* "from which also the name" (the *jus / judicium* etymology carried by
  sense only).
- **0041 ⟦s64⟧** *tum expositae, cum aequitatis* "were set out at the time when those of equity were".
- **0041 ⟦s68⟧–⟦s69⟧** *personam arguat facti* "charges the person with the deed"; *inficialis* "inficial" (new row), *conjecturalis* "conjectural",
  *definitiva* "definitive", *juridicialis* "juridicial" (7781's rhetorical rows).
- **0041 ⟦s70⟧** *in praeceptis oratoriis* "in the oratorical precepts".
- **0041 ⟦s71⟧** *depulsio criminis* "the repelling of the charge"; *status* "state" (§0); *insistit* "takes its stand"; *ad repugnandum
  congressa* "as having come together for fighting back" (*repugnare* here the martial sense, not the logical "be incompatible" of ⟦s52⟧–⟦s53⟧;
  logged).
- **0041 ⟦s73⟧** *quae ab aliquo in sententia dicta sunt fore* "which have been said by someone in a sentence that they will be" (*sententia* the
  opinion given in deliberation; rendered with the legal "sentence", stint 8, as the nearest of the work's three senses; logged).
- **0041 ⟦s75⟧** *nam aut negari potest id factum esse quod laudatur, aut non eo nomine afficiendum …, aut omnino non esse laudabile quod non
  recte, non jure factum sit*: the second and third members hang on *negari potest* with their own *non* exactly as printed; the English keeps the
  same frame ("it can be denied that …, or that it is not to be affected with that name …, or that what has been done not rightly, not by right, is
  not praiseworthy at all"), so the double negative of the Latin is the English's too. Not resolved. **For the blind read** (polarity-adjacent).
  *afficere nomine* "affect with a name" (kept literal, beside *affecti* ⟦s91⟧ "affected").
- **0041 ⟦s76⟧** *Catonem meum* "my Cato" (Cicero's book).
- **0041 ⟦s77⟧–⟦s78⟧** *qua de re agitur* "what is at issue" (the coined term, cited in quotation marks on its second and third occurrence, per the
  ruling on cited words); *mihi placet* "it pleases me" (**not** a *placitum* site: the verb, not *ad / secundum placitum*); *continentia*
  "containing things" (stint 2 "containing"); *firmamenta* "props" (stint 16 prop family).
- **0041 ⟦s79⟧–⟦s80⟧** *in controversiis disceptandis* "in debating controversies" (7781 *disceptare* "to debate"); *legitimae disceptationes*
  "lawful debates"; *adjutricem et testem* "helper and witness".
- **0041 ⟦s82⟧–⟦s84⟧** *scriptum* "the writing", *scriptor* "the writer", *voluntas* "the will" (7781 *scriptum et voluntas*); *sententiae*
  "meanings" (logical *sententia*, stint 2); *scriptura contraria* "contrary writing".
- **0041 ⟦s85⟧** *non magis in legibus quam in testamentis* "no more in laws than in testaments" (*testamentum* "testament", *stipulatio*
  "stipulation", §0); *ex scripto aguntur* "are pleaded from writing".
- **0041 ⟦s86⟧** *tractationes* "handlings" (stint 15).
- **0041 ⟦s87⟧** *perpetuae actiones* "unbroken actions" (7781 *perpetua oratio* "unbroken speech"); *partes orationis* "the parts of a speech";
  *principiis* "beginnings"; *benevoli, dociles, attenti* "well-disposed, docile, attentive" (§0 *benevolentia, docilitas, attentio*), each *ut*
  kept.
- **0041 ⟦s88⟧–⟦s91⟧** *narrationes* "narrations", *narrandi* "narrating" (7781 *narratio*); *peroratio* "peroration"; *amplificatio*
  "amplification" (new row); *sedet* "settle".
- **0041 ⟦s93⟧** *cumulate satisfactum esse debet* "satisfaction ought to have been made abundantly".
- **0041 ⟦s94⟧** *liberales venditores* "liberal sellers"; *aedes, fundumve* "a house, or a piece of land" (§0 *aedes* "house", stint 6 *fundus*);
  *rutis cesis receptis* "the things dug up and cut down being reserved" (the sale term *ruta caesa*, printed *cesis*; rendered by its words, no
  explanation; new row); *emptori* "the buyer"; *ornandi causa* "for the sake of adorning"; *apte et loco* "fittingly and in its place".
- **0041 ⟦s95⟧** *Sic ubi nos ad id quod quasi mancipi dare debuimus, ornamenta quaedam voluimus non debita accedere*: *ubi* as printed, so the
  clause has no main clause of its own; rendered literally, "So when we, to that which we ought to have given as it were of mancipium, have
  wished certain ornaments not owed to be added." (*mancipi* §0 "of mancipium"; *ornamenta* "ornaments"). Nothing supplied. For the blind read.

### Glossary additions (stint 19; §0 kept)
| Latin | English | first / note |
|---|---|---|
| *concursio (rerum fortuitarum); concurrere* | concurrence (of fortuitous things); to concur | 1167D lemma, 1169D |
| *vinolentia; imprudentia (lemma)* | drunkenness; inadvertence (stint 16) | 1168A–B |
| *subauscultare; praecurrere* | to listen secretly; to run before (stint 16) | 1168B, 1167B |
| *doctrina* | teaching | 1168D (0039 *doctrinae* "the doctrine", Boethius's own body of teaching) |
| *oraculum; praesensio; exta; portentum; ardor* | oracle; presentiment; entrails; portent; burning | 1170A |
| *quaestio definita / infinita; cognitio / actio (of questions)* | definite / infinite question; cognition / action | 1170B–C |
| *mutatio; commutatio; infantia* | change; alteration; speechlessness | 1170D |
| *tuitio sui; jus ulciscendi; institutio; conveniens (of equity); manes; sanctitas* | protection of oneself; right of avenging; institution; agreed (departure, reason above); the shades; sanctity | 1172A |
| *judicium / deliberatio / laudatio (genera causarum)* | trial / deliberation / praising | 1172A |
| *status inficialis / conjecturalis / definitivus / juridicialis* | inficial / conjectural / definitive / juridicial state | 1172B (7781) |
| *depulsio criminis; qua de re agitur (κρινόμενον); continentia; firmamenta* | the repelling of the charge; "what is at issue"; containing things; props | 1172B–D |
| *legitimae disceptationes; scriptum; scriptor; voluntas* | lawful debates; the writing; the writer; the will | 1172D (7781) |
| *perpetuae actiones; partes orationis; principium; narratio; peroratio; amplificatio* | unbroken actions; parts of a speech; beginning; narration; peroration; amplification | 1173A–1174A (7781) |
| *ruta caesa (rutis cesis receptis); venditor; emptor* | the things dug up and cut down (being reserved); seller; buyer | 1174A |

**placitum sites:** none in 0040–0041 (§0: none in the work). 0041 ⟦s77⟧ *mihi placet* "it pleases me" is the verb, not *placitum*; logged so the
search is visibly complete.

**consecutio sites (ruling):** none. 0041 ⟦s52⟧ *consequentes* "consequents" (the place).

**colligere sites:** 0040 ⟦p1⟧ ⟦s10⟧ *conjectura colligitur* "a conjecture is inferred" (draws a conclusion: RULED "infer"); 0041 ⟦s56⟧ *aequitatis
loci colliguntur* "the places of equity are gathered" (literal gathering, logged).

### Polarity read (own, stint 19)
Every *non / nec / neque / nisi / ne / nullus / nihil / neutrum / minime / vix / sine / praeter / haud* in 0040–0041 checked against the English:
0040 ⟦p1⟧ ⟦s5⟧ *non extrinsecus … non inter affecta*; ⟦s7⟧ *non enim … sed*; ⟦s9⟧ *non efficit, sed*; ⟦s11⟧ *non in … sed in*; ⟦s13⟧ *non
videntur externa*; ⟦s14⟧ *nulla … nisi … nihil … nullus … nihilominus … nihil*; ⟦s16⟧ *nulla tamen*; ⟦s17⟧ *Neque … neutrum … necesse* (above).
⟦p2⟧ ⟦s1⟧ *non qualiscunque*; ⟦s2⟧ *non recte … vix*; ⟦s4⟧ *nulla species*; ⟦s8⟧ *nonnunquam*; ⟦s11⟧ *non esset*; ⟦s12⟧ *vix*. ⟦p3⟧ ⟦s5⟧ *neque …
neque*; ⟦s6⟧ *non naturalis, sed*; ⟦s7⟧ *non ex … sed ex*; ⟦s9⟧ *non retinent*; ⟦s10⟧ *non potest*; ⟦s11⟧ *non recta*; ⟦s16⟧ *non recte … vix*;
⟦s20⟧ *minime*; ⟦s21⟧ *haud continet … nec ulla*; ⟦s22⟧ *si … ullum, … non essent*; ⟦s23⟧ *praeter ullam … non existimant*; ⟦s24⟧ *nescit … ne si
… quidem*; ⟦s25⟧ *vix*. 0041 ⟦s8⟧ *non modo … sed etiam*; ⟦s10⟧ *Nec solum … sed et*; ⟦s11⟧ *nec ullam … non aliquis … nec fere omnes*;
⟦s15⟧ *nec tamen*; ⟦s23⟧ *Sit necne sit*; ⟦s53⟧ *non sequitur … non antecedit … non repugnat* (as printed); ⟦s68⟧ *non esse factum*; ⟦s73⟧ *non
possunt … sine … non possunt*; ⟦s75⟧ *negari … non eo nomine … non esse laudabile … non recte, non jure* (above); ⟦s78⟧ *nulla*; ⟦s79⟧ *nihil*;
⟦s81⟧ *non id … sed aliud*; ⟦s85⟧ *non magis … quam*; ⟦s87⟧ *Nec solum … sed etiam*; ⟦s94⟧ *ne praeterirem*; ⟦s95⟧ *non debita*. All carried; no
litotes resolved. **Printed reversals: none.** To watch without a marker: 0040 ⟦p1⟧ ⟦s17⟧ *neutrum … necesse*; 0041 ⟦s53⟧ demonstratives; 0041
⟦s75⟧ the negatives under *negari*.

### Whole-work verify (last stint)
`node scripts/verify-english.mjs 7778` → `verify OK: 42 chunks, columns/notes/sections aligned, no duplicate paragraphs` (exit 0). No earlier
chunk was edited.

### For the blind read
0040 ⟦p1⟧ ⟦s17⟧ *neutrum … necesse*; ⟦p3⟧ ⟦s7⟧ change of construction; ⟦p3⟧ ⟦s16⟧ anacoluthon; ⟦p3⟧ ⟦s27⟧ verbless; ⟦p2⟧ ⟦s10⟧ supplied point
(pending patch); 0041 ⟦s9⟧ *viam* without verb; ⟦s53⟧ *hanc … hanc*; ⟦s75⟧ negatives under *negari*; ⟦s95⟧ *Sic ubi nos* (no main clause);
⟦s94⟧ *quam*/*quum* (press variant); ⟦s59⟧ *conveniens* "agreed" (departure); ⟦s73⟧ *sententia* "sentence".

### Questions for the orchestrator
- 1174A *quum* (first printing, two copies) / *quam* (w2 = TEI): leave (E11 by sense, crux only), or patch to *quum* + `[cj:]`?
- 1168B point (w2) and 1172C *utilitate* (w2): PENDING patches, standing fold ruling.
- 0041 ⟦s59⟧ *conveniens* "agreed" against stint 9's "befitting": confirm the departure.

## Post-stint reconciliation (orchestrator rulings)
Fold + reconcile pass, 2026-12-19. Word-level edits only; no stamp, anchor or marker touched. The 52 pending TEI patches are folded (`data/briefs/7778-PENDING-TEI-PATCHES.md`, `data/tei-patches/7778.json`, 54 patches total); the English already rendered the patched readings.

**1. *intelligentia* "understanding" → "intelligence" (10 sites).** 0000 ⟦p3⟧⟦s18⟧ *facilis intelligentiae* "of easy understanding" → "of easy intelligence"; 0014 ⟦p1⟧⟦s10⟧ *intelligentia separatur* "by understanding" → "by intelligence"; 0014 ⟦p1⟧⟦s27⟧ *cujus intelligentiam signat* "whose understanding it signs" → "whose intelligence it signs"; 0014 ⟦p1⟧⟦s32⟧ *filius ad intelligentiam venit* "to the understanding" → "to the intelligence"; 0015 ⟦p3⟧⟦s4⟧ *impressa intelligentia* "an understanding impressed" → "an intelligence impressed"; 0015 ⟦p4⟧⟦s12⟧ *sed intelligentia comprehendit* "by understanding" → "by intelligence"; 0015 ⟦p4⟧⟦s13⟧ *intelligentiae ratione* ; 0015 ⟦p4⟧⟦s17⟧ *intelligentiae ratione comprehenditur* ; 0015 ⟦p4⟧⟦s20⟧ *intelligentia atque animo* ; 0015 ⟦p4⟧⟦s28⟧ *atque intelligentia* ("the reason of the understanding" / "grasped by understanding" / "an understanding" → "intelligence" in each). Checked and left: 0014 ⟦p1⟧⟦s32⟧ first "the understanding of the other" (Latin *intellectus*); 0019 ⟦p2⟧⟦s18⟧ ⟦s20⟧ ⟦s26⟧ ⟦s27⟧ and the second clause of ⟦s35⟧ (*intellectus* "understanding"); all later *intelligentia* sites (0018 ×2, 0019 ⟦s35⟧ first, 0020 ×2, 0023, 0026 ×7, 0030 ×2) already "intelligence".

**2. *Scevola* → "Scaevola" (2 sites).** 0017 ⟦p3⟧⟦s11⟧ (1100D) *Scevolam pontificem*; 0018 ⟦p1⟧⟦s69⟧ (1104B) *Scevolae pontificis definitionem*. The Latin chunks keep the plate's *Scevola/Scevolae/Scevolam* (0017, 0018, 0020, 0021) untouched. Checked and left: 0013 ×4 and 0020 ⟦s8⟧, 0021 ⟦s7⟧, already "Scaevola".

**3. *nihil hoc ad jus* (1 site).** 0024 ⟦p2⟧⟦s4⟧ "this is nothing to right" → "this is nothing to the law". The only site in the Latin (grep *hoc ad jus*, *ad jus*: one hit).

**4. *privatoria* "privatory" (4 sites, all 0024 ⟦p1⟧).** ⟦s17⟧ *neque privatoria* "nor privatives" → "nor privatories"; ⟦s18⟧ *contraria ad se et privatoria* "privatives" → "privatories"; ⟦s21⟧ *contraria vero et privatoria et relationes* "privatives" → "privatories"; ⟦s31⟧ *tum privatoriis syllabis* "with privative syllables" (first) → "with privatory syllables". The neuter-plural substantive is rendered "privatories" (parallel to "contraries"); the adjective use "privatory". ⚑ If the ruling meant "privatory" even as the noun, change the three. Checked and left: every *privantia / privantibus / privantium / Privantia* site (0023 ⟦p2⟧⟦s4⟧; 0024 ⟦s23⟧ ⟦s25⟧ ⟦s28⟧ ⟦s31⟧ ⟦s31⟧ second *privantibus* syllables; 0039 ⟦p2⟧) stays "privative"; *privatio/privationes* stays "privation". No *privatori-* site in 0023, 0025 or elsewhere.

**5. *consecutio* "sequel" (3 sites).** 0010 ⟦p7⟧⟦s28⟧ *Nec tamen necessaria est consecutio* "the consequence is not necessary" → "the sequel is not necessary"; 0026 ⟦s87⟧ *in antecessione et consecutione* "antecedence and consequence" → "antecedence and sequel"; 0026 ⟦s90⟧ the same. Checked and left: 0029 ⟦s1⟧, 0030 ⟦p1⟧⟦s12⟧, 0032 ⟦p1⟧⟦s52⟧ (*consecutionem/-e*, already "sequel"); 0014 ⟦p1⟧⟦s61⟧ *Consecutum est* and 0040 ⟦p1⟧⟦s5⟧ *consecuta sunt* (participles of *consequor*, "it has followed" / "have followed", not the noun); every *consequentia/consequens* site stays "consequence/consequent".

## Blind read (A, B, C): findings and fixes
Fixer pass, 2026-12-19. Reports `data/briefs/7778-BLIND-READ-{A,B,C}.md` (A 0000–0013, B 0014–0027, C 0028–0041). Every finding re-read
Latin twin against English; the reader is evidence, not authority. Edits are minimal and inside the stamped sentence; no stamp, anchor or
existing marker touched. **No printed negation is dropped or added by the English anywhere in the work (all three readers); five negation-SCOPE
defects of ours (A1, A2, A3, C7, C9), fixed.** Totals: **15 fixed** (11 ours, 4 register), **2 new `[cj:]`**, **15 crux only**, **3 rejected**.

### Fixed (before → after)
- **A1 0001 ⟦p2⟧⟦s53⟧ 1047C–D** *de duobus, ultra quae nihil est, tertium disseruit*: *nihil … tertium* is one phrase ("no third"); the
  English made "a third" the object of *disseruit*. "since he discoursed of the two, beyond which there is nothing, a third, [1047D] namely" →
  "since he discoursed of the two, beyond which there is no third, [1047D] namely". Anchor unmoved (still after "third", as after *tertium*).
- **A2 0000 ⟦p2⟧⟦s8⟧ 1042B** (lemma) *minime sum admiratus*: "very little" weakened the denial; Boethius's own paraphrase ⟦p3⟧⟦s18⟧ *minime se
  miratum esse* is "by no means wondered". "Which indeed I wondered at very little, that" → "Which indeed I by no means wondered at, that".
- **A3 0013 ⟦p5⟧⟦s8⟧ 1084A** *ut non desit aliquid*: "so that something be not lacking" → "so that nothing be lacking" (*aliquid* inside the
  negation).
- **A4 0002 ⟦p1⟧⟦s27⟧ 1049B** *sive adjungat, an non sit, sive reticeat*: *an non sit* is the words added, not a third option. "whether he adds,
  or is not, or keeps silent," → "whether he adds "or is it not", or keeps silent," (cited words in quotation marks, the standing ruling).
- **B1 0022 ⟦p1⟧⟦s16⟧ 1115C** *superpositum genus semper species probare desiderat*: both nouns nom./acc.; the argument from the form proves of
  the GENUS (0014 ⟦s43⟧ *a forma … in genere esse monstratur*; 0026 ⟦s69⟧), and only so does the dilemma have two horns. "the genus set above
  always desires to prove species." → "the species always desires to prove the genus set above."
- **B6 0020 ⟦p4⟧⟦s25⟧ 1110A** *quae figuras jungant, ita ut …*: the *ita ut* clause belongs to *jungant*; as it stood, "so that" read as the
  result of "there are no parts", asserting the opposite of ⟦s24⟧. "which join figures, so that the single figures" → "which join figures in
  such a way that the single figures".
- **B12 0018 ⟦p1⟧⟦s16⟧ 1101D** (register, Latin word order carried): "Less, then, is the animal [1101D] rational than animal properly." → "The
  animal [1101D] that is rational, then, is less than animal properly." Anchor unmoved (between *animal* and *rationale*).
- **B13 0017 ⟦p2⟧⟦s8⟧ 1098D** (register) *ut nec vera definitio nesciatur, et …*: "so that neither the true definition be unknown, and what is
  not" → "so that the true definition may not be unknown, and what is not". Polarity unchanged.
- **C1 0030 ⟦s26⟧ 1139C** *dicendum est argentum esse pecuniam numeratam*: the printed order is *argentum* first, but the accusative-and-
  infinitive does not fix the subject (stint 15's own note), and the order is not the evidence here: the sentence removes *non esse numeratam
  pecuniam argentum* "counted money is not silver", and the assumption that does so is printed at ⟦s17⟧/⟦s19⟧ *atqui est (argentum) numerata
  pecunia (argentum)*, which the English already renders "counted money is silver" with the same *argentum*-first order at ⟦s19⟧. So the
  printed order is NOT kept: "it must be said that silver is counted money;" → "it must be said that counted money is silver;".
- **C2 0030 ⟦s48⟧ 1141A** *eumdem locum … esse a genere, quem ab antecedentibus … esse diximus*: masc. *quem* takes *locum*, not *genere*.
  "he will judge that the same place is from the genus which we said is from antecedents, and consequents, and incompatibles;" → "he will judge
  that the same place which we said is from antecedents, and consequents, and incompatibles is from the genus;".
- **C7 0040 ⟦p1⟧⟦s13⟧ 1167C** *Omnia … affecta … non videntur externa*: "all … do not" reads as "not all", against the contrast with the witness
  (⟦s14⟧ *nulla cognatione*). "For all things disposed do not seem external to those things towards which they are disposed." → "For none of
  the things disposed seems external to those things towards which it is disposed." (0040 ⟦p3⟧⟦s9⟧, same shape, left: the context fixes it.)
- **C8 0030 ⟦s28⟧ 1139D** *inconveniens secundo conditionalium syllogismorum modo subjecit exemplum*: the dative goes with *inconveniens*,
  parallel to *primo convenit modo* in the same sentence. "set beneath the second mode of conditional syllogisms an unfitting example of this
  place, which is drawn from consequents, and it rather fits the first mode" → "subjoined an example of this place, which is drawn from
  consequents, unfitting to the second mode of conditional syllogisms, and it rather fits the first mode". *subjicere exemplum* "subjoin an
  example" (by sense; §0 "to subject" is the logical term).
- **C9 0041 ⟦p1⟧⟦s11⟧ 1170B** (Cicero's text) *nec fere omnes locos incidere*: "nor that" could deny the *intelligendum est*. "nor that nearly all
  places fall into every question," → "and that not nearly all places fall into every question,".
- **C11 0028 ⟦s37⟧ 1132A** (register) "and let this be to be approved from this, that it is day." → "and let this have to be approved from this,
  that it is day." (*approbare* "approve" kept, stint 12.)
- **C12 0035 ⟦p1⟧⟦s38⟧ 1153A** (register) *partim … partim minime*: the distributive was doubled. "some partly regard some end, partly not at
  all." → "some regard some end, some not at all."

### New `[cj:]` (English keeps the printed reading, marker beside it, Pattern 18)
- **C3 0037 ⟦p1⟧⟦s4⟧ 1159B** *Nam sicut … potest causa tractari, si ex qualibet causa potest, qui sit eventus ostendi*: *sicut* has no
  correlative, and *si* makes the knowledge of causes conditional on that of outcomes, against the sentence's own point (relatives known
  together, ⟦s1⟧–⟦s3⟧ and the *praedicamenta* clause). Both printings *si* (stint 18). The correlative class exactly (11064 @1142D, *si* for
  *sic*). "can be handled, if from any cause" → "can be handled, if [cj: *si*; read *sic*, "so"] from any cause".
- **0039 ⟦p1⟧ lemma 1164A** *a causis, ab affectis, a comparatione*: Boethius's own summary of the same list prints *alii a causa, alii ab
  effectis* (0039 ⟦p2⟧⟦s31⟧), and 0037 ⟦p1⟧⟦s1⟧ joins *ab effectis locus* to the place of causes; as printed the list names the genus
  (*affecta*, which heads the summary) where a place belongs and omits the place from effects. Both printings *affectis* (stint 18: ours p589,
  w2 p575). Settled by the work's own text, the 1141D class. "from causes, from things disposed, from comparison" → "from causes, from things
  disposed* [cj: *ab affectis*; read *ab effectis*, "from effects"]*, from comparison" (marker outside the lemma's italic, as 0031). The
  orchestrator's earlier "crux only" ruling (RUN.md) is superseded by this pass's ruling.
- Plate: both sites stand on pages the stint collated against both printings (cruces stint 18). ⚑ `data/plate-reads.json` records pp. 588–590
  at depth `read` only, and p587 `full` only to 1159A: stint 18's collation of 1159B–1166D is in this file, not in a `full` read entry.
  `[cj:]` is not gated by `plate-gate.mjs` (it counts `[sic:]`/`[var:]`); gate OK.

### Crux only (no marker, no change to the English)
- **A6 0006 ⟦p3⟧⟦s26⟧ 1064A** *et hanc intulit conclusionem*: contradicts ⟦s25⟧ as printed (the proof follows the conclusion); *hanc intulit
  [post] conclusionem* / *conclusioni* is the likely sense. Already logged (stint 4); Migne query.
- **A7 0006 ⟦p1⟧⟦s47⟧ 1062B** *totaque et continentia diffiniri*: *diffiniti* ("containing the defined") would give ⟦s44⟧–⟦s45⟧'s sense. Already
  logged; Migne query.
- **A8 0013 ⟦p3⟧⟦s4⟧ 1082C** `[cj: *angendi*; read *tegendi*]`: agreed that the printed word fails; *augendi* (n/u, one letter) is the
  palaeographically closer alternative, already named in the stint 6 crux. Marker stands.
- **B2 0025 ⟦p1⟧⟦s9⟧ 1123A** *facere ad Trebatium locum miscuit*: *facete … jocum* ("wittily mixed in a jest for Trebatius") fits the joke it
  introduces (0024 ⟦p2⟧⟦s5⟧); but the printed words construe and assert nothing Boethius argues against. Crux.
- **B3 0021 ⟦p5⟧⟦s12⟧ 1113D** *ex alterius constitutis*: *altius* ("set higher") fits ⟦s8⟧–⟦s11⟧; printed *alterius* construes thinly. Crux.
- **B4 0026 ⟦p1⟧⟦s72⟧ 1128B** *ad id quod praecedit, quod sequitur igitur*: *at* for *ad* gives the modus ponens that ⟦s73⟧'s *At si …* answers;
  a verbless formula, not a false claim. Crux.
- **B5 0018 ⟦p1⟧⟦s1⟧ 1101A** *totam definitionem intelligentiam*: *definitionis* would construe; rendered as printed (two accusatives). Crux.
- **B7 0026 ⟦p1⟧⟦s73⟧ 1128C** the enumeration inferences are formally valid only if the enumeration is exhaustive; author's logic as printed.
- **B8 0014 ⟦s86⟧ 1088B** *a se non … separentur*: a possibly intrusive *non*, defensible; both printings. Migne query.
- **B9 0022 ⟦p1⟧⟦s17⟧ 1115C** *genus hominis non est*: true as printed, beside the point. Migne query.
- **C4 0033 ⟦p2⟧⟦s16⟧ 1146D–1147A** lone *aut*: the craftsman's-instruments example belongs to the missing second limb (causes needing outside
  aids); a probable saut du même au même. As printed the English says the example illustrates a cause needing none. Migne query; already logged.
- **C5 0028 ⟦s22⟧ 1131A** *His si conjunctis interveniat*: no subject; the sense (⟦s23⟧ *conjunctio copulaverit*) is "the conjunction".
  *conjunctio* for *conjunctis* is possible; but a person/subject gap, not a negation or correlative. Crux; "it" = the conjunction *si*.
- **C6 0028 ⟦s75⟧ 1134A** *ut non est dies* offered as an instance of a negation set before a negation carries one *non*: either *non non est
  dies* has lost a *non*, or the phrase names the negation that the second is set before. Migne query.
- **C10 0035 ⟦p1⟧⟦s12⟧ 1151B** *tametsi boni aliquando habet judicium*: the concessive wants a privation (*non habet*?); both printings without.
  Migne query.
- **0032 ⟦s15⟧ 1143B** *duae negationes uni affirmationi partes sunt*: *pares* "equal to" is the plainer sense (0028 ⟦s82⟧), but *partes* with
  the dative construes ("are parts to one affirmation") and asserts nothing false, so the printed Latin does not fail: no `[cj:]` (the bar
  for this pass), crux as stint 15 logged it.

### Rejected
- **A5 0002 ⟦p1⟧⟦s77⟧ 1052A** *non autem sapiens est quem felicitas aliena contristat*: the reader would make *quem …* the subject. The
  syllogism is Camestres (envious = grieving; the wise is not grieving; so the wise is not envious): its minor's subject is the wise man, and
  the major (*Invidus est qui …*, "The envious man is he who …") and the conclusion (*non est igitur invidus sapiens*) put the named term first
  the same way. The English "the wise man is not one whom another's happiness saddens" is right; no change.
- **B10 0026 ⟦p1⟧⟦s35⟧ 1126A** *quoniam duae sunt ex illis quoque propositionibus …*: the forward construal ("since they are two; out of those
  propositions also …, one will not be able to be") is supported by the sentence's own *ex his propositionibus … una esse non potest*, but it
  needs a point the plate does not print (Pattern 8). The English follows the printed run-on; both construals stay open. No change.
- **B11 0024 ⟦p1⟧⟦s21⟧ 1120C** Migne's *[an. inveniuntur?]* "[perhaps: are found?]": stands as the stint wrote it (Pattern 19, Migne's own
  bracket translated, as 1068B and 1147C).
- Not a finding: the anchor order at 0035/0036 ([1156A] in 0035, 0036 opening at 1155B) is the Book VI head descent, plate order, no fault
  (§ Titles, bounds, layout).

### Gates
`node scripts/verify-english.mjs 7778` → `verify OK: 42 chunks, columns/notes/sections aligned, no duplicate paragraphs`.
`node scripts/plate-gate.mjs 7778` → `gate OK — every marker stands on a column that was read.` (5 `[sic:]`/`[var:]`, 99 reads).
