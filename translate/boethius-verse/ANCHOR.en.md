# ANCHOR — Latin verse in PL 63–64: the register, worked (Fable pilot, 2026-12-02)

Rules: `translation-style.md`, "Latin verse (Boethius, PL 63–64)", LV1–LV11. Glossary: `GLOSSARY.md` beside this file.
One row = one printed line. Read the rows across: that is what LV1 is for. Where the English moves a word out of its
row, the note says why. Every note is numbered and anchored at its line.

**What was read.** The three *Consolatio* metra were read at the plate on our scan `raw/scans/pl063/pl063.pdf`
(PDF page = (col + 11)/2 across cols 575–764, corners checked at pp. 293, 295–298, 333–334, 384–387): every verse line,
the three ARGUMENTA, and the INTERPRETATIO for all of I m.1 from line 4 and III m.9 from line 5 to line 24. The
INTERPRETATIO of I m.1 lines 1–3, of I m.7 and of III m.9 lines 1–4 and 25–28 was NOT read; no note below rests on
an unread line. The NOTAE (the commentary tier) were not read at all. A6's eight lines were read at 600 dpi on both
printings by the A6 stint (`src/english/7783/cruces.md`, "The verse").

**Where the plate departs from our TEI in these three metra** (to patch when 7747 is chunked):
- I m.1 line 1: plate *peregi,* (comma); TEI `peregi.` The full stop cuts a relative clause from its verb.
- I m.7 line 28: plate *Nec dolor adsit,* (comma); TEI `adsit.`
- I m.1 line 22: the plate indents it as a pentameter; the TEI `<l>` lacks `rend="indent"`.

---

## *Consolatio* I, metrum 1 (PL 63.580D–586A): elegiac couplets, 22 lines

**ARGUMENTUM (prose, translated as prose, LV9).** *Boetius observato discrimine, 1º inter priores et praesentes suos
versus; 2º inter prosperam et adversam suam fortunam; 3º inter florentem et caducam suam aetatem; 4º inter accessum et
recessum suae mortis; ex inconstantia suis amicis probat non fuisse felicem rerum suarum statum.*

ARGUMENT. Boethius, having observed the difference, first, between his former and his present verses; second, between
his prosperous and his adverse fortune; third, between his flourishing and his failing age; fourth, between the
approach and the withdrawal of his death, proves to his friends from its inconstancy that the state of his affairs was
not happy.

| # | Latin (plate) | English |
|---|---|---|
| 1 | Carmina qui quondam studio florente peregi, | I who once completed songs with zeal in flower, |
| 2 | Flebilis, heu! moestos cogor inire modos. | Tearful, alas! am forced to enter on sorrowful measures. |
| 3 | Ecce mihi lacerae dictant scribenda Camenae, | Behold, the torn Camenae dictate to me what must be written,[^1] |
| 4 | Et veris elegi fletibus ora rigant. | And elegiacs wet my face with true weeping.[^2] |
| 5 | Has saltem nullus potuit pervincere terror, | These at least no terror could overcome, |
| 6 | Ne nostrum comites prosequerentur iter. | That they should not follow our journey as companions.[^3] |
| 7 | Gloria felicis olim viridisque juventae, | The glory of a youth once happy and green, |
| 8 | Solantur moesti nunc mea fata senis. | They now console my fate, a sorrowful old man's.[^4] |
| 9 | Venit enim properata malis inopina senectus, | For old age has come, hastened by ills, unlooked for, |
| 10 | Et dolor aetatem jussit inesse suam. | And grief has bidden its own age to be in me. |
| 11 | Intempestivi funduntur vertice cani, | Untimely white hairs are poured upon my crown, |
| 12 | Et tremit effeto corpore laxa cutis. | And the slack skin trembles on a spent body. |
| 13 | Mors hominum felix, quae se nec dulcibus annis | Happy the death of men that does not thrust itself into the sweet years[^5] |
| 14 | Inserit, et moestis saepe vocata venit. | And comes, often called, in the sorrowful ones.[^6] |
| 15 | Eheu! quam surda miseros avertitur aure, | Ah me! with how deaf an ear it turns away from the wretched, |
| 16 | Et flentes oculos claudere saeva negat! | And, cruel, refuses to close weeping eyes! |
| 17 | Dum levibus malefida bonis fortuna faveret, | While faithless fortune favoured me with light goods, |
| 18 | Pene caput tristis merserat hora meum. | A sad hour had almost sunk my head.[^7] |
| 19 | Nunc quia fallacem mutavit nubila vultum, | Now, because, clouded, it has changed its deceiving face,[^8] |
| 20 | Protrahit ingratas impia vita moras. | Impious life drags out unwelcome delays. |
| 21 | Quid me felicem toties jactastis, amici? | Why did you so often proclaim me happy, friends?[^9] |
| 22 | Qui cecidit, stabili non erat ille gradu. | He who has fallen, that man was not on a stable footing. |

