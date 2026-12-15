# ANCHOR — Adam of St Victor, *Sequentiae* (PL 196.1423–1534): the register, worked (Fable pilot, 2026-12-15)

> ⚑ **Superseded where they differ (H1-1, 2026-12-15):** the harmonised chunks `src/english/11514/0000–0005` are the text of record for I, IV and XII; the harmoniser applied LS5 strictly (no point where the plate has none) and the run's term rulings, so rows I 11–67, IV 8–33, XII 7–27 here differ. Read the rules and notes here; read the English there.

Rules: `translation-style.md`, "Latin rhymed sequences (Adam of St Victor, PL 196)", LS1–LS12, which stand on LV1–LV11.
Glossary: `GLOSSARY.md` beside this file. Scope findings and what the run still owes: `PILOT.md` beside this file.
One row = one printed line. Read the rows across. Where the English moves a word out of its row, a note says why.
Every note is numbered and anchored at its line.

**What was read.** Our one scan, `raw/scans/pl196/patrologiaecurs104unkngoog.pdf` (PDF page = (odd col + 41)/2):
pp. 732–734 (cols 1423–1428: sequence I entire, its introduction, its foot commentary in part), pp. 738–739
(cols 1435–1438: sequence IV entire and its introduction), pp. 750–752 (cols 1459–1464: sequence XII entire and its
introduction). Corners checked on every page. All verse lines were read at 170–200 dpi; the five lines where the plate
departs from our TEI in a letter were re-read at 600 dpi (list below). The foot commentary was read only for the
notes quoted here. **One witness**: nothing below was checked on a second copy, and on rectos the gutter clips the
last letters of the right column (p. 732: the end of the introduction to I; p. 738: the foot commentary). No verse
line is clipped.

**Where the plate departs from our TEI in these three sequences.**
- Banner, col. 1423, absent from the TEI: *ADAMI A SANCTO VICTORE / SEQUENTIÆ. / (Clichtoveus, Elucidarium
  ecclesiasticum, Basileæ 1517. fol.)*
- The whole foot tier is absent from the TEI: Clichtove's commentary, keyed *VERS. N. — lemma.* (`PILOT.md` § 1).
- I line 38: plate *Penetra*; TEI *Penetrat*. I line 69: plate *pluvit*; TEI *pluvia*. IV line 21: plate *imtepuit*;
  TEI and the commentary's own lemma *intepuit*. XII line 37: plate *Jordana*; TEI and the lemma *Jordanis*. XII line
  38: plate *Hæc qui venit*; TEI *quae*. All five read at 600 dpi. In each the TEI's word is the one that construes, so
  the TEI is followed and each is a crux, never a `[sic:]` (ruling R2 of `translate/victorine-a/RUN.md`; LS10).
  ⚑ (Ruling W2 below was WITHDRAWN after the transcription: s262 is a corrected printing and the TEI's source, so the
  original note above stands for every misprint s262 corrects; see LS10.) Former text: all three copies of PL 196 are one printing and print these five
  words, so they are Migne's type: the TEI is patched to the plate and the English carries `[sic:]` (R5), after the 600
  dpi read on two copies. The English rows below are unchanged; the run adds the markers.
- XII line 4: plate *Haleluia.* (the type parts after *Halelu*); TEI *Haleulia*, which is the TEI's own slip. Patch.
- IV: the TEI runs lines 1–28 as one paragraph. The plate indents lines 1, 8, 15, 22, 29, 33: four stanzas of seven
  lines and two of four, which is what Clichtove's introduction says. Patch the stanza division (LS1).
- IV line 9: plate *volubilis,* (comma); TEI full stop.
- XII: the plate sets the four-syllable close of every stanza further in than the stanza's first line. The TEI has no
  second indent (LS11).
- IV: the plate's marginal numeral 30 stands beside the 31st line and 35 beside the 36th. The TEI carries them as
  printed (`n="30"`, `n="35"`). The commentary cites by these numerals (*VERS. 35. — Amovendo gladium*), so they are
  kept as printed (LS11).

---

## I. *De sancto Stephano* (PL 196.1423A–1427A): 24 stanzas, 78 lines

