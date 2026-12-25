# CENSUS: Victorine tier B (B1-B9), setup 2026-12-24

**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (the chunks as built, with the setup patches), case-folded, no lemmatiser; `[n:]`, `[cn:]` and the other markers stripped. A form hit is an occurrence, not proof of a sense. Script: `translate/victorine-b1/sweep/census.py` (re-runnable). `charissime/carissimus` (address) is NOT counted as *charitas*; `amicus`, `amarus`, `amen` are not *amor*; see the form lists in the script.

Alphabetic words per work: B1 1,007 · B2 1,525 · B3 2,419 · B4 2,623 · B5 3,449 · B6 5,420 · B7 6,879 · B8 7,002 · B9 8,053 (total 38,377; RUN.md estimates 38,297).

## (a) Negatives per chunk

Counted: *non, nec, neque, nisi, nihil, nunquam/numquam, haud, ne* (the bare word) and the forms of *nullus*. Not counted: *nemo, ullus, nequaquam, nondum, necdum, nonne, neve*, and *non* inside *non solum ... sed etiam* is counted like any other. The reading stint must hold every negative (a dropped or added *non* is the classic slip in this series; the s262 and 1880 copies differ in the marks they print).

| chunk | work | words | non | nec | neque | nisi | nihil | nunquam | haud | ne | nullus-forms | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11533/0000 | B1 | 1007 | 24 | 5 | 0 | 1 | 2 | 2 | 0 | 0 | 3 | 37 |
| 11074/0000 | B2 | 1525 | 29 | 10 | 2 | 3 | 1 | 1 | 0 | 2 | 1 | 49 |
| 11071/0000 | B3 | 675 | 10 | 2 | 0 | 0 | 0 | 1 | 0 | 6 | 2 | 21 |
| 11071/0001 | B3 | 1744 | 21 | 1 | 1 | 9 | 6 | 0 | 0 | 1 | 0 | 39 |
| 11077/0000 | B4 | 136 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 3 |
| 11077/0001 | B4 | 2487 | 42 | 20 | 11 | 3 | 1 | 2 | 0 | 4 | 5 | 88 |
| 11060/0000 | B5 | 958 | 11 | 2 | 1 | 3 | 1 | 0 | 0 | 1 | 1 | 20 |
| 11060/0001 | B5 | 1187 | 12 | 3 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 19 |
| 11060/0002 | B5 | 1304 | 57 | 3 | 0 | 5 | 0 | 0 | 0 | 3 | 1 | 69 |
| 11538/0000 | B6 | 1252 | 58 | 4 | 2 | 1 | 0 | 1 | 0 | 8 | 0 | 74 |
| 11538/0001 | B6 | 1196 | 30 | 4 | 0 | 5 | 1 | 3 | 0 | 0 | 8 | 51 |
| 11538/0002 | B6 | 1338 | 30 | 3 | 1 | 1 | 2 | 0 | 0 | 3 | 11 | 51 |
| 11538/0003 | B6 | 1082 | 24 | 7 | 2 | 4 | 1 | 0 | 0 | 3 | 3 | 44 |
| 11538/0004 | B6 | 552 | 10 | 5 | 1 | 3 | 1 | 0 | 0 | 0 | 2 | 22 |
| 11540/0000 | B7 | 793 | 8 | 2 | 0 | 2 | 0 | 1 | 0 | 1 | 1 | 15 |
| 11540/0001 | B7 | 1038 | 12 | 2 | 0 | 4 | 0 | 0 | 0 | 0 | 1 | 19 |
| 11540/0002 | B7 | 1083 | 14 | 4 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 21 |
| 11540/0003 | B7 | 1166 | 19 | 2 | 0 | 6 | 0 | 0 | 0 | 0 | 1 | 28 |
| 11540/0004 | B7 | 1100 | 8 | 3 | 0 | 7 | 0 | 2 | 0 | 0 | 1 | 21 |
| 11540/0005 | B7 | 1078 | 19 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 3 | 27 |
| 11540/0006 | B7 | 621 | 8 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 14 |
| 11541/0000 | B8 | 1361 | 29 | 5 | 0 | 5 | 4 | 0 | 0 | 0 | 1 | 44 |
| 11541/0001 | B8 | 960 | 21 | 13 | 1 | 3 | 2 | 0 | 0 | 0 | 2 | 42 |
| 11541/0002 | B8 | 1051 | 23 | 4 | 0 | 3 | 4 | 3 | 0 | 0 | 1 | 38 |
| 11541/0003 | B8 | 925 | 6 | 1 | 0 | 4 | 0 | 4 | 0 | 0 | 0 | 15 |
| 11541/0004 | B8 | 1311 | 20 | 7 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 28 |
| 11541/0005 | B8 | 1394 | 14 | 1 | 13 | 2 | 2 | 0 | 0 | 0 | 0 | 32 |
| 11090/0000 | B9 | 129 | 2 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 5 |
| 11090/0001 | B9 | 1546 | 47 | 14 | 2 | 3 | 5 | 2 | 0 | 3 | 1 | 77 |
| 11090/0002 | B9 | 1500 | 34 | 18 | 0 | 2 | 5 | 0 | 0 | 3 | 0 | 62 |
| 11090/0003 | B9 | 1503 | 35 | 8 | 0 | 8 | 10 | 1 | 0 | 9 | 0 | 71 |
| 11090/0004 | B9 | 1297 | 14 | 3 | 0 | 3 | 3 | 2 | 0 | 4 | 6 | 35 |
| 11090/0005 | B9 | 773 | 10 | 2 | 1 | 2 | 2 | 0 | 0 | 2 | 1 | 20 |
| 11090/0006 | B9 | 1305 | 22 | 3 | 1 | 1 | 4 | 3 | 0 | 4 | 1 | 39 |

All nine: non 724, nec 167, nisi 102, nihil 62, nullus 59, ne 59, neque 39, nunquam 28 (total 1240).

## (b) Love words by column (amor/amare; dilectio/diligere and *dilectus*; charitas)

Rendering decided by the coordinator: *amor, amare* = love, *dilectio* = dilection, *charitas* = charity, *diligere* = cherish. Each row gives the column band as the chunk prints it and the counts A (amor/amare family) / D (dilectio, diligere, dilectus family) / C (charitas). Columns with no love word are omitted. *dilectissime/dilecte* as plain address are in D and flagged in the totals note, because the stint must not render them with the doctrinal word.

**B1 (11533)** — A 3, D 1, C 0; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`1194D:3/1/0`

**B2 (11074)** — A 2, D 6, C 0; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`0993D:1/0/0  0994D:0/5/0  0995B:1/0/0  0996C:0/1/0`

**B3 (11071)** — A 12, D 1, C 2; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`None:2/0/0  0987B:1/0/0  0987C:3/0/0  0988B:1/0/0  0989A:0/1/2  0989C:2/0/0  0992C:1/0/0  0993A:2/0/0`

**B4 (11077)** — A 11, D 33, C 80; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`None:0/0/3  0970D:0/2/0  0971A:0/9/2  0971B:0/0/7  0971C:0/3/2  0971D:1/2/0  0972A:2/0/1  0972B:1/0/2  0972C:0/0/2  0972D:0/4/0  0973A:0/5/0  0973B:1/0/0  0973C:1/1/5  0973D:1/0/12  0974A:0/1/4  0974B:0/0/2  0974C:0/0/1  0974D:0/0/1  0975A:0/0/2  0975B:0/0/10  0975C:0/1/5  0975D:0/2/5  0976A:1/1/6  0976B:3/0/2  0976C:0/2/6`

**B5 (11060)** — A 8, D 7, C 2; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`0406C:1/2/0  0406D:3/2/0  0407A:1/2/1  0407B:0/0/1  0409B:1/0/0  0410B:1/0/0  0411D:1/1/0`

**B6 (11538)** — A 112, D 33, C 42; of D, 2 are *dilectus/dilectissime* forms (partly address/"beloved").  
`None:9/1/2  1195A:4/1/2  1195B:0/1/1  1195C:5/3/1  1196A:1/0/1  1196B:0/2/1  1196C:6/0/2  1197A:0/1/2  1197B:1/0/0  1197C:1/0/1  1197D:1/0/1  1198B:2/0/0  1198C:0/0/1  1198D:1/0/1  1199A:4/0/0  1199B:1/0/1  1199C:2/0/0  1199D:2/2/0  1200A:12/0/1  1200B:3/1/1  1200C:0/3/1  1200D:1/0/1  1201A:2/1/1  1201B:0/2/1  1201C:2/1/0  1201D:3/2/0  1202A:4/1/0  1202B:2/0/4  1202C:6/0/0  1202D:4/2/0  1203A:2/0/0  1203B:5/0/0  1203C:3/0/0  1203D:5/0/0  1204A:1/0/0  1204B:4/0/1  1204C:1/0/2  1205A:1/1/3  1205B:0/1/2  1205C:2/2/4  1205D:5/0/0  1206A:1/0/1  1206C:0/1/0  1206D:0/4/0  1207A:1/0/0  1208A:1/0/0  1208B:1/0/2`

