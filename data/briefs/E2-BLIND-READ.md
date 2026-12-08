# E2 blind read (9174, Gale's 1681 preface, second half: *Testimonia aliquot veterum de Joanne Scoto Erigena* + Gale's own discussion, chunks 0000–0003, cols 0089D–0100D)

Blind reader, 2026-12-08. Byline as ruled by Wilson: Thomas Gale. Method: the E1 model (`data/briefs/E1-BLIND-READ.md`) under
`translation-style.md` Register, Patterns 3/6/7/7a/8/8a/15/17 and Eriugena E1–E15. For each chunk I read the English as English,
then went sentence by sentence against `src/latin/9174/000N.md`: construction, case, voice, referent, every negation, every name,
every date and numeral, the verse, Gale's `[n:]` page locators, the one Floss `[fn: *]` → `[nt:]`. Mechanical checks by script on
both twins: dot-run lengths (0000: seven runs of 3 = 3; 0001: one run of 19 = 19; 0002: 7 and 6 = 7 and 6), guillemets (0000 10/9,
0001 11/10, 0003 1/1, matching), `?` and `!` (match), all nine `[n: (Pag. …)]` locators present with their printed form (V., VI,
VII., VIII, IX., X, XI, XII, XIV; *[Pag. XIII]* at 0098C is inline italic in the Latin and carried so), years and list numbers
1–19 (match). All findings below were formed before I opened `cruces-0000.md`; the "In cruces" lines were filled afterwards.
I did not open RUN.md.

Classes: **err** = the English departs from the Latin. **weak** = defensible, but the English loses a construction, adds or drops a
mark, or is inconsistent. **note** = for the adjudicator; low stakes or a crux to record.

**Counts: err 3 · weak 17 · note 9** (29 findings).

## Findings

### 0000 (testimonia: Prudentius → William of Malmesbury, 0089D–0092B)

**F1 · 0091D (and 0093B) · weak**
- Latin: `olim non sane sapere in quibusdam frequenti rumore dicatur` (0091D); `… diceretur` (0093B).
- English: `is said by frequent rumour not to have been soundly wise in certain things some time ago` / `was said … some time ago`.
- Problem: *sapere* is a present infinitive; with *olim* it is "for a long time now", not a completed past. The English turns it into a perfect ("to have been … some time ago"), which makes Nicholas speak of a past lapse rather than a standing reputation. Polarity is right.
- Proposed: `is said by frequent rumour for some time now not to be soundly wise in certain things` / `was said by frequent rumour for some time now not to be soundly wise in certain things`.
- In cruces: no.

**F2 · 0091C · weak (Pattern 8)**
- Latin: `Hic sunt duo magni clerici immensi, et unus exiguus,`
- English: `Here are two great, enormous clerics, and one tiny one,`
- Problem: the comma after "great" is not printed.
- Proposed: `Here are two great enormous clerics, and one tiny one,`
- In cruces: no.

**F3 · 0092A–B · weak (Pattern 8)**
- Latin: `… ob reverentiam patroni sui Aldelmi [0092B] se in loco tumulatum iri jussissent, quos antiquitas veneranda …`
- English: `… that they should be buried in that place; whom venerable antiquity …`
- Problem: the plate has a comma; the English supplies a semicolon.
- Proposed: `that they should be buried in that place, whom venerable antiquity`
- In cruces: no.

**F4 · 0092A · note (polarity, crux candidate)**
- Latin: `Jacuit aliquandiu in honorabili sepultura in beati Laurentii ecclesia, quae fuerat infandae caedis conscia; sed ubi divinus favor …`
- English: `He lay for some time in honourable burial in the church of blessed Laurence …; but when divine favour …`
- Problem: the English is right for the printed words. But *inhonorabili* ("in dishonourable burial") fits the *sed* that follows (only after the miracle is he moved to the greater church), and the Thuaneus version of the same letter (0093C) drops the burial phrase altogether. A split privative is exactly the word-division shape 7a⁗-b warns of, and it reverses polarity. The TEI also prints `in honorabili` (line-split). Render as printed; record the crux; the plate decides whether the space is Migne's.
- In cruces: see below.

