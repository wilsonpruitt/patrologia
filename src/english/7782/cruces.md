# *De diffinitione* (text 7782, work 2789; PL 64.891B–910C), cruces

Printed by Migne among the logical works of Boethius (running head *AN. MANL. SEV. BOETII*, title *AN. MANL. SEV. BOETII / LIBER DE
DIFFINITIONE.*); the English names no author but Migne's heading.
Stint 1 (A7a, Opus, 2026-12-02): plate read of the whole work (all ten pages, both printings) for paragraph breaks, notes and Greek;
TEI patches; chunk; sentence anchors (stamped once, 313 sentences); sentences s1–s106 of chunk 0000 (cols 891B–897D, 2,812 of 8,103
Latin words) translated and collated at the plate (pp. 451–454, cols 891–897). Stints 2 and 3 append below under their own headings
and KEEP §0–§1.

**Apparatus fired in s1–s106: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**

## ⚠ ONE CHUNK: the plate runs on for the whole work (read this first)

Both printings of PL 64 set *De diffinitione* as **one paragraph** from 891B to 910C: no indented first line and no short last line
anywhere in its twenty columns (every column of pp. 451–460 checked by eye and by a line-geometry scan; the second printing's
pp. 441–450 likewise). The TEI's single `<p>` is therefore faithful, no paragraph patch was written (never invent a break), and
the chunker emits **one chunk of 8,103 words** (`0000`, 891B–910C), stamped as one `⟦p1⟧` with `⟦s1⟧`–`⟦s313⟧`.
So the stints split **by sentence, not by chunk**: `src/english/7782/0000.md` holds the frontmatter, the head and `⟦p1⟧ ⟦s1⟧`–`⟦s106⟧`
(ending at the end of col 897D, *dicitur illustris fama factorum.*). Each later stint APPENDS its sentences to the end of the same
paragraph line in `0000.md`, continuing from the next `⟦sN⟧`, so the file stays ONE paragraph (`⟦p1⟧` must not be repeated or a
second paragraph opened: 8a, the English follows the plate's layout). `verify-english` fails until stint 3 completes the paragraph.

## Titles and bounds (reported, NOT changed)

- **Plate head (p451, under a full-width rule closing the preceding work, which ends at 891A/892A):** `AN. MANL. SEV. BOETII / LIBER DE
  DIFFINITIONE.` Running heads: odd pages `AN. MANL. SEV. BOETII`, even pages `LIBER DE DIFFINITIONE.`; p460 (909/910) already
  `TOPICORUM ARISTOTELIS INTERPRETATIO.`
- **Our TEI head:** `De diffinitione` → English head `## On Definition`. Wilson decides the site title and byline.
- The work begins at 891B (left column, under the title) and 892B (right column) on p451 and ends at **910C** (*duxi.*) on p460, above a
  double rule under which the *Topicorum Aristotelis libri octo* begin (title, *LIBER PRIMUS*, *CAPUT PRIMUM*). Our 0909C runs straight
  to 0910A: col 909 ends at C on the plate (the lower part of the page is the next work), not a lost band.

## §0. GLOSSARY (whole work; read ahead in all the Latin; stints 2–3 keep these renderings)

One English rendering per term. Where a term is split, the test is stated; do not add a third.

| Latin | English | note |
|---|---|---|
| *diffinitio* / *definitio* | definition | both spellings print (Migne mostly *diff-*; *definitio* in 891B–892D and a few later); the Latin pane shows which. One English word for both |
| *diffinire / definire; diffinitus* | to define; defined | |
| *diffinitivus* (*diffinitiva oratio*) | definitive (speech) | 893C; the rhetorical "definitive" issue |
| *diffiniendi virtus; virtus definiendi* | the virtue of defining | |
| *oratio* | speech | as in 7790/7792. Definition's genus is *oratio* and the exordium, narration etc. are *partes orationis* "parts of a speech": the argument needs "speech" |
| *dictio; dictum* | saying; saying (a thing said) | *in dictione* "in speech" only at 891B (*quod tamen in dictione consistat*); *propriae ornamentum dictionis* "of his proper diction" (895B) |
| *sermo* | discourse | |
| *verbum; vox; nomen* | word; word; name | *vox* "word" where it pairs with *nomen* (891D *Nomina vel voces*); *voces singulae* "the single words" |
| *genus · species · differentia · proprium · accidens* | genus · species · difference · property · accident | Porphyry's five; *proprium* as a noun is always "property" |
| *proprius, -a, -um* (adj.); *proprie* | proper; properly | *proprio nomine* "by its proper name" |
| *proprietas* | proper character | kept apart from *proprium* "property"; *ad proprietatem … pervenit oratio* "the speech has come to the proper character" |
| *substantia; substantialis; substantialiter* | substance; substantial; substantially | |
| *qualitas; quale sit* | quality; of what quality it is | *quantum sit* "of what quantity it is"; *an sit* "whether it is"; *quid sit* "what it is" |
| *nota* (noun) | mark | 891C *nota quadam* "by a kind of mark"; *notus, nota res* = known, a known matter |
| *notio* | notion | the second kind, ἐννοηματική, *quae solam notionem subjicit* |
| *imaginatio* | imagining | the ninth kind, *per quamdam imaginationem* |
| *descriptio; describere* | description; to describe | the fourth kind (ὑπογραφική), *a M. Tullio descriptio nominatur* |
| *privantia* | privation | the eighth kind, *per privantiam contrarii* |
| *indigentia; plenum* | want; the full | the eleventh kind, *per indigentiam pleni ex eodem genere* "by want of the full from the same genus" |
| *translatio* | translation | the seventh kind (*per translationem*, = metaphor); as in 7792. "Translation" kept so *longe petita translatio* etc. stay one word |
| *collatio* | collation | 893D–894A (*per collationem*, *collatione utens*), the rhetor's comparison-definition; kept apart from *comparatio* = comparison (909B, 910B) |
| *similitudo; a simili* | likeness; from what is like | |
| *exemplum* | example | |
| *approbatio; approbare* | approbation; to approve | Cicero's second member (*approbatio diffinitionis*) |
| *deductio (generis/diffinitionis) ad/in speciem* | deduction (of the genus / of the definition) to/into the species | third member; *ad* "to", *in* "into" as printed |
| *destructio; destruere* | destruction; to destroy | fourth member (*destructio diffinitionis adversae partis*) |
| *reprehensio; reprehendere* | refutation; to refute | 909B–910B; as in 7792 |
| *concessio; per concessionem* | concession; through concession | |
| *adversa pars; adversarius* | the opposing party; adversary | |
| *contentio; contendere; certamen; pugna; lis* | contention; to contend; contest; fight; suit | |
| *quaestio; quaeritur; de quo quaeritur* | question; it is asked; that about which the question is | the stock phrase is rendered the same way every time |
| *argumentum; locus (argumentorum)* | argument; place (of arguments) | *a toto* "from the whole" |
| *praeceptum* | precept | |
| *consequens, consequentia* | consequent, consequents | |
| *vitiosus; vitium* | faulty; fault | |
| *rhetor; orator; philosophus; dialecticus* | rhetor; orator; philosopher; dialectician | four words, four renderings |
| *res* | matter (the thing under discussion); thing (a thing in the world) | the one split: "thing" where *res* stands against *factum, dictum, oratio* (891D–892B, *Omnis res … res est*, 893A); "matter" where it is the matter in question (*res de qua quaeritur*). ⚠ **Cicero's *res* = property, estate**: *contra omnium rem, voluntatem, honorem, dignitatem* (893D), *contra rem meam* (895A) → "estate", never "property" (that word is *proprium*'s) |
| *inimicitiae; inimicus* | enmities; enemy | |
| *aequitas; jus civile; jus gentium; jus religionum* | equity; civil law; the law of nations; the law of religious rites | *constituta* "established", *naturalis* "natural" |
| *gloria; fama; laus; meritum; illustris; pervagatus* | glory; fame; praise; merit; illustrious; widespread | 897C–898A |
| *M. Tullius, Marcus Tullius, Cicero, Tullianus* | M. Tullius, Marcus Tullius, Cicero, Tullian | as printed, never normalized |
| *Topica; Rhetorica (in Rhetoricis)* | the *Topics*; the *Rhetorics* | italic titles; Aristotle's *Topica* also "*Topics*" |

