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
| *placitum; positio* | convention; positing | *secundum placitum* "by convention"; *secundum positionem (hominum)* "according to (men's) positing"; *ad positionem consuetudinemque* "to positing and custom" |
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
  the comma is the plate's. No `[sic:]` (no defective type) and no `[cj:]` (more than one repair is possible).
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