**F5 · 0091B · note**
- Latin: `nec dicto insurgere vellet; sic eum usitate vocabat.`
- English: `so he was accustomed to call him.`
- Problem: the clause glosses *magistrum* ("master": so the king habitually called him). "so he was accustomed to call him" is literal and stands; a reader may miss the referent. No change needed.

### 0001 (William's letter to Peter from the Thuaneus codex; Anastasius; Pyke, Rous, Trithemius, Leland, 0092B–0094B)

**F6 · 0092B · err**
- Latin: `Fraternae dilectioni morem, frater amantisime, geris, quod me tam ardua consultatione dignaris.`
- English: `Thou followest the custom of brotherly love, most loving brother, in deeming me worthy …`
- Problem: *morem gerere* + dative is the idiom "to humour, to comply with (someone)". *Fraternae dilectioni* is dative, not a genitive of *morem*. The English takes it as "the custom of brotherly love", which the case does not allow.
- Proposed: `Thou dost humour brotherly love, most loving brother, in deeming me worthy of so arduous a consultation.`
- In cruces: no.

**F7 · 0092B · note (E12)**
- Latin: `frater amantisime` (single *s*). English: `most loving brother`.
- Problem: a one-letter non-word whose only reading is *amantissime*; E12 (sense plus crux, no marker) is satisfied if the cruces name the printed form.
- In cruces: yes, F-AMANT line.

**F8 · 0092B · weak (Pattern 8)**
- Latin: `« Petro suo, Willelmus suus, divinae philosophiae participium ».`
- English: `« To his Peter, his William: a share in divine philosophy ».`
- Problem: the colon is not printed; the plate has a comma.
- Proposed: `« To his Peter, his William, a share in divine philosophy ».`

**F9 · 0092C · weak (Pattern 8)**
- Latin: `… communis opinio consentit: simulque quia …`
- English: `… the book called περὶ φύσεων; and at the same time …`
- Problem: printed colon rendered as a semicolon.
- Proposed: `… the book called περὶ φύσεων: and at the same time …`

**F10 · 0092D · weak**
- Latin: `quia miraculo scientiae ejus rex captus, adversus magistrum quamvis ira praeproperum, nec dicto insurgere vellet.`
- English: `because the king, captivated by the marvel of his learning, would not rise up against the master even with a word, though he was over-hasty in anger.`
- Problem: *praeproperum* is accusative and agrees with *magistrum*: the master was hasty in anger. Moved to the end after "the king … would not", "he" reads as the king.
- Proposed: `because the king, captivated by the marvel of his learning, would not rise up even with a word against the master, over-hasty in anger though he was.` (keeps the concessive beside "the master").

**F11 · 0093A · weak (consistency)**
- English: `in the judgement of many` (0093A) against `judgment` at 0091D, 0093B, 0097B, 0099C.
- Proposed: `judgment`.