### Clichtove's introduction (prose, translated as prose; LS8)

*Haec prosa rhythmicam servat certa lege consonantiam. Nam ut plurimum in singulis versibus tres complectitur
clausulas rhythmicas, quarum duae primae similem habent postremarum syllabarum exitum, et utraque illarum octo
comprehendit syllabas, quarum penultima est longa; tertia vero clausula cujusque illorum versuum, septem conficitur
syllabis, quarum penultima est brevis, habetque responsum in consimili syllabarum cadentia cum tertia clausula
proxime sequentis versus. Verumtamen ut varietas et diversitas compositionis rhythmicae afferat ornatum atque decorem
contextui orationis, interdum variatur supradicta rhythmi forma, et duae primae clausulae rhythmicae nonnunquam
complectuntur singulae septem syllabas, et penultimam brevem, ut in sexto et octavo versu. Interdum vero in eodem
versu quatuor ponuntur clausulae rhythmicae alternis respondentes, ut prima tertiae, et secunda quartae consonet,
quemadmodum in quatuor postremis versibus. Aliquando quatuor clausularum ejusdem versus tres primae ad invicem simili
cadentia respondent, et quarta unius versus quartae alterius, ut in decimo nono et vicesimo versu. Quae quidem omnia,
unusquisquam ex sola lectione et mensura clausularum facile deprehendere poterit. Et haec componendarum prosarum
forma, in officio ecclesiastico est creberrima, et omnium maxime usitata. Auctor ejus, insignis vir et non minus
virtute quam doctrina praeclarus. Adam de Sancto Victore, in rhythmica prosarum modulatione majorem in modum copiosus
et promptus, quemadmodum permultae ab eo compositae prosae (quae suis ponentur locis) dilucide declarant. In praesenti
autem prosa commendatur praeclara beati Stephani virtus in confessione fidei, et constantia invincibilis in passione
ac morte, quae ex sexto et septimo capite Actionum apostolicarum dilucida satis est ac perspicua. Narrantur et
miracula meritis beati Stephani facta in suscitatione mortuorum, et pluviae inundatione tempore inventionis sui
sacratissimi corporis exhibita, ut adnotationes ostendent.*

This prose[^i1] keeps rhythmic consonance by a fixed law. For in most cases it comprises three rhythmic clauses in each
verse,[^i2] of which the first two have a like ending of their last syllables, and each of them contains eight
syllables, of which the penultimate is long; while the third clause of each of those verses is made up of seven
syllables, of which the penultimate is short, and it has its answer, in a like cadence of syllables, in the third
clause of the verse next following. Nevertheless, that variety and diversity of rhythmic composition may bring
ornament and grace to the texture of the discourse, the aforesaid form of the rhythm is sometimes varied, and the
first two rhythmic clauses now and then comprise seven syllables each, and a short penultimate, as in the sixth and
the eighth verse. Sometimes, again, four rhythmic clauses are set in the same verse, answering by turns, so that the
first is consonant with the third and the second with the fourth, as in the last four verses. At times, of the four
clauses of the same verse the first three answer one another in a like cadence, and the fourth of one verse answers
the fourth of the other, as in the nineteenth and the twentieth verse. All of which anyone[^i3] will easily be able
to detect from the reading alone and the measure of the clauses. And this form of composing proses is very frequent
in the ecclesiastical office, and of all the most used. Its author is a distinguished man, and one no less illustrious
for virtue than for learning, Adam of Saint Victor, abundant and ready beyond the common measure in the rhythmic
modulation of proses, as the very many proses composed by him (which will be set in their places) plainly declare. In
the present prose, moreover, there is commended the illustrious virtue of blessed Stephen in the confession of the
faith, and his invincible constancy in passion and death, which is plain and clear enough from the sixth and seventh
chapter of the Acts of the Apostles. There are also related the miracles done by the merits of blessed Stephen in the
raising of the dead, and shown in a flood of rain at the time of the finding of his most sacred body, as the
annotations will show.[^i4]

