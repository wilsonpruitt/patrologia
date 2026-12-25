#!/usr/bin/env python3
# Appends the hand-assembled sections to CENSUS.md (run census.py first, then this). Run from repo root.
import re,glob,json,csv,collections
R='/Users/wilsonpruitt/patrologia/'; F=R+'translate/victorine-b9/'
L=[]; P=L.append
# --- (g) capitula vs heads
def rom(s):
    m={'I':1,'V':5,'X':10,'L':50,'C':100}; t=0
    for a,b in zip(s,s[1:]+' '): t+= -m[a] if b in m and m[b]>m[a] else m[a]
    return t
RN={'PRIMUS':'I','SECUNDUS':'II','TERTIUS':'III','QUARTUS':'IV','QUINTUS':'V','SEXTUS':'VI','SEPTIMUS':'VII'}
book='I'; lst={}; hd={}
def norm(s): return re.sub(r'[^a-z ]','',s.lower().replace('*','').replace('ae','e').replace('oe','e').replace('j','i').replace('v','u')).strip()
for f in sorted(glob.glob(R+'src/latin/11087/0*.md')):
    t=open(f,encoding='utf-8').read().split('---',2)[2]; col=None
    for ln in t.split('\n'):
        for m in re.finditer(r'\[(\d{4}[A-D]?)\]',ln): col=m.group(1)
        m=re.match(r'^## LIBER (\w+)',ln)
        if m and m.group(1) in RN: book=RN[m.group(1)]
        m=re.match(r'^(## )?CAP\. ([IVXLC]+)[.,] (.*)$',ln)
        if m: (hd if m.group(1) else lst).setdefault((book,m.group(2)),(col,m.group(3).strip()))
P('\n## (g) Capitula lists against the heads in the text (script; both as the chunks print them)\n')
P('Every chapter that has a list entry and a head is compared (case, `ae`, `j/v`, punctuation and asterisks folded). The plate list is what the printed list says; the head is what stands over the chapter. Where they differ the stint translates each as it stands. Listed: differences only.\n')
P('| book | cap. | list entry | head in the text | col of head |'); P('|---|---|---|---|---|')
nd=0; nb=0; miss=[]
for k in sorted(set(lst)|set(hd),key=lambda k:(list(RN.values()).index(k[0]),rom(k[1]))):
    if k in lst and k in hd:
        nb+=1
        if norm(lst[k][1])!=norm(hd[k][1]): nd+=1; P(f'| {k[0]} | {k[1]} | {lst[k][1]} | {hd[k][1]} | {hd[k][0]} |')
    else: miss.append((k,k in lst,k in hd))
