# Boethius, *De praedicatione trium personarum* (*Utrum Pater et Filius ac Spiritus sanctus de divinitate substantialiter praedicentur*), PL 64.1299D–1302C, cruces

One chunk, translated 2026-12-02 in the single B-1 Opus stint together with 7791 (plate read, notes, TEI patches, re-chunk, anchors, translation, verify).
`verify-english.mjs 7786`: OK.

**Apparatus fired: 2 `[nt:]` (Migne's two letter-keyed foot notes) · 1 `[sic:]` (1301B *Lonitate*) · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]`.**

**Plate: every page read this stint, word by word.** Our copy `raw/scans/pl064/pl064.pdf` (archive.org `patrologiaecurs16goog`),
PDF page = (column + 35)/2, which holds here too (corners first): p667 = 1299 / 1300; p668 = 1301 / [1]302. 300 dpi, 600 dpi on worn sorts.
Second witness `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, PDF page = (column − 13)/2, re-calibrated at the corners: p643 = 1299 / [1]300,
p644 = 1301 / 1302. The second printing is a different fount with the same line breaks in the text here, and its own faults (*subtantia*,
*occurit*, *dubitraverit*, *ulo* on p644). Our TEI follows our copy's setting line for line. Reads in `data/briefs/7786-PLATE-READS.json`.

**Where the work stands on the page.** Gilbert of Poitiers' commentary (running head on p667 `IN LIBRUM DE PRÆDIC. TRIUM PERSONARUM`) fills
p667 down to the work's title, set full-width at the foot of p667; Boethius's text then runs WHOLE, uninterrupted, from the foot of p667
(1299D / 1300D) through p668 (1301A–1302C). It is not printed as lemmata. Under it on p668 stand the two foot notes, then the full-width
title `GILBERTI PORRETÆ COMMENTARIA / IN LIBRUM DE PRÆDICATIONE TRIUM PERSONARUM.` and Gilbert's commentary. Nothing of Gilbert's was
recovered or translated.

## Titles (reported, NOT changed)

- **Plate head (p667, full-width at the foot):** `AN. MANL. SEV. BOETII` / `UTRUM PATER ET FILIUS AC SPIRITUS SANCTUS` / `DE DIVINITATE SUBSTANTIALITER PRÆDICENTUR LIBER,` / `AD S. JOANNEM DIACONUM ECCLESIÆ ROMANÆ ª.` (raised letter a keyed to the note on John the Deacon).
- **Our TEI / works.json:** *De praedicatione trium personarum*. The English head renders our TEI head ("On the Predication of the Three Persons"); nothing was retitled. Wilson decides the site title.

## Migne's notes (letter layer, both keyed `ª` on the plate, `(a)` on the second printing; `[cn: a | …]` in the Latin with a translated `[nt:]`)

1. **p667–668, at the title.** On John the Deacon (deacon, then pope in 523, died in custody at Ravenna after Boethius; why the copyist calls him *sanctus*; the date of his death from Anastasius). Starts at the foot of p667 under both columns and finishes at the foot of p668. Our TEI has no title line, so it sits at our head (`## [cn: a | …] De praedicatione…`, the A4/7790 precedent). Our copy is worn at *d·aconum*, *Theode[r]ici*, *o[b]iter*, *Ex [e]odemque*, *co[d].*; all clean on the second witness. Small-capital numerals VI, XV, VI transcribed as capitals. ἰδίως carried in Greek with "particularly" beside it.
2. **p668, col 1301B, at *Ita, Pater veritas est*.** Gilbert of Poitiers' error on these words, condemned at Reims in 1148, with Bernard's Sermon 80 on the Canticles quoted (and Fulgentius within it). Our copy prints *unius De:* with the last letter worn to two specks; read as *Dei*. The second printing cannot settle it: it omits *Dei, imo una veritas unus* by eye-skip and prints *veritas unius Deus, non patitur*. *Pater est veritas. id est verus* has a full point on both witnesses and the English carries it ("The Father is truth. that is, true"). Bernard's words are italic on the plate and in the `[nt:]`; Gilbert's gloss inside them is roman on the plate and roman in the `[nt:]`.

`inject-plate-notes.mjs 7786 --dry-run`: 2 injected, 0 skipped. Re-chunk placed both.

## TEI patches (`data/tei-patches/7786.json`, applied before chunking)

- **1301A `idem dicitur; Spiritum` → `idem dicitur: Spiritum`.** Both printings print a colon.
- **1301B `bonitate` → `Lonitate`.** See the `[sic:]` below.
- **1301B `manisfestum` → `manifestum`.** Both printings set *mani-/festum* across a line end; the TEI's extra *s* is the digitization's.

## §0 · GLOSSARY: one English rendering per term (B-1; written before B-2's master glossary existed, for the orchestrator to reconcile)

Shared by 7786 and 7791. Terms of the Tier B list that these two works do not print are given the rendering B-1 would use, marked "(not in B-1)".

| Latin | English | note |
|---|---|---|
| *substantia* | substance | *substantialis* substantial; *substantialiter* substantially; *substantialia bona* substantial goods |
| *subsistentia* | subsistence | (not in B-1) |
| *essentia* | essence | 7791 1314B |
| *natura* | nature | 7791 1312D *natura non sinit* |
| *persona* | person | |
| *hypostasis* | hypostasis | (not in B-1) |
| *forma* | form | 7791 1311B *accepta essendi forma*, "having received the form of being" |
| *esse* | being; as a verb "to be" | *ipsum esse* being itself; *eo quod est esse* "that which is being" |
| *id quod est* | that which is | *in eo quod est / sunt* "in that it is / they are"; *in eo quod ipsum est* "in that which it itself is" |
| *participare*, *participatio* | participate (in), participation | |
| *praedicare / praedicari*, *praedicatio* | predicate / be predicated, predication | |
| *relatio* | relation | (not in B-1) |
| *ad aliquid* | relative to something | 7786 1302A, 1302B |
| *communis animi conceptio* | common conception of the mind | 7791 1311B (twice) |
| *bonum* / *bonitas* | the good, good / goodness | *primum bonum* the first good |
| *unio* / *adsumptio* | union / assumption | (not in B-1) |
| *Deus* / *divinitas* / *deitas* | God / divinity / deity | three printed words, three renderings |
| *homo* / *humanitas* | man / humanity | (*homo* only in the note's *omnium hominum*, "all men") |
| *Trinitas* / *trinitas* | Trinity / trinity | capital as printed (7786 1302A prints lower-case *trinitas*) |
| *unitas* / *simplicitas* | unity / simplicity | |
| *nomen* / *vocabulum* | name / word | kept apart (7786 1301C, 1302B) |
| *proprietas* | property | |
| *accidens* | accident | |
| *qualitas* | quality | |
| *incommutabilitas* / *immutabilitas* | incommutability / immutability | two printed words, two renderings |
| *potentia* / *omnipotentia* / *virtus* | power / omnipotence / virtue | |
| *consistere* | consist | 7786 1302B *in … pluralitate consistit*; 7791 1311B *est atque consistit* "is and consists" |
| *speculari*, *speculata* | contemplate, what I have contemplated | |
| *hebdomades* | *hebdomads* | italic, kept Latin-Greek (a term of art; Migne's note at 1311A glosses it) |
| *actus* | act | *actu* "in act" |
| *defluere* / *fluere* | flow down / flow | kept apart |
| second person singular (*tu*, *postulas*, *instruas*) | thou | Pattern 17: John the Deacon is one addressee |

## Cruces

- **1301B *de Lonitate* `[sic:]`.** BOTH printings print the non-word *Lonitate* at the head of the line (*prædicari : de / Lonitate, de incommutabilitate*): our copy p668 at 300 and 600 dpi, and the second printing p644, which is set in a different fount and still has the *L*. Corpus Corporum had silently printed *bonitate*; the TEI is patched toward the plate (the reading is printed in both witnesses, and the TEI's is in neither) and the English renders the sense beside the marker, "of goodness [sic: *Lonitate*]". The intended *bonitate* is near-certain: the closing list at 1302B prints *bonitas* in the same series (*veritas, justitia, bonitas, omnipotentia*). No sense is lost; the marker carries a noun only (no verb, negation or connective: 7a⁗ checked).
- **1301B *de omni potentia*.** Both printings end a line on *omni* and begin the next with *potentia*, with no hyphen; the closing list at 1302B prints *omni-/potentia* WITH a hyphen (our copy). The TEI's two words are therefore the plate's reading here and are rendered literally, "of all power". Whether Boethius meant *omnipotentia* (as at 1302B) is a question the printed words do not settle; no marker, since "all power" is a true rendering of what is printed.
- **1301A, 1301B *Pater, Filius ac Spiritus sanctus unus Deus est*; *non tres veritates, sed una veritas est*.** Singular verb after the three names, which is the point of *singulariter praedicabuntur*; rendered "is one God", "is not three truths, but one truth", not smoothed to "are".
- **1301B segmenter.** `mark-sentences` did not break before *Ita, Pater veritas est* because Migne's `[cn:]` stands between the two sentences; the English repeats `⟦s6⟧`, and the `[nt:]` stands where the `[cn:]` does.
- **1301B *Si igitur una in his substantia, una est veritas, necesse est …*.** Asyndetic conditional ("if one substance, one truth"), printed with commas only; the English keeps the commas.
- **1301B–C *hoc vocabulum non transmittit*.** *vocabulum* "word" and *nomen* "name" are kept apart throughout (also 1302B *vocabulum quod ex personis originem capit*).
- **1302A *nec trinitas quidem*.** Lower-case on our copy's plate, as in the TEI; rendered "not even trinity", while the capitalized *Trinitas* of the next lines is "the Trinity".
- **1302A–B *Non enim Pater Trinitas … nec Trinitas Filius, nec Trinitas Spiritus sanctus*.** The second and third clauses put *Trinitas* first; rendered in that order ("nor is the Trinity the Son, nor the Trinity the Holy Spirit").
- **1302B *ut me instruas peto; aut si aliqua re forte diversus es*.** One addressee (John the Deacon): "thou" (Pattern 17).

## Polarity read (own)

Read the English against the Latin for every negation: *non plures, sed una* (1301A); *nec separari … aut disjungi … nec velut ex partibus* (1301A); *nemo dubitaverit*; *non tres veritates* (1301B); *nec tamen in omnibus … non substantialiter* (1301B); *non transmittit … neque* (1301B); *non sit hoc nomen substantiale* (1301C); *neque cum aliis jungitur* (1302A); *non est idem* (1302A); *non de ipsa divinitate … sed* (1302A); *nec trinitas quidem* (1302A); *Non enim … non est; nec … nec* (1302A–B); *non pertinere*, *non pertinet* (1302B); *neque … neque … neque … nec* (1302B). All carried. No sentence contradicts its neighbour; no connective smoothed; the one marker swallows no force. Sites: 0.