[^i1]: *prosa* is the medieval name of the genre (a sequence) and is "prose" every time (LS8). It is never
"sequence", which is Migne's word in the banner (*SEQUENTIÆ*, "SEQUENCES").
[^i2]: *versus* is the stanza and *clausula* is the line. The counts prove it: the sixth and eighth *versus* are
stanzas 6 and 8 (lines 16–18 and 22–24, the only early ones in sevens), the "last four" are stanzas 21–24 (rhymed
abab), the nineteenth and twentieth are lines 55–58 and 59–62 (aaab cccb). English keeps "verse" and "clause", one
word each (LS8).
[^i3]: Plate and TEI *unusquisquam*, not a Latin word (*unusquisque* is meant). Read at 200 dpi only: the run reads it
at 600 dpi on two copies before a `[sic: *unusquisquam*]` is fired (R1).
[^i4]: *adnotationes*: the foot commentary. The introduction points to a tier our TEI does not have (`PILOT.md` § 1).

### The prose

| # | Latin (TEI, plate-checked) | English |
|---|---|---|
| 1 | Heri mundus exsultavit, | Yesterday the world exulted, |
| 2 | Et exsultans celebravit | And exulting celebrated |
| 3 | Christi natalitia. | The birth-feast of Christ.[^1] |
| 4 | Heri chorus angelorum | Yesterday the choir of angels |
| 5 | Prosecutus est cœlorum | Attended the King of the heavens[^2] |
| 6 | Regem cum lætitia. | With gladness. |
| 7 | Protomartyr et levita, | The protomartyr and levite, |
| 8 | Clarus fide, clarus vita, | Bright in faith, bright in life, |
| 9 | Clarus et miraculis, | Bright in miracles also, |
| 10 | Sub hac luce triumphavit, | Under this light triumphed,[^3] |
| 11 | Et triumphans insultavit | And triumphing, Stephen |
| 12 | Stephanus incredulis. | Taunted the unbelieving.[^4] |
| 13 | Fremunt ergo tanquam feræ, | Therefore they roar like wild beasts, |
| 14 | Quia victi defecere, | Because, beaten, they have failed, |
| 15 | Lucis adversarii. | The adversaries of the light. |
| 16 | Falsos testes statuunt, | They set up false witnesses, |
| 17 | Et linguas exacuunt | And sharpen their tongues, |
| 18 | Viperarum filii. | The sons of vipers. |
| 19 | Agonista nulli cede, | Agonist, yield to none,[^5] |
| 20 | Certa certus de mercede, | Contend, certain of the reward,[^6] |
| 21 | Persevera, Stephane. | Persevere, Stephen. |
| 22 | Insta falsis testibus : | Press upon the false witnesses,[^7] |
| 23 | Confuta sermonibus | Confute with words |
| 24 | Synagogam Satanæ. | The synagogue of Satan. |
| 25 | Testis tuus est in cœlis, | Thy witness is in the heavens, |
| 26 | Testis verax et fidelis, | A witness true and faithful, |
| 27 | Testis innocentiæ. | A witness of innocence. |
| 28 | Nomen habes coronati, | Thou hast the name of one crowned,[^8] |
| 29 | Te tormenta decet pati | It befits thee to suffer torments |
| 30 | Pro corona gloriæ, | For the crown of glory, |
| 31 | Pro corona non marcenti | For a crown that does not wither |
| 32 | Perfer brevis vim tormenti, | Bear through the force of a brief torment, |
| 33 | Te manet victoria. | Victory awaits thee. |
| 34 | Tibi fiet mors, natalis. | For thee death shall become a birthday.[^9] |
| 35 | Tibi pœna terminalis | For thee the pain that ends |
| 36 | Dat vitæ primordia, | Gives the beginning of life.[^10] |
| 37 | Plenus sancto Spiritu, | Full of the Holy Spirit, |
| 38 | Penetrat intuitu | Stephen pierces with his gaze[^11] |
| 39 | Stephanus cœlestia. | The heavenly things. |
| 40 | Videns Dei gloriam | Seeing the glory of God |
| 41 | Crescit ad victoriam, | He grows toward victory, |
| 42 | Suspirat ad præmia. | He sighs for the rewards. |
| 43 | En a dextris Dei stantem | Lo, standing at the right hand of God, |
| 44 | Jesum, pro te dimicantem | Jesus, fighting for thee, |
| 45 | Stephane, considera. | Consider, Stephen.[^12] |
| 46 | Tibi cœlos reserari, | That the heavens are unbarred for thee, |
| 47 | Tibi christum revelari | That Christ is revealed to thee,[^13] |
| 48 | Clama voce libera. | Cry out with a free voice. |
| 49 | Se commendat Salvatori | He commends himself to the Saviour |
| 50 | Pro quo dulce ducit mori | For whom he counts it sweet to die |
| 51 | Sub ipsis lapidibus. | Under the very stones. |
| 52 | Saulus servat omnium | Saul keeps the garments |
| 53 | Vestes lapidantium, | Of all who are stoning,[^14] |
| 54 | Lapidans in omnibus. | Stoning in them all.[^15] |
| 55 | Ne peccatum statuatur | That the sin may not be laid |
| 56 | Iis a quibus lapidatur, | To those by whom he is stoned, |
| 57 | Genu ponit et precatur | He sets his knee to the ground and prays, |
| 58 | Condolens insaniæ. | In pity for the madness. |
| 59 | In Christo sic obdormivit | So he fell asleep in Christ |
| 60 | Qui Christo sic obedivit, | Who so obeyed Christ, |
| 61 | Et cum Christo semper vivit | And with Christ lives always, |
| 62 | Martyrum primitiæ. | The firstfruits of the martyrs. |
| 63 | Quod sex suscitaverit | That he raised six |
| 64 | Mortuos in Africa. | Dead in Africa,[^16] |
| 65 | Augustinus asserit, | Augustine asserts, |
| 66 | Fama refert publica. | Public report relates. |
| 67 | Hujus, Dei gratia | When, by the grace of God, |
| 68 | Revelato corpore, | His body was revealed,[^17] |
| 69 | Mundo datur pluvia | Rain is given to the world[^18] |
| 70 | Siccitatis tempore. | In a time of drought. |
| 71 | Solo fugat hic odore | By odour alone this man puts to flight[^19] |
| 72 | Morbos et dæmonia, | Diseases and demons, |
| 73 | Laude dignus et honore | Worthy of praise and honour |
| 74 | Jugique memoria. | And of unceasing remembrance. |
| 75 | Martyr, cujus est jucundum | Martyr, whose name is pleasant[^20] |
| 76 | Nomen in Ecclesia, | In the Church, |
| 77 | Languescentem fove mundum | Cherish the languishing world |
| 78 | Cœlesti fragrantia. Amen. | With heavenly fragrance. Amen. |