### The fifteen kinds (901D–902A, and their chapters to 907C): the names

The Greek stays in Greek script, in italics, as printed; the English gives the Latin's own gloss and nothing beyond it (E3). Where the
Latin gives no gloss, the Greek stands alone. The ordinal is rendered "the first … the fifteenth".

| # | Greek (as printed) | the Latin's gloss | English |
|---|---|---|---|
| 1 | οὐσιώδης | *substantialis* | substantial |
| 2 | ἐννοηματική (also printed ἐννοιματική, 905C–906A) | *quae solam notionem subjicit* | that which places beneath it the notion alone |
| 3 | ποιότης | *quae a qualitate nomen accipit* | which takes its name from quality |
| 4 | ὑπογραφική | *descriptio* | description |
| 5 | κατὰ ἀντίλεξιν | *ad verbum* | word for word |
| 6 | κατὰ διαφοράν | *per differentiam* | by difference |
| 7 | κατὰ μεταφοράν | *per translationem* | by translation |
| 8 | κατὰ ἀφαίρεσιν τοῦ ἐναντίου | *per privantiam contrarii ejus* | by privation of its contrary |
| 9 | κατὰ ὑποτύπωσιν | *per quamdam imaginationem* | by a certain imagining |
| 10 | ὡς τύπος | *veluti* | as it were |
| 11 | κατὰ ἔνδειαν πλήρους ἐκ τοῦ αὐτοῦ γένους | *per indigentiam pleni ex eodem genere* | by want of the full from the same genus |
| 12 | κατὰ ἔπαινον | *per laudem* | by praise |
| 13 | κατὰ ἀναλογίαν | *juxta rationem, quae proportio dicitur* | according to reason, which is called proportion |
| 14 | κατὰ τὸ πρός τι | *per id quod ad aliquid est* | by that which is toward something |
| 15 | αἰτιώδης | *causam tribuens* | assigning the cause |

## §1. CONVENTIONS (whole work)

1. **No author but Migne's heading.** The work is attributed by modern scholars to Marius Victorinus; the English makes no claim
   about its author, and the first-person matter (*Nos … uno libro … disputavimus*, 897A, the book on the five predicables) is
   translated as printed without comment in the text.
