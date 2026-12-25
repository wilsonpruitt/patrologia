# CENSUS: Victorine tier B fourth run (B13 Richard, De statu interioris hominis, 11544), setup 2026-12-25

**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (the chunks as built, with the setup patches), case-folded, no lemmatiser; `[n:]`, `[cn:]` and the other markers stripped. A form hit is an occurrence, not proof of a sense. Script: `translate/victorine-b4/sweep/census.py` (re-runnable). `charissime/carissimus` (address) is NOT counted as *charitas*; `amicus`, `amarus`, `amen` are not *amor*; see the form lists in the script.

Alphabetic words per work: B13 17,098 (total 17,098).

## (a) Negatives per chunk

Counted: *non, nec, neque, nisi, nihil, nunquam/numquam, haud, ne* (the bare word) and the forms of *nullus*. Not counted: *nemo, ullus, nequaquam, nondum, necdum, nonne, neve*, and *non* inside *non solum ... sed etiam* is counted like any other. The reading stint must hold every negative (a dropped or added *non* is the classic slip in this series; the s262 and 1880 copies differ in the marks they print).

| chunk | work | words | non | nec | neque | nisi | nihil | nunquam | haud | ne | nullus-forms | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11544/0000 | B13 | 1238 | 25 | 8 | 2 | 1 | 12 | 0 | 0 | 1 | 2 | 51 |
| 11544/0001 | B13 | 1271 | 6 | 3 | 0 | 6 | 4 | 4 | 0 | 0 | 1 | 24 |
| 11544/0002 | B13 | 1072 | 16 | 7 | 3 | 2 | 2 | 1 | 0 | 0 | 0 | 31 |
| 11544/0003 | B13 | 1252 | 21 | 4 | 0 | 5 | 6 | 7 | 0 | 0 | 1 | 44 |
| 11544/0004 | B13 | 1268 | 26 | 4 | 1 | 3 | 3 | 3 | 0 | 0 | 0 | 40 |
| 11544/0005 | B13 | 959 | 25 | 17 | 0 | 5 | 4 | 1 | 0 | 0 | 6 | 58 |
| 11544/0006 | B13 | 1061 | 8 | 5 | 0 | 2 | 0 | 4 | 0 | 0 | 1 | 20 |
| 11544/0007 | B13 | 890 | 11 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 15 |
| 11544/0008 | B13 | 1072 | 24 | 13 | 2 | 2 | 4 | 4 | 0 | 1 | 1 | 51 |
| 11544/0009 | B13 | 1230 | 10 | 1 | 0 | 7 | 1 | 4 | 0 | 0 | 6 | 29 |
| 11544/0010 | B13 | 917 | 12 | 1 | 4 | 3 | 4 | 1 | 0 | 0 | 6 | 31 |
| 11544/0011 | B13 | 1137 | 9 | 2 | 2 | 3 | 2 | 0 | 0 | 3 | 2 | 23 |
| 11544/0012 | B13 | 1270 | 15 | 3 | 2 | 1 | 2 | 3 | 0 | 3 | 2 | 31 |
| 11544/0013 | B13 | 952 | 16 | 2 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 21 |
| 11544/0014 | B13 | 912 | 9 | 4 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 15 |
| 11544/0015 | B13 | 597 | 10 | 2 | 2 | 1 | 0 | 0 | 0 | 1 | 0 | 16 |

The work: non 243, nec 78, nihil 44, nisi 43, nunquam 32, nullus 29, neque 19, ne 12 (total 500).

## (b) Love words by column (amor/amare; dilectio/diligere and *dilectus*; charitas)

Rendering decided by the coordinator: *amor, amare* = love, *dilectio* = dilection, *charitas* = charity, *diligere* = cherish. Each row gives the column band as the chunk prints it and the counts A (amor/amare family) / D (dilectio, diligere, dilectus family) / C (charitas). Columns with no love word are omitted. *dilectissime/dilecte* as plain address are in D and flagged in the totals note, because the stint must not render them with the doctrinal word.

**B13 (11544)** — A 12, D 19, C 0; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`1115C:1/0/0  1117D:0/1/0  1122A:1/0/0  1122B:1/0/0  1123B:1/0/0  1135C:0/5/0  1135D:2/2/0  1137D:0/1/0  1138A:1/1/0  1139C:0/1/0  1141D:2/0/0  1142A:0/1/0  1143A:0/1/0  1143D:2/0/0  1145A:0/1/0  1148B:1/0/0  1153B:0/1/0  1153D:0/1/0  1157D:0/1/0  1160A:0/1/0  1160B:0/1/0`

Summary: | work | A | D | C |
|---|---|---|---|---|
| B13 11544 | 12 | 19 | 0 |

## (c) Scripture quotations with Migne's locator, collated with the Clementine Vulgate