[^1]: *Camenae* is kept as a name (LV4): the poet's word, not *Musae*. The INTERPRETATIO has *musas* / *Musae*; that
    is the editor's gloss and belongs to his tier, not to the line.
[^2]: *ora* and *fletibus* are poetic plurals: *face*, *weeping* (LV3). INTERPRETATIO: *lacrymis sinceris*.
[^3]: *nostrum* is rendered *our*. The INTERPRETATIO has *meam viam*, and the poem says *mihi*, *mea*, *meum*
    everywhere else; but the number of a pronoun is kept as printed (LV3), and the gloss is the editor's.
[^4]: The subject of *Solantur* is still the Camenae of line 3; *Gloria … juventae* stands in apposition to it.
    INTERPRETATIO: *Eaedem Musae, quae fuerunt gloria meae juventae … consolantur nunc adversam fortunam senis tristis.*
    *fata* (poetic plural): *fate*. This is the line the Variae lectiones open with: "4, 2, *Solantur.* Sic omnes
    veteres codices: non *solatur*", where 4 is the bold page numeral printed beside line 7 and 2 the line (LV10).
[^5]: *Inserit* (line 14) is brought up one row: English wants the verb before *into the sweet years*. Nothing else moves.
[^6]: *moestis* is taken with *annis* understood (the sorrowful years), against "to the sorrowful". INTERPRETATIO:
    *non sese immittit florentibus temporibus, et adest, afflictis frequenter implorata.* LV7: this is the witness
    being used as it should be, to choose between two construals the Latin allows.
[^7]: *merserat*: *had sunk*, kept literal. INTERPRETATIO: *non multum abfuit, quin dies moesta terminaverit meam vitam.*
[^8]: The subject is still *fortuna*, and *nubila* agrees with it. INTERPRETATIO: *quoniam fortuna adversa convertit
    aspectum mendacem.*
[^9]: *jactastis* is plural: *you* (Pattern 17).

---

## *Consolatio* I, metrum 7 (PL 63.655–658): adonics, 31 lines

**ARGUMENTUM.** *Ut lumen siderum, nubibus; perspicuitas aquae, coeno; et cursus fluminis, rupe opposita: sic cognitio
veritatis impeditur perturbationibus, quae idcirco pellendae.*

ARGUMENT. As the light of the stars is hindered by clouds, the clearness of water by mud, and the course of a river by
an opposing crag, so the knowledge of truth is hindered by perturbations, which are therefore to be driven out.

The hard case for LV1: a line of two words, and sentences of four, nine, six and twelve lines. Line count is kept
inside every sentence (4 + 9 + 6 + 12 = 31).

| # | Latin (plate) | English |
|---|---|---|
| 1 | Nubibus atris | By black clouds |
| 2 | Condita nullum | Hidden, the stars[^10] |
| 3 | Fundere possunt | Can pour forth |
| 4 | Sidera lumen. | No light. |
| 5 | Si mare volvens | If, rolling the sea, |
| 6 | Turbidus auster | The turbid south wind |
| 7 | Misceat aestum, | Should stir up the surge, |
| 8 | Vitrea dudum, | Glassy just now |
| 9 | Parque serenis | And equal to serene days,[^11] |
| 10 | Unda diebus, | The wave |
| 11 | Mox resoluto | Soon, foul[^12] |
| 12 | Sordida coeno | With loosened mud, |
| 13 | Visibus obstat. | Stands in the way of sight. |
| 14 | Quique vagatur | And that which wanders |
| 15 | Montibus altis | On the high mountains, |
| 16 | Defluus amnis, | The stream flowing down, |
| 17 | Saepe resistit | Often stands still |
| 18 | Rupe soluti | At the barrier of a rock[^13] |
| 19 | Objice saxi. | Loosed from the crag. |
| 20 | Tu quoque si vis | Thou also, if thou wishest |
| 21 | Lumine claro | With clear light |
| 22 | Cernere verum, | To discern the true, |
| 23 | Tramite recto | By a straight path |
| 24 | Carpere callem: | To take the track: |
| 25 | Gaudia pelle, | Drive out joys,[^14] |
| 26 | Pelle timorem, | Drive out fear, |
| 27 | Spemque fugato, | And put hope to flight, |
| 28 | Nec dolor adsit, | Nor let grief be present;[^15] |
| 29 | Nubila mens est, | The mind is clouded |
| 30 | Vinctaque frenis, | And bound with bridles |
| 31 | Haec ubi regnant. | Where these reign. |

