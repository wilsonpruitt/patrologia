# CENSUS: E8, Eriugena's Latin for the Dionysian key terms (setup, 2026-12-09)

**MECHANICAL CENSUS.** Regex counts over `src/latin/9184/*.md` (the 49 chunks, cols 1025-1194C), body of each work only (CH, EH, DN, MT, Ep.; the Testimonia, dedicatory verses, Praefatio, title blocks and capitula tables are EXCLUDED). Words counted by stem, case-folded, no lemmatiser: a stem hit is an occurrence of a form, not proof of a sense. The Greek column "expected Greek" is **assumed from Eriugena's known habit and the Greek stems below, NOT aligned**: no word alignment was run. The Greek-side counts are stem counts over `src/greek/dionysius-*/` (accents and final sigma folded), which are the Greek words in OUR Greek text, not necessarily the ones Eriugena had before him. Mark every row "to confirm at the stint" until a stint has met the passage.

Latin body words by work: CH 10,166 · EH 13,772 · DN 21,340 · MT 1,261 · Ep. 5,653 (= 52,192; the rest of the 56,159 is Testimonia 1,322, verses and Praefatio 1,389, front matter 1,000+, verses on Rome 93). Greek words (our text): CH 13,753 · EH 19,087 · DN 27,462 · MT 1,585 · Ep. 7,607; Latin runs at ≈0.74 of the Greek.

Authority order for E22: `translation-style.md` E4 (fixed vocabulary) and E14-E28, then `translate/eriugena-e3-ierarchia/GLOSSARY.md` (BINDS: the E3 lemmata ARE this Latin version of CH and the Latin Dionysian terms), `translate/eriugena-versio-ambiguorum/GLOSSARY.md`, the E1 *Mystica* BLIND-FIXES, then our Greek `translate/dionysius/GLOSSARY.md` §§ 1-27. The E22 test: would a translator with no Greek in view accept our Greek word for this Latin word? Yes: shared. No: his word, pair recorded.

## 1. Latin key terms (counts: CH / EH / DN / MT / Ep. / total)

