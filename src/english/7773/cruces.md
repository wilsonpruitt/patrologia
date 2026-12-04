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

## Stint 2 (chunks 0003–0006)

**Stint 2 (C4b, Opus, 2026-12-03).** Translated chunks **0003–0006** (cols 720A–727C, 3,423 Latin words, Lib. I capp. VII–XI). §0–§2
above are kept unchanged. Collated word by word at the plate on our scan pp. 365 (from 720A *Quoniam autem*), 366, 367, 368 and 369 (to 727C
*quo modo diximus.*; the rest of p369, CAPUT XII on, is chunk 0007). Corners read first on every page: 719/720, 721/722, 723/724, 725/726,
727/728. The right-hand corner digit of p366 and p368 is blotted; the second printing's p357 (722) and p359 (725/726) confirm them. Second
printing (`pl064-w2`, page = (col − 7)/2, as §2) consulted at each site below: p356 (corners 719/720), p357 (right corner 722; its left
margin is clipped), p359 (corners 725/726).

**Apparatus fired in 0003–0006: 2 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).** No TEI patch
is pending: at every site the TEI is the plate. No `7773-PENDING-TEI-PATCHES.md` was written. No E11 site, because at every place where the
two printings differ, our scan (= TEI) construes.

### Glossary additions (stint 2; adopted from siblings where they exist)

| Latin | English | note |
|---|---|---|
| *passio* | affection | 7772 §0 (1037A). 720B, 721C, 722B–C |
| *convenire* | to fit | 7781 |
| *instare* | to bring an instance | 7772. 722C |
| *recipere* | to accept | 722B–C, 724C. Kept apart from *accipere* "to take" |
| *speculari; speculativus* | to contemplate; contemplative | 722B, 726A, 726D |
| *scientificus; scientialis* | scientific; sciential | 720A; 723D (*interrogationes scientiales*). Kept apart |
| *congeneus* | congeneric | 721B, 721D |
| *signum* (geometry) | point | 722B *geometria autem signa et lineas*. Boethius's geometric term for a point; "signs" would mislead. Elsewhere (720A *per signa syllogismi*) "signs" |
| *perspectiva; perspectivus* | perspective (the science); the perspectivist | 720C, 721D, 726B–D. Literal, not "optics" |
| *harmonica; machinativa; stereometria; astrologia* | harmonics; mechanics; stereometry; astrology | 721C–D, 726B. *astrologia* kept literal (§0 lists it among the sciences) |
| *apparentia* | the appearances | 726B |
| *coordinatio; commutari* | co-ordination; to be interchanged | 727B |
| *indivisibiliter* | indivisibly | 727A–C |
| *demere; auferre* | to take away; to take from | 722A, 722C, 723C |

### Observed at the plate, no change

- **721A *quod hoc quidem erit*:** our scan p366 prints `quo!` (a d with a broken bowl, 600-dpi zoom). The TEI's *quod* is what the broken
  sort carries. The second printing p357 clips the left margin at that line. Not a reading; nothing fired.
- **723A *falsa … quidam*:** printed `talsa … quioam`, worn type, on our scan p367. The TEI's readings are what the type carries.
- **CAPUT IX head *interrogationes*:** the initial i is lost from the italic on p367; the TEI's form is kept.
- **Printing differences where our scan (= TEI) construes, so nothing changes:** 720C *perspectiva* (second printing p356 *perspectivo*);
  722A *alia vero communia* (p357 *communis*); 722A *arithmeticae* (p357 *aritmeticae*); 722B *recipiunt esse, et hoc esse* (p357
  *recipiunt, esse et hoc esse*); 722B *unaquaeque* (p357 *unaquaque*).
- **Migne's inline brackets, per §1:** 721D *quod [F. quoad]* → "that [perhaps: as regards]"; 722A *quidem [an. quaedam?]* → "indeed [or
  certain ones?]". The column anchor [0722A] stands inside the second bracket, where the plate's band A falls (p366, right column, first line
  *quaedam?]*), and the English keeps it there. Pattern 19: no marker of ours.

### Cruces, chunks 0003–0006

1. **0003 ⟦p1⟧ ⟦s11⟧ (720C) *consonantia ad aritmethicam*: `[sic: *aritmethicam*]`.** Both printings print *aritmethicam*: our scan p365
   right column, C band, and the second printing p356, C band. Neither prints *arithmeticam*, though the same column
   prints *arithmeticam* at 720B and *arithmeticae* at 720B–C. The form occurs nowhere else in the PL TEI (one hit in 5,276 files: this
   one), so it is not an attested spelling (Pattern 9) but a form unique to this plate. Carried untranslated under Pattern 7. Read as
   "arithmetic".
2. **0004 ⟦p1⟧ ⟦s2⟧ (722A) *esse tem unitatem accipere*: `[sic: *tem*]`.** Both printings print *esse* at a line end and *tem* at the
   start of the next line, with no hyphen: our scan p366 right column, lines 2–3; second printing p357 right column, lines 3–4 (a different
   setting, same words). *tem* is the second half of *autem* with the *au-* lost; "and to take being for the unit" reads the clause as
   *esse autem unitatem accipere*. Carried untranslated under Pattern 7. Not a hyphenation fault of ours: the plate itself sets the fragment.
3. **0003 ⟦p1⟧ ⟦s3⟧ (720A–B) *hoc enim per se, non per se sciet*:** rendered "for he will know this, which is per se, not per se".
4. **0003 ⟦p1⟧ ⟦s11⟧ (720C) *quod duo cubi sit unus cubus*:** *sit* agrees with the predicate *unus cubus*. This is Latin agreement, not a
   defect; "that two cubes are one cube". *sed aut quaecunque* is kept as "but either whatever things", as stint 1's crux 22.
5. **0003 ⟦p1⟧ ⟦s13⟧ (720D–721A) *hoc quidem erit; hoc autem non erit ex quibus est*:** "this one indeed will be, but that one will not
   be, of those from which it is". The plate's semicolons are kept as the English's commas within the clause.
6. **0003 ⟦p1⟧ ⟦s15⟧ (721A) *demonstrationes et scientiae*:** plural, rendered "sciences" by §0's rule. *lunae defectus* "the eclipse of
   the moon".
7. **0003 ⟦p2⟧ ⟦s1⟧ (721A–B):** the *Quoniam* clause has no apodosis as printed, like stint 1's crux 12. *sed aut ex unoquoque
   principiorum* "but either from each of the principles"; *non autem est scire hoc* "but it is not possible to know this".
8. **0003 ⟦p2⟧ ⟦s3⟧ (721B) *non enim convenit demonstratio et in aliud genus*:** rendered as printed, "for the demonstration does not fit
   into another genus too". The sense wanted is counterfactual ("otherwise it would not fit"); the plate's indicative is kept.
9. **0003 ⟦p2⟧ ⟦s9⟧ (721C) *cum non ex causatis sciat causis*:** "when he knows from causes not caused".
10. **0003 ⟦p2⟧ ⟦s11⟧ (721D) *et primis scire*:** "to be knowing". The infinitive hangs on *opinamur*.
11. **0004 head (CAPUT VIII) *vagis … addictis*:** "wandering … appropriated", close to the words.
12. **0004 ⟦p1⟧ ⟦s10⟧ (722B) *demonstrant per communia, et ex iisque demonstrantur*:** printed thus on both printings (p366, p357). *iisque*
    is *iis* + *-que*, doubling the *et*. Rendered "and from these too they are demonstrated". *inflecti* "to be deflected", *concurrere*
    "to meet".
13. **0004 ⟦p1⟧ ⟦s13⟧ (722C) *passiones non est recipere … sicut neque communia non recipit*:** carried as printed, two negations in the
    second member: "it is not possible to accept what the affections signify, … just as neither does it not accept, for the common things,
    what they signify". The sense wanted is "need not accept"; the plate's *non … neque … non* is kept (7a).
14. **0004 ⟦p1⟧ ⟦s16⟧ (722C–D):** the segmenter ran two Latin sentences together across [0722D] (*Semper enim … non semper.* and
    *Quaecunque ergo …*). The English keeps both under the one id, per §1. *si vero neque unius opinionis* "when there is not even a single
    opinion"; *idem petit* "he postulates the same thing".
15. **0004 ⟦p1⟧ ⟦s19⟧ (722D) *sed quibuscunque existentibus in eo quod illa sunt, fit conclusio*:** "but those are, which existing, the
    conclusion comes about in that they are". The clause has no main subject as printed.
16. **0004 ⟦p1⟧ ⟦s20⟧ (723A) *dicentes quod oportet non falso ut geometram*:** no verb for *falso*. Rendered "saying that one ought not
    with the false, as the geometer", as printed.
17. **0004 ⟦p1⟧ ⟦s26⟧ (723B):** a dense run, kept to the words and the plate's commas. *neque una recipit demonstratio* "no demonstration
    accepts"; *sed aut si* "but either if" (stint 1's crux 22); *medium autem nihil differt esse, et non est accipere* "it makes no
    difference that the middle is, and is not, to take".
18. **0004 ⟦p1⟧ ⟦s28⟧ (723B) *quare neque si … ad conclusionem nihil differt*:** both negations carried: "wherefore not even if the middle
    both is the same and is not the same: to the conclusion it makes no difference".
19. **0004 ⟦p1⟧ ⟦s29⟧ (723B–C) *quae [0723C] est ad impossibile demonstratio*:** the English puts the anchor after "which", as the plate
    sets it between *quae* and *est*.
20. **0004 ⟦p1⟧ ⟦s32⟧ (723D) *propter id quod oppositorum esse non monstrat idem*:** "on account of the fact that he does not exhibit the
    same thing from opposites being", close to the words.
21. **0005 head (CAPUT IX) *proprietas, accommodatasque esse interrogationes*:** "the property of each discipline, and that the questions
    are accommodated". Nothing supplied.
