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

## Stint 2 (chunks 0003–0005)

**C8b, Opus, 2026-12-04.** Translated chunks **0003–0005** (cols 645B–651C, 2,971 Latin words, Lib. I capp. VI–XI), collated word
by word at the plate on pp. 328 (from 645B), 329, 330 and 331 (to 651C), corners first on every page. Second printing calibrated at
the corners: **w2 p320 = 645/646, p321 = 647/648, p322 = 649/650, p323 = 651/652** ((column − 5)/2 still holds here); its left margin
is clipped on p320 and p322. No foot notes, no Greek, no figures in these columns; paragraph breaks as in the TEI. Plate reads:
`data/briefs/7774-PLATE-READS-b.json`. Two pending TEI patches: `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0003–0005: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 6 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Pending TEI patches (the English follows the construing reading; no marker)

16. **0003 ⟦p1⟧ ⟦s40⟧ (646D) *inani matum*:** a line-break division. The first printing (p328) sets `inani` at the line end with no
    hyphen; the second printing (p320) sets `inani-|matum`. One word, joined per the line-break ruling: "inanimate". Pending patch.
17. **0004 ⟦p3⟧ ⟦s5⟧ (648D) *in que autem c homo*:** the first printing (p329) and the TEI print *in que*, which does not construe. The
    second printing (p321) prints *in quo*, the formula of 650C *in quo b animal* and 651A *in quo autem c animal*. E11: rendered "and
    that in which *c*, man". Pending patch toward the second printing.

### `[cj:]` sites (all printed so in BOTH printings unless said)

18. **0003 ⟦p1⟧ ⟦s13⟧ (645D) *neque quando ambo de nullo s dicuntur, non erit syllogismus*:** *neque … non*, the §1 doubled negative.
    Literal + `[cj:]` (read *erit syllogismus*). The second printing was not opened at this line.
19. **0003 ⟦p1⟧ ⟦s39⟧ (646D) *Neque si uterque … nullo modo erit syllogismus*:** *Neque … nullo modo*. Literal "Nor if …, will there in
    no manner be a syllogism" + `[cj: *Neque si*; read *Et si*, …]`, as 0001 ⟦s33⟧ / 0002 ⟦s4⟧. Both printings (p328, p320).
20. **0005 ⟦p1⟧ ⟦s6⟧ (649B) *Rursum non ergo neque b ipsi c*:** *non … neque*. Rendered "Again, then, not neither *b* to *c*" +
    `[cj: *non ergo neque*; read *ergo neque*, …]`. The sense: by conversion *b* is possible to no *c*. Both printings (w2 p322 clipped
    at the left, *Rursum non ergo* | *…psi c* legible).
21. **0005 ⟦p1⟧ ⟦s9⟧ (649C) *neque c nulli b inerit ex necessitate*:** the conversion formula (§1). `[cj:]` read *c nulli b inerit*.
22. **0005 ⟦p1⟧ ⟦s11⟧ (649D) *non inerit ergo nec homo nulli albo*:** three negatives for "man too will be in no white". Rendered
    "then man too will not be in no white" + `[cj: *non inerit ergo nec homo nulli*; read *inerit ergo et homo nulli*, …]`. Both
    printings.
23. **0005 ⟦p2⟧ ⟦s11⟧ (650C) *Ostensum est enim in prima figura quoniam privativa propositione necessaria, nec conclusio erit
    necessaria*:** printed so in both printings (p330; w2 p322). As printed it contradicts this very chapter: 650B ⟦s2⟧ says that when the
    privative is necessary the conclusion IS necessary. It also contradicts the first-figure result it cites, restated at 649C ⟦s8⟧ *cum
    non est necessaria quae ad majorem est privativa, nec conclusio erit necessaria*. The argument here (privative not necessary, by
    ⟦s9⟧) needs *non necessaria*. Pattern 18 with the author's own control: `[cj: *privativa propositione necessaria*; read *privativa
    propositione non necessaria*, …]`. This is a dropped *non*, not a doubled negative.

### Renderings and observations (no marker)

24. **0003 ⟦s2⟧ (645B) *Medium autem in hac dico, quo ambo praedicamus*:** "that of which we predicate both". *quo* stands for *de quo*:
    the third figure's middle is the subject of both (⟦s5⟧ *p et r inerunt omni s*).
25. **0003 ⟦s4⟧ (645B) *Perfectus igitur non fit syllogismus, nec in hac figura*:** "does not come to be, not in this figure either".
    Both negatives carried, and the English does not flip. Likewise 0003 ⟦s43⟧ *non erit, neque privativum, neque affirmativum* and 0005
    ⟦s35⟧ *non erit conclusio neque necessaria, neque inesse*: the *neque … neque* is set in apposition ("there will not be a
    conclusion, neither necessary nor of being in"), which keeps every negative and reads right. No `[cj:]`.
26. **0003 ⟦s14⟧ (645D) *homo, equus inanimatum, medium, inanimatum*:** printed so, with no comma after *equus* (p328). Rendered as
    printed, as stint 1's crux 11.
27. **0003 ⟦s8⟧, ⟦s20⟧; 0004 ⟦s6⟧–⟦s9⟧ *expositio; exponere; expositum*:** "setting out; to set out; what was set out" (7772 glossary).
    0004 ⟦s6⟧ (648B) *necesse est exponentes, cui alicui utrumque non inest, de hoc facere syllogismum* is rendered "it is necessary that
    those who set out that some one in which each is not in make the syllogism about this". **New to §0:** *expositio* "setting out".
28. **0003 ⟦s22⟧ (646B) *sine deductione*:** "without deduction" (§0 *deductio*).
29. **0004 ⟦p1⟧ ⟦s10⟧ (647C) *Similiter autem in aliis*:** the TEI sets no sentence stamp after the anchor, so it stays inside ⟦s10⟧.
30. **0004 ⟦p3⟧ ⟦s8⟧ (649A) *nam c sub b est, b autem omni a inerat ex necessitate*:** printed so in both printings (p330; w2 p322).
    The proof needs "*a* was in every *b*" (the premise of the same sentence, *a quidem omni b insit ex necessitate*). Rendered that way:
    the letters do not decline, and *b … omni* can stand as a fronted dative (§1, letter roles by the argument, unmarked).
31. **0005 *contingere* in the mixed-necessary chapters (capp. X–XI).** §0's rendering is kept: "to be possible". With a dative and no
    infinitive, the necessary privative premise reads *a b quidem nulli contingat* (649B ⟦s3⟧) "let *a* be possible to no *b*", and
    likewise ⟦s3⟧–⟦s5⟧ "possible to no …". "Possible to none" is the Latin's own sense of the necessary negative. With an infinitive
    (⟦s15⟧ *nulli contingat inesse*) it is "let it be possible for *a* to be in no *b*". **Split (logged, per §0):** 651B ⟦s27⟧ *si enim a
    nulli c ex necessitate contingit* "if *a* happens to no *c* of necessity". "Is of necessity possible to none" would be self-defeating
    English. 651B ⟦s30⟧ *vigilatio autem contingit nulli* is elliptical after *inesse* in the same sentence, so it reads "it is possible
    for waking to be in none" (the contingent premise). 651A ⟦s24⟧ *a autem omni c contingit* "*a* is possible to every *c*".
32. **0005 ⟦s11⟧ (649C) *Et his existentibus, necessarium ut sit a animal*:** "And these being so, it is necessary: as let *a* be
    animal …", kept as Boethius's compressed transition.
33. **0005 ⟦p2⟧ ⟦s6⟧ (650B) *convertitur enim c alicui a*:** "for it is converted, *c* to some *a*".
34. **0005 ⟦p2⟧ ⟦s7⟧ (650C) *neque a alicui b inerit ex necessitate*:** a single negative ("nor will *a* be in some *b* of necessity").
35. **0005 ⟦p2⟧ ⟦s24⟧ (651A) *et a non necessario b*:** elliptical, "and *a* not necessarily to *b*".
36. **0005 ⟦p2⟧ ⟦s34⟧ (651C) *inexistentem*:** "in-existing", the adjective of *inesse*.
37. **0005 ⟦p1⟧ ⟦s15⟧ (650A) *quae sunt, c non inerit b*:** the plate's comma after *sunt* is not followed ("of those which are *c*").
38. **Printing differences, first printing construes, nothing changes:** 646A second printing *necesse et fieri* (first *necesse est*);
    646D *p omnis r* (*omni*); 648D *tale esset b* (*esse*); 650C *privativa et non necessario* (*necessaria*).

### Polarity read (0003–0005)

Every *non / nec / neque / nullus / nihil* is carried. Six `[cj:]`. Five are of the doubled-negative class (§1); each flips only in the
English reading and none emends the Latin. The sixth (650C) is a missing *non*, argued from two statements of the same rule in the
author's own text. No sense was flipped silently. The single-negative *neque* clauses (650C ⟦s7⟧) and the apposed *non … neque …
neque* (⟦s4⟧, ⟦s43⟧ of 0003; ⟦s35⟧ of 0005) keep every negative without a marker.

## Stint 3 (chunks 0006–0008)

**C8c, Opus, 2026-12-04.** Translated chunks **0006–0008** (cols 651D–659A, 3,228 Latin words, Lib. I capp. XII–XV), collated word by
word at the plate on pp. 331 (from 651D), 332, 333, 334 and 335 (to 659A), corners first on every page (651/652, 653/654, 655/656,
657/658, 659/660). Second printing calibrated at the corners: **w2 p323 = (651)/652, p324 = (653)/654, p325 = 655/656, p326 =
659/660**. ⚠ **The second-printing scan has no leaf for cols 657/658**, so from 659 its map is (column − 7)/2. Cols 657–658 rest on
the first printing alone. No foot notes, no Greek, no figures in these columns; paragraph breaks as in the TEI (656B). Plate reads:
`data/briefs/7774-PLATE-READS-c.json`. One pending TEI patch, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0006–0008: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 4 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Pending TEI patch (the English renders the plate; no marker)

39. **0006 ⟦p2⟧ ⟦s5⟧ (651D) *quare et opposito his contingit esse*:** the TEI's *opposito*. Our scan (p331) prints `opposit` with a worn
    final letter that has the shape of an *a*; the second printing (p323) prints *opposita* clean. *opposita his … eadem erunt* "the
    opposites to these … will be the same" is the only construal. English renders the plate; patch filed.

### `[cj:]` sites (printed so in BOTH printings unless said)

40. **0006 ⟦p2⟧ ⟦s7⟧ (652A) *Erit ergo contingens necessarium, et non necessarium contingens*:** as printed, "the contingent will be
    necessary". That contradicts the definition two sentences up (⟦s2⟧ *quo non existente necessario*) and the reason given at ⟦s9⟧,
    *quod est contingens non est necessarium*. Pattern 18 with the author's own control: `[cj: … read *Erit ergo contingens non
    necessarium* …]`. A dropped *non*, as stint 2's crux 23; both printings (p331; w2 p323). ⚑ The blind reader should weigh ⟦s3⟧ *Nam
    necessarium aequivoce contingere dicitur*: one could argue that the necessary is "contingent" in the equivocal sense. The
    contradiction with ⟦s9⟧, which follows as a reason (*Quoniam enim*), is why the marker fired.
41. **0006 ⟦p4⟧ ⟦s20⟧ (654A) *nam necessarium uno erat contingens*:** *uno* printed in both printings (p332; w2 p324). As printed it
    reads "for the necessary was possible in one [way]". That is grammatical only with *modo* understood, and it gives no reason
    for the conclusion it supports ("there will not be a syllogism of the possible"). The argument needs "the necessary was not
    possible", which the imperfect *erat* refers back to: 651D ⟦s2⟧, ⟦s9⟧. The chapter's own closing rule, ⟦s23⟧ *contingere sumere
    non in necessariis*, says the same. Rendered literally, "possible in one way", + `[cj: … read *necessarium non erat contingens*
    …]`. Same caveat as crux 40 (the equivocal sense of ⟦s3⟧). This is the stint's least certain marker; the blind read should
    test it.
42. **0007 ⟦p2⟧ ⟦s6⟧ (656C) *non erit syllogismus nullo modo*:** the §1 doubled negative. Literal "there will not be a syllogism in no
    manner" + `[cj:]` (read *erit syllogismus nullo modo*). Both printings (p333; w2 p325).
43. **0008 ⟦p1⟧ ⟦s28⟧ (658D) *Nec quando … non sic erit syllogismus*:** *Nec … non*, §1. Literal "Nor when …, will there not thus be a
    syllogism" + `[cj:]` (read *sic erit syllogismus*). **First printing only** (p334). The second-printing scan lacks this leaf.

### Renderings and observations (no marker)

44. **0006 ⟦p2⟧ ⟦s5⟧ (651D) *Nam non contingit esse, non possibile esse, …*:** under §0, *contingit* and *possibile* both come out as
    "possible", so the first two members of the list would be the same English twice. Each of those two is given its Latin in
    parentheses, as a mention: "*it is not possible to be* (*non contingit esse*), *it is not possible to be* (*non possibile
    esse*)". This is the one place in the chunks where §1's "a word mentioned as a word" needed more than italics. The opposed
    list (*contingit esse, et non impossibile esse, et non necesse non esse*) has no collision and takes no parentheses.
45. **0006 ⟦s12⟧–⟦s17⟧ *natum est esse; infinitum*:** "what is naturally so" (0000 crux 6, *in eo quod nata sunt*) and "the infinite"
    (§0 *nomen infinitum* "infinite name"). *infinitum* is kept apart from *indefinitus* "indefinite", which this chapter also uses
    (653D *indefinitae*). ⟦s12⟧ *quod plerumque fit et deficit, necessarium*: the plate's comma before *necessarium* is not
    followed: "what comes about for the most part and falls short of the necessary".
46. **0006 ⟦s18⟧ (652C) *pene orationes et considerationes fiunt de sic contingentibus*:** "speeches and considerations come about
    almost about things possible in this way". *pene* is kept where Boethius sets it.
47. **0006 ⟦s20⟧–⟦s22⟧ (652D) *de quo b, a contingere*:** the formulas are mentioned, so they are italic as wholes ("*a to be possible
    of that of which b*"). ⟦s20⟧ is a long *Quoniam* clause with no main verb (the main clause is ⟦s21⟧). The English keeps it as a
    fragment and does not join the stamps.
48. **0006 ⟦p4⟧ ⟦s17⟧ (653D) *primum postremo et nulli contingit, et omni ex necessitate inesse*:** one *contingit* governs both
    infinitives (the second *inesse* is shared): "it is possible for the first both to be in none of the last and to be in every one
    of necessity". ⟦s20⟧ restates it as *omni postremo primum necesse inesse, et nulli contingere inesse*.
49. **0006 ⟦s18⟧ *vestis*; 0007 ⟦s18⟧, 0008 ⟦s25⟧ *tunica*:** "garment"; "tunic". Kept apart. Term words: *nix* "snow", *pix* "pitch",
    *corvus* "raven", *cygnus* "swan", *intelligens / intelligere* "understanding / to understand", *movens* "moving".
50. **0007 ⟦p1⟧ ⟦s6⟧ (654D) *[0654D] Primum autem dicendum*:** the TEI sets no sentence stamp after the anchor. It stays inside ⟦s6⟧, as
    stint 2's crux 29. The plate sets no break here (stint 1 checked it flush in the run).
51. **0007 ⟦s7⟧ (654D) *si ergo aliud possibile quidem est*:** *aliud* rendered "the other" as printed (the sense wants "that one", *a*).
    The polarity is untouched; no marker.
52. **0007 ⟦s10⟧ (655A) *nam sic dicitur de d, d autem de e, et c de e*:** *sic* printed in both printings (p333; w2 p325). The parallel
    *d … e … c* wants a letter, *c dicitur de d*, where *sic* stands. Rendered as printed: "for thus it is said of *d*". No
    marker: it is a lost letter, not a polarity, and *sic* construes.
53. **0007 ⟦s18⟧ (655B) *Sed positum erat omni c contingere inesse*:** printed *c* in both printings. The contradiction the reductio
    needs is with the premise of ⟦s15⟧ (*a* … *omni b*), so the letter is suspect. The Latin gives the infinitive no subject, and the
    English keeps that: "it had been posited that it is possible to be in every *c*". Crux only. The same unsubjected form recurs
    at ⟦s20⟧ (*non omni possibile inesse*).
54. **0007 ⟦s19⟧, ⟦s28⟧ *Falso enim posito, et non impossibili, quod accidit est impossibile*:** rendered as printed. ⟦s12⟧ says that
    what follows from a false and not impossible position is false and not impossible. In the reductio the impossibility therefore
    comes from the added assumption, and the sentence is the elliptical step of that argument, not a contradiction of ⟦s12⟧. No
    marker.
55. **0007 ⟦s33⟧ (656A) *non enim necesse est nullum hominem moveri, sed necesse est aliquem*:** printed so in both printings (p333; w2
    p325). The second clause ("but it is necessary that some one be [moved]") could be read as wanting *nec*. But the sentence only
    has to show that the conclusion is not necessary, and as printed it does that. Rendered as printed; crux only.
56. **0007 ⟦s1⟧, ⟦s29⟧, ⟦s34⟧; 0008 *ejus quod est nulli (ex necessitate) inesse*:** "of being in none of necessity"; "of that which is
    to be in none, or not in every, of necessity". Kept as printed throughout. Mentioned infinitives are italic where the English
    would otherwise run them together (*not to be in*, *to be possible not to be in*).
57. **0007 ⟦p2⟧ ⟦s4⟧ (656B) *nullo modo fit necessarium*:** a single negative, "the necessary comes about in no manner".
58. **0007 ⟦s17⟧ (657B) *Nec cum …, nec sic erit syllogismus*:** *Nec … nec*, resumptive. "Nor when …, not so either will there be a
    syllogism". This keeps both negatives and reads right in English, so there is no `[cj:]` (stint 2's crux 25). Contrast 0008
    ⟦s28⟧ *Nec … non sic* (crux 43), where the English flips.
59. **0008 *contingere* with *ex necessitate* (658A ⟦s10⟧ *a quidem nulli contingat b ex necessitate*; 658B–C ⟦s20⟧ *a quidem nulli b
    contingit inesse ex necessitate*):** stint 2's split (crux 31) is kept: "let *a* happen to no *b* of necessity"; "if *a* happens to
    be in no *b* of necessity". "Possible … of necessity" would defeat itself. Where *contingere* stands without *ex necessitate*, it is
    "possible" (§0).
60. **0008 ⟦s4⟧ (657C) *et contingentis non esse, et non inesse*:** "both of the contingent not being and of not being in", as
    printed (the conclusion is elliptical; *erit conclusio* is understood from ⟦s3⟧).
61. **0008 ⟦s17⟧ (658B) *Quando autem non contingere, non erit ex necessitate*:** "it will not be of necessity", as printed. The
    elliptical subject is the syllogism of ⟦s16⟧.
62. **0008 ⟦s30⟧ (658D) *et album inanimato alicui est necessarium inesse, et non contingit inesse*:** "and it is not possible to be
    in", as printed. The term triple is shown to serve both the necessary and the not-possible.
63. **Printing differences, first printing construes, nothing changes:** 651D second printing *manifestam* (first *manifestum*);
    655A *porpositiones* (*propositiones*); 655A *simul esse necessario, sed etiam necessarium possibile* (*necessarium … possibili
    possibile*).

### Polarity read (0006–0008)

Every *non / nec / neque / nullus / nihil / nunquam* is carried. Four `[cj:]`. Two are of the §1 doubled-negative class (656C, 658D);
each flips only in the English reading and none emends the Latin. Two are a missing negation argued from the author's own definition
of the contingent (652A *contingens necessarium*; 654A *uno* for *non*). Crux 41 is the less certain. Resumptive *nec … nec* (657B)
and the apposed *neque … neque … neque … neque non* (653D ⟦s16⟧) keep every negative without a marker. No sense was flipped silently.
Three letter or word sites (655A *sic*, 655B *omni c*, 656A *sed necesse est*) are cruces only, because the polarity is not at stake.
