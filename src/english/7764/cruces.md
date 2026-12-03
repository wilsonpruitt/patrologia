# *Geometria* / *Euclidis Megarensis Geometriae libri duo* (text 7764, work 2771; PL 63.1307A–1352C), cruces

Printed by Migne under the head *EUCLIDIS MEGARENSIS / GEOMETRIÆ LIBRI DUO / AB AN. MANL. SEVERINO BOETIO TRANSLATI.* (p659), running
heads *AN. MANL. SEV. BOETII* (odd pages) and *INTERPRETATIO EUCLIDIS GEOMETRIÆ. LIB. I.* / *LIB. II.* (even pages; *LIB. II* from p674 =
col 1337). The English names no author but Migne's heading.
Stint 1 (A8a, Opus, 2026-12-02): plate read of ALL 23 pages (pp. 659–681) for corners, foot notes, figures and tables; figure tsv + 137
traces; TEI patches; chunk + sentence stamp (once); chunks 0000–0002 (1307A–1329B) translated and collated word by word at the plate
(pp. 659–670). Stints 2 and 3 append below under their own headings and KEEP §0–§2.

**Apparatus fired in 0000–0002: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 2 `[nt:]` (opposite the two letter-keyed `[cn:]` at 1309B/C).**

## Titles and bounds (reported, NOT changed)

