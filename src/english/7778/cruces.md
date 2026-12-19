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