[^10]: *Sidera* (line 4) comes up two rows and *nullum* (line 2) goes down two: English cannot hold a subject and its
    negated object to the end of a four-line sentence. This is the furthest any word moves in the anchor, and it stays
    inside the sentence.
[^11]: *diebus* (line 10) comes up one row, so that *serene* is not cut from *days*.
[^12]: *Sordida* (line 12) comes up one row and *resoluto* (line 11) goes down one. "Soon, with loosened / Mud
    befouled" would keep the rows and is not plain English (LV2).
[^13]: Lines 18 and 19 exchange their contents: *Objice saxi*, "at the barrier of a rock", must come before *Rupe
    soluti*, "loosed from the crag", which qualifies the rock.
[^14]: *Gaudia pelle, / Pelle timorem* is a chiasmus. The repeated verb is kept (LV3: anaphora is the poet's);
    the crossed order is not forced on the English.
[^15]: The plate has a comma here and no full stop before line 31, so lines 20–31 are one printed sentence (LV1, LV5).
    The English sets a semicolon: the point falls where the plate's falls, with the weight English needs.

---

## *Consolatio* III, metrum 9 (PL 63.758B–763A): hexameters, 28 lines

**ARGUMENTUM.** *Philosophia precatur Creatorem mundi ut sicut immotus movet corpus omne generatim primum, deinde
speciatim, ita mentem humanam disjectis tenebris dignetur illustrare, eamdemque clara summi boni notione informare.*

ARGUMENT. Philosophy prays the Creator of the world that, as he, unmoved, moves every body, first in general, then in
particular, so he would deign to enlighten the human mind, its darkness scattered, and to inform it with a clear notion
of the highest good.

| # | Latin (plate) | English |
|---|---|---|
| 1 | O qui perpetua mundum ratione gubernas | O thou who governest the world by perpetual reason, |
| 2 | Terrarum coelique sator, qui tempus ab aevo | Sower of the lands and of heaven, who biddest time from eternity[^16] |
| 3 | Ire jubes, stabilisque manens das cuncta moveri; | Go, and, abiding stable, grantest all things to be moved; |
| 4 | Quem non externae pepulerunt fingere causae | Whom no external causes drove to fashion |
| 5 | Materiae fluitantis opus, verum insita summi | The work of fluctuating matter, but the implanted[^17] |
| 6 | Forma boni, livore carens: tu cuncta superno | Form of the highest good, lacking envy: thou drawest all things[^18] |
| 7 | Ducis ab exemplo, pulchrum pulcherrimus ipse | From a supernal exemplar, thyself most beautiful bearing[^19] |
| 8 | Mundum mente gerens, similique imagine formans, | A beautiful world in thy mind, and forming it in a like image, |
| 9 | Perfectasque jubens perfectum absolvere partes. | And bidding it, perfect, to complete perfect parts.[^20] |
| 10 | Tu numeris elementa ligas, ut frigora flammis, | Thou bindest the elements by numbers, that cold may agree with flames,[^21] |
| 11 | Arida conveniant liquidis: ne purior ignis | Dry things with liquid: lest the purer fire |
| 12 | Evolet, aut mersas deducant pondera terras. | Fly out, or weights draw down the sunken lands. |
| 13 | Tu triplicis mediam naturae cuncta moventem | Thou, joining the soul, the middle of threefold nature, that moves all things,[^22] |
| 14 | Connectens animam per consona membra resolvis; | Releasest it through consonant members; |
| 15 | Quae cum secta duos motum glomeravit in orbes, | Which, when it has been cut and has wound its motion into two circles, |
| 16 | In semet reditura meat, mentemque profundam | Passes on to return into itself, and goes round the deep mind,[^23] |
| 17 | Circuit, et simili convertit imagine coelum. | And turns heaven in a like image. |
| 18 | Tu causis animas paribus, vitasque minores | Thou by equal causes bringest forth souls and lesser lives,[^24] |
| 19 | Provehis, et levibus sublimes curribus aptans | And, fitting them aloft to light chariots, |
| 20 | In coelum, terramque seris: quas lege benigna | Sowest them into heaven and earth: which by a kindly law, |
| 21 | Ad te conversas reduci facis igne reverti. | Turned toward thee, thou makest to return by returning fire.[^25] |
| 22 | Da, Pater, augustam menti conscendere sedem, | Grant, Father, to the mind to ascend the august seat, |
| 23 | Da fontem lustrare boni, da luce reperta | Grant it to survey the fount of the good, grant, the light found, |
| 24 | In te conspicuos animi defigere visus. | To fix on thee the clear sight of the mind.[^26] |
| 25 | Disjice terrenae nebulas et pondera molis, | Scatter the mists and weights of the earthly mass, |
| 26 | Atque tuo splendore mica: tu namque serenum, | And shine out in thy splendour: for thou art the serene,[^27] |
| 27 | Tu requies tranquilla piis; te cernere finis, | Thou the tranquil rest of the pious; to discern thee is the end, |
| 28 | Principium, vector, dux, semita, terminus idem. | Beginning, carrier, leader, path, limit, the same. |

[^16]: *aevum* is rendered *eternity* here and is OPEN in the glossary: Book V distinguishes *aeternitas* from what is
    merely *perpetuum*, and the word must be fixed against V pr. 6 before the *Consolatio* is translated.
[^17]: *summi* (line 5) goes down one row, to stand with *boni*. INTERPRETATIO: *species tibi insita summi boni, expers
    invidiae.*
[^18]: *Ducis* (line 7) comes up one row and *superno* (line 6) goes down one: the verb must stand before its phrase.
    INTERPRETATIO: *tu producis omnia ab exemplari summo.*
[^19]: *gerens* (line 8) comes up one row and *pulchrum* (line 7) goes down one.
[^20]: *perfectum* is the world, the subject of *absolvere*; *it* is supplied from line 8. INTERPRETATIO: *praecipis
    eumdem perfectum perficere suas partes.* The paraphrase drops *perfectas*; the English keeps it (LV7).
[^21]: *conveniant* (line 11) comes up one row. *frigora* is a poetic plural: *cold*.
[^22]: *Connectens animam* (line 14) comes up one row. *mediam* is the soul as the mean of the threefold nature.
    INTERPRETATIO: *Tu conjungens animam inter mentes insensiles et corpora sensilia mediam, moventemque omnia,
    distribuis eamdem per membra consentanea.* The paraphrase names the two things the soul stands between, which the
    verse does not; and for *resolvis* it gives *distribuis*. The English keeps the verse's pair *joining … releasest*.
[^23]: *Circuit* (line 17) comes up one row. INTERPRETATIO: *circuit animam infimam*, "the lowest soul", for *mentem
    profundam*. That is a departure of sense, and the English follows the verse: *the deep mind* (LV7).
[^24]: *Provehis* (line 19) comes up one row. *paribus*: *equal*, as at I m.7 line 9; INTERPRETATIO: *simili modo*.
    For *levibus curribus* the paraphrase has *corporibus levibus*: the chariots are the editor's bodies, and stay
    chariots.
[^25]: *reduci … igne*: *by returning fire*. INTERPRETATIO construes it as a likeness: *instar ignis, ad locum unde
    venerat, regredientis*.
[^26]: *animi* is *mind* here, as *menti* is in line 22: OPEN in the glossary (the earlier Boethius works render
    *animus* "mind"). INTERPRETATIO: *defigere in te claros conspectus mentis*.
[^27]: *serenum* is the neuter noun, fair sky; *the serene* keeps the root of *serenis* (I m.7 line 9).

---

## *De disciplina scholarium*, the closing verse (PL 64.1238D): four elegiac couplets, 8 lines

The test of LV8 on verse that yields no secure sense: each line is rendered as it construes, nothing is supplied to
join the couplets, and the cruces carry the doubt (`src/english/7783/cruces.md`, "The verse").

| # | Latin (plate, both printings) | English |
|---|---|---|
| 1 | Consiliabar item gnatorum solvere carmen, | I was taking counsel likewise to loose the song of sons, |
| 2 | Obliqua facie surdus ab arce vehor. | With slanting face, deaf, I am carried from the citadel. |
| 3 | Non pudeat struxisse dolos ex aggere sato, | Let it not shame to have built wiles out of a sown mound,[^28] |
| 4 | Rumiferos sonitus dum movet ampla seges. | While the ample crop stirs rumour-bearing sounds.[^29] |
| 5 | Aderat interdum rabies contermina ponto. | There was present at times a madness bordering on the sea. |
| 6 | Dum loquor, ex quarto capite confer opus. | While I speak, from the fourth head bring together the work. |
| 7 | Vos precor, o juvenes quibus est celebranda juventus, | I pray you, O young men, by whom youth is to be celebrated,[^30] |
| 8 | Suggerat innocuos nunc mea lyra modos. | Let my lyre now supply harmless measures. |

[^28]: By classical quantities this line will not scan at *sato* (the participle of *serere* has a short *a*), nor
    line 5 at *Aderat*, line 6 at *capite*, line 8 at *lyra*. Both printings print all four. LV8: the metre is a lead
    to the plate and the plate has been read; the words stand, and the crux says the lines do not scan.
[^29]: *Rumiferos* is a coinage: one hyphenated epithet (LV4).
[^30]: Changed in the pilot from "You I pray, o young men": plain English order (LV2), and the vocative *O* takes the
    capital the corpus gives it. *Vos* is plural: *you* (Pattern 17).
