# ENGLISH FIXES — Maximus *Acta* (PG 90.109–222), after the image check, pass 2 and the apparatus (coordinator 2026-12-07; Opus fixer)

Edit ONLY `ac-001.en.md` … `ac-019.en.md` in `~/patrologia/translate/maximus-acta/` (English + `## Notes`; never the `## OCR` tables). Targeted Edits; preserve every other word;
renumber a file's notes in order if you add or remove one (markers and definitions; every marker stays in its sentence). Read `CARD.md`, `CARD-LATIN.md`, `GLOSSARY.md` and `SWEEP.md` first
(the sweep's term rulings stand). For each item, read the source in the scaffold `ac-0NN.md` (find the tag) and the verdict in `IMAGE-CHECK.tsv` (Greek) or `IMAGE-CHECK-LATIN-ac-0NN.tsv`
+ `verify/LATIN-PASS2.tsv` (Latin); **the plate verdicts are FINAL** (columns: sheet slot chunk tag printed reading kind verdict comment; `plate=` in the comment is what Migne prints).
The apparatus is in `notes/result-{1..5}.jsonl` (Migne's foot notes, transcribed from the plate). The Latin edges are in `verify/LATIN-EDGES.tsv` (plate text in column 5).
**No images, no web, no agents, no other files** (the coordinator settled the plate questions below).
Final message: each item, what you changed (old → new, chunk and section) or why nothing; any place where the printed text does not construe; and a short list for Wilson's reading.

**Standing rules.** The English follows what Migne PRINTS. A `P` verdict withdraws the translator's reading: the English goes back to the printed word (drop any note that argued for the
withdrawn reading, or turn it into «Migne prints X»). An `M` verdict = Migne's misprint: the English follows the SENSE, and a T note says «Migne prints *X*» only where a note already discusses
the word or the misprint changes the meaning. `[w9284: …]` = words supplied from PL 129 (Anastasius's *Collectanea*, the second witness): **a fill the plate confirms loses the brackets and
any «not read at the plate» wording** (it is now Migne's text); **a fill the plate does not print comes out**, with its note. A `[?]` that the plate now settles is replaced by the plate's
words. Never invent: where the plate leaves a gap, the gap stays.

## A. The Latin column edges, seams and PL 129 fills (the plate text is in `verify/LATIN-EDGES.tsv`; all READ by the coordinator or the readers)

1. **ac-013, p0090 L top** — LOST line «ad Theodosium presbyterum Gangrensem et mona-|chum, in sancta Christi nostri civitate constitutum (a).»: the English must carry «to Theodosius,
   priest of Gangra and monk, settled in the holy city of our Christ» where the scaffold's text begins. Note (a) on this page (`result-3`: «Num Antiochiæ, quæ sic Θεόπολις dicta?»)
   → T note: «Migne's note asks whether this is Antioch, which was called Theopolis.»
2. **ac-013, p0090 R top** — LOST «cimo namque Kalendarum Augustarum deducti sumus utrique per jussionem tunc principis…»: the date is «Quintodecimo … Kalendarum Augustarum» (L foot
   «Quintodé-» + R top «cimo»): **«on the fifteenth day before the Kalends of August» (18 July)**; there is NO «die» on the plate (L1 reader). Replace «on the fifteenth [?]» and anything
   the translator guessed. Note call (b) at «dictæ» (p0090.R.17 «quintæ»): note «Male Sirm. quintodecimæ.» → T: «Migne's note: Sirmond wrongly reads *quintodecimæ*.»
3. **ac-014, p0091 L top** — LOST «receptum a jam memorato castro Phustuensium. Et post annum…»: «received from the aforementioned fort of the Phustuenses. And after a year…».
4. **ac-014, p0091 L foot / R top** — **«qui cimiliarcha sanctissimæ illius Ecclesiæ fuit, venientem in hanc regionem»**: «who had been cimeliarch of that most holy Church, coming into
   this country». Out: «when he came[?]» and n.10's guess «qui cum venit». T note: cimeliarch = keeper of the church's treasures/plate. (Plate prints «præbyteri», sic, at L foot: M, no note.)
5. **ac-015, p0098 L foot → R top** — the long PL 129 fill (n.21) IS on the plate, but read it as printed: «operationem dogmatizant, eos qui sibi consone non confitentur anathematizantes,
   liquido, et absque ullo tegente velamine sanctos prophetas et apostolos…»: **no «thus» (taliter is NOT printed)**, «clearly, and without any covering veil». The fill loses its brackets.
6. **ac-015 end / ac-016 start, p0098 R foot** — LOST «-lantur. Hi vero, qui simul cum duabus voluntatibus et operationibus, quæ a sanctis Ecclesiæ Catholicæ institutoribus pie in
   Salvatore nostro Christo…»: «propa-|lantur» = **«are made public»** (ac-015's «are open-[?]» n.26 → «are made public» / «are divulged», ONE word across the seam: render it at the end of ac-015,
   and ac-016 opens with «But those who, together with the two wills and operations which were piously [taught] by the holy founders of the Catholic Church in our Saviour Christ…»
   (read ac-016's opening and join it to what follows; drop the «[?] are said» opening and n.1's doubt).
7. **ac-017, p0100 L foot** — LOST «cuncta produxit et mortuos suscitat, ex hujuscemodi crudelitate ipsorum et tanto sanguinis fluxu,»: «who from nothing brought forth all things and
   raises the dead, from such cruelty of theirs and so great a flow of blood» — replace «that they should be [?],[^9]». **Nothing is lost before «cauterio»** (L2: the left column runs into
   these lines and the right column opens «cauterio»): drop the [?] there.
8. **ac-017, p0100 R foot** — LOST «et invisibili expedite penitus et sine prohibitione lo-|quebatur»: «and with the invisible [tongue] he spoke readily, entirely and without hindrance»
   (L2: p0101.L.01 «lo-|quebatur» R). Replace «and [?],[^11]».
9. **ac-017, p0101 L foot / R top** — «ibidem, quam in duobus exsiliis suis, Trapezunti videlicet et Mezembriæ patratis, plurimisque conversis ad fidem et illuminatis»: the n.19 fill is
   confirmed (drop its brackets); R top: «… performed both there and in his two exiles, namely at Trebizond **and Mesembria**, and very many converted to the faith and enlightened».
   Replace «[?] and performed, [and many conver]ted». (Mesembria: printed «Mezembriæ»: T note at first use; elsewhere the work prints Μεσημβρία.)
10. **SEAM ac-017 / ac-018 (cols 196/197)** — «multa sanctorum opuscula dignatus est nobis exhi-» is the LAST line of col 196 = the END of ac-017; col 197 opens «bere, qui … illuc ad
    visitationem et ado-[rationem] pergebamus». So: ac-017 must END «…who also with his own hand deigned to show us many works of the saints,» and ac-018's fill «[w9284: deigned to show us
    many works of the saints, to us, who]» must become «[197] to us, who were going there to visit and venerate him» (the words before [197] move to ac-017; the fill brackets go: the plate
    prints them). Read both files' sentences so the clause appears exactly ONCE.
11. **ac-018, p0102 L.51 «tribus»** — the fill is **WITHDRAWN** (L3: the plate prints «in annis et ultra», no numeral): «for years and more» — no «three». Remove the fill and its note.
12. **ac-018, p0102 R top** — «unam semper et solam sanctam catholicam et apostolicam gloriosam … Ecclesiam»: n.9's «sole catholic» is printed: drop the fill's brackets; follow the plate's order.
13. **ac-018, p0103 L top** — «mons super terram non est, difficultatem, et tempus» (the negative is Migne's): drop the brackets and n.21's «not read at the plate».
14. **ac-018, p0103 L foot / R top** — the fills of n.27 and «[w9284: the blessing of our] parents, [as in the] Lord» are printed: drop the brackets. **p0103.R.03 «eorum» WITHDRAWN** (L3: the
    plate prints «Sed et reliquis nil minus concertatoribus»): «And to the rest of the fellow-combatants no less» — remove the fill.
15. **SEAM ac-018 / ac-019 (col 200 foot)** — «IX. Quibus sufficere arbitramur pro magnæ vitæ actibus et præconiis, si qui veritatis et studii amore legere voluerint divina illorum, et
    veraci-» is printed at the FOOT of col 200 = the END of ac-018. Move those words (as English, «IX. We think these things suffice for the acts and praises of their great life, if any, for love
    of truth and of study, wish to read their divine [writings], and truly …») from ac-019 (before [201]) to the end of ac-018, WITH Migne's section number **IX.**, brackets off; ac-019 then
    opens at [201] with the next words. Fix ac-019 n.1 (it says IX is lost: it is not).
16. **Withdrawn fills, Latin pass 1 (the plate does not print them):** ac-013 **p0089.R.03 «sanctum et»** (plate «secundum magnum in theologia Grego-[rium]»: «the second, great in theology,
    Gregory»); ac-014 **p0091.R.13 «(Habac. III,»** (no inline locator: Migne prints «sanitas⁴²),» with «Habac. iii, 8» at the foot: the S note stays, the bracketed text goes); ac-016 **p0099.L.29
    «id»** (plate «substantia, est possibile»); ac-016 **p0099.R.47 «(III Reg. XVIII,»** (foot locator «III Reg. xviii, 26.»: S note stays); ac-017 **p0101.R.25 «et ipsis»** (plate «factis, volentibus»);
    ac-018 **p0104.R.25 «et»** (plate «peccatores sumus servi omnium, qui»). Confirmed fills (brackets off): ac-015 p0097.L.07 «duas», p0098.R.03 «et»; ac-017 p0100.L.05 «quod»; ac-018 p0102.L.02.
17. **The three 9284 fills already removed from the Latin at re-scaffold** (p0089.R.03 «sanctum et», p0098.R.03 «et»→ confirmed above, p0103.R.03 «eorum»): make sure the English matches 14 and 16.
18. **Other Latin edge corrections** (coordinator's plate reads): p0092 L.01 «ut»; p0098 L foot: drop «thus» (= item 5); p0100 «patricius Lazicæ» (the patrician of Lazica); p0100 L.25–27
    «cum ab in-|tus abscissæ fuerint» («when they had been cut off from within»: L2 confirms «ab in-|tus», no line lost); p0101 R top «Mezembriæ» (= 9); **p0070 prints «[xliij]»** (section
    number, apparatus: not rendered; ac-012 n.5 already says so).

## B. Greek plate readings (`IMAGE-CHECK.tsv`, readers A–C; read EVERY P and M row of your chunk, and every `?` whose comment names a reading — the list below is the sense-bearing core)
19. **Negatives all PRINTED, the English stands:** p0093.20 μὴ («ν» = the η's tail); p0086.51 καὶ μὴ ὁμολογοῦντας; p0078.56 οὐ; p0084.33 οὐκ; the ode-3 heirmos «Οὐκ ἔστιν ἅγιος ὁ Κύριος;»;
    οὐ κατεπλάγης ×2 (p0107.47–48, p0113.33–34); the bush «τὴν καιομένην, οὐ φλεγομένην» (p0109.23) / «καὶ μὴ φλεγομένην» (p0109.59); μὴ τραπέντα p0094.46; μὴ γέγονε p0096.25. No change.
20. **p0062.41 ἡμῶν (plate) → the English «our»** (not «your»): ac-002.
21. **p0076.21 «δι᾿ ἐμὲ γενομένου» (P: the plate, and it construes)**: drop the translator's «(κατ᾿ ἐμὲ?)»; English «having come to be on my account»; the Latin *mei similis* can stay in the note.
22. **p0076.23 ἡμῶν (M by reader; Latin *vestrum*)**: keep the English as it is if it follows the sense; T «Migne prints ἡμῶν; the Latin has *vestrum*.» **p0076.28 plate ἀνακύψας** (not ἀνανεύσας): «looking up».
23. **p0081.04 εἴπερ (M; Latin *potius*)**: English follows the sense («rather»), T note «Migne prints εἴπερ; the Latin *potius* needs ἤπερ».
24. **p0083.06–07 plate «προ-|ἵεται» (P: no σ = προΐεται, «lets go, gives up»)**: weigh against the Latin «Occurrit enim mihi cogitanti»; render the printed verb if it construes («I let go …» /
    «it is given up»); if it does not, keep the sense of the Latin and say in a T note «Migne prints προΐεται; the Latin *Occurrit … mihi* renders προσίεται».
25. **p0083.40 no verb on the plate** («Βιζύης ὁ ἐπίσκοπος·»; Latin «tulit Bizye episcopus»): keep «[took away]» in brackets; T: «Migne prints no verb; the bracketed word is from the Latin *tulit*.»
26. **p0085.11–12 plate «τυ[πω]θέντα»** (not συντεθέντα): «formulated / set down as a type» — fit the sense. **p0086.12 εἰρηνεύωμεν** printed. **p0086.45 δύο** (R).
27. **Brackets (Migne's own, now read whole):** p0078.09–12 «[ (a) ΜΑΞ. Εἰπέ μοι … τὴν διάνοιαν αὐτῆς.]» = a SUPPLEMENT from Anastasius's Latin (note (a) «Ex Anast. petita.»): the English keeps
    the passage, in brackets, and its T note says «Migne prints this exchange in brackets; his note says it is supplied from Anastasius.»; the speaker label is **ΜΑΞ.** (MAXIMUS.). The «]» after
    γνωσόμεθα (p0078.06), λέ-] (p0078.52), «φύσις.]» (p0082.30) are NOT on the plate: drop any note that treats them as brackets. p0082.21 «ἀπέφηνε [ἐπέφηνε],»; p0089.10–12 «[Μάξιμον … Ἀναστασίου]»;
    p0083.12–14 parentheses; p0105.16 «ἀνίας [λύπης.]»; p0105.18 «αὐτοῖς [αὐτῶν]» (printed: if the English dropped it, restore the T note); «σκιρήν-|τριον [σκιριτήριον]»; **p0106.09–10 «Ἀναστασίου
    καὶ Μακαρίου [Ἀναστασίου].»** (English follows «Macarius», T note quotes the bracket); «εἰ-|σέδυς [εἰσδὺς]». Every bracket T note begins «Migne prints …».
28. **p0096.03 μεταποιήσει (P)**: the plate prints μεταποιήσει, not μεταπτώσει: English back to «transformation/conversion [of the flesh]»; drop the conjecture.
29. **p0113.37 δεδογμένος (M on sense, read clear)**: English «having received [the radiance]» (δεδεγμένος); T «Migne prints δεδογμένος»; check the Latin of the office if the scaffold has it.
30. **Numerals and headings:** p0094.03 **ΙΗʹ** (not «Πʹ»); p0096.24 «λόγου ζʹ» (the ζ was dropped: «discourse 7»); p0106.04–05 «ἡ αἰώνιος [Χριστοῦ βασιλεία]» («eternal»); p0112.37 «Ὠδ. ϛʹ. Ὁ εἱρμός.
    Χιτῶνά μοι»; the two «Θεοτ.» headings (p107, p114) are theotokia (not «in Dειρ.»); p0114.15–16 «ΕΞΑΠΟΣΤΕΙΛΑΡΙΟΝ.» printed clean; tones Ἦχος as printed.
31. **Restored lines (RESTORED-LINES.tsv), confirmed at the plate:** p0070 head two lines (ac-003), p0081 after .43 «καθὼς οἱ Πατέρες εἰρήκασι.» (ac-006), p0113.35 «ριον.» (ac-011): the sweep
    has already dropped the doubt wording; check only.

## C. Latin plate readings (`IMAGE-CHECK-LATIN-ac-0NN.tsv`, readers L1–L3; read EVERY P and M row of your chunk)
32. **ac-012:** p0070.L.14 **no «in»**: the OCR's «δὴ» is note call (b) «Mollienda versio, si Græca suppeterent.» → «established [in?]» becomes «established an immovable definition», and a T note gives
    Migne's note: «Migne's note: the version needs softening, if the Greek were to hand.» p0071.R.20 «sortiantur Omnibus» (capital, no comma: a sentence break). p0071.R.28 «qui præter» (M: sense quid).
33. **ac-013:** p0089.L.04 «confundis» (not «de»); p0090.L.13 «illis»; p0090.L.47 **«Sunias»** as printed (drop the conjecture «Suanias»: T «Migne prints *Sunias*»); p0090.R.29 «sancti,» vocative
    («holy ones,» / «saints»); p0090.R.43 «requiem» with «adeptus» («having attained rest»); p0090.L.40 «Abasgoiam» (M: Abasgia); p0090.R.45 «Misimiamæ» (M: Misimiana); p0090.R.54 «illi» (M: ille);
    date «vi Idus Junias, v Indict.» (8 June, 5th indiction); «Sche-|mari vocitato» («called Schemaris»).
34. **ac-014:** p0092.L.25 «r?tulam» (probably *rotulam*, a roll): «a roll containing testimonies» (replace «a [?] containing»; T: «second letter blotted; probably *rotulam*»); p0092.L.50 **«ibidem
    omnium»** (not «inter omnes»); p0092.L.52 **«coram Deo dico»** («I say before God», not «verum»); p0092.L.53 «misericordi Dei» (M: Deo); p0092.L.16 «Patricio»; p0092.L.25 «Hyppolyti».
35. **ac-015:** **p0098.R.19 «et puri per hoc hominis … matrem … Mariam scribentes»: «mother of a MERE man»** (the translator's «per» is withdrawn: this is the point of the passage); p0098.L.48
    «autem» (not «solum»); p0098.L.12 «divinis» printed («divine persons»: drop «divisis?»); p0097.L.30 «deitas,» printed; p0097.R.29 «eumdem» (M: eamdem).
36. **ac-016:** **p0099.R.40 «futurum»** (not the conjecture «fictorum»: «future»; revisit «feigned[?] by them»); p0099.L.37 «quæ» (not «quod?»); p0099.R.08 «templi» (M: Vulgate *templo*: 2 Cor 6:16,
    the English follows Scripture, T «Migne prints *templi*»); p0099.R.17 **«pene»** is printed: ac-016 n.8 must cite Migne's own note (a): «Athan. De synod. Seleuciæ et Arim. Sed mendum in voce
    pene. Num consules, vel tempus, aut defectum.» («Athanasius, *On the Synods of Seleucia and Ariminum*. But there is a fault in the word *pene*: perhaps 'consuls', or 'time', or 'failure'.»).
37. **ac-017:** p0100.L.12 doublet «illius sacræ illius sacri epistolæ» (M: render once); p0101.L.50 «Octimbrii» (M: October); p0101.L.06 «theodorus» (M: Theodore); p0101.L.01 «loquebatur» (= item 8).
38. **ac-018:** p0102.R.07 «sub Juliano imperatore» (M): English «Justinian» stays, T «Migne prints *Juliano*; PL 129 *Justiniano*.» **p0103.R.08 «salvantis expertes eorum … doctrinæ» PRINTED**:
    render *expertes* in its own sense, «without share in / devoid of» the saving doctrine (read the whole sentence; drop «experienced[?]»); p0102.R.37 inline Greek «Μέγιστος» (Megistus);
    p0103.L.34 «Batararu» as printed (not 9284 *Bavararu*: T note); p0103.L.12 «quintodecim» (M: fifteen); p0103.R.45 «voluptate» (M: «by the will of God», *voluntate*; T note: the misprint
    changes the meaning); p0103.R.26 «illius» (M: illis); P: «tibi», «scribat», **«reliquis» (not «reliquiis»: «the rest», NOT «relics»)**, «illatis quoque illi», «copiosæque» genitive. Dates as
    printed: 16 Sept ind. 14; 13 Aug ind. 5; 20 Aug ind. 11. «Euprepius requiescit» printed.
39. **ac-019:** see item 15 (IX.); P/M rows of its file.

## D. Migne's foot notes that bear on a rendering (`notes/result-*.jsonl`; the rest go to the cruces page at build, untouched by you)
40. **p94 (a) at μὲν (p0094.45): «Anast. legerit μή.»** («Anastasius will have read μή»): read the Greek and the Latin of ac-009 there. The English follows the printed μέν; T note quotes Migne's note and
    says what the Latin has. (Never turn a negative on sense alone.)
41. **p72 (a) «Legit Anast., quem sequor, κἂν αἱ ποιητικαὶ τούτων.»** (p0072.36): the editor FOLLOWS Anastasius: if the English follows the printed Greek, T note gives the editor's reading.
42. **p64 (a) «Sic Anast. Forte νεωτερίζοντας, innovantes.»** (p0064.31, at νομοθετοῦντας): T note. **p69 (a) «Μεσοπεντηκ. legit Anastasius, quem et sequor. …»** (p0069.04, at Πεντηκοστή):
    T note (Mid-Pentecost). **p60 (a) «Anast. legit γενομένου.»** at λεγομένου; **(b) the βυτία note** (ac-001): T note quoting it. **p69 * «Anast. addit *discipulum suum*.»** at ΜΟΝΑΧΟΝ.
43. **p77 (c) «Legit Anast., ἐκαινοτομήσατε»** at ἐνοσήσατε; **p76 (b) «Non bene Morin., leviorem factum iri; Anast., tollere, qui verus sensus.»**; **p77 (b)** ἀχαλινώτου στόματός σου; **p82 (a)
    «Legit Anast., πτῶσις.»** at μείωσις; **p85 (c)** σφαιρισμοῖς «Anast., direptionibus …»; **p83 (a) «οἰκτρόν, ἐν ἄλλῳ.»** at μικρὸν; **p83 (b) «Vitæ auct. τριβώνιον, pallium.»**; **p88 (a)
    «λαμπρὸν, ἢ μέλαν, ἢ περκνόν.»**: each a T note where the English renders that word («Migne's note: …», translated).
44. **Notes on the Latin chunks** (become T notes in the English, translated): p70 (a) «Anastasii Collect. Nobis desiderata Græca.» (ac-012 heading: the Greek is lacking); p70 (b) (item 32);
    p71 (a) «Epist. 4, ad Caium.» (Dionysius), (b) «Leo papa, ep. ad Flavianum.»; p89 (a) on the doxology «Ex Anastasio, sive ipse addidit, sive solum ex Græcis alterius fecit Latine» (ac-013 n.
    on the doxology: «Migne's note: from Anastasius, whether he added it himself or only put another's Greek into Latin»), the letter heading's (a) «Anastasio Bibliothecario interprete.», (b) «Orat.
    25, p. 433.»; p92 (a) Theodosius of Gangra, author of the Hypomnesticon (text partly blotted: quote only what is read); p93 (a) «Mutila Sirm. edita, nec sensu sana. …»; p94 (b) «Male ed.
    cognatam.» at enatam, (c) «Spiritus τὸ νοητόν …»; p97 (a) Dionys. ep. 4; p102 (a) «Compagi et caligæ singulares Romani pontificis. Hos ambigens Mich. Cerularius, sopitum schisma suscitavit.»
    (at «caligis»), (b) «Hinc Synaxarii auctor Pogonato tribuit, cum sit Constans ejus pater.»; p108 (b) «Imo Constante ejus patre.».
45. **The offices (ac-010–011):** p104 (a) «Ex Seguieriano codice.» (the source of the Adv. Constantinopolitanos); p106 (a) «Ex Tiliano antiquo cod. 13 Aug.»; p108 (a) «Ex edit.» (the «Λέγεται…»
    paragraph); p110 (a) «Menæa edita 13 Augusti et 21 Januarii, qua perinde agunt festum sancti Maximi.», (b) «Ex cod. Em. card. Maz. 21 Januar.»; **p111 (a) «Jun. 21 Ποίημα Ἰωάννου ὕτ Δαμασκηνοῦ.
    Sed non videtur.»** (the second office's ascription to John of Damascus, which the editor doubts; «ὕτ» as printed, = τοῦ): T notes at each heading.

## E. Sweep leftovers
46. ac-005 n.15 ends with a dangling «; cf.»: finish or cut. ac-009 n.4 has two «S.» parts; the second is P/T: relabel.
47. **προσκυνέω**: the sweep made it «make obeisance» everywhere, including God as object (ac-001 §4, ac-004 §8). ⬜ Wilson has not ruled: LEAVE AS IS and list it for his reading.

## F. Latin pass 2 (`verify/LATIN-PASS2.tsv`; ALT2 = a second copy)
48. **ac-014 p0092.L.29: the plate prints «ardue»** (both copies): «et ardue duas … prædicet» — «and arduously/with difficulty [proclaims] two …»; drop the [?] guess «iste». p0092.L.42 «cum bunc» (M: hunc).
    p0091.L.35–36 «utilitates», «illum» (M «iilum») stand.
49. **ac-015 p0097.R.05 «Qua operatus et passus, quæ erant carnis»**: ALT2 prints «Qua» clean. If it construes («by which he worked and suffered the things of the flesh»), render it as printed, no note;
    if not, follow «Quæ» with T «Migne prints *Qua*». p0098.L.41 «habeat»; p0098.L.26 «ac» (not «et»). ac-017 p0101.R.39 «nono» (ninth) and p0101.L.35 «tertio» are read: drop any doubt on them.

## G. Greek pass 2 (`IMAGE-CHECK.tsv`, comments «pass2:»; ALT2 = the second copy) and the kt-apply leftovers
50. **p0064.40 «εὖτε ἔστιν, οὔτε γινώσκεται»: M** (coordinator viewed: the first οὔτε is misprinted εὖτε; the second is printed): the English «neither is … nor is known» STANDS; no note needed
    unless one discusses the word (then «Migne prints εὖτε»).
51. **p0082.03–04 «ξει … πάντως» and p0108.49 «οκείαις»: M** (the ἕ / ι did not print in either copy): the English follows ἕξει («will have») and οἰκείαις («own»); no note.
52. p0072.13 plate «ἀπεκέκλειστο» (pluperfect, «had been shut out»); p0072.15 «Βιζύης» (Bizya); p0096.38 «ἰδίωμα» («property»); p0060.39 «βυτία (b) ποιῶν καὶ λαιβία» (P: the «bracket» is note call (b):
    the βυτία note, item 42); p0094.37 Κἀμοὶ still `?` (no change). Other R rows restore letters only: check the English matches.
53. **The 10 NOT FOUND rows** (`verify/NOT-FOUND.txt`: corrections kt-apply could not place, words split at a line break, and the p0089 bracket): make sure the ENGLISH follows each verdict
    (notably p0064.31 «νομοθετοῦντας» with note (a) «Forte νεωτερίζοντας», p0072.36 with note (a) «κἂν αἱ ποιητικαὶ τούτων», p0089.10–12 the bracket); list them in your report as GREEK-PATCHES for the build.
