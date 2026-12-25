# CENSUS: Victorine tier B third run (B12 Hugh, De vanitate mundi, 11084), setup 2026-12-25

**MECHANICAL CENSUS.** Regex counts over `src/latin/<idno>/*.md` (the chunks as built, with the setup patches), case-folded, no lemmatiser; `[n:]`, `[cn:]` and the other markers stripped. A form hit is an occurrence, not proof of a sense. Script: `translate/victorine-b3/sweep/census.py` (re-runnable). `charissime/carissimus` (address) is NOT counted as *charitas*; `amicus`, `amarus`, `amen` are not *amor*; see the form lists in the script.

Alphabetic words per work: B12 15,125 (total 15,125).

## (a) Negatives per chunk

Counted: *non, nec, neque, nisi, nihil, nunquam/numquam, haud, ne* (the bare word) and the forms of *nullus*. Not counted: *nemo, ullus, nequaquam, nondum, necdum, nonne, neve*, and *non* inside *non solum ... sed etiam* is counted like any other. The reading stint must hold every negative (a dropped or added *non* is the classic slip in this series; the s262 and 1880 copies differ in the marks they print).

| chunk | work | words | non | nec | neque | nisi | nihil | nunquam | haud | ne | nullus-forms | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11084/0000 | B12 | 1593 | 25 | 7 | 0 | 2 | 3 | 2 | 0 | 2 | 5 | 46 |
| 11084/0001 | B12 | 1567 | 33 | 10 | 0 | 3 | 8 | 0 | 0 | 3 | 5 | 62 |
| 11084/0002 | B12 | 81 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 11084/0003 | B12 | 1574 | 18 | 4 | 3 | 3 | 6 | 2 | 0 | 0 | 1 | 37 |
| 11084/0004 | B12 | 1541 | 13 | 5 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 21 |
| 11084/0005 | B12 | 936 | 7 | 3 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 14 |
| 11084/0006 | B12 | 1588 | 26 | 0 | 1 | 1 | 6 | 1 | 0 | 1 | 1 | 37 |
| 11084/0007 | B12 | 1218 | 25 | 4 | 0 | 5 | 0 | 0 | 0 | 5 | 0 | 39 |
| 11084/0008 | B12 | 570 | 2 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 6 |
| 11084/0009 | B12 | 1413 | 13 | 0 | 0 | 1 | 0 | 0 | 0 | 5 | 0 | 19 |
| 11084/0010 | B12 | 1207 | 9 | 4 | 1 | 0 | 1 | 2 | 0 | 3 | 1 | 21 |
| 11084/0011 | B12 | 1120 | 20 | 1 | 0 | 2 | 0 | 1 | 1 | 3 | 0 | 28 |
| 11084/0012 | B12 | 717 | 11 | 0 | 0 | 0 | 4 | 2 | 0 | 1 | 0 | 18 |

The work: non 203, nec 42, nihil 32, ne 24, nisi 21, nullus 13, nunquam 10, neque 6, haud 1 (total 352).

## (b) Love words by column (amor/amare; dilectio/diligere and *dilectus*; charitas)

Rendering decided by the coordinator: *amor, amare* = love, *dilectio* = dilection, *charitas* = charity, *diligere* = cherish. Each row gives the column band as the chunk prints it and the counts A (amor/amare family) / D (dilectio, diligere, dilectus family) / C (charitas). Columns with no love word are omitted. *dilectissime/dilecte* as plain address are in D and flagged in the totals note, because the stint must not render them with the doctrinal word.

**B12 (11084)** — A 20, D 27, C 14; of D, 1 are *dilectus/dilectissime* forms (partly address/"beloved").  
`0707D:0/0/1  0708B:1/1/0  0708D:0/0/1  0711D:0/1/0  0712B:1/1/0  0712C:3/6/0  0712D:1/5/0  0713A:1/1/0  0713B:1/1/0  0713C:0/1/0  0715D:2/0/0  0716A:1/0/0  0716B:2/0/0  0716C:0/1/0  0716D:1/0/0  0717D:0/1/1  0718C:0/1/0  None:0/1/0  0719C:1/0/0  0719D:1/0/0  0720A:1/0/0  0721B:0/0/1  0721C:0/0/1  0722A:0/1/1  0722B:0/0/1  0722C:0/0/3  0723A:0/0/2  0725B:1/0/0  0726D:0/1/0  0727A:0/1/0  0729B:0/0/2  0731A:0/1/0  0733C:0/1/0  0734B:0/1/0  0735A:1/0/0  0735B:1/0/0`

