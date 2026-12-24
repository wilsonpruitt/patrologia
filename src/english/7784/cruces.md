# *De divisione* (text 7784, work 2791; PL 64.875D–892A), cruces

Printed by Migne among the logical works of Boethius (running heads *AN. MANL. SEV. BOETII* / *LIBER DE DIVISIONE.*; title block
*AN. MANL. SEV. BOETII / LIBER DE DIVISIONE.*). Genuine Boethius by current scholarship; an English translation exists (Magee 1998),
so the badge is "New" and nothing here touches it.
Stint 1 (C1a, Opus, 2026-12-03): plate read of the whole work (all nine pages, three copies, two printings) for paragraph breaks,
notes, Greek and figures; one TEI patch; chunk; sentence anchors (stamped once, 337 sentences); sentences s1–s183 of chunk 0000
(cols 875D–884A, 3,190 of 6,227 Latin words, 51%) translated and collated word by word at the plate (cols 875D–884D read).
Stint 2 appends below under its own heading and KEEPS §0–§2.

**Apparatus fired in s1–s183: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**

## ⚠ ONE CHUNK: the plate runs on for the whole work (read this first)

Both printings of PL 64 set *De divisione* as **one paragraph** from 875D to 892A: after the indented opening line (*Quam magnos*),
no indented first line and no short last line anywhere in its seventeen columns (every column checked by eye and by a line-geometry
scan: first printing, our scan pp. 445–451 and the third copy's pp. 444–445; second printing pp. 433–441). The TEI's single `<p>` is
therefore faithful, no paragraph patch was written (never invent a break), and the chunker emits **one chunk of 6,230 words** (`0000`,
875D–892A), stamped as one `⟦p1⟧` with `⟦s1⟧`–`⟦s337⟧`. This is a printed paragraph over 1,600 words, and it stays whole.
So the stints split **by sentence, not by chunk**: `src/english/7784/0000.md` holds the frontmatter, the head and `⟦p1⟧ ⟦s1⟧`–`⟦s183⟧`
(ending at 884A, *si speciebus et differentiis vocabula non deessent.*, the close of the discussion of contraries and two-term
division). **Stint 2 APPENDS `⟦s184⟧` (*Quartam vero oppositionem [0884B] diximus*) onward to the end of the same paragraph line**, so
the file stays ONE paragraph (`⟦p1⟧` must not be repeated or a second paragraph opened). `verify-english` fails until stint 2
completes the paragraph.

## ⚠⚠ THE SCAN: our copy LACKS cols 859–878 (the brief's page map did not hold at the start)

- `raw/scans/pl064/pl064.pdf` (archive.org `patrologiaecurs16goog`): **p443 = cols 855/856, p444 = 857/858, p445 = 879/880** (corners
  read). The leaves for cols 859–878, including the work's first two pages (875D–878D), are **not in our scan**. From p445 on,
  **PDF page = (column + 11)/2** holds: p445 879/880, p446 881/882, p447 883/884, p448 885/[886: right corner not printed],
  p449 887/888, p450 889/890, p451 891/892.
- Cols 875D–878D were read on a **third copy**, downloaded this stint to scratch ONLY (not to `raw/`): archive.org item
  `PatrologiaLatina`, file *Patrologia Latina Vol. 64.pdf* (106.7 MB, 828 pp.), a Google scan of the **first printing** (same type and
  same setting as our scan: its p446 = 879/880 is line for line our p445). **PDF page = (column + 13)/2**: p444 = 875/876 (work begins
  under its title at the foot), p445 = 877/878. Corners read on both.
- **Second printing** `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`: **PDF page = (column − 9)/2** (p433 = 875/876, p435 = 879/880,
  p436 = 881/882; corners read). A different typeface but the **same line setting** as the first printing in these columns (the
  brief's "different setting" was not observed here). Its p434 (877/878) **clips the left margin** of col 877 (about ten characters per
  line lost), so col 877 rests on the third copy for every letter.
- **The TEI's copy-text is the FIRST printing** in this work: at every differing site (875D *necessariam*, 880D *debili|ate*, 882C
  *vere*) the TEI has the first printing's reading.
- ⚑ Orchestrator: if the third copy is to be kept as a witness, it must be put on disk under `raw/scans/` deliberately; this stint did
  not do that.

## Titles and bounds (reported, NOT changed)

