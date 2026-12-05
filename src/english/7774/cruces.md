# *Interpretatio Priorum analyticorum Aristotelis* (text 7774, work 2781; PL 64.639A–712C), cruces

This is Boethius's Latin translation of Aristotle's *Prior Analytics*, in two books. Migne prints it among the logical works, with the
running heads *AN. MANL. SEV. BOETII* / *PRIORUM ANALYTICORUM ARISTOTELIS INTERPRETATIO.* The English translates Boethius's Latin as
Latin. Per the tier brief, no English Aristotle was read or followed, and nothing was "corrected" toward the Greek. Where the Latin does
not construe, the reason for a conjecture is the Latin's own sense, its argument, or both.

**Stint 1 (C8a, Opus, 2026-12-04).**
- Plate read of the whole work, pp. 325–361, all 37 pages, corners first. The read covered paragraph breaks, foot notes of every layer,
  Greek, and figures and tables.
- One TEI patch. One foot note recovered (asterisk layer, 696C).
- Chunked: 36 chunks, 33,881 words.
- Sentence anchors stamped once: 92 paragraph stamps, 1,270 sentences.
- Translated chunks **0000–0002** (cols 639A–645B, 2,706 Latin words, Lib. I capp. I–V). They were collated word by word at the plate on
  pp. 325–328.

Later stints append below under their own headings and KEEP §0–§2.

**Apparatus fired in 0000–0002: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 13 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (the work's one `[cn: *]`
falls in chunk 0026).**

## Titles, bounds, layout (reported, NOT changed)

- **Plate title block (p325).** It sits under a double rule that closes the preceding work (C14). It reads `PRIORUM ANALYTICORUM
  ARISTOTELIS / LIBRI DUO / AN. MANL. SEV. BOETIO INTERPRETE. / LIBER PRIMUS`. Our TEI carries only `LIBER PRIMUS` (→ `## BOOK ONE`).
  The title block is not in our Latin and is not added. Wilson decides the site title and byline.
- **Start.** The TEI's first anchor `[0639A]` stands alone as `⟦p1⟧ ⟦s1⟧` after the CAPUT PRIMUM head. The text runs from `[0639B]`.
  Reproduced as is; not a lost band.
- **End.** The work ends at **712C**, p361, right column: *convertitur si autem non, non erit unum unius signum*. A double rule follows,
  then *POSTERIORUM ANALYTICORUM ARISTOTELIS / LIBRI DUO, / AN. MANL. SEV. BOETIO INTERPRETE. / LIBER PRIMUS.*, and C4 (7773) begins
  at 711C below. p361's upper part (711A–712C) is ours.
- **LIBER SECUNDUS.** It begins full-width mid-p348. Chunk 0020 ends with its head; 0021 starts at 0685A. The TEI order `0686A … 0685A`
  at that boundary is the plate's two-column order, not a fault.
- **Paragraphs.** The plate's paragraphs are exactly the TEI's: the chapter openings of both books, plus the internal breaks already in
  the TEI (656B, 659D, 673B, 684A, 691D, and the others listed in the chunk heads). No break is set anywhere else on pp. 325–361 that
  the TEI lacks (checked flush-left non-breaks include 654D *Primum autem dicendum* and 662B *Quando autem fuerit*). No paragraph patch.
- **Foot notes.** ONE, asterisk layer, p353 col **696C** (chunk 0026), at Lib. II cap. IX: *Rursum si b omni c, a autem alicui c,
  alicui b, a \*. Eadem autem demonstratio* keyed to **\* Hic locus aliquo gravi mendo laborat.** Our scan wears *mendo* to *ncndo* and
  shows no final point; the second printing (p344) prints it clean, with the point. Recovered to `data/plate-notes/7774.tsv`; injected
  as `[cn: * | …]` after *a\** and before the point, where Migne sets the key. The English carries a translated `[nt:]` there (stint
  that reaches 0026). Otherwise CHECKED ZERO on all 37 pages, every layer. The only other foot matter is signatures: p330 `PATROL.
  LXIV.` / `21`; p346 `PATROL. LXIV.` / `22`. Specks at 640B, 641C, 655A, 661A, 677D, 681A, 691D are not keys.
