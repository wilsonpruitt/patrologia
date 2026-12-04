# *Interpretatio Posteriorum analyticorum Aristotelis* (text 7773, work 2780; PL 64.711C–762B), cruces

This is Boethius's Latin translation of Aristotle's *Posterior Analytics*, in two books. Migne prints it among the logical works, with
the running heads *AN. MANL. SEV. BOETII* / *POSTERIORUM ANALYTICORUM ARISTOTELIS INTERPRETATIO.* The English translates Boethius's
Latin as Latin. Per the tier brief, no English Aristotle was read or followed, and nothing was "corrected" toward the Greek.

**Stint 1 (C4a, Opus, 2026-12-03).**
- Plate read of the whole work, pp. 361–386, every page, corners first. The read covered paragraph breaks, foot notes of every layer,
  Greek, and figures and tables.
- Two TEI patches.
- Chunked: 25 chunks, 22,465 words.
- Sentence anchors stamped once: 62 paragraph stamps, 765 sentences.
- Translated chunks **0000–0002** (cols 711C–720A, 3,190 Latin words, Lib. I capp. I–VI). They were collated word by word at the
  plate on pp. 361–365.

Later stints append below under their own headings and KEEP §0–§2.

**Apparatus fired in 0000–0002: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**

## Titles, bounds, layout (reported, NOT changed)

- **Plate title block (p361).** It sits under a double rule that closes the preceding work (the Prior Analytics, CAPUT XXVII–XXVIII, in
  the upper part of the page). It reads `POSTERIORUM ANALYTICORUM ARISTOTELIS / LIBRI DUO, / AN. MANL. SEV. BOETIO INTERPRETE. / LIBER
  PRIMUS.` Our TEI carries only `LIBER PRIMUS.` (→ `## BOOK ONE.`). The title block is not in our Latin and is not added. Wilson
  decides the site title and byline.
- **Start.** The work begins at 711C, left column, under the title. The TEI's first anchor `[0711C]` stands alone as `⟦p1⟧ ⟦s1⟧` before the
  CAPUT PRIMUM head; the text then runs from 711C (left column, lower part) to 712C (right column, lower part). Reproduced as is; not a
  lost band.
- **End.** The work ends at **762B**, p386, right column: *omne autem similiter se habet ad rem omnem.* A double rule follows. Below it,
  *AN. MANL. SEV. BOETII / INTRODUCTIO AD SYLLOGISMOS CATEGORICOS.* begins at 761C. That is C7 (7787), not ours. p386's top half
  (761A–B, 762A–B) is ours; its lower half is C7's.
- **LIBER SECUNDUS.** It begins mid-p377 at 744B, after Lib. I ends. Chunk 0015 carries both. The TEI order `0743C … 0744B` is the
  plate's two-column order, not a fault.
- **Paragraphs.** The plate's paragraphs are exactly the TEI's:
  - the chapter openings of both books;
  - five breaks inside chapters, all already in the TEI: 714B *Dico autem ad nos*, 715B *Ponentes autem non*, 721A *Quoniam autem
    manifestum*, 736C *Amplius, si universale*, 738A *Amplius, si magis*.

  Every column of pp. 361–386 was checked by eye and by a line-geometry scan. The scan misses a break after a full line, so the eye
  check governs. p365's left column scans as all-indented because of page skew; there is no break there. No paragraph patch was
  written. Largest printed paragraph: 1,153 words (chunk 0021). None is over 1,600.