- **Plate head (first printing, third copy p444; second printing p433):** a full-width rule closing *De syllogismo hypothetico*, then
  `AN. MANL. SEV. BOETII / LIBER DE DIVISIONE.`, then the first lines at the foot of cols 875 and 876 (875D / 876D).
- **Our TEI head:** `De divisione` → English head `## On Division`. Wilson decides the site title and byline.
- The work ends at **892A** (*diligenter expressimus.*) on p451, above the rule and title block of *Liber de diffinitione* (7782,
  which begins 891B). Its last column-pair is 891A / 892A: the top band of both columns of p451.

## §0. GLOSSARY (whole work; read ahead in all the Latin; stint 2 keeps these renderings)

One English rendering per term. Where a term is split, the test is stated; do not add a third.

| Latin | English | note |
|---|---|---|
| *divisio; dividere* | division; to divide | the work's title and spine |
| *partitio; partiri* | partition; to partition | 878A *aequivocationis partitio* "the partition of equivocation"; 877A *utilitatem … partiendi* "the usefulness of partitioning"; 891D *partitionibus* "partitions" |
| *distributio; distribuere* | distribution; to distribute | *generis distributio*, *vocis distributio*; 885B *distribuimus* |
| *sectio; secare* | section; to cut | *recipit sectionem* "receives a section"; *accidens in accidentia secamus* "we cut an accident into accidents" |
| *separare* | to separate | |
| *sejungere* | to sever | 879B *sejungitur*, 881B, 881D |
| *disjungere* | to disjoin | |
| *segregare* | to segregate | 878D *segregentur*, 885A *segregavit* |
| *disgregare; disgregatio* | to set apart; setting apart | 884C *generis disgregationem*, 884D *disgregemus*, 891A, 892A *disgregare* |
| *discernere; discretio* | to distinguish (to discern, where it means judging: 881D *discernere difficultas*); discrimination | 878A *ambiguitatis discretio* "the discrimination of ambiguity" |
| *solvere; resolvere* | to resolve | 877C *resolvimus*, 879C *solvamus*; 887C *totum solvatur in partes* |
| *dissipare* | to scatter | 888C |
| *genus · species · differentia · proprium · accidens* | genus · species · difference · property · accident | as 7782 and Tier B (7780/7786); *genus* stays "genus" even where it means "kind" (883C *aliud oppositionis genus* "another genus of opposition", 881B *ex eo sunt genere* "of that genus"), because the work's own subject is the genus |
| *proprius, -a, -um; proprietas* | proper; proper character | as 7782; *proprias significationes* "proper significations"; *proprietates partesque* "proper characters and parts" |
| *totum; pars* | whole; part | *totus homo* "the whole man" |
| *vox* | utterance | **differs from 7782's "word"**, because here *vox* is the GENUS of the name (886C *sumo ejus genus quod est vox*; 887B *a caeteris sonis*: an utterance among sounds) and the thing divided into significations; "word" is kept for *vocabulum* |
| *vocabulum* | word | *nullo vocabulo nuncupatur* "is called by no word"; *habitus vocabulo* "with the word of a habit" |
| *nomen; verbum* | name; verb | *nominibus verbisque* "of names and verbs"; *nomen* "name" also where it means "noun" (886C ff.) |
| *oratio* | speech | as 7782; *pars orationis* "part of speech"; *oratio jam nominibus verbisque composita* "a speech already composed of names and verbs" |
| *significatio; significare; significans* | signification; to signify; signifying | |
| *significativus* | significative | *vox significativa* "a significative utterance" |
| *significantia* | significance | 889C *per significantias* |
| *designare; designativus* | to designate; designative | 889D |
| *aequivocus; aequivocatio* | equivocal; equivocation | |
| *univocus* | univocal | |
| *ambiguus; ambiguitas* | ambiguous; ambiguity | |
| *amphibolus* (*amphibola*) | amphibolous | 878A, 890A; the Greek ἀμφιβολίαν stays Greek |
| *oppositio; opposita* | opposition; opposites | |
| *contraria; contrarius; contrarietas* | contraries; contrary; contrariety | |
| *privatio; privare* | privation; to deprive | |
| *habitus* | habit | Aristotle's pair *habitus et privatio* "habit and privation"; also 879D *virtus … habitus* and 885B *mentis habitus optimus* "the best habit of the mind": one word for both |
| *affirmatio; negatio* | affirmation; negation | |
| *contradictio* | contradiction | |
| *relatio; ad aliquid; relativus* | relation; relative to something; relative | 884B |
| *secundum se* | in itself | *secundum se divisio* "division in itself"; 883A *ipsa … secundum se* "itself, in itself" |
| *secundum accidens* | according to accident | |
| *per se; per accidens* | per se; by accident | 880D, 881A; *per se* also at 882A–B (*negatio per se*), one rendering |
| *differentiae consequentes (statim); relinquentes (statim)* | differences such as follow (at once); such as leave (at once) | 880D–881B; "those that follow", "those that leave", "of those that leave at once" |
| *substantia; substantialis* | substance; substantial | Tier B |
| *qualitas; quale (sit)* | quality; of what quality (it is) | 879B *quale sit animal homo* "of what quality an animal man is" |
| *quantitas* | quantity | |
| *materia; forma* | matter; form | |
| *compositio; componere; compositum* | composition; to compose; composite | |
| *conjunctio; conjungere; jungere* | conjunction; to join | |
| *terminus* | term | 883C ff. *duobus terminis* "by two terms"; 885B *sicut terminus* "like a term" (= a definition), as printed |
| *diffinitio / definitio; diffinire* | definition; to define | as 7782; both spellings as printed |
| *individuum* | individual | 886A |
| *placitum; positio* | pleasure; positing | *secundum placitum* "according to pleasure", *ad placitum* "at pleasure" (Wilson 2026-12-22, tier ruling; was "by convention"); *secundum positionem (hominum)* "according to (men's) positing"; *ad positionem consuetudinemque* "to positing and custom" |
| *consuetudo* | custom | |
| *natura; naturaliter* | nature; naturally | |
| *determinatio* | determination | 889A–B |
| *indigentia* | want | as 7782 (883C *indigentia quae saepe existit in nomine*) |
| *gemina; duplex; trina, triplex* | twin; double (twofold for *duplex modus*); threefold | 884A *gemina divisio* "a twin division", *fieret duplex* "would become double" |
| *Peripatetici; peripateticus* | Peripatetic | 875D *apud peripateticam disciplinam* "in the Peripatetic discipline"; 892A *peripateticae secta prudentiae* "the sect of Peripatetic wisdom" |

