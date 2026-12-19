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