22. **0005 ⟦p1⟧ ⟦s3⟧ (724A) *secundum quod est geometria*:** printed *geometria*, not *geometra*. Rendered "according as it is geometry".
23. **0005 ⟦p1⟧ ⟦s5⟧ (724A) *si vere non, non bene*:** printed *vere* (our scan p367); it construes. "if truly not, not well". *sed aut
    secundum accidens* "but either according to accident" (stint 1's crux 22).
24. **0005 ⟦p1⟧ ⟦s8⟧ (724B) *qualis geometrica est?*:** the question is construed as printed: "of what sort the geometrical is?".
25. **0005 ⟦p1⟧ ⟦s10⟧ (724B) *arithmon*:** kept italic, in Latin letters (§0). *in doctrinis* (⟦s11⟧) "in the teachings" (§0 *doctrina*).
26. **0005 ⟦p1⟧ ⟦s13⟧ (724C) *carmina*:** "songs".
27. **0005 ⟦p1⟧ ⟦s15⟧ (724C–D) *non syllogistice [0724D] dicere*:** the anchor falls between the adverb and the verb on the plate. The
    English keeps it there: "some, not syllogistically, [0724D] speak". *analogia* "analogy" (§0).
28. **0005 ⟦p1⟧ ⟦s23⟧ (725A):** the term scheme is rendered as printed. *in quo c* has no term of its own, and nothing is supplied.
    *quantus* "of some size", as ⟦s22⟧.
29. **0006 ⟦p1⟧ ⟦s1⟧ (725A) *Sed quia differt, et propter quid scire*:** "But the that differs, and to know the wherefore". The pair is
    construed as printed.
30. **0006 ⟦p1⟧ ⟦s7⟧ (725C) *est igitur b in c, quod est non scintillare, quare et in c*:** printed thus on both printings (our scan p368;
    second printing p359). The scheme reads oddly against ⟦s4⟧–⟦s5⟧ (one expects *a* in *b*). It is rendered as printed, with nothing
    corrected.
31. **0006 ⟦p1⟧ ⟦s11⟧ (725D):** construed with the plate's commas: "the that is exhibited, but also the wherefore, not further in those in
    which the middle is placed outside".
32. **0006 ⟦p1⟧ ⟦s12⟧ (725D) *Ut propter quid non respirat paries, quia non est animal*:** printed as a statement, not a question. Rendered
    "As, the wherefore a wall does not breathe, because it is not an animal", with no question mark.
33. **0006 ⟦p1⟧ ⟦s16⟧ (726A) *quare neque b in c nullo est*:** both negations carried: "wherefore neither is *b* in no *c*". The sense is
    "*b* is in no *c*"; the plate's *neque … nullo* is kept (7a).
34. **0006 ⟦p1⟧ ⟦s17⟧ (726A) *Anarcharsidis*:** the name is kept in the printed form, "Anarcharsis's", not normalized. *sibilatores*
    "pipers". *secundum excellentiam dictis* "to things said according to excess".
35. **0006 ⟦p1⟧ ⟦s25⟧ (726B–C) *si enim de aliquo subjecto geometrica sunt, sed non sunt secundum quod geometrica sunt*:** the *sed* after the
    protasis is kept: "for if geometrical things are about some subject, but they are not according as they are geometrical".
36. **0006 head (CAPUT XI) *maximae scientiae*:** "to the greatest knowledge".
37. **0006 ⟦p2⟧ ⟦s6⟧ (727A) *sic enim non erit secundum aliud esse*:** "for thus it will not be according to another to be".
38. **0006 ⟦p2⟧ ⟦s9⟧ (727A) *ut in b, d enim in omni b est, in a autem nullo, d*:** printed thus (our scan p369). Rendered as printed.
39. **0006 ⟦p2⟧ ⟦s11⟧ (727B) *si enim nihil eorum … de nullo praedicatur*:** both negations carried: "if nothing of those … is predicated
    of none of those".
40. **0006 ⟦p2⟧ ⟦s12⟧ (727B) *Si vero neutrum sit in toto aliquo nullo*:** both negations carried: "if neither is in some whole, in none".

### Polarity read (7a), chunks 0003–0006

The negators were counted per stamp (Latin) against the English, by script, then read by eye. Before release three mismatches were found,
and all three were fixed in the English: 0004 ⟦s16⟧ and ⟦s17⟧ *non demonstrans* had become "without demonstrating", and 0004 ⟦s28⟧
had lost *nihil*. The one remaining count difference is construction:

- 0005 ⟦p1⟧ ⟦s7⟧ *nonne sunt et non geometricae?* → "are there not also non-geometrical ones?" (*nonne* is not counted by the script).

The double negations kept as printed are cruces 13, 18, 33, 39 and 40. No negation was dropped or added.

### Clean sentences

Every stamp in 0003–0006 not named in a crux above construed as printed without a choice worth recording.

## Stint 3 (chunks 0007–0010)

**Stint 3 (C4c, Opus, 2026-12-03).** Translated chunks **0007–0010** (cols 727C–735A, 3,750 Latin words, Lib. I capp. XII–XVIII). §0–§2
and stint 2 are kept unchanged. Collated word by word at the plate on our scan pp. 369 (from 727C *Ignorantia autem*, CAPUT XII), 370, 371,
372 and 373 (to 735A *analytice vero nunc.*; the rest of p373, CAPUT XIX on, is chunk 0011). Corners read first on every page: 727/728,
729 (blotted)/730, 731/732, 733/734 (734 blotted), 735/736. p370's blotted 729 is fixed by the sequence and by the second printing's p361,
which sets the same page top (*CAPUT XIII* / *A tia autem*); p372's blotted 734 is confirmed by the second printing's p363 (right corner
734). p372's running head misprints *ORISTOTELIS* (head only, not text). Second printing (`pl064-w2`, page = (col − 7)/2, as §2)
consulted at each site below: p361 (left margin clipped), p362 (corner 731), p363 (corner 734).

**Apparatus fired in 0007–0010: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).** No text
patch is pending: at every site the TEI is the plate. One anchor-position observation is filed in `data/briefs/7773-PENDING-TEI-PATCHES.md`
(730D). No E11 site: at every place where the two printings differ, our scan (= TEI) construes. No foot notes, no Greek type, no figures,
no paragraph break the TEI lacks on pp. 369–373 (734A *Haec autem omnia* opens the right column flush, no indent; the TEI runs it on
inside 0010 ⟦s18⟧, which is the plate).

### Glossary additions (stint 3)

| Latin | English | note |
|---|---|---|
| *imperitia* | unskilfulness | heads of capp. XII–XIII |
| *deceptio; deceptivus; decipere* | deception; deceptive; to deceive | §0 *deceptio* |
| *dispositio* | disposition | 727C |
| *indivisio* | indivision | 728D *in indivisionibus*. Kept beside §0's *indivisibiliter* "indivisibly" |
| *e contrario; e converso* | contrariwise; conversely | 727D, 729A; 728C, 729A |
| *transponere* | to transpose | 728D |
| *ordinatio* | ordering | 729D. Kept apart from stint 2's *coordinatio* "co-ordination" (729A) |
| *stare; statur* | to stand / to come to a stand; a stand is made | capp. XV–XVIII |
| *ire; abire; abitio* | to go; to go off; going-off | *in infinitum* "to infinity" |
| *sursum; deorsum* | upward; downward | *in superius / in inferius* (735A) "above / below" |
| *spatium* | interval | 732A, 735A |
| *via* | way | 732A–C |
| *finire; finitus; finite* | to limit; finite; finitely | 732C, 732D |
| *transire; pertransire* | to pass through | 732D, 733C, 734B |
| *quale; quantum; ad aliquid; facere / pati; ubi; quando* | of what sort; how much; towards something; to do / to undergo; where; when | the categories, 733A, 733D |
| *substantia* | substance | 7784 |
| *qualitas* | quality | 733B–C |
| *acceptio* | taking | 734B |
| *intentio* | intention | 734C |
| *excedens* | exceeding | 734D |
| *immittere; assumere* | to send in; to take on besides | 735A |

### Observed at the plate, no change

- **731A *ut si a in c sit*:** our scan p371 at 300 and 600 dpi shows an italic letter with what looks like a bar (*e*?); the type is worn and
  the read is not certain. The second printing p362 prints *c* clean. The TEI's *c* construes; nothing changes, nothing fired.
- **Printing differences where our scan (= TEI) construes, so nothing changes:** 732D *sed alterum est sic dicere* (second printing p362
  *alteram*); 734C *si impar aliud insit* (p363 *illud*); 732C *etsi non una via* (p362 *et si*); CAPUT XVIII head *quod quid erat esse*
  (732C; p362 *quod qui erat esse*).
- **730D band:** on our scan p370 the band letter D stands at the line *autem non esse per hoc syllogizans, syllogizat dialec-*; the TEI's
  [0730D] stands one line lower, before *Ad veritatem*. The English keeps the anchor where the Latin has it (no re-stamp). Filed in
  `7773-PENDING-TEI-PATCHES.md`. Every other band in the range falls on the TEI's anchor line.
- **0008 ⟦p1⟧ ⟦s1⟧ [0729A] and 0009 ⟦p2⟧ ⟦s1⟧ [0731C]** stand alone after the chapter heads, as stint 1's [0711C]. The plate prints the
  band letter beside the head (729A beside *CAPUT XIII* at the top of p370; 731C beside *tum.* just above *CAPUT XVI*). Reproduced as is.

### Cruces, chunks 0007–0010

1. **0007 ⟦p1⟧ ⟦s3⟧ (727D) *Non sit enim a in nullo b indivisibiliter*; *si enim neque a in nullo c erit, neque c in nullo b erit*:** both
   negations carried, as stint 2's crux 33: "let *a* not be in no *b* indivisibly"; "if neither will *a* be in no *c*, nor *c* be in no *b*".
   The sense is "*a* is in no *b*". Printed thus (p369, left column).
2. **0007 ⟦p1⟧ ⟦s4⟧ (727D) *primum enim dictum est in ipso a b non esse*:** construed "for it has been said that *a* is first not in *b*
   itself", taking *primum* with the earlier "indivisibly".
3. **0007 ⟦p1⟧ ⟦s5⟧ (728A) *neutrum in neutro erit*:** "neither will be in neither", as printed (sense: neither in the other).
4. **0007 ⟦p1⟧ ⟦s8⟧ (728B):** a long run kept to the plate's commas. *quoniam impossibile est esse in b c, in quo nullo est a* "since it is
   impossible for *c* to be in *b*, in none of which is *a*"; *non enim etiam vera erit, quae est a c propositio* "for the proposition which
   is *a c* will not also be true", as printed.
5. **0007 ⟦p1⟧ ⟦s11⟧ (728C) *In aliquo … sed in aliquo*:** "in something", close to the word (partly true and partly false), both times.
6. **0007 ⟦p1⟧ ⟦s13⟧–⟦s14⟧ (728C–D) *neque in a omni erit*; *neque in b nullo erit*:** "will not be in every *a* either"; "will not be in no
   *b* either": both negations carried in ⟦s14⟧ (7a).
7. **0007 ⟦p1⟧ ⟦s16⟧ (728D) *in indivisionibus*:** "in indivisions" (glossary above).
8. **0008 ⟦p2⟧ ⟦s14⟧ (729D) *affirmativa enim accipiatur*:** the subjunctive rendered "for it is to be taken affirmative".
9. **0008 ⟦p2⟧ ⟦s15⟧ (729D–730A) *ut animal in scientia, scientia autem ut in musica, neque utique a in nullo d, neque d in nullo b esse*:**
   the second *ut* is kept where Migne sets it ("but knowledge, as, in music"). The *neque … nullo … neque … nullo* pair hangs on *nihil
   prohibet* and is carried with every negation: "nor, again, *a* being in no *d*, nor *d* in no *b*".
10. **0009 ⟦p1⟧ ⟦s1⟧ (730C) *et quidem monstrare possibilis est*:** *possibilis* has no noun but *syllogismus*; rendered "and indeed the one
    is able to exhibit", the affirmative being set against *Sed privativus* in ⟦s2⟧. Nothing supplied beyond "the one".
11. **0009 ⟦p1⟧ ⟦s5⟧ (730D):** the segmenter ran *Quare … dialectice.* and *Ad veritatem … sic.* together across [0730D]. The English keeps
    both under the one id, per §1.
12. **0009 ⟦p1⟧ ⟦s6⟧ (730D) *Quoniam autem est quod ipsum quidem de alia praedicatur, non secundum accidens*:** printed *de alia* (both our
    scan and the TEI); the clause has no apodosis as printed (stint 1's crux 12). "of another".
13. **0009 ⟦p1⟧ ⟦s7⟧ (730D) *cum enim non sit alterum, aliquod album est*:** "for when it is not some other thing, it is some white thing".
    *secundum se* "according to themselves".
14. **0009 ⟦p1⟧ ⟦s9⟧ (731A) *et f in a, et hoc in b*:** printed thus; rendered as printed.
15. **0009 ⟦p1⟧ ⟦s14⟧ (731B) *Sed inconvertibilibus non similiter se habet*:** printed as one word on our scan p371 (600 dpi, no space after
    *in*) and on the second printing p362 (*in-|convertibilibus*, hyphenated at the line end). Both printings agree with the TEI, and the
    word construes, so nothing is fired and the English renders it: "But with inconvertibles". The same sentence goes on to things "equally
    predicable"; the plate's word is kept.
16. **0009 ⟦p1⟧ ⟦s13⟧ (731B) *ut si a non inest b nulli aut primo*:** "as if *a* is not in *b*, in none, either first", as stint 2's crux 40.
17. **0009 ⟦p3⟧ ⟦s5⟧ (731D) *Neque enim si … contingentia sunt ad invicem … nihil differt*:** *contingentia* here is from *contingere* "to
    touch", "touching one another" (the terms with no middle between). This is a split from §0's *contingere* "to be possible / to happen".
    *Neque … nihil* is kept as "not even if … : it makes no difference", as stint 2's crux 18.
18. **0009 ⟦p3⟧ ⟦s7⟧ (731D) *An non a quo jam prima sint infinita … nihil differt?*:** all three negations carried: "Or is it not so, that
    from which they are already first infinite, whether at once or not at once, makes no difference?"
19. **0009 ⟦p4⟧ ⟦s1⟧ (731D) *in privata demonstratione*:** printed *privata*, not *privativa*; rendered "privative" (the sense of *privata*
    as an adjective of demonstration).
20. **0009 ⟦p4⟧ ⟦s4⟧ (732A) *ipsum igitur b c, et semper alterum spatium necesse est ire in immediata*:** "this *b c* itself, then, and always
    the one interval, must go to immediates", as printed.
21. **0009 ⟦p4⟧ ⟦s17⟧ (732C) *si quidem et inesse statim*:** printed *statim* on both printings (our scan p371; second printing p362), not
    *statur*, the chapter's word. It is a real word, so nothing is fired; rendered "at once", as printed.
22. **0010 ⟦p1⟧ ⟦s1⟧ (732C) *Sed quid in illis qui quidem logice speculantur*:** "But what it is in those who indeed contemplate logically".
23. **0010 ⟦p1⟧ ⟦s3⟧ (732D) *sed non quod subjectum signo, album sit*:** printed *signo* on both printings (our scan p371; second printing
    p362). Construed as the verb, "I mark": "but not that the subject I mark is white". Not geometry's *signum* "point" (stint 2's glossary).
24. **0010 ⟦p1⟧ ⟦s9⟧–⟦s11⟧ (733A–B):** the run of *quod quidem illud est … aliquod illud* is kept to the words: "that very thing, or some that
    very thing"; ⟦s10⟧ carries *non … neque … neque* as "not, neither … nor".
25. **0010 ⟦p1⟧ ⟦s13⟧ (733B) *Species enim valeant, et genera, monstra enim sunt*:** *valeant* "let them fare well" (a dismissal); *monstra*
    "monsters". *species* keeps §0's "species". *nihil ad rationem* "nothing to reason" (§0's split: not the defining account here).