**The kinds of division, as named (one form each):** *divisio generis in species* "the division of a genus into species"; *totius in
partes* "of a whole into parts"; *vocis in significationes (proprias)* "of an utterance into its (proper) significations"; the three
*secundum accidens*: *subjecti in accidentia* "of a subject into accidents", *accidentis in subjecta* "of an accident into subjects",
*accidentis in accidentia* "of an accident into accidents". *Secundum se divisio* "division in itself" covers the first three.

## §1. CONVENTIONS

- **Greek.** Two words, both kept in Greek script exactly as the Latin uses them: 878A ἀμφιβολίαν (*quam Graeci ἀμφιβολίαν vocant*,
  the accusative kept, the Latin's own gloss *ambiguitatis discretio* rendered beside it); 885B τομεῖς (*quos Graeci vocant τομεῖς, nos
  divisiones possumus dicere*: the Latin glosses it itself, so the English gives the Greek and the Latin's "divisions", nothing more).
  Both read at 600 dpi on the first printing and agreeing with the TEI; no Greek patch.
- **Names as printed:** Andronicus (*Andronici, diligentissimi senis*), Plotinus, Plato's *Sophist* (*qui Sophistes inscribitur*),
  Porphyry, the *Categories* (*in Categorias*), Aristotle; Aristotle's *Categories* under its Latin name *Praedicamenta* is "the
  *Predicaments*" (883A, 883C), kept apart from 876D *Categorias* "the *Categories*"; *Physica* "the *Physics*", *Topica* "the *Topics*",
  *postremi Analytici* "the *Posterior Analytics*". Cato, Virgil, Cicero (877D) in English form.
- **Words cited as words.** Where the example turns on a Latin word or sentence that English cannot carry, the Latin is kept in italics
  and not glossed in the running text: 877D and 879A *canis* (dog: the four-footed animal, the Dog Star at Orion's foot, the sea dog);
  878A *caeruleus* (the sea dog's name); 878A *aio te, Aeacida, Romanos vincere posse* (Ennius's oracle, ambiguous between "thou canst
  conquer the Romans" and "the Romans can conquer thee"; any English order resolves it). Stint 2: 889C ff. *Graecos vicisse Trojanos*,
  890B *Canna*, 890C *pone, pone* and *queror / quaeror* take the same treatment where the point is lost in English; where the Latin
  itself spells out both senses (889C *unus putat quod Graeci Trojanos vicerint, alius quod Trojani Graecos*), render those.
- **Examples of division** are run on as printed (*animalium alia rationalia, alia irrationalia* → "of animals some are rational,
  others irrational"), no quotation marks added: the plate sets none.
- **The letter *a*** (883D) stays italic *a*, as printed.
- **Thou/you (Pattern 17, by number).** The generic second singular is still singular: 882C *dicis … docueris … feceris … cognosces*
  → "thou sayest … thou hast taught … thou hast done … thou wilt come to know". Stint 2: 887B *Videsne* "Seest thou", 888A *divides*
  "thou wilt divide", 889B–C *da mihi, quod dare debeas* "thou oughtest" (the singular is the plate's); *dicimus, dicamus* stay "we".

## §2. Stint 1 cruces (s1–s183, cols 875D–884A)

### Plate and printing sites

- **875D *Dicit enim fore necessariam generis, speciei, differentiae proprii, accidentisque peritiam*.** TEI = first printing (third
  copy p444, 300 dpi: *necessariam*, comma after *speciei*). The SECOND printing (p433) prints *necessarium* and no comma after *speciei*.
  The TEI construes (*necessariam … peritiam*); under E11 nothing changes; recorded here only.
- **880D–881A *si non sint quadam extrinsecus debilitate turbati*. TEI PATCHED (E11), no marker.** The first printing sets *debili-* at
  the foot of 880D and *.ate turbati* at the head of 881A, the *t* of *-tate* missing (our scan p446 and the third copy p447, both at
  600 dpi: a blot where the sort should be). The TEI followed it (*debiliate*, a non-word). The second printing prints *debili-* / *tate*
  clean (p435 foot, p436 head). Patched toward the construing printing (`data/tei-patches/7784.json`); the Latin pane now reads
  *debilitate*, the English "weakness".
- **882C *Divisio vere quae propter apertissimam generis naturam reperta est*.** First printing (our scan p446 and the third copy p447,
  600 dpi): *verc*, the last letter worn open, read by the TEI as *vere*; second printing p436: *vero* clean. The TEI's *vere* construes
  ("Division, truly, which has been devised…"), so under E11 nothing changes and the English renders *vere*. The second printing's *vero*
  ("But division, which…") is the smoother sense.
- **883D–884A *in duos terminos secatur … si quis generi et differentiae cum deest nomen imponat*.** The plate sets *diffe-* / *rentiae*
  across the column break (our TEI joins it at 883D); not a defect.
- **884D *usque ad ultima convenit in differentias separare Hoc autem fit*** (stint 2's sentence s199, seen while collating p447): no
  point after *separare* on our scan (600 dpi) or in the TEI; the next line is not indented. Pattern 8: the English supplies no point;
  stint 2 decides how to carry the run-on.

### Sense and polarity (all rendered literally; no marker)

- **882B *Non enim esse hominem, species est; omnis enim species constituit esse.*** POLARITY. Printed so in BOTH printings (our scan
  p446; second printing p436). As printed it says that "not to be a man" is a species, and the next clause gives the reason why it
  cannot be (every species establishes being), and 882A–B argues throughout that a negation makes no species. The sense needs a second
  negative (*Non enim [non] esse hominem species est* "for not-being-a-man is not a species"), or the *Non* read with *est*, which then
  denies that "to be a man" is a species against 882A *homo … species sunt*. Rendered word for word, "For not to be a man, is a species";
  the comma is the plate's. No `[sic:]` (no defective type). `[cj:]` added 2026-12-24: the repairs differ, but all give the sense "is not a species".
- **882D *nihil ad me cognitionem facilem pollicentem*.** POLARITY. Both printings print *pollicentem* (our scan p446; second printing
  p436). Rendered "it is nothing to me, who promise easy knowledge"; the next sentence (*Neque enim rudibus … sed imbutis … legenda …
  proponimus*) needs "who do NOT promise easy knowledge". Either a lost *non* or an ironic concessive; the English carries what is printed.
- **880D *ne cum ista fefellerint, aequivocum nomen quasi in species, ita in significativas resolvamus*.** "lest … we resolve an
  equivocal name as if into species, so into significative ones": the *quasi … ita* pair is printed as it stands; the intended sense is
  "resolve an equivocal name into significations as though into species". Rendered literally.
- **880C *unde est ut ex pluribus terminis diffinitio colligatur*.** Follows the clause on division into species with proper names,
  but its sense ("a definition is gathered from SEVERAL terms") belongs to the case without names (880B) and is contrasted by 880C *ex
  duobus solis terminis*. Printed so; rendered literally.
- **882B *et rursus figurarum aliae sunt rectissimae*.** "of figures some are most straight": the example has no negative member, which
  is the point of the list (species named by negation). *rectilineae* "rectilinear" (with *aliae non rectilineae*) is the probable sense.
  Printed so on our scan p446; rendered literally.
- **884A *Figurarum quaedam sunt trilaterae, aliae sunt aequilaterae, aliae duo latera habentes aequalia, aliae totae inaequales*.**
  The threefold division of three-sided figures is printed with *trilaterae* as a co-ordinate member; the next two sentences show that
  the genus *trilaterae* was meant (*Figurarum quae sunt trilaterae, aliae…*). Plate read (p447); rendered literally.
- **879B *Et hae quidem sunt differentiae generis, distributionis et vocis*.** The comma after *generis* is printed (p445) and the English
  keeps it ("of genus, of distribution and of utterance"); the sense is "of the distribution of a genus and of an utterance".
- **883C *duabus terminis*** (feminine for *duobus*, beside *duobus terminis* in the next line): Pattern 9, no English exponent.
- **882D *peripatetice disciplinae*** (s149): both printings print *peripatetice*, *e* for *ae*; rendered "the
  Peripatetic discipline" (Pattern 9 spelling, no marker).
- **877D *Cumque hominis dicimus partes esse Catonem …*** and **880B *Differentia, quia aliud ab alio distare proponimus*** are sentence
  fragments on the plate; the English keeps them as fragments. **881C–D *Quoniam vero quaedam sunt quae differunt … idcirco quod …***
  has no main clause; rendered as printed.
- **877A *dum quidquid novum est … repudiant*** and **877B *si apud mentes hominum nunquam sit desperatio displicendi*:** construed as
  printed; the second is odd in sense ("if there were never despair of displeasing") but negated as printed.
- **878B *Liquor*** "liquidity" (the accident beside *albedo*, *durities*), not "liquid".

### Seen in passing in stint 2's range (read depth only; NOT collated, NOT patched: stint 2 files these)

- 885A, s206: our TEI *corporum alia sunt animala*; our scan p448 prints *animata* (a digitization fault; stint 2 collates and files
  it in `data/briefs/7784-PENDING-TEI-PATCHES.md`).
- 891A, s331: TEI *quidquid ipsorum dividitus*; p450's last line reads *dividitu-* with the hyphen and a worn last letter; stint 2 to read
  at 600 dpi.

### Polarity read (own, stint 1)

Read the English of s1–s183 against the Latin hunting a sentence that contradicts its neighbour, in both directions. Every *non, nec,
neque, nihil, nullus, nunquam, ne, minime, nisi, neutrum* checked one by one and carried (877A *nec anxietas … et non perfectae* →
"neither … unfinished … nor"; 877B *Quis enim non videat … nunquam*; 877C *neque infinitae … nec minus duabus*; 877D *Neque enim homo
genus, nec singuli*; 878B *non hominum species … non horum genus*; *non genus … non sunt haec species*; 878C *neque … nec … nec*;
879A *non etiam totum*; *nihil … praeter*; 879C *non peremptum genus*; *totum non erit*; 879D *non semper*; *Neque enim … nec*; 880A
*non etiam quantitate*; *non constat*; *non fit in partes*; 880B *nomen unum non est*; 880C *non in differentias*; 880D *si non admissi
… si non sint*; 881A *sumenda non sunt*; *Neque … commoda*; *Neque enim sufficit … nisi*; 881B *non eum res aliqua … prohiberet*;
*separari non possit*; 881C *non permanet*; *non statim*; *non idcirco*; *non modo … esse non possit*; *poni non debent, … nullus*;
*nulla … oppositione*; 882A *non vivit*; *nullam speciem*; *speciem non declarat*; 882B *non homo*; *nullo vocabulo*; *non primi*;
*nec albi, nec nigri*; *non est*; 882C *non natura*; *non primi* (twice); *neutrum*; 882D *nihil ad me*; *Neque enim rudibus*; 883A *non
semper*; *Non enim tantum*; *Neque enim … solum*; 883C *nisi … prohiberet*; *unum nomen non est*; 884A *neque bona neque mala*; *non
deessent*). Two printed sites contradict their neighbours and are Migne's on both printings: **882B *Non enim esse hominem, species
est*** and **882D *cognitionem facilem pollicentem*** (above). No defect of ours found. Comparatives and order checked: 879B–C *prius /
posterius* (genus prior to species, whole posterior to parts), 879C *in posteriora … in priora*, 882C *prius aut affirmatio*, *tardior*,
*neutrum subito, aut tardius utrumque*, 882D *finita infinitis … priora*, *plus finita … quam*, 883B *Prius … habitus … post … privatio*,
*prima … secundae*.

Clean, no crux beyond those listed: s1–s21, s27–s57, s59–s94, s97–s98, s100–s129, s131–s133, s135–s146, s148, s150–s176,
s178–s183.

## Stint 2 (s184–s337)

Stint 2 (C1b, Opus, 2026-12-03): sentences s184–s337 of chunk 0000 (cols 884B–892A, from *Quartam vero oppositionem [0884B]* to
*diligenter expressimus.*), APPENDED to the single `⟦p1⟧` line of `0000.md` (no new paragraph, no re-stamp). Collated word by word
at the plate on our scan (first printing): p447 right column (884B–884D, stint 1's collation repeated), p448 (885/886), p449
(887/888), p450 (889/890), p451 top band (891A, 892A); corners read on each. Difference sites checked on the second printing
(p437 884B, p438 885A, p440 890C and 890D; corners read p437 883/884, p438 885, p439 887/888, p440 889/890, p441 891/892) and, for
890D, on the third copy of the first printing (`raw/scans/pl064-w3/pl64-w3.pdf` p451 = 889/890, page = (col + 13)/2). §0 and §1 kept;
the stint-2 items §1 named are carried as it says (*Graecos vicisse Trojanos*, *Canna*, *pone, pone*, *queror / quaeror* in Latin;
889C's spelled-out senses rendered; *Videsne* "Seest thou", *divides* "thou wilt divide", *quod dare debeas* "thou oughtest").

**Apparatus fired in s184–s337: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**
No foot notes, figures or paragraph breaks on pp. 447–451 (stint 1's checked zero confirmed while collating). Greek: 885B τομεῖς
only (= TEI; stint 1's 600 dpi read stands).

### Plate and printing sites

- **885A, s206 *corporum alia sunt animala*. TEI FAULT, PENDING PATCH.** Our scan p448 (300 dpi, and 600 dpi on the word: the letter
  has the short crossed *t* of *inanimata* and *ut* on the same line, not a tall *l*) prints *animata*; the second printing p438 prints
  *animata* clean. The TEI's *animala* is a digitization fault against both printings. Filed in `data/briefs/7784-PENDING-TEI-PATCHES.md`;
  the English renders the plate ("animate"). The next word on the first printing, 885A *alie* / *alia inanimata*, is over-inked on our
  scan; the second printing prints *alia* (= TEI); nothing changes.
- **890D–891A, s331 *quidquid ipsorum dividitus in opposita disgregari*. E11, PENDING PATCH.** The first printing's line ends
  *dividitu* + one letter lost in a blot (our scan p450 at 600 dpi; the third copy p451 at 600 dpi, the same blot): the last letter
  cannot be read as either *r* or *s* on either copy, and there is no hyphen (891A begins *in opposita*). The second printing p440
  prints *dividitur* clean. The TEI's *dividitus* is a non-word; patch toward the construing printing (E11), filed as pending (stint 2
  may not re-chunk). The English renders *dividitur* ("whatever of them is divided, to be set apart into opposites").
- **890C, s319 *Secundum accentum quidem ut pone, pone*.** Our scan p450 sets a mark over the final *e* of the second word (*ponè*,
  stint 1's read), inside the heavily over-inked right edge of that column; the second printing p440 prints *pone,pone.* with no mark;
  the TEI has *pone, pone*. The TEI construes and agrees with the second printing; under E11 nothing changes, and the English carries
  *pone, pone* (Latin kept, §1). The first printing's accent, if it is one, is the example's point (adverb *pone* vs imperative *pone*).
- **884B, s184 *duplex, medium, sensibile*.** Our scan p447 over-inks *medium* (reads like *mediam*); the second printing p437 prints
  *medium* clean, and 884B *numeri medium aut duplum* is clean on both. = TEI; nothing changes.
- **884D, s199 *convenit in differentias separare Hoc autem fit*.** No point after *separare* on our scan p447 (stint 1 at 600 dpi;
  re-read this stint at 300 dpi; the second printing was not read at this line). Pattern 8: the English supplies none and keeps the capital ("into
  differences But this comes about"), so the run-on reads as printed.
- **887B, s245 *Videsne … constituta sit?*** and **889B, s295 *Quod enim quisque auditor intelligat … concludit?*** Both question marks
  are printed (p449, p450) and both are carried; these were the two `?` sites verify counted as pending after stint 1.

### Sense and polarity (all rendered literally; no marker)

- **884B, s188 *Cum igitur quatuor sunt differentiae oppositionum affirmationis et negationis, si non necesse est, semper tamen
  relationis rejicienda est divisio, privationis et habitus, et contrariorum sumendae*.** The list of the four oppositions is fused with
  the verdicts: affirmation/negation is to be rejected "if it is not necessary", relation "always", privation/habit and contraries are
  "to be taken up". Rendered in that order with the single *rejicienda est* governing both of the first two.
- **885B, s210 *Sic etiam divisio, omne genus aliquid eorum erit quae sunt, species proprium genus est; rursus, quaelibet species
  proprium genus est*.** The conversion of a division (genus = the sum of its species, and back) is printed in a form that does not
  state it: as printed it says the species "is its proper genus" twice. Both printings agree at the clauses read (p448; p438 in passing).
  Rendered word for word.
- **885A, s202 *hic non recte substantias differentias segregavit*.** Both accusatives are printed (p448; p438). Rendered "has not
  rightly segregated the substances' differences" (the sense of 885A *substantiae … differentiae* just above); no word supplied beyond
  the possessive.
- **885C, s213 *Sic igitur generis unius sit divisio multiplex*:** *sit* printed (p448), rendered as a jussive ("let … be manifold").
- **886B, s226 *quod si minor fuerit species*:** the species "smaller" than genus + difference, i.e. the definiens still too wide;
  consistent, rendered literally. *sin minus fuerit* "if it falls short".
- **886C, s232 *aliae quae animi passiones naturaliter*:** no verb printed in the second member; "designate" is understood from the
  first member and given once more in the English (ellipsis, not a supplied reading).
- **887C, s250 *animal rationalis totum est, et rursus rationale mortale*:** *rationalis* (genitive) then *rationale mortale* (two
  nominatives) as printed (p449). Rendered "animal is a whole of rational, and again rational of mortal".
- **888D, s281 *Nam quod quaelibet pars cujus fuerit ejus animae praedicatio eam sequitur … cujus ubicunque species fuerit, ipsum mox
  consequitur genus*:** the relative chain is printed as it stands; rendered keeping the column anchor before *genus* ("itself at once
  follows [0888D] as genus").
- **889B, s296 *et hoc nomine si ita contingit designet*:** construed as printed ("and designates by this name, if it so happens").
- **890B, s314 *Dividuntur autem significationes aequivocorum vel secundum aequivocationem orationum aut diffinitione*:** the *vel*
  joins the two objects, the *aut* opens the first means (definition), the second means following at s316 *Dividitur etiam qualibet
  adjectione*. Rendered so.
- **890C, s316 *hic Canna* / *Canna … plenus*:** the example is kept in Latin (§1); the masculine article and adjective are the point
  (the river), which the English cannot carry.
- **892A, s334 *Posterior quidem peripateticae secta prudentiae*** "The later sect of Peripatetic wisdom" against s335 *Antiquiores*
  "the more ancient": order checked, carried.

### Vocabulary decisions new in this range (glossary §0 otherwise kept)

- ***medium*** (884B, 884C, in the relatives *duplex, medium* / *medium aut duplum*) "half", the correlate of "double"; s197 *media*
  genera and s221 *mediae* stay "middle". Two senses of one word, decided by the correlate.
- ***genus*** **in s316 *vel generis, vel casus* and *vel genere*: "gender".** The one departure from §0's "genus stays genus": here it
  is the grammatical category beside case, number and article, and "by genus, as *Canna … plenus*" would be unreadable. ⚑ Orchestrator:
  if §0 is to hold without exception, change the two words in s316 back to "genus".
- ***species*** **in s274 *ex aere et specie*** kept "species" (the statue "of bronze and species"): the sense is shape/form, but the
  Latin's own pun (*species* = form = εἶδος) is the point of the matter-form division, so §0 holds.
- ***virtus*** (888A, 888C *ex quibusdam virtutibus constat*, *in aliqua potestate et virtute*) "virtue" as §0's 879D, though the sense
  is "power, faculty"; ***potentia*** "potency" (888A, 888C *ex his potentiis*); ***potestas*** "power". Three words, three renderings.
- ***sermo*** "saying" throughout (888B *in sermones*, 889C *dicentis ipsius sermonibus*, *ex ipsis sermonibus*, 890D *ad eum sermonem*):
  888B's list (*versus … sermones … syllabas … litteras*) is restated at s271 with *nomina*, so the "sayings" there are words; "word"
  stays §0's *vocabulum*. ***versus*** "verses".
- ***modus*** "mode" where it names a way of dividing or of signifying (889A–890D: *tribus modis*, *secundum modum*, *multis modis*,
  *utroque modo*, *quolibet eorum modo*); "way" in the idioms *hoc modo*, *eodem modo*, *quodam modo*.
- ***multiplex; multipliciter*** "manifold; in many ways". ***animatus*** "animate". ***proximus*** (884C *species proximas*) "nearest".
  ***intellectus*** "understanding"; ***intelligentia*** "intelligence". ***ambiguus; dubitabilis*** "ambiguous; doubtful".
  ***adjectio; diminutio; transmutatio*** "adjection; diminution; transmutation". ***articulus*** "article". ***orthographia***
  "orthography". ***particula*** "particle". ***communio*** "community" (892A *communiones*).

### Polarity read (own, stint 2)

Read the English of s184–s337 against the Latin, every negative one by one: 884B *nullam*; *non est … sed*; *Neque … nec*; *si non
necesse*; 884C *nec non etiam* (carried as "and … too as well", the double negative being affirmative); *nequit*; *non sunt nomina*;
884D *neque … sic neque … non genus*; *si … non sit … si … non abundamus*; *non in posterioris* (twice); *Neque eaedem*; 885A *non
recte*; *non substantiae … non primi*; *non secundum*; *non abundat*; 885B *neque … neque* (twice); 886A *nulla … non possunt*; 886C
*minime*; *nihil ad nomen* (twice); *nondum*; *non esse nomen*; *non sunt*; 886D *non aequatur*; *Non igitur*; *non conjungitur …
minime*; 887A *non plena … non esse unum*; *nihil* (twice); 887B *nulla pars*; *non significativis*; *nihil*; *non dubites*; 888A *sed
non species*; *non fit*; *non habent*; 888B *non partes*; *non omnia*; *non possunt*; *non sunt*; 888C *non est … sed non ut*; 888D *non
omnis*; *non significant*; *non possit* (three times); 889A *non plura*; 889B *Nulla*; *nulla*; *Nisi … non habet*; *nullus … nisi …
nisi … non cognoscitur*; 889C *non omne*; *non tamen*; *nullus*; *non dixi … non est*; 889D *non solum*; *nulla qualitate*; *nulla …
non dicitur*; *ne*; 890D *Non tamen*; 891A *non dicimus … non sunt*; *ne quid*; *Non … non … neque … non possit*. All carried; none
contradicts its neighbour. Comparatives and order: 884D *antiquior … speciei divisio*, *posterioris* / *priorum generum*; 886A
*superiores / inferiores / mediae*; 886B *minor … sin minus*; 887C–D whole/part reversed between division and definition, as
printed; 892A *Posterior … Antiquiores*. **No polarity site in this range.** Odd sense carried literally: s188, s202, s210 (above).

Clean, no crux beyond those listed: s185–s187, s189–s198, s200–s201, s203–s205, s207–s209, s211–s212, s214–s225, s227–s231,
s233–s244, s246–s249, s251–s273, s275–s280, s282–s294, s297–s313, s315, s317–s318, s320–s330, s332–s333, s335–s337.


## Orchestrator, after the blind read (2026-12-03)
- **s49 @0879A, OUR defect, fixed.** *universalior significata re*: ablative of comparison. Was "more universal by the thing signified" (which makes equivocation a whole in nature, against the same sentence); now "more universal than the thing signified". Found by the blind Opus reader.
- s130 @0882A–B (Migne's, logged above) confirmed at the plate on both printings by the blind reader. s147 rejected by the blind reader as a polarity site (s148 can explain it); left as logged.
- Housekeeping: the English carried ⟦s23⟧ and ⟦s95⟧ twice (split at a column anchor); the second stamp of each removed so the English has one stamp per Latin stamp.

- **Wilson 2026-12-04:** s316 *genus* = "gender" KEPT, the one ruled exception to §0.