P(f'\n{nb} chapters compared; {nd} differ. Present in only one place: {miss or "none"} (Book IV XII: the list entry is printed `CAP. XII *Quatuor esse principales synodos.*` without the full stop after the numeral, which the pattern of the script wants; it is there on the plate, so the Book IV list has 16 entries, matching the 16 heads).\n')
# --- Greek
P('## (h) Greek words, by column (small italic Greek type on the plate; every one looked at on the plate image)\n')
P('Count: **35 Greek-script words in the TEI/chunks** (the brief estimated about 42). All 35 stand in the TEI and each was checked on the page image of b54 in the eye pass (zoomed 3-4x where small); none was found missing from the TEI, and none needed a patch. One Greek word is set in Latin letters on the plate: `moy` at 755D (*Musica a moy, id est, ab aqua*; Greek moy for mo-, as printed). The accent on `αγρυπνία` (777A) cannot be decided at the plate size; the TEI has no accent and the plate shows none that can be read.\n')
P('| col | Greek as printed | gloss given in the text |'); P('|---|---|---|')
G=[('0741D','Γνῶθι σεαυτόν','Nosce teipsum (Apollo)'),('0742A','ἐντελέχειαν','printed hyphenated ἐν-/τελέχειαν across a line; one word'),('0746A','οὐσίας',''),('0750A','λόγος (x2)',''),('0751B','φίλος, σοφία','amator sapientiae'),('0752D','Θεός, λόγος','theologia'),('0755C','Ἀρετή','virtus'),('0756A','Νὀμος, λόγος',''),('0757B','Κόσμος','mundus'),('0758A','Φύσις','natura'),('0759B','τρίτη, γνῶσις',''),('0759C','Πόλις','civitas'),('0761C','κύριος','dominus'),('0762A','πᾶν',''),('0763B','Γράμμα','littera'),('0777A','φίλος καὶ κόπος; ἐπιμέλεια καὶ αγρυπνία','studium: amor laboris, cura et vigilantia (worn)'),('0780C','βιβλίων, θήκη','librorum, repositorium'),('0782A','Πέντε, τεῦχος, Δεύτερος, νόμος','quinque, volumen, secundus, lex'),('0810D','νεκρὸς, νεκρον','nekros nekron (necromancy), no accent on the second')]
for a,b,c in G: P(f'| {a} | {b} | {c} |')
P('')
# --- Hebrew
P('## (i) Hebrew words restored by patch (19+ missing from the TEI as `, ` blanks before the transliteration)\n')
P('Letters read on the page image at 4x. As printed, unpointed, right to left. TEI tag `<foreign xml:lang="hebrew">`. **Doubtful readings (a person must look): the five letter forms at 780C (printed כ ם נ פ צ; the plate shows the medial form for caph and the final forms for the rest, as read), ידידה (783A, worn), נבלא (782D, first letter worn), and the transliteration `cyno:h` at 780D (worn; the TEI `cynoth` kept).**\n')
P('| col | Hebrew | transliteration as printed |'); P('|---|---|---|')
H=[('0778D','תורה','thorath'),('0778D','בראשית','bresith'),('0779A','ואלה שמות','Hellesmoth'),('0779A','ויקרא','vajetra'),('0779A','וידבר','Vajedaber'),('0779A','אלה הדברים','Adabarim'),('0779A','יהושע בן נון','Josue bennun'),('0779A','שפטים','Sophtim'),('0779A','תרי עשר','Thareasra'),('0779A-B','משלי','Masloth'),('0779B','קהלת','Coelech'),('0779B','שיר השירים','Sira Sirim'),('0779B','דברי הימים','dabra iamin'),('0780C','כ ם נ פ צ','caph, mem, nun, phe, sade'),('0780C-D','מלכים; דברי הימים','Malachim; dabre iamin'),('0780D','קינות','cynoth'),('0782A','יהושע; בן נון','Josue; bennum'),('0782B','מלך; מלכים','malach; malachim'),('0782D','נבלא','nabla'),('0783A','ידידה; קהלת; משל','Idida; Coeleth; Massoth'),('0783B','קהלת; שיר השירים','Coeleth; Sira Sirim'),('0783D','דברי הימים','Dabreiamin')]
for a,b,c in H: P(f'| {a} | {b} | {c} |')
P('\nThe same words are printed in several spellings of the transliteration (Coelech 779B, Coeleth 783A/B, Idida, Massoth against Masloth 779B, dabra iamin / dabre iamin / Dabreiamin): the stint keeps each as printed.\n')
# --- al.
P('## (j) *al.* variants and bracketed alternatives on the plate\n')
P('| col | in the text | note |'); P('|---|---|---|')
for r in [('0767C','Alcinon [al. Alcman]','TEI has a stray space `[ al.`; not patched'),('0775D','honestis artibus [al. actibus]',''),('0785B','commeatus [al. licentia]',''),('0789A','adverbum [al. adverbium]',''),('0825B','intelligens [al. ...]','to check at the stint'),('0791C','[servus]','inline bracketed variant, not "al."'),('0791C','[revertere]','inline bracketed variant'),('0792D','[labii unius, etc.]','inline bracketed gloss')]: P('| '+' | '.join(r)+' |')
P('\nNo foot-of-page variant apparatus exists on the plate (see FOOT-INVENTORY.tsv): the one foot note is the key `(7*)` at 770C (Mabillon, Veterum Analectorum).\n')
# --- names Books I-III
P('## (k) Names of authors, books, arts and inventors, Books I-III (table by column, as printed; usual form only where certain)\n')
P('Book III Cap. II (De auctoribus artium, 765C-767D) is a catalogue; each name is given with the column band in which the chunk prints it. Book I-II names follow. *Usual form* is given only where it is certain; `?` marks a doubtful identification which the stint must not resolve silently.\n')
P('| col | name as printed | what is said | usual form |'); P('|---|---|---|---|')
N=[
('0742B','Varro; *Periphysion*','Varro quoted for the elements; title Periphysion','M. Terentius Varro; Peri physeon (Eriugena\'s *Periphyseon*? the text names the Greek title)'),
('0742D','Pythagoras','',''),('0744A','Futuri (Boetius quoted)','',''),
('0748C','Tullius','','Cicero'),('0749A','Virgilius; Valerius Soranus; Juppiter omnipotens','verse on Jupiter','Virgil; Q. Valerius Soranus'),
('0749B-D','Boetius; Epicuro','quotation of Boethius run 749B-D (not set off)','Boethius; Epicurus'),
('0750A','Graeco logos',''),('0751D','Plato; Aristoteles','',''),('0756D','Lucanus; Catonis; Romani Quiritis','verse "Hirtam ... Quiritis" with note (Lucan II 383)','Lucan'),
('0763D','Donatum, Servium, Priscianum','grammarians (the three)','Donatus, Servius, Priscian'),('0764A','Virgilii; Isidorum','barbarismus','Virgil; Isidore'),('0764C','Socratem; Sophronici','Socrates son of Sophroniscus','Socrates'),
('0765C','Linus (Graecos) / Varro (Latinos); Joannes Scotus','theologians','Linus; Varro; John Scotus (Eriugena)'),('0765C','Thales Milesius; Plinius','physics','Thales; Pliny the Elder'),
('0765C','Samius Pythagoras; Nicomachus; Apuleius; Boetius','arithmetic, Nicomachus wrote, Apuleius then Boethius translated','Pythagoras; Nicomachus of Gerasa; Apuleius; Boethius'),
('0765C-D','Machematetrados (printed so)','"id est librum De doctrina quadrivii", by Pythagoras','? (a Greek title mangled; not resolved)'),
('0765D','Moyses; Tubal, de stirpe Chain; Pythagoras; Mercurius; Linus; Zetus; Amphion','music','Moses; Tubal; Mercury; Linus; Zethus; Amphion'),
('0765D','Euclides; Boetius; Heratostenes','geometry','Euclid; Boethius; Eratosthenes'),
('0765D-0766B','Cham filius Noe; Chal; Josephus; Abraham; Ptolomaeus rex Aegypti; Nembroth; Athlas','astronomy/astrology','Ham; Chaldaei (plate prints "Chal" + reader ink "daei"); Josephus; Abraham; Ptolemy; Nimrod; Atlas'),
('0766B','Socrates (XXIV libros); Plato (De republica); Tullius (De republica)','ethics','Socrates; Plato; Cicero'),
('0766C','Fronto philosophus, Stratagematon','military','? Frontinus (Stratagemata; "Fronto" as printed)'),
('0766C','Hesiodus Ascraeus; Democritus; Mago Carthaginensis (XXVII voluminibus); Cato, De agricultura; M. Terentius Varro; Virgilius, Georgica; Cornelius, Julius Atticus, Aemilianus sive Columella; Palladius, De agricultura; Vitruvius, De architectura','mechanics, agriculture','Hesiod; Democritus; Mago; Cato; Varro; Virgil; Cornelius Celsus?; Julius Atticus; Columella; Palladius; Vitruvius'),
('0766C-D','Minerva; Daedalus; Isis filia Inachi; Ammon (templum); Ninus; Vulcanus; Tubal (divina historia)','wool, linen, smithing','Minerva; Daedalus; Isis; Ninus; Vulcan'),
('0767A','Prometheus; Ceres; Pilumnus; Tagus; Osiris; Liber; Apitius; Apollo; Esculapius; Artaxerxes','rings, grain, vines, cookery, medicine','Apicius for Apitius; Aesculapius'),
('0767B','Hippocrates, Asclepio patre genitus, in insula Co; Lydi, Tyrrenus; Cadmus; Carmentis (Nicostrata), mater Evandri; Darhes Phrygius','games, letters, history','Dares Phrygius; Carmenta'),
('0767C','Herodotus; Pherecides; Esdras; Alcinon [al. Alcman] Crotoniensis; Osiris, Isis; Parmenides','fables, grammar, dialectic','Pherecydes; Alcmaeon of Croton (variant Alcman: the plate\'s own al.)'),
('0767D','Plato, Academia; Aristoteles; M. Terentius Varro; Cicero (topica); Demosthenes Fabri filius; Tisias; Corax (Syracuse); Gorgias; Hermagoras; Tullius, Quintilianus, Titianus','logic, rhetoric','Demosthenes; Tisias; Corax; Gorgias; Hermagoras; Cicero; Quintilian; Titianus'),
('0768A-B','Pythagoras (seven years of silence)','',''),
('0770A','Prisciano, Donato, Servio','grammar teachers',''),('0771D','Catilinarium, Jugurthino (Sallust)','',''),
('0773D-0774A','Plato, Platonicum; Chrysippus','meditatio/ethics',''),
('0775D-0776C','Abisag Sunamitis; David; Themistocles; Democritus; Xenocrates; Zeno; Eleates; Homerus, Hesiodus, Simonides, Tersilochus; Nestor','examples of study','Themistocles; Democritus; Xenocrates; Zeno of Elea; Homer; Hesiod; Simonides'),
('0776B','Cato; Romani; Homerus; Nestoris','',''),
]
for r in N:
    r=list(r)+['']*(4-len(r)); P('| '+' | '.join(r[:4])+' |')
