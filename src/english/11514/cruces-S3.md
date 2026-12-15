# Cruces: 11514 *Sequentiae*, stint S3, chunks 0009–0013 (proses XIX–XXVIII, cols 1481B–1512A)

**Plate copies.**
- **u0** `raw/scans/pl196/w-u0196/patrologiaecursu0196mign.pdf`: pdf p = cur + 2.
- **cur** `w-cur196mign` and **ours** `patrologiaecurs104unkngoog`: pdf p = (odd col + 41)/2.
- **s262** `w-s262`: the corrected printing and the TEI's copy-text. It is read only to class a divergence, never as a witness to a plate letter.

**s262 calibration** (corners read on every page used):
- pp 834–839 = cur + 73 (835 = 1483/84, 838 = 1489/90, 839 = 1491/92).
- From 1493 on, the offset is cur + 75 (two extra leaves, 840–841, before it): 842 = 1493/94, 844 = 1497/98, 845 = 1499/1500, 846 = 1501/02, 847 = 1503/04, 848 = 1505/06, 849 = 1507/08, 850 = 1509/10, 851 = 1511/12.

**Plate reading.**
- Every page 761–776 was read at 300 dpi on u0, verse, introductions and notes, with the corners read first.
- Second copy:
  - cur for 761–765 (full); ours for 766 and 767 (full page).
  - cur page heads for 768–776: the first lines agree with u0 on every page.
  - The numeral at XXVI 55 was checked on u0 and cur at 1.0 zoom.
- The page-by-page record is in `data/briefs/11514-PLATE-READS-S3.json`.

