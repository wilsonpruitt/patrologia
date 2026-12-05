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

## Stint 4 (chunks 0009–0011)

**C8d, Opus, 2026-12-04.** Translated chunks **0009–0011** (cols 659B–666A, 3,082 Latin words, Lib. I capp. XVI–XXII), collated word
by word at the plate on pp. 335 (from 659A), 336, 337 and 338 (to 666A), corners first on every page (659/660, 661/662, 663/664,
665/666). Second printing calibrated at the corners: **w2 p326 = 659/660, p327 = (661)/662, p328 = 663/664, p329 = (665)/666**, so
(column − 7)/2 holds through this range; its left margin is clipped on p327 and p329, and the right edge of p328 is blotted. It was
read in full on p326 and at every marker, crux and patch site after that. No foot notes, no Greek, no figures in these columns; paragraph
breaks as in the TEI (659D *Quare ei quod est*; 662B *Quando autem fuerit* is flush in the run, as stint 1 found). Plate reads:
`data/briefs/7774-PLATE-READS-d.json`. Three pending TEI patches, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0009–0011: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Pending TEI patches (the English renders the reading that construes; no marker)

64. **0010 ⟦p2⟧ ⟦s25⟧ (662C) *fit et non fit syllogismus Palam et quoniam*:** the first printing (p336) and the TEI set no point after
    *syllogismus*; the second printing (p327) prints *syllogismus. Palam*. E11: the English breaks the sentence there ("… a syllogism
    comes about and does not come about. It is plain too …"), inside the one stamp. Pending patch toward the second printing.
65. **0010 ⟦p3⟧ ⟦s8⟧ (662D/663A) *necesse est a alicui [0663A] cui b*:** both printings set `ali-` at the foot of col. 662 and `cui` at the
    head of col. 663 (p336/p337; w2 p327/p328): one word, *alicui*. The TEI doubles *cui*. The English renders *alicui* once ("it is
    necessary that it be possible for *a* not to be in some [0663A] *b*"). Pending patch.
66. **0011 ⟦p2⟧ ⟦s11⟧ (664C) *quemadmodum! et in prioribus*:** the plate prints no mark (p337; w2 p328 *quemadmodum est*). The TEI's `!`
    is a digitization fault; the English ignores it. Pending patch.

### `[cj:]` sites (printed so in BOTH printings)

67. **0010 ⟦p2⟧ ⟦s4⟧ (661B) *Simul autem manifestum quoniam neque inest b nulli c*:** *neque … nulli*, the §1 doubled negative. The
    reductio that follows (*ponatur enim inesse … sed omni ponebatur contingere*) proves that *b* is in no *c*. Literal "that neither is
    *b* in no *c*" + `[cj: *neque inest b nulli c*; read *inest b nulli c*, "*b* is in no *c*"]`. Both printings (p336; w2 p327).
68. **0011 ⟦p3⟧ ⟦s10⟧ (665C) *Omnino enim dicimus quoniam nullus nunquam erit syllogismus alius de alio, non sumpto aliquo medio*:**
    *nullus nunquam*, the §1 doubled negative (the chapter's thesis is that no syllogism comes about without a middle). Literal "that no
    syllogism will never be of one about another" + `[cj: *nullus nunquam erit syllogismus*; read *nullus unquam erit syllogismus*, "no
    syllogism will ever be"]`. Both printings (p338; w2 p329). *non sumpto aliquo medio* is the condition and keeps its own negative.

### Renderings and observations (no marker)

69. **0009 ⟦p1⟧ ⟦s2⟧ (659B) *affirmativa quidem inesse significante, nunquam erit syllogismus, privativa universali existente, semper*:**
    two ablative absolutes, rendered "with the affirmative signifying *to be in*, there will never be a syllogism; with the privative
    universal, always".
70. **0009 ⟦s5⟧ (659B) *et contrariae, et contrajacentes*:** "both the contraries and the contrajacents". *contrajacens* "contrajacent" is
    the tier's rendering (7787 §0); **new to this work's §0.**
71. **0009 ⟦s7⟧ (659C) *Non enim si hoc huic omni contingit, et hoc huic contingat necessarium*:** printed so, both printings (p335; w2
    p326). *necessarium* is the predicate of the whole clause ("[it is] necessary that this too be possible to this"); rendered "For it is
    not, if this is possible to every this, necessary that this too be possible to this". Both negatives of the argument are carried.
72. **0009 ⟦s8⟧ (659C) *necessarium autem non inerat contingens*:** printed *inerat* in both printings. The same formula reads *non erat
    contingens* at 660B ⟦p2⟧ ⟦s10⟧ and 661C (0010 ⟦s9⟧ *ex necessitate non erat contingens*). Rendered as printed, "the necessary was not
    in as contingent". The polarity is the same either way; crux only.
73. **0009 ⟦s13⟧ (659D) *Si ergo aliquis putet quoniam contingit c omni d inesse, ex necessitate alicui non inesse ipsum, falsum sumet*:**
    printed *contingit* in both printings (p335; w2 p326). The closing clause *propter hoc dicimus non omni contingere* and ⟦s11⟧ (*non
    contingere … dicitur dupliciter*) could be read as wanting *non contingit*. But as printed the sentence construes and argues soundly
    (that it is possible to every does not yield that it is necessarily not in some, *omni enim inest, si contingat*), so it is rendered as
    printed and NOT marked. ⚑ The blind reader should weigh it.
74. **0009 ⟦s9⟧–⟦s11⟧ *non contingere nulli; non contingit nulli*:** the contradictory of *contingere nulli*, a formula the argument
    names ("*not to be possible to none* is said in two ways"). Rendered literally; it is not the §1 doubled negative, because the two
    negatives are the point. No `[cj:]`.
75. **0009 ⟦p2⟧ ⟦s1⟧ (659D) *Quare ei quod est contingere omni inesse, et ea quae est ex necessitate alicui inesse, opponitur, et ea quae est
    ex necessitate alicui non inesse*:** first printing and TEI as here. ⚠ The second printing (p326) OMITS *ex necessitate alicui inesse,
    opponitur, et ea quae est*, an eye-skip from one *et ea quae est ex necessitate alicui* to the next, which leaves its sentence without a
    verb. The first printing construes; nothing changes.
76. **0009 ⟦p2⟧ ⟦s8⟧ (660B) *affirmativo enim posito*:** the TEI and the second printing (p326) print *affirmativo*. In the first printing
    (p335, 300 and 600 dpi) the final letter of *affir-|mativ?* is too heavy to settle (an *e* by its shape). Both forms construe
    ("the affirmative being posited" / "it being posited affirmatively"), so the TEI stands; no patch.
77. **0009 ⟦p3⟧ ⟦s3⟧ (660C) *c vero omnia contingere*:** printed *omnia* in both printings, for the *omni* of every parallel. Rendered "to
    be possible to all *c*"; the sense of quantity is unchanged. Crux only.
78. **0009 ⟦p3⟧ ⟦s7⟧ (660D) *Termini quidem inesse sanitas, equus, homo*:** only the triple for being in is printed (both printings).
    Rendered as printed.
79. **0010 ⟦p2⟧ ⟦s2⟧ (661B) *a autem omni e contingebat*:** the first printing (p336, read at 600 dpi) prints an italic *e*, with its bar,
    beside the bare *c* of the line above; the TEI follows it. The proof needs *c* (the premise *c autem omni contingere* in the same
    sentence). The second printing is clipped at the left margin on this line (p327: `…ingebat`), so the letter cannot be read there, and
    the `[cj:]` rule (a plate read on both printings) is not met. Rendered as printed, "*a* was possible to every *e*". Crux only; the
    stint at the re-chunk may re-read the second printing from a fuller copy.
80. **0010 ⟦s7⟧ (661C) *accidit enim b ex necessitate non inesse*:** no dative is printed (both printings); "for it befalls that *b* of
    necessity is not in". Kept elliptical. *accidit* "befalls" (§0).
81. **0010 ⟦s8⟧ (661C) *in quo autem b, homo*:** TEI *quo*. In the first printing (p336) the final letter is too heavy to settle between
    *quo* and *que* (cf. stint 2's crux 17 at 648D, where the first printing clearly sets *que*); the second printing is clipped here
    (p327). The TEI's *quo* construes and is rendered ("that in which *b*, man"). No patch.
82. **0010 ⟦s10⟧ (661C) *necessarium aut ex utrisque necessariis, aut ex privativa necessaria contingebat*:** §0's split of *contingere*
    by sense: "the necessary came about either from both necessary or from the privative necessary". "Was possible" would be
    self-defeating here. Likewise 0011 ⟦p3⟧ ⟦s12⟧ (665D) *hoc autem contingit tripliciter* "this happens in three ways".
83. **0010 ⟦p3⟧ ⟦s14⟧ (663B) *erit unum rursum prima figura per conversionem*:** printed *unum* in both printings (p337; w2 p328); the
    parallels read *erit enim rursum prima figura* (662D, 663A). Rendered as printed, "there will be one, again the first figure, through
    conversion". It is a lost word, not a polarity; crux only.
84. **0010 ⟦s16⟧ (663B) *non inesse, equus, homo, medium album*:** printed so, both printings (as stint 1's crux 11 at 643D). Rendered
    "horse, man, middle white".
85. **0010 ⟦s10⟧ (663A) *si transmutatur contingere non inesse*:** "if *to be possible not to be in* is transmuted". *transmutare* "to
    transmute": **new.** 0011 ⟦p2⟧ ⟦s11⟧ (664C) *transsumpta propositione* "the proposition being transumed", after 7787's
    *transumptio* "transumption": **new to this work.**
86. **0011 ⟦p1⟧ ⟦s4⟧ (663C) *insit autem alterutra utrinque*:** "and either one of the two, whichever it be, is of being in".
87. **0011 ⟦p2⟧ ⟦s3⟧ (664B) *et a alicui b contingens erit, et non inerit*:** printed so, both printings. Taken word for word, *et non inerit*
    would assert that *a* is not in some *b*, which the chapter denies (⟦s1⟧: a syllogism *ejus quod est contingere*; ⟦s5⟧ *conclusio
    contingens, sed non inesse*; 663C *conclusio quidem erit quoniam contingit, et non quoniam inest*). Rendered "*a* too will be
    contingent to some *b*, and not that it will be in": the negation is kept and governs the mode, as in those parallels. No marker.
88. **0011 ⟦p2⟧ ⟦s8⟧ and ⟦s10⟧ (664C) *quoniam non inesse; et non inesse*:** "and that it is not to be in"; "and is not in". These are
    the privative conclusions of a necessary privative and are meant as printed.
89. **0011 ⟦p3⟧ ⟦s12⟧ (665D) *aut enim a de c et de b praedicantes*:** printed so, both printings. The first figure wants *a* of *c* and *c*
    of *b*; rendered as printed, "either predicating *a* of *c* and of *b*". Crux only.
90. **0011 ⟦p3⟧ new or confirmed terms:** *copulare* "to couple" (tier); *clauduntur* "are closed"; *terminantur* "are terminated";
    *simpliciter* "simply"; *monstrare* "to exhibit" (§0); *ostensive / ostensivus* (§0); *quod ex principio* "that which is from the
    beginning" (§0, *in principio petere*). *ratio* (666A *eadem ratio est*) "reason" (§0 split). Heads: *absolutum* "the absolute" as in
    0007's head; *Mixtio* "Mixture" as in 0008's head.
91. **Apposed or resumptive negatives, every one kept, no `[cj:]`:** 0009 ⟦p3⟧ ⟦s12⟧ *non erit syllogismus, neque praedicativa, neque
    privativa existente* ("neither when … nor when …"); 0010 ⟦p3⟧ ⟦s4⟧ *non erit conclusio, neque necessaria, neque inesse* (as stint 2's
    crux 25); 0010 ⟦s18⟧ *non sumpta sit privativa propositio, neque in eo … neque in eo …*; 0011 ⟦p3⟧ ⟦s8⟧ *c autem de nullo alio, nec
    aliud de illo c, neque … neque …, nullus erit syllogismus*; ⟦s9⟧ *nec quando …, nec sic erit* (resumptive, as stint 3's crux 58);
    ⟦s11⟧ *nihil neque praedicantes de eo, neque negantes* ("predicating nothing of it, neither predicating nor denying"). Each reads
    right in English.
92. **Printing differences, first printing construes, nothing changes:** listed in `7774-PENDING-TEI-PATCHES.md` (stint 4): 659B *in eo
    quo est*; 659C *illud vera*; 659D the eye-skip (crux 75), *continges*; 661A *indefinitiae*; 661B *necessari* (head), *c* omitted;
    661C *necessari*; 661D *ut si quidem*; 662D *syllogismo*, *necesse et*; 663A *alicui,b et*; 663B *quemodmodum*; 664C *quemadmodum
    est*; 665C *illud de illo c*.

### Polarity read (0009–0011)

Every *non / nec / neque / nullus / nihil / nunquam* is carried. Two `[cj:]`, both of the §1 doubled-negative class (661B *neque inest b
nulli c*; 665C *nullus nunquam*); each flips only in the English reading and none emends the Latin. The formula *non contingere nulli*
(659C–D) is a named contradictory and is not marked. 664B *et non inerit* keeps its negative, made to govern the mode by the chapter's
own parallels (crux 87). 659D *quoniam contingit c omni d* (crux 73) is the one place a dropped *non* could be argued; it construes as
printed and is left unmarked for the blind read. Three letter or word sites (661B *e*, 663B *unum*, 665D *a de c et de b*) are cruces only,
because the polarity is not at stake; 661B could not take a `[cj:]` because the second printing is clipped there. No sense was flipped
silently.

## Stint 5 (chunks 0012–0014)

**C8e, Opus, 2026-12-04.** Translated chunks **0012–0014** (cols 666A–672C, 3,036 Latin words, Lib. I capp. XXIII–XXIX), collated word
by word at the plate on pp. 338 (right column, from 666A), 339, 340 and 341 (to 672C), corners first on every page (665/666, 667/668,
669/670, 671/672). Second printing calibrated at the corners: **w2 p329 = (665)/666, p330 = 667/668, p331 = (669)/670, p332 = 671/672**,
so (column − 7)/2 still holds; its left margin is clipped on p329 and p331. It was read at every marker, crux and patch site, not in full.
No foot notes, no Greek, no figures in these columns; paragraph breaks as in the TEI (the chapter openings only). Plate reads:
`data/briefs/7774-PLATE-READS-e.json`. Three pending TEI patches, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0012–0014: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 3 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Stint 5: 661B/661C on w3

The third copy `raw/scans/pl064-w3/pl64-w3.pdf` was read at **p337 = 661/662** (corners read; (col + 13)/2 holds here), at 400 and 600 dpi.
- **661B (crux 79) *a autem omni e contingebat*:** w3 prints an italic ***e***, with its bar, at the head of the line (`e contingebat`).
  The *c* of *c autem omni contingere* two lines above is bare by comparison. This confirms the first printing's *e*. But w3 is another
  photograph of the **first** printing, so the `[cj:]` condition (a plate read on both printings) is still unmet: the second printing
  remains clipped there. Crux 79 stands as written; 0010 is unchanged.
- **661C (crux 81) *in quo autem b, homo*:** w3 prints ***quo*** clean (`quo autem b, homo`). The TEI's *quo* is confirmed and the
  rendering in 0010 ("that in which *b*, man") stands. 0010 is unchanged.

### Pending TEI patches (the English renders the plate; no marker)

93. **0013 ⟦p2⟧ ⟦s15⟧ (670B) *in illo omni esse dicitur, Quando autem*:** the TEI sets a comma before the capital *Quando*; both
    printings print a point, `dicitur. Quando` (p340; w2 p331). The English breaks the sentence there and repeats ⟦s15⟧ (one-to-many),
    inside the one stamp. Pending patch.
94. **0014 ⟦p1⟧ ⟦s6⟧ (670D) *nulli contingi alteri alterum inesse*:** the TEI's *contingi*. Our scan (p340, read at 600 dpi) prints
    `conting` + a worn final sort, not settled between *i* and *t*; the second printing (p331) prints *contingit* clean. *contingi* does
    not construe with *alteri alterum inesse*. English "it is possible for the one to be in none of the other". Pending patch.
95. **0014 ⟦p1⟧ ⟦s33⟧ (672B) *aut non contigentia eidem inesse*:** the TEI drops the *n*. Both printings print *contingentia* (p341; w2
    p332). Digitization fault; English "things not possible to be in the same". Pending patch.

### `[cj:]` sites (printed so in BOTH printings)

96. **0012 ⟦p3⟧ ⟦s6⟧ (667C) *ut sit hoc quidem ut notum, illud vero ut pars*:** printed *notum* in both printings (p339; w2 p330).
    The pair is the whole-and-part of ⟦s4⟧ two sentences up, *hoc quidem ut totum, illud vero ut pars*, which ⟦s6⟧ restates for *c d*;
    "as known" opposite "as a part" gives the argument nothing. Literal "the one is as known" + `[cj: *ut notum*; read *ut totum*, "as a
    whole"]`. Not a polarity; a lost letter where the printed word gives no sense, as stint 1's crux 1 (*sive* / *sine*).
97. **0012 ⟦p3⟧ ⟦s10⟧ (667D) *Si autem non fiat ex c d nulla conclusio*:** *non … nulla*, the §1 doubled negative. The case is the one
    where *c d* yield nothing (so they were taken idly). Literal "if from *c d* there does not come about no conclusion" + `[cj: *non fiat
    ex c d nulla conclusio*; read *fiat ex c d nulla conclusio*, "no conclusion comes about from *c d*"]`. Both printings (p339; w2 p330).
98. **0014 ⟦p1⟧ ⟦s11⟧ (671B) *nam id quod est e a, id vero quod est g e, omne ei sequitur*:** printed *e a* in both printings (p341 at
    600 dpi, an italic *e* with its bar; w2 p332 `e a`, which also omits the second *id*). By ⟦s9⟧'s definitions *c* is "those which
    *a* follows" and *g* "those which *e* follows"; with *c* and *g* the same the proof needs "*a* follows every *c*, *e* every *g*" (third
    figure, ⟦s22⟧ *medium enim fit g*). As printed, "*a* follows every *e*" states the universal conclusion the sentence denies.
    Literal + `[cj: *id quod est e a*; read *id quod est c a*, "*a* follows every *c*"]`. The same letter slip as stint 4's crux 79
    (661B *e* for *c*), here read on both printings.

### Renderings and observations (no marker)

99. **0014 ⟦s10⟧ (671A) *Si ergo eidem aliquid eorum quae sunt c, alicui eorum quae sunt f*:** printed *eidem* in both printings (p341;
    w2 p332). The parallel ⟦s21⟧ reads *eorum quae sunt c f idem*. Rendered "something of those which are *c* is the same to some one of
    those which are *f*": *eidem* is taken as "the same", its dative drawn to *alicui*. No polarity at stake; crux only. ⚑ The blind reader
    may judge whether this is a quiet repair (the alternative is an unconstruable "to the same").
100. **0014 ⟦s10⟧ (671A) *c autem omni a*:** rendered "*a* in every *c*" by §1 (letter roles by the argument; *c* = "those which it
     follows", ⟦s9⟧ *quae autem ipsum sequitur*, where *ipsum* is *a*). Likewise ⟦s6⟧ (671A) *cui … non inesse, quae consequitur* "those
     which it follows", and ⟦s13⟧, ⟦s16⟧, ⟦s34⟧–⟦s35⟧ *b a quidem omni* "*b* [is] in every *a*" as printed (*b*, the followers of *a*).
101. **0012 ⟦p3⟧ ⟦s2⟧ (667B) *sed et si plures erunt syllogismi*:** *si* has no clause of its own (both printings). Rendered "but also if
     so, there will be several syllogisms". Crux only.
102. **0013 ⟦p1⟧ ⟦s9⟧ (669A) *horum autem alicui quidem non in omnibus figuris monstratur, nulli autem in duabus*:** the *non* goes with
     *alicui* ("*not in some*"), set against *nulli* ("*in none*"): ⟦s7⟧ says the particular privative is exhibited in all the figures,
     and the universal privative in two (⟦s4⟧). Rendered "*not in some* is exhibited in all the figures, and *in none* in two". Read as
     "is not exhibited in all the figures", it would contradict ⟦s7⟧. One negative, carried.
103. **0014 ⟦s37⟧ (672C) *considerare viam aliam necessariam*:** first printing only (w2 not opened at this line). Rendered literally,
     "to consider another necessary way". Crux only.
104. **0012 ⟦p1⟧ ⟦s5⟧ (666B) *falsus fit syllogismus ostensivus*:** "the ostensive syllogism comes about false" (*falsus* agrees with
     *syllogismus*).
105. **New terms or confirmed renderings in 0012–0014:**
     - *abundans / perfectus* (of numbers, terms, propositions): "abundant / perfect", kept as §0 *perfectus* and not turned to "odd /
       even". *asymeter / symeter*: italic, as §0.
     - *aequicruris* "of an equal-legged [triangle]"; *incisio* "section"; *semicirculus* "semicircle" (7781).
     - *celatio* "concealment"; *inconjunctus* "unconjoined"; *dimidietas* "halves"; *confessio* "admission"; *praedicamenta*
       "predicaments"; *argumentabilis* "arguable"; *casus* "case"; *principalis* "principal".
     - *construere / destruere* "to construct / to destroy" (7781's paired operations). *interimere* "to do away with" (7772),
       kept apart from *destruere*.
     - *inspicere / inspectio* "to look / inspection"; *perspicere* "to look"; *electio* "choice"; *identitas* "identity".
     - *adjacere* "to lie beside"; *intercidere* "to fall between / fall in"; *continuus* "continuous"; *problema* "problem" (§0).
     - *rationes et considerationes* (669D) "the accounts and considerations" (§0 *ratio* "account"), beside 0006's *orationes et
       considerationes* "speeches and considerations".
106. **Apposed negatives, every one kept, no `[cj:]`:** 0012 ⟦p4⟧ ⟦s7⟧ *non etiam eum habebunt ordinem neque ad terminos, neque ad
     propositiones* ("will not have that order too, neither toward … nor toward …"); 0014 ⟦s35⟧ *nam non contingere … nihil differt*
     (two clauses, each with its own negative). 0014 ⟦s31⟧ *nullo modo erit syllogismus* is a single negative.
107. **Plate punctuation not followed:** 667A–B the plate sets semicolons at *per tres terminos; et non* and *aut per a b; et a c*
     (TEI commas). 666D *uni | versale* is a line-break division with no hyphen, which the TEI already joins. No change.
108. **Printing differences, first printing construes, nothing changes:** 667C second printing *itaque* (first *est itaque*); *c ad p*
     (*c ad d*); *fit conclusio* (*fiat*); 667D *o esse* (*e esse*); 670D no point after *sequentia*; 671A *c, autem omni a*; 671B omits
     *id* before *vero quod est g e*.

### Polarity read (0012–0014)

Every *non / nec / neque / nullus / nihil / nunquam* is carried. Three `[cj:]`. One is of the §1 doubled-negative class (667D *non fiat …
nulla*); it flips only in the English reading and emends nothing. Two are letter or word sites read on both printings, where the
printed word breaks the argument the sentence states (667C *notum* for *totum*; 671B *e* for *c*). 669A *alicui quidem non* is the one
place a negative could be misplaced in English; it is read with *alicui*, as the chapter's own count requires (crux 102). No sense
was flipped silently. 671A *eidem* (crux 99) and 672C *aliam necessariam* (crux 103) are cruces only.

## Stint 6 (chunks 0015–0017)

**C8f, Opus, 2026-12-04.** Translated chunks **0015–0017** (cols 672D–679D, 3,085 Latin words, Lib. I capp. XXX–XXXVIII), collated word
by word at the plate on pp. 341 (right column, from 672D), 342, 343, 344 and 345 (left column, to 679D), corners first on every page
(671/672, 673/674, 675/676, 677/678, 679/680). Second printing calibrated at the corners: **w2 p332 = 671/672, p333 = (673)/674, p334 =
675/676 (by content: the corner numbers are cut off on this leaf), p335 = (677)/678, p336 = 679/680**, so (column − 7)/2 still holds; its
left margin is clipped on p333 and p335. It was read at every marker, crux and patch site, not in full. No foot notes, no Greek type, no
figures in these columns; paragraph breaks as in the TEI (the chapter openings and 673B *In aliis autem syllogismis*). Plate reads:
`data/briefs/7774-PLATE-READS-f.json`. Two pending TEI patches, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0015–0017: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 1 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Stint 6: crux 103 (672C) on the second printing

109. **0014 ⟦s37⟧ (672C) *considerare viam aliam necessariam*:** the second printing (w2 p332) prints `considerare viam aliam
     necessariam,eo quod quan-|doque`, the same words as the first printing (p341). Both printings agree; crux 103 stands, and 0014 is
     unchanged.

### Pending TEI patches (the English renders the plate; no marker)

110. **0017 ⟦p1⟧ ⟦s1⟧ (677B) *nulli enim aegritudini sapitas inest*:** the TEI's *sapitas*. Our scan (p344, 300 and 600 dpi) breaks the
     third sort (the same 1-bit page renders *nulli* as `pulli`); the second printing (p335) prints *sanitas* clean, the term *a* of the
     same sentence. English "health". Pending patch.
111. **0017 ⟦p2⟧ ⟦s1⟧ (678A) *aliquot es autem*:** one word, *aliquoties*: our scan (p344) `aliquot:es` with a worn *i*, the second printing
     (p335) `aliquoties` clean. English "sometimes". Pending patch.

### `[cj:]` site (printed so in BOTH printings)

112. **0015 ⟦p4⟧ ⟦s9⟧ (674B) *habebimus de omni (cujus quidem non est demonstratio) hanc invenire et demonstrare, cujus autem non nata est
     demonstratio, hoc facere manifestum*:** printed *non est* in both printings (p342; w2 p333). The sentence sets two cases against each
     other with *quidem … autem*: the second is "of which a demonstration is not naturally so" (*non nata est*), and of it we make the
     thing manifest. As printed, the first case is the same negative, and "to find and to demonstrate" the demonstration of what has
     none defeats itself. Literal "(of which indeed there is not a demonstration)" + `[cj: *cujus quidem non est demonstratio*; read *cujus
     quidem est demonstratio*, "of which indeed there is a demonstration"]`. An added *non*, the converse of stint 2's crux 23; the grounds
     are the sentence's own antithesis.

### Renderings and observations (no marker)

113. **0015 ⟦p2⟧ ⟦s8⟧ (673A) *Si sumptum sit e quidem nulli b, a autem omni b inesse*:** rendered "*b* is in no *e*, but in every *a*" by §1
     (letter roles by the argument): the ostensive proof of *a nulli e* (⟦s7⟧) needs *b* in every *a* and in no *e* (second figure), as ⟦s3⟧
     set it up (*b omni a*). Unmarked, per §1.
114. **0015 ⟦p2⟧ ⟦s12⟧ (673B) *nunc autem tantum nobis sit manifestus*:** printed *manifestus* in the first printing (p342), agreeing with
     nothing. Rendered "let only this be manifest to us", the sense of *manifestum*. No polarity at stake; crux only.
115. **0015 ⟦p3⟧ ⟦s3⟧ (673C) *solum g autem sumatur e inesse*:** "but *e* be taken to be in *g* alone", read with its parallel *solum autem
     de g praedicetur e* "*e* be predicated of *g* alone".
116. **0015 ⟦p4⟧ ⟦s7⟧ (674B) *principia … experimento est crescere*:** "the principles …, it is by experience [that they] grow"; *ut
     astrologicam quidem experientiam astrologicae disciplinae* is elliptical and is kept so ("as astrological experience [those] of the
     astrological discipline"). *astrologicus* "astrological"; *apparentia* "the appearances" (§0 *apparens*).
117. **0016 ⟦p1⟧ ⟦s11⟧ (675B) *etenim aliam viam faciunt omnem, non quidem contingentes idoneitates, opinantes esse*:** printed so (p343).
     Rendered as printed, "for indeed they make all the other way too, not opining that the aptnesses are possible". *idoneitas*
     "aptness": **new**. *contingentes* "possible" (§0). Crux only.
118. **0016 ⟦p1⟧ ⟦s12⟧–⟦s13⟧ *symeter / asymeter; symetros / asymetros; symetrum / asymetrum*:** italic, in each printed case form (§0,
     Greek in Latin letters). *incommensurabile* is Latin and is rendered "the incommensurable". *putasne* "dost thou think" (Pattern 17);
     the question mark is the plate's own (*asymeter?*, p343).
119. **0016 ⟦p2⟧ terms and ellipses:** ⟦s2⟧ *ipsum sibi ipsi manifestum esse* "be wholly manifest itself to itself", as printed. ⟦s5⟧ *Et si non
     ambae sumptae sint, eum qui ponit alteram* has no verb: "[to consider] him who posits the other", the infinitive drawn from ⟦s4⟧. ⟦s8⟧
     *quod minus est* "what is lacking". ⟦s10⟧ *non tamen syllogizatum est quod ea quae sumpta sunt, sed desunt, propositiones* "yet it has not
     been syllogized by the things which were taken, but propositions are lacking": *quod* is taken as the ablative of means (*quod ea* =
     *per ea*); the plate (p343) is too worn to settle *du-|sunt* vs *de-|sunt*, and the second printing (p334) prints *desunt*, as the TEI.
     ⟦s12⟧ *quam et syllogismus, necessarium est* "as the syllogism too is necessary" (second printing *quam est syllogismus*).
     *protendere* "to put forward"; *vane* "idly"; *superfluus* "superfluous": **new**.
120. **0016 ⟦p2⟧ ⟦s13⟧ (676B) *sed primum secundum est duas propositiones*:** printed *secundum* in both printings (p343; w2 p334). The sense
     wants a verb of taking (cf. ⟦s3⟧ *tentare duas propositiones accipere*). Rendered as printed, "but first it is according to the two
     propositions". A lost word, not a polarity; crux only.
121. **0016–0017 new or confirmed terms:** *divisio* "division" (7784); *infirmus syllogismus* "a weak syllogism"; 674D *cujus terminum
     oportet sumere* "whose term one must take": *terminus* here means the definition, but §0's "term" is kept (one Latin word, one English). *Aristomenes, Micalus* as printed; *intelligibilis* "intelligible"; *corruptibilis*
     "corruptible". *fallacia* "fallacy" (7772). *in eo quod pene* "in that which is *almost*" (crux 46, *pene* "almost"). *habitudo*
     "habitude" (7781), kept apart from *habitus* "habit" (§0). *susceptibilis* "receptive"; *locutio* "expression"; *sanum / aeger*
     "healthy / sick". *immediatus* "immediate"; *duo recti* "two right [angles]"; *aequicrurus* "equal-legged" (crux 105). *hoc aliquid* "a this
     something". *sophia* italic (Greek in Latin letters; the plate sets it roman in an italic-free run, and §0's convention is kept).
     *qualis / quale* "of some kind" / "the of-some-kind"; *secundum rectum* "according to the direct". *occasio* "occasion"; *tempus
     opportunum* "opportune time"; *conferens* "advantageous". *casus* "case" (crux 105); *declinatio* "declension"; *praedicamenta*
     "predicaments" (crux 105). *reduplicatum / reduplicatio* "what is reduplicated / reduplication"; *disciplinatum* "disciplined thing"
     (7772/7773); *hircocervus* "goat-stag"; *opinabilis* "opinable"; *salubre* "the healthful"; *ens; quid ens / ens quid* "being; some
     being / being something". *quoniam* in the reduplicative formula (*disciplina quoniam bonum*) "insofar as [it is] good": "that" would not
     construe in English, and the formula is glossed by ⟦s6⟧'s *in eo quod bonum* "in that it is good".
122. **Printing differences, first printing construes, nothing changes:** 672D second printing omits *inerit, sed nulli inerat. Rursum quoniam
     alicui e* (an eye-skip from *alicui e in-* to *alicui e inest a*); 674B *astrologica disciplinae*; 676B *ut duximus* (*diximus*), *quam
     est syllogismus* (*quam et*); 679A *nominis causam* (*casum*). Listed in `7774-PENDING-TEI-PATCHES.md` (stint 6).
123. **Sentence stamps the TEI does not set:** 0016 ⟦p4⟧ ⟦s2⟧ runs on past *neque syllogismus.* into *[0677A] Sit enim …*, and 0017 ⟦p2⟧
     ⟦s12⟧ past *non dicuntur.* into *[0678D] Eodem autem modo …*. The English keeps each inside the one stamp (as stint 2's crux 29).
     The plate sets no paragraph break at either (p343, p344). 679D: the plate ends the chapter on *terminos,* (comma); the TEI's point is
     not changed.
124. **Negatives apposed or deliberate, every one kept, no `[cj:]`:** 0016 ⟦p1⟧ ⟦s2⟧ *neque quoniam … neque quoniam*; ⟦s12⟧ *neque destruere …
     neque … neque … neque*; ⟦s14⟧ *neque ad omnem … neque in quibus*; ⟦p4⟧ ⟦s2⟧ *non fit autem neque necessarium quidquam, neque
     syllogismus* ("there comes about neither anything necessary nor a syllogism"). 0017 ⟦p1⟧ ⟦s3⟧ *non enim verum est dicere quoniam non
     contingit* (the two negatives are the point: the premise denied is the negative one). ⟦p2⟧ ⟦s8⟧–⟦s9⟧ *non est … neque … neque* (both
     sentences printed, the second a near-repeat of the first, as on both printings). ⟦s12⟧ *Praedicatur autem nullum de nullo* "but none is
     predicated of none" (no term of the triple is said of another: the point of the example, not a doubled negative).

### Polarity read (0015–0017)

Every *non / nec / neque / nullus / nihil* is carried. One `[cj:]`: 674B *cujus quidem non est demonstratio*, an added *non* set against the
sentence's own *cujus autem non nata est demonstratio*; it emends nothing and flips only the English reading. No doubled negative of the §1
class falls in these columns. The deliberate double negative of 677C (*non … verum … quoniam non contingit*) and the formula *nullum de
nullo* (678C) keep both negatives without a marker. 0017 ⟦s8⟧ *contingebant et sibi invicem* is read as printed: it restates the
third-figure rule that produces the false conclusion the chapter is diagnosing, not the contraries' incompatibility of ⟦s7⟧. Two word sites
(673B *manifestus*, 676B *secundum*) are cruces only. No sense was flipped silently.

## Stint 7 (chunks 0018–0021)

**C8g, Opus, 2026-12-04.** Translated chunks **0018–0021** (cols 680A–686B, 3,065 Latin words, Lib. I capp. XXXIX–XLII and Lib. II cap.
I), collated word by word at the plate on pp. 345 (right column, from 680A), 346, 347 and 348 (to 686B), corners first on every page
(679/680, 681/682, 683/684, 685/686; p348's corners are worn to `(83` / `(85` even at 600 dpi and are settled by sequence, by content and by
the second printing). Second printing calibrated at the corners: **w2 p336 = 679/680, p337 = (681)/682, p338 = 683/684, p339 = 685/686**, so
(column − 7)/2 still holds; its left margin is clipped on p337. It was read at every marker, crux and patch site, not in full. The third copy
(w3 p347 = 681/682) was opened at 681B only, for legibility. No foot notes, no Greek type, no figures in these columns; paragraph breaks as
in the TEI (the chapter openings and 684A *Palam autem quoniam*). **Lib. II begins mid-p348**, full width under a rule: above it the
plate sets the end of Lib. I in two short columns (685A left, 686A right); below it CAPUT PRIMUM runs down the left column (685A–685D)
and into the right (686A–686B *in illis.*), where CAPUT II follows. The TEI's anchor order (`0685A` … `0686A` in 0020, then `0685A` …
`0686A`, `0686B` in 0021) is the plate's two-column order, as stint 1 found; reproduced as is. Plate reads:
`data/briefs/7774-PLATE-READS-g.json`. Five pending TEI patches, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0018–0021: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Pending TEI patches (the English renders the plate; no marker)

125. **0018 ⟦p3⟧ ⟦s3⟧ (681B) *hic enim fortassee*:** both printings (and w3) print *fortasse*. English "perhaps". Pending patch.
126. **0018 ⟦p3⟧ ⟦s5⟧ (681B) *dian etro symetro*:** our scan (p346; w3 p347 the same plate) wears the *am* to fragments; the second printing
     (p337, clipped at the left) prints `…metro` as one word. English "the diameter being posited *symetro*" (*symetro* italic in its printed
     case, §0 Greek in Latin letters, as crux 118). Pending patch toward the second printing.
127. **0019 ⟦p1⟧ ⟦s14⟧ (682B) *sy logismorum*:** a broken *l* in our scan (p346); the second printing (p337) prints *syllogismorum* clean.
     Pending patch.
128. **0019 ⟦p1⟧ ⟦s15⟧ (682B) *cadem ratio*:** our scan (p346) wears the bar of the *e*; the second printing (p337) prints *eadem* clean.
     English "the same reason [holds]" (*ratio* "reason", §0 split, as crux 90). Pending patch.
129. **0020 ⟦p2⟧ ⟦s2⟧ (684A) *Similiter autem tem se habent*:** a line-break division. Our scan (p347) sets `au` at the line end with no
     hyphen and `tem` on the next line; the second printing (p338) sets `au-|tem`. The TEI doubles *tem*; the English renders *autem* once
     ("And privations too stand likewise"). Pending patch.

### `[cj:]` sites (printed so in BOTH printings)

130. **0019 ⟦p1⟧ ⟦s9⟧ (682A) *ut si a nulli b, b autem alicui c*:** printed *b autem alicui c* in both printings (p346; w2 p337). The
     sentence is about the particular syllogism of the **second** figure, where the middle *a* is predicated of both extremes (as ⟦s7⟧ *Insit
     enim a b quidem nulli, c vero omni*). Its own conversion then gives *b quidem nulli a, a autem alicui c*, which needs the premise
     *a alicui c*. As printed, *a nulli b, b alicui c* is a first-figure pair (it is the pair of ⟦s5⟧, correctly there), and the converted
     *a autem alicui c* does not follow from it. Literal "and *b* in some *c*" + `[cj: *b autem alicui c*; read *a autem alicui c*, "and *a*
     in some *c*"]`. A letter site, as crux 98 (671B *e a*); not a polarity.
131. **0021 ⟦p2⟧ ⟦s10⟧ (685D) *quare nec per syllogismum accidit b non inesse c*:** printed *c* in both printings (p348, an italic *c* with
     no bar, read at 600 dpi; w2 p339). The same sentence has just said *inesse quidem b nulli c per syllogismum ostensum est*: that *b* is
     in no *c* WAS shown through the syllogism. What was not reached by the syllogism is the case of *e*, under *a* (*et si non inest b ei quod
     est e, si est e sub a*). As printed the conclusion contradicts its own premise. Literal "that *b* is not in *c*" + `[cj: *accidit b non
     inesse c*; read *accidit b non inesse e*, "that *b* is not in *e*"]`. A letter site, as crux 130.

### Renderings and observations (no marker)

132. **0018 ⟦p2⟧ ⟦s2⟧ (680A–B) *voluptatem esse bonum, et esse voluptatem quod bonum*:** the *hoc esse A quod B* idiom (tier ruling),
     rendered subject-first: "for pleasure to be good, and for what is good to be pleasure"; *si est syllogismus quoniam voluptas quod bonum*
     "if the syllogism is that what is good [is] pleasure"; the term to be posited is then *what is good* (*quod bonum*), against *good*
     (*bonum*). The term words are italic as mentions (§1).
133. **0018 ⟦p2⟧ ⟦s1⟧ (680A) *suspicabile; opinabilis; idem quiddam … quod*:** "the suspicable" (**new**), "the opinable" (crux 121);
     *non esse idem quiddam suspicabile, quod opinabile* is the *idem … quod* "same as" construction, not the *hoc esse A quod B* idiom:
     "that the suspicable is not some same thing as the opinable".
134. **0018 ⟦p2⟧ ⟦s3⟧, ⟦s5⟧–⟦s8⟧ (680B–C) the formulas *cui b inest, huic quoque omni a inest*, *de quo omni b dicitur*:** kept word for
     word, relative before antecedent as printed ("that in what *b* is in, in every one of this *a* also is in"). ⟦s5⟧ *non quia non omni,
     sed nec inesse* keeps both negatives: "not because [it is] not in every one, but [it is] not even [necessary] for it to be in"; the
     two negatives are the point, not a §1 doubled negative.
135. **0018 ⟦s9⟧–⟦s10⟧ (680C–D):** *non enim laboramus in eo quod aliquid sit hoc* "for we do not labour over this, that something be
     this"; *geometer pedalem* "the geometer says that this [line] is a foot long"; *ut eis syllogizans* "as syllogizing from them";
     *ut et sentiat qui discit dicentes* "that he too who learns may perceive us speaking"; *non enim sic ut sine his non possibile sit
     demonstrare* "not so, as though without these it were not possible to demonstrate" (two negatives meant: it is false that one cannot
     demonstrate without the setting out); *quemadmodum ex quibus est syllogismus* is elliptical: "as [it is not without] those from which the
     syllogism is". *demonstrator* "the demonstrator" (**new**).
136. **0018 ⟦p3⟧ ⟦s1⟧–⟦s3⟧ (681A–B) *ad placitum; sanativus / aegrotativus; potestas*:** "by agreement"; "healing / sickening"; "potency"
     (**new**). *disciplina* "discipline" (§0).
137. **0018 ⟦p3⟧ ⟦s3⟧ (681B) *hoc igitur non est reducere, quoniam non una potestas est: hic enim fortasse erat syllogismus, illud autem
     hypothesis*:** printed so (p346; w2 p337; w3 p347), with the colon after *est*. Rendered as pointed, *quoniam* causal: "this, then, it
     is not [possible] to reduce, since there is not one potency: for here perhaps there was a syllogism, but that a hypothesis". The
     following *hic … syllogismus* fits better if *quoniam non una potestas* is the object of a second, positive *est* [*reducere*] ("that
     there is not one potency, [it] is [possible to reduce]"), the reading the same words bear with a comma before *est*. No marker: no
     word is wrong, only the construal, and the plate's pointing is followed. ⚑ For the blind reader.
138. **0018 ⟦p3⟧ ⟦s5⟧ (681B) *et disciplinam es e eamdem*:** first printing *es e* with a gap (a dropped sort), so also w3 (the same plate);
     the second printing is clipped at this line (p337). The TEI follows the first printing. *es e* does not construe and *esse* is the only
     word the sentence can hold; rendered "that the discipline too is the same", crux only. No patch, because no printing on hand prints
     *esse* here (E11 needs the construing reading printed somewhere); the stint at the re-chunk may read a fuller second-printing copy.
139. **0018 ⟦p3⟧ ⟦s5⟧–⟦s6⟧ (681B–C) *eo quod imparia esse aequalia paribus*; *Plures autem et diversi terminantur ex conditione*:** "that odd
     things are equal to even"; "and many and diverse [syllogisms] are terminated from a condition". *conditio* "condition" (**new**);
     *terminari* "to be terminated" (crux 90); *prospicere* "to look ahead to"; *notare* "to mark".
140. **0019 ⟦p1⟧ ⟦s19⟧ (682C) *Similiter autem et si privativa quidem si universalis, praedicativa autem particularis*:** printed *si* (for
     the *sit* the clause wants) in both printings (p346; w2 p337). Rendered as printed: "if the privative indeed, if universal, but the
     predicative particular". A lost letter, not a polarity; crux only (as crux 114).
141. **0019 letter roles (§1, unmarked):** ⟦s10⟧ *si a quidem omni b, c vero non omni* "*a* in every *b*, but not in every *c*"; ⟦s23⟧ *c
     autem alicui non insit* "and not in some *c*"; ⟦s4⟧ *Nam b a quidem nulli, c autem omni inerit* "*b* will be in no *a*, and in every
     *c*"; ⟦s24⟧ *nam c, a quidem nulli, b autem alicui inerit* "*c* will be in no *a*, and in some *b*". *transitio* "passage" (**new**);
     *clauduntur* "are closed" (crux 90).
142. **0020 ⟦p1⟧ ⟦s1⟧–⟦s10⟧ (683A–D) the infinite forms:** *non album, non bonum, non aequale* in the infinite sense are hyphenated ("not-white",
     "not-good", "not-equal"), after §0 *est non bonum* "is not-good"; *non esse album* "not to be white" keeps the negation unhyphenated.
     Where the Latin is the negation of an infinite form both stand: *non est non album* "it is not not-white" (⟦s9⟧); ⟦s5⟧ *ea quae est non
     est, non bonum* "the one which is *is not not-good*" (the plate's comma after *est* not followed). ⟦s20⟧ *boni non bonum negatio* "of *good*
     the negation [is] *not good*", unhyphenated, because the sentence then sets that *not good* against *neither good nor not-good*.
     *inaequale* "unequal"; *privatio / praedicatio* "privation / predication" (7784; §0); *proportionalia* "proportionals" (**new**).
143. **0020 ⟦p1⟧ ⟦s2⟧ (683A) *similiter enim se habet possibile est ambulare ad possibile non ambulare, id quae est esse album ad esse non
     album*:** printed *id quae* in both printings (p347; w2 p338). It agrees with nothing; the sense is the comparison "[as] the one which
     is *to be white* to *to be not-white*". Rendered so: "as the one which is *to be white*". A lost or wrong word, not a polarity; crux only.
     ⟦s2⟧ ends elliptically: *quare et opposita, non potest ambulare et non est potens ambulare* "so that the opposites too, *cannot walk*
     and *is not able to walk*" (*nihil differt* understood); kept so.
144. **0020 ⟦p1⟧ ⟦s4⟧ (683B) *Affirmatio autem et negatio non sunt oppositae simul in eodem*:** "But affirmation and negation, opposed, are
     not at once in the same": *oppositae* taken as apposition, so that the sentence states the rule that ⟦s3⟧ appeals to.
145. **0020 ⟦p1⟧ ⟦s6⟧ (683C) *et nulli eidem*:** "and [both] in no one same thing", the two of each pair never in one subject.
146. **0020 ⟦p2⟧ ⟦s3⟧ (684A) *negatio quidem similiter vera fit, ut quoniam non sunt alba omnia, aut quoniam non est album unumquodque, aut
     quoniam est non album unumquodque, aut quoniam omnia sunt non alba, falsum est*:** the plate (both printings) points the four *quoniam*
     clauses with commas only. The first two are the negation said true; the last two (infinite forms) are what *falsum est* governs. The
     English sets a semicolon after the second clause so that "is false" does not take all four: "as that not all are white, or that each
     is not white; or that each is not-white, or that all are not-white, is false". Punctuation only; every word is carried.
147. **0020 ⟦p2⟧ ⟦s4⟧ (684A–B) *sed es, non omne animal album*:** printed *es* in both printings (p347; w2 p338), for the *est* the sentence
     wants (the negation *est non omne animal album*, set against *est non album omne animal*). Rendered "but [it is] *not every animal is
     white*", the sense of *est*; crux only, as crux 114 (*manifestus*). Not a polarity: both negations are carried.
148. **0020 ⟦p2⟧ ⟦s11⟧–⟦s19⟧ (684C–686A) *sequi*:** *id quod est X sequitur Y* is "*Y* follows that which is *X*" throughout (the accusative
     *id quod est* is the object): ⟦s11⟧ *Sequitur autem id quod est c, a* "*a* follows that which is *c*"; *id quod est b sequetur d* "*d*
     will follow that which is *b*"; ⟦s18⟧ *Sequitur autem g id quod est f* "*g* follows that which is *f*"; *id quod est d sequitur b* "*b*
     follows that which is *d*". This is what the proof needs: ⟦s12⟧ concludes *d sequetur b*, and ⟦s19⟧ calls the inference to *b* following
     *d* false, the reverse of the consequence (*e contrario … erat … consequentia*). ⟦s16⟧ *cui c omni a subjacet* "*a* lies under every one
     to which *c* [belongs]". *consequentia* "consequence"; *subjacere* "to lie under" (**new**).
149. **0020 ⟦p2⟧ ⟦s10⟧, ⟦s15⟧ fragments:** ⟦s10⟧ *Simpliciter autem quando sic se habent a et b …* has no main verb (the rule is stated in
     ⟦s11⟧); ⟦s15⟧ ends on a protasis, *si sumatur enim negatio … ea quae est in quibus g*, whose consequence is ⟦s16⟧. Both kept as printed,
     inside their stamps.
150. **0021 (685A–686B) Lib. II cap. I:** CAPUT PRIMUM has no subtitle on the plate (p348) or in the TEI; `## CHAPTER ONE.` *in toto*
     "as in a whole" (§0). ⟦s1⟧ *per quales, et quot propositiones* "through what kind of and how many propositions". ⟦s12⟧ *quando ea
     sumpta fuerit particularis* "when this has been taken particular" (the premise). ⟦s13⟧ *quare neque hic erit, vel et in illis* "so that
     neither will there be here, or [there will be] also in those", kept elliptical. *indemonstratus* "undemonstrated" (**new**).
151. **Negatives apposed or deliberate, every one kept, no `[cj:]`:** 0018 ⟦s3⟧ *Non est autem idem neque esse, neque dicere* ("it is not the
     same, neither to be nor to say"); 0019 ⟦s10⟧ *neque cum fit, erit syllogismus* (single); ⟦s26⟧ *non resolvuntur …, qui nec in primam
     resolvebantur*; 0020 ⟦s8⟧ *neque lignum erit album, nec non album*; ⟦s10⟧ *non verum est dicere*; ⟦s20⟧ *Non enim fortasse necessarium …
     nec f aut b*; 0021 ⟦s5⟧ *non necesse est et b alicui a non inesse* (the two negatives are the point: the particular negative does not
     convert); ⟦s10⟧ *et si non inest b*; ⟦s13⟧ *quare neque hic erit*.
152. **Printing differences, first printing construes, nothing changes:** 683B second printing *quare est opposita* (first *et*); 684A *a
     quale* (*aequale*), *in quod b*, *in quod d* (*in quo*); 685D *In secunda aut figura* (*autem*), *inest b quod est e* (*ei quod est e*),
     *syllogismun*, *proper* (*propter*); 682C *c, c, autem* (punctuation). Listed in `7774-PENDING-TEI-PATCHES.md` (stint 7).

### Polarity read (0018–0021)

Every *non / nec / neque / nullus / nihil* is carried. Two `[cj:]`, both letter sites read on both printings where the printed letter
breaks the argument its own sentence states (682A *b autem alicui c*, whose conversion yields *a alicui c*; 685D *b non inesse c*, against
*inesse b nulli c per syllogismum ostensum est* in the same sentence); neither emends the Latin and neither is a polarity flip. No doubled
negative of the §1 class falls in these columns: the double negatives of 680B (*non quia non omni*), 680D (*sine his non possibile*),
683D (*non est non album*) and 685B (*non necesse … non inesse*) are deliberate and read right. 681B *quoniam non una potestas est*
(crux 137) is the one place the construal, not a word, is in doubt; rendered as the plate points it. Four word sites (681B *es e*, 682C
*si*, 683A *id quae*, 684A *es*) are cruces only. No sense was flipped silently.

## Stint 8 (chunks 0022–0024)

**C8h, Opus, 2026-12-04.** Translated chunks **0022–0024** (cols 686B–692A, 3,141 Latin words, Lib. II capp. II–IV), collated word by
word at the plate on pp. 348 (right column, from 686B *Est ergo sic se habere*, under the CAPUT II head), 349, 350 and 351 (to 692A *ut
per tria.*, above the CAPUT V head), corners first on every page (p348 worn to `(83` / `(85`, settled by sequence and by w2 p339; p349
687/688; p350 689/690; p351 691/692). Second printing calibrated at the corners: **w2 p339 = 685/686, p340 = 687/688, p341 = 689/690,
p342 = 691/692**, so (column − 7)/2 still holds. It was read at every marker, crux and patch site, not in full. No foot notes, no Greek
type, no figures in these columns; paragraph breaks as in the TEI (the chapter openings and 691D *Sed est cum nullum*). Plate reads:
`data/briefs/7774-PLATE-READS-h.json`. Three pending TEI patches, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0022–0024: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 9 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Pending TEI patches (the English renders the plate; no marker)

153. **0022 ⟦p1⟧ ⟦s45⟧ (688D) *b autem alicui c a non inerit*:** both printings print `alicui c a alicui c non inerit` (p349, read at 600
     dpi; w2 p340). The TEI drops the second *alicui c* inside the line. English "*a* will not be in some *c*". Pending patch.
154. **0023 ⟦p2⟧ ⟦s10⟧ (689C) *si sumatur a to i b inesse*:** our scan (p350, 300 and 600 dpi) wears the second *t* to nothing, `to i`; the
     second printing (p341) prints *toti* clean. English "to be wholly in *b*". Pending patch.
155. **0023 ⟦p2⟧ ⟦s12⟧ (689C) *Si ergo sumator*:** both printings print *sumatur* (p350 at 600 dpi, the *a* clear; w2 p341). The TEI's *o*
     is a digitization fault. English "is taken". Pending patch.

### `[cj:]` sites (printed so in BOTH printings)

All nine are the §1 doubled negative. This range is Aristotle's catalogue of true conclusions from false premisses, and its term
examples set the privative universal again and again as *nec … nec … nulli* ("in none, neither … nor …"). Each is rendered literally,
"neither *a* nor *b* … in no *c*", which flips in English, and each `[cj:]` reads the plain *et … et … nulli* ("in none both of … and of
…"), or drops the *neque* where only one negative is doubled. The letters' roles are settled each time by the term example that follows
(stone, animal, man; music, medicine; wisdom, contemplation; number, inanimate; man, walking, inanimate; swan, black).

156. **0022 ⟦p1⟧ ⟦s11⟧ (686D) *insit enim c nulli, nec a, nec b* and *lapidi enim nec animal, nec homo nulli inest*:** two `[cj:]`. The
     example is animal and man in no stone, with animal in every man (p348; w2 p339).
157. **0022 ⟦p1⟧ ⟦s21⟧ (687C) *contingit enim a neque b, neque c nulli inesse*:** one `[cj:]`. The example *animal nec musicae, nec
     medicinae inest, neque musica medicinae* is single negatives in series and reads right in English, so it is NOT marked (p349; w2 p340).
158. **0022 ⟦p1⟧ ⟦s25⟧ (687D) *contingit enim a nec b, nec c nulli inesse* and *nam animal nec sapientiae nulli inest, nec contemplationi*:**
     two `[cj:]` (p349; w2 p340).
159. **0022 ⟦p1⟧ ⟦s45⟧ (688D) *et neque b nulli c*:** one `[cj:]`, read *et b nulli c*. The example is *cygnus vero nulli nigro* (p349; w2
     p340).
160. **0023 ⟦p2⟧ ⟦s17⟧ (690A) *nihil enim prohibet a nec b nec c nullum sequi*:** one `[cj:]`. The example *animal nulli numero nec
     inanimato* ("animal [is in] no number nor inanimate") reads right in English and is not marked (p350; w2 p341).
161. **0024 ⟦p2⟧ ⟦s2⟧ (690C) *nec a nec b nulli c inesse* and *ut nec homo, nec gressibile, nullum inanimatum sequitur*:** two `[cj:]`. The
     premisses are then taken *a et b omni c* and called wholly false, so *a* and *b* were in no *c* (p350; w2 p341).

### Renderings and observations (no marker)

162. **0022 ⟦p1⟧ ⟦s16⟧ (687A) *Similiter autem nec si a omni b inest, … et nulli, cui b inest a, conclusio falsa erit*:** printed *nec*
     in both printings (p349; w2 p340). Taken alone, "nor if …, will the conclusion be false" contradicts the reason given (*omni enim c
     inest a*) and ⟦s17⟧'s summary (*non fit vera conclusio*). But *Similiter … nec* carries on from ⟦s15⟧'s *impossibile est a c conclusionem
     veram esse*: "likewise neither [will it be true] if …", with *conclusio falsa erit* as the restatement. Rendered so, with the
     supplied words in brackets and the plate's comma before *conclusio* set as a colon. Every negative is carried, so no `[cj:]`. ⚑ The
     blind reader should weigh whether this ellipsis is a quiet repair; the alternative is a `[cj: *nec si*; read *et si*]`. In the same
     sentence *siquidem cui b omni c et a* construes as printed (both printings): "since indeed in what *b* [is in], in every *c*, *a* too
     [is in]".
163. **0022 ⟦p1⟧ ⟦s7⟧ (686C) *ergo a ut unum, positum est duas propositiones colligere*:** both printings (p348; w2 p339). Rendered
     "therefore *a*, as one, has been posited to collect two propositions": the single term *a* of ⟦s4⟧ stands for the two premisses
     together. *colligere* "to collect" (§0). In the same sentence *cui omni inest b et a, cui autem c et b, cui c, necesse est a inesse* is
     kept relative-first, as crux 134.
164. **0022 ⟦p1⟧ ⟦s25⟧ (687D) *at genus ex alio genere speciei et differentiae*:** printed *at* in both printings (p349; w2 p340). Every
     parallel reads *ut genus …* (⟦s24⟧ *ut genus speciei*; ⟦s35⟧, ⟦s42⟧ *ut genus ex alio genere*). *at* is a real word, so it is rendered as
     printed, "but a genus from another genus to the species and the difference". A lost letter, not a polarity; crux only (as crux 140).
165. **0022 ⟦p1⟧ ⟦s2⟧ (686B) *tamen non propter quid, sed quia*:** "yet not the wherefore, but the that" (§0 *propter quid* "the wherefore";
     *quia* "the that", **new**).
166. **New or confirmed terms in 0022–0024:**
     - *tota falsa / vera* "wholly false / true"; *in aliquo falsa* "false in part" (**new**); *simpliciter vera* "simply true" (crux 90).
     - *toti inesse* "to be wholly in" (the dative *toti* agrees with the term); *toti non inesse* "wholly not to be in" (0023 ⟦s10⟧, 0024
       ⟦s9⟧, ⟦s11⟧), which means "in none" (0023 ⟦s10⟧'s example *pici autem nulli*). "Not to be in the whole of" would suggest "not in
       every", so the English keeps *toti* as "wholly" both ways. *totum gressibile* "the whole of walking". **New.**
     - *utralibet* "either one you please"; *ad quodlibet* "to whichever you please"; *e converso* "conversely"; *transumere* "to transume"
       (crux 85); *transpositus* "transposed" (§0 *transponere*); *assumere affirmative* "to assume affirmatively".
     - *subalternus* "subaltern" (0022 ⟦s20⟧ *species non subalternae*; 0023 ⟦s5⟧ *non subalternis speciebus*). ⚑ Tier inconsistency:
       7789 (glossary of record for genus and species) has "subaltern", 7787 has "subalternate" for propositions. This work follows 7789,
       since the word qualifies species here.
     - Term words: *gressibile* "walking" (7773); *bipes* "two-footed"; *pix* "pitch" (*pici*); *corvus* "raven"; *cygnus* "swan"; *nix*
       "snow"; *niger* "black"; *pulcher* "beautiful"; *magnus* "great"; *musica* "music"; *medicina* "medicine"; *sapientia* "wisdom";
       *contemplatio* "contemplation"; *numerus* "number"; *inanimatum* "inanimate"; *disciplina* "discipline" (§0).
     - Heads: *identidem* (0024's head) "again"; *colligatur* "is collected" (§0).
167. **0024 ⟦p2⟧ ⟦s6⟧–⟦s7⟧ (690D) *ut album alicui animali non inesse. Pulchrum autem alicui inest*:** the infinitive and the point are
     printed in both printings (p350; w2 p341). Kept: "as white not to be in some animal. But beautiful is in some".
168. **0024 ⟦p2⟧ ⟦s7⟧ (690D) *si sumatur a quidem nulli, c b autem omni*:** printed *c b* in both printings. Rendered "*b* in every *c*" by
     the letter roles (§1; *a c* is the privative, *b c* the affirmative). Unmarked.
169. **0024 ⟦p2⟧ ⟦s19⟧ (691C) *nam iidem termini sumendi, et quando universales fuerint propositiones*:** "the same terms are to be taken,
     [as] also when the propositions are universal".
170. **0023 ⟦p2⟧ ⟦s23⟧ (690B) *conclusio autem vera*:** the chapter ends with no point (p350; the TEI the same). The English adds none.
171. **0024 ⟦p3⟧ ⟦s2⟧–⟦s4⟧ (691D–692A):** the reductio *ut per tria* "as through three" is kept with the plate's commas (⟦s4⟧ runs eight
     clauses on commas before the colon); *(ut a)*, *(ut b)* keep the printed parentheses, "(as *a*)", "(as *b*)". ⟦s2⟧ *idem autem cum sit,
     et non sit, impossibile ex necessitate esse idem* "and it is impossible that, when the same is, and is not, the same be of necessity".
172. **Negatives single, apposed or deliberate, every one kept, no `[cj:]`:** 0022 ⟦s10⟧ *nec b insit c* ("nor let *b* be in *c*");
     ⟦s21⟧ *nec musicae, nec medicinae inest, neque musica medicinae*; 0023 ⟦s17⟧ *nulli numero nec inanimato*; 0024 ⟦s20⟧ *non necesse
     est verum esse nec aliquod quidem, nec omne* (apposed, as crux 25: "it is not necessary [for them] to be true, neither some one indeed
     nor every one"); ⟦p3⟧ ⟦s2⟧ *hoc cum non sit quidem, nec alterum erit*; ⟦s3⟧–⟦s4⟧ the *non … non* pairs of the reductio (each a separate
     clause).
173. **Italics.** The TEI sets *a* roman at 688D *si sumatur a nulli* and 690A *prohibet a nec*; the plate sets it italic. The English
     italicizes it (§1); formatting only, no patch.
174. **Printing differences, first printing construes, nothing changes:** 686D second printing *a onni c* (first *omni*); 687A *eorum
     quae sunt c* (first *earum*); 690D *similite. ;* (first *similiter :*); 691A *utraque* (first *utraeque*). Listed in
     `7774-PENDING-TEI-PATCHES.md` (stint 8).

### Polarity read (0022–0024)

Every *non / nec / neque / nullus / nihil* is carried. Nine `[cj:]`, all of the §1 doubled-negative class (*nec … nec … nulli* in
686D ×2, 687C, 687D ×2, 690A, 690C ×2; *et neque b nulli c* at 688D). Each flips only in the English reading and none emends the Latin.
The series *nec … nec … neque* (687C) and *nulli … nec* (690A), which read right in English, are not marked. 687A *Similiter autem nec
si … conclusio falsa erit* (crux 162) is the one place where a reading could be argued, either a dropped *et* or an ellipsis carried from
the sentence before. It is rendered as the ellipsis, with every negative kept, and left for the blind read. One word site (687D *at*)
is a crux only. No sense was flipped silently.

## Stint 9 (chunks 0025–0028)

**C8i, Opus, 2026-12-04.** Translated chunks **0025–0028** (cols 692B–699D, 3,730 Latin words, Lib. II capp. V–XIII), collated word by
word at the plate on pp. 351 (right column, from the CAPUT V head at 692B), 352, 353, 354 and 355 (left column, to 699D *et in postrema
universale.*; CAPUT XIV heads the right column), corners first on every page (691/692, 693/694, 695/696, 697/698, 699/700). Second
printing calibrated at the corners: **w2 p342 = 691/692, p343 = 693/694, p344 = 695/696, p345 = 697/698, p346 = 699/700**, so (column − 7)/2
holds through this range (the shift stint 8 feared does not occur here: stint 1's p344 = 695/696 and p346 = 699/700 are the same map). It was
read at every marker, crux and patch site, not in full. The one foot note of the work (696C, asterisk) was confirmed on both printings; no
Greek type, no figures; paragraph breaks as in the TEI (the chapter openings only). Plate reads: `data/briefs/7774-PLATE-READS-i.json`.
Three pending TEI patches, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0025–0028: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 6 `[cj:]` · 0 `[ed:]` · 1 `[nt:]`.**

### Pending TEI patches (the English renders the plate; no marker)

175. **0028 ⟦p1⟧ ⟦s24⟧ (699A) *contrariam vero neutro modo contingit ratum facere. enim necessarium*:** both printings print `facere. Neque
     enim ne-|cessarium` (p355, first line of the left column; w2 p346). The TEI drops *Neque*, a printed negative, and leaves *enim* with no
     word before it. The English renders the plate: "For it is neither necessary, if *in none* [is] false, [that] *in every* [is] true, nor
     probable …" (the *neque … neque* pair, apposed, reads right). Pending patch. The TEI sets no sentence stamp at the point, so the
     sentence stays inside ⟦s24⟧.
176. **0026 ⟦p2⟧ ⟦s5⟧ (695B) *ostendatur, enim*** and **⟦s12⟧ (695D) *contingit, enim alicui*:** both printings set no comma (p353; w2 p344).
     The English follows the plate's pointing. Two pending patches (punctuation only).

### `[cj:]` sites (printed so in BOTH printings)

177. **0026 ⟦p2⟧ ⟦s8⟧ (695C) *ergo si a non omni c, b autem omni b, non omni c*:** *b … omni b* ("*b* in every *b*") is no premiss, and the
     conclusion repeats the converted conclusion it starts from. The chapter's own control is two sentences up, 695B ⟦s3⟧: with the
     conclusion converted and the minor kept, *si a quidem nulli c, b autem omni c, a non omni b*. Literal "but *b* in every *b*, not in
     every *c*" + `[cj: *b autem omni b, non omni c*; read *b autem omni c, non omni b*, …]`. A letter transposition (E13), read on both
     printings (p353; w2 p344).
178. **0026 ⟦p2⟧ ⟦s9⟧ (695C) *Et si a quidem non omni c, b autem omni a, non omni b*:** the other case, with the major kept (*b … omni a*
     read as "*a* in every *b*" by §1). Its conclusion must be of *b* and *c*, as 695B ⟦s3⟧ *omni autem b, nulli c inerit b*; the printed
     *non omni b* gives *a* or *b* "not in every *b*". Literal + `[cj: *b autem omni a, non omni b*; read *b autem omni a, non omni c*, …]`.
     Both printings. ⚑ The two sentences look as if their last letters were exchanged; the blind reader should weigh whether one
     transposition across the pair is the better account. The polarity is not at stake in either.
179. **0026 ⟦p4⟧ ⟦s12⟧ (696C) *interimuntur utraeque, non si b omni c*:** printed *non si* in both printings (p353; w2 p344). The clause is
     the proof of *interimuntur utraeque* (the opposite conversion does away with both), and it argues as the chapter's other proofs do,
     introduced by *nam si* (696B *nam si b alicui c*; 695D *nam si a alicui c*). As printed, "not if …" denies the proof it gives.
     Literal "not if" + `[cj: *utraeque, non si*; read *utraeque, nam si*, "both …: for if"]`. An added negative, as stint 6's crux 112.
     The asterisk note falls one sentence later (crux 183).
180. **0027 ⟦p1⟧ ⟦s1⟧ (696C) *neutra propositionum interimitur secundum nullum syllogismorum*:** *neutra … nullum*, the §1 doubled
     negative (the thesis is that the contrary conversion does away with neither proposition in any syllogism of the third figure, set
     against *utraeque in omnibus*). Literal "according to none of the syllogisms" + `[cj: …; read *secundum ullum syllogismorum*, …]`.
     Both printings (p353; w2 p344, which prints *propositionem*).
181. **0027 ⟦p1⟧ ⟦s3⟧ (696C) *Neque si a b alicui non inest, c autem omni, non erit ejus quod est b c syllogismus*:** *Neque … non*, §1, as
     stint 2's crux 18. Literal "will there not be" + `[cj:]` read *erit*. Both printings.
182. **0027 ⟦p1⟧ ⟦s11⟧ (697A) *Neque si a alicui b, nulli autem c, non fuit ejus quod est a b et c syllogismus*:** *Neque … non*, §1; the
     sentence concludes *quare non interimuntur propositiones*. Literal "was there not" + `[cj:]` read *fuit*. Both printings (p354; w2
     p345). *a b et c* is rendered as printed.

### The asterisk note (696C)

183. **0026 ⟦p4⟧ ⟦s13⟧ (696C) *Rursum si b omni c, a autem alicui c, alicui b, a [cn: * | Hic locus aliquo gravi mendo laborat.]*:** the
     key stands after *a* and before the point on both printings (p353; w2 p344, *a\**.); the note at the foot of the right column, *\* Hic
     locus aliquo gravi mendo laborat* (our scan wears *mendo* and drops the point; w2 p344 clean, with the point). The sentence is
     rendered word for word, broken as it stands: "Again, if *b* [is] in every *c*, but *a* in some *c*, in some *b*, *a*". English note
     at the same point: **`[nt: This place labours under some grave fault.]`** (stint 1's suggested wording; *mendum* "fault", *gravis*
     "grave"). verify-english checks the parity and passes on 0026.

### Renderings and observations (no marker)

184. **0026 ⟦p1⟧ ⟦s3⟧ (694B) *quandoque quidem erit, quandoque vero non inerit*:** printed *inerit* in both printings (p352; w2 p343), where
     the same sentence then says *erit … non erit* twice. Rendered as printed, "sometimes it will be, but sometimes it will not be in". A
     word site; the negative is carried; crux only.
185. **0025 ⟦p3⟧ ⟦s6⟧ (694A) *non ostenditur a propositio, conversa a b*:** printed *a* (italic) in both printings (p352; w2 p343). The sense
     wants the major premiss *a b*. Rendered as printed, "the proposition *a* is not shown, with *a b* converted". Crux only.
186. **0026 ⟦p4⟧ ⟦s12⟧ (696C) *nulli c, a erit autem alicui*:** "in no *c*, *a*; but it will be in some". The pattern of 696D *nulli c, b*
     (0027 ⟦s8⟧) settles the pointing. *erit* is printed in both printings, where the parallels have *inerat* ("but it was in none", 695B,
     697A). A word site, not a polarity; crux only.
187. **0028 ⟦p1⟧ ⟦s17⟧ (698C) *Similiter autem et si a d b sumatur altera propositio*:** printed with an italic *d* between *a* and *b* in both
     printings (p354; w2 p345). Four lines on the same column prints *si ad b sumpta sit altera propositio* with a roman *ad*, so the sense
     may be the preposition. As printed it is three letters, and the English keeps them: "if the other proposition, *a d b*, is taken".
     Crux only (the polarity is not at stake).
188. **0025 ⟦s12⟧–⟦s13⟧, ⟦s17⟧; 0026 ⟦s10⟧–⟦s12⟧; 0028 the relative formulas *cui a nulli inest, huic b omni inesse*, *cui a alicui non
     insit, b alicui inesse*:** kept relative-first, as crux 134 ("of that in none of which *a* is, *b* is in every one"; "that in what *a*
     is not in some, *b* is in some").
189. **Letter roles (§1, unmarked):** 0025 ⟦p3⟧ ⟦s2⟧ *insit enim a omni b, c autem nulli* "let *a* be in every *b*, but in no *c*"; ⟦s3⟧
     *nam c quidem omni a, b autem nulli c* "*c* [is] in every *a*, but *b* in no *c*"; 0026 ⟦s9⟧ *assumatur c b omni inesse* "*c* is assumed to
     be in every *b*"; ⟦s10⟧ *b autem nulli* "and in no *b*" (the major of the privative syllogism); ⟦p4⟧ ⟦s9⟧ *a b quidem nulli inesse, c autem
     alicui* "*a* … in no *b*, but in some *c*"; 0027 ⟦s6⟧, ⟦s8⟧; 0028 ⟦p2⟧ ⟦s6⟧, ⟦s8⟧, ⟦s9⟧ *c autem omni / nulli* "but be in every / no *c*".
190. **New or confirmed terms in 0025–0028:** *ostensio* "showing" (as 0016 and 7773); *circulo* "in a circle"; *circularis* "circular";
     *cyclicus* "cyclic"; *ratiocinatio* "reasoning"; *conversivus* "conversive"; *ex se invicem / per se invicem* "from one another / through
     one another"; *probatus / approbatus* "proved / approved"; *opposite / contrarie* "oppositely / contrarily"; *subcontrarium*
     "subcontrary"; *deducere ad impossibile* "to deduce to the impossible" (§0 *deductio*); *confessus* "admitted" (crux 105 *confessio*
     "admission"); *axioma* "axiom" (**new**); *ratum facere* "to make ratified" (**new**); *quomodolibet* "in whatever manner"; *utrolibet*
     "either way you please" (crux 166 *utralibet*); *deficiens* "falling short"; *sublatus* "removed"; *interimere* "to do away with" (crux 105);
     *destruere* "to destroy" (crux 105). Heads: `## CHAPTER V.` … `## CHAPTER XIII.` with the italic subtitle; 692B's head has no point
     and the English adds none.
191. **0028 ⟦s22⟧ (698D) *non tam propter hypothesin accidit impossibile*:** printed *tam* (p354); "it is not so much on account of the
     hypothesis that the impossible befalls", as printed.
192. **0028 ⟦s24⟧ (699A) *neque probabile ut sit alterum falsum, quoniam alterum verum*:** "nor probable that the one is false because the
     other [is] true", *quoniam* causal, as printed.
193. **0028 ⟦p2⟧ ⟦s7⟧ (699B) *Si autem supponatur alicui non esse*:** printed *esse*, not *inesse* (p355): "not to be [in] some", the *in*
     bracketed as supplied.
194. **Negatives single, apposed or deliberate, every one kept, no `[cj:]`:** 0025 ⟦p3⟧ ⟦s3⟧ *quare b nulli a, ergo nec a b* ("therefore not
     *a* [in] *b* either"); 0026 ⟦p2⟧ ⟦s3⟧ *a non omni b, et non omnino nulli* ("not in every *b*, and not in none at all": the two negatives are
     the point, the conclusion is not universal); ⟦s11⟧ *sed nec omnino interimere*; ⟦p4⟧ ⟦s8⟧ *quemadmodum nec in prima figura*; 0027 ⟦s4⟧ *non
     fiet syllogismus, nec in prima figura, nec in media* (apposed); ⟦s17⟧ *Neque si …, nec sic* (resumptive, as crux 58); 0028 ⟦s8⟧, ⟦p2⟧ ⟦s5⟧
     *sed non si nulli falsum, omni verum*; ⟦s9⟧, ⟦s13⟧ *non fit / non erit syllogismus, nec / neque quando …*; ⟦s17⟧ *nondum erit
     necessarium, si non omni, nulli inesse*; ⟦s24⟧ *Neque enim necessarium …, neque probabile* (the restored *Neque*, crux 175).
195. **Printing differences, first printing construes, nothing changes:** 694A second printing *quemadmodum et universalibus* (first *et
     in*); 695B *detruere* (*destruere*); 696C *prædictiva* (*prædicativa*), *neutra propositionem* (*propositionum*); 697A *a omni, b, et omni
     c* (*a omni b, et b omni c*), *particularis et in prædicativa* (*et prædicativa*); 698C *altera proposito* (*propositio*). Listed in
     `7774-PENDING-TEI-PATCHES.md` (stint 9).

### Polarity read (0025–0028)

Every *non / nec / neque / nullus / nihil* is carried, and the plate's *Neque* at 699A, which the TEI drops, is restored in the English
(crux 175, pending patch). Six `[cj:]`. Three are of the §1 doubled-negative class (696C *neutra … secundum nullum*; 696C *Neque … non erit*;
697A *Neque … non fuit*); each flips only in the English reading and none emends the Latin. One is an added negative argued from the
chapter's own proof formula (696C *non si* for *nam si*). Two are letter sites read on both printings, where the printed letters break the
conversion the chapter states two sentences earlier (695C ⟦s8⟧ *b autem omni b, non omni c*; ⟦s9⟧ *non omni b*). The 696C asterisk note
is carried as a translated `[nt:]`; the sentence it marks is rendered as broken as the plate prints it. Four word sites (694A *a
propositio*, 694B *non inerit*, 696C *erit*, 698C *a d b*) are cruces only. No sense was flipped silently.

## Stint 10 (chunks 0029–0031)

**C8j, Opus, 2026-12-04.** Translated chunks **0029–0031** (cols 700A–706A, 2,792 Latin words, Lib. II capp. XIV–XX), collated word by
word at the plate on pp. 355 (right column, from the CAPUT XIV head at 700A), 356, 357 and 358 (left column, and the head of the right
column to 706A *elenchi.*, above the CAPUT XXI head), corners first on every page (699/700, 701/702, 703/704, 705/706). Second printing
calibrated at the corners: **w2 p346 = 699/700, p347 = 701/702, p348 = 703/704, p349 = 705/706**, so (column − 7)/2 holds through this
range. It was read at every marker, crux and patch site, not in full. No foot notes (a checked zero on all four pages, every layer), no
Greek type, no figures; paragraph breaks as in the TEI (the chapter openings only). Plate reads: `data/briefs/7774-PLATE-READS-j.json`.
Three pending TEI patches, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0029–0031: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Pending TEI patches (the English renders the plate; no marker)

196. **0029 ⟦p2⟧ ⟦s16⟧ (700D) *Rursum in ter ia figura*:** our scan (p355) wears the second *t*; the second printing (p346) prints *tertia*
     clean. English "in the third figure". Pending patch.
197. **0031 ⟦p1⟧ ⟦s10⟧ (704D) *propter hypothes in erit falsum*:** both printings set one word, *hypothesin* (p357, the *s* worn; w2 p348).
     English "on account of the hypothesis". Pending patch.
198. **0031 ⟦p3⟧ ⟦s7⟧ (705D) *necesse est syllogismus esse*:** both printings print *syllogismum* (p358; w2 p349). English "it is necessary
     that there be a syllogism". Pending patch.

### `[cj:]` sites (printed so in BOTH printings)

199. **0029 ⟦p2⟧ ⟦s17⟧ (701A) *Similiter autem et si in aliquo sit demonstratio, non hypothesis quidem erit nulli b inesse a*:** printed
     *non* in both printings (p356, read at 600 dpi; w2 p347). The sentence gives the hypothesis of the particular case, and every
     parallel in the chapter introduces it with *nam* (⟦s9⟧ *nam hypothesis quidem est*, ⟦s13⟧ *nam hypothesis quidem fuit*, ⟦s15⟧, ⟦s19⟧
     *nam hypothesis quidem erit*). As printed, "not the hypothesis will be that *a* is in no *b*" denies the very hypothesis the reductio
     needs to prove *a* in some *b* (the proof that follows, *c alicui b, et a omni c*, contradicts *a nulli b*). Literal "not the
     hypothesis will be" + `[cj: *non hypothesis quidem erit*; read *nam hypothesis quidem erit*, "for the hypothesis will be"]`. An
     added negative where *nam* stood, as stint 9's crux 179 (696C *non si* for *nam si*).
200. **0030 ⟦p2⟧ ⟦s5⟧ (703C) *petat autem i inesse b*:** printed *i* in both printings (p357 at 600 dpi, an italic *i* whose dot is
     not clear; w2 p348 a clean italic *i*). No term *i* stands anywhere in the argument, which runs on *a, b, c* only; the case is that *a*
     is doubted of *c* and likewise of *b* (*similiter et quoniam b*), and the next sentence restates what is asked as *quoniam a inest b*.
     Literal "asks that *i* be in *b*" + `[cj: *petat autem i inesse b*; read *petat autem a inesse b*, "asks that *a* be in *b*"]`. A
     letter site, as stint 7's crux 130; not a polarity.

### Renderings and observations (no marker)

201. **0029 head (700A) *Quo justa, et quae ad impossibile ducit demonstratio, differant*:** stint 1's patch (*justa*) stands; the plate
     wears the *j* (p355), w2 p346 *justa*. Rendered as printed: "In what the just demonstration, and that which leads to the impossible,
     differ". *justa* agrees with *demonstratio*, the direct (ostensive) demonstration of ⟦s1⟧. No marker.
202. **0029 letter roles (§1, unmarked):** ⟦s7⟧ *c autem sumebatur a quidem omni inesse, b autem nulli* "*c* was taken to be in every *a*,
     but in no *b*" (the first-figure reductio from *a alicui b* needs *c omni a*; ⟦s8⟧ then sets the same premisses in the middle figure,
     *si c a quidem omni, b autem nulli inest*). ⟦s9⟧ *omni b a inesse* "that *a* is in every *b*". ⟦s10⟧ *b autem sumebatur omni c inesse, et
     a vel omni vel alicui c* "*b* … in every *c*, and *a* in either every or some *c*". ⟦s18⟧–⟦s19⟧ *c a quidem nulli, b autem omni / alicui*
     "*c* [is] in no *a*, but in every / some *b*". 0029 ⟦p5⟧ ⟦s3⟧ *a b quidem omni, c autem nulli* "*a* [is] in every *b*, but in no *c*";
     0030 ⟦s3⟧ *b omni a sumpsit, et c nulli a* "he has taken *b* [to be] in every *a*, and *c* in no *a*".
203. **0029 ⟦p2⟧ ⟦s4⟧ (700B) *Omnis enim quae ostensive concluditur, et per impossibile monstrabitur, et quae per impossibile
     ostensive*:** elliptical; rendered with the supplied words in brackets ("and that which [is concluded] through the impossible [will be
     exhibited] ostensively").
204. **0029 ⟦p3⟧ ⟦s3⟧ (701C) *affirmativus quidem, quoniam …; privativus autem, quoniam …*:** "the affirmative, because …; and the
     privative, because …". The denial is carried by the sentence's own *neque … neque*; the English adds no "not" to the two reasons.
205. **0029 ⟦p5⟧ ⟦s7⟧ (702A) *sed sic se habeant, quae sunt sub medio*:** the subjunctive has no *si* (both printings); rendered "but [if]
     those which are under the middle stand so". ⟦s5⟧ *Differt autem a priore in terminis converti* "it differs from the former in being
     converted in the terms".
206. **0030 ⟦p1⟧ ⟦s11⟧ (703A) *medicina disciplina quidem est., nulla autem opinio*:** the first printing prints *est.,* (p357), as the
     TEI; the second printing *est,* (w2 p348). The stray point is not followed into the English. No patch (the TEI follows the first
     printing and construes). ⟦s11⟧ *ut sit conclusio quoniam non est bonum, bonum* "so that the conclusion is that *good is not good*".
207. **0030 ⟦p1⟧ ⟦s12⟧ (703A) *Quare esse quidem contraria secundum veritatem quae sumpta sunt, non est alio modo quam hoc*:** rendered
     word for word, "So that for the things which have been taken to be contraries according to truth is not [possible] in another manner
     than this". *redargutio* (⟦s11⟧) "refutation"; *paralogismus* (⟦s10⟧) "paralogism"; *interrogatio* "question" (§0). **New.**
208. **0030 ⟦p2⟧ (703A–704A) Lib. II cap. XVIII, *De petitione principii*:** §0 throughout: *petitio principii* "the asking for the
     beginning" (head); *in principio petere* "to ask for that which is in the beginning"; *quod ex principio est* "that which is from the
     beginning" (crux 90). ⟦s8⟧ *nam ex principio quod valet* "for what *from the beginning* means" (the phrase mentioned, italic).
     ⟦s8⟧ *a sequitur ei quod est b* "*a* follows that which is *b*" (the dative object; crux 148 has the accusative form). ⟦s9⟧
     *utrorumque* "in both ways"; the long sentence is kept as one, inside its stamp. *transgredi* "to pass over"; *postulare* "to
     postulate"; *parallelae* "parallels" (**new**).
209. **0030 ⟦p2⟧ ⟦s6⟧ (703C) *nunc autem hoc prohibet, sed non modus*:** "but now this prevents it, but not the mode", as printed.
210. **0031 (704A–705A) Lib. II cap. XIX, *non propter hoc*:** the disputants' formula is italic as a mention (§1): "that the false befalls
     *not on account of this*"; the head "On the false befalling not on account of this". *suppositio / positio / hypothesis* kept apart
     (§0): "supposition / position / hypothesis". *continuus* "continuous" (crux 105); *inconjunctus* "unconjoined" (crux 105); *superior /
     inferior* "the upper / the lower"; *sursum* "upward"; *locutio* "expression" (crux 121); *copulare* "to couple" (crux 90).
211. **0031 ⟦p1⟧ ⟦s5⟧ (704C) *Zenonis ratione; asymeter; in Topicis*:** "by Zeno's reason" (§0 *ratio* "reason", the split); *asymeter*
     italic as printed (§0, crux 118); *Topics* italic (book titles ruling; likewise 0030 ⟦s6⟧).
212. **0031 ⟦p1⟧ ⟦s11⟧ (705A) *ut parallelas, contingere*:** "as that parallels touch". *contingere* here is neither "to be possible" nor
     "to happen" but the meeting of lines; split by sense and logged here, per §0. The plate's comma after *parallelas* (both printings) is
     not followed. *inconveniens* "unfitting" (**new**); *duo recti* "two right [angles]" (crux 121).
213. **0031 ⟦p1⟧ ⟦s10⟧ (704D) *an nec sic semper propter hypothesin erit falsum?*:** the question mark is printed in both printings (p357;
     w2 p348) and kept: "or not even so will the false always be on account of the hypothesis?". ⟦s10⟧ ends elliptically, *aut cum non est
     hoc, nihilominus fieri falsum*, rendered "or, when this is not, the false nonetheless [is] to come about".
214. **0031 ⟦p3⟧ ⟦s1⟧ (705B) *ut sic quidem per a b, hoc autem per d f g*:** printed *sic* in both printings (p358; w2 p349), where the
     sense may want *hic … hoc*. Rendered as printed, "as thus indeed through *a b*, but this through *d f g*". Crux only.
215. **0031 ⟦p3⟧ ⟦s5⟧ (705C) *concludere a d e f, media b e d e … non si b e, sed si d e, deinde si b c*:** printed so in both printings
     (p358 at 600 dpi, every letter italic; w2 p349). The scheme may mean *a de f* ("*a* of *f*") with middles *b c d e*, and *b c* for
     the first *b e*; but it cannot be restored from the Latin with the certainty a `[cj:]` needs. Rendered as printed; crux only.
216. **0031 ⟦p3⟧ cap. XX terms:** *catasyllogizare* "to *catasyllogize*" (italic, Greek in Latin letters, as §0 *catasyllogismus*);
     *corratiocinatio* "corratiocination" (§0); *elenchus* italic (§0); *falsa ratiocinatio* "false reasoning" (crux 190 *ratiocinatio*);
     *responsio* "answer"; *respondens* "the one answering"; *argumentari* "to argue"; *submittere orationem* "to put forward the speech";
     *observare* "to watch"; *custodire* "to guard"; *inquirere* "to inquire"; *permutatim* "alternately" (§0). **New**, except where cited.
217. **0029 ⟦p3⟧–⟦p5⟧ *studiosus*:** "worthy" (§0): *omnem disciplinam esse studiosam* "that every discipline is worthy".
218. **Negatives single, apposed or deliberate, every one kept, no `[cj:]`:** 0029 ⟦s3⟧ *non necesse est … neque prius opinari*; ⟦p3⟧ ⟦s3⟧
     *non est … syllogismus, neque affirmativus, neque negativus*; ⟦p5⟧ ⟦s7⟧ *non autem semper, neque omnino*; *non enim erunt propositiones
     ullo modo, neque contrariae, neque oppositae* (apposed, as crux 25). 0030 ⟦p2⟧ ⟦s7⟧ *nondum quod ex principio petit, sed neque
     demonstrat*. 0031 ⟦s2⟧ *Nam neque qui non contradicit dicit non propter hoc, …, neque in ostensiva* (the formula is the point: the
     one who does not contradict does not say *not on account of this*); ⟦s3⟧ *non est dicere quoniam non propter quod positum est* (two
     negatives meant: the formula is denied of ostensive syllogisms); ⟦s3⟧ *nec qui ad hanc est erit syllogismus*; ⟦s11⟧ *Nec sic
     sumendum*; ⟦p3⟧ ⟦s7⟧ *quare nec elenchus*. Each reads right in English.
219. **Printing differences, first printing construes, nothing changes:** 700D second printing *hapothesis*, *nrn inesse*; 701A
     *possibila*, *syllogismi. iis*; 703C *Si autem b ad sic se* (omits *c*), *principum*; 704A *negativos syllogismus*; 704D *nec si
     semper* (first *nec sic*); 705B *non detur his idem* (first *bis*). 704A the first printing sets no point after *opinionem* at the
     chapter end; the second printing and the TEI do, and the English ends the sentence. 701A the first printing's *syllogismi. ad* (a worn
     comma or a point, read at 600 dpi) against the second printing's comma and the TEI: the comma is followed. Listed in
     `7774-PENDING-TEI-PATCHES.md` (stint 10).

### Polarity read (0029–0031)

Every *non / nec / neque / nullus / nihil / nunquam* is carried, and none is added (0029 ⟦p3⟧ ⟦s3⟧, crux 204). Two `[cj:]`. One is an added
negative where the chapter's own formula has *nam* (701A *non hypothesis*, crux 199), as stint 9's 696C *non si*; it emends nothing and
flips only the English reading. The other is a letter site read on both printings (703C *i* for *a*, crux 200); not a polarity. No
doubled negative of the §1 class falls in these columns: the formula *non propter hoc* and its denials (704A–B) are deliberate double
negatives and read right. Two word or letter sites (705B *sic*; 705C the scheme *a d e f … b e*) are cruces only. No sense was flipped
silently.

## Stint 11 (chunks 0032–0035)

**C8k, Opus, 2026-12-04. The last stint.** Translated chunks **0032–0035** (cols 706A–712C, 3,115 Latin words, Lib. II capp.
XXI–XXVIII, to the end of the work). They were collated word by word at the plate on pp. 358 (right column, from the CAPUT XXI head
under 706A *elenchi.*), 359, 360 and 361 (to 712C *non erit unum unius signum*, above the double rule and the *Posteriora* title; C4
begins below it and is not ours). Corners were read first on every page: 705/706, 707/708, 709/710, 711/712. Second printing
calibrated at the corners: **w2 p349 = 705/706, p350 = 707/708, p351 = 709/710, p352 = 711/712**, so (column − 7)/2 holds to the
end of the work. It was read at every marker, crux and patch site, not in full. The third copy (w3 p361 = 709/710, (col + 13)/2)
was opened at 709A only, for legibility. No foot notes: a checked zero on all four pages, every layer, including the foot of p361
under C4's opening. No Greek type, no figures. Paragraph breaks are as in the TEI (the chapter openings only). Plate reads:
`data/briefs/7774-PLATE-READS-k.json`. Five pending TEI patches, appended to `data/briefs/7774-PENDING-TEI-PATCHES.md`.

**Apparatus fired in 0032–0035: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 2 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.**

### Pending TEI patches (the English renders the plate; no marker)

220. **0032 ⟦p1⟧ ⟦s5⟧ (706B) *si non ex eadem conjugatione sit medium; secundum*:** both printings print a comma after *medium*
     (p358 at 600 dpi; w2 p349). The English follows the comma, so the conditional runs on into the main clause. Punctuation; pending
     patch.
221. **0032 ⟦p1⟧ ⟦s16⟧ (707B) *non habet secundum ac um disciplinam*:** our scan (p359, 600 dpi) wears the *t*; the second printing
     (p350) prints *actum* clean. English "according to act" (as ⟦s14⟧–⟦s15⟧ *in actum*, *in actu*). Pending patch.
222. **0032 ⟦p1⟧ ⟦s16⟧ (707B) *syllogismus enim est contraria fallacis in universali*:** our scan (p359, 600 dpi) wears the last
     letter of `fallaci?`; its shape is that of the *a* of *contraria* in the line above. The second printing (p350) prints *fallacia*
     clean. *fallacis* does not construe. E11: English "for the syllogism is the contrary fallacy in the universal". Pending patch.
223. **0033 ⟦p1⟧ ⟦s5⟧ (707D) *quoniam enim cui a b, e cui c d*:** our scan (p359, 600 dpi) prints `e` and a worn sort; the second
     printing (p350) prints *et cui* clean. English "and in what [is] *c*, *d*". Pending patch.
224. **0033 ⟦p1⟧ ⟦s8⟧ (708A) *praedicatur autem b et idem dese et de c*:** our scan (p359, 600 dpi) sets *de se* as two words, with
     the *s* worn. The second printing (p350) runs the whole line tight (`deseetde`), so it does not settle the spacing. *dese* is no
     word. English "both of itself and of *c*". Pending patch.

### `[cj:]` sites (both printings read)

225. **0033 ⟦p2⟧ ⟦s5⟧ (708D) *omne enim quod sibi cholera est, longaevum*:** printed *sibi* in both printings (p359 at 600 dpi; w2
     p350). The term *b* has just been defined (⟦s4⟧) as *choleram non habere*, "not to have bile", and the sentence gives the reason
     for *toti b inest a*. As printed, "everything to which there is bile" is long-lived, the opposite of the term the reason is
     for. Literal + `[cj: *sibi cholera est*; read *sine cholera est*, "which is without bile"]`. A one-letter word site where the
     printed word reverses the sense; the grounds are the sentence's own term definition.
226. **0033 ⟦p2⟧ ⟦s5⟧ (709A) *necesse est c inesse b*:** the chapter states its own conclusion at ⟦s3⟧: *per c ostendere a inesse b*,
     "to show through *c* that *a* is in *b*". ⟦s6⟧ then gives the reason, conversion of the extreme. Printed *c inesse b* gives only
     the conversion of *b omni c* that the sentence assumes. Literal "that *c* be in *b*" + `[cj: *necesse est c inesse b*; read
     *necesse est a inesse b*, …]`. ⚠ **Which letter is printed.** The TEI has *c*. Our scan (p360, 600 dpi; w3 p361 is the same
     plate) sets an italic sort that is not settled between *c* and *e*. Its top terminal is heavier than the bare *c* of
     *intelligere c* six lines below, but no bar is visible. The second printing (p351) prints a clean italic ***e***. No printing
     prints *a*. Neither *c* nor *e* construes, so E11 licenses no patch: the TEI's *c* stands, and the English and the `[cj:]`
     render it. ⚑ If a later re-chunk patches *c* → *e* on the second printing's evidence, the `[cj:]` printed form must change in the
     same pass, or `verify-english` fails.

### Renderings and observations (no marker)

227. **0032 ⟦p1⟧ ⟦s6⟧ (706C) *aut simpliciter, aut in aliquo contrarium et; sic ergo*:** our scan (p358, 600 dpi) prints `e t` with a
     gap the width of one sort, which might be a dropped *s* (*est*). The second printing (p349) prints `et;`, as the TEI. Neither
     printing prints *est*, so E11 gives no patch. Rendered with *et* as an adverb, "is either simply or in part contrary too". Crux
     only. In the same sentence *si rursum cui c nulli, putat a inesse* is read as one clause, "if again he thinks that *a* is in none
     of that in which *c* [is]", with *nulli* governing *inesse*.
228. **0032 letter roles (§1, unmarked):** ⟦s2⟧ *b quidem putet omni a inesse … c autem nulli a* "he thinks that *a* is in every
     *b* … but in no *c*" (the case of ⟦s1⟧, *a* in *b* and *c*); ⟦s5⟧ *a b quidem omni, c autem nulli* "*a* in every *b*, but in
     no *c*". The relative formulas of ⟦s6⟧ (*cui b inest omni a*) are kept relative-first, as crux 134.
229. **0033 ⟦p1⟧ ⟦s11⟧ (708B) *Similiter enim sequendum a, et fugiendum b*:** printed *sequendum* in both printings (p359; w2 p350).
     Every parallel in the chapter pairs *eligendum* with *fugiendum*. Rendered as printed, "to be followed" (§0 *sequi*). It is a
     word, not a polarity; crux only. ⟦s11⟧ *utrumque enim utrique similiter fugiendum eligendo* is kept word for word: "for each
     [is] likewise to be fled to each, to the one to be chosen".
230. **0033 ⟦p2⟧ ⟦s2⟧ (708D) *ergo si inductio quidem est, et ex inductione syllogismus per alteram extremitatem medio syllogizare*:**
     printed *si* in our scan (p359). The second printing (p350) also prints *si*, but omits *et* (`est, ex inductione`). The
     conditional has no finite apodosis, and the infinitive stands in its place. Rendered literally, with the object supplied in
     brackets: "through the other extremity to syllogize [the extremity] of the middle". Crux only.
231. **0033 ⟦p4⟧ ⟦s2⟧ (709B) *Oportet autem et medium tertio, et primum simili notius esse, inesse*:** "it is necessary that it be
     better known both that the middle [is in] the third, and that the first [is in] the similar". *notius esse* is taken as the
     predicate over both *inesse* clauses. ⟦s4⟧ *Thebanis pugnare* "to fight the Thebans" (a dative of hostility); ⟦s6⟧
     *Thebanis … non fuit utile* "was not useful to the Thebans".
232. **0034 ⟦p2⟧ ⟦s2⟧ (710A) *aut non in universalibus syllogismus*:** printed in the nominative in both printings (p360 at 600 dpi,
     one sort in the *-mus* broken; w2 p351 clean). The sense may want *syllogismis*. Rendered as printed, "or not in universals, the
     syllogism". Crux only.
233. **0034 ⟦p4⟧ ⟦s17⟧ (712A) *probabilissimum enim et maxime veram est*:** in our scan (p361, 600 dpi) the vowel is a worn, thin
     sort, not settled between *u* and *a*. The second printing (p352) prints *veram*, which agrees with nothing. Rendered "most true",
     which reads the same for either form. Crux only, as crux 114 (*manifestus*); no patch, because no printing on hand prints
     *verum* clean.
234. **Question marks:** 712A *signum ?* and *indicium ?*; 712C *sequuntur ?* and *non ?*. All four are printed in both printings
     and carried. The English adds none.
235. **0035 end (712C) *non erit unum unius signum*:** our scan sets no point (the work's last word, above the double rule). The
     second printing (p352) and the TEI both print *signum.* The English ends the sentence, as stint 10 did at 704A. ⟦s9⟧ *et non
     pluribus, sed; convertitur si autem non, non erit* is printed so in both printings, with the semicolon after *sed*. Rendered as
     pointed: "and not in more, but; it is converted; but if not, there will not be one sign of one". Both *non* are carried. 712C:
     our scan has *b omni. sed* (a worn comma or a point); the second printing has *omni, sed*, as the TEI. The comma is followed.
236. **0034 heads:** *De apagoge deductioneque* "On the apagoge and deduction"; *De instantia, quam enstasin dicunt* "On the instance,
     which they call enstasis"; *De eicote, hoc est consentaneo signo, indicio, et enthymemate* is rendered as pointed on the plate
     (p361, *consentaneo signo ,*): "On the eicos, that is, the consentaneous, the sign, the indication, and the enthymeme". *eicos* is
     italic in the text (§0). ⟦s4⟧ *ex eicotibus* keeps the printed case, *eicotibus*, by §0's rule. The nominative there would be
     *eicota*.
237. **New or confirmed terms in 0032–0035:**
     - *fallacia* "fallacy"; *fallere / falli* "to deceive / to be deceived"; *decipere / decipi / deceptus* "to beguile / to be
       beguiled / beguiled": kept apart.
     - *ignorantia / ignorare* "ignorance / to be ignorant of". *scire* "to know" (§0). *novisse* "to know", with no English
       distinction, because the argument never sets it against *scire*. *cognoscere* "to come to know", kept apart from both.
       *recognoscere* "to recognize".
     - *putare* "to think"; *existimare* "to esteem"; *arbitrari* "to judge"; *opinari* "to opine" (§0); *speculari* "to
       contemplate"; *conspicere* "to observe"; *pertractare* "to go through"; *perspicere* "to look" (crux 105).
     - *principaliter* "principally" (crux 105 *principalis*); *conjugatio* "conjugation" (§0); *reminiscentia* "reminiscence";
       *Meno* italic (book titles); *mula* "mule"; *sterilis* "sterile"; *in utero habere* "to have [young] in the womb".
     - *ingenitum / factum* "the ungenerated / what has been made"; *incorruptibile / corruptibile* "incorruptible / corruptible"
       (crux 121).
     - *amans; amor; diligere; amicitia* "lover; love; to cherish; friendship" (*diligere* kept apart from *amare*); *concedere* "to
       grant"; *convenire / conventio* "to come together / the coming together"; *concupiscentia* "desire"; *eligendus / fugiendus*
       (§0).
     - *longaevum* "long-lived"; *cholera* "bile"; *transcendere* "to go beyond"; *singularis* "singular" (§0); *individuum*
       "individual".
     - *fides / credere / credibilis* "belief / to believe / credible"; *confines* "neighbours"; *Athenienses, Thebani, Phocenses*
       "Athenians, Thebans, Phocians".
     - *docibilis* "teachable"; *justitia* "justice"; *quadrangulare, rectilineum, circulus* "quadrangular, rectilinear, circle";
       *lunares figurae* "lunular figures".
     - *instantia / instare* "instance / to instance" (§0); *postulare* "to postulate" (crux 208); *ferre* "to bring".
     - *consentaneus* "consentaneous"; *indicium* "indication" (§0); *parere* "to give birth"; *lac* "milk"; *pallor / pallidus*
       "pallor / pale"; *studiosus* "worthy" (§0); *liberalis* "liberal"; *ambitiosus* "ambitious"; *solubilis / insolubilis* "soluble
       / insoluble"; *ad rem* "to the matter".
     - *passio* "passion"; *transmutare* "to transmute" (crux 85); *compati* "to suffer together"; *fortitudo / fortis* "courage /
       courageous"; *communicativus* "communicative".
     - *summitates* "tips": kept apart from *extremitas* "extremity" and *extremum* "extreme" (§0), the logical terms in the same
       sentence (712C *priori extremitati*).
     - *colligere* "to collect" (§0).
238. **Negatives single, apposed or deliberate, every one kept, no `[cj:]`:**
     - 0032: ⟦s5⟧ *non possibile est opinari*; ⟦s6⟧ *huic non putat … rursum alicui non putare … sic ergo non contingit*; ⟦s9⟧ *in
       singulari autem non novit, quare non habebit*; ⟦s12⟧ *propria autem non scimus … verum non contrarie*; ⟦s13⟧ *non enim
       contraria …, nec quae est …*, *putare non inesse*, *non enim scit … qui non conspicit*; ⟦s14⟧ *nullum … scimus, nec si … scimus,
       nisi … sed non in eo* ("none … do we know, not even if …").
     - 0033: ⟦s2⟧ *a vero non inest b, neque a inerit c*; ⟦s3⟧ *ergo neque c*; ⟦s5⟧–⟦s7⟧ *et non simul*, *simul autem non insunt*,
       *alicui non inest*; ⟦s13⟧ *nunc autem non est*; ⟦s14⟧ *non concedere … non tale esse*; ⟦s15⟧ *aut non est omnino*; ⟦p4⟧ ⟦s6⟧
       *non fuit utile*; ⟦s8⟧ *neque ut totum …, neque ut pars* (apposed); ⟦s9⟧ *non copulabat … non ex omnibus*.
     - 0034: ⟦p1⟧ ⟦s4⟧ *prius non habentes*; ⟦s7⟧ *neque … neque … non dico … neque quando* (apposed); ⟦p2⟧ ⟦s2⟧ *aut omnino non
       contingit, aut non in universalibus*; ⟦s4⟧–⟦s9⟧ the instances *alicui non*, *omnino non est eadem*, *non una*, *non esse*;
       ⟦s10⟧ *si non unam*, *non eamdem*; ⟦s11⟧ *non fuit affirmare*; ⟦s12⟧ *si non concedant … non sequitur … non oportet*; ⟦s13⟧
       *non est*; ⟦p4⟧ ⟦s1⟧ *non idem est*; ⟦s2⟧ *vel non factum … vel non esse*; ⟦s7⟧ *non dicunt*; ⟦s14⟧ *non universalis, … nec ad
       rem syllogismus, non enim si … necesse est*; ⟦s15⟧ *nunquam*; ⟦s16⟧ *Non enim si …, necesse est*. In the two *non enim si …
       necesse est* sentences the English sets the negative on "necessary" ("for it is not necessary, if …, that …"). That is the
       Latin's own scope, and nothing is flipped.
     - 0035: ⟦s1⟧ *sed non earum*; ⟦s3⟧ *non totis*; ⟦s4⟧ *non solius*; ⟦s8⟧ *non toti … non totis … illud autem non … liberalis
       autem non*; ⟦s9⟧ *non convertitur … non pluribus … si autem non, non erit*.
239. **Printing differences, first printing construes, nothing changes:** 707A second printing *nisi et in universali* (first *ut*);
     707B *et e a* (first *c a*); 708D *per prædialectici* (first *prædictas*), *simplicitea* (*simpliciter*), *est, ex inductione*
     (*est, et ex*), *per alterum extremitatem* (*alteram*); 709A *e inesse* (crux 226). Listed in `7774-PENDING-TEI-PATCHES.md`
     (stint 11).

### Polarity read (0032–0035)

Every *non / nec / neque / nullus / nihil / nunquam* is carried and none is added (crux 238). Two `[cj:]`, neither of the §1
doubled-negative class:
- 708D *sibi cholera est* for *sine*. One letter turns the sentence's own term (*choleram non habere*) into its contrary. The grounds
  are the definition one sentence up.
- 709A *necesse est c inesse b*. A letter site against the chapter's stated conclusion (⟦s3⟧ *a inesse b*). The second printing's
  clean *e* is recorded, and so is the TEI's *c*, against our scan's unsettled sort.

Neither emends the Latin. Each flips only the English reading, and each was read on both printings. No doubled negative of the §1
class falls in these columns. Five word sites are cruces only: 706C *et*, 708B *sequendum*, 708D *ergo si*, 710A *syllogismus*, 712A
*veram*. No sense was flipped silently. **This completes the work: 0000–0035 translated, `verify-english 7774` passes.**

## Orchestrator, blind read 2026-12-04 (Opus, all 36 chunks, findings written before cruces opened)
9 sites, 3 of them ours; 2 new (661D, 697D).
- 661D (0010 p2 s12) NEW, Migne's: *a autem b quidem omni contingere* printed *omni* on both printings (orchestrator read p336 and w2 p327); the premise (661C *a b contingat nulli*) and the example (661D *animali autem nulli contingit*) need *nulli*. [cj:] added; English keeps "every".
- 697D (0028 p1 s7) NEW, OURS: letter roles inverted. Dative first, as 648C and 671A: *a omni inest c* = "*c* is in every *a*", which is first figure (the parenthesis) and agrees with s9 and s14. Fixed.
- 649D–650A (0005 s15) and 658C (0008 s21), OURS: crux 31's infinitive split put "no" inside the infinitive ("possible for *a* to be in no *b*" = the contingent negative), which then converts against 659B. Re-rendered with the dative outside: "possible to no *b* for *a* to be in it". 0005 s4 already reads "possible to no *c*" and stands.
- 664B (0011, crux 87), OURS (mild): supplied "that" now bracketed, "and not [that] it will be in".
- 659D (crux 73), Migne's: the reader agrees with the flag. As printed, *omni enim inest, si contingat* is false, and the close names the premise "not possible to every". [cj:] added (both printings were read by stint 3).
- 655B (crux 53), Migne's: the reductio contradicts the premise about *b*. Promoted from a crux to a [cj:] (both printings were read by stint 2).
- 661B (crux 79) and 694A (crux 185): no change (the second printing is clipped at 661B; 694A is a lost letter with no reversal).
- 681B (crux 137): our English stands as a rendering of the plate's colon. The reader would add a pointing [cj:]; NOT added, because pointing is the editor's, and the crux records both readings.
- 654A *uno* [cj: non], 669A, 671A, 687A, 695C: confirmed as they stand.