| Latin term (stem) | expected Greek (assumed) | CH | EH | DN | MT | Ep. | total | our Greek English | E22 proposal |
|---|---|---|---|---|---|---|---|---|---|
| superessential* | ὑπερούσιος -ως/-ότης | 22 | 6 | 72 | 8 | 10 | 118 | superessential (§1) | SHARED. Same word both sides (E3 GLOSSARY, E4). Greek ὑπερούσι* stems: 127 vs 118 Latin. |
| supersubstantial* | ὑπερούσιος (variant) | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| super- compounds (other) | ὑπερ- epithets | 78 | 45 | 143 | 18 | 42 | 326 | super- calque (§1) by Greek word | Latin-led: render each *super-X* as the English calque "super-X" (E3 rule for coinages: Latin-letter calques -> English calques of the same shape). Pairs to rule: *supermundanus* / ὑπερκόσμιος; *supercaelestis* / ὑπερουράνιος; *superpositus, supercollocatus* / ὑπερκείμενος ("lie above" §1, E3 "superplace"); *supereminens* / ὑπερέχων; *superlucens* / ὑπέρφωτος ("superluminous" §1; E1 keeps "superlucent": ruled exception); *supernaturalis* / ὑπερφυής ("marvellously" §1: ruled by Latin). |
| theophania | θεοφάνεια | 4 | 3 | 2 | 0 | 0 | 9 | theophany (E4, E3) | SHARED. |
| ierarchia/hierarchia | ἱεραρχία | 71 | 138 | 4 | 0 | 3 | 216 | hierarchy §5 | SHARED; Floss spelling stays in Latin. |
| ierarcha | ἱεράρχης | 1 | 1 | 0 | 0 | 0 | 2 | hierarch §5 | SHARED. |
| thearchia/thearchic* | θεαρχία / θεαρχικός | 15 | 14 | 8 | 0 | 0 | 37 | thearchy / thearchic §5 | SHARED; E3 "-archy" family. |
| ordo | τάξις / διάκοσμος | 54 | 100 | 40 | 1 | 22 | 217 | order §5 | SHARED ("order", capitalised only as the name of an order). |
| virtus | δύναμις / ἀρετή / ἰσχύς | 107 | 68 | 133 | 3 | 16 | 327 | δύναμις power; ἀρετή virtue; the order Virtues §5 (Δυνάμεις) | SHARED by sense with E3 GLOSSARY three-way rule: power / virtue / Virtues (order). NB the Dionysian Greek order name Δυνάμεις = Latin *Virtutes*: "Virtues" on both sides; *virtus* in the Virtues-passage = "power" (E3 ruling for CH 0196B-0197A applies verbatim to CH 9). |
| essentia | οὐσία | 69 | 33 | 86 | 3 | 9 | 200 | οὐσία essence §4 | SHARED "essence". Latin 200 vs Greek οὐσι* 690: Eriugena renders many οὐσία forms otherwise (*esse*, *substantia*, *subsistentia*): expect [gr:] pressure at those sites. |
| substantia | οὐσία / ὑπόστασις / ὕπαρξις | 4 | 6 | 30 | 0 | 0 | 40 | (Greek: οὐσία / ὑπόστασις / ὕπαρξις) | LATIN-LED "substance" (E1 exception; E4 doctrinal marker). Pair recorded; not harmonised to "essence". |
| subsisto/subsistentia | ὑφίστημι / ὑπόστασις | 8 | 15 | 28 | 0 | 5 | 56 | ὑφίστημι / ὑπόστασις (not yet ruled in §4) | Latin-led "subsist-"; OWED row. |
| bonitas | ἀγαθότης | 6 | 17 | 39 | 1 | 15 | 78 | ἀγαθότης goodness §4 | SHARED "goodness". |
| processio | πρόοδος | 6 | 3 | 21 | 0 | 2 | 32 | πρόοδος (ruled in DN §18) | SHARED "procession" if §18 agrees; confirm at S5. |
| unitas / unio / adunatio | ἑνότης / ἕνωσις / ἑνοποίησις | 10 | 18 | 83 | 2 | 2 | 115 | ἑνότης oneness; ἕνωσις union §4 | Latin-led where E3 rules: *adunatio* "unification" (E3 round 1), *unitas* "unity"/"oneness" by sense; OWED: pick one of oneness/unity for *unitas*. |
| unifica- / unitiv- | ἑνοποιός / ἑνωτικός | 7 | 9 | 8 | 0 | 0 | 24 | ἑνοποιός / ἑνωτικός (§§ DN) | E3: "unifying". Confirm. |
| deificatio / deiform* | θέωσις / θεοειδής | 55 | 94 | 36 | 0 | 12 | 197 | θέωσις deification; θεοειδής godlike/deiform (see §§10,13) | SHARED "deification"; *deiformis* "deiform" (E3, E6 §1). Latin 197 vs Greek θέωσις only 13: Eriugena renders the θεο- compounds with *deif-/deiform-*. |
| caligo | γνόφος | 0 | 1 | 2 | 6 | 1 | 10 | γνόφος gloom §2 | SHARED "gloom". Latin only 10 vs Greek γνόφ* 8: matched. |
| tenebrae | σκότος | 1 | 2 | 5 | 3 | 3 | 14 | σκότος darkness §2 | SHARED "darkness". |
| ignorantia | ἀγνωσία / ἄγνοια | 1 | 5 | 9 | 4 | 6 | 25 | ἀγνωσία unknowing §2 | LATIN-LED "ignorance"; the Greek-page "unknowing" is the ruled exception (§2 says so). |
| negatio | ἀπόφασις / ἀφαίρεσις | 1 | 0 | 2 | 0 | 0 | 3 | ἀπόφασις negation §3 | SHARED. |
| affirmatio | κατάφασις | 0 | 0 | 0 | 2 | 0 | 2 | κατάφασις affirmation §3 | SHARED. |
| ablatio | ἀφαίρεσις | 1 | 0 | 7 | 9 | 0 | 17 | ἀφαίρεσις removal §3 | LATIN-LED "ablation" (ruled exception §0, E1). |
| positio / thesis | θέσις | 1 | 2 | 4 | 8 | 0 | 15 | θέσις positing §3 | LATIN-LED "position" (ruled exception §0, E1). |
| eloquia | λόγια | 35 | 67 | 67 | 3 | 11 | 183 | τὰ λόγια oracles §3 | SHARED "oracles". (Greek count λογι* 391 includes λογικός/λόγος stems: not comparable.) |
| theologia | θεολογία | 31 | 13 | 60 | 12 | 15 | 131 | θεολογία theology §3 | SHARED. |
| symbolum | σύμβολον | 14 | 47 | 10 | 3 | 20 | 94 | σύμβολον symbol | SHARED (E4: never "sign"). |
| mysterium | μυστήριον | 7 | 19 | 2 | 2 | 5 | 35 | μυστήριον mystery | SHARED (E4). |
| sacramentum | μυστήριον / τελετή | 0 | 1 | 0 | 0 | 0 | 1 | (Greek: τελετή / μυστήριον) | Latin-led "sacrament" (E4); 1 hit: Eriugena mostly renders τελετή otherwise (*teleta*, 44; *consummatio*, 106; see below). |
| mysticus / mystic* | μυστικός | 8 | 12 | 8 | 5 | 5 | 38 | μυστικός mystical | SHARED. |
| theoria / theoric* | θεωρία | 1 | 8 | 2 | 0 | 1 | 12 | θεωρία contemplation (Maximus; §0) | TWO LATIN WORDS, TWO ENGLISH: *theoria* italic (E4) 12; *contemplatio* "contemplation" 90 = our Greek word. E22 test passes for *contemplatio*; *theoria* keeps his Greek-letter word. |
| contemplatio | θεωρία / ἐποπτεία | 21 | 46 | 16 | 2 | 5 | 90 | θεωρία contemplation | SHARED "contemplation". |
| manuductio | χειραγωγία | 4 | 7 | 4 | 0 | 3 | 18 | χειραγωγία (EH/CH, ruled in §§10,13) | E3: "manuduction". Confirm against §§10/13 wording ("guidance by the hand"?): OWED check. |
| anagoge | ἀναγωγή | 11 | 15 | 0 | 0 | 0 | 26 | ἀναγωγή leading-up §4 | LATIN-LED loan-word "anagoge" (ruled exception §0; E3). |
| purgatio | κάθαρσις | 34 | 37 | 3 | 1 | 3 | 78 | κάθαρσις (CH/EH §§10,13) | SHARED "purification" if §§10/13 say so; confirm at S1/S3. |
| illuminatio | φωτισμός / φώτισμα | 47 | 24 | 11 | 0 | 1 | 83 | φωτισμός / φώτισμα illumination (EH §13) | SHARED "illumination"; Latin 83. |
| perfectio | τελείωσις / τελετή | 28 | 65 | 30 | 1 | 12 | 136 | τελείωσις / τελετή (EH §13) | Latin-led by sense; OWED check against §13 (the EH Greek renders τελετή "rite"? Eriugena: *teleta*/*consummatio*/*perfectio*). |
| intellectus | νοῦς / νόησις | 63 | 44 | 77 | 5 | 9 | 198 | νοῦς mind; νόησις intellection §3,Maximus | Latin-led per E3 GLOSSARY: intellect(s) / understanding. Pair recorded ("mind" is the Greek word). |
| intelligibilis | νοητός | 1 | 2 | 3 | 6 | 1 | 13 | νοητός intelligible | SHARED. |
| sensibilis | αἰσθητός | 10 | 15 | 17 | 8 | 3 | 53 | αἰσθητός sensible | SHARED. |
| causa | αἰτία / αἴτιον | 23 | 5 | 146 | 8 | 11 | 193 | αἰτία cause §4 | SHARED. |
| participatio | μετουσία / μέθεξις | 37 | 47 | 96 | 0 | 5 | 185 | μετουσία / μέθεξις / μετοχή (DN §18-23) | Check §§18-23 wording; "participation" natural for the Latin. |
| amor | ἔρως | 5 | 7 | 39 | 0 | 2 | 53 | ἔρως (DN 4, ruled in §§18-20: "yearning"? check) | OWED: read §§18-21 for ἔρως; Latin *amor* 53 (vs ἔρως 218 in Greek: Eriugena uses *amor* AND *dilectio/caritas* (20, ἀγάπη 37) AND *dilectio* for ἔρως variably). |
| dilectio / caritas | ἀγάπη | 0 | 6 | 12 | 0 | 2 | 20 | ἀγάπη (§§18-21) | OWED with *amor*. |
| exstasis | ἔκστασις | 0 | 0 | 1 | 0 | 0 | 1 | ἔκστασις ecstasy (Maximus row) | Latin has the Greek-letter word once; Eriugena's usual is *excessus* (1 in MT) and the Latin-letter transcription. OWED check at S6 (DN 4). |
| providentia | πρόνοια | 9 | 2 | 29 | 0 | 6 | 46 | πρόνοια providence | SHARED. |
| similitudo | ὁμοιότης / ὁμοίωσις | 25 | 15 | 21 | 2 | 3 | 66 | ὁμοιότης / ὁμοίωσις likeness | E3: "likeness" for *similitudo*; SHARED with E3, check §§10-11. |
| dissimil* | ἀνόμοιος | 22 | 5 | 9 | 1 | 1 | 38 | ἀνόμοιος unlike (CH 2) | Latin-led "unlike" / "dissimilar" by E3; OWED: CH 2 is the *dissimilia symbola* chapter, rule at S1. |
| imago | εἰκών | 25 | 29 | 8 | 1 | 3 | 66 | εἰκών image | SHARED "image". |
| forma | μορφή / εἶδος | 20 | 9 | 20 | 4 | 3 | 56 | μορφή shape; εἶδος form §3 | Latin-led: *forma* = both; E22: the Greek pair stays two English words where the Latin splits (*forma* vs *species*/*figura*); *species* E4 "sight" vs "species": see E3 GLOSSARY. |
| species | εἶδος | 8 | 2 | 10 | 1 | 1 | 22 | εἶδος form | Latin-led (E3: "species"). |
| figura | σχῆμα | 19 | 5 | 8 | 3 | 5 | 40 | σχῆμα figure §3 | SHARED "figure". |
| principium / principalis | ἀρχή | 38 | 37 | 90 | 1 | 5 | 171 | ἀρχή / ἀρχικός primal §4 | Latin-led: "principle"/"primal": E23 does not apply (ἀρχή is not λόγος). OWED. |
| ineffabil* | ἄρρητος / ἄφθεγκτος | 4 | 4 | 18 | 0 | 4 | 30 | ἄρρητος (DN §18: "unsayable"?) | Check §§18-23. |
| ineffabil/innominabil | ἀκατονόμαστος | 0 | 0 | 6 | 0 | 0 | 6 | ἀκατονόμαστος | Check. |
| incomprehensibil* | ἀκατάληπτος | 4 | 1 | 9 | 0 | 0 | 14 | ἀκατάληπτος | Check. |
| invisibil* | ἀόρατος | 26 | 34 | 31 | 7 | 10 | 108 | ἀόρατος invisible | SHARED. |
| immutabil* | ἀμετάβλητος | 5 | 14 | 29 | 0 | 2 | 50 | ἀμετάβλητος / ἄτρεπτος | Check. |

## 2. More Latin terms (second pass)

| Latin | expected Greek | CH | EH | DN | MT | Ep. | note |
|---|---|---|---|---|---|---|---|
| excessus | ἔκστασις | 0 | 0 | 0 | 1 | 0 | ἔκστασις is mostly transliterated *exstasis* (1) or *excessus* (1 in MT); see §1 |
| intellectualis | νοερός | 34 | 28 | 38 | 1 | 3 | νοερός; E3: "intellectual"; our Greek: "noetic" (Maximus row): pair, Latin-led |
| hymn*/laud* | ὑμνέω | 2 | 8 | 12 | 1 | 0 | ὑμνέω; our Greek: "hymn" (never "praise" §3). Eriugena uses *laudo* (138 hits) and *hymn-* (23): Latin-led, E22: "praise" for *laudo*, "hymn" for *hymn-*: TWO words stay two |
| laudo | ὑμνέω/αἰνέω | 16 | 35 | 79 | 3 | 5 | see above |
| supernaturalis | ὑπερφυής | 3 | 0 | 12 | 1 | 10 | ὑπερφυής (in §1 "marvellously") |
| supermundanus | ὑπερκόσμιος | 22 | 17 | 10 | 0 | 1 | ὑπερκόσμιος |
| supercaelestis | ὑπερουράνιος | 7 | 7 | 9 | 0 | 0 | ὑπερουράνιος |
| supereminens | ὑπερέχων / ὑπερεξηρημένος | 9 | 1 | 19 | 0 | 4 | ὑπερέχων |
| superprincipalis | ὑπεράρχιος | 5 | 0 | 3 | 0 | 1 | ὑπεράρχιος |
| superpositus | ὑπερκείμενος | 17 | 6 | 14 | 3 | 2 | ὑπερκείμενος |
| divinitas | θεότης/θειότης | 10 | 9 | 22 | 0 | 3 | θεότης / θειότης ("Godhead" / "divinity" §4); *deitas* = θεότης |
| deitas | θεότης | 0 | 1 | 14 | 0 | 2 | θεότης "Godhead" |
| sacerdos | ἱερεύς | 19 | 149 | 3 | 1 | 28 | ἱερεύς: EH dominates (149) |
| episcopus/pontifex | ἀρχιερεύς | 0 | 7 | 1 | 0 | 2 | ἀρχιερεύς ("high priest"?) vs *ierarcha* 2: Eriugena's *pontifex* answers ἀρχιερεύς; OWED |
| ineffabilis/inenarrabilis | ἄρρητος | 0 | 0 | 1 | 0 | 1 | ἄρρητος |
| incognitus/ignotus | ἄγνωστος | 5 | 3 | 12 | 1 | 2 | ἄγνωστος unknown §2 |
| nihil/non ens | μὴ ὄν | 3 | 2 | 28 | 1 | 4 | μὴ ὄν; the printed Greek *ὄν* occurs 77 times in the Latin (see §3) |
| ens/entia | ὄν/ὄντα | 0 | 1 | 5 | 3 | 4 | ὄντα beings §4 |
| esse (essentia) / existentia | ὕπαρξις | 11 | 17 | 248 | 11 | 12 | *exist-/substitut-* (248 in DN): his word for ὑπάρχω/ὕπαρξις; Latin-led |
| ratio | λόγος | 22 | 8 | 70 | 0 | 4 | λόγος: E23: "reason"; never "principle" |
| verbum | λόγος | 2 | 5 | 24 | 8 | 8 | λόγος: E23 |
| sermo | λόγος | 6 | 0 | 8 | 4 | 0 | λόγος: E23 |

## 3. EH rite vocabulary (the Latin words for the rites)

| stem | CH | EH | DN | MT | Ep. | note |
|---|---|---|---|---|---|---|
| telet* | 7 | 36 | 0 | 0 | 1 | τελετή: *teleta* (Latin-letter coinage) |
| consummat* | 5 | 90 | 10 | 0 | 1 | τελείωσις / τελετή: *consummatio* is his main word in EH |
| photism*/photis* | 0 | 4 | 0 | 0 | 0 | φώτισμα (EH 2 "photisma", transliterated, in the chapter title) |
| synax* | 0 | 11 | 0 | 0 | 0 | σύναξις transliterated |
| sacrific*/hosti* | 3 | 47 | 0 | 1 | 1 | |
| mystagog* | 0 | 0 | 0 | 0 | 0 | μυσταγωγία has no Latin-letter twin: see *traditio*, *mysterium* |
OWED at S3 (EH round 1): one English for *teleta* / *consummatio* / *perfectio* (our Greek §13 rules τελετή / τελείωσις / μύησις); *synaxis* and *photisma* carried as the Latin writes them (E24), with one note at first use.

## 4. Greek in the Latin (E3/E24)

113 Greek-script tokens, 39 distinct, from `<foreign>`: ὄν in six accent-forms (77 hits, the bulk is DN 4 on "the evil is neither ὄν nor from ὄν"), ἐπέκεινα (3), καταφατικαὶ/ἀποφατικαἰ (the MT 3 head; ἀποφατικαἰ has a TEI letter slip), the dedicatory verses (σπένδω, τέχνας, σταθμῷ, σοφός, σταυρῷ, Ἀτθιδα, Κεκροπίδας, ἀρχιερεύς, Ἀρχῶν, ἀρχαγγέλων, χορῶν, ἀγγέλων, τηλαυγῶν, τάξις), and in the prose θεαρχίας, συνάξεως, τελετὴν, θεωρίαν, ἱερουργίαν, ὁμόθεον, ὁμάγαθον, δαίμονας, ἀφθεγξίαν, Σκεῦα, Ἑλλήνας, ὀξὺ. Each stays Greek per E3, in the case written; ὄν is the one real glossary item (it is the Greek of DN 4.19-35 that Eriugena left untranslated: render "ὄν", the Latin gloss beside it where he gives one). Greek tokens inside Floss's VL/NOTAE are not in this count.

## 5. The super- coinages (top forms, whole text)

superessentialiter 37 · superessentialis 26 · superessentialem 20 · supermundane 16 · superessentiale 16 · supermundalium 9 · supernaturaliter 9 · superessentiali 9 · supercaelestium 8 · supereminenter 7 · supereminens 6 · supereminentem 6 · supermundanis 6 · superprincipale 6 · supermundana 5 · superpositam 5 · supercaelestibus 5 · supernaturalis 5 · superantem 5 · … ≈190 further forms, long tail of Eriugena-only coinages: *superlucentem*, *superdeus*, *supermanans*, *superplenitudo*, *superunitam*, *superincognitae*, *supersapiens*, *superextentum*, *supergrediens*, *superadventus*, *superfirmata*, *supercollocatum*. Total other-than-*superessential* super- compounds: 326. Our Greek ὑπερ- stems: 777. The rule for coinages is E3 GLOSSARY round 2-3 ("English calque of the same shape"); **the stints do not harmonise Latin super- coinages to the Greek-page words**: they take the E3 shape.

## 6. Greek stems in OUR Greek text (CH / EH / DN / MT / Ep.), for the cross-check

| stem | CH | EH | DN | MT | Ep. |
|---|---|---|---|---|---|
| ὑπερούσι* | 23 | 6 | 77 | 8 | 13 |
| ὑπερφυ* | 3 | 0 | 17 | 1 | 9 |
| ὑπερκοσμ* | 23 | 18 | 11 | 0 | 1 |
| ὑπερουρανι* | 9 | 8 | 9 | 0 | 1 |
| ὑπερκειμ* | 15 | 4 | 4 | 3 | 2 |
| ὑπερέχ*/ὑπεροχ* | 6 | 1 | 48 | 5 | 8 |
| θεαρχ* | 59 | 84 | 34 | 0 | 3 |
| ἱεραρχ* | 104 | 238 | 6 | 0 | 7 |
| γνοφ* | 0 | 0 | 1 | 7 | 1 |
| ἀγνωσ* | 0 | 3 | 6 | 3 | 3 |
| θεωσ* | 0 | 7 | 6 | 0 | 0 |
| θεοφαν* | 4 | 3 | 5 | 0 | 1 |
| σκοτ* | 1 | 2 | 6 | 4 | 4 |
| λογια | 80 | 121 | 147 | 16 | 27 |
| εκστασ* | 0 | 0 | 1 | 1 | 2 |
| προοδ* | 6 | 3 | 21 | 0 | 1 |
| ἀγαθοτ* | 5 | 18 | 49 | 3 | 14 |
| ενοτ*/ενωσ* | 17 | 13 | 85 | 2 | 3 |
| νοερ* | 34 | 30 | 36 | 1 | 3 |
| νοητ* | 28 | 37 | 52 | 7 | 12 |
| αιτι* | 28 | 6 | 152 | 8 | 14 |
| ουσι* | 175 | 128 | 316 | 21 | 50 |
| μετοχ*/μετουσ* | 25 | 34 | 37 | 0 | 3 |
| ερως* | 35 | 115 | 68 | 0 | 7 |
| αγαπ* | 0 | 12 | 20 | 0 | 5 |
| αποφασ* | 2 | 0 | 3 | 3 | 1 |
| καταφασ* | 1 | 0 | 0 | 5 | 1 |
| αφαιρεσ* | 0 | 0 | 7 | 9 | 0 |
| θεσις | 2 | 6 | 2 | 4 | 0 |
| θεωρ* | 23 | 46 | 16 | 1 | 3 |
| συμβολ* | 14 | 47 | 11 | 3 | 20 |
| τελετ* | 18 | 64 | 2 | 0 | 2 |
| μυστηρι* | 5 | 18 | 2 | 1 | 5 |
| καθαρσ* | 38 | 36 | 5 | 1 | 2 |
| φωτισμ* | 8 | 20 | 2 | 0 | 4 |
| τελειωσ* | 14 | 61 | 12 | 0 | 3 |
| δυναμ* | 108 | 69 | 147 | 4 | 13 |
| αρετ* | 2 | 10 | 7 | 0 | 2 |
| ταξισ/ταξεισ | 36 | 49 | 19 | 2 | 10 |
| μανουδ/χειραγωγ* | 4 | 9 | 4 | 0 | 3 |
| ἀναγωγ* | 55 | 86 | 24 | 0 | 7 |
| ομοιοτ* | 30 | 15 | 16 | 2 | 1 |
| ανομοι* | 21 | 5 | 9 | 1 | 1 |
| εικον* | 22 | 27 | 8 | 0 | 4 |
| ὑπερ- (all) | 155 | 81 | 399 | 45 | 97 |
| ΗΥΠΟΣΤ | 5 | 16 | 56 | 0 | 3 |

## 7. What the census says about the glossary

1. **Most Dionysian terms are already shared**: superessential, theophany, hierarchy, thearchy, orders, gloom, darkness, negation, affirmation, oracles, theology, symbol, mystery, contemplation (for *contemplatio*), cause, image, figure. They are settled by E3 + our Greek §§1-5: nothing to rule.
2. **Ruled exceptions to carry as they stand**: *ablatio* "ablation", *positio* "position", *ignorantia* "ignorance", *anagoge* "anagoge", *substantia* "substance", *theoria* italic.
3. **OWED rulings (the stints propose, the coordinator rules after round 1):** *unitas*; *subsistentia*; *amor / dilectio / caritas* against ἔρως / ἀγάπη (DN 4); *teleta / consummatio / perfectio* (EH); *intellectus* family against "mind / noetic"; *principium / principalis*; *pontifex* vs *ierarcha*; *participatio*; *excessus / exstasis*; *laudo / hymnus*; *existentia / substitutio* (DN); *ineffabilis* family.
4. **Where the Latin parts from the Greek** (the E19 `[gr:]` sites) cannot be censused mechanically here. The best predictor from this census is the substitution of a Latin word for two or more Greek words: *essentia* 200 + *substantia* 40 + *subsistentia* 56 + *existentia* ≈250 against οὐσι* 690 + ὑπ- stems 80; and *deif-*/*deiform-* (197) against θέωσις (13).
5. **E3 GLOSSARY is the first source for CH vocabulary**: the E3 lemmata quote this very version of CH. E8 S1/S2/S3 read it and use E3's ruled English for every lemma-identical phrase; where the E8 Latin chunk and an E3 lemma disagree (Floss printed the lemma separately), the disagreement is a crux, not a licence to vary.
