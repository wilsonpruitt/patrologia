# CENSUS: Victorine tier B second run (B10 De arca Noe mystica, B11 De institutione novitiorum), setup 2026-12-24

**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (the chunks as built, with the setup patches), case-folded, no lemmatiser; `[n:]`, `[cn:]` and the other markers stripped. A form hit is an occurrence, not proof of a sense. Script: `translate/victorine-b2/sweep/census.py` (re-runnable). `charissime/carissimus` (address) is NOT counted as *charitas*; `amicus`, `amarus`, `amen` are not *amor*; see the form lists in the script.

Alphabetic words per work: B10 9,111 · B11 10,678 (total 19,789).

## (a) Negatives per chunk

Counted: *non, nec, neque, nisi, nihil, nunquam/numquam, haud, ne* (the bare word) and the forms of *nullus*. Not counted: *nemo, ullus, nequaquam, nondum, necdum, nonne, neve*, and *non* inside *non solum ... sed etiam* is counted like any other. The reading stint must hold every negative (a dropped or added *non* is the classic slip in this series; the s262 and 1880 copies differ in the marks they print).

| chunk | work | words | non | nec | neque | nisi | nihil | nunquam | haud | ne | nullus-forms | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11073/0000 | B10 | 1190 | 3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 4 |
| 11073/0001 | B10 | 783 | 4 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 7 |
| 11073/0002 | B10 | 865 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 11073/0003 | B10 | 1414 | 18 | 7 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 27 |
| 11073/0004 | B10 | 320 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11073/0005 | B10 | 1308 | 5 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 6 |
| 11073/0006 | B10 | 1040 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |
| 11073/0007 | B10 | 894 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 6 |
| 11073/0008 | B10 | 443 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 11073/0009 | B10 | 854 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 11076/0000 | B11 | 1114 | 10 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 3 | 16 |
| 11076/0001 | B11 | 418 | 7 | 1 | 0 | 0 | 3 | 0 | 0 | 4 | 2 | 17 |
| 11076/0002 | B11 | 950 | 13 | 0 | 4 | 0 | 2 | 3 | 0 | 2 | 1 | 25 |
| 11076/0003 | B11 | 1143 | 17 | 1 | 1 | 5 | 0 | 1 | 0 | 1 | 1 | 27 |
| 11076/0004 | B11 | 720 | 8 | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 13 |
| 11076/0005 | B11 | 868 | 12 | 2 | 0 | 6 | 0 | 1 | 0 | 4 | 2 | 27 |
| 11076/0006 | B11 | 940 | 12 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 17 |
| 11076/0007 | B11 | 1395 | 6 | 10 | 6 | 2 | 2 | 1 | 0 | 2 | 2 | 31 |
| 11076/0008 | B11 | 1069 | 12 | 3 | 3 | 1 | 1 | 2 | 0 | 5 | 0 | 27 |
| 11076/0009 | B11 | 1059 | 14 | 5 | 3 | 0 | 3 | 1 | 0 | 13 | 1 | 40 |
| 11076/0010 | B11 | 1002 | 12 | 2 | 11 | 5 | 1 | 0 | 0 | 0 | 1 | 32 |

Both works: non 159, nec 36, ne 33, neque 30, nisi 26, nullus 19, nihil 15, nunquam 9 (total 327).

## (b) Love words by column (amor/amare; dilectio/diligere and *dilectus*; charitas)

Rendering decided by the coordinator: *amor, amare* = love, *dilectio* = dilection, *charitas* = charity, *diligere* = cherish. Each row gives the column band as the chunk prints it and the counts A (amor/amare family) / D (dilectio, diligere, dilectus family) / C (charitas). Columns with no love word are omitted. *dilectissime/dilecte* as plain address are in D and flagged in the totals note, because the stint must not render them with the doctrinal word.

**B10 (11073)** — A 7, D 3, C 4; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`0684D:0/1/0  0689C:1/0/1  0689D:1/0/0  0691B:0/1/1  (title):1/0/2  0692C:1/0/0  0693B:0/1/0  0696C:1/0/0  0697B:1/0/0  0697C:1/0/0`

**B11 (11076)** — A 13, D 9, C 3; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`0926B:1/0/0  (title):0/2/0  0929A:4/2/0  0929C:1/0/1  0929D:1/0/0  0930C:1/1/1  0931A:0/0/1  0932A:0/1/0  0932C:1/0/0  0933C:1/0/0  0934A:1/0/0  0934D:0/1/0  0937D:2/0/0  0944C:0/1/0  0948C:0/1/0`

Summary: | work | A | D | C |
|---|---|---|---|---|
| B10 11073 | 7 | 3 | 4 |
| B11 11076 | 13 | 9 | 3 |

## (c) Scripture quotations with Migne's locator, collated with the Clementine Vulgate

