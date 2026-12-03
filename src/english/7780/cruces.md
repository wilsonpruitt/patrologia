# Boethius, *De Trinitate* (Opuscula sacra I; PL 64.1247–1256A), cruces

Four chunks, translated 2026-12-02 in the single B-2 Opus stint (plate read, notes, TEI patches, re-chunk, anchors,
translation, verify). `verify-english.mjs 7780`: `verify OK: 4 chunks, columns/notes/sections aligned, no duplicate paragraphs`.

**Apparatus fired: 1 `[nt:]` (Migne's one foot note, letter-keyed) · 2 `[cj:]` (1249A, 1251C) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[ed:]`.**

## §0 · MASTER GLOSSARY for the four Tier B tractates (7780 *De Trinitate*, 7786 *Utrum Pater*, 7791 *Quomodo substantiae*, 7785 *Contra Eutychen*)

One English rendering per Latin term across all four works. Written by B-2 after reading ahead in the Latin of 7786, 7791 and
7785 (Corpus Corporum TEI). The Greek equivalences are Boethius's own, from *Contra Eutychen* (*Idem est igitur οὐσίαν esse quod
essentiam, idem οὐσίωσιν quod subsistentiam, idem ὑπόστασιν quod substantiam, idem est πρόσωπον quod personam*): the Greek stays
Greek, in italics, and the English gives the Latin word he sets beside it.

| Latin | English | Greek (as Boethius equates it) / note |
|---|---|---|
| *substantia* | substance | *ὑπόστασις* (CE). Plural *substantiae* "substances". Never "hypostasis" in the English: where the Latin has *substantia* the English has "substance" even when it answers *ὑπόστασις* |
| *substare*, *substant* | to stand under, stand under | *ὑφίστασθαι* (CE: *sub illis enim stat*; the English keeps the etymology Boethius argues from) |
| *subsistentia* | subsistence | *οὐσίωσις* |
| *subsistere* | to subsist | *οὐσιῶσθαι* |
| *essentia* | essence | *οὐσία* (CE *Αἱ οὐσίαι … id est, Essentiae*) |
| *natura* | nature | |
| *persona* | person | *πρόσωπον*; plural *personae* "persons" |
| *hypostasis* | not printed in Latin; the Greek *ὑπόστασις* stays Greek, and Boethius's Latin for it is *substantia* "substance" | |
| *forma* | form | *imago* "image" kept apart (7780 1250B, 1250D) |
| *esse* (verb as noun) | being; "to be" where it is plainly infinitival (*idem est esse Deo quod justo*, "to be God is the same as to be just") | *εἶναι* |
| *ipsum esse* | being itself | |
| *id quod est* | that which is (as a noun phrase: *diversum est esse et id quod est*); with a subject, "that which it is" (*Reliqua enim non sunt id quod sunt*, "the rest are not that which they are") | |
| *esse aliquid* | to be something | 7791 |
| *participare*, *participatio* | to participate (in), participation | |
| *praedicatio* | predication | |
| *praedicari* / *praedicare* | to be predicated / to predicate | |
| *praedicamentum* | category | 7780 1252A (*Decem omnino praedicamenta*) |
| *relatio* | relation | |
| *relativus*, *relativa* (n. pl.) | relative, relatives | |
| *ad aliquid* | relative to something | the category; kept distinct from *relatio* "relation" |
| *referri ad* | to be referred to | |
| *communis animi conceptio* | common conception of the mind | 7791; plural "common conceptions of the mind" |
| *bonum* | good (the good; *primum bonum* "the first good") | *bonitas* "goodness" |
| *unio* | union | does not occur in the four TEI texts as read ahead; reserved |
| *copulatio*, *copulate* | coupling, coupledly | 7785; 7780 1252B *conjuncte atque copulate* "conjoinedly and coupledly" |
| *conjunctio*, *conjungere*, *conjuncte* | conjunction, to join, conjoinedly | |
| *adsumptio* / *assumptio*, *assumere* | assumption, to assume | 7785 prints *assum-* throughout |
| *Deus* | God | |
| *divinitas* | divinity | *deitas* "deity" kept apart (7786, 7785) |
| *divinus* | divine | |
| *homo* | man | |
| *humanitas* | humanity | |
| *substantialiter* | substantially | 7786 |
| *secundum se* | in respect of itself | 7780 Chs. V–VI; *secundum seipsum* the same |
| *secundum rem* | according to the thing | 7780 1253D |
| *accidens*, *accidere* | accident, to happen to | |
| *subjectum*, *subjectus* | subject, subject (to) | |
| *materia* | matter | |
| *differentia* / *indifferentia* | difference / non-difference | |
| *alteritas* | otherness | |
| *diversitas*, *diversus* | diversity, diverse | |
| *pluralitas* | plurality | |
| *numerus* | number | *numeratio* "numeration", *enumeratio* "enumeration", *iteratio* "iteration" |
| *unitas*, *unum* | unity, one | |
| *trinitas* / *Trinitas* | trinity / Trinity (capital as printed) | |
| *individuus* | individual | 7785 *individua substantia* "individual substance" |
| *genus*, *species* | genus, species | |
| *proprietas* | property | |
| *intellectus*, *intelligere* | understanding, to understand | |
| *aeternitas* / *sempiternitas* | eternity / sempiternity | 7780 1253A–B |
| *theologica*, *mathematica*, *naturalis* | theological, mathematical, natural | 7780 1250A |
| *rationaliter*, *disciplinaliter*, *intellectualiter* | rationally, by discipline, intellectually | 7780 1250B |
| *abstractus* / *inabstractus* | abstract / unabstracted | 7780 1250A |
| *multivocus* | multivocal | 7780 1251D |
| *fides* | faith | |
| *catholicus* | catholic (lower case where it means "universal", 1249C); "the Catholics" for *Catholici* (1251C) | |
| *vos*, *vester* (the addressee) | you, your | Pattern 17: Boethius writes the plural to Symmachus; 7786 (*ut me instruas peto*, *diversus es*) and 7791 (*Postulas*, *Tuus*) address their recipient in the singular and take "thou" |