2. **One paragraph, one chunk** (see the box above). No English paragraph break anywhere; stints append to the `⟦p1⟧` line.
3. **Two printings of PL 64.** Our scan (`raw/scans/pl064/pl064.pdf`, page = (column + 11)/2) and the second printing
   (`raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, **page = (column − 9)/2 at these columns**, corners read on pp. 441 = 891/892,
   445 = 899/900, 450 = 909/910) are different settings: the second has tighter spacing and different accents on some Greek; **the
   line breaks and the column bands agree**, so a reading is found on the same line in both. Here, as in A6, **the TEI follows OUR
   printing**, including its dropped and wrong sorts. Rule (E11 as extended to PL 64): where the TEI/our-scan reading does not
   construe and the second printing's does, the TEI is patched toward the second printing; no `[sic:]`/`[var:]` for a printing
   difference; the crux records it. Where both construe, nothing changes.
4. **TEI digitization faults** (both printings agree against the TEI) were patched before the one stamping run. Stints 2–3 may not
   re-chunk or re-stamp: a fault found later goes in the crux and in `data/briefs/7782-PENDING-TEI-PATCHES.md`, and the English renders
   the plate ("THE PLATE WHERE READ").
5. **No foot-of-page apparatus.** Checked zero on all ten pages (no numbered, asterisk or letter notes, no raised keys), and the
   ten foot margins of the second printing likewise. So no `[cn:]` and no `[nt:]`. The one note in the chunk is Migne's INLINE
   parenthesis at 891D, `[n: (ut M. Tullius in Topicis ait)]`, carried verbatim (a citation, Pattern 15).
6. **Greek.** Carried in Greek script exactly as the (patched) Latin twin prints it, with the Latin's gloss rendered beside it (E3).
   The TEI's accents were checked at the plate; the two non-construing breathings were patched (below). Where the two printings
   differ only in accent (*κατα μεταφοραν* unaccented in ours at 902A, *κατὰ μεταφοράν* in the second; *ἀντιλέξιν*/*ἀντίλεξιν*;
   *αἰτιωδὴς*/*αἰτιώδης* 907C) the TEI keeps our printing and the English copies the Latin twin; the cruces record it.
7. **Second person (Pattern 17).** Cicero's *tui manus erant tuae* (to Verres, 893D) and *An tu … putas* (894C) are singular → "thy",
   "thou". *existimatis* (894D) is plural → "you".
8. **Quotation marks.** Migne prints no « » in this work. Cicero's definitions are run into the text with no marks; the English supplies
   none either (they are introduced by "says:" or a colon, as printed).
9. **Punctuation as printed (Pattern 8).** A `?` inside a sentence (894C *dissimilia studia? haec, ut diximus*) is kept, with the
   lower-case continuation. A sentence without a finite verb stays verbless.
10. **Supplies.** None in square brackets (they collide with the column anchors). Em-dashes: none used.

## §2. Stint 1 (sentences s1–s106 of chunk 0000; cols 891B–897D; collated at the plate, pp. 451–454)

### Paragraph breaks
None on the plate (see the box). Checked zero, both printings.

### TEI patches (`data/tei-patches/7782.json`, 6 entries, applied before stamping)

- **0892B E11** *sins dubio* → *sine dubio*. Our scan p451 prints *sins* (the TEI copied it); second printing p441 *sine*. "without doubt".
- **0895A** *eum contra rem meam* → *cum contra rem meam*. Both printings *cum* (p453; p443). "Enmities are when someone …".
- **0895C** Greek *ούσιῶδης* → *οὐσιώδης*. Both printings carry a smooth breathing on υ (p453 worn; p443 clean, acute on ω).
- **0896C E11** *Ex genera* → *Ex genere*. Our scan p453 (600 dpi) prints *genera*, a clear *a*; second printing p443 *genere*, as in
  *ex genere et differentiis* the line above. "From genus too and differences".
- **0896C E11** *qua i quaedam* → *quasi quaedam*. Dropped sort in our printing p453; second printing p443 *quasi*. "as it were
  certain members".
- **0901B** Greek *έτυμολογίαν* → *ἐτυμολογίαν* (stint 2's range; both printings, p456 and p446, print the breathing). Our scan prints
  a point after it where the second printing and the TEI have a comma: not patched (a worn comma is likely); stint 2 to note.

### Cruces (s1–s106)

- **891B s1** *Dicendi ac disputandi prima semper oratio est, et jam dialecticis auctoribus et ipso M. Tullio saepius admonente, quae
  dicitur diffinitio.* The *et … et* ablative absolute rendered "as both the dialectical authors and M. Tullius himself very often
  admonish". *prima oratio* "the first speech" (literal; the sense is "the first business of speaking").
- **891B s2** One long period; the *cum* clause ends at *tractabitur:* and the main clause follows the colon (*unde … perspicienda est*),
  rendered as printed. *quod illa sit quae illud de quo quaeritur explicat* "because it is that which unfolds that about which the
  question is".
- **891D s5** *et quemadmodum perfectae eadem definitio definita est*: *perfectae* (gen./dat. fem.) has no noun; rendered literally,
  "how that same definition of the perfect was defined". Not marked: a real form, and no witness offers another.
- **892C s12** *species sit quae id quod definit* breaks off (no *explicat quid sit*): rendered "the species is which that which it
  defines", as printed. **s13** *Postremo tamen adjunctum sit quo certius id et quo magis proprium declaret quod dictum est, explicat
  quid sit.* The quoted words *explicat quid sit* are the subject of *adjunctum sit*: "Finally, however, there was joined, by which it
  might declare that more certainly and more properly which was said, unfolds what it is." Both plates agree with the TEI.
- **892D s15** *et haec quidem Ciceronis sit adhibita definitio* "and let this indeed be the definition of Cicero that was applied".
- **893A s21** *si incerta est, neque res est* "if it is uncertain, it is not a thing either": the negative carried (7a).
- **893D s33** *ut cum quaeritur quid sit accipere utique re propria, vera, certa, nihil aliud est nisi …*: the run *utique re propria,
  vera, certa* read as an ablative "certainly in the proper, true, certain matter". Both negatives carried.
- **894C s39–s40** *Est diffinitio inimicitiarum … collocata.* is not stamped as a new sentence (the segmenter ran s39 on across
  [0894C]); the English keeps it inside `⟦s39⟧`. s40 keeps Migne's mid-sentence `?` and the lower-case *haec* (Pattern 8).
- **894C s42** *potestne ei non inimicus esse* "can he not be an enemy to him …": the *non* carried literally.
- **894D s44** *cum fidem alius servet, infidelis sit alius* rendered as the composed "saying": "since one keeps faith, another is
  faithless".
- **894D s45** *quin tali animo prout inter se affecti inimici esse credantur*: rendered literally; *prout* "according as".
- **894D s47** *fidem sanctissimam in vita qui putat, religionem colendam esse existimatis*: a singular *putat* then a plural
  *existimatis*, as printed; "you who judge" for the plural (Convention 7).
- **893D–895A Cicero's *rem*** "estate" (Glossary), never "property".
- **895B s51** The stamp runs *Illa autem quae philosophorum propria est …* into s51 (no `⟦s⟧` at it); kept inside s51.
- **895C s57** *Porro, ut supra diximus, explicandi argumenti quod a toto est dicitur diffinitio.* A genitive with nothing to govern it
  ("of unfolding the argument which is from the whole is called definition"); rendered as printed. Both printings agree.
- **895C s58** *prius quam ejus rei esse intelligimus* "before we understand the being of that matter".
- **895C s59** *nisi eam quam dicunt philosophi substantialem, Graece οὐσιώδης appellatur.* Two verbs, no connective; rendered as
  printed ("which the philosophers call substantial, in Greek it is called οὐσιώδης"). The next words, *Quid autem substantiale sit,
  alibi explicandum*, are inside s59 (no stamp at 895D).
- **896A s69** *discretis communionibus* "by discrete communions" (the shared features cut off); *signata ejus expressione* "by a
  marked expression of it".
- **896A s71** *ne fiat in exemplis lectori ex jure confusio* "lest confusion arise for the reader in the examples from law": Cicero's
  examples in the *Topics* are legal (and 897A–C uses his *jus civile*); *ex jure* read as "from law", not "by right".
- **896B s73** *aut aereum est, aut humidum* "either aerial or watery". *risus capax* "capable of laughter".
- **896B s76** *Mortale autem propter id quod Deus est* "mortal because of that which God is" (i.e. to exclude God), literal.
- **896D s84** *nec aliena … judicanda sunt* "nor are they to be judged foreign"; the negation carried.
- **897A s87** *nunc sibi non esse impedimento quod hic praetermissum est, animadvertat* "let him notice that what is passed over here is
  now no hindrance to him": a second main verb with no connective, as printed.
- **897B s93** *adjectum id quod separare potuisset jus gentium: his, inquit M. Tullius, qui ejusdem civitatis sunt.* *adjectum*
  without *est*; rendered "that was added".
- **897C s100** Cicero's definition of glory: *praemagnorum* agrees with *meritorum*: "the illustrious and widespread fame of deeds
  rightly done and very great merits, either toward …".
- **897D s104** *quae scilicet factorum recte species subjectae usque ad proprietatem gloriae convenire.* An infinitive with no
  governing verb; rendered as printed ("which species, namely of deeds rightly done, set beneath, to fit as far as the proper
  character of glory"). Both printings agree.

### Printing differences seen on pp. 451–454 where the TEI construes (recorded, not patched)

- **893B** *ut cum uniuscujusque*: our scan's *cum* is worn toward *enm*; TEI *cum* construes. Second printing not consulted for it.
- **896B** *Bipes vero*: our scan's last letter is worn (could be read *vere*); TEI *vero*. Rendered "Two-footed was set down" (the *vero*
  carries no English weight).

### Seen in later ranges while reading for notes and Greek (for stints 2–3; NOT acted on)

- **902A** our scan *κατα μεταφοραν* (no accents; TEI the same), second printing *κατὰ μεταφοράν*.
- **903D, 904A** *κατ' ἀντιλέξιν* (TEI) vs second printing *κατ' ἀντίλεξιν* (clear); our scan's accent illegible at 600 dpi.
- **904A** TEI *κατὰ διαφορὰν* vs second printing *κατά διαφο-|ράν*; **904B** TEI *κατὰ μεταφορὰν* vs second printing *κατὰ μεταφοράν*.
- **907C** TEI *αἰτιωδὴς.* (grave before a stop); our scan reads *αἰτιωδής* (600 dpi), the second printing *αἰτιώδης*. Two printings
  differ from each other and from the TEI in accent only: stint 3 decides whether this is a digitization fault (it would go to
  `7782-PENDING-TEI-PATCHES.md`).
- **910B** *nisi sorte, si quid memoriae causa retulit*: **both printings print *sorte*** (p460; p450 read at 300 dpi), the TEI too. A
  `[sic: *sorte*]` candidate for stint 3 (for *forte*), with a plate read already in hand on both printings.

### Polarity read (own, s1–s106)
Read the English against the Latin twin for every *non, nec, neque, nisi, nullus, nihil, nunquam, minime*: s3, s7, s11, s12, s15, s17,
s18, s19, s21, s24, s28, s32, s33, s42, s45, s47, s51, s54, s58, s59, s61, s67, s79, s84, s87, s93, s98, s106 all carry their
negation; none added. One repair made in my own draft before closing: s42 had "can he fail to be an enemy", now "can he not be an
enemy" (the printed *non*). No contradiction between neighbours found; no site.

## Stint 2 (s107–s205)

Stint 2 (A7b, Opus, 2026-12-02): sentences s107–s205 of chunk 0000 (cols 897D–904A), plus the untranslated tail of s106 (below),
appended to the `⟦p1⟧` line of `0000.md`. Collated at the plate word by word: our scan pp. 454 (col 898), 455 (899/900), 456
(901/902), 457 (903, worn: read in full on the second printing p447 and checked against our scan line by line); 904A's first line
on p447. Second printing used at 898B (p444) and for all of col 903 (p447). §0 glossary and §1 conventions kept unchanged.

**Apparatus fired in s107–s205: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**

### ⚠ s106's tail was missing from stint 1's English (repaired by APPENDING, not by editing)
The stamp puts `[0898A] Cum autem ultra quod debitum est facimus, praestandi benevolentia et benignitate tribuendi, haec merita
nuncupantur.` INSIDE `⟦s106⟧` (no `⟦s⟧` at 898A). Stint 1's English stopped at *fama factorum.* (the end of col 897D), so the
`[0898A]` anchor and that sentence had no English. Stint 2 appended them, as the first words of its addition, directly after
stint 1's last word: "[0898A] But when we do beyond what is owed, by benevolence in rendering and kindness in bestowing, these
are called merits." Stint 1's text is unchanged. Collated at the plate (p454, col 898A, lines 1–3): agrees with the TEI.

### TEI fault (filed in `data/briefs/7782-PENDING-TEI-PATCHES.md`; English renders the plate)
- **0898B s111** TEI *ponitur genus quod quid res ipsa sit … explicetur*; **both printings *quo*** (p454 zoomed; p444 clean).
  English: "the genus is set down, by which what the matter itself is … may be unfolded".

### Printing differences where the TEI construes (recorded, not patched)
- **0903C s200** our scan (and TEI) *quid luxuriosus, et universa*; second printing p447 *luxuriosus. et*. Both construe.
- **Greek, accents only**: 0902A *κατα μεταφοραν* unaccented in our scan p456 (TEI the same), as stint 1 recorded; the English
  copies the Latin twin. 0901D our scan prints *κατὰ ἀντίλεξιν* (acute on ι, zoomed; = TEI). 0903D s204 TEI *κατ' ἀντιλέξιν*,
  second printing p447 *κατ' ἀντίλεξιν* (clear); our scan illegible there at 300 dpi; English copies the twin (stint 1's rule).
  0903B–C *ὑπογραφικὴν / ὑπογραφὴ / ὑπογραφικὴ*: our scan illegible at 300 dpi; second printing legible in letters, its final
  accent on *ὑπογραφικὴν* not resolved at 300 dpi; no difference asserted.
- **0901B** *ἐτυμολογίαν, at Cicero*: our scan p456 at 300 dpi shows a comma here (stint 1 had read a point at 600 dpi on the
  same page). TEI comma; nothing changes.

### Cruces (s107–s205)
- **897D–898A s107** *illustris et pervagata fama factorum et praemagnorum, cum in rempublicam, tum in omnes cives fama meritorum*:
  Cicero's definition re-quoted with *praemagnorum* left without its noun (s100 had *praemagnorum meritorum*) and *fama
  meritorum* added at the end. Rendered as printed: "of deeds and of very great, …, fame of merits". Both printings agree (p454;
  p444 not opened for this line, our scan clean).
- **898B s110** *translata nomine … caeterae orationes*: "the other speeches too, translated in name"; *imaginaria dictione* "in
  an imaginary saying" (glossary *dictio* = saying).
- **898B–C s112** *cum e numeratis omnibus totus partibus, sic quod totum est recognoscitur*: printed *e numeratis* in two words
  (both printings; = *enumeratis*) and a nominative *totus* with nothing to agree with. Rendered "since, all the parts numbered
  out, whole, what is the whole is thus recognized". Then *utrum diffinitione quae esse a toto cunctae partes totius …
  noscamus*: a relative with an infinitive and no verb; rendered literally "whether by definition, which to be from the whole,
  we come to know …". Our scan agrees with the TEI in both places (p454).
- **898C s113–s116** *liber / non liber* "one who is free / one not free"; *vindicta* "the rod" (the manumission rod). s116
  *quod quid non sit liber in diffinitione est constitutum, non quid sit* "that what is not free was established in the
  definition, not what is"; both negations carried.
- **898D s118** *duo genera diffinitionum*, *hoc partitionis genus*: non-Porphyrian *genus* rendered "kind" (as stint 1 did, "the
  kind of contending"); the Porphyrian *genus* stays "genus" throughout (s122 *in uno genere* "in one genus", s142–s156).
  Likewise s107 *utrumque genus praestandi*, s151 *duo genera rerum*, s161 and s195 *diffinitionis genus*, s185 *honestum causae
  genus*, s201 *exhortationis genere*.
- **898D s119** *Sed alia esse voluit quae esse dicebat, alia quae non esse.* "But he meant some to be those which he said are,
  others those which are not."
- **899A s121–s122** *corporalis/incorporalis* "corporeal/incorporeal" (s121, s122, s151, s153; not in the glossary; kept one way).
- **899C s131** Cicero's *venire etiam si non pugnaveris*: generic second-person singular → "even if thou hast not fought"
  (Convention 7, by number). Same for s145 *servabis* "thou wilt keep". *hostes ne dimicent terrere* "to frighten the enemy so
  that they do not fight".
- **899C s132, s135** *pro Cornelio* "for Cornelius", *pro M. Coelio* "for M. Coelius" (as printed, no "speech" supplied);
  *in Pisonem* (s161) "against Piso". *majestatem minuere* "to diminish majesty", *laesa majestas* "injured majesty", *dolus
  malus* "malicious fraud". s135 *malorum per quos* masculine: "of evil men, through whom".
- **899D s137** *non inquam, arbitror in ista enumeratione universa quae infinita sunt non debere concludere*: two negations, and
  the comma after *inquam* separates them: "not, I say; I judge that in this enumeration one ought not to enclose all the things
  which are infinite". Read so because the run *non … non debere* taken as one clause would contradict s138 (*Sufficit enim
  vel plurimorum effici enumerationem*). Both negations carried; nothing added.
- **900B s144** *animal diffinitum sit* "animal would be defined".
- **900B s145** *mundus est, mare, terra, coelum* with Migne's comma after *est* kept: "the world is, the sea, the earth, the heaven".
- **900B s146** *infinitior* "more infinite" (literal comparative); *praeceptum nobis illud est* "we have that precept".
- **900C s150** *sub toti appellatione* (dative *toti* where a genitive is expected): "under the appellation of whole". Our scan
  p455 agrees with the TEI.
- **900D s151–s155** *sectio* "section" (the cutting), *animadversio* "noticing" (also s192), *cognatio* "kinship".
- **900D s152–s153** two sentences with no finite main verb, rendered verbless as printed (§1.9).
- **901A s156** *nunquam tamen quod qualitatis est, ubi totum dicendum est, genus proferamus* "yet let us never bring forth genus,
  which is of quality, where whole is to be said"; *licenter accepto* "accepted by licence" (*licentia* "licence", s147).
- **901A s157** *rem suam designat* "designates its own thing" (*res* against *verbum/nomen*: "thing", per the glossary split).
- **901B s159–s160** *discretio* "distinction" (not in the glossary; kept apart from *separatio* "separation", s157).
  *veriloquium* kept in italic Latin: it is Cicero's coinage set as the Latin answer to the Greek, and an English gloss would add
  what the Latin does not give (E3). *a malitia malus* "bad from malice" (*malitia* "malice" again in s192).
- **901C s161** the stamp runs *Quanquam M. Tullius in Topicis …* into s161 across [0901C] (no `⟦s⟧` there); kept inside s161.
  *conjugatum* "the conjugate"; *finitimus* "neighbouring"; *praeceptio* "instruction" (kept apart from *praeceptum* "precept").
- **901C s162** *quod proprium est diffinitionis* "which is the property of definition" (glossary: *proprium* as a noun is
  always "property").
- **901C s163** *et nota* printed without *a*: "and the mark", as printed. *honestas* "honourableness" (also s203); *honestum*
  "honourable" (s185).
- **901D–902A s166–s180, the list of the fifteen kinds**: rendered by the §0 table exactly; the Greek copied from the Latin twin
  (s172 unaccented as printed). s171 *Latini de eodem et de altero nominant, quae differentia dici potest* "the Latins name it of
  the same and of the other, which can be called difference" (the table's "by difference" is the *per differentiam* gloss, which
  this sentence does not print). s166 *Latine substantialis* "in Latin substantial"; s175 *Latine veluti* "in Latin as it were".
- **902C s185** Cicero's *admirabile* (the *genus admirabile* of causes, *De inventione* I) rendered "the astonishing": "admirable"
  in English says the opposite of *a quo alienatus est animus*.
- **902C s186** *Sic reliquas cum in secundo libro adhibet diffinitiones in virtutibus declarandis.* No main verb; rendered as
  printed, "So the rest, when in the second book he applies definitions in declaring the virtues."
- **902C s188** *intelligentia* "intelligence" (kept apart from *intellectus* "understanding", s110); *providentia* "foresight".
- **902D s189** *haec dicendo quod quale sit ostendit* "this shows by saying of what quality a thing is" (glossary *quale sit*).
- **903A s194** *hoc enim proprium hominis neque ullius animalis est* "for this is the property of man, and not of any animal": the
  Latin has no *alius*; nothing supplied.
- **903A s195** *de proprietate* "of the proper character" (glossary); *quae qualitatis sortita est nomen* "which has been allotted
  the name of quality".
- **903B s196** *nullo fine discretas* "distinguished by no boundary"; s205 *terminum dicimus finem* "we call a term an end" (*finis*
  in two senses, two renderings; not a glossary term).
- **903B s197** *non enim quarta, quae est ὑπογραφὴ, quae a nobis descriptio dicta est, quarta dicenda est.* "for it is not as the
  fourth that the fourth, which is ὑπογραφὴ, which was called description by us, is to be called fourth": both *quarta* and the
  negation carried. Second printing p447 agrees.
- **903B s199** *Namque qui quartus est, Cicero de eodem et altero diffinitionem posuit* "For as the one which is fourth Cicero set
  down the definition of the same and the other". *circuitio / per circuitum* "circuit" (s199, s203).
- **903C s200–s202** *avarus, crudelis, luxuriosus* "the avaricious, the cruel, the luxurious (man)"; *victus* "way of living".
- **903D s203** the stamp runs *Idcirco multis in locis M. Tullius …* into s203 across [0903D]; kept inside s203. *praecepimus /
  praecepit* "we prescribed / he prescribed".
- **903D s205** *latus haurit apertum, id est percutit* (Virgil, unnamed in the text) "he drains the open side, that is, strikes";
  *conticescere tacere est* "to fall silent is to be silent"; *populatas … vastatas* "ravaged … laid waste". *vocem illam* "that
  word" (*vox* = word, glossary); *alio sermone … uno ac singulari* "by another discourse, one and single".
- **Glossary terms re-used, not re-rendered**: *oratio* speech, *res* matter/thing, *nota* mark, *notio* notion, *descriptio*
  description, *translatio* translation, *privantia* privation, *imaginatio* imagining, *proprium* property, *proprietas* proper
  character, *quaeritur* "the question is", *M. Tullius / Cicero* as printed, *Topica* *Topics*, *in Rhetoricis* *Rhetorics*.

### Polarity read (own, s107–s205)
Read the English against the Latin twin for every *non, nec, neque, ne, nisi, nullus, nihil, nunquam*: s109, s110, s112, s113,
s114, s115, s116, s117, s118, s119, s121, s123, s124, s125, s126, s127, s128, s129, s131, s136, s137, s138, s139, s145, s146,
s147, s152, s156, s160, s161, s163, s182, s183, s184, s188, s193, s194, s196, s197, s199, s201, s203 all carry their negation;
none added, none dropped. s137 (two negations) is argued in its crux above. s112 *nihil interest* "it makes almost no
difference" (*pene* carried). No contradiction between neighbours found.

## Stint 3 (s206–s313)

Stint 3 (A7c, Opus, 2026-12-02): sentences s206–s313 of chunk 0000 (cols 904A–910C, to the end of the work), appended to the
`⟦p1⟧` line of `0000.md` after stint 2's last word; no earlier text changed. Collated at the plate word by word: col 904 on the
second printing p447 (our p457 is heavy and clipped at the right edge; our scan read for the doubtful lines only), cols 905–910
on our scan pp. 458, 459, 460 (clean), with the second printing pp. 448, 449, 450 opened for every site below. §0 glossary and §1
conventions kept unchanged. **The work ends at 910C** (*Haec acuto quoque satis esse duxi.*) on both printings, above the double
rule under which *TOPICORUM ARISTOTELIS LIBRI OCTO, AN. MANL. SEV. BOETII INTERPRETE. LIBER PRIMUS. CAPUT PRIMUM* begins: the Latin
chunk ends exactly where Migne's text does. Every mid-sentence anchor (s208 [0904B], s230 [0905C], s241 [0906B], s256 [0907B],
s262 [0907C], s289 [0908D], s300 [0909B], s305 [0909C]/[0910A], s307 [0910B], s313 [0910C]) is translated through to the
sentence's end, and s313 is translated to *duxi.*

**Apparatus fired in s206–s313: 1 `[sic:]` (910B *sorte*) · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]`).**