**B7 (11540)** — A 1, D 1, C 18; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`1169A:1/0/0  1171C:0/0/4  1171D:0/0/4  1172A:0/0/4  1172B:0/0/2  1172C:0/0/1  1172D:0/0/1  1177B:0/0/1  1178A:0/0/1  1178B:0/1/0`

**B8 (11541)** — A 45, D 65, C 50; of D, 3 are *dilectus/dilectissime* forms (partly address/"beloved").  
`None:0/8/1  1207C:0/4/6  1207D:2/2/2  1208C:0/0/10  1208D:0/1/4  1209A:1/0/5  1209B:1/0/3  1209C:1/0/0  1210B:0/0/1  1210D:1/0/0  1211A:2/2/1  1211B:0/1/0  1211C:2/1/0  1212A:1/0/0  1212B:2/0/1  1213B:3/2/0  1213C:1/2/0  1213D:3/1/0  1214A:2/1/2  1214B:3/0/0  1214C:1/0/0  1214D:2/1/0  1215A:2/3/1  1215B:3/1/2  1215C:0/8/0  1215D:0/4/0  1216A:0/1/0  1216B:0/9/1  1216C:0/2/0  1216D:0/4/0  1217A:0/1/0  1218B:2/0/0  1218D:0/1/0  1219A:0/1/0  1219B:1/0/0  1219D:1/0/0  1220A:1/0/0  1220D:1/0/0  1221A:1/0/0  1221B:1/0/0  1221C:0/1/0  1221D:1/1/0  1222A:1/0/0  1222C:0/0/4  1222D:0/2/0  1223A:0/0/1  1223B:0/0/1  1223C:0/0/2  1223D:0/0/1  1224A:2/0/0  1224B:0/0/1`

**B9 (11090)** — A 89, D 137, C 16; of D, 3 are *dilectus/dilectissime* forms (partly address/"beloved").  
`0951:1/2/1  0951C:0/4/0  0953A:8/1/0  0953B:5/1/0  0953C:7/2/0  0953D:1/2/0  0954A:4/4/0  0954B:6/0/0  0954C:0/3/0  0954D:2/2/0  0955A:0/2/0  0955C:4/6/0  0955D:1/4/1  0956A:0/1/0  None:4/8/2  0956B:5/4/0  0956C:2/6/0  0956D:4/1/0  0957A:0/1/0  0957B:1/3/0  0957C:2/0/0  0957D:2/0/0  0958A:1/0/0  0958B:1/0/0  0958C:1/0/0  0958D:3/2/2  0959A:3/8/0  0959B:2/2/0  0959C:0/1/0  0959D:1/4/0  0960A:1/8/0  0960B:1/0/0  0960C:0/1/0  0960D:0/1/0  0961A:0/9/0  0961B:0/3/0  0961C:0/3/0  0961D:1/0/0  0962B:1/0/0  0962C:0/5/3  0962D:2/0/0  0963A:2/3/1  0963B:0/2/0  0963C:1/0/0  0963D:2/0/1  0965B:1/1/0  0965C:0/3/0  0965D:1/0/1  0966A:0/1/0  0966B:0/1/0  0966D:0/2/0  0967B:0/1/3  0967C:1/0/1  0967D:0/2/0  0968B:3/0/0  0969A:0/2/0  0969B:0/1/0  0969C:0/7/0  0969D:0/3/0  0970A:0/1/0  0970B:1/2/0  0970C:0/1/0`

Summary: | work | A | D | C |
|---|---|---|---|---|
| B1 11533 | 3 | 1 | 0 |
| B2 11074 | 2 | 6 | 0 |
| B3 11071 | 12 | 1 | 2 |
| B4 11077 | 11 | 33 | 80 |
| B5 11060 | 8 | 7 | 2 |
| B6 11538 | 112 | 33 | 42 |
| B7 11540 | 1 | 1 | 18 |
| B8 11541 | 45 | 65 | 50 |
| B9 11090 | 89 | 137 | 16 |

## (c) Scripture quotations with Migne's locator, collated with the Clementine Vulgate

