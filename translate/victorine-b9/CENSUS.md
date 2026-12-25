# CENSUS: Victorine bundle B18, Hugh of St Victor, Eruditionis didascalicae libri septem (Didascalicon), 11087, setup 2026-12-25

**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (the chunks as built, with the setup patches), case-folded, no lemmatiser; `[n:]`, `[cn:]` and the other markers stripped. A form hit is an occurrence, not proof of a sense. Script: `translate/victorine-b9/sweep/census.py` (re-runnable). `charissime/carissimus` (address) is NOT counted as *charitas*; `amicus`, `amarus`, `amen` are not *amor*; see the form lists in the script.

Alphabetic words per work: B18 38,692 (total 38,692).

## (a) Negatives per chunk

Counted: *non, nec, neque, nisi, nihil, nunquam/numquam, haud, ne* (the bare word) and the forms of *nullus*. Not counted: *nemo, ullus, nequaquam, nondum, necdum, nonne, neve*, and *non* inside *non solum ... sed etiam* is counted like any other. The reading stint must hold every negative (a dropped or added *non* is the classic slip in this series; the s262 and 1880 copies differ in the marks they print).

| chunk | work | words | non | nec | neque | nisi | nihil | nunquam | haud | ne | nullus-forms | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11087/0000 | B18 | 1025 | 11 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 16 |
| 11087/0001 | B18 | 1300 | 27 | 5 | 0 | 1 | 5 | 0 | 0 | 0 | 6 | 44 |
| 11087/0002 | B18 | 951 | 10 | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 16 |
| 11087/0003 | B18 | 1291 | 7 | 1 | 2 | 2 | 1 | 1 | 0 | 0 | 7 | 21 |
| 11087/0004 | B18 | 1222 | 4 | 9 | 2 | 1 | 2 | 0 | 0 | 0 | 4 | 22 |
| 11087/0005 | B18 | 1195 | 16 | 1 | 3 | 0 | 2 | 1 | 0 | 0 | 1 | 24 |
| 11087/0006 | B18 | 1257 | 3 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 6 |
| 11087/0007 | B18 | 1280 | 10 | 1 | 6 | 0 | 0 | 0 | 0 | 1 | 1 | 19 |
| 11087/0008 | B18 | 1066 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 8 |
| 11087/0009 | B18 | 1308 | 12 | 2 | 1 | 3 | 4 | 0 | 0 | 2 | 2 | 26 |
| 11087/0010 | B18 | 1290 | 28 | 9 | 0 | 2 | 3 | 1 | 0 | 4 | 7 | 54 |
| 11087/0011 | B18 | 1273 | 15 | 9 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 28 |
| 11087/0012 | B18 | 1202 | 7 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 11 |
| 11087/0013 | B18 | 1062 | 10 | 3 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 15 |
| 11087/0014 | B18 | 1002 | 4 | 3 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 9 |
| 11087/0015 | B18 | 1095 | 6 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 10 |
| 11087/0016 | B18 | 1161 | 11 | 2 | 0 | 3 | 0 | 0 | 0 | 0 | 1 | 17 |
| 11087/0017 | B18 | 1254 | 29 | 2 | 1 | 1 | 1 | 1 | 0 | 5 | 2 | 42 |
| 11087/0018 | B18 | 1252 | 20 | 3 | 1 | 0 | 0 | 0 | 0 | 4 | 1 | 29 |
| 11087/0019 | B18 | 917 | 13 | 1 | 3 | 2 | 3 | 0 | 0 | 2 | 3 | 27 |
| 11087/0020 | B18 | 1305 | 30 | 3 | 1 | 3 | 0 | 2 | 0 | 4 | 2 | 45 |
| 11087/0021 | B18 | 870 | 8 | 2 | 0 | 5 | 6 | 0 | 0 | 1 | 2 | 24 |
| 11087/0022 | B18 | 1156 | 12 | 0 | 0 | 1 | 1 | 2 | 0 | 2 | 4 | 22 |
| 11087/0023 | B18 | 1294 | 10 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 11 |
| 11087/0024 | B18 | 1272 | 21 | 0 | 1 | 1 | 1 | 0 | 0 | 4 | 4 | 32 |
| 11087/0025 | B18 | 1274 | 12 | 1 | 1 | 2 | 2 | 0 | 0 | 2 | 2 | 22 |
| 11087/0026 | B18 | 1168 | 19 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 |
| 11087/0027 | B18 | 758 | 11 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 16 |
| 11087/0028 | B18 | 921 | 33 | 4 | 5 | 3 | 3 | 2 | 0 | 1 | 3 | 54 |
| 11087/0029 | B18 | 983 | 30 | 1 | 5 | 1 | 4 | 0 | 0 | 0 | 1 | 42 |
| 11087/0030 | B18 | 838 | 30 | 7 | 7 | 2 | 4 | 0 | 0 | 0 | 2 | 52 |
| 11087/0031 | B18 | 1281 | 25 | 7 | 2 | 3 | 0 | 0 | 0 | 1 | 3 | 41 |
| 11087/0032 | B18 | 785 | 10 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 15 |
| 11087/0033 | B18 | 791 | 17 | 2 | 0 | 5 | 0 | 2 | 0 | 0 | 1 | 27 |
| 11087/0034 | B18 | 593 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 |

The work: non 520, nec 93, nullus 67, nihil 49, neque 48, nisi 44, ne 39, nunquam 13, haud 1 (total 874).

## (b) Love words by column (amor/amare; dilectio/diligere and *dilectus*; charitas)

Rendering decided by the coordinator: *amor, amare* = love, *dilectio* = dilection, *charitas* = charity, *diligere* = cherish. Each row gives the column band as the chunk prints it and the counts A (amor/amare family) / D (dilectio, diligere, dilectus family) / C (charitas). Columns with no love word are omitted. *dilectissime/dilecte* as plain address are in D and flagged in the totals note, because the stint must not render them with the doctrinal word.

**B18 (11087)** — A 76, D 46, C 12; of D, 3 are *dilectus/dilectissime* forms (partly address/"beloved").  
`0741C:1/0/0  0743A:3/0/0  0743B:1/0/0  0745A:1/0/0  0751B:3/0/0  0762B:1/0/0  0767D:1/0/0  0772C:1/0/0  0774B:0/1/0  0775A:0/2/0  0775B:1/0/0  0775D:1/0/0  0776B:1/0/0  0776D:2/0/0  0777A:1/0/0  0778B:1/0/0  0781D:0/1/0  0783A:0/2/0  0794C:1/0/0  0794D:2/0/0  0795A:1/0/0  0796B:0/1/0  0796C:1/0/0  0798B:1/0/0  0798C:1/0/0  0812B:0/2/0  0814A:0/1/0  0815D:0/1/0  0816D:1/0/0  0823A:0/1/0  0831B:1/1/0  0831C:4/0/0  0832A:3/2/0  0832B:0/3/0  0832C:2/2/0  0832D:1/1/0  0833A:16/1/0  0833B:2/2/0  0833C:6/7/0  0833D:6/11/0  0834A:0/2/0  0834B:2/0/0  0836A:1/1/1  0836B:0/0/3  0836C:1/0/0  0836D:1/1/0  0837B:0/0/2  0837D:0/0/4  0838B:0/0/2  0838C:1/0/0  0838D:2/0/0`

Summary: | work | A | D | C |
|---|---|---|---|---|
| B18 11087 | 76 | 46 | 12 |

## (c) Scripture quotations with Migne's locator, collated with the Clementine Vulgate

