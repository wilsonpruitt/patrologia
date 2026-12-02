# *Ars geometriae et arithmeticae* (text 7745, work 2752; PL 63.1352D–1364D), cruces

Printed under Boethius's name by Migne; the English names no author but Migne's heading. Stint 1 (A5a, Opus, 2026-12-02):
plate read of the whole work for notes and figures, re-chunk, sentence anchors, chunks 0000–0001 translated and collated.
Stint 2 (chunks 0002–0004) appends below under its own heading and KEEPS the glossary and conventions in §0–§1.

**Apparatus fired in 0000–0001: 1 `[sic:]` (1353D *quibusdem*) · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]` (no `[cn:]` exists).**

## Titles and bounds (reported, NOT changed)

- **Plate head, our copy (p681, foot of col 1352, under the table that closes the preceding work):** `BOETII LIBER DE GEOMETRIA.`
  Second witness (below): `BOETHII LIBER DE GEOMETRIA.` Colophon on both, 1364D: *Finis lib. de Geometria Anitii Manlii Severini Boetii.*
- **Running heads, our copy:** even pages `INTERPRETATIO EUCLIDIS GEOMETRIÆ. LIB. II.`, odd pages `AN. MANL. SEV. BOETII`. Second witness:
  `EUCLIDIS GEOMETRICA LIB. II.` The running head carries the preceding work's title through this one.
- **Our TEI / manifest:** *Ars geometriae et arithmeticae*. The English head renders our TEI head ("The Art of Geometry and Arithmetic").
  Wilson decides the site title.
- ⚠ **The work does not start at the head of col 1353.** It starts at the FOOT of col 1352 (p681), title plus four and a half lines
  (*Geometria est disciplina … cujus disciplinae magi-*); col 1353 opens *-stri mensores*. That is why our first anchor `[1353A]` stands
  inside ⟦p1⟧⟦s2⟧ of chunk 0000. Our TEI carries no `[1352D]` anchor; the chunk's `colFirst` reads 1353A. Not patched (an anchor is
  markup the TEI never had, and no rule licenses inventing one); reported for the orchestrator.
- Ends 1364D on p687 with the colophon; p688 (1365/1366) is the index to *De consolatione*.

## TWO PRINTINGS — the finding that governs this whole work

Our scan `raw/scans/pl063/pl063.pdf` (archive.org `patrologiaecurs12goog`) and the copy-text of our Corpus Corporum TEI are **two
different printings of Migne's PL 63** with the same line breaks and column divisions. Measured 2026-12-02 against a second witness
downloaded whole once, `raw/scans/pl063-w2/patrologiaecurs204unkngoog.pdf` (archive.org `patrologiaecurs204unkngoog`, a PL 63;
PDF page = (column + 15)/2 at these columns, corners checked: p683 = 1351/[1352], p684 = 1353/1354, p685 = 1355/1356, p686 = 1357/1358,
p687 = 1359/…). (`patrologiaecurs208unkngoog` is a second copy of that same printing, PDF page = (column + 7)/2, p680 = 1353/1354.)
**At every site in cols 1352D–1357C where our scan differs from our TEI (the 31 rows of the table below), the second witness agrees
with the TEI, letter for letter and comma for comma** (read at 300 dpi crops; the punctuation sites at 1355B–C and 1357A and
*decurrerit* at 1355C were read at whole-page resolution only, clearly enough to see the mark). So the TEI is a faithful transcription of the other printing, and **no site in my range is
a digitization fault. No TEI patch was written.**

The two printings each have errors the other lacks: our scan has *Geometrica* (1352D), *dialecti*, *accensum*, *loco colliva*,
*loco arida*, *dixtinxit*, *duos*; the TEI's printing has *sine rationis* (1355B), *De domo proprietas*, *Severini*; at 1359A our scan
alone adds an inline query *servus (secundus?) est*, and at 1358C our scan prints *quos Nilus* where the TEI's printing has *quos
nullus*. Which is the first printing is not settled here (the archive metadata of the witness says 1844, which cannot be right for
PL 63; our scan's queries and corrections look like a later corrected printing). **Wilson to rule; the convention below holds until then.**
⚑ **Ruled 2026-12-02: E11 extended to PL 63 and PL 64.** Where the two printings differ and only one construes, the English follows
that one and the TEI is patched toward it (six sites in this work, all toward our scan: §1 convention 1, C2, C41–C45, §Z).

### Variant table, cols 1352D–1357C (our scan vs TEI = second witness)

| col | our scan (`patrologiaecurs12goog`) | TEI = `patrologiaecurs204unkngoog` | English follows |
|---|---|---|---|
| 1352D | *Geometrica est disciplina* | *Geometria est* | TEI ("Geometry") |
| 1352D head | *BOETII* | *BOETHII* | (head not in our Latin) |
| 1353C | *qui dialecti similiter* | *dialectici* | TEI |
| 1353C | *syllogismo, si res poscit, utitur* | no commas | TEI |
| 1353C | *enthymemate*; *mentis conceptio* in italic | *enthimemate*; roman | TEI ("enthymeme"; "conception of the mind" in our quotes) |
| 1354A | *vir accerrimus* | *acerrimus* | TEI (same word) |
| 1354B | *per accensum praecelsi* (600 dpi, clean) | *per ascensum* | TEI ("along the ascent") |
| 1354C | *in pedes 360* | *361* | TEI numeral |
| 1354D | *in pedes 960* (600 dpi) | *962* | TEI numeral |
| 1354D | *in pedes 10340* (600 dpi) | *1340* | TEI numeral |
| 1354D | *in pedes 20000* | *2200* | TEI numeral |
| 1354D | *in Alpes* | *in alpes* | TEI ("the alps", lower case) |
| 1355A | *augustinorum quae* | *augustinorum, quae* | TEI |
| 1355A | *quae loco colliva* | *quae loca colliva* | TEI |
| 1355B | *De domus proprietate* | *De domo proprietas* | TEI, literally ("On the house, property.") |
| 1355B | *caeterorum ratione finis; inter plures* | *caeterorum sine rationis, inter plures* | **our scan** (the one exception, see C2); TEI patched to it under E11, 2026-12-02 |
| 1355B | *possessiones : dum hoc* | *possessiones, dum hoc* | TEI |
| 1355C | *haec sunt : non quod* | *haec sunt, non quod* | TEI |
| 1355C | *habebit ; quae res* | *habebit, quae res* | TEI |
| 1355C | *tam violentus decurrit* | *decurrerit* | TEI |
| 1356A | *similis subsiccivus conditionis* | *condictionis* | TEI ("condition", Pattern 9 spelling) |
| 1356B | *In montibus loco arida* | *loca arida* | TEI |
| 1356C | *agrorum expectant* | *ex-/spectant* | TEI (same word) |
| 1356C | *fines duos cuneati* | *fines duo cuneati* | TEI |
| 1356C | *et fabriciis constructos* | *fabritiis* | TEI (same word) |
| 1356D | *mensuras dixtinxit* | *distinxit* | TEI |
| 1356D | *dextera ac sinistra* | *dextra ac sinistra* | TEI (same word) |
| 1357A | *iter publicum : hi tales* | *iter publicum, hi tales* | TEI |
| 1357C | *Imp. Severi et Antonini j.* | *Imp. Severini et Antonini j.* | TEI ("Severinus") |
| 1357C | *Imp. Arcadii j.* | *Archadii* | TEI ("Arcadius", same name) |
| 1357C head (0002) | *Nomina lapidum finalium et arcarum positiones* | *archarum* | for stint 2 |

Not counted as variants: worn or broken sorts of our copy only (1353A *lcnga*, 1353D *finiįur*, 1356C *tumcr*, 1357B *adjiciuntnr*,
*virum . et*), and the hyphen at the 1352/1353 column break (*magi-|stri*), which the TEI rejoins as *magistri* before `[1353A]`.

## §0 · GLOSSARY: one English rendering per term, for the WHOLE work (stint 2 inherits it; no new rendering of a glossed term)

Read ahead in all five Latin chunks. Where one Latin word has two referents in this work, both are listed and kept apart on purpose.

**Surveying (chunks 0000–0002)**

| Latin | English | note |
|---|---|---|
| *geometria*; *geometricus* | geometry; geometer (adj. geometrical) | |
| *disciplina* / *ars* / *scientia* | discipline / art / science | |
| *mensor*; *agrimensor* | surveyor; land-surveyor | |
| *dimensio*; *mensura*; *metior* | measurement; measure; to measure | *terrae dimensio* "the measurement of the earth" |
| *terminus* (surveying) | boundary-mark | stones, posts, mounds alike; *termini cursorii* etc. below |
| *terminus* (arithmetic, 0002–0004) | term | the terms of a series or of the table; a different referent, kept apart |
| *finis*, *fines* | boundary, boundaries | *controversia de fine* "on the boundary"; *finem faciunt* "make the boundary" |
| *finalis* | boundary (adj.) | *lapis finalis* "boundary stone", *signa limitum finalium* "signs of the boundary balks" |
| *finitimus* | bounding | *finitima linea* "the bounding line" |
| *limes*, *limites* | balk, balks | the surveyed strips between centuries; *limites maximi* "greatest balks" |
| *decimanus*, *cardo* | *decimanus*, *cardo* | technical, carried in italic Latin |
| *scamnum*, *striga* | *scamnum*, *striga* | technical, italic Latin |
| *locus*, *loca* | place, places | *controversia de loco* "on the place" |
| *ager*, *agri* | land (sing.), fields (pl.) | *ager subsiccivus* "*subsiccivus* land"; *agri* "fields" |
| *fundus* | estate | |
| *subsiccivus/-a* | *subsiccivus* (land), *subsicciva* (places), *subsiccivi* (fields) | italic Latin, our TEI's spelling, nominative of the noun it agrees with |
| *extraclusus* | shut-out | keeps the play *extraclusus … ultra … clauditur* "shut-out … shut beyond" |
| *assigno*, *assignatio* | assign, assignment | |
| *colonia*; *colonus* | colony; colonist | |
| *centuria* | century | the surveyed square |
| *jugerum*, *jugera* | *jugerum*, *jugera* | italic Latin |
| *intercisivi* (*agri*) | *intercisivi* | italic Latin: "which we have named" |
| *trifinium*, *quadrifinium*; *quadrifinius* (0002) | *trifinium*, *quadrifinium*; *quadrifinius* | italic Latin |
| *colliva* (*loca*) | *colliva* | italic Latin |
| *augustini* (*pascua … augustinorum*) | *augustini* | italic Latin, nominative |
| *jus ordinarium* / *jus publicum* | ordinary law / public law | |
| *possessor*; *possessio*; *dominus* | possessor; possession; owner | |
| *controversia* | controversy | as in 7792 |
| *genus*, *genera* | kind, kinds | *genera controversiarum*, *quot genera angulorum* |
| *alluvio* | alluvion | |
| *ripa*; *alveus*; *torrens* | bank; channel; torrent | |
| *divergia aquarum* | the partings of the waters | |
| *forma* | form | the surveyor's plan as well as the geometric form; one word |
| *figura* | figure | |
| *descriptio* | description | the geometer's drawing, the *descriptio* of the demonstration, and the tables of 0004 (*descriptio quae supposita est*); one word |
| *formula* | formula | 0004 *praepositae formulae* |
| *signum* / *nota* | sign / mark | *a nota ad notam* "from mark to mark" |
| *titulus* (boundary sense) | tablet | *in effigiem tituli* "in the likeness of a tablet"; *omnis titulus inscriptionibus* |
| *titulus* (book sense, 0002 1359A) | title | *Tituli inscriptio* "the inscription of the title"; a different referent, kept apart |
| *inscriptio*; *scriptus* (*lapis*) | inscription; inscribed | |
| *in effigiem* | in the likeness of | |
| *arca/archa finalis* | boundary chest | the head of 0002 *archarum positiones* "positions of the chests" |
| *grumus* | *grumus*, pl. *grumi* | italic Latin; the Latin glosses it (*id est congeriem petrarum*) |
| *agusteus* (*terminus*) | *agusteus*, pl. *agustei* | italic Latin; glossed *id est rotundos* |
| *augustus* (*terminus*, 0002) | *augustus* | kept distinct from *agusteus* |
| *angustalis* (*terminus*, 1354D) | *angustalis* | italic Latin; see C6 |
| *cursorius*, *-ii* (*termini*) | *cursorius*, *cursorii* | italic Latin: "whom we call"; 0002 *Spatula cursoria* also *cursoria* |
| *itinerarius*, *-ii* | *itinerarii* | italic Latin |
| *noverca*, *-ae*; *cunabula*, *-ae*; *scorpio*, *-ones*; *calavio*, *-ones*; *legonatus* | carried in italic Latin | stone and mark names; the English never glosses a name the Latin does not gloss |
| *meta* | turning-post | |
| *maceria* | rubble walling | |
| *arbores antemissae* | trees sent ahead | |
| *tabularium Caesaris* | the record-office of Caesar | |
| *beneficium*; *libri beneficiorum* | grant; the books of grants | |
| *instrumentum* | instrument | the surveyors' documents (as in 7779) |
| *cultellare* | to level | the surveyor's levelling of a slope |
| *rectura* | straightness | |
| *rubrica* | rubric | every head *… rubrica* "Rubric on …" |
| *praestator* | guarantor | |
| *artifex* | craftsman | |
| *Imp(erator)*; *jussu*, *j.* | the Emperor; by command (of) | the abbreviation *j.* is rendered in full |

**The stone catalogue of 0002 (1357D–1358A)** is a list of stone-type NAMES (*Orthogonius, Isopleurus, Isosceles, Exculenus,
Hexagineus, Sumbus, Trapideus, Parallelogrammus pentagonus, Septagenus, Sinagonus, Simmatus, Centustatus, Trivortinus,
Amicirculus, Varoberinus, Trudeus, Mauspleus, Lippus, Kalasiones …*). **Convention: a NAME is carried in italic Latin exactly as
printed (no case change needed, they are nominatives); a DESCRIPTIVE PHRASE built of ordinary Latin words is translated** (*Terminus
lineatus* "lined boundary-mark", *Terminus in summo acutus* "boundary-mark sharp at the top", *Terminus Graeca littera scriptus*
"boundary-mark inscribed with a Greek letter", *Lapis molaris* "millstone", *Monumentum* "monument", *Terminus rotundus* "round
boundary-mark"). Where a name and a description are joined by *sive* or *id est*, carry the name and translate the rest.

**Geometry, the didactic dialogue and the arithmetic (0002–0004)**

| Latin | English | note |
|---|---|---|
| *D.* / *M.* | *D.* / *M.* | the speaker sigla as printed (Disciple / Master), not expanded |
| *linea recta*; *superficies*; *punctum* | straight line; surface; point | |
| *angulus planus / obtusus / hebes / rectus / acutus* | plane / obtuse / blunt / right / acute angle | *obtusus* and *hebes* kept apart |
| *diametrus*; *parallelogrammum*; *circulus*; *figura* | diameter; parallelogram; circle; figure | |
| *divitrica linea* (1358B) | *divitrica* line | italic Latin |
| *extremitas*; *summitas* | extremity; summit | |
| *stadius*; *leuca*; *arrapennis*; *centua*; *climate* | stade; league; *arrapennis*; *centua*; *climate* | the last three italic Latin as printed |
| *isagogica* | introductory [matters] | |
| *propositio, dispositio, distributio, descriptio, demonstratio, conclusio* | proposition, disposition, distribution, description, demonstration, conclusion | the six parts; *praepositio* (1358B) "pre-position", kept apart from *propositio* |
| *epipeda* (*in epipedis*) | *epipeda* | italic Latin |
| *rationales et irrationales lineae* | rational and irrational lines | |
| *solida* | solids | |
| *numerus par / impar* | even / odd number | |
| *pariter par*; *pariter impar* | evenly even; evenly odd | |
| *compositus / incompositus* | composite / incomposite | |
| *perfectus / imperfectus* | perfect / imperfect | |
| *superfluus* / *diminutivus* | superfluous / diminished | the abundant and deficient numbers; Boethius's words, kept |
| *divisibilis / indivisibilis* | divisible / indivisible | |
| *particularis* | particular | |
| *solidus*; *sphaericus* | solid; spherical | |
| *multiplex*; *submultiplex* | multiple; submultiple | |
| *superparticularis*; *subsuperparticularis* | superparticular; subsuperparticular | |
| *superpartiens*; *subsuperpartiens* | superpartient; subsuperpartient | |
| *multiplex superparticularis / superpartiens* | multiple superparticular / multiple superpartient | |
| *sesquialter*, *sesquitertius*, *sesquiquartus* | sesquialter, sesquitertian, sesquiquartan | |
| *superbipartiens*, *supertripartiens*, *superquadripartiens* | superbipartient, supertripartient, superquadripartient | |
| *duplex*/*duplus*; *triplex*/*triplus*; *quadruplus*; *decuplum* | double; triple; quadruple; tenfold | |
| *inaequalitas*; *aequitas*; *aequalis* | inequality; equality; equal | |
| *species*; *ordo*; *versus*; *series* | species; order; row; series | |
| *medietas* (of a number, 0002 1360D–1361C) | half | *duodenarii medietas 6* |
| *medietas* (between terms, 0004) | mean | *duorum terminorum una medietas*; a different referent, kept apart |
| *pars tertia, quarta …* | third part, fourth part … | |
| *summa*; *corpus*; *cumulus* | sum; body; heap | *toto corpore* "the whole body" (of the number) |
| *latitudo*; *longitudo*; *angulus* (of the table) | breadth; length; corner | in the table of 0004 *angulus* is the table's corner, not a geometric angle; kept apart |
| *latus*; *altrinsecus* | side; on either side | |
| *tetragonus* | tetragon (tetragonal) | kept distinct from *quadratum* "square"; the Latin defines it at 1364B |
| *longilaterus* | long-sided | the Latin defines it (*longilateros autem voco*) |
| *unitas*; *binarius, ternarius … denarius* | unity; two, three … ten | the *-arius* numbers rendered as the number ("the number six" where the Latin has *senarius numerus*) |
| Arabic numerals | as printed | never converted to words, never corrected |
| *Nicomachus*, *Varro*, *Timaeus*, *Plato*, *Euclid* | so | |

## §1 · CONVENTIONS (both stints)

1. **Which text the English translates.** The English translates OUR LATIN TWIN (Corpus Corporum = the second witness's printing,
   verified at that printing's plate). Our scan's differing readings are a different printing of Migne: **crux only, no `[sic:]`,
   no `[var:]`, no TEI patch** (CLAUDE.md, the PL 114 *Bethehem*/*Bethlehem* ruling: two clean printings that differ have no one to
   accuse). Each such site goes in a variant table like the one above.
   **One exception, by analogy with translation-style E11 (ruled for PL 122 only):** where the twin's reading does not construe and
   the other printing's PRINTED reading does, the English follows the construing printed reading, with a crux and no marker.
   Used once in stint 1 (C2). Never on a guess: the construing reading must be printed in one of the two copies.
   ⚑ **Superseded at six sites, 2026-12-02: Wilson extended E11 to PL 63.** The six exception sites (C2, C41–C45) are now
   **patched in the TEI toward our scan** (`data/tei-patches/7745.json`), so the Latin pane and the English agree; the crux records
   the second printing. Every other printing difference in this work still follows the TEI as above (both readings construe).
2. **`[sic:]`** only where BOTH printings carry the same defective type (read on our scan and on the second witness). Stint 1: one,
   1353D *quibusdem*.
3. **Numerals.** Arabic numerals pass through exactly as our Latin prints them, including the ones our scan prints differently
   (1354C–D) and any that look arithmetically wrong. Stint 2: our scan and our TEI differ in numerals on p686 as well (seen in
passing, NOT collated: e.g. the perfect numbers at 1361D and *24 in …* at 1362C); collate them at the plate and witness.
   Never correct a numeral in the English; log it.
4. **Figures and tables.** The TEI carries no drawing. **Do not redraw or describe a figure in the English, and add no `[ed:]` for
   it** (left to Wilson; see the inventory). Words printed inside a figure and absent from our Latin are recorded here, not added.
5. **Bracket supplies.** `[word]` in the English is our supplied word, as across the corpus; Migne prints no brackets in this work's
   range read so far. A supplied word never carries a negation or a numeral.
6. **Terms of art kept in Latin** are italic and given in the nominative of the printed spelling (the printed inflected form is the
   Latin twin's business; italics here are a translation choice, not a claim about type, and carry no marker).
7. **Punctuation follows our Latin twin** (Pattern 8), including commas where English would want a semicolon, and *Nonne …* closed
   with a full stop (1353C).
8. **Heads**: *… rubrica.* "Rubric on …", italic as printed.

## §2 · FIGURE AND TABLE INVENTORY (the whole work, pp. 681–687, read 2026-12-02)

| # | col / position | what it depicts | words or numerals printed inside | in our TEI? |
|---|---|---|---|---|
| F1 | col 1356A–B, between *…subscriptum habere debebit.* and *Ager est similis subsiccivus…* (p683, upper right) | a long rectangle with a double frame, divided into three fields by two narrow double uprights: left field labelled **Locus.**, right field **Locus**, centre field a double circle enclosing a small rectangular label of three lines | **Locus.** / **Locus** (clear, both copies); the three-line label inside the circle is **illegible on both copies** at 600 dpi (our copy shows a first word beginning *Su…* and broken letters after it; NOT transcribed) | **No.** Neither the figure nor its words |

That is the only figure or table the work prints. Checked and recorded:
- **No abacus-counter table, and no *igin / andras / ormis* names anywhere in cols 1352D–1364D.** The table of letters A–M with *x / c /
  xc / cc / mc* entries at the foot of col 1352 (p681) is the *figura unciarum* of the PRECEDING work (*Interpretatio Euclidis
  Geometriae* lib. II, *De minutiis*), set above our title; so are the three mountain diagrams on p681.
- **The "descriptions" the arithmetic refers to are NOT printed.** 0004 opens *Descriptio autem quae supposita est hoc modo facta est*
  (1362A) and later *Sit enim talis descriptio* (1363A), *praepositae formulae* (1363A), *in ipso modulo descriptionis apparet*
  (1363C): Migne prints running text only on pp. 686–687, no table. Stint 2: render the references as printed; do not supply a table.

## §3 · Foot notes

**Checked zero.** Every page of the work (p681 col 1352D, pp. 682–687) read for a foot-of-page apparatus at full width and mid-page:
no foot rule, no numbered, asterisk or letter notes, and no raised key in the text. `data/plate-notes/7745.tsv` is header-only by
design; `inject-plate-notes.mjs 7745 --dry-run`: 0 notes, 0 injected, 0 skipped.
⚑ One INLINE editorial query exists in OUR SCAN ONLY: 1359A *servus (secundus?) est* (p685). The second witness and our TEI print
*servus est* with no query. It is not a foot note and it is not in our Latin; stint 2 logs it as a variant (convention 1).

## §4 · Cruces, chunks 0000–0001

- **C1 · 1353D *quibusdem* — `[sic:]`.** Printed so on our scan and on the second witness; the TEI carries it. Not a Latin word. The
  English renders the sense "certain" with Migne's type in the marker (Pattern 7 amended 2026-09-05): `certain [sic: *quibusdem*]`.
  Conjecture *quibusdam*.
- **C2 · 1355B *an in rigore sit caeterorum sine rationis, inter plures*** (our twin; the second witness prints the same). *sine
  rationis* does not construe. Our scan prints *caeterorum ratione finis; inter plures*, which does: "whether it is in the straight
  line of the others by the reckoning of the boundary". **The English follows our scan's printed reading** (convention 1's exception)
  with no marker. Proposed for Wilson: a TEI patch toward our scan here (`sine rationis,` → `ratione finis;`) if the E11 ruling is
  extended to PL 63. Not written: the brief licenses patches for digitization faults only, and this is a printing difference.
  ⚑ **Resolved under E11 (Wilson, 2026-12-02; E11 extended to PL 63): TEI patched toward OUR SCAN** (`sine rationis` → `ratione finis`, `data/tei-patches/7745.json`, col 1355B); the Latin pane now prints our scan's reading and the English agrees with it. The second printing's reading is recorded here; no marker. Only the two words were patched: the TEI's comma after them stands (our scan prints a semicolon; the English has the comma). Our scan re-read at 600 dpi, p683, 2026-12-02: *ratione finis;*.
- **C3 · 1355B *De domo proprietas.*** (twin and second witness; our scan *De domus proprietate*). Rendered literally "On the house,
  property." A list label, elliptical but not a false statement; the exception was not used.
- **C4 · 1352D–1353A *Quoniam … cujus disciplinae magistri mensores ante dicebantur.*** The *quoniam* clause has no main clause;
  rendered as printed ("Since …, of which discipline the masters were formerly called surveyors.").
- **C5 · 1353A Varro's words** are italic in our Latin from *Prius* to *constaret*, across four sentences; the English keeps the
  italic span. *refert* inside the quotation is third person ("he reports"), rendered so.
- **C6 · 1354D *terminus crassus angustalis*.** *angustalis* is printed in both copies; it is not a classical word (perhaps for
  *augustalis*, cf. 0001 *terminos agusteos*, 0002 *Terminus augustus*). Carried as an italic term of art, no marker: no witness
  shows another reading, and it may be the surveyors' own name.
- **C7 · 1353C *Nonne et eloquentiae, ex prioribus geometria probat insequentia … hanc artem.*** Opens as a question and closes with a
  full stop on both copies; *eloquentiae* has no governing word. Rendered "Is it not also of eloquence, geometry proves …" with the
  printed full stop (Pattern 8: no mark supplied).
- **C8 · 1353C *qui sunt potentissimi grammatici, qui apodixis Graece dicuntur*.** Masculine *qui … grammatici* is read with
  *syllogismo* (masc.) understood: "those that are most powerful, the grammatical [syllogisms], which in Greek are called *apodixis*".
  "grammarians" would make the clause say that grammarians are called *apodixis*. *apodixis* carried in italic as printed.
- **C9 · 1353D *et ipse denique probat*.** Masculine *ipse* with no masculine subject in reach (geometry is feminine); rendered "he
  himself", which leaves the reference as open as the Latin does.
- **C10 · 1353D *Et si quadratum paribus horis efficiat*.** "at equal hours", literally; a reader may suspect *oris* "edges", which
  neither copy prints. Not glossed.
- **C11 · 1353D *per solum cursum*.** Rendered "through the course alone" (*solum* as the adjective); *solis* "of the sun" is a
  conjecture neither copy prints.
- **C12 · 1354A *ut nec ipsius auctoris gloria pereat, ut nobis … veniat*.** Two *ut* clauses with no connective; rendered so.
- **C13 · 1354B *Haec quae divus Augustus assignatus urbes provinciarum exercitui jussit …*.** The sentence does not construe:
  *assignatus* is nominative with *Augustus* ("Augustus, assigned,"), and *jussit* governs both an accusative of things and two
  infinitives. Rendered word for word; nothing repaired. Probably *assignatas* (with *urbes*); neither copy prints it.
- **C14 · 1354B *ut ille maxime propugnaculo est*.** "as that is above all for a bulwark" (predicative dative), literally.
- **C15 · 1354B–C *hostis … eos*.** Singular enemy, plural pronoun; the English keeps both ("the enemy … them").
- **C16 · 1354C–D the distance list.** Our twin's numerals 361, 962, 1340, 2200 are rendered; our scan prints 360, 960, 10340, 20000
  (variant table). Not corrected.
- **C17 · 1355A *quae loca colliva appellant*** (our scan *loco*). TEI followed.
- **C18 · 1355B *ut potui ego comprehendere, propriae sunt nominandae*.** "each in its own right" for *propriae*.
- **C19 · 1355C *Natura per haereditates opinionis hujus generis controversiae fiunt*.** Rendered as printed; *opinionis* hangs.
- **C20 · 1355C *quae res necessitate ripae muniendae sunt*.** Plural *sunt* with singular *res* read as plural "which things";
  rendered so.
- **C21 · 1356A *condictionis*.** Medieval spelling of *condicionis/conditionis* (Pattern 9, no marker; our scan prints
  *conditionis*). "of like condition".
- **C22 · 1356A *et quidquid aliud ad instrumentum mensorum pertinebit ad solum coloniae, sed ad tabularium Caesaris …*.** The *sed*
  sets *ad solum coloniae* against *ad tabularium Caesaris*; rendered with the printed *sed* ("but at the record-office").
- **C23 · 1356B *Summa montium terminos agusteos …*.** A list of accusatives with no verb (*invenimus* of the line before is
  understood); rendered as a list, no verb supplied.
- **C24 · 1356B *in quo loco veteres errantes sacrificium faciebant*.** "the ancients, wandering," literally.
- **C25 · 1356C *qui termino muniuntur*.** Masculine plural *qui* after *viae militares*; "which are fortified".
- **C26 · 1356C *tumor terrae in effigiem limitis constitutos*.** Singular *tumor*, plural participle; the English ("a swelling of
  earth, set up in the likeness of a balk") cannot show the number. Logged so a later sweep does not churn it.
- **C27 · 1356C *Si forte in campestria loca … inveniuntur*.** A protasis with no apodosis; rendered so, with the printed full stop.
- **C28 · 1356D *jubente Augusto Caesare Balbo mensore*.** "at the command of Augustus Caesar, Balbus the surveyor," as printed: the
  ablatives do not say who commanded whom; the usual history (Balbus as surveyor under Augustus) is not imported.
- **C29 · 1357A *et si nocte sive a nota ad notam*.** "and if by night, or from mark to mark", literally.
- **C30 · 1357B *In judicando autem mensorem bonum virum et justum agere, … servare opinionem metris et moribus debet*.**
  Accusative-and-infinitive opening then a finite *debet*; rendered as printed. *metris* "in measures" (not emended to *meritis*).
- **C31 · 1357B *Mutans ergo in professione quae generaliter pro veris adjiciuntur …*.** Singular participle with no subject;
  rendered word for word.
- **C32 · 1357C, the surveyors' list.** The segmenter broke after every *Imp.*; the English joins the whole list under one merged
  marker `⟦s1+…+s12⟧` (the break is the segmenter's, not the plate's). The genitives are rendered "Of Hyginus, of Marcus, by command
  of Caesar Nero"; *Imp. X j.* "By command of the Emperor X". *Severini* (our scan *Severi*) rendered "Severinus" as our twin prints;
  *Archadii* "Arcadius" (same name).
- **C33 · Segmenter.** 0001 ⟦p9⟧: no break before *[1356C] Alia vero* (column mark after the stop); the English keeps one ⟦s2⟧
  over both sentences.

## §5 · Polarity read (my own chunks 0000 and 0001, pair against pair, after writing)

Negations checked one by one and carried: 1353B *nec sine causa* ("not without cause"); 1353C *Nota non tantum … sed*; *Nonne*
("Is it not"); 1354A *ut nec ipsius auctoris gloria pereat* ("so that neither may … perish"); 1354B *non solum … verum etiam*;
*ne quid nos praeterisse videamur* ("so that we may not seem"); 1354D *nisi in alpes finiant* ("unless"); 1355A *non pertinent*;
*si non convenerit*; *nequeunt* ("cannot"); 1355C *dum hoc nesciunt, non eis convenit* ("do not know … it is not agreed");
*non quod occupatis agris*; *repetitionem non habebit*; *sine alterius damno* (twice); 1355D *non possessoris negligentia, sed*;
1356A *datus non est*; 1356D *Non enim omnis titulus*; *non sunt lapides scripti*; *non unam mensuram*; *fides non est adhibenda*;
1357A *hi tales non sunt omnibus locis*; 1357B *Termini vero non sunt omnibus locis*; *ut nulla ambitione aut sordibus moveatur*
(one negation over both nouns: "by no ambition or sordidness"). Comparatives checked: 1353D *plus aequis lateribus quam
inaequalibus*; 1354D–1355A *ampliori termino*, *angustiores*, *longiorem sive latiorem*, *latitudine longius … in longitudinem
longius*; 1355D *major vis*, *fluminis majoris*; 1356D *ab uno ad unum*. Agency checked: 1355D *quidquid aqua lambendo abstulerit
possessor admittat* (the possessor allows, the water carries off); *cujus terram … praeoccupavit* (the river seized his land).
**Result: 0 sites. Both chunks read and clean.**

## Stint 2 (chunks 0002-0004)

A5b, Opus, 2026-12-02. Chunks 0002–0004 translated; cols 1357D–1364D collated word by word at the plate on our scan
(pp. 684–687) while translating; every site where our scan differs from our TEI re-read on the second printing
(`patrologiaecurs204unkngoog`, pp. 686–689; one site also on its second copy `patrologiaecurs208unkngoog`, p685). Glossary §0 and
conventions §1 kept without exception.

**Apparatus fired in 0002–0004: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.** No site in this range shows the
same defective type in both printings, so convention 2 never applies. `verify-english 7745`: OK, 5 chunks.

### Corners read (printed numbers, read FIRST)

| our scan PDF page | corners | second printing (204) PDF page | corners |
|---|---|---|---|
| p684 | 1357 / 1358 | p686 | 1357 / 1358 |
| p685 | 1359 / 1360 | p687 | 1359 / 1360 |
| p686 | 1361 / 1362 | p688 | 1361 / 1362 |
| p687 | 1363 / 1364 | p689 | 1363 / 1364 |

Both maps hold: ours (col + 11)/2, 204 (col + 15)/2. The 208 copy, p685 = 1363 / 1364, so (col + 7)/2 holds there too.

### ⚑ Finding: the second printing is NOT always what our TEI transcribes

Stint 1 found the TEI equal to the second printing at every site in 1352D–1357C. **In 1357D–1364D that holds for every
reading on which our scan differs, but the TEI also departs from BOTH printings at three word-level sites** (1358B *sitacus*,
1359C *opalentia*, 1362A *In parte*). These are digitization faults in our TEI, not printing differences. Under
translation-style "THE PLATE WHERE READ", the English renders what both printings print, with no marker (it accuses no one).
**Proposed TEI patches (NOT written: the brief licenses patches in stint 1 only, and re-chunking now would erase the stamps;
per the style rule they belong in `data/briefs/7745-PENDING-TEI-PATCHES.md`, which is outside this stint's named files):**

| col | TEI | both printings | English |
|---|---|---|---|
| 1358B | *quid sitacus* | our scan *sitacus* set tight; 204 *sit acus* with a narrow but visible space (600 dpi) | "what the *acus* is" (see C38) |
| 1359C | *opalentia* | *opulentia* (ours clean; 204 clean at 450 dpi) | "opulence" |
| 1362A | *In parte superparticularis* | *In secunda parte* (ours; 204 clean) | "In the second part" |

Smaller TEI-vs-second-printing punctuation departures (not patched, English follows the TEI): 1358B 204 *centuria :—* (TEI *;*),
1362A 204 *dicitur, In* (TEI *dicitur. In*). And one numeral, 1364A, below.

### Variant table, cols 1357D–1364D (our scan vs TEI; second printing read at every site)

"= TEI" means the second printing agrees with the TEI letter for letter. 31 rows holding 50 sites (rows 21–31 group several
sites of one column region).

| # | col | our scan (`patrologiaecurs12goog`) | TEI | second printing (204) | English follows |
|---|---|---|---|---|---|
| 1 | 1357C head | *arcarum positiones* | *archarum* | = TEI (stint 1) | "chests" (same word) |
| 2 | 1358A | *Lippus. Terminus rotundus* | *Lippus.--Terminus* | = TEI | TEI dash |
| 3 | 1358B | *quid sitacus* | *sitacus* | *sit acus* | both printings' word division (C38) |
| 4 | 1358B | *quid leuca:—* | *leuca;--* | = TEI | TEI |
| 5 | 1358B | *quid centuria;—* | *centuria;--* | *centuria :—* | TEI (204 departs) |
| 6 | 1358C | *quid parallelo grammum* (line end, no hyphen) | *paralellogrammum* | *paralello-grammum* = TEI | "parallelogram" (same word) |
| 7 | 1358C | *quos Nilus inundationis tempore* | *quos nullus* | = TEI | TEI, "which no one used to flood" (C36) |
| 8 | 1358D | *geometrice demonstrare* | *geometricae* | = TEI | TEI (C37) |
| 9 | 1358D | *Utilitas … geometricae triplex* | *geometriae* | = TEI | TEI ("of geometry") |
| 10 | 1359A | *servus (secundus?) est* | *servus est* | = TEI (no query; line breaks differ here) | TEI, "a servant" (C39) |
| 11 | 1359B | *omnium naturae, tum rerum* | no comma | = TEI | TEI |
| 12 | 1359B | *tanquam aliquo signo* | *aliqua signo* | = TEI | TEI, "something" (C40) |
| 13 | 1359C | *laborando collegimus;* | *collegimus,* | = TEI | TEI |
| 14 | 1359C | *opulentia* | *opalentia* | *opulentia* | both printings (TEI fault, above) |
| 15 | 1359C | *tantum lector, exspectet* | no comma | = TEI | TEI |
| 16 | 1360B | *hinc disputationis sumamus exordium* | *huic* | = TEI | TEI, "let us take for it" |
| 17 | 1360B | *denominativa sunt? Hoc autem* | *sunt, hoc autem* | = TEI | TEI (Pattern 8) |
| 18 | 1360D | *sese porrexerint* | *perrexerint* | = TEI | TEI, "have proceeded" |
| 19 | 1361A | *summa succrescit* | *sucorescit* | = TEI | **our scan** (exception, C41); TEI patched under E11 |
| 20 | 1361B | *vel quid unquam monstruosum* | *quidun quam* | = TEI | **our scan** (exception, C42); TEI patched under E11 |
| 21 | 1361B | *sortiretur; inter* / *dicitur esse, virtutis* | *,* / no comma | = TEI | TEI |
| 22 | 1361B–C | *remittitur; sed medietatem obtinet* | *remittitur. Sed medietatis obtinet* | = TEI (*medietatis*, worn but legible) | **our scan's *medietatem*** (exception, C43; TEI patched under E11); TEI's stop kept |
| 23 | 1361C | *partem mediam. id est 3* ; *3, 2 1* | *mediam, id est* ; *3, 2, 1* | = TEI | TEI |
| 24 | 1361D | *post hos 416* | *496* | = TEI | TEI numeral (numeral table) |
| 25 | 1361D | *quinque majoris partibus* ; *superpartiens, His* | *majori* ; *superpartiens. His* | = TEI | TEI |
| 26 | 1362A | *numerus, multiplex* ; *Minoris vero numeri* ; *subsistens atque* | no comma ; *Minores* ; *subsistens, atque* | = TEI | TEI, "the lesser numbers" |
| 27 | 1362B–D | *perficimus. Superius* ; *28; et 12 si jungas, faciunt* ; *28 idem erit* ; *totum numerum ex* | *,* ; *28, et 12 si jungas faciunt* ; *28, idem* ; *numerum, ex* | = TEI | TEI |
| 28 | 1362C | *24 in 96* | *546* | = TEI | TEI numeral (numeral table) |
| 29 | 1363A–C | *clarescat, hic* ; *incipientes* ; *multiplicitatis ostenditur* ; *parallelitatis* ; *accrescunt, Quam* | *clarescat. Hic* ; *insipientes* ; *multiplicatis* ; *paralitatis* ; *accrescunt. Quam* | = TEI | TEI except **incipientes** and **parallelitatis** (exception, C44, C45; TEI patched under E11); *multiplicatis* kept (C46) |
| 30 | 1363C–D | *quidditate* ; *secundus scundum* ; *sesquiatera* | *quiditate* ; *secundum* ; *sesquialtera* | = TEI | TEI (same words; our scan's *scundum*, *sesquiatera* are its own type) |
| 31 | 1364A–C | *deinceps, Si* ; *conservetur? Praeterea* ; *species superparticulares* ; *sunt; longilateros* ; *multiplicant; circum* ; *tertia; uni* | *deinceps. Si* ; *conservetur. Praeterea* ; *superparticularis* ; *,* ; *,* ; *tertia uni* | = TEI | TEI |

Not counted as variants (worn or broken sorts of our copy only, the TEI and 204 clean): 1357D *Ter.*|*minus* (hyphen printing
as a point), *gamatus* (damaged *g*), 1358A *esse,geometricus* and 1358D *pro facilitate* (stray marks), 1358C *M,* for *M.*,
1359B *D.* in roman, 1362B *aequales⁴fiunt* (a raised stray mark after *aequales*: **not a note key**: no foot note on the page, and
204 prints *aequales fiunt* clean), 1363A *ucundissima* (initial *j* not inked), 1363C *ordinabiis*, 1363D *tran i-liant*, 1364C
*ter-|fiunt*.

### Numeral table, cols 1357D–1364D (every numeral on pp. 684–687 read at 600 dpi on our scan; every one compared with the TEI)

All numerals printed in this range: 1360D 12, 114; 1360D–1361A 6, 4, 3, 2, 1, 16; 1361A 24, 12, 8, 6, 4, 3, 2, 1, 36, 8, 14, 4, 2, 1,
7, 2, 1, 2; 1361C 6, 28, 3, 2, 1, 3, 2, 1, 28, 14, 7, 4, 2, 1, 28; 1361D 6, 28, 416, 800, 128, 6, 8, 6, 28, [416/496], 800, 128;
1362B 36, 20, 56, 28, 12, 150, 20, 12, 36, 48, 20, 28; 1362C 48, 576, 24, 576, 24, [96/546], 2304, 48, 2304; 1362D 546, 152, 24, 48,
152; 1363A–D 4, 10; 1363D–1364A 4, 6, 9, 12, 8, 4, 3, 4, 3, 8, 6, 12, 9, 4, 9, 4, 6, 4, 12, 12, 6, 6, 3. **Three differences:**

| # | col | page (ours / 204) | our scan | TEI | second printing | English |
|---|---|---|---|---|---|---|
| N1 | 1361D *post hos …* (third perfect number) | p686 / p688 | **416** | 496 | 496 (= TEI) | 496 |
| N2 | 1362C *si 24 in … multiplicetur* | p686 / p688 | **96** | 546 | 546 (= TEI) | 546 |
| N3 | 1364A *ut 4 ad …, et eodem* (first of two) | p687 / p689 (and 208 p685) | 3 | 3 | **reads as 5** in both copies of that printing: a flat top with an upright stroke at the upper left, against the second *4 ad 3* one line down whose 3 has no upright. Probably a 5, possibly a damaged 3; not certain | 3 (TEI and our scan agree) |

Checked and **not** differences: 1361D's first *416* (within the thousand) is printed 416 on BOTH printings and the TEI (the true
perfect number is 496; never corrected, convention 3; stint 1's "perfect numbers at 1361D" lead was this second site, N1);
1362B *150*: our scan's middle digit is worn (consistent with 5), 204 prints 150 clean = TEI. Note on N2: our scan's 96 is the
arithmetically correct factor (24 × 96 = 2304); the TEI's 546 is what the English renders (convention 3). No numeral
correction anywhere in the English.

### Figures and tables, pp. 684–687

**None.** Every column of pp. 684–687 read in full: running text only, on both printings. The "descriptions" of 0004 (1362A
*Descriptio … quae supposita est*, 1363A *talis descriptio*, *praepositae formulae*, 1363C *in ipso modulo descriptionis*) are
referred to and not printed (as stint 1 §2 found); the English renders the references and supplies no table. Foot notes:
checked zero on all four pages again (no foot rule, no keys).

### Glossary additions (appended; no stint 1 rendering changed)

| Latin | English | note |
|---|---|---|
| *spatula* (*cursoria*) | blade | "*cursoria* blade" (1357C–D) |
| *trigonus* | trigon | in the stone list; kept apart from *triangulum* "triangle" (1360B) |
| *pyramus* | pyramid | |
| *amblygineus*, *finitrius*, *gamatus*, *excultelatus*, *exculenus*, *hexagineus* | italic Latin | stone-type names (§0 convention) |
| *acus* | *acus* | italic Latin, a measure name, as *centua*, *arrapennis* |
| *facultas* | means | 1358D *ad facultatem* "toward means" |
| *utilitas*; *intentio*; *codex* | usefulness; intention; book | |
| *praescriptio* | prescription | |
| *ratio* | reckoning | as stint 1 used it (C2) |
| *pars media* | middle part | kept apart from *medietas* "half" |
| *multiplicitas* | multiplicity | |
| *parallelitas* | parallelism | our scan's reading (C45) |
| *quiditas* | quiddity | |
| *numerositas*; *pluralitas*; *multitudo* | numerosity; plurality; multitude | |
| *modulus* | module | |
| *limes* (1361B, *medii … limitis*) | balk | §0's one word kept even in the moral figure: the perfect number holds "the middle balk" between two excesses |
| *finis* (1361C *a nullo certo fine*; 1361D *summarum fines*) | boundary | §0's one word kept |
| *terminare* | to end | as stint 1 (1356D "be ended") |
| *medietas* at 1361C *medietatem obtinet* | mean | the second §0 referent (between excess and defect); the numeric halves at 1361C *habet medietatem 14* stay "half" |
| *medietas* at 1362B *quorum medietas est 28* | half | the half of 56: the §0 number-referent, though in 0004 |

### §5 · Cruces, chunks 0002–0004

- **C34 · 1357C–1358A, the stone catalogue.** §0 convention applied: names italic Latin as printed, descriptions translated.
  *Terminus gamatus* "*Gamatus* boundary-mark" (adjective-name kept); *Amicirculus quadratus* "Squared *amicirculus*";
  *Completus rhombus amblygineus* "Complete rhombus, *amblygineus*"; *Solus trigonus alia jactat* "A lone trigon throws out
  other things"; *vitae praecisae similis* "like a life cut short", literally.
- **C35 · 1357D–1358A *Monumentum.--Sepulturam cum ossibus finalem.*** Accusative with no governing verb; rendered as a list
  item "A burial with bones, a boundary one", with the anchor `[1358A]` before *finalem* as printed.
- **C36 · 1358C *quos nullus inundationis tempore infundebat*** (TEI = second printing). "which no one used to flood in the time
  of the inundation": printed sense, negation kept. Our scan prints *quos Nilus* ("which the Nile used to flood"), which is the
  reading the sense of the sentence wants. **Not followed**: *nullus* construes grammatically, so convention 1's exception does
  not apply; a reader should know the other printing has *Nilus*. Polarity flag for Wilson: the two printings give opposite
  meanings here.
- **C37 · 1358D *eo quod physicae scientiae, et Timaei sive Platonis doctrina plurima geometricae demonstrare noscuntur*.**
  *physicae scientiae* hangs; singular *doctrina* with plural *noscuntur*; *geometricae* (TEI; our scan *geometrice*, adverb) read
  as genitive with an understood noun: "very many things of the geometrical [art]". Rendered as printed.
- **C38 · 1358B *quid sitacus*** (TEI). Read as *quid sit acus* on both printings' evidence (204 shows a space; our scan sets
  the line tight). Rendered "what the *acus* is". No marker; proposed patch above. *acus* is not glossed by the Latin, so not by
  the English (likely the surveyor's *actus*; not imported).
- **C39 · 1359A *Aliquatenus post arithmeticam servus est, aliquatenus tertius.*** "In some measure it is a servant after
  arithmetic, in some measure third." Our scan alone queries *servus (secundus?)*; the TEI's printing has no query. The query
  is the editor's conjecture of our printing and is the better sense ("second"); recorded, not adopted (no witness prints
  *secundus* as the text).
- **C40 · 1359B *tanquam aliqua signo optimae figurae impressa*** (TEI = 204; our scan *aliquo signo*). Feminine *aliqua* read
  with the subject: "as something impressed with a sign of the best figure".
- **C41 · 1361A *summa sucorescit*** (TEI = 204): not a word. **Our scan prints *succrescit***, which construes ("grows up").
  English follows our scan (convention 1 exception, the second use in the work). Proposed for Wilson with C2.
  ⚑ **Resolved under E11 (Wilson, 2026-12-02; E11 extended to PL 63): TEI patched toward OUR SCAN** (`summa sucorescit` → `summa succrescit`, `data/tei-patches/7745.json`, col 1361A); the Latin pane now prints our scan's reading and the English agrees with it. The second printing's reading is recorded here; no marker.
- **C42 · 1361B *vel quidun quam monstruosum*** (TEI = 204): the division does not construe. **Our scan *vel quid unquam***.
  English follows our scan: "or anything monstrous of nature ever stole in". Exception, third use.
  ⚑ **Resolved under E11 (Wilson, 2026-12-02; E11 extended to PL 63): TEI patched toward OUR SCAN** (`quidun quam` → `quid unquam`, `data/tei-patches/7745.json`, col 1361B); the Latin pane now prints our scan's reading and the English agrees with it. The second printing's reading is recorded here; no marker.
- **C43 · 1361B–C *Sed medietatis obtinet*** (TEI = 204, *medietatis* worn on 204 but legible): genitive with no noun for
  *obtinet* to take. **Our scan *medietatem obtinet***: "it holds the mean". Exception, fourth use. The TEI's full stop before
  *Sed* is kept (our scan has a semicolon).
  ⚑ **Resolved under E11 (Wilson, 2026-12-02; E11 extended to PL 63): TEI patched toward OUR SCAN** (`Sed medietatis obtinet` → `Sed medietatem obtinet`, `data/tei-patches/7745.json`, col 1361B–C); the Latin pane now prints our scan's reading and the English agrees with it. The second printing's reading is recorded here; no marker. The TEI's full stop before *Sed* still stands.
- **C44 · 1363A *qui scilicet a 4 angulum insipientes*** (TEI = 204): *insipientes* "foolish" leaves *angulum* without a verb.
  **Our scan *incipientes***: "beginning the corner from 4". Exception, fifth use.
  ⚑ **Resolved under E11 (Wilson, 2026-12-02; E11 extended to PL 63): TEI patched toward OUR SCAN** (`angulum insipientes` → `angulum incipientes`, `data/tei-patches/7745.json`, col 1363A); the Latin pane now prints our scan's reading and the English agrees with it. The second printing's reading is recorded here; no marker.
- **C45 · 1363C *secundum paralitatis factam naturaliter connexionem*** (TEI = 204): *paralitatis* is not a word. **Our scan
  *parallelitatis***: "the connexion of parallelism". Exception, sixth use. (All six exception sites are the same shape: a
  non-construing reading in the second printing, a clean construing one in ours. That is evidence for stint 1's guess that our
  scan is the later, corrected printing. Wilson to rule on whether E11 extends to PL 63; if not, these six sites revert to the
  TEI with the non-word class of Pattern 7.)
  ⚑ **Resolved under E11 (Wilson, 2026-12-02; E11 extended to PL 63): TEI patched toward OUR SCAN** (`secundum paralitatis` → `secundum parallelitatis`, `data/tei-patches/7745.json`, col 1363C); the Latin pane now prints our scan's reading and the English agrees with it. The second printing's reading is recorded here; no marker. Our scan re-read at 600 dpi on pp. 686–687, 2026-12-02, at all five of C41–C45: *succrescit*, *quid unquam*, *medietatem*, *incipientes*, *parallelitatis*, each clean.
- **C46 · 1363B *prima species multiplicatis ostenditur*** (TEI = 204; our scan *multiplicitatis*). The TEI construes (ablative
  "in the multiplied [numbers]"), so the exception is NOT used; rendered so. Our scan's reading matches 1363B *triplex species
  multiplicitatis* two sentences later.
- **C47 · 1359D *Est enim sapientia numerorum causas et divisiones earum quae vera est cognitio*.** Accusative *causas* after
  *est*; feminine *earum* for *numerorum*. Rendered word for word ("wisdom is the causes of numbers and the divisions of
  them which is true knowledge").
- **C48 · 1359D *ei denuntio non recte philosophandum*.** "to him I declare that there is no philosophizing rightly": the
  *non* governs the gerundive (no right philosophizing for him), not a command not to philosophize.
- **C49 · 1360B *perfundavit*** (both printings, TEI). Read as *per-fundare* "to found throughout" (first conjugation; not the
  perfect of *perfundo*, which is *perfudit*). Rendered "has founded throughout". No marker: a real formation, printed alike.
- **C50 · 1360D *ut primum numerum primo facias parem, secundo vero primum, et secundo tertium, primo duobus secundis et
  tertio*.** Boethius's three precepts (first = first; second = first + second; third = first + two seconds + third) are garbled
  in the printed cases; rendered word for word, nothing repaired.
- **C51 · 1360D *ut sunt 12, vel 114*.** Both printings and TEI print 114 Passed through; not checked against any other text.
- **C52 · 1361A *Atque hic quidem cujus compositae partes … superantur, ut 8, vel 14*.** The subject has no main verb; rendered
  as printed.
- **C53 · 1361B *At 2 qui hoc modo sunt*.** The numeral 2 ("the two") passed through as printed.
- **C54 · 1361D *intra millenarium 416*** (all three witnesses) and *post hos 496* (TEI = 204; our scan 416). Passed through;
  numeral table.
- **C55 · 1362A *Dicitur enim submultiplex, subsuperparticularis, subsuperpartiens, submultiplex, superparticularis,
  submultiplex, superpartiens.*** The commas split *submultiplex superparticularis* and *submultiplex superpartiens* in all
  three; rendered with the printed commas. *praepositione* rendered "pre-position" per §0.
- **C56 · 1362A *In tertia superpartiens, id est quarta multiplex superparticularis*.** As printed in all three (the fourth is
  glossed onto the third); not repaired.
- **C57 · 1362A *Minores vero numeri … unus subsistens … protenditur*.** Plural subject, singular participle and verb; rendered so.
- **C58 · 1362B *et 12 si jungas faciunt 150, quorum 20 medietati medius eorum terminus invenitur*.** The arithmetic does not
  hold and the syntax hangs; rendered literally ("of which, for the mean 20, the middle term of them is found").
- **C59 · 1362D *Duodecies enim 546 multiplicatis in 152 procreantur … eosdem in 152 restituent*.** Rendered literally; the
  numbers are not the products they claim (passed through, convention 3).
- **C60 · 1363A *Quoniam autem … primamque speciem esse monstravimus, licet … clarescat.*** A *quoniam* clause with no main
  clause, closed by a full stop in the TEI and 204 (our scan runs on with a comma into *hic quoque*); rendered with the stop.
- **C61 · 1363C–D *per decimam litteram*; *per 10 litterae formam*.** "through the tenth letter"; "through the form of the
  letter 10": the printed Arabic numeral kept. The letter is presumably the table's diagonal (X); not glossed.
- **C62 · 1364A *videsne ut in omnibus his sesquitertia conservetur.*** Closed with a full stop in TEI and 204 (our scan *?*);
  rendered with the stop, Pattern 8.
- **C63 · 1364B *Circum ipsos vero qui sunt vel est circum angulares*.** *vel est* rendered "or is", as printed.
- **C64 · 1364C–D, the corner-unity sentence (*… tertia uni vero altrinsecus anguli secundas habent unitates …*).** Does not
  construe in any witness; rendered word for word, *uni* as "to one".
- **C65 · 1364D colophon.** Italic in all three; rendered italic, "Anitius Manlius Severinus Boetius" as printed (no modern
  name substituted). *boni aequique consulat* "let him take it as good and fair".
- **C66 · Segmenter.** 0002 ⟦p24⟧ ⟦s19⟧ holds two sentences (no break before `[1360C] Quod enim`, column mark after the stop);
  the English keeps one ⟦s19⟧, as C33.

### §6 · Polarity read (my own chunks 0002–0004, pair against pair, after writing)

Negations checked one by one and carried: 1358C *quos nullus … infundebat* ("no one"; C36); 1358D *nulla sit difficultas*;
1359B *si quis non nesciat* ("is not ignorant"); *nullis propriis principiis nixum*; 1359D *nec … prodire … nisi … nitatur*
("nor [is it to] go forth … unless"); *nihil mirum*; *non auctoris, sed alieno*; *non recte philosophandum* (C48); *non modo …
sed hoc quoque*; 1360A *nihil … permutat*; *animal non peribit*; 1360C *neque conversis*; 1361B–C *nec supervacua … nec
contracta*; *nec grassatur … nec eget*; *nec ullis ordinibus* ("in no orders"); *a nullo certo fine*; 1362C *neque ulla in re
… discrepavit*; 1363C *nihil nobis extra machinantibus*; 1364A *nulla … dissimilitudo subripiet*; *sine ullo impedimento*; 1364D
colophon *nihilque temere mutare*, *a nobis nihil est omissum*. Comparatives checked: 1360D *majorem partium summam toto
corpore*; 1361A *minorem summam*; *toto termino minor*; 1361B *minus oculo* ("an eye short"); 1363B *minoris pluralitate*; 1364C
*uno majoribus lateribus*. Agency checked: 1359C *animus … astringit* (the mind binds desire and anger); 1361B *quem suae partes
superant* (its parts surpass it); 1360A *his sublatis … tolluntur*. **Result: 0 sites. All three chunks read and clean.** The one
polarity question in the range is between the two printings, not ours (C36, *nullus* / *Nilus*).

## §Z · Blind polarity read (Opus, 2026-12-02): 6 sites, 1 ours (resolved under E11, 2026-12-02), 5 Migne's / the printings'

The blind reader read all five chunks without the cruces or the scan (about 56 negation sites and about 150 comparative, ordinal
and numeral relations). Findings, each checked against the cruces after the fact:
1. **OURS, pending Wilson's ruling: 0001 ¶3 s2, 1355B.** The Latin pane shows the TEI's *sine rationis*; the English follows OUR
   SCAN's printed *ratione finis* ("by the reckoning of the boundary"). The convention-1 exception (translation-style E11 was ruled for
   PL 122 only): the TEI reading does not construe and our scan prints one that does. It is logged (C2) but the reader of the page
   sees a Latin word the English does not render. The same shape recurs at five sites in chunks 0002–0004 (1361A *succrescit*,
   1361B *quid unquam*, 1361C *medietatem*, 1363A *incipientes*, 1363C *parallelitatis*). **Two ways to close it, both small:
   (a) extend E11 to PL 63 and patch the TEI at all six sites to our scan's reading (the English then agrees with its Latin pane); or
   (b) revert the English at the six sites to the TEI's printed words, rendered literally, with the construable reading in the crux.**
   ⚑ **CLOSED, 2026-12-02: Wilson ruled (a).** E11 extended to PL 63 and PL 64; the TEI is patched toward our scan at all six
   sites (`data/tei-patches/7745.json`, 1355B, 1361A, 1361B, 1361B–C, 1363A, 1363C), the work re-chunked and re-stamped with
   `mark-sentences --force` (243 sentences, every `⟦p⟧`/`⟦s⟧` id unchanged; only the six readings changed in the Latin). The English
   needed no change: checked at each site against the new Latin pane. See C2, C41–C45.
2. **Source: 0002 ¶5 s1, 1358C** *quos nullus … infundebat* ("which no one used to flood"); 0000 ¶1 s2 prints *Nilus*. Kept literal.
3. **Source: 0002 ¶15 s1, 1359A** *aliquatenus post arithmeticam servus est, aliquatenus tertius*: an ordinal (*secundus*) is expected.
4. **Source: 0003 ¶1 s6/s8, 1361D** *intra millenarium 416* against *post hos 496* (496 is the perfect number); *800 et 128* for 8128.
5. **Source: 0004 ¶1 s3, s9, s11, 1362B–D** numerals that break the stated arithmetic: 150 (expected 40), 546 (twice; expected 96),
   152 (expected 1152). The English never corrects a numeral.
Also seen, not this class: the foot-measure list at 1353 (10200/10600/10700/10800 out of order; 361, 962 odd), the garbled three
precepts at 1357D–1358, *ab aequalitatis primordiis* abridged. Chunks otherwise clean.