## CONVENTIONS (this work)

1. **Title.** The plate (p641, mid-page under Migne's *MONITUM*) prints the title block **QUOMODO TRINITAS UNUS DEUS / AC NON TRES DII. / [key] AD Q. AUR. MEMM. SYMMACHUM V. C. ET ILLUSTRISSIMUM EXCONSULEM ORD. / ATQUE PATRICIUM SOCERUM SUUM.** Running heads: p641 *AN. MANL. SEV. BOETII*; pp. 642, 644 *DE TRINITATE LIBER.*; p643 *AN. MANL. SEV. BOETII*; p645 *IN LIBRUM DE TRINITATE* (Gilbert's). Our TEI has no title block, only the head *PROOEMIUM.*; works.json title *De Trinitate*. Nothing was retitled and no title was restored (the 7779 precedent); Wilson decides whether the title block is restored by a TEI patch. The second printing (p617) prints the dedication line without *MEMM.*
2. **Migne's foot note, letter layer.** Keyed by a raised letter (a worn bowl on our copy; *(a)* on the second printing) at the dedication line, recovered whole, `[cn: a | …]` at our head *PROOEMIUM.* (key absent from our TEI, the 7790 precedent), with a translated `[nt:]` at the English head. Text: *Titulum hunc integrum ex bibl. Regiæ vetustiori et ex S. Victoris optimæ fidei codd. descripsimus et præfiximus, qui ex omnibus scripturam hanc soli retinuerant.* Our copy is worn in *Victo[r]is* and *opti[m]æ*; every word is clean on the second printing.
3. **Bounds.** The text is printed whole (not as lemmata): 1247 (p641, under the *MONITUM*) to 1256A *vota supplebunt.* (top of p645). Gilbert of Poitiers' commentary, *GILBERTI PORRETAE COMMENTARIA IN LIBRUM DE TRINITATE*, begins under a rule on the same page; it is not ours. Migne's *MONITUM* (*Libros quaestionum Anitii …*) before the title is not in our TEI and is not ours.
4. **Column 1255 → 1256.** The TEI runs 1255A straight to 1256A; the plate's Boethius text fills only the top of p645 (1255A and 1256A) before Gilbert begins. Not a gap (runbook false positive 1).
5. **TEI patches (7), all applied before chunking, no chunk boundary moved** (`data/tei-patches/7780.json`): 1251C *numera io* → *numeratio* (E11: blank sort on our copy, clean on the second printing); 1252B *incaeteris* → *in caeteris* (line-break fusion, both printings divide); 1253D *quo subjectus* → *qui subjectus* (worn on our copy, *qui* on the second printing); 1254A *comparati ne* → *comparatione* (E11); 1254B comma after *accedente* removed (neither printing has one); 1254D *referii* → *referri*; 1256A *Se de* → *Sed de*.
6. **Greek** (1250A *ἀνεπεξαίρετος*, 1250B *κατὰ τὴν ὕλην*): read at 600 dpi on our copy and on the second printing; our TEI agrees, accent and breathing included; no patch. Kept Greek, in italics, beside the English of the Latin Boethius gives it ("unabstracted", "formless matter").
7. **The addressee** is plural (*vobis*, *vestri*) throughout: "you" (Pattern 17).
8. **Segmenter.** `mark-sentences` made three paragraphs that hold only a column mark (0000 `⟦p1⟧` [1247] and `⟦p4⟧` [1250A]; 0002 `⟦p1⟧` [1252A]); reproduced as they stand.