[^1]: *natalitia* is a plural the rhyme asked for (with *lætitia*); English bears the singular (LV3, LS3). It is kept
apart from *natalis* in line 34, "birthday" (glossary).
[^2]: *Regem* comes up one row and *cœlorum* stays: "the King of the heavens" will not divide at the line in English.
The smallest move (LV1).
[^3]: *Sub hac luce* is said against *Heri* (yesterday the Nativity, today Stephen). It is "under this light", not
"on this day": the poem has *lux*, and line 15 answers it with *Lucis adversarii* (LS4: a word the poem repeats is
repeated).
[^4]: *Stephanus* comes up one row and *insultavit* goes down one: the sentence of stanzas 3–4 keeps its subject to
the last line, which the rhyme placed there. Clichtove's lemma takes the two lines together (*VERS. 11-12. —
Insultavit Stephanus incredulis.*) and explains *insultavit* by Stephen's own words in Acts 7:51, whence "taunted".
[^5]: *Agonista* is a Greek word in Latin dress and stays one (LV4). The commentary needs it kept apart from its own
gloss: *Est enim agonista, certator, pugil ac athleta.*
[^6]: *Certa certus* plays on two different words that sound alike (*certare*, *certus*). English gives each its own
word; the play is not manufactured (LS4).
[^7]: The plate's colon is the pause of the chant, not syntax. English weighs it as a comma (LS5).
[^8]: Stephen is *stephanos*, a crown. The English adds nothing to say so (LS6); Clichtove's note on this line does
(sample below).
[^9]: The plate sets a comma after *mors*. English will not bear a point between subject and complement, so it has
none (LS5).
[^10]: *primordia*: plural for the rhyme with *victoria*; "beginning" (LV3). The plate seems to close the stanza with a
comma (read at 170 dpi; the TEI has a full stop). The sentence ends here either way, and English has a full stop
(LS5).
[^11]: *Stephanus* comes up one row. On the plate's *Penetra* see the list at the head: the TEI is followed.
[^12]: Rows kept: the participles of lines 43–44 hang on *considera* in line 45, and English can carry them in
order.
[^13]: The plate prints *christum* with a small c here; that is type, not text. English "Christ".
[^14]: *omnium* goes down one row to its noun.
[^15]: Clichtove on this line (sample below) settles *in omnibus* as "in them all": Saul stoned by the hands of all
whose garments he kept. It is not "in all things" (LS7).
[^16]: The plate closes this line with a full stop in the middle of the sentence (*Quod … suscitaverit … Augustinus
asserit*). English weighs it as a comma (LS5).
[^17]: *Hujus* goes down one row to *corpore*. *Revelato* is "revealed", not "uncovered" or "found": the note on line
68 explains it as the revelation made by Gamaliel to the priest Lucian (LS7).
[^18]: On the plate's *pluvit* see the list at the head: the TEI is followed.
[^19]: *odor* is "odour" and *fragrantia* (line 78) is "fragrance": two words, kept apart (glossary).
[^20]: *Nomen* comes up one row.