- **Foot notes: CHECKED ZERO** on all 26 pages, every layer (numbers, letters, asterisks, marks).
  - The only foot matter is signatures: p362 `PATROL. LXIV.` / `23`; p378 `PATROL. LXIV.` / `24`.
  - Specks at 715A (*est'*), over 714A *indemonstrabilibus*, at p370 before *CAPUT XV*, and at p377 *ethicae'* are not keys. Nothing
    stands at the foot of those pages.
- **Migne's inline brackets (Pattern 19, his own apparatus, no marker of ours).** All three are in the TEI and on the plate:
  - 717C *et namque [inest enim]*;
  - 721D *quod [F. quoad] autem principia*;
  - 722A *quidem [an. quaedam?]*.
- **Greek: none** printed in Greek type on any page, and none in the TEI (no `<foreign>`). Greek words appear in Latin letters: see §1.
- **Figures / tables: none** on any page. p377's short right-column lines are chapter ends. The letter schemes (*sit a in b*) are text.

## §0. GLOSSARY (whole work; read ahead in all twenty-five chunks; later stints keep these renderings)

These renderings adopt `7784/cruces.md` (C1), `7772/cruces.md` (C2, the closest: Boethius's Aristotle) and `7781/cruces.md` (C3). The
third column names any new or split rendering.

| Latin | English | note |
|---|---|---|
| *scientia; scire; sciens; scibilis* | knowledge; to know; knowing / one who knows; knowable | 7772. Where *scientiae* is plural and names bodies of learning (711C *mathematicae scientiae*; later *arithmetica, geometria, harmonica, perspectiva, astrologia*), "sciences". The singular is always "knowledge" |
| *nescire* | not to know | the negation is carried |
| *cognoscere; cognitio; cognoscibilis* | to come to know; cognition; cognizable | kept apart from *scire*. *praecognoscere* "to foreknow"; *praecognita* "things foreknown" |
| *nosse / novi* | to be aware (of) | kept apart from *scire* and *cognoscere*: 713C *quem tu nosti numerum* "the number which thou art aware of"; 718C *non novit* "he is not aware" |
| *notus; notior / notius; notitia* | known; better known; notice | 7781 *notius* |
| *disciplina* | discipline | 7772 |
| *doctrina; docere* | teaching; to teach | |
| *ars* | art | 7772 |
| *demonstratio; demonstrare; demonstrativus; demonstrabilis / indemonstrabilis* | demonstration; to demonstrate; demonstrative; demonstrable / indemonstrable | 7772/7781 |
| *monstrare* | to exhibit | 84 uses. Kept apart from *ostendere* "to show" (7772) and from *demonstrare* |
| *ostendere; ostensivus* | to show; ostensive | 7772 |
| *syllogismus; syllogizare; syllogisticus* | syllogism; to syllogize; syllogistic | 7772 |
| *conclusio* | conclusion | 7772 |
| *principium* | principle; beginning | split by sense (7772). In this work almost always "principle" |
| *medium* | middle | the middle term. *per medium* "through a middle" |
| *immediatus; mediatus* | immediate; mediate | |
| *terminus* | term (logic); boundary (geometry) | split by sense, as 7764. 718D *sed non figura aut termino* "not figure or boundary" (Aristotle's limit of a figure) |
| *extremum* | extreme | the major/minor term |
| *propositio; enuntiatio; contradictio; affirmatio / negatio* | proposition; enunciation; contradiction; affirmation / negation | 7772/7781 |
| *dignitas* | axiom | 714C. The technical *dignitas* (the principle anyone who is to learn must hold). "Dignity" would mislead in English. New to the tier (no sibling renders it) |
| *positio; ponere* | position; to posit | |
| *suppositio; supponere* | supposition; to suppose | |
| *petitio* | postulate | the third kind of principle in Lib. I (Aristotle's *aitēma*). Kept apart from 7772's *quod in principio petere* "to ask for that which is in the beginning", which keeps 7772's rendering wherever that formula occurs here |
| *definitio; definire; definiens* | definition; to define; one defining | 7784 |
| *per se* | per se | 7784 |
| *secundum accidens; accidens; accidere* | according to accident; accident; to befall | 7784/7772 |
| *secundum quod (ipsum est)* | according as (it itself is) | |
| *de omni* | of every | |
| *universale; universaliter; primum universale* | universal; universally; the first universal | |
| *singulare* | singular | 7781 |
| *quod quid est* | what it is | |
| *quod quid erat esse* | what it was to be | 16 uses, from Lib. I cap. XXII on |
| *propter quid; propter quod* | the wherefore | 7772 (*propter quod/quid* "the wherefore") |
| *quia (est)* | the that | the pair "the that / the wherefore". *quoniam* in the same role (719D *sive quoniam sciat*) "that it is" |
| *causa* | cause | |
| *inesse; insunt; inest* | to be in | 7781. Hence "are in in what it is" where the Latin has *insunt in eo quod quid est* |
| *praedicare; praedicari; praedicatum; praedicamentum* | to predicate; to be predicated; predicate; category | 7772/7781 |
| *praedicativus; privativus* | predicative; privative | 7781 *praedicativus* |
| *ad impossibile (deductio)* | to the impossible | |
| *subjectum* | subject | |
| *genus; species; differentia; proprium; accidens* | genus; species; difference; property; accident | 7784 |
| *figura* | figure | the syllogistic figures and the geometric |
| *opinio; opinari; opinabilis* | opinion; to opine; opinable | 7772 |
| *credere; credibilis* | to believe; credible | kept apart from *fides* "assurance" (7772) |
| *intellectus; intelligere; intelligentia* | understanding; to understand; intelligence | 7780/7785 |
| *solertia* | shrewdness | Lib. I cap. XXXIV |
| *inductio; inducere* | induction; to induce | |
| *sensus; sentire; sensibilis* | sense; to sense; sensible | |
| *memoria; experimentum* | memory; experience | Lib. II cap. XVIII (762A) |
| *habitus* | habit | 7784 |
| *potentia* | potency | |
| *ratio* | account (the defining or explanatory speech); reason (elsewhere) | split by sense as 7781: 716D *in ratione dicenti quid est* "in the account saying what it is"; 719B *habens rationem propter quid* "having the account of the wherefore" |
| *oratio* | speech | 7772 |
| *probabilis* | probable | 7772 |
| *dialecticus; logice; analytice* | dialectical; logically; analytically | |
| *sophisticus; sophista* | sophistical; sophist | 7772 |
| *deceptio; allucinatio* | deception; being misled | 7772 *allucinatorius* "misleading" |
| *ignorantia* | ignorance | |
| *interrogare; interrogatio* | to question; question | 7772 |
| *instantia* | instance | 7772 |
| *quaerere; quaestio* | to seek; question (the thing sought) | |
| *contingere; contingens* | to be possible / to happen (by sense); contingent | *non est contingere* "it is not possible" |
| *est* + infinitive | "it is possible" | 7772 |
| *analogia; analogum; aequivocus* | analogy; analogous; equivocal | |
| *anatome* | *anatomen* kept italic, as printed (cap. XVI head) | Greek in Latin letters |
| Greek in Latin letters | kept italic in the printed form (case adjusted only where English syntax needs the nominative) | *epistemonicon* (714A), *symeter* (714A), *isopleurum / isopleuron* (716D, 718B–C), *scalenon* (718B), *tetragonismon* (721B), *arithmon* (724B), *anatomen*. *isosceles* is naturalized English and takes no italic |

## §1. CONVENTIONS

- **Translated as Latin.** As 7772 §1. The English renders Boethius's word order and syntax closely, including where his Latin
  calques the Greek and reads harshly (713B s9, 714C s10, 715A s24). Where the Latin itself does not construe, a crux says so.
- **Letters** of the term schemes (*a, b, c*) are italic, as printed.
- **Greek:** none printed in Greek type. Greek words in Latin letters stay italic (§0).
- **Migne's inline brackets** are translated inside the same square brackets at the same point: 717C *[inest enim]* "[for it is in]".
  Later stints do the same for 721D *[F. quoad]* and 722A *[an. quaedam?]*: Migne's own conjectures, no marker of ours.
- **Heads:** `## BOOK ONE.` / `## BOOK TWO.`; `## CHAPTER ONE.` (*CAPUT PRIMUM*), `## CHAPTER II.` … The italic subtitle is translated
  on the same line, as 7772.
- **Sentence anchors: ONE stamp per Latin stamp.** Where a sentence runs across a column marker, the id is not repeated (orchestrator's
  instruction, which overrides 7772 §1's repeat practice). Where the segmenter ran two Latin sentences together across an anchor,
  the English keeps them under the one id: 0000 ⟦p3⟧ ⟦s10⟧ (714B *Causas quoque*) and 0001 ⟦p2⟧ ⟦s6⟧ (715D *Circulo autem*).
- **Second person:** singular address takes *thou* (Pattern 17), as 7772 §1: 713C *nunquid scivisti* "didst thou know"; *quem tu
  nosti numerum* "the number which thou art aware of".
- **Negation (7a):** every *non / nec / neque / nisi / nullus / nihil / nondum / nequaquam / ne … quidem* carried; see §2 polarity read.

## §2. TEI patches and stint-1 cruces

### TEI patches (`data/tei-patches/7773.json`; applied at chunking; `patch-audit` OK, both unique and in their declared columns)

Second printing (`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`): **page = (column − 7)/2** at these columns. Corners were read on
p352 (711/712), p353 (713/…) and p355 (…/718). It has different type from our scan.

1. **713A** TEI *alia numque quia sunt* → **namque**. Our scan p362 is clean, and the second printing p353 is clean. Digitization fault.
2. **718C** TEI *aut secundum quod est isosceles ipsit* → **insit**. Our scan p364 at 300 and 600 dpi shows heavy ink but no descender.
   The second printing p355 is clean. *remotis insit primum* follows two lines below. Digitization fault.

No E11 site (no printing difference that bears on the text) in 711C–720A.

### Observed at the plate, no change

- 718B *monstrari, sed* and 719B *syllogismum, manifestum*: a comma with an ink spur that looks like a semicolon (600-dpi zoom at 718B).
  The TEI comma is kept.
- 713C *quod dualitas fit*: printed *fit*, both printings. Rendered "comes to be" (crux 2).

### Cruces, chunks 0000–0002

1. **0000 ⟦p2⟧ ⟦s3⟧ (713A) *per id (quod manifestum est) singulare*:** construed as printed: "through that (which is manifest) singular".
   The parenthesis is kept where Migne sets it.
2. **0000 ⟦p2⟧ ⟦s11⟧ (713C) *sed quam sciunt quod dualitas fit*:** *fit* is printed on both printings and is not patched. Rendered "the one
   which they know comes to be a duality".
3. **0000 ⟦p2⟧ ⟦s9⟧ (713B) *modo autem alio, non quod enim nescivit si est simpliciter, hoc quodam modo scivit*:** the *non* is taken with
   *modo alio* ("but in another manner, not"), with the plate's comma. The rest is close to the words.
4. **0000 ⟦p3⟧ ⟦s2⟧ (713D) *et namque non scientes, et scientes quidem opinantur … scientes autem etiam, habent scientiam*:** the clause
   has no second verb for the first pair. Rendered word for word with the plate's commas.
5. **0000 ⟦p3⟧ ⟦s5⟧ (713D) *Dicimus autem scire, et per demonstrationem intelligere*:** "And we say to know, and through demonstration to
   understand". The comma is kept. The sense is "we also speak of knowing through demonstration".
6. **0000 ⟦p4⟧ ⟦s10⟧ (714C) *Demonstrativa autem determinatae alterum quoniam verum est*:** *determinatae* has no noun. Rendered "the one of
   a determined pair". The pair is the two parts of the contradiction in ⟦s8⟧–⟦s9⟧.
7. **0000 ⟦p4⟧ ⟦s16⟧ (714C) *dignitatem*:** "an axiom". See §0.
8. **0000 ⟦p4⟧ ⟦s23⟧ (714D) *Semper enim propter quod unumquodque est, illud est*:** no *magis* in the first member, both printings.
   Rendered "that is", as printed. *magis* comes in the second member (*illud magis amicum est*).
9. **0000 ⟦p4⟧ ⟦s24⟧ (715A) *accidet autem hoc nisi aliquis praecognoverit propter demonstrationem credentium*:** the genitive *credentium*
   has no clear governor. Rendered "of those believing".
10. **0001 ⟦p2⟧ ⟦s8⟧ (715D) *An non simpliciter altera demonstratio fit ex nobis notioribus?*** The *non* is taken with *simpliciter*.
11. **0001 ⟦p2⟧ ⟦s11⟧ (716A) *Cum enim sit a, sit ex necessitate b*:** the second *sit* is taken as jussive, "let *b* be of necessity". It
    could equally be the indicative sense "*b* is of necessity". The term scheme is the same either way.
12. **0001 ⟦p2⟧ ⟦s17⟧ (716B):** the *si quidem igitur* clause has no apodosis as printed. It is rendered as an unfinished conditional,
    not completed. *in iis qui de syllogismo sunt* is masculine, "in those which are about the syllogism" (the books understood).
13. **0001 ⟦p2⟧ ⟦s18⟧ (716B) *aut non de acceptis quae autem non mutuo praedicantur*:** no comma on the plate between the clauses, and
    none is added.
14. **0001 ⟦p4⟧ ⟦s6⟧ (716D) *unicuique per se esse dico*:** word order kept: "to each I call these per se [0717A] to be". The anchor
    falls inside the infinitive phrase as printed.
15. **0001 ⟦p4⟧ ⟦s16⟧ (717C) *et namque [inest enim]*:** Migne's bracket, rendered "[for it is in]" in place (§1).
16. **0001 ⟦p4⟧ ⟦s17⟧ (717C) *sed isosceles habet quidem quodlibet duobus rectis aequales*:** *quodlibet* is taken with *isosceles* ("the
    isosceles, any one"). "angles" is supplied for *aequales*, which has no noun. Likewise in *non habet autem duobus rectis
    aequales*.
17. **0002 head (CAPUT V) *allucinatio*:** "being misled", after 7772's *allucinatorius* "misleading".
18. **0002 ⟦p1⟧ ⟦s2⟧ (718A) *quod recte non intercidant*:** *recte* is the plural adjective (straight lines), not the adverb. Rendered
    "that straight lines do not cut across".
19. **0002 ⟦p1⟧ ⟦s5⟧ (718A) *Et proportionale quod communicabiliter est*:** "communicably", close to the word (alternation of
    proportionals). The sentence has no main verb as printed.
20. **0002 ⟦p1⟧ ⟦s7⟧ (718B) *Propter hoc nec si aliquis monstret …, nondum cognovit*:** *nec* + *nondum* are one negation in sense.
    Rendered "not even if … has he yet come to know", which carries both: *nec* as "not even", *nondum* as "yet" under it.
21. **0002 ⟦p1⟧ ⟦s9⟧ (718C–D) *sed non figura aut termino*:** *terminus* is the boundary of a figure here: "boundary". See §0.
22. **0002 ⟦p2⟧ ⟦s4⟧ (719A) *sed aut demonstrantem*:** *aut* stands without a partner. Rendered "but either for one demonstrating", as
    printed.
23. **0002 ⟦p2⟧ ⟦s11⟧ (719C) *sit et verum ex non veris*:** "be it also the true from things not true". *sit* is taken as concessive
    jussive.
24. **0002 ⟦p2⟧ ⟦s14⟧ (719D) *sive quoniam sciat per media*:** "whether he knows that it is through middles". *quoniam* is the "that",
    paired with *propter quid*.

### Polarity read (7a), chunks 0000–0002

The negators were counted per stamp (Latin) against the English. Every mismatch was read by eye; all are construction, not loss:

- 0000 ⟦p4⟧ ⟦s24⟧: *neque … neque* → "either … or" under "not".
- 0001 ⟦p1⟧ ⟦s2⟧: *neutrum neque … neque* → "neither … either … or".
- 0001 ⟦p2⟧ ⟦s13⟧: *nihil aliud nisi* → "nothing else than".
- 0001 ⟦p2⟧ ⟦s14⟧: *neque … nisi* → "neither … except".
- 0002 ⟦p1⟧ ⟦s7⟧: *nec … nondum … nisi* → "not even … yet … except" (crux 20).
- 0002 ⟦p2⟧ ⟦s1⟧, ⟦s4⟧: *non potest* → "cannot".

No negation was dropped or added.

### Clean sentences

Every stamp in 0000–0002 not named in a crux above construed as printed without a choice worth recording.

### Chunk table (real run; C# heads per chunk)

| chunk | words | cols | contents |
|---|---|---|---|
| 0000 | 1021 | 0711C–0715B | LIBER PRIMUS, capp. I–II |
| 0001 | 1179 | 0715C–0717D | capp. III–IV |
| 0002 | 990 | 0718A–0720A | capp. V–VI |
| 0003 | 790 | 0720B–0721D | cap. VII |
| 0004 | 839 | 0722A–0723D | cap. VIII |
| 0005 | 609 | 0724A–0725A | cap. IX |
| 0006 | 1185 | 0725B–0727C | capp. X–XI |
| 0007 | 767 | 0727D–0728D | cap. XII |
| 0008 | 718 | 0729A–0730B | capp. XIII–XIV |
| 0009 | 1105 | 0730C–0732C | capp. XV–XVII |
| 0010 | 1160 | 0732D–0735A | cap. XVIII |
| 0011 | 509 | 0735B–0736A | cap. XIX |
| 0012 | 996 | 0736B–0738C | cap. XX |
| 0013 | 1023 | 0738C–0740C | capp. XXI–XXIII |
| 0014 | 795 | 0740D–0742C | capp. XXIV–XXV |
| 0015 | 1186 | 0742D–0745B | capp. XXVI–XXVII; LIBER SECUNDUS capp. I–II |
| 0016 | 935 | 0745C–0747B | Lib. II capp. III–IV |
| 0017 | 1166 | 0747C–0749D | capp. V–VIII |
| 0018 | 841 | 0750A–0751C | capp. IX–X |
| 0019 | 805 | 0751D–0753B | cap. XI |
| 0020 | 756 | 0753C–0754D | capp. XII–XIII |
| 0021 | 1161 | 0755A–0757B | cap. XIV |
| 0022 | 433 | 0757C–0758B | capp. XV–XVI |
| 0023 | 1034 | 0758C–0760B | cap. XVII |
| 0024 | 509 | 0760C–0762B | cap. XVIII |

Total 22,465 words. Stint 1 = 0000–0002 (3,190 words).