Method: each `[n: (Book Chap)]` note is taken with the last up to 10 words before it; the best verse of the cited chapter (or the cited verse where Migne gives one) is found by word overlap (folded ae/e, j/i, u/v). `ibid.` takes the previous locator. Score = share of the window's words found in that verse. **A score is a lead, not a verdict**: Migne's Victorines quote from memory and paraphrase, the window may include the introducing words, and the verse the words belong to may be a neighbour. `chapter?` = the best match is in another chapter of the same book (Migne's chapter number may be wrong, or the quotation is from elsewhere); `low` = no verse of the book scores above 0.5. **Read `low` and `weak` as 'a person must look', not as 'wrong': the 10-word window is the words before the note, which very often include Migne's own introducing words (*Sequitur deinde*, *inquit Paulus*) or a quotation that ends earlier, and a paraphrase scores low by construction.** The stint looks at the Vulgate verse for every locator anyway. Psalms are numbered as the Vulgate (as Migne). The reading stint renders the quotation from OUR Latin and records the locator as printed.

| work | col | locator as printed | window before the note | best verse | score | flag |
|---|---|---|---|---|---|---|
| B1 11533 | 1191D | (Job. XXI) | in bono dies suos et in puncto ad inferna descendunt | Job 21:13 | 0.90 | ok |
| B1 11533 | 1194A | (Eccle. III) | erit in oblivionem nam pro peccato matris restituetur tibi bonum | Ecl 3:17 | 0.20 | low |
| B1 11533 | 1194A | (Eccle. I) | sunt erit recordatio apud eos qui futuri sunt in novissimo | Ecl 1:11 | 1.00 | ok |
| B2 11074 | 0993C | (Psal. XXXVI) | oporteat Exemplum scriptum est Declina a malo et fac bonum | Ps 36:27 | 0.60 | weak |
| B2 11074 | 0994D | (II Reg. XIII) | quod debuit sed quia male dilexit non erat quomodo debuit | 2Rg 13:21 | 0.20 | low |
| B3 11071 | 0987B | (Cant. IV) | montem Myrrhae et ad colles Libani et loquar sponsae meae | Ct 4:6 | 0.50 | weak |
| B3 11071 | 0989C | (ibid.) = (Cant. IV) | tractus in haec verba prorupit Tota speciosa es proxima mea | Ct 4:7 | 0.40 | low |
| B3 11071 | 0989D | (ibid.) = (Cant. IV) | speciosa es proxima mea et macula non est in te | Ct 4:7 | 0.80 | ok |
| B3 11071 | 0990A | (ibid.) = (Cant. IV) | traheret Veni ad Libanum veni ad Libanum venies veni coronaberis | Ct 4:8 | 0.40 | low |
| B3 11071 | 0990B | (ibid.) = (Cant. IV) | invenies me Venies et transibis ad montem Seir vel Savir | Ct 4:6 | 0.30 | low |
| B3 11071 | 0992B | (Cant. IV) | Hermon quam patientiam sanctorum accipimus Sequitur deinde A cubilibus leonum | Ct 4:8 | 0.30 | low |
| B3 11071 | 0992C | (Prov. V) | amara quasi absynthium et lingua ejus acuta quasi gladius biceps | Pr 5:4 | 0.70 | ok |
| B3 11071 | 0992C | (Prov. IX) | quod gigantes ibi sunt et in profundis inferni convivae ejus | Pr 9:18 | 0.90 | ok |
| B3 11071 | 0992C | (Job XL) | ait Sub umbra dormit in secreto calami in locis humentibus | Job 40:16 | 0.90 | ok |
| B3 11071 | 0992D | (Cant. IV) | aperte saeviens invitos trahet ad tormenta Sequitur A montibus leopardorum | Ct 4:6 | 0.10 | low |
| B4 11077 | 0969D | (Psal. XXXIII.) | Christi Petro H gustare et videre quoniam suavis est Dominus | Ps 33:9 | 0.50 | weak |
| B4 11077 | 0971B | (Gen. IV) | nobis aut verbo aut facto commendavit Charitas Abel martyrem fecit | Gn 4:2 | 0.10 | low |
| B4 11077 | 0971B | (Gen. XII) | Charitas Abel martyrem fecit charitas Abraham de terra sua eduxit | Gn 12:1 | 0.20 | low |
| B4 11077 | 0971C | (Rom. VIII) | a charitate Dei quae est in Christo Jesu Domino nostro | Rom 8:39 | 0.90 | ok |
| B4 11077 | 0971C | (Cant. VIII) | quia fortis est ut mors dilectio dura sicut infernus aemulatio | Ct 8:6 | 1.00 | ok |
| B4 11077 | 0972A | (Psal. CXXXVIII) | blandis non congratulari laetis Domine imperfectum meum viderunt oculi tui | Ps 138:16 | 0.50 | weak |
| B4 11077 | 0973B | (Psal. CXVIII.) | currere Sicut ille faciebat qui dixit Viam mandatorum tuorum cucurri | Ps 118:32 | 0.40 | low |
| B4 11077 | 0973B | (ibid.) = (Psal. CXVIII.) | alibi Beati immaculati in via qui ambulant in lege Domini | Ps 118:1 | 0.90 | ok |
| B4 11077 | 0973C | (Joan. XIV) | eligis Si quis inquit Dominus diligit me sermones meos servabit | Jo 14:23 | 0.50 | weak |
| B4 11077 | 0973C | (Joan. XVII) | de ipso autem sermone alibi dicitur Sermo tuus veritas est | Jo 17:17 | 0.40 | low |
| B4 11077 | 0973C | (Psal. CXVIII) | Psalmista Viam inquit veritatis elegi judicia tua non sum oblitus | Ps 118:30 | 0.80 | ok |
| B4 11077 | 0973D | (ibid.) = (Psal. CXVIII) | quo dicit Viam mandatorum tuorum cucurri cum dilatasti cor meum | Ps 118:32 | 0.80 | ok |
| B4 11077 | 0974A | (I Joan. IV) | igitur charitatem habet Deum habet Deum possidet in Deo manet | 1Jo 4:16 | 0.50 | weak |
| B4 11077 | 0974A | (I Cor. XII) | via es Adhuc inquit Paulus apostolus excellentiorem viam vobis demonstrabo | 1Cor 12:31 | 0.40 | low |
| B4 11077 | 0975B | (I Joan. IV) | manet in charitate in Deo manet et Deus in eo | 1Jo 4:15 | 0.90 | ok |
| B4 11077 | 0975D | (Joan. XIV) | eum et ad eum veniemus et mansionem apud eum faciemus | Jo 14:23 | 1.00 | ok |
| B5 11060 | 0406B | (Psal. CXXXVI) | tui Sion In salicibus in medio ejus suspendimus organa nostra | Ps 136:2 | 0.80 | ok |
| B5 11060 | 0407D | (Luc. XI) | vitia quibus ille oratur ut subveniat qui nos orare docuit | Lc 11:1 | 0.40 | low |
| B5 11060 | 0408A | (Psal. VI) | est substantia Veni in altitudinem maris et tempestas demersit me | Ps 6:2 | 0.20 | chapter? (best Ps 68:3 1.00) |
| B5 11060 | 0408A | (Psal. XXXXI) | et eduxit me de lacu miseriae et de luto faecis | Ps 41:7 | 0.40 | chapter? (best Ps 39:3 1.00) |
| B5 11060 | 0409D | (Matth. IV) | homo sed in omni verbo quod procedit ab ore Dei | Mt 4:4 | 0.90 | ok |
| B5 11060 | 0410A | (Matth. V) | sicut scriptum est Beati mundo corde quoniam ipsi Deum videbunt | Mt 5:8 | 0.70 | ok |
| B5 11060 | 0410C | (Ibid.) = (Matth. V) | reformetur sicut scriptum est Beati pacifici quoniam filii Dei vocabuntur | Mt 5:9 | 0.60 | weak |
| B5 11060 | None | (Luc. XI) | quanto magis Pater vester coelestis dabit spiritum bonum petentibus se | Lc 11:13 | 0.90 | ok |
| B5 11060 | 0410D | (Matth. VI) | adjiciuntur Quaerite primum regnum Dei et haec omnia adjicientur vobis | Mt 6:33 | 0.90 | ok |
| B5 11060 | 0411C | (I Cor. XII) | spiritus sapientiae Haec autem omnia operatur unus atque idem spiritus | 1Cor 12:11 | 0.80 | ok |
| B5 11060 | 0411D | (Gen. XXXI) | timor tuus Juravit Jacob Laban per timorem patris sui Isaac | Gn 31:53 | 0.70 | ok |
| B6 11538 | 1195C | (I Cor. XIII) | Sola enim quae in adversis non deficit quia patiens est | 1Cor 13:4 | 0.30 | weak |
| B6 11538 | 1196B | (I. Cor. XV.) | exsultant et morti insultant dicentes Ubi est mors stimulus tuus | 1Cor 15:55 | 0.50 | weak |
| B6 11538 | 1196C | (Psal. CXV.) | solummodo quaeritantes Quid retribuam Domino pro omnibus quae retribuit mihi | Ps 115:3 | 0.80 | ok |
| B6 11538 | 1196D | (Ephes. III) | amoris ratione non compescitur quia teste Apostolo supereminet scientiae majestate | Eph 3:5 | 0.10 | low |
| B6 11538 | 1197A | (Rom. VIII) | Et in his omnibus superamus propter illum qui dilexit nos | Rom 8:37 | 0.80 | ok |
| B6 11538 | 1197B | (Exod. XXXII) | Dimitte me inquit ut irascatur furor meus contra populum istum | Ex 32:10 | 0.70 | ok |
| B6 11538 | 1197C | (ibid.) = (Exod. XXXII) | interficeret in montibus nec potuit inducere in terram quam promisit | Ex 32:12 | 0.40 | low |
| B6 11538 | 1197C | (Isa. LXIV) | propheta qui invocet nomen tuum qui consurgat et teneat te | Is 64:7 | 0.90 | ok |
| B6 11538 | 1197D | (Ezech. XXII) | contra me pro terra ne dissiparem eam et non inveni | Ez 22:30 | 1.00 | ok |
| B6 11538 | 1198C | (Osee XI) | ut adamantem posuit ut ferrea quaeque attrahere possit infuniculis charitatis | Os 11:4 | 0.20 | low |
| B6 11538 | 1199A | (Job. XXX) | consolari imo juxta beati Job sententiam Omnes consolatores reputat onerosos | Job 30:1 | 0.00 | low |
| B6 11538 | 1199A | (Psal. LXXVI) | Renuit consolari anima mea memor fui Dei et delectatus sum | Ps 76:3 | 0.60 | weak |
| B6 11538 | 1199B | (Luc. VI) | quibus dicitur Vae vobis divitibus qui hic habetis consolationem vestram | Lc 6:24 | 0.60 | weak |
| B6 11538 | 1199D | (Deut. VI) | tuo et ex tota anima tua et ex omni mente | Dt 6:5 | 0.80 | ok |
| B6 11538 | 1199D | (Psal. CXI) | et in justi descriptione dicitur In mandatis ejus volet nimis | Ps 111:1 | 0.70 | ok |
| B6 11538 | 1200A | (Psal. CXVIII) | suscipit incrementum Concupivit ait quidam anima mea desiderare justificationes tuas | Ps 118:20 | 0.60 | weak |
| B6 11538 | 1200B | (Eccle. XXIV) | nunquam tamen ad satietatem Qui edunt me inquit adhuc esurient | Ecl 1:16 | 0.20 | low |
| B6 11538 | 1200B | (Luc. I) | cibas ut esurire facias Esurientes ait illa puella implevit bonis | Lc 1:53 | 0.30 | low |
| B6 11538 | 1200C | (Isa. LXIV; I Cor. II) | et auris non audivit et in cor hominis non ascendit | Is 64:7 | 0.50 | weak |
| B6 11538 | 1200C | (Psal. XVI) | stola vestitos Objicis forsan illud Satiabor cum apparuerit gloria tua | Ps 16:15 | 0.50 | weak |
| B6 11538 | 1200C | (Psal. CXLVII) | ad Hierusalem quae sursum est dicitur Adipe frumenti satiat te | Ps 147:3 | 0.40 | low |
| B6 11538 | 1201A | (I Joan. IV) | quasi nos dilexerimus illum sed quia prior ipse dilexit nos | 1Jo 4:10 | 0.80 | ok |
| B6 11538 | 1201D | (Psal. XLIX) | Invoca me in die tribulationis eruam te et honorificabis me | Ps 49:15 | 1.00 | ok |
| B6 11538 | 1201D | (I Joan. II) | infimus cum non propter ipsum sed propter nos Deum diligimus | 1Jo 2:1 | 0.20 | low |
| B6 11538 | 1202A | (Joan. II) | Docet non diligere mundum nec ea quae in mundo sunt | Jo 2:1 | 0.20 | low |
| B6 11538 | 1202A | (Exod. XII) | in mundo sunt Sic Israelitae coguntur ab Aegyptiis Aegyptum egredi | Ex 12:11 | 0.20 | low |
| B6 11538 | 1202C | (Psal. XV) | omnis creatura merito confitetur et dicit Bonorum meorum non eges | Ps 15:2 | 0.40 | low |
| B6 11538 | 1202C | (Gen. XXIX) | illa annorum multitudo Videbantur Jacob dies pauci prae amoris magnitudine | Gn 29:20 | 0.70 | ok |
| B6 11538 | 1203A | (Cant. V) | ipso teste qui ait Ego dormio et cor meum vigilat | Ct 5:2 | 0.60 | weak |
| B6 11538 | 1203B | (Cant. IV) | vulnerari fatetur qui ait Vulnerasti me in uno oculorum tuorum | Ct 4:9 | 0.50 | weak |
| B6 11538 | 1203C | (I Reg. II) | inquam feriam vobiscum foedus ut omnium vestrum oculos dextros eruam | 1Rg 2:2 | 0.10 | chapter? (best 1Rg 11:2 0.90) |
| B6 11538 | 1203C | (Rom. I) | Deum non sicut Deum glorificaverunt sed evanuerunt in cogitationibus suis | Rom 1:21 | 1.00 | ok |
| B6 11538 | 1203D | (Joan. IV) | videtur sicut est quod teste beato Joanne Servatur in praemium | Jo 4:5 | 0.20 | low |
| B6 11538 | 1204A | (Job. XXXIII) | corruptionis nubilo Faciem illam ut scriptum est videbit in jubilo | Job 33:26 | 0.40 | low |
| B6 11538 | 1204B | (Isa. XLI) | Prorsus juxta prophetam Glutinum bonum est tripliciter uniens virum virtutis | Is 41:7 | 0.20 | low |
| B6 11538 | 1204C | (Apoc. I) | uri juxta quod scriptum est Socius in tribulatione et regno | Apc 1:9 | 0.40 | low |
| B6 11538 | 1205A | (I Cor. VI) | illa qua ait Apostolus Qui adhaeret Deo unus spiritus est | 1Cor 6:17 | 0.50 | weak |
| B6 11538 | 1205B | (Psal. CXVIII) | Particeps ego sum omnium timentium te et custodientium mandata tua | Ps 118:63 | 1.00 | ok |
| B6 11538 | 1205B | (Eccle. IV) | mandata tua De hoc dictum puto Funiculus triplex difficile rumpitur | Ecl 4:12 | 0.40 | low |
| B6 11538 | 1205B | (I Tim. V) | de corde puro et conscientia bona et fide non ficta | 1Tim 5:25 | 0.40 | chapter? (best 1Tim 1:5 1.00) |
| B6 11538 | 1205C | (Jac. II) | modo fictam sed etiam mortuam Jacobus eam dicere non veretur | Jac 2:11 | 0.10 | low |
| B6 11538 | 1205C | (Rom. VIII) | a charitate Christi tribulatio an angustia an fames an nuditas | Rom 8:35 | 0.90 | ok |
| B6 11538 | 1205C | (Joan. XV) | frustra suos discipulos Dominus monuisset dicens Manete in dilectione mea | Jo 15:9 | 0.40 | low |
| B6 11538 | 1205D | (Psal. XXI) | amatoris Factum est ait ille cor meum tanquam cera liquescens | Ps 21:15 | 0.60 | weak |
| B6 11538 | 1206A | (II Cor. VI) | Emollitur autem cor juxta beati Pauli doctrinam dilatatur in charitate | 2Cor 6:1 | 0.20 | low |
| B6 11538 | 1206B | (Psal. XXI) | suum cerae liquescenti comparasset protinus adjunxit in medio ventris mei | Ps 21:15 | 0.40 | low |
| B6 11538 | 1206B | (Hebr. II) | ut sibi non attendat Videte ait Apostolus ne forte perfluatis | Hbr 2:1 | 0.20 | low |
| B6 11538 | 1206D | (Luc. VII) | flammam vorantem Dimissa sunt ei peccata multa quoniam dilexit multum | Lc 7:47 | 0.60 | weak |
| B6 11538 | 1206D | (Psal. XXXI) | quasi non sit Beatus vir cui non imputavit Dominus peccatum | Ps 31:2 | 0.80 | ok |
| B6 11538 | 1206D | (Cant. V) | quod canitur Anima mea liquefacta est ut dilectus locutus est | Ct 5:6 | 0.70 | ok |
| B6 11538 | 1206D | (Luc. XXIV.) | nostrum ardens erat in nobis dum loqueretur nobis in via | Lc 24:32 | 1.00 | ok |
| B6 11538 | 1207A | (Psal. CXVIII.) | Dormitavit anima mea prae taedio confirma me in verbis tuis | Ps 118:28 | 1.00 | ok |
| B6 11538 | 1207B | (Matth. IX.) | qui Dominum loquentem advertit Quid cogitatis mala in cordibus vestris | Mt 9:4 | 0.60 | weak |
| B6 11538 | 1207B | (Matth. XV) | in cordibus vestris Et illud De corde exeunt cogitationes malae | Mt 15:19 | 0.50 | weak |
| B6 11538 | 1207B | (Joan. VIII) | cogitationes malae Et item Qui mendacium loquitur de suo loquitur | Jo 8:44 | 0.40 | weak |
| B6 11538 | 1207B | (II Cor. III) | istud Apostoli Non quod sufficientes simus cogitare aliquid ex nobis | 2Cor 3:5 | 0.80 | ok |
| B6 11538 | 1207B | (Psal. XIII) | juxta illud Dixit insipiens in corde suo Non est Deus | Ps 13:1 | 0.80 | ok |
| B6 11538 | 1207B | (Psal. LXXXIV) | autem audimus Unde Audiam quid loquatur in me Dominus Deus | Ps 84:9 | 0.70 | ok |
| B6 11538 | 1208A | (Joan. XVII) | Evangelio Ut sint inquit unum sicut et nos unum sumus | Jo 17:22 | 0.80 | ok |
| B6 11538 | 1208A | (I Joan. IV) | meminit dicens Sicut ipse est et nos sumus in mundo | 1Jo 4:17 | 0.70 | ok |
| B7 11540 | 1159C | (Matth. XVI) | et quodcunque solveris super terram erit solutum et in coelis | Mt 16:19 | 0.90 | ok |
| B7 11540 | 1159C | (Joan. XX) | Quorum remiseritis peccata remittuntur eis et quorum retinueritis retenta sunt | Jo 20:23 | 1.00 | ok |
| B7 11540 | 1160D | (Psal. LXXVII) | redire Est siquidem secundum Psalmistam Spiritus vadens et non rediens | Ps 77:39 | 0.60 | weak |
| B7 11540 | 1161A | (Psal. I) | ejusdem Psalmistae Beatus vir qui non abiit in consilio impiorum | Ps 1:1 | 0.80 | ok |
| B7 11540 | 1161A | (Joan. VIII) | ad peccandi servitutem Nam qui facit peccatum servus est peccati | Jo 8:34 | 0.60 | weak |
| B7 11540 | 1161A | (Psal. VII) | habetis in Psalmo Ex usuris et iniquitate redimet animas eorum | Ps 7:2 | 0.30 | chapter? (best Ps 71:14 0.70) |
| B7 11540 | 1161B | (Apoc. XX) | incurrit Damnatio autem aeterna in sacra Scriptura dicitur Mors secunda | Apc 20:6 | 0.30 | low |
| B7 11540 | 1161C | (Luc. XVIII) | Quae autem apud homines impossibilia sunt possibilia sunt apud Deum | Lc 18:27 | 0.90 | ok |
| B7 11540 | 1161C | (Matth. III; Luc III) | Baptistae Potens est Dominus de lapidibus istis suscitare filios Abrahae | Mt 3:9 | 0.80 | ok |
| B7 11540 | 1162C | (Eccle. IV) | est insolubiliter ligatur Scimus namque quia funiculus triplex difficile rumpitur | Ecl 4:12 | 0.40 | low |
| B7 11540 | 1162D | (II Reg. XIII) | ex prophetico oraculo accepit responsi Dominus quoque transtulit peccatum tuum | 2Rg 13:32 | 0.20 | weak |
| B7 11540 | 1162D | (Ezech. XXXIII) | vera quam nota sententia Quacunque hora ingemuerit peccator salvus erit | Ez 33:4 | 0.10 | low |
| B7 11540 | 1162D | (Psal. XXXII) | me injustitiam meam Domino et tu remisisti impietatem peccati mei | Ps 32:1 | 0.10 | chapter? (best Ps 31:5 1.00) |
| B7 11540 | 1163C | (Jac. V) | est illud beati Jacobi apostoli Confitemini inquit alterutrum peccata vestra | Jac 5:16 | 0.40 | low |
| B7 11540 | 1163C | (Luc. III) | satisfactione habet illud Joannis Baptistae Facite inquit dignos fructus poenitentiae | Lc 3:8 | 0.40 | low |
| B7 11540 | 1166C | (Joan. XI) | a mortis vinculis absoluto dicitur a Domino Lazare veni foras | Jo 11:43 | 0.30 | low |
| B7 11540 | 1166D | (II Cor. V) | aedificationem ex Deo habemus domum non manufactam aeternam in coelis | 2Cor 5:1 | 1.00 | ok |
| B7 11540 | 1168C | (Matth., VIII) | inquit ostende te sacerdoti et offer munus quod praecepit Moyses | Mt 8:4 | 0.90 | ok |
| B7 11540 | 1169B | (Levit. XIII) | tempore quo leprosus est et immundus solus habitabit extra castra | Lv 13:46 | 1.00 | ok |
| B7 11540 | 1169D | (Luc. XVII) | de tertio vero tacetur Ite inquit et ostendite vos sacerdotibus | Lc 17:14 | 0.50 | weak |
| B7 11540 | 1170A | (ibid.) = (Luc. XVII) | quibus deest verae poenitentiae plenitudo Dum irent inquit mundati sunt | Lc 17:14 | 0.40 | low |
| B7 11540 | None | (Joan. XI) | spes quam ad Deum habere debuerat intercluditur Tollite inquit lapidem | Jo 11:39 | 0.20 | low |
| B7 11540 | 1170D | (Isa. XL) | illud Isaiae Parate vias Domini rectas facite semitas Dei nostri | Is 40:3 | 0.70 | ok |
| B7 11540 | 1170D | (Joan. XI, 43) | dignatur operari quod suum est Salvatoris Lazare inquit veni foras | Jo 11:43 | 0.30 | low |
| B7 11540 | 1171C | (Ezech. XXXIII) | de eis recte intelligitur Quacunque hora peccator ingemuerit salvus erit | Ez 33:6 | 0.20 | low |
| B7 11540 | 1172A | (Matth. XXIV) | et charitatem habere Juxta namque Domini testimonium Refrigescet charitas multorum | Mt 24:12 | 0.30 | low |
| B7 11540 | 1173D | (Hebr. X) | Sed voluntarie peccantibus juxta Apostolum non relinquitur hostia pro peccato | Hbr 10:26 | 0.60 | weak |
| B7 11540 | 1173D | (Levit. V) | pro peccato offerat et dimittitur ei quod per ignorantiam commiserat | Lv 5:6 | 0.40 | low |
| B7 11540 | 1173D | (Levit. XXIV; Deut. XIX) | oculo dentem pro dente manum pro manu pedem pro pede | Lv 24:20 | 0.60 | weak |
| B7 11540 | 1175A | (I Joan. III) | qui facit peccatum et iniquitatem facit et peccatum est iniquitas | 1Jo 3:4 | 1.00 | ok |
| B7 11540 | 1175B | (Psal. XLVIII) | intellexit comparatus est jumentis insipientibus et similis factus est illis | Ps 48:13 | 1.00 | ok |
| B7 11540 | 1176C | (Luc. VI) | relinquere Hinc est quod dicitur nobis Dimittite et dimittetur vobis | Lc 6:32 | 0.30 | low |
| B7 11540 | 1176D | (Matth. VI) | Dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris | Mt 6:12 | 1.00 | ok |
| B7 11540 | 1177B | (Psal. XXXI.) | intellige quod in Psalmo habes Beati quorum remissae sunt iniquitates | Ps 31:1 | 0.50 | weak |
| B7 11540 | 1178A | (I Petr. IV) | in eis quod alias legis quod Charitas operit multitudinem peccatorum | 1Ptr 4:8 | 0.40 | low |
| B7 11540 | 1178A | (Psal. XXXI) | his adimpletur prophetica illa sententia Beati quorum tecta sunt peccata | Ps 31:1 | 0.50 | weak |
| B7 11540 | 1178A | (ibid.) = (Psal. XXXI) | puta esse dictum Beatus vir cui non imputavit Dominus peccatum | Ps 31:2 | 0.70 | ok |
| B7 11540 | 1178B | (Luc. XXIII) | latro qui statim audire meruit Hodie mecum eris in paradiso | Lc 23:43 | 0.50 | weak |
| B8 11541 | 1208D | (Cant. IV) | in uno oculorum tuorum et in uno crine colli tui | Ct 4:9 | 1.00 | ok |
| B8 11541 | 1208D | (Osee. I) | charitate ligante In funiculis Adam traham eos in vinculis charitatis | Os 1:7 | 0.30 | chapter? (best Os 11:4 0.70) |
| B8 11541 | 1209A | (Cant. V) | Hierusalem si inveneritis dilectum meum annuntiate ei quia amore langueo | Ct 5:8 | 0.80 | ok |
| B8 11541 | 1209A | (Psal. CXVIII) | in salutare tuum anima mea et in verbum tuum supersperavi | Ps 118:81 | 1.00 | ok |
| B8 11541 | 1210C | (I Cor. VI) | provida mente confugiamus et impleamus quod scriptum est Fugite fornicationem | 1Cor 6:18 | 0.30 | low |
| B8 11541 | 1210C | (Psal. CXLI) | fuga a me et non est qui requirat animam meam | Ps 141:5 | 1.00 | ok |
| B8 11541 | 1210D | (Prov. XIII) | divitiae de quibus scriptum est Redemptio animae viri divitiae propriae | Pr 13:8 | 0.60 | weak |
| B8 11541 | 1211D | (Psal. LVII) | Cor meum conturbatum est in me dereliquit me virtus mea | Ps 57:12 | 0.20 | chapter? (best Ps 37:11 0.90) |
| B8 11541 | 1215A | (Cant. VIII) | gradu Aquae non potuerunt exstinguere charitatem nec flumina obruent illam | Ct 8:7 | 0.70 | ok |
| B8 11541 | 1215A | (ibid.) = (Cant. VIII) | gradu Ponit anima dilectum suum sicut signaculum super cor suum | Ct 8:5 | 0.40 | low |
| B8 11541 | 1215A | (ibid.) = (Cant. VIII) | omnem substantiam domus suae pro dilectione quasi nihil despiciet eam | Ct 8:7 | 1.00 | ok |
| B8 11541 | 1215A | (ibid.) = (Cant. VIII) | est ut mors dilectio et dura et ut infernus aemulatio | Ct 8:6 | 0.80 | ok |
| B8 11541 | 1215B | (Psal. XVII) | primo gradu amor insuperabilis dicitur Diligam te Domine fortitudo mea | Ps 17:2 | 0.50 | weak |
| B8 11541 | 1215B | (Psal. CXXXVI) | dicitur Adhaereat lingua mea faucibus meis si non meminero tui | Ps 136:6 | 0.90 | ok |
| B8 11541 | 1215B | (Psal. LXXVI) | Renuit consolari anima mea memor fui Dei et delectatus sum | Ps 76:3 | 0.60 | weak |
| B8 11541 | 1215B | (Psal. CXV.) | insatiabilis amor Quid retribuam Domino pro omnibus quae retribuit mihi | Ps 115:3 | 0.80 | ok |
| B8 11541 | 1215B | (Rom. VIII.) | an persecutio an fames an nuditas an periculum an gladius | Rom 8:35 | 1.00 | ok |
| B8 11541 | 1215B | (Psal. LXII) | inseparabilis sit unde et dicitur Adhaesit anima mea post te | Ps 62:9 | 0.50 | weak |
| B8 11541 | 1215C | (Philip. III) | possit In tertio Omnia arbitratur ut stercora ut Christum lucrifaciat | Phlp 3:8 | 0.50 | weak |
| B8 11541 | 1215C | (Philip. I) | mori lucrum eo quod cupiat dissolvi et esse cum Christo | Phlp 1:23 | 0.50 | weak |
| B8 11541 | 1215C | (Ose. VII) | cor debeamus referre Ephraim inquit columba seducta non habens cor | Os 7:11 | 0.70 | ok |
| B8 11541 | 1215D | (Deut. XXXII.) | nisi quod alibi dicit Gens absque consilio et sine prudentia | Dt 32:28 | 0.60 | weak |
| B8 11541 | 1215D | (Joan. XII) | animam suam in hoc mundo in vitam aeternam custodit eam | Jo 12:25 | 1.00 | ok |
| B8 11541 | 1215D | (Eccle. XVIII.) | mundo quemadmodum alias praeceptum est Post concupiscentias suas non ire | Ecl 5:4 | 0.30 | low |
| B8 11541 | 1216C | (Psal. CX) | quando psallens dicebat Confitebor tibi Domine in toto corde meo | Ps 110:1 | 0.70 | ok |
| B8 11541 | 1216C | (Psal. CXVIII) | est fiducialiter psallere potest In toto corde meo exquisivi te | Ps 118:10 | 0.60 | weak |
| B8 11541 | 1216C | (ibid.) = (Psal. CXVIII) | Concupivit anima mea Domine desiderare justificationes tuas in omni tempore | Ps 118:20 | 0.90 | ok |
| B8 11541 | 1216C | (Psal. CXVII) | diligit dicere potest profecto Non timebo quid faciat mihi homo | Ps 117:6 | 0.60 | weak |
| B8 11541 | 1216D | (Osee II) | misericordia et in miserationibus et sponsabo te mihi in fide | Os 2:19 | 0.90 | ok |
| B8 11541 | 1216D | (Jer. III) | Ecce ego vir tuus et post me ingredi non cessabis | Jr 3:19 | 0.70 | ok |
| B8 11541 | 1216D | (I Cor. VI) | De tertio gradu dicitur Qui adhaeret Domino unus spiritus est | 1Cor 6:17 | 0.60 | weak |
| B8 11541 | 1216D | (Isa. XXVI) | De quarto dicitur Concepimus et quasi parturivimus et peperimus spiritum | Is 26:18 | 0.70 | ok |
| B8 11541 | 1216D | (Cant. II) | dilecte mi similis esto capreae hinnuloque cervorum super montes Bethel | Ct 2:17 | 0.90 | ok |
| B8 11541 | 1217A | (Cant. IV) | ei Veni ad Libanum soror mea sponsa veni a Libano | Ct 4:8 | 0.50 | weak |
| B8 11541 | 1217A | (Cant. VIII) | Laeva ejus sub capite meo et dextera illius amplexabitur me | Ct 8:3 | 1.00 | ok |
| B8 11541 | 1217A | (Galat. IV) | Filioli mei quos iterum parturio donec Christus formetur in vobis | Gal 4:19 | 1.00 | ok |
| B8 11541 | 1217A | (Cant. IV) | ubera tua sicut duo hinnuli caprearum qui pascuntur in liliis | Ct 4:5 | 0.90 | ok |
| B8 11541 | 1217A | (Isa. XXVI) | spiritu meo in praecordiis meis de mane vigilabo ad te | Is 26:9 | 1.00 | ok |
| B8 11541 | 1217B | (Psal. XLI.) | Deum fontem vivum quando veniam et apparebo ante faciem Domini | Ps 41:3 | 0.80 | ok |
| B8 11541 | 1217B | (Psal. LXII) | Sitivit in te anima mea quam multipliciter tibi caro mea | Ps 62:2 | 1.00 | ok |
| B8 11541 | 1217B | (Psal. CXVIII) | dicitur Concupivit anima mea Domine justificationes tuas in omni tempore | Ps 118:20 | 0.80 | ok |
| B8 11541 | 1217B | (Gen. XXXII) | Dominum facie ad faciem et salva facta est anima mea | Gn 32:30 | 0.90 | ok |
| B8 11541 | 1217C | (II Cor. XII) | possit Sive in corpore sive extra corpus nescio Deus scit | 2Cor 12:2 | 0.90 | ok |
| B8 11541 | 1217C | (Joan. V) | voluntatem meam sed voluntatem Patris mei qui in coelis est | Jo 5:30 | 0.60 | weak |
| B8 11541 | 1218D | (Psal. CXVIII) | faciem Unde et dicit Illumina faciem tuam super servum tuum | Ps 118:135 | 0.80 | ok |
| B8 11541 | 1219A | (Exod. XXXIII) | dicat Si inveni gratiam in oculis tuis ostende mihi temetipsum | Ex 33:13 | 0.60 | weak |
| B8 11541 | 1219A | (Psal. CXII) | oblivisceris mei in finem usquequo avertis faciem tuam a me | Ps 112:2 | 0.10 | chapter? (best Ps 12:1 0.90) |
| B8 11541 | 1219B | (Psal. XXVI) | et dicit Exquisivit te facies mea faciem tuam Domine requiram | Ps 26:8 | 0.80 | ok |
| B8 11541 | 1219B | (I Cor. II) | veraciter dicere possit Nobis autem revelavit Deus per spiritum suum | 1Cor 2:10 | 0.70 | ok |
| B8 11541 | 1219C | (Gen. XXXII) | Dominum facie ad faciem et salva facta est anima mea | Gn 32:30 | 0.90 | ok |
| B8 11541 | 1219C | (Psal. XLII) | et adduxerunt in montem sanctum tuum et in tabernacula tua | Ps 42:3 | 1.00 | ok |
| B8 11541 | 1219C | (Isai. LX.) | qui ut nubes volant et quasi columbae ad fenestras suas | Is 60:8 | 1.00 | ok |
| B8 11541 | 1219C | (Psal. LIV) | inquit dabit mihi pennas sicut columbae et volabo et requiescam | Ps 54:7 | 0.90 | ok |
| B8 11541 | 1219C | (Psal. XL) | mutabunt fortitudinem assument pennas ut aquilae volabunt et non deficient | Ps 40:3 | 0.20 | low |
| B8 11541 | 1219D | (Philipp. III) | ut de reliquo dicere possint Nostra conversatio in coelis est | Phlp 3:20 | 0.50 | weak |
| B8 11541 | 1220A | (Psal. CXLI) | Propheta significare voluit cum dicit Portio mea in terra viventium | Ps 141:6 | 0.50 | weak |
| B8 11541 | 1220A | (Isai. LX) | tua non minuetur quia Dominus erit tibi in lucem sempiternam | Is 60:20 | 1.00 | ok |
| B8 11541 | 1220B | (Ibid.) = (Isai. LX) | tibi Dominus in lucem sempiternam et Deus in gloriam tuam | Is 60:19 | 1.00 | ok |
| B8 11541 | 1220B | (Eccle. XI) | sententiae veritatem quam dulce lumen et delectabile oculis videre solem | Ecl 11:7 | 0.70 | ok |
| B8 11541 | 1220B | (Psal. LXXXIII) | Quoniam melior est dies una in atriis tuis super millia | Ps 83:11 | 0.90 | ok |
| B8 11541 | 1220C | (Psal. LXXVIII) | loquitur quae dicit Et reliquiae cogitationum diem festum agent tibi | Ps 78:6 | 0.20 | weak |
| B8 11541 | 1220D | (I Tim. VI) | Dominus dominantium qui solus habet immortalitatem et lucem inhabitat inaccessibilem | 1Tim 6:16 | 0.80 | ok |
| B8 11541 | 1220D | (II Cor. XII) | corpus nescio Deus scit raptum hujusmodi usque ad tertium coelum | 2Cor 12:2 | 1.00 | ok |
| B8 11541 | 1221A | (Psal. LXVII) | faciat quod scriptum est Etenim non credentes inhabitare Dominum Deum | Ps 67:19 | 0.60 | weak |
| B8 11541 | 1221C | (Luc. XXIV.) | nobis dum loqueretur nobis in via et aperiret nobis Scripturas | Lc 24:32 | 1.00 | ok |
| B8 11541 | 1221C | (Cant. V) | et liquefactam Anima mea liquefacta est ut dilectus locutus est | Ct 5:6 | 0.80 | ok |
| B8 11541 | 1221D | (Cant. II) | dicit Fulcite me floribus stipate me malis quia amore langueo | Ct 2:5 | 0.90 | ok |
| B8 11541 | 1222C | (Philip. II) | autem semetipsum factus obediens usque ad mortem mortem autem crucis | Phlp 2:8 | 1.00 | ok |
| B8 11541 | 1222D | (Ephes. V) | semetipsum pro vobis oblationem et hostiam Deo in odorem suavitatis | Eph 5:2 | 0.90 | ok |
| B8 11541 | 1223A | (Galat. II) | Vivo autem jam non ego vivit vero in me Christus | Gal 2:20 | 1.00 | ok |
| B8 11541 | 1223B | (Joan. XIV) | cujus sit ista sententia Ego sum via veritas et vita | Jo 14:6 | 0.60 | weak |
| B8 11541 | 1223B | (Rom. VIII) | nos separare a charitate Dei quae est in Christo Jesu | Rom 8:39 | 0.90 | ok |
| B8 11541 | 1223C | (II Cor. XII) | gloriabor in infirmitatibus meis ut inhabitet in me virtus Christi | 2Cor 12:9 | 1.00 | ok |
| B8 11541 | 1223C | (ibid.) = (II Cor. XII) | in contumeliis in necessitatibus in persecutionibus in angustiis pro Christo | 2Cor 12:10 | 1.00 | ok |
| B8 11541 | 1223C | (Philip. IV) | dicere fidenter potest Omnia possum in eo qui me confortat | Phlp 4:13 | 0.70 | ok |
| B8 11541 | 1224A | (I Cor. IX) | dicere potest Omnibus omnia factus sum ut omnes facerem salvos | 1Cor 9:22 | 0.80 | ok |
| B8 11541 | 1224A | (Exod. XXXII.) | illis hanc noxam aut dele me de libro quem scripsisti | Ex 32:32 | 0.70 | ok |
| B8 11541 | 1224B | (Gen. XVIII) | facias et occidas cum impio justum fiatque justus sicut impius | Gn 18:25 | 1.00 | ok |
| B9 11090 | 0964C | (Esther. II) | omnibus magis placuisset illa pro Vasthi in solio regni sederet | Est 2:17 | 0.30 | low |
| B9 11090 | 0965A | (Matth. XX) | quia ore veritatis dicitur Multi sunt vocati pauci vero electi | Mt 20:16 | 0.60 | weak |
| B9 11090 | None | (Psal. CXV.) | oculorum meorum Quid retribuam tibi pro omnibus quae tribuisti mihi | Ps 115:3 | 0.60 | weak |
| B9 11090 | 0967D | (Psal. XVII) | meus et quantum adhuc dicam Tu es Dominus Deus meus | Ps 17:3 | 0.50 | chapter? (best Ps 39:18 0.70) |

Totals: ok 108, low 53, weak 51, chapter? 10 (of 222 notes).

## (d) Passages shared between the nine works and the other Hugh/Richard (and Victorine-attributed) TEI on disk

Method: shared runs of 6 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between each of the nine TEI and (1) each other of the nine, (2) every other TEI on disk whose author is a Victorine (Hugh, Richard, Achard, Adam, Gilduin, Walter, Odo, Gausselmus, Ervisius, Guarinus, plus the *auctor incertus (Hugo de S. Victore?)* items): 70 files. Overlapping 6-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use (very common: look at the words), (ii) one work borrowing from or being excerpted in another (the *Miscellanea*, the *Sententiae*, *Allegoriae*), (iii) a real parallel passage that bears on attribution.

Total runs of 6+ words: **727**, in 132 (work, other) pairs. Words in those runs per work:

| work | runs | words in runs | pairs with the nine | pairs with other Victorine TEI |
|---|---|---|---|---|
| B1 11533 | 7 | 61 | 0 | 3 |
| B2 11074 | 6 | 36 | 0 | 6 |
| B3 11071 | 16 | 106 | 1 | 8 |
| B4 11077 | 38 | 400 | 2 | 18 |
| B5 11060 | 262 | 3161 | 1 | 20 |
| B6 11538 | 79 | 624 | 4 | 19 |
| B7 11540 | 111 | 1064 | 2 | 20 |
| B8 11541 | 216 | 1746 | 2 | 28 |
| B9 11090 | 7 | 42 | 2 | 3 |

Pairs, with run count, words and the longest run (13 or more words shown in full only in the TSV):

| this | other | runs | words | longest | col here / col there | opening of longest |
|---|---|---|---|---|---|---|
| B5 11060 | 11063 | 77 | 1589 | 100 | 0407D / 0402D | Sed nos antequam ad explanationem harum veniamus prius volumus alia adhuc simili |
| B4 11077 | 11534 | 2 | 41 | 35 | 0971C / 1047A | quia neque mors neque vita neque angeli neque principatus neque virtutes neque i |
| B5 11060 | 7351 | 7 | 118 | 31 | 0410D / 1090 | quaerunt quaerunt ministerium servitutis non spiritum libertatis Quod quaeritur  |
| B4 11077 | 11541 | 3 | 47 | 26 | 0971C / 1223B | neque virtutes neque instantia neque futura neque fortitudo neque altitudo neque |
| B8 11541 | 11534 | 3 | 44 | 26 | 1223B / 1047A | neque virtutes neque instantia neque futura neque fortitudo neque altitudo neque |
| B4 11077 | 11064 | 2 | 41 | 22 | 0975D / 1002B | Si quis inquit diligit me sermonem meum servabit et Pater meus diliget eum et ad |
| B5 11060 | 11544 | 3 | 45 | 22 | 0410C / 1140C | Si enim vos cum sitis mali nostis bona data dare filiis vestris quanto magis Pat |
| B8 11541 | 11536 | 14 | 116 | 20 | 1220D / 1093B | Scio inquit hominem in Christo sive in corpore sive extra corpus nescio Deus sci |
| B4 11077 | 11072 | 2 | 27 | 19 | 0975D / 0664C | diligit me sermonem meum servabit et Pater meus diliget eum et ad eum veniemus e |
| B7 11540 | 11052 | 21 | 218 | 19 | 1159C / 0876C | Quodcunque ligaveris super terram erit ligatum et in coelis et quodcunque solver |
| B7 11540 | 11082 | 23 | 225 | 19 | 1159C / 0566B | Quodcunque ligaveris super terram erit ligatum et in coelis et quodcunque solver |
| B7 11540 | 11091 | 19 | 190 | 19 | 1159C / 0152C | Quodcunque ligaveris super terram erit ligatum et in coelis et quodcunque solver |
| B8 11541 | 11528 | 8 | 82 | 19 | 1219C / 0055B | Emitte lucem tuam et veritatem tuam ipsa me deduxerunt et adduxerunt in montem s |
| B7 11540 | 11529 | 3 | 39 | 17 | 1175B / 0618D | Homo inquit cum in honore esset non intellexit comparatus est jumentis insipient |
| B7 11540 | 11535 | 3 | 39 | 17 | 1175B / 1282D | Homo inquit cum in honore esset non intellexit comparatus est jumentis insipient |
| B8 11541 | 11537 | 5 | 62 | 17 | 1222C / 1065A | aequalem Deo sed semetipsum exinanivit formam servi accipiens in similitudinem h |
| B5 11060 | 11093 | 17 | 162 | 16 | 0410C / 0835C | nostis bona data dare filiis vestris quanto magis Pater vester coelestis dabit s |
| B8 11541 | 11552 | 7 | 77 | 16 | 1223A / 0697C | resurgens ex mortuis jam non moritur mors illi ultra non dominabitur quod enim v |
| B4 11077 | 11526 | 4 | 44 | 15 | 0975B / 0374D | Deus charitas est et qui manet in charitate in Deo manet et Deus in eo |
| B4 11077 | 11550 | 2 | 21 | 15 | 0975D / 0422B | servabit et Pater meus diliget eum et ad eum veniemus et mansionem apud eum faci |
| B5 11060 | 11549 | 3 | 29 | 15 | 0410C / 0673B | bona data dare filiis vestris quanto magis Pater vester coelestis dabit spiritum |
| B7 11540 | 11093 | 15 | 132 | 15 | 1175B / 0684B | cum in honore esset non intellexit comparatus est jumentis insipientibus et simi |
| B4 11077 | 11088 | 4 | 43 | 14 | 0973D / 0884B | charitas est et qui manet in charitate in Deo manet et Deus in eo |
| B6 11538 | 11066 | 7 | 67 | 14 | 1199D / 0450A | Dominum Deum tuum ex toto corde tuo et ex tota anima tua et ex |
| B6 11538 | 11536 | 7 | 62 | 14 | 1199D / 1083B | Dominum Deum tuum ex toto corde tuo et ex tota anima tua et ex |
| B7 11540 | 11534 | 2 | 20 | 14 | 1166D / 1045D | hujus habitationis dissolvatur quod aedificationem ex Deo habemus domum non manu |
| B8 11541 | 11093 | 26 | 199 | 14 | 1223A / 0579A | mortuis jam non moritur mors illi ultra non dominabitur quod enim vivit vivit De |
| B8 11541 | 11526 | 38 | 283 | 14 | 1217A / 0304D | Sitivit anima mea ad Deum fontem vivum quando veniam et apparebo ante faciem Dom |
| B6 11538 | 11093 | 8 | 61 | 13 | 1199D / 0677C | inquit Dominum Deum tuum ex toto corde tuo et ex tota anima tua |
| B8 11541 | 11065 | 17 | 120 | 13 | 1220D / 0122C | hominem in Christo sive in corpore sive extra corpus nescio Deus scit raptum |
| B8 11541 | 11550 | 10 | 82 | 13 | 1217A / 0511C | Sitivit anima mea ad Deum fontem vivum quando veniam et apparebo ante faciem |
| B6 11538 | 11064 | 3 | 27 | 12 | 1203C / 1092B | cum cognovissent Deum non sicut Deum glorificaverunt sed evanuerunt in cogitatio |
| B6 11538 | 11082 | 6 | 51 | 12 | 1199D / 0535D | tuum ex toto corde tuo et ex tota anima tua et ex |
| B6 11538 | 11529 | 1 | 12 | 12 | 1199D / 0663D | Dominum Deum tuum ex toto corde tuo et ex tota anima tua |
| B6 11538 | 11541 | 5 | 44 | 12 | 1206D / 1221C | Nonne cor nostrum ardens erat in nobis dum loqueretur nobis in via |
| B7 11540 | 11536 | 1 | 12 | 12 | 1162D / 1075B | Confitebor adversum me injustitiam meam Domino et tu remisisti impietatem peccat |
| B1 11533 | 11535 | 1 | 11 | 11 | 1191D / 1268C | ducunt in bono dies suos et in puncto ad inferna descendunt |
| B5 11060 | 11052 | 113 | 881 | 11 | 0405C / 0778C | Et dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris |
| B5 11060 | 11066 | 5 | 42 | 11 | 0409B / 0568A | dicitur Dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris |
| B5 11060 | 11088 | 11 | 88 | 11 | 0409B / 0915A | dicitur Dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris |
| B8 11541 | 11052 | 12 | 87 | 11 | 1222C / 0866C | nemo habet quam ut animam suam ponat quis pro amicis suis |
| B8 11541 | 11057 | 3 | 23 | 11 | 1219C / 0340C | qui ut nubes volant et quasi columbae ad fenestras suas In |
| B8 11541 | 11549 | 2 | 17 | 11 | 1223A / 0667D | resurgens ex mortuis jam non moritur mors illi ultra non dominabitur |
| B8 11541 | 11554 | 1 | 11 | 11 | 1223A / 0523B | resurgens ex mortuis jam non moritur mors illi ultra non dominabitur |
| B1 11533 | 11065 | 5 | 44 | 10 | 1194A / 0145A | sunt erit recordatio apud eos qui futuri sunt in novissimo |
| B4 11077 | 11052 | 1 | 10 | 10 | 0975D / 0727D | eum et ad eum veniemus et mansionem apud eum faciemus |
| B4 11077 | 11538 | 1 | 10 | 10 | 0971C / 1205C | Quis nos separabit a charitate Christi tribulatio an angustia an |
| B5 11060 | 11064 | 1 | 10 | 10 | 0410A / 1060D | sicut scriptum est Beati mundo corde quoniam ipsi Deum videbunt |
| B5 11060 | 11082 | 7 | 53 | 10 | 0406C / 0525C | avaritia flagellatum ejicit gula ejectum seducit luxuria seductum servituti subj |
| B5 11060 | 11091 | 4 | 37 | 10 | 0409B / 0156A | dicitur Dimitte nobis debita nostra sicut et nos dimittimus debitoribus |
| B5 11060 | 11540 | 2 | 20 | 10 | 0405C / 1176D | dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris |
| B5 11060 | 11550 | 2 | 20 | 10 | 0410A / 0421D | sicut scriptum est Beati mundo corde quoniam ipsi Deum videbunt |
| B6 11538 | 11545 | 1 | 10 | 10 | 1199A / 1018A | Renuit consolari anima mea memor fui Dei et delectatus sum |
| B6 11538 | 11550 | 6 | 43 | 10 | 1204C / 0485C | gaudere cum gaudentibus et flere cum flentibus infirmari cum infirmis |
| B7 11540 | 11063 | 2 | 20 | 10 | 1176D / 0400D | Dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris |
| B7 11540 | 11066 | 1 | 10 | 10 | 1176D / 0568A | Dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris |
| B7 11540 | 11088 | 5 | 40 | 10 | 1176D / 0914B | Dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris |
| B8 11541 | 11080 | 1 | 10 | 10 | 1223A / 0846C | mortuis jam non moritur mors illi ultra non dominabitur quod |
| B8 11541 | 11088 | 3 | 26 | 10 | 1219B / 0887C | non vidit nec auris audivit nec in cor hominis ascendit |
| B8 11541 | 11527 | 17 | 132 | 10 | 1219B / 0114C | non vidit nec auris audivit nec in cor hominis ascendit |
| B8 11541 | 11544 | 4 | 28 | 10 | 1219B / 1156C | qui petit accipit et qui quaerit invenit et pulsanti aperietur |
| B8 11541 | 11545 | 1 | 10 | 10 | 1215B / 1018A | Renuit consolari anima mea memor fui Dei et delectatus sum |
| B4 11077 | 11058 | 1 | 9 | 9 | 0973B / 0298B | Beati immaculati in via qui ambulant in lege Domini |
| B4 11077 | 11076 | 1 | 9 | 9 | 0973B / 0925B | Beati immaculati in via qui ambulant in lege Domini |
| B4 11077 | 11093 | 2 | 18 | 9 | 0973B / 0627B | Beati immaculati in via qui ambulant in lege Domini |
| B6 11538 | 11528 | 2 | 17 | 9 | 1199D / 0006C | Deum tuum ex toto corde tuo et ex tota |
| B7 11540 | 11065 | 2 | 15 | 9 | 1175B / 0119D | comparatus est jumentis insipientibus et similis factus est illis |
| B7 11540 | 11544 | 1 | 9 | 9 | 1178B / 1158D | quorum remissae sunt iniquitates et quorum tecta sunt peccata |
| B8 11541 | 11066 | 6 | 42 | 9 | 1217C / 0551C | Sive in corpore sive extra corpus nescio Deus scit |
| B8 11541 | 11082 | 5 | 33 | 9 | 1219B / 0329B | vidit nec auris audivit nec in cor hominis ascendit |
| B8 11541 | 11083 | 2 | 15 | 9 | 1219B / 0854B | vidit nec auris audivit nec in cor hominis ascendit |
| B5 11060 | 11058 | 1 | 8 | 8 | 0406B / 0311A | In salicibus in medio ejus suspendimus organa nostra |
| B5 11060 | 11526 | 1 | 8 | 8 | 0406B / 0369D | In salicibus in medio ejus suspendimus organa nostra |
| B6 11538 | 11052 | 5 | 38 | 8 | 1199D / 0863D | Dominum Deum tuum ex toto corde tuo et |
| B6 11538 | 11072 | 1 | 8 | 8 | 1207B / 0649C | Dixit insipiens in corde suo Non est Deus |
| B6 11538 | 11526 | 10 | 65 | 8 | 1202A / 0270C | diligere mundum nec ea quae in mundo sunt |
| B6 11538 | 11535 | 3 | 21 | 8 | 1196C / 1248D | Quid retribuam Domino pro omnibus quae retribuit mihi |
| B6 11538 | 11544 | 2 | 15 | 8 | 1199D / 1153B | Dominum Deum tuum ex toto corde tuo et |
| B6 11538 | 11556 | 3 | 21 | 8 | 1195C / 1023B | ea quae non sunt tanquam ea quae sunt |
| B7 11540 | 11058 | 1 | 8 | 8 | 1160D / 0284D | Beatus vir qui non abiit in consilio impiorum |
| B7 11540 | 11078 | 1 | 8 | 8 | 1160D / 0986C | Beatus vir qui non abiit in consilio impiorum |
| B7 11540 | 11547 | 1 | 8 | 8 | 1163C / 0259D | illud Joannis Baptistae Facite inquit dignos fructus poenitentiae |
| B8 11541 | 11064 | 3 | 22 | 8 | 1221C / 1038A | Anima mea liquefacta est ut dilectus locutus est |
| B8 11541 | 11535 | 10 | 72 | 8 | 1215B / 1248D | Quid retribuam Domino pro omnibus quae retribuit mihi |
| B3 11071 | 11093 | 5 | 34 | 7 | 0989D / 0737A | mea et macula non est in te |
| B3 11071 | 11550 | 3 | 20 | 7 | 0989D / 0478A | mea et macula non est in te |
| B4 11077 | 11082 | 3 | 19 | 7 | 0975C / 0543A | fons proprius de quo non communicat alienus |
| B4 11077 | 11535 | 3 | 19 | 7 | 0971C / 1280B | quae est in Christo Jesu Domino nostro |
| B7 11540 | 11549 | 3 | 19 | 7 | 1176D / 0673C | Dimitte nobis debita nostra sicut et nos |
| B8 11541 | 11542 | 3 | 19 | 7 | 1222C / 1033A | obediens usque ad mortem mortem autem crucis |
| B8 11541 | 11063 | 3 | 18 | 6 | 1216D / 0395B | Qui adhaeret Domino unus spiritus est |
| B9 11090 | 11093 | 3 | 18 | 6 | 0965A / 0764A | Multi sunt vocati pauci vero electi |

(Pairs where every run is 6-7 words and there are fewer than three of them are in the TSV only.)