### Clichtove's commentary: two notes, as a sample of the tier (LS9; text read at the plate, p. 733)

*VERS. 28. — Nomen habes coronati.* Nam Stephanus in græco *coronam* significat, deduciturque, ut auctor est
Tortellius, a verbo Græco *stephano*, quod *coronare* signat. Nomen igitur Stephanus (non quidem Latinam, sed Græcam
attendendo formationem) a corona deducitur et denominatur. Atqui ratione nominis illius par fuit illum pati
persecutiones et certare fortiter, ad consequendam gloriæ æternæ coronam. Nam ut ait Paulus : « Qui certat in agone,
non coronabitur, nisi legitime certaverit (*II Tim.* II). »

VERSE 28. — *Thou hast the name of one crowned.*[^c1] For Stephen in Greek signifies *crown*, and it is derived, as
Tortellius is authority, from the Greek verb *stephano*, which means *to crown*. The name Stephen, therefore (if one
attends not to the Latin but to the Greek formation), is derived and named from a crown. And by reason of that name it
was fitting that he should suffer persecutions and contend bravely, to obtain the crown of eternal glory. For as Paul
says: "He who contends in the contest will not be crowned unless he has contended lawfully" (2 Tim. 2).[^c2]

*VERS. 54. — Lapidans in omnibus.* Per consensum scilicet in mortem Stephani, et in lapidationem illi inflictam.
Omnium enim manibus, ut ita dixerim, lapidabat Saulus, qui lapidantium testium vestes asservabat, quando quidem
agentes malum et consentientes similem contrahunt culpam, et pari sunt pœna plectendi.

VERSE 54. — *Stoning in them all.* Namely by consent to the death of Stephen and to the stoning inflicted on him. For
Saul was stoning with the hands of all, so to speak, he who was keeping the garments of the witnesses that stoned,
since those who do evil and those who consent contract a like guilt and are to be punished with an equal penalty.

[^c1]: The lemma is the English verse row, word for word (LS9). *VERS.* is "VERSE" although the numeral counts lines
and Clichtove's own *versus* counts stanzas: one Latin word, one English word, and the page explains the two counts
once (LS8).
[^c2]: Clichtove *coronabitur*; the Clementine (2 Tim 2:5, `sources/vulgate/clementine-flat.txt`) *non coronatur*. A
`[var: Vulg. *coronatur*]` candidate. The end of this note was read at 170 dpi only, so the marker waits for the
run's 600 dpi read (plate gate).