### The one marker
- **910B s309 `[sic: *sorte*]`** *nisi sorte, si quid memoriae causa retulit in libellum, id numerabitur in actis*. Read at the
  plate on BOTH printings: our scan p460 (col 910B, zoomed ×2: a round *s*, not a long ſ, clearly *sorte*) and the second printing
  p450 (zoomed: *nisi sorte,si quid memoriae*). The TEI has *sorte* too. The sense is Cicero's *nisi forte* (*Phil.* I.19, which the
  passage quotes), and the work itself writes *ne forte* at 907C (s264). English: "unless by chance [sic: *sorte*]". "By chance" is
  both a literal sense of *sorte* (*sors*, chance) and what *forte* means, so the rendering is not a repair hidden in the English;
  the marker carries the type; the clause keeps its *nisi* (7a⁗: the conjunction is outside the marker).

### E11 / TEI faults (filed in `data/briefs/7782-PENDING-TEI-PATCHES.md`; English renders the plate)
- **0906B s242 E11** TEI *tota accusatio ista mnnita est*: our scan p458 prints *mnnita* (a turned *u*, zoomed; the TEI copied it);
  the second printing p448 prints *munita* (clean). *mnnita* does not construe; English follows *munita*, "is now fortified". No
  marker (a printing difference accuses no one). Pending patch toward *munita*.