Summary: | work | A | D | C |
|---|---|---|---|---|
| B12 11084 | 20 | 27 | 14 |

## (c) Scripture quotations with Migne's locator, collated with the Clementine Vulgate

Method: each `[n: (Book Chap)]` note is taken with the last up to 10 words before it; the best verse of the cited chapter (or the cited verse where Migne gives one) is found by word overlap (folded ae/e, j/i, u/v). `ibid.` takes the previous locator. Score = share of the window's words found in that verse. **A score is a lead, not a verdict**: Migne's Victorines quote from memory and paraphrase, the window may include the introducing words, and the verse the words belong to may be a neighbour. `chapter?` = the best match is in another chapter of the same book (Migne's chapter number may be wrong, or the quotation is from elsewhere); `low` = no verse of the book scores above 0.5. **Read `low` and `weak` as 'a person must look', not as 'wrong': the 10-word window is the words before the note, which very often include Migne's own introducing words (*Sequitur deinde*, *inquit Paulus*) or a quotation that ends earlier, and a paraphrase scores low by construction.** The stint looks at the Vulgate verse for every locator anyway. Psalms are numbered as the Vulgate (as Migne). The reading stint renders the quotation from OUR Latin and records the locator as printed.

| work | col | locator as printed | window before the note | best verse | score | flag |
|---|---|---|---|---|---|---|
| B12 11084 | 0711A | (Eccle. II) | tamen quod ex istis omnibus quae vides nihil permanens est | Ecl 2:11 | 0.30 | weak |
| B12 11084 | 0717D | (Cant. I) | rex sponsam suam introduxit ut ordinaret in ea charitatem suam | Ct 1:3 | 0.30 | low |
| B12 11084 | 0718C | (Matth. XXVIII) | Nisi efficiamini sicut parvulus iste non intrabitis in regnum coelorum | Mt 28:6 | 0.20 | chapter? (best Mt 18:3 0.80) |
| B12 11084 | 0719D | (Psal. CXVIII) | sunt in ejus amore exerceamus cor nostrum et accendamus desiderium | Ps 118:36 | 0.30 | weak |
| B12 11084 | 0724B | (Gen. V) | signum sub quo finem haberet iniquitas reparationem mortalitas aequitas consummationem | Gn 5:2 | 0.10 | low |
| B12 11084 | 0724B | (Gen. IV) | vero genuit Mathusael et Mathusael genuit Lamech qui occidit Cain | Gn 4:18 | 0.60 | weak |
| B12 11084 | 0724C | (ibid.) = (Gen. IV) | accepit duas uxores quarum uni erat nomen Ada alteri Sella | Gn 4:19 | 0.80 | ok |
| B12 11084 | 0724C | (ibid.) = (Gen. IV) | Ada Jabel qui fuit pater habitantium in tentoriis atque pastorum | Gn 4:20 | 1.00 | ok |
| B12 11084 | 0724C | (ibid.) = (Gen. IV) | et Thubal Jubal qui fuit pater canentium cithara et organo | Gn 4:21 | 0.80 | ok |
| B12 11084 | 0724D | (ibid.) = (Gen. IV) | fuit malleator et faber in cuncta opera aeris et ferri | Gn 4:22 | 1.00 | ok |
| B12 11084 | 0725C | (Gen. VI) | non timerent Et poenituit Deum quod hominem fecisset in terra | Gn 6:6 | 0.60 | weak |
| B12 11084 | 0725D | (ibid.) = (Gen. VI) | et erat Noe vir justus atque perfectus in generatione sua | Gn 6:9 | 0.60 | weak |
| B12 11084 | 0726A | (Gen. VII) | Anno igitur sexcentesimo vitae Noe inundaverunt aquae diluvii super terram | Gn 7:6 | 0.50 | chapter? (best Gn 8:13 0.70) |
| B12 11084 | 0726A | (ibid.) = (Gen. VII) | et uxor ejus tres filii ejus et uxores filiorum ejus | Gn 7:13 | 1.00 | ok |
| B12 11084 | 0726C | (Gen. VII-X) | coepit iterum mundus alio exortu prodire prioris generationis damna compensans | Gn 7:1 | 0.00 | low |
| B12 11084 | 0726D | (Gen. XI) | ascendendo sine poena peccare ut aquam evaderent in igne judicandi | Gn 11:31 | 0.20 | low |
| B12 11084 | 0726D | (Gen. XIII) | transire oportet et recedere a generatione pessima Deinde venit Abram | Gn 13:14 | 0.30 | low |
| B12 11084 | 0727B | (Gen. XXII) | si providentia divina voce desuper lapsa dextram non cohibuisset parentis | Gn 22:9 | 0.10 | low |
| B12 11084 | 0727B | (Gen. XXXVII) | et populus sanctus Israel Post hoc Joseph a fratribus venditur | Gn 37:2 | 0.30 | low |
| B12 11084 | 0729B | (Exod. III) | de Aegypto apparuit Moysi in rubo per ignem ostendens charitatem | Ex 3:16 | 0.30 | low |
| B12 11084 | 0729B | (Exod. XIV) | est quasi non fuisset et populus liberatus laudem Domino decantavit | Ex 14:5 | 0.30 | low |
| B12 11084 | 0729C | (Exod. XIII) | in invio in aestu umbram praebens et lucem in tenebris | Ex 13:3 | 0.40 | low |
| B12 11084 | 0729C | (Deut. XXXIV) | et contestatus populum de ritu sacro mandatorum decessit in pace | Dt 34:1 | 0.20 | low |
| B12 11084 | 0729D | (Josue. I) | deterritus fugit et viam patefecit ut transirent agmina exercitus pugnaturi | - | - | locator not parsed |
| B12 11084 | 0729D | (Josue XV) | praeliis delevit et divisit terram tribubus duodecim in funiculo distributionis | - | - | locator not parsed |
| B12 11084 | 0729D | (Jud. III) | hunc Othoniel populum judicavit et Sangar sexcentos stravit viros vomere | Jud 1:1 | 0.10 | low |
| B12 11084 | 0729D | (Jud. V) | Jabin multitudinem eorum dispersit et delevit hostes Dei victoria gloriosa | Jud 1:4 | 0.20 | low |
| B12 11084 | 0729D | (Jud. IX) | lagenas et lampades cum trecentis a flumine portavit ad bellum | Jud 1:1 | 0.10 | low |
| B12 11084 | 0730A | (Jud. IX) | vertice contrito parabolarum omen invenit rhammus a lignis silvarum conculcatus | Jud 1:12 | 0.10 | low |
| B12 11084 | 0730B | (Jud. X) | conculcatus Post haec Thola et Jair Judices fuerunt temporibus suis | Jud 1:7 | 0.20 | low |
| B12 11084 | 0730B | (Jud. X) | belli voto obligatus filiam immolavit crudele posteris pietatis relinquens exemplum | Jud 1:7 | 0.10 | low |
| B12 11084 | 0730B | (Jud. XII) | cui successit Abialon et ille moriens judicem Abdon habuit successorem | Jud 1:1 | 0.10 | low |
| B12 11084 | 0730B | (Jud. XIII) | fortissimus et ipse salvavit populum suum tempore suo mirabilibus magnis | Jud 1:1 | 0.10 | low |
| B12 11084 | 0730B | (Jud. XV) | capitis asinini cum arma non haberet spiritu irruente in eum | Jud 1:6 | 0.20 | low |
| B12 11084 | 0730C | (Jud. XVI) | cum postibus ejus extulit in humeris ad terrorem inimicorum suorum | Jud 1:1 | 0.10 | low |
| B12 11084 | 0730C | (ibid.) = (Jud. XVI) | et manibus et ruente culmine morte sua ulciscitur in hostes | Jud 1:1 | 0.30 | low |
| B12 11084 | 0730D | (I Reg. I) | suorum intemperantiam cohihere distulit poenam cum filiis pereuntibus corruens dedit | 1Rg 1:4 | 0.10 | low |
| B12 11084 | 0730D | (I Reg. I) | deportatur propter peccata populi sed cadens Dagon truncatus majestati contestatur | 1Rg 1:15 | 0.10 | low |
| B12 11084 | 0730D | (I Reg. X et seq.) | testamenti ad cultores pietatis remissa est Surrexit Samuel propheta sanctus | 1Rg 10:25 | 0.30 | low |
| B12 11084 | 0731A | (II Reg. I et seq.) | et ipse magnificavit gloriam et addidit ut ampliaret cultum sanctitatis | 2Rg 1:1 | 0.30 | low |
| B12 11084 | 0731A | (III Reg. I. et seq.) | ut ampliaret cultum sanctitatis Post eum surrexit Salomon filius ejus | 3Rg 1:13 | 0.30 | low |
| B12 11084 | 0731C | (III Reg. XVII) | sunt in spiritu ut averterent indignationem Et venit Elias Thesbites | 3Rg 17:1 | 0.40 | low |
| B12 11084 | 0731C | (IV Reg. I) | desuper in ira furoris Domini ut ostenderet virtutem ex alto | 4Rg 1:3 | 0.30 | low |
| B12 11084 | 0731C | (IV Reg. II et seq.) | in aethera non visus est ab hominibus ultra super terram | 4Rg 2:15 | 0.30 | weak |
| B12 11084 | 0731D | (Michae. I) | et regem ipsum constanter arguens non timuit in comminationibus suis | - | - | locator not parsed |
| B12 11084 | 0731D | (Jonae. I, II) | item in siccum projicitur ut nuntiet in mandato Ninivitis subversionem | - | - | locator not parsed |
| B12 11084 | 0731D | (Isa. I et seq.) | Excelsi ventura praedixit et consolatus est Hierusalem in tempore angustiae | Is 1:6 | 0.30 | low |
| B12 11084 | 0734B | (Matth. III) | delapsa Tu es Filius meus dilectus in quo complacui mihi | Mt 3:17 | 0.70 | ok |
| B12 11084 | 0740A | (Eccles. III) | fatetur dicens Omnia tempus habent et suis spatiis transeunt universa | Ecl 3:1 | 0.80 | ok |

Totals: weak 6, low 30, chapter? 2, ok 7, unparsed 4 (of 49 notes).

## (d) Passages shared between the work and the other Hugh/Richard (and Victorine-attributed) TEI on disk

Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between each of the two TEI and (1) each other (B10/B11), including *De arca Noe morali* 11072 and the nine first-run works 11533 11074 11071 11077 11060 11538 11540 11541 11090, (2) every other TEI on disk whose author is a Victorine, 11072 and the nine first-run works among them (Hugh, Richard, Achard, Adam, Gilduin, Walter, Odo, Gausselmus, Ervisius, Guarinus, plus the *auctor incertus (Hugo de S. Victore?)* items): 78 files. Overlapping 8-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use (very common: look at the words), (ii) one work borrowing from or being excerpted in another (the *Miscellanea*, the *Sententiae*, *Allegoriae*), (iii) a real parallel passage that bears on attribution.

Total runs of 8+ words: **27**, in 5 (work, other) pairs. Words in those runs per work:

| work | runs | words in runs | pairs with the other of the two | pairs with other Victorine TEI |
|---|---|---|---|---|
| B12 11084 | 27 | 396 | 0 | 5 |

Pairs, with run count, words and the longest run (13 or more words shown in full only in the TSV):

| this | other | runs | words | longest | col here / col there | opening of longest |
|---|---|---|---|---|---|---|
| B12 11084 | 11065 | 18 | 242 | 44 | 0740B / 0206C | despiciat ut licet unaquaque re pro tempore utatur dum praesens est nunquam tame |
| B12 11084 | 11082 | 5 | 111 | 38 | 0722B / 0263D | exhibiturus erat hominem glorificando ut sciret homo quod si potuit Deus tam dis |
| B12 11084 | 11081 | 2 | 26 | 13 | 0721C / 0022B | de terra facto et corruptibilem materiam habenti rationalem spiritum id est anim |
| B12 11084 | 11072 | 1 | 9 | 9 | 0717A / 0680A | opera restaurationis nostrae a principio mundi usque ad finem |
| B12 11084 | 11535 | 1 | 8 | 8 | 0740A / 1251C | Omnia tempus habent et suis spatiis transeunt universa |

(Pairs whose longest run is under 8 words are not listed.)


### Runs with 11072 (De arca Noe morali) and with the nine first-run works, longest first

| this | other | col here | col there | run words | opening |
|---|---|---|---|---|---|
| B12 11084 | 11072 | 0717A | 0680A | 9 | opera restaurationis nostrae a principio mundi usque ad finem |

## (e) Proper names in Book IV (the histories: patriarchs, kings, kingdoms, peoples, places), as printed

Mechanical list over the Book IV chunks (0009-0012): every capitalised word that is not the first word of a sentence, with count and the columns where it occurs, in the spelling the plate prints (our chunks follow b54). Book III names (Adam, Seth, Enos, Cain, Lamech and the line down to Noe) are in the second list, since Book III carries the antediluvian genealogy. Sentence-initial names are caught by a second pass (names that occur only at a sentence start are listed under 'also at sentence start'). A hit is a form, not an identification; the stint identifies by the Vulgate and Hugh's own gloss.

**Book IV (chunks 0009-0012)**

- Israel: 15; 0729B, 0729C, 0730C, 0730D, 0731A, 0731B, 0731D, 0732A, 0732C, 0734B
- Hierusalem: 8; 0731B, 0731D, 0732A, 0732B, 0734B, 0736C, 0739B
- David: 4; 0730D, 0731A, 0731B
- Deo: 4; 0731C, 0736D, 0737C, 0738D
- Dominum: 4; 0731C, 0731D, 0732A
- Aegypto: 3; 0729A, 0729B
- Judaea: 3; 0733B, 0733C, 0733D
- Salomon: 3; 0731A, 0731B, 0739A
- Babyloniam: 2; 0733A, 0736C
- Chaldaeorum: 2; 0732A, 0733A
- Gregorius: 2; 0739A
- Jesum: 2; 0736C, 0738C
- Jonathas: 2; 0731A, 0732B
- Jordanem: 2; 0731C, 0734B
- Josue: 2; 0729C, 0729D
- Juda: 2; 0732A, 0732C
- Judaeae: 2; 0733C, 0736D
- Judaeorum: 2; 0733C
- Moyses: 2; 0729B, 0729C
- Nabath: 2; 0731B
- Persarum: 2; 0733A
- Petro: 2; 0736A, 0736C
- Roma: 2; 0733B, 0733D
- Saul: 2; 0730D, 0731A
- Simon: 2; 0732B, 0736C
- Spiritu: 2; 0735A, 0737B
- Abdon: 1; 0730B
- Abdontem: 1; 0730B
- Abessan: 1; 0730B
- Abialon: 1; 0730B
- Achaiam: 1; 0736B
- Aegyptum: 1; 0734B
- Aegyptus: 1; 0733A
- Aethiopiam: 1; 0736B
- Agatha: 1; 0737B
- Agnum: 1; 0736B
- Altissimi: 1; 0738B
- Ambrosius: 1; 0739A
- Andreas: 1; 0736B
- Anna: 1; 0734B
- Antonius: 1; 0738D
- Arbaces: 1; -
- Areopagita: 1; 0737A
- Arsenius: 1; 0738D
- Asia: 1; 0733B
- Asiam: 1; 0736C
- Assyrios: 1; 0732A
- Augustinus: 1; 0739A
- Baal: 1; 0731C
- Babyloniae: 1; 0732A
- Baptista: 1; 0734C
- Bartholomaeus: 1; 0736B
- Basilius: 1; 0739A
- Benedictus: 1; 0739A
- Bethleem: 1; 0730D
- Bethlehem: 1; 0734A
- Caesarem: 1; 0737A
- Carmel: 1; 0738D
- Chaldaeis: 1; 0732A
- Chaldaeos: 1; 0732A
- Cison: 1; 0729D
- Clemens: 1; 0737A
- Cyro: 1; 0733A
- Dagon: 1; 0730D
- Daniel: 1; 0732A
- Deitatis: 1; -
- Elias: 1; 0731C
- Ephraim: 1; 0731C
- Ephrem: 1; 0739A
- Esdras: 1; 0732A
- Evangelium: 1; 0734D
- Excelsi: 1; 0731D
- Ezechias: 1; 0732A
- Ezechiel: 1; 0732A
- Factor: 1; 0733C
- Filio: 1; 0734A
- Galliam: 1; 0737A
- Gedeon: 1; 0729D
- Gelboe: 1; 0731A
- Goliath: 1; 0731A
- Graecia: 1; 0733B
- Graeciam: 1; 0736C
- Heli: 1; 0730C
- Herodes: 1; 0732C
- Hieronymus: 1; 0739A
- Hilarion: 1; 0738D
- Indiam: 1; 0736B
- Jabin: 1; 0729D
- Jair: 1; 0730A
- Jephte: 1; 0730B
- Jeremiam: 1; 0732A
- Jeroboam: 1; 0731B
- Joanne: 1; 0736A
- Joannem: 1; 0734B
- Joannes: 1; 0736B
- Jordane: 1; 0734C
- Jordanis: 1; 0729C
- Judaeam: 1; 0734B
- Judam: 1; 0732A
- Judas: 1; 0736C
- Judices: 1; 0730A
- Libani: 1; 0738D
- Libanum: 1; 0738D
- Macedonum: 1; 0733A
- Machabaeus: 1; 0732B
- Madiam: 1; 0736A
- Magos: 1; 0734A
- Mathathias: 1; 0732B
- Medorum: 1; -
- Medos: 1; 0733A
- Moyse: 1; 0738D
- Moysi: 1; 0729A
- Myrmidonum: 1; 0730B
- Nehemias: 1; 0732A
- Nicolaus: 1; 0739A
- Ninivitis: 1; 0731D
- Numinis: 1; 0734A
- Othoniel: 1; 0729D
- Pannucius: 1; 0738D
- Pastor: 1; 0738D
- Persae: 1; 0733A
- Persidem: 1; 0736C
- Pharao: 1; 0729B
- Pharaonis: 1; 0739A
- Philippus: 1; 0736B
- Philistaeus: 1; 0731A
- Romae: 1; 0736D
- Rubrum: 1; 0729B
- Salvatorem: 1; 0734B
- Samariam: 1; 0736B
- Samson: 1; 0730B
- Samuel: 1; 0730D
- Sangar: 1; 0729D
- Saule: 1; 0730D
- Sauli: 1; 0736D
- Scytharum: 1; 0733A
- Simeon: 1; 0734B
- Sina: 1; 0729C
- Sisaram: 1; 0729D
- Stephanus: 1; 0736C
- Sylvester: 1; 0738B
- Tanaim: 1; 0733A
- Thebaeorum: 1; 0737D
- Thesbites: 1; 0731C
- Thola: 1; 0730A
- Thomas: 1; 0736B
- Troja: 1; 0730B
- Verbi: 1; 0736A
- Victor: 1; 0737D
- Victorem: 1; 0738A
- Vitus: 1; 0737C
- Zelotes: 1; 0736C
- Zorobabel: 1; 0732B

also at sentence start only: A (3), Abimelech (1), Agmina (1), Agnes (1), Aioth (1), Alii (5), Assyriorum (1), Audivimus (1), Cadentibus (1), Cadit (2), Captus (1), Ceciditque (1), Cecilia (1), Coeli (1), Compensavit (1), Contestantibus (1), Cyricus (1), Cyrus (1), Debbora (1), Dedicata (1), Dedit (1), Dehinc (5), Dextrae (1), Dic (1), Dionysius (1), Duodecim (1), Educta (1), Eliseus (1), Fulget (1), Gloriosa (1), Hi (1), His (1), Hostem (1), Hujus (1), Illuc (1), Ipso (1), Isaias (1), Jacobus (1), Jamque (1), Jesus (1), Jonas (1), Laurentius (1), Licet (1), Lucia (1), Macharius (1), Male (1), Margarita (1), Martinus (1), Matthaeus (1), Michaeas (1), Milites (1), Mille (1), Mirare (1), Mortuus (1), Multi (1), Nascituro (1), Natus (1), Neque (1), Nihil (1), Omnia (3), Pauci (1), Paulus (2), Petra (1), Petrus (2), Plangit (1), Plena (1), Poenitentibus (1), Prophetae (1), Propterea (3), Quassat (1), Quemadmodum (1), R (3), Repleti (1), Sacerdos (1), Satis (1), Sive (1), Stella (1), Subjecit (1), Surrexit (1), Suscitantur (1), Syria (1), Trucidantur (1), Tu (1), Vellus (1), Venerat (1), Venit (4), Vidit (1), Vincentius (1), Vox (1)

**Book III (chunks 0006-0008), for the genealogy**

- Deum: 8; 0721A, 0725B, 0725C, 0726C
- Deo: 7; 0724A, 0726A, 0726B, 0726D, 0727A
- Henoch: 6; 0724A, 0724B, 0724C
- Cain: 5; -, 0723D, 0724B
- Creatoris: 4; 0721C, 0721D, 0722A, 0725B
- Noe: 4; 0724B, 0725D, 0726A
- Abraham: 3; 0727A, 0727B, 0728B
- Assyriorum: 3; -, 0728B, 0728C
- Lamech: 3; 0724A, 0724B
- Abel: 2; 0723D, 0724C
- Ada: 2; 0724C
- Adam: 2; 0723C, 0724B
- Babyloniae: 2; 0728B, 0728C
- Bel: 2; 0728A
- Chaldaeorum: 2; 0727A, 0727B
- Irad: 2; 0724B
- Israel: 2; 0727B
- Jacob: 2; 0727B
- Japhet: 2; 0726C
- Malaleel: 2; 0724A
- Mathusael: 2; 0724B
- Mathusalem: 2; 0724A
- Maviael: 2; 0724B
- Sella: 2; 0724C, 0724D
- Seth: 2; -, 0723D
- Tubalcain: 2; 0724D
- Ur: 2; 0727A, 0727B
- Abram: 1; 0726D
- Aegyptiorum: 1; -
- Aegyptum: 1; 0727B
- Aegyptus: 1; 0728D
- Agialeus: 1; -
- Amazones: 1; 0728D
- Asiam: 1; 0728B
- Baalim: 1; 0728A
- Bactrianorum: 1; 0728B
- Beelphegor: 1; 0728A
- Beelzebub: 1; 0728A
- Belial: 1; 0728A
- Belum: 1; -
- Belus: 1; -
- Cainam: 1; 0724A
- Cham: 1; 0726C
- Chanaan: 1; 0727A
- Conditori: 1; 0721C
- Conditoris: 1; 0722B
- Enos: 1; 0723D
- Heber: 1; 0726D
- Hebraeorum: 1; 0727B
- Indos: 1; 0728B
- Isaac: 1; 0727B
- Jabel: 1; 0724C
- Jared: 1; 0724A
- Joseph: 1; 0727B
- Jubal: 1; 0724C
- Mineus: 1; -
- Ninum: 1; 0728B
- Ninus: 1; -
- Scythae: 1; 0728D
- Scytharum: 1; -
- Sem: 1; 0726C
- Semiramis: 1; 0728B
- Sycioniorum: 1; -
- Thanus: 1; -
- Thubal: 1; 0724C
- Zoroastrem: 1; 0728B

also at sentence start only: A (12), Anno (1), Breviter (1), Charitate (1), Comprobavit (1), Disseminatum (1), Erant (1), Fecit (1), Genuitque (1), Hujus (1), Inde (1), Invenit (1), Justus (1), Magna (1), Magni (1), Mortuo (1), Multum (1), Nec (1), Noemam (1), Omne (1), Peremit (1), Perge (1), Poenituit (3), Porro (1), Postquam (1), Posuit (1), Potens (1), Praeceperat (1), Primo (1), Processus (1), Procurrente (1), Propterea (2), Protoplastus (1), Quapropter (2), Quare (1), Quoties (1), R (10), Revertamur (1), Suscipiens (1), Testem (1), Totum (1), Valde (1), Velim (1), Videntes (1), Vixit (1)