P('\nThe table is the by-eye list from the chunk text and is not exhaustive for passing mentions (Tullius at 748C, 760B, 766B; Boetius at 749B, 752C, 753A). The stint reads each name in context. The Greek words set in italics are in (h).\n')
# --- canon
P('## (l) Book IV: the canon lists and the Fathers, with the numbers added up\n')
P('| col | list | as printed | sum (my count) |'); P('|---|---|---|---|')
for r in [('0778D','Old Testament orders','lex 5 (Pentateuchum), prophetae 8, agiographi "octo libros habet" but nine are listed','5 + 8 + 9 = **22**. The plate prints "octo libros babet" (b54, u0176 and g05 alike: the h is broken, and the number is eight against nine listed). The text goes on "Omnes ergo numero sunt viginti duo": 22 needs nine. Crux X30 (the number "octo", Migne\'s or Hugh\'s own; not patched).'),
('0778D-0779A','Pentateuch','Genesis (bresith), Exodus (Hellesmoth), Leviticus (vajetra), Numeri (Vajedaber), Deuteronomium (Adabarim)','5'),
('0779A','prophets (second order)','Josue; Judicum; Samuel (Regum 1-2); Malachim (Regum 3-4); Isaias; Jeremias; Ezechiel; the Twelve','8 volumes'),
('0779A-B','third order (agiographi)','Job; David; Proverbia (Masloth); Ecclesiastes (Coelech); Cantica (Sira Sirim); Daniel; Paralipomenon; Esdras; Esther','9 listed; "octo" printed'),
('0779B','books outside the canon','Sapientia Salomonis; Jesu filii Sirach; Judith; Tobias; Machabaeorum','5 titles (4 and the Maccabees)'),
('0779B-C','New Testament orders','Gospels 4; "second" four: 14 Pauline epistles, canonical epistles, Apocalypse, Acts; third: Decretalia (canones) and the Fathers','4 + 4 (groups) + 1 (decretals and Fathers)'),
('0779C','Fathers named in the order list (Book IV Cap. II)','Hieronymus, Augustinus, Gregorius, Ambrosius, Isidorus, Origenes, Beda, "et aliorum multorum"','7'),
('0780A','the Twelve (minor prophets)','Osee, Joel, Amos, Abdias, Jonas, Michaeas, Nahum, Habacuc, Sophonias, Aggaeus, Zacharias, Malachias','12; "hi quatuor majores" Isaias, Jeremias, Ezechiel, Daniel = 4'),
('0780C','Hebrew double letters','כ ם נ פ צ','5; 22 volumes = 22 letters'),
('0781A','translations','Septuaginta; Aquila, Symmachus, Theodotion; quinta vulgaris; sexta et septima Origenis; octava Hieronymi','8 (the Septuagint is "primum"; Aquila second; Symmachus third; Theodotion fourth)'),
('0781C','New Testament writings','Matthaeus, Marcus, Lucas, Joannes; Paulus 14 (10 to churches, 4 to persons); canonical epistles 7 (Jacobi 1, Petri 2, Joannis 3, Judae 1)','4; 14 = 10 + 4; 7 = 1 + 2 + 3 + 1'),
('0784B','alternative count','"viginti quatuor Veteris Legis libros" with Ruth and Lamentations apart','22 + 2 = 24 (the 24 elders)'),
('0784D-0785A','Eusebian canons','ten: I four (Matth, Marc, Luc, Joan); II-IV three each; V-IX two each; X proper','1 + 3 + 5 + 1 = 10 canons. The printed pairs: V "Marcus, Lucas"; VIII "Lucas, Marcus" (the same pair twice, and no canon for Matthaeus, Lucas: Isidore has V = Matthaeus, Lucas). Plate prints it so (zoomed): crux X31, Migne\'s own, not patched.'),
('0785C-0786A','councils','Nicaea 318 (CCCXVIII episcoporum); Constantinople 150 (CL Patrum); Ephesus 200 (CC episcoporum); Chalcedon 630 (DCXXX sacerdotum)','318 + 150 + 200 + 630 = **1,298** (four councils)'),
('0786C','libraries','Pamphilus nearly 30,000 volumes; Ptolemy 70,000 books in his time (0780D)','30,000; 70,000'),
('0786D','Origen\'s books','sex millia librorum (Jerome says he read)','6,000'),
('0786D-0787B','Fathers and writers named in Cap. XIV','Origenes, Augustinus; Athanasius, Hilarius, Basilius, Gregorius Theologus, Gregorius Nazianzenus, Ambrosius, Theophilus Alexandrinus, Joannes Constantinopolitanus, Cyrillus Alexandrinus, Leo papa, Proculus, Isidorus Hispalensis, Beda, Cyprianus, Hieronymus, Origenes (again), Orosius, Sedulius, Prudentius, Juvencus, Arator, Ruphinus; then Gelasius, Dionysius Areopagita, Eusebius (Chronica, Historia), Cassiodorus','2 (Origen, Augustine) + 22 in the main run (Gregory counted twice as printed; Origen counted again) + Gelasius, Dionysius, Eusebius, Cassiodorus = 4 more: **28 named** (26 distinct persons if Gregory Theologus and Nazianzenus are one and Origen is counted once)'),
('0787B-D','Apocrypha (Cap. XV)','from Itinerarium Petri to Philacteria','**48** entries each ended "apocr./apoc."; then the heretical names'),
('0788A-B','heretics named','Simon Magus, Nicolaus, Cherinthus, Marcion, Basilides, Chion, Paulus Samosatenus, Photinus, Bonosus, Montanus, Apollinaris, Valentinus, Manichaeus, Faustus, Sabellius, Arius, Macedonius, Eunomius, Novatus, Fabatius, Calixtus, Donatus, Eustachius, Nibianus, Pelagius, Julianus, Laciensis, Coelestinus, Maximianus, Priscillianus, Lampedius, Dioscorus, Euticius, Petrus, alter Petrus, Achatius','**36** names (37 if the two Peters are counted with the second as printed "alter Petrus" as a person; I count 36)'),
]: P('| '+' | '.join(r)+' |')
P('\nCounts are mine from the chunk text and recounted once; each is a lead for the stint, not a replacement for reading the list.\n')
# --- divisions
P('## (m) The divisions of philosophy, of the arts and of the mechanical arts, by column\n')
P('No diagram or bracket table stands on the plate for any of these; every division is running prose (so `data/plate-figures/11087.tsv` is NOT created: no figure to size). Verified against the plate at 752B-D, 759A-764D, and 809C-810B.\n')
P('| col | division |'); P('|---|---|')
for r in [('0752B-C (II.2)','philosophia in quattuor: theorica, practica, mechanica, logica (the capitula list 0752A prints II.2 as "In quas partes dividatur philosophia")'),
('0752C-D (II.3)','theorica in theologiam, mathematicam, physicam; theologia = intellectibile (Greek Θεός λόγος)'),
('0753A (II.4-8)','mathematica in quadrivium: arithmetica, musica, geometria, astronomia (II.7-16 the quadrivium, each treated twice: 755C-756A and 756B-757B)'),
('0759A-C (II.19)','collatio supradictorum et divisio theoricae'),
('0759C (II.20)','practica in solitariam (monasticam), privatam (oeconomicam), publicam (politicam)'),
('0760A (II.21)','mechanica in septem: lanificium (II.22, 760C), armatura (II.23, 760D), navigatio (II.24, 761B), agricultura (II.25, 761C), venatio (II.26, 761D), medicina (II.27, 762B), theatrica (II.28, 762D)'),
('0763B-764D (II.29-31)','logica: grammatica (II.29-30) and ratio disserendi (II.31); ratio disserendi in probabilem, necessariam, sophisticam; probabilis in dialecticam et rhetoricam'),
('0809C (VI.14)','the second statement of the division, with the three remedies: sapientia contra ignorantiam (theorica), virtus contra vitium (practica), necessitas contra infirmitatem (mechanica), and logica added "propter eloquentiam"'),
('0809C-810A','theorica in theologiam, physicam, mathematicam; mathematica in quatuor with their objects: arithmetica (quantitas discreta per se; elementum unitas), musica (discreta ad aliquid; unisonum), geometria (continua immobilis; punctum), astronomia (continua mobilis; instans)'),
('0810A','practica in solitariam, privatam, publicam; mechanica in septem: lanificium, armatura, navigatio, agricultura, venatio, medicina, theatrica'),
('0810A-B','logica in grammaticam et orationem disserendi; ratio disserendi in probabilem, necessariam, sophisticam; probabilis in dialecticam et rhetoricam; necessaria "pertinet ad philosophos" (demonstratio)'),
('0768A (III.3)','the seven liberal arts (trivium and quadrivium) as the antiqui\'s course, enumerated as "septem"'),
]: P('| '+' | '.join(r)+' |')
P('\nSeven mechanical arts in Book II (II.22-28) and in Book VI (810A) agree in name and order: lanificium, armatura, navigatio, agricultura, venatio, medicina, theatrica. The Book II chapter on armatura is headed "De armatura et fabrili."\n')
# --- locators
P('## (n) Scripture locators printed wrongly or oddly (read against the Vulgate by hand)\n')
P('Every one of the 90 notes was read: the `ok` rows by score, and every `weak`, `low`, `chapter?` and `not parsed` row by hand against the Clementine text. **All stand except these four**; every other flagged row is a paraphrase, an introducing-word window or a verse in the right chapter. Migne\'s locators stay as printed; the stint records the true verse in its crux note.\n')
P('| col | printed | the words are | note |'); P('|---|---|---|---|')
for r in [('0836D','(Psal. xc)','Ps 95:2 *Annuntiate de die in diem salutare ejus*','plate prints "xc" (zoomed 4x); the same verse is cited "Psal. xcv" at 838A. L1.'),
('0807A','(II Joan. II)','2 Jo 1:1 *Senior electae dominae*','2 John has one chapter; the printed "II" after the epistle is the epistle number repeated or a slip. L2'),
('0837A','(I Cor. II)','1 Cor 1:24 *Christum Dei virtutem et Dei sapientiam*','chapter 1, printed 2. L3'),
('0837D','(Joan. XIV)','Jo 16:13 *Cum autem venerit ille Spiritus veritatis, docebit vos omnem veritatem*','the verse in Jo 14 is 14:26 (*Paraclitus ... docebit vos omnia*); the words quoted are 16:13. L4')]: P('| '+' | '.join(r)+' |')
P('\nNot Scripture and not parsed: 746C (Persius, Sat. III, v. 83: the verse *de nihilo nihil ...* is Sat. III 83-84), 769A (Virgil, Bucol.: the lines are Ecl. V 16-17). 791A `(I Pet. V)` is 1 Pet 5:8, right.\n')
# --- shared
P('## (o) What the shared-run list shows (read from CENSUS-SHARED.tsv)\n')
P("Method as in (d). Totals: 402 runs in 48 pairs. In English, `src/english/<idno>` only tells us that a directory exists (not whether the translation is whole or published): the column `other_live_in_english` of the TSV records it, and I did not open any English file.\n")
P("- **Hugh, *De scripturis et scriptoribus sacris* (11061, PL 175 9A-28)**: 45 runs, 795 words, the longest 95 words (11087 0779D against 11061 0016B: the passage on Ezra gathering the books *collegit, nam antea sparsus erat per singulorum regum historias ...*, the canon and authors of Books III-IV here). Which text borrows from which, or whether both draw on a common source (Isidore, *Etymologiae* VI, shares 76 runs and 1,155 words with this work, including the Eusebian canons and the Fathers), is NOT decided by the run list; the stint must not assert a direction. A directory for 11061 exists in `src/english`.")
P("- **Auctor incertus (Hugh?), *De modo dicendi et meditandi* (11068, PL 176 877)**: 26 runs, 506 words, the longest 63 words (0772C: *Tria sunt genera meditationis. Unum constat in circumspectione morum, aliud in scrutinio mandatorum ...*, Book III Cap. X-XI). Not live in English. A 63-word run is a passage in common, not a quotation of Scripture; direction and common source are not decided here, and the stint must not attribute either way on this evidence.")
P("- **Isidore** *Sententiae* (8218: 40 runs, 624 words, the longest 47) and *Etymologiae* (8178: 76 runs, 1,155 words, longest 40) and *Quaestiones in Vetus Testamentum* (21433: 4 runs, 68 words, longest 29): the Book V biblical-method and Book II-IV parts. Cassiodorus *Expositio Psalterium* 21404: 54 runs, 505 words (psalm quotations). *De artibus et disciplinis* (7919): 7 runs, 81 words, longest 18 (0753A *Abstracta enim quantitas ...*, Boethian definition).")
P("- **Boethius**: *Commentaria in Porphyrium* (7777, 30 runs, 502 words, longest 41, 0749C), *Dialogi in Porphyrium* (7789, 10 runs, 197 words, longest 38, 0743A), *Ars geometriae* (7745, one 14-word run, 0757D), *De arithmetica* (7746, 8 words). Directories exist for 7777, 7789, 7745, 7746 in `src/english`. These are the quoted Boethius passages (749B-D) and the definitions.")
P("- **Eriugena** *De divisione naturae* (9177): 7 runs, 72 words, longest 14 (Mt 11:28 *Venite ad me*); not a borrowing.")
P("- **Specifically named in the brief**: 11082 (*De sacramentis*): 9 runs, 89 words, longest 13; every run is Scripture (Rom 1:20 *Invisibilia enim ipsius a creatura mundi ...*, Jo 16:12-13, Jo 1:17, and the doctrinal formula *Pater a nullo est, Filius a Patre solo est* 9 words at 0832A / 0232C, a Trinity formula, not a quotation of Scripture). 11072 (*De arca Noe morali*): 5 runs, 49 words, longest 14 (Mt 11:28). 11093 (*Miscellanea*, doubtful Hugh): 7 runs, 74 words, longest 14 (the same verse). **11073 (*De arca Noe mystica*) and 11084 (*De vanitate mundi*): no shared run of 8 words.**")
P("- **Book VII (cols 811-838)** shares only Scripture with other Victorine and patristic TEI (Rom 1:20, Ps 91:5 and Ps 103:24, Mt 3:17, Jo 1:1-17, Jo 16:12-13, Is 40:12): the longest is 21 words (Ps 91:5-6 *in factura tua ... Quam magnificata sunt opera tua, Domine*, 0814A, against 11065, 11577, 11527). The one non-Scriptural formula is *Pater a nullo est, Filius a Patre solo est* (0832A, 11082 0232C). **Book VII has no prose in common with Hugh, Richard, Boethius, Isidore, Cassiodorus or Eriugena**: no sign of excerpting.")
P("- **Cap. I prologue**: there is no separate prologue; the work opens at 0740D (title and capitula list), with no appendix or colophon after 838D.")
P("\nNo Richard of St Victor prose and no Hugh prose other than 11061 and 11068 is shared at 8 words or more; the Richard rows (11526-11556) are Scripture verses (Ps 103:24, Mt 3:17, Rom 1:20, Is 7:14, Jo 1:1) and one hexameter (Nescio qua natale solum dulcedine cunctos ducit et immemores non sinit esse sui: Ovid, *Ex Ponto* I.3, 0778A; shared with 11516, the Epistolae Ervisii).\n")
P("## (p) Book VII (cols 811-838), as the plate heads it\n")
P("Headed only `LIBER SEPTIMUS.` The plate follows it with the editor's sentence *Hunc in Didascalico non comperi, sed quasi illius appendicem ... Haec sunt capitula:* (811C), then the capitula I-XXVII (printed XXIII and XXIIII in the list), then the chapters; **no title \"De tribus diebus\"** (Cap. XXVI is titled *De tribus diebus invisibilis lucis*; Cap. XXVII *Quod dicti dies mystici prius in genere humano completi sint, et quomodo*). The TEI's `[CAPITULA]` head and the stray `<pb n=\"0811\"/>` are dropped by patch (RULING in SETUP.md). The 'three days' are the invisible light's three days (835D onward).\n")
open(F+'CENSUS.md','a',encoding='utf-8').write('\n'.join(L)+'\n')
print(len(L))