Method: each `[n: (Book Chap)]` note is taken with the last up to 10 words before it; the best verse of the cited chapter (or the cited verse where Migne gives one) is found by word overlap (folded ae/e, j/i, u/v). `ibid.` takes the previous locator. Score = share of the window's words found in that verse. **A score is a lead, not a verdict**: Migne's Victorines quote from memory and paraphrase, the window may include the introducing words, and the verse the words belong to may be a neighbour. `chapter?` = the best match is in another chapter of the same book (Migne's chapter number may be wrong, or the quotation is from elsewhere); `low` = no verse of the book scores above 0.5. **Read `low` and `weak` as 'a person must look', not as 'wrong': the 10-word window is the words before the note, which very often include Migne's own introducing words (*Sequitur deinde*, *inquit Paulus*) or a quotation that ends earlier, and a paraphrase scores low by construction.** The stint looks at the Vulgate verse for every locator anyway. Psalms are numbered as the Vulgate (as Migne). The reading stint renders the quotation from OUR Latin and records the locator as printed.

| work | col | locator as printed | window before the note | best verse | score | flag |
|---|---|---|---|---|---|---|
| B10 11073 | 0684D | (Cant. VIII.) | quae ascendit de deserto deliciis affluens innixa super dilectum suum | Ct 8:5 | 1.00 | ok |
| B10 11073 | 0684D | (Matth. XVIII) | fuerint in nomine meo ibi ego sum in medio eorum | Mt 18:20 | 0.80 | ok |
| B10 11073 | 0689A | (Ephes. II) | qua nascimur secundum quam dicit Apostolus Natura filii irae sumus | Eph 2:3 | 0.40 | low |
| B10 11073 | 0689B | (Rom. II) | sunt faciunt ejusmodi legem non habentes ipsi sibi sunt lex | Rom 2:14 | 1.00 | ok |
| B10 11073 | 0689C | (Rom. V) | diffusa est charitas per Spiritum sanctum qui datus est eis | Rom 5:5 | 0.80 | ok |
| B10 11073 | 0691A | (Thren. IV) | homines scriptae legis qui secundum prophetae sententiam nutriebantur in croceis | Lam 4:5 | 0.40 | low |
| B10 11073 | 0692D | (Cant. III) | per singulas scalas quasi sexaginta fortes qui ambiunt lectulum Salomonis | Ct 3:7 | 0.50 | weak |
| B10 11073 | 0692D | (Cant. VI) | quasi sexaginta fortes qui ambiunt lectulum Salomonis et sexaginta reginae | Ct 6:7 | 0.40 | weak |
| B10 11073 | 0693A | (Isa. LXVI) | dicente Vermis eorum non morietur et ignis eorum non exstinguetur | Is 66:24 | 0.80 | ok |
| B10 11073 | 0693C | (Apoc. XX) | suspensi ad reditum Sponsi et dicentes Veni Domine Jesu Christe | Apc 20:4 | 0.20 | low |
| B10 11073 | 0693D | (Gen. I) | Scriptura et dicente In principio fecit Deus coelum et terram | Gn 1:1 | 0.70 | ok |
| B10 11073 | 0693D | (Jerem. I) | et destruas et disperdas et dissipes et aedifices et plantes | Jr 1:10 | 1.00 | ok |
| B10 11073 | 0694A | (Psal. XXXVI) | quae Psalmita commemorat dicens Declina a malo et fac bonum | Ps 36:27 | 0.60 | weak |
| B10 11073 | 0694A | (I Esdr. IV) | visionis lumen contemplari sitiunt quasi de Babylone ascendentes ad Jerusalem | - | - | locator not parsed |
| B10 11073 | 0694B | (Eccli. XXXIV) | foliis ejus quasi sub umbraculo meridiano a fervore se abscondunt | Sir 34:2 | 0.10 | low |
| B10 11073 | 0694B | (Matth. XVIII) | significant quod in Evangelio de remissione peccatorum dicitur Septuagies septies | Mt 18:6 | 0.20 | low |
| B10 11073 | 0694B | (Coloss. III) | membra sua quae sunt super terram cum vitiis et concupiscentiis | Col 3:5 | 0.60 | weak |
| B10 11073 | 0694C | (Dan. IV) | ii qui eleemosynis et caeteris misericordiae operibus priora peccata redimunt | Dn 4:24 | 0.30 | low |
| B10 11073 | 0694C | (Psal. L) | et spiritus contribulati juge sacrificium Deo in odorem suavitatis offerunt | Ps 50:19 | 0.40 | low |
| B10 11073 | 0696B | (Gen. I) | est eruditio Judae In principio creavit Deus coelum et terram | Gn 1:1 | 0.70 | ok |
| B10 11073 | 0697A | (Gen. I) | diximus scriptum est In principio fecit Deus coelum et terram | Gn 1:1 | 0.60 | weak |
| B10 11073 | None | (Joan. X) | Quia enim columna Christum significat qui dicit Ego sum ostium | Jo 10:7 | 0.40 | low |
| B10 11073 | 0702A | (Matth. XXV) | mei percipite regnum quod vobis praeparatum est ab initio saeculi | Mt 25:34 | 0.30 | low |
| B10 11073 | 0702B | (ibid.) = (Matth. XXV) | in ignem aeternum qui paratus est diabolo et angelis ejus | Mt 25:41 | 1.00 | ok |
| B11 11076 | 0925B | (Psal. CXVIII) | dicebat Beati immaculati in via qui ambulant in lege Domini | Ps 118:1 | 0.90 | ok |
| B11 11076 | 0925B | (Psal. XVII) | patriam viderat cum dicebat Disciplina tua correxit me in finem | Ps 17:36 | 0.60 | weak |
| B11 11076 | 0925C | (Psal. CXVIII) | viderat cum dicebat Bonitatem et disciplinam et scientiam doce me | Ps 118:66 | 0.70 | ok |
| B11 11076 | 0926A | (ibid.) = (Psal. CXVIII) | haec discenda ostenderet novissime secutus adjunxit Quia mandatis tuis credidi | Ps 118:66 | 0.40 | low |
| B11 11076 | 0926B | (Matth. XIX) | habes et veni sequere me et habebis thesaurum in coelo | Mt 19:21 | 1.00 | ok |
| B11 11076 | None | (Deut. VI) | lege Dei erudiendo dicitur Audi Israel et observa ut facias | Dt 6:3 | 0.60 | weak |
| B11 11076 | None | (Jac. I) | ad audiendum tardus autem ad loquendum et tardus ad iram | Jac 1:19 | 1.00 | ok |
| B11 11076 | 0931C | (Prov. X) | multiloquio peccatum non deerit et in multiloquio peccatum non effugies | Pr 10:19 | 0.80 | ok |
| B11 11076 | 0931D | (Jac. III) | hoc perfectum esse virum qui in lingua sua non offendit | Jac 3:2 | 0.30 | low |
| B11 11076 | 0932A | (ibid.) = (Jac. III) | apostolus carnalem vocat et diabolicam quae versuta est et maligna | Jac 3:6 | 0.40 | low |
| B11 11076 | 0932B | (ibid.) = (Jac. III) | bonis consentiens plena misericordia et fructibus bonis judicans sine simulatione | Jac 3:17 | 1.00 | ok |
| B11 11076 | 0935C | (Prov. VI) | pravo corde machinatur malum et in omni tempore jurgia seminat | Pr 6:14 | 0.90 | ok |
| B11 11076 | 0936C | (Psal. I) | sic sed tanquam pulvis quem projicit ventus a facie terrae | Ps 1:4 | 0.90 | ok |
| B11 11076 | 0937A | (I Tim. II) | apostolum Paulum etiam feminis prohibetur non inquit in veste pretiosa | 1Tim 2:9 | 0.40 | low |
| B11 11076 | 0937A | (Luc. XVI) | et bysso induitur postea in tormentis inferni aeternaliter cruciandus sepelitur | Lc 16:23 | 0.30 | low |
| B11 11076 | 0937C | (Ose. IV) | eis quia ipsi sicut per prophetam dicitur peccata populi comedunt | Os 4:8 | 0.20 | low |
| B11 11076 | 0937C | (Ose. V) | prophetam dicitur peccata populi comedunt et victimas in profundum declinant | Os 5:2 | 0.40 | low |
| B11 11076 | 0937C | (Isa. XXVIII) | animarum suarum convertunt Vae coronae superbiae Ephraim et flori decidenti | Is 28:1 | 0.70 | ok |
| B11 11076 | 0937C | (Isa. XL) | fenum et cecidit flos verbum autem Domini manet in aeternum | Is 40:8 | 1.00 | ok |
| B11 11076 | 0937C | (Eccl. X) | Domini manet in aeternum Quid igitur superbit cinis et pulvis | Ecl 10:2 | 0.20 | low |
| B11 11076 | 0937C | (Jacob. IV) | cinis et pulvis fumus evanescens et vapor ad modicum parens | Jac 4:15 | 0.60 | weak |
| B11 11076 | 0937D | (Eccl. X) | et vermis haereditas ejus haereditabit enim homo vermes bestias serpentes | Ecl 10:2 | 0.20 | low |
| B11 11076 | 0938B | (Prov. VI) | inutilis graditur ore perverso annuit oculis terit pede digito loquitur | Pr 6:13 | 0.60 | weak |
| B11 11076 | 0938D | (Isa. XLVII) | farinam denuda turpitudinem tuam discooperi humerum revela crura transi flumina | Is 47:2 | 1.00 | ok |
| B11 11076 | 0938D | (ibid.) = (Isa. XLVII) | in tenebras filia Chaldaeorum quia non vocaberis ultra domina regnorum | Is 47:5 | 1.00 | ok |
| B11 11076 | 0939A | (Luc. XIV) | qui se exaltat humiliabitur et omnis qui se humiliat exaltabitur | Lc 14:11 | 1.00 | ok |
| B11 11076 | 0939A | (Isa. XLVII) | intra tenebras filia Chaldaeorum quia non vocaberis ultra domina regnorum | Is 47:5 | 1.00 | ok |
| B11 11076 | 0939B | (ibid.) = (Isa. XLVII) | crura transi flumina quia ultra non vocaberis mollis et tenera | Is 47:1 | 0.70 | ok |
| B11 11076 | 0939B | (Isa. III) | pedibus suis composito gradu incedebant decalvabit Dominus verticem filiarum Sion | Is 3:16 | 0.70 | ok |
| B11 11076 | 0939C | (ibid.) = (Isa. III) | et pro crispanti crine calvitium et pro fascia pectorali cilicium | Is 3:24 | 1.00 | ok |
| B11 11076 | 0939D | (Prov. XXIV) | cum vidissem posui in corde meo et exemplo didici disciplinam | Pr 24:32 | 1.00 | ok |
| B11 11076 | 0939D | (Prov. VI.) | didici disciplinam Usquequo piger dormis usquequo de somno non consurgis | Pr 6:9 | 0.40 | low |
| B11 11076 | 0939D | (Prov. XXIV) | quasi cursor egestas tua et mendicitas tua quasi vir armatus | Pr 24:34 | 0.80 | ok |
| B11 11076 | 0940A | (Prov. VI) | parat aestate cibum sibi et congregat quod comedat in hieme | Pr 6:8 | 0.90 | ok |
| B11 11076 | 0940A | (Prov. X) | dentibus et fumus oculis sic piger iis qui miserunt illum | Pr 10:26 | 0.80 | ok |
| B11 11076 | 0940A | (Prov. XII) | dissoluto Manus fortium dominabitur quae autem remissa est tributis serviet | Pr 12:24 | 0.90 | ok |
| B11 11076 | 0940A | (Prov. XIII) | pigro Vult et non vult piger anima autem operantium impinguabitur | Pr 13:4 | 0.90 | ok |
| B11 11076 | 0940A | (Prov. XVIII) | dissolutus est in opere suo frater est sua opera dissipantis | Pr 18:9 | 1.00 | ok |
| B11 11076 | 0940A | (Prov. XIX) | sub ascella et laborat si ad os suum applicuerit eam | Pr 19:24 | 0.60 | chapter? (best Pr 26:15 0.90) |
| B11 11076 | 0940A | (Prov. XXI) | Item Desideria occidunt pigrum noluerunt enim quidquam manus ejus operari | Pr 21:25 | 0.90 | ok |
| B11 11076 | 0940B | (Prov. XXII) | piger Leo est in via in medio platearum occidendus sum | Pr 22:13 | 0.90 | ok |
| B11 11076 | 0940B | (Prov. XXVI) | Sicut ostiam in cardine suo sic piger vertitur in lecto | Pr 26:14 | 0.70 | ok |
| B11 11076 | 0940B | (Eccli. XXII) | lapidabitur piger et omnis qui tetigerit eum excutiet manus suas | Sir 22:2 | 0.80 | ok |
| B11 11076 | 0940C | (Prov. VI) | loquitur pravo corde machinatur malum et omni tempore jurgia seminat | Pr 6:14 | 0.90 | ok |
| B11 11076 | 0941A | (Prov. VII) | juxta angulos insidians apprehensumque deosculatur juvenem et procaci vultu blanditur | Pr 7:13 | 0.70 | ok |
| B11 11076 | 0941A | (ibid.) = (Prov. VII) | animae illius agitur viae inferi domus ejus penetrantes interiora mortis | Pr 7:27 | 0.70 | ok |
| B11 11076 | 0942B | (HORAT. in Arte poet. v. 1-5) | membris ut turpiter atrum Desinat in piscem mulier formosa superne | - | - | locator not parsed |
| B11 11076 | 0942B | (Ibid. v. 7-10) = (Prov. VII) | Fingentur species ut nec pes nec caput uni Reddatur formae | Pr 7:11 | 0.20 | low |
| B11 11076 | 0942C | (Prov. VI) | memoratur In eo enim quod dicitur Homo apostata vir inutilis | Pr 6:12 | 0.40 | low |
| B11 11076 | 0942D | (ibid.) = (Prov. VI) | dicitur graditur ore perverso terit pede annuit oculus digito loquitur | Pr 6:13 | 0.50 | weak |
| B11 11076 | 0942D | (Eccl. XIX) | corporis et risus dentium et ingressus hominis enuntiant de illo | Ecl 6:3 | 0.40 | low |
| B11 11076 | 0944C | (Eccl. XXII) | verbum non audienti quasi qui excitat dormientem de gravi somno | Ecl 8:13 | 0.30 | low |
| B11 11076 | 0944C | (ibid.) = (Eccl. XXII) | Cum stulto ne multum loquaris et cum insensato ne abieris | Ecl 5:1 | 0.40 | low |
| B11 11076 | 0944D | (Prov. IX) | occasionem et addetur ei sapientia Doce justum et festinabit accipere | Pr 9:9 | 1.00 | ok |
| B11 11076 | 0944D | (Eccl. XXXVII) | annuali de consummatione anni cum servo pigro de multa operatione | Ecl 12:1 | 0.30 | low |
| B11 11076 | 0946C | (Prov. XXV) | aurea in lectis argenteis qui loquitur verbum in tempore suo | Pr 25:11 | 1.00 | ok |
| B11 11076 | 0946D | (Eccli. III) | loquendi et tempus tacendi sed tempus tacendi et tempus loquendi | Sir 3:22 | 0.30 | weak |
| B11 11076 | 0947B | (Job XXIX) | meis addere nihil audebant et super illos stillabat eloquium meum | Job 29:22 | 1.00 | ok |
| B11 11076 | 0947B | (Joan. XVI) | Adhuc multa habeo vobis dicere sed non potestis portare modo | Jo 16:12 | 1.00 | ok |
| B11 11076 | 0947C | (Prov. X) | peccatum non deerit qui autem moderatur labia sua prudentissimus est | Pr 10:19 | 1.00 | ok |
| B11 11076 | 0947C | (ibid.) = (Prov. X) | est Item Labia justi considerant placita et os impiorum perversa | Pr 10:32 | 0.80 | ok |
| B11 11076 | 0947C | (Prov. XVIII) | respondet quam audiat stultum se esse demonstrat et confusione dignissimum | Pr 18:13 | 0.90 | ok |
| B11 11076 | 0947C | (Eccli. V) | manus tua super os tuum ne capiaris in verbo indisciplinato | Sir 5:14 | 1.00 | ok |
| B11 11076 | 0947D | (Eccle. XI) | ne respondeas verbum et in medio seniorum ne adjicias loqui | Ecl 11:6 | 0.30 | low |
| B11 11076 | 0947D | (Prov. XXIII) | In auribus insipientium ne loquaris quia despicient doctrinam eloquii tui | Pr 23:9 | 0.90 | ok |
| B11 11076 | 0947D | (Prov. XXIV) | tui Item Ne contendas cum pessimis et ne aemuleris impios | Pr 24:19 | 0.70 | ok |
| B11 11076 | 0947D | (Prov. XXIX) | cum stulto contenderit sive irascatur sive rideat non inveniet requiem | Pr 29:9 | 1.00 | ok |
| B11 11076 | 0948C | (Prov. XVI) | contemptibilem faciat Salomon ostendit dicens Non decent stultum verba composita | Pr 16:24 | 0.20 | weak |
| B11 11076 | 0948C | (Prov. XVII) | composita Et iterum Non est speciosa in ore stulti parabola | Pr 17:20 | 0.40 | low |
| B11 11076 | 0948C | (Prov. XXVI) | parabola Et iterum Fons vitae eruditio possidentis doctrina stultorum fatuitas | Pr 26:7 | 0.20 | chapter? (best Pr 16:22 0.70) |
| B11 11076 | 0948C | (Prov. XII) | noscitur vir qui autem vanus et excors est patebit contemptui | Pr 12:8 | 0.90 | ok |
| B11 11076 | 0948D | (Prov. XXVI) | habet claudus tibias sic indecens est in ore stultorum parabola | Pr 26:7 | 1.00 | ok |
| B11 11076 | 0948D | (Prov. XXIV) | dicens Excelsa stulto sapientia in porta non aperiet os suum | Pr 24:7 | 0.90 | ok |
| B11 11076 | 0948D | (Prov. XVIII) | iterum dicit Cum obsecrationibus loquetur pauper et dives effabitur rigide | Pr 18:23 | 0.80 | ok |
| B11 11076 | 0948D | (Isa. XLII) | Non clamabit neque accipiet personam neque audietur foris vox ejus | Is 42:2 | 1.00 | ok |
| B11 11076 | 0949A | (Prov. XVIII) | Labia stulti immiscent se rixis et os ejus jurgia provocat | Pr 18:6 | 0.90 | ok |
| B11 11076 | 0949A | (Prov. XIX) | falsus non erit impunitus et qui mendacia loquitur non effugiet | Pr 19:5 | 1.00 | ok |
| B11 11076 | 0949A | (Eccl. VI) | et inimicos mitigat et lingua eucharis in bono viro abundat | Ecl 6:10 | 0.30 | low |
| B11 11076 | 0949B | (Luc. XXVI) | loquacitati servierat post in inferno positus vehementius in lingua ardebat | Lc 2:34 | 0.30 | low |

Totals: ok 58, low 29, weak 12, unparsed 2, chapter? 2 (of 103 notes).

## (d) Passages shared between the two works and the other Hugh/Richard (and Victorine-attributed) TEI on disk

Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between each of the two TEI and (1) each other (B10/B11), including *De arca Noe morali* 11072 and the nine first-run works 11533 11074 11071 11077 11060 11538 11540 11541 11090, (2) every other TEI on disk whose author is a Victorine, 11072 and the nine first-run works among them (Hugh, Richard, Achard, Adam, Gilduin, Walter, Odo, Gausselmus, Ervisius, Guarinus, plus the *auctor incertus (Hugo de S. Victore?)* items): 78 files. Overlapping 8-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use (very common: look at the words), (ii) one work borrowing from or being excerpted in another (the *Miscellanea*, the *Sententiae*, *Allegoriae*), (iii) a real parallel passage that bears on attribution.

Total runs of 8+ words: **41**, in 19 (work, other) pairs. Words in those runs per work:

| work | runs | words in runs | pairs with the other of the two | pairs with other Victorine TEI |
|---|---|---|---|---|
| B10 11073 | 18 | 187 | 0 | 9 |
| B11 11076 | 23 | 218 | 0 | 10 |

Pairs, with run count, words and the longest run (13 or more words shown in full only in the TSV):

| this | other | runs | words | longest | col here / col there | opening of longest |
|---|---|---|---|---|---|---|
| B11 11076 | 11535 | 9 | 89 | 17 | 0947B / 1314D | et intenti tacebant ad consilium meum verbis meis addere nihil audebant et super |
| B10 11073 | 11072 | 4 | 43 | 14 | 0698C / 0637D | Tertius modus est quando consideramus quomodo utatur Deus ministerio creaturarum |
| B10 11073 | 11082 | 5 | 53 | 14 | 0688C / 0312D | hominum id est homines naturalis legis homines scriptae legis homines gratiae Ho |
| B10 11073 | 11063 | 1 | 13 | 13 | 0684D / 0393D | Quae est ista quae ascendit de deserto deliciis affluens innixa super dilectum s |
| B10 11073 | 11527 | 2 | 22 | 13 | 0684D / 0175A | Quae est ista quae ascendit de deserto deliciis affluens innixa super dilectum s |
| B10 11073 | 11549 | 1 | 12 | 12 | 0689B / 0682A | quae legis sunt faciunt ejusmodi legem non habentes ipsi sibi sunt lex |
| B11 11076 | 11526 | 2 | 21 | 11 | 0926B / 0374C | Si vis perfectus esse vade et vende omnia quae habes et |
| B11 11076 | 11088 | 1 | 10 | 10 | 0947C / 0917B | sin autem sit manus tua super os tuum ne capiaris |
| B11 11076 | 11093 | 5 | 44 | 10 | 0926B / 0661B | Si vis perfectus esse vade et vende omnia quae habes |
| B11 11076 | 11527 | 1 | 10 | 10 | 0937C / 0188D | quia omnis caro fenum et omnis gloria ejus quasi flos |
| B10 11073 | 11052 | 1 | 9 | 9 | 0693A / 0728A | Vermis eorum non morietur et ignis eorum non exstinguetur |
| B10 11073 | 11093 | 2 | 18 | 9 | 0684D / 0785D | duo vel tres congregati fuerint in nomine meo ibi |
| B10 11073 | 11544 | 1 | 9 | 9 | 0693A / 1154A | Vermis eorum non morietur et ignis eorum non exstinguetur |
| B11 11076 | 11058 | 1 | 9 | 9 | 0925B / 0298B | Beati immaculati in via qui ambulant in lege Domini |
| B11 11076 | 11077 | 1 | 9 | 9 | 0925B / 0973B | Beati immaculati in via qui ambulant in lege Domini |
| B11 11076 | 11082 | 1 | 9 | 9 | 0947B / 0357C | multa habeo vobis dicere sed non potestis portare modo |
| B11 11076 | 11087 | 1 | 9 | 9 | 0947B / 0837D | multa habeo vobis dicere sed non potestis portare modo |
| B10 11073 | 11552 | 1 | 8 | 8 | 0702A / 0732B | Venite benedicti Patris mei percipite regnum quod vobis |
| B11 11076 | 11052 | 1 | 8 | 8 | 0937A / 0922C | non solum coram Deo sed etiam coram hominibus |

(Pairs whose longest run is under 8 words are not listed.)


### Runs with 11072 (De arca Noe morali) and with the nine first-run works, longest first

| this | other | col here | col there | run words | opening |
|---|---|---|---|---|---|
| B10 11073 | 11072 | 0698C | 0637D | 14 | Tertius modus est quando consideramus quomodo utatur Deus ministerio creaturarum ad implen |
| B10 11073 | 11072 | 0698C | 0637C | 11 | Primus modus est quando consideramus omnem creaturam quid sit ex se |
| B10 11073 | 11072 | 0684A | 0640C | 10 | lignum vitae quod plantatum est in medio paradisi id est |
| B10 11073 | 11072 | 0695C | 0641A | 8 | frigus occidentis caecitas ignorantiae In calore orientis creatus |
| B11 11076 | 11077 | 0925B | 0973B | 9 | Beati immaculati in via qui ambulant in lege Domini |

## (e) B10: the drawing's colours, measures, numbers and names, with columns

Mechanical lists over 11073. Stem match on folded forms (ae/e, j/i, u/v), so some hits are not the drawing (aurem, albo as a name, etc.); the stint reads each in context. Counts then the columns (as chunks print them).

** Colour words** (58 hits)

- colore: 11; 0681A, 0681B, 0682A, 0682B, 0684C, 0691A, 0692C
- uiridi: 7; 0681B, 0681C, 0682A, 0682B, 0684C, 0691A
- color: 4; 0690D, 0691A, 0691B
- coloribus: 3; -, 0691A, 0695B
- colorum: 3; 0688B, 0690D, 0691B
- colorem: 3; 0691A, 0695B
- purpureo: 2; 0681B
- purpura: 2; 0682A, 0682B
- uiridis: 2; 0690D
- croceus: 2; 0690D, 0691A
- purpureus: 2; 0690D, 0691B
- uiridem: 2; 0691A, 0695B
- coloris: 2; 0694A, 0697A
- auro: 1; 0681A
- auree: 1; 0681C
- purpuram: 1; 0682A
- sanguinem: 1; 0682A
- ruben: 1; 0686C
- colores: 1; 0688C
- croceo: 1; 0691A
- purpureum: 1; 0691A
- croceis: 1; 0691A
- croceum: 1; 0695B
- ceruleum: 1; 0695B
- rubrum: 1; 0700A
- aurium: 1; -

** Measure and dimension words (cubitus, palmus, digitus, pes, spatium, latitudo, longitudo, altitudo, quadratura ...)** (214 hits)

- medio: 21; -, 0681C, 0682B, 0683A, 0683C, 0683D, 0684B, 0684C, 0684D, 0685A, 0691B, 0701B, 0701C, 0701D
- medium: 18; -, 0681A, 0682C, 0683A, 0683B, 0683C, 0684C, 0684D, 0685A, 0691D, 0697A, 0702A, 0702B, 0702C ...
- longitudinem: 14; -, 0682B, 0682C, 0683A, 0683B, 0685A, 0685B, 0691C, 0691D, 0692A
- latitudinem: 13; -, 0682B, 0682C, 0683A, 0683B, 0683C, 0686D, 0687A, 0691C
- spatium: 10; 0681A, 0681B, 0682C, 0683A, 0684B, 0687D, 0700C, 0700D, 0701C, 0702A
- quadratura: 7; -, 0681A, 0682B, 0682C, 0683B, 0684B
- cubiti: 7; 0681A, 0681B, 0682C, 0683D, 0684C
- mediam: 7; 0682C, 0683A, 0683B, 0683C, 0699A
- quadraturam: 6; 0681A, 0682B, 0682C, 0684B, 0686A
- meditatio: 6; -, 0692C, 0697A, 0697B, 0697C, 0698D
- altitudinem: 5; -, 0683D, 0684B, 0684D
- quadrature: 5; 0681A, 0684B
- angulos: 5; 0681A, 0683A, 0692C, 0692D, 0695C
- medietas: 5; 0681B, 0683D, 0685C
- cubitus: 5; 0681C, 0682A, 0683C, 0683D
- cubitum: 5; 0683A, 0683B, 0684C, 0692D, 0697B
- medius: 5; 0688B, 0688C
- latitudine: 4; -, 0682B, 0683C, 0688B
- altitudo: 4; 0683C, 0683D, 0692C
- angulis: 4; 0684B, 0692D, 0693A, 0696A
- longitudo: 4; 0685B, 0691C
- angulo: 4; 0693A, 0693C, 0700D
- latitudinis: 3; 0682C, 0683A, 0688B
- cubitorum: 3; 0683C, 0691C, 0691D
- latitudo: 3; 0683C, 0685B, 0691D
- medietate: 3; 0683D, 0685C
- passus: 3; 0693A, 0693B
- pedem: 3; 0696C, 0696D
- longitudine: 2; -, 0682B
- quadraturas: 2; -
- cubito: 2; 0682B, 0683A
- medietates: 2; 0683C, 0684A
- longitudinis: 2; 0685B, 0685D
- medietatem: 2; 0685D, 0687A
- pede: 2; 0696A, 0696C
- profunditate: 1; -
- altitudine: 1; -
- cubitos: 1; 0682B
- medii: 1; 0682C
- latitudini: 1; 0683A
- quadratas: 1; 0683A
- media: 1; 0683B
- quadrata: 1; 0683C
- mensuram: 1; 0684C
- medie: 1; 0692A
- anguli: 1; 0693C
- meditationi: 1; 0693D
- angulus: 1; 0694D
- meditamur: 1; 0698D
- pedibusque: 1; 0702A
- digitis: 1; 0702A
- palmum: 1; 0702A
- pedes: 1; 0702C

** Number words (cardinal, ordinal)** (524 hits)

- secundum: 45; -, 0682C, 0683A, 0683B, 0683C, 0684B, 0684C, 0685A, 0685D, 0686B, 0686C, 0686D, 0687A, 0688B ...
- secunda: 44; -, 0683B, 0684B, 0686B, 0686D, 0687D, 0688B, 0688C, 0691D, 0692C, 0692D, 0693B, 0693D, 0694C ...
- tertia: 38; -, 0683B, 0684C, 0685D, 0686D, 0687D, 0688C, 0691D, 0692C, 0692D, 0693C, 0694A, 0694C, 0694D ...
- prima: 36; -, 0681B, 0683B, 0684B, 0685A, 0686B, 0687D, 0688B, 0688C, 0690A, 0691C, 0692C, 0692D, 0694D ...
- quatuor: 27; -, 0681A, 0683B, 0686A, 0686B, 0686C, 0687A, 0692D, 0693A, 0695C, 0695D, 0696A, 0698B, 0698C ...
- tres: 19; -, 0684D, 0685D, 0687A, 0688C, 0689C, 0690D, 0692A, 0692D, 0695C, 0698D, 0699B
- primum: 15; 0681A, 0681B, 0686A, 0686C, 0687A, 0690A, 0694D, 0695D, 0696C, 0698A, 0699A
- sex: 14; -, 0687A, 0694B, 0694C, 0695A, 0698D, 0699A, 0699B, 0700B, 0702B
- duodecim: 13; -, 0686D, 0687A, 0687B, 0688B, 0692D, 0701B, 0701C
- primus: 12; 0686B, 0687A, 0689A, 0691D, 0693D, 0694A, 0694D, 0695D, 0697D, 0698C, 0702D
- duo: 9; 0681A, 0683A, 0684D, 0692A, 0693C, 0694A, 0696A, 0702C
- tria: 9; 0683A, 0688C, 0693B, 0693D, 0694C, 0698D, 0699C
- prime: 9; -, 0694B, 0694D, 0696D, 0700B
- sexaginta: 9; 0692D, 0694D, 0697C
- tertiam: 8; 0683B, 0684B, 0684C, 0685A, 0686A, 0688B, 0696C
- primam: 8; -, 0684B, 0686A, 0693A, 0693C, 0697B, 0699B
- sexta: 8; 0685D, 0688A, 0699B, 0700A, 0700B, 0702C
- quarta: 8; 0687D, 0695C, 0699B, 0700A, 0700B, 0702B
- decima: 8; 0700A
- unus: 7; 0685A, 0692A, 0694A, 0698B
- quinta: 7; 0688A, 0699B, 0700A, 0700B, 0702C
- quadraginta: 6; -, 0694C, 0699D
- una: 6; 0681B, 0687A, 0696C, 0699B, 0700B
- triginta: 6; 0683C, 0683D, 0693A, 0693C, 0694D, 0701D
- tribus: 6; 0689A, 0693A, 0693B, 0693D
- secundam: 5; 0684B, 0685A, 0686A, 0688B
- unum: 5; 0685A, 0692A, 0695D, 0698A, 0702B
- septima: 5; 0688A, 0700A, 0700B
- tertius: 5; 0691D, 0697D, 0698B, 0698C, 0702D
- secunde: 5; -, 0696C
- decem: 5; 0692D, 0693A, 0693C
- centum: 4; 0681B, 0692D, 0694D, 0702D
- quinquaginta: 4; 0682B, 0683C, 0691D, 0694C
- duos: 4; 0683B, 0688B, 0701B
- uiginti: 4; 0683D, 0687A, 0692D, 0694B
- secundus: 4; 0691D, 0697D, 0698C, 0702D
- unam: 4; 0692A, 0698A, 0699B, 0699C
- tertie: 4; -
- septem: 4; 0694B, 0695B
- quartus: 4; 0697D, 0698B, 0698C, 0702D
- octaua: 4; 0700A, 0700B
- nona: 4; 0700A, 0700B
- duabus: 3; -, 0682C, 0683A
- sexies: 3; 0682B, 0683A
- binis: 3; -, 0683A
- quinque: 3; 0683D, 0687A, 0695A
- unitate: 3; 0685A, 0702D
- primo: 3; 0686B, 0697A, 0701D
- duobus: 3; -, 0694A, 0701C
- unaqueque: 2; 0685D, 0692D
- ternas: 2; 0687A
- ternos: 2; 0688B, 0702D
- sexu: 2; 0691D, 0692A
- septuaginta: 2; 0694B
- uniuersalis: 2; 0700D, 0701B
- nouem: 2; 0702D
- trecentos: 1; 0682B
- unumquodque: 1; 0683A
- ternarius: 1; 0683C
- unius: 1; 0684C
- uniuscuiusque: 1; 0684D
- quartam: 1; 0686A
- primogenitus: 1; 0686C
- uniuersus: 1; 0687A
- octauam: 1; 0688A
- unicuique: 1; 0689D
- trecentorum: 1; 0691C
- centenarius: 1; 0691D
- uniuersitas: 1; 0691D
- unaquaque: 1; 0692D
- unusquisque: 1; 0693A
- ternis: 1; 0693C
- uniformis: 1; 0694A
- uniuersitatem: 1; 0694B
- undecim: 1; 0694B
- uniuersam: 1; 0694B
- primordia: 1; 0694D
- quaternarum: 1; 0695C
- undecima: 1; 0700A
- duodecima: 1; 0700A
- octochordium: 1; 0701B
- terni: 1; 0701B
- uniuersitatis: 1; 0702A
- tribusque: 1; 0702A
- unitas: 1; 0702D
- quaternos: 1; 0702D
- quintus: 1; 0702D
- sextus: 1; 0702D
- septimus: 1; 0702D
- octonos: 1; 0702D
- octauus: 1; 0702D
- octo: 1; 0702D
- nonaginta: 1; 0702D
- centesima: 1; 0702D

**Roman numerals in the text** (13 hits, two letters or more)

- - II: mystice intellecta CAP II De columnae in
- - III: horum mysterio CAP III De zona quae
- - XII: altitudinem et de XII scalis quibus ad
- - IX: moraliter repetitio CAP IX De ascensionibus ad
- - XI: frigore orientis CAP XI De ostio arcae
- - XII: ostio arcae CAP XII Exeundi per cogitationem
- - XIII: modi quatuor CAP XIII De sex mansiunculis
- - II: CAP II De columnae in
- 0685A III: Jesus Christus CAP III De zona quae
- 0696C IX: depictae sunt CAP IX Ascensiones ad virtutes
- - XI: CAP XI De ostio arcae
- 0698C XII: valvas frangit CAP XII Exeundi per cogitationem
- 0698D XIII: perpetuitatem contemplamur CAP XIII De sex mansiunculis

**Capitalised words not at the start of a sentence (names of persons, peoples, places, letters and titles)**

- Joannes: 21; 0687B, 0687C, 0687D
- Ecclesia: 14; 0684C, 0684D, 0685B, 0690D, 0694D, 0699B, 0699C
- Adam: 10; -, 0685C, 0686A, 0686B, 0687A, 0687D, 0702B
- Dei: 10; 0686D, 0690C, 0692A, 0693C, 0693D, 0695A, 0695C, 0697A, 0698B, 0699D
- Benedictus: 10; 0687C, 0687D
- Christi: 9; 0681B, 0682B, 0685B, 0685D, 0688A, 0692A, 0698A, 0699B
- Stephanus: 9; 0687B, 0687C, 0687D
- Leo: 9; 0687B, 0687C, 0687D
- Deus: 8; -, 0689C, 0693D, 0696B, 0697A, 0698C, 0704A
- Ecclesiam: 7; -, 0685B, 0690D, 0692A, 0695D, 0698A, 0699C
- Christus: 7; -, 0681C, 0684C, 0684D, 0685A
- Gregorius: 7; 0687C, 0687D
- Bonifacius: 6; 0687B, 0687C, 0687D
- Christum: 5; -, 0685C
- Ecclesiae: 5; -, 0685A, 0685B, 0685C
- Jordanis: 5; 0699A, 0699B, 0699D, 0700B
- Israel: 4; 0682A, 0695A, 0697C
- Verbi: 4; 0685C, 0688B
- Felix: 4; 0687B
- Sergius: 4; 0687C, 0687D
- Noe: 3; 0681A, 0686B, 0698C
- Christo: 3; 0684C, 0685D, 0691D
- Abraham: 3; 0686B, 0687D
- Judae: 3; 0686C, 0696B
- Liae: 3; 0686C
- Joseph: 3; 0686C, 0686D
- David: 3; 0686D, 0687D
- Sixtus: 3; 0687B
- Victor: 3; 0687B, 0687D
- Sylvester: 3; 0687B, 0687D
- Anastasius: 3; 0687B, 0687C
- Adrianus: 3; 0687C
- Scriptura: 3; 0689A, 0693C, 0699A
- Babylonem: 3; 0693B, 0696C, 0699D
- Jordanem: 3; 0699B, 0700B
- Aegypto: 3; 0699D, 0700C
- Dominus: 2; 0684D, 0685A
- Jesus: 2; 0684D, 0685A
- Thare: 2; 0686B, 0700A
- Jacob: 2; 0686B, 0686D
- Judam: 2; 0686B, 0686D
- Nephthalin: 2; 0686C
- Eliachim: 2; 0686D
- Joachim: 2; 0686D, 0696C
- Petrum: 2; 0687A, 0687B
- Calistus: 2; 0687B, 0687D
- Urbanus: 2; 0687B, 0687D
- Damasus: 2; 0687B, 0687D
- Gelasius: 2; 0687B, 0687D
- Agapitus: 2; 0687C, 0687D
- Pelagius: 2; 0687C
- Honorius: 2; 0687C, 0687D
- Theodorus: 2; 0687C
- Martinus: 2; 0687C
- Eugenius: 2; 0687C
- Paschalis: 2; 0687C, 0687D
- Nicolaus: 2; 0687C, 0687D
- Domino: 2; 0688A, 0695B
- Apostolus: 2; 0689A, 0689B
- Spiritum: 2; 0689C
- Sion: 2; 0691D
- Salomonis: 2; 0692D
- Isaia: 2; 0693A
- Domini: 2; 0693B, 0703A
- Aquilonari: 2; 0693C, 0700D
- Ego: 2; -, 0693D
- Evangelio: 2; 0694B, 0694D
- Deo: 2; 0694C, 0698C
- Aquilonem: 2; 0695D, 0699D
- Creatoris: 2; 0698C
- Hierusalem: 2; 0699D
- Sin: 2; 0700A, 0700B
- Novi: 1; -
- Testamenti: 1; -
- Exeundi: 1; -
- Decalogum: 1; 0681B
- Legis: 1; 0681C
- Veteris: 1; 0681C
- Novae: 1; 0682A
- Dominum: 1; -
- Jesum: 1; -
- Canticis: 1; 0684C
- Quae: 1; 0684D
- Rursum: 1; 0684D
- Ubicunque: 1; 0684D
- Petro: 1; 0685C
- Graeco: 1; 0686A
- Dysis: 1; 0686A
- Arctos: 1; 0686B
- Mesembria: 1; 0686B
- Seth: 1; 0686B
- Enos: 1; 0686B
- Cainam: 1; 0686B
- Malaleel: 1; 0686B
- Jaret: 1; 0686B
- Henoch: 1; 0686B
- Mathusalem: 1; 0686B
- Lamech: 1; 0686B
- Sem: 1; 0686B
- Arphaxat: 1; 0686B
- Sale: 1; 0686B
- Heber: 1; 0686B
- Phalech: 1; 0686B
- Reu: 1; 0686B
- Saruch: 1; 0686B
- Nachor: 1; 0686B
- Isaac: 1; 0686B
- Ruben: 1; 0686C
- Simeon: 1; 0686C
- Levi: 1; 0686C
- Dan: 1; 0686C
- Balae: 1; 0686C
- Rachelis: 1; 0686C
- Gad: 1; 0686C
- Aser: 1; 0686C
- Zelphae: 1; 0686C
- Issachar: 1; 0686C
- Zabulon: 1; 0686C
- Benjamin: 1; 0686C
- Rachel: 1; 0686C
- Graeci: 1; 0686D
- Iconas: 1; 0686D
- Phares: 1; 0686D
- Ephrom: 1; 0686D
- Aram: 1; 0686D
- Aminadab: 1; 0686D
- Naasson: 1; 0686D
- Salmon: 1; 0686D
- Booz: 1; 0686D
- Obeth: 1; 0686D
- Isai: 1; 0686D
- Salomon: 1; 0686D
- Roboam: 1; 0686D
- Abia: 1; 0686D
- Asa: 1; 0686D
- Josaphat: 1; 0686D
- Joram: 1; 0686D
- Aazias: 1; 0686D
- Joas: 1; 0686D
- Amazias: 1; 0686D
- Ozias: 1; 0686D
- Joathan: 1; 0686D
- Achas: 1; 0686D
- Ezechias: 1; 0686D
- Manasses: 1; 0686D
- Amon: 1; 0686D
- Josias: 1; 0686D
- Salathiel: 1; 0686D
- Zorobabel: 1; 0686D
- Abiud: 1; 0686D
- Azor: 1; 0686D
- Sadoch: 1; 0686D
- Achin: 1; 0686D
- Eliud: 1; 0686D
- Eleazar: 1; 0686D
- Mathan: 1; 0686D
- Apocalypsi: 1; 0687A
- Anacletus: 1; 0687B
- Evaristus: 1; 0687B
- Alexander: 1; 0687B
- Thelesphorus: 1; 0687B
- Iginus: 1; 0687B
- Pius: 1; 0687B
- Anicetus: 1; 0687B
- Soter: 1; 0687B
- Eleuterius: 1; 0687B
- Zepherinus: 1; 0687B
- Pontianus: 1; 0687B
- Antherus: 1; 0687B
- Fabianus: 1; 0687B
- Cornelius: 1; 0687B
- Lucius: 1; 0687B
- Dionysius: 1; 0687B
- Euthicianus: 1; 0687B
- Gaius: 1; 0687B
- Marcellinus: 1; 0687B
- Marcellus: 1; 0687B
- Eusebius: 1; 0687B
- Melchiades: 1; 0687B
- Marcus: 1; 0687B
- Julius: 1; 0687B
- Liberius: 1; 0687B
- Siricius: 1; 0687B
- Innocentius: 1; 0687B
- Zozimus: 1; 0687B
- Coelestinus: 1; 0687B
- Hilarius: 1; 0687B
- Simplicius: 1; 0687B
- Simmachus: 1; 0687B
- Hormisda: 1; 0687B
- Silverius: 1; 0687C
- Vigilius: 1; 0687C
- Sabinianus: 1; 0687C
- Deusdedit: 1; 0687C
- Severinus: 1; 0687C
- Vitalianus: 1; 0687C
- Adeodatus: 1; 0687C
- Bonus: 1; 0687C
- Agatho: 1; 0687C
- Conon: 1; 0687C
- Sisinius: 1; 0687C
- Constantinus: 1; 0687C
- Zacharias: 1; 0687C
- Paulus: 1; 0687C
- Valentinus: 1; 0687C
- Formosus: 1; 0687C
- Romanus: 1; 0687C
- Christophorus: 1; 0687C
- Lando: 1; 0687C
- Marinus: 1; 0687D
- Domnus: 1; 0687D
- Clemens: 1; 0687D
- Alexandrinus: 1; 0687D
- Sabbati: 1; 0688A
- Natura: 1; 0689A
- Scripturarum: 1; 0689B
- Cujuscunque: 1; 0690C
- Regis: 1; 0691D
- Judaeorum: 1; 0691D
- Deum: 1; 0692D
- Trinitatis: 1; 0693A
- Vermis: 1; 0693A
- Ezechiele: 1; 0693B
- Paralipomenon: 1; 0693B
- Sponsi: 1; 0693C
- Veni: 1; 0693C
- Domine: 1; 0693C
- Jesu: 1; 0693C
- Christe: 1; 0693C
- Genesis: 1; 0693D
- Scripturam: 1; 0693D
- Jeremia: 1; 0694A
- Psalmita: 1; 0694A
- Declina: 1; 0694A
- Babylone: 1; 0694A
- Jerusalem: 1; 0694A
- Esdra: 1; 0694A
- Septuagies: 1; 0694B
- Spiritus: 1; 0694C
- Aaron: 1; 0695A
- Moyses: 1; 0695A
- Babylonis: 1; 0696C
- Cham: 1; 0698C
- Quarum: 1; 0699C
- Babylon: 1; 0699D
- Rameses: 1; 0700A
- Sochot: 1; 0700A
- Etham: 1; 0700A
- Siaroch: 1; 0700A
- Mara: 1; 0700A
- Helim: 1; 0700A
- Rubrum: 1; 0700A
- Descath: 1; 0700A
- Alis: 1; 0700A
- Raphidim: 1; 0700A
- Sina: 1; 0700A
- Ascereth: 1; 0700A
- Rethma: 1; 0700A
- Ramoth: 1; 0700A
- Lemna: 1; 0700A
- Redsa: 1; 0700A
- Caltha: 1; 0700A
- Rapher: 1; 0700A
- Arada: 1; 0700A
- Marcloth: 1; 0700A
- Thaath: 1; 0700A
- Mercha: 1; 0700A
- Asmona: 1; 0700A
- Maceroth: 1; 0700A
- Maveiachan: 1; 0700A
- Galath: 1; 0700A
- Gethabatha: 1; 0700A
- Ebrona: 1; 0700B
- Asiongaber: 1; 0700B
- Cades: 1; 0700B
- Hor: 1; 0700B
- Selmona: 1; 0700B
- Finon: 1; 0700B
- Oboth: 1; 0700B
- Gebarin: 1; 0700B
- Dibungath: 1; 0700B
- Solmon: 1; 0700B
- Abarim: 1; 0700B
- Nobo: 1; 0700B
- Moab: 1; 0700B
- Jericho: 1; 0700B
- Paradisus: 1; 0700D
- Abrahae: 1; 0700D
- Venite: 1; 0702A
- Patris: 1; 0702A
- Ite: 1; 0702B
- Quinta: 1; 0702C
- Aegyptum: 1; 0702C
- Babyloniam: 1; 0702C

## (f) B11: technical words by column

**disciplina (all forms: disciplina, disciplinae, disciplinam, disciplinatus ...)**: 87 hits

`-:18  0925B:5  0925C:4  0926A:2  0926C:3  0927C:1  0927D:2  0929D:1  0931A:1  0932C:1  0933D:1  0934A:1  0935A:6  0935B:4  0935D:5  0936A:1  0939D:1  0941B:4  0942A:2  0942D:1  0943A:1  0943B:1  0943D:1  0944A:1  0944C:1  0946A:1  0946B:2  0947B:2  0948A:1  0948D:3  0949B:1  0949C:1  0949D:2  0950A:1  0950C:1  0950D:1  0952A:1  0952B:1`

forms: disciplina 42, discipline 22, disciplinam 20, disciplinatis 3

**habitus (habitus, habitu, habitum; and habitudo, habito)**: 17 hits

`-:6  0928B:1  0932D:1  0935B:1  0935D:2  0936A:1  0936B:1  0936D:1  0937D:1  0948C:1  0949C:1`

forms: habitu 15, habitus 2

**gestus (gestus, gestu, gestum, gestio, gesticul ...)**: 32 hits

`-:7  0932D:1  0935D:1  0938C:3  0938D:2  0940D:2  0941B:3  0942A:1  0943A:1  0943B:1  0943C:4  0948A:2  0948B:2  0949C:2`

forms: gestu 16, gestus 11, gestibus 1, gesticulationes 1, gesticulationum 1, gesticulatione 1, gestum 1

**motus (motus, motu, motum, motio; moveo forms excluded)**: 19 hits

`0928A:1  0928C:1  0935A:1  0935B:3  0935C:1  0935D:1  -:1  0938B:1  0938C:1  0941B:4  0943A:3  0948A:1`

forms: motus 11, motionis 2, motum 2, motio 2, motu 2

**mensa (mensa, mensae, mensam, mensarum ...)**: 5 hits

`-:3  0935D:1  0951A:1`

forms: mensa 4, mensalibus 1


Note: in the tables above `-` or `(title)` as a column means the hit is in a title, capitula list or head that stands before the first column anchor of its chunk (the capitula lists of B10 and B11 are such places). In (f) the forms are folded, so *discipline* = *disciplinae*.