**F12 · 0093D · weak (supplied capital) + note (the stint's call)**
- Latin: `Sed hoc operatus est ille artifex spiritus, … nisi enim ex gratia ipsius igne caritatis flagrasset`
- English: `that artificer Spirit … by His grace`
- Problem: "His" is a capital the Latin does not print (*ipsius*), and the Eriugena English writes divine pronouns lower-case throughout (9176: "the contemplation of him", "in him and through him"). Revert to "his". "Spirit": the Latin is lower-case, but the sentence is plainly the Holy Spirit (fire, charity, the gift of tongues); the E1 rule for *verbum* (capital only where the Latin plainly means the Word) would keep it. For the adjudicator.
- Proposed: `by his grace`; "Spirit" per ruling.

**F13 · 0093D · weak**
- Latin: `quamvis jampridem laudes praeponderaverint.`
- English: `though the praises have long since outweighed.`
- Problem: English "outweigh" wants an object; the Latin verb is intransitive ("have weighed more, prevailed").
- Proposed: `though the praises have long since weighed the heavier.`

**F14 · 0093D · weak (term consistency)**
- Latin: `ille artifex spiritus` … `Tantum artifici valuit eloquentia`
- English: `that artificer Spirit` … `So much did eloquence avail the craftsman`
- Problem: William picks up Anastasius's *artifex* for John; the English uses two words and loses the echo.
- Proposed: `So much did eloquence avail the artificer`.

**F15 · 0094A / 0097D · note (names)**
- Latin: `Johannes de Tritenhem in libro de Scriptoribus ecclesiasticis.` (0094A head) · `Abbas Trithemius` (0097D).
- English: `John of Trittenheim` · `Abbot Trithemius`.
- Problem: same man, two English names; a reader will not connect them. Standard English: Johannes Trithemius.
- Proposed: head `John Trithemius, in his book *On Ecclesiastical Writers*.`

**F16 · 0094B · weak**
- Latin: `… Joannem monachum e Saxonia transmarina oriundum, Joannem Scotum, qui …`
- English: `… John the monk who came from Saxony across the sea, and John Scottus, who …`
- Problem: "and" supplied; the Latin list is asyndetic.
- Proposed: `…, John the monk who came from Saxony across the sea, John Scottus, who …`

### 0002 (Gale: the name *Erigena*; the catalogue of works 1–4, 0094B–0097C)

**F17 · 0095A · err (name)**
- Latin: `Ibi studebat S. Cedda, prius S. Aidani Lindiffer. episcopi discipulus, postea Eborum, et demum Lindeseiae et totius Merciae episcopus; cui conscholaris fuit in Hibernia Egbertus`
- English: `There studied saint Cedd, first a disciple of saint Aidan, bishop of Lindisf., afterwards bishop of York, and at last of Lindsey and of all Mercia; whose fellow-scholar in Ireland was Egbert`
- Problem: the career (York, then Lindsey and all Mercia) and the Irish schooling with Egbert are Chad's (Bede's *Ceadda*), not his brother Cedd's (bishop of the East Saxons). "Cedd" names another saint. The standard English form of *Cedda/Ceadda* is Chad.
- Proposed: `There studied saint Chad,`

**F18 · 0095A · weak**
- Latin: `S. Aidani Lindiffer. episcopi`. English: `saint Aidan, bishop of Lindisf.`
- Problem: the English silently respells the printed abbreviation (*Lindiffer.* → *Lindisf.*), while other abbreviations in this preface are expanded (*Cantabr.* → Cambridge, *Archiepis. Cantuar.* → Archbishop of Canterbury).
- Proposed: `saint Aidan, bishop of Lindisfarne`.

**F19 · 0095C · err (open crux emended)**
- Latin: `Quorum hic notat, fuisse *partem dioeceseos Menenensis;*`
- English: `the latter notes that it was *part of the diocese of Menevia;*`
- Problem: the printed word is *Menenensis*; "Menevia" is the emendation *Menevensis*. More than one reading is in play (*Menevensis*, *Menedensis*), so E12 does not license the sense, and Pattern 7 carries the printed form.
- Proposed: `*part of the Menenensis diocese;*` (the printed word carried as a name).
- In cruces: see below.

**F20 · 0095D · weak**
- Latin: `*Advena Joannes Spendo meo Carolo.*`
- English: `*I, John, a stranger, spendo to my Charles.*`
- Problem: "I" is supplied without brackets and presupposes that *Spendo* is a first-person verb, the very thing the crux leaves open; the printed capital S is lowered.
- Proposed: `*John, a stranger, Spendo to my Charles.*`
- In cruces: see below.

**F21 · 0096B · note (locator position)**
- Latin: `apud doctissimum [0096B] Jac. Usserium Armac. [n: (Pag. XI)] Arch. in Praefatione`
- English: `the most learned [0096B] James Ussher, Archbishop of Armagh [n: (Pag. XI)], in the Preface`
- Problem: the locator falls between *Armac.* and *Arch.*; the English order puts it after both. Order can be kept: `James Ussher of Armagh [n: (Pag. XI)], Archbishop, in the Preface`. Low stakes.

**F22 · 0097B · weak (term consistency)**
- Latin: `S. Maximus scripsit expositionem Ambiguorum aliquot locorum … Haec [n: (Pag. XII)] Ambigua Joannes Erigena vertit latine.`
- English: `an exposition of the difficulties of certain passages … These … Ambigua John Erigena turned into Latin.`
- Problem: the capitalised *Ambiguorum* is the work's title (cf. list item 4 "on the Ambigua"); "difficulties" then "Ambigua" makes two things of one.
- Proposed: `Saint Maximus wrote an exposition of the Ambigua of certain passages which occur …`

