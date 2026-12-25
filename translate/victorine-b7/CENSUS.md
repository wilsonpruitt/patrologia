# CENSUS: Victorine bundle B16 (Hugh, De arca Noe morali, 11072), setup 2026-12-25

**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (the chunks as built, with the setup patches), case-folded, no lemmatiser; `[n:]`, `[cn:]` and the other markers stripped. A form hit is an occurrence, not proof of a sense. Script: `translate/victorine-b7/sweep/census.py` (re-runnable). `charissime/carissimus` (address) is NOT counted as *charitas*; `amicus`, `amarus`, `amen` are not *amor*; see the form lists in the script.

Alphabetic words per work: B16 25,646 (total 25,646).

## (a) Negatives per chunk

Counted: *non, nec, neque, nisi, nihil, nunquam/numquam, haud, ne* (the bare word) and the forms of *nullus*. Not counted: *nemo, ullus, nequaquam, nondum, necdum, nonne, neve*, and *non* inside *non solum ... sed etiam* is counted like any other. The reading stint must hold every negative (a dropped or added *non* is the classic slip in this series; the b54 and 1880 copies differ in the marks they print).

| chunk | work | words | non | nec | neque | nisi | nihil | nunquam | haud | ne | nullus-forms | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11072/0000 | B16 | 1284 | 15 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 19 |
| 11072/0001 | B16 | 1185 | 11 | 8 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 23 |
| 11072/0002 | B16 | 1082 | 20 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 3 | 26 |
| 11072/0003 | B16 | 1250 | 15 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 18 |
| 11072/0004 | B16 | 1383 | 8 | 0 | 2 | 2 | 1 | 0 | 0 | 0 | 1 | 14 |
| 11072/0005 | B16 | 1287 | 17 | 11 | 0 | 2 | 0 | 1 | 0 | 1 | 0 | 32 |
| 11072/0006 | B16 | 1207 | 11 | 1 | 0 | 1 | 0 | 3 | 0 | 1 | 1 | 18 |
| 11072/0007 | B16 | 513 | 9 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 10 |
| 11072/0008 | B16 | 1308 | 8 | 0 | 0 | 1 | 1 | 2 | 0 | 2 | 2 | 16 |
| 11072/0009 | B16 | 1208 | 20 | 8 | 1 | 4 | 3 | 0 | 0 | 1 | 0 | 37 |
| 11072/0010 | B16 | 758 | 9 | 0 | 0 | 3 | 0 | 0 | 0 | 1 | 1 | 14 |
| 11072/0011 | B16 | 1114 | 25 | 4 | 2 | 3 | 3 | 0 | 0 | 0 | 1 | 38 |
| 11072/0012 | B16 | 1164 | 11 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 13 |
| 11072/0013 | B16 | 410 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 5 |
| 11072/0014 | B16 | 944 | 16 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 20 |
| 11072/0015 | B16 | 1369 | 12 | 2 | 0 | 0 | 0 | 1 | 0 | 3 | 1 | 19 |
| 11072/0016 | B16 | 935 | 4 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 8 |
| 11072/0017 | B16 | 802 | 16 | 3 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 22 |
| 11072/0018 | B16 | 1296 | 24 | 4 | 0 | 0 | 1 | 0 | 0 | 2 | 1 | 32 |
| 11072/0019 | B16 | 901 | 19 | 2 | 1 | 5 | 0 | 1 | 0 | 1 | 0 | 29 |
| 11072/0020 | B16 | 880 | 10 | 1 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 14 |
| 11072/0021 | B16 | 512 | 22 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 5 | 29 |
| 11072/0022 | B16 | 1421 | 32 | 0 | 0 | 0 | 2 | 1 | 0 | 2 | 2 | 39 |
| 11072/0023 | B16 | 1433 | 9 | 2 | 0 | 0 | 4 | 0 | 0 | 1 | 1 | 17 |

The work: non 346, nec 49, nisi 30, nullus 24, nihil 22, ne 18, nunquam 14, neque 9 (total 512).

## (c) Scripture quotations with Migne's locator, collated with the Clementine Vulgate