- **Migne's inline brackets (Pattern 19, his own, no marker of ours):** 643B *nullo [modo] fit*, translated inside the same brackets.
- **Greek: none** printed in Greek type on any page, and none in the TEI. Greek words appear in Latin letters (§0).
- **Figures / tables: none** on any page. The letter schemes (*a, b, c; m, n, x; p, r, s*) and the term triples are text.

## §0. GLOSSARY (whole work; read ahead in all thirty-six chunks; later stints keep these renderings)

These renderings adopt `7773/cruces.md` (C4, Boethius's *Posterior Analytics*, the closest), `7787/cruces.md` (C7, the categorical
syllogism), `7772` (C2), `7788`, `7781` (C3) and `7784` (C1). The third column names any new or split rendering.

| Latin | English | note |
|---|---|---|
| *syllogismus; syllogizare; syllogisticus; asyllogistus* | syllogism; to syllogize; syllogistic; asyllogistic | 7772/7773 |
| *propositio; intervallum* | proposition; interval | *intervallum* **new** (643A *ambo intervalla particularia*): Boethius's word for a premiss; kept literal |
| *terminus; medium; extremum; extremitas* | term; middle; extreme; extremity | *extremum* "extreme" (7773); *extremitas* **split** "extremity", so the two Latin words stay apart: *major / minor extremitas* "major / minor extremity" |
| *primum; postremum / postremus* | the first; the last | the term-positions of the first figure |
| *figura; modus* | figure; mode | 7787/7788 |
| *perfectus; imperfectus; perficere* | perfect; imperfect; to perfect | 7787 |
| *universalis; particularis; indefinitus; definitus; singularis* | universal; particular; indefinite; definite; singular | 7787 |
| *praedicativus; privativus; affirmativus; negativus* | predicative; privative; affirmative; negative | 7773/7781 |
| *inesse; inest; insunt* | to be in | 7781/7773. *omni / nulli / alicui inesse* "to be in every / in none / in some"; *non omni* "not in every" |
| *de omni; de nullo; praedicari* | of every; of none; to be predicated | 7773 |
| *in toto esse* | to be in as in a whole | 639B/641D *in toto medio* "in the middle as in a whole" |
| *convertere; converti; conversio* | to convert; to be converted; conversion | 7787 |
| *de inesse; ex necessitate; necessarius* | of being in; of necessity; necessary | |
| *contingere; contingens* | to be possible (modal, and *contingit* + infinitive "it is possible"); contingent | 7773. Split by sense where *contingit* plainly means "it happens"; the split is logged as a crux at the site |
| *possibilis; impossibilis* | possible; impossible | |
| *per impossibile; ad impossibile (ducere)* | through the impossible; (to lead) to the impossible | 7773/7787 |
| *ostensivus; ostendere; monstrare; demonstrare* | ostensive; to show; to exhibit; to demonstrate | 7773 (*monstrare* kept apart from *ostendere*) |
| *demonstratio; demonstrativus* | demonstration; demonstrative | 7773 |
| *hypothesis; ex hypothesi; supponere; suppositio* | hypothesis; from hypothesis; to suppose; supposition | 7773 |
| *ponere; positio; positum* | to posit (to place, of a term's position); position; what was posited | 7773 |
| *sumere; sumptio; assumere; assumptio* | to take; taking; to assume; assumption | 7773 (*sumptio*), 7787 (*assumptio*) |
| *conclusio* | conclusion | |
| *colligere* | to collect | 7787/7788. ⚑ 7772 has "to infer": a tier inconsistency; this work follows its syllogistic siblings |
| *resolvere; resolutio; reducere; reductio* | to resolve; resolution; to reduce; reduction | 7787 |
| *transponere; permutatim; permutari* | to transpose; alternately; to be interchanged | **new** |
| *prosyllogismus; problema; propositum* | prosyllogism; problem; what is proposed | **new** |
| *conjugatio* | conjugation | **new** |
| *consequi; sequi; consequens* | to follow upon; to follow; consequent | |
| *in principio petere; petitio principii* | to ask for that which is in the beginning; the asking for the beginning | 7772 (the formula); head of Lib. II cap. XVIII |
| *dialecticus; demonstrativus; rhetoricus* | dialectical; demonstrative; rhetorical | |
| *interrogare; interrogatio; percontari* | to question; question; to inquire | 7772/7773 |
| *probabilis; apparens* | probable; apparent | 7772 |
| *oratio* | speech | 7772/7787 |
| *disciplina; indisciplina* | discipline; indiscipline | 7773. *indisciplina* (642C, a term) **new** |
| *scientia; scire* | knowledge; to know | 7773 |
| *opinio; opinari* | opinion; to opine | 7773 |
| *studiosus* | worthy | **new** (*Pittacus est studiosus*; *disciplinam studiosam*) |
| *habitus; prudentia* | habit; prudence | 7784 |
| *genus; species; differentia; proprium; accidens; secundum accidens* | genus; species; difference; property; accident; according to accident | 7784 |
| *quod quid est; propter quid* | what it is; the wherefore | 7773 |
| *appellatio* | appellation | 640B *secundum unamquamque appellationem* |
| *nomen infinitum; est non bonum* | infinite name; "is not-good" | 7787 hyphenation: *non homo* "not-man" |
| *eligendus; fugiendus* | to be chosen; to be fled | Lib. II cap. XXII |
| *signum; indicium; enthymema; physiognomicus* | sign; indication; enthymeme; physiognomic | Lib. II capp. XXVII–XXVIII |
| *instantia* | instance | 7772/7773 |
| *inductio; exemplum; deductio* | induction; example; deduction | Lib. II capp. XXIII–XXV |
| *elenchus; catasyllogismus; corratiocinatio* | *elenchus*; *catasyllogismus*; corratiocination | Greek in Latin letters kept italic as printed |
| Greek in Latin letters | kept italic in the printed form | *ecthesis* (Lib. I cap. XXXVI), *anadiplosis* (XXXVIII), *epagoge*, *apagoge*, *paradigma*, *enstasis*, *eicos*, *asymeter* (Lib. II); case adjusted only where English syntax needs the nominative |
| *ratio* | account (defining speech); reason | 7781/7773, split by sense. 643D term *ratio* "reason" |

## §1. CONVENTIONS

- **Translated as Latin**, close to Boethius's order and syntax, as 7773 §1.
- **Letters** of the term schemes are italic, as printed (*a, b, c*; *m, n, x*; …). **Their roles are decided by the argument**, since the
  letters do not decline. Boethius's order is regular (*nulli b inest a* "*a* is in no *b*": the dative stands next to its *omni / nulli /
  alicui*), but not always: 640C *neque a nulli inerit b* is the converse "*b* … in no *a*", while 640D *nec a nulli inerit b* is the
  contradiction "*a* … in no *b*". Each site is rendered by what the proof needs and the choice is not marked.