**F23 · 0097A, 0100A · note (stamps, for the coordinator)**
- 0002 ¶15 carries `⟦s2+3⟧` twice (before "Besides" and before "II"); 0003 ¶16 carries `⟦s8⟧` twice (before "In the second year" and before "Scottus lectured"). Both follow Latin sentence splits at abbreviations (*Act.* / *tom. II*; *885.)*). Not touched; flagged only.

### 0003 (Gale: catalogue 5–19, death, cult, burial, 0097C–0100D)

**F24 · 0097D–0098A · weak (7a, construction)**
- Latin: `obtinui variantes lectiones ex isto ms. Parisiensi: eas, quas seu scribae nostri festinationes, seu codicis ipsius defectus multifariam suppleverunt.`
- English: `I obtained variant readings from that Paris ms.: those which have made good, in many places, either the haste of our scribe or the defects of the codex itself.`
- Problem: *quas* is accusative, so it cannot be the subject; the nominatives are *festinationes … defectus*. The English reverses subject and object, a repaired construction. Read with the printed cases, *supplere* in its sense "fill the place of": the readings whose place the haste/defects had taken.
- Proposed: `those whose [place] either the haste of our scribe or the defects of the codex itself have in many places supplied.` + a cruces line.

**F25 · 0097D · weak (the stint's call)**
- Latin: `inter quos primus D. v. Petrus Alixius`. English: `among whom the first was the excellent Mr Pierre Allix`.
- Problem: two expansions guessed at once ("Mr" for *D.*, "excellent" for *v.*), and neither is certain (*doctissimus vir*, Gale's own phrase at 0097A; *Dominus*; *dignissimus vir*).
- Proposed: carry it: `among whom the first was D. v. Pierre Allix` + crux; or, if an expansion is ruled, `the most learned man Pierre Allix` from Gale's usage.

**F26 · 0099A · note (E3)**
- Latin: `certe non adeo, ac auctor istius libelli, ἐβαρβαρώθη`. English: `certainly he was not ἐβαρβαρώθη to the degree that the author of that booklet was`.
- Problem: the Greek verb is itself a finite passive ("was barbarised"), so "he was not ἐβαρβαρώθη … was" doubles the copula. Greek stays Greek (E3); the English could follow the Latin's order: `certainly not to the degree that the author of that booklet [was], ἐβαρβαρώθη`. Low stakes.

**F27 · 0100B · weak (house date form)**
- Latin: `ejus natale ad 4. Idus Novembris diu celebravit.` English: `on the 4th of the Ides of November`.
- Problem: the Roman count is "the fourth day before the Ides" (translation-style M1); "the 4th of the Ides" is not English for it.
- Proposed: `on the 4th day before the Ides of November` (numeral kept as printed).

**F28 · 0100B · note**
- Latin: `Abbates alii pari eum fere cum suo Aldelmo honore prosequuntur, Warinus …`. English: `Some Abbots attend him …`.
- *alii* may be "other abbots" (abbots other than Warin). "Some" is defensible beside the *alii … alii* pairs that follow. No change.

**F29 · names, see table · note**
- Recorded in the NAMES table below; F15, F17 and F19 are the only name findings proposed for change.

## POLARITY

**72 sites counted**, every one checked on the Latin construction: 0000 eight (0091B *nec vero rex commotus*, *nec dicto*; 0091C
*vix*, *nisi … discutiantur*; 0091D *non sane sapere*; 0092A *in honorabili* (F4); 0092B *ne quid … deesset*, *inconsiderate*);
0001 seventeen (0092C *non imparem*, *non lateat*, *nisi jamdudum*; 0092D *nec unquam*, *nec dicto*, *vix*; 0093A *non … aliam … nisi*,
*non praesumsit*, *ne … decideret*, *non recipiant*, *non ignorans*; 0093B *non sane sapere*, *sine ulla*; 0093C *inhonestae*;
0093D *nisi … flagrasset*, *nequaquam*, *non in eum, sed*); 0002 twenty (0094B *nullam fidem*, *nondum satis*; 0094C *non facile*,
*non temere*; 0094D *Non magis*, *non Erigena*, *non Erigenam, sed*, *Nec movere*; 0095B *non contemnenda*, *parum discrepat*;
0095C *non aegre*; 0095D *non obscure*, *Non caret*; 0096A *ne quis*, Floss *nullis*; 0096B *nemini*, *nulla ambiguitas*; 0097A
*parum sanae*; 0097B *Nescio an*, *nondum*); 0003 twenty-seven (0097C *adhuc non*; 0097D *non satis tutum*, *non indiligenter*; 0098A
*non consulto, sed*, *non studio, non fraude mala, sed*, *non videt omnia*, *haud dubie*, *nihil dicam*; 0098B *nullas … quisquam*,
*nec tamen … quin*; 0098C *nisi … existimasset*, *non definio*; 0099A *non videtur*, *non adeo*, *nec … unquam*; 0099B *nescio*,
*non est opus*, *non accedo*; 0099C *Nihil pronuncio*, *libris non visis*, *nihil habeo*; 0099D *non certo*; 0100A *non dicunt*,
*nihil comperti*, *indigna*; 0100C *nec abit*, *nec vetusta*).

**Errors: 0.** Every negation, litotes (*non contemnenda* "not to be despised", *Non caret probabilitate* "not without probability",
*non indiligenter* "not carelessly") and *nisi* is rendered with its scope. *nec tamen dubitari potest, quin* (0098B) is correctly
"nor yet can it be doubted that", not "that not". **One crux candidate**: 0092A *in honorabili* vs *inhonorabili* (F4), rendered as
printed. F1 changes tense only, not polarity.

## NAMES

| Col | Latin as printed | English | Verdict |
|---|---|---|---|
| 0089D ff. | *Joannes Scotus* (*Scottum* 0091B pun) | John Scottus | house form (E1 F8 banners); keep |
| 0089D | *Prudentius Tricassinus* | Prudentius of Troyes | ok |
| 0089D | *Pardulus Laudunensis* | Pardulus, bishop of Laon | ok |
| 0090B | *Humbaldus Cameracensis* | Humbald of Cambrai | ok |
| 0090D | *Chesnius* | Duchesne | ok (standard) |
| 0090D | *Rogerus Wendover* | Roger of Wendover | ok |
| 0090D | *Gotcelius* / *Gotcelinus Bertinianus* (0100C) | Goscelin / Goscelin of saint Bertin | ok, consistent |
| 0090D | *Eldredus archiep. Cantuariensis* | Eldred | keep printed form (the historical Æthelred); note only |
| 0090D, 0094A | *Aelfridus / Elfredus / Alfridus / Alvredus / Alfredus* | Alfred | ok, consistent |
| 0091A | *Menevensis Ecclesiae* | the Church of Menevia | ok (printed *Menevensis*) |
| 0095C | *dioeceseos Menenensis* | Menevia | **F19: carry *Menenensis*** |
| 0091D, 0092A | *Meldunum* | Meldunum | keep (the source's form; 0093B has *Malmesburiae* → Malmesbury) |
| 0092A | *Meildulphus* | Maildulf | ok |
| 0100C | *Maildunus* | Maildun | ok, printed form differs from 0092A; same man, both forms kept |
| 0100C | *Mailmesburia*, *Malmesbiri* | kept | ok (quoted forms) |
| 0092A | *Turaldus*, *Warinus de Lira* | Turold, Warin of Lire | ok |
| 0093A | *Anastasius Romanae Ecclesiae bibliothecarius* | Anastasius, librarian of the Roman Church | ok |
| 0092D | *Heruligena*, *Heruli* | kept / the Heruli | ok (the argument is about the form) |
| 0094A | *Johannes Pyke*, *Johannes Rossus* | John Pyke, John Rous | ok |
| 0094A / 0097D | *Johannes de Tritenhem* / *Abbas Trithemius* | John of Trittenheim / Abbot Trithemius | **F15: one name** |
| 0094B | *Johannes Lelandus*, *Plegmundus*, *Werefridus*, *Asserius* | Leland, Plegmund, Werefrith, Asser | ok |
| 0094B | *Baleus* · 0098D *Buleus* | Bale · Du Boulay | ok (two different men) |
| 0094C | *Ingulfus*, *Ealdsaxo* | Ingulf, an Old Saxon | ok |
| 0094C | *Lazius*, *Beatus Rhenanus* | kept | ok |
| 0094D | *Usserius Armachanus* | Ussher of Armagh | ok |
| 0094D | *Suffridus Petri*, *Dionysius Petavius* | kept | ok (Petavius is the English scholarly name) |
| 0094D | *Philip. Labbeus* | Philippe Labbe | ok |
| 0094D | *P. Marca* / *Petrus de Marca* | P. de Marca / Pierre de Marca | ok ("de" is the standard form) |
| 0094D | *Lucas Dacherius* | Luc d'Achery | ok |
| 0095A | *S. Cedda* | saint Cedd | **F17: Chad** |
| 0095A | *Aidanus*, *Egbertus*, *Eborum*, *Lindeseia* | Aidan, Egbert, York, Lindsey | ok |
| 0095B | *Ericus Antissiodorensis* | Heiric of Auxerre | ok |
| 0095C | *Liber Landavensis*, *Giraldus Cambrensis* | Llandaff, Gerald of Wales | ok |
| 0095B | *Ergene*, *Eriuven*, *Erynug*, *Ereinuc*, *Archenefeld* | kept | ok (the argument is about the forms) |
| 0096A | *Fulco* | Fulk | ok |
| 0097A | *Joan. Mabillonius* / *J. Mabillonius* | Jean Mabillon / J. Mabillon | ok |
| 0097B | *Gilbertus Mauguinus* | Gilbert Mauguin | ok |
| 0097B | *Emericus Bigotius* | Émeric Bigot | ok |
| 0097D | *Petrus Alixius* / *P. Alixius* | Pierre Allix / P. Allix | ok (and F25 on *D. v.*) |
| 0098A | *Codex Thuani* / 0092B *Codex Thuaneus* | de Thou's Codex / the Codex Thuaneus | ok (Latin differs: genitive vs adjective) |
| 0098A, 0099A | *Mailrosius*, *Mailros.* | of Melrose | ok |
| 0098B | *Martinus Polonus*, *Amalricus* | kept, Amalric | ok |
| 0098D | *I. Cotton, Baronettus* | J. Cotton, Baronet | ok |
| 0098D | *Dunchantus* | Dunchad | ok |
| 0098D | *P. Pithoeus*, *Cangius* | P. Pithou, du Cange | ok |
| 0099B | *Joannes Patricius Hispanensis* | kept | ok (quoted from the copies) |
| 0099C | *Joannes Scythopolitanus* | John of Scythopolis | ok |
| 0099C | *Vossius, Cellotius* | Vossius, Cellot | ok |
| 0100A | *Baronius* | Baronius | ok |
| 0100B | *Arnoldus Wion* | Arnold Wion | ok |

## In cruces (filled after the findings were written)

Filled in after reading `src/english/9174/cruces-0000.md`, once every finding above was written.

| F | In cruces? |
|---|---|
| F1 | partly: the 0091D/0093B line records *dicatur*/*diceretur* and *vir*/*vester*, not the tense of *olim … sapere* |
| F2, F3 | no (F3: the cruces note that the Warin sentence has no main verb, not the supplied semicolon) |
| F4 | no; the plate read for 0092A is recorded "full", with no divergence at *in honorabili* |
| F5 | no |
| F6 | no |
| F7 | no |
| F8 | no (the cruces record the twin's *participium. » .* punctuation patch, not the supplied colon) |
| F9, F10, F11 | no |
| F12 | yes for "Spirit" (flagged for a ruling); no for "His" |
| F13 | no |
| F14 | **yes, argued the other way**: the stint chose "craftsman" on purpose, to show two referents |
| F15 | partly: the names list gives "John of Trittenheim / Trithemius" |
| F16 | no |
| F17 | no; the names list gives "Cedd" |
| F18 | no |
| F19 | yes: the plate (both copies) prints *Mene-\|densis*, the twin *Menenensis*; rendered "Menevia" under E12 |
| F20 | yes: *Spendo* recorded as unsolved; the supplied "I" is not discussed |
| F21 | yes |
| F22 | no |
| F23 | no |
| F24 | no |
| F25 | yes (read as *Dominus vir*; *doctissimus vir* named) |
| F26 | yes |
| F27 | yes (the rendering recorded, not the form) |
| F28 | no |