26. **0010 ⟦p1⟧ ⟦s15⟧ (733C) *An enim sicut substantia praedicabitur, aut ut genus, aut ut differentia praedicari?*:** the change from future to
    infinitive is kept: "For will it be predicated as substance, or to be predicated either as genus or as difference?"
27. **0010 ⟦p1⟧ ⟦s16⟧ (733D) *sed quoniam neque in sursum, infinita sunt*:** "but that neither upward are they infinite", the plate's comma
    not followed into the English. *aut aliorum nullo, nisi* "or of none of the others, except": both negations carried.
28. **0010 ⟦p1⟧ ⟦s18⟧ (733D–734A):** the segmenter ran two sentences together across [0734A] (*Suppositum … modum.* and *Haec autem omnia …*).
    The English keeps both under the one id, per §1. *non quod alterum aliquod esse dicitur, sed ipsum de aliis* kept to the words.
29. **0010 ⟦p1⟧ ⟦s26⟧ (734C) *in demonstrativi scientiis*:** printed *demonstrativi* on both printings (our scan p372; second printing p363),
    not *demonstrativis*. It is a real form and construes as a genitive, so nothing is fired: "in the sciences of the demonstrative".
30. **0010 ⟦p1⟧ ⟦s27⟧ (734C–D) *Iterum enim si impar aliud insit, cui inerat existenti hoc … erit iis quae insunt ipsi*:** *impar* taken as
    subject: "if the odd is in something else, in which this was in, existing"; *erit iis* "it will be to those things which are in it".
    The second printing p363 has *illud* for *aliud*; our scan (= TEI) construes, so nothing changes.
31. **0010 ⟦p1⟧ ⟦s29⟧ (734D) *Neque tamen quaecunque … neque haec … neque esset definire*:** all three negations carried.
32. **0010 ⟦p1⟧ ⟦s30⟧ (734D) *et demonstratio non quod necesse est principia esse*:** printed thus on both printings (our scan p372; second
    printing p363). Construed as printed: "both that demonstration not, that it is necessary that there be principles". The clause is
    defective as printed and is not completed. *juxta principium* "at the beginning" (of the treatise).
33. **0010 ⟦p1⟧ ⟦s32⟧ (735A) *Intus enim immittendo terminum, sed non assumendo*:** "by sending a term within, but not by taking one on
    besides". *interius media* "the middles further within".

### Polarity read (7a), chunks 0007–0010

The negators were counted per stamp (Latin) against the English, by script, then read by eye. Two count differences remain; both are
construction:

- 0009 ⟦p4⟧ ⟦s2⟧ *non contingens neque … neque* → "not possible either … nor" (*neque* as "either" under "not").
- 0010 ⟦p1⟧ ⟦s22⟧ *nescimus, neque … neque* → "do not know, nor … nor" (*nescimus* is not counted by the script).

The double negations kept as printed are cruces 1, 3, 6, 9, 16, 17, 18, 27 and 31. No negation was dropped or added.

### Clean sentences

Every stamp in 0007–0010 not named in a crux above construed as printed without a choice worth recording.

## Stint 4 (chunks 0011–0014)

**Stint 4 (C4d, Opus, 2026-12-03).** Translated chunks **0011–0014** (cols 735B–742C, 3,323 Latin words, Lib. I capp. XIX–XXV). §0–§2
and stints 2–3 are kept unchanged. Collated word by word at the plate on our scan pp. 373 (from 735B, CAPUT XIX; the top of its left
column, 735A, is stint 3's), 374, 375 and 376 (to 742C *ut numerus, magnitudo.*; CAPUT XXVI below it is chunk 0015). Corners read first
on every page: 735/736, 737/738 (738 blotted), 739/740 (740 blotted), 741/742 (both blotted). The blotted corners are fixed by the sequence
and by the second printing's corners: p365 (737), p366 (739/740), p367 (742). Second printing (`pl064-w2`, page = (col − 7)/2, as §2)
consulted at each site below: p364 (735/736), p365, p366, p367 (left margin clipped).

**Apparatus fired in 0011–0014: 1 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).** One E11 site
(735B), already construing in the TEI. One text patch pending (738D *hoe* → *hoc*) and three band-position observations (736C, 739D, 740D),
all filed in `data/briefs/7773-PENDING-TEI-PATCHES.md`. No foot notes, no Greek type, no figures, and no paragraph break the TEI lacks on
pp. 373–376.

### Glossary additions (stint 4)

| Latin | English | note |
|---|---|---|
| *monstrativus* | exhibitive | 738C–739B (*monstrativa … privativa*). After §0 *monstrare* "to exhibit"; kept apart from *demonstrativus* "demonstrative" |
| *cathegoricus* | categorical | 736B, printed with *h* on both printings |
| *potior; potius* | better | capp. XX–XXII |
| *dignior; indignior* | worthier; unworthier | capp. XX–XXII |
| *praestantior; praecipuus* | more excellent; more eminent | heads of capp. XX–XXI; 738B |
| *certior; credibilior; appetibilior* | more certain; more credible; more desirable | 738A–D, 740A |
| *eligendus* | to be chosen | 738A |
| *honorabilis* | honourable | 741B |
| *principalior* | more principal | 739B |
| *intendere* | to attend | 736B *intendamus*; 740C *intendere autem est* "it is possible to attend" |
| *incommodum* | the inconvenient | head of cap. XXII |
| *fortuna; fortuitus* | fortune; fortuitous | cap. XXIV |
| *frequenter; sicut frequenter* | frequently; as frequently | 740C–D, as 0006 |
| *appositio; additio* | apposition; addition | 740A–B, kept apart |
| *ordo* | order | 740B–C. Kept apart from *ordinatio* "ordering" and *coordinatio* "co-ordination" |
| *augere; augmentare* | to increase | 737B, 738D–739A, as 0006 |
| *derisio; insipiens* | derision; foolish | 742A–B |
| *uncia; diesis* | ounce; diesis | 735D. *diesis* is the naturalized English music term and takes no italic, like *isosceles* |

### Observed at the plate, no change

- **735B *inerit*:** our scan p373 prints `in·rit` (a worn *e*). The TEI's word is what the type carries.
- **735D *uncia*:** set *un* | *cia* across a line break with no visible hyphen (p373). A line break, not a reading.
- **736B *Cum autem sit omnis demonstratio, alia quidem*:** our scan p373 sets a semicolon after *demonstratio* (600 dpi); the second
  printing p364 and the TEI have a comma. Punctuation only, and the English is the same either way.
- **738B *habemus potentia., ut*:** a stray point before the comma on our scan p374. The TEI comma is kept.
- **741B *demonstratorum*:** heavily inked on our scan p376, where it reads like *demonstraterum*; the second printing p367 prints
  *demonstratorum* clean. Not a reading; nothing fired.
- **Printing differences where our scan (= TEI) construes, so nothing changes:** 735B *isosceli* (second printing p364 *isoscelis*); 737A
  *omnino* (p365 *omnimo*).
- **Bands:** 736C, 739D and 740D stand one line above the TEI's anchors. 739D and 740D share one gutter letter on p375. These are filed as
  observations, and the English keeps the anchors where the Latin has them. 0012 ⟦p1⟧ ⟦s1⟧ [0736B], 0013 ⟦p1⟧ ⟦s1⟧ [0738C] and ⟦p3⟧
  ⟦s1⟧ [0739C] stand alone after the chapter heads, as stint 3 records for 729A and 731C. The plate prints the band letter beside the head.

### Cruces, chunks 0011–0014

1. **0011 ⟦p1⟧ ⟦s1⟧ (735B) *ut isosceli, et scaleno, aequales duobus rectis habere*:** "angles" is supplied for *aequales*, as stint 1's
   crux 16. The sentence's *quod non semper … inerit* is kept with its *quod* after the *si* clause: "it is manifest that, if …, that it
   will not always be in them".
2. **0011 ⟦p1⟧ ⟦s3⟧ (735B) *Sit enim b secundum quod a*: E11 site.** Our scan p373 prints an italic **u** here (*secundum quod u*), seen at
   300 and 600 dpi. The second printing p364 prints *a*, and the TEI has *a*. The TEI already carries the reading that construes, so there
   is no patch and no marker. The English follows *a*: "let *b* be that according to which *a* is in *c* and *d*". *medii infiniti …
   inciderunt termini* is rendered "infinite terms would have fallen in as middles".
3. **0011 ⟦p1⟧ ⟦s4⟧ (735C) *siquidem iis quae per sunt*:** both printings print *per sunt* (our scan p373; second printing p364), with no
   *se*. Each word is a real word, so nothing is fired. The phrase is rendered as printed, "those which are per", and is not completed.
   *non enim erat … descendere* is rendered "it was not possible … to descend" (§0 *est* + infinitive).
4. **0011 ⟦p1⟧ ⟦s10⟧ (735D) *et sic semper eunti nunquam extra, erit propositio*:** the plate's comma is kept: "for one always going,
   never outside, there will be the proposition". *densetur* is rendered "is thickened", as 0006.
5. **0011 ⟦p1⟧ ⟦s13⟧ (736A) *ubi quidem quod oportet esse*:** the clause has no verb of its own. Rendered "where indeed what must be".
6. **0011 ⟦p1⟧ ⟦s14⟧ (736A) *si indigeat quod in c, a nullo sit*:** the plate's comma is kept: "that in *c*, *a* be in none".
7. **0011 ⟦p1⟧ ⟦s16⟧ (736A) *neque … neque … nequaquam extra ibit*:** all three negations are carried: "neither … nor … will by no means
   go outside" (7a).
8. **0012 ⟦p2⟧ ⟦s1⟧ (736B) *cathegorica*:** printed thus on both printings (p373, p364). It is a spelling, not a defect. Rendered
   "categorical" (glossary above).
9. **0012 ⟦p2⟧ ⟦s4⟧ (736B) *si enim … potior demonstratio est, haec enim virtus demonstrationis*:** the *si* clause has no apodosis as
   printed, as stint 1's crux 12. It is not completed.