---

## IV. *De resurrectione Domini* (PL 196.1435A–1437A): four stanzas of seven lines, two of four; 36 lines

| # | Latin (TEI, plate-checked) | English |
|---|---|---|
| 1 | Mundi renovatio | The renewal of the world |
| 2 | Nova parit gaudia, | Brings forth new joys, |
| 3 | Resurgenti Domino | With the Lord rising again |
| 4 | Conresurgunt omnia. | All things rise again together. |
| 5 | Elementa serviunt, | The elements do service, |
| 6 | Et auctoris sentiunt | And perceive how great |
| 7 | Quanta sint solemnia, | Are their author's solemnities.[^21] |
| 8 | Ignis volat mobilis, | Fire flies, nimble, |
| 9 | Et aer volubilis, | And air, whirling, |
| 10 | Fluit aqua labilis, | Water flows, gliding, |
| 11 | Terra manet stabilis. | Earth abides, stable.[^22] |
| 12 | Alta petunt levia, | Light things seek the heights, |
| 13 | Centrum tenent gravia | Heavy things keep the centre, |
| 14 | Renovantur omnia. | All things are renewed. |
| 15 | Cœlum fit serenius, | Heaven becomes more serene, |
| 16 | Et mare tranquillius. | And the sea more tranquil,[^23] |
| 17 | Spirat aura levius. | The breeze breathes more lightly. |
| 18 | Vallis nostra floruit, | Our valley has flowered, |
| 19 | Revirescunt arida. | The dry things grow green again, |
| 20 | Recalescunt frigida. | The cold things grow warm again, |
| 21 | Post quæ ver intepuit. | After which the spring has grown mild.[^24] |
| 22 | Gelu mortis solvitur, | The frost of death is loosed, |
| 23 | Princeps mundi tollitur | The prince of the world is taken away |
| 24 | Et ejus destruitur | And his dominion is destroyed |
| 25 | In nobis imperium | In us.[^25] |
| 26 | Dum tenere voluit | While he wished to hold him |
| 27 | In quo nihil habuit, | In whom he had nothing, |
| 28 | Jus amisit proprium. | He lost his own right.[^26] |
| 29 | Vita mortem superat, | Life overcomes death, |
| 30 | Homo jam recuperat. | Man now recovers[^27] |
| 31 | (Quod prius amiserat) | (What he had lost before) |
| 32 | Paradisi gaudium. | The joy of paradise. |
| 33 | Viam præbet facilem | He offers an easy way, |
| 34 | Cherubim, versatilem | The cherub, by removing |
| 35 | (Ut Deus promiserat) | (As God had promised) |
| 36 | Amovendo gladium. Amen. | The turning sword. Amen.[^28] |

[^21]: *auctoris* goes down one row and *Quanta* comes up. *solemnia* is plural in prose too, so it stays plural. The
plate ends the stanza with a comma; the sentence ends, and English has a full stop (LS5).
[^22]: Four lines, four elements, each with its verb and an adjective in *-bilis*: the rhyme chose the adjectives and
the poet chose the list. The English keeps noun, verb and adjective in each row and does not hunt four English words
in *-ble* (LS3, LS4).
[^23]: Plate full stop; the comparative has no verb of its own and leans on *fit* in line 15. English comma (LS5).
[^24]: *Post quæ*: Clichtove's note on this line says the *quæ* is "not copulative here but relative", referring to
the dry and cold things of winter, to which the mildness of spring succeeds. English follows him, because the Latin
allows both and he is the edition's own construal (LS7). On the plate's *imtepuit* see the list at the head.
[^25]: *imperium* comes up one row. The plate has no point after *imperium*, but the sentence closes here: Clichtove
takes *Dum … voluit* with *Jus amisit* (note 26). English sets a full stop at the line's end, the one kind of point
it may add (LS5), and the cruces record it.
[^26]: Clichtove on line 22 (p. 739): the prince of this world lost his own right of holding mankind captive *dum
Christum tenere voluit … in quo nihil juris habuit*. "Him" in line 26 is what English needs for *tenere … In quo*;
it is not a supplied name (LS6).
[^27]: The plate's full stop parts the verb from its object. English has no point there (LS5).
[^28]: *Amovendo* comes up two rows and *versatilem* goes down two: the limit LV1 allows. *Cherubim* is taken as the
subject of *præbet*, which needs nothing supplied. Clichtove's note on line 35 construes otherwise: *dicitur tunc
Christus amovisse gladium versatilem ipsius cherubim*, Christ the subject and *Cherubim* a genitive. Where the verse
is open and the commentary's reading needs a word supplied, the English takes the reading that does not, and the
cruces record his (LS7).