- **Proposition labels** *a b*, *b c*, *m n* stay as printed ("the proposition *a b*").
- **Example propositions and term lists run on without quotation marks** (*Termini … animal, homo, equus* "the terms … animal, man,
  horse"). A word mentioned as a word may be italic where the English is otherwise unreadable (641C *it is possible* / *is*).
- **Doubled negatives (Wilson, 2026-12-04): rendered literally, with `[cj:]` where the English flips the sense.** This work's commonest
  formula is the conversion clause *neque / nec* + *nulli*, e.g. 640C *si ergo nulli b inest a, neque a nulli inerit b*, "neither will *b*
  be in no *a*" `[cj: *neque a nulli inerit b*; read *a nulli inerit b*, "*b* will be in no *a*"]`. The same shape recurs with *non …
  nullo modo* (643A, 643C) and *Nec … non erit syllogismus* (642D). ⚑ **It recurs throughout the work; later stints will fire many more.**
  The printed form opens each `[cj:]` and must be a verbatim substring of the Latin (verify-english enforces this).
- **Migne's inline brackets** are translated inside the same brackets (643B *nullo [modo] fit* "in no [manner] does it come to be").
- **Heads:** `## BOOK ONE` / `## BOOK TWO`, following the TEI's unpointed *LIBER PRIMUS*; `## CHAPTER ONE.` (*CAPUT PRIMUM*),
  `## CHAPTER II.` …, with the italic subtitle translated on the same line.
- **Sentence anchors: ONE stamp per Latin stamp**; ids are not repeated across column anchors (7773 §1).
- **The asterisk note** (696C) takes a translated `[nt:]` at the same point in the English (CLAUDE.md, asterisk layer): suggested
  "This place labours under some grave fault."
- **Second person:** singular *thou* (Pattern 17), plural *you*.
- **Negation (7a):** every *non / nec / neque / nullus / nihil* carried; see the polarity read below.

## Chunk table

| chunk | words | cols | contents | stint |
|---|---|---|---|---|
| 0000 | 1001 | 0639A–0641C | Lib. I, capp. I–III | **C8a, done** |
| 0001 | 829 | 0641D–0643B | cap. IV | **C8a, done** |
| 0002 | 876 | 0643C–0645B | cap. V | **C8a, done** |
| 0003 | 836 | 0645C–0647A | | |
| 0004 | 945 | 0647B–0649A | | |
| 0005 | 1190 | 0649B–0651C | | |
| 0006 | 1103 | 0651D–0654B | | |
| 0007 | 1382 | 0654C–0657B | | |
| 0008 | 743 | 0657C–0659A | | |
| 0009 | 922 | 0659B–0661A | | |
| 0010 | 980 | 0661B–0663B | capp. XVIII–XIX | |
| 0011 | 1180 | 0663C–0666A | capp. XX–XXII | |
| 0012 | 1139 | 0666B–0668C | capp. XXIII–XXVI | |
| 0013 | 849 | 0668D–0670C | capp. XXVII–XXVIII | |
| 0014 | 1048 | 0670D–0672C | cap. XXIX | |
| 0015 | 758 | 0672D–0674C | capp. XXX–XXXI | |
| 0016 | 1190 | 0674D–0677B | capp. XXXII–XXXV | |
| 0017 | 1137 | 0677C–0679D | capp. XXXVI–XXXVIII | |
| 0018 | 738 | 0680A–0681C | capp. XXXIX–XL | |
| 0019 | 690 | 0681D–0683A | cap. XLI | |
| 0020 | 1184 | 0683B–0686A | cap. XLII; LIBER SECUNDUS head | |
| 0021 | 453 | 0685A–0686B | Lib. II cap. I | |
| 0022 | 1478 | 0686C–0688D | cap. II | |
| 0023 | 731 | 0689A–0690B | cap. III | |
| 0024 | 932 | 0690C–0692A | cap. IV | |
| 0025 | 887 | 0692B–0694A | capp. V–VI | |
| 0026 | 1174 | 0694B–0696C | capp. VII–IX; the `[cn: *]` at 696C | |
| 0027 | 483 | 0696D–0697C | cap. X | |
| 0028 | 1186 | 0697D–0699D | capp. XI–XIII | |
| 0029 | 1014 | 0700A–0702A | capp. XIV–XVI | |
| 0030 | 898 | 0702B–0704A | capp. XVII–XVIII | |
| 0031 | 880 | 0704B–0706A | capp. XIX–XX | |
| 0032 | 808 | 0706B–0707C | cap. XXI | |
| 0033 | 1069 | 0707D–0709C | capp. XXII–XXIV | |
| 0034 | 935 | 0709D–0712A | capp. XXV–XXVII | |
| 0035 | 303 | 0712B–0712C | cap. XXVIII | |

## §2. TEI patches and stint-1 cruces

### TEI patch (`data/tei-patches/7774.json`; applied at chunking, unique)

1. **0699D/700A** head of Lib. II cap. XIV, TEI *Quo rusta* → **justa**. Our scan p355 (600 dpi) wears the *j* to a dotless stroke;
   the second printing p346 prints *Quo justa* clean. Digitization fault. (The head still reads oddly: *Quo justa, et quae ad
   impossibile ducit demonstratio, differant*; the stint at 0029 renders it as printed and logs it.)

Second printing (`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`): **the page map drifts** inside this work, p316 = 635/636, p318 =
641/642, p319 = 643/644, p344 = 695/696, p346 = 699/700. Calibrate at the corners before each use.

### Observed at the plate, no change

- 643D *neque x nulli n inerit*: printed *n* on our scan (p327, 300 dpi) and on the second printing (p319). Crux 9.
- 643D *Termini … non inesse, substantia, animal, lapis, medium, substantia*: printed so, both printings. Crux 11.
- 644C *et m nulli, / n etiam m nulli x inerit*: printed so (line break after *nulli,*). Crux 12.

### Cruces, chunks 0000–0002

1. **0000 ⟦p2⟧ ⟦s7⟧ (639B) *sive universali, vel particulari*:** printed *sive* (collated, p325). As printed it contradicts the
   definition (the indefinite is the proposition with no quantity, and both examples have none). Rendered "whether universal [cj:
   *sive*; read *sine*, …], or particular".