## Cruces

- **1249A *Sed ne tantum a nobis quaeri oportet quantum humanae rationis intuitus ad divinitatis valet celsa conscendere*.** Printed so on BOTH printings (p642; w2 p618). *ne* with indicative *oportet* does not construe, and the negation cannot simply be carried as "not" without reversing the sense the next clause supports (*nam caeteris quoque artibus idem quasi quidam finis est constitutus, quousque potest via rationis accedere*: only as much is to be asked as reason can reach). Rendered literally ("But lest so much ought to be sought from us as …") with `[cj: *ne*; read *Sed tantum*, "but only so much"]` under Pattern 18 (an intruded negation in a sentence too broken to assert anything: the 2026-08-15 ruling). The conjecture is ours; the received reading of the tractate is not consulted here.
- **1251C *Catholicis vero in differentia constituentibus*.** Printed so on BOTH printings (our copy p643 *in different a*, the a worn; w2 p619 *veroin differentia*). Boethius's own text settles it: *Cujus conjunctionis ratio est indifferentia* (1249C), *Non est igitur inter eos in omni re indifferentia* (1251D), *indifferentia vel substantiae* (1254D). Rendered "establishing [it] in difference" with `[cj: *differentia*; read *indifferentia*, "non-difference"]`: the faithful English makes the Catholics posit the very difference the chapter denies. *constituentibus* has no expressed object; "[it]" supplied.
- **1251B *Etenim unum res est unitas, qua unum dicimus*.** No stop after *res est*; rendered as printed, "For one, the thing, is unity, by which we say one." A stop after *est* (one is a thing; unity, that by which we say one) would give the cleaner distinction the paragraph is drawing; not supplied (Pattern 8).
- **1251B *dualitas nihil, sed tantum dualitas*.** Printed so; rendered literally ("duality is nothing, but only duality"). The sentence is elliptical (duality is no thing, but only the duality by which two become two); nothing supplied beyond the printed words.
- **1251A–B *ne vel accidentibus … distat*.** *ne* with indicative; rendered "lest he be distant". The negation is carried.
- **1251D *mucro et ensis et ipse est et idem* / *idem equidem est, non vero ipse*.** "is both itself and the same" / "is the same indeed, but not itself"; *ipse* "itself" and *idem* "the same" are kept apart because the argument turns on them.
- **1253A *tantumque inter nostrarum rerum praesens, quod est, nunc, ad divinarum*.** No verb is printed; "[lies]" and "[and that]" supplied: "so much [lies] between the present of our things, which is now, [and that] of divine things". The comparison is stated with *inter … ad*, as printed.
- **1253A *quasi omni praeterito fuerit, omni quoque modo sit praesenti*.** *modo* can be the adverb "now" or "in [some] way"; rendered "in some way", the plainer construal of the printed order.
- **1253B *Rursus nihil de eo quod est esse de utrisque dictum est*.** Rendered "nothing has been said of either concerning that which is being": the categories *habere* and *facere* say nothing of the being of man or God.
- **1253C *si tamen interim, divinum illud semper, tempus dici potest*.** Rendered "if, however, that divine always can meanwhile be called time".
- **1253D *qui subjectus non est*.** Our TEI read *quo*; patched (Convention 5). The English renders *qui*.
- **1254C *non faciet alteritatem rerum, de qua dicitur, sed, si dici potest, quo quidem modo id quod vix intelligi potuit, interpretatum est personarum*.** Printed so (p644, both printings); *de qua* singular after *rerum*. Rendered as closely as the words allow: "it will not make an otherness of things, of which it is said, but, if it can be said, in which way indeed that which could scarcely be understood has been interpreted, of persons." The sense is an otherness of persons rather than of things; nothing supplied.
- **1254D *Trium igitur idonee constituta est unitas*.** "The unity of the three".
- **1256A *vestrae statuit pronuntiationis auctoritas*.** Our TEI *statuit*; our copy is worn past reading at two letters (*st?iu?t*, 600 dpi); the second printing (p621) prints *statuet* "will decide". *statuit* construes ("has decided"), so under E11 nothing changes; the English renders *statuit* and the crux records the second printing's future.
- **1256A *Quod si ultra se humanitas nequivit ascendere*.** Our copy *humani as* (worn t); second printing and TEI *humanitas*. Copy defect, no marker.
- **Printing differences, second printing, not ours:** title line without *MEMM.*; foot key *(a)*; line breaks differ throughout; at 1250C the second printing's lines *Quocirca hoc vere unum, in quo* / *nullum in eo aliud …* are set in a different order from ours (seen at reduced size, not collated; our copy and TEI agree).

## Polarity read (my own chunks 0000–0003, read pair against pair after verify)