**Conventions used throughout (as S2):**
- The `[nt:]` opens with the lemma as the English verse row (LS9), with no key.
- Clichtove's locators are carried as printed, e.g. `(*Judic.* IV)`, `(*Mala.* XXXII)` (Pattern 4). A locator wrong on the plate is kept as printed and cruxed below.
- « » are carried 1:1 with the Latin twin (Pattern 6), including his unbalanced ones (XX:30 closes with «; XXIII:42, XXIV:31, XXIV:42, XXIV:53, XXIV:59, XXV:15, XXVII:41 and XXVIII:11 leave a quotation open; XX:82 the same).
- Latin verse quoted by Clichtove (Virgil, Ovid, Martial) is kept in italic Latin, **unglossed** (blind fix F2, 2026-12-15: the stint's English glosses were ours and are removed, LS6 spirit; Clichtove glosses none of them). Variant readings of Adam's own lines that he cites keep their gloss (see BLIND FIXES). The hymn *Crux fidelis* (XX:71) is translated, kept in italics with its slashes.
- A plate misprint inside a note that s262 corrects is translated as s262 reads (class 1 by analogy), crux only. Where Latin forms are cited as words, they are also given as s262 prints them (XXI:63 *hic et hæc*, XXII:1 *dominos*, XXIV:15 *surgat*).
- ⚑ **No marker is nested inside an `[nt:]`.** See "Markers owed inside [nt:]" under NOTES.

## VERSE

### XIX (chunk 0009)
- **XIX 21** ⚑ **plate *Nec virorum nocuit* (u0 p761, cur); s262 *virorem* (p834).**
  - Prep patched the TEI to the plate (*virorum*). Under R2 it is a plate-only misprint:
    - *virorum* ("of men") gives *nocuit* no object;
    - Clichtove's own XIX:19 note says *nocuit* here takes an ACCUSATIVE, which is *virorem*.
  - So the TEI's *virorem* stands: the prep patch was **reverted** at integration. The English renders *virorem*: "Nor harmed its greenness"; the Latin twin reads *virorem*.
- **XIX 36** plate *Germinaus*, s262 *Germinans*: class 1. TEI (*Germinans*) stands and is rendered "sprouts". Crux only.
- **XIX 44** plate *Cujus nomen tristia,* (no comma after *nomen*; u0 and cur). s262 and TEI read *nomen, tristia,*.
  - Class 3 (plate clean, construes): patch row B2.
  - The English has no point inside the row either way ("Whose name conquers sorrows,").
- **XIX 44–48**: *vincunt* (47) is the verb of all four rows. It is supplied in 44–46 ("conquer") as grammar requires (LS4), not as a gloss.
- **XIX 62** plate *Nec si spernas*, s262 *Nec sic*: class 1. TEI stands: "Nor so spurn sinners".
- **XIX 41–43** *Sic eidem, aliorum / Assignatur electorum / Nominum sublimitas*: "sublimity" comes up two rows and "is assigned" goes down one. Stanza kept.
- **XIX 58–60**: *junge* (59) "join" is kept at its row; *Tuorum collegio* reads "To the company of thine own".
- **Points:**
  - **XIX 20** (*exardebat.*), **32** (*rorem.*), **55** (*infernorum.*) and **57** (*fideli.*): the plate's full stops are weighted as commas, because the sentence runs on into the next row (LS5 weighting).
  - **XIX 24** colon → comma; **XIX 56** colon → comma.
  - No point added.

### XX (chunk 0009)
- **XX 5** plate *Hostem rerum*, s262 *ferum*: class 1. TEI *ferum* rendered "fierce enemy".
- **XX 31** ⚑ **plate *Non sunt nova sacramento*; s262 *sacrament[a]*** (p836, 600 dpi: final letter damaged, not *o*).
  - Prep patched the TEI to *sacramento*.
  - With *sacramento*, *sunt nova* has no subject, so it is a plate-only misprint: the prep patch was **reverted** at integration to *sacramenta*.
  - English "The sacraments are not new".
- **XX 47** plate *lecytus*, s262 *lecythus*.
  - *lecytus* is an attested spelling, and Clichtove's own XX:43 note prints *lecytho* (both printings).
  - The plate is clean and construes: class 3, patch TEI → plate (row B3). English "cruse".
- **XX 70** plate *Mundi vera salus, vale,* (comma; u0 and cur). s262 and TEI read *vale.*.
  - Class 3, patch row B4.
  - English "True salvation of the world, hail," follows the plate.
- **XX 83** plate *Eac*, s262 *Fac*: class 1. TEI rendered "Make".
- **XX 4** (*Nam in cruce triumphamus*): carried. Clichtove's XX:4 note argues for its presence.
- **XX 69–71**: "We who exult in the cross's / Special glory": *speciali gloria* is the ablative with *exsultamus*.
- **XX 75–77** *Dulce lignum dulci dignum / Credimus melodia*: "The sweet wood we believe worthy / Of sweet melody". *credimus* comes up one row.
- **XX 112–113**: *Spem salutis est adepta / Pauper muliercula*. "The poor little woman obtained / The hope of salvation": the subject and object exchange rows (one row each, inside the stanza).
- **Points:**
  - **XX 102**, **120** and **126**: full stops are weighted as semicolons.
  - **XX 89** full stop → comma (the relative *Agni sine macula* continues).
  - **XX 138** follows the plate's comma (row B4).

### XXI (chunk 0010)
- **XXI 28** plate *Detur haeres*, s262 *Datur*: class 1. TEI rendered "An heir is given".
- **XXI 49** plate *sivestre*, s262 *silvestre*: class 1. "wild honey".
- **XXI 65** plate *triomphale*, s262 *triumphale*: class 1. "triumphal".
- **XXI 29–31** *Datur haeres, id figura / Quod infecunda / Diu, parens, res profunda*: rendered row for row, with only the plate's points: "An heir is given, this a figure / That barren / Long, the parent: a deep matter."
  - The colon is the plate's comma, weighted (LS5).
  - Sense: the barren parent's bearing late is a figure, a deep matter.
- **XXI 37** *Clauso clausus hic applaudit*: "The enclosed one here applauds the enclosed" (John in the womb, Christ in the womb).
- **XXI 58–63** *Martyr Dei, licet rei / Simus, nec idonei. / Tuae laudi, / Te laudantes …, / Nos exaudi*: "Martyr of God, though guilty / We be, and not fit / For thy praise, / Us praising thee …, / Hear."
  - The plate's stop after *idonei* is weighted to none, because *Tuae laudi* depends on *idonei*.
  - *Nos* is carried by "Us" at row 61. It moves two rows up, inside the stanza.
- **XXI 70–71** *Per te frui Christus sui / Det nobis praesentia*: "Through thee to enjoy his own / Presence may Christ grant us." *Christus* goes down one row.

### XXII (chunk 0010)
- **XXII 6** plate *petri*, s262 *Petri*: class 1. No English effect.
- **XXII 16** plate *Figit rete*, s262 *Fugit*: class 1. "He flees the net".
- **XXII 13** *dices*: "wilt thou say" (singular, as printed).
- **XXII 53** *Hic a petra Petrus dictus*: "This one named Peter from the rock".
  - The note's whole argument is the direction of naming, so the word order keeps *a petra* with "named".
- **XXII 59–60**: *ultio* (60) is carried at row 59 ("Whom divine vengeance worthily strikes, / And condemns."), one row up.
- **XXII 28** *Thabitae*: "Tabitha", the Vulgate form (Act 9:36). The plate prints *Thabita* in verse and note. See TERMS.

### XXIII (chunk 0011)
- **XXIII 84–85** ⚑ RULING T6-1: **the plate exchanges the nouns** (*Vincla nostrae potestatis / Solvat vestrae pravitatis*; u0 p769, cur).
  - **s262 p844 prints *nostrae pravitatis / vestrae potestatis* = TEI.**
  - Class 1: TEI stands, crux only, no patch, no marker.
  - English "The bonds of our depravity / Let your might's / Efficacious sentence loose."
- **XXIII 6–8** *Imo tota jucundetur: / Et jucundis occupetur / Laudibus Ecclesia*: "Church" comes up two rows to row 6 (LS1 limit). Rows 7–8 read "And be occupied with glad / Praises."
- **XXIII 10 (row 12)** *Iidem, saga qui cortinae*: "The same, hangings who are curtains:".
- **XXIII 55–57**: "nothing of discipline" keeps *nihil* at row 57.
- **XXIII 60–62** *Vitae remediis / Obstant phrenetici, / Fatui, doctrinae*: "The remedies of life / The frenzied resist, / The fools, those of doctrine."
  - The ellipsis (*fatui [obstant remediis] doctrinae*) is carried, not filled.
- **XXIII 69** *Nero fremit sceleratus*: "The wicked Nero rages:". The plate has no comma, so the adjective is made attributive rather than given a comma.
- **XXIII 78** *Fert inversus poenam crucis*: "Bears inverted the pain of the cross," (no points added; *poena* "pain", glossary).

### XXIV (chunk 0011)
- **XXIV 5–7**: *Accusatus non negavit / Sed pulsatus resultavit*: "Accused he did not deny / But struck he resounded". No commas, because the plate has none.
- **XXIV 13** *Tandem sonum dat sonorum*: "At length gives a sonorous sound".
- **XXIV 28** *Hos in Christo coacervat*: no point on the plate, none in the English ("These in Christ he heaps up / His fight Christ keeps").
- **XXIV 31–33** *Nescit sancti nox obscurum: / Ut in poenis quid impurum / Fide tractet dubia*: "The night of the saint knows no darkness, / Such that in pains anything impure / He should handle with doubtful faith." (blind fix F2: the *ut*-clause is the consecutive under *nescit*; the earlier "So that" after a colon read as an affirmed result. The plate's colon is weighted as a comma, LS5. Clichtove's source, *Mea nox obscurum non habet*, confirms the negative. Negations 1 = 1.)
- **XXIV 57** *Velut testem solidatum*: *testem* is *testis*, "witness" (the martyr), not *testa*: "Like a witness made solid".
- **XXIV 71** *Parum sapis*: "Little dost thou savour". This keeps the *sapis / sinapis* sense of taste, but the pun is not manufactured (LS4).
- **XXIV 79** *laute nimis*: "exceedingly splendid".

### XXV (chunk 0012)
- **XXV 25** ⚑ RULING T6-2: **plate *Tu convallis,* (no *humilis*; u0 p772, cur).**
  - **s262 p847 prints *Tu convallis humilis,* = TEI.**
  - Class 1: TEI stands, crux only. "Thou lowly valley,".
- **XXV 11–13** *Nos spinetum, nos peccati / Spina sumus cruentati*: "We the thicket, we by sin's / Thorn are bloodied,".
- **XXV 40–42** *Ebur candens castitatis. / Aureum fulvum, charitatis / Praesignant mysteria*: the plate's points kept: "The gleaming ivory of chastity. / The tawny gold, of charity / Presignify the mysteries."
- **XXV 59–61**: *Verbi tamen incarnati / Speciale majestati*: "Yet of the Word incarnate / For the majesty a special".
- **XXV 79–80** *Et nos tuae claritatis / Configura gloriae*: "And us to the glory / Of thy brightness conform". *gloriae* comes up one row.
- **XXV 81** "Amen." stands as its own row ⟦p82⟧ with no ⟦s2⟧, as the Latin twin has it.

### XXVI (chunk 0012)
- **XXVI 15–16**: *Nec fallere, nec laedere, / Nec laesis potest parcere*: "Neither can he deceive, nor harm, / Nor spare the harmed." Three negations kept. The infinitives hang on *potest* in their own stanza, not on *permisit* in the stanza before (blind fix F2; "can" moves up one row; the XXVI:16 lemma is the row, "Nor spare the harmed").
- **XXVI 50** *Astiagen*: "Astyages" (see TERMS).
- **XXVI 51–52** *Athletam jam emeritum / Poscentes ad interitum*: "The athlete now discharged / Demanding for his death."
- **Numeral:** XXVI 55 (*Sic triumphavit*) reads **35** on u0 and cur (1.0 zoom: a round-topped 3 against the flat 5 of "50" two rows up). It is a numeral misprint with no text effect. s262 is unsettled at 300 dpi.

### XXVII (chunk 0013)
- **XXVII 25–26** *Quam mens humana capere / Nec lingua valet promere*: "Which neither the human mind can grasp / Nor the tongue avails to utter,".
  - "neither" is the correlative of the one *nec* (one negation, as the Latin). "can" is supplied.
- **XXVII 60** *Det nobis mater gratia*: "May mother grace grant us": *mater* in apposition to *gratia*.

### XXVIII (chunk 0013)
- **XXVIII 23** plate *trangressores* (u0, ours, cur), s262 *transgressores* (p851): class 1. TEI stands: "transgressors".
- **XXVIII 11** *Nulli martyr hic secundus*: "This martyr second to none". Clichtove's note defends exactly this reading against *Nullus martyr huic secundus*.
- **XXVIII 19–21** *Non arundo levitatis / Sed columna veritatis / Nulla palpat crimina*: "He strokes no crimes". *palpo* = stroke, gloss over (as Clichtove's note: *molliter dissimulasse*).
- **XXVIII 43–45** *Crux praesignat sublimari / Christum; sed hunc minorari / Capitis abscisio*: "The cross presignifies that exalted / Is Christ; but that this one is diminished / The cutting off of the head."

**Line-end points added (LS5): none.** No full stop was added at any line end in 0009–0013. Where the English shows a point the Latin row has, it is the plate's point, at most reweighted. Commas that a first draft had added at line ends and inside rows (vocatives and appositions, about 35 sites) were taken out again so that no point stands where the plate has none.

## INTRODUCTIONS

- **XXI intro** plate *Haec prosa … persimilis et* (u0 p765), s262 *est* (p838): class 1. TEI *est* rendered "is very like".
- **XXI intro** *Congaudentes exsultemus, vocali concordia*: the incipit is kept in italic Latin, as Clichtove cites it.
  - This applies to all incipits: XX *Lauda, Sion, salvatorem*, XXII *Praecursoris et Baptistae*, XXIV *Gaude, Roma, caput mundi*, XXV *Prunis datum admiremur*, XXVII *Laudemus omnes inclyta …* and *Supernae matris gaudia …*, XXVIII *Praecursoris et Baptistae*.
- **XXIII intro** *evariatio*: "variation"; *haud magno impendio*: "without great outlay".
- **XXIV intro** the Prudentius quotation (« Antiqua fanorum parens … barbarum. ») is translated inside the guillemets. FONTES.
- **XXVI intro** ⚑ RULING T6-2: plate *in finati desinentia* (u0 p773, cur); **s262 p848 *finali* = TEI**. Class 1, crux only: "in the final ending".
- **XXVI intro**: *Auctor ejus …* is printed as a new paragraph (⟦p85⟧), kept.
- **XXVII intro** ⚑ RULING T7-2: plate *Ecelesiæ doctorum* (u0 p774, ours; the first *Ecclesiae* of the paragraph is clean); **s262 p849 *Ecclesiæ* = TEI**. Class 1, crux only.
- **XXVII intro** *in prima clausula decimi noni versus*: "in the first clause of the nineteenth verse". Clichtove's *versus* is the stanza: the 19th stanza is *Qua praefulget Augustinus / In summi regis curia*, which confirms the *versus* = stanza rendering (TERMS).

## NOTES

**Notes per chunk** (each `[cl:]` translated in full as an `[nt:]` at its position):
- 0009: 21
- 0010: 13
- 0011: 17
- 0012: 11
- 0013: 9

### Plate misprints in the notes that s262 corrects (translated as s262; crux only)

| note | plate (u0) | s262 | English |
|---|---|---|---|
| XIX:15 | *nomeu* | *nomen* | "name" |
| XX:37 | *agui*, *irrationem* | *agni*, *irrorationem* | "lamb", "sprinkling" |
| XX:52 | *pariem* | *partem* | "part" |
| XX:71 | *gemine*, *referende*, *deceptam* | *germine*, *referendo*, *decerptam* | "bud", "referring", "plucked" |
| XX:82 | *Nox Diei* | *Vox* | "The voice of the Day" |
| XXI:54 | *penultinam* ×2, *auctor penultinam* | *penultimam* | "penultimate" |
| XXI:63 | *hic ei hæc*, *subtantivum* | *hic et hæc*, *substantivum* | given as s262 |
| XXII:1 | *dommos* | *dominos* | Virgil cited as *dominos* |
| XXII:1 | *Ergo sum pastor bonus* | ***Ego** sum* | "I am the good shepherd" |
| XXII:1 | *(Joan. XI)* | *(Joan. XXI)* | locator kept as printed, *XI* |
| XXIII:10 | lemma *Itidem saga* (T6-3) | *Iidem saga* | lemma as the verse row, "The same, hangings who are curtains" |
| XXIII:58-59 | *superstionum* | *superstitionum* | "superstitions" |
| XXIV:9 | lemma *dictilibus* | *ductilibus* | "ductile" |
| XXIV:15 | *surat*, *tertia declinationis*, *abblativum*, *ujus*, *id tormentorum acerbitate* | *surgat*, *tertiæ*, *ablativum*, *hujus*, *in tormentorum* (p845, read by F2) | as s262 ("set in the bitterness of torments") |
| XXIV:31 | *Nemo ascendit lucernam* | *accendit* | "No man lights a lamp" |
| XXIV:42 | *Beatii Pauli* | *Beati* | "blessed Paul" |
| XXIV:53 | *ei invenit*, *holaucausti* | *et invenit*, *holocausti* | "and found", "holocaust" |
| XXV:58-59 | *Pater meus diliget cum* | *eum* | "will love him" |
| XXVI:11 | *iste sanctos* | *sanctus* | "this saint" |
| XXVI:25 | *victute*, *iberatus* (RULING T6-4) | *virtute*, *liberatus* (p848) | "power", "freed" |
| XXVII:15 | *iilam* | *illam* (p849) | "it" |
| XXVIII:11 | *facta est* (RULING T7-4) | ***falsa est*** (p850) | "false". s262 corrects, so no `[cj:]`, crux only |
| XXVIII:22 | *Id est Evangelio* | *Id ex Evangelio* | "This is established from the Gospel" |
| XXVIII:22 | *(cap. II)* | *(cap. III)* | locator kept as printed |
| XXVIII:34 | *Salominis*, *humano* | *Salomonis*, (*humana*) | "Solomon", "human" |
| XXVIII:43 | *assseruerit*, *ambulentem* | *asseruerit*, *ambulantem* | "asserted", "walking" |
| XXVIII:43 | *Christus qui propheta esse putabant* | *putabatur* | "who was thought to be a prophet" |

### Plate omissions in the notes (translated AS PRINTED where they construe; crux names s262)
- **XX:60** plate *Quomodo persequebantur unus mille, et duo fugarent millia*; s262 *persequebatur … duo fugarent decem millia*. Translated as printed, "two put thousands to flight" (the plate construes). VULGATE.
- **XXVIII:43** (Gregory) plate *Hoc in re quærendum est, in quo minutus est Joannes*; s262 *… quærendum est, in quo crevit Christus, in quo minutus est Joannes* (p851). The plate construes; translated as printed. FONTES.
- **XXV:37** plate *in quo ipse regum sedere … dignatus est*; s262 *ipse **rex** regum* (p847).
  - *regum* alone gives *ipse* no predicate and does not construe, so it is translated as s262: "he himself, the King of kings, deigned to sit". Crux only.
  - The distinction from XX:60 is construability.

### Misprints carried in BOTH printings (all four copies) inside notes
- **XX:4** *interminali* (s262 the same): "terminal" (for *in terminali*). Word-division; no marker.
- **XX:82** *super angelos excelsos* (s262 the same; Vulgate *angulos*): a `[var: Vulg. *angulos*, "corners"]` is OWED (below).
- **XXI:27** *(Mala. XXXII)* (both printings): a locator error (Malachi has 4 chapters: Mal 3:1). Kept as printed.
- **XXV:8** ⚑ *Area virga primae matris Evae, florens rosa processit Maria* (u0, cur; **s262 p846 the same**).
  - *Area* is a real word ("threshing-floor", "open space") and does not fit. The incipit is the sequence *Aurea virga primae matris Evae*: Henry of Marsiac, PL 204 (TEI 11664) col 0341C quotes it as *aurea virga primae matris Evae florens rosa processit*.
  - The gloss gives "the golden rod"; the Latin incipit is carried as printed.
  - A `[cj: *Area*; read *Aurea*, "golden"]` is OWED (below).
- **XXVI:29** *in trigesimo octava versu* and *idolololatris* (s262 the same, p848). Rendered "thirty-eighth", "idolaters". No marker: gender slip and dittography in a note, no misleading reading.
- **XXVII:41** *candida, quoque virgineæ puritatis candor sit index* (s262 the same): *quoque* read as *quo* + enclitic, "so that its whiteness may be the sign". No marker.
- **XXVIII:43** *tanquam accommodari ad sensum evangelicum* (s262 too, as far as read). Rendered "as more fitted"; the comparative is implied by *aptiori*.

### Markers owed inside `[nt:]` (HELD: nesting is not supported by the pipeline)
⚑ For the coordinator. `scripts/build-work-page.mjs` `labelClTwins` and the renderer both match `\[(n|nt|…): ([^\]]*)\]`. A `[var:]`/`[sic:]`/`[cj:]` inside an `[nt:]` closes the note at the inner `]`, and the rest of the note leaks into the verse as raw text. `verify-english.mjs` uses the same regex and does **not** catch it, because the note count still pairs.

S1 (0000) and S2 (0004–0006) have nested markers (`[var: Vulg. …]`, `[sic: *Apocalysi*]`, `[cj: *pœnitentia*; …]`, `[sic: *insinuatus*]`, `[sic: *quali*]`), which will render broken. I did not nest. The markers my notes owe, for a decision on form (e.g. a builder fix, or moving the marker after the `[nt:]`):

| chunk | note | marker owed | evidence |
|---|---|---|---|
| 0009 | XX:82 | `[var: Vulg. *angulos*, "corners"]` at "lofty angels" | Soph 1:16 *super angulos excelsos*. *angelos* in u0 (p765), cur and s262 (p838): Migne's text, sense changes, and the column was read. |
| 0011 | XXIV:42 | `[var: Vulg. *mundo, et angelis, et hominibus*, "to the world, and to angels, and to men"]` at "to angels, to God and to men" | 1Cor 4:9. Clichtove's *Deo* for *mundo* changes the sense. Read at u0 p770. |
| 0012 | XXV:8 | `[cj: *Area*; read *Aurea*, "golden"]` at the incipit | Real word that misleads, in both printings (R5). |

## MISPRINTS

The 18 MISPRINTS.tsv rows of the range, each with its s262 reading, class and action:

| prose | line | plate | s262 (page) | class | action |
|---|---|---|---|---|---|
| XIX | 36 | *Germinaus* | *Germinans* (835) | 1 | TEI stands; crux |
| XIX | 62 | *Nec si* | *Nec sic* (835) | 1 | TEI stands; crux |
| XX | 5 | *rerum* | *ferum* (836) | 1 | TEI stands; crux |
| XX | 47 | *lecytus* | *lecythus* (837) | 3 | patch TEI → plate (B3); crux names s262 |
| XX | 83 | *Eac* | *Fac* (838) | 1 | TEI stands; crux |
| XXI | intro | *et* | *est* (838) | 1 | TEI stands; crux |
| XXI | 28 | *Detur* | *Datur* (838) | 1 | TEI stands; crux |
| XXI | 49 | *sivestre* | *silvestre* (839) | 1 | TEI stands; crux |
| XXI | 65 | *triomphale* | *triumphale* (839) | 1 | TEI stands; crux |
| XXII | 6 | *petri* | *Petri* (839) | 1 | TEI stands; crux |
| XXII | 16 | *Figit* | *Fugit* (839) | 1 | TEI stands; crux |
| XXIII | 84–85 | nouns exchanged | = TEI (844) | 1 | TEI stands; crux (RULING T6-1) |
| XXV | 25 | *humilis* omitted | *Tu convallis humilis,* (847) | 1 | TEI stands; crux (RULING T6-2) |
| XXVI | intro | *finati* | *finali* (848) | 1 | TEI stands; crux (RULING T6-2) |
| XXVII | intro | *Ecelesiæ* | *Ecclesiæ* (849) | 1 | TEI stands; crux (RULING T7-2) |
| XXVIII | 23 | *trangressores* | *transgressores* (851) | 1 | TEI stands; crux (RULING T7-2) |
| XXVI | note 25 | *victute*; *iberatus* | *virtute*; *liberatus* (848) | 1 (note) | rendered as s262; crux (RULING T6-4) |
| XXVIII | note 11 | *facta* | *falsa* (850) | 1 (note) | rendered "false"; **no `[cj:]`** (RULING T7-4: s262 corrects) |

**New, not in MISPRINTS.tsv** (found at this read). Prep patches made without s262, now classed by it:
- **XIX 21** *virorum* (plate) / *virorem* (s262) → class 1: prep patch **reverted** at integration.
- **XX 31** *sacramento* (plate) / *sacrament[a]* (s262) → class 1: prep patch **reverted** at integration.
- **XIX 44** punctuation, plate *nomen tristia,* vs TEI/s262 *nomen, tristia,* → class 3: patch (B2).
- **XX 70** punctuation, plate *vale,* vs TEI/s262 *vale.* → class 3: patch (B4).

## VULGATE

Each quotation is collated with `sources/vulgate/clementine-flat.txt`. Divergences are listed word by word; "identical" means no divergence beyond orthography and punctuation.

**0009 (XIX–XX)**
- XIX:2 Ps 150:4: *Laudate **Dominum** in tympano et choro, laudate eum* | Vulg *Laudate **eum** in tympano et choro, laudate eum*.
- XIX:19 Jdt 16:7: identical. Lc 4:35: identical.
- XIX:25 Ct 4:12: identical (punctuation only).
- XIX:31 Gn 27:27: identical. Locator: the fleece is Jdc 6; the plate prints *(Judic. IV)*, s262 *VI* (class 1 locator, kept as printed).
- XIX:34 Is 45:8: identical. Locator *(Num. XXVII)*: Aaron's rod is Nm 17 (both printings; no stop after the parenthesis on the plate).
- XIX:37:
  - Lc 10:38 *Intravit Jesus in quoddam castellum* | Vulg *et ipse intravit in quoddam castellum*.
  - Ps 28:2 *in aula sancta ejus* | Vulg *in atrio sancto ejus*. Clichtove gives the Vulgate's *in atrio* himself as "another translation", so no var.
  - Ps 47:10: identical.
  - Ps 18:6 *ipse **est** tanquam sponsus* | Vulg *et ipse tamquam sponsus* (adds *est*, omits *et*).
  - Ps 86:3: identical.
- XX:11: Sir 15:9 identical. Jo 9:31 *Scimus quia peccatores Deus non audit* | Vulg *Scimus **autem** quia* (omits *autem*).
- XX:25 Jo 12:32–33: *Ego si exaltatus* | Vulg *Et ego, si exaltatus*; *Hoc autem **dixit*** | Vulg *dicebat*.
- XX:30: Mt 8:11 identical. Is 49:12 identical.
- XX:43 Eph 3:18: *quae sit latitudo **et** longitudo, sublimitas, et profundum* | Vulg *quae sit latitudo, et longitudo, et sublimitas, et profundum* (omits *et* before *sublimitas*).
- XX:60:
  - Lv 26:8: *centum de **vobis*** | Vulg *centum de vestris*.
  - Dt 32:30: *persequebantur unus mille, et duo fugarent millia* | Vulg *persequatur unus mille, et duo fugent decem millia* (tense; plate omits *decem*, s262 has it).
- XX:82:
  - 1Tim 2:4: identical.
  - Soph 1:14–16:
    - *Nox* (plate) for *Vox* (s262 corrects).
    - ***super angelos excelsos*** | Vulg *super angulos excelsos* (both printings): **material**. `[var:]` owed (NOTES).

**0010 (XXI–XXII)**
- XXI:27 Is 40:3, Mal 3:1, Ps 131:17: allusions, not quotations. Locator *(Mala. XXXII)* as printed.
- XXI:44:
  - Jo 1:8 *Non erat ille lux, sed ut testimonium perhiberet de lumine*: identical.
  - Jo 5:35: identical.
  - Jo 8:12: *Ego, inquit, sum lux mundi, qui sequitur me non ambulat* | Vulg *Ego sum lux mundi : qui sequitur me, non ambulat*: identical apart from *inquit*.
- XXI:54 Mt 11:11 (allusion): *inter natos mulierum non surrexit major Joanne Baptista* | Vulg *non surrexit inter natos mulierum major*: order.
- XXII:1: Jo 10:11 *Ego sum pastor bonus* (plate *Ergo*): identical as corrected. Jo 21:17 *Pasce oves meas*: identical (locator printed *XI*; s262 *XXI*).
- XXII:19:
  - Act 3:6–8:
    - 3:6 ***Aurum et argentum*** | Vulg *Argentum et aurum* (order); *quod autem habeo, tibi do* | Vulg *hoc tibi do* (omits *hoc*).
    - 3:7 omits *Et apprehensa manu ejus dextera, allevavit eum*; *Protinus* for *et protinus*.
    - 3:8 *exsiliens stetit et **ambulavit glorificans** Deum* | Vulg *exiliens stetit, et ambulabat … laudans Deum* (paraphrase, no change of sense).
  - Act 9:34: *Aenea, **sanet** te Dominus* | Vulg *sanat* (subjunctive for indicative; English "the Lord … heal thee"); *Continuo surrexit **sanus*** | Vulg *Et continuo surrexit* (adds *sanus*).
- XXII:27 Act 9:36–42: narrative paraphrase.
- XXII:33: Mt 16:15–16 identical. Ps 44:8 allusion (*oleo laetitiae prae consortibus tuis*).
- XXII:40 Jo 21:15–17; Mt 26: narrative.
- XXII:53: 1Cor 10:4 *Petra autem erat Christus*: identical. Mt 16:18 *Tu es Petrus, et super hanc petram aedificabo ecclesiam meam*: identical.
- XXII:67 (*Domine, quo vadis?*): not Scripture (Acts of Peter). FONTES.

**0011 (XXIII–XXIV)**
- XXIII:7: 1Cor 3:11 *Fundamentum aliud nemo potest ponere* | Vulg *Fundamentum **enim** aliud* (omits *enim*). Eph 2:20: paraphrase.
- XXIII:10 Ex 26:7 *saga cilicina*: allusion.
- XXIII:19-20: *Non alligabis os bovi trituranti* = 1Cor 9:9 form | Vulg Dt 25:4 *Non ligabis os bovis terentis in area fruges tuas*. Clichtove cites Deut. but quotes Paul's form; locator kept. Mt 20: allusion.
- XXIII:23 Mt 3:11–12: identical except *congregabit triticum in horreum suum* | Vulg *triticum suum in horreum*.
- XXIII:27 Ps 18:2: identical.
- XXIII:42:
  - Mt 16:19 *Tibi dabo claves regni coelorum* | Vulg ***Et** tibi dabo* (omits *Et*).
  - Jo 21:17 identical.
  - 2Cor 11:28 *Instantia mea quotidiana **et** sollicitudo* | Vulg *instantia mea quotidiana, sollicitudo* (adds *et*).
- XXIII:48: *Pater, quos dedisti mihi, non perdidi ex eis quemquam (Joan. XVII)* is the wording of **Jo 18:9** (*Quia quos dedisti mihi, non perdidi ex eis quemquam*), with *Pater* added. Cf. Jo 17:12 *Quos dedisti mihi, custodivi: et nemo ex eis periit*. Locator kept.
- XXIV:9 Ps 97:5–6: identical.
- XXIV:31 Mt 5:15:
  - ***Nemo accendit** lucernam, et **ponit*** | Vulg *neque accendunt lucernam, et ponunt* (singular for plural; *Nemo* from Lc 11:33). Plate *ascendit*, s262 *accendit*.
  - Rest identical (*super candelabrum, ut luceat omnibus qui in domo sunt*).
- XXIV:42:
  - Lc 9:23: identical.
  - 1Cor 4:9 *Spectaculum facti sumus angelis, **Deo** et hominibus* | Vulg *spectaculum facti sumus **mundo**, et angelis, et hominibus*: **material** (God for the world; order). `[var:]` owed (NOTES).
  - Phil 1:23 *Cupio dissolvi et esse cum Christo* | Vulg *desiderium habens dissolvi, et esse cum Christo*.
  - Mt 10:28 *Nolite timere* | Vulg ***Et** nolite timere* (omits *Et*); rest identical.
- XXIV:53:
  - Sir 27:6: identical.
  - Sap 3:5 *in paucis vexati, in multis bene disponentur* | Vulg *In paucis vexati **sunt*** (indirect speech); *ei invenit* (plate) | Vulg *et invenit* (s262 *et*).
  - Sap 3:6 *holaucausti* (plate) | Vulg *holocausti* (s262 corrects); omits the tail *et in tempore erit respectus illorum*.
- XXIV:59 2Cor 4:16 *Sed licet is qui foris est, noster homo corrumpatur, tamen is qui intus est renovatur de die in diem*: identical (omits *Propter quod non deficimus*).
- XXIV:71 (inside Gregory) Mt 17:19 *Si habueritis fidem sicut granum sinapis, dicetis monti huic: Transi hinc, et transibit, et nihil impossibile erit vobis* | Vulg *Transi hinc **illuc*** (omits *illuc*).

**0012 (XXV–XXVI)**
- XXV:8: Gn 3:17–18 *comedes **herbas** terrae* | Vulg *herbam*; rest identical. Ct 2:2: identical.
- XXV:15: Ct 1:1–2 identical. Ct 1:3 *Curremus in **odore** unguentorum tuorum* | Vulg *curremus in odorem*.
- XXV:22: Ct 1:11 identical. Sir 24:17–18: identical.
- XXV:28: Ct 2:1 identical. Ct 4 (*hortus conclusus*) allusion. Sir 24:21 *Quasi Libanus non incisus vaporavi habitationem meam*: identical.
- XXV:37 3Rg 10:18–20: paraphrase. *Non est, inquit, factum tale opus in universis regnis*: identical (3Rg 10:20).
- XXV:58-59: Jo 14:23 *Si quis diligit me …*: identical (plate *cum* for *eum*, s262 *eum*). 1Cor 3:16: identical.
- XXVI:45 Col 3:9–10 / Eph 4:24: allusion.

**0013 (XXVII–XXVIII)**
- XXVII:1 Ps 41:3 *Quando veniam et apparebo ante faciem Dei*: identical.
- XXVII:15:
  - Ps 83:5 (locator printed *LXXXIV*): identical.
  - Apc 7:16–17: ***neque** cadet* | Vulg *nec cadet*; *qui medio throni* | Vulg *qui **in** medio throni* (omits *in*).
  - Apc 21:4: identical.
  - Ps 83:11 (locator printed *XLVIII*): identical.
  - Apc 21:23:
    - *illuminabit* | Vulg *illuminavit* (future for perfect).
    - *iilam* (plate; s262 *illam*) | Vulg *eam*.
  - Apc 21:25 *Et portae non claudentur* | Vulg *Et portae **ejus** non* (omits *ejus*).
- XXVII:25:
  - 1Cor 2:9 ***Nec** oculus vidit* | Vulg *Quod oculus non vidit*; *diligentibus se* | Vulg *iis qui diligunt illum*.
  - 1Cor 15:54, 53: allusions. 1Cor 15:28 *Omnia in omnibus*: identical.
- XXVII:41:
  - *Dies festi vestri convertentur in lamentationem et luctum (Tob. II)*: = **Tob 2:6** verbatim, where Tobit quotes Amos. The locator is right (Am 8:10 Vulg reads otherwise).
  - Apc 14:13 *Amodo **enim** jam dicit Spiritus* | Vulg *Amodo jam* (adds *enim*).
  - Pr 1:9: identical.
- XXVIII:11 Mt 11:11 *Inter natos mulierum, non surrexit major* | Vulg *non surrexit inter natos mulierum major*: order.
- XXVIII:19 Mt 11:7: identical (locator *(Ibid.)* as printed).
- XXVIII:22 Mt 3:7–8 *quis **demonstrabit** vobis* | Vulg *demonstravit* (future for perfect); rest identical. Lc 3:7 *genimina viperarum*: allusion (locator printed *(cap. II)*; s262 *III*).
- XXVIII:34 Pr 11:29 *Qui stultus est, serviet sapienti*: identical.
- XXVIII:43 Jo 3:30: identical (twice).

**Sense-changing divergences on read columns: two** (XX:82 *angelos*; XXIV:42 *Deo*). Both are owed as `[var:]`, held because of nesting. The rest are order, tense or omission without change of sense (Pattern 14: no marker).

## FONTES

The fathers were searched in `sources/pl/tei/` (phrase search). No marker.
- **XIX:2 Jerome**:
  - « Ubicunque chorus est … chorum Domini efficiunt »: not found in our TEI by phrase.
  - "ad Dardanum", on the *chorus* instrument (Ps.-Jerome, *Ep. ad Dardanum de diversis generibus musicorum*): not found.
- **XX:43 Augustine** on the four dimensions of the cross: TEI 7334 (Augustine, *Sermones de Scripturis*) col 0371. Nearest wording is Peter Lombard 11467 col 0193D citing Augustine. Clichtove's divergences:
  - *longitudo **vero est ab ea parte** quae ab ipso transverso ad terram tendit* | *Longitudo est in ea parte ligni …*
  - *sursum **caput versus** eminet* | *sursum versus ad caput eminet*
  - ***sed infixa, terrae occultatur*** | *quae fixa terrae occulta[tur]*
- **XX:49** *Historia ecclesiastica* XI, 9 (Rufinus): narrative; not collated.
- **XXI:63 Leo**: « Natalem igitur diem Domini celebremus »: not found by phrase in our TEI.
- **XXIV intro Prudentius**, *Peristephanon* II, 1–4: TEI 7705 col 0294A: *Antiqua fanorum parens, Jam Roma Christo dedita, Laurentio victrix duce Ritum triumphas barbarum*. **Identical.**
- **XXIV:31** responsory of St Laurence, *Mea nox obscurum non habet, sed omnia in luce clarescunt*: Gregory's antiphonary, TEI 8093 col 0795B. **Identical.** *Laurentius bonum opus operatus est, qui per signum crucis caecos illuminavit*: not searched further.
- **XXIV:71 Gregory, *Moralia*, praefatio**: TEI 21427 col 0519B. Clichtove's divergences:
  - *unguenta nisi commota, redolere latius nesciunt* | Greg. *unguenta latius redolere nesciunt nisi commota*
  - *fidem **sicut** granum sinapis* | Greg. *tanquam*
  - *dicetis **monti huic*** | Greg. *huic monti*
  - *nisi conteratur* (Greg. *Granum **quippe** sinapis*)
  - *non contritum, **leve** est* | Greg. ***lene***
  - *despicabilis ac **levis*** | Greg. *lenis*
  - *si qua vere illum tritura persecutionis **premat*** | Greg. *si qua vero … opprimat*
  - *mox omne quod calidum sapit **ostendit*** | Greg. *ostentat*
  - *quodque in se tranquillitatis tempore libens operuerat* | Greg. *quod in se per tranquillitatis tempora libens operuit*.
  - The English translates Clichtove (*leve*, "light").
- **XXV:8** the sequence *A(u)rea virga primae matris Evae*: Henry of Marsiac, TEI 11664 col 0341C, *aurea virga primae matris Evae florens rosa processit*. This is the evidence for the owed `[cj:]`.
- **XXV:15 Jerome** on *pigmenta*: not found by phrase.
- **XXV:58-59 Quintilian** (*Inst.* XI, 2, 11–16, Simonides): not in PL.
- **XXVI:11** antiphon *Vox sancti Bartholomaei quasi tuba vehemens*: not found by phrase.
- **XXVI:29** *Passio S. Bartholomaei* (*catenis igneis …*): not found in our TEI.
- **XXVIII:43 Gregory, *Hom. in Evang.* XX** (Ember Saturday of Advent): not matched in Gregory's own TEI by phrase. Found as an excerpt in Alulfus of Tournai, TEI 8102 col 1244C (*Gregorialis*). Clichtove's divergences against Alulfus's text:
  - *Hoc in re* | *Qua in re*
  - plate omits *in quo Christus crevit* (s262 has it; Alulfus has it)
  - *eum Christum esse putabat* | *eum esse Christum putabat*
  - *Christum vero cum publicanis comedentem, **et** inter peccatores* (Alulfus without *et*)
  - *Sed **cum** per accessum temporis, Christus qui propheta esse putab[atur], Christus **et** agnitus* | *Sed dum per accessum temporis et Christus, qui propheta esse putabatur, Christus agnitus est*
  - *qui Christus esse **putabatur*** | *credebatur*
- Virgil, Ovid and Martial are not in PL.
  - XXVIII:11 *nulli pietati secundus*: Dungal, TEI 8826 col 0531B, has the formula *nulli pietate secundus*. The plate prints *pietati*; s262 looks like *pietate* at 300 dpi (not settled). Kept as printed.

## TERMS

Recurring Latin → English as used in 0009–0013. ⚑ = clash with GLOSSARY.md or ANCHOR.en.md.

| Latin | English | note |
|---|---|---|
| *prosa* | prose | never "sequence" |
| *versus* | verse | = stanza (confirmed by XXVII intro, 19th *versus* = stanza 19) |
| *clausula* | clause | |
| *consonantia / consonare / consonus* | consonance / to be consonant / consonant | never "rhyme" |
| *rhythmus / rhythmicus* | rhythm / rhythmic | |
| *cadentia* | cadence | XX:4 |
| *exitus / desinentia* | ending | XX:4 *in exitu* "in its ending" |
| *responsum / respondere* | answer / to answer | |
| *penultima longa / brevis* | long / short penultimate | |
| *modulatio* | modulation | |
| *mensura* | measure | |
| *compositio* | composition | |
| *sonoritas* | sonority | XXIV, XXVII intros |
| *praeconium / praeco* | proclamation / herald | |
| *laus* | praise | |
| *figura / praesignare / typus* | figure / presignify / type | kept apart (XX:37 "type and figure") |
| *mysticus sensus* | mystical sense | |
| *laetitia / laetus* | gladness / glad | |
| *gaudium* | joy | |
| *clarus / claritas* | bright / brightness | |
| *lux / lumen* | light | *lucerna* "lamp" |
| *praemium* | reward | |
| *meritum* | merit | |
| *corona* | crown | |
| *Sion* | Sion | |
| *natalitia* | birth-feast | XXI 5, XXVII 46 |
| *natalis / natale* | birthday | XXI 64, XXVIII 37 |
| *odor* | odour | |
| *fragrantia* | fragrance | |
| *jugis / jugiter* | unceasing / unceasingly | |
| *pietas* | loving-kindness (XIX 15 *Viscerosa pietate*, "With tender loving-kindness"; XXV 57 *mater pietatis*, "Hail, mother of loving-kindness"); "piety" in XXVIII:11 Ovid gloss and XX:30 *christianam pietatem* | TERMS-RULING (conformed at harmonising, H2); loving-kindness vs piety by context |
| *denarius* | penny | XXIII 21, as Douay; ⚑ not in GLOSSARY |
| *triclinium* | triclinium (with "dining-room" in the note) | |
| *torques* | torque | |
| *Thabita* | Tabitha | ⚑ Vulgate form (Act 9:36); plate prints *Thabita* |
| *Astiagen* | Astyages | ⚑ classical form; not in GLOSSARY |
| *Polymnius* | Polymnius | as printed |
| *Cosdras* | Cosdras | GLOSSARY |
| *Heraclius, Maxentius, Constantine* | as GLOSSARY | |
| *Gedeon* | Gideon | |
| *Marath* | Marath | as printed (Vulgate Ex 15:23 *Mara*) |
| *Sarepta* | Sarepta | |
| *Joppe* | Joppa | |
| *Lydda* | Lydda | |
| *Cades* | Cades | Vulgate |
| *Libanus* | Lebanon | |

⚑ **Reference style.**
- ANCHOR.en.md anglicizes locators ("2 Tim. 2"). S3 (like S1 and S2) carries Clichtove's locators as printed, with Latin abbreviation italic and Roman chapter: `(*I Tim.* II)`.
- Locator errors are kept as printed and cruxed: XIX:31 *Judic. IV*; XIX:34 *Num. XXVII*; XXI:27 *Mala. XXXII*; XXII:1 *Joan. XI*; XXVII:15 *Psal. LXXXIV*, *Psal. XLVIII*; XXVIII:22 *cap. II*.
- ⚑ for the coordinator: one style for the whole work.

⚑ **Quotation marks.** ANCHOR uses " ". S3 uses « » 1:1 with the twin (Pattern 6). Where Clichtove quotes unmarked, no marks are added. Quoted Latin verse carries no English gloss (F2); " " remain only on the glosses of Adam's variant readings and single words.

## BLIND FIXES (F2, 2026-12-15; `translate/victorine-a7/BLIND-FIXES-F2.md`)

- **XXI 27 (row ⟦p28⟧) *Quod aetate praematura*** "That at an age past its time": **kept** against reader A's "untimely". *praematurus* here is the
  intensive *prae-* ("over-ripe, far advanced"), not "premature": Clichtove's own XXI:27 note reads the line as old age (Abraham
  *centenarius*, Sarah *nonagenaria*, *ex infecundis etiam parentibus*), and the verse goes on *infecunda / Diu* and *Contra carnis …
  jura*. English "untimely" means "too early" and would put the opposite sense on the page.
- **XXII 67–68** *Crucifigi se testatur / In hoc Christus iterum*: "Christ bears witness that crucified / In him he is again." *Christus* is the
  subject of *testatur* (the *Quo vadis* of the XXII:67 note); it comes up one row. The lemma is its own words: "He bears witness that he is
  crucified."
- **XXIII 60–62** *Fatui, doctrinae*: "those of doctrine" kept (ellipsis of *remediis*, parallel to *Vitae remediis*); a dative *doctrinae*
  ("the fools resist doctrine") is possible and is not taken: the parallel with row 60 decides.
- **XXIV ⟦p174⟧** *Contemplanda bona Christi*: gerundive, "The good things of Christ to be contemplated:" (was the active participle
  "Contemplating").
- **XXIV:53** *in multis bene disponentur*: "in many they shall be well ordered" (was Douay's "well rewarded", which is not the printed verb).
- **XXV:15** *pigmentum* stays "spice" (coordinator, 2026-12-15: F1 conformed 0008 to "spice" to match this note, where Clichtove defines
  it). Reader B #33 settled that way. ⚑ The note's *aromata, pigmenta* reads "spices, aromatics", so the English gives *pigmenta* as "aromatics"
  inside a note that otherwise renders it "spice": left as is, for the coordinator.
- **XXV:58-59** *Cur igitur … non habitavit Spiritus sanctus*: indicative kept, "did not the Holy Spirit also dwell in her" (was "should not … have
  dwelt"). Negation 1 = 1.
- **XXVI ⟦p104–105⟧** *Quanta fit ejus tortio, / Berith patet indicio*: "How great his torture is, / Is plain by Berith's disclosure." *patet* is
  intransitive (was "Berith makes plain").
- **XXVI:29** *Deum suum quem hactenus coluerant*: "their god whom they had hitherto worshipped": the demon they had served, not the true God.
- **XXVIII:19** *nulla vitia molliter dissimulasse, aut tacita dimisisse, vel … reprehendisse*: "or rather rebuked" (was "or else", which let
  the "no" be carried onto the rebuke). Negation 1 = 1.
- **Glosses removed** after quoted Latin verse (no gloss in the Latin): XIX:2 Virgil ×2; XXI:63 Virgil, Ovid; XXII:1 Virgil ×2; XXIII:78 Virgil;
  XXIV:15 Martial, Virgil; XXIV:42 Virgil; XXVIII:11 the line Clichtove gives to Ovid. Kept: the glosses of Adam's variant readings (XXII:53
  *Hic a Petro petra dictus*, XXVIII:11 *Nullus martyr huic secundus*), of single words (*delectat*, *lyram citharamque*) and of the prose
  incipit at XXV:8 (which carries the N1 sense rendering *golden*). ⚑ for a ruling: whether variant readings lose theirs too.
- **XX:71** the hymn *Crux fidelis* stays translated (reader B #32): Clichtove cites it as liturgy for its sense, like the Introit and the Martin
  office in S4, not as a classical line cited for a word.