2. **0000 ⟦p2⟧ ⟦s19⟧–⟦s20⟧ (639D) *Dico autem eo quod haec sunt, propter haec accidere*:** kept as Boethius's gloss on his own
   formula: "And I say by the fact that these are, to befall on account of these."
3. **0000 ⟦p3⟧ ⟦s2⟧ (640B) *neque bonum nullum, erit voluptas*:** doubled negative; literal + `[cj:]` (§1). The plate's comma
   after *nullum* is not followed into the English.
4. **0000 ⟦p3⟧ ⟦s8⟧, ⟦s11⟧, ⟦s12⟧ (640C–D) and ⟦p4⟧ ⟦s7⟧ (641A):** the conversion formula, four `[cj:]` (§1). Letter roles by the
   argument (§1).
5. **0000 ⟦p4⟧ ⟦s6⟧ (641A) *nam et necessarium, et non necessarium, et possibile contingere dicimus*:** "for we say that both the
   necessary and the not necessary and the possible are possible", *contingere* as §0.
6. **0000 ⟦p4⟧ ⟦s13⟧ (641B) *in eo quod nata sunt*:** "in that they are naturally so".
7. **0000 ⟦p4⟧ ⟦s16⟧ (641C) *nam et contingit ipsi est similiter ordinatur*:** "for *it is possible* too is ordered likewise to
   *is*"; the mentioned words italic (§1).
