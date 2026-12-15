# CENSUS: Victorine tier A (A1-A6 letters, A8 Walter), setup 2026-12-14

**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (29 chunks), case-folded, no lemmatiser, markers and `[n:]` stripped. A stem hit is an occurrence of a form, not proof of a sense. Words are alphabetic tokens (3% lighter than the chunker's counts, which include headings).

Alphabetic words: A1 411 · A2 438 · A3 960 · A4 2,077 · A5 3,042 · A6 6,921 · A8 17,497 (total 31,346; the chunker's validator says 32,113). RUN.md's 31.3K is the alphabetic figure.

**Two different texts under one run.** A1-A6 are *letters* (Latin, plain, monastic-administrative: A4 and A5 are mostly letters TO the abbot from cardinals, bishops, a king and neighbouring abbots; A6 Odo is a set of seven spiritual-direction letters). A8 is a *polemical excerpt-book*: Bulaeus (Du Boulay, 1665) summarises and excerpts Walter's lost-in-full *Contra IV labyrinthos* in his own Latin, with Walter's text quoted at length in the guillemets and carrying Walter's quotations of the Fathers. They share no technical vocabulary; the glossary is therefore split (A: letters, B: A8).

## 1. Letters (A1-A6): recurring terms (counts: A6 Odo / A1-A5 together)

| Latin (stem) | A6 | A1-A5 | note |
|---|---|---|---|
| obedi- (*obedientia, obediens, obedire*) | 36 | 15 | A6 Ep III is the treatise on obedience; *obedientiae* in A4 II-XII also means "an obedience", a monastic posting (*fratres qui foris ad obedientias habitatis*, Ep IV) |
| castit- | 34 | 0 | A6 Ep I (*duplex castitas*, *castitatis descriptio*), Ep VII |
| conscienti- | 44 | 0 | A6 Ep V (the whole letter) |
| tentati- | 27 | 0 | A6 Ep VII |
| superbi- | 15 | 0 | A6 Ep III, VI |
| humilit- | 9 | 5 | |
| professi- | 17 | 0 | *professio* = the canonical vow (A6 Ep I, VII); *communionem, castitatem, obedientiam* are its three terms |
| communi- | 17 | 2 | *communio / communis* in the Augustinian-rule sense (holding in common, the common table); A6 Ep I |
| fratr- / frater | 36 | 57 | forms of address (*charissime frater*) and the community |
| abbat- / abbas | 5 | 69 | the St Victor abbots; *abbati S. Victoris* in nearly every A4/A5 head |
| canonic- | 4 | 18 | *canonici regulares*; A5 VII (Aroasia, Augi), XIII |
| regul- | 6 | 5 | *regula* (the Rule), *Regularis* (a canon regular) |
| diabol- | 20 | 1 | A6 Ep III (the lion, *circuitus*) |
| charitas | 3 | 10 | |
| Verbum | 27 | 4 | A6: mostly *verbum* = "word, speech" (Ep IV on the tongue); only a few are the divine Word |
| scienti- | 20 | 1 | A6 Ep V (*scientia / conscientia*) |

**Formulae** (A4/A5 heads and salutations): *dictus abbas*, *salutem et sincerum amorem*, *Valete / Vale*, *etc.* stubs (*Cum universos, etc. Vide in Alexandro III ad an. 1181*: A4 VI, A5 II, III, V, XIV, XV: five-six letters reduced to an incipit and a cross-reference by the editor; these stubs are part of Migne's text and in the TEI).

**Proper names** (A1-A5): *Ervisius* (A4 15, A5 4), *Guarinus* (A5 14), *Alexander* (the cardinals' letters, Alexander III), *Coelestinus*, *Ludovicus* (VII), *Philippus* (Augustus), *Hugo* (Petri Leonis, archbishop of Rouen), *Joannes Neapolitanus*, *Bernardus*; places: *Amponvilla, Longus Pons, Mons Letherico, Athegiae* (A2), *Brist(o), Westin-, Hereford-, Wigorn-, Lexovi-, Abrinc-, Evurtius, S. Germanus de Pratis, Aroasia, Augum, Fons Joannis, Grandimontenses, Rothomagum, Burgus Caesaris* (A4/A5), *Massilia* (A3, *Sancta Balma*). Mostly proper names a reader meets only once; keep Migne's Latin form where the Latin is not a recognised English toponym (the 11535 convention for etymologised names does not apply).

**Scripture and quotation (letters).** A1-A4: 0 inline locators, scarcely any Scripture. A5: 1 (*Job XXXVIII, 11*). **A6: 36 `[n:]` locators in 6.9K words (about 5 per 1,000)**, plus ~70 italic spans (Scripture quoted, then the *Fathers' words* a few times: Hieronymus, Augustinus). No Greek anywhere in A1-A6. Verse: A4 XIII has a verse passage (*Nescio qua natale solum dulcedine cunctos / ducit ...*, which looks like Ovid, *Ex Ponto* I 3, from memory, unverified) and *Perfidus hic populus ...* (a verse tag) set as indented lines: render as verse where the plate does; A6 Ep VI quotes *Salomon*, David and Shimei at length.

**Two locator misprint CANDIDATES (render as printed; the stint reads both witnesses):** A6 Ep V *(Eccle. I, 28)* for *Qui addit scientiam addit et dolorem* (Eccl. 1:18; the plate at 1410 reads *1, 28* at 190 dpi, TEI the same); A6 Ep VI *(Hebr. X, 13)* for *Horrendum est incidere in manus Dei viventis* (Heb. 10:31; plate at 1414 *x, 13*, TEI the same). Neither is Migne's alone to answer for in our file: plate = TEI.

**Editorial brackets (non-markers):** A4 VII *[Ervisium]* (Migne's/Martene's correction in the head: *ad Ernestum [Ervisium]*; the TEI and the plate agree); A6 *[obliviscitur]* (Ep V) and *[ad]* (Ep VII) = the editor's supplied words (Pattern 19: not ours).

## 2. A8 Walter (Bulaeus's excerpts): recurring terms

| Latin (stem) | A8 | note |
|---|---|---|
| homo / hominis / humanitas | 460 | *homo assumptus*, *humanitas* (the quarrel is whether *humanitas* is "something"); *Deus factus est homo* |
| persona | 175 | the heart of the book: *persona* of the Word, *persona composita* (the heretics' claim), *persona Verbi* |
| natura | 142 | *natura humana / divina*; *naturam assumpsit*; "nature not a person" |
| Christus | 296 | |
| anima | 132 | *anima rationalis et caro* |
| Verbum | 126 | the Word (divine) |
| caro / carnis | 112 | |
| corpus | 100 | |
| aliquid | 97 | **the technical term**: *Christus est aliquid? non est aliquid secundum quod homo* (the nihilianist question, *Christus non est aliquid*); keep "something" and see GLOSSARY |
| haeres- / haereticus | 88 | *haeresis*, *novi haeretici*, *Manichaei*; the speaker labels |
| assum- (*assumere, assumptus, assumptio*) | 82 | *homo assumptus*, *assumens*, *assumptum* |
| substantia | 78 | E3 translation-style ruling *substantia / persona* = substance / person (`translation-style.md`, ~line 431) |
| unit-/unio | 63 | the *unio* of anima and corpus, of divinity and humanity |
| divinitas | 52 | |
| Trinitas | 33 | *quaternitas* (the charge) |
| sacramentum | 32 | altar (Berengar), incarnation |
| compositum | 22 | *ex anima et corpore*; the heresy: Christ a composite of two or three |
| dialectic- | 17 | *dialectici*, *Aristoteles*, *Hortensius sensibile individuum* (Categories) |

**Speaker labels printed** (small caps): HAERESIS ~12, CATHOLICA (also *CATHOLICA EXPOSITIO*) ~23, LOMBARDUS ~6, PETRUS / PETRUS PICTAVINUS ~5: Bulaeus's own dramatisation of Walter's refutation (the heretic's thesis, then Walter's reply); keep as labels.

**Voices.** (a) Bulaeus's own Latin (the opening of each book, the capitula lists, the linking sentences, the epilogue at 1172); (b) Walter's text, in « » (138 « against 58 » printed: the plate opens each paragraph with « and closes sparingly; keep as printed); (c) quotations inside Walter (Augustinus 32, Hieronymus 13, Leo papa 6, Bernardus 7, Athanasius 5, Joannes Damascenus 5, Boethius, Anselm, Ambrose, Hilary, the Councils of Ephesus (Chalcedon DCCCXXX bishops), Alexander III, Innocent II's bull *Innocentius episcopus*, Eugenius III, Eutyches' decree, Nestorius, Arius, the Manichees), mostly italic (494 italic spans in 17.5K words).

**Opponents named:** *Petrus Abaelardus*, *Petrus Lombardus*, *Petrus Pictavinus*, *Gilbertus Porretanus* (Walter's "four labyrinths"), *Willielmus de Conchis* (atoms), *Joannes Damascenus* (here treated as a heretic: A8 4, ch. 13).

**Scripture and quotation (A8).** 120 `[n:]` notes: **about 7 per 1,000 words**, almost all bare Scripture locators (*Joan. I; Matth. IV*), plus 3 non-locator attributions (*D. ATHAN. in Symb.*, *Offic. Eccl.*, *lib. De conceptu virginali; serm. in Assumptione ejusdem*). 5 inline chapter references *(C. 2.), (C. 13.), (C. 14.), (C. 15.)* are Bulaeus's pointers to Walter's chapters (in the TEI). Two editorial brackets *[abs]* (1167) and *[ad]* (1169).

**Greek:** none in Greek script. Greek loanwords, Latin-printed: *omousion* (2, italic: *unius et ejusdem substantiae*), *Theotocon*, *Christotocon*, *Theophoron* (*id est Deiferum*), *hypostasis*, *syllogismus*, *Aristoteles' Praedicamenta*. Keep as printed, gloss only where the plate glosses.

**Verse:** one hexameter fragment at 1155-6 (*Constat ergo ex praemissis illam quae [Primam] / Nec similem visa est nec habere sequentem*): the quotation (Sedulius, *Carmen paschale* II 68, from memory, unverified) is set with its first word displaced on the plate itself.

**Structure.** Each book opens with Bulaeus's list of capita (Lib I 18 items, Lib II 8, Lib III 15, **Lib IV printed as "decem et octo" but 26 items listed**: the plate's own discrepancy, kept) then excerpts: Lib I 1,173 w; Lib II 5,200 w; Lib III 6,058 w; Lib IV 5,014 w (setup counts, alphabetic, headings excluded: see CROSSWALK).