Method: each `[n: (Book Chap)]` note is taken with the last up to 10 words before it; the best verse of the cited chapter (or the cited verse where Migne gives one) is found by word overlap (folded ae/e, j/i, u/v). `ibid.` takes the previous locator. Score = share of the window's words found in that verse. **A score is a lead, not a verdict**: Migne's Victorines quote from memory and paraphrase, the window may include the introducing words, and the verse the words belong to may be a neighbour. `chapter?` = the best match is in another chapter of the same book (Migne's chapter number may be wrong, or the quotation is from elsewhere); `low` = no verse of the book scores above 0.5. **Read `low` and `weak` as 'a person must look', not as 'wrong': the 10-word window is the words before the note, which very often include Migne's own introducing words (*Sequitur deinde*, *inquit Paulus*) or a quotation that ends earlier, and a paraphrase scores low by construction.** The stint looks at the Vulgate verse for every locator anyway. Psalms are numbered as the Vulgate (as Migne). The reading stint renders the quotation from OUR Latin and records the locator as printed.

| work | col | locator as printed | window before the note | best verse | score | flag |
|---|---|---|---|---|---|---|
| B16 11072 | 0619 | (Gen. IV) | etiam illud apte subjungitur Quisquis enim invenerit me occidet me | Gn 4:14 | 0.40 | low |
| B16 11072 | 0619A | (Joan. II) | quod deterius est tu autem servasti bonum vinum usque adhuc | Jo 2:10 | 1.00 | ok |
| B16 11072 | 0620A | (ibid.) = (Joan. II) | quod Jesus fecit coram discipulis suis et crediderunt in eum | Jo 2:11 | 0.60 | weak |
| B16 11072 | 0622D | (Isai. VI) | Ait ergo Vidi Dominum sedentem super solium excelsum et elevatum | Is 6:1 | 0.80 | ok |
| B16 11072 | 0622D | (ibid.) = (Isai. VI) | vero in sequentibus dicitur Plena est omnis terra majestate ejus | Is 6:3 | 0.50 | weak |
| B16 11072 | 0623A | (Isa. LXVI) | rursum Coelum mihi sedes est et terra scabellum pedum meorum | Is 66:1 | 0.90 | ok |
| B16 11072 | 0623A | (Isa. VI) | majestate ejus et ea quae sub ipso erant replebant templum | Is 6:1 | 0.80 | ok |
| B16 11072 | 0623B | (Isa. LVII) | sit deitatis quia de ipso solo dicitur Qui habitat aeternitatem | Is 57:1 | 0.20 | low |
| B16 11072 | 0623C | (Isa. VI) | tempus est quod mutabilitatem non recepit Seraphim stabant super illud | Is 6:2 | 0.40 | low |
| B16 11072 | 0623D | (II Petr. I) | loco donec dies illucescat et lucifer oriatur in cordibus vestris | 2Ptr 1:19 | 0.80 | ok |
| B16 11072 | 0624B | (Isa. VI) | aedificii spiritualis cont Sex alae uni et sex alae alteri | Is 6:2 | 0.70 | ok |
| B16 11072 | 0624B | (Ibid.) = (Isa. VI) | juncta binae et binae tria paria alarum faciunt Utrumque duabus | Is 6:2 | 0.20 | low |
| B16 11072 | 0625A | (Ibid.) = (Isa. VI) | est velabant caput ejus sed scriptum est Velabant faciem ejus | Is 6:2 | 0.50 | weak |
| B16 11072 | 0625A | (Exod. XXXIII) | videre faciem meam Non enim videbit me homo et vivet | Ex 33:20 | 1.00 | ok |
| B16 11072 | 0625A | (I. Cor. XIII) | promittitur de qua dicit Apostolus Videbimus eum facie ad faciem | 1Cor 13:12 | 0.30 | low |
| B16 11072 | 0625A | (ibid.) = (I. Cor. XIII) | ad faciem et rursus Tunc cognoscam sicut et cognitus sum | 1Cor 13:12 | 0.90 | ok |
| B16 11072 | 0625A | (Matth. XVIII) | de beatis angelis testatur Angeli eorum semper vident faciem Patris | Mt 18:10 | 0.60 | weak |
| B16 11072 | 0625B | (Isa. VI) | ad prophetiam sed ad picturam referenda sunt Duabus alis volabant | Is 6:2 | 0.20 | low |
| B16 11072 | 0625C | (ibid.) = (Isa. VI) | est gloriam amplificare satagimus Quid est enim Sanctus sanctus sanctus | Is 6:3 | 0.50 | weak |
| B16 11072 | 0627B | (Gen. VI) | ima descenderet rursum cum dicit Pones ostium in latere deorsum | Gn 6:16 | 0.50 | weak |
| B16 11072 | 0627B | (Gen. VIII) | fenestra posita fuit Et iterum dicit Aperiens Noe tectum arcae | Gn 8:13 | 0.50 | weak |
| B16 11072 | 0628A | (Gen. VI) | quantitate dicitur Trecentorum cubitorum erit longitudo quinquaginta latitudo tringinta altitudo | Gn 6:15 | 0.70 | ok |
| B16 11072 | 0630A | (Ephes. V) | uno superaddito quod significat Christum qui est caput Ecclesiae suae | Eph 5:23 | 0.30 | low |
| B16 11072 | 0630C | (Gen. II) | Agni nata Quando Adam soporatus est tunc Eva fabricata est | Gn 2:19 | 0.30 | low |
| B16 11072 | 0630D | (Apoc. XIII) | libro inquit vitae Agni qui occisus est ab origine mundi | Apc 13:8 | 0.90 | ok |
| B16 11072 | 0631D | (I Cor. III) | spiritualibus sed quasi carnalibus lac vobis potum dedi non escam | 1Cor 3:2 | 0.70 | ok |
| B16 11072 | 0631D | (I Cor. II) | dicit rursum Animalis homo non percipit ea quae sunt Dei | 1Cor 2:14 | 0.80 | ok |
| B16 11072 | 0632A | (Cant. II) | recte in Canticis canticorum sponsa dilectum suum post parietem stare | Ct 2:8 | 0.20 | low |
| B16 11072 | 0632D | (Rom. VI) | sicut dicit Apostolus Qui mortuus est justificatus est a peccato | Rom 6:7 | 0.70 | ok |
| B16 11072 | 0632D | (Psal. CXLV) | secundum Prophetae sententiam In illa die peribunt omnes cogitationes eorum | Ps 145:4 | 0.70 | ok |
| B16 11072 | 0632D | (I Cor. XV) | ergo mortale hoc induerit immortalitatem et corruptibile hoc vestierit incorruptionem | 1Cor 15:53 | 0.70 | ok |
| B16 11072 | 0634C | (Gal. V) | autem sibi invicem adversantur ut non quaecunque vultis illa faciatis | Gal 5:17 | 0.90 | ok |
| B16 11072 | 0636C | (Job V) | Job ubi dicitur Homo ad laborem nascitur avis ad volatum | Job 5:7 | 0.70 | ok |
| B16 11072 | 0638C | (Prov. XXVIII) | Propter quod etiam dictum est quod nemine persequente fugit impius | Pr 28:1 | 0.40 | low |
| B16 11072 | 0638D | (Gen. III) | ad vescendum suave et tulit de fructu ejus et comedit | Gn 3:6 | 0.80 | ok |
| B16 11072 | 0639C | (Gen. XXXIV) | et rapuit eam et dormivit cum illa vi opprimens virginem | Gn 34:2 | 1.00 | ok |
| B16 11072 | 0640A | (Eccli. XX.) | neglexero Thesaurus absconditus et scientia abscondita quae utilitas in utrisque | Sir 20:32 | 0.60 | chapter? (best Sir 41:17 0.70) |
| B16 11072 | 0640C | (Psal. CXVIII) | habes in psalmo ubi dicit Bonitatem et disciplinam et scientiam | Ps 118:66 | 0.50 | weak |
| B16 11072 | 0640C | (ibid.) = (Psal. CXVIII) | scientiam si convertas scientiam et disciplinam et bonitatem doce me | Ps 118:66 | 0.80 | ok |
| B16 11072 | 0640D | (Mich. IV) | Domini praeparatus in vertice montium ad quem fluunt omnes gentes | Mch 4:1 | 0.60 | weak |
| B16 11072 | 0641A | (Isa. XIV) | se contulit qui primus ad aquilonem sedem se positurum dixit | Is 14:2 | 0.30 | low |
| B16 11072 | 0641A | (Rom. VII) | peccatum aliam legem in membris suis repugnantem legi mentis invenit | Rom 7:23 | 0.70 | ok |
| B16 11072 | 0641B | (Matth. VIII) | recumbant cum Abraham et Isaac et Jacob in regno coelorum | Mt 8:11 | 0.90 | ok |
| B16 11072 | 0641B | (Isa. XLIII) | clamant aquiloni ut det et austro ne prohibeat filios Dei | Is 43:6 | 0.40 | low |
| B16 11072 | 0641D | (ibid.) = (Isa. XLIII) | patriae tribus Israel ad confitendum nomini Domini in turribus Hierusalem | Is 43:28 | 0.30 | low |
| B16 11072 | 0642B | (Colos. III) | nostra quae sunt super terram ut non serviamus ultra peccato | - | - | locator not parsed |
| B16 11072 | 0642B | (Psal. CXVIII) | Psalmista Declinate a me maligni et scrutabor mandata Dei mei | Ps 118:115 | 0.90 | ok |
| B16 11072 | 0642D | (Ephes. IV) | virtutis crescentes usque ad ejus conformitatem et mensuram aetatis plenitudinis | Eph 4:13 | 0.40 | low |
| B16 11072 | 0644B | (Gen. II) | in medio Ecclesiae suae quasi lignum vitae in medio paradisi | Gn 2:9 | 0.70 | ok |
| B16 11072 | 0644D | (Eccle. I.) | amplius homo de universo labore suo quo laborat sub sole | Ecl 1:3 | 1.00 | ok |
| B16 11072 | 0644D | (Psal. XXXVIII) | bene Si enim testante Psalmista Vanitas est omnis homo vivens | Ps 38:6 | 0.40 | low |
| B16 11072 | 0645A | (Eccle. III) | quae fecit Deus ut timeatur Quod factum est ipsum permanet | Ecl 3:15 | 0.70 | ok |
| B16 11072 | 0646B | (Joan. VI) | a virtute ait Corpus nihil prodest spiritus est qui vivificat | Jo 6:64 | 0.50 | weak |
| B16 11072 | 0647A | (Eccli. I) | per timorem seminatur sapientia quia timor Domini principium est sapientiae | Sir 1:1 | 0.60 | weak |
| B16 11072 | 0647B | (Psal. XXXIII) | sicut dicit Psalmista Gustate et videte quoniam suavis est Dominus | Ps 33:9 | 0.70 | ok |
| B16 11072 | 0647D | (Job. XXVIII) | sicut beatus Job testatur Mare loquitur secum non esse sapientiam | Job 28:14 | 0.30 | low |
| B16 11072 | 0648D | (Eccle. I) | valemus Unde Salomon dicit Qui addit scientiam addit et dolorem | Ecl 1:18 | 0.50 | weak |
| B16 11072 | 0649B | (Job V) | Vidi inquit stultum firma radice et maledixi pulchritudini ejus statim | Job 5:3 | 0.90 | ok |
| B16 11072 | 0649C | (Psal. LII) | Psalmista dicit Dixit insipiens in corde suo non est Deus | Ps 52:1 | 0.80 | ok |
| B16 11072 | 0649C | (Psal. XIII) | complicibus ejus Non est inquit timor Dei ante oculos eorum | Ps 13:3 | 0.70 | ok |
| B16 11072 | 0650C | (Psal. LXXII) | autem pene moti sunt pedes pene effusi sunt gressus mei | Ps 72:2 | 1.00 | ok |
| B16 11072 | 0650C | (ibid.) = (Psal. LXXII) | sunt gressus mei Quia zelavi in peccatoribus pacem peccatorum videns | Ps 72:3 | 0.50 | weak |
| B16 11072 | 0650C | (ibid.) = (Psal. LXXII) | Excelso quia ipsi peccatores et abundantes in saeculo obtinuerunt divitias | Ps 72:12 | 0.80 | ok |
| B16 11072 | 0650D | (Psal. LXXIX) | quia de Aegypto transtulit et ejecit gentes et plantavit eam | Ps 79:9 | 0.60 | weak |
| B16 11072 | 0650D | (Amos IX) | Plantabo eos super humum suam et non evellam eos amplius | Am 9:15 | 0.90 | ok |
| B16 11072 | 0650D | (Psal. LXXII) | adhaerere Deo bonum est ponere in Domino Deo spem meam | Ps 72:28 | 1.00 | ok |
| B16 11072 | 0651A | (Psal. XXXVII) | de domo Judae mittet radices deorsum et faciet fructum sursum | Ps 37:12 | 0.20 | low |
| B16 11072 | 0651D | (Matth. XIII) | parabola in qua regnum coelorum thesauro abscondito in agro comparatur | Mt 13:44 | 0.70 | ok |
| B16 11072 | 0652B | (III Reg. VIII) | continuo nebula implevit domum ita ut sacerdotes ministrare non possent | 3Rg 8:10 | 0.40 | low |
| B16 11072 | 0652B | (Prov. VIII) | in orbem terrarum delicias suas dicit esse cum filiis hominum | Pr 8:31 | 0.60 | weak |
| B16 11072 | 0653B | (Matth. XXVIII) | et retinuerunt quia non quaerebant ut venderent sed ut possiderent | Mt 28:6 | 0.20 | weak |
| B16 11072 | 0653C | (Gen. XII) | domo patris tui et veni in terram quam monstravero tibi | Gn 12:1 | 0.90 | ok |
| B16 11072 | 0654D | (Prov. XXVIII) | testatur Scriptura fortis est ut leo qui confidit in Domino | Pr 28:26 | 0.40 | weak |
| B16 11072 | 0655A | (Matth. V) | quod dicitur Beati pauperes spiritu quoniam ipsorum est regnum coelorum | Mt 5:3 | 0.80 | ok |
| B16 11072 | 0655A | (ibid.) = (Matth. V) | ad id quod dicitur Beati mites quoniam ipsi possidebunt terram | Mt 5:4 | 0.60 | weak |
| B16 11072 | 0655A | (ibid.) = (Matth. V) | ad id quod dicitur Beati qui lugent quoniam ipsi consolabuntur | Mt 5:5 | 0.60 | weak |
| B16 11072 | 0655A | (ibid.) = (Matth. V) | dicitur Beati qui esuriunt et sitiunt justitiam quoniam ipsi saturabuntur | Mt 5:6 | 0.90 | ok |
| B16 11072 | 0655B | (ibid.) = (Matth. V) | ad id quod dicitur Beati misericordes quoniam ipsi misericordiam consequentur | Mt 5:7 | 0.60 | weak |
| B16 11072 | 0655B | (ibid.) = (Matth. V) | id quod dicitur Beati mundo corde quoniam ipsi Deum videbunt | Mt 5:8 | 0.70 | ok |
| B16 11072 | 0655B | (ibid.) = (Matth. V) | ad id quod dicitur Beati pacifici quoniam filii Dei vocabuntur | Mt 5:9 | 0.60 | weak |
| B16 11072 | 0655B | (ibid.) = (Matth. V) | qui persecutionem patiuntur propter justitiam quoniam ipsorum est regnum coelorum | Mt 5:10 | 1.00 | ok |
| B16 11072 | 0659D | (Luc. XVI) | Filii hujus saeculi prudentiores sunt filiis lucis in generatione sua | Lc 16:8 | 1.00 | ok |
| B16 11072 | 0660C | (Psal. LXXIV) | dicitur quod calix in manu Domini vini meri plenus misto | Ps 74:9 | 0.80 | ok |
| B16 11072 | 0660C | (Psal. CIII) | Domini vini meri plenus misto videlicet quod laetificat cor hominis | Ps 103:15 | 0.20 | weak |
| B16 11072 | 0660D | (Psal. XXII.) | cor hominis Et alibi Calix Domini inebrians quam praeclarus est | Ps 22:5 | 0.60 | weak |
| B16 11072 | 0660D | (Deut. XXXII) | dictum est Fel draconum vinum eorum et venenum aspidum insanabile | Dt 32:33 | 0.80 | ok |
| B16 11072 | 0660D | (Joan. II) | ponit et cum inebriati fuerint tunc id quod deterius est | Jo 2:10 | 1.00 | ok |
| B16 11072 | 0660D | (ibid.) = (Joan. II) | autem vino dictum est Tu servasti vinum bonum usque adhuc | Jo 2:10 | 0.80 | ok |
| B16 11072 | 0661A | (II Reg. XII) | pascendo dives relictis centum propriis ovibus unam oviculam pauperis auferebat | 2Rg 12:4 | 0.20 | low |
| B16 11072 | 0661A | (II Reg. I) | domus suae Bersabee uxorem Uriae se lavantem conspexit et adamavit | 2Rg 1:1 | 0.10 | low |
| B16 11072 | 0662A | (Cant. V) | dilectus meus in hortum suum et comedat fructum pomorum suorum | Ct 5:1 | 1.00 | ok |
| B16 11072 | 0662A | (ibid.) = (Cant. V) | meum cum melle meo bibi vinum meum cum lacte mea | Ct 5:1 | 1.00 | ok |
| B16 11072 | 0662A | (Psal. XVI) | illud prophetae compleatur in nobis Satiabor cum apparuerit gloria ejus | Ps 16:15 | 0.50 | weak |
| B16 11072 | 0662B | (Psal. XV) | cum vultu tuo delectationes in dextera tua usque in finem | Ps 15:10 | 1.00 | ok |
| B16 11072 | 0662C | (Gen. II) | quod septima die requievit Dominus ab omni opere quod patrarat | Gn 2:2 | 0.70 | ok |
| B16 11072 | 0662D | (Isa. VI) | Deus suis dilectoribus Sabbatum pro Sabbato et mensem pro mense | Is 6:3 | 0.20 | low |
| B16 11072 | 0663A | (Matth. V) | qui persecutionem patiuntur propter justitiam quoniam ipsorum est regnum coelorum | Mt 5:10 | 1.00 | ok |
| B16 11072 | 0663C | (Psal. CXVII) | eo dixit Viam mandatorum tuorum cucurri cum dilatasti cor meum | Ps 117:1 | 0.00 | chapter? (best Ps 118:32 0.80) |
| B16 11072 | 0664C | (Joan. XIV) | eum et ad eum veniemus et mansionem apud eum faciemus | Jo 14:23 | 1.00 | ok |
| B16 11072 | 0664D | (Prov. IX) | quippe est sapientia de qua dicitur Sapientia aedificavit sibi domum | Pr 9:1 | 0.50 | weak |
| B16 11072 | 0665A | (Prov. VIII) | dicens Ego sapientia in consilio habito et sensatis intersum cogitationibus | Pr 8:12 | 0.80 | ok |
| B16 11072 | 0667C | (Rom. VIII) | et glorificaret in dilecto Filio suo Domino nostro Jesu Christo | Rom 8:39 | 0.50 | weak |
| B16 11072 | 0667C | (Exod. III) | Ego sum Deus Abraham et Deus Isaac et Deus Jacob | Ex 3:6 | 1.00 | ok |
| B16 11072 | 0668D | (Marc. IX) | discipulos ut illis gloriam suam manifestaret seorsum in montem duxit | Mc 9:1 | 0.30 | low |
| B16 11072 | 0668D | (Matth. XIII) | datum est nosse mysterium regni Dei caeteris autem in parabolis | Mt 13:11 | 0.50 | weak |
| B16 11072 | 0669A | (Matth. X) | in luce et quod in aure auditis praedicate super tecta | Mt 10:27 | 0.90 | ok |
| B16 11072 | 0669B | (Cant. II) | Sponsus venit Stat post parietem prospicit per fenestras et cancellos | Ct 2:9 | 0.60 | weak |
| B16 11072 | 0669B | (Cant. V) | quasi lateat et non lateat Mittit manum suam per foramen | Ct 5:4 | 0.50 | weak |
| B16 11072 | 0669C | (Cant. II) | in terra nostra vox turturis audita est in terra nostra | Ct 2:12 | 1.00 | ok |
| B16 11072 | 0669C | (Cant. V) | audit Sponsum adesse surgit mox festinat aperit pessulum ostii sui | Ct 5:6 | 0.20 | low |
| B16 11072 | 0669C | (ibid.) = (Cant. V) | parat vix tolerat vix sustinet vix exspectat Liquescit anima ejus | Ct 5:4 | 0.10 | low |
| B16 11072 | 0669D | (Cant. II) | dicit Flores apparuerunt in terra nostra vineae florentes odorem dederunt | Ct 2:12 | 0.50 | weak |
| B16 11072 | 0673B | (Matth. XVI) | non revelavit tibi sed Pater meus qui est in coelis | Mt 16:17 | 1.00 | ok |
| B16 11072 | 0673B | (Rom. VII) | Non ego operor illud sed peccatum quod habitat in me | Rom 7:17 | 1.00 | ok |
| B16 11072 | 0673C | (ibid.) = (Rom. VII) | non habitat in me hoc est in carne mea bonum | Rom 7:18 | 1.00 | ok |
| B16 11072 | 0673C | (Gal. V) | sit alibi declarat Spiritu ambulate et desideria carnis non perficietis | Gal 5:16 | 0.70 | ok |
| B16 11072 | 0673D | (Rom. VI) | Propterea alibi dixit Non regnet peccatum in vestro mortali corpore | Rom 6:12 | 0.70 | ok |
| B16 11072 | 0674B | (Matth. VI) | Scriptura Ubi est thesaurus tuus ibi est et cor tuum | Mt 6:21 | 0.90 | ok |
| B16 11072 | 0674D | (Psal. XXXVI) | ergo quid de illo Lex Dei ejus in corde ipsius | Ps 36:31 | 0.60 | weak |
| B16 11072 | 0674D | (Psal. I) | fortassis non sufficit Audi iterum In lege Domini voluntas ejus | Ps 1:2 | 0.50 | weak |
| B16 11072 | 0674D | (Gal. V; I Joan. V) | credit ut habeat fidem operantem ex dilectione quae mundum vincit | Gal 5:5 | 0.10 | low |
| B16 11072 | 0675A | (Psal. CIII) | non est numerus Animalia pusilla cum magnis illic naves pertransibunt | Ps 103:25 | 0.80 | ok |
| B16 11072 | 0676B | (Psal. XXXVIII) | cogitatione nostra excludamus In meditatione mea ait Propheta exardescit ignis | Ps 38:4 | 0.40 | low |
| B16 11072 | 0678C | (Matth. XX) | egressus et videns alios stantes misit eos in vineam suam | Mt 20:2 | 0.50 | weak |
| B16 11072 | 0678C | (Psal. XVIII) | exivit sonus eorum et in fines orbis terrae verbo eorum | Ps 18:5 | 0.90 | ok |
| B16 11072 | 0678C | (Psal. CXXI) | ascenderunt tribus tribus Domini testimonium Israel ad confitendum nomini Domini | Ps 121:4 | 1.00 | ok |
| B16 11072 | 0680A | (Matth. I) | estis et ego reficiam vos et invenietis requiem animabus vestris | Mt 1:2 | 0.20 | chapter? (best Mt 11:29 0.70) |
| B16 11072 | 0680A | (Psal. LXXV) | habitatio ejus Ibi confregit potentias arcuum scutum gladium et bellum | Ps 75:4 | 0.80 | ok |
| B16 11072 | 0680C | (I Cor. VII) | concupiscunt et ideo fortassis dixit Apostolus Praeterit figura hujus mundi | 1Cor 7:31 | 0.50 | weak |

Totals: low 26, ok 65, weak 34, chapter? 3, unparsed 1 (of 129 notes).

Printed locators were taken as right when the best verse scored 0.7 or more; every weak/low/chapter? row is listed above for the stint to check against the plate (b54), not corrected here.

## (d) Passages shared with other Victorine TEI on disk

Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between the TEI of 11072 (as downloaded; the seven setup patches are letter changes and do not touch a run of this kind) and the TEI of 11535, 11528, 11536, 11540, 11541 and 11082. Overlapping 8-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use, (ii) one work borrowing from or excerpting another, (iii) a real parallel passage that bears on attribution.

Total runs of 8+ words: **106**, in 26 (work, other) pairs. Words in those runs per work:

| work | runs | words in runs | pairs with the other of the two | pairs with other Victorine TEI |
|---|---|---|---|---|
| B16 11072 | 106 | 1149 | 0 | 26 |

Pairs, with run count, words and the longest run (13 or more words shown in full only in the TSV):

| this | other | runs | words | longest | col here / col there | opening of longest |
|---|---|---|---|---|---|---|
| B16 11072 | 11065 | 15 | 172 | 22 | 0645A / 0242B | Didici quod omnia opera quae fecit Deus perseverent in aeternum Non possumus eis |
| B16 11072 | 11064 | 2 | 40 | 21 | 0664C / 1066D | Si quis diligit me sermonem meum servabit et Pater meus diliget eum et ad eum ve |
| B16 11072 | 11077 | 2 | 27 | 19 | 0664C / 0975D | diligit me sermonem meum servabit et Pater meus diliget eum et ad eum veniemus e |
| B16 11072 | 11093 | 29 | 313 | 19 | 0653C / 0521A | de terra tua et de cognatione tua et de domo patris tui et veni in terram |
| B16 11072 | 11550 | 4 | 48 | 17 | 0662A / 0496B | messui myrrham meam cum aromatibus meis comedi favum meum cum melle meo bibi vin |
| B16 11072 | 11052 | 11 | 113 | 15 | 0678C / 0797C | Simile est regnum coelorum homini patrifamilias qui exiit primo mane conducere o |
| B16 11072 | 11058 | 1 | 14 | 14 | 0659D / 0295A | Dominus in Evangelio dicit Filii hujus saeculi prudentiores sunt filiis lucis in |
| B16 11072 | 11073 | 4 | 43 | 14 | 0637D / 0698C | Tertius modus est quando consideramus quomodo utatur Deus ministerio creaturarum |
| B16 11072 | 11082 | 5 | 54 | 14 | 0638D / 0290A | esset pulchrum visu et ad vescendum suave et tulit de fructu ejus et comedit |
| B16 11072 | 11087 | 5 | 49 | 14 | 0679D / 0795C | Venite ad me omnes qui laboratis et onerati estis et ego reficiam vos et |
| B16 11072 | 11063 | 2 | 21 | 13 | 0673B / 0383B | Scio inquit quia non habitat in me hoc est in carne mea bonum |
| B16 11072 | 11070 | 4 | 40 | 13 | 0679D / 1036A | Venite ad me omnes qui laboratis et onerati estis et ego reficiam vos |
| B16 11072 | 11092 | 2 | 23 | 12 | 0675A / 0105B | Hoc mare magnum et spatiosum manibus illic reptilia quorum non est numerus |
| B16 11072 | 11526 | 4 | 38 | 12 | 0678C / 0320C | Illuc enim ascenderunt tribus tribus Domini testimonium Israel ad confitendum no |
| B16 11072 | 11057 | 1 | 11 | 11 | 0678C / 0340B | In omnem terram exivit sonus eorum et in fines orbis terrae |
| B16 11072 | 11535 | 1 | 11 | 11 | 0678C / 1314B | In omnem terram exivit sonus eorum et in fines orbis terrae |
| B16 11072 | 11536 | 2 | 21 | 11 | 0678C / 1084B | In omnem terram exivit sonus eorum et in fines orbis terrae |
| B16 11072 | 11544 | 3 | 30 | 11 | 0655B / 1160A | Beati qui persecutionem patiuntur propter justitiam quoniam ipsorum est regnum c |
| B16 11072 | 11549 | 1 | 11 | 11 | 0673C / 0669B | quia non habitat in me hoc est in carne mea bonum |
| B16 11072 | 11552 | 1 | 11 | 11 | 0678C / 0707D | In omnem terram exivit sonus eorum et in fines orbis terrae |
| B16 11072 | 11084 | 1 | 9 | 9 | 0680A / 0717A | opera restaurationis nostrae a principio mundi usque ad finem |
| B16 11072 | 11088 | 2 | 17 | 9 | 0655A / 0893D | Beati qui esuriunt et sitiunt justitiam quoniam ipsi saturabuntur |
| B16 11072 | 11530 | 1 | 9 | 9 | 0673B / 0977D | et sanguis non revelavit tibi sed Pater meus qui |
| B16 11072 | 11078 | 1 | 8 | 8 | 0648D / 0978B | Salomon dicit Qui addit scientiam addit et dolorem |
| B16 11072 | 11537 | 1 | 8 | 8 | 0669B / 1059B | hiems transiit imber abiit et recessit Flores apparuerunt |
| B16 11072 | 11538 | 1 | 8 | 8 | 0649C / 1207B | Dixit insipiens in corde suo non est Deus |

(Pairs whose longest run is under 8 words are not listed.)


## (f) Argument-carrying terms of this work, by book and by column

Mechanical stem counts over the chunks (lowercased, ae/oe spelled out), chosen from the Latin: the ark and its parts, the tree of wisdom and its fifteen steps, the three works of conditio/restauratio. Book = I (cols 617-634), II (635-646), III (647-662, to the end of ch. XV), IV (663-680); the book heads sit at the foot of 635, 645 and in 663, so the division is by column band, not to the line. Columns: `col:n`.

| term (stem) | I | II | III | IV | total | by column |
|---|---|---|---|---|---|---|
| arca (arc-) | 64 | 30 | 0 | 45 | 139 | 0617:1  0619:3  0621C:1  0621D:2  0622A:1  0622B:1  0622C:1  0624B:1  0625D:2  0626A:1  0626B:3  0626C:5  0626D:4  0627A:2  0627B:3  0627C:3  0627D:1  0628A:2  0628B:2  0628D:1  0629A:3  0629B:1  0629C:4  0629D:4  0630B:2  0630C:2  0630D:1  0631B:2  0631C:2  0632B:1  0633A:2  0635:7  0635A:1  0635B:1  0635C:2  0636A:1  0636B:1  0637B:2  0638D:2  0639A:1  0639B:1  0639C:2  0639D:2  0640B:1  0640C:2  0640D:2  0642C:1  0642D:1  0664A:1  0663:2  0664B:2  0666B:1  0672A:1  0672D:1  0673A:1  0673D:1  0674A:8  0674B:1  0674D:3  0675A:1  0675B:2  0675C:1  0675D:1  0677B:1  0677C:1  0678B:2  0678C:3  0678D:5  0679B:1  0679C:2  0679D:1  0680A:2 |
| domus / habitare | 38 | 9 | 11 | 35 | 93 | 0619:4  0620B:2  0621A:6  0621B:2  0621C:10  0621D:3  0622A:3  0623B:1  0624B:3  0625D:1  0626B:3  0635B:1  0636A:2  0640D:1  0641C:1  0643B:1  0645C:1  0646A:2  0647D:1  0651A:1  0652A:2  0652B:4  0653D:1  0657C:1  0661A:1  0663:3  0663B:3  0663C:4  0664B:1  0664D:1  0665A:5  0665C:5  0673B:2  0673C:3  0674B:2  0674D:1  0677A:1  0678A:1  0678B:1  0679D:1  0680A:1 |
| mansio (mansion-) | 24 | 8 | 0 | 12 | 44 | 0627B:2  0627C:5  0627D:3  0629B:1  0629C:1  0629D:2  0630B:1  0631C:2  0631D:1  0632B:1  0632D:2  0633B:2  0633C:1  0635:1  0639C:1  0639D:2  0640A:1  0640B:2  0643A:1  0664C:3  0664D:1  0677C:1  0678D:1  0679A:3  0679C:3 |
| columna | 0 | 8 | 0 | 0 | 8 | 0635:2  0640C:2  0642C:2  0642D:2 |
| cubitus | 29 | 12 | 0 | 1 | 42 | 0627A:1  0627B:1  0627D:2  0628A:1  0628B:2  0628C:1  0628D:6  0629A:1  0629B:2  0629C:1  0629D:1  0630A:4  0630B:1  0630C:1  0631B:1  0631D:1  0632A:1  0634C:1  0635C:1  0636A:3  0636B:3  0640C:2  0642C:3  0666B:1 |
| ostium / fenestra | 6 | 16 | 0 | 2 | 24 | 0627A:1  0627B:1  0627C:3  0627D:1  0635:2  0636B:2  0636C:9  0637A:3  0669B:1  0669C:1 |
| lignum vitae (lign-) | 2 | 35 | 1 | 1 | 39 | 0626C:2  0635:6  0635B:1  0638D:1  0640C:1  0641C:2  0642D:2  0643A:5  0643B:1  0644A:1  0644B:4  0644C:2  0646A:5  0646B:3  0646C:1  0655C:1  0676B:1 |
| liber vitae (libr-) | 2 | 18 | 2 | 0 | 22 | 0617:1  0630D:1  0635:5  0636A:1  0636C:1  0642D:1  0643A:1  0643B:1  0643C:5  0643D:2  0644C:1  0647A:1  0649B:1 |
| arbor sapientiae (arbor) | 0 | 12 | 20 | 0 | 32 | 0635:1  0644B:1  0646A:1  0646B:1  0645:8  0647A:2  0648A:1  0648C:1  0649A:1  0651C:1  0651D:1  0654A:1  0654C:1  0655B:1  0655C:2  0657D:2  0658A:2  0661B:1  0661C:1  0662B:1  0662D:1 |
| sapientia | 6 | 34 | 65 | 12 | 117 | 0622C:1  0624A:1  0626C:2  0626D:1  0628B:1  0635:5  0635A:1  0636B:1  0638D:1  0639B:1  0639C:1  0643D:2  0644B:1  0644D:2  0645B:3  0645C:3  0645D:1  0646A:1  0646B:1  0646C:2  0645:8  0647A:7  0647D:4  0648A:2  0648B:3  0649A:1  0649C:1  0651A:1  0651C:1  0651D:4  0652A:2  0652B:3  0652C:4  0652D:1  0653A:7  0653B:4  0654A:1  0654C:1  0654D:1  0655B:1  0655C:3  0657B:1  0657D:4  0660B:1  0661B:1  0662B:1  0662C:4  0662D:1  0664A:1  0664B:1  0664D:3  0665A:4  0665B:1  0667D:1  0677A:1 |
| timor | 0 | 5 | 42 | 0 | 47 | 0635C:1  0639B:2  0646C:1  0645:1  0647A:5  0647B:4  0647C:1  0648A:3  0648B:3  0649A:2  0649C:2  0649D:2  0650A:1  0651B:2  0653B:1  0653C:2  0655A:1  0658A:4  0658B:1  0658C:1  0659A:2  0659C:1  0659D:1  0660A:3 |
| gratia | 12 | 3 | 20 | 12 | 47 | 0617:2  0619:1  0624B:1  0626C:2  0629A:2  0630A:1  0630C:2  0634C:1  0644D:1  0646C:1  0645:1  0648A:3  0648B:3  0648C:3  0648D:2  0653B:1  0653C:2  0655A:1  0657A:1  0657B:2  0658C:1  0661D:1  0666D:1  0668A:1  0668B:1  0668C:1  0673D:2  0675C:1  0678A:1  0679A:1  0679B:2  0679C:1 |
| dolor | 0 | 2 | 12 | 0 | 14 | 0646C:1  0645:1  0648C:5  0648D:2  0649A:1  0653B:1  0653C:2  0655A:1 |
| fides | 6 | 2 | 12 | 31 | 51 | 0621B:3  0621D:1  0626C:1  0631C:1  0646C:1  0645:1  0649A:2  0650B:1  0650C:1  0650D:1  0651A:1  0651B:2  0653B:1  0653C:2  0655A:1  0667D:1  0668B:3  0668C:1  0673A:2  0673B:3  0673C:1  0673D:1  0674A:1  0674B:1  0674C:1  0674D:1  0675A:1  0675B:8  0675D:5  0679C:1 |
| devotio | 0 | 2 | 6 | 0 | 8 | 0646C:1  0645:1  0650D:1  0651C:2  0653C:2  0655A:1 |
| compunctio | 1 | 2 | 12 | 0 | 15 | 0619B:1  0646C:1  0645:1  0649A:1  0651D:2  0652C:1  0652D:2  0653B:1  0653C:2  0654A:2  0655B:1 |
| desiderium | 23 | 7 | 33 | 13 | 76 | 0617:1  0619:5  0619A:1  0621C:1  0623D:1  0630A:1  0632B:3  0632C:1  0632D:2  0633C:2  0633D:2  0634B:1  0634C:1  0634D:1  0635B:1  0640B:1  0640D:1  0642B:1  0643D:1  0646C:1  0645:1  0647B:1  0647D:2  0648B:2  0651B:1  0653C:1  0654A:3  0654B:1  0654D:1  0655B:1  0656A:1  0657A:1  0657B:1  0658A:1  0658B:1  0658C:1  0659A:1  0659C:3  0660C:6  0660D:1  0661A:2  0662C:1  0669B:2  0669D:2  0670C:1  0670D:1  0673C:3  0674A:1  0675B:1  0676B:2 |
| charitas | 6 | 9 | 13 | 8 | 36 | 0617:1  0619B:1  0621B:1  0626C:1  0626D:1  0634C:1  0635B:1  0635C:3  0638B:1  0640B:1  0642A:1  0646C:1  0645:1  0647A:2  0647B:3  0654C:4  0654D:1  0655B:1  0660B:1  0662C:1  0663A:2  0664A:1  0670D:1  0671B:1  0671C:1  0676B:1  0679C:1 |
| spes | 1 | 0 | 4 | 1 | 6 | 0634C:1  0655B:2  0655C:1  0661B:1  0679C:1 |
| circumspectio | 0 | 2 | 14 | 0 | 16 | 0646C:1  0645:1  0655C:2  0657C:1  0657D:5  0659A:1  0659B:2  0660B:1  0660C:1  0661A:1 |
| disciplina | 3 | 6 | 2 | 1 | 12 | 0622C:1  0628C:1  0629C:1  0640A:1  0640C:2  0642B:1  0646C:1  0645:1  0661B:2  0679C:1 |
| virtus (virtut-) | 14 | 18 | 17 | 7 | 56 | 0620B:1  0621D:1  0622C:1  0623B:1  0624A:1  0626C:2  0630C:1  0633D:1  0634A:1  0634B:2  0634C:2  0639B:1  0639D:2  0640A:2  0640B:6  0641B:1  0642D:1  0643A:2  0645B:1  0646B:1  0646C:1  0647:1  0647C:2  0657D:2  0658D:4  0661C:6  0661D:2  0665A:1  0665B:1  0666C:1  0672D:2  0678D:1  0680B:1 |
| patientia | 0 | 1 | 4 | 0 | 5 | 0646C:1  0647:1  0661C:2  0661D:1 |
| perseverantia | 1 | 1 | 5 | 0 | 7 | 0634D:1  0645A:1  0647:1  0661C:2  0661D:2 |
| contemplatio | 7 | 12 | 13 | 8 | 40 | 0619:2  0624A:1  0632A:3  0633A:1  0635:1  0636A:1  0636C:2  0637C:2  0638A:1  0638C:1  0638D:1  0639B:2  0646C:1  0647:1  0648A:1  0652A:1  0652B:1  0654B:1  0655D:3  0656D:1  0657B:1  0662A:2  0662B:1  0667A:1  0667D:1  0671A:1  0671B:1  0679C:1  0680B:1  0680D:2 |
| cogitatio | 2 | 13 | 7 | 36 | 58 | 0617:1  0632D:1  0635A:2  0635B:2  0635C:1  0636A:1  0636C:2  0637A:1  0638D:1  0639A:1  0639D:1  0640B:1  0647C:1  0649A:1  0650A:1  0650C:1  0651A:1  0653D:1  0656A:1  0663:1  0663B:1  0664B:1  0665A:3  0665C:2  0665D:3  0672B:2  0672C:1  0674B:1  0674C:1  0675A:1  0675D:1  0676B:6  0676C:2  0676D:3  0677A:5  0677B:1  0680B:1 |
| conditio / restauratio | 3 | 3 | 7 | 40 | 53 | 0621B:2  0624B:1  0636C:1  0637D:1  0638C:1  0649A:1  0657A:1  0657B:1  0658B:3  0659C:1  0663:3  0667A:3  0667B:2  0667D:1  0671B:1  0672A:1  0672B:6  0672C:2  0672D:5  0675D:2  0677A:4  0677B:7  0679A:1  0679B:1  0680A:1 |
| mundus visibilis/invisibilis | 6 | 10 | 4 | 28 | 48 | 0622C:1  0626B:5  0639B:2  0641B:1  0643D:3  0644B:1  0645B:2  0646C:1  0650B:1  0652A:1  0654C:1  0655B:1  0663:2  0664C:2  0671B:4  0672A:1  0672C:5  0672D:6  0679A:3  0679B:5 |
| cor | 22 | 15 | 21 | 48 | 106 | 0617:3  0619:6  0620A:2  0621C:1  0621D:2  0622B:1  0623A:2  0624B:1  0633D:1  0634A:1  0634D:2  0635A:1  0636A:3  0636B:1  0637A:1  0639C:1  0640A:3  0640B:1  0645B:1  0645C:3  0647B:1  0647D:1  0648A:2  0648B:1  0648D:1  0649C:1  0651A:1  0651D:2  0652A:1  0652B:1  0652C:2  0652D:1  0654B:1  0655B:1  0655C:1  0656D:1  0657A:1  0660C:1  0663B:1  0663C:5  0664B:1  0664D:1  0665A:3  0665D:4  0666A:3  0666C:1  0669A:1  0669B:1  0669C:1  0671A:1  0671B:1  0672D:2  0673A:2  0673B:6  0673C:1  0673D:1  0674B:2  0674C:2  0674D:1  0675A:2  0675B:1  0675C:1  0676D:1  0680D:2 |
| mens | 20 | 11 | 28 | 8 | 67 | 0617:1  0619:3  0619A:1  0619B:2  0623D:1  0624A:1  0624D:3  0626B:1  0626D:1  0632C:1  0632D:1  0633A:3  0634B:1  0635A:3  0637B:1  0639A:2  0639D:1  0641A:1  0642B:1  0643B:1  0645B:1  0647C:1  0647D:1  0648A:1  0648D:1  0649D:2  0650B:1  0650C:1  0650D:1  0651B:1  0651C:1  0652C:1  0654B:1  0654C:1  0654D:2  0655B:1  0655C:1  0655D:2  0656B:2  0656C:1  0659D:1  0660D:1  0661C:1  0662D:2  0665D:1  0669B:1  0671A:2  0671B:1  0675C:1  0676B:1  0676D:1 |
| ascensus / ascendere | 6 | 20 | 3 | 14 | 43 | 0624B:1  0627C:1  0630C:1  0631D:1  0632A:2  0635:1  0640A:1  0640B:1  0640D:3  0641C:3  0641D:2  0642A:5  0642B:3  0645A:1  0654A:1  0654B:1  0658D:1  0666B:2  0666C:1  0668A:1  0669A:1  0671D:1  0672C:3  0672D:2  0675D:2  0678C:1 |

## (g) THE ARK: census by column beside the R3 words (translate/victorine-b1/GLOSSARY.md section R3), with agreement/clash against the sister work 11073 (De arca Noe mystica, live in English; compared on its LATIN only)

Figure: **none printed on any page** (all 32 plate pages of b54 viewed, whole-width strips on 617-626 and overview sheets on all). The text itself says it drew one (*depinximus*, 629D, 642D; *picturam*), as 11073 does; Migne prints no drawing for either work. Hugh's own description in 11073 (cross, lamb, zone, colors) has no counterpart in this work.

| R3 word | Latin here | column | what it is here | in 11073 (Latin) | agree / clash |
|---|---|---|---|---|---|
| arca = ark | arca | 626D-629D (literal); 629D-634D (of the Church); 635-646 (of wisdom); 663-680 (domus Dei) | one word, four arks: Noah's; the Church; the ark of wisdom (heart/mind); the house of God of Bk IV | the ark drawn in a plan (cross, lamb, zones) | AGREE in word; CLASH in the thing: here no plan, no colours |
| length / breadth / height | longitudo, latitudo, altitudo; 300 x 50 x 30 cubitos | 628A (Gen. VI cited), 629D-631A, 634C-D (300 faith of the Trinity, 50 charity, 30 hope) | 300 = this age in three times; 50 = 7x7+1, the faithful under one head; 30 = the 30 volumes (22+8) of Scripture; also 300 = Tau, 50 remission, 30 Christ's age (631B-C) | *trecentos cubitos in longitudine, quinquaginta in latitudine*, altitude 30 | AGREE (same figures); the readings of the numbers differ |
| cubit | cubitus | 626D-629C; 640C; 643A; 643D | Egyptian cubit = six; geometry of digit, palm, foot, small/great cubit, pace, stadium, mile 628B-D; the roof narrows to one cubit at the top = Christ; 30-cubit column cut one cubit square at the top = lignum vitae | the cubit is a drawn square with cross, alpha/omega, colours (*quo facto perfectus est cubitus*) | CLASH: geometry here, emblem there |
| column | columna | 640C (30 cubits, in the middle of the ark); 642D (*columnam in medio arcae depinximus* + 30 volumes) | Christ the tree of life at its top; Scripture's 30 volumes | columna made from the zona (30 not 25 cubits) | AGREE (column in the middle, 30 cubits); detail differs |
| band / belt | zona, cingulus | not in this work (no hit) | - | zona through the floor lengthwise = the Church | CLASH: absent here |
| border / rim / projection | limbus, ora, eminentia | none (*limbus* only as Scripture, if at all) | - | limbus of the cubit coloured purple (outer) and green (inner) | CLASH: absent here |
| dwelling | mansio, mansiuncula (nidi) | five: 627C-D, 631C-632D, 633B-C (cubits 4,5,6,7,8 = 30 / roof); three: 629C-D (semel cameratam, bicameratam, tricameratam; tristega), 634C-D, 639C-640C (three dwellings of the ark of wisdom: cogitatio / opus / virtus), 679-680 (restoration in three orders) | five and three both argued: five = carnal, animal, spiritual, souls out of the body, risen; three = the three orders of the faithful | three *mansiones* with the inscriptions | CLASH on five; AGREE on three |
| rafter / beam | tignum, trabs | *tigna* 629C (as hypotenuse, slanting from floor upward), 629D (rising from both sides they contract until they meet in one cubit) | the beams contract to one cubit at the top | tigna erected on the column | AGREE in image |
| door / window | ostium, fenestra | 627C (Gen. VI: ostium in latere deorsum between 2nd and 3rd dwelling); 636C-637A (*De ostio et fenestra*: ostium = exit by work, fenestra = exit by thought); 638D-639C (olive branch, raven, dove) | the two exits | not seen in the first chapters read | not compared |
| tree of life | lignum vitae; liber vitae | 640C-646B | Christ at the top of the column; three trees of life, three books of life, three paradises (643-646) | - | - |
| colours | purpureus; flammeus, sapphirinus, viridis, croceus, caeruleus all ABSENT | 641D, 642A (*purpureas semitas stratas*, *purpurei ascensus* = the labour of the climb) ; 621D *color* of the building by dilection | purple = labour | flame / sapphire / purple / green / saffron / blue on the cubit and the zones | CLASH: no colour scheme here; purpureus used once as a figure of labour |
| names | Noe, Origenes (quoted at 626D-627A for the pyramid ark, refuted: it cannot float), Moyses, Isaias (the seraphim, 622-625), Aegyptii | | | | |

**Rendering notes for R3:** *columna* pillar (R3) in the Latin of this work is also used as *columna* for the 30-volume ark-column; *mansio* dwelling throughout; *mansiuncula* little dwelling; *tigna* beams; *depingere* is always read as the drawing of the figure, never as a figure in this edition; the **steps** of Book III are *gradus* in R3 but Hugh here counts them with ordinals (*Primo loco ... Decimo loco*), so *step* is safe.

## (h) The tree of wisdom (Book III): the fifteen steps

Head column = the column in effect where the chapter head sits in the chunk (it can be the foot of the previous column band). The step and its means are given in the chapter's own words (heads and first sentences). The tree is *arbor sapientiae* in the heads; the verb of each step is that of the chapter: seminatur, rigatur, moritur (computrescit), radicatur, germinat, oritur, crescit, roboratur, viret, frondescit et expandit ramos, floret, fructificat, maturescit, carpitur, cibat.

| ch. | step (tree) | means (per ...) | head col | image of the means | first scripture cited |
|---|---|---|---|---|---|
| I | sown | fear (timor) | 0647A | fear is like the seed | Eccli. I (principium sapientiae timor Domini) |
| II | watered | grace (gratia) | 0648A | grace is like the water | - |
| III | dies / rots (putrefactio) | sorrow (dolor) | 0648C | the seed must rot in the earth | (see stint) |
| IV | rooted | faith (fides) | 0649A | three kinds of men: unbelievers, weak in faith, believers | - |
| V | sprouts | devotion (devotio) | 0651C | zeal, compassion, goodwill | - |
| VI | comes up (ortus) | compunction (compunctio) | 0651D | the treasure hid in the field; fire | Matth. XIII |
| VII | grows | desire (desiderium) | 0654A | smoke rising from the fire | - |
| VIII | is strengthened | charity (charitas) | 0654C | wine | - |
| IX | is green | hope (spes) | 0655B | a spark nursed in tinder | - |
| X | puts out leaves and spreads branches | circumspection (circumspectio) | 0655C (continues to 0661A) | four general modes: fear, care, necessity, affection | - |
| XI | flowers | discipline (disciplina) | 0661B | hope, beauty, scent | - |
| XII | bears fruit | virtue (virtus) | 0661C | the hidden fruit of right intention | - |
| XIII | ripens | patience and perseverance | 0661C | a virtue begun is of no use unless finished | - |
| XIV | is plucked | death (mors) | 0661D | the ripe fruit comes to the master's table | - |
| XV | is eaten | contemplation (contemplatio) | 0662A | the feast; ends on Psal. XV (printed), *Adimplebis me laetitia*, Amen | Psal. XV |

Plate note: the chapter list of Bk III has the same 15 headings (checked line by line against the heads, SETUP.md); the head of ch. III prints *savientiae* on b54 (not patched).


## (i) Shared runs and what is live in English

Of the other works with 8+-word runs, those with a directory in `src/english/` are live in English (a shared run means the Latin of this passage is already rendered there; the translator should consult that rendering, but the glossary decides). Longest run in words, count of runs.

| other idno | live in English | runs | longest |
|---|---|---|---|
| 11065 | YES | 15 | 22 |
| 11064 | YES | 2 | 21 |
| 11077 | YES | 2 | 19 |
| 11093 | no | 29 | 19 |
| 11550 | YES | 4 | 17 |
| 11052 | no | 11 | 15 |
| 11058 | YES | 1 | 14 |
| 11073 | YES | 4 | 14 |
| 11082 | no | 5 | 14 |
| 11087 | no | 5 | 14 |
| 11063 | YES | 2 | 13 |
| 11070 | no | 4 | 13 |
| 11092 | no | 2 | 12 |
| 11526 | no | 4 | 12 |
| 11057 | YES | 1 | 11 |
| 11535 | YES | 1 | 11 |
| 11536 | YES | 2 | 11 |
| 11544 | YES | 3 | 11 |
| 11549 | YES | 1 | 11 |
| 11552 | no | 1 | 11 |
| 11084 | YES | 1 | 9 |
| 11088 | YES | 2 | 9 |
| 11530 | no | 1 | 9 |
| 11078 | YES | 1 | 8 |
| 11537 | YES | 1 | 8 |
| 11538 | YES | 1 | 8 |

All but a handful are short Scripture or stock quotations (Vulgate runs); the runs of 12+ words are listed by column in CENSUS-SHARED.tsv. With 11073 there are 4 runs (8-14 words); the two non-Scripture ones are *Tertius modus est quando consideramus quomodo utatur Deus mi...* (14) and *Primus modus est quando consideramus omnem creaturam quid si...* (11): a shared three-ways-of-considering formula that must be rendered the same in both; the rest of the 11073 runs are Scripture (*lignum vitae quod plantatum est in medio paradisi*). The works share the matter far more than the sentences.