8. **0001 ⟦p1⟧ ⟦s26⟧ (642C–D) *Nec quando … non erit syllogismus*** and **⟦s33⟧ (643A) *Neque enim si … non erit syllogismus nullo
   modo*:** literal + `[cj:]`. 0002 ⟦p1⟧ ⟦s4⟧ (643C) *Perfectus igitur non erit syllogismus nullo modo* the same.
9. **0002 ⟦p1⟧ ⟦s7⟧, ⟦s8⟧, ⟦s10⟧ (643C–D):** the conversion formula, three `[cj:]`. At ⟦s8⟧ the printed *n* is also wrong by the proof
   (the converse of *m nulli x* is "*x* … in no *m*"; *n* is reached only after the next step). Printed *n* on both printings, so one
   `[cj:]` carries both: `[cj: *neque x nulli n inerit*; read *x nulli m inerit*, "*x* will be in no *m*"]`. No `[sic:]`: a
   well-formed letter is not a type defect.
10. **0002 ⟦p1⟧ ⟦s14⟧ (643D) *Nec quando de n nec de x nullo praedicatur m*:** "Nor when *m* is predicated neither of *n* nor of *x* of
    none" + `[cj: *de n nec de x nullo*; …]`.
11. **0002 ⟦p1⟧ ⟦s13⟧ (643D) *non inesse, substantia, animal, lapis, medium, substantia*:** five words for a triple; rendered as printed.
12. **0002 ⟦p1⟧ ⟦s37⟧ (644C) *et m nulli, n etiam m nulli x inerit*:** rendered with the printed comma, "and *m* in none, *n* also, *m*
    will be in no *x*". The sense wants *m nulli n, etiam m nulli x*; no marker, since the polarity is right and only the comma is
    displaced.
13. **0002 ⟦p1⟧ ⟦s20⟧ (644A–B) *nulli m inerit, n m vero supponebatur*:** the same displaced comma: "it will be in no *m*, *n*; but *m*
    was supposed …". No marker.
14. **0002 ⟦p1⟧ ⟦s22⟧ (644B) *Rursus si n quidem omni m, x vero alicui non inest*:** "if *m* is in every *n*, but is not in some *x*":
    *n … omni* and *x … alicui* are the datives, *m* the subject, as ⟦s23⟧'s proof requires.
15. **0001 ⟦p1⟧ ⟦s31⟧ (643A) *… (hoc enim dictum est prius) manifestum; ergo est quoniam …*:** the plate's semicolon falls after
    *manifestum*; rendered as pointed ("… manifest; therefore it is that …").

### Polarity read (0000–0002)

Every *non / nec / neque / nullus / nihil* carried. The thirteen `[cj:]` above are all of the doubled-negative class (plus the *sive*
site), and each flips only in the English reading; none emends the Latin.