- **Plate head, p659 (our copy and the second printing alike):** *EUCLIDIS MEGARENSIS / GEOMETRIÆ LIBRI DUO / AB AN. MANL. SEVERINO BOETIO
  TRANSLATI. / LIBER PRIMUS.* Our TEI head is only `LIBER PRIMUS.` (→ `## BOOK ONE.`); the title block is not in our Latin. Wilson decides the
  site title (the manifest's *Geometria*).
- The work ends at **1352C** (p681), with the counter table (f137) set above the title *BOETII LIBER DE GEOMETRIA.* of the next work (7745).
- No *LIBER SECUNDUS* head is printed anywhere in our TEI or on the plate where book II would start: the running head simply changes to
  *LIB. II.* at p674 (col 1337, chunk 0005). Stint 2: report, do not invent a head.

## TWO PRINTINGS (as in A5: read this before collating)

Our scan `raw/scans/pl063/pl063.pdf` (archive.org `patrologiaecurs12goog`; **PDF page = (column + 11)/2**, corners read on all 23 pages) and the
second witness `raw/scans/pl063-w2/patrologiaecurs204unkngoog.pdf` (**PDF page = (column + 15)/2** for 1307–1352, corners read at p661 =
1307/130[8] and on every page viewed, p662–p673 and p676–p683; p683 = 1351/1352) are **two different printings with different settings
of the figures** (the second printing often letters a figure more fully, sets captions differently, and in places puts text in a different
place relative to a figure). **Our TEI follows the second printing** (every TEI-vs-our-scan difference I checked in 1307A–1329B agreed
with the second printing). Convention (E11 as extended to PL 63): where the TEI's reading does not construe and our scan prints one that
does, the TEI is patched toward our scan (`data/tei-patches/7764.json`); where the TEI construes, the English follows the TEI and the
difference is recorded here only. No `[sic:]`/`[var:]` for a printing difference.

### Variant table, cols 1307A–1329B (our scan vs TEI = second printing where read)

| col | our scan (p.) | TEI (= second printing where read) | English follows |
|---|---|---|---|
| 1307A | *latitudine animoque* (659) | *latitudine, animoque* | TEI |
| 1307A | *Linea vero sine latitudine* | *sive* (2nd p661, clear) | **our scan, TEI patched (E11)**: *sive* does not construe |
| 1308A | *Obtusus angulus major recto est, acutus autem angulus recto minor est.* (running text) | 2nd p661: *Subtusus angulus major recto est.* + a separate italic line above the figure *Acutus autem angulus recto minor est.*; TEI: only *Subtusus angulus major recto est.* | **our scan, TEI patched (E11 + the dropped line)**, see C3 |
| 1308A | — | 2nd printing's figure f05 lettered *Obtusus / Acutus* too | — |
| 1309A–1310 | identical | | |
| 1310A | *Quadrilaterarum vero figurarum quadratum* (660) | *Quadrilaterum* (2nd p662) | TEI (a genitive plural in *-um*; construes), C6 |
| 1310D | *atque utrinque productae* | *utrique* (2nd p662 worn: *utr?q?*) | TEI (*utrique* = "both", agreeing with the lines), C8 |
| 1310C | *Rhomboides* (no diaeresis) | *Rhomboïdes* (2nd printing also ï) | TEI (same word) |
| 1310D figure | *Parrallelæ.* above the lines | *Parallelæ.* below the lines | caption is our scan's (f19) |
| 1311D | *Communes … vocantur : Cum spatia* | *vocantur, cum* | TEI |
| 1311D | *unumquodque* | *unum quodque* | TEI (same word) |
| 1311D | *subiis* (fused) | *sub iis* | TEI |
| 1312B | *a centro distare æqqualiter* (661) | *dictare aequaliter* | **our scan's *distare*, TEI patched (E11)**; our *æqq-* not adopted |
| 1314C | *minori æquum rectam lineam* (662, 400 dpi: the 4th letter is u) | *aequam* | TEI (agrees with *lineam*) |
| 1314D | *aequalia latera subtenduntur* | *subtenditur* | **our scan, TEI patched (E11)** |
| 1316B | *Si duo triangula duo latera* (663) | *triangul* | **patched** (TEI's own dropped letter; digitization) |
| 1317B | *exterior angulus* (664) | *dexterior angulus* (2nd p666, clear) | TEI (construes: "the more right-hand angle"), C12 |
| 1318A | *major angulus* (664; 2nd p666 the same) | *angulos* | **patched** (digitization: both printings *angulus*) |
| 1318D–1319A | *aequa alterum alteri* (664) | *alteram* (2nd p666 *alte-\|ram*) | **our scan, TEI patched (E11)** |
| 1320A | *quae alterius lateribus continentur* (665) | *alteribus* | **our scan, TEI patched** (2nd printing not read at this word) |
| 1324D | *quadratum quod describitur a tota cum ea quæ adjecta est.* (667; the sentence ends there) | adds *, et quadratum quod describitur ab ea quae adjecta est.* | TEI (fuller; neither printing completes the proposition in its own paragraph), C18 |
| 1325D | *Dato rectinileo* (668, our printing's transposed letters) | *rectilineo* | TEI |
| 1325D | *linea quædam dirigatur* | *dirigatus* | **patched** (digitization) |
| 1327A | *quisuntin* (669, fused) | *qui sunt in* | TEI |
| 1327D | *designare necesse / est.* (669) | *necesse* (no *est*) | **patched** (digitization: the TEI dropped the short last line) |
| 1328B | *circulum designare.* | *designare* (no point) | TEI (not patched; a point only) |

Not variants: worn or broken sorts of our copy, and figure letters (those are in the FIGURE INVENTORY, §2).

## §0 · GLOSSARY (whole work; read ahead in all nine Latin chunks; stints 2–3 keep these renderings)

Shared words keep 7745's renderings (`src/english/7745/cruces.md` §0) unless a different referent is named below.

**Euclid's terms (book I, the Euclid of 0000–0003)**

| Latin | English | note |
|---|---|---|
| *mensura*; *metior*; *dimensio* | measure; to measure; measurement | as 7745 |
| *punctum* | point | |
| *linea*; *linea recta* | line; straight line | as 7745 |
| *superficies*; *plana superficies* | surface; plane surface | |
| *finis*, *fines* (geometry) | end, ends | *lineae vero fines puncta sunt* "the ends of a line are points"; kept apart from *terminus* "boundary" (1308A defines *terminus* as *quod cujusque est finis* "that which is the end of each thing"). 7745's *finis* "boundary" is the surveying referent; keep both apart |
| *terminus* (geometry) | boundary | *sub aliquo vel aliquibus terminis* "under some boundary or boundaries" |
| *terminus* (surveying) | boundary-mark | 1309A *aliquo terminorum*, and throughout the surveying rubrics (as 7745) |
| *terminus* (arithmetic, of a number or proportion) | term | as 7745; 1329B *terminum facientes* "making a boundary" is the geometric sense, see C22 |
| *terminatus*; *definitus* | bounded | *data recta linea terminata* "a given bounded straight line"; *definita recta linea* "a bounded straight line" |
| *infinitus*; *in infinitum* | unbounded; to infinity | |
| *finitima mensuralis linea* | the measuring bounding line | *finitima linea* "the bounding line" as 7745 |
| *angulus planus / rectilineus / rectus / obtusus / acutus* | plane / rectilinear / right / obtuse / acute angle | *hebes* (0003) "blunt" as 7745, kept apart from *obtusus* |
| *perpendicularis* | perpendicular | |
| *figura* | figure | |
| *circulus*; *centrum*; *circumferentia*; *diametrus*; *semicirculus* | circle; centre; circumference; diameter; semicircle | |
| *portio circuli* | portion of a circle | not "segment": Boethius's word, kept |
| *sector circuli* | sector of a circle | |
| *angulus circuli*; *in portione angulus* | angle of a circle; angle in a portion | |
| *figura rectilinea*; *rectilineum* (noun) | rectilinear figure | *dato rectilineo* "to a given rectilinear figure" |
| *trilatera / quadrilatera / multilatera figura* | three-sided / four-sided / many-sided figure | |
| *triangulum*; *trigonus* (0004–0007) | triangle; trigon | kept apart: *trigonus* is the surveyors' word (and the letter-notes' at 1309) |
| *aequilaterum* | equilateral | |
| *isosceles*; *scalenum* | isosceles; scalene | |
| *orthogonium*; *amblygonium*; *oxygonium* | *orthogonium*; *amblygonium*; *oxygonium* (roman in the English, as names) | the Latin glosses each: *id est rectiangulum* "that is, right-angled", *quod Latine obtusiangulum dicitur* "which in Latin is called obtuse-angled", *id est acutiangulum* "that is, acute-angled". The surveying rubrics' *orthogonius/amblygonius/oxygonius* (adj. with *trigonus*) stay the same names |
| *rectiangulus*, *-um* | right-angled (adj.); rectangle (noun) | test: with a noun it is the adjective (*parallelogrammum rectiangulum* "right-angled parallelogram"); as the subject or object of *continetur* standing alone it is "rectangle" (*quod sub … rectiangulum continetur* "the rectangle which is contained under …") |
| *quadratum*; *tetragonus* (0004–0007) | square; tetragon | kept apart, as 7745 |
| *parte altera longius* | longer on one side | the oblong; Boethius's phrase, kept as a phrase |
| *rhombus*; *rhomboides* | rhombus; rhomboid | |
| *trapezium*, *-a*; *mensula* | *trapezium*, *trapezia*; little table | the Latin glosses *trapezia, id est mensulae* |
| *parallelus*; *alternus*; *alternatim* | parallel; alternate; alternately | Boethius's own word for parallel is *alternus* (*Parallelae, id est alternae rectae lineae*): "alternate" EVERYWHERE, never "parallel", so the gloss keeps its force. *in eisdem alternis lineis* "in the same alternate lines" |
| *parallelogrammum* | parallelogram | |
| *supplementum*; *gnomon* | supplement; gnomon | |
| *diametrus* (of a parallelogram) | diameter | Euclid's diagonal; Boethius's word, kept |
| *petitio*; *postulatum*; *postulo* | petition; postulate; to postulate | kept apart because the Latin glosses the one by the other (*Petitiones … quae postulata … dicuntur*) |
| *communis animi conceptio* | common conception of the mind | 7745 *mentis conceptio* "conception of the mind" |
| *prolegomena*; *schemata* | prolegomena; schemata | the rubric *EXPLICIUNT PROLEGOMENA. INCIPIUNT SCHEMATA.* "HERE END THE PROLEGOMENA. HERE BEGIN THE SCHEMATA." |
| *propositio*; *descriptio*; *formula*; *figura*; *forma*; *depictio*; *pictura* | proposition; description; formula; figure; form; depiction; picture | the words that point to a figure (*ut subjecta descriptio monet*, *subjecta formula docet*, *infra facta depictio*, *ut infra cernitur pictura*): one each, as 7745 |
| *nota*; *notula* | mark; little mark | *hujus exempli notam subjecimus* (1329C) |
| *basis*; *latus*; *vertex* (*ad verticem*) | base; side; vertex (at the vertex) | |
| *subtendo*; *protendo*; *obtendo* | subtend; stretch under / extend; stretch against | |
| *contingo*; *tango*; *seco*; *divido* | touch; touch; cut; divide | *contingere* and *tangere* both "touch" (the Latin uses them as one) |
| *inscribo*; *circumscribo*; *describo*; *designo*; *colloco*; *constituo* | inscribe; circumscribe; describe; describe / draw; place; construct | *circulum designare* "to describe a circle" |
| *in directum* / *indirectum* | in a straight line | |
| *ex adverso* | opposite | |
| *omnifariam* | in any manner | |
| *potis est* | it is possible | |
| *quinquangulum* | five-angled figure | |
| *aequus*; *aequalis* | equal; equal | one English word |
| *possunt* (of sides, 1325C) | are capable | Euclid's "are greater in square"; the Latin says only *possunt*, C20 |

**The measures, surveying and the arithmetic (0004–0008).** 7745's §0 fixes the surveying words it shares with this work (*mensor*,
*terminus* boundary-mark, *limes* balk, *jugerum* in italic, *stadius* stade, *leuca* league, *scamnum* in italic, *rubrica* "Rubric on …",
the number vocabulary *numerus par/impar*, *superparticularis*, *sesquialter* …): keep them verbatim. 7745 does NOT gloss the units of
length, the triangle-measuring words or the abacus, so these are stint 1's PROPOSED renderings, read ahead in 0004–0008 and not yet used
(stint 2 confirms at its first use and records any change here): *pes* foot; *passus* pace; *pertica* perch; *actus* *actus* (italic); *decempeda* ten-foot rod; *digitus* finger (the measure) / digit (the number); *uncia* ounce (the fraction and the measure);
*cathetus*/*cathecus* cathetus (as printed in our Latin: the TEI mostly spells *cathecus*); *hypotenusa*/*hypothemisa* as printed in
OUR Latin (*hypothemisa*, the TEI's; see §3); *basis* base; *embadum* *embadum*; *podismus* *podismus*; *area* area; *pedatura*
foot-measure; *semis*, *semispes* half, half-foot; *abacus* abacus; *mensa Pythagorea* the Pythagorean table; *apices*, *characteres*
apices, characters; *digiti*, *articuli*, *compositi* (the counter numbers) digits, joints, composites; *epipedon*, *stereon* (the Latin's Greek
words) in italic; *cyclus*, *hemicyclus* cycle, hemicycle; *minutiae* fractions (*De minutiis* "Rubric on fractions"); the counter and
fraction names (*statera, quadrans, drachma, scrupulus, obolus, semiobolus, siliqua, punctum, minutum, momentum*) carried in italic Latin.

## §1 · CONVENTIONS (all stints)

1. **Attribution.** The English names no author but Migne's heading (*Boetio translati*); no claim about authorship anywhere in the
   English. (The heading's *Euclidis Megarensis* is rendered "Euclid of Megara" as printed: the old confusion of the geometer with the
   philosopher is the heading's, not corrected.)
2. **Which text.** The English translates our Latin twin as patched (E11, §TWO PRINTINGS). Printing differences where the TEI construes:
   crux only.
3. **Figures.** Every figure is a `[fig: fNN | caption]` line of its own (its own `⟦p⟧`), after the paragraph whose words it follows.
   The English carries the same id at the same place; the caption is translated: letters, numerals and `?` exactly as in the Latin caption,
   in the same order; Latin WORDS translated (*Recta linea.* "Straight line."; *Circu-lus* "Cir-cle", the word printed in two pieces either
   side of the diameter; *Semi circulus* "Semi circle", two words as printed). The names glossed in the text (*Orthogonium*, *Ambligonium*,
   *Oxygonium*, *Isosceles*, *Rhombus*) stay names; *Ambligonium* keeps the figure's spelling (the text has *Amblygonium*). An empty Latin
   caption is an empty English caption (`[fig: f20 | ]`). **Never describe or redraw a figure in the English and add no `[ed:]` for one**;
   what a figure shows, and anything odd about it, lives in the inventory below and in the tsv `note`.
4. **Tables** (`kind = table`: f101 the Pythagorean table at 1334A, f137 the counter table at 1352C): transcribed cell by cell to
   `data/plate-figures/7764/fNN.html` against both printings; `[?]` for what cannot be read; caption carries only what stands outside the
   cells (f101 *Longitudo.*; f137 none). **Both transcriptions are OWED** (f101 → stint 2, f137 → stint 3); the tsv rows and traces exist.
5. **Greek** (1311D *κοιναὶ ἔννοιαι*, read at the plate, accents as printed): kept in Greek, unglossed where the Latin does not gloss it.
   The Latin's Greek-derived technical words in Latin letters (*orthogonium*, *epipedon*, *stereon* …) follow the glossary.
6. **Numerals** pass through exactly as our Latin prints them (as 7745). Where our scan and the TEI differ in a numeral (e.g. 1349C *770*
   in our scan, *370* in the TEI and the second printing, and the figure prints 370), the English follows the TEI; crux.
7. **Heads.** *EX SECUNDO / TERTIO / QUARTO LIBRO EUCLIDIS MEGARENSIS.* (our Latin sets them as italic paragraphs) → *FROM THE SECOND /
   THIRD / FOURTH BOOK OF EUCLID OF MEGARA.* in capitals and italics as printed. *… rubrica.* "Rubric on …" (as 7745).
8. **Supplied words** in `[ ]` are ours; none carries a negation or a numeral.
9. **The two letter-keyed foot notes** (1309B/C, keys a and b) are Migne's prose: `[cn: a | …]` in the Latin, a translated `[nt: …]` in
   the English at the same point (CLAUDE.md, the letter layer).

## §2 · FIGURE INVENTORY (the whole work, pp. 659–681, read 2026-12-02; 137 rows: 135 figures, 2 tables)

Every row is in `data/plate-figures/7764.tsv` (bbox at 400 dpi) and traced to `data/plate-figures/7764/fNN.svg`; every trace was viewed
after tracing and the bboxes of f55, f87–f89, f91, f93, f96, f97, f101, f109, f110, f116, f117, f121, f122, f124, f128, f131, f132, f134–f136
were corrected and re-traced (a cut figure or an intruding text line). Letters are listed in reading order (top to bottom, left to right
in each part). "Second printing" = `patrologiaecurs204unkngoog`, which often letters a figure more fully or differently: those letters are
NOT in the captions (the caption is our plate's), only in the notes.

By page: 659: 7 · 660: 12 · 661: 7 · 662: 8 · 663: 9 · 664: 9 · 665: 10 · 666: 8 · 667: 8 · 668: 8 · 669: 7 · 670: 4 · 671: 3 · 672: 1
(table) · 673: 1 · 674: 5 · 675: 5 · 676: 3 · 677: 4 · 678: 6 · 679: 4 · 680: 4 · 681: 4 (incl. the table). By chunk: 0000 f01–f21 · 0001
f22–f85 · 0002 f86–f94 · 0003 f95–f100 · 0004 f101–f102 · 0005 f103–f110 · 0006 f111–f117 · 0007 f118–f131 · 0008 f132–f137.

⚠ **Placement.** A figure line stands after the paragraph containing its anchor. Where the plate sets a figure at the HEAD of the next column
(f13 1310A, f53 1319A, f58 1320A, f63 1321A, f67 1322A, f79 1325A, f83 1326A, f91 1328A, f94 1329A, f101 1334A, f114 1342A, f116 1343A,
f130 1349A, f134 1351A) it is placed after the paragraph that ends the previous column, which is where the reader meets it. No figure falls
mid-way through a long paragraph in 0000–0002; stints 2–3: the worked propositions of 0003 (1329C–1333C) are long paragraphs with their
figure after them, as printed.

| id | page | col | kind | what it shows / anything odd | caption (as printed) |
|---|---|---|---|---|---|
| f01 | 659 | 1307B | figure | label above a single straight rule the width of the column | Recta linea. |
| f02 | 659 | 1307B | figure | label above a rectangle | Superficies plana. |
| f03 | 659 | 1307C | figure | two lines meeting at a right angle, label set vertically along the upright | Planus angulus. |
| f04 | 659 | 1307D | figure | an upright on a base line; label set vertically along the upright; Rectus either side at its foot | Perpendicularis, Rectus, Rectus |
| f05 | 659 | 1308A | figure | a horizontal line with an oblique line falling from it | Obtusus, Acutus |
| f06 | 659 | 1308C | figure | a circle with four diameters (eight radii); the word is printed in two pieces either side of the vertical diameter, no hyphen printed; several arcs printed broken | Circu-lus |
| f07 | 659 | 1308D | figure | a semicircle on its diameter | Semi circulus |
| f08 | 660 | 1309B | figure | an equilateral triangle | Æquilater |
| f09 | 660 | 1309B | figure | an isosceles triangle | Isosceles |
| f10 | 660 | 1309C | figure | a scalene triangle; its upper left side printed broken just below the apex | Scalenum |
| f11 | 660 | 1309C | figure | a right triangle; the label's last letters smudged on our copy | Orthogonium |
| f12 | 660 | 1309D | figure | a triangle whose angle at the lower right is slightly obtuse; label spelled Ambligonium (text Amblygonium) | Ambligonium |
| f13 | 660 | 1310A | figure | an acute triangle, set at the head of the right column; its left side printed broken | Oxygonium |
| f14 | 660 | 1310B | figure | a square | Quadratum |
| f15 | 660 | 1310B | figure | an oblong rectangle | Parte altera longius |
| f16 | 660 | 1310C | figure | a rhombus standing on a vertex | Rhombus |
| f17 | 660 | 1310C | figure | a rhomboid (parallelogram) | Rhomboides |
| f18 | 660 | 1310D | figure | a trapezium, right side oblique | Mensula |
| f19 | 660 | 1310D | figure | label above two parallel rules the width of the column; spelled Parrallelæ on our copy (the second printing Parallelæ) | Parrallelæ. |
| f20 | 661 | 1311A | figure | three concentric circles; arcs printed broken in places | (none printed) |
| f21 | 661 | 1311C | figure | two straight lines converging to a point, cut by a third line | (none printed) |
| f22 | 661 | 1312A | figure | a circle with a straight line touching it at the top; arcs and the line printed broken in places | (none printed) |
| f23 | 661 | 1312B | figure | two circles touching each other | (none printed) |
| f24 | 661 | 1312C | figure | a circle cut by three parallel chords, printed as broken (dashed) lines; arcs broken in places | (none printed) |
| f25 | 661 | 1312D | figure | a segment of a circle (an arc on its chord) | (none printed) |
| f26 | 661 | 1312D | figure | a segment of a circle with an angle inscribed in it (two lines from a point on the arc to the ends of the chord); chord and right arc printed broken | (none printed) |
| f27 | 662 | 1313A | figure | a circle with an angle (two straight lines meeting at a point near the centre and running to the circumference); arc and right-hand line printed broken in places | (none printed) |
| f28 | 662 | 1313B | figure | a circle containing a figure bounded by two curved lines that meet in a point below a dot near the centre and run to the circumference; arcs printed broken in places | (none printed) |
| f29 | 662 | 1313C | figure | two equal segments side by side under one straight line (printed broken) | (none printed) |
| f30 | 662 | 1313D | figure | a rhombus inscribed in a rectangle, its four vertices touching the four sides; specks of damage inside the rectangle (not letters) | (none printed) |
| f31 | 662 | 1314A | figure | two equal circles through each other's centres A and B, meeting at C above and D below, with the triangle ACB drawn | C, A, B, D |
| f32 | 662 | 1314B | figure | two circles, a small one inside a large one touching it, with an equilateral triangle on AB and its sides produced to G and M; on our copy the F is printed inverted and a small L stands beside the lower D (the second printing has no L); the B is worn toward D on our copy, clear on the second printing | D, E, A, B, D, L, F, G, M |
| f33 | 662 | 1314C | figure | a straight line ED above a circle with centre A, two radii to C and G, one produced to B; the left radius printed broken; the G is a C with a spur on both printings | E, D, F, A, C, G, B |
| f34 | 662 | 1314D | figure | two equal triangles side by side, ABE and DCF | A, D, B, E, C, F |
| f35 | 663 | 1315A | figure | an isosceles triangle ABC with its sides produced to D and E, and the cross-lines BG and CF | A, B, C, F, G, D, E |
| f36 | 663 | 1315B | figure | a triangle ABC with a line from C to D on the side AB | A, D, B, C |
| f37 | 663 | 1315C | figure | two triangles on the one base BA, with vertices D and C on the same side (a trapezium with both diagonals) | D, C, B, A |
| f38 | 663 | 1315D | figure | three small triangles; the letters are blotted on our copy: the second triangle's two base letters are illegible (? ?; the second printing seems to have C and F), the third triangle's base-left letter read E with the second printing; the right side of the first triangle printed broken | A, B, C, D, ?, ?, D, G, E, F |
| f39 | 663 | 1316A | figure | a triangle ACB with a line from C to D, the midpoint of the base AB | C, A, D, B |
| f40 | 663 | 1316B | figure | a line AB with the point C and an upright CF, and the triangle DFE on it | F, A, D, C, E, B |
| f41 | 663 | 1316C | figure | two triangles DEF and GEF on the one base EF, crossing | D, G, E, F |
| f42 | 663 | 1316C | figure | a circle with centre C above a straight line that cuts it at D and C(?), with the perpendicular CG and the lines from C to the cuts; the top letter is blotted, read C with the second printing; the far-right letter is D on our copy where the second printing has B, and the second printing has A at the line's left end, absent on ours | C, D, G, C, D |
| f43 | 663 | 1316D | figure | a straight line KD with an upright to E and an oblique line to A from the point D; the second printing letters the foot B where ours has D | E, A, K, D, D |
| f44 | 664 | 1317A | figure | a straight line CD with two lines rising from B to A and E; a stray bracket is printed after the D (D]) | A, E, C, D, B |
| f45 | 664 | 1317B | figure | two straight lines AB and CD crossing (the second printing letters the crossing E; ours does not) | A, C, D, B |
| f46 | 664 | 1317C | figure | a triangle with one side produced and cut by crossing lines; the upper E is printed inverted; the second printing letters this figure A, F, E, B, H, C, D, G, F, and has H where ours has the lower E | E, C, E, G |
| f47 | 664 | 1317D | figure | a triangle ABC with its base produced to D; the right side printed broken near C | A, B, C, D |
| f48 | 664 | 1317D | figure | a triangle ABC with a line from the vertex to D; the A is printed broken | A, C, B, D |
| f49 | 664 | 1318A | figure | a right triangle ABC | A, B, C |
| f50 | 664 | 1318B | figure | a triangle BCD with the point A on the side BD and a line from A toward C; the A is printed tilted; the side BD printed broken at A | D, A, B, C |
| f51 | 664 | 1318C | figure | a triangle ABC with two lines from B and C meeting at D inside it | A, D, B, C |
| f52 | 664 | 1318D | figure | two angle figures: an angle at C with a cross-line at D, and an angle at A with the cross-line FG produced and a line to B | C, A, D, F, G, B |
| f53 | 665 | 1319A | figure | a triangle ABD with lines from A and from C (on AB) crossing inside it; several lines printed broken or dotted; set at the head of col. 1319 (the second printing also letters H on the base) | A, C, B, D |
| f54 | 665 | 1319A | figure | two straight lines AB and CD cut by EH, their ends B and D drawn in to meet at G; the B and the D are printed turned sideways | E, B, A, G, C, D, H |
| f55 | 665 | 1319B | figure | two parallel lines AD and CD cut by the line EF at G and H; both right-hand ends are lettered D (so also the second printing) | E, G, A, D, C, D, H, F |
| f56 | 665 | 1319C | figure | two parallel lines CF and BE with a line from D toward A | C, A, F, B, D, E |
| f57 | 665 | 1319D | figure | a triangle on the line BD with the parallel AE above and a line from C toward E | A, E, B, C, D |
| f58 | 665 | 1320A | figure | a parallelogram (rectangle) BACD with one diagonal; set at the head of col. 1320 | B, A, D, C |
| f59 | 665 | 1320B | figure | a parallelogram (rectangle) BACD with one diagonal | B, A, D, C |
| f60 | 665 | 1320C | figure | two parallelograms ABCD and EBCF (one a rectangle) on the one base BC, between the same parallels, crossing at G | A, D, E, F, G, B, C |
| f61 | 665 | 1320D | figure | two parallelograms on equal bases BC and FG between the same parallels; the top right corner is lettered B as is the bottom left (so also the second printing) | A, D, E, B, B, C, F, G |
| f62 | 665 | 1320D | figure | two triangles on the base BC with vertices on the parallel EF, and the lines EB and FC; the line toward F printed broken | E, A, D, F, B, C |
| f63 | 666 | 1321A | figure | two triangles ABC and DBC on the one base BC, with the line AD and a line from A through E; set at the head of col. 1321; the base and the line from B printed broken | A, D, E, B, C |
| f64 | 666 | 1321B | figure | two triangles on equal bases BC and CE with vertices A and D on one parallel, and the line AE crossing DC at F | A, D, F, B, C, E |
| f65 | 666 | 1321C | figure | a parallelogram ABCD and a triangle EBC on the one base; the side AB and the diagonal from B printed dotted | A, D, E, B, C |
| f66 | 666 | 1321D | figure | a rectangle HFKL divided by the lines AG and GM and a diagonal, beside a small triangle lettered C and a short upright stroke (printed thus, unlettered); a small mark beside the L | H, G, F, A, C, L, M, K |
| f67 | 666 | 1322A | figure | two parts side by side: a square ADBC with one diagonal, and three parallel slanting lines KF, BG, ML between two horizontals, with an angle E drawn at the upper right; set at the head of col. 1322 | A, D, K, B, M, E, B, C, F, G, L |
| f68 | 666 | 1322B | figure | a parallelogram ADCB divided by lines through K into four parts, with the diagonal through K; B is lettered twice, on the top side and at the foot | A, B, D, K, E, B, G, C |
| f69 | 666 | 1322C | figure | a square ABDE; its top side printed broken | A, B, D, E |
| f70 | 666 | 1322D | figure | a right triangle ABC with squares drawn on its three sides and the connecting lines (the figure of the squares on the sides); the letter at the right foot of the triangle is blotted on our copy, C or G (read C) | G, H, A, F, K, B, C, E |
| f71 | 667 | 1323A | figure | a triangle BCD with a line from C to A on the side BD; the side DC printed broken | D, A, B, C |
| f72 | 667 | 1323B | figure | a line A (AF) beside a rectangle BCB divided by uprights at D and E, with the products written in the parts (4 by 7 = 28, 3 by 7 = 21, 2 by 7 = 14); the lower right corner is lettered B as is the upper left (so also the second printing) | B, D, E, C, 4, 3, 2, 7, 7, 7, 7, 7, 7, A, 28, 21, 14, 2, F, G, 4, 3, K, L, B |
| f73 | 667 | 1323C | figure | a rectangle ABEF divided by the upright CD | A, C, B, F, D, E |
| f74 | 667 | 1323D | figure | a square ABED divided into four parts at G by the lines HK and CF, with the products written in the parts; on our copy the H prints as II, the 16 is split (1 set above and left of 6), the lower 3, 4 and the last 4 are worn (read with the second printing), and the two diagonals the second printing draws are not printed at all | A, C, B, 3, 4, 3, 3, 12, 9, G, H, K, 4, 4, 3, 4, 16, 4, 12, 4, D, F, E |
| f75 | 667 | 1324A | figure | a rectangle ABMK with a square CBFE on part of it, its diagonal, and an arc through N and O (the gnomon); the left side and top printed dotted | A, C, D, B, N, M, H, K, M, L, O, E, G, F |
| f76 | 667 | 1324B | figure | a triangle AEB with an upright EC and a small square at G; the right side printed broken (the second printing also letters F) | E, G, A, C, D, B |
| f77 | 667 | 1324C | figure | a rectangle ADMK with the square CDSE, its diagonal and an arc (the gnomon); the left side and top printed dotted | A, C, B, D, O, N, H, M, K, L, P, E, G, S |
| f78 | 667 | 1324D | figure | an irregular figure: a quadrilateral cut by a diagonal and a cross-line over a curved (semicircular) lower boundary, with the numerals 7, 2, 4 and 8 written in it; no letters; the curve printed broken | 7, 2, 4, 8 |
| f79 | 668 | 1325A | figure | a rectangle on a line with a triangle drawn from its left end (unlettered on our copy; the second printing letters it A) and lines to G; several lines printed dotted; set at the head of col. 1325 | E, F, D, C, B, G |
| f80 | 668 | 1325B | figure | a square (G, F above) standing on a rectangle (A, C, K, D), with a slanting line from E to the square's lower right corner (H at the junction of the left sides); the H is printed malformed | G, F, A, H, E, C, K, D |
| f81 | 668 | 1325C | figure | an obtuse triangle BAC with the perpendicular BD falling outside it | B, C, D, A |
| f82 | 668 | 1325D | figure | a small triangle lettered A, beside a rectangle BCDE with a semicircle on it and lines from G to H | H, B, G, E, A, C, D |
| f83 | 668 | 1326A | figure | a circle with a diameter CD cutting the chord AB at F, and lines from the centre E to A and B; set at the head of col. 1326 | C, E, A, B, F, D |
| f84 | 668 | 1326B | figure | two equal circles with angles at the circumference (A, D) and at the centre (G, H) on equal arcs | A, D, G, H, B, K, C, F |
| f85 | 668 | 1326C | figure | a segment (semicircle) on its chord, with lines from the apex to the ends of the chord and a perpendicular to it; at the apex a blotted mark, perhaps a letter, unreadable on both printings | ? |
| f86 | 668 | 1326D | figure | a circle with a diameter through E, a triangle in the semicircle and a line touching at the top; the D is blotted on our copy, read with the second printing | D, E |
| f87 | 669 | 1327A | figure | two crossing circles, one through the other's centre B, with the chord CA and the radius from C through B; the left circle printed broken in places | A, E, C, B, F |
| f88 | 669 | 1327B | figure | a circle with a triangle ABC inscribed in it and the tangent GH at A, beside a triangle EFD | G, A, H, B, C, E, F, D |
| f89 | 669 | 1327C | figure | a triangle D on the base CE FH (the two ends of its base each printed with a double letter, CE and FH), beside a circle with centre K in a triangle LMN, touching at A, G and B | D, L, A, G, K, M, CE, FH, B, N |
| f90 | 669 | 1327D | figure | a circle inscribed in a triangle ADC (the two lower vertices both lettered: left D, right C), its centre D, with lines from the vertices through the centre; the base printed broken | A, E, G, D, D, C |
| f91 | 669 | 1328A | figure | a circle with a square ABCD inscribed in it and both diagonals; the top letter is blotted on our copy, read A with the second printing; set at the head of col. 1328 | A, B, D, C |
| f92 | 669 | 1328B | figure | a circle inscribed in a square ADCB, touching at E, F, K and H, with the cross EH, FK through G; on our copy the circle prints broken in places | A, E, D, G, F, K, B, H, C |
| f93 | 669 | 1328C | figure | a pentagon GFLKH drawn about a circle, touching at A, E, D, C, B, with lines from the centre to the points of contact | F, A, E, G, L, B, D, H, C, K |
| f94 | 670 | 1329A | figure | a circle with a pentagon inscribed in it and all five diagonals (the five-pointed star), beside an isosceles triangle FHG; the pentagon is irregular and one diagonal is printed broken; the circle printed broken in places; set at the head of col. 1329 (the second printing also letters the two upper vertices D and A) | C, E, D, F, H, G |
| f95 | 670 | 1329D | figure | two equal circles through each other's centres A and B, meeting at C and D, with the triangle ACB drawn (Euclid I.1) | C, A, B, D |
| f96 | 670 | 1330C | figure | a large circle with a smaller circle inside it, the triangle ABD on AB and its sides produced to cut the circles at L and beyond; the lower right letter is a blot on both printings, unread | D, F, A, B, D, L, ? |
| f97 | 670 | 1330D | figure | a large circle with a small circle inside it near its edge, with a triangle and lines from D; the small circle's letter is a turned sort, C or G, unread (so also the second printing) | E, ?, B, D, C, A |
| f98 | 671 | 1331B | figure | a straight line ED above a circle with centre A, two radii to the circumference, one produced to B; the left radius printed broken; on our copy both lower letters print C where the second printing has K and G | E, D, F, A, C, C, B |
| f99 | 671 | 1332A | figure | three small triangles one above another (a right-angled one on a base line, an obtuse one, an isosceles one with its perpendicular), unlettered; lines printed broken | (none printed) |
| f100 | 671 | 1332C | figure | a straight rule, an open circle (a circumference), a wavy line, and a trapezium labelled Sūmitas (summitas, the u carrying a stroke for m) | Sūmitas |
| f101 | 672 | 1334A | table | the table of Pythagoras (mensa Pythagorea): a 10 by 10 multiplication table under the head Longitudo., each row labelled at the right (Comparatio ad primam, Dupla ad eamdem. … ) and each column labelled below in vertical type (Comparatio ad alteram, Secus proximum., Dupla., Sesquialtera. … Sesquinona.); set at the head of col. 1334; the first row is worn on our copy. Caption carries the head only; every cell, numeral and label goes in f101.html (TRANSCRIPTION OWED, stint 2, against both printings) | Longitudo. |
| f102 | 673 | 1335C | figure | a rectangle lying on its long side, labelled Scamnum inside | Scamnum |
| f103 | 674 | 1337A | figure | label above a single straight rule the width of the column | Rectum. |
| f104 | 674 | 1337B | figure | a rectangle labelled Planum. inside | Planum. |
| f105 | 674 | 1337C | figure | label above a box drawn in perspective (a rectangular solid) | Solidum. |
| f106 | 674 | 1338B | figure | an equilateral triangle with a smaller one inside it and an upright line at its left labelled Cathetus 26; the numerals 30 on two sides and below the base are set in a script (italic) hand, 390 inside | Cathetus 26, 30, 30, 390, 30 |
| f107 | 674 | 1338C | figure | an equilateral triangle with a smaller one inside it, 406 inside; on our copy the inner triangle is mostly lost and the two side numerals are worn to blots, read 28 and 28 with the second printing, which also prints 28 under the base (not on ours) | 28, 28, 406 |
| f108 | 675 | 1339B | figure | an isosceles triangle with a smaller one inside it divided by its perpendicular, with Basis 14 printed below; the left side's 25 is set sideways; the right side's numeral is set sideways and worn, unread (the second printing perhaps 24); the second printing prints Aera where ours prints Area | 25, ?, 2, 4, Area, 168, Basis 14 |
| f109 | 675 | 1339D | figure | a scalene triangle with a smaller one inside it and its perpendicular; the 21 and the 15 are set sideways, the 15 worn on ours (read with the second printing, which also prints 25 and 9 under the base: not on ours) | 20, 21, 15, 150 |
| f110 | 675 | 1340B | figure | a right triangle with a smaller one inside it, the 8 set sideways and faint; several lines printed dotted (the second printing also prints 64 inside: not on ours) | 17, 8, 15 |
| f111 | 675 | 1340D | figure | a right triangle with a smaller one inside it | 10, 6, 24, 8 |
| f112 | 675 | 1340D | figure | a right triangle with a smaller one inside it | 5, 3, 6, 4 |
| f113 | 676 | 1341C | figure | a right triangle with a smaller one inside it (no numeral on the upright) | 13, 30, 12 |
| f114 | 676 | 1342A | figure | a right triangle with a smaller one inside it; set at the head of col. 1342 (it follows the last paragraph of col. 1341) | 16, 8, 64, 15 |
| f115 | 676 | 1342C | figure | a right triangle with a smaller one inside it; the 15 is set sideways | 25, 15, 150, 20 |
| f116 | 677 | 1343A | figure | a right triangle with a smaller one inside it and a circle inscribed, its diameter drawn and 5 written in it in a script hand; set at the head of col. 1343 (it follows the last paragraph of col. 1342); the second printing also prints 8 and 15 on the sides (not on ours) | 5, 12 |
| f117 | 677 | 1344B | figure | an obtuse-angled triangle with a smaller one inside it and its perpendicular; the 9 and 4 are set sideways and worn on our copy (read with the second printing); the 15 set slantwise | 15, 9, 4, 5, 84, 14 |
| f118 | 677 | 1343C | figure | an acute triangle with a smaller one inside it and its perpendicular, 11 set sideways | 9, 10, 11, 36, 18 |
| f119 | 677 | 1344C | figure | a square with 8 on each side and 64 inside | 8, 8, 8, 64, 8 |
| f120 | 678 | 1345A | figure | an oblong with a smaller one inside it, 8 above and 4 at the side; inside it a blot where the second printing prints 32 (not legible on ours); the inner frame printed broken | 8, 4 |
| f121 | 678 | 1345B | figure | an oblong with a smaller one inside it | 7, 3, 21 |
| f122 | 678 | 1345D | figure | a rhombus with a smaller one inside it and its two diagonals; the sides are numbered 40 (upper left), 10 (upper right), 40 (lower left), 10 (lower right) as printed, the lower right worn on ours (read with the second printing); the text gives each side as ten | 40, 10, 21, 8, 90, 6, 40, 10 |
| f123 | 678 | 1346B | figure | a trapezium (rhomboid) with a smaller one inside it, the numerals in a script hand (the 2 shaped like z; the centre numeral reads 24 on ours, the text has 21 and the second printing seems to have 21) | 8, 2, 24, 4, 6 |
| f124 | 678 | 1346C | figure | a right trapezium with a smaller one inside it; the 30 set sideways | 15, 30, 900, 45 |
| f125 | 678 | 1346D | figure | a square with a smaller one inside it and a diagonal (printed dotted); a stray mark at the lower right corner | 80, 100 |
| f126 | 679 | 1347B | figure | a pentagon (a square with a gable) with a smaller one inside it; our copy sets the numerals rotated (the 51 sideways) and the gable's upper lines and the top right numeral are worn to fragments; the second printing prints 6 on each of the five sides and 51 upright | 6, 6, 6, 51 |
| f127 | 679 | 1347D | figure | a hexagon with a smaller one inside it; on our copy only 136 is printed, the second printing also prints 8 on each of the six sides | 136 |
| f128 | 679 | 1348A | figure | a heptagon with a smaller one inside it; our copy sets the numerals rotated about the figure, so the side numerals print as 9 (or 6 turned) and the centre as 18 upside down (= 81, the area the text gives); the second printing prints 6 on each side and 81 upright | 9, 9, 9, 9, 9, 9, 9, 81 |
| f129 | 679 | 1348C | figure | an octagon with a smaller one inside it, 8 on each side (several rotated; the lower right and the bottom ones worn) and 176 inside | 8, 8, 8, 8, 8, 8, 8, 8, 176 |
| f130 | 680 | 1349A | figure | an enneagon with a smaller one inside it, 6 on each of its nine sides and 38 inside, followed by a sign like a script 5 (so also the second printing; for the text's 38 semispedibus, probably the semis sign); set at the head of col. 1349 (it follows the last paragraph of col. 1348); several sides printed broken | 6, 6, 6, 6, 6, 6, 6, 6, 6, 38, 5 |
| f131 | 680 | 1349C | figure | a decagon with a smaller one inside it, 10 on each side and 370 inside (the text above it prints 770 on our copy, 370 on the second printing); the right-hand sides printed broken | 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 370 |
| f132 | 680 | 1350B | figure | a circle with a second circle inside it and a diameter, 14 above the diameter and 154 below (the second printing also prints 44 at the right edge, not on ours) | 14, 154 |
| f133 | 680 | 1350C | figure | a semicircle with a second inside it and its upright radius, 14 set sideways; on our copy 312 is worn in its last digit and 2 under the base is the remnant of the second printing's 28 | 14, 312, 2 |
| f134 | 681 | 1351A | figure | a mountain drawn as a round-topped arch with a double outline, 300 at the summit, 800 on the left side, 1000 under the base; set at the head of col. 1351 (it follows the last paragraph of col. 1350) | 300, 800, 1000 |
| f135 | 681 | 1351B | figure | a second mountain-arch cut by a horizontal line, 1600 on the line, 500 at the right side, 2500 under the base; on our copy the 6 of 1600 is a malformed sort and the 500 is set upside down (both clear on the second printing) | 1600, 500, 2500 |
| f136 | 681 | 1351D | figure | a freehand hill: a sloping double outline with rows of C-shaped marks for trees (printed as sorts, not letters), rocks at the right foot, 850 on the left slope, 200 and 750 at the right, 1400 under the base | 850, 200, 750, 1400 |
| f137 | 681 | 1352C | table | the counter table (figura unciarum): 12 by 12 cells of the letters A to M, with value marks under the letters (i, x, c, and from row 4 down marks with overbars or dots); set above the title BOETII LIBER DE GEOMETRIA (the next work, 7745). TRANSCRIPTION OWED (stint 3, against both printings; the second printing's marks are clearer) | (none printed) |

## §3 · Foot notes (all 23 pages read at full width; `data/plate-notes/7764.tsv`)

- **p660 (cols 1309/1310), letter layer, two notes, keys a and b**, set at the foot of the page under the left and right columns, both
  keyed in the LEFT column: **a** after *tribus æquis lateribus continetur* (1309B, the equilateral triangle): *Hæ sequentes tres trigoni
  species distinguuntur secundum inæqualia latera.*; **b** after *habet angulum unum rectum* (1309C, the orthogonium): *Hæ sequentes tres
  trigoni species distinguuntur secundum inæquales angulos.* Same notes and keys on the second printing (p662). Injected as `[cn: a | …]`,
  `[cn: b | …]`; English `[nt:]` at the same points ("These following three species of trigon are distinguished according to unequal
  sides / unequal angles"). ⚑ Note a stands on the equilateral triangle yet speaks of the three species distinguished by *unequal* sides:
  it heads the triad equilateral–isosceles–scalene, so "inæqualia" is the note's own word; rendered as printed.
- **p675 (cols 1339/1340), UNKEYED, full width at the foot, OUR SCAN ONLY:** *Pro hypotenusa, hic et infra ubique criptum erat hypothemisa.
  Cum vero in margine vox hypothenusa apponeretur, nos in textu inserere maluimus.* ("For *hypotenusa*, here and everywhere below, there had
  been written *hypothemisa*; but since the word *hypothenusa* was set in the margin, we have preferred to insert it in the text." *criptum*
  sic, for *scriptum*.) It belongs to our printing's own correction: our scan prints *hypotenusæ* in the text (1340B and after), while the
  second printing (p677) and our TEI print *hypotemisæ*/*hypothemisa* and carry no note. Recorded in the tsv with `anchor_in_our_latin = no`
  (key `*` is a placeholder; nothing is printed in the text), so the injector skips it by design. **For stint 2 (0005–0006) and Wilson:**
  the English follows our Latin's *hypothemisa*; the note is evidence that our scan is the later, corrected printing.
- Every other page: checked zero (no foot rule, no foot note of any layer, no raised key). p666 prints the signature line *PATROL. LXIII.*
  at the foot of col 1321: a printer's signature, not a note.

## §4 · Cruces, chunks 0000–0002 (1307A–1329B)

- **C1 · 1307A, the title.** The plate's title block (*EUCLIDIS MEGARENSIS GEOMETRIÆ LIBRI DUO AB AN. MANL. SEVERINO BOETIO TRANSLATI.*)
  is not in our Latin; our head is *LIBER PRIMUS.* → "BOOK ONE." Not added.
- **C2 · 1307A *Linea vero sine latitudine longitudo est*.** TEI *sive* (= second printing p661) patched to our scan's *sine* (E11):
  "A line, then, is length without breadth".
- **C3 · 1308A *Obtusus … acutus autem angulus recto minor est*.** The second printing (and so the TEI) prints the non-word *Subtusus*
  and sets the acute-angle sentence as a separate italic line just above figure f05, which the TEI dropped; our scan prints both in the
  running text. TEI patched to our scan (E11). The English: "An obtuse angle is greater than a right, but an acute angle is less than a
  right."
- **C4 · 1308A *sub aliquo vel a liquibus terminis*.** Both printings space *a liquibus* (= *aliquibus*); a space in the type, not a
  reading. "under some boundary or boundaries". No marker, no patch.
- **C5 · 1308C figure f06 *Circu-lus*.** The word is printed in two pieces either side of the vertical diameter (no hyphen on the plate);
  the caption's hyphen marks the split. English caption "Cir-cle".
- **C6 · 1310A *Quadrilaterum vero figurarum quadratum vocatur*.** Our scan *Quadrilaterarum*, the TEI and the second printing
  *Quadrilaterum*: the TEI construes as a genitive plural in *-um* (with *figurarum*), so not patched. "Of four-sided figures".
- **C7 · 1309A *Finitima vero mensuralis est linea quae aut pro aliqua observationum, aut aliquo terminorum observatur*.** A surveyor's
  definition set among Euclid's (between the four-sided and the many-sided figure). Rendered literally: "The measuring bounding line,
  then, is a line which is observed either for some one of the observations, or for some one of the boundary-marks." *terminus* here is
  the surveying referent (boundary-mark), §0.
- **C8 · 1310D *utrique productae*.** Our scan *utrinque* ("on both sides"), the TEI *utrique* (the second printing worn): *utrique*
  construes as "both" with the lines, so not patched. "set in the same plane surface and both produced".
- **C9 · 1310D figure f19 caption.** Our scan prints *Parrallelæ.* (double r) above the two rules; the second printing *Parallelæ.* below
  them. The caption carries our plate's spelling; English "Parallels." (the word, not the misprint).
- **C10 · 1311D *κοιναὶ ἔννοιαι*.** Read at the plate (our scan; accents as the TEI). Kept in Greek; the Latin's *communes animi
  conceptiones* is the gloss.
- **C11 · 1311D, the common notions run on as one sentence** (*cum spatia et intervalla eidem sunt aequalia, et sibi invicem sunt
  aequalia; et si …*); our scan sets a colon after *vocantur*. The English keeps one sentence and uses a colon where our scan has it.
- **C12 · 1317B *dexterior angulus*.** TEI and the second printing (p666) *dexterior*; our scan *exterior* (Euclid I.16 has the exterior
  angle, and Boethius's own 1319D says *exterior angulus*). *dexterior* construes ("the more right-hand angle"; in the figure the produced
  side runs to the right), so under E11 the TEI stands and the English renders it: "the more right-hand angle". Not patched; ⚑ Wilson may
  prefer the patch, since the sense the proposition needs is our scan's.
- **C13 · 1312B *a centro distare aequaliter*.** TEI *dictare* patched to our scan's *distare* (E11); our scan's own *æqqualiter* not
  adopted.
- **C14 · digitization faults and E11 patches in the collated range** (all in `data/tei-patches/7764.json`, none carries a marker):
  1314D *subtenduntur* (TEI *subtenditur*, E11), 1316B *triangula* (TEI *triangul*), 1318A *major angulus* (TEI *angulos*, both printings
  *angulus*), 1319A *aequa alterum alteri* (TEI *alteram*, E11), 1320A *alterius lateribus* (TEI *alteribus*), 1325D *dirigatur* (TEI
  *dirigatus*), 1327D *necesse est* (TEI drops *est.*, the short last line).
- **C15 · 1313C *Igitur intra figuram dicitur inscribi*.** The Latin has no subject for *inscribi* (Euclid: a figure is inscribed in a
  figure); "Accordingly [a figure] is said to be inscribed within a figure". *Igitur* rendered "Accordingly", as printed in both printings.
- **C16 · 1314C *a majore minori aequam rectam lineam abscindere*.** Our scan *æquum* (not agreeing); TEI *aequam* (agreeing). TEI
  followed.
- **C17 · 1315C (I.7) *Super eamdem rectam lineam duabus eisdem rectis lineis aliae duae rectae lineae aequales …*.** Rendered word for word
  ("On the same straight line, to the same two straight lines, two other straight lines equal, the one to the other, will in no way be
  constructed …"); the Latin's compression is kept, not expanded toward Euclid.
- **C18 · 1324D–1325A (II.10), a proposition split by a figure.** *Si recta linea per aequalia secetur, eique in directum quaedam linea recta
  jungatur, quadratum quod describitur a tota cum ea quae adjecta est, et quadratum quod describitur ab ea quae adjecta est.* has no verb;
  its predicate comes after figure f78, in the next paragraph (*Utraque quadrata pariter accepta, … dupla esse necesse est*). Both are
  rendered as printed, each in its own paragraph, the first ending without a verb. Our scan prints only *quadratum quod describitur a tota
  cum ea quæ adjecta est.* (no second *quadratum* clause); the TEI (= second printing) has it. TEI followed.
- **C19 · 1323D (II.4) *et eidem bis rectiangulo quod sub eisdem est portionibus convenit*.** Literal: "and agrees with the same twice-[taken]
  rectangle which is under the same portions"; the Latin does not say "together with"; not smoothed.
- **C20 · 1325C (II.12) *tanto amplius ea quae obtusos obtendunt angulos latera possunt*.** *possunt* is Euclid's "are greater in square";
  the Latin says only "are capable": "the sides which stretch against the obtuse angles are capable of so much more". *obtusos … angulos*
  plural, *obtusum … angulum* singular, as printed.
- **C21 · 1326C *dividere potis est*; 1328B *Intra propositum quadratum circulum designare* (no verb, no point).** "It is possible to divide
  …"; "Within a proposed square to describe a circle" (an infinitive heading, like Euclid's problems; rendered without a verb as printed).
- **C22 · 1329A–B *Nam omnia quaecunque sunt numerorum ratione sua constant. Et proportionabiliter alii ex aliis constituuntur
  circumferentiae aequalitate multiplicationibus suis quidem excedentes, atque alternatim proportionibus suis terminum facientes.*** Obscure
  (a Pythagorean aside closing the Euclid; *alii* masc. without a noun). Rendered literally: "For all things whatsoever that are consist by
  their own reckoning of numbers. And proportionally some are constituted out of others by the equality of the circumference, exceeding
  indeed by their own multiplications, and alternately making a boundary by their own proportions." Our scan agrees with the TEI word for word (the second printing not read at this paragraph).
- **C23 · 1327B/C *dato triangulo aequorum / aequalium angulorum*.** Both "of angles equal to a given triangle" (IV.2–3: a triangle
  equiangular with a given triangle); the two adjectives as printed are one English word (§0).
- **C24 · 1312D *duae recte lineae* (adverb form *recte* for *rectae*).** Both printings and the TEI; rendered "two straight lines". No
  marker (E12 class: one letter, one possible reading).
- **C25 · Euclid's numbering** is not printed: the propositions stand as unnumbered paragraphs. The English adds none.

## §5 · Polarity read (my own chunks 0000–0002, pair against pair, after writing)

Read every Latin paragraph against its English for negations and sense reversals. Negations carried: 0000 *non in directo jacentium* (p7),
*pars nulla* (p2), *aequilaterum non est* (p39), *rectiangulum non est* (p41), *non autem rectis angulis nec aequis lateribus* (p43),
*in neutra parte* (p47); 0001 *non secat* (p5), *non secant* (p7), *qui sic se non habent* (p4), *nullo modo constituentur* (p38),
*quod ei non inest* (p48), *non in eamdem partem* (p52), *non in centro* (p132); 0002 *minime major* (p6), *non disconvenit* (p20).
All present in the English, none added. Sense checks against the neighbours: 1308A obtuse "greater"/acute "less" (C3, consistent with
1308A's figure); 1326D (0002 p1) semicircle right / greater portion less / lesser portion greater, then *majoris quidem portionis angulus,
recto major … minoris vero angulus recto minor* (the angles OF the portions: rendered as printed, consistent with Euclid III.31);
1317B *dexterior* (C12) the one site where a printing gives the sense the proposition needs; logged, not a polarity defect.
**Result: 0 sites. Chunks read and clean: 0000, 0001, 0002.**

---

# Stint 2 (chunks 0003–0005)

Stint 2 (A8b, Opus, 2026-12-02): chunks 0003–0005 (1329C–1340B) translated and collated word by word at the plate, our scan pp. 670–675
(corners read first: p670 = 1329/1330, p671 = 1331/1332, p672 = 1333/1334, p673 = 1335/133[6] (last digit worn), p674 = 1337/1338,
p675 = 1339/1340), every site that bore on the English checked on the second printing (corners read: p672 = 1329 (worn)/1330, p673 =
1331/1332, p674 = [left corner not printed in the frame]/1334, p675 = 1335/1336, p676 = 1337/1338, p677 = 1339/1340). Figures f95–f110
checked trace against plate; table f101 transcribed (`data/plate-figures/7764/f101.html`). §0–§2 kept; renderings added below.

**Apparatus fired in 0003–0005: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.** (No foot note keyed in 1329C–1340B;
the unkeyed p675 note of §3 is our printing's own and is not injected, by design.)

## Correction to "Titles and bounds" (stint 1)

- **LIBER SECUNDUS IS printed**, on both printings and in our TEI: across the full page width under a rule, between 1336B and 1335C (our
  p673, second printing p675), so book II begins in the LOWER half of p673 with *Superioris vero tractatu voluminis* (1335C) while the upper
  half (1335A–B, 1336A–B) still finishes book I (*… terminum hujus libri facientes*). The TEI's column order 1335B → 1336A → 1336B →
  1335C → 1335D → 1336C is therefore the plate's (two half-pages, each in two columns), not a fault. Rendered `## BOOK TWO.` The running
  head changes to *LIB. II.* at p674, as stint 1 said.

## Variant table, cols 1329C–1340B (our scan vs TEI = second printing where read)

| col | our scan (p.) | TEI (= second printing where read) | English follows |
|---|---|---|---|
| 1329C | *qna] de re* (670, a broken *qua*) | *qua de re* | TEI |
| 1329D | *sibiinvicem* (fused) | *sibi invicem* | TEI |
| 1330A | *rectæ lineæ B C* | *rectae, lineae B C* | TEI (a comma only) |
| 1330A | *spatio autem D E* (670, clear) | *D F* (2nd p672, clear) | **TEI** (construes: the circle about D has the radius D F), S2 |
| 1331B | *oporteba* (671) | *oportebat* | TEI |
| 1331C | *Archyta*; *linearum* | *Archita*; *linaearum* | **our *linearum*, patch filed** (TEI non-word; 2nd printing not read at the word) |
| 1331D | *orthygrammos* | *orthigrammos* | TEI (spelling) |
| 1332D | ***vinciundo*** (671, clear) | ***vintiundo*** (2nd p673, clear) | **our scan, patch filed (E11)**: *vintiundo* is no word; *vinciundo* is the archaic gerund of *vincio* "in binding", S9 |
| 1333B | *omnes quod ab unitate* (672) | *quos* | TEI |
| 1333C/D | *culmen in-\|numerorum* (line-break hyphen) | *innumerorum* | "in the power of numbers", S12 |
| 1334A | *omnius* | *omnium* | TEI |
| 1334A | *respondet*; *ascriberentur* | *responderet*; *ascriberetur* | TEI |
| 1335A | ***Multiplicans*** (673, clean) | ***Multipliplicans*** (2nd p675 *Multipli-\|plicans*, a doubling at the line break) | **our scan, patch filed (E11)** |
| 1335B | *adangens* | *adaugens* | TEI |
| 1335C | *podismalium* (673) | *podismal um* | **patched toward the plate (digitization)**, patch filed |
| 1335D | *millia* | *milia* | TEI (spelling) |
| 1336C | *dicemus?* | *dicemus.* | TEI (a point) |
| 1336C | ***cum de elementorum minutorumque*** (673, clear) | ***cum dempnentorum minutorumque*** (2nd p675, clear) | **our scan, patch filed (E11)**: *dempnentorum* is no word |
| 1337A | *dignoscitur*; *milliaria* | *dinoscitur*; *miliaria* | TEI (spelling) |
| 1339A | *id est 23* (675, 600 dpi: a round-topped 3, beside the flat-topped 5 of *625* in the same line) | *25* (2nd p677, clear) | **TEI** (construes: 25 × 25 = 625), S20 |
| 1339A/B | *cathetus*, *cathetum* (675, throughout) | *cathecus*, *cathecum* | "cathetus" either way (§0) |
| 1339B/C | *Hanc igitur si movendo seclusam* (675) | *se* (2nd p677) | TEI (*se movendo* construes, *si* has no verb), S21 |
| 1339C | ***vel 25 pedes auferatur*** (675, clear) | ***vel 25 mataps auferatur*** (2nd p677, clear) | **our scan, patch filed (E11)**: *mataps* is no word |
| 1339C | *Multiplicctur* | *Multiplicetur* | TEI |
| 1340A | *hypotenusæ* (675) | *hypotemisae* (2nd p677) | TEI's form, per §0 and §3 (our printing's correction, with its foot note), S24 |
| 1340A | *Qubus* | *Quibus* | TEI |

Not variants: worn or broken sorts of our copy where the reading is not in doubt.

## Glossary additions (stint 2; stints 3 keep these)

| Latin | English | note |
|---|---|---|
| *speculatio* | speculation | |
| *notula*; *nota* | little mark; mark | as §0 |
| *in rectum* (*ejiciantur*) | straight on | kept apart from *in directum* "in a straight line" |
| *genus*, *genera*; *species* | kind, kinds; species | |
| *rationabilis* (*angulus*) | rational | |
| *hebes* | blunt | as 7745 |
| *orthigrammos* | *orthigrammos* (italic) | the Latin glosses it |
| *normalis* | *normalis* (italic) | the Latin's own name for the right angle (*Latine normalis appellatus*); *plus normalis* "more than *normalis*" |
| *circumferens* (*linea*) | circumferent | |
| *flexuosus* | winding | |
| *signum* (of a line) | sign | as 7745 |
| *finitimus* | bounding | as 7745 |
| *arcisinii* (*agri*) | *arcisinii* (italic, as printed) | the surveyors' *arcifinii*; our Latin's spelling kept |
| *summitas*; *plana summitas*; *extremitas* | summit; plane summit; extremity | as 7745 |
| *enormis*; *liquis* | *enormis*; *liquis* (italic) | surveying technical terms, undefined in English |
| *rigor*, *rigores* | *rigor*, *rigores* (italic) | the surveyors' straight line in the field; the Latin defines it |
| *messor* | reaper | as printed, S10 |
| *limes* (of number) | limit | the arithmetical referent; 7745's "balk" is the surveying one |
| *digiti*; *articuli*; *compositi*; *incompositi* | digits; joints; composites; incomposites | §0 proposal confirmed |
| *multiplicator*; *divisor* | multiplier; divisor | |
| *singularis* (abacus) | single [number] | |
| *decenus*, *centenus*, *millenus* … ; *in decenis*, *in centenis millenis* | the ten, the hundred, the thousand …; in the tens, in the hundreds of thousands | *in millenis millibus* "in the thousands of thousands"; *decies mille millia* "ten times a thousand thousands" |
| *suimetipsius multiplicator* | multiplier of its very self | |
| *pagina*; *paginula* | page; little page | the abacus columns |
| *apices*; *characteres* | apices; characters | §0 proposal confirmed |
| *abacus*; *mensa Pythagorea*; *geometricalis mensa* | Abacus; the Pythagorean table; the geometrical table | |
| *munitum* | *munitum* (italic) | S16 |
| *podismus*, *-i*; *podismalis*; *podismaticus*, *-i*; *podismatur* | *podismus*, *podismi*; "of *podismus*"; the *podismatici*; "is measured by *podismus*" | §0 *podismus* italic |
| *embadum*; *area*; *pedatura* | *embadum*; area; foot-measure | §0 confirmed |
| *quadratura* (*mensurae*) | squaring | |
| the twelve measures | mile, stade, *actus*, ten-foot rod, perch, pace, step, cubit, foot, half-foot, palm, ounce, finger | §0 proposals confirmed; *miliarium* "mile", *gradus* "step", *cubitus* "cubit", *palmus* "palm" added |
| *dimid.* | a half | the abbreviation rendered in full |
| *pes porrectus / contractus / quadratus*; *contracti pedes*; *quadrati pedes* | stretched / contracted / square foot; contracted feet; square feet | |
| *rectum*, *planum*, *solidum* | the straight, the plane, the solid | captions "Straight." "Plane." "Solid." |
| *epipedon*; *stereon* | *epipedon*; *stereon* (italic) | §0 |
| *trigonus*; *tetragonus*; *pentagonus* | trigon; tetragon; pentagon | §0 |
| *isopleurus*, *-um*; *scalenus*, *scalenon*; *orthogonius*, *trigonius orthogonius* | isopleurus, isopleurum; scalene, scalenon; orthogonius (names, roman) | the list *isopleurum, isosceles, scalenum, orthogonium, amblygonium, oxygonium* keeps the names, *scalenum* "scalene" (§0) |
| *cathetus*/*cathecus* | cathetus | both spellings, one English word (§0) |
| *hypotemisa* | *hypotemisa* (italic, the TEI's form) | S24 |
| *praecisura*; *ejectura* | cutting-off; projection | |
| *cuneus* | wedge | |
| *maceria* (*macerie lapidum*) | rubble walling | as 7745 |
| *tectoria opera*; *laquearia*; *tabulata* | plasterwork; panelled ceilings; floorings | |

## Cruces, chunks 0003–0005 (S-numbered to keep them apart from §4's C-numbers)

- **S1 · 1329D *Tres igitur quae sunt C A, A B, B C, quae sibi invicem sunt, aequilaterum igitur est C A B triangulum.*** Both printings
  (our p670, the second p672) and the TEI lack the predicate (Euclid I.1: the three are *equal* to one another). Rendered "which are
  [equal] to one another"; the bracket is ours. Also 1329C *ab eo puncto quod est G*: the figure and the sequel call the point C; G
  is printed in both printings and the TEI. Kept as printed.
- **S2 · 1330A *spatio autem D F*.** Our scan prints *D E*, the second printing and the TEI *D F* (the radius of the circle about D, which
  the sequel uses: *aequa est D L ei quae est D F*). TEI followed; a printing difference, no marker.
- **S3 · 1330C *duabus rectis lineis in aequalibus propositis*.** Both printings space *in æqualibus* (= *inaequalibus*); the sequel (1331A
  *Inaequales*) settles it. "two unequal straight lines being proposed" (as C4).
- **S4 · 1330D–1331A, a sentence split by a figure.** *Sint datae duae rectae lineae.* (p6) and *Inaequales A B C D, …* (p8) are one
  sentence round figure f97, as printed; the English keeps it running across the figure ("Let the given two straight lines be / unequal,
  A B C D, …").
- **S5 · 1331C *ab Archita non sordido hujus disciplinae auctore Latino accommodatam*.** *Latino* is ambiguous (adapted to Latin / a Latin
  author); rendered "adapted to Latin by Archytas, no mean author of this discipline". *quod sint genera angulorum* (*quod* in both our
  scan and the TEI, for *quae* or *quot*): "what the kinds of angles … are".
- **S6 · 1331D *tres hebetis et circumferentium*.** The third species is "of the blunt and of circumferent [lines]"; the parallel would want
  *rectarum et circumferentium* twice or *circumferentium* alone. As printed.
- **S7 · 1331D–1332A, the angle definitions.** *orthigrammos* (our scan *orthygrammos*) and *normalis* kept in italic as the Latin's names;
  1332A *qui si a recta linea quae sedis loco fuerit …* rendered literally ("which has been in the place of a seat", i.e. the base).
- **S8 · 1332B *in quorum similitudine et arcisiniorum agrorum finitur extremitas, et multorum quae similiter in aequa linea sunt formata
  naturaliter*.** *in aequa linea* (both our scan and the TEI) may be *inaequa*; rendered "in an equal line" as printed. *arcisinii* is the
  printed spelling of the surveyors' *arcifinii*; kept.
- **S9 · 1332D *Omnium autem summitatum in vinciundo duae sunt observationes*.** Our scan *vinciundo*, the second printing (p673) and the TEI
  *vintiundo* (no word). E11: the English follows our scan, "in binding", and a TEI patch is filed. The sense of the clause is still
  obscure.
- **S10 · 1333A *Nam quod in agro a messore operis causa ad finem directum fuerit*.** *messore* in our scan and the TEI ("by the reaper");
  the context wants *mensore* "by the surveyor". A real word that construes, so rendered as printed; not emended.
- **S11 · 1333B *Articuli autem omnes … nuncupantur compositi, quippe numeri sunt omnes a primo limite …*.** Rendered with the plate's
  comma (after *compositi*): the joints "are named composites, since they are all numbers from the first limit …". *Incompositi autem digiti
  omnes annumeratis et omnibus limitibus* has no verb: "[are]" supplied.
- **S12 · 1333C *totum philosophiae culmen innumerorum vi constituerunt*.** Our scan prints *in-* at the line end and *numerorum* on the
  next line; the TEI fuses *innumerorum*, which does not construe with *vi*. Rendered "in the power of numbers" (one reading possible; the
  TEI's form is a fusion of the plate's line break, the class CLAUDE.md warns of); a patch to *in numerorum* is proposed in
  `data/briefs/7764-PENDING-TEI-PATCHES.md` as the orchestrator's call.
- **S13 · 1333D *De arithmetica vero geometrica quid attinet dicere*.** As printed (perhaps for *arithmetica et geometrica*): "Of arithmetical
  geometry, then, what does it concern [us] to speak". *de qua … in arithmeticis et in musicis* "in the arithmetical and in the musical
  [books]": the bracket ours.
- **S14 · 1334A–C, the apices.** The plate prints plain arabic numerals 1–9 after each clause (*ut haec notula responderet unitati 1. Ista ut
  binario 2.* …), not the apex shapes the text describes; carried as numerals. *diversae formatos* (both): "formed diversely".
  1334C *Primum autem numerum, id est binarium, unitas enim (ut in arithmeticis est dictum) numerus non est, sed fons et origo numerorum 10,
  inscripta ponentes 20, …*: the sentence is broken (the parenthesis about unity cuts it and *10, inscripta ponentes 20* has lost its
  construction); rendered word for word, the parentheses only where printed. Read at the plate (our p672): the TEI's words are the plate's.
- **S15 · 1334D–1335B, the abacus rules for digits and joints.** The rules are garbled in places (1334D *Decenus … suimetipsius
  multiplicator digitos in pagina C inscripta, articulos in millenis*: ten times ten gives its digits in the hundreds column, so *millenis* is
  wrong; *multiplicator centeni milleni, millia habebunt*). Rendered as printed; no figure corrected. The mark printed after several column
  names, **`* ῖ`** in our TEI, is on our plate (p673) a raised asterisk or dot followed by an *i* with an overbar (the thousands sign);
  carried in the English exactly as our Latin has it. 1335B *habere dinoscetur?* the question mark is printed (both).
- **S16 · 1336A–B, the division rules.** *Centenus autem M singulis compositus*: our scan and the second printing both print a small worn
  capital that the TEI reads *M*; kept ("compounded with M singles"). *Singularis autem vel, ut alii volunt, munitum*: *munitum* (both) is
  obscure (perhaps *minutum*); carried in italic. The whole rubric is rendered literally; Boethius's own *si quae obscura intervenerint …
  committimus* stands over it.
- **S17 · 1336B *terminum hujus libri facientes*.** "making the end of this book": the referent is the book's end, kept apart from C22's
  geometric "making a boundary".
- **S18 · 1335C *Et quod in latitudine longius fuerit, scamnum, et quod in longitudine longius appellare voluerunt*.** The second name (the
  surveyors' *striga*) is missing in both printings and the TEI; rendered as printed, the clause without its name. Not supplied.
- **S19 · 1335D *Stadium autem 25 pedes habere constat*.** 25 in both printings and the TEI (a stade is 625 feet; the *25* may be the
  remnant of *625*). Numerals pass through (§1.6). Also *decempeda, quae eadem et pertica passus*: "ten-foot rod, which is the same also as the
  perch, pace": the punctuation of our Latin, which lets *pertica* and *passus* run together, is kept; the count of twelve names needs
  *pertica* as a gloss, not a thirteenth name.
- **S20 · 1339A *Mensuram autem unius lateris, si per se, id est 25, multiplicaveris, 625 reddes*.** Our scan prints **23** (read at 600 dpi), the
  second printing (p677) and the TEI 25. TEI followed (25 × 25 = 625); a numeral printing difference, no marker.
- **S21 · 1339B–C *Hanc igitur se movendo seclusam majoris lateris summam in se multiplicari condecet*.** Our scan *si*, the second printing
  and the TEI *se*. TEI followed: "This, then, being shut off by moving itself, it is fitting that the sum of the greater side be multiplied
  in itself". Obscure either way.
- **S22 · 1339C, the scalene's arithmetic as printed.** (a) *quibus si summa basis vel 25 pedes auferatur, novenarius erit*: 225 − 25 is not
  9 (225 ÷ 25 is); the Latin says *auferatur* "be taken away"; (b) *Multiplicetur ergo minus latus per se sicut supra, 25 prodeunt*: 15 × 15 is
  225 (as the text itself said three sentences earlier), and the next step (*hos si aufers ex in se ducto latere, 144 supersunt*: 225 − 81)
  needs 225. Both printings and the TEI print *auferatur* and *25*. Rendered as printed; a numeral and an operation are not corrected (§1.6),
  and no `[sic:]` is fired: the error may be the author's or his source's, not the typesetter's. (c) Figure f109's numerals (20, 21, 15,
  150) do not match the text's triangle (15, 25, 20, cathetus 12, area 150): recorded, not touched.
- **S23 · 1338A–B, the isopleurus.** *ex iis si quingenta et 10 subtrahantur, relinquuntur 390* (900 − 510 = 390 ✓); 26 × 15 = 390 ✓; the
  second method (10 × 3 × 10 = 300, 30 × 3 = 90) ✓. 1338C–D, the side from the area (406 × 8 = 3248, + 1 = 3249 = 57², (57 − 1)/2 = 28) ✓.
  *Ne autem lector … praepediatur.* stands as a sentence without a main verb (both); rendered "Lest, moreover, the reader be hindered …".
  *Cui si unitas subducta fuerint* (plural verb, singular subject, both): "If unity has been taken away from it".
- **S24 · 1340A *erunt pedes hypotemisae 17*.** Our scan *hypotenusæ*, with the unkeyed foot note of §3 explaining that its editor replaced
  the manuscript's *hypothemisa* from the margin; the second printing and the TEI *hypotemisae*. Per §0/§3 the English carries the TEI's
  form, *hypotemisa*, in italic. 1340A–B the orthogonius: 8, half 4, 4² = 16, − 1 = 15 base, + 1 = 17 *hypotemisa* ✓; *ducatur ergo
  hujus summae medius per cathecum, et 64 consurgent*: 8 × 8 = 64, but the area of the 8–15–17 triangle is 60. As printed (S22 rule).
- **S25 · 1337A *secundum Julium Frontinum*.** The name as printed; no claim about the source.
- **S26 · missing band anchors.** Our TEI carries no **[1331C]**, **[1334B]** or **[1337C]**. On our plate each of those band letters stands
  beside a figure or the table (1331C beside f98, 1334B beside the foot of table f101, 1337C beside f105), so no word of the text carries it.
  Not a fault; not re-chunked.
- **S27 · Table f101 (1334A), transcription.** Every cell read on BOTH printings: our p672 at 600 dpi (row 1 worn: 2, 5, 6, 7, 8, 10 broken;
  row 10, cells 1–2 worn; row 7, cell 4 blotted, read 28 with the second printing) and the second printing p674, whose table is a 150-dpi
  grayscale insert in the scan (clear for rows 1–10, but its 3 and 5 are hard to tell apart; settled by our copy). **No cell is `[?]`.
  Every printed number equals row × column: the plate prints a correct 10 × 10 multiplication table; no arithmetic oddity.** Labels as our
  plate prints them: right of the rows *Comparatio ad primam* (no point on ours; the second printing *primam.*), *Dupla ad eamdem.*, *Tripla
  ad eamdem.*, *Quadrupla ad eamdem* (no point), *Quincupla ad eamdem* (no point), *Sescupla ad eamdem.* (both printings *Sescupla*, the
  sextuple), *Septupla ad eamdem.*, *Octupla ad eamdem.*, *Noncupla ad eamdem.* (both, for *nonupla*), *Decupla ad eamdem.* (our copy prints
  *Dccupla*, a broken e; the second printing *Decupla*); under the columns, set vertically, *Comparatio ad alteram* and *Secus proximum.*
  both under column 1, then *Dupla.*, *Sesquialtera.*, *Sesquitertia.*, *Sesquiquarta.*, *Sesquiquinta.*, *Sesquisexta.*, *Sesquiseptima.*
  (our copy *Sesquisex tima*, a broken p), *Sesquioctava.*, *Sesquinona.* under columns 2–10. Head *Longitudo.* above. **Printing
  difference:** the second printing also prints *Latitudo.* vertically down the left side of the table; our plate does not, so the HTML
  (which follows our plate, as the trace does) has no *Latitudo*. Both printings set short broken rules above and below many cells (the
  remains of the row rules); not transcribed. The column labels are ratios (the second column is double the first, the third sesquialter
  …), which the table's numbers bear out; the row labels say "double, triple … tenfold to the same [first row]". As printed.

## Figure check, f95–f110 (trace viewed against the plate, our scan)

f95 ✓ · f96 ✓ (caption as §2; the lower right sort unread on ours) · f97 ✓ · f98 ✓ · f99 ✓ · f100 ✓ · f101 (table) trace complete ✓ ·
f102 ✓ · **f103 crop wrong** (the rule is cut: see `data/briefs/7764-PENDING-FIGURES.md`) · f104 ✓ · f105 ✓ · f106 ✓ · f107 ✓ ·
**f108 caption: the right-side numeral read 25** at 600 dpi on our plate (pending) · f109 ✓ · f110 ✓. English captions translate the
words only (*Sūmitas* "Summit", *Longitudo.* "Length.", *Rectum.* "Straight.", *Planum.* "Plane.", *Solidum.* "Solid.", *Area* "Area",
*Basis 14* "Base 14"; *Scamnum* and *Cathetus 26* kept as the names they are); letters, numerals and `?` exactly as the Latin caption.

## Polarity read (my own chunks 0003–0005, pair against pair, after writing)

Read every Latin paragraph against its English for negations and sense reversals. Negations carried: 0003 *non obscuritate deterreatur* (p1),
*sine omnis impedimenti reclamatione* (p10), *non sordido* (p11), *non concurrit*, *non concurrunt*, *circulus non circumferens linea*
(p18); 0004 *nec in nominando appareat* (p2), *ne … fallerentur* (p3), *numerus non est*, *non alii quam digiti*, *nullo erroris nubilo*
(p5), *ne taedio forent praetermissa* (p7); 0005 *absque tectoriis operibus* (p4), *nec non etiam* (p6, rendered positively, "and also"),
*Ne autem lector … praepediatur* (p12), *si latera ignorantur* (p19, "are not known"). All present, none added. Sense checks against the
neighbours: obtuse/blunt angle *perpendicularis extra*, acute *intra* (0003 p14/p15) ✓; *minores a majoribus … subtrahendi* (0004 p7) ✓;
*inaequalia latera* of the scalene and the orthogonius ✓; the arithmetic is logged at S19–S24 (author's or source's numbers, not polarity).
**Result: 0 sites. Chunks read and clean: 0003, 0004, 0005.**

---

# Stint 3 (chunks 0006–0008)

Stint 3 (A8c, Opus, 2026-12-02): chunks 0006–0008 (1340C–1352C) translated and collated word by word at the plate, our scan pp. 675–681
(corners read first: p675 = 1339/1340, p676 = 1341/1342, p677 = 1343/1344, p678 = 1345/1346, p679 = 1347/1348, p680 = 1349/1350, p681 =
1351/1352), every differing site read on the second printing (corners read: p678 = 1341/1342 (both worn), p679 = 1343/1344, p680 = 1345/1346,
p681 = 1347/1348, p682 = 1349/1350, p683 = 1351/1352). Figures f111–f137 checked trace against plate; table f137 transcribed
(`data/plate-figures/7764/f137.html`). §0–§2 and the stint-2 additions kept.

**Apparatus fired in 0006–0008: 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]` · 0 `[nt:]`.** (No foot note in 1340C–1352C on either
printing.)

## Where the work ends

**1352C, confirmed on both printings.** The Latin chunk 0008 ends with *Describatur itaque his litteris, quam diximus figuram unciarum, hoc
modo. [1352C]* and the table (f137); on both printings the table is followed at once, across the right column, by the title *BOETII LIBER DE
GEOMETRIA.* and *Geometrica est disciplina magnitudinis immobilis …*, the next work (7745). Nothing of 7745 is in our chunk.

## Variant table, cols 1340C–1352C (our scan vs TEI = second printing where read)

| col | our scan (p.) | TEI (= second printing, read) | English follows |
|---|---|---|---|
| 1340C ff. | *catheto*, *cathetum* (675 ff.) | *catheco*, *cathecum* | "cathetus" either way (§0) |
| 1340C ff. | *hypotenusæ*, *hypotenusam* (675 ff., throughout) | *hypothemisae*, *hypothemisam* | the TEI's form *hypothemisa* in italic (§0, §3, S24) |
| 1341C | *Aliam insuper hinc vestigia* (676) | *hanc* (2nd p678) | TEI (construes), T4 |
| 1341C | *cautissime* | *cautissima* (2nd p678) | TEI (agrees with *linea*), T4 |
| 1341C | ***iteritatis (sic) linea*** (676: Migne's own *(sic)*) | *iteritatis linea* (2nd p678, no *(sic)*) | the TEI's words; *(sic)* proposed as the orchestrator's call, T5 |
| 1341D | *Nunc vero qua ratione* | *Hunc vero* (2nd p678) | TEI (construes as a prolepsis), T6 |
| 1341D | *id est 50, 25 abstuleris* (676, 400 dpi: the 5 as in *50*) | *23* (2nd p678) | TEI (numeral, §1.6), T7 |
| 1342A head | *Item de eodem rubrica.* | *Idem de eodem rubrica.* (2nd p678) | TEI, T8 |
| 1342A | *ex aliis numerorum quantitatibus* | *et aliis* (2nd p678) | TEI (construes) |
| 1342B | ***basis et catheti*** (676) | *basi et catheci* (2nd p678) | **our scan, patch filed (E11)** |
| 1342C | ***Nunc etiam quod Archytæ*** (676) | *Num etiam quod Architae* (2nd p678) | **our scan, patch filed (E11)**, T10 |
| 1343B | ***non hanc sumptam esse summam*** (677) | *non hanc sumpta est summam* (2nd p679) | **our scan, patch filed (E11)** |
| 1343B/C | *oportere, et quantitatem …*; *in se colligere* | *oportere. Et quantitatem …*; *colligeret* (2nd p679) | TEI (sentences as stamped) |
| 1343C | *si basis 28 mensuretur* (677) | *20* (2nd p679) | TEI (numeral), T12 |
| 1343D | *cujus minori lateris*; *quas … summam* | *minoris*; *summas* | TEI |
| 1344A | *adaucta 23*; *provenient 85*; *areales* (677) | *25*; *84*; *areale* (2nd p679) | TEI (5 × 5 = 25; 7 × 12 = 84) |
| 1344C | *latitudine longitudine multiplicante* | *latitudinem* | TEI (construes) |
| 1345D | *formæ processio* (678) | *professio* (2nd p680, *pro-\|[f]essio*) | TEI |
| 1345D head | *De rhomboide rubrica.* (678) | *De rhombon rubrica.* (2nd p680) | TEI, T15 |
| 1346A | *reseramus* | *reserabimus* | TEI |
| 1346C head | *De diagono adveniendo rubrica.* (678) | *adinveniendo* (2nd p680) | TEI |
| 1346C | *quod angularis* | *quot* | TEI |
| 1347A | *hoc ter ductos in 107* (679) | *hos … 108* (2nd p681) | TEI (3 × 36 = 108) |
| 1348D head | *De hennagono (enneagono) rubrica.* (679) | *De hennagono rubrica.* (2nd p681) | TEI, T19 |
| 1348D | *regulam per se* (679) | TEI *per si*; 2nd p681 *per s[e]* | **patched (digitization)** |
| 1349B | *Hi vero* | *Hii* | TEI |
| 1349B | *decagoni 770 pedibus* (680) | *370* (2nd p682, and the figure) | TEI (§1.6), T21 |
| 1350B head | *De emicyclo rubrica.* (680) | *De hemicyclo rubrica.* (2nd p682) | TEI |
| 1350C | *pedes habens* | *habeas* (2nd p682) | TEI (construes) |
| 1350C | ***et hæc summa*** (680) | *et hoc summa* (2nd p682) | **our scan, patch filed (E11)** |
| 1350D | *in 28,800* | *in 28, 800* | "28,800" (spacing only) |
| 1351B | *790 prodeunt* (681) | *700* (2nd p683) | TEI (1400 × 500), T24 |
| 1351D head | — (our printing sets no head between *edituri.* and *Veteres*) | *De minutiis rubrica.* (2nd p683, at the head of col 1352) | TEI, T26 |
| 1352A | *Veteres igitur geometræ* | *geometricae* (2nd p683) | TEI, T27 |
| 1352A | ***palmo esset minus*** (681) | TEI *esse*; 2nd p683 *esset* | **patched (digitization)** |
| 1352B | *G dobulo* | *obulo* | TEI |

Not variants: worn or broken sorts (*Ascribatnr*, *arcam*, *ʮoc*, *Dk decagono*).

## Glossary additions (stint 3)

| Latin | English | note |
|---|---|---|
| *hypothemisa*; *hypothemisalis* | *hypothemisa*; hypothemisal | as printed in our Latin (stint 2's *hypotemisa* where its Latin had that form) |
| *embadalis*; *arealis*; *jugeralis* | embadal; areal; jugeral | adjectives as 0005's "areal" |
| *embada* (pl.) | *embada* | |
| *tetragonalis*, *tetragonicus* (*latus*) | tetragonal, tetragonic (side) | the square root |
| *normalis* (*tetragonus*); *normaliter* | *normalis*; as *normalis* | stint 2's italic name |
| *heteromeres* | *heteromeres* (italic) | Nicomachus's name |
| *diagonus*; *angularis linea* | diagonal; angular line | |
| *praecisura* | cutting-off | as stint 2 |
| *as* (*assem*) | an *as* | the unit |
| *hemicyclus*; *semidiametrus*; *cyclus* | hemicycle; semidiameter; cycle | §0 |
| *circumductio*; *circuitus*; *circumferentia* | circumduction / circuit; circuit; circumference | |
| *jugerum*, *jugera* | *jugera* (italic) | as 7745 |
| *mons strabus* | a mountain *strabus* | the Latin glosses *id est inaequalis* |
| *epipedae figurae*; *podismationes* | *epipedae* figures; measurings by *podismus* | |
| *mathesis* | the *mathesis* | |
| *uncia*; *digitus* (the measure) | ounce; finger | §0 |
| *stater*/*statera*, *quadrans*, *drachma*, *scrupulus*, *obolus*/*obulus*, *semiobolus*/*semiobulus*, *ceras*, *siliqua*, *punctum*, *minutum*, *momentum* | italic Latin, the nominative, each in the spelling its sentence prints | §0 |
| *minutiae* | fractions | §0 |
| *rhombon* (head) | rhombon | the head's form kept |

## Cruces, chunks 0006–0008 (T-numbered)

- **T1 · 1340C, the orthogonium "by an even number": a broken period.** *… aream complet, per cathecum et basis est hypothemisae pedaturam sine
  ullius reclamatione inquisitus, dicere facillimum et apertum nostrae auctoritatis exemplum dabimus; …* (both printings, our TEI): *est …
  pedaturam … inquisitus* does not construe. Rendered word for word ("through the cathetus and the base is the foot-measure of the
  *hypothemisa* searched out without the protest of anyone, to tell [it], we shall give …"). Arithmetic of 1340C–1341A ✓ (6, 8, 10, area 24;
  3, 4, 5, area 6). Figure f111's area numeral is printed in a script hand (the 4 small and raised), read 24.
- **T2 · 1341A *Huic vero basi vel medietati, vel 4*.** As printed: "To this base, then, or half, or 4". *infra cernitur pictura*: the picture
  (f112) is printed ABOVE this paragraph on both printings (it ends col. 1340); placement as the chunk has it.
- **T3 · 1341B *Huic si assem abstulero*.** *as* "an *as*" (the unit one). 1341A–C arithmetic ✓ (5, 12, 13; area 30).
- **T4 · 1341C *Aliam insuper hanc vestigia gradienti normam … quatenus hanc caute indagantes cautissima … iteritatis linea absque dubio
  perducat*.** TEI = second printing; our scan *hinc*, *cautissime*. Both TEI readings construe (*cautissima* with *linea*); rendered "this
  other rule … to one stepping in the footsteps, so that the most cautious line of *iteritatis* may … lead". *iteritatis* is no word (perhaps
  *veritatis*); carried in italic as printed, no marker (both printings print it; see T5).
- **T5 · 1341C Migne's own *(sic)*.** Our printing (p676) prints *iteritatis (sic) linea*; the second printing and the TEI have no *(sic)*. A
  mark of Migne's own in one printing only: the English follows the TEI's words and does not add it; the patch that would put *(sic)* into the
  Latin and the English is offered in PENDING-TEI-PATCHES as the orchestrator's call. No `[sic:]` of ours (runbook false-positive 5).
- **T6 · 1341D *Hunc vero qua ratione … demonstrare studeamus*.** TEI = second printing *Hunc*, our scan *Nunc*. *Hunc* construes as a
  prolepsis ("let us be eager to demonstrate this: by what reckoning …"); TEI followed.
- **T7 · 1341D *quod, scilicet 7, si copulanti catheco et basi aggreges, 30 efficies, quorum dimidium basis constituit spatium; quindecim autem
  si de aggregatis, id est 50, 23 abstuleris, 8 superesse cathecum … comprobabis*.** Garbled in both printings (the sense wants: 7 + 23 = 30,
  half = 15 the base; 23 − 15 = 8 the cathetus). The TEI and the second printing print *23*, our scan *25* (400 dpi, the 5 as in *50*); TEI
  followed. *50* in both. Rendered word for word: "but fifteen, if from the aggregates, that is 50, you take away 23, you will prove … that 8
  remain over, the cathetus". Also *embalidis* (both, for *embadalis*?): carried in italic as printed ("the quantity *embalidis*").
- **T8 · the three heads 1340B, 1341C, 1342A.** *De eodem rubrica.* "Rubric on the same."; *Item de eodem rubrica.* "Likewise, rubric on the
  same."; *Idem de eodem rubrica.* (TEI = second printing; ours prints *Item* again) "The same, rubric on the same."
- **T9 · 1342C *horum quinta pars differentiam tenet, id est 5*.** 625 − 600 = 25, and the difference of 20 and 15 is 5 = 25 ÷ 5 (also √25):
  "the fifth part of these" as printed. *Quam si rursus duabus junctis summis vel 20, et 15, 40 pernotabo* has no verb of adding: "[I join]"
  supplied.
- **T10 · 1342C *Nunc etiam quod … operae pretium duximus non esse praetermittendum*.** E11 (the TEI's *Num* does not construe in this
  declarative). *operae pretium … non esse praetermittendum*: "we have deemed worth the labour, [so that it is] not to be passed over".
- **T11 · 1342D the inscribed circle's arithmetic.** *juncti enim 12 et 8, … 20 reddunt. Ex quibus si hypothemisam abstulero, hoc est 15,
  diametrum 5*: the numbers are not those of the 8–15–17 triangle the rubric began with (8 + 15 − 17 = 6); both printings. As printed (S22 rule).
  Figure f116: 5 and 12 on ours (the second printing adds 8 and 15).
- **T12 · 1343C *si basis 20 mensuretur pedibus, major hypothemisa 11, minor autem 10*.** TEI and the second printing *20* (10 + 11 = 21
  "overcomes the base by a little" ✓); our scan *28* (400 dpi, clear). TEI followed.
- **T13 · 1343B–C, Archytas's area.** *cathecum per se et per binarium, vel per se et octonarium, duplo se superantes multiplicari oportere*:
  4 × 8 = 32 (*duplo se superantes*, "surpassing themselves by the double"). As printed. *non ut 36, sed 32*: the negation carried.
- **T14 · 1343D *acuti angulus determinatus*; 1344A *Dominationis vero hujus summam minor obtinet praecisura*.** Both obscure, both printings.
  "determined [as] of acute angle"; "the lesser cutting-off obtains the sum of this domination" (*dominationis* perhaps for *divisionis*:
  70 ÷ 14 = 5, the cutting-off). Arithmetic ✓ (169 + 196 − 225 = 140; 25; 169 − 25 = 144; 12; 7 × 12 = 84).
- **T15 · 1344D *attente obstaculo eadem ratio constabit*.** Both printings and the TEI (perhaps *absque obstaculo*); rendered literally,
  "attentively, the same reckoning will stand by the obstacle". 1345D head *De rhombon rubrica.* (TEI = second printing; ours *De rhomboide*):
  the head's form kept, "Rubric on the rhombon."
- **T16 · 1345A–B, the oblong.** *id est 4 8, 32 nascentur*: "4 8" as printed (4 by 8). *quae hae figurarum deformationes pari numero atque
  impari designatae* has no verb: "which these deformations of figures, designated by even number and by odd, [show]".
- **T17 · 1345B–C, the rhombus.** Sides 10, diagonal *bis sena* (twice six), 10² − 6² = 64, side 8 = the cathetus: the figure (f122) prints
  40 on its two left sides (both printings) where the text has ten. As printed.
- **T18 · 1346A *quae videlicet medietate, 7 et 3, si per se multiplicabuntur*; 1346C *id est 15, 45 et 60, terminus exuberat*; 1346C–D the
  diagonal: *sexies 400 … ter 600 … in unum summae redactae 10 restituunt … 10 tetragonale latus … 100*.** The rhomboid (7 × 3 = 21) and
  trapezium (60 ÷ 2 × 30 = 900) as printed. The diagonal's numerals are the printed shorthand for 6400 (= 80²), 3600 (= 60²) and 10[000];
  rendered "six times 400 … three times 600 … 10", nothing expanded. *parallelogrammus 60, orthogonius* as printed.
- **T19 · 1348D head.** Our printing *De hennagono (enneagono) rubrica.* (the parenthesis an editor's gloss of our printing); the second
  printing and the TEI *De hennagono rubrica.* TEI followed; "Rubric on the hennagon."
- **T20 · the polygon numbers (1347A–1349D), as printed in both printings.** Pentagon ✓ (36 × 3 − 6 = 102, ÷ 2 = 51); hexagon ✓ (64 × 4 + 16 =
  272, ÷ 2 = 136); heptagon ✓ (36 × 5 − 18 = 162, ÷ 2 = 81); octagon: *Esto age octogonus 7* (both) while the reckoning uses 8 (64 × 6 − 32 = 352,
  ÷ 2 = 176): "an octagon 7" as printed; 1348C *area hujus octogonii pernotatur* ends without a point (both): no point added; hennagon: *qui
  septies ducti, 109 summam producent* (both; 36 × 7 = 252), then 109 − 30 = 79, and *38 semispedibus* "in 38 half-feet" (79 ÷ 2 = 39½):
  as printed; decagon: 100 × 8 = 800, *medium … 370* (T21).
- **T21 · 1349B *aream hujus decagoni 370 pedibus*.** Our scan *770* (680, clear, as stint 1 saw), the second printing p682 and the TEI *370*,
  and figure f131 *370* on both. TEI followed (§1.6). Neither is half of 800; as printed.
- **T22 · 1350A–C the circle and hemicycle.** Circle ✓ (196 × 11 = 2156, ÷ 14 = 154; 22 × 7 = 154). Hemicycle: *in 392 pervenitur, et haec
  summa in decies 4211 producit, … quarta decima parte, id est 312* (both printings print *4211* and *312*; 28 × 14 = 392, 392 × 11 = 4312,
  ÷ 14 = 308): "produces in ten times 4211", as printed. *ut propter apparet* "as appears close by".
- **T23 · 1350D–1351A the first mountain.** (300 + 1000) = 1300, half 650 × 800 = 520,000, printed *520 pedes*; ÷ 28,800 = 18, remainder
  1,600 ✓ as *millenis et sexcentis*. As printed. *Quod tali cum ratione ordiendum jungantur, etenim pedis et cacuminis duo illi circuitus*:
  word order kept ("let them be joined, for, those two circuits …").
- **T24 · 1351A–B the second mountain.** *Si autem mons … fuerit.* is a protasis without apodosis, closed by a point (both): rendered so.
  *700 prodeunt* (TEI and the second printing; ours *790*): 1400 × 500 = 700,000; TEI followed. *24 efficies, non plus quam ducentis pedibus
  residuis*: 700,000 − 24 × 28,800 = 8,800, not 200; as printed.
- **T25 · 1351C–D the unequal mountain.** *Mons autem strabus, id est inaequalis*: *strabus* kept in italic, its gloss rendered. *in levi
  lateris … suspectu* "in the upward look of the left side" (*levi* = *laevi*). 800 × 800 printed *640* (= 640,000). *Ex peditura* (both,
  for *pedatura*) "from the foot-measure".
- **T26 · *De minutiis rubrica.*** The head is printed only in the second printing (p683, at the head of col 1352, above *Veteres*); our printing
  runs on without it. Our TEI has it; the English keeps it ("Rubric on fractions.").
- **T27 · 1352A *Veteres igitur geometricae, indagatores subtilissimi, … dispartiere. Cujus vero agros … dispersissent …*.** TEI = second
  printing *geometricae* (our scan *geometrae*): construed as a genitive with *Veteres*, "The ancients of geometry". *Cujus vero* opens a
  *cum*-clause without *cum*: "Of which, then, when they had distributed …". *in 10 punctum, in 11 minutum, in 12 momentum*: numerals as
  printed. The names: *ceratem* (acc.) → *ceras*; *staterem* → *stater*; 1352B *C staterae* → *statera*; *G obulo, H semiobulo* keep the *-ulus*
  spelling of their sentence.
- **T28 · the table f137 (1352C), transcription** (`data/plate-figures/7764/f137.html`). **Witnesses.** Our scan p681 carries the table as a
  separate 150-ppi grayscale insert (`pdfimages`: 316 × 464, jpx), extracted at native size and read at 3×–10×: every cell legible. The second
  printing p683 has no insert (one 1-bit JBIG2 page image at 600 ppi); its letters are clear, but its marks are heavy blobs in row 5. **So here
  OUR copy is the clearer witness**, the reverse of what was expected. Every cell was read on ours and compared on the second printing (rows
  1–12, letter and mark: rows 4–8 at native 600 ppi, zoomed; rows 1–3 and 9–12 on the native whole-table view): the letters agree cell for cell; the marks agree wherever the second printing is legible (rows 1–4, 6–12). **No
  cell is `[?]`.**
  **What is printed.** Each row runs the twelve letters A B C D E F G H I K L M in cyclic order, shifted one place to the right per row (row 1
  A…M; row 2 M A…L; … row 12 B C … M A). A value mark stands under the letter from the cell where the cycle reaches A to the row's end (none
  before A): row 1 *i* · row 2 *x* · row 3 *c* · row 4 *i* · row 5 a roman capital **X with a short bar above it and a dot above the bar**,
  transcribed X̄̇ (X + U+0304 + U+0307) · row 6 *c* · row 7 *xc* · row 8 *cc* · row 9 *mc* · row 10 *xc* · row 11 *cc* · row 12 no marks,
  except that its first cell prints **A under B**. Several *cc*/*xc* are set with a space (*c c*, *x c*); spacing is not transcribed. **Overbars
  and dots:** apart from row 5, NO mark carries a bar or a dot on either printing (rows 4 and 6, where an overbar would be expected for
  1,000 and 100,000, print a plain *i* and a plain *c* on both). Recorded, not supplied.
  **The row-5 cell under F (column K), settled:** on our copy it prints, under the same bar-and-dot, a small roman capital **A** (crossbar and
  serifs clear at 10×) where every other marked cell of the row prints X; transcribed Ā̇. On the second printing that cell is a solid blob
  with a dot above, not resolvable between A and X (600 ppi, 1-bit). So: A on our printing, indeterminate on the second; transcribed as our
  plate prints it, not normalized. The trace f137.svg (of our insert) agrees.
  **Printing difference:** none in the letters; the second printing's row-5 marks look like a smaller italic *x* with a dot, as far as the blobs
  allow; our plate's roman X̄̇ is transcribed.

## Figure check, f111–f137 (trace viewed against the plate, our scan)

f111 ✓ · **f112 crop clips the foot of the 4 (pending)** · f113 ✓ · f114 ✓ · f115 ✓ · f116 ✓ · **f117 caption: the sideways numerals are 13 and
12, not 9 and 4 (pending)** · **f118 crop cuts the base, its corners and the 18; caption's 11 is 14 on both printings (pending)** · f119 ✓ ·
f120 ✓ · f121 ✓ · f122 ✓ (upper-left numeral 40 on both printings) · f123 ✓ · f124 ✓ · f125 ✓ · f126 ✓ (the gable's apex is worn on the
plate itself, not cut) · f127 ✓ · f128 ✓ · f129 ✓ · f130 ✓ · f131 ✓ · f132 ✓ · f133 ✓ · f134 ✓ · f135 ✓ · f136 ✓ · f137 (table) trace
complete ✓. The English captions are numerals only (no Latin word inside any figure in this range) and mirror the Latin captions exactly,
including the f117 and f118 captions the pending items would change; f137's caption is empty in both. ⚑ §2's descriptions of f117 and f118
are swapped (f117 is the oxygonius, f118 the amblygonius); noted in PENDING-FIGURES.

## Polarity read (my own chunks 0006–0008, pair against pair, after writing)

Read every Latin paragraph against its English for negations and sense reversals. Negations carried: 0006 *sine ullius reclamatione* (p1),
*Ne … fallat* and *non piget* (p6), *non plus quam 25* (p7), *nullo errore* (p12), *non esse praetermittendum* and *ne … refutet* (p16),
*minime … lababit* (p18), *non hanc … sed minorem* and *non ut 36, sed 32* (p19); 0007 *non segni* and *si ignoratur* "is not known" (p2),
*non ignora* (p3), *non aequilaterum* (p9), *non angulos aequos nec rectos* (p13), *nec … neque* (p15), *non incongruum* (p17), *ne ignoretur*
(p19), *non amplius quam 352* (p28), *nullius erroris* (p35, "no error"); 0008 *si … ignoretur* (p3), *non plus quam ducentis* (p7), *renueret*,
*non habentes*, *non videbantur*, *nolentes* (p13). All present, none added. Sense checks: greater/lesser *hypothemisa* (0006 p18–p19,
0007 p2) ✓; *minor praecisura* (0007 p3) ✓; *esset minus … majus* (0008 p13, less than a palm, greater than a finger) ✓; the arithmetic is
logged at T1–T24 (printed numbers, not polarity). **Result: 0 sites. Chunks read and clean: 0006, 0007, 0008.**

**Cruces this stint: 28 (T1–T28).**

## Orchestrator: held fixes applied (2026-12-02, after stint 3)
- **TEI patches:** all 13 in `data/briefs/7764-PENDING-TEI-PATCHES.md` (stint 2: 1331C, 1332D, 1333C, 1335A, 1335C, 1336C, 1339C; stint 3: 1342B, 1342C,
  1343B, 1348D, 1350C, 1352A) plus **1317B *dexterior* → *exterior*** (C12), now 24 in `data/tei-patches/7764.json`. **1333C** (*in numerorum*) taken: a
  line-break fusion, our plate sets *in-|numerorum*. **1317B** is the orchestrator's call under E11 read for SENSE: *dexterior* is grammatical but makes
  the proposition (Euclid I.16) false, and Boethius's own 1319D says *exterior angulus*; the English now reads "the exterior angle" (was "the more
  right-hand angle"). **1341C *iteritatis (sic)*** NOT patched: both printings print the non-word, only ours adds Migne's *(sic)*; crux T5 records it.
- Re-chunked + `mark-sentences --force`: exactly the patched words and three captions changed; all 557 sentence ids identical; `words:` of 0004 1084 → 1085
  (mirrored in the English).
- **Figures** (`data/briefs/7764-PENDING-FIGURES.md`): f103 and f112 re-cropped and re-traced; **f118** re-cropped (base and 18 now in) and caption 11 → **14**;
  **f117** caption 9, 4 → **13, 12** (both printings); **f108** caption `?` → **25**; the f117/f118 descriptions in the tsv swapped back; f137 note replaced.
  The §2 inventory above still carries stint 1's f108/f117/f118 values; this entry supersedes them.

## Blind polarity read (Opus, 2026-12-02): 9 chunks, 1 site (source, already S3), 0 ours; ≈330 numerals compared, no mismatch
- The one site is 1330C *in aequalibus* for *inaequalibus* (S3): a word division both printings share, rendered "unequal" as the sequel settles it.
- **1320A *alterius lateribus*** (0001 p82): the Latin reading is logged at C14; the English renders "alternate sides", reading *alterius* as the
  printing's slip for *alternis* (the neighbouring *alternis lineis* and the parallelograms require it). Recorded here as a rendering choice.