---

## XII. *In dedicatione templi* (PL 196.1460A–1464A): stanzas of three ten-syllable lines and a four-syllable close; lines 1–28 of 64

| # | Latin (TEI, plate-checked) | English |
|---|---|---|
| 1 | Jerusalem et Sion filiæ : | Daughters of Jerusalem and Sion, |
| 2 | Cœtus omnis fidelis curiæ : | The whole assembly of the faithful court, |
| 3 | Melos pangat jugis lætitiæ. | Let it compose the melody of unceasing gladness:[^29] |
| 4 | Haleluia. | Alleluia.[^30] |
| 5 | Christus enim desponsat hodie | For today Christ betroths |
| 6 | Matrem nostram norma justitiæ, | Our mother by the rule of justice,[^31] |
| 7 | Quam de lacu traxit miseriæ | Whom he drew out of the pit of misery, |
| 8 | Ecclesiam. | The Church. |
| 9 | In Spiritus sancti clementia ; | In the clemency of the Holy Spirit |
| 10 | Sponsa sponsi lætatur gratia, | The bride is glad in the bridegroom's grace, |
| 11 | A reginis laudis cum gloria | By queens, with the glory of praise, |
| 12 | Felix dicta. | Called happy. |
| 13 | Dos ut datur, crescit lætitia. | As the dowry is given, gladness grows. |
| 14 | Quæ dos, quanta ? triplex potentia | What dowry, how great? A threefold power, |
| 15 | Tangens cœlum, terram, et stygia | Reaching heaven, earth, and the Stygian |
| 16 | Judicia. | Judgments. |
| 17 | Mira loquor et sana credere. | I speak things wonderful, and sound to believe:[^32] |
| 18 | Fœderatam tam largo munere : | Her who is covenanted by so lavish a gift |
| 19 | De proprio produxit latere | He brought forth from his own side, |
| 20 | Deus homo. | The God-man. |
| 21 | Formaretur ut sic Ecclesia, | That the Church should be formed so |
| 22 | Figuratur in pari gloria. | Is figured in equal glory:[^33] |
| 23 | Adæ costis formata femina : | The woman formed from Adam's ribs, |
| 24 | Hostis Eva. | The enemy Eve. |
| 25 | Eva fuit noverca posteris : | Eve was a stepmother to her posterity; |
| 26 | Hæc est mater electi generis. | This one is the mother of the chosen race, |
| 27 | Vitæ portus, asylum miseris | The harbour of life, a refuge for the wretched |
| 28 | Et tutela. | And a safeguard. |

[^29]: The verb is singular with *Cœtus*, and "it" keeps that. The plate's two colons and its full stop are chant
pointing; English weighs them as commas and a colon, because *Haleluia* is the *melos* (Clichtove on line 1: *suave
canticum continui gaudii scilicet haleluia*).
[^30]: Clichtove's Hebraizing spelling is in the Latin column. English has the word as English has it.
[^31]: *norma justitiæ* may be an ablative ("by the rule of justice") or a nominative in apposition to *Christus*
("the rule of justice"). Clichtove is silent. The ablative is taken because it stands where it is printed; the
cruces record the other.
[^32]: Plate full stop; what follows is what he speaks, so English has a colon (LS5).
[^33]: Clichtove on line 19: *Hoc autem mysterium (ut sequens dicit versus) figuratum fuit in formatione primæ
mulieris*. So line 21 is the subject of *Figuratur*, and lines 23–24 name the figure (LS7). The plate's full stop
after *gloria* is weighed as a colon.
