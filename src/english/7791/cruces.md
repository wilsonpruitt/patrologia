# Boethius, *Quomodo substantiae bonae sint* (*De hebdomadibus*), PL 64.1311A–1314C, cruces

One chunk, translated 2026-12-02 in the single B-1 Opus stint together with 7786 (plate read, notes, re-chunk, anchors, translation, verify).
`verify-english.mjs 7791`: OK.

**Apparatus fired: 1 `[nt:]` (Migne's letter-keyed foot note) · 0 `[sic:]` · 0 `[var:]` · 0 `[d:]` · 0 `[cj:]` · 0 `[ed:]`.**

**Plate: every page read this stint, word by word.** Our copy `raw/scans/pl064/pl064.pdf`, PDF page = (column + 35)/2, corners first:
p673 = 1311 / 131[2, last digit worn]; p674 = 1313 / 1314. 300 dpi, 600 dpi on doubtful sorts. p672 (1309 / 1310) viewed only for the bounds.
Second witness `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, p649 = 1311 / 1312 (page = (column − 13)/2 holds), used for the note and
two sorts; on this page it is a DIFFERENT SETTING (line breaks differ from 1312A on) with faults of its own (*nullo moda sunt*, *bona* omitted).
**Our TEI agrees with our plate at every word on both pages.** No TEI patch. Reads in `data/briefs/7791-PLATE-READS.json`.

**Where the work stands on the page.** p672 is Gilbert of Poitiers' commentary on *De praedicatione trium personarum* (running head
`GILBERTI PORRETÆ COMMENTARIA.`), ending at the foot of 1310. The work opens at the top of p673 under its full-width title and runs WHOLE,
not in lemmata, to 1314C on p674 (*omnia vero bona.*), under the running head `IN LIB. QUOMODO SUBST. BONÆ SINT GILBERTI PORRETÆ COMMENTARIA.`;
a rule, then the full-width title `GILBERTI PORRETÆ COMMENTARIA / IN LIBRUM QUOMODO SUBSTANTIÆ BONÆ SINT.` and Gilbert's commentary fill the
rest of p674. Nothing of Gilbert's was recovered or translated; p674 has no foot note belonging to Boethius.

## Titles (reported, NOT changed)

- **Plate head (p673):** `QUOMODO SUBSTANTIÆ IN EO QUOD SINT, BONÆ SINT,` / `CUM NON SINT SUBSTANTIALIA BONA, LIBER,` / `AD JOANNEM DIACONUM ECCLESIÆ ROMANÆ.` Running head `AN. MANL. SEV. BOETII QUOMODO SUBSTANTIÆ BONÆ SINT LIBER.` The name *De hebdomadibus* is not printed anywhere on the two pages.
- **Our TEI / works.json:** *Quomodo substantiae bonae sint*; English head "How Substances Are Good". Nothing retitled.

## The axioms are NOT a list on the plate

The brief anticipated a numbered list. Migne sets the terms and rules as running prose: the first paragraph runs from *Postulas* through the
definition of a common conception and the first axioms to *hic substantia significatur.*, a new paragraph opens at *Omne quod est*, and
the next at *Quaestio vero*; no numbers, no line per axiom. Our TEI's paragraphs (*Postulas*, *Omne quod est*, *Quaestio vero*, *Huic
quaestioni*, *Qua in re*) match the plate's five exactly, so no `</p><p>` patch was made and the English keeps the plate's five paragraphs
(Pattern 8a).

## Migne's note (letter layer, `ª` on our copy, `(a)` on the second printing; `[cn: a | …]` with a translated `[nt:]`)

1. **p673, col 1311A, at *Postulas ut, ª ex hebdomadibus nostris*.** Full-width at the foot of p673: *Nimirum partiturus erat breviores has scriptiones suas per hebdomadas, sicut Titus Livius divinum opus suum per decades, Sabellicus per enneades.* Our copy worn at *divi[n]um*, *S[a]bellicus*; clean on the second witness. The `[nt:]` stands after "Thou askest that," as the key does after *Postulas ut,*.

`inject-plate-notes.mjs 7791 --dry-run`: 1 injected, 0 skipped. Re-chunk placed it.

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

- **1311A *ex hebdomadibus nostris*, 1311A *Hebdomadas vero ego mihi ipse commentor*.** Kept as the term of art *hebdomads* in italics (Migne's note takes it as a division of writings by sevens); not resolved to "sevens" or "groups of seven" in the text.
- **1311B *velut si hanc proponas: Si duobus aequalibus aequalia auferas, quae relinquuntur aequalia esse*.** The axiom is an accusative-and-infinitive governed by *proponas*; rendered "that the things which remain are equal", keeping the indirect form. Second person singular throughout (*proponas*, *auferas*, *postulas*): "thou".
- **1311B *est atque consistit*.** "is and consists" (glossary *consistere*), not "subsists", so as not to borrow *subsistentia*'s English.
- **1312A *bona ipsa sun[t] ;*.** Our copy has lost or worn the final *t* (a blank and a speck before the semicolon at 600 dpi); the second printing p649 prints *sunt ;*, as does the TEI. A defect of our copy, not shared by the TEI: no marker (A1/A2 *a iis* precedent).
- **1312A *album non est. et de caeteris*.** Our copy shows a full point (very likely a comma that lost its tail, as elsewhere on this 1-bit copy); the second printing and the TEI have a comma. Both construe; E11 changes nothing where the TEI construes. The English follows the TEI's comma.
- **1312A *sed concessum est*.** ~~Elliptical~~ (orchestrator, after the blind read): as printed, "but it has been granted" grants the clause before it, and the next sentence (s3) denies it. The argument needs the step *non igitur ad bonum tendunt* ("they do not, therefore, tend to the good"), which the received text of the tractate prints before *Sed concessum est*, granted at 1311D that all things tend to the good. Migne lacks it on our plate (collated word by word by stint B-1; TEI agrees). Rendered as printed with a `[cj:]` (Pattern 18: the type is sound, the faithful English misleads). Polarity site, Migne's; not ours.
- **1312B *non est dubium quin substantialia, cum sint bona, primo sint bono similia*.** *substantialia* stands without a noun; rendered "being substantial, since they are good", not expanded to "substantial goods".
- **1312B *sed nec participant bonitate, nullo enim modo ad bonum tenderent*.** *bonitate* ablative here against *bonitatem* accusative at 1312A (*non participant bonitatem*); both are "participate in goodness". The *enim* clause is printed without its condition ("for [if they did] they would in no way tend to the good") and is rendered as printed, "for they would in no way tend to the good".
- **1312D–1313A *Igitur si ullo modo essent non a bono, ac bona essent, ac non idem essent quod bona, sed eis aliud esset esse, aliud bonis esse; quod si …*.** The first *si* clause has no apodosis before *quod si* opens the next; rendered as printed with its anacoluthon. (The punctuation after *essent non a bono* is the plate's.)
- **1313A *nec potius viderentur, sed videretur*.** Plural then singular: the things would not seem to be the principle, rather "it" (the principle, the one good) would; rendered "nor rather would they seem, but it would seem".
- **1313A *nec esse omnino poterant, nisi … voluisset*.** Indicative *poterant* in a past unreal condition; rendered "they could not even be at all, unless … had willed".
- **1313B *quoniam non quoquo modo sint res, ipsum esse earum bonum est*.** The *non* governs *quoquo modo*, not *bonum est*: "since it is not in whatever way things may be that their very being is good". Checked so that the English cannot be read as denying that their being is good.
- **1314A *et praeter bonum et non ex bono essent*.** "both apart from the good and not from the good".
- **1314A–B *voluntatem vero non albi non sunt comitata*.** Two negations, both carried: "the will of one not white they have not accompanied".
- **1314B *Ne hoc quidem*.** "Not even this", the answer to the objection that all things must then be just.
- **1314B *sed idem nobis est, esse omnibus bonis, in eo quod sumus*.** As printed, *esse omnibus bonis* is a dative-predicate infinitive ("for all of us to be good") set after a comma as the content of *idem*: rendered "but for us it is the same thing, for all of us to be good, in that we are". The sense is that being good is the same, for us all, as being; the English keeps the printed construction rather than recasting it.
- **1314C *alia quidem justa, alia aliud*.** "some are just, others something else".

## Polarity read (own)

Negations checked against the Latin: *cum non sint substantialia bona* (1311A); *non sit omnibus notum*; *ne sis … adversus*; *nihil a joco … disjunctum*; *nullus id intelligens neget*; *in loco non esse*; *non vulgus, sed docti*; *nondum est*; *nullo modo aliquo participat*; *nihil aliud praeter se* (1311B–C); *nullo modo bona sunt* (twice), *album non est*, *Non igitur participatione*, *non participant bonitatem* (1312A); *non est dubium*, *nihil … praeter seipsum*, *Non sunt igitur*, *non in his*, *non sunt igitur*, *nec participant*, *nullo enim modo*, *nullo igitur modo* (1312B); *non possint*, *nullus actus*, *minime defluxissent* (1312B–C); *non sinit*, *minime haberent*, *non a bono*, *non idem* (1312D); *neque … neque … nec … nisi*, *non res, sed*, *nec potius*, *aliudque nihil*, *non sunt simplicia, nec … nisi* (1313A); *non essent … minime* (1313B); *non sunt tamen similia*, *non quoquo modo*, *non potest … nisi*, *neque est simile*, *non enim aliud*, *nisi ab illo*, *non posset*, *non haberent*, *non possent* (1313B–C); *non possent*, *non potuere … nisi*, *non est simile*, *nisi … fluxissent*, *non possent*, *non ex bono* (1314A); *nonne … minime*, *minime vero albus*, *non albi non sunt*, *neque enim*, *non erat albus* (1314A–B); *Ne hoc quidem*, *non est idem*, *non enim simplices*, *non est igitur*, *non etiam justa*, *nec species* (1314B–C). All carried; no comparative reversed; no connective smoothed; no sentence contradicts its neighbour. Sites: 0.