Method: each `[n: (Book Chap)]` note is taken with the last up to 10 words before it; the best verse of the cited chapter (or the cited verse where Migne gives one) is found by word overlap (folded ae/e, j/i, u/v). `ibid.` takes the previous locator. Score = share of the window's words found in that verse. **A score is a lead, not a verdict**: Migne's Victorines quote from memory and paraphrase, the window may include the introducing words, and the verse the words belong to may be a neighbour. `chapter?` = the best match is in another chapter of the same book (Migne's chapter number may be wrong, or the quotation is from elsewhere); `low` = no verse of the book scores above 0.5. **Read `low` and `weak` as 'a person must look', not as 'wrong': the 10-word window is the words before the note, which very often include Migne's own introducing words (*Sequitur deinde*, *inquit Paulus*) or a quotation that ends earlier, and a paraphrase scores low by construction.** The stint looks at the Vulgate verse for every locator anyway. Psalms are numbered as the Vulgate (as Migne). The reading stint renders the quotation from OUR Latin and records the locator as printed.

| work | col | locator as printed | window before the note | best verse | score | flag |
|---|---|---|---|---|---|---|
| B13 11544 | 1117B | (Isa. V) | tumens non est circumligata nec curata medicamine neque fota oleo | Is 5:27 | 0.40 | chapter? (best Is 1:6 1.00) |
| B13 11544 | 1119B | (Job XXVIII) | agro quia secundum quod dictum est Sapientia trahitur de occulto | Job 28:18 | 0.30 | low |
| B13 11544 | 1119B | (Prov. VIII) | Ego sapientia inquit habito in consilio et eruditis intersum cogitationibus | Pr 8:12 | 0.90 | ok |
| B13 11544 | 1119C | (Psal. XXXIX) | cogaris cum Propheta plangere et dicere Cor meum dereliquit me | Ps 39:13 | 0.50 | weak |
| B13 11544 | 1119C | (Ose. VII) | Dominus per increpationem dicebat Ephraim columba seducta non habens cor | Os 7:11 | 0.60 | weak |
| B13 11544 | 1120D | (Prov. IV) | Omni custodia custodi cor tuum quia ex ipso vita procedit | Pr 4:23 | 0.90 | ok |
| B13 11544 | 1121B | (Sap. XII.) | viscerum hominum et devoratores sanguinis et auctores parentes animarum inauxiliatarum | Sap 12:5 | 0.60 | weak |
| B13 11544 | 1122A | (Eccle. I) | universa in circuitu pergit spiritus et in circulos suos revertitur | Ecl 1:6 | 1.00 | ok |
| B13 11544 | 1123B | (Eccle. I) | dicit Ad locum unde exeunt flumina revertuntur ut iterum fluant | Ecl 1:7 | 0.90 | ok |
| B13 11544 | 1124A | (ibid.) = (Eccle. I) | flumina ait Scriptura intrant in mare et mare non redundat | Ecl 1:7 | 0.80 | ok |
| B13 11544 | 1124C | (Isai. I) | planta pedis usque ad verticem non est in eo sanitas | Is 1:6 | 1.00 | ok |
| B13 11544 | 1124D | (Joan. XV) | ostendere nobis voluit qui dixit Sine me nihil potestis facere | Jo 15:5 | 0.60 | weak |
| B13 11544 | 1125A | (Psal. XXXVII) | mea non est pax ossibus meis a facie peccatorum meorum | Ps 37:4 | 1.00 | ok |
| B13 11544 | 1125D | (Gen. III) | sustinere Donec revertaris inquit in terram de qua sumptus es | Gn 3:19 | 0.80 | ok |
| B13 11544 | 1126B | (Psal. VIII) | campi volucres coeli et pisces maris qui perambulant semitas maris | Ps 8:9 | 0.90 | ok |
| B13 11544 | 1126B | (Deut. XXXII) | immittam in eos cum furore trahentium super terram atque serpentium | Dt 32:24 | 1.00 | ok |
| B13 11544 | 1127B | (Job XVII) | morsu amarissimo Cogitationes meae inquit dissipatae sunt torquentes cor meum | Job 17:11 | 0.70 | ok |
| B13 11544 | 1127B | (Psal. XXI) | me ex ore leonis et a cornibus unicornium humilitatem meam | Ps 21:22 | 1.00 | ok |
| B13 11544 | 1127B | (Psal. VI) | bestiarum saevitia Turbatus est inquit alibi a furore oculus meus | Ps 6:8 | 0.60 | weak |
| B13 11544 | 1127C | (Psal. XXXVII) | bestiis indomitas venabatur ad mortem Rugiebam inquit gemitu cordis mei | Ps 37:9 | 0.40 | low |
| B13 11544 | 1127D | (Psal. LXXXV) | suum sibi regnum restituat cum dicat Da imperium puero tuo | Ps 85:16 | 0.40 | low |
| B13 11544 | 1128B | (Psal. II) | constitutus sum rex ab eo super Sion montem sanctum ejus | Ps 2:6 | 1.00 | ok |
| B13 11544 | 1131C | (Eccle. VII) | scientiam non est justus in terra et qui non peccet | Ecl 7:21 | 0.90 | ok |
| B13 11544 | 1133D | (Prov. III) | est illud Sapientis praeceptum vel documentum Noli inniti prudentiae tuae | Pr 3:5 | 0.20 | low |
| B13 11544 | 1134B | (Isa. V) | lucem tenebras ponentes amarum in dulce et dulce in amarum | Is 5:20 | 1.00 | ok |
| B13 11544 | 1134B | (Psal. LXI) | hominum in stateris ut decipiant ipsi de vanitate in idipsum | Ps 61:10 | 1.00 | ok |
| B13 11544 | 1134B | (Prov. XX) | sapientem dicitur Statera dolosa pondus et pondus utrumque abominabile Deo | Pr 20:10 | 0.50 | weak |
| B13 11544 | 1134B | (Levit. XIX) | Quo contra in lege praecipitur Sit justus modius aequusque sextarius | Lv 19:36 | 0.40 | low |
| B13 11544 | 1134D | (Prov. IV) | justorum quasi lumen procedit et crescit usque ad perfectum diem | Pr 4:18 | 0.80 | ok |
| B13 11544 | 1134D | (Psal. XXXVI) | educet quasi lumen justitiam tuam et judicium tuum tanquam meridiem | Ps 36:6 | 0.90 | ok |
| B13 11544 | 1135A | (Rom. XIV) | judicat inter diem et diem et alius judicat omnem diem | Rom 14:5 | 0.80 | ok |
| B13 11544 | 1136A | (Tob. V.) | potest qui in tenebris sedeo et lumen coeli non video | Tob 5:12 | 0.90 | ok |
| B13 11544 | 1138D | (Job VII) | valeat Visitas eum inquit Job diliculo et subito probas illum | Job 7:18 | 0.60 | weak |
| B13 11544 | 1138D | (Psalm. XI) | semper praesentem habuisset Domino utique minime proclamasset Illumina oculos meos | Ps 11:1 | 0.00 | low |
| B13 11544 | 1139A | (Psal. XLII) | oculos meos et illud Emitte lucem tuam et veritatem tuam | Ps 42:3 | 0.70 | ok |
| B13 11544 | 1140C | (Joan. XV) | quod est ad meritum dicitur Sine me nihil potestis facere | Jo 15:5 | 0.50 | weak |
| B13 11544 | 1140C | (Matth. VII.) | quanto magis Pater vester coelestis dabit spiritum bonum petentibus se | Mt 7:11 | 0.70 | ok |
| B13 11544 | 1140C | (Rom. VII) | est ad reatum legitur Quod enim nolo malum id ago | Rom 7:19 | 0.50 | weak |
| B13 11544 | 1140D | (Isa. I) | inquit pedis usque ad verticem non est in eo sanitas | Is 1:6 | 0.90 | ok |
| B13 11544 | 1145A | (Matth. XX.) | vade An oculus tuus nequam est quia ego bonus sum | Mt 20:15 | 0.90 | ok |
| B13 11544 | 1145C | (Isa. I) | tumens non est circumligata neque curata medicamine neque fota oleo | Is 1:6 | 1.00 | ok |
| B13 11544 | 1149B | (Prov. II) | dicitur Quod laetantur cum malefecerint et exsultant in rebus pessimis | Pr 2:14 | 0.80 | ok |
| B13 11544 | 1152C | (II Cor. VII.) | enim tristitiae malum esse creditur quae testante Apostolo mortem operatur | 2Cor 7:10 | 0.40 | low |
| B13 11544 | 1152C | (Job. V) | approbamus Virum stultum inquit interficit iracundia et parvulum occidit invidia | Job 5:2 | 0.70 | ok |
| B13 11544 | 1153B | (Matth. X) | Domino de virginitate proponitur cum dicitur Qui potest capere capiat | Mt 10:2 | 0.20 | weak |
| B13 11544 | 1153B | (I Cor. VII) | non habeo sed consilium do Bonum est homini sic esse | 1Cor 7:26 | 0.50 | weak |
| B13 11544 | 1153C | (ibid.) = (I Cor. VII) | sic esse et alibi Bonum est homini mulierem non tangere | 1Cor 7:1 | 0.60 | weak |
| B13 11544 | 1153D | (Hebr. XI) | enim diligit Deus corripit flagellat autem omnem filium quem recipit | Hbr 11:16 | 0.30 | chapter? (best Hbr 12:6 0.80) |
| B13 11544 | 1153D | (Rom. IX) | scriptum est Ergo cui vult miseretur et quem vult indurat | Rom 9:18 | 0.70 | ok |
| B13 11544 | 1153D | (Math. XXV) | in ignem aeternum qui praeparatus est diabolo et angelis ejus | - | - | locator not parsed |
| B13 11544 | 1153D | (Levit. XXVI) | audire me addam plagas vestras in septuplum propter peccata vestra | Lv 26:21 | 1.00 | ok |
| B13 11544 | 1154A | (Exod. IV) | duritiae vestrae Comminatio obdurationis est Ecce ego indurabo cor Pharaonis | Ex 4:21 | 0.30 | low |
| B13 11544 | 1154A | (Marc. IX) | est Vermis eorum non morietur et ignis eorum non exstinguetur | Mc 9:43 | 0.70 | ok |
| B13 11544 | 1154D | (Eccle. X.) | medicamenta quia secundum Sapientis sententiam Curatio cessare facit peccata maxima | Ecl 10:4 | 0.50 | weak |
| B13 11544 | 1155A | (Isai. I) | ei si fuerint rubra quasi vermiculus sicut lana alba erunt | Is 1:18 | 0.80 | ok |
| B13 11544 | 1155B | (I Cor. XII) | omnia operatur unus atque idem Spiritus dividens singulis prout vult | 1Cor 12:11 | 0.90 | ok |
| B13 11544 | 1155C | (I Cor. XV) | infirmitate surget in virtute Seminatur corpus animale surget corpus spiritale | 1Cor 15:44 | 0.70 | ok |
| B13 11544 | 1155D | (Psal. XLVI) | caeteris dulcius sapere quod dici solet in Scriptura oleum laetitiae | Ps 46:1 | 0.10 | low |
| B13 11544 | 1155D | (Joan. VIII) | eo quod divinae remissionis miseratione pereat usus peccandi servitusque peccati | Jo 8:26 | 0.10 | low |
| B13 11544 | 1156C | (Ezech. XXXIII) | autem a viis vestris pessimis et quare moriemini domus Israel | Ez 33:11 | 0.90 | ok |
| B13 11544 | 1156C | (Luc. XI) | quanto magis pater vester coelestis dabit spiritum bonum petentibus se | Lc 11:13 | 0.90 | ok |
| B13 11544 | 1156C | (Matth. VIII) | qui petit accipit et qui quaerit invenit et pulsanti aperietur | Mt 8:33 | 0.40 | chapter? (best Mt 7:8 1.00) |
| B13 11544 | 1156D | (Matth. X) | magis erogas tanto amplius abundas Gratis inquit accepistis gratis date | Mt 10:8 | 0.40 | low |
| B13 11544 | 1156D | (Rom. VIII) | passiones hujus temporis ad futuram gloriam quae revelabitur in nobis | Rom 8:18 | 1.00 | ok |
| B13 11544 | 1157A | (II Cor. IV) | supra modum in sublimitate aeternum gloriae pondus operatur in nobis | 2Cor 4:17 | 1.00 | ok |
| B13 11544 | 1157A | (Coloss. I) | vita vestra tunc et vos apparebitis cum ipso in gloria | Col 1:21 | 0.40 | chapter? (best Col 3:4 1.00) |
| B13 11544 | 1157A | (Luc. X) | qui etiam spoliaverunt eum et plagis impositis abierunt semivivo relicto | Lc 10:30 | 0.90 | ok |
| B13 11544 | 1157A | (Luc. VII) | a Domino tandem audire meruit Dimissa sunt ei peccata multa | Lc 7:47 | 0.30 | low |
| B13 11544 | 1157B | (Matth. XVIII.) | te misereri conservi tui sicut et ego tui misertus sum | Mt 18:33 | 1.00 | ok |
| B13 11544 | 1157C | (Luc. XVI) | Quantum inquit debes domino meo Et ille Centum cados olei | Lc 16:6 | 0.50 | weak |
| B13 11544 | 1157C | (I Cor. VI) | instanter admonebat Videte inquit ne in vacuum gratiam Dei recipiatis | 1Cor 6:11 | 0.20 | low |
| B13 11544 | 1157C | (I Cor. XV) | non erubuit cum dixit Gratia Dei sum id quod sum | 1Cor 15:10 | 0.70 | ok |
| B13 11544 | 1157D | (ibid.) = (I Cor. XV) | illis omnibus laborovi Non ego autem sed gratia Dei mecum | 1Cor 15:10 | 0.90 | ok |
| B13 11544 | 1157D | (Matth. XXV) | Domini sui et in laetitia sempiterna recumbunt ad nuptias Agni | Mt 25:18 | 0.40 | low |
| B13 11544 | 1157D | (Psal. XLIV; Hebr. I) | unxit te Deus Deus tuus oleo laetitiae prae consortibus tuis | Ps 44:8 | 1.00 | ok |
| B13 11544 | 1158A | (Hebr. I) | enim melior angelis effectus quanto differentius prae illis nomen haereditavit | Hbr 1:4 | 0.90 | ok |
| B13 11544 | 1158A | (Philipp. II; Hebr. I) | in nomine Jesu omne genu flectatur coelestium terrestrium et infernorum | Phlp 2:10 | 1.00 | ok |
| B13 11544 | 1158A | (Joan. I) | ejus gloriam quasi Unigeniti a Patre plenum gratiae et veritatis | Jo 1:14 | 1.00 | ok |
| B13 11544 | 1158A | (Coloss. II) | assignatam olei speciem in quo habitat omnis plenitudo Divinitatis corporaliter | Col 2:9 | 0.50 | weak |
| B13 11544 | 1158B | (Joan. I) | hujusmodi olei inopia laboramus Omnes enim de ejus plenitudine accepimus | Jo 1:16 | 0.50 | weak |
| B13 11544 | 1158B | (Joan. XVI) | dare Petite inquit et accipietis ut gaudium vestrum sit plenum | Jo 16:24 | 0.80 | ok |
| B13 11544 | 1158D | (Psal. XXXI) | inquit quorum remissae sunt iniquitates et quorum tecta sunt peccata | Ps 31:1 | 0.90 | ok |
| B13 11544 | 1158D | (ibid.) = (Psal. XXXI) | efficit beatum Beatus vir inquit cui non imputavit Dominus peccatum | Ps 31:2 | 0.70 | ok |
| B13 11544 | 1159A | (Psal. CXLV) | confectionem ex oleo gratiae Beatus cujus Deus Jacob adjutor ejus | Ps 145:5 | 0.60 | weak |
| B13 11544 | 1159A | (Psal. XCIII) | quem tu erudieris Domine et de lege tua docueris eum | Ps 93:12 | 1.00 | ok |
| B13 11544 | 1159A | (Jer. XVII) | Beatus vir qui confidit in Domino erit Dominus fiducia ejus | Jr 17:7 | 0.90 | ok |
| B13 11544 | 1159B | (Psal. CXXVII) | manuum tuarum quia manducabis beatus es et bene tibi erit | Ps 127:2 | 1.00 | ok |
| B13 11544 | 1159B | (Matth. V) | habes illud Beati pauperes spiritu quoniam ipsorum est regnum coelorum | Mt 5:3 | 0.80 | ok |
| B13 11544 | 1160A | (ibid.) = (Matth. V) | qui persecutionem patiuntur propter justitiam quoniam ipsorum est regnum coelorum | Mt 5:10 | 1.00 | ok |
| B13 11544 | 1160A | (Jac. I.) | probatus fuerit accipiet coronam vitae quam repromisit Deus diligentibus se | Jac 1:12 | 1.00 | ok |
| B13 11544 | 1160A | (Act. V) | concilii quoniam digni habiti sunt pro nomine Jesu contumeliam pati | Act 5:41 | 1.00 | ok |
| B13 11544 | 1160B | (I Cor. II.) | nec in cor hominis ascendit quae praeparavit Deus diligentibus se | 1Cor 2:9 | 0.80 | ok |
| B13 11544 | 1160B | (Isa. I) | tumens non est circumligata neque curata medicamine neque fota eleo | Is 1:6 | 0.90 | ok |

Totals: chapter? 4, low 14, ok 57, weak 17, unparsed 1 (of 93 notes).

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

Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between the TEI of 11544 (as downloaded; the seven setup patches are letter changes and do not touch a run of this kind) and the TEI of 11535, 11528, 11536, 11540, 11541 and 11082. Overlapping 8-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use, (ii) one work borrowing from or excerpting another, (iii) a real parallel passage that bears on attribution.

Total runs of 8+ words: **24**, in 6 (work, other) pairs. Words in those runs per work:

| work | runs | words in runs | pairs with the other of the two | pairs with other Victorine TEI |
|---|---|---|---|---|
| B13 11544 | 24 | 248 | 0 | 6 |

Pairs, with run count, words and the longest run (13 or more words shown in full only in the TSV):

| this | other | runs | words | longest | col here / col there | opening of longest |
|---|---|---|---|---|---|---|
| B13 11544 | 11535 | 10 | 100 | 16 | 1128A / 1344D | huic Vade et vadit et alii Veni et venit et servo suo Fac hoc et facit |
| B13 11544 | 11528 | 3 | 38 | 13 | 1156D / 0028A | Non sunt condignae passiones hujus temporis ad futuram gloriam quae revelabitur  |
| B13 11544 | 11536 | 6 | 64 | 13 | 1160A / 1084D | gaudentes a conspectu concilii quoniam digni habiti sunt pro nomine Jesu contume |
| B13 11544 | 11541 | 1 | 10 | 10 | 1156C / 1219B | qui petit accipit et qui quaerit invenit et pulsanti aperietur |
| B13 11544 | 11082 | 3 | 27 | 9 | 1153B / 0535B | Diliges Dominum Deum tuum ex toto corde tuo et |
| B13 11544 | 11540 | 1 | 9 | 9 | 1158D / 1178B | quorum remissae sunt iniquitates et quorum tecta sunt peccata |

(Pairs whose longest run is under 8 words are not listed.)

## (e) Isaiah 1:5-6 wherever it is quoted

Vulgate (Clementine, flat file) Is 1:5-6: *Super quo percutiam vos ultra, addentes praevaricationem ? omne caput languidum, et omne cor moerens. A planta pedis usque ad verticem, non est in eo sanitas ; vulnus, et livor, et plaga tumens, non est circumligata, nec curata medicamine, neque fota oleo.*

Method: every occurrence in the chunks of *plaga tumens* / *plagam tumentem*, of *a planta pedis*, and of *caput languid-* with its column, the words of the quotation as printed, and the locator printed after it (if any). Each hit is a quotation, an echo or a gloss; the stint decides which. Hits are listed in text order.

| chunk | col | context as printed (about 22 words each side, markers stripped, locator kept) | locator printed |
|---|---|---|---|
| 0000 | 1117B | …am, lector; non ego docere praesumpsi, sed petenti amico satisfacere volui.  ## TRACTATUS PRIMUS. *De statu interioris hominis post lapsum.*    ## CAPUT PRIMUM.    *Omne caput languidum, et omne cor moerens a planta pedis usque ad verticem non est in eo sanitas. Vulnus et livor, et plaga tumens, non est circumligata nec curata medicamine, neque fota oleo {(Isa. V)}*. Nov… | (Isa. V) |
| 0000 | 1117B | …ltiplicitas, seu magnitudo morborum. Ecce describit tibi modum, et magnitudinem morbi, ut scias quid debeas plangere, quid procurare, unde ipsi supplicare. Omne, inquit, caput languidum, et omne cor moerens, a planta pedis usque ad verticem non est in eo sanitas. Ecce mala innata, audi adhuc et alia: vulnus et livor et plaga tumens. Ecce mala illata; ecce  qualia, ecce q… | - |
| 0000 | 1117D | … enim non videat hoc ad litteram omnino stare non posse? Nunquid aliquando visum, vel auditum est omnium capita languere, vel omnium hominum corda moerere? Omne, inquit, caput languidum, et omne cor moerens, a planta pedis usque ad verticem non est in eo sanitas. Quaedam hic membra hominis exterioris designantur ex nomine, ut cum caput, cor, pedem audimus nominare, ad ea… | - |
| 0002 | 1124C | …se credimus quid de  capite, corde, vel pede sentiamus, videamus nunc quid de hujusmodi interioris hominis membris ex divino documento sentire debeamus: *Omne,* inquit, *caput languidum, et omne cor moerens, a planta pedis usque ad verticem non est in eo sanitas {(Isai. I)}*. Caput languet, cor moeret, pes cum toto corpore dolet, quia a planta pedis usque ad verticem non… | (Isai. I) |
| 0002 | 1125A | …cie peccatorum meorum {(Psal. XXXVII)}*. Quanta attritio, obsecro, ubi nec caro sanitatem, nec ossa possunt habere pacem? Sic et Job percussus est ulcere pessimo, ita ut a planta pedis usque ad verticem non esset in eo sanitas. Quis, quaeso, de corporis sui sanitate glorietur, quando et prophetarum praecipuus de sua infirmitate conqueritur, et vir ille cui non erat simili… | - |
| 0002 | 1125B | …tur a propria  concupiscentia abstractus et illectus. Tentatio est vita hominis super terram. In capite itaque languor, in corde moeror, in toto corpore dolor. Omne enim caput languidum, et omne cor moerens, a planta pedis usque ad verticem non est in eo sanitas. Consideremus itaque, si placet, tria ista quae posuit, languorem, moerorem sanitatisque privationem: languor … | - |
| 0003 | 1125C | …ergo quanta vel qualis hujus capitis infirmitas sit, quam languori comparavit. Cum enim, ut dictum est, languor sit infirmitas perseverans, totumque corpus enervans, cur caput languidum dicit, nisi quia ejus defectus totum opprimit, et usque in finem vitae ad plenum curari non possit? Quam recte languidum dicitur quod per seipsum nunquam ad qualecunque bonum movetur? Qui… | - |
| 0004 | 1130A | …mano multiformis altercatio, et infinita contentio, nisi de languore capitis, et defectu nativae virtutis, et privatione antiquae potestatis? Manet enim usque hodie omne caput languidum, et quamvis arbitrium hominis vere sit liberum, perseverat  tamen infirmum, nec potest curari ad plenum, donec mortale hoc induerit immortalitatem, et corruptibile hoc induerit incorrupti… | - |
| 0004 | 1131C | …n peccet {(Eccle. VII)}*. Integram itaque gratiam recuperare non potest, nec ad primae possibilitatis integritatem post corruptionis suae malum proficere potest, eo quod caput languidum sit, et infirmitas ejus plenam curationem non recipit. … | - |
| 0005 | 1132B | …vel audis liberum arbitrium esse captivum, nihil aliud intellige quam infirmum, et nativae possibilitatis virtute privatum, quod admonere nos voluit qui hoc designat per caput languidum. Alioqui contrariis assertionibus sibi ipsis contradicunt et seipsos convincunt, qui hominis arbitrium et liberum vocant, et captivum affirmant. Sed forte qui captivum dicunt, pro parte h… | - |
| 0005 | 1133B | …ignatur. Et quia, cum assignata infirmitate omnis homo vivit et moritur, congrue sane languori comparatur.  ## CAPUT XXIV. *De ignorantia boni et mali.*    Omne, inquit, caput languidum, et omne cor moerens. Et juste quidem; quandiu caput omne languet, omne etiam cor moeret. Dolor siquidem capitis est sufficiens causa doloris. Si igitur cor habemus, si omnino excordes no… | - |
| 0008 | 1140A | …tis summum, facultas operandi bonum. Bonum hic dico commodum, non meritum. Meritum autem ad sanitatem, non ad infirmitatem pertinet, et de tali vertice dici non deberet. A planta pedis usque ad verticem non est in eo sanitas, nisi forte quis usque exclusivum hic, non inclusivum dicat, et verticem solum a caeterorum membrorum lege excipiat. Sed utinam homo tam haberet veru… | - |
| 0008 | 1141A | …t voluntatem, nec explicat, sed implicat amplius libertatem. Quo enim plura valet, eo et plura sunt unde et rationem reddere debet. Itaque totum occupavit infirmitas, et a planta pedis usque ad verticem non est in eo sanitas. … | - |
| 0009 | 1142B | …t? Si itaque animi affectus in multis est inordinatus, et in nullo penitus ad summam aequitatis mensuram moderatus,  non est quod mirari vel dubitare debeas, cum legas: *A planta pedis usque ad verticem non est in eo sanitas.* Omni hora (imo per singula pene momenta) in nostra aestimatione fallimur, et ruptis aequitatis loris ad nostra desideria effrenamur. Nusquam modus;… | - |
| 0010 | 1146B | …confidit. Vides certe, ut arbitror, hanc infirmitatis humanae corruptelam, quam late grassatur, quae omni affectui usque adeo ad omnia dominatur, ut recte de eo dicatur: A planta pedis usque ad verticem non est in eo sanitas.  ## TRACTATUS SECUNDUS. *Hucusque de triplici vitio, nunc de triplici peccato.*    ## CAPUT PRIMUM.    Videamus autem nunc ea quae sequuntur: *Vulnu… | - |
| 0010 | 1145C | …rcumligata, neque curata medicamine, neque fota oleo {(Isa. I)}*. Triplex malum jam superius descripsit; ecce jam alia tria iterum adjungit, vulnus videlicet, livorem et plagam tumentem. Tria illa quae superius posuit quasi ab intus generantur: nam tria illa quae modo adjunguntur, quasi a foris infliguntur. Languor capitis, moeror cordis, dolor infirmi corporis, quasi ab… | - |
| 0010 | 1147A | …o loco ponuntur  ad utrorumque remedia. Per languorem itaque capitis, per moerorem cordis, per infirmitatem corporis, intelligamus triplex vitium; per vulnus, livorem et plagam tumentem, triplex peccatum; per ligamentum, medicamentum et oleum, triplex remedium. … | - |
| 0011 | 1149A | …livor, et plaga tumens. Per vulnus itaque intelligimus illud peccatum quod committitur per solam infirmitatem; per livorem, illud quod contrahitur per solum errorem; per plagam tumentem, illud quod consummatur per iniquitatem. Si enim per vulnus illam contritionem intelligimus, quae quidem exterius aperitur, intrinsecus autem in tumorem minime vertitur, vide quam recte p… | - |
| 0011 | 1149C | … et eam quietam esse non sinit, sicque ad livoris similitudinem trepidam conscientiam et per sollicitudinem excoquit, et in formidinis nigredinem vertit. Recte autem per plagam tumentem peccatum malitiae exprimitur, quod sine Dei contemptu minime committitur. Peccatum enim quod  facile vitare possumus, quod et peccatum esse indubitanter agnoscimus, quomodo, quaeso, sine … | - |
| 0012 | 1150A | …# CAPUT V. *De peccato triplici, actionis, cogitationis, consuetudinis.*    Vel possumus per vulnus intelligere mortuum extra domum, per livorem mortuum intra domum, per plagam tumentem mortuum jam putrescentem intra tumulum: per vulnus peccatum actionis, per livorem autem intelligimus peccatum cogitationis, per plagam tumentem peccatum consuetudinis.  Et notandum quia, … | - |
| 0012 | 1151A | … tumore, sed et nihilominus sine omni curatione possumus intelligere peccatum quod accusamus, nec tamen deserimus per livorem, peccatum quod per hypocrisim tegimus.  Per plagam tumentem, peccatum quod per contumaciam defendimus. Tribus itaque modis peccati contritio aperitur, tribus modis obducitur, tribus modis inflatur. Aperitur, in modum vulneris; obducitur, in modum … | - |
| 0012 | 1151B | … aliter occultatur proximis. Nobis absconditur per errorem; Deo, per taciturnitatem; proximo per simulationem. Similiter peccati macula tribus modis intumescit, et se in plagae tumentis morem inflatione distendit. In semetipso putrescit per malitiam, coram proximo per impudentiam, contra Deum intumescit per contumaciam. Homo enim prius per malitiam destruit seipsum, per … | - |
| 0012 | 1152B | …identer exterius appareat, quamvis sub dissimulationis pelle, ut dictum est, latens per verbum non erumpat. Ira vero ad illatam injuriam indignatione intumescens, et pro plagae tumentis more per minas et contumelias foras erumpens, dum pudore aut timore saepe magna ex parte coerceatur, latius interius per votum, quam exterius per verbum in ultionis malum grassatur. Perpe… | - |
| 0012 | 1152B | …r votum, quam exterius per verbum in ultionis malum grassatur. Perpendis sane, ut arbitror, quanta similitudo tristitiae cum vulnere invidiae, cum livore iracundiae, cum plaga tumente. Quanta vero, quamve timenda sint haec mala docemur ex ipsa divina Scriptura. Quale enim tristitiae malum esse creditur, quae, testante Apostolo, mortem operatur?  {(II Cor. VII.)} Quid au… | (II Cor. VII.) |
| 0012 | 1152D | …riplex remedium,  in ligamentis, curamentis et fomentis. Et forte cui videbitur singula singulis debere aptari, et ligamenta ad vulnus, curationes ad livorem, fomenta ad plagam tumentem debere referri. Sed ne hanc verborum distinctionem sequamur ipsius litterae ratione prohibemur. Cum enim circumligata (non circumligatum) ponitur, non hoc ad vulnus singulariter debere re… | - |
| 0015 | 1158B | …bus, et praedictorum recapitulatio.*  Habemus ergo tres olei species, omnes utique tam necessarias quam utiles. Primam, contra triplicem contritionem, vulneris, livoris, plagae tumentis.  Secundam autem, contra triplicem dolorem, languidi capitis, moesti cordis, aegroti corporis. Tertiam vero contra triplicem fatigationem (etiam sani corporis) videlicet laboris, egestati… | - |

Hits: 26 (hits closer than 260 characters to the previous one are merged).

**Wording of the two clauses wherever they are quoted in full, as printed** (the Vulgate has: *omne caput languidum, et omne cor moerens. A planta pedis usque ad verticem, non est in eo sanitas ; vulnus, et livor, et plaga tumens, non est circumligata, nec curata medicamine, neque fota oleo*):

| chunk | col | printed |
|---|---|---|
| 0000 | 1117B | Omne caput languidum, et omne cor moerens a planta pedis usque ad verticem non est in eo sanitas. |
| 0000 | 1117B | Vulnus et livor, et plaga tumens, non est circumligata nec curata medicamine, neque fota oleo |
| 0000 | 1117B | Omne, inquit, caput languidum, et omne cor moerens, a planta pedis usque ad verticem non est in eo sanitas. |
| 0000 | 1117B | vulnus et livor et plaga tumens. |
| 0000 | 1117D | Omne, inquit, caput languidum, et omne cor moerens, a planta pedis usque ad verticem non est in eo sanitas. |
| 0002 | 1125B | Omne enim caput languidum, et omne cor moerens, a planta pedis usque ad verticem non est in eo sanitas. |
| 0004 | 1130A | omne caput languidum, et quamvis arbitrium hominis vere sit liberum, perseverat  tamen infirmum, nec potest curari ad plenum, donec mortale hoc induerit immortalitatem, et corruptibile hoc induerit incorruptionem. |
| 0005 | 1133B | Omne, inquit, caput languidum, et omne cor moerens. |
| 0010 | 1145C | Vulnus, et livor, et plaga tumens, non est circumligata, neque curata medicamine, neque fota oleo |
| 0010 | 1146C | Vulnus, et livor, et plaga tumens non est circumligata, neque curata medicamine, neque fota oleo |
| 0012 | 1151D | Vulnus, et livor, et plaga tumens non est circumligata, neque curata medicamine, neque fota oleo |
| 0012 | 1151D | vulnus, et livor, et plaga tumens. |
| 0015 | 1160B | Vulnus, et livor, et plaga tumens non est circumligata, neque curata medicamine, neque fota eleo |

## (f) Argument-carrying terms by column

Mechanical stem counts over the chunks (head lines included), case-folded with ae/oe spelled out as the chunks have them; `col:n` where *col* is the column band in effect; a bare number is the total. The stems are broader than the lemma in places and the stint reads each in context: the stem is shown in the first column. *liberum arbitrium* is counted as *arbitri-* after a *liber-* form (within three words).

| term (stem) | total | by column |
|---|---|---|
| impotentia (`^impoten`) | 6 | 1116D:1  1145D:1  1147D:1  1148A:1  1148D:2 |
| infirmitas (`^infirm`) | 72 | 1116D:1  1117C:1  1118D:1  1119C:1  1119D:3  1125A:3  1125B:3  1125C:3  1125D:3  1126A:1  1130B:1  1131C:1  1132B:7  1133A:2  1139C:1  1139D:1  1140A:2  1140D:1  1141A:2  1141B:4  1141D:2  1146A:1  1146B:1  1145C:2  1145D:1  1147A:1  1147B:2  1147D:1  1148A:2  1148B:1  1148C:2  1149A:2  1149B:1  1149D:2  1152A:1  1155C:1  1156A:2  1156B:1  1158D:1  1159B:1  1160A:1  1160B:1 |
| ignorantia (`^ignoran`) | 15 | 1116D:1  1133A:1  1135D:1  1145D:2  1148A:1  1148B:1  1148C:3  1148D:2  1149B:2  1149D:1 |
| error (`^err(or|ore|ori|orem|ores|orum|oribus)$`) | 10 | 1116D:1  1134A:1  1134B:1  1142D:1  1147C:1  1148A:1  1148B:1  1149A:1  1149C:1  1151B:1 |
| concupiscentia (`^concupisc`) | 24 | 1116D:1  1117D:1  1118C:1  1119B:1  1121D:2  1122A:1  1123A:1  1123C:1  1124B:1  1124C:1  1125B:1  1128C:2  1139D:2  1140A:2  1144C:1  1145D:2  1148A:1  1148B:1  1154A:1 |
| malitia (`^malitia`) | 12 | 1124B:1  1148B:1  1148C:3  1148D:1  1149B:1  1149C:1  1149D:1  1151B:2  1155A:1 |
| consilium (`^consili`) | 54 | 1118B:2  1118C:2  1119A:2  1119B:3  1119C:3  1119D:2  1120C:1  1120D:4  1121A:1  1121C:2  1124C:2  1124D:3  1133B:2  1133C:1  1133D:2  1136C:5  1136D:1  1137A:2  1137B:3  1137D:1  1138A:2  1139D:1  1143C:1  1143D:1  1144A:1  1144C:2  1144D:1  1153B:1 |
| voluntas (`^volunta[st]|^voluntar`) | 38 | 1115C:1  1115D:1  1116D:1  1118C:1  1120A:1  1120B:1  1120D:1  1126D:2  1127A:1  1132D:7  1133A:2  1140B:1  1140C:3  1141A:2  1141D:1  1142C:1  1143C:1  1143D:1  1144A:1  1144B:3  1145D:1  1148D:1  1149D:1  1153A:1  1153B:1 |
| affectus (`^affect`) | 49 | 1120A:1  1121C:1  1121D:3  1122A:1  1122B:2  1122C:2  1123A:2  1124B:1  1126D:1  1127A:1  1128B:1  1128D:2  1135B:1  1135C:1  1137D:2  1141A:1  1141C:1  1141D:3  1142A:5  1142B:1  1142D:1  1143B:1  1144C:1  1144D:3  1146A:2  1146B:1  1147C:4  1147D:2  1153C:1 |
| intentio (`^intenti[o]`) | 11 | 1120D:5  1121A:3  1121B:1  1121C:2 |
| languor (`^langu`) | 41 | 1117B:2  1117C:1  1117D:2  1124C:4  1124D:1  1125B:4  1125C:5  1127D:1  1130A:2  1130B:1  1131C:1  1132A:1  1132B:1  1133A:1  1133B:2  1139C:1  1145C:2  1145D:1  1147A:1  1147D:1  1156A:2  1156C:2  1158C:1  1159B:1 |
| dolor (`^dolor|^dolore$|^dolent|^dolet$|^doles$|^doleat|^doleas`) | 42 | 1122B:1  1124A:1  1124C:2  1124D:2  1125A:3  1125B:2  1133B:6  1133C:1  1136B:3  1136C:1  1141D:1  1145C:1  1154D:1  1156A:5  1156B:5  1156C:2  1156D:1  1157A:1  1158C:1  1158D:1  1160A:1 |
| moeror (`^moer`) | 47 | 1117B:2  1117C:1  1117D:2  1124C:3  1124D:2  1125B:4  1133B:2  1133C:2  1133D:2  1135D:2  1136A:4  1136B:1  1136D:1  1137A:1  1137B:2  1139A:1  1139B:1  1139C:7  1139D:1  1145C:1  1145D:2  1147A:1  1148A:1  1159B:1 |
| vulnus (`^vuln`) | 52 | 1117B:2  1117C:1  1145C:3  1146C:4  1146D:3  1147A:2  1149A:3  1149D:1  1150A:4  1150B:3  1150C:1  1150D:2  1151A:3  1152A:1  1152B:1  1151D:2  1152D:2  1153C:1  1154C:1  1154D:1  1155C:1  1156A:2  1156B:1  1157A:2  1158B:1  1158C:2  1158D:1  1160B:1 |
| livor (`^livor|^livid`) | 35 | 1117B:2  1117C:1  1145C:3  1146C:1  1146D:1  1147A:1  1149A:2  1149B:1  1149C:1  1149D:1  1150A:2  1150B:4  1150C:1  1150D:2  1151A:2  1152A:1  1152B:2  1151D:2  1152D:2  1154C:1  1158B:1  1160B:1 |
| plaga (`^plag(a|ae|am|as|is|arum)$`) | 36 | 1117B:2  1117C:1  1145C:3  1146C:4  1146D:1  1147A:1  1149A:2  1149C:1  1149D:1  1150A:3  1150B:2  1150D:1  1151A:2  1151B:1  1152B:2  1151D:2  1152D:2  1153D:1  1154C:1  1157A:1  1158B:1  1160B:1 |
| sanitas (`^sanit`) | 34 | 1117B:2  1117D:1  1124C:2  1125A:5  1125B:4  1139D:1  1140A:2  1140D:2  1141A:3  1141B:2  1141C:1  1142B:2  1146A:1  1146B:1  1153C:1  1154B:1  1154C:2  1155B:1 |
| oleum (`^ole(um|i|o|a)$|^olei$`) | 52 | 1117B:1  1117C:1  1145C:1  1146C:1  1147A:1  1151D:1  1154D:2  1155A:1  1155B:1  1155C:2  1155D:3  1156B:4  1157A:2  1157B:1  1157C:6  1157D:5  1158A:2  1158B:3  1158C:3  1158D:4  1159A:2  1159B:1  1160A:2  1160B:2 |
| medicamen (`^medicam`) | 10 | 1117B:1  1117C:1  1145C:1  1146C:1  1147A:1  1151D:1  1154C:3  1160B:1 |
| circumligare (`^circumlig`) | 10 | 1117B:1  1117C:1  1145C:1  1146C:1  1151D:1  1152D:3  1154C:1  1160B:1 |
| fovere (`^(fov(e|ent|ea|er|it)|fot[auio]|foment)`) | 14 | 1117B:1  1117C:1  1145C:1  1146C:1  1151D:1  1152D:4  1154D:1  1155C:1  1158C:1  1160B:2 |
| institutio (`^institut`) | 3 | 1116D:1  1130A:1  1152D:1 |
| comminatio (`^commina`) | 9 | 1116D:1  1153C:1  1153D:5  1154A:2 |
| promissio (`^promiss`) | 21 | 1115D:1  1116D:1  1134B:1  1142C:1  1152D:1  1154D:4  1155A:3  1155B:1  1155C:1  1156A:2  1156B:3  1157A:1  1158B:1 |
| liberum arbitrium (`liber* ... arbitri*`) | 29 | 1118B:3  1118C:2  1118D:3  1119A:1  1119D:2  1120A:1  1120B:2  1124C:2  1125B:1  1126A:1  1126B:1  1127D:2  1128B:1  1132B:1  1139B:1  1139C:1  1139D:2  1140B:1  1145C:1 |