Negations checked one by one and carried: 1248 *neque enim famae jactatione … excitamur*; *non aliam … nisi*; 1249A *non agnoscenda*; *nequiverint*; *Sed ne tantum* (carried as "lest", `[cj:]`); 1249B *Neque enim medicina semper*; *nulla erit culpa*; *si nihil … omiserit*; 1249C *non tres Dii*; *nec pluralitas … intelligi potest*; 1249D *neque genere, neque specie*; *nullo modo possumus*; *non obtinebunt*; 1250A–B *non possunt* (twice); *neque diduci*; *nec imago*; *non secundum aes*, *non secundum terram*, *non secundum informem materiam*; 1250C *Nihil … secundum materiam*; *non sunt id quod sunt*; *non hoc vel hoc*; *non vel corpus vel anima*; *non est id quod est*; *non est ex hoc atque hoc*; *nullo nititur*; *nullus numerus, nullum … aliud*; *neque … subjectum fieri potest*; 1250D *non possunt*; *non ita accidentia suscipit*; *non poterit … nec vero inesse*; *neque enim esset forma*; *non sunt in materia*; 1251A *Nulla … nulla … nulla … nec numerus*; 1251A *nullo differt, ne … distat*; *nulla … nulla … nec numerus*; *non faciunt pluralitatem*; *ac non ad ipsum numerum*; 1251B *minime facit*; *dualitas nihil*; *non facit pluralitatem*; *non numeratio*; 1251C *non numeratio*; *non tres soles*; *Non igitur … idcirco … numerum facit*; *neque aliud esse quam*; 1251D *non omnem … repetitionem*; *Non vero ita dicitur*; *non vero ipse*; *Minime*; *negatur*; *Non est … in omni re indifferentia*; 1252A *omnino non potest praedicari*; *non est vere substantia*; 1252B *non accidentem*; *neque enim aliud est*; *nec ulla pluralitas*; 1252C *non integre*; *nec substantia*; *quae non sunt homo*; *nihil enim aliud … nisi*; 1252D *neque de Deo, neque de caeteris*; *ut non quasi ipsa sit res*; *Non enim ita*; *nec quasi circumfusus*; *non ita*; *non quod in omni sit loco*; *omnino … in loco esse non potest*; *non suscipiatur*; 1253A *nusquam in loco*; *sed non in loco*; *non quasi esse aliquid*; *non ita*; 1253B *neque movens sese*; *nihil … dictum est*; 1253C *nihil tale*; *sed non quo* (twice); *non oportet; neque enim sunt*; *ut non esse*; 1253D *qui subjectus non est*; 1253D–1254A *non videntur*; *an minime*; *at non etiamsi*; *non accidit*; *non eam per se*; *Non igitur dici potest*; *non in eo quod est esse*; 1254B *nec semper ad aliud*; *non quod ille ipse sinister sit*; *non quod ita sit*; *minime vero ex sese*; *non faciunt*, *nihil alternare*, *nullamque … variare*; *nihilque aliud … nisi sola relatione*; *non praedicatur*; 1254C *non faciet alteritatem*; *non locis*; *Neque accessisse*; *non enim coepit … unquam*; 1254C–D *minime locis distare*; *nullas habet differentias*; *a nullo eorum differt*; *nihil … nisi Deus*; *non facit modis omnibus*; 1254D *nulla relatio*; 1255A *qui Filius non est, nec idem uterque*; *non semper … ut semper*; 1256A *non potest inveniri*; *nulla imaginatione*; *an minime*; *nequivit*.
Comparatives and agency checked: 1249B *quantum … difficilior … tam facilior*; *iteratio potius … non numeratio*; 1251C *repetitio de eodem, quam enumeratio diversi* ("rather than"); 1252C *homo alter, alter est justus*; 1254B dexter/sinister (who stands, who approaches, who becomes which: checked clause by clause); 1255A *substantia continet unitatem, relatio multiplicat trinitatem*; 1256A *quantum imbecillitas subtrahit, vota supplebunt*.
**Result: 0 sites of ours. All four chunks (0000, 0001, 0002, 0003) read and clean.** The two plate readings that contradict their neighbours (1249A *ne*, 1251C *in differentia*) are Migne's, printed on both printings, carried and glossed with `[cj:]` (above).

## Blind read (orchestrator, 2026-12-02)
A blind Opus polarity read of chunks 0000–0003 found 0 sites of ours and confirmed the two Migne sites already marked (1249A *ne*, 1251C *in differentia*). It also raised 1254A: *at non etiamsi abstuleris albedinem, abstuleris quoque album* (s4) against *qua sublata perit nimirum album* (s5). Rejected as a polarity site: both columns agree, and the tension (the white thing survives the loss of whiteness as a subject, but perishes as white) is Boethius's own contrast with the master and servant, not a dropped or intrusive negative. Rendered as printed.