10. **0012 ⟦p2⟧ ⟦s7⟧ (736C) *quoniam aliud, non quoniam ipsum … non quoniam isosceles, sed quoniam triangulus*:** *quoniam* is split by
    sense. With *demonstrat* it is "that" ("that it is another, not that it is itself"). In the parenthetic pair it is "because" ("not
    because isosceles, but because triangle").
11. **0012 ⟦p3⟧ ⟦s1⟧ (736D) *si igitur universalis magis haec est, et de eo quidem quod est minus, universalis quam particularis*:** kept to
    the plate's commas: "if, then, the universal is more this, and is about that indeed which is less, the universal than the particular".
    *ut trianguli praeter quosdam* is rendered "as of triangle beyond certain ones".
12. **0012 ⟦p3⟧ ⟦s2⟧ (737A) *minus cognovit quam cognoscensa*: `[sic: *cognoscensa*]`.** Both printings print *cognoscensa,* as one word.
    Our scan p374 (left column, line 4) has normal spacing either side. The second printing p365 is a different setting, with the same word
    at the same line end. The form occurs once in the 5,276 PL TEI files: here. It is not a hyphen or a line-break fusion. It is carried
    untranslated under Pattern 7, as stint 2's *tem*, and is read as "one knowing" (*cognoscens*). *altera ratio* is rendered "the other
    account" (§0 *ratio*). *triangulus in plus est* is rendered "triangle is in more".
13. **0012 ⟦p3⟧ ⟦s2⟧ (737A) *non utique est triangulus inquantum isosceles, sed isosceles secundum quod triangulus hujusmodi habet tres
    angulos*:** "so" is supplied for the bare *est*: "the triangle is not so inasmuch as isosceles, but the isosceles, according as
    triangle, has three angles of this kind".
14. **0012 ⟦p3⟧ ⟦s5⟧ (737B) *aut quale, aut ad aliquid, aut augere*:** *augere* is printed on both printings (our scan p374; second printing
    p365). It is a real word, and it is not corrected toward the Greek (tier brief). Rendered "to increase". *si ergo, non demonstratio
    causa est, sed audiens* keeps the plate's comma: "if, then: the demonstration is not the cause, but the hearer". *nec una necessitas*
    is rendered "neither is there one necessity", which carries the *nec*.
15. **0012 ⟦p3⟧ ⟦s7⟧–⟦s9⟧ (737C) *argentum*:** "silver". *quatenus reddat cui debuit* is rendered "so that he may render it to whom he
    owed". *sicut quae est cujus causa* is rendered "as that which is the for-the-sake-of-which". *quatuor qui extra sunt* is rendered "the
    four which are outside" (the external angles; nothing supplied).
16. **0012 ⟦p3⟧ ⟦s11⟧ (737D) *quam quae sunt secundum partem demonstrabilia, ergo magis universalia*:** the plate's comma falls after
    *demonstrabilia*. Rendered "than the things which are demonstrable according to part; therefore the universals more".
17. **0012 ⟦p3⟧ ⟦s12⟧ (738A) *simul enim magis ad aliquid sunt*:** "for at once they are more towards something" (§0 *ad aliquid*).
18. **0012 ⟦p4⟧ ⟦s3⟧ (738A) *Universale enim magis scire est eo quod est per medium demonstrare*:** "For to know the universal more is by
    this, that it is to demonstrate through a middle", close to the words.
19. **0012 ⟦p4⟧ ⟦s4⟧ (738B) *quare si per b magis est universalis*:** the clause has no apodosis of its own. Rendered "wherefore, if
    through *b*, it is more universal".
20. **0012 ⟦p4⟧ ⟦s5⟧ (738B) *quod isosceles duobus rectis potentia sit*:** "that the isosceles is to two right angles in potency". Nothing
    is supplied.
21. **0013 ⟦p2⟧ ⟦s1⟧ (738C) *monstrativa*:** "exhibitive" (glossary above), and likewise in ⟦s14⟧–⟦s16⟧. *sit enim haec demonstratio
    dignior … aut ex minoribus* is rendered "for let this demonstration be worthier (the others being the same): either from fewer
    questions …", keeping Migne's parenthesis.
22. **0013 ⟦p2⟧ ⟦s3⟧ (738C) *si enim contingit similiter cognita esse mediae*:** the *si* clause has no apodosis as printed. The feminine
    *mediae* (propositions) is rendered "the middle ones".
23. **0013 ⟦p2⟧ ⟦s8⟧ (738D):** the *quoniam* clause has no main clause as printed. It is not completed.
24. **0013 ⟦p2⟧ ⟦s9⟧ (738D) *praeter hoc oportet et hoe accipere*:** the TEI has *hoe*. Our scan p374 (right column, second line from the
    foot) is heavily inked at this word. At 600 dpi the last letter cannot be told as *c* or *e*; the same inking fills the *o* of *quo-*
    one line above. The second printing p365 prints *hoc*, clean. By E11 the English renders *hoc*, "this", and nothing is fired. The TEI
    patch *hoe* → *hoc* is filed in `7773-PENDING-TEI-PATCHES.md`, because a later stint may not re-chunk.
25. **0013 head (CAPUT XXII) *ad incommodum*:** "to the inconvenient" (glossary above). Kept apart from *ad impossibile* "to the
    impossible" in the text.
26. **0013 ⟦p4⟧ ⟦s1⟧ (739C) *Et ad impossibile ducente*:** an elliptical ablative of comparison, continuing cap. XXI's *dignior*. Rendered
    "And than the one leading to the impossible", with nothing supplied.
27. **0013 ⟦p4⟧ ⟦s6⟧ (739C–D) *utrum igitur quia a b non inest, an quia a c … quoniam non est, quod est impossibile, fit demonstratio*:**
    the letter pairs are kept as printed, "whether, then, that *a b* [0739D] is not in, or that *a c*". *quod est impossibile* (no *ad*) is
    rendered as printed: "which is impossible, demonstration comes about". The sense wanted is "the demonstration to the impossible"; that
    is not supplied.
28. **0013 ⟦p4⟧ ⟦s8⟧ (739D) *Non enim si contingit removeri aliquid, hoc conclusio est*:** "For it is not, if it happens that something is
    removed, that this is the conclusion". Close to the words.
29. **0013 ⟦p5⟧ ⟦s1⟧ (740A) *Certior autem est scientia, scientia et prior*:** the second *scientia* is the ablative of comparison: "a
    knowledge is more certain than a knowledge, and prior". *extra eam quae est propter quid* is rendered "apart from that which is of the
    wherefore".
30. **0013 ⟦p5⟧ ⟦s3⟧ (740A–B) *ex appositione … dico autem ex additione … hoc autem ex appositione*:** the plate changes from *appositio* to
    *additio* and back. The English keeps the two words apart: "apposition", "addition" (glossary above).
31. **0013 ⟦p5⟧ ⟦s6⟧ (740B) *cum in demonstrabilia veniant*:** printed *demonstrabilia*, not *indemonstrabilia*, on both printings (our
    scan p375; second printing p366). Rendered as printed: "when they come into the demonstrables".
32. **0013 ⟦p5⟧ ⟦s7⟧ (740C) *verum igitur est et d de b, et de d praedicari*:** both printings (p375; p366) print *et de d* with no *a*. The
    scheme is rendered as printed, "that *d* is predicated of *b*, and of *d*", and nothing is supplied. *ex eodem ordine* is rendered "from
    the same order". *non tamen est neutrum de neutro dici mediorum* is rendered "yet it is not that neither of the middles is said of
    neither", with every negation carried.
33. **0013 ⟦p5⟧ ⟦s8⟧ (740C) *Necesse est enim idem e alicui utraque inesse*:** "For it is necessary that both be in something, the same
    *e*". The word order is eased for *idem e*, and nothing is supplied.
34. **0014 ⟦p1⟧ ⟦s2⟧–⟦s4⟧ (740C–D) *sicut frequenter*:** "as frequently", as 0006. *demonstratio alterius horum* is rendered "demonstration
    is of one or other of these".
35. **0014 ⟦p1⟧ ⟦s5⟧ (740D) *si enim est sensus talis hujus, et non hujus alicujus*:** "for if sense is of a such, and not of a this
    something", close to the words. *sed* is rendered "yet".
36. **0014 ⟦p1⟧ ⟦s9⟧ (741A) *objectam terram*:** "the earth set in the way". *defectus*, *deficeret* are rendered "eclipse", "was being
    eclipsed", as stint 2's *lunae defectus*.
37. **0014 ⟦p1⟧ ⟦s11⟧ (741B) *sed de primis alia ratio est*:** "another account" (§0 *ratio*).
38. **0014 ⟦p1⟧ ⟦s12⟧ (741B) *aliud demonstratorum … nisi aliquis dicat sentire, scientiam habere per demonstrationem*:** "another of the
    things demonstrated". The plate's comma is read as an apposition: "unless someone says that to sense is to have knowledge through
    demonstration".
39. **0014 ⟦p1⟧ ⟦s14⟧ (741B–C) *intelligere autem simul [0741C] est*:** *est* + infinitive (§0), with the anchor where the plate sets it:
    "but to understand at once [0741C] is possible".
40. **0014 ⟦p2⟧ ⟦s3⟧ (741C) *est enim falsa ad invicem, et contraria, et impossibilia simul esse*:** "for there are things false towards
    one another, and contrary, and impossible to be at once".
41. **0014 ⟦p2⟧ ⟦s4⟧ (741D) *Ex oppositis autem sic est*:** "And from opposites it is thus", close to the words. *hae … illa* are
    rendered "these … those" (units … points).
42. **0014 ⟦p2⟧ ⟦s7⟧ (742A) *propositiones autem assumpti termini, aut immissi termini sunt*:** construed as nominative plural: "the
    propositions are terms taken on besides, or terms sent in" (stint 3's *assumere*, *immittere*).
43. **0014 ⟦p2⟧ ⟦s12⟧ (742A–B) *At vero neque quod est ex omnibus demonstrare quodlibet, est quaerere*:** "But indeed neither, as to that
    which is to demonstrate anything whatever from all things, is it possible to seek" (§0 *est* + infinitive).
44. **0014 ⟦p2⟧ ⟦s15⟧ (742B) *tanquam erunt uniuscujusque scientiae altera*:** the neuter *altera* is rendered "as though those of each
    science will be other". *proxima* is rendered "nearest", as 0013 ⟦p5⟧ ⟦s6⟧.

### Polarity read (7a), chunks 0011–0014

The negators were counted per stamp (Latin against English), by script, with *neutrum/neutro* and *nonne* counted. Every stamp matched;
the matches were then read by eye. No negation was dropped or added. The double and triple negations kept as printed are cruces 7, 14
(*nec … nihil … non … non*) and 32.

### Clean sentences

Every stamp in 0011–0014 not named in a crux above construed as printed without a choice worth recording.

## Stint 5 (chunks 0015–0017)

**Stint 5 (C4e, Opus, 2026-12-03).** Translated chunks **0015–0017** (cols 742C–749D, 3,287 Latin words: Lib. I capp. XXVI–XXVII, the
LIBER SECUNDUS head, Lib. II capp. I–VIII). §0–§2 and stints 2–4 are kept unchanged. Collated word by word at the plate on our scan pp. 376
(from 742C, CAPUT XXVI, right column lower half; everything above it is stint 4's), 377, 378, 379 and 380 (left column only, to 749D
*syllogismus logicus ipsius quid est.*; CAPUT IX below it and the right column, 750A–D, are chunk 0018). Corners read first on every page:
741/742 (both blotted, as stint 4 found), 743/744, 745/746, 747 (blotted)/748, 749/750 (750 blotted). The blotted corners are fixed by the
sequence and by the second printing's corners: p367 (742), p368 (743/744), p369 (746), p370 (747/748), p371 (750). Second printing
(`pl064-w2`, page = (col − 7)/2, as §2) consulted at each site below: p367, p368, p369, p370, p371 (left margin clipped on p369 and p371;
its running head misprints *PRIORUM* on p369 and p371, head only).

**Apparatus fired in 0015–0017: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).** One E11 site
(746D *e immediatis*, the English follows the second printing's *et*) and one digitization fusion (749A *montisaenei*), both filed in
`data/briefs/7773-PENDING-TEI-PATCHES.md` with two punctuation observations. No foot notes (p378's foot carries only the signature
`PATROL. LXIV.` / `24`), no Greek type, no figures, and no paragraph break the TEI lacks on pp. 376–380.

### Glossary additions (stint 5)

| Latin | English | note |
|---|---|---|
| *pernecessarius* | thoroughly necessary | 742C, printed as one word (*perneces-\|saria*, p376) |
| *subtilitas* | subtlety | 744B, the definition of *solertia* (§0 "shrewdness") |
| *prudentia; sapientia* | prudence; wisdom | 744A |
| *physicus; ethicus; speculatio* | physical; ethical; contemplation | 744A. *speculatio* after stint 2's *speculari* "to contemplate" |
| *commodare* | to lend | 744B |
| *pausare* | to come to rest | 743C |
| *centaurus; tragelaphus* | centaur; *tragelaphus* | 743C; 748D. *tragelaphus* is kept italic in the printed form (§0 rule for Greek in Latin letters) |
| *consonantia; consonare; acutum / grave* | consonance; to consonate; the high / the low | 744D–745A |
| *ratio* (numerical) | ratio | 744D–745A *ratio numerorum* "a ratio of numbers". A third split of §0 *ratio*, by sense; "account" would mislead here. Elsewhere in the range §0 holds ("account") |
| *defectus* | eclipse; failing (of light) | §0/stint 4 "eclipse"; 744D *propter defectum luminis* "on account of the failing of the light", split by sense |
| *objectus; objicere* | being set in the way; to be set in the way | 744D–745A, after stint 4's *objectam terram* |
| *introductio* | introduction | 745B |
| *addubitare; dubitatio; dubitare* | to be doubted; doubt; to doubt | 745B, 746B, 748B–C |
| *conditio* | condition | 747D–748B *ex conditione* "from a condition" |
| *conversio; converti* | conversion; to be converted | 746C, 746D, 748C |
| *duplicare; duplans* | to double; doubling | head of cap. IV; 746C |
| *gressibilis; aquaticus* | walking; aquatic | 747B–C, 748C |
| *excellere* | to pass beyond | 747C |
| *dimittere* | to let go | 747C |
| *individuus* | indivisible | 747D *individuum … specie* "indivisible in species", beside §0 *indivisibiliter* |
| *obviare* | to make answer | 748B |
| *mons aeneus* | bronze mountain | 749A |

### Observed at the plate, no change

- **742D *et scire? et quare*:** both printings set a question mark after *scire* (our scan p376 right column, last lines; second printing
  p367 likewise). The TEI has no point there. The English follows the plate's question mark (one extra `?` against the Latin in 0015 ⟦p1⟧
  ⟦s8⟧; the verifier's warning is this site). Punctuation only; filed as an observation.
- **744C *aut non, post haec*:** both printings set a comma after *non* (our scan p377; second printing p368); the TEI has none. The English
  punctuates with the plate. Filed as an observation.
- **CAPUT XXVI head:** the plate prints *scientia et scibile* with a small *s*; the TEI capitalizes *Scibile*. Case only; nothing changes.
- **743B *est autem ut non*:** heavily inked on our scan p377, the *u* reading like *a*; the TEI's *ut* is what the type carries.
- **747D *in conclusionibus*:** a worn *c* on our scan p379 (`con lusionibus`). The TEI's word is what the type carries.
- **Printing differences where our scan (= TEI) construes, so nothing changes:** 745A *acutum et grave?* (second printing p369 *acutum est
  grave?*); 748A *definitio, quare* (p370 *definitio; quare*).
- **Bands:** every band in 742D–749D falls on the TEI's anchor line, except the lone anchors after the heads, as earlier stints record:
  0015 ⟦p2⟧ ⟦s1⟧ [0744B] (the gutter letter B, shared by both columns, stands beside *De solertia*), ⟦p4⟧ ⟦s1⟧ [0743C] (C stands at the top
  of the right column, level with *CAPUT PRIMUM* in the left), and 0016 ⟦p2⟧ ⟦s1⟧ [0746C] (C stands beside *sunt.*, the last line of cap.
  III, just above *CAPUT IV*). Reproduced as is.
- **The Book II order.** On p377 Lib. I ends at the foot of both columns' upper halves (743B left, 744B right), a rule follows, then *LIBER
  SECUNDUS* across the page; Lib. II runs down the lower left (743C–D) and on into the lower right (744C–D). The TEI's order 0744B → 0743C
  → 0744C is the plate's, as §Titles says.
- **0015 ⟦p6⟧ ⟦s11⟧:** the segmenter ran *… et grave et acutum.* and *Utrum est consonare acutum et grave?* together across [0745A]. The
  English keeps both under the one id, per §1.

### Cruces, chunks 0015–0017

1. **0016 ⟦p3⟧ ⟦s6⟧ (746D) *et primis, e immediatis*: E11 site.** Our scan p378 (right column, second line from the foot) prints *e* at the
   line end, with nothing after it (300 dpi, zoomed). The second printing p369 prints *et primis, et* at the same line end, clean. The TEI
   has our scan's *e*. *e immediatis* ("from immediates") does not construe beside *et primis*; the pair *primis … immediatis* does. By
   E11 the English follows *et*: "both the first, and the immediate". No marker. Patch *e* → *et* filed as pending.
2. **0017 ⟦p3⟧ ⟦s11⟧ (749A) *et montisaenei dicere ipsum*:** the TEI fuses two words. Our scan p380 sets *et montis* at a line end and
   *aenei dicere* at the start of the next, with no hyphen; the second printing p371 sets the same break. A fusion at a line break in our
   file, not Migne's. The English renders *montis aenei*, "of a bronze mountain". Patch *montisaenei* → *montis aenei* filed as pending.
3. **0017 ⟦p3⟧ ⟦s7⟧ (748D) *definito enim unum aliquid, et demonstratio*:** printed *definito* on both printings (our scan p379, right
   column foot; second printing p370). It is a real form (dative/ablative of *definitum*), so nothing is fired, and it is rendered as
   printed: "for to the defined, one something, and demonstration". The sense wanted is *definitio* ("for definition shows one something,
   and demonstration another"); that is not supplied. The plate sets no question mark after *demonstrabit*, and the English sets none.
4. **0015 ⟦p1⟧ ⟦s1⟧ (742C) *pernecessaria*:** printed as one word (p376), "thoroughly necessary". The reading *per necessaria* ("through
   necessary things") is not supplied.
5. **0015 ⟦p1⟧ ⟦s4⟧ (742D) *contingens autem est et aliter se habere*:** "but contingent, and it is possible also to be otherwise disposed":
   *contingens est* is read both as the adjective and as §0's *contingere* "to be possible". Close to the words.
6. **0015 ⟦p1⟧ ⟦s6⟧ (742D) *opinio ei incertum est*** and **⟦s11⟧ (743A) *et opinionem ei veram*:** printed *ei* both times (p376, p377).
   A real word, rendered "to it" both times. The reading *et* is not supplied.
7. **0015 ⟦p1⟧ ⟦s8⟧ (742D–743A):** *consequitur enim hic [0743A] quidem sciens, ille vero opinans per media* is kept to the words, with the
   anchor between *hic* and *quidem*: "for this one [0743A] indeed, knowing, follows, and that one, opining, through the middles". *sicut
   enim et quia opinari, et propter quid* has no verb; rendered "for just so is opining both the that, and the wherefore".
8. **0015 ⟦p1⟧ ⟦s11⟧ (743A–B) *et opinionem ei veram, et falsam (sicut dicunt quidam) ejusdem esse, inconvenientia accidunt appetere
   aliaque, et non opinari quae opinantur falsae*:** printed thus (p377). Rendered close to the words: "and for opinion, true to it, and
   false (as certain people say), to be of the same, inconveniences befall: to desire, and other things, and not to opine the things which
   they opine, false". *falsae* is left hanging, as printed.
9. **0015 ⟦p1⟧ ⟦s12⟧ (743B) *commensuratam enim diametrum esse vere, opinari inconveniens est*:** the plate's comma is kept: "for that the
   diagonal is commensurable truly, to opine, is inconvenient".
10. **0015 ⟦p1⟧ ⟦s13⟧ (743D–744A) *idem enim est, quia homo, hoc [0744A] autem sicut non idem*:** *sicut* is taken as a noun ("the 'as'",
    the manner), with the anchor where the plate sets it: "for it is the same, in that it is man, but this [0744A] 'as' is not the same".
11. **0015 ⟦p1⟧ ⟦s16⟧ (744A) *haec quidem physicae est, illa vero ethicae speculationis magis*:** "this indeed is of physical, but that of
    ethical contemplation rather".
12. **0015 ⟦p3⟧ ⟦s1⟧ (744B) *subtilitas quaedam in non perspecto tempore medii*:** "a certain subtlety, in a time not looked into, of the
    middle". Close to the words; nothing supplied.
13. **0015 ⟦p3⟧ ⟦s2⟧ (744B) *aut disputantem cum divite, cognovit quoniam commodatum est, aut propter id quod amici sunt, quia inimici ejusdem
    sunt*:** *disputantem* hangs on *videns*: "or, seeing one disputing with a rich man, came to know that it has been lent; or, on account of
    the fact that they are friends, that they are enemies of the same man". "man" is supplied for the masculine *ejusdem*.
14. **0015 ⟦p3⟧ ⟦s4⟧ (744B) the term scheme:** kept to the plate's punctuation, *b:* and *c,* included: "Let to be bright towards the sun be
    that in which *a*; to shine from the sun, *b:* the moon, *c,* …".
15. **0015 ⟦p5⟧ ⟦s3⟧ (743C) *in numerum ponentes*:** "placing them in number", close to the words.
16. **0015 ⟦p5⟧ ⟦s5⟧ (743C) *Cum autem sciamus ipsum, quia ipsum propter quid quaerimus*:** "But when we know it, the that itself, we seek
    the wherefore itself". The run of *et … et … et propter quid … et propter quid* is kept in the plate's order, before *quaerimus haec quidem
    sic*.
17. **0015 ⟦p6⟧ ⟦s7⟧ (744D) *quid autem esse defectum, aequalitatem aut inaequalitatem*:** "but the what, to be: eclipse, equality or
    inequality". Construed as printed.
18. **0015 ⟦p6⟧ ⟦s18⟧ (745A–B) *quod quid est scire idem est et propter quid est*:** "to know what it is is the same as the wherefore it is".
    *ut quoniam duo recti [0745B] sunt* "as that two right angles [0745B] are", with the anchor where the plate sets it.
19. **0016 ⟦p1⟧ ⟦s1⟧ (745B) *primum opponentes de ipsis*:** "first raising objections about them".
20. **0016 ⟦p1⟧ ⟦s2⟧ (745B) *quod quidem sit maxime proprium habitis rationibus*:** "which indeed is most proper to the accounts we have had".
21. **0016 ⟦p1⟧ ⟦s8⟧ (745C) *nihil enim definientes aliquando cognoscemus*:** "for, defining, we shall come to know nothing at any time".
    *fides* is §0's "assurance".
22. **0016 ⟦p1⟧ ⟦s12⟧ (746A) *ut mathematicae quid unitas*:** "as the mathematical ones what the unit is". "ones" stands for the plural
    adjective, nothing more; *unitas* is "the unit", as stint 2 (722A).
23. **0016 ⟦p1⟧ ⟦s16⟧ (746B) *neque cujus definitio, omnis hujus demonstratio, neque cujus omnis sit demonstratio, et hujus omnis sit
    definitio*:** kept to the plate's commas and both *neque*: "neither of what there is definition, of all this is there demonstration, nor
    of what there is demonstration of all, of all this too is there definition".
24. **0016 ⟦p1⟧ ⟦s18⟧ (746B) *quod neque definitio et demonstratio neque idem erunt, neque alterum in altero*:** all three negations carried:
    "that neither definition and demonstration, neither will they be the same, nor the one in the other" (7a).
25. **0016 head (CAPUT IV) *Syllogismo duplante*:** the ablative absolute is kept: "the syllogism doubling".
26. **0016 ⟦p3⟧ ⟦s3⟧ (746C–D) *quare omnia sunt ad invicem*:** "wherefore all are towards one another"; "proper" is not supplied. *ipsum autem
    quid est utraque habebunt, de hoc erit utique et b de c*: "but both will have what it is itself: of this *b* too will indeed be of *c*".
27. **0016 ⟦p3⟧ ⟦s7⟧ (747A) *quod est ex principio petunt*:** "ask for that which is from the beginning", after §0's *quod in principio
    petere* (here *ex*, as printed). *petere animam hoc esse* "to ask that the soul be this".
28. **0016 ⟦p3⟧ ⟦s9⟧ (747A) *animalis esse … de hominis esse*:** "the being of animal … of the being of man".
29. **0017 ⟦p1⟧ ⟦s3⟧ (747B–C):** *neque in concedendo esse* "nor that it be in conceding"; *et si non dicat respondens* "even if the respondent
    does not say it"; the plate's question mark after *inanimatum* is kept.
30. **0017 ⟦p1⟧ ⟦s5⟧ (747C) *Non syllogisticus quidem igitur et usus fit sic procedentibus, et de contingentibus syllogizari*:** the second
    member has no finite verb as printed. Rendered "Not syllogistic, then, indeed does the use too become for those proceeding thus, and to
    be syllogized about contingent things", and not completed.
31. **0017 ⟦p1⟧ ⟦s6⟧–⟦s7⟧ (747C):** both are printed as statements, with no question mark (p379). The English keeps the plate's points:
    "For what prevents this too … nor what it was to be." and "Further, what prevents … : these things, then, are let go." *excellere* "to
    pass beyond".
32. **0017 ⟦p1⟧ ⟦s8⟧ (747C–D) *et quod est consequenter divisionem facere quaesitum prius*:** "and, as is consequent, making the division,
    the prior being sought". Close to the words. *individuum enim specie* "for it must be indivisible in species".
33. **0017 ⟦p1⟧ ⟦s10⟧ (747D) *sic et in divisis terminis?*:** the plate's question mark is kept.
34. **0017 ⟦p1⟧ ⟦s11⟧ (747D–748A) *Propter quid scit unamquamque appositionem*:** printed as a statement (p379). Rendered "Wherefore he knows
    each apposition", not as a question. *hujusmodi autem oratio [0748A] omnis non est definitio* "but a speech of this kind, every one,
    [0748A] is not definition".
35. **0017 ⟦p2⟧ ⟦s4⟧ (748A–B) *sic neque quod quid [0748B] est esse*:** the anchor stands where the plate sets it: "so neither must what it
    [0748B] is to be be in the syllogism".
36. **0017 ⟦p2⟧ ⟦s5⟧ (748B) *obviandum, quoniam, hoc enim erat syllogismus … quoniam utique*:** the bare *quoniam* is rendered "that it is"
    and *quoniam utique* "that indeed it has"; these are the least the English needs to stand. *obviare* "to make answer".
37. **0017 ⟦p2⟧ ⟦s7⟧ (748B) *accipiens quod erat esse*:** printed without *quid*; rendered "taking what was to be", as printed.
38. **0017 ⟦p2⟧ ⟦s10⟧ (748C) *est eadem dubitatio propter quid est homo animal gressibile bipes*:** printed as a statement; rendered "there is
    the same doubt, the wherefore man is animal, walking, biped". *neque una necessitas est* "neither is there one necessity", as stint 4's
    crux 14.
39. **0017 ⟦p3⟧ ⟦s8⟧ (749A) *esse autem non substantia ulla est*:** "but to be is not any substance" (*non … ulla* as one negation in
    English). *scientiae* is plural: "the sciences" (§0).
40. **0017 ⟦p3⟧ ⟦s10⟧ (749A) *secundum nunc modos terminorum*:** "according to the present modes of terms".
41. **0017 ⟦p3⟧ ⟦s15⟧ (749B) *neque una scientia demonstrat utique quia hoc nomen ejus quod quid est esse ostendit*:** "not one knowledge
    indeed demonstrates that this name shows what it is to be of that which is". *scientia* is singular: "knowledge" (§0).
42. **0017 ⟦p3⟧ ⟦s17⟧ (749C) *quod neque definitio nihil demonstrat, neque monstrat, neque quod quid est, neque definitione, neque
    demonstratione cognoscere est*:** all six negations carried: "that neither does definition demonstrate nothing, nor exhibit, nor is it
    possible to come to know what it is, neither by definition, nor by demonstration" (7a).
43. **0017 ⟦p4⟧ ⟦s3⟧–⟦s4⟧ (749D):** *horum enim quod quid est necesse est medium esse quid est* "for of these the middle of what it is must
    be a what it is"; *illud vero non eorum quod quid erat esse ejusdem rei* "but that one not, of the what it was to be of the same thing".

### Polarity read (7a), chunks 0015–0017

The negators were counted per stamp (Latin against English), by script, then read by eye. Two count differences remain; both are
construction:

- 0015 ⟦p6⟧ ⟦s16⟧ *non … neque … neque* → "would not seek either … or" (*neque* as "either … or" under "not", as stint 3).
- 0017 ⟦p3⟧ ⟦s8⟧ *non substantia ulla* → "not any substance" (crux 39).

The double and multiple negations kept as printed are cruces 24 and 42. No negation was dropped or added.

### Clean sentences

Every stamp in 0015–0017 not named in a crux above construed as printed without a choice worth recording.

## Stint 6 (chunks 0018–0021)

**Stint 6 (C4f, Opus, 2026-12-03).** Translated chunks **0018–0021** (cols 749D–757B, 3,563 Latin words, Lib. II capp. IX–XIV). §0–§2
and stints 2–5 are kept unchanged. Collated word by word at the plate on our scan pp. 380 (left column foot, CAPUT IX head and *Quo autem
modo contingat dicemus, iterum di-*; then the whole right column, 750A–D), 381, 382, 383 and 384 (left column only, to 757B *aut in
specie determinans.*; CAPUT XV below it and the right column are chunk 0022). Corners read first on every page: 749/750 (750 blotted),
751/752, 753/754 (754 blotted), 755/756, 757/758. The blotted corners are fixed by the sequence and by the second printing's corners:
p371 (750), p373 (754). Second printing (`pl064-w2`, page = (col − 7)/2, as §2) consulted at each site below: p371 (left margin clipped),
p372, p373; its running head misprints *PRIORUM* on all three (head only).

**Apparatus fired in 0018–0021: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).** One text
fault (754B *necesso*, the English renders *necesse*) and one punctuation fault (750C *lunae. aut*), both filed in
`data/briefs/7773-PENDING-TEI-PATCHES.md` with two band observations. No foot notes on pp. 380–384, no Greek type, no figures, and no
paragraph break the TEI lacks.

### Glossary additions (stint 6)

| Latin | English | note |
|---|---|---|
| *fieri; factum esse; futurus* | to come to be; to have come about; to come / about to be | capp. XI–XIII. *facta, factis* "things which have come about"; *futura* "things to come"; *futurum esse* "to be about to be" |
| *tonitruus / tonitruum; tonare* | thunder; to thunder | 750A–751B |
| *nubes; nebula* | cloud; mist | kept apart: 750A *sonus nebularum* "a sound of the mists" |
| *exstinctio; exstingui* | extinction; to be extinguished | 750C, 751B |
| *objectio* | setting in the way | 750C, after stint 5's *objectus* |
| *conversio* (of the moon) | turning | 750C *conversio lunae*. Split by sense from §0/stint 5 *conversio* "conversion" (logic), which holds at 754C *convertuntur conclusiones* "are converted" |
| *casus* | case | 751C *casu differens* "differing by case" |
| *trinitas; dualitas; quinarius; unitas* | trinity; duality; the five; unit | cap. XIV. *trinitas* is the number three, parallel to stint 1's *dualitas* "duality"; lower case, not the theological Trinity |
| *atomus* | atom; atomic | 753D *termini sunt atomi* "are atoms"; 755C *atomis trinitatibus* "the atomic trinities", *in atomis* "in the atoms"; as 0011 |
| *principium* (temporal) | beginning | cap. XII (753C, 754A–B) and 754C *ex principio*: the starting point in time. §0's split by sense; elsewhere "principle" (755D *principium est omnium definitio*) |
| *continens; continuus* | the containing; continuous | 753C–D |
| *decisio; decidere* | cutting; to cut | 754B |
| *eminere; supereminere* | to rise up; to rise up above | 752B–C (of food in the stomach); *os ventris* "the mouth of the belly" |
| *sanativus; sanari; salvari; salus* | healthful; to be healed; to be kept safe; safety | 752B–753A |
| *partibilis; disgredi* | partible; to pass out | 752C |
| *crystallus; congelare* | crystal; to congeal | 753A–B |
| *deplui* | to be rained upon | 754C |
| *praedicantia* | the things predicating | 755A, 755B: the active participle kept |
| *venari; vestigare; departiri; negotiari* | to hunt; to track down; to divide; to deal with | cap. XIV |
| *in plus* | in more | cap. XIV, after stint 4's *in plus est* "is in more" |
| *vadere* | to go | 756A–757A, beside stint 3's *ire* |
| *conjecturare* | to conjecture | 756C |
| *indifferens* | undiffering (of things); indifferent (of men) | 757A *in similia, et indifferentia*; 757B *indifferentes* of Lysander and Socrates. Split by sense |
| *magnanimitas; magnanimus* | magnanimity; magnanimous | 757A–B |
| *tolerare; tolerantia; injuriari* | to tolerate; tolerating; to be wronged | 757B |
| *impassibilitas* | impassibility | 757B |
| *sizire* | *sizire*, kept italic as printed | 752D. Greek in Latin letters (§0 rule): the verb "to hiss" |

### Observed at the plate, no change

- **750C *conversio lunae. aut exstinctio*:** our scan p380 sets a comma after *lunae*; the TEI has a point. The second printing p371 sets
  *conversio lunæ aut aut exstinctio* (its own doubling, no point). The English punctuates with our scan. Filed as a punctuation
  observation.
- **752D *contingit*:** the second printing p372 prints *contigit*. Our scan (= TEI) construes, so nothing changes.
- **Bands:** every band in 750A–757B falls on the TEI's anchor line, with three exceptions. Nothing in the English moves.
  - [0750A] stands inside *di-|centes* (p380), where the plate's column breaks.
  - 755D and 756D share one gutter letter on p383, beside the lines ending *omnium* (left) and *aliorum* (right). The TEI anchors
    stand at the ends of those lines (*omnium [0755D] definitio*, *aliorum [0756D] primum*), as stint 4 recorded for 739D. Filed as
    observations.
  - 0019 ⟦p1⟧ ⟦s1⟧ [0751D] stands alone after the CAPUT XI head, as earlier stints record. The gutter letter D stands beside that head.

### Cruces, chunks 0018–0021

1. **0018 ⟦p1⟧ ⟦s9⟧ (750B) *Sit ergo luna e*:** our scan p380 (right column) prints an ink-filled italic letter that cannot be told as *e*
   or *c* at a 300-dpi zoom. The second printing p371 prints *e*, clean, and the TEI has *e*. ⟦s5⟧ had set *luna in quo c*, and ⟦s9⟧
   goes on *si ergo in c est b*. The scheme is rendered as printed, "Let, then, the moon be *e*", and nothing is corrected. It is a
   real letter of a term scheme, so nothing is fired.
2. **0018 ⟦p1⟧ ⟦s4⟧ (750A–B) *neque enim quia sunt scimus, quaerere aut quid est, non habentes quia est, nihil quaerere est*:** printed
   thus (p380). The stray *aut* is kept in place: "and to seek, or what it is, not having [0750B] that it is, is to seek nothing".
3. **0018 ⟦p1⟧ ⟦s3⟧ (750A) *habentes quid ipsius rei*:** "having something of the thing itself". *nebularum* is rendered "of the mists",
   kept apart from *nubes* "cloud" (glossary above).
4. **0018 ⟦p1⟧ ⟦s9⟧ (750B–C) *nullo nostrum in medio existente manifesto*:** "none of us existing manifest in the middle", close to the
   words. *nostrum* is the genitive of *nos*. *lunam plenam, umbram non posse facere* is rendered "for the full moon not to be able to
   make a shadow".
5. **0018 ⟦p1⟧ ⟦s10⟧ (750C):** *conversio lunae* is rendered "a turning of the moon" (glossary above). The plate's comma after *lunae*
   is followed, not the TEI's point.
6. **0018 ⟦p2⟧ ⟦s3⟧ (751A) *ut quid significat quod quid est secundum quod triangulus est*:** construed as printed: "as, what signifies
   what it is according as it is triangle".
7. **0018 ⟦p2⟧ ⟦s5⟧ (751B) *una quidem igitur terminus est termini, quae dicta est*:** *terminus* keeps §0's "term" (the definition, as
   0017's "the present modes of terms"): "one, then, indeed, is a term of term, the one which has been said".
8. **0018 ⟦p2⟧ ⟦s10⟧ (751C) *casu differens a demonstratione*:** "differing by case from demonstration". *positio est ipsius quid est*
   is rendered "a position of what it is" (§0).
9. **0018 ⟦p2⟧ ⟦s12⟧ (751C):** the *Amplius autem* run has no main verb as printed. It is rendered as printed, and not completed.
10. **0019 ⟦p2⟧ ⟦s1⟧ (751D) *quarta vero cujus gratia omnes hae per medium monstrant*:** *monstrant* is active: "the fourth, that for the
    sake of which: all these exhibit through the middle". *opinamur* is rendered "we opine" (§0).
11. **0019 ⟦p2⟧ ⟦s4⟧ (751D–752A) *media [0752A] duorum rectorum*:** printed *me-|dia* across the column break (p381). Rendered "the
    middle [0752A] of two right angles" (§0 *medium*), not "half". ⟦s5⟧'s *dimidium* is "the half". Nothing supplied.
12. **0019 ⟦p2⟧ ⟦s7⟧ (752A) *in Sardes cum Erethriis commiserunt*:** *Erethriis* is printed with *h* (p381). The name is kept in the
    printed form, "Erethrians", as stint 2's *Anarcharsis*. *Sardes* is rendered "Sardis". *committere* is rendered "to attack".
13. **0019 ⟦p2⟧ ⟦s8⟧ (752A–B):** the scheme is kept to the plate's commas. *debellaverunt enim prius injustos* is rendered "for they made
    war upon those first unjust"; *debellari prius incipientes* "those beginning first are warred upon".
14. **0019 ⟦p2⟧ ⟦s13⟧ (752B–C) *in eo quod est post coenam ambulat*:** the finite *ambulat* inside the phrase is printed thus (p381). The
    English sets the phrase in quotation marks, "after supper he walks", so that it stands. That is punctuation only; nothing is
    supplied. *juxta os ventris* is rendered "beside the mouth of the belly".
15. **0019 ⟦p2⟧ ⟦s15⟧ (752C) *hoc sic habere*:** "to be disposed thus" (§0 *se habere*).
16. **0019 ⟦p2⟧ ⟦s19⟧ (752D) *sizire*:** printed on both printings (our scan p381; second printing p372). It is the Greek verb for
    "to hiss" in Latin letters. Per §0 it is kept italic as printed: "it is necessary to *sizire* and to sound". Not a defect of type;
    nothing fired.
17. **0019 ⟦p2⟧ ⟦s20⟧ (752D) *in constantibus*:** "in things that consist".
18. **0019 ⟦p2⟧ ⟦s26⟧–⟦s27⟧ (753A) *Ut propter quid factus est defectus*; *Ut quid est crystallus*:** both are printed as statements, with
    no question mark (p382). The English sets none: "As: wherefore the eclipse has come about, …"; "As: what crystal is, …".
19. **0019 ⟦p2⟧ ⟦s28⟧ (753B) *factus est autem facto, erit autem futuro b*:** the ablatives absolute are rendered "*b* having come
    about", "*b* being to come". *defectus caloris penitus* is rendered "a failing of heat thoroughly" (stint 5's *defectus* split).
20. **0020 ⟦p1⟧ ⟦s2⟧ (753C) *quare quoniam hoc verum est dicere factum esse, hoc verum est dicere factum esse posterius*:** printed
    without a negation (p382, left column). It is rendered as printed, and nothing is supplied. *principium autem et horum quae facta
    sunt* is rendered "and the beginning too is of these things which have come about" (glossary above).
21. **0020 ⟦p1⟧ ⟦s4⟧ (753C) *sed futurum esse, et esse, non contingit simul esse genitum*:** "but to be about to be, and to be, cannot be
    generated at once".
22. **0020 ⟦p1⟧ ⟦s7⟧ (753D) *Termini enim sunt atomi*:** *terminus* is rendered "boundary" (§0's split: the limits set beside points);
    *atomi* "atoms".
23. **0020 ⟦p1⟧ ⟦s11⟧ (753D) *necesse enim et in his mediam, et primam immediata esse*:** feminine *mediam, primam* with the neuter
    plural *immediata*, printed thus (p382). Rendered "that the middle, and the first, be immediate".
24. **0020 ⟦p1⟧ ⟦s12⟧ (754A) *necesse est a prius fuisse*:** *a* is set in roman, not italic, on both printings (our scan p382; second
    printing p373). It is the term letter, and the English sets it italic with the others (§1).
25. **0020 ⟦p1⟧ ⟦s13⟧ (754A) *Si autem accipiens aliquod medium stabit alicui immediatum, an semper extra cadet*:** *si … an* is rendered
    "whether … or": "But whether one, taking some middle, will come to a stand at something immediate to something, or will it always
    fall outside".
26. **0020 ⟦p1⟧ ⟦s14⟧ (754A–B):** the segmenter ran two Latin sentences together across [0754B] (*Similiter autem est … prius a erit.*
    and *Similiter autem et infinita …*). The English keeps both under the one id, per §1. *decisio* is rendered "cutting".
27. **0020 ⟦p1⟧ ⟦s16⟧ (754B) *factos necesso est*:** the TEI has *necesso*. On our scan p382 (right column) the word's last letter is
    heavily inked and cannot be told as *e* or *o* at a 300-dpi zoom. The second printing p373 prints *necesse*, clean. As stint 4's 738D
    *hoe*, the English renders *necesse*, "it is necessary", and nothing is fired. Patch *necesso* → *necesse* filed as pending.
    *et factum esse hoc propter quid est* is rendered "and that this has come about, wherefore it is:", with no question mark, as printed.
28. **0020 ⟦p2⟧ ⟦s1⟧ (754C) *ostensum autem est hoc imprimis*:** "this was shown in the first place". *converti est* is rendered "it is
    possible to be converted" (§0 *est* + infinitive).
29. **0020 ⟦p2⟧ ⟦s3⟧ (754C) *quare circulo circuivit*:** "wherefore it has gone round in a circle".
30. **0021 ⟦p1⟧ ⟦s4⟧ (755A) *quaecunque insunt quidem unicuique universaliter, at non vero et alii*:** printed with *non* (our scan p383,
    left column). The negation is carried: "but indeed not, and also in another". The sense wanted is "but also in another"; the *non* is
    not removed (7a).
31. **0021 ⟦p1⟧ ⟦s8⟧ (755B) *Horum enim unumquodque illa quidem imparibus omnibus insunt*:** the change of subject is kept: "For of these,
    each: those indeed are in all the odd".
32. **0021 ⟦p1⟧ ⟦s9⟧ (755B) *sic ex necessitate quidem erit trinitas haec*:** "thus from necessity indeed the trinity will be this".
33. **0021 ⟦p1⟧ ⟦s10⟧–⟦s11⟧ (755B–C) *trinitatis esse*:** "the to be of the trinity". *sic demonstratorum quidem, illi esse erit* is
    construed as printed: "so, of the things demonstrated indeed, to that it will be its to be".
34. **0021 ⟦p1⟧ ⟦s13⟧ (755C–D) *propterea quod principium est omnium [0755D] definitio, et quod simplex est*:** "on account of the fact that
    the principle of all is [0755D] definition, and the simple". *passiones* "affections" (stint 2).
35. **0021 ⟦p1⟧ ⟦s14⟧ (755D) *ut tamen monstrant, dictum est prius*:** *ut* is taken as "how": "yet how they exhibit has been said before".
36. **0021 ⟦p1⟧ ⟦s16⟧ (755D) *Differt autem aliquid primum et posterius praedicamentorum praedicari*:** *praedicamentorum* keeps §0's
    "categories": "that of the categories the first and the later be predicated". *petere* is rendered "to postulate" (§0 *petitio*).
37. **0021 ⟦p1⟧ ⟦s17⟧ (756A) *sed pennatum, animal omne*:** "but winged animal, every one", with the plate's comma.
38. **0021 ⟦p1⟧ ⟦s25⟧ (756C) *si sint opposita quibus nihil interest*:** "if they are opposites between which there is nothing".
39. **0021 ⟦p1⟧ ⟦s30⟧ (756D) *quoniam neque plus hoc opponitur*:** "since neither is more opposed to this", close to the words.
40. **0021 ⟦p1⟧ ⟦s31⟧ (756D) *neque deficit nihil*:** both negations are carried: "nor is nothing lacking" (7a). The sense is "nothing is
    lacking".
41. **0021 ⟦p1⟧ ⟦s33⟧ (757A) *in similia, et indifferentia … quousque in unam conveniant rationem*:** *indifferentia* is rendered
    "undiffering"; *conveniant* "fit together" (stint 2 *convenire* "to fit").
42. **0021 ⟦p1⟧ ⟦s37⟧ (757B) *non tolerare injuriati*:** "not to tolerate, being wronged".
43. **0021 ⟦p1⟧ ⟦s39⟧ (757B) *si jam indifferentes esse, et fortunati, et infortunati*:** the infinitive has no governing verb as printed
    (p384). Rendered "if now to be indifferent, both fortunate and unfortunate", and not completed. *intendas* is rendered "thou mayest
    attend" (Pattern 17).

### Polarity read (7a), chunks 0018–0021

The negators were counted per stamp (Latin against English), by script, then read by eye. Every count difference is construction:

- *sine* → "without" is not counted on the Latin side: 0018 ⟦p1⟧ ⟦s2⟧, ⟦s15⟧, ⟦p2⟧ ⟦s1⟧; 0020 ⟦p1⟧ ⟦s14⟧, ⟦p2⟧ ⟦s7⟧; 0021 ⟦s15⟧, ⟦s22⟧.
- 0020 ⟦p1⟧ ⟦s2⟧ *neque … aut* → "neither … nor".
- 0021 ⟦s10⟧ *nisi* → "unless" (not counted by the script).

The double negations kept as printed are cruces 30 and 40. No negation was dropped or added.

### Clean sentences

Every stamp in 0018–0021 not named in a crux above construed as printed without a choice worth recording.

## Stint 7 (chunks 0022–0024)

**Stint 7 (C4g, Opus, 2026-12-03/04).** Translated chunks **0022–0024** (cols 757B–762B, 1,976 Latin words, Lib. II capp. XV–XVIII, the
end of the work). §0–§2 and stints 2–6 are kept unchanged. Collated word by word at the plate on our scan pp. 384 (left column from CAPUT
XV, 757B; the right column whole, 758A–D; everything above CAPUT XV is stint 6's), 385 (whole page, 759A–760D) and 386 (upper half only,
761A–B and 762A–B, to *ad rem omnem.* above the double rule; *AN. MANL. SEV. BOETII / INTRODUCTIO AD SYLLOGISMOS CATEGORICOS.* below it is
C7, 7787, and was not collated). Corners read first on every page: 757/758, 759/760, 761/762 (both blotted on p386; fixed by the sequence and
by the second printing's p377, which reads 761/762 clean). p386's running head is C7's *INTRODUCTIO AD SYLLOGISMOS CATEGORICOS* (head only).
Second printing (`pl064-w2`, page = (col − 7)/2, as §2) read at its corners and consulted at each site below: p375 (757/758), p376
(759/760), p377 (761/762); its running head misprints *PRIORUM* on p375 and p377 (head only).

**Apparatus fired in 0022–0024: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).** One E11 site
(760A), already construing in the TEI: no patch, no marker. No text fault pending. Three band observations filed in
`data/briefs/7773-PENDING-TEI-PATCHES.md`. No foot notes on pp. 384–386 (p386's foot is C7's text; nothing keyed into ours), no Greek type,
no figures, and no paragraph break the TEI lacks.

`verify-english 7773`: **PASS** for the whole work (25 chunks).

### Glossary additions (stint 7)

| Latin | English | note |
|---|---|---|
| *aequivocatio* | equivocation | 757C, after §0 *aequivocus* "equivocal" |
| *metaphora / methaphora* | metaphor | 757C. *methaphoris* is printed with *h* once on both printings (p384, p375); attested elsewhere in the PL TEI, so a spelling, not a defect |
| *decisio; divisio* | cutting; division | 757D, after stint 6's *decisio* "cutting" |
| *propositum* | thing proposed | cap. XVI–XVII |
| *inhaerere* | to inhere | 758A |
| *analogum; analogia* | the analogous; analogy | §0 |
| *spina; os* | spine; bone | 758A |
| *status contrarius* | contrary state | 758A *contrarii status* |
| *resonare; iris; repercussio* | to resound; rainbow; repercussion | 758B |
| *subalternus* | subaltern | 758B |
| *hibernus (hibernior)* | wintry (more wintry) | 758B |
| *deficere; defectus* | to be eclipsed (the eclipse cases, cap. XVII); to fail (758B, the waning moon at month's end) | split by sense, as stint 5's *defectus* |
| *folio fluere; folia fluunt; fluens folio* | to shed leaf; leaves are shed; shedding leaf | cap. XVII. Kept apart from *folia cadere* "leaves falling" (758C) |
| *causatum* | the caused | 758B |
| *densitas; densari* | thickness; to be thickened | 759B, 759D, after stint 4's *densetur* |
| *commutabiliter* | interchangeably | 759B. Kept apart from stint 1's *communicabiliter* "communicably" |
| *augmentum* | increase | 759C, after *augere* "to increase" |
| *consequi; consecutio* | to follow; following | 759C, 759D |
| *cholera* | choler | 760A |
| *volatilia; quadrupedia* | flying things; quadrupeds | 760A |
| *mansio* | abiding | 760D *mansio sensibilis* "a sensible abiding" |
| *connaturalis; judicativus* | connatural; judicative | 760D |
| *certitudo* | certitude | 760D |
| *addiscere; praeexistens* | to learn; pre-existing | 760C |
| *generatio; ens* | generation; being | 761A |
| *eversio* | rout | 761A |
| *impartibilis* | impartible | 761B, after stint 6's *partibilis* "partible" |
| *falsitas* | falsity | 762A |
| *ratio* (760D, 762A) | reason | §0's split: the faculty formed from memory (*fieri rationem*) and *ut opinio: et ratio*, *cum ratione*. "account" holds where it is the defining speech (757D *eadem est ratio*, 759B *ratio extremi*, 759D *ratio primi extremi*, *ratio fluendi foliis*) |

### Observed at the plate, no change

- **757D *in quibus autem sunt c d e*:** our scan p384 (left column, fourth line from the foot) prints the first letter ink-filled; *c* or *e*
  cannot be told at 600 dpi. The second printing p375 prints an open *c* (no eye) before *d e*. The TEI's *c* stands; nothing fired.
- **758C *Si enim non, aliqua*:** a mark after *non* on our scan p384 at the right margin looks like a semicolon under heavy ink; the second
  printing p375 has a comma, as the TEI. The TEI comma is kept.
- **759A *sed. non hoc per illud*:** a speck after *sed* on our scan p385; the second printing p376 sets *sed, non*. Punctuation only.
- **760B *demonstrativa*** is printed `demoiistrativa` (worn type) on our scan p385; the TEI's word is what the type carries.
- **760A *non omni sit e?*:** the second printing p376 sets *non omni sit? e?*, its own extra point. Our scan (= TEI) construes.
- **Bands:** every band in 757C–762B falls on the TEI's anchor line, with three line-end placements filed as observations (as stint 6's
  755D): [0758C] (*ut si [0758C] folia*), [0758D] (*In f [0758D] igitur*), [0759D] (*similiter [0759D] est*). [0757D] stands at the
  start of cap. XVI's text, with the gutter letter beside the head's last line *tum habere.*; 0024 ⟦p1⟧ ⟦s1⟧ [0760C] stands alone after the
  CAPUT XVIII head, the letter C beside *sit habitus.*, as earlier stints record for lone anchors. Nothing in the English moves.

### Cruces, chunks 0022–0024

1. **0024 ⟦p1⟧ ⟦s1⟧ [0760C]:** a lone-anchor paragraph, kept as in the Latin (one English stamp per Latin stamp).
2. **0023 ⟦p1⟧ ⟦s23⟧ (760A) *quoniam in quo est e sit a, omni*: E11 site.** Our scan p385 (right column, eighth line) prints an italic
   **c** here, open, no eye (600 dpi), beside a clean *e* two lines below (*sit e?*). The second printing p376 prints *e*, clean, and the TEI
   has *e*. The TEI already carries the reading the scheme needs (*e* is the term of ⟦s22⟧), so there is no patch and no marker, as stint 4's
   735B. The English follows *e*.
3. **0022 head (CAPUT XVI) *Anatomen*:** kept in the printed form (§0). Inside the italic subtitle it is set roman, so that it still stands
   apart: "*That* anatomen *and analogy have weight for problems to be bounded.*" *terminandis problematis* "for problems to be bounded"
   (§0 *terminus* "boundary").
4. **0022 ⟦p1⟧ ⟦s1⟧ (757B–C) *in universalia [0757C] ascendere*:** the English keeps the verb after the anchor, as the plate sets it: "from the
   singulars into the universals [0757C] ascend".
5. **0022 ⟦p1⟧ ⟦s3⟧ (757C) *oportet syllogizari inesse, sic et in terminis clarum*:** "one must syllogize being in, so also in terms
   clarity", no verb supplied for the second member. *sit … definiri* "it is possible to define" (§0 *est* + infinitive). *ut simile non
   omne* "as the like not every one". *timentem ne* "fearing lest": *ne* is not a negation in sense (7a read).
6. **0022 ⟦p1⟧ ⟦s4⟧ (757C) *neque definire metaphoris, neque quaecunque dicuntur in metaphoris*:** the second member has no verb of its own;
   "nor whatever things are said in metaphors", with *definire* understood from the first.
7. **0022 ⟦p2⟧ ⟦s7⟧ (758A) *et non utrobique dentes esse*:** "and that teeth are not on both sides". *item habere cornua quibus sequitur* is
   rendered "again, in which things having horns follows", as printed.
8. **0022 ⟦p2⟧ ⟦s8⟧ (758A) *unum enim accipere non est idem, quod oportet vocare seipsum, et spinam, et os*:** construed as printed: "for to
   take one is not the same, which one must call itself, both the spine and the bone". Nothing supplied.
9. **0022 ⟦p2⟧ ⟦s9⟧ (758A–B) *ex quo aliorum aut aliter sunt*:** "from that which they are of others or otherwise", close to the words.
10. **0022 ⟦p2⟧ ⟦s10⟧–⟦s11⟧ (758B):** the plate's question marks inside the sentences are kept. *luna deficit* "the moon fails" (glossary
    split).
11. **0023 ⟦p1⟧ ⟦s1⟧ (758B–C) *ut si hujus est lata habere folia*:** "as, if of this it is to have broad leaves": the cause of the one and of
    the other, kept as printed.
12. **0023 ⟦p1⟧ ⟦s3⟧ (758C) *c autem inest b*:** printed thus on both printings (p384, p375): "and *c* is in *b*". The scheme is rendered as
    printed (the sense wanted is *b* in *c*), nothing corrected, as stint 2's crux 30.
13. **0023 ⟦p1⟧ ⟦s4⟧ (758C) *est … demonstrare*:** "it is possible to demonstrate" (§0).
14. **0023 ⟦p1⟧ ⟦s6⟧ (758D) *omne enim fluens folio, latum est folium habens*:** "everything shedding leaf is having a broad leaf", the
    participle kept.
15. **0023 ⟦p1⟧ ⟦s7⟧ (758D) *Si autem non contingit casus esse ad invicem*:** the *si* clause has no apodosis as printed, as stint 1's crux
    12. *casus* "cases" (stint 6). Not completed.
16. **0023 ⟦p1⟧ ⟦s8⟧ (758D) *quia, quoniam quidem terra in medio est cognovit*:** "of the that: that the earth is in the middle indeed he has
    come to know". *quoniam* is "that" (§0).
17. **0023 ⟦p1⟧ ⟦s9⟧ (758D–759A) *Quod autem non, deficere causa sit in medio esse, sed hoc, deficiendi*:** the *non* is carried as "it is not
    so". *inest quod est in medio* "that which is in the middle is in". *cognoscetur* "will be come to know" (§0 *cognoscere*).
18. **0023 ⟦p1⟧ ⟦s10⟧ (759A) *rem omnem esse*:** "that the whole thing be"; likewise 0024 ⟦p2⟧ ⟦s20⟧ *ad rem omnem* "towards the whole
    thing" and *omne* "the whole". *et in c alio primo* "and in *c*, another, first".
19. **0023 ⟦p1⟧ ⟦s12⟧ (759B) *est folio fluere*:** the bare *est* is kept as "to shed leaf is", parallel to *oportet esse densitatem*. Not §0's
    "it is possible", which would change the claim.
20. **0023 ⟦p1⟧ ⟦s13⟧ (759B) *an siquidem per se demonstretur, aut non secundum signum aut accidens? non potest esse.*:** the plate's question
    mark is kept: "or, if indeed it is demonstrated per se, or not according to sign or accident? it cannot be."
21. **0023 ⟦p1⟧ ⟦s14⟧ (759B) *Ratio enim extremi, medium*:** no verb, as printed: "For the account of the extreme, the middle".
22. **0023 ⟦p1⟧ ⟦s15⟧ (759B–C) *ut propter quid commutabiliter, analogum*:** "as the wherefore interchangeably, analogous" (glossary).
23. **0023 ⟦p1⟧ ⟦s17⟧ (759C–D) *ut quatuor aequales qui sunt extra … quaecunque enim, quatuor aequales qui sunt extra, et medium similiter
    [0759D] est*:** "the four equal which are outside", as stint 4's crux 15 (nothing supplied); the second member keeps the plate's commas.
24. **0023 ⟦p1⟧ ⟦s18⟧ (759D) *et excellit, et ficui, et excellit*:** "and passes beyond" (stint 5 *excellere*). *si vero accipias* "if thou
    takest" (Pattern 17). *omnes scientiae* is plural: "all the sciences" (§0).
25. **0023 ⟦p1⟧ ⟦s20⟧ (759D–760A) *cui unumquodque quidem non convertitur*:** "that with which each indeed is not converted".
26. **0023 ⟦p1⟧ ⟦s23⟧ (760A) *sed non eisdem specie*:** the dative plural is kept: "but not for things the same in species".
27. **0023 ⟦p1⟧ ⟦s24⟧ (760A) *Ut longae vitae quadrupedia, non habere choleram causa est, volatilia autem, sicca esse aut altera aliqua*:**
    the nominatives are kept with the plate's commas: "As, of long life, quadrupeds: not to have choler is the cause; but flying things: to
    be dry, or some other things".
28. **0024 ⟦p2⟧ ⟦s1⟧ (760C) *dubitantibus primum*:** "for those doubting first". *quis est cognoscens habitus* "which is the habit that comes
    to know them".
29. **0024 ⟦p2⟧ ⟦s5⟧ (760C–D) *ex non [0760D] praeexistenti cognitione*:** "from a not [0760D] pre-existing cognition", the anchor where the
    plate sets it. *in demonstratione diximus* "we said in demonstration".
30. **0024 ⟦p2⟧ ⟦s6⟧ (760D) *neque habere possibile est (neque ignorantibus) et neque non habentibus habitum fieri*:** all four negations
    carried, Migne's parenthesis kept: "neither is it possible to have them (nor for those who are ignorant), and that neither for those not
    having one does a habit come to be" (7a).
31. **0024 ⟦p2⟧ ⟦s9⟧ (760D–761A):** a long run kept to the plate's commas. *nec est in his cognitio* "nor is there cognition in these", which
    carries the *nec*. *in quibus autem inest sentientibus habere* "but in those in which it is in them, as they sense, to have". *quamdam sit
    fieri rationem* "it is possible for a certain reason to come to be" (glossary *ratio*).
32. **0024 ⟦p2⟧ ⟦s14⟧ (761A) *quousque in principium veniant*:** *principium* is the starting formation: "until they come to the beginning"
    (stint 6's split, "beginning").
33. **0024 ⟦p2⟧ ⟦s15⟧ (761A–B) *Quod autem dictum est, ante, sed non clare dictum [0761B] est*:** the plate's comma after *est* is kept: "And
    what has been said, before, but has not clearly been said [0761B]". *sensus autem universalis est* "but sense is universal", the
    adjective as printed. *non Calliae hominis* "not of Callias the man".
34. **0024 ⟦p2⟧ ⟦s16⟧ (761B–762A) *quousque uti impartibilia stent et universalia*:** *uti* is rendered "as it were": "until, as it were, the
    impartibles stand, and the universals". *Iterum in his statur* "Again, in these a stand is made" (stint 3).
35. **0024 ⟦p2⟧ ⟦s18⟧ (762A) *alii recipiunt falsitatem, ut opinio: et ratio*:** the plate's colon is kept. *nihil est scientia certius aliud
    genus quam intellectus* is construed with both comparatives: "there is nothing more certain than knowledge, another genus, than
    understanding".
36. **0024 ⟦p2⟧ ⟦s19⟧ (762A) *nihil verius contingit esse scientia quam intellectum*:** the ablative *scientia* and *quam intellectum* both
    kept: "it is possible for nothing to be truer than knowledge than understanding".
37. **0024 ⟦p2⟧ ⟦s20⟧ (762A–B) *quare neque scientiae scientia*:** no *principium* in the second member, both printings: "wherefore neither of
    knowledge, knowledge". Nothing supplied. The *si igitur* clause follows the anchor as printed.

### Polarity read (7a), chunks 0022–0024

The negators were counted per stamp (Latin against English), by script, then read by eye. One count difference remains, and it is
construction: 0022 ⟦p1⟧ ⟦s3⟧ *timentem ne* → "fearing lest" (*ne* after a verb of fearing is not a negation in sense). The multiple
negations kept as printed are cruces 17 and 30. No negation was dropped or added.

### Clean sentences

Every stamp in 0022–0024 not named in a crux above construed as printed without a choice worth recording.

## Orchestrator, after the blind read (2026-12-04)
- **744B (0015 ⟦p3⟧ ⟦s2⟧), OUR defect, fixed.** *aut propter id quod amici sunt, quia inimici ejusdem sunt* parallels the first example of
  the sentence: *propter id quod* names what is explained, *quia* gives the middle. Was "on account of the fact that they are friends, that
  they are enemies" (middle and extreme swapped, against ⟦s3⟧); now "or that on account of which they are friends: that they are enemies of
  the same man". Supersedes crux 13's construal.
- **725D (0006 ⟦p1⟧ ⟦s11⟧), crux 31 expanded:** with the plate's commas the English says the wherefore IS shown in the non-convertible case,
  which contradicts ⟦s3⟧ and *etenim in his … non propter quid*. The sense wants *propter quid non. Amplius in quibus …*. Plate p368 prints
  the commas as the TEI; the English stays with the plate. A polarity site of the printed Latin.
- 731B *inconvertibilibus*, 753C *factum esse posterius*, 755A *at non vero*: confirmed as polarity sites of the printed Latin (cruces 15, 20, 30).
- *nihil … contingit esse* / *nihil erit accipere* (728B, 729C, 762A): reworded "nothing can …" (was "it is possible for nothing to …",
  which weakens the claim).
- Doubled negatives (*neque … non*, *neque … nullo*) are carried as printed throughout (convention); 726A *neque b in c nullo est* reads as
  an affirmative in English and contradicts *non igitur respirat paries* (crux 33).

- **Wilson 2026-12-04:** doubled negatives stay literal (convention kept); 726A, where the English reads as an affirmative, marked `[cj: *neque*; read *quare b in c nullo est*, "wherefore *b* is in no *c*"]`.

- **Wilson 2026-12-04: printed reversals take `[cj:]`.**
  - 0006 ⟦p1⟧ ⟦s11⟧ (725D): `[cj: *propter quid, non amplius*; read *propter quid non. Amplius*, "but not the wherefore. Further"]` (the plate's comma puts the negation on *amplius*; ⟦s3⟧ and *etenim in his … non propter quid* refute it).
  - 0006 ⟦p1⟧ ⟦s16⟧ (726A): already marked `[cj: *neque*; …]` (above); not touched.
  - 0009 ⟦p1⟧ ⟦s14⟧ (731B): `[cj: *inconvertibilibus*; read *in convertibilibus*, "with convertibles"]` (the same sentence: *in aeque praedicabilibus*, *omnia ad omnia sic similiter*).
  - 0021 ⟦p1⟧ ⟦s4⟧ (755A): `[cj: *at non vero et alii*; read *at vero et alii*, "but also in another"]` (the sentence's own examples: *sed et non trinitati*, *et in plus est … quinario inest*).
  - 0020 ⟦p1⟧ ⟦s2⟧ (753C) *factum esse posterius*: not marked: the printed Latin is not reversed; *neque enim … erit tempore, quare …* carries the negation over the *quare* clause ("it will not be, in any time, such that …"). The English's comma ("will it be, wherefore, …") makes the clause read as a positive assertion against ⟦s3⟧: an English construal for Wilson, not a `[cj:]`.
  - 0015 ⟦p3⟧ ⟦s2⟧ (744B): our defect, already fixed (above); no marker.
  - Doubled negatives (cruces 13, 33, 39, 40, 42 etc.: 722C, 727B, 749C, 756D, 760D): not marked under the convention kept above; Latin reinforcing negatives, not printed reversals.
- **Wilson 2026-12-04:** 749C (0017 ⟦s17⟧) and 756D (0021 ⟦s31⟧), doubled negatives that read as affirmatives in English, marked as 726A.
- **Orchestrator 2026-12-04, OUR defect fixed:** 753C (0020 ⟦s2⟧) *neque enim … erit tempore, quare …*: the negation governs the *quare* clause; "will it be, wherefore, since …" read as a positive claim against ⟦s3⟧. Now "will it be so that, since …".