Method: each `[n: (Book Chap)]` note is taken with the last up to 10 words before it; the best verse of the cited chapter (or the cited verse where Migne gives one) is found by word overlap (folded ae/e, j/i, u/v). `ibid.` takes the previous locator. Score = share of the window's words found in that verse. **A score is a lead, not a verdict**: Migne's Victorines quote from memory and paraphrase, the window may include the introducing words, and the verse the words belong to may be a neighbour. `chapter?` = the best match is in another chapter of the same book (Migne's chapter number may be wrong, or the quotation is from elsewhere); `low` = no verse of the book scores above 0.5. **Read `low` and `weak` as 'a person must look', not as 'wrong': the 10-word window is the words before the note, which very often include Migne's own introducing words (*Sequitur deinde*, *inquit Paulus*) or a quotation that ends earlier, and a paraphrase scores low by construction.** The stint looks at the Vulgate verse for every locator anyway. Psalms are numbered as the Vulgate (as Migne). The reading stint renders the quotation from OUR Latin and records the locator as printed.

| work | col | locator as printed | window before the note | best verse | score | flag |
|---|---|---|---|---|---|---|
| B18 11087 | 0746C | (PERS. Sat. III, v. 83.) | illis dictum De nihilo nihil in nihilum nil posse reverti | - | - | locator not parsed |
| B18 11087 | 0747C | (Gen. I) | creare unde illud In principio creavit Deus coelum et terram | Gn 1:1 | 0.70 | ok |
| B18 11087 | 0747D | (ibid.) = (Gen. I) | latuit ad actum producere unde illud Producat terra herbam virentem | Gn 1:11 | 0.30 | low |
| B18 11087 | 0747D | (Gen. III) | segregare unde illud Consuerunt folia ficus et fecerunt sibi perizomata | Gn 3:7 | 0.70 | ok |
| B18 11087 | 0748A | (Psal. CIII) | Qui emittis fontes in convallibus intra medium montium pertransibunt aquae | Ps 103:10 | 0.90 | ok |
| B18 11087 | 0754D | (Psal. LXXXIX) | valetudine potentatibus LXXX anni et amplius eorum labor et dolor | Ps 89:10 | 0.80 | ok |
| B18 11087 | 0769A | (VIRG. in Bucol.) | salix quantum pallenti cedit olivae Puniceis humilis quantum saliunca rosetis | - | - | locator not parsed |
| B18 11087 | 0770D | (Psal. XXXV) | discere fugiunt Unde Psalmista Noluerunt inquit intelligere ut bene agerent | Ps 35:4 | 0.30 | low |
| B18 11087 | 0775D | (III Reg. I) | in eis senesceret sapientia Sola Abisag Sunamitis senem David calefecit | 3Rg 1:15 | 0.30 | low |
| B18 11087 | 0782C | (Job III) | eo loco quo ait Pereat dies in qua natus sum | Job 3:3 | 0.60 | weak |
| B18 11087 | 0783B | (Prov. XXXI) | ab eo loco in quo ait Mulierem fortem quis inveniet | Pr 31:10 | 0.40 | low |
| B18 11087 | 0786C | (Apoc. I) | Christi quam dedit illis Deus palam facere servo suo Joanni | Apc 1:1 | 0.90 | ok |
| B18 11087 | 0791A | (I Pet. V) | Scriptura Vigilate quia adversarius vester diabolus tanquam leo rugiens circuit | - | - | locator not parsed |
| B18 11087 | 0791B | (Isai. LXI) | quasi sponsum decoratum corona et quasi sponsam ornatam monilibus suis | Is 61:10 | 1.00 | ok |
| B18 11087 | 0791C | (Isa. XLIV) | nebulam peccata tua Convertere revertere ad me et redimam te | Is 44:22 | 0.80 | ok |
| B18 11087 | 0792A | (Isa. XIII) | generaliter ut disperdat omnem terram et visitabo super orbis mala | Is 13:5 | 0.50 | weak |
| B18 11087 | 0792A | (Isa. XIV) | super omnem terram et haec manus extensa super omnes gentes | Is 14:26 | 0.80 | ok |
| B18 11087 | 0792A | (Isa. XIII) | eidem civitati specialiter contigerunt Ecce ego suscitabo super eos Medos | Is 13:17 | 0.60 | weak |
| B18 11087 | 0792A | (Isa. XIX) | dicendo Et concurrere faciam Aegyptios adversus Aegyptios regnum adversus regnum | Is 19:2 | 0.90 | ok |
| B18 11087 | 0792C | (Psal. XXI) | manus meas et pedes meos et Diviserunt sibi vestimenta mea | Ps 21:17 | 0.60 | weak |
| B18 11087 | 0792D | (Gen. X) | narratio jam transierat sicut cum filios filiorum Noe Scriptura commemorasset | Gn 10:1 | 0.20 | low |
| B18 11087 | 0792D | (Gen. XI) | labium unum labii unius etc et vox una omnibus erat | Gn 11:1 | 0.40 | low |
| B18 11087 | 0793A | (Matth. XIII) | de zizaniis tritico admistis dicente Domino Inimicus homo hoc fecit | Mt 13:28 | 0.40 | low |
| B18 11087 | 0793A | (Joan. VI) | dicitur Duodecim vos elegi et unus ex vobis diabolus est | Jo 6:71 | 0.90 | ok |
| B18 11087 | 0793B | (Isa. XIV.) | derivat dicens Quomodo cecidisti de coelo Lucifer qui mane oriebaris | Is 14:12 | 0.80 | ok |
| B18 11087 | 0794D | (Matth. VI) | ostendunt Primum enim inquit quaerite regnum Dei et justitiam ejus | Mt 6:33 | 0.70 | ok |
| B18 11087 | 0795C | (Matth. XI) | ego reficiam vos et deinceps invenietis inquit requiem animabus vestris | Mt 11:29 | 0.60 | weak |
| B18 11087 | 0795D | (Psal. LXX.) | justitiae tuae solius Deus docuisti me a juventute mea etc | Ps 70:17 | 0.60 | weak |
| B18 11087 | 0796A | (Psal. LXXV) | Propheta factus est locus ejus et in Sion habitatio ejus | Ps 75:3 | 0.90 | ok |
| B18 11087 | 0796B | (Eccle. XII) | plures libros nullus est finis frequensque meditatio carnis afflictio est | Ecl 12:12 | 1.00 | ok |
| B18 11087 | 0796B | (ibid.) = (Eccle. XII) | Deus time et mandata ejus observa hoc est omnis homo | Ecl 12:13 | 0.90 | ok |
| B18 11087 | 0797A | (Psal. XVIII) | loqueretur commendans ea statim subjunxit In custodiendis retributio multa est | Ps 18:12 | 0.50 | weak |
| B18 11087 | 0797C | (Psal. XXXIII) | respectus gratia illustramur gustantes et videntes quoniam suavis est Dominus | Ps 33:9 | 0.50 | weak |
| B18 11087 | 0798C | (I Petr. III) | poscenti reddere rationem de ea fide in qua positi sunt | 1Ptr 3:15 | 0.50 | weak |
| B18 11087 | 0801D | (Gen. I) | et disce quod in principio fecit Deus coelum et terram | Gn 1:1 | 0.70 | ok |
| B18 11087 | 0801D | (Gen. II) | principio plantavit paradisum voluptatis in quo posuit hominem quem formaverat | Gn 2:8 | 0.90 | ok |
| B18 11087 | 0802A | (Luc. I) | justis autem vitam aeternam et regnum cujus non erit finis | Lc 1:33 | 0.40 | low |
| B18 11087 | 0802B | (Psal. VII) | tetendit et paravit illum et in eo paravit vasa mortis | Ps 7:14 | 0.80 | ok |
| B18 11087 | 0804A | (Psal. XVII) | venerare quia audisti quod scriptum est Posuit tenebras latibulum suum | Ps 17:12 | 0.40 | low |
| B18 11087 | 0804C | (Ezech. I) | Et cum elevarentur animalia de terra elevabantur simul et rotae | Ez 1:19 | 1.00 | ok |
| B18 11087 | 0804C | (ibid.) = (Ezech. I) | pariter levabantur sequentes eum Spiritus enim vitae erat in rotis | Ez 1:20 | 0.90 | ok |
| B18 11087 | 0804C | (II Cor. III) | sequuntur spiritum Rursum alibi dicitur Littera occidit Spiritus autem vivificat | 2Cor 3:6 | 0.50 | weak |
| B18 11087 | 0804D | (I Cor. II) | veritatis judicium pendere credamus Non litteratus sed spiritualis omnia dijudicat | 1Cor 2:4 | 0.20 | low |
| B18 11087 | 0805D | (Apoc. V) | poterat qui solveret signacula ejus nisi leo de tribu Juda | Apc 5:5 | 0.60 | weak |
| B18 11087 | 0805D | (Isa. VII) | virgo concipiet et pariet filium et vocabitur nomen ejus Emmanuel | Is 7:14 | 1.00 | ok |
| B18 11087 | 0805D | (Mich. V) | dominator in Israel egressus ejus ab initio a diebus aeternitatis | Mch 5:2 | 1.00 | ok |
| B18 11087 | 0805D | (Psal. LXXXVI) | homo natus est in ea et ipse fundavit eam Altissimus | Ps 86:5 | 1.00 | ok |
| B18 11087 | 0806A | (Psal. LXVII) | fundavit eam Altissimus Et rursum Domini Domini inquit exitus mortis | Ps 67:21 | 0.50 | weak |
| B18 11087 | 0806A | (Psal. CIX) | Et iterum Dixit Dominus Domino meo sede a dextris meis | Ps 109:1 | 0.80 | ok |
| B18 11087 | 0806A | (ibid.) = (Psal. CIX) | tuae in splendoribus sanctorum ex utero ante luciferum genui te | Ps 109:3 | 1.00 | ok |
| B18 11087 | 0806A | (Dan. VII) | linguae ipsi servient potestas ejus potestas aeterna quae non auferetur | Dn 7:14 | 1.00 | ok |
| B18 11087 | 0806B | (Luc. I) | Evangelio quod angelus Gabriel ad Mariam Virginem mittitur parituram praenuntiat | Lc 1:19 | 0.30 | low |
| B18 11087 | 0806B | (ibid.) = (Luc. I) | primogenitum quem angelus praedixerat regnaturum in throno David patris sui | Lc 1:32 | 0.30 | low |
| B18 11087 | 0806B | (Joan. I) | Verbum et Verbum erat apud Deum et Deus erat Verbum | Jo 1:1 | 1.00 | ok |
| B18 11087 | 0806C | (Joan. I) | aeternitatis Lego Verbum caro factum est et habitavit in nobis | Jo 1:14 | 0.80 | ok |
| B18 11087 | 0807A | (Eccli. I) | vel minuere oportet Ut Omnis sapientia a Domino Deo est | Sir 1:1 | 0.80 | ok |
| B18 11087 | 0807A | (II Joan. II) | Aliquando imminuta quando subaudiendum aliquid relinquitur ut Senior electae dominae | 2Jo 1:1 | 0.30 | low |
| B18 11087 | 0807B | (Rom. XVI) | et postea multis interpositis infert cui est honor et gloria | Rom 16:27 | 0.50 | weak |
| B18 11087 | 0807B | (Psal. X) | esse videatur ut est illud Dominus in coelo sedes ejus | Ps 10:5 | 0.50 | weak |
| B18 11087 | 0807B | (Psal. LVI) | in coelo et filii hominum dentes eorum arma et sagittae | Ps 56:5 | 0.80 | ok |
| B18 11087 | 0807B | (Psal. CII) | et Homo sicut fenum dies ejus id est dies hominis | Ps 102:15 | 0.60 | weak |
| B18 11087 | 0807C | (Psal. LXXVIII) | falsus Multa hujusmodi invenies in Scripturis ut illud Comederunt Jacob | Ps 78:7 | 0.20 | low |
| B18 11087 | 0807C | (Job IX) | Jacob Et illud Sub quo curvantur hi qui portant orbem | Job 9:13 | 0.70 | ok |
| B18 11087 | 0807C | (Job VII) | hi qui portant orbem Et illud Elegit suspendium anima mea | Job 7:15 | 0.50 | weak |
| B18 11087 | 0807D | (Isa. IV) | operiemur tantummodo invocetur nomen tuum super nos aufer opprobrium nostrum | Is 4:1 | 1.00 | ok |
| B18 11087 | 0811C | (Rom. I) | a creatura mundi per ea quae facta sunt intellecta conspiciuntur | Rom 1:20 | 1.00 | ok |
| B18 11087 | 0814A | (Psal. CIII) | Quam magnificata sunt opera tua Domine omnia in sapientia fecisti | Ps 103:24 | 1.00 | ok |
| B18 11087 | 0814B | (Psal. XCI) | tuae Vir insipiens non cognoscet et stultus non intelliget haec | Ps 91:7 | 0.90 | ok |
| B18 11087 | 0814B | (I Cor. II) | et animalis homo qui non percipit ea quae Dei sunt | 1Cor 2:14 | 0.90 | ok |
| B18 11087 | 0814D | (Psal. CXLII) | sum in omnibus operibus tuis et in adinventionibus tuis exercebor | Ps 142:5 | 0.70 | ok |
| B18 11087 | 0814D | (Isa. XL) | Qui extendit velut nihilum coelos et expandit eos sicut tabernaculum | Is 40:22 | 1.00 | ok |
| B18 11087 | 0814D | (Psal. XCV) | cultores ait Omnes dii gentium daemonia Dominus autem coelos fecit | Ps 95:5 | 0.80 | ok |
| B18 11087 | 0823B | (Rom. I) | sunt in mundo manifestantur ea quae invisibilia sunt in Deo | Rom 1:20 | 0.50 | weak |
| B18 11087 | 0832C | (Matth. III) | dixit Hic est Filius meus dilectus in quo mihi complacui | Mt 3:17 | 0.90 | ok |
| B18 11087 | 0833D | (Matth. III) | Hic est inquit Filius meus dilectus in quo mihi complacui | Mt 3:17 | 0.90 | ok |
| B18 11087 | 0836B | (Psal. XVIII) | Nam de timore Domini dicitur quod in saeculum saeculi permanet | Ps 18:10 | 0.40 | low |
| B18 11087 | 0836C | (I Cor. XIII) | apparebit De charitate item dictum est quia charitas nunquam excidit | 1Cor 13:4 | 0.10 | low |
| B18 11087 | 0836C | (Psal. CII) | Prophetam dicitur Homo sicut fenum dies ejus sicut umbra declinaverunt | Ps 102:15 | 0.60 | weak |
| B18 11087 | 0836C | (Psal. CXIV) | gratia De illis diebus dixit Propheta In diebus meis invocabo | Ps 114:2 | 0.50 | weak |
| B18 11087 | 0836C | (Psal. CXVIII) | invocabo qui alibi dixit Media nocte surgebam ad confitendum tibi | Ps 118:62 | 0.60 | weak |
| B18 11087 | 0836C | (Jer. XVII) | Sicut Jeremias dicit Domine diem hominis non desideravi tu scis | Jr 17:16 | 0.60 | weak |
| B18 11087 | 0836C | (Job XLII) | quo scriptum est quia mortuus est senex et plenus dierum | Job 42:16 | 0.70 | ok |
| B18 11087 | 0836D | (Job III) | et non requirat eum Deus desuper et non illustret lumine | Job 3:4 | 0.90 | ok |
| B18 11087 | 0836D | (Psal. XC) | diebus Psalmista cecinit Annuntiate de die in diem salutare ejus | Ps 90:6 | 0.20 | chapter? (best Ps 95:2 0.70) |
| B18 11087 | 0837A | (Joan. I) | data est gratia et veritas per Jesum Christum facta est | Jo 1:17 | 1.00 | ok |
| B18 11087 | 0837A | (I Cor. II) | Paulus apostolus vocat Christum Jesum Dei virtutem et Dei sapientiam | 1Cor 2:2 | 0.30 | weak |
| B18 11087 | 0837A | (Joan. VIII) | vester exsultavit ut videret diem meum vidit et gavisus est | Jo 8:56 | 1.00 | ok |
| B18 11087 | 0837D | (Joan. XIV) | Cum autem venerit ille Spiritus veritatis docebit vos omnem veritatem | Jo 14:26 | 0.50 | chapter? (best Jo 16:13 1.00) |
| B18 11087 | 0838A | (Psal. XCV) | timorem reverentiae Annuntiate ergo de die in diem salutare ejus | Ps 95:2 | 0.70 | ok |
| B18 11087 | 0838A | (Osee. VI) | Vivificabit nos post duos dies in die tertia suscitabit nos | Os 6:3 | 1.00 | ok |

Totals: unparsed 3, ok 47, low 16, weak 22, chapter? 2 (of 90 notes).

**Printed locators that are wrong (the 93 notes: rows scored ok, 0.7 and over, are taken as right on the score; every weak, low and chapter? row and the unparsed one was read against the Vulgate by hand; those not listed here are right, or are loose citations of a verse in the right chapter).** Migne's locator is kept as printed in the text; these are for the reading stint's crux notes and for the index (`index-work.mjs` takes the verbatim locator and OSIS key).

| col | printed | the words are | printed on the s262 plate as |
|---|---|---|---|
| 1117B | (Isa. V) | Is 1:5-6 (Omne caput languidum ... neque fota oleo); the first quotation of the verse, in the first chapter | Isa. v. |
| 1138D | (Psalm. XI) | Ps 12:4 (Illumina oculos meos) | Psalm. xi |
| 1153B | (Matth. X) | Mt 19:12 (Qui potest capere capiat) | Matth. x |
| 1153D | (Hebr. XI) | Heb 12:6 (Quem enim diligit Dominus castigat) | Hebr. xi |
| 1155D | (Psal. XLVI) | Ps 44:8 (oleo laetitiae); Migne cites the Psalm correctly at 1157D (Psal. XLIV; Hebr. I) | Psal. xlvi |
| 1156C | (Matth. VIII) | Mt 7:8 (Omnis enim qui petit accipit) | Matth. viii |
| 1157A | (Coloss. I) | Col 3:4 (Cum Christus apparuerit) | Coloss. i |
| 1157C | (I Cor. VI) | 2 Cor 6:1 (ne in vacuum gratiam Dei recipiatis) | I Cor. vi |

Doubtful, not counted as wrong: **1140C (Matth. VII.)** after *quanto magis Pater vester coelestis dabit spiritum bonum petentibus se* (Mt 7:11 has *dabit bona*; the wording is Lc 11:13, which Migne cites rightly at 1156C); **1155D (Joan. VIII)** after *putrescit jugum a facie olei ... servitusque peccati* (the verse for servitus peccati is Jo 8:34; *putrescit jugum a facie olei* is Is 10:27); **1158A (Hebr. I)** after *gloria et honore coronatus, accepit nomen quod est super omne nomen* (Hebr. 2:7, Phil 2:9, 2:10); **1153D (Math. XXV)** is Mt 25:41, right, spelt *Math.* so the script did not parse it. Migne's *Eccle.* is Ecclesiastes, *Ose.* Hosea, *Sap.* Wisdom.

## (d) Passages shared with other Victorine TEI on disk

Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between the TEI of 11087 (as downloaded; the 42 setup patches are letter changes, Hebrew restorations and head moves and do not touch a run of this kind) and the TEI of every Victorine text on disk (Hugh 11052-11093, Richard 11526-11556, and the doubtful ones filed under Hugh or Richard) and every Boethius, Isidore (Hispalensis), Cassiodorus (Vivariensis) and Eriugena text in `sources/pl/tei`. Overlapping 8-grams are merged into one run. The full run list with columns on both sides, the other work's author and whether the other work is live in `src/english` is in `CENSUS-SHARED.tsv`. A shared run can be (i) a Scripture or Fathers quotation both authors use, (ii) one work borrowing from or excerpting another, (iii) a real parallel passage that bears on attribution.

Total runs of 8+ words: **402**, in 48 (work, other) pairs. Words in those runs per work:

| work | runs | words in runs | pairs with the other of the two | pairs with other Victorine TEI |
|---|---|---|---|---|
| B18 11087 | 402 | 5584 | 0 | 48 |

Pairs, with run count, words and the longest run (13 or more words shown in full only in the TSV):

| this | other | runs | words | longest | col here / col there | opening of longest |
|---|---|---|---|---|---|---|
| B18 11087 | 11061 | 45 | 795 | 95 | 0779D / 0016B | collegit nam antea sparsus erat per singulorum regum historias Isaias Jeremias E |
| B18 11087 | 11068 | 26 | 506 | 63 | 0772C / 0878B | Tria sunt genera meditationis Unum constat in circumspectione morum aliud in scr |
| B18 11087 | 8218 | 40 | 624 | 47 | 0793A / 0586A | unus ex vobis diabolus est Judam utique indicans quia diaboli corpus fuit Aposta |
| B18 11087 | 7777 | 30 | 502 | 41 | 0749C / 0073A | suspecta rerum incorrupta veritas ex ratiocinatione non potest inveniri Cum igit |
| B18 11087 | 8178 | 76 | 1155 | 40 | 0784D / 0242B | postea Eusebius Caesariensis secutus plenius composuit qui ideo facti sunt ut pe |
| B18 11087 | 7789 | 10 | 197 | 38 | 0743A / 0011A | quibusdam et in aliqua fabrili scientia notitiaque versatur sed illius sapientia |
| B18 11087 | 21433 | 4 | 68 | 29 | 0789C / 0208B | Sicut enim in citharis et hujusmodi organis musicis non quidem omnia quae tangun |
| B18 11087 | 11065 | 3 | 38 | 21 | 0814A / 0138C | in factura tua et in operibus manuum tuarum exsultabo Quam magnificata sunt oper |
| B18 11087 | 11577 | 2 | 31 | 21 | 0814A / 1168A | Quam magnificata sunt opera tua Domine nimis profundae factae sunt cogitationes  |
| B18 11087 | 7919 | 7 | 81 | 18 | 0753A / 1168D | quantitatem Abstracta enim quantitas dicitur quam intellectu a materia separante |
| B18 11087 | 11083 | 2 | 25 | 17 | 0807D / 0852C | dicentes Panem nostrum comedemus et vestimentis nostris operiemur tantummodo inv |
| B18 11087 | 11553 | 3 | 34 | 17 | 0804B / 0531D | animalia ambulabant pariter et rotae juxta ea Et cum elevarentur animalia de ter |
| B18 11087 | 21404 | 54 | 505 | 15 | 0806A / 0793A | Tecum principium in die virtutis tuae in splendoribus sanctorum ex utero ante lu |
| B18 11087 | 7923 | 1 | 15 | 15 | 0806A / 0018A | Tecum principium in die virtutis tuae in splendoribus sanctorum ex utero ante lu |
| B18 11087 | 8206 | 17 | 173 | 15 | 0806A / 0450B | Tecum principium in die virtutis tuae in splendoribus sanctorum ex utero ante lu |
| B18 11087 | 11072 | 5 | 49 | 14 | 0795C / 0679D | Venite ad me omnes qui laboratis et onerati estis et ego reficiam vos et |
| B18 11087 | 11093 | 7 | 74 | 14 | 0795C / 0652C | dicens Venite ad me omnes qui laboratis et onerati estis et ego reficiam vos |
| B18 11087 | 7745 | 1 | 14 | 14 | 0757D / None | Geometria est disciplina magnitudinis immobilis formarumque descriptio contempla |
| B18 11087 | 8211 | 1 | 14 | 14 | 0795C / 0089C | Venite ad me omnes qui laboratis et onerati estis et ego reficiam vos et |
| B18 11087 | 8215 | 1 | 14 | 14 | 0780A / 0159A | sunt Osee Joel Amos Abdias Jonas Michaeas Nahum Habacuc Sophonias Aggaeus Zachar |
| B18 11087 | 9177 | 7 | 72 | 14 | 0795C / 1011B | dicens Venite ad me omnes qui laboratis et onerati estis et ego reficiam vos |
| B18 11087 | 11052 | 2 | 21 | 13 | 0811C / 0835A | Invisibilia enim ipsius a creatura mundi per ea quae facta sunt intellecta consp |
| B18 11087 | 11082 | 9 | 89 | 13 | 0811C / 0218B | Invisibilia enim ipsius a creatura mundi per ea quae facta sunt intellecta consp |
| B18 11087 | 11091 | 4 | 42 | 13 | 0806B / 0051A | In principio erat Verbum et Verbum erat apud Deum et Deus erat Verbum |
| B18 11087 | 11516 | 1 | 13 | 13 | 0778A / 1388B | Nescio qua natale solum dulcedine cunctos Ducit et immemores non sinit esse sui |
| B18 11087 | 11552 | 2 | 22 | 13 | 0806B / 0694D | In principio erat Verbum et Verbum erat apud Deum et Deus erat Verbum |
| B18 11087 | 6800 | 1 | 13 | 13 | 0806B / 0311A | In principio erat Verbum et Verbum erat apud Deum et Deus erat Verbum |
| B18 11087 | 6801 | 1 | 13 | 13 | 0806B / 0325A | In principio erat Verbum et Verbum erat apud Deum et Deus erat Verbum |
| B18 11087 | 7911 | 1 | 13 | 13 | 0806B / 0908A | In principio erat Verbum et Verbum erat apud Deum et Deus erat Verbum |
| B18 11087 | 9176 | 2 | 21 | 13 | 0806B / 0348A | In principio erat Verbum et Verbum erat apud Deum et Deus erat Verbum |
| B18 11087 | 11529 | 8 | 85 | 12 | 0805D / 0606C | Ecce virgo concipiet et pariet filium et vocabitur nomen ejus Emmanuel Et |
| B18 11087 | 11526 | 3 | 28 | 11 | 0805D / 0385A | Ecce virgo concipiet et pariet filium et vocabitur nomen ejus Emmanuel |
| B18 11087 | 11527 | 3 | 31 | 11 | 0814A / 0084C | Quam magnificata sunt opera tua Domine omnia in sapientia fecisti et |
| B18 11087 | 11528 | 3 | 30 | 10 | 0811C / 0004D | a creatura mundi per ea quae facta sunt intellecta conspiciuntur |
| B18 11087 | 11530 | 1 | 10 | 10 | 0811C / 0895A | a creatura mundi per ea quae facta sunt intellecta conspiciuntur |
| B18 11087 | 11536 | 2 | 19 | 10 | 0811C / 1098C | a creatura mundi per ea quae facta sunt intellecta conspiciuntur |
| B18 11087 | 11554 | 1 | 10 | 10 | 0805D / 0525A | virgo concipiet et pariet filium et vocabitur nomen ejus Emmanuel |
| B18 11087 | 9180 | 1 | 10 | 10 | 0811C / 0129A | a creatura mundi per ea quae facta sunt intellecta conspiciuntur |
| B18 11087 | 11076 | 1 | 9 | 9 | 0837D / 0947B | Multa habeo vobis dicere sed non potestis portare modo |
| B18 11087 | 6847 | 2 | 17 | 9 | 0811C / 1041B | a creatura mundi per ea quae facta sunt intellecta |
| B18 11087 | 7914 | 1 | 9 | 9 | 0832C / 1085B | Hic est Filius meus dilectus in quo mihi complacui |
| B18 11087 | 7917 | 2 | 17 | 9 | 0791A / 1368A | Vigilate quia adversarius vester diabolus tanquam leo rugiens circuit |
| B18 11087 | 7920 | 1 | 9 | 9 | 0780A / 1124D | Osee Joel Amos Abdias Jonas Michaeas Nahum Habacuc Sophonias |
| B18 11087 | 8205 | 4 | 35 | 9 | 0780C / 0747B | scriba post incensam legem a Chaldaeis dum Judaei regressi |
| B18 11087 | 11063 | 1 | 8 | 8 | 0806C / 0373C | Verbum caro factum est et habitavit in nobis |
| B18 11087 | 7746 | 1 | 8 | 8 | 0755C / 1081B | Rursus multitudinis alia sunt per se ut tres |
| B18 11087 | 8207 | 1 | 8 | 8 | 0793A / 0999C | Quomodo cecidisti de coelo Lucifer qui mane oriebaris |
| B18 11087 | 8214 | 1 | 8 | 8 | 0780A / 0195C | Osee Joel Amos Abdias Jonas Michaeas Nahum Habacuc |

(Pairs whose longest run is under 8 words are not listed.)

## (f) Argument-carrying terms by column

Mechanical stem counts over the chunks (head lines included), case-folded with ae/oe spelled out as the chunks have them; `col:n` where *col* is the column band in effect; a bare number is the total. The stems are broader than the lemma in places (the `ars` row counts only the whole forms; `lectio` also counts *legendi, lector, legere, legit*; `anima` counts only whole forms) and the stint reads each in context.

| term (stem) | total | by column |
|---|---|---|
| ars (`^ar(s|tis|ti|tem|te|es|tium|tibus)$`) | 69 | 0740D:1  0741B:4  0741C:1  0750B:3  0750C:2  0752A:3  0751C:5  0751D:2  0758A:1  0764A:1  0764B:1  0764C:2  0764D:1  0766A:3  0765C:2  0765D:1  0766B:1  0767C:1  0767D:1  0768B:1  0768D:3  0769A:2  0769B:5  0769C:3  0769D:2  0770A:6  0770B:1  0775C:1  0775D:1  0793D:1  0809C:1  0810C:4  0812A:1  0816C:1 |
| disciplina (`^disciplin`) | 60 | 0741B:1  0743A:1  0744D:1  0745A:1  0749D:1  0750C:1  0750D:1  0751C:5  0751D:2  0752B:2  0755C:1  0755D:1  0757D:2  0761D:1  0764B:2  0764C:3  0764D:3  0766A:4  0766C:1  0767D:1  0768A:1  0769C:1  0770C:2  0771B:1  0771C:1  0771D:1  0773B:1  0773C:2  0775A:1  0775C:1  0776C:2  0777A:1  0784A:1  0794D:1  0795C:1  0796B:1  0798D:1  0799A:2  0799B:1  0805B:1  0809C:1 |
| doctrina (`^doctrin`) | 35 | 0741A:1  0742D:1  0751C:1  0753A:3  0759A:1  0759B:1  0763D:1  0765D:1  0769C:1  0771A:1  0771B:1  0772A:1  0772C:1  0773A:1  0773B:1  0774A:1  0775B:1  0783C:1  0784B:1  0786A:1  0794D:2  0796B:1  0796C:1  0796D:1  0797A:1  0799B:1  0801C:2  0805C:1  0809B:1  0809D:1  0810B:1 |
| scientia (`^scienti`) | 95 | 0740D:1  0741:1  0741A:1  0741C:1  0743A:1  0744B:1  0744C:1  0745C:1  0747B:1  0747C:2  0749C:2  0750A:1  0750B:1  0750D:2  0751C:1  0752B:1  0753A:1  0755C:1  0757C:1  0759B:1  0760A:2  0760C:1  0761A:1  0762D:2  0763B:1  0764B:4  0764C:10  0764D:2  0765A:1  0765C:1  0768A:2  0769A:1  0769D:1  0770C:2  0770D:1  0771A:1  0772A:2  0772C:1  0773B:1  0773C:4  0774B:2  0774C:1  0774D:1  0775A:1  0786D:1  0793C:1  0794A:1  0794B:2  0794C:1  0794D:1  0795A:1  0795B:1  0797B:1  0798B:2  0798D:1  0799A:1  0799C:1  0800B:1  0800C:1  0801A:1  0804C:1  0809D:2  0832B:5 |
| sapientia (`^sapienti`) | 173 | 0740D:1  0741C:2  0741D:1  0742D:3  0743A:4  0743B:4  0744C:1  0744D:2  0745A:2  0745B:1  0747B:1  0747C:1  0751B:4  0755D:1  0759B:3  0759C:1  0760B:2  0765C:1  0767D:1  0771A:1  0771B:2  0772D:1  0773D:2  0774B:2  0774D:1  0775A:1  0775B:1  0775D:4  0776A:2  0776B:2  0776C:1  0776D:2  0778C:1  0779B:1  0780B:1  0780D:1  0783D:3  0784A:1  0789D:1  0790D:1  0795B:1  0805A:1  0807A:1  0809B:1  0809C:4  0812B:4  0811C:3  0811D:2  0813A:1  0814A:2  0814B:2  0814C:1  0815A:1  0815C:2  0817B:1  0817C:1  0818C:1  0819A:1  0819C:2  0820B:2  0821A:1  0821B:1  0823C:1  0823D:3  0824B:5  0824C:1  0824D:3  0826D:1  0830B:1  0830D:4  0831C:3  0831D:10  0832A:2  0832B:2  0832C:8  0832D:2  0834A:1  0834D:2  0835A:2  0835B:3  0836A:2  0836B:2  0837A:5  0837B:1  0838B:1  0838C:2  0838D:2 |
| philosophia (`^philosoph`) | 85 | 0740D:2  0741B:1  0741D:1  0742D:3  0743A:2  0743B:1  0744C:1  0744D:1  0745A:5  0745B:2  0749D:1  0750A:1  0750D:1  0752A:3  0751B:2  0751C:1  0752B:7  0752D:1  0758A:3  0763B:2  0763C:2  0764A:1  0764B:2  0764C:2  0764D:1  0765B:2  0766C:1  0767D:1  0768A:1  0768D:5  0769A:1  0769B:1  0769C:2  0773D:1  0775B:2  0775C:1  0776A:1  0778A:1  0777C:1  0783C:1  0789A:1  0790C:1  0795A:1  0795D:1  0796D:2  0798D:2  0799C:1  0809B:2  0810B:2  0810C:1 |
| theorica (`^theoric`) | 28 | 0740D:1  0745B:1  0747C:1  0749A:1  0750A:1  0750D:1  0752A:1  0752B:2  0752C:2  0758A:2  0759A:5  0759B:1  0759C:1  0764B:1  0765B:2  0809C:1  0809D:2  0810B:2 |
| practica (`^practic`) | 18 | 0740D:1  0745B:1  0747C:1  0749A:1  0750A:1  0750D:1  0752B:2  0759C:3  0759D:1  0764B:1  0765B:2  0809C:1  0809D:1  0810A:1 |
| mechanica (`^mechanic`) | 28 | 0745B:1  0747C:1  0747D:2  0749A:1  0750A:1  0750D:1  0752A:1  0752B:1  0752C:1  0756C:1  0758A:1  0759B:2  0760A:2  0760B:1  0760C:2  0764B:1  0765B:2  0766C:1  0809C:1  0809D:1  0810A:1  0810B:2 |
| logica (`^logic`) | 36 | 0741:1  0749A:3  0749D:1  0750A:6  0750D:1  0752A:1  0752B:2  0752C:1  0758A:2  0758B:2  0758D:3  0759B:2  0763B:2  0764B:2  0765B:2  0767D:1  0809D:2  0810A:1  0810B:1 |
| lectio (`^lecti[o]|^legend|^lector|^legere$|^legit$|^legitur$`) | 136 | 0740D:1  0741A:8  0741B:7  0741C:2  0741D:1  0749D:1  0763D:1  0766A:3  0768A:1  0768B:1  0768C:3  0769B:2  0769C:1  0769D:1  0770B:1  0771C:5  0772A:2  0772B:2  0772C:1  0773B:3  0773C:2  0774A:2  0774C:3  0774D:2  0775B:2  0775C:1  0775D:1  0777A:1  0778B:1  0778C:1  0779C:1  0779D:1  0783C:1  0784B:1  0786D:1  0788B:1  0790A:4  0789B:2  0791C:1  0793B:3  0793C:1  0793D:2  0794A:1  0794B:3  0794C:2  0795A:2  0795B:1  0795C:1  0795D:3  0796A:1  0796B:4  0796C:2  0796D:1  0797A:2  0797B:1  0798A:2  0798B:1  0798D:3  0799A:4  0799B:3  0801A:1  0801B:2  0802A:1  0802B:1  0803B:1  0803C:1  0804A:1  0804B:1  0804C:1  0805A:2  0805C:2  0809A:3 |
| meditatio (`^meditat|^medit(ari|or|atur)$`) | 22 | 0741A:1  0752B:1  0766A:1  0771C:1  0772B:3  0772C:3  0772D:1  0776C:1  0776D:1  0796B:1  0797A:1  0797B:1  0798A:1  0798D:1  0809A:1  0809B:1  0812B:1  0814D:1 |
| historia (`^histori`) | 44 | 0763D:1  0766D:1  0767B:2  0767C:1  0768D:1  0779D:1  0781B:1  0782B:2  0783C:1  0783D:1  0784B:1  0786B:1  0787A:1  0787D:1  0789C:2  0789D:3  0790B:2  0791D:2  0794B:1  0798D:1  0799B:3  0799C:2  0800C:1  0801A:3  0801C:3  0802A:1  0803A:1  0803C:1  0805C:2 |
| allegoria (`^allegori`) | 17 | 0789C:2  0789D:1  0790B:2  0794B:1  0798D:1  0799B:1  0799C:1  0801C:1  0801D:1  0802A:2  0803A:2  0805C:2 |
| tropologia (`^tropolog`) | 10 | 0789C:2  0789D:1  0790B:2  0794B:1  0798D:1  0799B:1  0805B:2 |
| littera (`^litter(a|ae|am|as|is|arum)$|^literal`) | 55 | 0750B:2  0763B:3  0763C:2  0763D:1  0767B:3  0771D:3  0772A:1  0776B:1  0780C:2  0780D:1  0782C:2  0783C:1  0784B:1  0784C:1  0786B:1  0789D:1  0790B:1  0790D:1  0791A:1  0791D:1  0795C:1  0798D:1  0801B:1  0804C:2  0804D:4  0806D:6  0807A:3  0807B:1  0807C:1  0808A:3  0814B:1  0823A:1 |
| sensus (`^sens(us|um|u|ui|ibus|uum)$|^sensu(s)?$`) | 74 | 0742A:2  0743C:2  0743D:3  0744A:2  0745C:1  0752C:1  0753B:1  0753C:3  0753D:1  0754C:1  0755B:2  0757D:1  0769A:1  0770C:1  0771A:1  0771D:2  0772A:1  0774D:1  0776B:1  0777B:1  0789D:1  0790C:1  0798D:1  0801B:1  0802B:1  0802D:1  0804D:2  0806D:4  0807A:1  0807C:3  0808C:1  0812A:1  0812C:1  0812D:1  0813B:1  0814A:1  0814C:1  0817D:4  0818A:5  0818B:2  0818D:2  0821B:1  0821C:2  0824C:1  0826A:1  0828A:1  0828B:2  0830A:1 |
| sententia (`^sententi`) | 32 | 0741D:1  0769B:1  0771D:2  0772A:1  0773A:1  0781B:1  0783B:1  0786A:1  0793A:1  0793D:1  0798D:1  0800A:1  0803C:1  0803D:1  0804A:1  0804B:1  0806D:3  0807A:2  0808C:7  0808D:2  0809A:1 |
| natura (`^natur(a|ae|am|as|arum|is)$`) | 122 | 0741:1  0741D:1  0742A:2  0742B:2  0742C:1  0742D:1  0743B:1  0744A:1  0744B:2  0744C:1  0744D:3  0745A:3  0745B:3  0745C:3  0745D:1  0746A:2  0746B:1  0746C:3  0746D:1  0747B:2  0747C:2  0747D:4  0748A:1  0748B:3  0748C:4  0748D:6  0749B:1  0749C:2  0749D:2  0750B:1  0751C:1  0752D:1  0753A:1  0753B:1  0753C:1  0755A:1  0756C:1  0758A:2  0758D:1  0760A:2  0760B:1  0766A:1  0770C:4  0771A:1  0771B:1  0771D:1  0772A:1  0772B:1  0774A:1  0774B:1  0785D:2  0786A:1  0790C:1  0800A:1  0805C:3  0806A:1  0809C:1  0815C:1  0815D:1  0816B:1  0816D:1  0817A:1  0818C:1  0818D:1  0819C:2  0819D:1  0820B:1  0820C:1  0820D:1  0824B:1  0825C:1  0826D:3  0829A:1  0829C:1  0829D:1  0831A:1  0833C:2  0834C:1  0838C:1 |
| elementum (`^element`) | 10 | 0756B:2  0763B:1  0773D:1  0777A:1  0784B:1  0809D:1  0810A:3 |
| anima (`^anim(a|ae|am|as|arum|abus|is)$`) | 61 | 0740D:2  0741C:1  0741D:1  0742A:1  0742B:1  0743B:5  0743D:1  0744A:1  0744B:2  0744C:1  0744D:1  0750D:1  0751A:1  0752A:1  0753B:2  0753D:1  0754A:3  0754B:6  0754C:1  0754D:3  0755A:1  0755B:1  0756C:1  0756D:3  0759B:1  0762C:2  0772C:2  0777A:1  0777C:1  0794C:1  0795C:1  0807C:1  0812B:1  0817C:1  0824D:1  0827C:1  0828A:1  0828C:2  0831A:1  0838B:1 |
| intellectibile (`^intellectibil`) | 18 | 0752C:4  0753B:5  0753C:3  0753D:1  0755A:2  0759A:1  0759B:2 |
| intelligibile (`^intelligibil`) | 12 | 0752C:2  0753A:1  0753B:1  0753C:3  0755A:2  0759A:1  0759B:2 |


## (g) Capitula lists against the heads in the text (script; both as the chunks print them)

Every chapter that has a list entry and a head is compared (case, `ae`, `j/v`, punctuation and asterisks folded). The plate list is what the printed list says; the head is what stands over the chapter. Where they differ the stint translates each as it stands. Listed: differences only.

| book | cap. | list entry | head in the text | col of head |
|---|---|---|---|---|
| I | I | *Duo esse praecipua, quibus ad scientiam quisque instruitur.* | *Duo esse praecipua, quibus ad scientiam quisque instruitur; et quae sit operis hujus materia.* | 0741 |
| I | VI | *De ortu theoricae, practicae, mecanicae.* | *De ortu theoricae, practicae, mechanicae.* | 0745B |
| II | XVI | *Definitio quadrivii.* | *Diffinitio quadrivii.* | 0757C |
| II | XX | *Divisio praticae.* | *Divisio practicae.* | 0759C |
| II | XXI | *Divisio mechanicae in septem species.* | *Divisio mechanicae in septem scientias.* | 0760A |
| II | XXII | *Prima est lanificium.* | *De lanificio.* | 0760C |
| II | XXIII | *Secunda armatura.* | *De armatura et fabrili.* | 0760D |
| II | XXIV | *Tertia navigatio.* | *De navigatione.* | 0761B |
| II | XXV | *Quarta agricultura.* | *De agricultura.* | 0761C |
| II | XXVI | *Quinta venatio.* | *De venatione.* | 0761D |
| II | XXVII | *Sexta medicina.* | *De medicina.* | None |
| II | XXVIII | *Septima theatrica.* | *De theatrica scientia.* | 0762D |
| II | XXIX | *De logica et grammatica.* | *De logica quae est quarta pars philosophiae; et de grammatica.* | 0763B |
| III | VI | *Unicuique arti quod suum est, tribuendum esse.* | *Unicuique arti quod est tribuendum esse.* | 0769C |
| IV | VII | *Quid sit apocryphum.* | *Caetera esse apocrypha et quid sit apocryphum.* | 0781C |
| IV | XIV | *Quae scripturae sint authenticae.* | *Quae scripturae sunt authenticae.* | 0786C |
| IV | XVI | *Etymologiae quorumdam ad lectionem pertinentium.* | *Quaedam etymologiae dictionum ad lectionem pertinentium.* | 0788B |
| V | VI | *Quis sit fructus divinae lectionis.* | *Qui sit fructus divinae lectionis.* | 0794B |
| VII | II | *De immensitate divinae potentiae, quomodo eam perspicimus ex creaturarum multitudine.* | *De immensitate divinae potentiae quam perspicimus ex creaturarum multitudine.* | 0813A |
| VII | X | *De iis quae, quia rara, miranda sunt.* | *De iis quae, quia rara sunt, miranda sunt.* | 0819C |
| VII | XIV | *De rerum utilitate quadruplici.* | *De utilitate rerum quadruplici.* | 0821D |
| VII | XXII | *Quod in divinis Pater suam sapientiam propter seipsam diligit.* | *Quod in divinis Pater suam sapientiam propter eam ipsam diligit.* | 0832B |
| VII | XXIII | *In Trinitate mutuam esse dilectionem.* | *In summa Trinitate mutuam esse dilectionem.* | 0833A |
| VII | XXV | *Quod ordo conditionis et cognitionis rerum e diverso se habeat.* | *Quod ordo conditionis et cognitionis rerum e diverso se habeant.* | 0835A |

131 chapters compared; 24 differ. Present in only one place: [(('IV', 'XII'), False, True)] (Book IV XII: the list entry is printed `CAP. XII *Quatuor esse principales synodos.*` without the full stop after the numeral, which the pattern of the script wants; it is there on the plate, so the Book IV list has 16 entries, matching the 16 heads).

## (h) Greek words, by column (small italic Greek type on the plate; every one looked at on the plate image)

Count: **35 Greek-script words in the TEI/chunks** (the brief estimated about 42). All 35 stand in the TEI and each was checked on the page image of b54 in the eye pass (zoomed 3-4x where small); none was found missing from the TEI, and none needed a patch. One Greek word is set in Latin letters on the plate: `moy` at 755D (*Musica a moy, id est, ab aqua*; Greek moy for mo-, as printed). The accent on `αγρυπνία` (777A) cannot be decided at the plate size; the TEI has no accent and the plate shows none that can be read.

| col | Greek as printed | gloss given in the text |
|---|---|---|
| 0741D | Γνῶθι σεαυτόν | Nosce teipsum (Apollo) |
| 0742A | ἐντελέχειαν | printed hyphenated ἐν-/τελέχειαν across a line; one word |
| 0746A | οὐσίας |  |
| 0750A | λόγος (x2) |  |
| 0751B | φίλος, σοφία | amator sapientiae |
| 0752D | Θεός, λόγος | theologia |
| 0755C | Ἀρετή | virtus |
| 0756A | Νὀμος, λόγος |  |
| 0757B | Κόσμος | mundus |
| 0758A | Φύσις | natura |
| 0759B | τρίτη, γνῶσις |  |
| 0759C | Πόλις | civitas |
| 0761C | κύριος | dominus |
| 0762A | πᾶν |  |
| 0763B | Γράμμα | littera |
| 0777A | φίλος καὶ κόπος; ἐπιμέλεια καὶ αγρυπνία | studium: amor laboris, cura et vigilantia (worn) |
| 0780C | βιβλίων, θήκη | librorum, repositorium |
| 0782A | Πέντε, τεῦχος, Δεύτερος, νόμος | quinque, volumen, secundus, lex |
| 0810D | νεκρὸς, νεκρον | nekros nekron (necromancy), no accent on the second |

## (i) Hebrew words restored by patch (19+ missing from the TEI as `, ` blanks before the transliteration)

Letters read on the page image at 4x. As printed, unpointed, right to left. TEI tag `<foreign xml:lang="hebrew">`. **Doubtful readings (a person must look): the five letter forms at 780C (printed כ ם נ פ צ; the plate shows the medial form for caph and the final forms for the rest, as read), ידידה (783A, worn), נבלא (782D, first letter worn), and the transliteration `cyno:h` at 780D (worn; the TEI `cynoth` kept).**

| col | Hebrew | transliteration as printed |
|---|---|---|
| 0778D | תורה | thorath |
| 0778D | בראשית | bresith |
| 0779A | ואלה שמות | Hellesmoth |
| 0779A | ויקרא | vajetra |
| 0779A | וידבר | Vajedaber |
| 0779A | אלה הדברים | Adabarim |
| 0779A | יהושע בן נון | Josue bennun |
| 0779A | שפטים | Sophtim |
| 0779A | תרי עשר | Thareasra |
| 0779A-B | משלי | Masloth |
| 0779B | קהלת | Coelech |
| 0779B | שיר השירים | Sira Sirim |
| 0779B | דברי הימים | dabra iamin |
| 0780C | כ ם נ פ צ | caph, mem, nun, phe, sade |
| 0780C-D | מלכים; דברי הימים | Malachim; dabre iamin |
| 0780D | קינות | cynoth |
| 0782A | יהושע; בן נון | Josue; bennum |
| 0782B | מלך; מלכים | malach; malachim |
| 0782D | נבלא | nabla |
| 0783A | ידידה; קהלת; משל | Idida; Coeleth; Massoth |
| 0783B | קהלת; שיר השירים | Coeleth; Sira Sirim |
| 0783D | דברי הימים | Dabreiamin |

The same words are printed in several spellings of the transliteration (Coelech 779B, Coeleth 783A/B, Idida, Massoth against Masloth 779B, dabra iamin / dabre iamin / Dabreiamin): the stint keeps each as printed.

## (j) *al.* variants and bracketed alternatives on the plate

| col | in the text | note |
|---|---|---|
| 0767C | Alcinon [al. Alcman] | TEI has a stray space `[ al.`; not patched |
| 0775D | honestis artibus [al. actibus] |  |
| 0785B | commeatus [al. licentia] |  |
| 0789A | adverbum [al. adverbium] |  |
| 0825B | intelligens [al. ...] | to check at the stint |
| 0791C | [servus] | inline bracketed variant, not "al." |
| 0791C | [revertere] | inline bracketed variant |
| 0792D | [labii unius, etc.] | inline bracketed gloss |

No foot-of-page variant apparatus exists on the plate (see FOOT-INVENTORY.tsv): the one foot note is the key `(7*)` at 770C (Mabillon, Veterum Analectorum).

## (k) Names of authors, books, arts and inventors, Books I-III (table by column, as printed; usual form only where certain)

Book III Cap. II (De auctoribus artium, 765C-767D) is a catalogue; each name is given with the column band in which the chunk prints it. Book I-II names follow. *Usual form* is given only where it is certain; `?` marks a doubtful identification which the stint must not resolve silently.

| col | name as printed | what is said | usual form |
|---|---|---|---|
| 0742B | Varro; *Periphysion* | Varro quoted for the elements; title Periphysion | M. Terentius Varro; Peri physeon (Eriugena's *Periphyseon*? the text names the Greek title) |
| 0742D | Pythagoras |  |  |
| 0744A | Futuri (Boetius quoted) |  |  |
| 0748C | Tullius |  | Cicero |
| 0749A | Virgilius; Valerius Soranus; Juppiter omnipotens | verse on Jupiter | Virgil; Q. Valerius Soranus |
| 0749B-D | Boetius; Epicuro | quotation of Boethius run 749B-D (not set off) | Boethius; Epicurus |
| 0750A | Graeco logos |  |  |
| 0751D | Plato; Aristoteles |  |  |
| 0756D | Lucanus; Catonis; Romani Quiritis | verse "Hirtam ... Quiritis" with note (Lucan II 383) | Lucan |
| 0763D | Donatum, Servium, Priscianum | grammarians (the three) | Donatus, Servius, Priscian |
| 0764A | Virgilii; Isidorum | barbarismus | Virgil; Isidore |
| 0764C | Socratem; Sophronici | Socrates son of Sophroniscus | Socrates |
| 0765C | Linus (Graecos) / Varro (Latinos); Joannes Scotus | theologians | Linus; Varro; John Scotus (Eriugena) |
| 0765C | Thales Milesius; Plinius | physics | Thales; Pliny the Elder |
| 0765C | Samius Pythagoras; Nicomachus; Apuleius; Boetius | arithmetic, Nicomachus wrote, Apuleius then Boethius translated | Pythagoras; Nicomachus of Gerasa; Apuleius; Boethius |
| 0765C-D | Machematetrados (printed so) | "id est librum De doctrina quadrivii", by Pythagoras | ? (a Greek title mangled; not resolved) |
| 0765D | Moyses; Tubal, de stirpe Chain; Pythagoras; Mercurius; Linus; Zetus; Amphion | music | Moses; Tubal; Mercury; Linus; Zethus; Amphion |
| 0765D | Euclides; Boetius; Heratostenes | geometry | Euclid; Boethius; Eratosthenes |
| 0765D-0766B | Cham filius Noe; Chal; Josephus; Abraham; Ptolomaeus rex Aegypti; Nembroth; Athlas | astronomy/astrology | Ham; Chaldaei (plate prints "Chal" + reader ink "daei"); Josephus; Abraham; Ptolemy; Nimrod; Atlas |
| 0766B | Socrates (XXIV libros); Plato (De republica); Tullius (De republica) | ethics | Socrates; Plato; Cicero |
| 0766C | Fronto philosophus, Stratagematon | military | ? Frontinus (Stratagemata; "Fronto" as printed) |
| 0766C | Hesiodus Ascraeus; Democritus; Mago Carthaginensis (XXVII voluminibus); Cato, De agricultura; M. Terentius Varro; Virgilius, Georgica; Cornelius, Julius Atticus, Aemilianus sive Columella; Palladius, De agricultura; Vitruvius, De architectura | mechanics, agriculture | Hesiod; Democritus; Mago; Cato; Varro; Virgil; Cornelius Celsus?; Julius Atticus; Columella; Palladius; Vitruvius |
| 0766C-D | Minerva; Daedalus; Isis filia Inachi; Ammon (templum); Ninus; Vulcanus; Tubal (divina historia) | wool, linen, smithing | Minerva; Daedalus; Isis; Ninus; Vulcan |
| 0767A | Prometheus; Ceres; Pilumnus; Tagus; Osiris; Liber; Apitius; Apollo; Esculapius; Artaxerxes | rings, grain, vines, cookery, medicine | Apicius for Apitius; Aesculapius |
| 0767B | Hippocrates, Asclepio patre genitus, in insula Co; Lydi, Tyrrenus; Cadmus; Carmentis (Nicostrata), mater Evandri; Darhes Phrygius | games, letters, history | Dares Phrygius; Carmenta |
| 0767C | Herodotus; Pherecides; Esdras; Alcinon [al. Alcman] Crotoniensis; Osiris, Isis; Parmenides | fables, grammar, dialectic | Pherecydes; Alcmaeon of Croton (variant Alcman: the plate's own al.) |
| 0767D | Plato, Academia; Aristoteles; M. Terentius Varro; Cicero (topica); Demosthenes Fabri filius; Tisias; Corax (Syracuse); Gorgias; Hermagoras; Tullius, Quintilianus, Titianus | logic, rhetoric | Demosthenes; Tisias; Corax; Gorgias; Hermagoras; Cicero; Quintilian; Titianus |
| 0768A-B | Pythagoras (seven years of silence) |  |  |
| 0770A | Prisciano, Donato, Servio | grammar teachers |  |
| 0771D | Catilinarium, Jugurthino (Sallust) |  |  |
| 0773D-0774A | Plato, Platonicum; Chrysippus | meditatio/ethics |  |
| 0775D-0776C | Abisag Sunamitis; David; Themistocles; Democritus; Xenocrates; Zeno; Eleates; Homerus, Hesiodus, Simonides, Tersilochus; Nestor | examples of study | Themistocles; Democritus; Xenocrates; Zeno of Elea; Homer; Hesiod; Simonides |
| 0776B | Cato; Romani; Homerus; Nestoris |  |  |

The table is the by-eye list from the chunk text and is not exhaustive for passing mentions (Tullius at 748C, 760B, 766B; Boetius at 749B, 752C, 753A). The stint reads each name in context. The Greek words set in italics are in (h).

## (l) Book IV: the canon lists and the Fathers, with the numbers added up

| col | list | as printed | sum (my count) |
|---|---|---|---|
| 0778D | Old Testament orders | lex 5 (Pentateuchum), prophetae 8, agiographi "octo libros habet" but nine are listed | 5 + 8 + 9 = **22**. The plate prints "octo libros babet" (b54, u0176 and g05 alike: the h is broken, and the number is eight against nine listed). The text goes on "Omnes ergo numero sunt viginti duo": 22 needs nine. Crux X30 (the number "octo", Migne's or Hugh's own; not patched). |
| 0778D-0779A | Pentateuch | Genesis (bresith), Exodus (Hellesmoth), Leviticus (vajetra), Numeri (Vajedaber), Deuteronomium (Adabarim) | 5 |
| 0779A | prophets (second order) | Josue; Judicum; Samuel (Regum 1-2); Malachim (Regum 3-4); Isaias; Jeremias; Ezechiel; the Twelve | 8 volumes |
| 0779A-B | third order (agiographi) | Job; David; Proverbia (Masloth); Ecclesiastes (Coelech); Cantica (Sira Sirim); Daniel; Paralipomenon; Esdras; Esther | 9 listed; "octo" printed |
| 0779B | books outside the canon | Sapientia Salomonis; Jesu filii Sirach; Judith; Tobias; Machabaeorum | 5 titles (4 and the Maccabees) |
| 0779B-C | New Testament orders | Gospels 4; "second" four: 14 Pauline epistles, canonical epistles, Apocalypse, Acts; third: Decretalia (canones) and the Fathers | 4 + 4 (groups) + 1 (decretals and Fathers) |
| 0779C | Fathers named in the order list (Book IV Cap. II) | Hieronymus, Augustinus, Gregorius, Ambrosius, Isidorus, Origenes, Beda, "et aliorum multorum" | 7 |
| 0780A | the Twelve (minor prophets) | Osee, Joel, Amos, Abdias, Jonas, Michaeas, Nahum, Habacuc, Sophonias, Aggaeus, Zacharias, Malachias | 12; "hi quatuor majores" Isaias, Jeremias, Ezechiel, Daniel = 4 |
| 0780C | Hebrew double letters | כ ם נ פ צ | 5; 22 volumes = 22 letters |
| 0781A | translations | Septuaginta; Aquila, Symmachus, Theodotion; quinta vulgaris; sexta et septima Origenis; octava Hieronymi | 8 (the Septuagint is "primum"; Aquila second; Symmachus third; Theodotion fourth) |
| 0781C | New Testament writings | Matthaeus, Marcus, Lucas, Joannes; Paulus 14 (10 to churches, 4 to persons); canonical epistles 7 (Jacobi 1, Petri 2, Joannis 3, Judae 1) | 4; 14 = 10 + 4; 7 = 1 + 2 + 3 + 1 |
| 0784B | alternative count | "viginti quatuor Veteris Legis libros" with Ruth and Lamentations apart | 22 + 2 = 24 (the 24 elders) |
| 0784D-0785A | Eusebian canons | ten: I four (Matth, Marc, Luc, Joan); II-IV three each; V-IX two each; X proper | 1 + 3 + 5 + 1 = 10 canons. The printed pairs: V "Marcus, Lucas"; VIII "Lucas, Marcus" (the same pair twice, and no canon for Matthaeus, Lucas: Isidore has V = Matthaeus, Lucas). Plate prints it so (zoomed): crux X31, Migne's own, not patched. |
| 0785C-0786A | councils | Nicaea 318 (CCCXVIII episcoporum); Constantinople 150 (CL Patrum); Ephesus 200 (CC episcoporum); Chalcedon 630 (DCXXX sacerdotum) | 318 + 150 + 200 + 630 = **1,298** (four councils) |
| 0786C | libraries | Pamphilus nearly 30,000 volumes; Ptolemy 70,000 books in his time (0780D) | 30,000; 70,000 |
| 0786D | Origen's books | sex millia librorum (Jerome says he read) | 6,000 |
| 0786D-0787B | Fathers and writers named in Cap. XIV | Origenes, Augustinus; Athanasius, Hilarius, Basilius, Gregorius Theologus, Gregorius Nazianzenus, Ambrosius, Theophilus Alexandrinus, Joannes Constantinopolitanus, Cyrillus Alexandrinus, Leo papa, Proculus, Isidorus Hispalensis, Beda, Cyprianus, Hieronymus, Origenes (again), Orosius, Sedulius, Prudentius, Juvencus, Arator, Ruphinus; then Gelasius, Dionysius Areopagita, Eusebius (Chronica, Historia), Cassiodorus | 2 (Origen, Augustine) + 22 in the main run (Gregory counted twice as printed; Origen counted again) + Gelasius, Dionysius, Eusebius, Cassiodorus = 4 more: **28 named** (26 distinct persons if Gregory Theologus and Nazianzenus are one and Origen is counted once) |
| 0787B-D | Apocrypha (Cap. XV) | from Itinerarium Petri to Philacteria | **48** entries each ended "apocr./apoc."; then the heretical names |
| 0788A-B | heretics named | Simon Magus, Nicolaus, Cherinthus, Marcion, Basilides, Chion, Paulus Samosatenus, Photinus, Bonosus, Montanus, Apollinaris, Valentinus, Manichaeus, Faustus, Sabellius, Arius, Macedonius, Eunomius, Novatus, Fabatius, Calixtus, Donatus, Eustachius, Nibianus, Pelagius, Julianus, Laciensis, Coelestinus, Maximianus, Priscillianus, Lampedius, Dioscorus, Euticius, Petrus, alter Petrus, Achatius | **36** names (37 if the two Peters are counted with the second as printed "alter Petrus" as a person; I count 36) |

Counts are mine from the chunk text and recounted once; each is a lead for the stint, not a replacement for reading the list.

## (m) The divisions of philosophy, of the arts and of the mechanical arts, by column

No diagram or bracket table stands on the plate for any of these; every division is running prose (so `data/plate-figures/11087.tsv` is NOT created: no figure to size). Verified against the plate at 752B-D, 759A-764D, and 809C-810B.

| col | division |
|---|---|
| 0752B-C (II.2) | philosophia in quattuor: theorica, practica, mechanica, logica (the capitula list 0752A prints II.2 as "In quas partes dividatur philosophia") |
| 0752C-D (II.3) | theorica in theologiam, mathematicam, physicam; theologia = intellectibile (Greek Θεός λόγος) |
| 0753A (II.4-8) | mathematica in quadrivium: arithmetica, musica, geometria, astronomia (II.7-16 the quadrivium, each treated twice: 755C-756A and 756B-757B) |
| 0759A-C (II.19) | collatio supradictorum et divisio theoricae |
| 0759C (II.20) | practica in solitariam (monasticam), privatam (oeconomicam), publicam (politicam) |
| 0760A (II.21) | mechanica in septem: lanificium (II.22, 760C), armatura (II.23, 760D), navigatio (II.24, 761B), agricultura (II.25, 761C), venatio (II.26, 761D), medicina (II.27, 762B), theatrica (II.28, 762D) |
| 0763B-764D (II.29-31) | logica: grammatica (II.29-30) and ratio disserendi (II.31); ratio disserendi in probabilem, necessariam, sophisticam; probabilis in dialecticam et rhetoricam |
| 0809C (VI.14) | the second statement of the division, with the three remedies: sapientia contra ignorantiam (theorica), virtus contra vitium (practica), necessitas contra infirmitatem (mechanica), and logica added "propter eloquentiam" |
| 0809C-810A | theorica in theologiam, physicam, mathematicam; mathematica in quatuor with their objects: arithmetica (quantitas discreta per se; elementum unitas), musica (discreta ad aliquid; unisonum), geometria (continua immobilis; punctum), astronomia (continua mobilis; instans) |
| 0810A | practica in solitariam, privatam, publicam; mechanica in septem: lanificium, armatura, navigatio, agricultura, venatio, medicina, theatrica |
| 0810A-B | logica in grammaticam et orationem disserendi; ratio disserendi in probabilem, necessariam, sophisticam; probabilis in dialecticam et rhetoricam; necessaria "pertinet ad philosophos" (demonstratio) |
| 0768A (III.3) | the seven liberal arts (trivium and quadrivium) as the antiqui's course, enumerated as "septem" |

Seven mechanical arts in Book II (II.22-28) and in Book VI (810A) agree in name and order: lanificium, armatura, navigatio, agricultura, venatio, medicina, theatrica. The Book II chapter on armatura is headed "De armatura et fabrili."

## (n) Scripture locators printed wrongly or oddly (read against the Vulgate by hand)

Every one of the 90 notes was read: the `ok` rows by score, and every `weak`, `low`, `chapter?` and `not parsed` row by hand against the Clementine text. **All stand except these four**; every other flagged row is a paraphrase, an introducing-word window or a verse in the right chapter. Migne's locators stay as printed; the stint records the true verse in its crux note.

| col | printed | the words are | note |
|---|---|---|---|
| 0836D | (Psal. xc) | Ps 95:2 *Annuntiate de die in diem salutare ejus* | plate prints "xc" (zoomed 4x); the same verse is cited "Psal. xcv" at 838A. L1. |
| 0807A | (II Joan. II) | 2 Jo 1:1 *Senior electae dominae* | 2 John has one chapter; the printed "II" after the epistle is the epistle number repeated or a slip. L2 |
| 0837A | (I Cor. II) | 1 Cor 1:24 *Christum Dei virtutem et Dei sapientiam* | chapter 1, printed 2. L3 |
| 0837D | (Joan. XIV) | Jo 16:13 *Cum autem venerit ille Spiritus veritatis, docebit vos omnem veritatem* | the verse in Jo 14 is 14:26 (*Paraclitus ... docebit vos omnia*); the words quoted are 16:13. L4 |

Not Scripture and not parsed: 746C (Persius, Sat. III, v. 83: the verse *de nihilo nihil ...* is Sat. III 83-84), 769A (Virgil, Bucol.: the lines are Ecl. V 16-17). 791A `(I Pet. V)` is 1 Pet 5:8, right.

## (o) What the shared-run list shows (read from CENSUS-SHARED.tsv)

Method as in (d). Totals: 402 runs in 48 pairs. In English, `src/english/<idno>` only tells us that a directory exists (not whether the translation is whole or published): the column `other_live_in_english` of the TSV records it, and I did not open any English file.

- **Hugh, *De scripturis et scriptoribus sacris* (11061, PL 175 9A-28)**: 45 runs, 795 words, the longest 95 words (11087 0779D against 11061 0016B: the passage on Ezra gathering the books *collegit, nam antea sparsus erat per singulorum regum historias ...*, the canon and authors of Books III-IV here). Which text borrows from which, or whether both draw on a common source (Isidore, *Etymologiae* VI, shares 76 runs and 1,155 words with this work, including the Eusebian canons and the Fathers), is NOT decided by the run list; the stint must not assert a direction. A directory for 11061 exists in `src/english`.
- **Auctor incertus (Hugh?), *De modo dicendi et meditandi* (11068, PL 176 877)**: 26 runs, 506 words, the longest 63 words (0772C: *Tria sunt genera meditationis. Unum constat in circumspectione morum, aliud in scrutinio mandatorum ...*, Book III Cap. X-XI). Not live in English. A 63-word run is a passage in common, not a quotation of Scripture; direction and common source are not decided here, and the stint must not attribute either way on this evidence.
- **Isidore** *Sententiae* (8218: 40 runs, 624 words, the longest 47) and *Etymologiae* (8178: 76 runs, 1,155 words, longest 40) and *Quaestiones in Vetus Testamentum* (21433: 4 runs, 68 words, longest 29): the Book V biblical-method and Book II-IV parts. Cassiodorus *Expositio Psalterium* 21404: 54 runs, 505 words (psalm quotations). *De artibus et disciplinis* (7919): 7 runs, 81 words, longest 18 (0753A *Abstracta enim quantitas ...*, Boethian definition).
- **Boethius**: *Commentaria in Porphyrium* (7777, 30 runs, 502 words, longest 41, 0749C), *Dialogi in Porphyrium* (7789, 10 runs, 197 words, longest 38, 0743A), *Ars geometriae* (7745, one 14-word run, 0757D), *De arithmetica* (7746, 8 words). Directories exist for 7777, 7789, 7745, 7746 in `src/english`. These are the quoted Boethius passages (749B-D) and the definitions.
- **Eriugena** *De divisione naturae* (9177): 7 runs, 72 words, longest 14 (Mt 11:28 *Venite ad me*); not a borrowing.
- **Specifically named in the brief**: 11082 (*De sacramentis*): 9 runs, 89 words, longest 13; every run is Scripture (Rom 1:20 *Invisibilia enim ipsius a creatura mundi ...*, Jo 16:12-13, Jo 1:17, and the doctrinal formula *Pater a nullo est, Filius a Patre solo est* 9 words at 0832A / 0232C, a Trinity formula, not a quotation of Scripture). 11072 (*De arca Noe morali*): 5 runs, 49 words, longest 14 (Mt 11:28). 11093 (*Miscellanea*, doubtful Hugh): 7 runs, 74 words, longest 14 (the same verse). **11073 (*De arca Noe mystica*) and 11084 (*De vanitate mundi*): no shared run of 8 words.**
- **Book VII (cols 811-838)** shares only Scripture with other Victorine and patristic TEI (Rom 1:20, Ps 91:5 and Ps 103:24, Mt 3:17, Jo 1:1-17, Jo 16:12-13, Is 40:12): the longest is 21 words (Ps 91:5-6 *in factura tua ... Quam magnificata sunt opera tua, Domine*, 0814A, against 11065, 11577, 11527). The one non-Scriptural formula is *Pater a nullo est, Filius a Patre solo est* (0832A, 11082 0232C). **Book VII has no prose in common with Hugh, Richard, Boethius, Isidore, Cassiodorus or Eriugena**: no sign of excerpting.
- **Cap. I prologue**: there is no separate prologue; the work opens at 0740D (title and capitula list), with no appendix or colophon after 838D.

No Richard of St Victor prose and no Hugh prose other than 11061 and 11068 is shared at 8 words or more; the Richard rows (11526-11556) are Scripture verses (Ps 103:24, Mt 3:17, Rom 1:20, Is 7:14, Jo 1:1) and one hexameter (Nescio qua natale solum dulcedine cunctos ducit et immemores non sinit esse sui: Ovid, *Ex Ponto* I.3, 0778A; shared with 11516, the Epistolae Ervisii).

## (p) Book VII (cols 811-838), as the plate heads it

Headed only `LIBER SEPTIMUS.` The plate follows it with the editor's sentence *Hunc in Didascalico non comperi, sed quasi illius appendicem ... Haec sunt capitula:* (811C), then the capitula I-XXVII (printed XXIII and XXIIII in the list), then the chapters; **no title "De tribus diebus"** (Cap. XXVI is titled *De tribus diebus invisibilis lucis*; Cap. XXVII *Quod dicti dies mystici prius in genere humano completi sint, et quomodo*). The TEI's `[CAPITULA]` head and the stray `<pb n="0811"/>` are dropped by patch (RULING in SETUP.md). The 'three days' are the invisible light's three days (835D onward).