- **0907C s262** TEI *αἰτιωδὴς.* (grave). Our scan p459 prints *αἰτιωδής* (acute on η; zoomed ×2.5 at 300 dpi, agreeing with stint
  1's 600 dpi read); the second printing p449 *αἰτιώδης*. The TEI's grave is printed by neither: a digitization fault. The English
  prints our plate's *αἰτιωδής* (the printing the TEI follows); pending patch to *αἰτιωδής*.

### Printing differences where the TEI construes (recorded, not patched)
- **0904B s208** our scan p457 *sola quaeque definiuntur* (= TEI), second printing p447 *definitur*. Both construe; English "each
  thing is defined alone".
- **0904C s215** our scan p457 *ut turba reipublicae, chaos est legum* (zoomed; = TEI), second printing p447 *tuaba reipublicae, chaos
  legum* (a wrong sort and no *est*). Ours construes; nothing changes. Same column, second printing *mellus* for *melius* (s217).
- **0907A s255** our scan p459 *dicit esse postremum* (= TEI), second printing p449 *dicitur esse postremum*. Both construe.
- **0910A s307** our scan p460 *sed e[?] ipsa concedo* (the second letter worn away), second printing p450 *sed ea ipsa* (clean) = TEI.
- Greek, accents only (English copies the Latin twin, §1.6): 904A *ἀνὴρ ἐστὶν ὁ ἄνθρωπος* and *κατὰ διαφορὰν* (second printing p447
  *κατά διαφο-ράν*); 904B *κατὰ μεταφορὰν* (p447 *κατὰ μεταφοράν*); 906A *ἐννοηματική* (our p458 shows a grave-like final accent, not
  resolved).

### Cruces (s206–s313)
- **904A s206** *ita locum nomine uno cujus rem quaerebat alia appellatione ad verbum posita per diffinitionem quid esset, ostendit,
  sedem dicendo*: rendered "so, with another appellation set down word for word for the one name whose matter he was asking, he
  showed through definition what place was, by saying seat". No quotation marks (§1.8). The Greek example *ἀνὴρ ἐστὶν ὁ ἄνθρωπος*
  has no Latin gloss, so none is given (E3).
- **904A s207** *Sexta κατὰ διαφορὰν, species diffinitionis est*: Migne's comma kept as an apposition, "The sixth, κατὰ διαφορὰν, is a
  species of definition".
- **904A s208** *non nisi appositis differentiis … exprimit* "does not express … except with differences applied" (both negatives
  carried). *sola quaeque definiuntur* "each thing is defined alone".
- **904B s209** Terence (*Adelphoe* 57–58, unnamed beyond *Terentii*): *hoc pater ac dominus interest* "in this a father and a
  master differ".
- **904B s210** *nihil interest quam jus atque vis* (no *tam* printed): "there is no difference but law and force". *immanem*
  "monstrous".
- **904C s213** *vituperet / vituperatio* "vituperate / vituperation" throughout (s213, s252, s255, s256); not in §0, kept one way.
- **904C s214–s218** *longe petita translatio* "translation sought from afar" (glossary *translatio*); *turpis / turpitudo* "base /
  baseness", *honestus / honestas* "honourable / honourableness" (as stint 2), *inhonesta* "dishonourable" (s290);
  *temperamentum / temperavit* "tempering / tempered"; *particula* "particle" (the *quasi*).
- **904C s215** *ut turba reipublicae, chaos est legum* rendered with Migne's comma: "as: the turmoil of the commonwealth, it is the
  chaos of the laws".
- **904C s216** *etiam si sit quasi* "even if there is an *as if*" (the word *quasi* itself, picked up by *particula*).
- **904D s217** *patratio* "consummation" (s217, s218); *veneris* is printed lower-case, "venery".
- **904D s220** No *est* after *diffinitionis*: rendered verbless as printed ("The eighth species of definition, …, as: …"). *hoc
  genere diffinitionis* "this kind of definition" (non-Porphyrian *genus* = "kind", stint 2's rule; also s230, s246, s253, s288).
- **905A s225** Cicero (*De inventione* I.44 *aliter ac dicuntur*) is printed *aliter ac debentur* on both printings (our p458; second
  p448) and in the TEI: a real word, rendered literally, "otherwise than they are owed". s227 then has *aliter ac dicitur* "otherwise
  than it is said", as printed. Not marked (it construes).
- **905C s230** The stamp runs *Quo genere diffinitionis Deus diffiniri potest.* into s230 across [0905C]; kept inside s230.
- **905C s231** *cognitionem Dei … supponit*: subject unexpressed (the definition); *supponit* "substitutes" (kept apart from
  *subjicit* "places beneath").
- **905C s232** *intellectus* "understanding" (stint 2's rendering); *mens* "mind"; *anima* "soul".
- **905C s233** *quod etiam diffiniri non potest id Deum esse* "that that which cannot even be defined is God".
- **905D s235** The Greek copied from the twin: *ἐννοιματικήν / ἐννοιματική* here and s239 *ἐννοιματικής*, against *ἐννοηματική*
  at s237, s254, s255 (both spellings print; §0 notes it). Cicero (*In Pisonem*) to Piso: singular → "thee/thou" (§1.7);
  *consulenti respondendum putavit* "did anyone think that thou, consulting, must be answered?" Two `?` kept, with the lower-case
  continuation (*quisquam*).
- **905D s236** *animo esse oportet consilio, fide, …* ablatives of quality: "he must be of spirit, of counsel, of faith, …".
  *animus* is rendered "spirit" at s236 (courage) and at s250, s251 because *mens* "mind" stands beside it; s246 is "mind" (Wilson 2026-12-22, tier ruling); stint
  1's s185 "the mind" for *animus* stands alone and is not touched. *superior oratio et consequens* "the earlier and the consequent
  speech".
- **906A s237** *unde ἐννοηματική, haec erit diffinitio* "whence this definition will be ἐννοηματική".
- **906A s239** *quod diffinies* "that which thou wilt define" (generic 2nd singular, §1.7; likewise s226 *intelligas* "thou mayest
  understand", s271–s274 *quaeras, convertas, diffinias*, s300 *quaeres*). s233 *addas* rendered "you add" and s244 *legite* is
  plural "read … you will understand".
- **906A s240** *Anchise* printed (ablative-genitive form of the name), rendered "Anchises".
- **906A s241** *omonyma* (printed without *h*) "homonymous". *ut Ajax et Oileus et Thelamonius* "as Ajax, both Oileus and
  Thelamonius" (the two Ajaxes; *Thelamonius* as printed). *ubi aliquem pudor aut metus est nominare* "where it is a matter of shame
  or fear to name someone". *de domo sua sic* "thus concerning his own house" (Cicero's *De domo sua*, no title supplied, as stint 2
  did with *pro Cornelio*). The stamp runs *Item subvenit …* into s241 across [0906B]; kept inside s241.
- **906B s242** *descripsisti ne ejus necessarium nostrum competitorem istum ipsum;* printed with *ne* as a separate word on both
  printings (p458; p448 at a line end without hyphen). Read as the enclitic of *descripsistine* (a word division, not an emendation):
  "Hast thou described his intimate, our competitor, that very man;", Migne's semicolon kept, no `?` added.
- **906B s244** *Majestatis ipsa sunt* "The very things are of majesty"; *nulla tenuissima suspicione* "by no suspicion, the
  slightest".
- **906B s246** *unum illum quem nolumus* "that one man whom we do not wish" (no infinitive printed; none supplied). *a genere* "from
  family" (a person's *genus* among Cicero's attributes of persons, with *patria, corpore*: neither Porphyry's "genus" nor the
  "kind" of a definition). *casibus* "fortunes".
- **906C s247, s249** *respondeatur* "let it be answered". s249 *cui dodrans deest, ut sit assis* "that to which a *dodrans* is
  lacking, so that it may be of an *as*" (the coin-fractions kept in italic Latin). The Greek of the eleventh kind is copied from the
  twin (*κατ' ἔνδειαν τοῦ πλήρους ἐξ αὐτοῦ γένους*), which differs from the §0 table's normalised form.
- **906C s250–s251** *Lex est mens, et animus, et consilium, et scientia civitatis* "Law is the mind, and the spirit, and the counsel,
  and the knowledge of the city". s251 *scientia posita est* singular, "and knowledge, is set in the laws". *non adhibita oratione
  diffinitionis* "not applying the speech of definition".
- **906D s252** *quod a nobis conversim oratione sua forma diffinitionis accepit* "what, turned about by us, received in its speech the
  form of definition". *nec tamen genus est ut substantialis habeatur οὐσιώδης* "nor yet is it a genus, so that it is held
  substantial, οὐσιώδης". *consequens enim est ut …* "for it is consequent that …". *servitus* "servitude".
- **907A s253** *collatione* "by collation" (§0, *collatio*), *articulum* "point".
- **907B s256** The stamp runs *Jure igitur per vituperationem …* into s256 across [0907B]; kept inside s256. *ad aliquid*
  "toward something" (§0, the fourteenth kind).
- **907B s257** *et quod hoc additur quid sit inferior* "and because this is added, what the inferior is", literal.
- **907B s259** Cicero (*Topica* 28: *praetoris edictum legem annuam dicunt esse*) is printed *praeter edictum legem animam dicunt
  esse* on both printings (our p459; second p449) and in the TEI. It construes, so it is rendered as printed: "say that, besides the
  edict, law is the soul". Not marked.
- **907C s262** The stamp runs *Quinta decima species est αἰτιωδής.* into s262 across [0907C]; kept inside s262 (Greek: see above).
- **907C s263** *super terras / sub terris* "above the earth / beneath the earth".
- **907C s266** *magno … discrimine* "by a great divide" (kept apart from *discretio* "distinction" and *separatio* "separation");
  *commodata* "lent".
- **907D s269** A protasis with no apodosis, rendered as printed ("If that speech which defines has either embraced more, or declared
  less than the matter is full.").
- **907D s270** *parem potentiam exprimendae atque ipsum vocabulum praestet*: *exprimendae* is a feminine gerundive with no noun
  (both printings, p459/p449, and the TEI); rendered "a power of expressing equal to the word itself". *se invicem collata*
  "brought together with each other" (the participle; the noun *collatio* keeps "collation").
- **908A s275–s279** *peccat / peccavit* "errs / erred"; *per abundantiam* "by abundance"; *cupiditas* "cupidity" (also s286),
  *avaritia* "avarice".
- **908A s276** *dicimus enim, quod supra est genus magis declarat* "for we say: what is above, the genus, declares more" (Migne's
  comma kept, nothing supplied).
- **908B s278** *quae si exemplum daret et … transmitteret …, essetque illa diffiniendi species …*: the *-que* on *esset* kept,
  "which, if it gave an example and sent the hearer across …, and it would be that species of defining …".
- **908B s282** *mala diffinitio* "a bad definition"; *malus … civis* "a bad … citizen"; the noun *malum* stays "evil" (s220,
  s224, s252, s255–s256).
- **908C s286** *ut aliquid non grave nec magnum continens sit* "that it be one containing something neither weighty nor great".
- **908C s289** *(ut ipse ait)* is a plain parenthesis in the Latin (not an `[n:]`), kept in parentheses. *utilitas* "usefulness"
  (as stint 1's s2).
- **908D–910B s291–s312, the *Philippics* passage**: *acta / actum / actus* "acts / act / act"; *chirographa* "chirographs";
  *togatus* "in the toga"; *imperium* "command"; *lator* "carrier" (of a law, *lata* "carried"); *potior* "preferable";
  *comitia centuriata* "the centuriate assemblies". The four members of §0 (*approbatio, deductio … ad speciem, destructio,
  reprehensio*) kept exactly.
- **909A s294** *ejus qui sit in republica cum potestate degentis* (a relative clause and a participle for one person) "of him who
  is in the commonwealth, living with power".
- **909A s297–s298** The stamp splits *quid Cn. | Pompeii tertius consulatus* at the abbreviation point (a segmenter artifact, not a
  sentence end). The English keeps both ids: s297 ends "what of Cn." and s298 begins "Pompeius's third consulship". s298 keeps
  Migne's `?` and the lower-case *nempe* "surely".
- **909A s300** The stamp runs *Sequitur reprehensio …* into s300 across [0909B]; kept inside s300. *magis hoc esse quod nos
  dicimus approbamus* "we approve that this which we say is so the more".
- **909B s303** *Ac deinde concedens magis suam confirmet diffinitionem, dicatque potiorem.* Subjunctives with no governing verb
  (they continue s302's *ut … doceat*): rendered "And then, conceding, that he may confirm his own definition the more, and call it
  preferable." Both printings agree with the TEI (p460; p450).
- **910A s306** *quia domesticus actus est* "because it is a domestic act" (singular, as printed, after plural *chirographa*);
  *hanc consequentiam* "this consequence" (feminine singular; the neuter plural *consequentia* stays "consequents").
- **910A s307** *ita reprehendit chirographa actum non esse* "thus refutes chirographs, that they are not an act";
  *quia consequenter non habent actus* "because consequently they do not have acts", literal. *sed quia per concessionem
  reprehensi, sed ea ipsa concedo* keeps both *sed*: "but because I refuted through concession, but these very things I concede".
- **910B s309** *Deinde concedat conclusurus ex comparatione suam potiorem* "Then let him concede, being about to conclude from
  comparison, his own as preferable". `[sic: *sorte*]`: above.
- **910B s310** *iniquum* "unjust", *iniquitas* "iniquity", *aequitas* "equity" (§0).
- **910C s313** *Haec acuto quoque satis esse duxi.* "These things, even for one who is sharp, I have judged to be enough." The
  anchor [0910C] sits before *duxi* in the Latin and before "judged" in the English.

### Polarity read (own, s206–s313)
Read the English against the Latin twin for every *non, nec, neque, ne, nisi, nullus, nihil, nunquam, nolle*: s208, s210, s214,
s218, s220, s221, s222, s224, s225, s226, s227, s230, s231, s232, s233, s234, s235, s236, s238, s244, s246, s251, s252, s253,
s255, s256, s264, s265, s274, s275, s277, s278, s279, s280, s283, s286, s288, s304, s305, s306, s307, s309, s312 all carry their
negation; none added, none dropped. s208 *non nisi* and s225 *nec … nec* carried as "does not … except" and "neither … nor"; s255
*non enim aut … aut* as "neither … nor"; s244 *nulla tenuissima* as "by no suspicion, the slightest" (no second negative added).
s309's *nisi* stands outside the `[sic:]` marker. No contradiction between neighbours found.

**Cruces count, stint 3:** 1 marker crux, 2 TEI-fault cruces, 4 printing-difference records (+ Greek accents), 53 rendering cruces.

## Blind polarity read (Opus, 2026-12-02): 1 site, source; 0 ours
- **910B s312** *quod ad populum centuriatis comitiis tulit, id in actis Caesaris non habebitur.* "what he carried to the people
  in the centuriate assemblies, that will not be held among the acts of Caesar." The sentence quotes Cicero, *Philippics* I
  (about §24), where it is an indignant QUESTION (Caesar's own laws are not to count among his acts?); printed as a statement it
  asserts the opposite of Cicero's conclusion two sentences earlier (s307, *in legibus, acta Caesaris dissolvi ferendum non puto*).
  **The plate prints a full stop** (our scan p460, col. 910B, read at 300 dpi by the orchestrator), as the TEI does. The English
  follows the plate's point; the *non* is carried. Source-class polarity site, recorded here; no marker (a point, not a word).
  The Cicero reference is the blind reader's from memory and was not checked against an edition.
